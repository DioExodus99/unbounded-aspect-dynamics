"""Does the voice retain an independent influence when visual articulation is fixed."""
import numpy as np
from perspective_stats import run


def compute(root):
    # Rows are auditory fast/normal/clear. Columns are talker, then visual style.
    v=np.array([[16,11.3,10,16.7,10,6.7,36.7,22,25.7],
                [23.3,11,9,30.7,18,17.3,30,18,19.3],
                [22,9,5,37,24,12.3,62.3,39,41]]).reshape(3,3,3)

    return {f"Visual {style}, clear minus fast voice in b reports (points)":float((v[2,:,j]-v[0,:,j]).mean()) for j,style in enumerate(("fast","normal","clear"))}


if __name__ == "__main__":
    run(compute)
