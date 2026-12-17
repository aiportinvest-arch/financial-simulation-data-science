# Chapter 9 The Automated Check Report — code 10
from datetime import timedelta

FIELDS = ("area", "name", "level", "cause",
          "observed", "expected", "checked_at")

def normalize(r, now, max_age_h=13):
    missing = [f for f in FIELDS if r.get(f) in (None, "")]
    if missing:
        return {**r, "level": "not checked",
                "observed": "empty fields: " + ", ".join(missing)}
    if now - r["checked_at"] > timedelta(hours=max_age_h):
        return {**r, "level": "not checked",
                "observed": "stale check result"}
    return r

def assemble(results, expected_names, now):
    rows = [normalize(r, now) for r in results]
    got = {r.get("name") for r in rows}
    for name in expected_names - got:      # checks with no result at all
        rows.append({"name": name, "level": "not checked",
                     "cause": name, "area": "batch",
                     "observed": "no result"})
    issues = [r for r in rows
              if r["level"] in ("issue", "not checked")]
    warns = [r for r in rows if r["level"] in ("caution", "warning")]
    return rows, issues, warns
