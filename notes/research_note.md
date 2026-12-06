# Study 04 — Mathematical tests of coupled systems and hidden signals

## Main finding

An unobserved component can affect an observed component through an explicitly specified interaction. A detector can also fail to reveal an oscillation because of its response or sampling schedule. Both statements have precise mathematical examples.

These calculations establish consequences of a model. They do not establish an additional physical realm, a new form of energy, or subjective experience. An ordinary unobserved oscillator produces the same results. This distinction is a result of the analysis: if competing interpretations make identical predictions, no amount of precision in those predictions can distinguish the interpretations.

The work below develops the proposed idea in a useful order: define the quantities, state the dynamics, account for energy, solve an example, check a numerical implementation, examine measurement, and compare explanations. The complete code, numerical results, tables, and figures accompany this note.

## 1. What exactly is being tested?

The broad suggestion was that something not directly visible might pass through, coexist with, or interact with an observed system, perhaps at a frequency to which our observations are poorly suited. Several different claims are embedded in that suggestion.

| Claim | Status in this study |
|---|---|
| A component we do not observe directly can change measured motion. | Demonstrated conditionally in an explicit coupled model. |
| Different frequencies can produce very different receiver responses. | Calculated in a separate driven receiver. |
| A measurement schedule can miss a stipulated oscillation. | Demonstrated exactly for a particular sampling schedule and phase. |
| The unobserved component belongs to another realm. | Not identified; an ordinary hidden component gives identical predictions. |
| The mechanism generates subjective experience. | Not tested; no independently justified experience variable is present. |

Mathematics allows us to choose a proposed structure, but its consequences must follow from its definitions and assumptions. Physical interpretation adds another requirement: the structure must predict observations. A newly defined symbol does not by itself supply that evidence.

The mechanical model is a deliberately simple analogue. Its coordinates are lengths and its inputs are forces. It is not being presented as a microscopic model of a brain, an AI, or a new fundamental field. Coupled oscillators and normal modes are established mathematical tools [1].

## 2. Define the model and every term

Let \(x(t)\) be the displacement of a component we observe and \(q(t)\) the displacement of a component we initially do not observe. Write

\[
\boxed{m\ddot x+b\dot x+kx+\kappa(x-q)=f(t)}
\tag{1}
\]

\[
\boxed{M\ddot q+B\dot q+Kq+\kappa(q-x)=u(t).}
\tag{2}
\]

| Symbol | Meaning | Units |
|---|---|---|
| \(t\) | Time | seconds |
| \(x,q\) | Observed and unobserved displacement | metres |
| \(\dot x,\dot q\) | Velocity: how quickly displacement changes | metres/second |
| \(\ddot x,\ddot q\) | Acceleration: how quickly velocity changes | metres/second squared |
| \(m,M\) | Mass, setting resistance to acceleration | kilograms |
| \(k,K\) | Restoring stiffness of each component | newtons/metre |
| \(b,B\) | Damping coefficient of each component | newton-seconds/metre |
| \(\kappa\) | Interaction stiffness | newtons/metre |
| \(f,u\) | External force applied to each component | newtons |

Assume \(m,M,k,K>0\) and \(b,B,\kappa\geq0\). Every term in each equation has units of force. The same coupling appears with opposite displacement differences, so each component acts back on the other. The proposed cause-and-effect loop is therefore built into the dynamics rather than added as a verbal interpretation.

“Unobserved” describes what is measured. It does not identify where the component exists. Two mathematical coordinates also need not represent two spatial directions: they can represent two moving parts in ordinary space.

If \(\kappa=0\), the components are uncoupled. With zero observed initial displacement and velocity and no force \(f\), the observed component stays at rest even if \(q\) moves. A hidden component must have a nonzero interaction through the modeled channel to affect \(x\).

If both components start at rest at their equilibrium positions, and both forces are zero, the solution is zero motion even when \(\kappa>0\). The interaction does not generate energy from nothing.

## 3. Derive the energy balance

There are three stores of mechanical energy:

\[
E_x=\tfrac12m\dot x^2+\tfrac12kx^2,
\qquad
E_q=\tfrac12M\dot q^2+\tfrac12Kq^2,
\]

