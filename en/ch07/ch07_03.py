# Chapter 7 Human or Bot? — code 3
import re

BOT_UA = re.compile(
    r"bot|crawl|spider|preview|headless|python|curl|wget|java", re.I)
BOT_PATH = re.compile(r"^/wp-|^/xmlrpc|/\.env|/\.git")

def human_range(rows, our_ids=frozenset()):
    """rows: [{"vid": anonymous visit key, "path": ..., "ua": ...,
               "status": 200, "html": True, "ref_self": False}, ...]
    lower bound = visit keys that viewed two or more pages or moved within the site
    upper bound = visit keys that fetched an HTML page after removing bot marks"""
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
