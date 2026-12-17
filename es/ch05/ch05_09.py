# Capítulo 5 Alinear el tiempo — code 9
import pandas as pd

# Retraso de publicación (días). Valores de ejemplo para la explicación.
# El retraso 0 solo se usa para valores ya publicados antes de la hora de decisión.
# Los cierres de EE. UU. (trend200, vix) se mueven primero con us_to_next_kr
# al siguiente día hábil coreano y luego se agregan.
LAG_DAYS = {"trend200": 0, "vix": 0, "nfci": 7, "unrate": 35}

def asof_join(days: pd.DatetimeIndex, feats: dict) -> pd.DataFrame:
    """feats: nombre -> Series con índice de fecha de referencia.
    Cada valor se ve desde la fecha 'referencia + retraso' (con retraso 0, ese mismo día)."""
    out = pd.DataFrame(index=days)
    for name, s in feats.items():
        seen = s.copy()
        seen.index = seen.index + pd.Timedelta(days=LAG_DAYS[name])
        out[name] = seen.sort_index().reindex(days, method="ffill")
    return out
