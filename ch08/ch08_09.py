# 8장 배포·백업 정합성 — 코드 9
def to_delete(names, keep=7):
    """'2026-12-14.tar.gz' 처럼 날짜로 시작하는 이름들.
    최신 keep 개를 남기고 지울 대상을 돌려준다."""
    return sorted(names)[:-keep] if len(names) > keep else []
