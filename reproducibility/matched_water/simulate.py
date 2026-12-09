"""Generate one independently initialized periodic NaCl/TIP3P trajectory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import random

os.environ.setdefault("OPENMM_CPU_THREADS", "1")
import mdtraj
from mdtraj.formats import XTCTrajectoryFile
import numpy as np
import openmm as mm
from openmm import app, unit as u

SEEDS = (32173, 32373, 32573, 32773)
OUT = Path(__file__).resolve().parents[2] / "results/matched_water/trajectories"


def simulate(seed, out):
    out.mkdir(parents=True, exist_ok=False)
    random.seed(seed)
    ff = app.ForceField("amber14/tip3p.xml")
    model = app.Modeller(app.Topology(), [])
    length = 2.0
    model.addSolvent(ff, boxSize=mm.Vec3(length, length, length)*u.nanometer,
                     ionicStrength=1.0*u.molar, model="tip3p")
    system = ff.createSystem(model.topology, nonbondedMethod=app.PME,
                             nonbondedCutoff=0.88*u.nanometer, constraints=app.HBonds,
                             rigidWater=True, ewaldErrorTolerance=0.0005)
    integrator = mm.LangevinMiddleIntegrator(300*u.kelvin, 1/u.picosecond, .002*u.picoseconds)
    integrator.setRandomNumberSeed(seed + 1)
    platform = mm.Platform.getPlatformByName("CPU")
    sim = app.Simulation(model.topology, system, integrator, platform,
                         {"Threads":"1", "DeterministicForces":"true"})
    sim.context.setPositions(model.positions)
    sim.minimizeEnergy(maxIterations=250)
    sim.context.setVelocitiesToTemperature(300*u.kelvin, seed + 2)
    atoms = list(model.topology.atoms())
    topology = {element:[a.index for a in atoms if a.element.symbol == element]
                for element in ("Na", "Cl", "O")}
    assert all(atoms[i+1].element.symbol == atoms[i+2].element.symbol == "H"
               and atoms[i].residue == atoms[i+2].residue for i in topology["O"])
    start = np.array(model.positions.value_in_unit(u.nanometer),dtype="<f8")
    meta = dict(seed=seed, openmm=mm.__version__, mdtraj=mdtraj.__version__, elements=topology,
                placement_sha256=hashlib.sha256(start.tobytes()).hexdigest(), box_nm=length)
    (out/"setup.json").write_text(json.dumps(meta,indent=1)+"\n")
    sim.step(10000)
    print(seed, "equilibration complete", flush=True)
    for low in range(0,401,25):
        xyz = []
        for frame in range(low, min(401, low+25)):
            if frame:
                sim.step(125)
            state = sim.context.getState(getPositions=True, enforcePeriodicBox=True)
            coords = state.getPositions(asNumpy=True).value_in_unit(u.nanometer)
            if not np.isfinite(coords).all():
                raise ValueError(f"Nonfinite coordinate at frame {frame}")
            xyz.append(coords)
        frames = np.arange(low,low+len(xyz))
        with XTCTrajectoryFile(str(out/f"frame_{low:03d}.xtc"),"w") as f:
            f.write(np.array(xyz,np.float32),time=frames.astype(np.float32)/4,
                    step=(frames*125).astype(np.int32),
                    box=np.tile(np.eye(3,dtype=np.float32)*length,(len(xyz),1,1)))
    print(seed, "401 frames written", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed",type=int,choices=SEEDS)
    parser.add_argument("--output",type=Path,default=OUT)
    args = parser.parse_args()
    simulate(args.seed, args.output/str(args.seed))
