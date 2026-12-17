"""한 장의 코드를 책 순서대로 한 이름공간에서 실행합니다. 사용: python run_chapter.py ch03"""
import pathlib, sys
ns = {"__name__": "__main__"}
for f in sorted((pathlib.Path(__file__).parent / sys.argv[1]).glob("*.py")):
    print("==", f.name)
    try:
        exec(compile(f.read_text(encoding="utf-8"), f.name, "exec"), ns)
    except Exception as e:
        print("  실행 안 됨:", type(e).__name__, e)
