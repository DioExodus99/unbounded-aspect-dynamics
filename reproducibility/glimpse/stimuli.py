"""Make the labeled display sheets. The generated answer key is written separately."""
import argparse
import csv
import itertools
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

LEVELS = (0, 7, 14, 28, 56)


def generate(out):
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(653952)
    settings = list(itertools.product(LEVELS, "LR", ("up", "down"), range(3)))
    rng.shuffle(settings)
    x, y = np.meshgrid(np.arange(48)-23.5, np.arange(48)-23.5)
    envelope = np.exp(-(x*x+y*y)/(2*10**2))
    records = []
    for i,(amp, side, tilt, _) in enumerate(settings):
        if i % 10 == 0:
            sheet = Image.new("RGB", (450, 520), "white")
            draw = ImageDraw.Draw(sheet)
        dx, dy = (i%2)*225, (i%10//2)*104
        draw.text((dx+4, dy), str(893+i), fill="black")
        patches = rng.normal(127.5,24,(2,48,48))
        phase = rng.uniform(0,2*np.pi)
        # x+y is constant along a line rising to the right in screen coordinates.
        coordinate = x+y if tilt=="up" else x-y
        patches["LR".index(side)] += amp*envelope*np.cos(2*np.pi*coordinate/(8*np.sqrt(2))+phase)
        for j, patch in enumerate(patches):
            image = Image.fromarray(np.clip(np.rint(patch),0,255).astype("uint8"))
            sheet.paste(image.resize((86,86),Image.Resampling.NEAREST),(dx+4+j*91,dy+14))
        records.append([893+i,amp,side,tilt])
        if i % 10 == 9:
            sheet.save(out/f"sheet_{i//10+1}.png")
    with (out/"key.tsv").open("w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(["phase","amplitude","assigned_side","assigned_tilt"])
        w.writerows(records)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    generate(parser.parse_args().output)
