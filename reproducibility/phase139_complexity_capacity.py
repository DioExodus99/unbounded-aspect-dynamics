"""Does a cortical perturbation give information when behavior is limited?."""

from perspective_stats import run


def compute(root):
    mcs_high,mcs_total=36,38
    uws_high,uws_total=9,43
    return {"Behaviorally minimally conscious above study cutoff":mcs_high/mcs_total,"Unresponsive wakefulness above cutoff":uws_high/uws_total,
            "Minimally conscious below cutoff":mcs_total-mcs_high,"Above-cutoff unresponsive patients":uws_high,"Original benchmark participants":150}


if __name__ == "__main__":
    run(compute)