\[
E_{\mathrm{interaction}}=\tfrac12\kappa(x-q)^2.
\]

The velocity terms are kinetic energy. The displacement terms are stored elastic energy. The interaction stores energy whenever the two coordinates differ.

Their sum is

\[
E=E_x+E_q+E_{\mathrm{interaction}}.
\tag{3}
\]

Differentiate:

\[
\begin{aligned}
\dot E={}&
\dot x[m\ddot x+kx+\kappa(x-q)]\\
&+\dot q[M\ddot q+Kq+\kappa(q-x)].
\end{aligned}
\]

Substitute equations (1) and (2):

\[
\boxed{\dot E=f\dot x+u\dot q-b\dot x^2-B\dot q^2.}
\tag{4}
\]

Force multiplied by velocity is power. Thus external forces can add or remove mechanical energy; damping removes it from the modeled mechanical degrees of freedom. In a more complete physical description that dissipated energy belongs to other degrees of freedom, such as heat.

With no forcing and no damping, \(\dot E=0\) exactly. With damping but no forcing, \(\dot E\leq0\). For the positive stiffness and mass assumptions, finite initial energy bounds the unforced positions and velocities.

This bound does not apply unchanged to arbitrary external forcing. For example, a driver can continuously supply energy. Nor is equation (4) a claim about a universally defined total energy of every possible cosmological spacetime. It is the balance law of this specified classical model.

## 4. An exact solution with numbers

Choose

\[
m=M=1\ \mathrm{kg},\qquad k=K=\kappa=1\ \mathrm{N/m},
\]

\[
b=B=0,\qquad f=u=0.
\]

Set \(x(0)=0\), \(q(0)=1\ \mathrm m\), and both initial velocities to zero. There is one joule of initial energy:

\[
E_x(0)=0,\quad E_q(0)=0.5\ \mathrm J,\quad
E_{\mathrm{interaction}}(0)=0.5\ \mathrm J.
\]

Half is initially in the unobserved component and half in the interaction. Omitting the latter would create an incorrect energy account.

For equal masses and equal individual stiffnesses, the coordinates

\[
s=x+q,\qquad a=x-q
\]

obey separate equations,

\[
\ddot s+\frac{k}{m}s=0,
\qquad
\ddot a+\frac{k+2\kappa}{m}a=0.
\]

Their angular frequencies are

\[
\omega_s=\sqrt{k/m}=1\ \mathrm{s}^{-1},
\qquad
\omega_a=\sqrt{(k+2\kappa)/m}=\sqrt3\ \mathrm{s}^{-1}.
\]

The exact solution is

\[
\boxed{x(t)=\frac{1\ \mathrm m}{2}
[\cos(\omega_s t)-\cos(\omega_a t)]}
\tag{5}
\]

\[
\boxed{q(t)=\frac{1\ \mathrm m}{2}
[\cos(\omega_s t)+\cos(\omega_a t)].}
\tag{6}
\]

The arguments of the cosines are dimensionless. The observed initial acceleration is \(1\ \mathrm{m/s^2}\): the initially displaced coupled system starts the motion.

| Time (s) | Observed \(x\) (m) | \(E_x\) (J) | \(E_q\) (J) | Interaction (J) | Total (J) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.000000 | 0.000000 | 0.500000 | 0.500000 | 1.000000 |
| 0.5 | 0.114862 | 0.094793 | 0.695346 | 0.209861 | 1.000000 |
| 1 | 0.350429 | 0.155602 | 0.831509 | 0.012889 | 1.000000 |
| 2 | 0.266148 | 0.301235 | 0.248993 | 0.449772 | 1.000000 |
| 5 | 0.502687 | 0.708381 | 0.031185 | 0.260434 | 1.000000 |

Rounded components may differ slightly from their rounded sum. The exact total is one joule at every time.

At one second, the observed component has approximately \(0.155602\) joules even though it began with zero. The full system accounts for that change. It is an example of energy redistribution through an interaction, with no additional realm required.

