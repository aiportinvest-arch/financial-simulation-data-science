# Capítulo 3 Los recolectores fallan — code 6
import os, time

def acquire(path, stale=3600, now=time.time):
    """Crea el archivo de bloqueo. Si ya existe, False."""
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        if now() - os.path.getmtime(path) <= stale:
            return False
        os.remove(path)                 # se retira el bloqueo antiguo
        return acquire(path, stale, now)
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    return True
