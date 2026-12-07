"""What does timing change about experience."""
from phase290_flash_fission import compute as flash_rates
from perspective_stats import run


def compute(root):
    v=flash_rates(root)
    result={}
    for setting,label in [("lab","left"),("online","right")]:
        near=v[setting+" second-flash reports at 100 ms"]["estimate"]
        far=v[setting+" at 400 ms"]["estimate"]
        delta=100*(near-far);check=v[setting+" paired near minus far"]
        assert abs(delta-100*check["estimate"])<1e-10
        result[f"DNE {label}: {setting} change (percentage points)"]={"n":check["n"],"estimate":delta,"interval":[100*x for x in check["interval"]]}
    return result


if __name__ == "__main__":
    run(compute)
