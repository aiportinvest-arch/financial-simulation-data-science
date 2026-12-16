# 8장 배포·백업 정합성 — 코드 14
def mail_line(site: str, result: dict, list_file: str) -> str:
    n_extra = len(result["extra"])
    bad = len(result["missing"]) + len(result["changed"])
    line = f"{site} 배포본 대조: {result['line']}"
    if n_extra:
        line += f", 남는 파일 {n_extra}"
    if bad or n_extra:
        line += f" (목록: {list_file})"
    return line
