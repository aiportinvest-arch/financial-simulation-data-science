# Capítulo 5 Alinear el tiempo — code 7
import pandas as pd

def us_to_next_kr(us: pd.Series,
                  kr_days: pd.DatetimeIndex) -> pd.Series:
    """El cierre de EE. UU. del día D se usa desde el primer día hábil coreano a partir de D+1."""
    pos = kr_days.searchsorted(us.index, side="right")
    ok = pos < len(kr_days)
    return pd.Series(us.values[ok],
                     index=kr_days[pos[ok]]).groupby(level=0).last()
