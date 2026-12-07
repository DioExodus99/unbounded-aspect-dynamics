"""Apply N2 models fitted in one cohort to participants in the other cohort."""
import pandas as pd
from phase73_sleep_windows import command
from phase76_anomaly import calibrated, forecast, metrics, MODELS


def compute(root):
    d = calibrated(root,7601)
    results={}
    for name,test in d.groupby("cohort"):
        train = d[d.cohort.ne(name)]
        assert set(train.person).isdisjoint(test.person)
        predictions={k:pd.Series(forecast(train,test,cols),index=test.index) for k,cols in MODELS.items()}
        results["test_"+name]=metrics(test,predictions)
    return results


if __name__ == "__main__":
    command(compute)
