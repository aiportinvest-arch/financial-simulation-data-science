# 9장 자동 점검 리포트 — 코드 10
from datetime import timedelta

FIELDS = ("area", "name", "level", "cause",
          "observed", "expected", "checked_at")

def normalize(r, now, max_age_h=13):
    missing = [f for f in FIELDS if r.get(f) in (None, "")]
    if missing:
        return {**r, "level": "확인 못 함",
                "observed": "빈 칸: " + ", ".join(missing)}
    if now - r["checked_at"] > timedelta(hours=max_age_h):
        return {**r, "level": "확인 못 함",
                "observed": "옛 점검 결과"}
    return r

def assemble(results, expected_names, now):
    rows = [normalize(r, now) for r in results]
    got = {r.get("name") for r in rows}
    for name in expected_names - got:      # 결과가 아예 없는 점검
        rows.append({"name": name, "level": "확인 못 함",
                     "cause": name, "area": "배치",
                     "observed": "결과 없음"})
    issues = [r for r in rows
              if r["level"] in ("이상", "확인 못 함")]
    warns = [r for r in rows if r["level"] in ("주의", "경고")]
    return rows, issues, warns
