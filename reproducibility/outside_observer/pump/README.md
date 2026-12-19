# What can an outside observer infer from pump activity?

The two ion readings give a direct way to calculate net movement and a minimum cost. They can hide an arbitrarily large internal circulation in the unrestricted equations. Every finite rate in a real system would still need a power supply, available pumps and compatible pathways. These calculations use an archived energy model and synthetic flows. They provide no direct observation of subjective experience.

Run `python3 -B run.py` in this directory with Python 3.10 or newer. The script verifies the hash of [the input grid](../inputs/energy.tsv), checks 80 results and regenerates [20 questions and answers](questions.json). The sequence numbers are local to the full series. Integer and rational tests are exact. Energy comparisons allow an absolute numerical tolerance of 10⁻⁸ for the archived rounded values.

## Energy accounting and observations

The [public source grid](../../../results/ion_routes/energy.tsv) contains 768 mathematical settings. [The original analysis](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/ION_ROUTES_7056_10055.md) defines the ideal ratios and reference case. Follow the [conventional forward cycle](https://www.ncbi.nlm.nih.gov/sites/books/NBK26896/) with sodium pumped out, potassium pumped in and one ATP consumed. Other charge movements such as [proton influx](https://pubmed.ncbi.nlm.nih.gov/24688018/) can complicate real current measurements.

All three rates p, u and v use femtomoles per second. Let p denote forward cycles, u sodium leak inward and v potassium leak outward. The net readings are a = 3p − u outward and b = 2p − v inward. Thus any addition proportional to (1,3,2) leaves both readings unchanged. With 9 out and 4 in, the compatible triples are (p,3p−9,2p−4) for p ≥ 3 under nonnegative leaks. An extra linear reading A p + B u + C v equals (A + 3B + 2C)p − B a − C b. Its coefficient on p determines sensitivity to the hidden circulation.

For ideal activities, write V as the voltage inside minus outside in mV. Use R = 0.00831446261815324 kJ/(mol K) and F = 0.09648533212 kJ/(mol mV). The downward free energies per mole of inward sodium and outward potassium are

    dN = RT ln(Na outside / Na inside) − FV
    dK = RT ln(K inside / K outside) + FV
    cycle cost W = 3 dN + 2 dK

The available work G must exceed W for net forward cycling in the model. Each positive passive flow requires its own favorable sign. Phase 9140 has temperature 310.15 K, ratios 12 and 32, V = −70 mV and G = 50 kJ/mol. The idealized reservoirs keep those conditions fixed. Multiplying fmol/s by kJ/mol gives picowatts. Multiplying a monovalent flux in fmol/s by 96.48533212 gives picoamperes. The free energy balance is

    G p = (a dN + b dK) + (u dN + v dK) + p(G − W).

## Two competing response laws

The fitted model makes u = gN dN and v = gK dK with constant coefficients. Setting the two leaks at −70 mV to 15 and 12 gives the coefficients. Across settings the contrast m = 3b − 2a = 2gN dN − 3gK dK removes the pump term. Each drive is linear in voltage plus an offset. Their sum is a positive constant at fixed temperature and ratios. Two distinct voltages therefore supply independent equations for the coefficients. The synthetic cycle rates at −70, −50, −30 and −90 mV are 8, 7, 9.25 and 10.5. For the six-pair conditioning comparison the two rates are reset to 8 and 7. The force values come from phases 9140, 9152, 9164 and 9128.

One alternative adds 0.03 times the square of the change in dN from its −70 mV value to the sodium leak. Over the first three voltages, the linear model requires m₁ − 2m₂ + m₃ = 0. An error of at most e in each of the six flows changes that expression by at most (1+2+1)(3+2)e = 20e. The quadratic alternative breaks the prediction.

A harder alternative adds the following extra rate and three and two times that rate to the respective leaks.

    extra = 5 (dN / dN at −70 mV) (dK / dK at −70 mV)

Every voltage in the allowed interval then gives identical net flows across the two models. Both added leaks vanish where either force vanishes. The alternative requires a dependence of each leak on both forces. A separate way to measure a leak would test the equivalence directly.

## What changes between readings?

For the final two questions, impose an absolute rate-of-change limit of 1 fmol/s². Suppose the rate is measured as 8 at both ends of a gap of duration h seconds. The largest possible excess at time t is min(t,h−t), attained by rising and falling at the limiting slope. Its area is h²/4. The corresponding downward excursion remains above the lower bound of 3 for all the examples. Over six seconds with k gaps, the sum of squared gap lengths is smallest at equal spacing. Dividing the resulting total excursion by six gives a sharp maximum average error of 6/(4k) fmol/s. With a hard measurement tolerance e on each reading, a common shift can add the entire e to this error. This illustrates the dependence of a sampling guarantee on prior physical information.
