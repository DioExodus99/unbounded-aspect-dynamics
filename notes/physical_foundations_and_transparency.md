# Physical foundations, living organization, and transparency

## Research note 03 — prepared for Joe Lewis

### Scope

The clarified goal is to investigate physical constituents and processes, then ask how their organization could relate to experience. This note connects that goal to the earlier requests about biological growth, morality, transparency, and unknown physics.

The work completed here consists of a physical foundation map, two small physical calculations, a physical state-omission example, and five exact component audits. These are not one experimentally validated theory of consciousness. No human, brain, or deployed AI was measured.

## 1. What “every physical thing” requires

A physical calculation needs more than a name for an object. It needs a system boundary, state variables, governing equations, initial and boundary conditions, interactions with the environment, and a defined prediction. Those inputs may have to be measured. Writing a general equation does not supply their values.

The known foundations are incomplete. The Standard Model describes electromagnetic, weak, and strong interactions; gravity is treated separately. General relativity describes gravity through spacetime geometry. These frameworks are not a single experimentally established description of every physical regime. [1–3]

| Physical level | What belongs here | Relevant calculation |
| --- | --- | --- |
| Spacetime and gravitation | Locations, durations, geometry, gravitational conditions | Motion, elapsed time, gravitational effects |
| Elementary particles and fields | Quarks, leptons, gauge fields, the Higgs field | Interactions under specified quantum models |
| Composite matter | Protons, neutrons, nuclei, atoms, ions, molecules | Structure, charge distribution, bonding |
| Materials and chemistry | Proteins, water, membranes, circuits, chemical reactions | Reaction rates, currents, diffusion, mechanical changes |
| Living organization | Maintained gradients, metabolism, repair, bodily regulation | Material and energy flows, viability, responses |
| Neural and behavioral organization | Channel dynamics, synapses, networks, sensing, action | Electrical activity, learning, observable choices |
| Experiential interpretation | Claims about the presence and character of experience | Requires an independently justified connection to evidence |

The table groups descriptions; it is not an assertion that experience has been derived from the preceding rows.

Ordinary atoms contain electrons and nuclei, whose protons and neutrons contain quarks and gluons. The Standard Model's matter families include six quark types and six lepton types; the electromagnetic, weak, and strong interactions have corresponding gauge bosons. The Higgs field is another part of the framework. [1,2]

Energy is a quantity associated with physical states and interactions. An energy value does not uniquely specify the physical configuration. Equal total energies can belong to very different arrangements. A variable called “consciousness energy” would need a measurement, units, dynamics, and distinct predictions before it could perform explanatory work.

## 2. A calculation from physical constants to a membrane voltage

The following calculation uses established electrochemical equilibrium assumptions. Its numerical inputs are stipulated examples.

For one ion species, write electrochemical potential per particle as:

$$
\widetilde\mu=\mu^0+k_BT\ln a+ze\phi.
$$

Here a is dimensionless activity, z is signed charge number, e is elementary charge, phi is electrical potential, T is temperature, and k_B is Boltzmann's constant. Assume the same standard chemical potential on both sides of the membrane.

At equilibrium the electrochemical potentials agree:

$$
\widetilde\mu_{\mathrm{in}}=\widetilde\mu_{\mathrm{out}}.
$$

Defining membrane voltage as inside minus outside gives:

$$
V_{\mathrm{eq}}=\frac{k_BT}{ze}\ln\left(\frac{a_{\mathrm{out}}}{a_{\mathrm{in}}}\right).
$$

This is the Nernst relation in per-particle units. A concentration ratio replaces the activity ratio only under an appropriate ideal approximation. This one-ion equilibrium is not a complete description of a living membrane carrying several ionic currents.

Using the exact SI defining constants [4]:

$$
e=1.602176634\times10^{-19}\ \mathrm C,
\qquad
k_B=1.380649\times10^{-23}\ \mathrm{J/K},
$$

choose T = 310 K, z = +1, and an outside-to-inside activity ratio of 10. Then:

$$
\frac{k_BT}{e}=0.02671373311265\ldots\ \mathrm V,
$$

$$
V_{\mathrm{eq}}=0.02671373311265\ldots\times\ln 10
=0.06151064364341\ldots\ \mathrm V.
$$

The result is approximately **+61.51 millivolts**, inside relative to outside. Reversing the activity ratio to 1/10 reverses the sign.

The calculation connects charge, temperature, chemical activity, and voltage. It does not calculate perception, emotion, or consciousness.

### A separate energy calculation

For a stipulated potential difference of 0.070 V, the magnitude of the electrical potential-energy difference of one elementary charge is:

$$
|\Delta U|=e|\Delta V|=1.1215236438\times10^{-20}\ \mathrm J.
$$

At 310 K:

