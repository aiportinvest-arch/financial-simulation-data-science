# Capítulo 7 ¿Persona o bot? — code 5
from collections import deque

def is_burst(times, window=10.0, k=8):
    """times: horas (en segundos) de las solicitudes de pantalla de una clave, en orden ascendente."""
    q = deque()
    for t in times:
        q.append(t)
        while t - q[0] > window:
            q.popleft()
        if len(q) > k:
            return True
    return False
