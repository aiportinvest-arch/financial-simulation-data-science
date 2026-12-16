# 8장 배포·백업 정합성 — 코드 13
def prunable(releases, current: str, keep: int = 3):
    """날짜 이름의 판 목록에서 지워도 되는 것."""
    old = sorted(releases)[:-keep] if len(releases) > keep else []
    return [r for r in old if r != current]
