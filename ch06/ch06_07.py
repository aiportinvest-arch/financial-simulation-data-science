# 6장 수집 성공과 자료 최신은 다르다 — 코드 7
from dataclasses import dataclass

@dataclass
class Fresh:
    state: str            # ok / stale / no_asof / failed / bad_date
    lag: int | None = None
    limit: int | None = None

def judge(kind, asof, today, ran_ok, holidays=frozenset()):
    if not ran_ok:
        return Fresh("failed")
    if asof is None:
        return Fresh("no_asof")
    if kind not in ALLOW:
        raise ValueError(f"허용치가 없는 자료 종류: {kind}")
    unit, limit = ALLOW[kind]
    if asof > today:
        return Fresh("bad_date", (today - asof).days, limit)
    days = [asof + timedelta(n)
            for n in range(1, (today - asof).days + 1)]
    if unit == "bd":
        days = [d for d in days
                if d.weekday() < 5 and d not in holidays]
    lag = len(days)
    return Fresh("ok" if lag <= limit else "stale", lag, limit)
