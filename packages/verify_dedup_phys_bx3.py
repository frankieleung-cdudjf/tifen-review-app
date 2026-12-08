#!/usr/bin/env python3
"""物理必修三向量题库：库内题干去重检查（新增）。

背景：各章 verify 脚本只查“同一考点 3 套内不得出现完全相同的题目”
（cp_key + exact(stem) + options + answer），以及与旧 119 道库的重叠，
未查新库 6,792 道之间跨考点的题干复用。本脚本补这一道检查。

口径：题干去重以 exact(stem)（去空白后的题干原文）为准，与 verify 脚本
的 exact() 一致。另附规范化口径（去 LaTeX/数字）供参考。
本检查只输出数字、不判定通过/失败：跨考点复用同一模板习题是生成器的
既定做法（与数学选必二轮一致，不作全库去重），是否做全库去重等用户定夺。
用法：python3 packages/verify_dedup_phys_bx3.py
"""
import json, re, os, glob
from collections import Counter

PKG = os.path.dirname(os.path.abspath(__file__))

def exact(s):
    return re.sub(r"\s+", "", str(s))

def norm(s):
    s = str(s).replace("$", " ")
    s = re.sub(r"\d+(\.\d+)?", "#", s)
    s = re.sub(r"\s+", "", s)
    return s

def main():
    packs = {}
    allq = []
    for f in sorted(glob.glob(os.path.join(PKG, "phys-bx3-*.json"))):
        if "manifest" in f:
            continue
        d = json.load(open(f, encoding="utf-8"))
        packs[os.path.basename(f)] = d
        allq += d
    print(f"全库题数：{len(allq)}")
    dist = len({exact(q["stem"]) for q in allq})
    print(f"不同题干（exact）：{dist}，复用率 {(1 - dist / len(allq)) * 100:.1f}%"
          f"（{len(allq) - dist} 道题的题干在库内另有相同题干）")
    print(f"不同题干（规范化，去 LaTeX/数字）：{len({norm(q['stem']) for q in allq})}")
    print("\n分章（exact 口径）：")
    for name, d in packs.items():
        dd = len({exact(q["stem"]) for q in d})
        print(f"  {name:28s} 题数 {len(d):5d}  不同题干 {dd:4d}  复用率 {(1 - dd / len(d)) * 100:5.1f}%")
    c = Counter(exact(q["stem"]) for q in allq)
    print("\n重复最多的题干（exact 口径，前 10）：")
    for stem, n in c.most_common(10):
        print(f"  {n:3d} 次 | {stem[:100]}")
    cn = Counter(norm(q["stem"]) for q in allq)
    print("\n重复最多的模板（规范化口径，前 5）：")
    for stem, n in cn.most_common(5):
        print(f"  {n:3d} 次 | {stem[:100]}")
    # 同一考点 3 套内完全相同题目（verify 脚本已查，此处复核，全库应为 0）
    seen, dup = set(), 0
    for q in allq:
        cp = "-".join(q["id"].split("-")[:3])
        k = cp + "|" + exact(q["stem"]) + "|" + "|".join(sorted(q.get("options") or [])) + "|" + exact(q["answer"])
        if k in seen:
            dup += 1
        seen.add(k)
    print(f"\n同一考点内完全相同题目：{dup}（应为 0）")
    print("\n结论：本检查只报告数字。是否做全库去重，等用户定夺后再做。")

if __name__ == "__main__":
    main()
