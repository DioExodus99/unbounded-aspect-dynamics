"""Is the site-by-content dissociation supported by a direct interaction test."""

from perspective_stats import run


def compute(root):
    def partial_eta(f,df_error):return f/(f+df_error)
    return {"Partial eta squared, fusion vs congruent accuracy by site":partial_eta(5.15,20),"Partial eta squared, congruent advantage over audio-only by site":partial_eta(.07,20)}


if __name__ == "__main__":
    run(compute)
