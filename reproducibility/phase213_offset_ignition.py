"""Does perception require the predicted prefrontal onset-and-offset waveform?."""

from perspective_stats import run


def compute(root):
    return {"Prefrontal sites examined":655,"Sites with preregistered onset-and-offset profile":0,"Prefrontal onset-responsive sites, selective or nonselective":99+24,"Sites matching the target profile in other regions":10}


if __name__ == "__main__":
    run(compute)
