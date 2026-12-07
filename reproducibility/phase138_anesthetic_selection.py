"""How does arousability select whose experience enters an interview?."""

from perspective_stats import run


def compute(root):
    dex_reached,dex_total=18,23
    prop_reached,prop_total=10,24
    return {"First-attempt arousable, dexmedetomidine":dex_reached/dex_total,"First-attempt arousable, propofol":prop_reached/prop_total,
            "Absolute difference in first-attempt interview opportunity":dex_reached/dex_total-prop_reached/prop_total,
            "All interviews across repeated stages":93,"Fraction with experiences, rounded by authors":.84}


if __name__ == "__main__":
    run(compute)
