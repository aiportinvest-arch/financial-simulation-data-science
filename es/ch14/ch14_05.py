# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 5
def stamp(dates, close_hhmm, tz):
    """Agrega a cada fecha la hora local de cierre y la convierte a UTC."""
    t = pd.to_datetime(dates.strftime("%Y-%m-%d") + " " + close_hhmm)
    return t.tz_localize(tz).tz_convert("UTC")

def attach_us(kr_days, us):
    """us: DatetimeIndex (días hábiles de EE. UU.), columna 'value'."""
    k = pd.DataFrame({"day": kr_days,
                      "at": stamp(kr_days, "15:30", "Asia/Seoul")})
    u = us.assign(at=stamp(us.index, "16:00", "America/New_York"))
    out = pd.merge_asof(k, u.sort_values("at"), on="at",
                        direction="backward", allow_exact_matches=False)
    return out.set_index("day")["value"]
