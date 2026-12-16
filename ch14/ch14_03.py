# 14장 함정 2 생존자·선행 편향 — 코드 3
def as_of(store, day):
    """day까지 받은 것만으로 기준월별 값을 되살린다."""
    seen = store[store["seen_at"] <= day]
    seen = seen.sort_values("seen_at")
    return seen.groupby("period")["value"].last()
