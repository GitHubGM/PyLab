import numpy as np
import pandas as pd


def frame(rows):
    data = pd.DataFrame(rows, columns=["site", "value"])
    data["site"] = data["site"].map(lambda s: s.strip() if isinstance(s, str) else "")
    data["value"] = pd.to_numeric(data["value"], errors="coerce").astype(float)
    return data[(data["site"] != "") & np.isfinite(data["value"])]


def clean(rows):
    return [
        [site, float(value)]
        for site, value in frame(rows).itertuples(index=False, name=None)
    ]


def summary(rows):
    table = frame(rows)
    return {
        site: {"count": int(len(group)), "mean": float(group["value"].mean())}
        for site, group in table.groupby("site")
    }


def chart(rows):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    report = summary(rows)
    labels = sorted(report)
    fig, ax = plt.subplots()
    try:
        bars = ax.bar(labels, [report[s]["mean"] for s in labels])
        ax.set_xticks(range(len(labels)), labels)
        return {
            "labels": [t.get_text() for t in ax.get_xticklabels()],
            "heights": [float(b.get_height()) for b in bars],
        }
    finally:
        plt.close(fig)


if __name__ == "__main__":
    print(clean(*[[[" A ", "2"], ["B", "bad"]]]))
