# Adversarial Study 02

Prepared for Joe Lewis | 03 December 2026


## What survives attempts to break the model

Prepared for Joe Lewis. This study follows the instruction to challenge the current proposal, use each failure to refine it, and continue until the next progress requires evidence not supplied by the model.

> Result: several proposed extensions fail under exact counterexamples. Repairs produce better evidence handling, time calibration, causal tests, and a finite-horizon decision model. They do not establish a human emotion mechanism or subjective experience.


### The strongest completed revision

A rule that requests information whenever a fear-labeled variable is large can purchase useless observations. A one-step value-of-information repair also fails when a useful sequence of observations is available. A finite-horizon decision calculation resolves both problems within a specified task.

| At threat probability 0.8 | Expected loss |
| --- | --- |
| Act immediately: protect | 2 |
| Take exactly one observation, then act | 2.2 |
| Use the best adaptive policy with at most two observations | 1.992 |

The gain of 0.008 in the last row is exact. It is small, but it is sufficient to refute the claim that one-step evaluation always gives the best observation policy.


### What this report is

A reproducible adversarial analysis of constructed mathematical systems. Twelve challenges include confirmed failures, scope limits, and problems that remain empirically unidentified. No human, brain, or existing AI was measured. All losses and example probabilities are explicit assumptions.

The archive contains the calculation source, structured results, this report, and its editable Markdown version. Mathematical checks cover the stated finite cases and identities, not every possible model or environment.


## 1. Freeze the proposal before challenging it

The starting example used a threat belief q, normalized severity h, perceived control c, and attributed blame b. A Bayesian update supplied q from assumed sensor probabilities.


$$
d_F=qh(1-c/2),\qquad d_A=qhb
$$


$$
e_{i,t}=(1-\lambda_i)e_{i,t-1}+\lambda_i d_{i,t}
$$


$$
\mathrm{request\ information}\quad\mathrm{if}\quad e_F>1/4
$$

The worked trajectory fixed h=3/4, c=1/4, b=1/10, both update rates at 1/2, and both response states initially at zero. A cue moved q from 1/2 to 4/5. The responses became e_F=21/80 and e_A=3/100.


### How an equation can be challenged

| Claim | Appropriate test |
| --- | --- |
| An equation defines a toy system. | Check consistency and consequences; a definition alone does not claim that nature follows it. |
| The system has a claimed functional property. | Construct a permitted case in which that property fails. |
| The system models human emotion. | Compare specified predictions with suitable observations and interventions. |
| The system establishes felt experience. | Identify an independently justified connection to evidence; functional labels alone do not supply one. |

> The campaign preserves valid qualified results. A counterexample to a broader claim does not retroactively invalidate a theorem proved only for constant inputs or a static hidden condition.

Revision rule: make the smallest change that addresses the identified failure, then test the new claim. Adding parameters is not automatically an improvement; removing an unnecessary variable can be the appropriate revision.


## 2. Two labels did not establish two mechanisms


### Challenges 1 and 2: redundancy and unused state

With the fixed parameters and equal decay rates, both named responses are proportional to the same filtered threat estimate x.


$$
e_{F,t}=\frac{21}{32}x_t,\qquad e_{A,t}=\frac{3}{40}x_t,\qquad e_{A,t}=\frac{4}{35}e_{F,t}
$$

The recurrence preserves this relation from zero initial states. The original information-request rule also uses only e_F. Thus the example neither demonstrates independent response dynamics nor a downstream role for its anger-labeled coordinate.


### A conditional repair for testing separate channels

If the intended task contains independently defined expected loss r and task obstruction g, introduce persistent states x and y, each driven by its own measured input. Their interpretation remains functional.


$$
x^+=\frac{1}{2}x+\frac{1}{2}r,\qquad y^+=\frac{1}{2}y+\frac{1}{2}g
$$

| Input (r,g), from zero states | Next state (x,y) |
| --- | --- |
| (0,0) | (0,0) |
| (1,0) | (1/2,0) |
| (0,1) | (0,1/2) |
| (1,1) | (1/2,1/2) |

The input-to-state Jacobian is (1/2)I, with determinant 1/4. This supplies two independent local directions in the stated linear representation. A readout that sees only x still misses y; one that sees only x+y still misses their difference when their decay rates agree.

