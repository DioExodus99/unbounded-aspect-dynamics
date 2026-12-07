# Phase 80 — Can the signal distinguish what was shown?

An alarm for an unusual event could announce that *something happened* without telling us whether the person saw a dog or a chair. We checked a more specific prediction. When the drawing was visible, could the brain pattern distinguish an animal from an object while the participant was occupied with a different task? The data are participant-level classification accuracies for the same 20 people and regions as Phases 78–79. [Study, supplemental Figure S4A](https://doi.org/10.1016/j.cub.2022.07.068) · [Classification data](https://osf.io/8zg6b/)

| Brain region | Animal vs object with category report | Animal vs object while counting disks | Visible vs strongly masked while counting disks (Phase 79) |
|---|---:|---:|---:|
| Frontal | 88.1% | 57.8% | 65.8% |
| Parietal | 86.1% | 80.0% | 86.4% |
| Occipital | 92.8% | 93.3% | 96.9% |
| Ventral temporal | 91.4% | 88.9% | 95.0% |

Both classification tasks have 50% chance. Their labels capture different distinctions, so the final column is a descriptive comparison. For animal versus object without target report, the person-bootstrap intervals were 50.0–65.6% in frontal cortex and 86.7–97.8% in occipital cortex. The original frontal test gave p = .07. Patterns in posterior visual regions carried category information when the category was irrelevant to the participant’s assigned task.

A classifier can exploit shape and other physical differences between these drawings. The scores do not distinguish automatic visual encoding from what a person consciously saw, nor do they identify a particular animal, image or memory. An account proposing one generic anomaly still needs to explain how specific visual content is encoded. [Code](../reproducibility/phase80_content.py) · [Results](../results/phase80_content.json)
