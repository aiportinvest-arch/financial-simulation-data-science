# 9장 자동 점검 리포트 — 코드 5
from dataclasses import dataclass

RANK = {"정상": 0, "주의": 1, "경고": 2}
ON = {"주의": 3, "경고": 2}   # 켜기까지 이어져야 하는 영업일
OFF = 5                       # 한 단계 내리기까지 이어져야 하는 영업일

@dataclass
class Alarm:
    shown: str = "정상"
    up: int = 0
    down: int = 0

def step(a: Alarm, raw: str, jump: bool = False) -> Alarm:
    """raw: 오늘 띠 판정. jump: 급변 조건(|z|>4)이면 그날 바로 경고."""
    if jump:
        return Alarm("경고")
    if RANK[raw] > RANK[a.shown]:
        a.up, a.down = a.up + 1, 0
        if a.up >= ON[raw]:
            a.shown, a.up = raw, 0
    elif RANK[raw] < RANK[a.shown]:
        a.down, a.up = a.down + 1, 0
        if a.down >= OFF:
            a.shown = "주의" if a.shown == "경고" else "정상"
            a.down = 0
    else:
        a.up = a.down = 0
    return a
