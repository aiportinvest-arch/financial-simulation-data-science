# Capítulo 9 El informe de verificación automática — code 8
def action_list(issues: list[dict]) -> list[str]:
    """issues: [{"cause": "news-site", "line": "..."}, ...]
    Deja solo la primera línea de cada causa."""
    seen, out = set(), []
    for i in issues:
        if i["cause"] not in seen:
            seen.add(i["cause"])
            out.append(i["line"])
    return out
