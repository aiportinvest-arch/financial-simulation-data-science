# 9장 자동 점검 리포트 — 코드 9
SEVERITY = {"주의": 1, "경고": 2, "이상": 3}   # 6절의 RANK와 따로 둔다

def action_list2(issues):
    groups = {}
    for i in issues:
        groups.setdefault(i["cause"], []).append(i)
    out = []
    for items in groups.values():          # 처음 나온 순서 유지
        top = max(items, key=lambda x: SEVERITY[x["level"]])
        more = len(items) - 1
        tail = f" (같은 원인 점검 {more}건 더)" if more else ""
        out.append((SEVERITY[top["level"]], top["line"] + tail))
    out.sort(key=lambda x: -x[0])          # 안정 정렬
    return [line for _, line in out]

demo = [  # 가상 예시
    {"cause": "site-x", "level": "주의", "line": "site-x 자료 지연"},
    {"cause": "backup", "level": "이상", "line": "백업 어긋남"},
    {"cause": "site-x", "level": "이상", "line": "site-x 빌드 실패"},
]
print(action_list2(demo))
# ['site-x 빌드 실패 (같은 원인 점검 1건 더)', '백업 어긋남']
