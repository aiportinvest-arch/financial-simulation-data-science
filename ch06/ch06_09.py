# 6장 수집 성공과 자료 최신은 다르다 — 코드 9
def looks_truncated(rows, limit):
    """받은 행 수가 상한과 같으면 뒤가 잘렸을 수 있다."""
    return len(rows) >= limit
