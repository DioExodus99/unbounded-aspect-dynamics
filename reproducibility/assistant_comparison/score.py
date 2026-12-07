"""Score one frozen assistant transcript against an independently specified pixel rule."""
import csv
import hashlib
import json
import math
from pathlib import Path

from PIL import Image

from cards import BLUE, AMBER, W, H, COLS, make, sheet

OUT = Path(__file__).resolve().parents[2] / "results/assistant_comparison"


def read_amber(tile):
    xs, ys = [], []
    for y in range(tile.height):
        for x in range(tile.width):
            if tile.getpixel((x, y)) == AMBER:
                xs.append(x)
                ys.append(y)
    if not xs:
        return "--"
    n = len(xs)
    covariance_numerator = n * sum(x * y for x, y in zip(xs, ys)) - sum(xs) * sum(ys)
    return ("L" if 2 * sum(xs) < n * tile.width else "R") + ("U" if covariance_numerator < 0 else "D")


def no_color(tile):
    # Use the same neutral value for both inks, regardless of their brightness.
    result = tile.copy()
    result.putdata([(80, 80, 80) if p in (AMBER, BLUE) else p for p in tile.get_flattened_data()])
    return result


def score():
    seed = (OUT / "seed.txt").read_text().strip()
    assert hashlib.sha256(seed.encode()).hexdigest() == "058dc06ca2876eb525b2f2794cff78d23122adbbd55730034620e48b380afdaf"
    cards = make(seed)
    png = OUT / "cards.png"
    assert hashlib.sha256(png.read_bytes()).hexdigest() == "707ab0fe7f4139bc46cec155d6c4b0e63831cd1729f8ff05c9593d0f97536553"
    image = Image.open(png).convert("RGB")
    assert sheet(cards).tobytes() == image.tobytes()
    with (OUT / "session_answers.tsv").open() as f:
        answers = {int(row["card"]): row["answer"] for row in csv.DictReader(f, delimiter="\t")}
    assert set(answers) == set(range(1, 17))
    rows, shapes, keys = [], {}, {}
    for i, (pair, _, truth) in enumerate(cards):
        col, row = i % COLS, i // COLS
        tile = image.crop((W * col, H * row, W * (col + 1), H * (row + 1)))
        removed = no_color(tile)
        shape_only = removed.crop((0, 30, W, H)).tobytes()  # Exclude card numbers.
        shapes.setdefault(pair, []).append(shape_only)
        keys.setdefault(pair, []).append(truth)
        rows.append(dict(card=i + 1, pair=pair + 1, key=truth, assistant=answers[i + 1],
                         pixel_rule=read_amber(tile), rule_after_color_removal=read_amber(removed)))
    for pair in shapes:
        a, b = keys[pair]
        assert shapes[pair][0] == shapes[pair][1] and a[0] != b[0] and a[1] != b[1]
    assert sorted([r["key"] for r in rows]) == sorted(["LU", "LD", "RU", "RD"] * 4)
    summary = {}
    for actor in ("assistant", "pixel_rule", "rule_after_color_removal"):
        side = sum(r[actor][0] == r["key"][0] for r in rows)
        tilt = sum(r[actor][1] == r["key"][1] for r in rows)
        a, b = side / len(rows), tilt / len(rows)
        den = 1 + a*a + b*b
        s = [2*a/den, 2*b/den, (den-2)/den]
        assert math.isclose(sum(p*p for p in s), 1)
        summary[actor] = {"cards": len(rows), "side_correct": side, "tilt_correct": tilt,
                          "joint_correct": sum(r[actor] == r["key"] for r in rows),
                          "abstentions": sum(r[actor] == "--" for r in rows), "DNE": [a, b],
                          "sphere": s}
    summary["same_answers"] = sum(r["assistant"] == r["pixel_rule"] for r in rows)
    summary["indistinguishable_silhouette_pairs"] = len(shapes)
    with (OUT / "scored.tsv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    score()
