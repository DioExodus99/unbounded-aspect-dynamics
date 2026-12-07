"""Does the observed probability rate of leaving a reported percept vary with its age?"""
import numpy as np
from phase86_constant_image import command, online, summary


def compute(root):
    trials, spells, _ = online(root)
    data = spells[spells.state.ne("UNSURE")].merge(trials[["person","trial","family"]],on=["person","trial"])
    results = {}
    for family, group in data.groupby("family"):
        rates = []
        low_rapid = []
        for _, g in group.groupby("person"):
            cells = []
            for left, right in ((0,2),(2,5)):
                at_risk = np.clip(g.duration-left,0,right-left).sum()
                events = (g.ended & g.duration.gt(left) & g.duration.le(right)).sum()
                cells.append((at_risk, events))
            if min(x[0] for x in cells) >= 10:
                rates.append([events/seconds for seconds,events in cells])
                finished = g[g.ended]
                if len(finished) and finished.duration.lt(.25).mean() <= .10:
                    low_rapid.append(rates[-1][1]-rates[-1][0])
        a,b = np.array(rates).T
        results[family] = {"spells":len(group),"right_censored":int((~group.ended).sum()),
                           "rate_0_2_per_second":summary(a),"rate_2_5_per_second":summary(b),
                           "paired_later_minus_earlier":summary(b-a),
                           "sensitivity_low_rapid_reports":summary(low_rapid)}
    return results


if __name__ == "__main__":
    command(compute)
