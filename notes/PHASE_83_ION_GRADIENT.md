# Phase 83 — Ion gradients and membrane voltage

Could a concentration difference alone change an electrical signal’s starting conditions? We computed the potassium equilibrium voltage of an ideal membrane permeable only to K⁺. The Nernst equation gives E = (RT/F) ln(K outside / K inside) for a singly charged positive ion. We fixed the intracellular concentration at 140 mM and temperature at 37°C and varied only extracellular potassium. [Equation and assumptions](https://www.ncbi.nlm.nih.gov/books/NBK11102/)

Doubling the illustrative outside concentration from 4 to 8 mM moved the equilibrium voltage from −95.02 to −76.50 mV, a change of +18.53 mV. Equal concentrations gave 0 mV. Real membranes also pass other ions and expend metabolic energy maintaining gradients. This calculation establishes the sign and scale in a model. It measures neither a person’s resting voltage nor experience.

This exploratory series tests successive levels of the idea proposed in Phase 82. The first three phases use physical equations and membrane simulations. The human tests use reports during ambiguous vision, repeated sessions, intracranial recording summaries and a separate scalp EEG experiment with physical replay. Several tests reuse participants. The results should be interpreted at the level actually measured.

Run `python reproducibility/phase83_ion_gradient.py` from the repository root. [Calculation](../reproducibility/phase83_ion_gradient.py) · [Numerical results](../results/phase83_ion_gradient.json)

[Follow-up on voltage and reversible work](../results/ion_trigger/README.md) · Phases 205,205–305,204.
