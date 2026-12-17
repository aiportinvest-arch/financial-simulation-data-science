# Capítulo 5 Alinear el tiempo — code 4
import pandas as pd

def split_final(df, close_utc, now_utc, slack="60min"):
    """df.index: fecha de referencia. close_utc: fecha de referencia -> hora de cierre (UTC).
    Devuelve por separado las filas definitivas y las incompletas."""
    closes = pd.DatetimeIndex([close_utc[d] for d in df.index])
    final = closes + pd.Timedelta(slack) <= now_utc
    return df[final], df[~final]
