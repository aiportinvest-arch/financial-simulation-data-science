# 1장 1인 운영 시스템 한 바퀴 — 코드 2
import hashlib
from pathlib import Path

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def compare(manifest, root):
    """manifest: {상대 경로: 배포 때의 해시}"""
    missing, changed = [], []
    for rel, expected in manifest.items():
        target = Path(root) / rel
        if not target.exists():
            missing.append(rel)
        elif digest(target) != expected:
            changed.append(rel)
    return missing, changed
