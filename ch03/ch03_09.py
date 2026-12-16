# 3장 수집기는 실패한다 — 코드 9
def fetch_all(fetch_page, size=100):
    """전체를 다 받지 못하면 예외. 부분 결과는 돌려주지 않는다."""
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
