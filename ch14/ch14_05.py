# 14장 함정 2 생존자·선행 편향 — 코드 5
def stamp(dates, close_hhmm, tz):
    """날짜에 현지 마감 시각을 붙여 UTC로 바꾼다."""
    t = pd.to_datetime(dates.strftime("%Y-%m-%d") + " " + close_hhmm)
    return t.tz_localize(tz).tz_convert("UTC")

def attach_us(kr_days, us):
    """us: DatetimeIndex(미국 거래일), 'value' 열."""
    k = pd.DataFrame({"day": kr_days,
                      "at": stamp(kr_days, "15:30", "Asia/Seoul")})
    u = us.assign(at=stamp(us.index, "16:00", "America/New_York"))
    out = pd.merge_asof(k, u.sort_values("at"), on="at",
                        direction="backward", allow_exact_matches=False)
    return out.set_index("day")["value"]
