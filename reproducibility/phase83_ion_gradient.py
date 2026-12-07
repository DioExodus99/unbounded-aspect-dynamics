"""Equilibrium voltage of an ideal potassium-selective membrane at 37 degrees C."""
import json
import math


def output(data):
    print(json.dumps(data, indent=2, allow_nan=False))


def equilibrium(outside, inside, kelvin=310.15):
    return 1000 * 8.314462618 * kelvin / 96485.33212 * math.log(outside / inside)


def compute():
    volts = {str(c): equilibrium(c, 140) for c in (2, 4, 8, 16)}
    return {"inside_mM": 140, "temperature_K": 310.15, "outside_mM_to_mV": volts,
            "doubling_4_to_8_mV": volts["8"] - volts["4"],
            "equal_concentration_control_mV": equilibrium(140, 140)}


if __name__ == "__main__":
    output(compute())
