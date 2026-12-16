# 5장 시간을 맞추는 일 — 코드 12
import pandas as pd

def check_no_lookahead(rows: pd.DataFrame) -> pd.DataFrame:
    """rows 열: name, ref, visible_at, decided_at (모두 UTC).
    판단 시점보다 늦게 보이게 된 값을 쓴 행을 돌려준다."""
    bad = rows[rows["visible_at"] > rows["decided_at"]]
    return bad[["name", "ref", "visible_at", "decided_at"]]
