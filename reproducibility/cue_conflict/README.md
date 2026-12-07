# Reproduce Phases 953–1252

The [protocol](PROTOCOL.md) fixes the sampling, display order, category choices and score. This analysis uses the original Geirhos et al. public stimulus images and response CSVs at the pinned revision below. Run from the UAD repository root with Python 3.10+, Pillow and git. Supply an empty output directory.

```sh
git clone https://github.com/rgeirhos/texture-vs-shape.git ../texture-source
git -C ../texture-source checkout ccd0c01d42c0a8a834e90ec141e7f24fa915dc23
python reproducibility/cue_conflict/displays.py ../texture-source ../cue-displays
python reproducibility/cue_conflict/score.py ../texture-source ../cue-reproduction
python reproducibility/cue_conflict/check.py ../texture-source ../cue-reproduction/results/cue_conflict
diff -r notes/cue_conflict ../cue-reproduction/notes/cue_conflict
```

The three frozen assistant response tables in this repository are inputs. Rerunning the scorer reproduces the 300 item reports and seven result tables. It uses those observed answers. A new assistant run can give different answers. The display script preserves the original 224-pixel images and adds an item number above each on a contact sheet. Pillow font rasterization may vary by version. The answer key written by the display script is for scoring and should be kept away from the respondent.

The check script independently parses the human CSV filenames and recounts the target labels, all exact assistant–human matches and timeouts. It also recounts the full human source pool after excluding same-cue images. The reported assistant–human agreement compares one assistant answer with the ten human trials available for each image and task. The same-shape baseline pairs that answer with every *other* image of that shape within the condition, averages over those images and observers, then averages over the 100 assistant answers.

The original human study reported decisions after brief masked displays. This comparison used static contact sheets in one assistant conversation, with no independent model repetitions. Participant indices were used only within a human condition. Each source trial contributes once to its condition in the main series. The 1,200-image check includes those trials. See the [primary study](https://openreview.net/forum?id=Bygh9j09KX), [source repository](https://github.com/rgeirhos/texture-vs-shape/tree/ccd0c01d42c0a8a834e90ec141e7f24fa915dc23) and [series interpretation](../../notes/CUE_CONFLICT_953_1252.md).
