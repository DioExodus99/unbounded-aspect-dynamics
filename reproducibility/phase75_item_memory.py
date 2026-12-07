"""Cross observed lexical decisions with later memory judgements for the presented item."""
import pandas as pd
from phase73_sleep_windows import behavior, command, summarize


def compute(root):
    result = {}
    for group in ["healthy","narcolepsy"]:
        d = behavior(root,group,detailed=True).query("Presentation == 1").copy()
        if d.duplicated(["Sujet","Nap_ID","Stim"]).any():
            raise ValueError("Repeated item within presentation block")
        valid = d.OldNew_Resp.isin([1,2,3,4])
        table = d[valid].copy()
        table["live"] = "silent"
        table.loc[table.IsResponse.eq(1),"live"] = "incorrect"
        table.loc[table.IsResponse.eq(1)&table.IsCorrect.eq(1),"live"] = "correct"
        counts = pd.crosstab(table.live,table.OldNew_Resp).reindex(
            index=["correct","incorrect","silent"],columns=[1,2,3,4],fill_value=0)
        table["endorsed"] = table.OldNew_Resp.isin([1,2])
        pivot = table.pivot_table(index="Sujet",columns="live",values="endorsed",aggfunc="mean")
        tmp = pivot.reindex(columns=["correct","silent"]).dropna()
        result[group] = {"eligible":len(d),"valid_memory_code":int(valid.sum()),"people_with_valid_code":table.Sujet.nunique(),
                         "counts_by_live_then_memory":{k:[int(v) for v in row] for k,row in counts.iterrows()},
                         "within_person_endorsement_gain_correct_minus_silent":summarize(tmp.correct-tmp.silent) if len(tmp) else None}
    return result


if __name__ == "__main__":
    command(compute)
