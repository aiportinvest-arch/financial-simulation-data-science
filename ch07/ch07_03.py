# 7장 사람인가 봇인가 — 코드 3
import re

BOT_UA = re.compile(
    r"bot|crawl|spider|preview|headless|python|curl|wget|java", re.I)
BOT_PATH = re.compile(r"^/wp-|^/xmlrpc|/\.env|/\.git")

def human_range(rows, our_ids=frozenset()):
    """rows: [{"vid": 익명 방문 키, "path": ..., "ua": ...,
               "status": 200, "html": True, "ref_self": False}, ...]
    하한 = 두 쪽 이상 봤거나 사이트 안에서 이동한 방문 키 수
    상한 = 봇 표시를 뺀 뒤 HTML 쪽을 받은 방문 키 수"""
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
