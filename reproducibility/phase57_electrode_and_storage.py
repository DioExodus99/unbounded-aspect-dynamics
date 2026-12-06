"""Recompute closed-eye optical errors and three explicitly illustrative models."""

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
from statistics import mean, median

from openpyxl import load_workbook


SOURCE_SHA256 = "8b47678f489e3d735457aa18b8fa05b97a244643bec68e5dde12b34b83a5bde4"


def gaze_summary(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("Source workbook hash mismatch")
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        result = {}
        for sheet, axis in (("4d", "x"), ("4e", "y")):
            header, *values = book[sheet].values
            if header != (f"closed_mean_dva_{axis}",) or len(values) != 40:
                raise ValueError(f"Unexpected layout in {sheet}")
            errors = [x for (x,) in values]
            if not all(isinstance(x, (float, int)) and math.isfinite(x) for x in errors):
                raise ValueError(f"Unusable offset in {sheet}")
            result[axis] = {"n": len(errors), "mean_deg": mean(errors), "median_deg": median(errors)}
        return result
    finally:
        book.close()


def readout_model(beta, drive, sensor_offset):
    movement = drive + beta * sensor_offset / (1 - beta)
    output = movement + sensor_offset
    return movement, output


def compare_models():
    points = [(math.sin(k * math.tau / 120), math.sin(2 * k * math.tau / 120))
              for k in range(120)]
    outputs = {}
    for label, beta in (("readout_only", 0.0), ("feedback", 0.5)):
        baseline_error = max(abs(readout_model(beta, x, 0)[1] - x)
                             for point in points for x in point)
        # One normalized unit of offset on one coordinate, no physical device.
        motion, output = readout_model(beta, 0, 1)
        outputs[label] = {"baseline_max_coordinate_error": baseline_error,
                          "movement_change": motion, "record_change": output,
                          "dual_encoded_changes": [motion, 2 ** output]}
    return outputs


def storage_geometry():
    n = 100
    element_capacitance_uF = Fraction(1)
    element_voltage = Fraction(1, 10)
    arrangements = {
        "series": (element_capacitance_uF / n, n * element_voltage),
        "parallel": (n * element_capacitance_uF, element_voltage),
    }
    source_energy_uJ = n * element_capacitance_uF * element_voltage ** 2 / 2
    result = {}
    for name, (capacitance, voltage) in arrangements.items():
        stored = capacitance * voltage ** 2 / 2
        if stored != source_energy_uJ:
            raise ArithmeticError("Energy mismatch")
        result[name] = {"voltage_V": float(voltage), "capacitance_uF": float(capacitance),
                        "stored_energy_uJ": float(stored)}
    return result


def charging_history():
    half_life_min = 10
    plateau_uJ = 0.5
    k = math.log(2) / half_life_min
    stored = 0.0
    rows = []
    for end_min, input_power in ((10, k * plateau_uJ), (20, k * plateau_uJ), (30, 0)):
        equilibrium = input_power / k
        final = equilibrium + (stored - equilibrium) * math.exp(-k * half_life_min)
        supplied = input_power * half_life_min
        rows.append({"end_min": end_min, "input_uJ_in_interval": supplied,
                     "loss_uJ_in_interval": supplied + stored - final, "stored_uJ": final})
        stored = final
    return rows


def equal_energy_memories():
    # Four balanced labels, each placing the same charge on a different unit.
    patterns = [[int(i == label) for i in range(4)] for label in range(4)]
    totals = [sum(v ** 2 for v in pattern) / 2 for pattern in patterns]
    # Any deterministic energy-only reader must give the same answer for each.
    constant_hits = [sum(guess == label for label in range(4)) for guess in range(4)]
    pattern_hits = sum(pattern.index(1) == label for label, pattern in enumerate(patterns))
    return {"unit_capacitances_uF": 1, "charged_unit_voltage_V": 1,
            "energy_per_pattern_uJ": totals, "best_energy_only_accuracy": max(constant_hits) / 4,
            "ideal_pattern_accuracy": pattern_hits / 4}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_workbook", type=Path)
    args = parser.parse_args()
    print(json.dumps({
        "optical_study_doi": "10.1038/s43856-024-00572-1",
        "source_sha256": SOURCE_SHA256,
        "closed_eye_gaze_offsets": gaze_summary(args.source_workbook),
        "synthetic_figure_eight_readout": compare_models(),
        "ideal_precharged_capacitor_bank": storage_geometry(),
        "four_equal_energy_patterns": equal_energy_memories(),
        "illustrative_store_with_ten_minute_energy_half_life": charging_history(),
    }, indent=2))
