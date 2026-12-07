"""Select the source images and render three shuffled passes without cue labels."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
from pathlib import Path
import re
import subprocess

from PIL import Image, ImageDraw

SOURCE = "ccd0c01d42c0a8a834e90ec141e7f24fa915dc23"
TASKS = ("neutral", "shape", "texture")
CATEGORIES = "airplane bear bicycle bird boat bottle car cat chair clock dog elephant keyboard knife oven truck".split()
EXCLUDED = {"elephant7-car3.png", "boat1-truck3.png"}  # exposed in source-format checks


def digest(s):
    return hashlib.sha256(("UAD-953-v1/" + s).encode()).hexdigest()


def write_table(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def select(source):
    head = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip()
    if head != SOURCE:
        raise ValueError("Use the pinned source commit in PROTOCOL.md")
    folders = source / "stimuli/style-transfer-preprocessed-512"
    groups = defaultdict(list)
    for path in folders.glob("*/*.png"):
        a, b = re.fullmatch(r"([a-z]+)\d+-([a-z]+)\d+\.png", path.name).groups()
        if a != b and path.name not in EXCLUDED:
            groups[a, b].append(path)
    cats = sorted(CATEGORIES, key=lambda x: digest("categories/" + x))
    images = []
    for offset in range(1, 8):
        for i, a in enumerate(cats if offset < 7 else cats[:4]):
            b = cats[(i + offset) % len(cats)]
            path = min(groups[a, b], key=lambda x: digest("selection/" + x.name))
            images.append(dict(file=path.name, shape=a, texture=b))
    assert len({r["file"] for r in images}) == 100
    for task in ["shape", "texture"]:
        assert set(Counter(r[task] for r in images).values()) == {6, 7}
    crossover = sorted(images, key=lambda x: digest("crossover/" + x["file"]))
    shape_first = {r["file"] for r in crossover[:50]}
    records = []
    for t, task in enumerate(TASKS):
        ordered = sorted(images, key=lambda x: digest(task + "/" + x["file"]))
        for i, record in enumerate(ordered):
            first = record["file"] in shape_first
            wave = 1 if task == "neutral" else (2 if (task == "shape") == first else 3)
            records.append(dict(phase=953 + 100*t+i, task=task, wave=wave, **record))
    return records


def display(source, out):
    out.mkdir(parents=True, exist_ok=True)
    records = select(source)
    write_table(out / "key.tsv", records)
    for wave in (1, 2, 3):
        for task in TASKS:
            block = [r for r in records if r["wave"] == wave and r["task"] == task]
            for start in range(0, len(block), 25):
                sheet = Image.new("RGB", (5*228, 5*246), "white")
                draw = ImageDraw.Draw(sheet)
                for j, r in enumerate(block[start:start+25]):
                    path = source/"stimuli/style-transfer-preprocessed-512"/r["shape"]/r["file"]
                    x, y = j%5*228, j//5*246
                    draw.text((x+4,y+2), str(r["phase"]), fill="black")
                    with Image.open(path) as source_image:
                        assert source_image.size == (224,224)
                        sheet.paste(source_image.convert("RGB"), (x+2,y+19))
                sheet.save(out / f"wave{wave}_{task}_{start//25+1}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    display(args.source, args.output)
