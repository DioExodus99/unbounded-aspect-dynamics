"""Read the archived MATLAB v5 tables from the three eLife source ZIPs."""
from functools import lru_cache
from io import BytesIO
from zipfile import ZipFile
import numpy as np
import pandas as pd
from scipy.io import loadmat
from perspective_stats import checked, mean

FILES = {
    "order": ("elife-90841-fig2-data1.zip","7d0f01f92ce1a5629a9b91d76554df9bd1616f727f157dd9c78bd3619eebd235"),
    "same": ("elife-90841-fig2-data2.zip","fa65b02ff4f35dd5c9aa2e7a712eafdd0314fd951c0a9659ed2ed8cbd9139774"),
    "pulse": ("elife-90841-fig3-data1.zip","7373990b5d98ec420d20ae4e96b8a652f36b82248091b672934fd52ccf9d0fb5")
}


@lru_cache(maxsize=3)
def records(root, task):
    with ZipFile(checked(root, *FILES[task])) as archive:
        entry, = archive.namelist()
        raw = archive.read(entry)
    # The first matrix of the MCOS workspace holds table data and column names.
    workspace = loadmat(BytesIO(raw))["__function_workspace__"].tobytes()
    size = int.from_bytes(workspace[12:16], "little")
    wrapper = loadmat(BytesIO(raw[:128] + workspace[8:16 + size]))["__function_workspace__"]
    parts = wrapper["MCOS"][0, 0]["arr"][0].ravel()
    cols = {name.item(): values.ravel() for name, values in zip(parts[7].ravel(), parts[2].ravel(), strict=True)}
    d = pd.DataFrame(cols).rename(columns={"ObserverID":"person", "Observer_ID":"person", "resp_TOJ":"answer", "resp_SJ":"answer"})
    assert d.answer.isin([0., 1.]).all()
    return d


def by_person(d, select, value="answer"):
    return d.loc[select].groupby("person")[value].mean()


def heldout(d, base, richer):
    """Predict a binary response for each never-trained-on observer."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    rows = []
    for who, test in d.groupby("person"):
        train = d[d.person != who]
        losses = []
        for design in (base, richer):
            m = make_pipeline(StandardScaler(), LogisticRegression(C=1, max_iter=500))
            m.fit(design(train), train.answer)
            pred = m.predict_proba(design(test))[:, 1]
            losses.append(np.mean((pred - test.answer)**2))
        rows.append(losses)
    a, b = np.asarray(rows).T
    return {"Simpler held-out Brier loss":mean(a), "Richer held-out Brier loss":mean(b), "Paired improvement":mean(a-b)}
