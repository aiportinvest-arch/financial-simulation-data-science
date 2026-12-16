# 9장 자동 점검 리포트 — 코드 8
def action_list(issues: list[dict]) -> list[str]:
    """issues: [{"cause": "news-site", "line": "..."}, ...]
    원인마다 첫 줄 하나만 남긴다."""
    seen, out = set(), []
    for i in issues:
        if i["cause"] not in seen:
            seen.add(i["cause"])
            out.append(i["line"])
    return out
