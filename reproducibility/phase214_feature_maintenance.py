"""Does every feature stay decodable for as long as its object is present?."""

from perspective_stats import run


def compute(root):
    longest=1.5;reported_decay=.5
    return {"Longest stimulus presentation (s)":longest,"Approximate end of reported posterior face-orientation information (s)":reported_decay,"Remaining display interval (s, approximate)":longest-reported_decay}


if __name__ == "__main__":
    run(compute)
