# Phase 72 — One dream trial, several explanations

Joe Lewis proposed that consciousness might be recognizable as an anomaly and that a test should make several explanations compete at once. The proposed experiment asks when an unusual EEG pattern accompanies successful communication during a dream, when it reflects surprise, and when it predicts what the person later remembers. These explanations can coexist. This phase contributes a protocol, an audit of published counts and a synthetic check of the analysis. New human data have yet to be collected.

## Why take two readings of the same event?

Konkoly and colleagues reported 158 attempts to communicate during signal-verified lucid REM sleep. Table 1 records 29 correct, 5 incorrect, 28 ambiguous and 96 absent responses. Correct answers account for 18.4% of all attempts and 85.3% of the 34 decodable answers. The study mixed tasks with different answer sets and repeated trials within people. Neither percentage estimates the prevalence of consciousness. In one illustrated episode the dreamer correctly answered two math problems, then remembered the first problem and said they could not recall the other. This demonstrates a discrepancy between a live answer and later memory on a documented occasion. [Primary article, Table 1 and Figure S1](https://doi.org/10.1016/j.cub.2021.01.026)

## A trial in a sleep laboratory

1. In independently scored REM, present a tone followed by an unpredictable question with balanced odd/even answers, such as “three plus four.” The same physical tone is frequent in one learned context and rare in another. Counterbalance contexts, tone identity, correct answer and motor mapping. Verify while awake that the participant can discriminate the cues and use the code. During sleep, confirm the expected effect of rarity in the controls before interpreting it as surprise.
2. Record scalp EEG before the reply. Use a delayed, standard go cue followed by a pre-agreed left/right eye code. Record eye movements and chin muscle activity separately. Have raters blind to the target decode the reply and other raters blind to the answer check sleep stage and arousals. Mark premature movements, uncertain staging and unreadable EEG. Interleave cue-only and silent catch opportunities with the same scoring windows to measure sensory responses and accidental answer-like movements.
3. Use one question per research awakening so the report can be linked to a specific event. On waking, ask immediately whether there was an experience with content, an impression of experience without content, or no experience. Allow an uncertain answer. Then randomize an immediate or delayed detail interview, with a fixed neutral task during the delay. Record free recall before offering four matched alternatives for the exact question. Use alternatives with the same correct parity so remembering the eye code cannot identify the question. A refusal or missing interview stays missing. The delay manipulation measures the effect of the whole delay procedure on later recall.
4. Keep all active opportunities in the communication denominator. Score correct, incorrect, ambiguous and absent separately. An absent reply leaves the person's experience unknown. Estimate correctness among decodable answers separately, with a participant-blocked randomization test against the balanced target keys. Compare catch and active windows for coincidental movements. If this check fails, treat apparent correct replies as unvalidated. Analyze lucid REM as the sampled state and report stage or movement exclusions by condition.

## What distinguishes the explanations?

Estimate two features on separate calibration recordings from each person. The **network measure** captures prereply relative activation timing among prespecified scalp areas at comparable spread. For example, fix a rank-order template on development data and score agreement over measurable pairs. The **anomaly measure** captures how unusual a prereply response is for that person and sleep stage. One option is a distance from the person's calibrated distribution of channel amplitudes, with the feature set, covariance estimate and scoring window locked in advance. The measures can share information. Use calibration-only data to check repeatability, enough jointly measurable sites and variation in each measure after matching on the other. Scalp recordings alone cannot establish the direction of neural transmission.

| Explanation | Observation that would favor it | Observation that would weaken it |
|---|---|---|
| Ordinary sensory surprise | Rare tones raise the anomaly score even on cue-only trials. The score adds little to live-answer performance once rarity, arousal and signal quality are accounted for. | The score also improves live accuracy on ordinary-tone trials and survives the same controls. |
| Anomaly as a marker of access to the question | The anomaly score adds held-out information about live accuracy when network timing, responding areas, spread and rarity are comparable. | Reliable, above-chance answers occur with ordinary scores, and anomaly adds no predictive gain. This especially challenges a claim that an anomaly is necessary. |
| Distributed network timing | At comparable anomaly and spread, repeatable area timing adds information about live accuracy across new people. | The timing feature fails its reliability check or supplies no information beyond anomaly and controls. A failed reliability check leaves the biological explanation unresolved. |
| Memory or reportability | A feature predicts exact-question recognition after accounting for the live reply, or the randomized delay changes what people recognize despite comparable earlier performance. | The feature predicts only live performance and the proposed extra association with later recognition fails on independent people. |

The decisive behavioral comparison is between trials with a verified live answer and accurate versus missing or mistaken *memory of the question*. Missing interview data must remain distinct from a completed interview reporting no memory. A second comparison examines well-remembered questions with and without decodable live replies. Neither establishes absence of experience on the other trials.

## Scoring and failure conditions

Freeze controls-only, controls-plus-network, controls-plus-anomaly and combined models on development participants. Score new participants with person-balanced Brier error. Controls include cue identity and rarity, arousal, spread, responding sites and recording quality. Add interview timing and the observed live category only in the recall model. For each feature, the project's direct dual reading is the reduction in error from adding it to the other feature and controls, calculated separately for live response and later recognition. Use a multicategory Brier score for the four live outcomes and a binary score for recognition. Interpret each coordinate on its own scale. Also require the live association to distinguish correct from incorrect readable answers before attributing it to task performance. A gain confined to signal production has a different interpretation.

Use within-person comparisons, report both coordinates with participant-level uncertainty, and fix primary contrasts and multiplicity handling before a human test. If the two features are redundant, the artifact or sensory controls fail, different conditions have insufficient overlap, or correct and incorrect replies are too sparse for a stable contrast, report that the explanations could not be separated. Rarity and interview delay are randomized. Associations with naturally occurring EEG features cannot establish that the features cause consciousness. A successful result would narrow the explanation for conscious access and recall in this task. It would not settle whether consciousness is a physical core or a process.

## What was computed

The synthetic check holds out 160 simulated people after training on 320. Each contributes a balanced 32-slot active schedule with common and rare tones in a 3-to-1 ratio, equally frequent physical tones, balanced correct keys, and independently assigned interview delay. These counts test code behavior. They are not a recommended number of awakenings or a human power calculation. The simulation supplies the neural features directly and does not simulate scalp recordings, ocular artifact rejection or sham responses.

| Injected relationship | Unique gain for network, live | Unique gain for anomaly, live | Unique gain for anomaly, recall |
|---|---:|---:|---:|
| Only network predicts live accuracy beyond controls | +0.01247 | −0.00015 | −0.00008 |
| Only anomaly predicts live accuracy beyond controls | −0.00025 | +0.01315 | −0.00007 |
| Only anomaly predicts later recognition beyond controls | −0.00020 | −0.00023 | +0.03273 |
| Rarity affects behavior, with no extra marker effect | −0.00020 | −0.00023 | −0.00007 |
| Both markers are identical | 0.00000 | 0.00000 | 0.00000 |

In the identical-marker check the two together still improved live error over controls by 0.01245. The unique gains correctly provide no basis for choosing one. This stress test verifies that the proposed comparisons can separate strong, deliberately constructed patterns. There is no new human estimate of any marker's accuracy here.

[Reproducible calculations](../reproducibility/phase72_crossed_dream_test.py) · [Computed results and seed](../results/phase72_crossed_dream_test.json) · [Phase 71 anomaly hypothesis](PHASE_71_NETWORK_EVIDENCE.md#open-hypothesis--could-an-anomaly-help-us-recognize-conscious-experience)

Run `OPENBLAS_NUM_THREADS=1 python reproducibility/phase72_crossed_dream_test.py` from the repository root with NumPy, SciPy and scikit-learn installed.
