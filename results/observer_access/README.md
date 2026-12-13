# Whose information determined the answer?

**Whether a message matters depends on the scene.** Among 2,560,000 combinations of weights, excluded directions and starting headings, ignoring the observer’s lack of access would leave both correct decisions unchanged in 1,141,760 cases. A test composed entirely of such items could reward the wrong strategy. This is a finite count of constructed scenes. It does not describe the frequency of any behavior in people.

[Original session and rules](../../reproducibility/viewpoint_lab/README.md) · [Advance plan](../../reproducibility/observer_access/PLAN.md) · [Index](../../phases/observer_access/README.md) · [Replay](../../reproducibility/observer_access/README.md) · [Totals](summary.json) · [Means](means.csv) · [Checks](verification.json)

## What changes when information is withheld?

One decision selects the most informative yes-or-no question. The other selects the direction most likely to produce a reward without first asking anything. The observer knows only what they saw. The narrator knows which world direction was ruled out, even when the observer missed that message.

| Difference at the starting heading when a message is missed | Scenes |
|---|---:|
| Probe choice only | 778,240 |
| Immediate move only | 43,400 |
| Both | 596,600 |
| Neither | 1,141,760 |

An informative question changed more often than the best immediate action. In 1,002,360 scenes at least one action changed at each of two adjacent headings. The [separate policy enumeration](structure.json) verified the qualitative flag for every entry. Across all four possible headings just 52 [disagreement patterns](policy_patterns.csv) occur. In that table the letters P, M and B indicate probe, move or both. A dash marks agreement. Numbers in the scenes column count starting configurations. The last two columns count strength combinations out of 100 per pattern.

## One artificial model of imperfect answers

Crossing those scenes with 100 combinations of probe and move reliability produced 256,000,000 settings. Each contains 106,496 artificial cases. We compare two hidden policies using observed success or failure on the two decisions. The classifier sees the trial conditions and knows the nominal probabilities. Any two scenes with the same disagreement pattern and active response strengths generate identical tables under this model. There are at most 3,301 distinct response laws in those settings. All exact decision bits agree within each pattern and strength combination. Pseudorandom outcomes use different counters.

| Screen | Settings |
|---|---:|
| Exact primary passes | 60,610,600 |
| Also improve by at least one point on both single actions | 710,160 |
| Sampled passes | 56,425,331 |
| Exact passes missed by sampling | 4,324,281 |
| Sampled passes missed by the exact screen | 139,012 |
| Below chance after weakening specificity | 41,458,200 |
| Reach the primary accuracy levels under independent errors alone | 63,886,000 |
| Reach them with shared errors alone | 63,886,000 |

The primary screen uses balanced accuracy at least 55% and coverage at least 50% under nominal conditions, an extra half-turn and halved strength, with at least chance under eroded specificity. In half the cases both policies saw the message and a tie is forced. The 50% coverage floor is therefore at the exact theoretical maximum. Even a small chance of an additional tie can defeat an exact pass. Coverage in the simulation is fixed by the balanced cells and the rule, except for an additional tie on a particular response pattern. The percentages are sensitivity parameters.

## What would be more informative?

Keep matched pairs that change the optimal action when access changes. Include unchanged-action controls and private cases with no reportable message. Randomize names and headings and use new, independently administered scenes. Repeat separately across fresh sessions and compare each method on the exact same cases. A lookup mechanism that reproduces the observer's behavior is indistinguishable from the observer policy under this task, scoring exactly chance as a two-generator problem. A transcript cannot distinguish these hidden implementations. A correct response alone does not establish a felt point of view.
