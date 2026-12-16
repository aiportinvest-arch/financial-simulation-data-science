# 6장 수집 성공과 자료 최신은 다르다 — 코드 4
import hashlib
import pandas as pd

VOLATILE = ["fetched_at", "request_id"]     # 내용과 무관한 열

def content_hash(df: pd.DataFrame, key: str) -> str:
    c = df.drop(columns=VOLATILE, errors="ignore")
    c = c.sort_values(key).round(8)
    c = c.reindex(sorted(c.columns), axis=1)
    text = c.to_csv(index=False, lineterminator="\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def proxy_asof(state: dict, name: str, h: str, today):
    """해시가 바뀐 날을 대리 기준일로 돌려준다."""
    prev = state.get(name)
    if prev is None or prev["hash"] != h:
        state[name] = {"hash": h, "changed": today}
    return state[name]["changed"]
