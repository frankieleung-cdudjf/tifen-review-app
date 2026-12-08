#!/usr/bin/env python3
"""全库去重：生成各章去重任务清单（dedup-<章>.json）+ 全局 keeper 题干表。

规则：
- exact(stem)（去空白题干原文）相同的题，只保留首次出现者（keeper），其余全部替换。
- 首次出现顺序：分包顺序 ch9 -> ch10 -> ch11 -> ch12 -> ch13 -> cross，包内按文件顺序。
- 各题的模板函数按 gen 脚本 assemble() 的轮换公式推导（6 章公式相同）：
  sc_idx=[(ci*3+si*3+i)%len(SC) for i in range(3)]，mc_idx=(ci+si)%len(MC)，
  f_idx=[(ci*2+si*2+i)%len(FILL) for i in range(2)]，p_idx=[(ci*2+si*2+i)%len(PROB) for i in range(2)]。
- 例外：PHY-BX3-176-C-03 / PHY-BX3-213-B-02 于 2026-12-08 互换过挂靠，
  模板按内容判定（213-B-02 为 sc_fault，176-C-03 为 sc_motor），不按 qid 轮换。
用法：python3 packages/dedup_plan.py
输出：packages/dedup-ch9.json 等 6 份 + packages/dedup-keeper-stems.json
"""
import json, os, re, sys, importlib
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "packages")
sys.path.insert(0, PKG)

ORDER = ["ch9", "ch10", "ch11", "ch12", "ch13", "cross"]
GEN_MOD = {n: f"gen_phys_bx3_{n}" for n in ORDER}

def exact(s):
    return re.sub(r"\s+", "", str(s))

def main():
    packs = {}
    allq = []
    for name in ORDER:
        d = json.load(open(os.path.join(PKG, f"phys-bx3-{name}.json"), encoding="utf-8"))
        packs[name] = d
        allq += d
    # ---- duplicate groups + keeper ----
    groups = defaultdict(list)
    for q in allq:
        groups[exact(q["stem"])].append(q["id"])
    keeper = {}
    for stem, ids in groups.items():
        keeper[stem] = ids[0]
    qmap = {q["id"]: q for q in allq}
    id2pack = {}
    for name, d in packs.items():
        for q in d:
            id2pack[q["id"]] = name
    to_replace = []
    for stem, ids in groups.items():
        for qid in ids[1:]:
            to_replace.append(qid)
    print(f"total {len(allq)} | distinct stems {len(groups)} | to replace {len(to_replace)}")
    # ---- template mapping per chapter ----
    manifests = {}
    for name in ORDER:
        mod = importlib.import_module(GEN_MOD[name])
        CPS = mod.CPS
        ci_of = {cp["cp"]: i for i, cp in enumerate(CPS)}
        SC, MC, FILL, PROB = mod.SC, mod.MC, mod.FILL, mod.PROB
        def template_of(qid):
            if qid == "PHY-BX3-213-B-02":
                return "sc_fault"
            if qid == "PHY-BX3-176-C-03":
                return "sc_motor"
            m = re.match(r"PHY-BX3-(\d{3})-([ABC])-(\d{2})", qid)
            cpno, letter, slot = int(m.group(1)), m.group(2), int(m.group(3)) - 1
            ci, si = ci_of[cpno], "ABC".index(letter)
            if slot < 3:
                return SC[(ci * 3 + si * 3 + slot) % len(SC)].__name__
            if slot == 3:
                return MC[(ci + si) % len(MC)].__name__
            if slot < 6:
                return FILL[(ci * 2 + si * 2 + (slot - 4)) % len(FILL)].__name__
            return PROB[(ci * 2 + si * 2 + (slot - 6)) % len(PROB)].__name__
        # sanity: template function names exist in module
        for q in packs[name]:
            t = template_of(q["id"])
            assert hasattr(mod, t), (q["id"], t)
        reps = []
        for qid in to_replace:
            if id2pack[qid] != name:
                continue
            q = qmap[qid]
            reps.append({
                "qid": qid,
                "checkpoint": q["chapter"],
                "set": q["set"],
                "type": q["type"],
                "slot": int(qid[-2:]),
                "template": template_of(qid),
                "difficulty": q["difficulty"],
                "has_figure": bool(q.get("figure")),
                "old_stem": q["stem"],
            })
        # per-template stats
        tstat = {}
        for q in packs[name]:
            t = template_of(q["id"])
            s = tstat.setdefault(t, {"occurrences": 0, "distinct_stems": set(), "to_replace": 0})
            s["occurrences"] += 1
            s["distinct_stems"].add(exact(q["stem"]))
        for r in reps:
            tstat[r["template"]]["to_replace"] += 1
        for t, s in tstat.items():
            s["distinct_stems"] = len(s["distinct_stems"])
            # concept template: its stems contain no digits
            s["is_concept"] = not any(re.search(r"\d", q["stem"]) for q in packs[name] if template_of(q["id"]) == t)
            s["has_figure"] = any(q.get("figure") for q in packs[name] if template_of(q["id"]) == t)
        manifests[name] = {
            "chapter": name,
            "pack": f"packages/phys-bx3-{name}.json",
            "gen": f"packages/{GEN_MOD[name]}.py",
            "verify": f"packages/verify_phys-bx3-{name}.py",
            "total": len(packs[name]),
            "to_replace_count": len(reps),
            "replacements": reps,
            "template_stats": tstat,
        }
        print(f"{name}: total {len(packs[name])} | to replace {len(reps)} | templates {len(tstat)}")
        with open(os.path.join(PKG, f"dedup-{name}.json"), "w", encoding="utf-8") as f:
            json.dump(manifests[name], f, ensure_ascii=False, indent=1)
    # ---- global keeper stems (for cross-chapter uniqueness checks) ----
    keeper_list = sorted(keeper.keys())
    with open(os.path.join(PKG, "dedup-keeper-stems.json"), "w", encoding="utf-8") as f:
        json.dump({"count": len(keeper_list), "stems": keeper_list}, f, ensure_ascii=False, indent=1)
    print(f"keeper stems written: {len(keeper_list)}")
    # ---- concept template summary ----
    print("\nconcept templates needing new variants (per chapter):")
    for name in ORDER:
        for t, s in sorted(manifests[name]["template_stats"].items()):
            if s["is_concept"] and s["to_replace"] > 0:
                print(f"  {name} {t}: occurrences {s['occurrences']} distinct {s['distinct_stems']} to_replace {s['to_replace']} fig={s['has_figure']}")

if __name__ == "__main__":
    main()
