def scale(values, factor):
    import numpy as np

    return (np.asarray(values, dtype=float) * factor).tolist()


def numeric(values):
    import numpy as np
    import pandas as pd

    arr = pd.to_numeric(pd.Series(values, dtype="object"), errors="coerce").to_numpy(
        dtype=float
    )
    return arr[np.isfinite(arr)].tolist()


def totals(rows):
    import pandas as pd

    frame = pd.DataFrame(rows, columns=["site", "value"])
    return {k: float(v) for k, v in frame.groupby("site")["value"].sum().items()}


def spread(values):
    import numpy as np

    if not values:
        return []
    a = np.asarray(values, dtype=float)
    return [float(a.min()), float(np.median(a)), float(a.max())]


if __name__ == "__main__":
    print(scale(*[[2, -1], 3]))
