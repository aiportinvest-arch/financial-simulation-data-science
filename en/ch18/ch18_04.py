# Chapter 18 Reporting Through Screens and Reports — code 4
import re

RULES = [
    (r"PSI.*\bfail(?!/| verdict)", "PSI labeled pass/fail"),
    (r"no effect", "check whether this rewrites 'not shown'"),
    (r"hit( rate)? ?\d+%", "write hits as 'k of n'"),
    (r"[Rr]isk signal", "say what the alarm is for and at what level"),
]

def lint(text):
    out = []
    for no, line in enumerate(text.splitlines(), 1):
        for pattern, why in RULES:
            if re.search(pattern, line):
                out.append((no, why))
    return out

before = """KOSPI model status: PSI 4.76 (fail). Return −27.1%.
90% range hit rate 67%. Risk signal raised."""
after = """PSI 4.76. Large (threshold 0.25). Not a pass/fail verdict.
12-month 90% range hits: 8 of 12."""
print(lint(before))
print(lint(after))
