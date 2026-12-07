"""Draw the assistant's displays. Decoding questions are generated separately."""
from hashlib import sha256
from pathlib import Path
import argparse
import itertools
from PIL import Image, ImageDraw

COLORS = {"R": "#bd3438", "B": "#2466ad", "G": "#25824c", "Y": "#d7a600"}
SLOPES = {"H": (15, 0), "V": (0, 15), "U": (12, -12), "D": (12, 12)}


def order(label, it):
    return sorted(it, key=lambda x: sha256(f"UAD1352v1/{label}/{x}".encode()).digest())


def truth():
    return {i: [(order(f"color/{i}/{j}", COLORS)[0], order(f"slope/{i}/{j}", SLOPES)[0])
                for j in range(3)] for i in range(1, 49)}


def questions():
    # Balance location, requested feature, and whether the memory policy kept it.
    settings = list(itertools.product(range(3), range(2), (False, True), range(4)))
    return dict(zip(range(1, 49), order("questions", settings)))


def draw(directory):
    directory.mkdir(parents=True, exist_ok=True)
    features = truth()
    for sheet in range(3):
        img = Image.new("RGB", (800, 360), "white")
        pen = ImageDraw.Draw(img)
        for k in range(16):
            i = 16*sheet+k+1
            x, y = 200*(k%4), 90*(k//4)
            pen.rectangle((x+2,y+2,x+197,y+87), outline="#b6b6b6")
            pen.text((x+8,y+7), f"{i:02d}", fill="black")
            for j, (c, s) in enumerate(features[i]):
                cx, cy = x+41+58*j, y+53
                dx, dy = SLOPES[s]
                pen.line((cx-dx,cy-dy,cx+dx,cy+dy), fill=COLORS[c], width=8)
        img.save(directory / f"sheet_{sheet+1}.png")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    draw(cli.parse_args().output)
