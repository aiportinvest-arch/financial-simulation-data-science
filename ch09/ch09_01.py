# 9장 자동 점검 리포트 — 코드 1
def subject(date, issues, warns, parts):
    """parts: [("화면", 44, 44), ("배치", 3, 3)] 형태."""
    head = f"[이상 {issues}건]" if issues else "[정상]"
    tail = " · ".join(f"{n} {ok}/{total}" for n, ok, total in parts)
    return f"{head} [일일점검] {date} · 주의 {warns}건 · {tail}"