$$
k_BT=4.2800119\times10^{-21}\ \mathrm J,
\qquad
\frac{e|\Delta V|}{k_BT}=2.6203750597\ldots.
$$

This compares one electrical contribution with a thermal energy scale. It is not the energy cost of an entire nerve impulse. Chemical activity also contributes to electrochemical energy. Neither number is a proposed consciousness threshold.

Both calculations were executed with 70-digit Decimal arithmetic. Exact constants do not make hypothetical temperature and voltage inputs measured facts.

## 3. From voltage to neural activity: retain the necessary physical state

Hodgkin and Huxley developed a quantitative model of nerve excitation from measured membrane currents. Their work demonstrates that useful biophysical prediction can be achieved without explicitly simulating every atom. It does not establish that microscopic detail is irrelevant to every question. [5]

A compact current-balance form is:

$$
C_m\frac{dV}{dt}=I_{\mathrm{ext}}-\sum_i g_i(V-E_i).
$$

Here C_m is membrane capacitance per area; I_ext is applied current per area; g_i is conductance per area; and E_i is the reversal potential for a modeled current. Conductances may change with voltage, time, channel state, and other specified mechanisms.

### An exact omission counterexample

In a deliberately simple passive membrane example, set:

- V = -0.065 V;
- E = -0.090 V;
- C_m = 0.01 F/m²;
- applied current = 0.

If g = 0.1 S/m², then dV/dt = -0.25 V/s. If g = 0.2 S/m², then dV/dt = -0.5 V/s.

The current voltage is identical, but its next change differs because conductance differs. The parameters are illustrative, not measured data from a person.

This explains why “record the voltage” may be insufficient. More physical detail earns inclusion when it changes a prediction relevant to the question.

### Reduced descriptions can omit memory

Let the complete state be X and a measured summary be z = Pi(X). Different X values may share the same z while evolving differently. Our finite counterexample uses:

| Complete state | Visible value | Next complete state | Next visible value |
| --- | --- | --- | --- |
| A | 0 | A | 0 |
| B | 0 | C | 1 |
| C | 1 | B | 0 |

There is no deterministic next-value rule based only on the current visible value that reproduces all three rows. Additional state, history, or a properly specified probability model is required. This is a mathematical example, not a new physical law. The broader possibility of memory in reduced macroscopic dynamics also appears in Zwanzig's projection treatment. [6]

## 4. Why a literal calculation of all physical details is not presently available

The obstacles are separate:

1. We do not have the complete microscopic state or the necessary environmental inputs.
2. We do not have a confirmed final theory covering all physical regimes.
3. A detailed representation can be computationally prohibitive.
4. A successful physical prediction still needs a justified interpretation when the target is experience.

For a direct representation of a pure state of 100 two-level quantum components, the vector has:

$$
2^{100}=1{,}267{,}650{,}600{,}228{,}229{,}401{,}496{,}703{,}205{,}376
$$

complex amplitudes. At an assumed 16 bytes per amplitude, the array requires approximately 2.02824 × 10³¹ bytes.

This is the cost of one uncompressed representation. Structured states can sometimes be represented compactly. The example is not a universal simulation lower bound, a claim that brains perform coherent quantum computation, or a resource estimate for a brain.

Our research should therefore connect descriptions at different scales, test the adequacy of each reduction, and introduce additional physical detail where there is a reason to expect it matters.

## 5. Biological growth: physical maintenance and learning are different additions

A body has physical conditions that can fail: gradients dissipate, resources are consumed, and structures change. A numerical cost can summarize selected consequences, but it is not the physical body itself.

Livneh and colleagues distinguished current physiological condition, motivational manipulation, and cue-evoked predictions in mouse insular activity. Their findings motivate keeping actual condition, its estimate, and predicted future condition separate. They do not establish that an artificial counterpart would feel hunger. [7]

A useful notation is:

$$
\mathsf B_t=(b_t,\widehat b_t),
$$

with actual condition b_t and the system's estimate of that condition, b-hat_t. This gives the earlier dual-symbol idea an explicit representational role. The pair is ordinary mathematics; a second symbol meaning does not supply an additional empirical fact. Actual condition may itself be only imperfectly measured.

Development also has distinct meanings:

- Fast state changes within an existing mechanism.
- Learning that changes the mechanism's parameters.
- Physical maturation or growth that changes structure and capabilities.
- Evolution across generations.

One should not be substituted for another without evidence. Infant experiments have examined age-related changes in proposed neural markers of perceptual access, but these markers do not establish an exact beginning of subjective experience. [8]

### Exact learning example

Suppose the unknown accuracy theta of a symmetric binary sensor has a Beta(1,1) prior. Supply eight correct and two incorrect calibration trials with independently known ground truth. Then:

$$
\theta\mid D\sim\mathrm{Beta}(9,3),
\qquad
\mathbb E[\theta\mid D]=\frac{9}{12}=\frac34.
$$

