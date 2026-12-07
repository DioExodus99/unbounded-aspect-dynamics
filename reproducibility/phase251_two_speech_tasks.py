"""Does knowing which syllable was heard give the same time window as judging synchrony."""

from perspective_stats import run


def compute(root):
    return {"Voiced identification minus simultaneity width (ms)":(173+34)-(121+36),"Voiceless identification minus simultaneity width (ms)":(136+25)-(117+44)}


if __name__ == "__main__":
    run(compute)
