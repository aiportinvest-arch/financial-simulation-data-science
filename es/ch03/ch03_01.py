# Capítulo 3 Los recolectores fallan — code 1
class Breaker:
    def __init__(self, limit=3, wait=3600):
        self.limit, self.wait = limit, wait
        self.fails, self.opened = 0, None

    def allow(self, now):
        if self.opened is None:
            return True
        return now - self.opened >= self.wait      # semiabierto

    def record(self, ok, now):
        if ok:
            self.fails, self.opened = 0, None
            return
        self.fails += 1
        if self.fails >= self.limit:
            self.opened = now
