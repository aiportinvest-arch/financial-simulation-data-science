# 14장 함정 2 생존자·선행 편향 — 코드 6
import pandas as pd

def as_known(values: pd.DataFrame,
             trade_days: pd.DatetimeIndex) -> pd.Series:
    """values: 'period'(기준일), 'released'(발표일), 'value' 열.
    거래일마다 그날까지 발표된 가장 최근 기준일의 최신 값만 돌려준다."""
    v = values.sort_values(["released", "period"])
    v = v[v["period"] == v["period"].cummax()]   # 늦게 나온 옛 기간 정정치는 뺀다
    days = pd.DataFrame({"day": trade_days})
    out = pd.merge_asof(days, v, left_on="day", right_on="released",
                        direction="backward")
    return out.set_index("day")["value"]

def members_on(day, membership: pd.DataFrame) -> list:
    """membership: 'code', 'start', 'end' 열(end가 비면 아직 포함).
    그날 실제로 지수에 있던 종목만 돌려준다."""
    m = membership
    alive = (m["start"] <= day) & (m["end"].isna() | (m["end"] > day))
    return m.loc[alive, "code"].tolist()

def leak_check(signal: pd.Series, future_ret: pd.Series) -> float:
    """신호와 '같은 날' 수익률의 상관에서 다음 날 상관을 뺀다."""
    same = signal.corr(future_ret)
    nxt = signal.corr(future_ret.shift(-1))
    return same - nxt
