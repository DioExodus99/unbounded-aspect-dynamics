"""Reconstruct the three numbered contact sheets used for the vision responses."""
import argparse
import io
from pathlib import Path

import pyarrow.parquet as pq
from PIL import Image, ImageDraw

from items import load_sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    keys, _ = load_sources(args.source_dir)
    images = pq.read_table(args.source_dir / "cifar_test.parquet", columns=["img"])["img"]
    args.output.mkdir(exist_ok=True, parents=True)
    for block in range(3):
        sheet = Image.new("RGB", (620, 556), "white")
        draw = ImageDraw.Draw(sheet)
        for offset, key in enumerate(keys["vision"][20*block:20*(block+1)]):
            picture = Image.open(io.BytesIO(images[key].as_py()["bytes"])).convert("RGB")
            x, y = (offset % 5)*124, (offset // 5)*139
            sheet.paste(picture.resize((120, 120), Image.Resampling.NEAREST), (x, y))
            draw.text((x+47,y+120), str(353+20*block+offset), fill="black")
        sheet.save(args.output / f"sheet{block}.png")


if __name__ == "__main__":
    main()