> Use separate downstream consequences if two channels are claimed. This construction establishes independent state directions under its stated inputs. It does not prove that the channels are human emotions. For the later binary decision task, these extra states are unnecessary and are omitted.


## 3. Evidence must respect its source and time


### Challenge 3: reading the same evidence repeatedly

From a prior of 1/2, one cue with likelihood ratio 4 produces q=4/5. Incorrectly treating ten copies of that same record as independent observations gives:


$$
q_{\mathrm{naive}}=\frac{4^{10}}{1+4^{10}}=\frac{1048576}{1048577}\approx0.9999990463
$$

The correct posterior remains 4/5 when the later records are deterministic copies of an observation already known. Truly independent repeated readings with the same value are a different experiment.

Repair: condition the observation likelihood on the history. Exact duplicate detection handles copied records; correlated sources require an explicit dependence model. New message identifiers do not guarantee new evidence.


### Challenge 4: the world changes while the model stays static

Let alpha be the probability a threat appears between observations and beta the probability it disappears. Predict the next condition before incorporating the next sensor result:


$$
q^-_t=\alpha(1-q_{t-1})+(1-\beta)q_{t-1}
$$

With alpha=beta=1/10 and q=4/5, the predicted probability is 37/50=0.74. An uninformative observation leaves it there. The static model would incorrectly retain 0.8 if used for this changing environment.

> Repair: specify state transitions and then correct with evidence. If an observed event has zero probability under every allowed state, report model incompatibility. Silently clipping probabilities would conceal a failed assumption.

This predict-correct architecture is established hidden-state estimation and decision mathematics. The audit independently compares filtering with enumeration of hidden-state paths. [1,2]


## 4. Persistence needs an actual time scale


### Challenge 5: changing the numerical clock changes memory

Under zero drive, start at e=1 and retain half the state at every update. One update in a second gives 1/2. Ten updates in that same second give 1/1024 if the coefficient is not changed. The original model specified steps, so applying it to physical durations requires this additional choice.


### Repair: an explicit time constant


$$
\lambda(\Delta t)=1-e^{-\Delta t/\tau},\qquad\tau>0
$$


$$
e(t+\Delta t)=d+[e(t)-d]e^{-\Delta t/\tau}
$$

For a drive d held constant during the interval, this is the exact solution of tau times de/dt = d-e. A one-second half-life corresponds to tau=1/ln(2). One full step or ten one-tenth-second substeps both then retain one half.


$$
F_{s}(F_t(e))=F_{s+t}(e)
$$

Proof: substitute the first update into the second and combine exp(-t/tau)exp(-s/tau)=exp(-(s+t)/tau). The audit checks the identity symbolically.


### What remains valid

Each update is a convex combination of the old state and the drive, so [0,1] is preserved when both lie in that interval. For constant drive and fixed step size, e_t=d+(1-lambda)^t(e_0-d), which approaches d for 0<lambda<=1.

> This fixes subdivision of the same constant-drive interval. It does not say that changing actual sensing or decision frequency leaves behavior unchanged. A biological time constant would still require measurement.


## 5. A stable component can enter a cycling loop


### Challenge 6: boundedness is weaker than unique convergence

Let the drive respond to the current state: d(e)=clip(2e-1/2,0,1), with update fraction 1/2. All states remain in [0,1], but there are equilibria at 0, 1/2, and 1. Near 1/2 the complete update has slope 3/2, so the middle equilibrium is unstable.


$$
0.49\mapsto0.485,\qquad0.51\mapsto0.515
$$


### Challenge 7: the threshold can produce a perpetual cycle


$$
u_t=\mathbf{1}[e_t>1/4],\quad d_t=\frac{1}{2}(1-u_t),\quad e_{t+1}=\frac{1}{2}e_t+\frac{1}{2}d_t
$$


$$
\frac{1}{6}\longrightarrow\frac{1}{3}\longrightarrow\frac{1}{6}\longrightarrow\cdots
$$

At 1/6, the action is off and the drive is 1/2, producing 1/3. At 1/3, the action is on and the drive is zero, returning to 1/6. This is a specified feedback extension, not a claim that the earlier reassuring-cue trajectory oscillates.


