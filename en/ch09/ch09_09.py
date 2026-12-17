# Chapter 9 The Automated Check Report — code 9
SEVERITY = {"caution": 1, "warning": 2, "issue": 3}   # kept separate from RANK in Section 6

def action_list2(issues):
    groups = {}
    for i in issues:
        groups.setdefault(i["cause"], []).append(i)
    out = []
    for items in groups.values():          # keep first-seen order
        top = max(items, key=lambda x: SEVERITY[x["level"]])
        more = len(items) - 1
        tail = f" (+{more} from the same cause)" if more else ""
        out.append((SEVERITY[top["level"]], top["line"] + tail))
    out.sort(key=lambda x: -x[0])          # stable sort
    return [line for _, line in out]

demo = [  # hypothetical example
    {"cause": "site-x", "level": "caution", "line": "site-x data delayed"},
    {"cause": "backup", "level": "issue", "line": "backup mismatch"},
    {"cause": "site-x", "level": "issue", "line": "site-x build failed"},
]
print(action_list2(demo))
# ['site-x build failed (+1 from the same cause)', 'backup mismatch']
