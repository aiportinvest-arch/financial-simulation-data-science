# 7장 사람인가 봇인가 — 코드 6
from collections import Counter

RULES = [
    ("empty_ua",  lambda r: not r["ua"]),
    ("bot_ua",    lambda r: bool(BOT_UA.search(r["ua"] or ""))),
    ("probe",     lambda r: bool(BOT_PATH.search(r["path"]))),
    ("error",     lambda r: r["status"] >= 400),
]

def why_dropped(rows):
    """행마다 처음 걸린 규칙을 세어 돌려준다."""
    hit = Counter()
    for r in rows:
        name = next((n for n, f in RULES if f(r)), "kept")
        hit[name] += 1
    return hit
