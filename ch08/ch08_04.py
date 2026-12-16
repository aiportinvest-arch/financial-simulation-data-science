# 8장 배포·백업 정합성 — 코드 4
def stalled(remaining, k=3):
    """remaining: 날짜순 남은 개수. 끝에서 k번 연속 줄지 않으면 참."""
    if len(remaining) <= k or remaining[-1] == 0:
        return False
    tail = remaining[-(k + 1):]
    return all(b >= a for a, b in zip(tail, tail[1:]))
