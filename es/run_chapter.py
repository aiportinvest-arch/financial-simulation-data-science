"""Ejecuta los archivos de un capítulo en el orden del libro y en un mismo espacio de nombres. Uso: python run_chapter.py ch03"""
import pathlib, sys
ns = {"__name__": "__main__"}
for f in sorted((pathlib.Path(__file__).parent / sys.argv[1]).glob("*.py")):
    print("==", f.name)
    try:
        exec(compile(f.read_text(encoding="utf-8"), f.name, "exec"), ns)
    except Exception as e:
        print("  No se ejecutó:", type(e).__name__, e)
