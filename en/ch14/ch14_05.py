# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 5
def stamp(dates, close_hhmm, tz):
    """Attach the local closing time to each date and convert to UTC."""
    t = pd.to_datetime(dates.strftime("%Y-%m-%d") + " " + close_hhmm)
    return t.tz_localize(tz).tz_convert("UTC")

def attach_us(kr_days, us):
    """us: DatetimeIndex (U.S. trading days), 'value' column."""
    k = pd.DataFrame({"day": kr_days,
                      "at": stamp(kr_days, "15:30", "Asia/Seoul")})
    u = us.assign(at=stamp(us.index, "16:00", "America/New_York"))
    out = pd.merge_asof(k, u.sort_values("at"), on="at",
                        direction="backward", allow_exact_matches=False)
    return out.set_index("day")["value"]
