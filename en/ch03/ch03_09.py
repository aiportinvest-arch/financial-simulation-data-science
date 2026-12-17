# Chapter 3 Collectors Fail — code 9
def fetch_all(fetch_page, size=100):
    """Raise if not everything was fetched. Never return a partial result."""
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
