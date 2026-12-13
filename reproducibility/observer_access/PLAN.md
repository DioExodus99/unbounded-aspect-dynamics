# How often could a narrator give the same answer as an observer?

Local advance design for a new synthetic grid following the [48 open-book choices](../viewpoint_lab/README.md). The answers and perfect scores on that small task are already known. We now test discrimination between two artificial response laws, independently of any actual assistant choices.

## Ordered family

Map the zero-based ID offset in mixed radix [20,20,20,20,4,4,10,10] with the last digit fastest. The four weights in N,E,S,W order are the first digits plus one. The next two specify the excluded world direction and starting heading numbered from zero in the same order. Strengths for the two actions are 12 + 8 times each remaining digit. Every weight tuple, including ties and proportional copies, is retained. This is 160,000 weight vectors × four exclusions × four initial headings × 100 response settings, or 256,000,000 simulations from ID 1785194879. These are one parameterized question. No claims about the frequency of behaviors in people or AI systems are possible.

Each case has two binary scores, one for the best probe and one for the best immediate move as defined by the [perspective task](../viewpoint_lab/plan/Observer_design.md). The observer removes the excluded direction only when they saw the message. The narrator always removes it. Use both visibility conditions, and the starting heading or one clockwise turn. These four cells are equally weighted. Compute each action by the stated tie rules. The hidden generator is equally likely to follow observer or narrator. Model task correctness as a random binary event with a threshold out of 256. Where the two policies agree on an action, both have threshold 192. Where they disagree, use 128 plus the corresponding strength for observer and 128 minus the strength for narrator. These are artificial assumptions. A message observed by both never differentiates the policies.

## Stress settings

1. Nominal. For each cell and the two scores use the exact likelihoods under an equal mixture of independent and common uniform noise, equal priors, and half credit when abstaining. Freeze joint and individual actions for all tests.
2. Rotate the whole observer heading an extra half-turn relative to the world in every cell. Recompute the policies and thresholds. Keep the original classifier.
3. Halve both strengths.
4. Weaken policy specificity by subtracting 32 from each disagreement strength, allowing reversals.
5. In disagreements both models are equally likely to answer correctly. Agreement thresholds remain intact.
6. A table of the observer answers reproduces the full observer law under both labels.
7. Exchange the two nominal labels, keeping the unlabeled observations identical.
8. Reveal the message to both models. The actions agree throughout.

For each environment, generator, condition cell and noise type, use 832 indexed response pairs, 106,496 cases per setting. The common condition uses one uniform byte for both thresholds. Keep all cases paired across decision rules. Sample counter blocks begin at 4,000,000,000 times 32,768, disjoint from the companion experiments. Check the UAD likelihood sphere and exact probabilities on identical inputs. Preserve all ties and count coverage.

Require at least 55% exact accuracy and at least 50% coverage across all four cells together in each of settings 1–3, plus at least chance in 4. Compare sampled passes, and count how many exact passes exceed both single-task scores by one percentage point in each of 1–3. Check separately for independent and shared errors and flag cases with a policy disagreement at each of the two unseen headings on at least one action. Require exact chance in 5, 6, 8 and the exact mirror in 7. Validate all blocks and re-simulate representative IDs independently. Flag pooled control deviations above 0.1 percentage point. Stop interpretation on mismatches. A pass means the fixed rule can distinguish these assumed response generators on this design. Never infer subjective experience from matching a key or interpreting an artificial label.
