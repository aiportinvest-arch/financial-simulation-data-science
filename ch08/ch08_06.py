# 8장 배포·백업 정합성 — 코드 6
def which_deploy(live_fp: str, log_lines):
    """지금 지문과 같은 배포의 날짜들. 없으면 빈 목록."""
    rows = (ln.rstrip("\n").split("\t") for ln in log_lines)
    return [when for when, fp, _ in rows if fp == live_fp]
