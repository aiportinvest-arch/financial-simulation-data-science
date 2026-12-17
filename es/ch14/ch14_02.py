# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 2
import pandas as pd

def to_intervals(snapshots):
    """snapshots: {fecha: conjunto de códigos de acción}. Arma la tabla de tramos de inclusión y exclusión."""
    rows, open_ = [], {}
    for day in sorted(snapshots):
        now = snapshots[day]
        for c in now - open_.keys():
            open_[c] = day
        for c in list(open_.keys() - now):
            rows.append((c, open_.pop(c), day))
    rows += [(c, s, pd.NaT) for c, s in open_.items()]
    return pd.DataFrame(rows, columns=["code", "start", "end"])
