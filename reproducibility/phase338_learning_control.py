"""Did listeners simply start giving the same syllable to unrelated sounds."""
from timing_learning import tables
from perspective_stats import run


def compute(root):
    v=tables(root)
    a=v[18].set_index("day_type");b=v[19].set_index("day_type")
    return {"Untrained accuracy change, post minus pre (percentage points)":100*(a.at["post","resp_A"]/a.at["post","n_responses"]-a.at["pre","resp_A"]/a.at["pre","n_responses"]),"Other-talker baba target reports before":int(b.at["pre","resp_F"]),"After":int(b.at["post","resp_F"]),"Other-talker trials per test":int(b.at["post","n_responses"])}


if __name__ == "__main__":
    run(compute)
