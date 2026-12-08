# Reproduce Phase 10056

Run these commands from the repository root using Python 3 and NumPy. The bundled input contains 934 deposited atom coordinates. The analysis needs no network access.

```sh
python reproducibility/ion_view/analyze.py --out /tmp/uad-ion-view-results
diff -ru results/ion_view /tmp/uad-ion-view-results
```

To reconstruct the input independently, download the source PDB files with the command below. The source table includes the SHA-256 digest of each decompressed PDB file. If you already have the four uncompressed files named 3WGV.pdb, 3WGU.pdb, 4HQJ.pdb and 8JBK.pdb, pass their folder with the optional argument `--pdb-dir`. Coordinate depositions can undergo revisions. Check the hashes if your results differ.

```sh
python reproducibility/ion_view/extract.py --out /tmp/uad-ion-view-inputs
diff -ru reproducibility/ion_view/inputs /tmp/uad-ion-view-inputs
```

The alignment uses only distant backbone points to register sites. Landmark distances are used separately for predictions. Predictions include three template rows per method flagged by the template column. Exclude these from accuracy counts. Margins for distances are in Å, ordinary weights are dimensionless and sphere comparisons are in radians. The controls table covers all 24 positions. Distances and angles in the tables are rounded to six decimals after computing predictions. [Protocol](PROTOCOL.md) · [Source provenance](inputs/sources.tsv) · [Report](../../notes/PHASE_10056_ION_POINT_OF_VIEW.md)
