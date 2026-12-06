# Phase 36 — Matched-information sufficiency challenge

**Date:** 2026-12-05  
**Status:** Completed mathematical and synthetic computational pilot. No participant EEG, molecular measurements, or consciousness outcomes were analyzed.

## Purpose
Test whether UAD's proposed temporal direction feature provides information beyond a mathematically complete conventional description of the same process. Follow the Phase 35 correction that binary three-motif differences can be endpoint artifacts and that a four-event feature is a descriptive statistic, not a consciousness marker.

## Generative model
The three-state Markov chain uses labels {0,1,2}. The forward hypothesis transitions from i to i+1 (mod 3) with probability p, otherwise changes backward or stays with equal probabilities q=(1-p)/2. The backward hypothesis swaps the forward and backward probabilities. At each trial the initial state is uniform. The two models share exactly the same stationary marginal (1/3,1/3,1/3) and unordered transition weights. Their direction-sensitive transition probabilities differ.

Four candidate predictors received the *same raw sequences*, though deliberately compressed them differently:

1. **State:** empirical frequency of each state plus final state.
2. **Unordered:** state frequencies plus the three undirected edge frequencies.
3. **Directional:** unordered features plus the oriented circulation score D=(F-B)/(T-1), with F counting forward steps and B counting backward steps.
4. **Full transitions:** all nine directed transition frequencies, a conventional first-order Markov representation.

The high-signal experiment used p=.82, the weak experiment p=.40. Each comprised 2,000 synthetic trials (20 artificial groups, 100 sequences/group, length 48) with within-group balanced direction labels and five-fold group-held-out logistic regression, C=10, independent train/test groups. Feature transforms were deterministic. These are artificial group identifiers, not human subjects.

## Executed results

| Condition | State | Unordered | Directional | Full transitions |
| --- | ---: | ---: | ---: | ---: |
| Direction p=.82 | 49.60% | 48.50% | 100.00% | 100.00% |
| Direction p=.40 | 47.80% | 49.90% | 80.20% | 80.40% |
| Independent iid null | 49.80% | 50.30% | 49.60% | 50.10% |
| Permuted labels on directional samples | 46.10% | 50.40% | 49.80% | 50.70% |

Reversing each high-signal sequence reversed the circulation statistic exactly: maximal numerical residual zero. In the high-signal sample, average oriented circulation was +0.7280 for one class and -0.7300 for the other.

## Exact sufficiency result: Why the conventional model ties
For the two *fully specified* Markov models, the log-likelihood ratio of a sequence is

\[\log\frac{P(x_{0:T}\mid H_F)}{P(x_{0:T}\mid H_B)}=(F-B)\log(p/q).\]

The likelihood factors across transition counts; self-transitions cancel. Therefore D is a sufficient statistic for discriminating *these particular models*. It discards no direction-relevant information compared with the full transition-count model. This is why we should not interpret the numerical tie as a new physical discovery. Different dynamics (including dependencies longer than one step or unobserved changes) may require different statistics.

## Adversarial interpretation checks
- **Time direction ≠ consciousness:** This nonreversible Markov chain is a deliberately simple stochastic process. Its asymmetry does not justify ascribing experience.
- **State versus process:** A measured current state is insufficient for classifying the source direction in this example, but a sufficient description can include the transition mechanism. This cannot disprove every state/property theory.
- **Negative controls:** The added feature ceased to predict labels on iid null data and after the direction labels were randomized.
- **Methodological limits:** Our grouping check is not a guarantee against leakage in real participants. EEG temporal asymmetry can be caused by filtering, drift, stimulus timing, and trial boundaries. This experiment contains neither physical interventions nor molecular measures.
- **No novel tensor result:** This uses conventional Markov likelihoods and descriptive UAD aspects. It has not evaluated the asymptotic-spectrum tensor invariant in actual neural recordings.

## Revised UAD proposal
\[\Xi_{[t,t+\tau]}^{\langle V\rangle}=\langle X, H, D_{\mathrm{oriented}}, P_{\mathrm{transition}}, \Delta_{\mathrm{heldout}}, K_{\mathrm{do}?},R_{\mathrm{percept}},\chi_{?}\rangle.\]

X = measured present state; H = full ordered history; D = verified directional summary; P_transition = explicitly estimated transition structure; Delta_heldout = held-out gain relative to the **best suitable conventional baseline**; K_do? = measured intervention effect if available; R_percept = perceptual/report proxy; chi? = unverified phenomenal experience. Each has a provenance and uncertainty flag V. This is a bookkeeping object, not a consciousness equation.

## Next empirical protocol
Use consented human EEG recordings from a public, documented seen-versus-unseen dataset such as NEMAR ON005273 (33 participants, 63 channels; CC0): https://nemar.org/dataset/on005273 . Derive trial-level awareness labels from the actual event dictionary (not from task guesses), predeclare temporal windows and preprocessing, use participant-held-out predictions, control stimulus strength and motor/report conditions, and compare three matched-data baselines: strong instantaneous features, raw ordered windows with flexible classifiers, and proposed UAD direction/motif features. Include filtered/drift/reversed/shuffled surrogates and model complexity controls. Real data are required to learn whether the statistic has *any* awareness-specific predictive value. COGITATE (Ferrante et al., Nature 2025, DOI 10.1038/s41586-025-08888-1) supplies a model of preregistered adversarial testing, not a validation of the present index.

## Verdict
The current mathematical question is answered for the declared Markov family: a temporal summary can greatly outperform impoverished state summaries, but it **cannot outperform a statistically sufficient representation of the same data in expected information content**. No validated consciousness mechanism, new mathematical field, or new biological observation follows.

## Reproduction
Run `python phase36_audit.py` (NumPy and scikit-learn). It creates `phase36_results.json` and runs analytical checks. All examples and inputs are reproducible with the declared seeds. Group balancing, independent random labels, and explicitly constructed mechanisms are disclosed in source.