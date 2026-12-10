#!/usr/bin/env python3
"""v8E: 从复习系统底本 physics-review-geo5-bom.html（只读）程序化抽取公式候选。
只读底本，输出 patches/formula-candidates.json（候选清单，不直接入 App）。
方法：解析 DATA.lessons[*].conclusion（每条二级考点的核心结论），用正则
抓取 "符号 = 表达式" 形公式，过滤数值代入式（右侧含具体数字+单位且无变量），
按 (学科, 左侧符号, 右侧骨架) 去重；同时记录来源考点 pid 与模块名。
"""
import json, re, sys
from collections import Counter

SRC = "/home/hatch/workspace/review-system/expansion-geo/buildG5/physics-review-geo5-bom.html"
OUT = "/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app/patches/formula-candidates.json"

s = open(SRC, encoding="utf-8").read()
i = s.find("var DATA = ")
data, _ = json.JSONDecoder().raw_decode(s[i + 11:])
mod = {m["id"]: m for m in data["modules"]}
pat = re.compile(r"([A-Za-z\u03b1-\u03c9][A-Za-z0-9\u03b1-\u03c9]{0,4})\s*=\s*([^，。；\n]{2,60})")

cands, seen = [], set()
for pid, ls in data["lessons"].items():
    mid = int(pid.split("-")[0])
    m = mod.get(mid, {})
    subj = m.get("subject") or "physics"
    txt = ls.get("conclusion", "") or ""
    for mt in pat.finditer(txt):
        lhs, rhs = mt.group(1).strip(), mt.group(2).strip()
        # 过滤：右侧纯数值代入（如 = 6 V、= 0.6 A、含 = 的二次等式链）与填空占位
        if re.fullmatch(r"[0-9.\-×x10^−+\s]+[A-Za-z\u03a9%]*", rhs):
            continue
        if "____" in rhs or rhs.count("=") > 0:
            continue
        key = (subj, lhs, re.sub(r"[^A-Za-z0-9\u03b1-\u03c9+\-*/^√()]", "", rhs)[:24])
        if key in seen:
            continue
        seen.add(key)
        cands.append({"subject": subj, "lhs": lhs, "rhs": rhs,
                      "pid": pid, "module": m.get("name", ""), "topic": m.get("chapter", "")})

by_subj = Counter(c["subject"] for c in cands)
by_mod = Counter((c["subject"], c["module"]) for c in cands)
json.dump({"total_lessons": len(data["lessons"]), "total_modules": len(data["modules"]),
           "candidates": len(cands), "by_subject": dict(by_subj),
           "modules_covered": len(by_mod), "items": cands},
          open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("lessons", len(data["lessons"]), "modules", len(data["modules"]))
print("candidates", len(cands), dict(by_subj), "modules covered", len(by_mod))
