# When a picture offers two answers

Phases 953–1252 test which cue people and an assistant can report when an object's shape and its surface pattern point to different categories. The source is the [Geirhos et al. experiment](https://openreview.net/forum?id=Bygh9j09KX) and its [public images and response files at a fixed revision](https://github.com/rgeirhos/texture-vs-shape/tree/ccd0c01d42c0a8a834e90ec141e7f24fa915dc23). The paper's overall findings were known when this protocol was written. The assistant's responses to the selected items will be entered before inspecting the answer key, condition-specific human responses or benchmark scores.

## Stimuli and order

One hundred conflicting source images are selected by the accompanying script. There is one member of each of 100 ordered category pairs, six or seven occurrences of each category on each side. No choice depends on human outcomes. Two source filenames seen during format checks are excluded. Three passes use the same image files, 224 × 224 pixels apiece, on shuffled and renumbered contact sheets. One conversation supplies all answers, with an unrestricted viewing interval. The study and purpose are known to the assistant. Each sheet shows only item numbers and pictures.

1. Name the object category that best describes each image. Guess if unsure. Use a single category from airplane, bear, bicycle, bird, boat, bottle, car, cat, chair, clock, dog, elephant, keyboard, knife, oven, truck.
2. After all 100 ordinary labels are frozen, name the object indicated by its overall shape on 50 images. On the other 50 name the category whose surface pattern or texture was used. The allowed answers are the same.
3. Swap the instructions for each image and reshuffle the display order. Freeze all remaining answers before scoring.

The two directed tasks always follow neutral labeling. Half the images receive shape first, half texture first. Prior responses, seeing multiple images together, and knowing the research question can influence later answers. The original study used separate instruction experiments, a brief individual display and a mask. No assistant confidence rating, model activations, neural tissue measurement or direct experience report is part of this protocol.

## Quantities

For neutral labels, score a shape match, a texture match and neither. For directed labels, score the requested cue, the competing cue and neither. The primary DNE reading in each phase is [assistant target match | proportion of human trials matching that target] with shape used as the designated neutral target. Retain texture, other categories and timeouts in separate columns. Count all recorded human trials, with a second denominator excluding timeouts. Inspect human identifiers within each condition and verify the filename and category against the source, without assuming identities carry across experiments. Run a separate conditional neutral shape-bias calculation among matches to either cue, reporting its denominator. Use equal image weights for the primary averages.

Compare neutral and directed cue-matching rates on the same 100 images. Count cases where the assistant chooses different labels and gets both directed targets. For the human data calculate per-image marginal rates in each condition. Group marginals cannot identify who could report both cues. Report agreement with a randomly drawn human choice on each image. Compare this with an image-shuffled benchmark preserving response distributions within the same task and shape category. The benchmark measures information beyond knowing the shape category alone. Keep item, observer, and conversation counts explicit.

For each DNE right reading h use the Phase 52 positive coordinate 2^h, with one unit equal to a full probability. Verify that the logarithm of its geometric mean returns the arithmetic mean of h. The three passes give 300 numbered comparisons and 100 distinct pictures. Their shared photographs, people and assistant session preclude treating them as 300 independent experiments.
