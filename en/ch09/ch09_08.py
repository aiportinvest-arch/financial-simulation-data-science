# Chapter 9 The Automated Check Report — code 8
def action_list(issues: list[dict]) -> list[str]:
    """issues: [{"cause": "news-site", "line": "..."}, ...]
    Keep only the first line for each cause."""
    seen, out = set(), []
    for i in issues:
        if i["cause"] not in seen:
            seen.add(i["cause"])
            out.append(i["line"])
    return out
