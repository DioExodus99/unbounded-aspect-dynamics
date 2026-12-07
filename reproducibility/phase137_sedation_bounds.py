"""What can an uninterpretable awakening tell us about experience?."""

from perspective_stats import run


def compute(root):
    yes,no,unknown=24,5,23
    n=yes+no+unknown
    return {"Attempted awakenings":n,"Participants in source study":20,"Positive among interpretable":yes/(yes+no),
            "Lower affirmative fraction across all attempts":yes/n,"Upper affirmative fraction across all attempts":(yes+unknown)/n,
            "Uninformative fraction":unknown/n}


if __name__ == "__main__":
    run(compute)
