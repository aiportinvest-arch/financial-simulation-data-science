# 8장 배포·백업 정합성 — 코드 12
from pathlib import Path

def same_ignoring_eol(a: Path, b: Path) -> bool:
    """진단용. 줄 끝만 다른지 확인한다."""
    fix = lambda p: p.read_bytes().replace(b"\r\n", b"\n")
    return fix(a) == fix(b)
