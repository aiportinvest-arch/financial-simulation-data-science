# 2장 공개 데이터 지도 — 코드 3
def revisions(old, new, tol=1e-9):
    """old, new: {기준일: 값}"""
    changed = {d: (old[d], new[d]) for d in old.keys() & new.keys()
               if abs(old[d] - new[d]) > tol}
    removed = sorted(old.keys() - new.keys())
    added = sorted(new.keys() - old.keys())
    return changed, removed, added

old = {"2026-01": 4.0, "2026-02": 4.2}
new = {"2026-01": 4.0, "2026-02": 4.0, "2026-03": 4.1}
print(revisions(old, new))
