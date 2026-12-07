# Phase 351 — What did the first artificial networks do, and what does a digital fly respond to?

Joe Lewis asked what early artificial neural networks and digital fruit flies can tell us about consciousness. They offer three different kinds of evidence. A circuit can implement a rule, a machine can learn from consequences, and a model based on an animal’s measured wiring can make predictions that researchers test in living animals.

## Which neural network came first?

| Milestone | What the network did |
|---|---|
| 1943 · Warren McCulloch and Walter Pitts | They described networks of idealized neurons that switched on or off according to their inputs. This showed how a network could perform logical operations. [Original paper](https://doi.org/10.1007/BF02478259) |
| 1951 · Marvin Minsky and Dean Edmonds | They built SNARC, an early physical neural-network learning machine. Reward could change the routes a simulated rat took in a maze. The maze and its outcomes were specified by the experimenter. [Minsky’s account](https://www.newyorker.com/magazine/1981/12/14/a-i) · [Maze tests in his dissertation, section 4/5.2.4](https://people.csail.mit.edu/brooks/idocs/Marvin_Minsky_PhD_Princeton_1953_1954.pdf#page=157) |
| 1954 · Belmont Farley and Wesley Clark | They published an early digital-computer simulation of self-organizing networks. This is a separate milestone for running an adaptive network in software. [Original paper](https://doi.org/10.1109/TIT.1954.1057468) |
| 1957–58 · Frank Rosenblatt | Rosenblatt developed the perceptron at the Cornell Aeronautical Laboratory in Buffalo. In a 1958 IBM 704 demonstration, it learned to distinguish cards marked on the left from cards marked on the right. [Smithsonian collection](https://americanhistory.si.edu/collections/object/nmah_334414) · [Cornell account](https://news.cornell.edu/stories/2019/09/professors-perceptron-paved-way-ai-60-years-too-soon) |

## The digital fly made a prediction that living flies could contradict

Shiu and colleagues built a spiking model using the adult fruit fly’s measured brain wiring and inferred chemical signaling. When they activated modeled sugar-sensing neurons, activity reached a motor neuron called MN9, which controls a segment of the fly’s feeding tube. They then asked which individual cell types in the feeding region could trigger that response. For each cell type they compared a simulated motor-neuron response with extension of the rostrum, part of the mouthparts, in living flies. [Study and Figure 2](https://doi.org/10.1038/s41586-024-07763-9) · [Authors’ model and notebooks](https://github.com/philshiu/Drosophila_brain_model)

| Model prediction at 50 Hz | Living flies showed extension | Living flies showed no extension |
|---|---:|---:|
| Extension | 10 cell types | 1 cell type |
| No extension | 4 cell types | 91 cell types |

We recalculated these figures from the authors’ published table. The model got 101 of 106 classifications right (95.3%). Always predicting no extension would score 92 of 106 (86.8%) because most cell types did not produce the movement. The model singled out 10 of the 14 types that produced extension, and 10 of its 11 positive predictions were correct. Each entry counts cell types. It does not count distinct categories of fly behavior. The authors’ separate 91% figure covers 164 tested predictions across the study. It fell to 84% when this predominantly negative screen was excluded. [Original counts and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446845/)

## What moved on screen?

In March 2026, Eon connected a brain model derived from this work to a virtual fly body. Eon reports that the embodied fly could forage, feed and groom its antennae. Contact with virtual sugar could activate modeled taste neurons. Selected neural outputs then engaged controllers that translated those outputs into body movements. Movement changed the sensory input on the following step. Trained controllers supplied part of the movement, so the on-screen behavior reflects both the reconstructed neural pathways and the engineering of the body. Eon describes its March demonstration separately from the biological comparisons above. [Technical description](https://eon.systems/updates/embodied-brain-emulation) · [Team’s later account](https://eon.systems/updates/more-flies-are-getting-uploaded)

## The connection to the flash

Lappalainen and colleagues modeled the wiring of 64 cell types in the fly’s visual motion pathways. They presented simulated bright or dark flashes on a gray background and compared modeled neuronal response properties with experimental measurements. This gives the flash question an observable biological outcome, such as whether a cell responds preferentially to an increase or decrease in light. [Visual study and flash methods](https://doi.org/10.1038/s41586-024-07939-3)

For the consciousness question, detecting a flash, initiating a movement and experiencing light or sweetness are distinct claims. Correctly predicting which cells trigger movement supports a biological explanation of the movement. These experiments leave subjective experience unresolved in both the living fly and its simulation. They also leave open the proposed role of the timing of cellular energy use, which the feeding comparison did not measure.

## Reproduce the feeding-screen arithmetic

Run the following command from the repository root using Python 3. It uses the four published counts in Figure 2c. This phase recalculates the scores and reviews the published simulations.

```sh
python reproducibility/phase351_digital_fly.py
```

[Calculation](../reproducibility/phase351_digital_fly.py) · [Numerical results](../results/phase351_digital_fly.json)
