"""Does speech articulation affect hearing when the auditory style is held constant."""
import numpy as np
from perspective_stats import run


def compute(root):
    # Rows are auditory fast/normal/clear. Columns are talker, then visual style.
    v=np.array([[16,11.3,10,16.7,10,6.7,36.7,22,25.7],
                [23.3,11,9,30.7,18,17.3,30,18,19.3],
                [22,9,5,37,24,12.3,62.3,39,41]]).reshape(3,3,3)

    return {f"Auditory {style}, fast minus clear face in b reports (points)":float((v[i,:,0]-v[i,:,2]).mean()) for i,style in enumerate(("fast","normal","clear"))}


if __name__ == "__main__":
    run(compute)
