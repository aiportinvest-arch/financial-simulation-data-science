# Capítulo 2 Un mapa de los datos públicos — code 6
LIMIT = 60_000_000

def read_checked(resp):
    blob = resp.read(LIMIT + 1)
    if len(blob) > LIMIT:
        raise ValueError("tope superado: no se guarda un archivo truncado")
    return blob

def last_date_csv(blob, col=0):
    lines = blob.decode("utf-8-sig").strip().splitlines()
    if len(lines) < 2:
        raise ValueError("CSV sin filas")
    return max(x.split(",")[col] for x in lines[1:] if x)