### Repair the claim and analyze the whole map


$$
\left|1-\lambda+\lambda d'(e^*)\right|<1
$$

This is a sufficient local stability condition for a differentiable scalar feedback map. A sufficient global condition is that d have Lipschitz constant L<1; the full update then contracts by at most (1-lambda)+lambda L.

Hysteresis can prevent small noise-only switching: an on/off threshold gap greater than twice the noise bound prevents both switches around a fixed underlying state. It does not generally eliminate genuine feedback cycles.

> Revision: retain only the stability claim supported by the complete model. A finite observation budget later guarantees that the decision example terminates; it does not prove that all continuous feedback systems converge.


## 6. Threat intensity did not measure information value


### Challenge 8: the old policy can buy useless observations

At q=4/5, the old response remains above its request threshold. A sensor with identical likelihoods under threat and safety never changes q. With a positive cost per request, the policy can keep paying without obtaining decision-relevant information.


### Make the action objective explicit

Use a fixed binary threat T. Waiting has loss 10T; protection has loss 2 and eliminates the threat loss. A conditionally independent binary observation has accuracy 9/10 and costs 1/5. These are stipulated toy loss units.


$$
V_0(q)=\min(10q,2)
$$


$$
p_+=\frac{1+8q}{10},\quad q_+=\frac{9q}{1+8q},\quad q_-=\frac{q}{9-8q}
$$

| Current belief | Act now | Exactly one observation, then act | Old first-step request? |
| --- | --- | --- | --- |
| q=1/5 | 2 | 23/25 = 0.92 | No |
| q=4/5 | 2 | 11/5 = 2.2 | Yes |

At q=1/5, a positive result leads to protection and a negative result leads to waiting, lowering expected loss enough to justify sensing. At q=4/5, either result still leads to protection when no further tests are allowed, so the single observation only adds its cost.

> First repair: purchase an observation when the expected improvement in the subsequent decision exceeds its cost. Information can change a belief without changing the best action.

Value-of-information analysis is established decision theory, not a newly discovered consciousness equation. The numbers here are separately derived for the specified task. [3]


## 7. The first decision repair also failed


### Challenge 9: looking only one observation ahead

At q=4/5, one observation has no gross decision value. A one-step policy therefore stops. But two adaptive observations can improve the result.

Policy: observe; protect immediately after a positive result; after a negative result, observe once more and then choose the better terminal action.

The first positive result occurs with probability 37/50. A negative result occurs with probability 13/50 and leaves q=4/13. From there, the next positive and negative posteriors are 4/5 and 4/85.


$$
\mathrm{continuation\ cost}=\frac{1}{5}+\frac{9}{26}(2)+\frac{17}{26}\left(\frac{8}{17}\right)=\frac{6}{5}
$$


$$
\mathrm{total\ cost}=\frac{1}{5}+\frac{37}{50}(2)+\frac{13}{50}\left(\frac{6}{5}\right)=\frac{249}{125}=1.992
$$

This beats the immediate cost of 2 by 1/125=0.008. The failure of the one-step repair is exact, even though the advantage is small.


### Second repair: plan over the allowed observation budget


$$
V_{n+1}(q)=\min\{10q,\ 2,\ \frac{1}{5}+p_+V_n(q_+)+(1-p_+)V_n(q_-)\}
$$

| Prior | No tests | At most one | At most two | At most three |
| --- | --- | --- | --- | --- |
| 1/5 | 2 | 0.92 | 0.92 | 0.8748 |
| 4/5 | 2 | 2 | 1.992 | 1.992 |

> The planning horizon is part of the problem specification. The revised answer is optimal only for the given actions, likelihoods, losses, hidden-state assumptions, and finite budget.


## 8. Four failures, shown directly

![Calculated counterexamples](adversarial_model_results.png)

Panel A uses threat loss 10, protection cost 2, observation cost 0.2, and sensor accuracy 0.9. More permitted observations never worsen the best achievable expected loss because they can be declined.

Panel B distinguishes duplicates of one event from fresh independent observations. Panel C shows the exact two-cycle in the stated action-feedback extension. Panel D keeps the physical interval and constant drive fixed while changing only its numerical subdivision.

