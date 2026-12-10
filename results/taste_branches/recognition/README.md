# Does naming salt on its own carry over to a mixture?

**Phases 55,205–60,204 · December 10, 2026**

Among people who described the beginning of a sip *after tasting it*, those who had named salt in a simple sample showed a larger difference between recipes with and without early programmed salt. In two other panels, people reported tastes live. One estimate pointed in the same direction and the other pointed the opposite way. Both live estimates had wide intervals. A correct answer on the simple sample is an interesting thing to record in a pilot. These data give too little reason to use it to decide who can participate.

## The main comparison, in everyday terms

The 49-person recall panel tasted the same 14 original mixture recipes. Of those 49 people, 29 had also received simple salt. On their first listed salt sample, 22 named it exactly (other descriptors were allowed) and seven did not. Two recipes included salt in the first ten programmed seconds. Twelve had none in those seconds. For each person, we compared how often they later described the beginning as salty under each condition. Recall periods were chosen by tasters. Only the pump program has a measured ten-second boundary.

| Simple salt sample | People | “Salty” beginning when salt was programmed early | “Salty” beginning when salt was absent early | Within-person difference, averaged across people |
| --- | ---: | ---: | ---: | ---: |
| Named salt | 22 | 21/44 reports (47.7%) | 30/264 (11.4%) | +36.4 percentage points |
| Gave another answer | 7 | 1/14 reports (7.1%) | 11/84 (13.1%) | −6.0 percentage points |

The difference between those two group contrasts was **+42.3 percentage points**, approximate 95% interval **+15.2 to +69.5**. The large difference arose mainly on the two recipes that delivered salt early. The seven-person comparison group and the two positive recipes limit generalization. The interval describes variation across people conditional on these recipes. Selecting only people who encountered the simple salt stimulus once left 16 exact namers and three others. The contrast was +49.1 points (interval +14.3 to +84.0). Three of the four primary participant subsets could be compared. The fourth contained seven recognizers and no comparison group.

## What changed with the reporting task?

| How the person answered | Eligible people (named / other) | Difference between groups' early-salt contrasts | Approximate 95% interval |
| --- | ---: | ---: | ---: |
| Recalled the beginning after tasting | 22 / 7 | +42.3 pp | +15.2 to +69.5 pp |
| Selected the dominant taste live | 23 / 7 | +29.6 pp | −9.1 to +68.4 pp |
| Checked all applicable tastes live | 25 / 5 | −16.0 pp | −47.1 to +15.1 pp |

![Group contrasts with 95 percent intervals in the three reporting panels](salt_panels.png)

Different people used the three methods. The sign change cannot establish that the instructions caused it. The live rules use the first third of each person's reporting time. That clock starts with their first selection. For all three methods, a report in an apparently salt-free pump period can also reflect timing, co-ingredients, memory, or how a participant chose a description.

The primary recall result also did little for forecasting an unseen individual's answer. Adding the simple salt result to recipe-specific forecasts reduced mean squared probability error from 0.12703 to 0.12646, a gain of 0.00057. When the baseline already accounted for the person's naming of other simple tastes, adding the salt result increased the error from 0.12899 to 0.13248. The adjusted gain was negative in all three panels. Treat the group contrast and the prediction of an individual as different questions. [Underlying rates, fold counts and predictions](summary.json)

## A related check in a separate dataset

In Zhang's 68-person dataset, we asked whether someone who could recognize salt at a lower concentration also rated adjacent doses more consistently in increasing order. Of 1,902 usable within-person, within-series dose comparisons, 1,821 went in the expected direction, 46 tied and 35 reversed. Ordering scores clustered near the top. The rank correlation between the recognition threshold and each person's ordering score was **−0.086**, with a participant-bootstrap interval of **−0.331 to +0.164**. This task gave little evidence that an individual's recognition threshold ranks their consistency. It measures a different skill from naming a single taste and describing a complex mixture. [Companion calculation](companion.json) · [Original Zhang data, CC BY 4.0](https://data.mendeley.com/datasets/b8w4vwgdnn/1)

## Decision for the next experiment

A pilot can retain everyone, record a simple salt description, and ask the same participants about the same delivery programs using both reporting methods in counterbalanced sessions. Start with blinded early-salt and matched comparison programs, keeping total salt, liquid flow, temperature and other ingredients fixed. Retain an identical-program repeat. Testing whether early delivery changes the experience also requires checking whether the salt actually reaches the mouth earlier and whether sampling interferes with tasting. The present archive links a person's two reports and the pump settings. It contains no same-trial measurement of sodium in the mouth, neural signal, or direct observation of a point of view arising.

## Browse all 5,000 phases

Four reports or predictions are checked per phase, one within each participant subset. All 5,000 specifications were evaluated. Of these, 4,800 had a computable pooled comparison and 200 lacked a recognition group. All 200 involved requiring “basil” to be the sole exact answer in a live panel, where nobody qualified. Of the 20,000 fold checks, 17,160 yielded a number. Small or empty subgroups are visible in the tables. Reusing people, mixtures and reporting rules makes these related analyses, and the number of rows does not increase the number of participants.

The pages are ordered by simple stimulus, recognition rule, mixture descriptor, report method, time window and question. Each row includes the question, parents, group sizes, component estimates, four checks, eligibility counts and recoverable UAD spherical coordinates. The [phase reader](../../../reproducibility/taste_recognition/phase.py) gives the eight perspectives and explains unsupported results. The ordinary estimates and formal spherical identity can be checked independently. [Frozen protocol](../../../reproducibility/taste_recognition/PROTOCOL.md) · [Replay and verification](../../../reproducibility/taste_recognition/README.md)

| Simple stimulus | 250-phase files |
| --- | --- |
| Salty | [55,205–55,454](phases_55205_55454.tsv) · [55,455–55,704](phases_55455_55704.tsv) · [55,705–55,954](phases_55705_55954.tsv) · [55,955–56,204](phases_55955_56204.tsv) |
| Sweet | [56,205–56,454](phases_56205_56454.tsv) · [56,455–56,704](phases_56455_56704.tsv) · [56,705–56,954](phases_56705_56954.tsv) · [56,955–57,204](phases_56955_57204.tsv) |
| Acid | [57,205–57,454](phases_57205_57454.tsv) · [57,455–57,704](phases_57455_57704.tsv) · [57,705–57,954](phases_57705_57954.tsv) · [57,955–58,204](phases_57955_58204.tsv) |
| Lemon | [58,205–58,454](phases_58205_58454.tsv) · [58,455–58,704](phases_58455_58704.tsv) · [58,705–58,954](phases_58705_58954.tsv) · [58,955–59,204](phases_58955_59204.tsv) |
| Basil | [59,205–59,454](phases_59205_59454.tsv) · [59,455–59,704](phases_59455_59704.tsv) · [59,705–59,954](phases_59705_59954.tsv) · [59,955–60,204](phases_59955_60204.tsv) |

Source attribution for the main grid: Michel Visalli and Noëlle Béno, version 1, CC BY 4.0. The related publication by Béno, Nicolle and Visalli describes the collection. These phase tables are new secondary analyses of those records. [Source workbook](https://data.mendeley.com/datasets/3j6h7mrxnf/1) · [Methods paper](https://doi.org/10.1016/j.dib.2023.109271)
