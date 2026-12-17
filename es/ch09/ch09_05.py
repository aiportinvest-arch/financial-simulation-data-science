# Capítulo 9 El informe de verificación automática — code 5
from dataclasses import dataclass

RANK = {"normal": 0, "atención": 1, "alerta": 2}
ON = {"atención": 3, "alerta": 2}   # días hábiles seguidos necesarios para encender
OFF = 5                             # días hábiles seguidos necesarios para bajar un nivel

@dataclass
class Alarm:
    shown: str = "normal"
    up: int = 0
    down: int = 0

def step(a: Alarm, raw: str, jump: bool = False) -> Alarm:
    """raw: juicio de banda de hoy. jump: si se cumple la condición de salto brusco (|z|>4), alerta ese mismo día."""
    if jump:
        return Alarm("alerta")
    if RANK[raw] > RANK[a.shown]:
        a.up, a.down = a.up + 1, 0
        if a.up >= ON[raw]:
            a.shown, a.up = raw, 0
    elif RANK[raw] < RANK[a.shown]:
        a.down, a.up = a.down + 1, 0
        if a.down >= OFF:
            a.shown = "atención" if a.shown == "alerta" else "normal"
            a.down = 0
    else:
        a.up = a.down = 0
    return a
