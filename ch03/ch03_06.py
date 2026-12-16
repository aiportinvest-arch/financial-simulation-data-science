# 3장 수집기는 실패한다 — 코드 6
import os, time

def acquire(path, stale=3600, now=time.time):
    """잠금 파일을 만든다. 이미 있으면 False."""
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        if now() - os.path.getmtime(path) <= stale:
            return False
        os.remove(path)                 # 오래된 잠금은 걷어 낸다
        return acquire(path, stale, now)
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    return True
