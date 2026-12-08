"""Seven questions anchored to each observation or design."""
def show(x):
    return "above 512" if x is None else f"{x:.4g}"


def record(family, r):
    if family == "headings":
        g, row, deg = r["group"], r["row"], r["angle_deg"]
        loc = f"{r['sheet']}, source row {row}, column {r['column']}"
        unit = "worm PDE axon" if r["study"] == "worm" else f"hippocampal culture experiment {r['experiment']} (reported mean)"
        hold = "this observation" if r["study"] == "worm" else "both arms of this experiment"
        title = f"{unit} · {g} · {deg:.3f}°"
        result = (f"Absolute error, arithmetic {r['ordinary_error']:.2f}°, UAD equator {r['sphere_error']:.2f}°, "
                  f"ordinary circular control {r['vector_error']:.2f}°. Four-sector Brier losses "
                  f"{r['ordinary_brier']:.5f} (arithmetic) and {r['sphere_brier']:.5f} (UAD square-root mixture).")
        qs = [f"Who supplied the {g} observation?",f"What heading was recorded at {deg:.3f}°?",
              f"Where does {loc} place the observation?",
              "Why could a mean signed angle hide a shared direction across the degree boundary?",
              f"When {hold} is held out, how well do the remaining {r['within_n']} same-group measurements forecast it?",
              "How do the two sector mixtures change the probability of the observed sector?",
              "If a circular control reproduces the UAD direction, which additional prediction can the probability mixture test?"]
    elif family == "origins":
        title = f"{r['group']} · angle origin {r['origin']}°"
        result = f"Mean absolute errors {r['ordinary_mae']:.3f}° (arithmetic), {r['sphere_mae']:.3f}° (DNE) and {r['vector_mae']:.3f}° (ordinary circular control)."
        qs = [f"Who contributed the {r['n']} observations in this genotype?","What heading does each leave-one-out mean forecast?",
              f"Where is the coordinate origin after the {r['origin']}° shift?","Why can wrapping a chart change its arithmetic mean?",
              "When the original axes are restored, does the held-out error recover?",
              "How closely does DNE agree with a Cartesian vector mean?",
              "If an advantage disappears after an origin change, how much did the chart contribute?"]
    elif family == "tracer":
        title = f"Renewal {r['rate']:.0%} · sensitivity {r['sensitivity']:.0%} · depth {r['depth']} · delay {r['delay']} · stream {r['seed']}"
        result = (f"Correct-class credit, fraction {r['fraction']:.3f}, DNE {r['dne']:.3f}, probability sphere {r['root']:.3f}, "
                  f"binomial likelihood {r['likelihood']:.3f}. Fixed-sensitivity probability sphere {r['fixed_root']:.3f}.")
        qs = [f"Who supplies replacement ions in the modeled {r['rate']:.0%}-renewal population?",
              f"What original fraction survives to tick {r['delay']}?","Where in the moving patch is ancestry sampled?",
              "Why can four mechanisms generate the same unlabeled movie?",
              f"When {r['depth']} terminal ions are sampled, how often is their mechanism identified?",
              f"How does fitting 50% sensitivity change the result at true sensitivity {r['sensitivity']:.0%}?",
              "If two geometries disagree on a count, which candidate has greater binomial likelihood?"]
    elif family == "bounds":
        title = f"Persistence versus 35% renewal · depth {r['depth']} · delay {r['delay']} · background {r['background']:.0%} · sensitivity {r['sensitivity']:.0%}"
        result = f"Optimal equal-prior error {r['exact_error']:.6g}. Sphere interval [{r['sphere_lower']:.6g}, {r['sphere_upper']:.6g}]."
        qs = ["Who supplies the two competing source populations?",f"What error is possible with {r['depth']} sampled ions?",
              "Where do background labels enter the frequency forecast?",
              f"Why can {r['background']:.0%} background mimic persistent source material?",
              f"When sampling at tick {r['delay']}, what fraction remains identifiable?",
              f"How does the sphere affinity bound the exact error at {r['sensitivity']:.0%} sensitivity?",
              "If the bound is loose, which outcome counts dominate the overlap?"]
    else:
        title = f"Sample-depth design · delay {r['delay']} ticks"
        result = f"Minimum depth for 10% optimal error {show(r['exact_depth'])}. Sufficient depth from sphere bound {show(r['sphere_depth'])}."
        qs = ["Who could use a relative material label to test a slow-renewal alternative?",
              "What sample depth meets a one-in-ten error target in this ideal model?",
              "Where would spatially biased collection violate the random-sampling assumption?",
              "Why might a sufficient bound require more samples than the exact criterion?",
              f"When comparing persistence with 10% renewal at tick {r['delay']}, how distinct are the tag frequencies?",
              "How is minimality checked against the immediately smaller sample?",
              "If bleaching or label exchange varied over time, which calibration would need to be remeasured?"]
    assert [q.split()[0] for q in qs] == ["Who","What","Where","Why","When","How","If"]
    return title,result,qs
