# 18장 화면과 리포트로 전하기 — 코드 1
def alarm(flags, on=3, off=5):
    """flags: 날짜순 0/1(기준 초과). 반환: 날짜별 경보 상태."""
    state, up, down, out = 0, 0, 0, []
    for v in flags:
        up = up + 1 if v else 0
        down = 0 if v else down + 1
        if not state and up >= on:
            state = 1
        elif state and down >= off:
            state = 0
        out.append(state)
    return out
