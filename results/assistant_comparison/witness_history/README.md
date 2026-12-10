# Whose earlier view determines where they search?

**Phases 70,205–75,204.** Keeping the two closed boxes and the token's entire path identical, swapping which person witnessed the moves changed the session's answers. All 96 named answers matched the story rule, including all 48 answers for which the witnesses should disagree. A program that saved each person's last observation matched them too. The result establishes that these answers distinguished the named histories under explicit instructions. Whether the answering system itself has a subjective point of view remains unresolved.

## One pair explains the experiment

Mira and Teo both see a token on the right. It moves left, then right. At the end, both boxes are closed. Each person searches the last place they personally inspected. Neither communicates or guesses where the token might have moved.

| Story | Who saw it on the left? | Who saw it return right? | Mira searches | Teo searches |
|---|---|---|---|---|
| S01 | Teo | Mira | Right | Left |
| S40 | Mira | Teo | Left | Right |

Even the true final location is identical. To get both stories right, a reader needs a way to tell whose earlier observation goes with which name. The previous experiment could be solved by reading two pixels from the final board. This pair removes that shortcut. [All 48 stories](stories.tsv) · [Recorded answers and item-level comparisons](scored.tsv) · [Previous experiment](../report_replay/README.md)

## Observed results

The 48 text stories form 24 name-swapped pairs. In 12 pairs, swapping witnesses changes which side each person should search. The session got both named answers right on both versions of all 12. The other 12 pairs check that a name swap does not trigger a change when both people should still choose the same side.

| Method | Correct named answers, all 96 | Correct named answers when witnesses disagree, out of 48 | Stories with both answers correct, out of 48 |
|---|---:|---:|---:|
| This assistant session | 96 | 48 | 48 |
| Give both people the token's actual final location | 64 | 24 | 20 |
| Give both people the shared initial location | 56 | 24 | 16 |
| Use each name at the second check only, otherwise use the start | 72 | 32 | 24 |
| Keep each witness's last inspected location | 96 | 48 | 48 |

Even a reader given the true path and both attendance counts, with the names erased, can score at most 24/48 on the disagreement items under equally weighted twins. Each named target flips within the twin pair and the name-erased input stays identical. Across all 96 named answers, this gives a ceiling of 72. This upper bound assumes opaque shuffled IDs carry no information and excludes memorizing the held-out pairing. [Summary](session_summary.json) · [Lean proof of the bound](../../../reproducibility/witness_history/WitnessBounds.lean)

The protocol and seed commitment preceded the answers. The session recorded the answers before opening the seed and key, using access control by procedure. The same session designed and answered the exercise, knew the rule, and read the scenes in four batches. The labels are consequences of the fictional task instructions. They are not observations of real people, spontaneous belief attribution, or the assistant's internal machinery. Benchmarks such as [FANToM](https://aclanthology.org/2023.emnlp-main.890/) and [Percept-ToMi / Percept-FANToM](https://aclanthology.org/2024.emnlp-main.1105/) also investigate unequal access and perception-to-belief inference. The stories here were generated specifically for this test.

## Which information matters depends on what you ask

The 5,000 phases are exact calculations under a specified model. They cross 125 combinations of movement and attendance probabilities, four records, two questions about the witnesses, and five ways to assess what a reader can learn. Four additional calculations per phase condition on the first and second moves. The grid shares one set of assumptions and supplies no additional assistant responses.

At the prespecified setting, the token switches with probability one half at each inspection. Each of the four attendance arrangements is equally likely and the inspections are independent. The reader knows the model. The first number in each cell is the best possible answer accuracy before asking anything, and the second is the best after one adaptive yes/no question about a single person's attendance.

| What the reader receives | Where does Mira search? | Do Mira and Teo search together? |
|---|---:|---:|
| Closed boxes alone | 50% → 50% | 68.75% → 68.75% |
| Physical path and both attendance counts, names erased | 84.375% → 96.875% | 93.75% → 93.75% |
| Physical path and names at the second inspection only | 87.5% → 100% | 81.25% → 93.75% |
| Physical path and names at both inspections | 100% → 100% | 100% → 100% |

