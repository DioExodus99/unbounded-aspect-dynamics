# Phase 57 — What could an electrode tell us about energy, memory and the individual?

Joe Lewis proposed that a core may be tied to matter, that the electrode in a lucid-dream experiment offers a clue about the relevant interaction, and that a system could accumulate and lose energy or memory over time. This suggests three measurements with different units and meanings: energy in joules, a voltage trace over time, and the amount of information that trace carries about a particular memory.

## Could a person view their own memory?

There is already a limited demonstration. Lee and Kuhl trained a model on fMRI patterns while people looked at faces, then used activity recorded while a person held a face in working memory to reconstruct its appearance. Across their two experiments, the reconstruction from one cortical region resembled the remembered face more than the other face from that trial 54.3% of the time. Chance was 50%. That 4.3 percentage-point advantage measures which of two faces the reconstruction better resembled. It says nothing about the fraction of pixels or details recovered. In a separate study, electrodes recorded individual human neurons that became active during a film clip and again as the person spontaneously recalled it. Together these findings distinguish detecting content in neural activity, reconstructing a rough feature pattern, and replaying a private autobiographical episode. Only the first two were demonstrated here. [Face reconstructions, Figure 6](https://kuhllab.com/wp-content/uploads/2020/04/LeeKuhl2016.pdf) · [Single-neuron recordings during free recall](https://doi.org/10.1126/science.1164685)

Research on memory traces points to lasting changes in ensembles of cells and the strength of their connections. Signals recorded during recall can reveal something about the information those changes preserve. How much energy is present is a separate question from how the state is arranged. [Review of memory engrams](https://doi.org/10.1126/science.aaw4325)

**An exact example.** Give four identical capacitors one of four equally likely labels. For each label charge just its corresponding capacitor. Each complete arrangement stores 0.5 microjoule in our example. A reader given only the total energy has at most a 1-in-4 chance of naming the label. An ideal reader given the four individual voltages recovers it every time. This toy calculation shows how information can change at fixed energy. Neurons can encode far richer patterns.

A first test of a personal memory viewer would use a consented, recorded event with a feature assigned at random, such as which object appeared in a person's hand. Measure the participant's private recollection before showing any reconstruction. Score the decoded detail against both their recollection and the original record, including trials where the two disagree. Withhold those events during training, mask the answer from the decoder, compare with a cue-only baseline, and allow an uncertain output. A recognizably plausible picture can otherwise earn credit for a detail the recording never supplied.

## Can a cluster build up and lose energy?

An electrode is a physical conductor that exchanges charge with its surroundings. Energy is a property of the system, quantified in joules. In the body, metabolism makes chemical energy from nutrients available through ATP. Membrane pumps use ATP to maintain ion concentration differences. Ion movement through channels produces electrical signals. Electric eels offer a close biological analogue to the cluster proposal: specialized cells called electrocytes are arranged so their voltages add in series and parallel pathways can supply current. The arrangement helps determine the output; metabolism replenishes the gradients. [Cellular energy from food](https://www.ncbi.nlm.nih.gov/sites/books/NBK26882/) · [Ion gradients and pumps](https://www.ncbi.nlm.nih.gov/sites/books/NBK20385/) · [Electric-eel cell organization](https://www.nist.gov/news-events/news/2008/10/models-eel-cells-suggest-electrifying-possibilities)

For a calculation with an explicit energy source, take 100 identical ideal capacitors, each precharged to 0.1 V with capacitance 1 microfarad. The work of charging them supplied the energy. With matching polarities, the series arrangement gives 10 V and 0.01 microfarad. In parallel it gives 0.1 V and 100 microfarads. Both hold exactly **0.5 microjoule**, from $E=CV^2/2$. A meter reading 100 times the voltage would still be looking at the same total stored energy. These components model separated charge; the calculation does not assume laboratory electrodes or human cells are ideal capacitors. [Capacitor equations](https://openstax.org/books/university-physics-volume-2/pages/8-key-equations)

For a store that builds and leaks simultaneously, let $dE/dt=P_{in}-kE$. Illustratively, choose an energy half-life of ten minutes and a constant input giving a steady level of 0.5 microjoule. From empty, the store reaches 0.25 at ten minutes and 0.375 at twenty minutes. Turn the input off then and it falls to 0.1875 at thirty minutes. Build-up slows as loss catches up with input. The half-life and steady level were chosen to illustrate the arithmetic. A store emptying is different from the store degrading: to test capacity loss, recharge under the same conditions and measure the energy it can deliver. To test memory loss, measure recovery of the originally encoded detail.

## What the dream electrode actually measured

As the eye turns, its standing electrical potential changes the voltage difference measured by contacts on the surrounding skin. At the electrode interface, mobile ions in tissue couple electrically to electrons in the conductor. Material, placement and contact quality can alter the recorded voltage. In the infinity-sign experiment, the dreamer described tracking their thumb, and the eye electrodes recorded the associated movement. The study did not vary the recording contact to test whether it helped produce the experience. [Dream experiment](https://doi.org/10.1038/s41467-018-05547-0) · [Clinical electro-oculography standard](https://pmc.ncbi.nlm.nih.gov/articles/PMC5309273/) · [Electrode–skin interface, section 1.5](https://www.mdpi.com/2410-390X/10/2/26)

A different lab recorded the same waking eye movements electrically and on video in 19 people. Mean concordance was 0.89. Another group used short-wave infrared imaging through a closed eyelid, using the other, open eye as a reference in awake participants following targets. We recomputed the axis-specific offsets from the second study's source workbook. An optical channel can detect movement independently of an eye-voltage trace, with substantial error in this setup. Neither experiment tested whether switching eye sensors changes a lucid dream. [Simultaneous electrical and video recordings](https://doi.org/10.3389/fneur.2022.917413) · [Optical experiment, Figure 4](https://doi.org/10.1038/s43856-024-00572-1)

| Closed-eye gaze offset | Participants | Mean | Median |
|---|---:|---:|---:|
| Horizontal | 40 | 13.99° | 8.63° |
| Vertical | 40 | 8.89° | 7.36° |

## What would distinguish recording from feedback?

Consider a simulated coordinate of a figure eight. Let $u$ be its drive, $x$ its movement and $y$ the sensor output. Set $x=(1-b)u+by$ and $y=x+v$, with $v$ an offset introduced inside the simulated sensor. At zero offset, both a one-way reader ($b=0$) and a feedback system ($b=1/2$) produce exactly the same trace $x=y=u$ at every point. The observed shape alone cannot choose between them.

When $v$ changes by one normalized unit, the one-way reader gives movement and output changes of $(0,1)$, and the feedback model gives $(1,2)$. In the project's [dual numerical representation](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md), the encoded pairs are respectively $[0\mid2]$ and $[1\mid4]$. The movement requires an independent readout. These illustrative coefficients were chosen to demonstrate the distinction; none was fitted to a participant.

A human comparison could vary the recording material or use a matched dummy contact, keep independent sleep staging and optical recording constant, and compare both movement and the person's subsequent account. The closed-eye optics would first need validation for the intended dream task. Control for ordinary touch, expectation and changes in sleep. A changed trace with stable independent measures favors a recording effect. A reproducible change in the independent outcomes would motivate testing how the device influenced the person. Even a genuine feedback effect would leave open which physical processes are responsible for experience.

If the hypothesized property is present at every point of matter, its mere presence cannot specify why my memory belongs to me and yours belongs to you. The hypothesis gains a prediction when it says **which interactions bind particular parts into one point of view**. A recording electrode is a useful boundary case because it can carry information about an experience while the person and the sensor remain separately measurable. Related philosophical proposals encounter the combination problem when they treat the basic constituents as subjects of experience in their own right. [Philosophical background](https://plato.stanford.edu/entries/panpsychism/)

[Plan and energy extension](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/cd3b4ca31e05d609273686f2961367d15d298812/notes/PHASE_57_ELECTRODE_PLAN.md) · [Reproducer](../reproducibility/phase57_electrode_and_storage.py) · [Verified results](../results/phase57_electrode_and_storage.json)

The memory comparison was added following Joe's subsequent question. The human gaze calculation uses the 40 entries in each of sheets 4d and 4e, without matching unidentified rows across sheets. The remaining numerical models are illustrative. To reproduce with Python and openpyxl:

```bash
curl -fLsS https://pmc-oa-opendata.s3.amazonaws.com/PMC11303404.1/43856_2024_572_MOESM3_ESM.xlsx -o optical_source.xlsx
python3 reproducibility/phase57_electrode_and_storage.py optical_source.xlsx
```