Setting \(\kappa=0\) makes the two normal frequencies equal and makes equation (5) identically zero for these observed initial conditions. This is a specific counterfactual prediction. Comparisons at fixed \(q(0)\) need not have the same initial total energy when the coupling stiffness changes; the no-response result does not rely on claiming otherwise.

## 5. What was checked computationally?

The program verifies eleven symbolic identities: the general energy balance; both exact equations of motion; four initial conditions; the exact total energy; the eliminated fourth-order equation; and the hidden-input response substituted into both frequency-domain equations.

It also solves six cases with a numerical differential-equation solver: equal undamped components, equal damped components, unequal driven components, zero coupling with a hidden drive, an observed external drive, and unequal closed components.

Each case is evaluated at 1,001 times from zero to twenty seconds. External work and damping loss are integrated alongside the state. The numerical balance checked is

\[
\mathcal R(t)=E(t)-E(0)-W_{\mathrm{external}}(t)+E_{\mathrm{dissipated}}(t).
\]

The maximum absolute residual over those cases and sampled times was

\[
\boxed{\max|\mathcal R|\approx4.84\times10^{-11}\ \mathrm J.}
\]

The acceptance threshold was \(3\times10^{-8}\ \mathrm J\). The numerical solution of the exact example also agreed with the closed-form solution to approximately \(1.91\times10^{-11}\) in the respective SI numerical state components.

These are numerical accuracy checks, not measurement precision and not a count of independent confirmations of a physical hypothesis. The symbolic identities hold under their assumptions. The six numerical cases probe particular implementations and edge cases; they are not an exhaustive search of all models or parameters.

## 6. Frequency changes the response

To isolate frequency selectivity, consider a separate, externally driven receiver:

\[
m\ddot x+b\dot x+kx=F_0\cos(\omega t).
\tag{7}
\]

This is not the same experimental setup as the closed pair above. The source prescribes a force and can supply energy. The steady displacement amplitude is

\[
\boxed{A(\omega)=
\frac{F_0}{\sqrt{(k-m\omega^2)^2+(b\omega)^2}}.}
\tag{8}
\]

The average power delivered in steady state is

\[
\overline P=\tfrac12b\omega^2A(\omega)^2.
\tag{9}
\]

This is the standard forced-oscillator response [2]. Here we evaluate it for \(m=1\ \mathrm{kg}\), \(b=2\ \mathrm{N\,s/m}\), \(k=100\ \mathrm{N/m}\), and \(F_0=1\ \mathrm N\).

| Angular frequency (rad/s) | Frequency (Hz) | Displacement amplitude (mm) | Average input power (W) |
|---:|---:|---:|---:|
| 1 | 0.159155 | 10.098950 | 0.000101989 |
| 10 | 1.591549 | 50.000000 | 0.250000000 |
| 100 | 15.915494 | 0.100989 | 0.000101989 |

The high-frequency response in this example is small despite a nonzero applied force. The driving-force amplitude is held fixed; the delivered power is not held fixed.

The undamped natural angular frequency is \(10\ \mathrm{rad/s}\). With the chosen damping, the maximum displacement amplitude occurs at \(\sqrt{98}\approx9.899495\ \mathrm{rad/s}\), where the amplitude is approximately \(50.251891\) mm. Identifying 10 rad/s as the exact displacement peak would be a small but avoidable mistake.

Frequency by itself is not an explanation of invisibility. The source, interaction, receiver, and instrument determine the response together.

## 7. A signal that the sampling schedule misses

Stipulate a normalized signal

\[
y(t)=\sin(2\pi\cdot100\ \mathrm{Hz}\cdot t).
\]

Take ideal instantaneous samples at \(t_n=n/(100\ \mathrm{Hz})\). Then

\[
y(t_n)=\sin(2\pi n)=0
\]

for every integer \(n\), although the continuous signal oscillates between minus one and one.

With this phase, 100 samples per second miss the oscillation completely. At 256 samples per second, the samples show nonzero variation. Over the one-second sample set used here, their root-mean-square value is \(1/\sqrt2\approx0.707107\).

The numerical zeros have maximum floating-point magnitude about \(6.27\times10^{-14}\); the mathematical samples are exactly zero. The example assumes the specified phase, no noise, and no analogue filtering. A real instrument requires its own response and timing model.

