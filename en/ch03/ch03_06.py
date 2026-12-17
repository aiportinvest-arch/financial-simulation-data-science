# Chapter 3 Collectors Fail — code 6
import os, time

def acquire(path, stale=3600, now=time.time):
    """Create the lock file. Return False if it already exists."""
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        if now() - os.path.getmtime(path) <= stale:
            return False
        os.remove(path)                 # clear out a stale lock
        return acquire(path, stale, now)
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    return True
