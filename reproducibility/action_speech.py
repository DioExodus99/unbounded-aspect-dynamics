"""Load the complete behavioral blocks of the two public Gonzales et al. experiments."""
import hashlib
import json
import re
import urllib.request
from functools import lru_cache
from pathlib import Path

import pandas as pd
from perspective_stats import mean

MANIFEST = Path(__file__).parent / "action_sources" / "speech_files.json"
FAMILY = ("d", "t", "th")


def prefix(text):
    text = text.lower().strip()
    if text.startswith(("th", "sh")):
        return text[:2]
    return "k" if text.startswith("c") else text[:1]


@lru_cache(maxsize=1)
def trials(root):
    folder = root / "speech_logs"
    folder.mkdir(exist_ok=True, parents=True)
    complete = {}
    for rec in json.loads(MANIFEST.read_text()):
        path = folder / rec["name"]
        if not path.exists():
            with urllib.request.urlopen(rec["url"], timeout=90) as response:
                raw = response.read()
            if hashlib.sha256(raw).hexdigest() != rec["sha256"]:
                raise ValueError(f"Download checksum mismatch for {path.name}")
            path.write_bytes(raw)
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != rec["sha256"]:
            raise ValueError(f"Checksum mismatch for {path.name}")
        exp = rec["experiment"]
        person = int(re.search(r"-\d*s(\d+)", path.name, re.I)[1])
        block = re.search(r"block(1|2\.[1-5])\.log$", path.name, re.I)[1]
        stimuli, responses = {}, {}
        for line in raw.decode("latin-1").splitlines():
            cells = line.split("\t")
            if len(cells) >= 4 and cells[2] == "Video":
                stimuli[int(cells[1])] = cells[3].removesuffix(".avi")
            elif len(cells) >= 4 and cells[2] == "Text Input":
                responses[int(cells[1])] = prefix(cells[3])
        expected = 54 if exp == 1 else (72 if block == "1" else 81)
        if len(stimuli) != expected or stimuli.keys() != responses.keys():
            continue
        key = (exp, person, block)
        if key in complete:
            raise ValueError(f"Multiple complete blocks for {key}")
        rows = []
        for idx, code in stimuli.items():
            tokens = re.findall(r"([a-z]+)(\d+)", code.lstrip("A"))
            if block == "1":
                mode = "V"
                assert len(tokens) == 1
            else:
                assert len(tokens) == 2
                # Talker 2 uses underscores for most visible tokens, except sha.
                # The only two-sound conditions in that experiment are ba+ba, ba+da, ba+ga.
                if exp == 1:
                    sound_only = code.startswith("A")
                else:
                    sound_only = "_" not in code and tokens[1][0] in ("ba", "da", "ga")
                mode = "A" if sound_only else "AV"
            (first, exemplar), (second, _) = tokens[0], tokens[-1]
            rows.append((exp, person, block, idx, mode, first, int(exemplar), second, responses[idx]))
        complete[key] = rows
    expected_blocks = {1:6, 2:5}
    rows = [row for (exp, person, block), group in complete.items()
            if sum((e,p)==(exp,person) for e,p,b in complete)==expected_blocks[exp] for row in group]
    d = pd.DataFrame(rows, columns=["experiment","person","block","trial","mode","first","exemplar","second","answer"])
    # Check stimulus-class assignments against the full crossed talker-2 design.
    if not d.loc[(d.experiment==2)&(d["mode"]=="AV")].groupby(["person","second"]).size().eq(36).all():
        raise ValueError("Unexpected second-experiment audiovisual class count")
    return d


def rates(d, mode, second, answer=FAMILY, first="ba", block=None):
    use = (d["mode"] == mode) & (d.second == second)
    if mode != "V":
        use &= d["first"] == first
    if block is not None:
        use &= d.block == block
    v = d.loc[use]
    return v.answer.isin(answer).groupby(v.person).mean()


def studies(root):
    return trials(root).groupby("experiment")
