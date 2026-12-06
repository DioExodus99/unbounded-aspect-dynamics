# UAD Phase 39 — Full-Perspective Audit with Quantum Complementarity

**Date:** December 5, 2026. **Scope:** A reproducible falsification battery using exact mathematical checks, toy causal models, idealized two-path quantum models, synthetic randomized data, and a literature-based review of biological observations. **No new photon, electron, neural, or human laboratory experiment was conducted.**

## Executive findings

1. **A quantum system admits complementary descriptions.** Existing single-photon and single-electron double-slit experiments demonstrate interference patterns built from discrete detections. Ideal two-path models satisfy the Englert visibility/which-path inequality, \(V^2+D^2\le1\). In a balanced pure model with detector overlap \(\gamma\), \(V=|\gamma|\) and \(D=\sqrt{1-|\gamma|^2}\). For \(\gamma=0.6\), both properties are nonzero: \(V=0.6\), \(D=0.8\). This does **not** prove simultaneous definite classical paths and fringes, or a quantum mechanism of consciousness.
2. **The entire proposed UAD explanation is not proved.** A multiaspect character can package observable state, dynamical history, quantum degrees of freedom (where physically justified), causal relations and subjective-report evidence. No equation in this study establishes phenomenal experience or a novel mathematical law.
3. **Temporal ordering can be predictive.** In synthetic group-held-out three-event trials where every trial contained precisely the same three events (0,1,2), a compact permutation-parity statistic achieved **89.90%** accuracy; either an individual event or an unordered representation obtained about **51%**. A conventional fully ordered model also achieved **89.90%**. The UAD representation preserved task-relevant structure but did **not** exceed a complete standard model.
4. **One earlier argument was too strong.** For two independent binary signals with outcome XOR plus noise, their *unordered numerical sum* already determines the XOR. On our held-out synthetic data, unordered sum, UAD XOR, and standard full two-variable models all reached **90.52%** accuracy. Hence this XOR example does not establish sensitivity to order.
5. **Correlation cannot settle causation.** Two exactly specified causal models had the same passive observed joint distribution, yet interventions distinguished them (18% vs 82% outcome probabilities in the direct-link model; 50% vs 50% in the hidden-common-cause model).
6. **Real neuroscience constrains, but does not confirm, our hypothesis.** A published repeated-awakening propofol study with 20 participants and 52 attempted awakenings reported 24 experience reports, 5 no-experience reports and 23 uninformative attempts. Its reported EEG complexity metrics separated waking and sedation, but did not establish differences between dreaming and non-dreaming *within sedation*. This is review of **published aggregates**, not our analysis of its raw EEG data. COGITATE (2025; 256 participants) challenged key predictions of both major theories it tested.

## 1. Optical, particle and quantum perspectives

**Prior empirical evidence (not newly collected here).** Photons were detected individually while interference fringes formed in NIST-associated double-slit experiments (Shalm et al., 2014). Electrons—matter particles—also produced a diffraction pattern from individual detections (Bach et al., *New Journal of Physics*, 2013). A photon is a quantum of the electromagnetic field, not a massive material particle such as an electron. Both follow quantum theory; one may not infer that human awareness is required for detection.

**Our computational two-path model:** After coupling an equal two-path state to detector marker states \(\lvert m_L\rangle,\lvert m_R\rangle\), define overlap \(\gamma=\langle m_L\mid m_R\rangle\). For real nonnegative \(\gamma\), the path state after discarding marker information is

\[
\rho_{\mathrm{path}}=\frac12\begin{pmatrix}1 & \gamma\\\gamma & 1\end{pmatrix}.
\]

A balanced recombiner with relative phase \(\varphi\) gives the probability of detecting the first output:

\[
P_+(\varphi)=\tfrac12(1+\gamma\cos\varphi).
\]

Consequently the visibility \(V=\gamma\), while the optimal path distinguishability from the two pure marker states is \(D=\sqrt{1-\gamma^2}\). For \(\gamma=0.6\), \(V=0.6\), \(D=0.8\), and \(V^2+D^2=1\). Separately dephasing the path (factor 0.7) lowers visibility to 0.42 while retaining marker distinguishability 0.8, so \(V^2+D^2=0.8164<1\).

