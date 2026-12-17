# Capítulo 10 ¿Cómo definir una caída brusca? — code 5
import numpy as np
import pandas as pd

def crash_label(close: pd.Series, horizon: int,
                drop: float) -> pd.Series:
    """Vale 1 si el cierre mínimo de los próximos horizon días,
    frente al cierre de hoy, es drop o peor. Los últimos horizon días son NaN."""
    fwd_min = (close[::-1]
               .rolling(horizon, min_periods=horizon)
               .min()[::-1]
               .shift(-1))
    lab = (fwd_min / close - 1 <= drop).astype(float)
    lab[fwd_min.isna()] = np.nan
    return lab

def count_episodes(lab: pd.Series, gap: int) -> int:
    """Si un día con valor 1 reaparece dentro de gap días, se cuenta como el mismo evento."""
    days = np.flatnonzero(lab.fillna(0).to_numpy() == 1)
    if len(days) == 0:
        return 0
    return 1 + int((np.diff(days) > gap).sum())
