"""Check balanced lexical accuracy among responses and coverage across all eligible N2 trials."""
from phase73_sleep_windows import behavior, command, summarize


def compute(root):
    out = {}
    for group in ["healthy","narcolepsy"]:
        d = behavior(root,group,detailed=True).query("Presentation == 1")
        replies = d.query("IsResponse == 1")
        if not set(replies.Stim_type) <= {1,2} or not set(replies.IsCorrect) <= {0,1}:
            raise ValueError("Unexpected response coding")
        by_class = replies.pivot_table(index="Sujet",columns="Stim_type",values="IsCorrect",aggfunc="mean").dropna()
        paired = by_class.mean(axis=1)
        out[group] = {"people_all":d.Sujet.nunique(),"opportunities":len(d),"responses":len(replies),
                      "correct":int(replies.IsCorrect.sum()),"people_with_response":replies.Sujet.nunique(),
                      "response_coverage":len(replies)/len(d),"correct_per_opportunity":replies.IsCorrect.sum()/len(d),
                      "accuracy_given_response":float(replies.IsCorrect.mean()),
                      "mean_balanced_accuracy":summarize(paired)}
    return out


if __name__ == "__main__":
    command(compute)
