# Chapter 16 Writing "Not Shown" as a Conclusion — code 6
import json

REQUIRED = ("conclusion", "benchmark", "range", "exceptions", "reason",
            "assumptions", "not_tested", "recommendation")

def check_report(report: dict) -> list:
    """Returns the names of empty fields."""
    return [k for k in REQUIRED
            if not str(report.get(k, "")).strip()]

def save_report(path, report):
    missing = check_report(report)
    if missing:
        raise ValueError(f"Empty fields: {missing}")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
