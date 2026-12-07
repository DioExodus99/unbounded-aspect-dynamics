"""Can repeated joint experience alter the next day’s sound-only percept."""
from timing_learning import tables
from perspective_stats import run


def compute(root):
    v=tables(root)
    a=v[5].set_index("mcg_factor")
    return {"People with any post-exposure S1 fusion response among habitual fusion perceivers":int(a.loc["FusPerceiver","fir_non0"]),"Fusion perceivers tested":int(a.loc["FusPerceiver","fir_n"]),"People with any among auditory perceivers":int(a.loc["AudPerceiver","fir_non0"]),"Auditory perceivers tested":int(a.loc["AudPerceiver","fir_n"]),"Post-test group gap in mean response rate (percentage points)":float(a.loc["FusPerceiver","fir_mean"]-a.loc["AudPerceiver","fir_mean"])}


if __name__ == "__main__":
    run(compute)
