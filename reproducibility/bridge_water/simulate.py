"""Generate one new near-3-molal NaCl start with explicit pressure control."""
import argparse
import hashlib
import json
import random
from pathlib import Path

import mdtraj
import numpy as np
import openmm as mm
from mdtraj.formats import XTCTrajectoryFile
from openmm import app, unit as u

SEEDS = (33173, 33923, 34673, 35423)
DEFAULT = Path(__file__).resolve().parents[2] / "results/bridge_water/trajectories"


def simulate(seed, destination):
    directory = destination / str(seed)
    directory.mkdir(parents=True, exist_ok=False)
    random.seed(seed)
    temperature = 298.15 * u.kelvin
    ff = app.ForceField("amber14/tip3p.xml")
    model = app.Modeller(app.Topology(), [])
    # 267 sites before replacement, 13 ion pairs and 241 waters afterwards.
    model.addSolvent(ff, numAdded=267, ionicStrength=(13 * 55.4 / 267) * u.molar)
    atoms = list(model.topology.atoms())
    indices = {sym: [a.index for a in atoms if a.element.symbol == sym]
               for sym in ("O", "Na", "Cl")}
    assert [len(indices[s]) for s in ("O", "Na", "Cl")] == [241, 13, 13]
    assert all(atoms[o+i].element.symbol == "H" and atoms[o+i].residue == atoms[o].residue
               for o in indices["O"] for i in (1, 2))
    system = ff.createSystem(model.topology, nonbondedMethod=app.PME,
                             nonbondedCutoff=.85*u.nanometer, constraints=app.HBonds,
                             rigidWater=True, ewaldErrorTolerance=.0005)
    barostat = mm.MonteCarloBarostat(1*u.bar, temperature, 25)
    barostat.setRandomNumberSeed(seed + 3)
    system.addForce(barostat)
    dynamics = mm.LangevinMiddleIntegrator(temperature, 1/u.picosecond, .002*u.picoseconds)
    dynamics.setRandomNumberSeed(seed + 1)
    sim = app.Simulation(model.topology, system, dynamics, mm.Platform.getPlatformByName("CPU"),
                         {"Threads": "1", "DeterministicForces": "true"})
    sim.context.setPositions(model.positions)
    sim.minimizeEnergy(maxIterations=250)
    sim.context.setVelocitiesToTemperature(temperature, seed + 2)
    positions = np.array(model.positions.value_in_unit(u.nanometer), dtype="<f8")
    meta = dict(seed=seed, elements=indices, temperature_K=298.15, pressure_bar=1,
                molality=13 / (241 * .01801528), openmm=mm.__version__, mdtraj=mdtraj.__version__,
                placement_sha256=hashlib.sha256(positions.tobytes()).hexdigest())
    (directory/"setup.json").write_text(json.dumps(meta, indent=1)+"\n")
    sim.step(30000)
    for start in range(0, 401, 50):
        xyz, boxes = [], []
        frames = np.arange(start, min(start+50, 401))
        for frame in frames:
            if frame:
                sim.step(125)
            state = sim.context.getState(getPositions=True, enforcePeriodicBox=True)
            xyz.append(state.getPositions(asNumpy=True).value_in_unit(u.nanometer))
            boxes.append(state.getPeriodicBoxVectors(asNumpy=True).value_in_unit(u.nanometer))
        assert np.isfinite(xyz).all() and np.isfinite(boxes).all()
        with XTCTrajectoryFile(str(directory/f"frame_{start:03d}.xtc"), "w") as out:
            out.write(np.array(xyz, dtype="f4"), time=frames.astype("f4")/4,
                      step=frames.astype("i4")*125, box=np.array(boxes, dtype="f4"))
        print(seed, int(frames[-1]), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed", type=int, choices=SEEDS)
    parser.add_argument("--output", type=Path, default=DEFAULT)
    args = parser.parse_args()
    simulate(args.seed, args.output)