For a fresh positive reading and a threat prior of 1/2, the posterior threat probability becomes 3/4. Without those calibration data, the symmetric prior gives 1/2.

This is parameter learning from labeled evidence. It is not biological growth, and the ground-truth labels cannot be supplied by simply rereading unlabeled cues.

### A first failure in a naive bodily objective

If reward is defined solely by reduction in a declared deviation D:

$$
r_t=D_t-D_{t+1},
$$

then its undiscounted sum is:

$$
\sum_{t=0}^{T-1}r_t=D_0-D_T.
$$

It ignores the intermediate path when endpoints agree. Our two deviation paths, (0,1,0) and (0,3,0), both score zero net reduction. Holding each sampled value for a unit interval gives cumulative deviation exposures of 1 and 3.

Including duration yields:

$$
J=\sum_t D_t\Delta t,
$$

or an integral in continuous time. These are declared deviation units, not measured pain or damage. This counterexample concerns an undiscounted proposed rule, not all homeostatic learning models; existing work explicitly treats discounting and physiological objectives. [9]

## 6. Morality: model whose outcomes influence choices

Physical accounts can investigate how moral judgments arise and change. The ethical justification of a judgment requires additional normative premises.

Separate personal consequences, others' predicted consequences, and expected social approval or punishment. Crockett and colleagues modeled self/other harm tradeoffs, while Young and colleagues experimentally changed the contribution of represented intentions to moral judgments. Neither study supplies a consciousness test based on moral goodness. [10,11]

Our exact illustrative choice is:

- Action A costs the actor zero and imposes four declared cost units on another.
- Action B costs the actor one and prevents the other's cost.
- The model weights the other's cost by w; there are no reputation or punishment terms.

Then:

$$
L(A)=4w,\qquad L(B)=1.
$$

Action B is strictly preferred when w > 1/4, and the actions tie at w = 1/4.

This computes the stated decision rule. It does not prove compassion, moral correctness, or consciousness. A test should separately vary another's predicted welfare and the prospect of reward or punishment to distinguish the mechanisms.

Moral agency, moral consideration, and subjective experience should not be collapsed into one score. Neither good behavior nor unusual moral judgment settles experiential status.

## 7. Transparency: make the relevant process accessible and checkable

Transparency here means accessibility, understandability, and the ability to check a description against the process. It does not mean optical transparency.

Four questions remain separate:

| Property | Test |
| --- | --- |
| External access | Can an investigator recover a specified state from the available record? |
| Internal access | Can a designated self-monitor recover that state or its uncertainty? |
| Causal use | Does changing the self-monitor alter subsequent behavior as predicted? |
| Explanatory faithfulness | Do stated reasons correctly predict the effects of changing their claimed causes? |

A public state log does not imply that the system uses a self-model. A faithful account of an incorrect belief can also be transparent: accuracy about the world and accuracy about one's processing are different questions.

Human research has found dissociations between task performance and the accuracy of confidence judgments. This supports testing self-evaluation separately from task success. [12]

### Exact causal transparency counterexample

Let X be a fair bit, Y normally copy X, and action A be wired directly to X. An explanation predicts A = Y.

In ordinary operation, that explanation predicts every action correctly. Independently overriding the registers yields:

| X | Y | Actual A = X | Explanation predicts A = Y | Correct? |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | Yes |
| 0 | 1 | 0 | 1 | No |
| 1 | 0 | 1 | 0 | No |
| 1 | 1 | 1 | 1 | Yes |

Accuracy is 100% on the ordinary cases and 50% under the four equally weighted interventions. Overriding the registers deliberately breaks the ordinary copying relationship. The intervention must be physically or computationally feasible in the target system.

The explanation must commit to predictions before the test. Fluent wording alone is inadequate; published language-model experiments have also found explanations that omit influencing prompt features. [13]

### A checkable account of the earlier decision model

Keep the earlier threat probability 4/5, threat loss 10, protection cost 2, sensor accuracy 9/10, and maximum of two observations.

| Observation cost | Lowest loss if the first action must observe | Immediate protection | Optimal first action |
| --- | --- | --- | --- |
| 1/5 = 0.20 | 249/125 = 1.992 | 2 | Observe |
| 21/100 = 0.21 | 10023/5000 = 2.0046 | 2 | Protect |
| 13/63 | 2 | 2 | Tie; declared tie rule selects protect |

The audit compares posterior-based recursion with all 38 allowed deterministic policy trees at horizon two for each cost. The methods agree on values and root-action ties.

A transparent account can state the assumptions, the alternative losses, and the prediction that increasing the observation cost from 0.20 to 0.21 changes the decision. The calculation is an audit of an explicit algorithm, not a measurement of an existing AI's internal reasoning.

## 8. Unknown physics remains a distinct research branch

