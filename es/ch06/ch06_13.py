# Capítulo 6 Que la recolección funcione no significa datos frescos — code 13
def test_freshness():
    t = date(2026, 12, 14)
    assert judge("us_daily", date(2026, 12, 11), t, True).lag == 1
    r = judge("eia_hourly", date(2026, 12, 4), t, True)
    assert (r.state, r.lag) == ("ok", 10)
    r = judge("eia_hourly", date(2026, 12, 3), t, True)
    assert (r.state, r.lag) == ("stale", 11)
    assert judge("crypto", date(2026, 12, 13), t, False).state == "failed"
    assert judge("crypto", None, t, True).state == "no_asof"
    r = judge("crypto", date(2026, 12, 15), t, True)
    assert r.state == "bad_date"
