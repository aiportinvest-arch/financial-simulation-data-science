# 8장 배포·백업 정합성 — 코드 7
def sane(expected: dict, last_count: int) -> bool:
    return bool(expected) and len(expected) >= last_count * 0.5
