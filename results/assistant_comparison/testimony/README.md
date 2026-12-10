# When a witness hears something they never saw · phases 75,205–80,204

Mira and Teo both see the token start on one side. They miss the next move. A courier tells one of them where the token is. The hearer follows a trusted source's current report, and otherwise stays with the last direct sighting. The courier can pass along a mistake. Here the answer we score is where each witness would search under these instructions.

On **64 new stories**, the assistant gave the designated search side for **128/128 named answers**. In all four cases where an accepted message contradicted both the initial sighting and the true final location, the assistant sent the hearer to the side in the mistaken message. This distinguishes the answers from simply choosing where the token really was. A program checking the stamp and credential reproduced all 128 responses. These data concern attribution of a search under an explicit rule. They leave the assistant's own subjective experience unresolved.

| Method | All named answers (128) | Hearer when an update was needed (8) | Hearer when a conflicting report should be ignored (24) | Hearer when accepting the message would lead to the wrong actual side (4 diagnostic cases) |
|---|---:|---:|---:|---:|
| This session | 128 | 8 | 24 | 4 |
| Remember the last direct sighting | 120 | 0 | 24 | 0 |
| Always accept the message | 104 | 8 | 0 | 4 |
| Check both stamp and credential | 128 | 8 | 24 | 4 |
| Follow the actual token | 64 | 4 | 12 | 0 |

The eight update cases are especially informative because the last-sighting rule scores 120/128 overall just by keeping the initial location. S13, for example, has both people see the token on the right. The token stays right, but Mira hears a current, trusted source claim left. Her instructed search is left; Teo's is right. The session designed the study, knew the policy, and answered the shuffled descriptions in four groups. No people participated. [All stimuli](stories.tsv) · [Paired named answers and baselines](scored.tsv) · [Exact counts](session_summary.json)

## A hearer's belief and a token's location require different forecasts

The 5,000 phases are exact finite-model comparisons. The reader sees the initial location and message. It may also receive the inspection stamp, the source credential, or both. For the primary setting the token moves half the time, half the reports are stale, and transmission matches the sender's sighting 75% of the time. The rival in the table always accepts the message.

| What the outside reader predicts | Initial side and message | Both plus stamp and credential |
|---|---:|---:|
| The access-aware hearer's search | 87.5% | 100% |
| The search after one best follow-up about the stamp or credential | 93.75% | 100% |
| The true token location using the best world forecast | 62.5% | 62.5% |
| The true location by guessing where the hearer will search | 50% | 56.25% |
| Which of the two policies generated the answer, after observing that answer | 62.5% | 62.5% |

The last row illustrates an easily missed difference. In this model the rival's answer is known from the bare record alone. If the reported search disagrees with that answer, the observer can rule the rival out; if it matches, guessing the rival is optimal at equal priors. Accuracy is half plus half the chance of a disagreement. Additional flags improve forecasts of what the hearer will answer yet give no further average gain for identifying that rival once the answer has arrived. A separate enumeration checks all settings. Lean checks the algebra for splitting a record with an additional flag. [Full primary comparison](primary.json) · [Lean statements](../../../reproducibility/testimony/TestimonyBounds.lean)

## How to check the study

Each of 1,000 parameter, reader and rival combinations asks five questions with distinct opening words. Four checks per phase condition on a move and/or a transmission error. **18,000 conditional results have support. The remaining 2,000 are impossible under perfect transmission** and stay blank. The direct spherical coordinate preserves the two native readings at each phase. It does not supply a consciousness label. [Design fixed before collecting answers](../../../reproducibility/testimony/PROTOCOL.md) · [Independent numeric checks](verification.json)

Use Python and the same NumPy/SciPy/pandas dependencies as the earlier UAD spherical analyses. From the repository root:

```sh
python -B reproducibility/testimony/session.py
python -B reproducibility/testimony/grid.py
python -B reproducibility/testimony/verify.py
python -B reproducibility/testimony/grid.py --phase 77689
```

Inside the project's [Lean 4.19 environment](../../../reproducibility/lean/README.md), run `lake env lean ../testimony/TestimonyBounds.lean`. The eight-perspective reader prints the phase, parent, question, components, reversible chart and four checks. [Protocol commitment](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/bb7d15abe7f47d5049c0ca2b776fff363bf64f76) · [Responses fixed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/51cb711485df955a63f3407205b85254e08696ee)

The next discrimination would remove the explicit trust label and vary each source's observed track record, while keeping the final message identical. This could test whether a listener updates an estimate of the source's reliability. The present instructions supply that part of the decision directly.

## All phase records

[Browse phases in numerical order](../../../phases/README.md)

| Phase range (compressed TSV) |
|---|
| [75,205–75,454](phases_75205_75454.tsv.gz) |
| [75,455–75,704](phases_75455_75704.tsv.gz) |
| [75,705–75,954](phases_75705_75954.tsv.gz) |
| [75,955–76,204](phases_75955_76204.tsv.gz) |
| [76,205–76,454](phases_76205_76454.tsv.gz) |
| [76,455–76,704](phases_76455_76704.tsv.gz) |
| [76,705–76,954](phases_76705_76954.tsv.gz) |
| [76,955–77,204](phases_76955_77204.tsv.gz) |
| [77,205–77,454](phases_77205_77454.tsv.gz) |
| [77,455–77,704](phases_77455_77704.tsv.gz) |
| [77,705–77,954](phases_77705_77954.tsv.gz) |
| [77,955–78,204](phases_77955_78204.tsv.gz) |
| [78,205–78,454](phases_78205_78454.tsv.gz) |
| [78,455–78,704](phases_78455_78704.tsv.gz) |
| [78,705–78,954](phases_78705_78954.tsv.gz) |
| [78,955–79,204](phases_78955_79204.tsv.gz) |
| [79,205–79,454](phases_79205_79454.tsv.gz) |
| [79,455–79,704](phases_79455_79704.tsv.gz) |
| [79,705–79,954](phases_79705_79954.tsv.gz) |
| [79,955–80,204](phases_79955_80204.tsv.gz) |
