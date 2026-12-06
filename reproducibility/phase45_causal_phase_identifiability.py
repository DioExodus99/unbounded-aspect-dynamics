#!/usr/bin/env python3
"""UAD Phase 45: exact causal non-identifiability & acausal-filter toy checks.

Synthetic mathematical examples only. No human EEG, stimulation experiment,
observed conscious experience, or discovered physics is analyzed.
"""
from fractions import Fraction as F
import json

HALF = F(1, 2)
LOW = F(1, 5)
HIGH = F(4, 5)


def report_probability(feature):
    return HIGH if feature == 1 else LOW


def observational_joint(model):
    """P(phase_proxy, report) for two different stipulated causal graphs.

    direct: P~Bern(1/2), Y~Bern(0.2+0.6*P)
    shared: U~Bern(1/2), P=U, Y~Bern(0.2+0.6*U)
    """
    if model not in ("direct", "shared"):
        raise ValueError("Invalid causal model")
    joint = {}
    for u_or_p in (0, 1):
        p = u_or_p
        prob_report = report_probability(u_or_p)
        joint[(p, 1)] = HALF * prob_report
        joint[(p, 0)] = HALF * (1 - prob_report)
    return joint


def intervention_phase_report(model, forced_phase):
    """P(Y=1 | do(P=forced_phase)); conceptual not a real neural manipulation."""
    if model not in ("direct", "shared") or forced_phase not in (0, 1):
        raise ValueError("Unknown model or intervention")
    if model == "direct":
        return report_probability(forced_phase)
    return HALF


def randomized_stimulation_joint(model):
    """P(Z,phase_proxy,power_proxy,Y) for indistinguishable mechanisms.

    Random Z is binary; phase=P=Z and power=A=Z. One model makes Y depend
    on P, the other on A. Both reproduce exactly the same joint data.
    """
    if model not in ("phase_mediated", "power_mediated"):
        raise ValueError("Unknown mediation model")
    joint = {}
    for z in (0, 1):
        phase, power = z, z
        cause = phase if model == "phase_mediated" else power
        prob_report = report_probability(cause)
        joint[(z, phase, power, 1)] = HALF * prob_report
        joint[(z, phase, power, 0)] = HALF * (1 - prob_report)
    return joint


def selective_phase_effect(model, fixed_power=0):
    """Conceptual do(P=1) minus do(P=0), keeping power fixed.

    This selective intervention may not be physically realizable.
    """
    if model == "phase_mediated":
        return report_probability(1) - report_probability(0)
    if model == "power_mediated":
        return report_probability(fixed_power) - report_probability(fixed_power)
    raise ValueError("Unknown mediation model")


def artificial_trial(label):
    """Post-event label coded at times 0 and 1; all earlier values are zero."""
    if label not in (0, 1):
        raise ValueError("Label must be binary")
    return {t: (2*label-1 if t in (0, 1) else 0) for t in range(-5, 6)}


def prestimulus_feature(trial, acausal):
    """Five-point boxcar centered at -1 vs strictly past-only at -1."""
    taps = range(-3, 2) if acausal else range(-5, 0)
    return F(sum(trial[t] for t in taps), 5)


def balanced_toy_accuracy(acausal):
    labels = [0]*50 + [1]*50
    return F(sum(int((prestimulus_feature(artificial_trial(y), acausal) > 0)
                     == bool(y)) for y in labels), len(labels))


def checks():
    direct = observational_joint("direct")
    shared = observational_joint("shared")
    assert direct == shared
    assert direct == {(0, 0): F(2, 5), (0, 1): F(1, 10),
                      (1, 0): F(1, 10), (1, 1): F(2, 5)}
    assert sum(direct.values(), F(0)) == 1
    assert intervention_phase_report("direct", 1) == F(4, 5)
    assert intervention_phase_report("direct", 0) == F(1, 5)
    assert intervention_phase_report("shared", 1) == HALF
    assert intervention_phase_report("shared", 0) == HALF
    assert randomized_stimulation_joint("phase_mediated") == randomized_stimulation_joint("power_mediated")
    assert selective_phase_effect("phase_mediated") == F(3, 5)
    assert selective_phase_effect("power_mediated") == 0
    assert prestimulus_feature(artificial_trial(1), True) == F(2, 5)
    assert prestimulus_feature(artificial_trial(0), True) == -F(2, 5)
    assert prestimulus_feature(artificial_trial(1), False) == 0
    assert prestimulus_feature(artificial_trial(0), False) == 0
    assert balanced_toy_accuracy(True) == 1
    assert balanced_toy_accuracy(False) == HALF
    for invalid in ("junk", None):
        try:
            observational_joint(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid model was accepted")
    return True


def as_float_table(d):
    return [{"condition": list(k), "probability": float(v)}
            for k, v in sorted(d.items())]


def results():
    checks()
    return {
        "status": "exact_synthetic_causal_counterexamples_only",
        "analysis_date": "2026-12-06",
        "raw_human_eeg_tested": False,
        "actual_neural_intervention": False,
        "phenomenal_consciousness_measured": False,
        "observational_joint_both_models": as_float_table(observational_joint("direct")),
        "observational_Bayes_accuracy": 0.8,
        "direct_model_do_phase1_report_probability": float(intervention_phase_report("direct", 1)),
        "direct_model_do_phase0_report_probability": float(intervention_phase_report("direct", 0)),
        "common_cause_model_do_phase1_report_probability": float(intervention_phase_report("shared", 1)),
        "common_cause_model_do_phase0_report_probability": float(intervention_phase_report("shared", 0)),
        "randomized_stimulation_joint_both_mediators": as_float_table(randomized_stimulation_joint("phase_mediated")),
        "randomized_stimulation_intention_to_treat_difference": 0.6,
        "selective_do_phase_difference_phase_mediated": float(selective_phase_effect("phase_mediated")),
        "selective_do_phase_difference_power_mediated": float(selective_phase_effect("power_mediated")),
        "acausal_pre_event_feature_seen": float(prestimulus_feature(artificial_trial(1), True)),
        "acausal_pre_event_feature_unseen": float(prestimulus_feature(artificial_trial(0), True)),
        "causal_pre_event_feature_both_labels": float(prestimulus_feature(artificial_trial(1), False)),
        "toy_acausal_feature_accuracy": float(balanced_toy_accuracy(True)),
        "toy_causal_feature_accuracy": float(balanced_toy_accuracy(False)),
        "interpretation": "Identical observed predictions do not identify whether EEG phase causes a report; simultaneously altered phase/power mediators are not isolated; noncausal filtering can leak post-event labels into apparently pre-event features. None of this demonstrates a neural mechanism of consciousness.",
        "self_tests_passed": True
    }


if __name__ == "__main__":
    print(json.dumps(results(), indent=2, sort_keys=True))