> These figures show consequences and failures in constructed systems. They are not measurements of emotional intensity, confidence calibration in a deployed AI, or subjective experience.


## 9. What survives the decision audit


### A general finite-horizon rule

For a binary hidden state, define each terminal action's losses in the safe and threat states. For each sensor define its state-conditional observations and acquisition cost. Maintain the posterior and select the action minimizing remaining expected loss.


$$
V_n(q)=\min\left\{\min_a L(a,q),\ \min_s\left[k_s+\sum_y p_s(y\mid q)V_{n-1}(q_{s,y})\right]\right\}
$$

The second term applies only when at least one observation remains. In the audited task there is one sensor. With world dynamics or action-dependent transitions, the posterior prediction must also include those transitions. [1,2]


### Proof of optimality within the finite task

At horizon zero, choose the lower terminal expected loss. For a longer horizon, every allowed deterministic policy either terminates now or observes and assigns a smaller policy to each possible result. By induction, replacing either continuation with its minimum-loss policy cannot increase cost. Taking the minimum over those options therefore covers every permitted policy.

The number of such policy trees satisfies N_0=2 and N_(n+1)=2+N_n squared: 2, 6, 38, and 1,446 at depths zero through three. The independent evaluator computes each tree's conditional safe/threat losses directly, without using Bayesian belief updates.


### Bounds and units


$$
2q\leq V_{n+1}(q)\leq V_n(q)\leq\min(10q,2)
$$

The lower bound is free perfect information for this example. Additional observation opportunities can be declined. Multiplying every loss and sensing cost by the same positive constant multiplies values but leaves the minimizing decisions unchanged.

> In this known static decision task, q is sufficient for planning. The old emotion-labeled filters add no decision-relevant information. Their removal is supported by the task, not a claim that emotion has no function in humans or other models.


## 10. Coupling can appear through a change of notation


### Challenge 10: apparent interaction is coordinate-dependent

Start with independent filters with decay coefficients 1/2 and 3/4. Let the new coordinates be the sum and difference of their old states.


$$
A=\mathrm{diag}(1/2,3/4),\quad B=\mathrm{diag}(1/2,1/4),\quad z'=Tz
$$

| Matrix | First row | Second row |
| --- | --- | --- |
| T | [1, 1] | [1, -1] |
| A' = T A T inverse | [5/8, -1/8] | [-1/8, 5/8] |

The transformed equations contain cross-terms even though the original state coordinates were independent. Transform the input map to B'=TB and the readout to C'=T inverse. The output remains exactly the same at every step.


$$
C'(A'Tz+B'u)=Az+Bu
$$

To compare interventions on the same implementation, translate them too. Adding delta to an old state coordinate means adding T delta to the new state vector. Holding an intervention's numerals fixed after changing its units would describe a different operation.


### What this does and does not establish

The audit checks both natural trajectories and translated interventions. Apparent coupling in arbitrary coordinates does not by itself establish new physical organization or experience. Physical component boundaries and intervention meanings can ground a causal description.

> This directly constrains the dual-symbol proposal: equivalent encodings preserve corresponding predictions. A second meaning or a new appearance of cross-coupling in the notation does not supply new empirical evidence.


## 11. Where further mathematics cannot select the meaning


### Challenge 11: sensor calibration is unidentified

Suppose a sensor is either accurate or systematically inverted, with equal prior probabilities. The threat itself also has prior 1/2. In one mode, a positive cue has probabilities 0.8 under threat and 0.2 under safety; the other mode reverses them.

For every cue history, exchange threat with safety and exchange the sensor mode. The likelihood and prior weight are unchanged. Summing over the two unknown modes therefore leaves the posterior probability of threat at 1/2. The audit checks all histories through length six using the joint model.

Assuming the sensor is the accurate one can yield high confidence; that assumption cannot be confirmed from these unanchored signals alone. Adding the unknown mode makes the uncertainty explicit. Calibration data or another identifying assumption is needed.


### Challenge 12: the experiential interpretation is unidentified

Consider two hypotheses with identical dynamics, observation rules, and predictions under every allowed intervention. Let them differ only in an assigned claim about felt experience. For every allowed dataset D and protocol pi:


