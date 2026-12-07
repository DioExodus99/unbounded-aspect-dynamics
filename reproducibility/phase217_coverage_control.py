"""Was there equal opportunity to find frontal and early visual coupling?."""

from perspective_stats import run


def compute(root):
    visual,frontal=12,472
    return {"Localized V1/V2 electrodes":visual,"Localized prefrontal electrodes":frontal,"Prefrontal-to-V1/V2 sampling ratio":frontal/visual,"People in face-selective V1/V2 DFC example":4,"People in face-selective frontal DFC example":19}


if __name__ == "__main__":
    run(compute)
