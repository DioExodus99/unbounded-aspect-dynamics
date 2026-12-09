"""Frozen scientific vocabulary and executable primary-question specifications."""
from dataclasses import dataclass
from itertools import combinations


@dataclass(frozen=True)
class Domain:
    name: str
    scope: str
    clues: tuple
    targets: tuple
    split: str
    source: str


DOMAINS = {
    "contacts": Domain("Salt-water partner contact", "the salt-water contact trajectory",
        ("nearest chloride within 5 Å", "decreasing distance to the named partner", "partner ranked nearest in at least two previous snapshots", "another nearby sodium competing for the partner", "at least 90° separating the two nearest chloride directions"),
        ("contact with the named chloride within two snapshots", "contact exclusively with a different chloride within two snapshots"),
        "Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory.", "results/focal_view/phases.tsv"),
    "water": Domain("Water exchange around an ion pair", "the tracked water cones",
        ("at least two earlier cone waters", "at least two current cone waters", "six or more waters in the full shell", "positive mean water projection toward the chloride", "shell angular spread above the calibration median"),
        ("replacement of at least one water beyond net count change", "retention of at least one original water"),
        "3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent.", "results/ion_shape/cases.tsv.gz"),
    "motor": Domain("Rotary-pump movement", "the simulated rotary pump",
        ("at least one water contact", "two or more protein contacts", "a contact state at least ten samples old", "a motor angle of at least 25°", "water fraction q of at least one half"),
        ("a protein-contact state change in the next five nanoseconds", "positive net motor rotation across the preceding three nanoseconds"),
        "Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes.", "results/pump_state/phases.tsv"),
    "vision": Domain("First-person visual reports", "the informative-cue target-present trials",
        ("a rightward spatial cue", "the second target orientation code", "signed target contrast above the calibration median", "a cue-side switch from the previous trial", "a target present on the previous trial"),
        ("an explicit seen report", "a changed seen/unseen report relative to the preceding trial"),
        "Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast.", "results/focal_view/public_inputs.tsv"),
    "sleep": Domain("Reports after awakening", "the eight-second sleep-EEG windows",
        ("early occipital slow fraction above the calibration median", "early central alpha fraction above the calibration median", "early eye-channel slow fraction above the calibration median", "occipital alpha fraction rising from early to late", "central slow fraction rising from early to late"),
        ("a report with recalled dream content", "a reported impression of dreaming without content"),
        "One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol.", "results/dream_probe/features.tsv.gz"),
    "lifetime": Domain("Identification of ion-pair lifetimes", "the known-lifetime spectral simulations",
        ("concentration span reaching at least 0.5 M", "strong spectral masking", "true rotation time above the calibration median", "true association rate above the calibration median", "a biased equilibrium input"),
        ("ordinary lifetime recovery within a factor of two", "an unresolved spherical lifetime fit"),
        "Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations.", "results/pair_lifetime/phases.tsv"),
    "membrane": Domain("Membrane network and sham pulses", "the modeled membrane networks",
        ("coupling of at least one model unit", "mean added potassium of at least 0.4 mM", "an 18 ms pulse interval", "a ring topology", "receiver-localized potassium"),
        ("at least one receiver spike under stimulation", "more receiver spikes under stimulation than under sham"),
        "Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs.", "results/ion_action/membrane.tsv"),
    "circle": Domain("Conflicting circular answers", "the circular direction sets at ±60°",
        ("four or more marked directions", "a neighboring pair 30° apart", "an antipodal pair", "an equally spaced triple", "a pair one quarter-turn apart"),
        ("a single direction acceptable to every record", "a conflict repairable by deleting one direction"),
        "Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation.", "reproducibility/distinct_questions/panels.py"),
    "machine": Domain("Questions across all future actions", "the three-state question machines",
        ("first action merging states", "second action having a fixed point", "the two actions commuting", "at least one state permitting either reply", "two states already forcing opposite replies"),
        ("one code serving all three states over every future action word", "a pair agreeing now but incompatible after some action word"),
        "Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative.", "reproducibility/distinct_questions/panels.py"),
    "probes": Domain("Fault-tolerant follow-up questions", "the fixed water-count questionnaires",
        ("an even-count probe", "a four-or-more threshold", "a central-band probe for counts two through five", "a divisibility-by-three probe", "an endpoint probe for zero or seven"),
        ("exact recovery of the count despite one marked erasure", "recognition of any replacement despite one incorrect reply"),
        "All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially.", "reproducibility/distinct_questions/panels.py"),
}
TEST_NAMES = dict(rate="Rate contrast", necessary="Necessary condition", sufficient="Sufficient condition",
                  joint="Joint enrichment", reversal="Conditional sign reversal",
                  geometry="Sphere versus ordinary forecast", resolve="Resolution after four observations")


def question(domain, kind, y, a, b=None):
    scope, target = domain.scope, domain.targets[y]
    x = domain.clues[a]
    z = domain.clues[b] if b is not None else ""
    body = {
        "rate": f"is the rate of {target} higher with {x} than without it",
        "necessary": f"does {target} require {x} in every evaluated case",
        "sufficient": f"does {x} guarantee {target} in every evaluated case",
        "joint": f"is {target} more frequent with both {x} and {z} than in either group showing just one",
        "reversal": f"does the association between {x} and {target} reverse sign depending on {z}",
        "geometry": f"does the sphere midpoint of the readings for {x} and {z} forecast {target} with lower Brier error than their ordinary probability midpoint",
        "resolve": f"can {x} settle {target} in a formerly mixed group after the other four measurements have been fixed",
    }[kind]
    return f"In {scope}, {body}?"


def manifest():
    tests = []
    for key,d in DOMAINS.items():
        for target in range(2):
            for k in TEST_NAMES:
                args = combinations(range(5),2) if k in ("joint","reversal","geometry") else ((a,None) for a in range(5))
                for a,b in args:
                    tests.append(dict(phase=19173+len(tests),domain=key,target=target,kind=k,a=a,b=b,
                                      question=question(d,k,target,a,b)))
    signatures = {(t["domain"],t["target"],t["kind"],t["a"],t["b"]) for t in tests}
    assert len(tests)==len(signatures)==len({t["question"] for t in tests})==1000
    return tests
