# Chapter 9 The Automated Check Report — code 1
def subject(date, issues, warns, parts):
    """parts: in the form [("screens", 44, 44), ("batch", 3, 3)]."""
    head = f"[{issues} issues]" if issues else "[OK]"
    tail = " · ".join(f"{n} {ok}/{total}" for n, ok, total in parts)
    return f"{head} [daily check] {date} · {warns} cautions · {tail}"
