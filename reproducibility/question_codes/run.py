"""Run Phase 19171 static, temporal and adversarial question-code checks."""
import argparse
import hashlib
from pathlib import Path

import angles
import dynamics
import sphere
import static
import stress
from records import acquire, inventory, save, scientific_rows


def main(sources, out):
    acquire(sources)
    out.mkdir(exist_ok=True, parents=True)
    files = inventory()
    save(out/"public_file_manifest.tsv.gz", files)
    sheets, old = scientific_rows(sources)
    for name, subset in (("all_public_files",files), ("public_result_files",[r for r in files if r["path"].startswith("results/")])):
        sheets[name] = ([(r["path"],str(r["bytes"]),r["suffix"]) for r in subset], "256")
    static.assess(sheets, out)
    dynamics.run(old, out)
    stress.run(out)
    angles.run(out)
    sphere.run(out)
    names = ("public_file_manifest.tsv.gz","static_scores.tsv","primary_decoders.tsv.gz","primary_assignments.tsv.gz",
             "temporal_codes.tsv","first_disagreements.tsv","stress.tsv","fixed_angle_bounds.tsv","pump_angle_codes.tsv","sphere_checks.tsv","sphere_large_witnesses.tsv")
    (out/"SHA256SUMS").write_text("".join(f"{hashlib.sha256((out/name).read_bytes()).hexdigest()}  {name}\n"
                                          for name in sorted(names)))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source_cache", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    main(args.source_cache, args.output)
