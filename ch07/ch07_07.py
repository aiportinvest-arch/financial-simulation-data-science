# 7장 사람인가 봇인가 — 코드 7
def count_both(rows, old_rule, new_rule):
    """같은 행을 두 규칙에 동시에 통과시켜 고유 키를 센다."""
    old, new = set(), set()
    for r in rows:
        if old_rule(r):
            old.add(r["vid"])
        if new_rule(r):
            new.add(r["vid"])
    return {"old": len(old), "new": len(new),
            "only_old": len(old - new), "only_new": len(new - old)}
