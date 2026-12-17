# Chapter 8 Deployment and Backup Consistency — code 12
from pathlib import Path

def same_ignoring_eol(a: Path, b: Path) -> bool:
    """For diagnosis. Checks whether only the line endings differ."""
    fix = lambda p: p.read_bytes().replace(b"\r\n", b"\n")
    return fix(a) == fix(b)
