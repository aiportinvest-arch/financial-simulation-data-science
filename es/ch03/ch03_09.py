# Capítulo 3 Los recolectores fallan — code 9
def fetch_all(fetch_page, size=100):
    """Si no se recibe todo, lanza una excepción. No devuelve resultados parciales."""
    items, page, total = [], 0, None
    while total is None or len(items) < total:
        body = fetch_page(page, size)
        total = body["total"]
        if not body["items"]:
            break
        items += body["items"]
        page += 1
    ids = {x["id"] for x in items}
    if len(ids) != total:
        raise ValueError(f"incomplete {len(ids)}/{total}")
    return items
