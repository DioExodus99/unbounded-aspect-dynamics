# Reproduce the two-run motor-timing forecasts and light-pump current check

The [registered protocol](PROTOCOL.md) was committed as d29280e02ecaabd18dbbccfb3746ce69349df0ec before scoring. The [report](../../notes/PUMP_STATE_17168_18167.md) distinguishes the registered comparisons from the exploratory age and elapsed-time checks. The same two rotary runs appeared in earlier UAD phases.

## Inputs

- The Yasuda et al. supplementary workbook supplies the release tracks for runs 5 and 35 from Fig. 3 and Fig. 4. SHA-256 is 3d0b7e5e2765d768a89f3ba50303c6327ecb26b973c19b6c0c62a47835001de1. The parser and download URL are shared with [Phase 10058](../ion_forecast/forecast.py). [Publisher’s workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-026-11442-y/MediaObjects/42003_2026_11442_MOESM3_ESM.xlsx)
- The Hososhima et al. workbook supplies Fig. 1A–D. SHA-256 is d0d8ed187476355e08e61e6189f7d05652b054ea736f5f82748527fe0fe89a24. These separate recordings have no individual ion IDs or rotary motor states. [Versioned record](https://doi.org/10.6084/m9.figshare.16417236.v1) · [Download workbook](https://ndownloader.figshare.com/files/30420363)

## Run

From the repository root with Python 3.12 and the dependencies below:

```sh
python -m pip install numpy==2.3.5 openpyxl==3.1.5 scikit-learn==1.8.0 scipy==1.17.0 matplotlib==3.10.8
export OPENBLAS_NUM_THREADS=1
python -B reproducibility/pump_state/run.py /path/to/rotary.xlsx /path/to/kr2.xlsx /tmp/uad-pump-state
python -B reproducibility/pump_state/diagnose.py /path/to/rotary.xlsx /tmp/uad-pump-state
python -B reproducibility/pump_state/verify.py /path/to/rotary.xlsx /path/to/kr2.xlsx /tmp/uad-pump-state
(cd /tmp/uad-pump-state && sha256sum -c -) < results/pump_state/SHA256SUMS
(cd /tmp/uad-pump-state && sha256sum -c -) < results/pump_state/DIAGNOSTIC_SHA256SUMS
python -B reproducibility/pump_state/plot.py /tmp/uad-pump-state /path/to/kr2.xlsx
```

## Definitions

The smoothed water fraction is q=(W+0.5)/(W+P+1). The UAD angular reading is a=arcsin √q. With b=(rotor angle now minus rotor angle three ns ago)/36, the project’s dual numerical equivalency map stores (2a,2b,a²+b²−1)/(1+a²+b²). Inverting the map returns both readings. It cannot add a measurement of the gate shape or the identity of a protein oxygen. Models fit separate training scalers and logistic regressions for each endpoint on the other run. The rotation alignment sensitivity intentionally offsets whole angular series and is never used to issue the primary forecasts.

The file phases.tsv lists 1,000 selected times, the forecasts and the first qualifying future event. Each phase tests a forecast about one time in a previously published simulation. Blank first_future_event_ns means that the five-nanosecond window contained no qualifying event. The files scores.tsv and timing_shifts.tsv report run-level comparisons. The interruptions.tsv inventory covers all 16 previously defined interruptions and their observed returns, independent of the checkpoint sample. For that table only, “before” excludes the event frame. Fixed input hashes and a second pass through both raw workbooks verify events, selection, numerical inverses, scoring and current windows.

The exploratory script applies three simple groupings of continuing interruption age, with half-count-smoothed probabilities from the other run. It also refits the spherical models after removing elapsed simulation time. Its outputs have a separate checksum manifest. All workbooks retain their source authors’ attribution.
