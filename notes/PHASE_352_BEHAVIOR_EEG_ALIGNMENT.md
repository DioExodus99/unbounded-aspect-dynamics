# Phase 352 — Which EEG events can be linked to the original visibility reports?

Phase 41 left the meaning of code 58 and the unusual event count for participant 27 unresolved. We revisited the same 22 development records in OpenNeuro ds005273 and checked them against the original E-Prime behavioral logs. The analysis uses the public files. Participants 33–42 remain reserved. Participant 17 has no event TSV in the version used. [Original study](https://doi.org/10.1038/s41598-025-92490-y) · [OpenNeuro 1.0.0](https://openneuro.org/datasets/ds005273/versions/1.0.0) · [OSF behavioral data](https://osf.io/rgk8w/)

## How we matched records

For each EEG trial starting at stimulus code 10, we read the block type, tilt and presence markers. For each complete 60-trial experimental block in E-Prime we sought a unique, contiguous match for that stimulus sequence. The search used no visibility reports, response keys or outcome codes. We then compared the EEG trigger times with the E-Prime stimulus-onset times, allowing the two clocks a block-specific offset. We required the range of offsets to be at most 25 ms, and the blocks to remain ordered without overlap. Every accepted block was within 10 ms. This checks trial alignment and relative timing. A constant hardware or display delay would survive this check.

E-Prime distinguishes titration and main-task trial lists. We used only main-task trials enclosed by an experimental block. For EEG participants 10 and 11, the OSF text exports have prefixes 001 and 002. We tested both assignments against the stimulus sequences and timestamps. Only 001 matched all 600 experimental trials for participant 10, and only 002 matched all 600 for participant 11. This identifies corresponding recordings from their contents. The remaining participants had matching numeric file prefixes. [Authors’ preprocessing](https://github.com/rodriguez-p/EEGConsciouslySeenUnseen/blob/main/scripts/1_preprocessing/run_preprocessing.py)

## What the paired records show

| Check | Result |
|---|---:|
| Experimental EEG trials matched to behavior | 12,960 across 22 participants |
| Same outcome tag in both files | 12,960 of 12,960 |
| Matched code-58 trials | 731 |
| Code-58 trials with a task error and no binary visibility report | 731 of 731 |
| Matched trials with a valid report agreeing with the EEG code and stimulus presence | 12,229 |
| Valid stimulus-present reports with a behavioral contrast value | 8,151 (3,937 seen and 4,214 unseen) |
| Valid reports also carrying a general task-error flag | 55 |
| Experimental EEG marker segments outside accepted block matches | 222 |

**Exclude code 58 from seen/unseen comparisons.** An invalid response cannot count as “unseen.” Among the 12,229 valid reports, 55 also had a general task-error flag. Preserve both fields so that a visibility-only analysis and an analysis requiring error-free performance on the whole task can report their eligibility separately. Excluding those 55 as well leaves 12,174 matched reports. Participant 12 had 105 code-58 trials out of 600. Participant 26 had 575 out of 600. Both records matched all ten experimental blocks.

Across all EEG records there were 738 experimental code-58 segments. Seven fell outside the accepted paired blocks. Phase 41 reported 13,181 experimental segments. Counting any segment containing the experimental marker gives 13,182, including one from participant 23 that also contains a localizer marker. Removing that mixed segment gives 13,181 again. One further segment, in participant 31, contains conflicting outcome codes. Neither enters the matched set. The 222 unmatched EEG segments comprise 60 from participant 23, seven from participant 27 and 155 from participant 31. The complete-block matching rule can exclude individually usable trials. This phase leaves those segments unpaired.

## Participant 27

All ten experimental blocks (600 trials across five behavioral session files) matched uniquely. The EEG and behavioral outcome tags agreed on every trial. Of those trials, 597 had a valid visibility report, including 136 present/seen and 261 present/unseen. The other three were code 58. The maximum within-block clock-offset range was 9 ms.

The EEG export contains 607 experimental and 240 localizer markers. Numbering across all Gabor-onset markers from one, trials 1–60 are localizer trials. Trials 61–67 are experimental markers without a match in the five behavioral files. The first matched experimental block begins at trial 68. The original BrainVision marker file agrees with the BIDS export on every stimulus code and sample position after converting from one-based to zero-based indexing. This places the extra seven in the released marker stream. Their origin remains unknown, and we excluded them from paired analyses. Nothing here indicates that the 600 matched trials are shifted by seven.

These results establish eligibility for later analyses of reported visibility. They do not measure EEG voltage, validate a decoder or test a mechanism of consciousness.

## Reproduce

The manifest contains public URLs, expected local filenames and SHA-256 digests for the inputs. The Git repository contains only code, source references and aggregate results. From the repository root, using Python 3.11+:

```sh
mkdir -p ds005273-development
python - <<'PY'
import csv
from pathlib import Path
from urllib.request import urlretrieve

root = Path("ds005273-development")
with open("reproducibility/phase352_sources.tsv") as source:
    for row in csv.DictReader(source, delimiter="\t"):
        path = root / row["filename"]
        if not path.exists():
            urlretrieve(row["url"], path)
PY
python reproducibility/phase352_behavior_eeg_alignment.py ds005273-development
```

[Reproduction script](../reproducibility/phase352_behavior_eeg_alignment.py) · [Public input manifest](../reproducibility/phase352_sources.tsv) · [Aggregate results](../results/phase352_behavior_eeg_alignment.json) · [Original Phase 41 audit](PHASE_41_RESEARCH_REPORT.md)


[Phases 16659–17158](KINETICS_VISIBILITY_16159_17158.md) compare the public preprocessing definitions with the development event tables and score participant-held-out forecasts.