Knowing the latest names helped more than two anonymous counts for predicting **Mira's** search in this setting. The ranking reversed for predicting **agreement**. A reader of closed boxes can guess “together” every time and be right 68.75% because agreement is common under these assumptions. That score conveys no information from the image. [All 40 primary-setting phase records](primary.json)

## When the first question unlocks the second

Suppose exactly one person attends each check and the token goes right → left → right. Knowing who attended **either** check alone leaves the chance of agreement at one half, assuming equally likely, independent assignments. Here are all four possibilities.

| First witness | Second witness | Mira searches | Teo searches | Agree? |
|---|---|---|---|---|
| Mira | Mira | Right | Right | Yes |
| Mira | Teo | Left | Right | No |
| Teo | Mira | Right | Left | No |
| Teo | Teo | Right | Right | Yes |

Once you know who attended the first check, the second answer settles it. The main grid suggested this pattern. A subsequently specified follow-up tested it across every modeled setting for a reader with the path and both anonymous attendance counts. We checked exact conditional independence for each single query in every supported record, 25,600 checks. None of the four single questions improved agreement prediction in any of the 125 settings. Asking whether Mira attended the first check **and** whether she attended the second gave a correct prediction in all settings. This improved accuracy in 100. In the other 25 the observers always attended together or were both absent, so agreement was already certain. In the balanced setting average accuracy went from 93.75% to 100%. The four-row example starts at 50% because it conditions on one especially ambiguous record. [Follow-up specification](../../../reproducibility/witness_history/FOLLOWUP.md) · [125 setting-level results](two_questions.tsv)

A useful next test would separate direct seeing from later testimony. Two characters could miss the same move, but only one receives an accurate or an outdated message. A program that stores only the last thing each person *saw* makes a different prediction from a program that also tracks whom they heard and whether that source had access. Specify whom the characters trust before collecting answers, and score the cases on which the mechanisms disagree. That would test another explanation for perspective-sensitive answers. Establishing an internal mechanism would require separate evidence about processing inside the system.

## Read the 5,000 phases

Each phase records its question, dependency, first and second measurements and UAD spherical encoding. The columns switch_00, switch_01, switch_10 and switch_11 give results when neither position changes, only the second changes, only the first changes, or both change. Node 5 also records how often each follow-up was selected, with fixed tie order. Ties can assign a query even when asking has zero value. The two-question analysis elaborates the existing phases. [Reader and reproduction instructions](../../../reproducibility/witness_history/README.md) · [Independent verification](verification.json)

| Phase range (compressed TSV) | Phase range | Phase range | Phase range |
|---|---|---|---|
| [70,205–70,454](phases_70205_70454.tsv.gz) | [70,455–70,704](phases_70455_70704.tsv.gz) | [70,705–70,954](phases_70705_70954.tsv.gz) | [70,955–71,204](phases_70955_71204.tsv.gz) |
| [71,205–71,454](phases_71205_71454.tsv.gz) | [71,455–71,704](phases_71455_71704.tsv.gz) | [71,705–71,954](phases_71705_71954.tsv.gz) | [71,955–72,204](phases_71955_72204.tsv.gz) |
| [72,205–72,454](phases_72205_72454.tsv.gz) | [72,455–72,704](phases_72455_72704.tsv.gz) | [72,705–72,954](phases_72705_72954.tsv.gz) | [72,955–73,204](phases_72955_73204.tsv.gz) |
| [73,205–73,454](phases_73205_73454.tsv.gz) | [73,455–73,704](phases_73455_73704.tsv.gz) | [73,705–73,954](phases_73705_73954.tsv.gz) | [73,955–74,204](phases_73955_74204.tsv.gz) |
| [74,205–74,454](phases_74205_74454.tsv.gz) | [74,455–74,704](phases_74455_74704.tsv.gz) | [74,705–74,954](phases_74705_74954.tsv.gz) | [74,955–75,204](phases_74955_75204.tsv.gz) |
