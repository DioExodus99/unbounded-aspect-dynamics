"""Re-evaluate directed modulation when temporal distance from a report is matched."""
import h5py
from phase86_constant_image import command, checked
from phase90_prior_stability import IMAGES
from phase93_feedback import compare


def compute(root):
    with h5py.File(checked(root, "Data.mat")) as f:
        return {image:{str(cutoff):compare(f,image,"Preferred_NonPreferred_MatchedDistance",cutoff)
                       for cutoff in (975,990)} for image in IMAGES}


if __name__ == "__main__":
    command(compute)
