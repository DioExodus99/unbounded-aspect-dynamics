# What 300 matched responses reveal about an assistant and human observers

One assistant labeled images, completed sentences, solved syllogisms, chose between lotteries and estimated how easy words are to imagine. Each numbered phase covers one item, with 60 items per task. Every item has a frozen assistant answer, published human comparison and Dual Numerical Equivalency (DNE) calculation. The largest difference was in formal deduction. Some of the clearest individual disagreements came from photographs on which the human judgments were unanimous. [Frozen answers and scoring rules](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/3c928efc93f30a63c4b4ff2b9d1a3e9dbea99add) · [300 phase reports](assistant_human/) · [Individual results](../results/assistant_human/comparisons.tsv)

| Phases | Matched observation | Assistant | Human comparison |
| --- | --- | ---: | ---: |
| 353–412 | Chose the dataset’s label for an image | 47/60 (78.3%) | 88.1% mean reference-label rate |
| 413–472 | Gave the first-listed most frequent sentence ending | 49/60 (81.7%) | 55.2% mean share for that ending |
| 473–532 | Chose a logically permitted response under the specified nonempty-category rule | 60/60 | 3,483/8,340 responses (41.8%) |
| 533–592 | Chose lottery B | 31/60 (51.7%) | 52.6% mean B-choice rate |
| 593–652 | Estimated the average human imageability rating | Mean estimate 4.82/7 | Mean reported rating 4.63/7 |

Every item has equal weight within a row. A human coordinate can be an average over several dozen responses to one item. The assistant coordinate records one answer regardless of how many people supplied the human reference. For imagery, the assistant estimated a population rating. None of these tasks measured whether the assistant had an experience. [Item-level data](../results/assistant_human/comparisons.tsv) · [Family averages](../results/assistant_human/family_means.tsv)

## Where did the answers agree?

