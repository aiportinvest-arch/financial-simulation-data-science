# 8장 배포·백업 정합성 — 코드 10
import tarfile
from pathlib import Path

def check_backup(path: Path, prev_size: int, min_files: int):
    size = path.stat().st_size
    if size == 0 or size < prev_size * 0.5:
        return f"크기 이상: {size}"
    with tarfile.open(path) as tar:
        n = sum(1 for m in tar if m.isfile())
    return "확인" if n >= min_files else f"파일 수 부족: {n}"