**Quantum eraser and no signaling.** At zero marker overlap, unconditional interference disappears. Projecting the marker into complementary basis states separates the counts into two opposite conditional fringes that cancel in the unconditioned totals. Altering the marker with a local unitary does not change the path's reduced density matrix. Thus there is no need to invoke human consciousness causing collapse, nor any mechanism for sending messages backward in time.

**Incompatible observables.** Pauli \(X\) and \(Z\) do not commute. A state can be perfectly predictable for one observable and maximally unpredictable for another. One physical system therefore supports multiple legitimate measurements without permitting every classical property to be simultaneously sharp.

**Caveat:** These were idealized two-path interferometer calculations, not a full optical simulation of geometrically separated slits; synthetic click counts are random samples from the specified probabilities, not laboratory detections.

## 2. Temporal dynamics, measurement and entropy

- Exhaustively checked 4,088 binary sequences of lengths 3 through 11 against the exact endpoint identity \(N(001)-N(100)=\mathbf{1}_{x_1x_2=00}-\mathbf{1}_{x_{T-1}x_T=00}\). The original three-pattern asymmetry is therefore an endpoint statistic in this case.
- Confirmed a standardized cyclic cubic measure is invariant under positive affine changes of amplitude and reverses sign when the temporal sequence reverses. It is zero for cyclic binary sequences, exposing another blind spot.
- Tested a three-state circulating Markov chain with probabilities \(p=0.65\), \(q=0.25\), \(r=0.10\). Mean simulated forward direction was about +0.4003, backward −0.4007 and reversible +0.0018. Entropy-production-like path asymmetry was \((p-q)\ln(p/q)=0.38219\) nats per transition in both forward and backward cases. This is **not** a measurement of energy in joules or consciousness.
- Shuffling sequence order suppressed the mean directional signal; coarse-grained measurements can hide a relevant state variable. But a sufficiently complete present state can encode the relevant history.

## 3. Information, causality, and the process/property question

For \(M,N\) independent fair bits and \(Y=M\oplus N\oplus\varepsilon\), \(\varepsilon\sim\mathrm{Bernoulli}(0.1)\), the exact information quantities are \(I(Y;M)=I(Y;N)=0\) and \(I(Y;M,N)=1-h_2(0.1)=0.5310044064\) bits. This is information synergy, not a consciousness detector. A sum of binary inputs happens to preserve the same XOR in this example, so the order claim fails here.

Separately, a three-event permutation-parity task holds the unordered multiset fixed at {0,1,2} in **every** trial. Because all permutations are equally sampled, single event positions and the multiset do not predict the parity, while the ordered triple does. We tested 18 synthetic training groups and six independently generated synthetic test groups (320 trials per group). The UAD parity feature and a standard complete ordered feature gave the same held-out classification accuracy to four decimals.

A different causal counterexample showed that passive joint distributions can be identical under direct causation versus common-cause confounding; physically defined interventions differentiate the two models. An active self-monitor can causally influence later processing without establishing phenomenal consciousness. A subjective interpretation assigned to two physically indistinguishable models contributes no likelihood difference: their Bayes factor is 1 for every dataset allowed by the shared prediction model.

## 4. Adversarial controls and confounds

| Constructed challenge | Result | Meaning |
| --- | ---: | --- |
| XOR: present-state-only test | 47.95% | Near chance in toy data |
| XOR: unordered-sum test | 90.52% | Important counterexample: order not needed for XOR |
| XOR: UAD parity test | 90.52% | Encodes the relevant joint relationship |
| XOR: standard full joint model | 90.52% | UAD does not outperform complete conventional description |
| Three-event: one position | 51.09% | Approximately chance |
| Three-event: unordered multiset | 50.83% | Approximately chance |
| Three-event: UAD order parity | 89.90% | Temporal order is useful for this defined task |
| Three-event: complete conventional order | 89.90% | Same predictive information |
| Independently randomized outcome labels | 48.81% | Appropriate failure/null behavior |
| Participant-ID memorization, random trial split | 100% | Data leakage can manufacture apparent success |
| Same ID-only predictor, unseen balanced groups | 50% | Generalization failure |
| Constructed acquisition-time drift | 100% | An artifact can produce perfect spurious accuracy |

Held-out confidence bounds and all numerical values are stored in `phase39_results.json`. The group-bootstrap interval quantifies accuracy differences under *synthetic-group sampling*; it should never be reported as a clinical interval.

## 5. Biological and psychological evidence (independent studies)

