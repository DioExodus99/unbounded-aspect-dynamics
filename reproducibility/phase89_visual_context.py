"""Test spatial context within each observer of the face-vase illusion."""
from phase86_constant_image import command, online, summary


def compute(root):
    df, _, _ = online(root)
    group = df[df.family.eq("FaceVase") & df.block.eq("location")]
    totals = group.groupby(["person","place"])[["first_pure_s","pure_s"]].sum()
    shares = (totals.first_pure_s / totals.pure_s).unstack()
    complete = shares[["Top","Bottom","Left","Right"]].dropna()
    vertical = complete[["Top","Bottom"]].mean(axis=1)
    horizontal = complete[["Left","Right"]].mean(axis=1)
    return {"starting_people":group.person.nunique(),"vertical_vase_fraction":summary(vertical),
            "horizontal_vase_fraction":summary(horizontal),"vertical_minus_horizontal":summary(vertical-horizontal)}


if __name__ == "__main__":
    command(compute)
