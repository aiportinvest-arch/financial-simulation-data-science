# 14장 함정 2 생존자·선행 편향 — 코드 10
def read(store, series, day):
    """day 시점에 실제로 볼 수 있었던 (period, value) 계열."""
    s = store[(store["series"] == series)
              & (store["available_at"] <= day)]
    s = s.sort_values("available_at")
    return s.groupby("period")["value"].last().sort_index()
