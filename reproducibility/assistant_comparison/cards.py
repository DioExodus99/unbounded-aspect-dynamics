"""Make sixteen color-swap cards. Each pair has identical stroke locations."""
import argparse
import hashlib
from pathlib import Path
import random

from PIL import Image, ImageDraw, ImageFont

W, H, COLS = 146, 102, 4
AMBER, BLUE = (210, 104, 18), (38, 81, 146)
BACKGROUND = (249, 248, 244)


def make(seed):
    rng = random.Random(seed)
    cards = []
    for pair in range(8):
        # Eight geometries. Reversing the color assignment reverses both answers.
        left_rises = bool(pair % 2)
        centers = [(x + rng.randint(-5, 5), 63 + rng.randint(-4, 4)) for x in (42, 105)]
        slopes = [rng.randint(12, 19) for _ in centers]
        for amber_left in (False, True):
            strokes = []
            for j, ((x, y), rise) in enumerate(zip(centers, (left_rises, not left_rises))):
                dy = -slopes[j] if rise else slopes[j]
                color = AMBER if (j == 0) == amber_left else BLUE
                strokes.append(((x - 17, y - dy, x + 17, y + dy), color))
            side = "L" if amber_left else "R"
            tilt = "U" if left_rises == amber_left else "D"
            cards.append((pair, strokes, side + tilt))
    rng.shuffle(cards)
    return cards


def sheet(cards):
    image = Image.new("RGB", (COLS * W, 4 * H), BACKGROUND)
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default(size=17)
    for i, (_, strokes, _) in enumerate(cards):
        x, y = (i % COLS) * W, (i // COLS) * H
        draw.rectangle((x+2, y+2, x+W-3, y+H-3), outline=(181, 185, 185))
        draw.text((x+9, y+6), f"{i+1:02}", font=font, fill=(24, 37, 48))
        for (x1, y1, x2, y2), color in strokes:
            draw.line((x+x1, y+y1, x+x2, y+y2), fill=color, width=7)
    return image


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed_file", type=Path)
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    seed = args.seed_file.read_text().strip()
    sheet(make(seed)).save(args.image)
    print("Seed SHA-256:", hashlib.sha256(seed.encode()).hexdigest())
    print("PNG SHA-256:", hashlib.sha256(args.image.read_bytes()).hexdigest())
