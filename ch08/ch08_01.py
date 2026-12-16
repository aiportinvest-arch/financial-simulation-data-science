# 8장 배포·백업 정합성 — 코드 1
import hashlib
import json
from pathlib import Path

SKIP = (".env", ".git/", "__pycache__/", "logs/")

def manifest(root: Path) -> dict:
    """상대 경로 -> sha256.
    배포할 때 한 번 만들어 배포본과 함께 둔다."""
    out = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_file() and not any(s in rel for s in SKIP):
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out

def fingerprint(m: dict) -> str:
    """해시표 전체를 짧은 지문 하나로.
    같으면 파일 단위로 볼 필요가 없다."""
    text = json.dumps(m, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]

def compare(expected: dict, live: dict) -> dict:
    missing = sorted(expected.keys() - live.keys())
    extra = sorted(live.keys() - expected.keys())
    changed = sorted(k for k in expected.keys() & live.keys()
                     if expected[k] != live[k])
    ok = len(expected) - len(missing) - len(changed)
    return {"line": f"{ok}/{len(expected)} 일치",
            "missing": missing, "extra": extra, "changed": changed}
