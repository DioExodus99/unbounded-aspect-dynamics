"""Can changing a cortical site change the reported color of the scene?."""

from perspective_stats import run


def compute(root):
    objects,color_sites=4,2
    color_reports,color_trials=8,8
    face_changes,face_trials=3,3
    assert color_trials==objects*color_sites
    return {"Objects viewed at each color site pair":objects,"Color-preferring site pairs":color_sites,"Color changes per color-site trial":color_reports/color_trials,
            "Trials with vivid color change":color_reports,"Face-viewing trials reporting a face change at face-selective site":face_changes,
            "Face-viewing trials at that site":face_trials,"Independent human observers":1}


if __name__ == "__main__":
    run(compute)
