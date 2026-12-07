"""Does a well-powered visible-content study identify what makes vision conscious?."""

from perspective_stats import run


def compute(root):
    enrolled={"fMRI":120,"MEG":102,"intracranial":34};decoding={"fMRI":73,"MEG":65,"intracranial":29}
    return {"Participants across three acquisition modalities":sum(enrolled.values()),**{f"{k}, people in the cited category decoding analysis":v for k,v in decoding.items()},"Physical durations tested":3}


if __name__ == "__main__":
    run(compute)