$$
P(D\mid H_1,\pi)=P(D\mid H_2,\pi)
$$

The specified observations cannot discriminate those hypotheses. Where the likelihoods are positive, their likelihood ratio is one. This follows from the stipulated equality of predictions.

> This is a limit of the current model and evidence, not a proof that consciousness is scientifically inaccessible or impossible in machines. Progress needs a justified connection between the experiential claim and evidence that bears differently on competing explanations. [4]

Neither more arbitrary latent variables nor more repetitions of the same arithmetic create that connection. No string-theoretic or energy-based bridge has been derived in this study.


## 12. Verification record and stopping rule

All executed checks passed. The completed results.json contains the exact values, parameter grids, and identity checks. Counts remain separate: a symbolic identity, a policy evaluation, and a test configuration are different kinds of work.

| Audit | Executed checks |
| --- | --- |
| Decision planning | 2,816 exact Bellman/enumeration cases; 1,050,368 weighted policy evaluations; 20,134 Boolean checks including bounds, horizons, action ties, and loss scaling. |
| Evidence and feedback | 648 observation-history cases: 514 defined posterior comparisons and 134 explicitly impossible histories. Also 1,458 noise sequences and symbolic/time/feedback checks. |
| Causal channels | 14 named symbolic identities (33 scalar zero residuals); 5 rank checks; 3,072 trajectory paths; 126 sensor-calibration histories. See the JSON for overlapping scalar comparisons. |


### Claims that remain supported

The finite decision recurrence is optimal under its declared problem specification. The time-calibrated filter composes consistently for constant drives. The causal demonstrations distinguish independent inputs, observable outputs, and changes of coordinates. The counterexamples establish specific failures or scope limits.


### Claims withheld

No universal emotion equation, consciousness measure, human predictive accuracy, therapeutic effect, or new physical law was established. A passing finite audit does not establish correctness in every environment, nor does a conditional proof validate its assumptions empirically.

> The current stopping boundary is evidential: the remaining questions require calibrated observations, a specified target system and task, or an independently justified theory connecting organization to experience. This campaign does not claim to exhaust all possible mathematical counterexamples.

A useful next empirical study would freeze a specific prediction, compare with simpler and existing alternatives, estimate parameters on one dataset, test new observations, and examine targeted interventions. Merely expanding the model would not meet that standard.


## 13. Sources and reproducibility

The repairs use established estimation, control, and decision theory. The exact examples and counterexamples in this report are derived for the specified constructed models; the references do not validate them as human emotion or consciousness mechanisms.

[1] Poole, D. L., and Mackworth, A. K. Artificial Intelligence: Foundations of Computational Agents, 3rd ed., section 12.5.5. Beliefs, transitions, observations, and policies in partially observable decision processes.

https://www.cs.ubc.ca/~poole/aibook/3e/html/ArtInt3e.Ch12.S5.html

[2] Tedrake, R. Underactuated Robotics, Output Feedback. State estimation, observability, belief-state control, and the need to analyze estimator dynamics within feedback.

https://underactuated.csail.mit.edu/output_feedback.html

[3] University of California, Berkeley. CS 188: Value of Information. Comparing expected decision improvement with observation costs.

https://inst.eecs.berkeley.edu/~cs188/textbook/vpis/vpi.html

[4] Butlin, P., et al. Identifying indicators of consciousness in AI systems. Trends in Cognitive Sciences 30(6), 488-501 (2026; online 2025). Theory-dependent indicators and continuing uncertainty.

https://doi.org/10.1016/j.tics.2025.10.011


### Reproduce the computation

Install the versions recorded in requirements.txt, then run: python run_study.py. This executes three audit modules and writes results.json only after all finish. Run python build_report.py to recreate the report and figure. Assertions are intended to remain enabled; do not use python -O.

The report distinguishes proofs over the stated model family from finite implementation checks. SymPy simplifications and exact fractions are not proof-assistant certificates. Figure pixels and displayed decimals are for presentation; the numerical audit uses exact rational arithmetic where specified.

The code archive also contains README.md and a SHA-256 manifest for the delivered files. Runtime metadata may differ when the audit is repeated; the exact model results should agree.