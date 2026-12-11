"""Generate and replay the masked forms from the stored deck seed."""
import csv
from hashlib import sha256
from itertools import product
from pathlib import Path
import random

DATA = Path(__file__).resolve().parents[2] / "results/assistant_comparison/event_memory"


def write(name, header, rows):
    with (DATA / name).open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def read(name):
    with (DATA / name).open() as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def build():
    seed = bytes.fromhex((DATA / "seed.txt").read_text().strip())
    rng = random.Random(int.from_bytes(seed, "big"))
    conditions = list(product(range(2), repeat=5))
    rng.shuffle(conditions)
    names = rng.sample(range(101, 998), len(conditions))
    symbols = ("sun", "moon")
    archive, prediction, recall, key = [], [], [], []
    for number, (event, route, edit, message_flip, replay) in zip(names, conditions):
        name = f"K{number}"
        observed, working, note = (symbols[i] for i in (event, event ^ edit, event ^ message_flip))
        archive.append((name, observed))
        panel = (name, observed if replay else "-", working, note)
        prediction.append((*panel, ("straight","reverse")[route]))
        recall.append(panel)
        key.append((name,event,route,edit,message_flip,replay))
    for items in (archive,prediction,recall):
        rng.shuffle(items)
    write("events.tsv", ("id","original"), archive)
    common = ("id","replay","working","note")
    write("prediction_form.tsv", (*common,"route"), prediction)
    write("recall_form.tsv", common, recall)
    write("key.tsv", ("id","event","route","edit","note_flip","replay"), key)
    return sha256(seed).hexdigest()


if __name__ == "__main__":
    print(build())
