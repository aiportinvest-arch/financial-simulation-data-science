"""Runs one chapter's files in book order in a single namespace. Usage: python run_chapter.py ch03"""
import pathlib, sys
ns = {"__name__": "__main__"}
for f in sorted((pathlib.Path(__file__).parent / sys.argv[1]).glob("*.py")):
    print("==", f.name)
    try:
        exec(compile(f.read_text(encoding="utf-8"), f.name, "exec"), ns)
    except Exception as e:
        print("  Not run:", type(e).__name__, e)
