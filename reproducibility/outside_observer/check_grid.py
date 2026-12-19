"""Independent exact audit of the six outside-observer channel totals.

Import verify(rows) from the release runner. All paths are relative to this file.
A count uses arithmetic progressions of projected scores, without constructing
the two noisy coordinates of each trial or applying the trial classifier.
"""
import json
from fractions import Fraction
from pathlib import Path


_ROOT = Path(__file__).resolve().parent
_CHAPTERS = ("central", "pump", "paths", "signals", "people", "causal")
_CHANNELS = ("clean", "ordinary", "shared", "first", "drop", "null")
_LEVELS = (1, 2, 4, 8, 16)
_N = 2 * len(_LEVELS) * 20 * 20 * 25


def _direction(model):
    """Subtract and divide exactly, then round once, ties to even."""
    def q(x):
        return Fraction(str(x))

    return tuple(
        round(1000 * (q(b) - q(a)) / q(s))
        for a, b, s in zip(model["a"], model["b"], model["scale"])
    )


def _ramp(signal, center, step):
    """Return errors and abstentions summed over both labels and all 25 j.

    Multiply each score by its true label, so negative means wrong. The two
    resulting sequences have midpoints signal +/- center. Reversing either
    sequence keeps its histogram, so both may use the same nonnegative step.
    """
    wrong = ties = 0
    for midpoint in (signal + center, signal - center):
        if not step:
            wrong += 25 * (midpoint < 0)
            ties += 25 * (midpoint == 0)
            continue
        start = midpoint - 12 * step
        # Ceiling of -start / step gives the first nonnegative index on
        # the infinite progression. Restrict it to the observed 25 points.
        k = -(start // step)
        wrong += min(25, max(0, k))
        ties += int(0 <= k < 25 and start + step * k == 0)
    return wrong, ties


def _expected(model):
    dx, dy = _direction(model)
    full = dx * dx + dy * dy
    common = dx + dy
    stride = 40 * abs(common)
    errors = dict.fromkeys(_CHANNELS, 0)
    abstain = dict.fromkeys(_CHANNELS, 0)

    def add(name, pair, multiplicity=1):
        errors[name] += multiplicity * pair[0]
        abstain[name] += multiplicity * pair[1]

    # A noiseless score multiplied by its true label is always full.
    abstain["clean"] = _N if full == 0 else 0
    for level in _LEVELS:
        offsets = tuple(25 * level * k for k in range(-19, 20, 2))
        for x in offsets:
            # Neither channel uses the independent second noise coordinate.
            add("shared", _ramp(full, common * x, stride), 20)
            first = _ramp(dx * dx, dx * x, 40 * abs(dx))
            add("first", first, 20)
            # In the drop channel only the first four v bins use first.
            add("drop", first, 4)
            for v, y in enumerate(offsets):
                center = dx * x + dy * y
                ordinary = _ramp(full, center, stride)
                add("ordinary", ordinary)
                if v >= 4:
                    add("drop", ordinary)
                add("null", _ramp(0, center, stride))

    return {
        name: (_N - errors[name] - abstain[name], errors[name], abstain[name])
        for name in _CHANNELS
    }


def verify(rows):
    """Verify all 606 (phase, channel) aggregate triples or raise AssertionError."""
    models = {}
    for chapter in _CHAPTERS:
        path = _ROOT / chapter / "models.json"
        for model in json.loads(path.read_text(encoding="utf-8")):
            n = int(model["n"])
            if n in models:
                raise AssertionError(f"Duplicate model for question {n}")
            models[n] = model
    if set(models) != set(range(101)):
        raise AssertionError("The 101 model numbers must run from 0 through 100")

    actual = {}
    for row in rows:
        key = (row["n"], row["condition"])
        if key in actual:
            raise AssertionError(f"Duplicate result for {key}")
        actual[key] = (row["correct"], row["wrong"], row["ties"])
    required = {(n, name) for n in models for name in _CHANNELS}
    if set(actual) != required:
        missing, extra = required - set(actual), set(actual) - required
        raise AssertionError(f"Result keys differ. Missing {missing!r}, extra {extra!r}")

    for n in sorted(models):
        for name, expected in _expected(models[n]).items():
            got = actual[n, name]
            if got != expected:
                raise AssertionError(
                    f"Question {n}, {name} (correct, wrong, ties) "
                    f"expected {expected}, received {got}"
                )
    return True
