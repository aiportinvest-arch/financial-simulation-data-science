# 16장 입증 못 함을 결론으로 쓰기 — 코드 6
import json

REQUIRED = ("결론", "기준", "범위", "예외", "까닭",
            "가정", "미시험", "권고")

def check_report(report: dict) -> list:
    """비어 있는 칸의 이름을 돌려준다."""
    return [k for k in REQUIRED
            if not str(report.get(k, "")).strip()]

def save_report(path, report):
    missing = check_report(report)
    if missing:
        raise ValueError(f"빈 칸: {missing}")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
