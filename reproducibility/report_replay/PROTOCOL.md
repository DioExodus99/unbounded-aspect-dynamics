# Can an observer distinguish a fresh answer from a saved answer?

This extends phase 2,453, which tested two programs on unlisted spatial queries. This time the assistant will also answer the changed stimuli. The previous sensory batch ended at 65,204. Study numbering resumes at 65,205.

## Visual intervention

Read the side containing the filled circle on 24 cards in board A, enter one L or R per card and commit the transcript before viewing board B. Repeat on board B before opening the matching key. Panels contain six of each first/second side combination (LL, LR, RL, RR), with separate shuffled orders and anonymous labels. The response collector knows the design, not the mapping or realized labels. One assistant session, two mosaics, untimed. The seed commitment is SHA-256 of the decoded seed bytes: d1868c8a4c61983767ac5a8f2e06bb9f507799dd8e086588cfc02047beda1ad0. Release the seed and key after recording both answers. Publish accuracy in each round. Primary comparison is round B accuracy on switched pairs for the session versus replaying its paired round A answer. Report unchanged pairs and a simple pixel rule that sees B as controls. Any error or unmatched answer stays in the record. These measurements concern available visual information and response updating. The experiment has no experience labels, private activations or independent session replications.

## Exact two-answer model

For each episode, sample an old binary input X with P(X=1)=p, and flip it independently with probability q to obtain the new input Y. A fresh reporter reads each input correctly with probability s, independently on each reading. Compare with (1) a frozen reporter that repeats its first answer, and (2) an input-indexed table that samples an answer to each of the two inputs once per episode with the same reliability s, then reuses it. For independent episodes redraw the table. A negative control samples a second fresh reporter with exactly the first one's conditional law. The observer knows these candidate laws. No reporter is assigned a consciousness label. The models are illustrative and their parameters are not estimated from the session.

Cross p = .1, .3, .5, .7, .9; q = 0, .25, .5, .75, 1; s = .5, .65, .8, .9, 1; observations = current answer alone, (current input, current answer), (old answer, current answer), (old input, current input, old answer, current answer); alternatives = frozen, input-indexed; nodes = five below. Last index fastest, starting at 65,205. Each of the 1,000 settings has five distinct questions. In each phase compute the primary result using a 1/2 prior probability for the fresh source, then four checks with fresh priors .2, .4, .6, .8. Preregistered illustration: p=.5, q=.5, s=.9, full observation, both rival mechanisms.

Rearrange “Do answers track changes?” into “Do changes track answers?” Both keep all four words. Only the first matches an intervention on the display. For the second we would need to let an answer influence the display. Questions about the investigator's data access govern the next five branches.

| Ordered branch | First component | Second component |
|---|---|---|
| Can an observer identify the source? | Optimal one-episode accuracy | Best accuracy without the episode |
| How much does the record improve a probability forecast? | Prior Brier score | Posterior expected Brier score |
| What uncertainty about the source disappears? | Prior binary entropy, bits | Expected posterior binary entropy, bits |
| Which records exclude a rival? | Probability the fresh source alone can produce the observation | Probability the rival alone can produce the observation |
| Would two independent episodes identify the source more often? | Optimal accuracy from two episodes with one common source | Optimal accuracy from one |

At the fourth node sum the two unconditional exclusive masses. At all other nodes subtract the second component from the first. For the last node redraw inputs and errors independently while keeping source identity fixed. Branch 1 supplies the likelihoods for 2–4. Branch 5 requires the one-episode baseline and independent episode sampling. Audit each observation under eight perspectives: who emits the record, what is reported, where the observer can look, why the record might distinguish the sources, when information is collected, how the alternatives use it, if the inputs change, and can the result distinguish experience. Give each phase its full settings and identifiable question. Use the project's direct spherical chart on the two native components; verify round trip and unit norm. Compare all numeric scores against a separately implemented enumeration. No significance testing across these dependent calculations.
