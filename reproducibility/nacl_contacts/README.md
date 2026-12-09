# Reproduce the sodium chloride contact and timing tests

The eight comparisons use a pinned public example from Toyota Research Institute's htp_md repository. The release includes the derived data and source checksums. Retrieve the original files from their [versioned source](https://github.com/TRI-AMDD/htp_md/tree/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water).

Run the following from the UAD repository root. The environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

```sh
git clone --no-checkout --filter=blob:none https://github.com/TRI-AMDD/htp_md.git /tmp/uad-htp
git -C /tmp/uad-htp checkout 4076e9baa8d2da0c9ee250bd2b75daa58d03986a -- tests/test_data/nacl_water
python -m pip install numpy==2.3.5 scipy==1.17.0 matplotlib==3.10.8
python reproducibility/nacl_contacts/run.py /tmp/uad-htp/tests/test_data/nacl_water /tmp/uad-contact-results
python reproducibility/nacl_contacts/verify.py /tmp/uad-htp/tests/test_data/nacl_water /tmp/uad-contact-results
python reproducibility/nacl_contacts/plot.py /tmp/uad-contact-results
(cd /tmp/uad-contact-results && sha256sum -c -) < results/nacl_contacts/SHA256SUMS
```

The checksum manifest covers the six numeric or text tables. The optional image can vary with Matplotlib, fonts and rendering settings. Source checksums for all four upstream files appear in inputs.py and are verified before parsing.

## Clocks and forecasts

The primary outcome is the time until the first recorded break after detecting an eligible entry, capped at 100 ps. An exit at exactly 100 ps and survival beyond 100 ps give the same restricted duration. The episode file distinguishes the two using first_exit_ps, with a blank for survival beyond the horizon. A blank score represents an empty subset. Each phase uses pooled earlier episodes to predict the mean and survival for later entries.

If q is a probability of surviving one inspection interval, candidate survival at lag k is qᵏ. We fit q on a fixed 10,001-point grid from 0 to 1. Ordinary loss sums squared differences from the training survival fraction p(k). The sphere uses squared differences between their angles on the unit circle, arcsin √p(k) and arcsin √(qᵏ). Restricted mean time is Δt times the sum of survival from k=0 through H−1, where H=100 ps/Δt. The Brier score averages squared errors against the observed survival indicator for every test entry and horizon from k=1 to H. Numerical equivalency coordinates preserve the two readings (a,b) = (predicted restricted mean/100 ps, predicted survival at 100 ps) as (2a,2b,a²+b²−1)/(1+a²+b²).

Training uses relative times 0–1190 ps. Later times 1210–2000 ps supply test entries. Entry history, follow-up and any required confirmatory snapshot always stay within their own time partition. Four 200 ps test blocks are assigned by detection time. The input files have separate time origins. source_step is the original integration step and time_ps is relative to the start of that file.

The trajectory contains 20 Na and 20 Cl ions. The source describes 222 waters and calls the example 1 m. Those counts would imply approximately 5 mol/kg for the modeled box (20/222 divided by 0.018015 kg/mol). We report the recorded ion counts and use no nominal concentration in fitting. Coordinate distance and shared cluster ID are distinct endpoints. The 1 ps and 10 ps cluster comparisons use exactly the same entry anchors.

## Tables

- [episodes.tsv](../../results/nacl_contacts/episodes.tsv) identifies every eligible entry and its outcome.
- [scores.tsv](../../results/nacl_contacts/scores.tsv) gives forecasts for each phase, method and subset.
- [survival.tsv](../../results/nacl_contacts/survival.tsv) contains train and test counts and the three forecast curves by horizon.
- [matched_clocks.tsv](../../results/nacl_contacts/matched_clocks.tsv) pairs native and coarse observations for the cluster phases.
- [coordinate_audit.tsv](../../results/nacl_contacts/coordinate_audit.tsv) reports the timestamp check and independent periodic neighbor search.
- [questions.tsv](../../results/nacl_contacts/questions.tsv) records Who, What, Where, Why, When, How, If and Can for each phase.

[Study report](../../notes/NACL_CONTACTS_17159_17166.md) · [Primary protocol](PROTOCOL.md) · [Timing addendum](TIMING_ADDENDUM.md)
