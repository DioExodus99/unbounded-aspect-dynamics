"""Is sustained posterior gamma-phase synchrony necessary in the tested visual task?."""

from perspective_stats import run


def compute(root):
    return {"Low edge of observed brief posterior phase effect (Hz)":2,"Upper edge of observed brief phase effect (Hz)":25,"Longest display duration (s)":1.5,"Reported upper duration of example effect (s)":.75,"Minimum MEG Bayes factor favoring the gamma null (reported as greater than)":3}


if __name__ == "__main__":
    run(compute)
