# 5장 시간을 맞추는 일 — 코드 10
def asof_with_age(days, s, lag_days, max_age_days):
    """값과 나이(기준일로부터 지난 일수)를 함께 돌려준다."""
    visible = pd.DataFrame(
        {"value": s.values, "ref": s.index},
        index=s.index + pd.Timedelta(days=lag_days),
    ).sort_index()
    out = visible.reindex(days, method="ffill")
    out["age"] = (days - pd.DatetimeIndex(out["ref"])).days
    out.loc[out["age"] > max_age_days, "value"] = float("nan")
    return out
