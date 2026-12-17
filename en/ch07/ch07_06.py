# Chapter 7 Human or Bot? — code 6
from collections import Counter

RULES = [
    ("empty_ua",  lambda r: not r["ua"]),
    ("bot_ua",    lambda r: bool(BOT_UA.search(r["ua"] or ""))),
    ("probe",     lambda r: bool(BOT_PATH.search(r["path"]))),
    ("error",     lambda r: r["status"] >= 400),
]

def why_dropped(rows):
    """Count, per row, the first rule it tripped."""
    hit = Counter()
    for r in rows:
        name = next((n for n, f in RULES if f(r)), "kept")
        hit[name] += 1
    return hit