Dark matter and the physical explanation of accelerated cosmic expansion remain open problems. Their existence does not establish a connection to consciousness. [14,15]

Specific quantum proposals can be investigated: Fisher proposed a nuclear-spin mechanism, while later simulations challenged the persistence of particular proposed entangled states. These are proposals and conditional physical analyses, not demonstrations that the mechanism produces experience. A quantum contribution to biology would also not automatically be a new fundamental law. [16,17]

Any additional physical mechanism should specify:

1. The proposed physical entity or variable.
2. Its interactions with known matter.
3. A quantitative prediction different from an existing model's prediction.
4. A feasible observation or intervention that distinguishes the alternatives.
5. A result that would count against the proposal.

Our current calculations have not identified a measured anomaly requiring new physics. The experiential interpretation remains an additional scientific and philosophical problem.

## 9. Revised research objective

Investigate how specified physical systems maintain themselves, learn their own and their environment's dynamics, represent other agents, and expose reliable information about their processing. Determine which additional physical details improve predeclared predictions.

Keep four levels of support explicit:

| Status | Example |
| --- | --- |
| Established framework used within its domain | Electrochemical equilibrium, current balance, SI units |
| Empirical finding in a stated experiment | A measured neural response or behavioral intervention |
| Mathematical consequence of our assumptions | The register counterexample, the cost threshold, the calibration update |
| Open hypothesis | Whether a particular physical organization is sufficient for felt experience |

For the next integrated model, define the physical target, measurable inputs, output of interest, competing simpler models, and intervention protocol before claiming a success. Include a new variable when it improves the stated explanation or prediction; retain uncertainty where the evidence does not select a model.

The central question is not answered by counting constituents alone: **which physical organization and dynamics are relevant to experience, and what evidence would discriminate that claim?**

## 10. Reproducibility

The accompanying archive contains:

- physical_calculations.py and physical_results.json;
- foundations_audit.py and foundations_results.json;
- this editable research note;
- a README and a SHA-256 manifest.

Both scripts use Python's standard library. Run them directly with Python 3.10 or later. The component audit uses exact Fraction arithmetic. The physical calculations use Decimal arithmetic with 70-digit precision for logarithms and ratios. Explicit failed-check exceptions remain active under Python optimization.

No result should be described as a complete microscopic simulation, a validated emotion equation, or a proof of consciousness.

## Sources

1. CERN. The Standard Model. https://home.cern/science/physics/standard-model/
2. U.S. Department of Energy. DOE Explains...The Standard Model of Particle Physics. https://www.energy.gov/science/doe-explainsthe-standard-model-particle-physics
3. Einstein Online, Max Planck Institute for Gravitational Physics. Einstein's geometric gravity. https://www.einstein-online.info/en/GeomGravity/
4. NIST. Special Publication 330, Section 2: SI defining constants. https://www.nist.gov/pml/special-publication-330/sp-330-section-2
5. Hodgkin, A. L., and Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. https://doi.org/10.1113/jphysiol.1952.sp004764
6. Zwanzig, R. (1961). Memory Effects in Irreversible Thermodynamics. https://doi.org/10.1103/PhysRev.124.983
7. Livneh, Y., et al. (2020). Estimation of Current and Future Physiological States in Insular Cortex. https://pmc.ncbi.nlm.nih.gov/articles/PMC7083695/
8. Kouider, S., et al. (2013). A Neural Marker of Perceptual Consciousness in Infants. https://doi.org/10.1126/science.1232509
9. Keramati, M., and Gutkin, B. (2014). Homeostatic reinforcement learning for integrating reward collection and physiological stability. https://doi.org/10.7554/eLife.04811
10. Crockett, M. J., et al. (2014). Harm to others outweighs harm to self in moral decision making. https://pmc.ncbi.nlm.nih.gov/articles/PMC4260587/
11. Young, L., et al. (2010). Disruption of the right temporoparietal junction with transcranial magnetic stimulation reduces the role of beliefs in moral judgments. https://doi.org/10.1073/pnas.0914826107
12. Fleming, S. M., et al. (2014). Domain-specific impairment in metacognitive accuracy following anterior prefrontal lesions. https://doi.org/10.1093/brain/awu221
13. Turpin, M., et al. (2023). Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting. https://arxiv.org/abs/2305.04388
14. NASA Science. Dark Matter. https://science.nasa.gov/dark-matter/
15. NASA Science. Dark Energy. https://science.nasa.gov/dark-energy/
16. Fisher, M. P. A. (2015). Quantum cognition: The possibility of processing with nuclear spins in the brain. https://doi.org/10.1016/j.aop.2015.08.020
17. Agarwal, S., et al. (2023). The Biological Qubit: Calcium Phosphate Dimers, Not Trimers. https://doi.org/10.1021/acs.jpclett.2c03945