**Vision.** For the 20 images sampled from the lowest-consensus tenth, the assistant selected 10 reference labels and humans selected the reference on 70.5% of judgments on average. For the middle and upper strata the corresponding figures were 19/20 against 94.4%, and 18/20 against 99.4%. One upper-stratum photograph drew 50 “cat” labels from 50 human raters. The assistant answered “frog.” Across all 60 photographs the average rate of exact agreement between an assistant answer and a human judgment was 73.3%. Drawing two distinct human judgments from the same item gave 82.4% exact agreement. [Phase 368](assistant_human/PHASE_368.md) · [Original image-label study](https://doi.org/10.1109/ICCV.2019.00971)

**Sentence completion.** Guessing the group’s most frequent word and guessing a particular person’s word give different results. The assistant supplied the first-listed most frequent word on 49 items. A randomly selected human response matched the assistant’s exact word about 52.7% of the time on average, using the rounded published proportions. In Phase 438 the assistant chose “hit,” which topped the list even though only 24% of responses used it. People could give several plausible endings. [Phase 438](assistant_human/PHASE_438.md) · [Sentence norms and collection method](https://doi.org/10.3758/s13428-020-01351-1)

**Logic.** The assistant’s answer was accepted on all 60 forms. Always choosing “no valid conclusion” would succeed on 35 of them. The finite-set checker counts every conclusion entailed by the premises, including weaker valid responses. In Phase 520 the premises say that no A are B and all B are C. If B has a member, that member must be a C outside A. Six of 139 participants chose that conclusion. The assistant saw abstract letters, had an explicit nonemptiness rule and could reason over a batch. People saw ordinary category names and chose one of nine options. This protocol difference matters when interpreting the 60/60 result. [Phase 520](assistant_human/PHASE_520.md) · [Human syllogism study](https://doi.org/10.1111/tops.12487)

**Choice.** The assistant chose the human-majority option on 53 of 60 problems. The average human rate of choosing the assistant’s option was 64.3%. On 52 problems the assistant chose the option with higher expected payoff, on six it chose the lower one, and two had equal payoffs. On problem 156 the assistant chose A. Human participants chose B on 81.25% of choices, although its expected payoff was slightly lower. People made five choices per problem, and the assistant made one hypothetical choice. [Phase 583](assistant_human/PHASE_583.md) · [Original decision data](https://github.com/jcpeterson/choices13k)

**Imagery.** Across 60 words the assistant’s estimates were 0.55 points from the human mean on average, compared with 1.24 points when always answering the midpoint of 4. The mean signed error was +0.19 points. For “dock” the assistant estimated 7, while 35 people averaged 5.37. An estimate of how people use a rating scale leaves open whether the estimator visualizes the word. [Phase 628](assistant_human/PHASE_628.md) · [Glasgow Norms](https://doi.org/10.3758/s13428-018-1099-3)

## Returning to Joe’s example of catching a flash

The new benchmarks record which answer was given. The human masked-word study from Phase 350 also asked what participants saw on the very same trial. We returned to its raw records and cross-tabulated the two answers for the 20 retained participants. The figures below pool trials within task. The data file also gives an average that weights each contributing person equally. [Original study](https://doi.org/10.1371/journal.pone.0292438) · [Recalculated counts](../results/assistant_human/visibility.tsv)

| Visibility reported | Correct interval containing a word | Correct interval containing the uppercase word |
| --- | ---: | ---: |
| No impression | 535/942 (56.8%) | 207/425 (48.7%) |
| A glimpse without identifiable detail | 791/895 (88.4%) | 482/783 (61.6%) |
| Some identifiable detail | 507/515 (98.4%) | 765/894 (85.6%) |
| Clearest impression | 685/688 (99.6%) | 887/937 (94.7%) |

Someone can catch the flash reliably while remaining unsure what it contained. On glimpse-only trials, detecting the interval with a word was more accurate than distinguishing its letter case. Both tasks had two possible intervals, the trials came from different task blocks, and masking timing was adapted to performance. These rates describe responses conditional on what people reported. They do not identify a causal effect of visibility or give the assistant a corresponding first-person rating. [Phase 350](PHASE_350_DISTORTION_AND_OBSERVATION.md) · [Published trial data](https://osf.io/bgezw/)

## Dual Numerical Equivalency and the information lost by averaging

For each item we bind the assistant reading to the left entry and the human reading to the right. In direct coordinates the pair is $[a_i\mid h_i]$. In the project’s positive-coordinate representation it is $[a_i\mid 2^{h_i}]$. The encoded family mean is

$$
\left[\frac{1}{60}\sum_{i=1}^{60} a_i\;\middle|\;
\left(\prod_{i=1}^{60}2^{h_i}\right)^{1/60}\right].
$$

Decoding with a base-two logarithm returns the mean human reading. Rates use one whole unit for the interval from zero to one. Imageability uses one unit for one rating-scale point. The five rows stay in their own units. [Phase 52 definition](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md) · [Verified encoded and decoded values](../results/assistant_human/family_means.tsv)

For the lottery block the decoded pair is [0.51667 ∣ 0.52577]. The signed difference is less than one percentage point. The mean **absolute** item difference is 35.65 percentage points. That second figure compares one binary answer with a group rate and includes ordinary variation between people. Positive and negative differences can cancel in the mean. Keeping the individual phases makes the disagreement visible.

## What this says about consciousness

These observations distinguish choosing a correct answer, anticipating a common answer, and reporting what a stimulus felt like. The human flash data connect task accuracy to reported clarity. An assistant’s agreement with either a target label or a human majority supplies evidence about its output under those conditions. This series did not measure brain activity, ionic currents, metabolic demand, model activations or the presence of an experience in the assistant. The proposed link between coordinated neural activity, energy use and subjective experience remains open. [Prior energy and EEG comparison](PHASE_348_ENERGY_TIMING.md) · [EEG events linked to human visibility reports](PHASE_352_BEHAVIOR_EEG_ALIGNMENT.md)

## Sampling, verification and reproduction

The five sources are public and could have appeared in model training. The run used one conversation with grouped items, one response per item and no independent model repeats. Model sampling parameters were unavailable. The study settings, instructions, incentives, timing and displays differ. In particular, the assistant viewed enlarged photos in contact sheets. Each visual stratum contributed 20 items despite representing 10%, 40% or 50% of the source database. These are descriptive comparisons on selected items. They do not estimate comparative intelligence or a probability of consciousness.

An independent check matched the raw image-trial reference labels to all 10,000 image indices and reconstructed all 511,000 votes in the published comparison array after the attention-check filter. [Raw image trials](https://github.com/jcpeterson/cifar-10h/blob/master/data/cifar10h-raw.zip) · [Verification](../reproducibility/assistant_human/check_vision.py)

The item selector fixes keys by a published SHA-256 ordering. The scorer verifies source-file hashes and response keys, checks the categorical logic against every possible occupancy pattern of the three sets, and verifies the DNE round trip. The source table contains the original file URLs. The comparison file retains the recorded answers, human sample sizes when available and derived rates. Phase reports include the corresponding counts for images and syllogisms. Cloze proportions are published rounded and the source table does not supply exact item denominators. [Protocol](../reproducibility/assistant_human/PROTOCOL.md) · [Source snapshots](../reproducibility/assistant_human/sources.tsv) · [Scorer](../reproducibility/assistant_human/score.py)

With Python 3.11+, NumPy and PyArrow installed, run the following commands from the repository root. The optional image sheet command requires Pillow. The optional human-only flash calculation requires pandas and the two files linked in Phase 350.

```sh
python reproducibility/assistant_human/score.py /path/to/inputs --fetch --output /path/to/reproduction
python reproducibility/assistant_human/items.py /path/to/inputs
python reproducibility/assistant_human/images.py /path/to/inputs /path/to/sheets
python reproducibility/assistant_human/check_vision.py /path/to/inputs /path/to/cifar10h-raw.zip
python reproducibility/assistant_human/visibility.py /path/to/phase350/files /path/to/visibility.tsv
```
