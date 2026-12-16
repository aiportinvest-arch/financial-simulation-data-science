# 3장 수집기는 실패한다 — 코드 3
import time

class Pacer:
    """원천별 최소 호출 간격을 지킨다(이 책의 제안)."""
    def __init__(self, min_gap, clock=time.monotonic,
                 sleep=time.sleep):
        self.min_gap, self.clock, self.sleep = min_gap, clock, sleep
        self.next_at = 0.0

    def wait(self):
        now = self.clock()
        if now < self.next_at:
            self.sleep(self.next_at - now)
        self.next_at = max(now, self.next_at) + self.min_gap
