# Reproduce phases 19168–19170

Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0 and Matplotlib 3.10.8. The standard library supplies XZ compression. Run below in a clone of this repository containing commit f043c4fe33b5cf33c7c5eedb39d757886d6ad731. The trajectory decoder checks the raw source SHA-256. The field script accepts --expanded to save both complete 128³ float64 grids.

```sh
export OPENBLAS_NUM_THREADS=1
outdir=$(mktemp -d)
python -B reproducibility/ion_shape/compress.py unpack results/ion_shape/trajectory.uad.xz "$outdir/trajectory"
python -B reproducibility/ion_shape/shape.py "$outdir/trajectory" "$outdir"
python -B reproducibility/ion_shape/field.py "$outdir/trajectory" "$outdir"
python -B reproducibility/ion_shape/compress.py pack "$outdir/trajectory" "$outdir"
python -B reproducibility/ion_shape/archive_results.py . "$outdir"
(cd "$outdir" && sha256sum -c -) < results/ion_shape/SHA256SUMS
```

The earlier results archive is a standard tar.xz. The trajectory uses a reversible column layout before XZ and includes Toyota Research Institute's upstream license. The results manifest covers the generated artifacts including both archives, the forecast data, the sparse source cells and the verification reports. The prior revision included 735 tracked public results. No private correspondence is part of these datasets.

The RCSB ideal Cartesian coordinates of the central nitrogen and its bonded atoms are transcribed in ideal_sites.tsv. The downloaded CIF SHA-256 was 33fe832a7b6de9bb9cd7167577c9fb13dc17b4805c71e7258052383200f32158 for nitrate and 98b07a03291388b90415fdcdc140e07f660d086e6202c8e85b6f6c3a7499bf28 for ammonium. Use the pdbx_model_Cartn_x_ideal, y_ideal and z_ideal columns in each file. [Nitrate CIF](https://files.rcsb.org/ligands/download/NO3.cif) · [Ammonium CIF](https://files.rcsb.org/ligands/download/NH4.cif) · [Primary simulation](https://github.com/TRI-AMDD/htp_md/tree/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water)

[Shape protocol](PROTOCOL.md) · [Exchange protocol](EXCHANGE_PROTOCOL.md) · [Full report](../../notes/ION_SHAPE_COMPRESSION_19168_19170.md)
