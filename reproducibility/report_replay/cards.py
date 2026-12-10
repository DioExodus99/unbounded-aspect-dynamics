"""Generate or reproduce two anonymous, shuffled visual boards from one seed."""
import argparse
import csv
import hashlib
import itertools
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def generate(seed_file, output):
    seed = bytes.fromhex(seed_file.read_text().strip())
    rng = random.Random(int.from_bytes(seed, "big"))
    output.mkdir(parents=True, exist_ok=True)
    pairs = list(itertools.product("LR", repeat=2)) * 6
    rng.shuffle(pairs)
    font = ImageFont.load_default(size=21)
    with (output / "key.tsv").open("w") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["round", "card", "pair", "side"])
        for turn in (0, 1):
            order = list(range(len(pairs)))
            rng.shuffle(order)
            image = Image.new("RGB", (640, 504), "white")
            draw = ImageDraw.Draw(image)
            for pos, pair in enumerate(order):
                x, y = pos % 4 * 160, pos // 4 * 84
                side = pairs[pair][turn]
                label = f'{"AB"[turn]}{pos + 1:02d}'
                draw.rectangle((x + 2, y + 2, x + 157, y + 81), outline="gray")
                draw.text((x + 58, y + 4), label, font=font, fill="black")
                for offset, value in ((42, "L"), (118, "R")):
                    draw.ellipse((x + offset - 10, y + 43, x + offset + 10, y + 63),
                                 outline="black", fill="black" if value == side else "white", width=2)
                writer.writerow(["AB"[turn], label, pair + 1, side])
            image.save(output / f'board_{"ab"[turn]}.png')
    return hashlib.sha256(seed).hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("seed", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print(generate(args.seed, args.output))