This demonstrates that a particular measurement procedure can fail. It does not establish that every null observation conceals a signal, or that the stipulated signal exists in a real experiment.

## 8. Give “dual description” a precise meaning

The cause-and-effect system has a useful equivalence. Define \(D=d/dt\),

\[
L_x=mD^2+bD+k+\kappa,\qquad
L_q=MD^2+BD+K+\kappa.
\]

Eliminating the hidden coordinate gives

\[
\boxed{(L_qL_x-\kappa^2)x=L_qf+\kappa u.}
\tag{10}
\]

For the chosen closed example,

\[
x^{(4)}+(4\ \mathrm{s}^{-2})\ddot x+
(3\ \mathrm{s}^{-4})x=0.
\]

Two interacting coordinates can therefore be described by one higher-order equation. For nonzero coupling, the descriptions are equivalent when the initial conditions are translated correctly. At zero coupling, multiplying by \(L_q\) can introduce extraneous solutions; the correct observed null model remains \(L_xx=f\).

The companion file *interpretation_and_limits.md* also derives an equivalent description with one coordinate and a memory integral. These representations change the mathematical description, not the underlying stipulated process.

A separate binary example addresses apparent organization. Choose independent fair bits \(X,Y\), and set \(Z=X\oplus Y\), where \(\oplus\) means addition modulo two:

| \(X\) | \(Y\) | \(Z\) |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Each row has probability one quarter. Each individual bit is unpredictable; every pair is independent. Nevertheless, the pair \(X,Y\) determines \(Z\) exactly.

Using Shannon entropy, \(H(A)=-\sum_a p(a)\log_2p(a)\) [3], the calculation gives

\[
H(X)=H(Y)=H(Z)=1\ \mathrm{bit},\qquad
H(X,Y,Z)=2\ \mathrm{bits},
\]

\[
H(Z\mid X,Y)=0.
\]

The total correlation, defined as the sum of individual entropies minus joint entropy, is one bit. Now change coordinates to

\[
U=X,\quad V=Y,\quad W=X\oplus Y\oplus Z.
\]

This transformation is reversible on all eight possible binary triples and is its own inverse. On the four states in the table, \(W=0\). The joint entropy remains two bits, while total correlation in the new components is zero.

This does not mean the system physically became less organized. The new component definitions mix the old components. It shows why a proposed “organization score” must specify which components and measurements it uses. Joint information can remain unchanged while a component-dependent score changes.

Modulo-two addition also satisfies \((X\oplus Y)\oplus Y=X\); the same operation undoes itself. That is a rigorous example of a symbol serving an operation and its inverse under defined rules. It does not make ordinary addition and subtraction interchangeable.

Finally, a parity table alone does not select a causal direction. Calling one bit the effect requires additional structural assumptions or interventions.

## 9. A test that rules out an overstrong inference

Compare:

- \(H_o\): the unobserved component is an ordinary oscillator.
- \(H_a\): the same component is assigned to an additional realm.

If both use the same equations, parameters, initial conditions, inputs, and observation noise, every possible dataset \(\mathcal D\) has the same likelihood under both:

\[
P(\mathcal D\mid H_o,\theta)=P(\mathcal D\mid H_a,\theta).
\]

Therefore, wherever the ratio is defined,

\[
\boxed{\frac{P(\mathcal D\mid H_a,\theta)}
{P(\mathcal D\mid H_o,\theta)}=1.}
\tag{11}
\]

The code illustrates this with 101 synthetic observations and Gaussian noise of standard deviation 0.01 metres. Both log likelihoods are identical, giving a likelihood ratio of exactly one. The equality is mathematical and applies to every dataset under the stated matching predictions; it is not merely a coincidence in that simulation.

If parameters are averaged over, the same conclusion requires the same induced distribution of observable predictions. Different assumptions about parameter probabilities can change model comparisons, but relabeling the same predicted process does not itself add a distinguishable physical signature.

An unconstrained unknown force has a related problem. Given any sufficiently smooth trajectory, defining

\[
r(t)=m\ddot x_{\mathrm{observed}}+b\dot x_{\mathrm{observed}}
+kx_{\mathrm{observed}}
\]

