"""Score the two signed-off response sheets against generated stimuli and paired replay."""
import csv
import hashlib
import json
import tempfile
from pathlib import Path
from PIL import Image
from cards import generate

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "results/assistant_comparison/report_replay"


def rows(path):
    with path.open() as file:
        return list(csv.DictReader(file, delimiter="\t"))


def score():
    with tempfile.TemporaryDirectory() as name:
        regenerated = Path(name)
        digest = generate(DATA / "seed.txt", regenerated)
        assert digest == "d1868c8a4c61983767ac5a8f2e06bb9f507799dd8e086588cfc02047beda1ad0"
        for file in ("board_a.png", "board_b.png", "key.tsv"):
            assert (regenerated / file).read_bytes() == (DATA / file).read_bytes()
    turns = {}
    for turn in ("A", "B"):
        image = Image.open(DATA / f"board_{turn.lower()}.png")
        reports = rows(DATA / f"round_{turn.lower()}.tsv")
        assert len(reports) == len({r["card"] for r in reports}) == 24
        answers = {r["card"]: r["answer"] for r in reports}
        paired = {}
        for row in rows(DATA / "key.tsv"):
            if row["round"] != turn:
                continue
            label = row["card"]
            slot = int(label[1:]) - 1
            x, y = slot % 4 * 160, slot // 4 * 84 + 53
            pixels = [image.getpixel((x + offset, y))[0] for offset in (42, 118)]
            assert sorted(pixels) == [0, 255]
            paired[int(row["pair"])] = (row["side"], answers[label], "LR"[pixels.index(0)], label)
        assert len(paired) == 24
        turns[turn] = paired
    records = []
    for pair in range(1, 25):
        a, b = (turns[t][pair] for t in ("A", "B"))
        records.append(dict(pair=pair, a_card=a[3], b_card=b[3], switched=int(a[0]!=b[0]),
                            a_side=a[0], b_side=b[0], a_answer=a[1], b_answer=b[1],
                            b_frozen=a[1], b_pixel=b[2]))
    with (DATA / "paired.tsv").open("w") as handle:
        writer = csv.DictWriter(handle, fieldnames=records[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    summary = {"round_a_correct":sum(r["a_side"] == r["a_answer"] for r in records)}
    for name, split in (("all", None), ("changed", 1), ("unchanged", 0)):
        cells = [r for r in records if split is None or r["switched"] == split]
        summary[name] = {"n":len(cells), **{v:sum(r[v] == r["b_side"] for r in cells)
                                             for v in ("b_answer", "b_frozen", "b_pixel")}}
    (DATA / "visual_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(summary)


if __name__ == "__main__":
    score()
