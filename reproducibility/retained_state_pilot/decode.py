"""Stateless decoder: the only per-row inputs are a numeric state and a routing bit."""
import json
import sys

import numpy as np


def main():
    request = json.load(sys.stdin)
    assert set(request) == {"state", "route", "weights", "bias"}
    state = np.asarray(request["state"])
    route = np.asarray(request["route"], dtype=int)
    logits = state @ np.asarray(request["weights"]) + np.asarray(request["bias"])
    choice = (logits >= 0).astype(int)
    destination = choice[np.arange(len(state)), 1 + route]
    json.dump(np.column_stack((destination, choice[:, 0])).tolist(), sys.stdout)


if __name__ == "__main__":
    main()
