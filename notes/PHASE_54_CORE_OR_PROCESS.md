# Phase 54 — Does experience require a particular physical core?

A person can report pain after losing both insulae, regions whose stimulation can elicit pain in other people. This gives a direct answer about one proposed seat of feeling. Someone can have a felt experience with those structures absent. A different indispensable structure, or a core whose function can move, remains possible. Joe Lewis proposed a core within each individual. The choice of the insula as a first test belongs to this analysis. [Bilateral lesion case](https://doi.org/10.1093/cercor/bhs077) · [Stimulation study](https://doi.org/10.1016/j.pain.2009.07.014)

## The observation that makes the models disagree

Let $C=1$ mean that a **named physical structure** is available and $P=1$ that a **specified organization of activity** is running. Let $E=1$ mean there is something the person experiences at that moment. A persistent core can do work, so the fair comparison lets the core model require activity, too. In the first model, $E=CP$. In the second, $E=P$ and other tissue could carry the activity. These are deliberately strong, testable versions of two ideas. A core defined as a functional role that other tissue can take over already fits the second model.

| Named structure available | Specified activity running | Structure and activity required | Activity sufficient across carriers |
|---|---|---|---|
| No | No | No experience | No experience |
| **No** | **Yes** | **No experience** | **Experience** |
| Yes | No | No experience | No experience |
| Yes | Yes | Experience | Experience |

The difference between predictions is $P-CP=P(1-C)$. Thus every observation where the two disappear together leaves them tied, however many observations we collect. Using the project's dual numerical convention, the pair of predictions is $[CP\mid 2^P]$. In the distinguishing row it is $[0\mid2]$, which decodes to 0 and 1. These numbers are model predictions. Neither is a reading taken from a person's mind. [Dual arithmetic](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md) · [Full calculation](../results/phase54_core_process.json)

## Two human observations about the same feeling

**With the insula present.** Mazzola and colleagues reported pain during 49 of 472 insular stimulations. Across people, 38 of 142 patients reported pain evoked this way. Those are 10.4% per stimulation and 26.8% per patient when computed from the counts. The paper prints 10.5% for the first fraction. These observations support a contribution to pain in an intact, connected system. Repeated stimulations in one person do not constitute independent patients. [Original stimulation study](https://doi.org/10.1016/j.pain.2009.07.014)

**With both insulae absent.** Damasio and colleagues documented complete bilateral insular destruction in patient B. He described pain when adhesive tape pulled his hair and expressed pleasure during familiar social activities. His episodic memory was severely impaired. He could still describe what he felt at the time. Taking the anatomical assessment and these reports at face value, even one such case contradicts a universal requirement for surviving insular tissue. Other tissue survived, the observations were made after injury, and the process responsible was unmeasured. Its identity and the role of recovery remain open. [Anatomy, behavioral observations and interview](https://pmc.ncbi.nlm.nih.gov/articles/PMC3657385/)

The formal consequence for B. is stronger on one side than the other. With $C=0$, neither possible value of $P$ lets the fixed-insula model explain $E=1$. The transferable-process model can explain it if $P=1$. That last value is a requirement of the explanation. The lesion study supplies no independent confirmation of it. A model requiring activity plus a different surviving core can explain the same report.

## Why a physical core elsewhere remains a live possibility

Fischer and colleagues compared 12 coma-causing brainstem lesions with 24 brainstem lesions without coma. A small area in the upper pons was involved in 10 of the 12 coma lesions, and only at the edge of one of the 24 comparison lesions. The authors identified the area in this same case-control sample. These counts describe lesion overlap within selected groups. They do not estimate the chance of coma after a new injury. Damage here could disrupt a structure supporting arousal and the wider activity that depends on it at the same time. That observation is compatible with either model in the table. Clinical coma also supplies no contemporaneous first-person report. [Original lesion and network study](https://doi.org/10.1212/WNL.0000000000003404)

## A test that could change the verdict

Use existing clinical records with a predefined anatomical target. Specify the proposed activity and its measurement before examining reports. For example, one concrete version of the process hypothesis predicts that the capacity for a complex response spreading across cortex is sufficient across carriers. A published independent measure for this capacity is the perturbational complexity index (PCI). Its meaning here is limited to the activity it measures. Calibrate its threshold separately and obtain reports independently of the score. Check sensory access, comprehension, memory and a usable response channel. Seek repeated measurements and comparison patients with similar injuries sparing the target. [Independent PCI benchmark](https://pubmed.ncbi.nlm.nih.gov/27717082/)

- A credible contemporaneous report after verified complete loss of the named target counts against that physical requirement. Detecting the prespecified activity at the same time would also support the proposed process.
- If people with the target absent repeatedly describe no experience for the sampled interval despite preserved activity, while matched target-intact people describe experience through equally reliable channels, the difference would favor an additional role for the target. Recall failure and imperfect activity measurement remain alternatives. Silence or inability to communicate leaves the outcome unknown.
- If the target and the measured activity always fail together, neither account wins. If the measured activity is absent during a credible experience report, the specific activity criterion needs revision, even if experience ultimately depends on some other process.

## The remaining question about the individual

The existence of experience now, the capacity to have experience across years, and the identity of the subject across an interruption are three different claims. B. illustrates why that distinction matters. Someone with great difficulty remembering an earlier event can still feel what is happening now. Evidence of feeling before and after a gap supplies two endpoints. To test whether the same private point of view continued across that gap, the core proposal must predict an independently observable difference between uninterrupted persistence and loss followed by recovery. If both histories yield identical measurements and reports, those data cannot choose between them.

[Analysis plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/e69ff15f18d9eb775eb0850a31efa53934ebf2e8/notes/PHASE_54_CORE_PROCESS_PLAN.md) · [Python reproducer](../reproducibility/phase54_core_process.py) · [Machine-readable results](../results/phase54_core_process.json)

```bash
python3 reproducibility/phase54_core_process.py
```

This is a secondary analysis of published observations and an exact comparison of model predictions.
