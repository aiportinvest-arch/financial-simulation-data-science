# Capítulo 3 Los recolectores fallan — code 3
import time

class Pacer:
    """Respeta el intervalo mínimo entre llamadas de cada fuente (propuesta de este libro)."""
    def __init__(self, min_gap, clock=time.monotonic,
                 sleep=time.sleep):
        self.min_gap, self.clock, self.sleep = min_gap, clock, sleep
        self.next_at = 0.0

    def wait(self):
        now = self.clock()
        if now < self.next_at:
            self.sleep(self.next_at - now)
        self.next_at = max(now, self.next_at) + self.min_gap
