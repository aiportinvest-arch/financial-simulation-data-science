# Chapter 3 Collectors Fail — code 3
import time

class Pacer:
    """Enforces a minimum gap between calls per source (this book's suggestion)."""
    def __init__(self, min_gap, clock=time.monotonic,
                 sleep=time.sleep):
        self.min_gap, self.clock, self.sleep = min_gap, clock, sleep
        self.next_at = 0.0

    def wait(self):
        now = self.clock()
        if now < self.next_at:
            self.sleep(self.next_at - now)
        self.next_at = max(now, self.next_at) + self.min_gap
