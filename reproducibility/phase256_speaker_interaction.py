"""Do auditory and visual speaking styles combine additively for every talker."""
import numpy as np
from perspective_stats import run


def compute(root):
    # Rows are auditory fast/normal/clear. Columns are talker, then visual style.
    v=np.array([[16,11.3,10,16.7,10,6.7,36.7,22,25.7],
                [23.3,11,9,30.7,18,17.3,30,18,19.3],
                [22,9,5,37,24,12.3,62.3,39,41]]).reshape(3,3,3)

    delta=(v[2,:,2]-v[0,:,2])-(v[2,:,0]-v[0,:,0])
    return {name+" difference of differences (points)":float(x) for name,x in zip(("M.J.","P.B.","L.J."),delta)}


if __name__ == "__main__":
    run(compute)
