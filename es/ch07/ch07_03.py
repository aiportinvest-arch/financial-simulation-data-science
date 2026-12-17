# Capítulo 7 ¿Persona o bot? — code 3
import re

BOT_UA = re.compile(
    r"bot|crawl|spider|preview|headless|python|curl|wget|java", re.I)
BOT_PATH = re.compile(r"^/wp-|^/xmlrpc|/\.env|/\.git")

def human_range(rows, our_ids=frozenset()):
    """rows: [{"vid": clave anónima de visita, "path": ..., "ua": ...,
               "status": 200, "html": True, "ref_self": False}, ...]
    cota inferior = claves de visita que vieron dos páginas o más, o se movieron dentro del sitio
    cota superior = claves de visita que recibieron una página HTML tras quitar las marcas de bot"""
    pages, moved = {}, set()
    for r in rows:
        if r["vid"] in our_ids or r["status"] >= 400:
            continue
        if (not r["ua"] or BOT_UA.search(r["ua"])
                or BOT_PATH.search(r["path"])):
            continue
        if r["html"]:
            pages[r["vid"]] = pages.get(r["vid"], 0) + 1
            if r["ref_self"]:
                moved.add(r["vid"])
    low = len({v for v, n in pages.items() if n >= 2} | moved)
    return low, len(pages)
