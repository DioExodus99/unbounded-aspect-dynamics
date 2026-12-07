"""Compare the view-from-above bias after reversing which color denotes it."""
import numpy as np
from phase86_constant_image import command, online, summary


def compute(root):
    df, _, _ = online(root)
    cube = df[df.family.eq("Cube")].groupby(["person","image","mapping"])[["first_pure_s","pure_s"]].sum().reset_index()
    cube = cube[cube.pure_s.gt(0)].copy()
    green = cube.first_pure_s / cube.pure_s
    above_green = cube.image.eq("ViewFromAboveGreen")
    cube["above"] = np.where(above_green, green, 1-green)
    cube["above_on_index"] = above_green.eq(cube.mapping.str.contains("GreenIndex"))
    return {"all":summary(cube.above),
            "by_color":{k:summary(g.above) for k,g in cube.groupby("image")},
            "by_index_finger_reports_above":{str(k):summary(g.above) for k,g in cube.groupby("above_on_index")}}


if __name__ == "__main__":
    command(compute)
