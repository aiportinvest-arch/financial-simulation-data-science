# Chapter 9 The Automated Check Report — code 5
from dataclasses import dataclass

RANK = {"normal": 0, "caution": 1, "warning": 2}
ON = {"caution": 3, "warning": 2}   # business days that must persist before turning on
OFF = 5                             # business days that must persist before stepping down one level

@dataclass
class Alarm:
    shown: str = "normal"
    up: int = 0
    down: int = 0

def step(a: Alarm, raw: str, jump: bool = False) -> Alarm:
    """raw: today's band verdict. jump: if the jump condition (|z|>4) holds, warning that same day."""
    if jump:
        return Alarm("warning")
    if RANK[raw] > RANK[a.shown]:
        a.up, a.down = a.up + 1, 0
        if a.up >= ON[raw]:
            a.shown, a.up = raw, 0
    elif RANK[raw] < RANK[a.shown]:
        a.down, a.up = a.down + 1, 0
        if a.down >= OFF:
            a.shown = "caution" if a.shown == "warning" else "normal"
            a.down = 0
    else:
        a.up = a.down = 0
    return a
