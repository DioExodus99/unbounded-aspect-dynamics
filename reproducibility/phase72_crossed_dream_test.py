"""Stress-test independent contributions to two outcomes using entirely synthetic trials."""
import json
from collections import Counter
from itertools import product

import numpy as np
from scipy.special import expit
from sklearn.linear_model import LogisticRegression

SCENARIOS = ("network_to_live", "anomaly_to_live", "anomaly_to_recall", "salience_only", "inseparable")


def design_cells():
    # Each context has three familiar tones for each rare tone; the tones swap roles.
    return [(context, rare, delay, correct_key)
            for context, rare, delay, correct_key in product(range(2), repeat=4)
            for _ in range(1 if rare else 3)]


def make_data(seed, scenario, n_people=480):
    rng = np.random.default_rng(seed)
    cells = np.array(design_cells())
    # Each simulated person contributes one balanced schedule. Actual sleep studies
    # would distribute counterbalancing across people and nights with incomplete blocks.
    schedule = np.concatenate([rng.permutation(cells) for _ in range(n_people)])
    context, rare, delay, key = schedule.T
    size = len(rare)
    people = np.repeat(np.arange(n_people), len(cells))
    arousal = rng.normal(size=size)
    spread = rng.normal(size=size)
    personal = rng.normal(0, .35, n_people)[people]
    network = .25 * spread + rng.normal(size=size)
    anomaly = .9 * rare + rng.normal(size=size)
    if scenario == "inseparable":
        anomaly = network.copy()
    signal = np.zeros(size)
    if scenario in ("network_to_live", "inseparable"):
        signal = network
    elif scenario == "anomaly_to_live":
        signal = anomaly

    # Distinguish production of a readable answer from its accuracy.
    readable = rng.random(size) < expit(-.8 + .5*arousal + personal)
    correct = rng.random(size) < expit(.7 + 1.6*signal + .2*rare)
    ambiguous = rng.random(size) < .20
    live = np.where(readable, np.where(correct, 3, 2), np.where(ambiguous, 1, 0))
    memory_signal = 1.6 * anomaly if scenario == "anomaly_to_recall" else 0.
    p_memory = .25 + .75 * expit(-.3 + .5*(live == 3) - .9*delay + memory_signal + personal)
    recall = (rng.random(size) < p_memory).astype(int)

    controls = np.column_stack((context, rare, key, arousal, spread))
    # The outcome of the live attempt may be used only in the subsequent recall model.
    later_controls = np.column_stack((controls, delay, np.eye(4)[live, 1:]))
    return people, network, anomaly, ((live, controls), (recall, later_controls))


def brier(x, y, train):
    model = LogisticRegression(C=100, max_iter=500, tol=1e-8)
    model.fit(x[train], y[train])
    probs = model.predict_proba(x[~train])
    if probs.shape[1] == 2:
        return float(np.mean((y[~train] - probs[:, 1]) ** 2))
    observed = np.eye(probs.shape[1])[y[~train]]
    return float(np.mean(((observed - probs)**2).sum(axis=1)))


def audit_scenario(scenario):
    people, network, anomaly, endpoints = make_data(7201, scenario)
    train = people < 320
    result = {}
    for name, (y, controls) in zip(("live","recall"), endpoints):
        n_model = np.column_stack((controls, network))
        a_model = np.column_stack((controls, anomaly))
        joint = brier(np.column_stack((n_model, anomaly)), y, train)
        result[name] = {
            "gain_network_given_anomaly": round(brier(a_model, y, train) - joint, 6),
            "gain_anomaly_given_network": round(brier(n_model, y, train) - joint, 6),
            "gain_joint_over_controls": round(brier(controls, y, train) - joint, 6),
        }
    return result


def main():
    counts = {"correct":29, "incorrect":5, "ambiguous":28, "no_answer":96}
    cells = design_cells()
    for context, rare in product(range(2), repeat=2):
        sub = [(d, k) for c, r, d, k in cells if (c,r) == (context,rare)]
        assert len(set(Counter(sub).values())) == 1 and len(set(sub)) == 4
    for tone in (0, 1):
        assert sum((c ^ r) == tone for c,r,d,k in cells) == len(cells)//2
    simulations = {s:audit_scenario(s) for s in SCENARIOS}
    for case, marker, endpoint in [("network_to_live","network","live"),("anomaly_to_live","anomaly","live"),
                                   ("anomaly_to_recall","anomaly","recall")]:
        gains = simulations[case][endpoint]
        contrasts = ("gain_network_given_anomaly","gain_anomaly_given_network")
        own, other = contrasts if marker == "network" else contrasts[::-1]
        assert gains[own] > .005 and abs(gains[other]) < .003
    assert simulations["inseparable"]["live"]["gain_joint_over_controls"] > .005
    assert all(abs(simulations["inseparable"]["live"][k]) < .003 for k in contrasts)
    assert all(abs(v) < .003 for e in simulations["salience_only"].values() for v in e.values())
    print(json.dumps({
        "published_table_1":{"counts":counts, "correct_per_attempt":counts["correct"]/sum(counts.values()),
                             "correct_per_decodable_answer":counts["correct"]/(counts["correct"]+counts["incorrect"])},
        "synthetic_only":{"seed":7201,"training_people":320,"held_out_people":160,
                          "active_design_slots":len(cells), "scenarios":simulations}
    }, indent=2))


if __name__ == "__main__":
    main()
