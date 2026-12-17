# Chapter 5 Getting the Timing Right — code 10
def asof_with_age(days, s, lag_days, max_age_days):
    """Return the value along with its age (days since reference date)."""
    visible = pd.DataFrame(
        {"value": s.values, "ref": s.index},
        index=s.index + pd.Timedelta(days=lag_days),
    ).sort_index()
    out = visible.reindex(days, method="ffill")
    out["age"] = (days - pd.DatetimeIndex(out["ref"])).days
    out.loc[out["age"] > max_age_days, "value"] = float("nan")
    return out