**Bajwa et al. (2025), propofol repeated awakenings:** 20 people, 52 attempted awakenings; 24 positive experience reports, five negative reports, 23 inconclusive. The paper reported reduced EEG complexity during sedation relative to wakefulness but no clear within-sedation separation by dream report. Small negative-report counts, reporting reliability, and the distinction between wakefulness and felt experience prevent a universal conclusion. Full raw recordings are openly listed by OpenNeuro/NEMAR (on005620, approximately 77 GB mirrored dataset), **not downloaded or reanalyzed** in this report.

**COGITATE consortium (2025):** 256 participants; prospective adversarial predictions of global neuronal workspace theory and integrated-information theory; the observations supported some elements while challenging central predictions of both. We reviewed the published paper and data-availability documentation, **not** the raw participant data.

No available result directly validates a single molecular–neural mechanism as sufficient for subjective consciousness. The physical chemistry of neural signaling is established, but quantum interference in electrons or photons does not itself establish quantum coherence as a consciousness mechanism in brains.

## 6. Current UAD research representation

\[
\Xi^{\langle V\rangle}_{[t_0,t_1]}=\langle X,\mathcal{P},H,K,E,M,N,Q_{\mathrm{optional}},R,\chi_{?}\rangle.
\]

- \(X\): measured system state; \(\mathcal{P}\): physical process; \(H\): temporal history; \(K\): measured causal interactions; \(E\): energy measurements; \(M,N\): specified molecular and neural variables; \(Q\): physically justified quantum variables, if any; \(R\): report or clinical observation; \(\chi_?\): subjective experience, not numerically validated.
- \(\langle V\rangle\): verification metadata: physical definitions, source, intervention, data type, uncertainty and validation status.

This notation does not conjure an unknown latent physical quantity into existence. Every operational aspect must have a model and measurement. It is mathematically expressible using conventional structured state spaces/tensors.

## 7. What would falsify or substantially weaken the proposed consciousness mechanism?

1. A claimed candidate consistently appears in well-characterized unconscious processing, or is absent in reliably experienced conditions under a validated protocol.
2. Its predictive advantage disappears under independent participant validation, artifacts removed, strong full-history/state controls, and matched model capacity.
3. Its proposed causal role does not survive selective interventions, sham controls and alternative common-cause models.
4. Different quantum interpretations or physical realizations make identical available predictions about the claimed consciousness outcome. Quantum language alone then cannot discriminate the consciousness hypotheses.
5. No independently justified criterion links a mathematical index to phenomenal experience; mathematical consistency alone is insufficient.

## 8. Boundary and next empirical test

A real next step would be a registered analysis of actual EEG recordings with awareness/dream reports, beginning with independently held-out participants and within-state reports. The full-history and conventional tensor baselines should receive the same features, followed by time reversal, temporal shuffle, nuisance regressors, and genuine intervention data when available and ethically approved. No such new EEG analysis was performed in this phase. The multi-gigabyte dataset, no calibrated subjective ground truth, and lack of laboratory intervention access remain real constraints.

## Reproducibility

Run `python phase39_run.py` from Python with NumPy and Matplotlib installed. A fixed random seed (20261205) drives constructed-signal sampling. The program throws an exception if any declared check fails. Results include an exhaustive test log and generated charts. The test count represents repeated checks within defined toy models, **not independent empirical replications**.

## Primary reference sources

- Shalm et al., single-photon double-slit measurements (2014): https://doi.org/10.1038/srep04685
- Kincaid, McLelland & Zwolak, information and decoherence in two-path interference (2016): https://doi.org/10.1119/1.4943585
- Englert, visibility–distinguishability inequality (1996): https://doi.org/10.1103/PhysRevLett.77.2154
- Bach, Pope, Liou & Batelaan, electron double slit (2013): https://doi.org/10.1088/1367-2630/15/3/033018
- Bajwa et al., repeated awakening under propofol (2025): https://doi.org/10.1038/s41598-025-12695-z
- COGITATE consortium, adversarial test of IIT/GNWT (2025): https://doi.org/10.1038/s41586-025-08888-1

**Phase conclusion:** Quantum complementarity supports multiple operational descriptions of one system, temporal order can be strongly informative in some tasks, and causal interventions are indispensable for disambiguating mechanisms. These results do not establish consciousness as a quantum entity, a new fundamental field, or exclusively a property or a process. The combined UAD representation survives as a **research language with unvalidated experiential interpretation**, not as a confirmed consciousness law.