# Capítulo 5 Alinear el tiempo — code 12
import pandas as pd

def check_no_lookahead(rows: pd.DataFrame) -> pd.DataFrame:
    """Columnas de rows: name, ref, visible_at, decided_at (todas en UTC).
    Devuelve las filas que usaron un valor que se hizo visible después del momento de decisión."""
    bad = rows[rows["visible_at"] > rows["decided_at"]]
    return bad[["name", "ref", "visible_at", "decided_at"]]