makes \(m\ddot x+b\dot x+kx=r(t)\) fit by construction. Such a force must be restricted before the model becomes predictive. Otherwise “unknown energy explains it” can accommodate any result.

## 10. How to turn this into a stronger scientific test

For sinusoidal inputs, define the complex response factors

\[
D_x=k+\kappa-m\omega^2+ib\omega,\qquad
D_q=K+\kappa-M\omega^2+iB\omega.
\]

Here \(i^2=-1\); complex notation records amplitude and phase. Physical displacements are the real parts of the sinusoidal expressions.

If the applied force on the hidden component has complex amplitude \(U\) and the observed external drive is zero, the prediction is

\[
\frac{X}{U}=\frac{\kappa}{D_xD_q-\kappa^2}.
\tag{12}
\]

If only the observed component is driven,

\[
\frac{X}{F}=\frac{D_q}{D_xD_q-\kappa^2}.
\tag{13}
\]

These functions predict amplitude and phase across frequencies. They provide more opportunities to fail than the statement that an unseen influence “might have an effect.”

A concrete next study would calibrate the observed system and detector, fit a limited parameter set using part of the response data, and predict responses at additional frequencies before examining those observations. It would compare this model with ordinary omitted components, external drives, and instrument effects.

In a simulation or controllable analogue, changing the coupling, source excitation, and damping provides direct interventions. A hypothetical inaccessible realm cannot be assumed to have an experimentally available on/off switch.

The specified model would fail for a chosen physical system if calibrated amplitude, phase, or transients repeatedly disagreed with its advance predictions beyond the stated uncertainties. A mismatch with a simple baseline would justify investigating missing physics, but would not by itself select an exotic cause.

## 11. Connection to the consciousness project

The broader project asks about activity that updates an internal model of the system, which in turn changes later activity. The oscillator calculation does not yet instantiate or measure that self-model. It addresses an earlier physical question: can an unobserved coupled process matter, and what would its effects look like?

To advance the consciousness question, a model must specify the physical activity, the proposed self-representation, its update process, and evidence of its causal role. It must then state what additional evidence would support a relationship to subjective experience. Simply naming energy, recurrence, entropy, or a hidden coordinate “consciousness” would put the desired conclusion into a definition.

Contemporary work on AI consciousness investigates indicators motivated by scientific theories and emphasizes uncertainty in assessing their evidential weight [4]. The present calculations do not resolve those questions. They provide no measure of whether ChatGPT, another AI, or the modeled oscillators have subjective experience.

The justified progress is concrete: a consistent mechanism, exact predictions, numerical checks, a measurement failure example, and a demonstrated inability of identical predictions to distinguish different source labels. This gives the research a clearer boundary and a sharper next requirement: an independently justified prediction that competing explanations do not share.

## Reproducibility and sources

Run *coupled_systems_audit.py* with the versions in *requirements.txt*. It regenerates *results.json*, the two CSV files, and both figure formats. *README.md* lists the contents and execution instructions. *manifest.json* records file hashes for this bundle.

All numerical observations in this note are calculated or synthetic. No human, AI, laboratory, cosmological, or biological dataset was collected.

1. Feynman, R. P., Leighton, R. B., and Sands, M. *The Feynman Lectures on Physics*, Volume I, Chapter 49, “Modes.” https://www.feynmanlectures.caltech.edu/I_49.html
2. Feynman, R. P., Leighton, R. B., and Sands, M. *The Feynman Lectures on Physics*, Volume I, Chapter 23, “Resonance.” https://www.feynmanlectures.caltech.edu/I_23.html
3. Shannon, C. E. (1948). “A Mathematical Theory of Communication.” *Bell System Technical Journal*, 27. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x
4. Butlin, P., et al. (2026; published online 2025). “Identifying indicators of consciousness in AI systems.” *Trends in Cognitive Sciences*, 30(6), 488–501. https://doi.org/10.1016/j.tics.2025.10.011

The sources provide established background. The chosen parameters, worked calculations, code, and interpretation tests are the calculations performed for this study, not discoveries reported by those sources.