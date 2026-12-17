# Chapter 8 Deployment and Backup Consistency — code 14
def mail_line(site: str, result: dict, list_file: str) -> str:
    n_extra = len(result["extra"])
    bad = len(result["missing"]) + len(result["changed"])
    line = f"{site} deployed-copy comparison: {result['line']}"
    if n_extra:
        line += f", extra files {n_extra}"
    if bad or n_extra:
        line += f" (list: {list_file})"
    return line
