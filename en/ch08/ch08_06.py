# Chapter 8 Deployment and Backup Consistency — code 6
def which_deploy(live_fp: str, log_lines):
    """Dates of deployments with the same fingerprint as now. Empty list if none."""
    rows = (ln.rstrip("\n").split("\t") for ln in log_lines)
    return [when for when, fp, _ in rows if fp == live_fp]
