# Chapter 6 A Successful Run Is Not Fresh Data — code 4
import hashlib
import pandas as pd

VOLATILE = ["fetched_at", "request_id"]     # columns unrelated to content

def content_hash(df: pd.DataFrame, key: str) -> str:
    c = df.drop(columns=VOLATILE, errors="ignore")
    c = c.sort_values(key).round(8)
    c = c.reindex(sorted(c.columns), axis=1)
    text = c.to_csv(index=False, lineterminator="\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def proxy_asof(state: dict, name: str, h: str, today):
    """Return the day the hash changed as a proxy reference date."""
    prev = state.get(name)
    if prev is None or prev["hash"] != h:
        state[name] = {"hash": h, "changed": today}
    return state[name]["changed"]
