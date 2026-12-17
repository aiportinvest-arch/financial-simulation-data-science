# Chapter 1 A Lap Around a One-Person System — code 2
import hashlib
from pathlib import Path

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def compare(manifest, root):
    """manifest: {relative path: hash at deployment}"""
    missing, changed = [], []
    for rel, expected in manifest.items():
        target = Path(root) / rel
        if not target.exists():
            missing.append(rel)
        elif digest(target) != expected:
            changed.append(rel)
    return missing, changed
