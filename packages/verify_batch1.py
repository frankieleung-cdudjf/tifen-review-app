#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数学选必二向量题库·第1批 独立校验 (D1)
不依赖生成器: 从包文件读题, 用 sympy 按题干数字重新推导答案并比对.
检查: 总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案.
用法: python3 verify_batch1.py
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from sympy import Rational as R, symbols, solve

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "math-xb2-batch1.json")
FORBIDDEN = ["洛必达", "泰勒", "定积分", "叉乘", "叉积", "混合积", "行列式"]
DIFFS = {"基础", "中档", "较难"}

def nums(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]

def ans_nums(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]

def opt_text(q):
    """正确选项的文本(去掉 'A. ' 前缀与 $ 符)"""
    a = q["answer"]
    for o in q.get("options", []):
        if o.startswith(a + "."):
            return o[3:].strip().strip("$")
    return ""

def opt_num(q):
    t = opt_text(q)
    m = re.findall(r"-?\d+/\d+|-?\d+", t)
    return m[0] if m else None

def frac(s):
    return Fraction(s) if s else None

def check_num(got, want, ctx, fails):
    if got is None or Fraction(got) != Fraction(want):
        fails.append(f"{ctx}: 期望 {want}, 得到 {got}")

def main():
    data = json.load(open(PKG, encoding="utf-8"))
    fails, passed, total_checked = [], 0, 0
    # ---- 结构 ----
    if len(data) != 312:
        fails.append(f"总数 {len(data)} != 312")
    ids = [q["id"] for q in data]
    if len(set(ids)) != len(ids):
        fails.append("ID 重复")
    for q in data:
        for k in ("id", "subject", "chapter", "set", "setTitle", "type", "stem", "answer", "analysis", "source", "difficulty"):
            if k not in q:
                fails.append(f"{q.get('id')}: 缺字段 {k}")
        if q.get("subject") != "数学" or q.get("source") != "数学选必二向量题库":
            fails.append(f"{q['id']}: subject/source 异常")
        if q["difficulty"]["gaokao"] not in DIFFS or q["difficulty"]["school"] not in DIFFS:
            fails.append(f"{q['id']}: difficulty 取值异常")
        if q["type"] in ("单选", "多选"):
            if len(q.get("options", [])) != 4:
                fails.append(f"{q['id']}: 选项数 != 4")
            vals = [o[3:] for o in q.get("options", [])]
            if len(set(vals)) != 4:
                fails.append(f"{q['id']}: 选项有重复 {vals}")
            if q["type"] == "单选" and q["answer"] not in "ABCD":
                fails.append(f"{q['id']}: 单选答案异常")
            if q["type"] == "多选" and not re.fullmatch(r"[A-D]{2,4}", q["answer"]):
                fails.append(f"{q['id']}: 多选答案异常")
        blob = json.dumps(q, ensure_ascii=False)
        for w in FORBIDDEN:
            if w in blob:
                fails.append(f"{q['id']}: 含禁词 {w}")
        if "×" in q["stem"] and ("⃗" in q["stem"] or "向量" in q["stem"]):
            fails.append(f"{q['id']}: 向量间出现 × 号")
        if q["stem"].count("$") % 2 or q["analysis"].count("$") % 2:
            fails.append(f"{q['id']}: $ 不成对")
        if "figure" in q:
            try:
                root = ET.fromstring(q["figure"])
                assert root.tag.endswith("svg")
                txts = [e.text or "" for e in root.iter() if e.tag.endswith("text")]
                if not txts:
                    fails.append(f"{q['id']}: SVG 无文字标注")
            except Exception as e:
                fails.append(f"{q['id']}: SVG 解析失败 {e}")
    # 每套 8 道: 单选3 多选1 填空2 解答2
    from collections import Counter
    for s in sorted(set(q["set"] for q in data)):
        c = Counter(q["type"] for q in data if q["set"] == s)
        if dict(c) != {"单选": 3, "多选": 1, "填空": 2, "解答": 2}:
            fails.append(f"{s}: 题型分布 {dict(c)}")
    # ---- 数值重算 (按考点/题号, 从题干数字独立推导) ----
    def cp_of(q):
        return int(q["id"].split("-")[2])
    def slot_of(q):
        return int(q["id"].split("-")[4])
    for q in data:
        cp, sl = cp_of(q), slot_of(q)
        ctx = q["id"]
        try:
            before = len(fails)
            ok = verify_one(q, cp, sl, fails)
            if ok is not None:
                total_checked += 1
                if ok and len(fails) == before:
                    passed += 1
        except Exception as e:
            fails.append(f"{ctx}: 校验异常 {e!r}")
    print(f"结构+数值校验: 通过 {passed}/{total_checked} 道 (数值重算)")
    print(f"有图题数: {sum(1 for q in data if 'figure' in q)}")
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails[:40]:
            print(" -", f)
        sys.exit(1)
    print("ALL PASS")

def verify_one(q, cp, sl, fails):
    """数值重算: 返回 True=通过, False=失败(已记 fails), None=本槽位无数值重算."""
    stem, ans = q["stem"], q["answer"]
    def g(pat, txt=None, grp=1):
        m = re.search(pat, txt if txt is not None else stem)
        return int(m.group(grp)) if m else None
    def g2(pat, txt=None):
        m = re.search(pat, txt if txt is not None else stem)
        return (int(m.group(1)), int(m.group(2))) if m else (None, None)
    def sgn(stem_, a, b):
        # 题干形如 2n+1 / 2n-1: 由符号决定 b 的正负
        return -abs(b) if f"{a}n-" in stem_ else abs(b)
    def opt_frac(q):
        t = opt_text(q)
        m = re.search(r"\\frac\{(-?\d+)\}\{(\d+)\}", t)
        if m: return Fraction(int(m.group(1)), int(m.group(2)))
        mm = re.findall(r"-?\d+", t)
        return Fraction(int(mm[0])) if mm else None
    def ans_frac():
        m = re.search(r"\\frac\{(-?\d+)\}\{(\d+)\}", ans)
        if m: return Fraction(int(m.group(1)), int(m.group(2)))
        mm = re.findall(r"-?\d+", ans)
        return Fraction(int(mm[0])) if mm else None
    # ---------- 考点 1 ----------
    if cp == 1:
        if sl == 1:
            a, b = g2(r"a_n=(\d+)n[+-](\d+)"); m = g(r"a_\{(\d+)\}=")
            check_num(opt_frac(q), a * m + sgn(stem, a, b), q["id"], fails); return True
        if sl == 2:
            a, b = g2(r"a_n=(\d+)n[+-](\d+)"); M = g(r"则 \$(\d+)\$ 是")
            want = (M - sgn(stem, a, b)) // a
            if f"第 ${want}$ 项" not in opt_text(q):
                fails.append(f"{q['id']}: 期望第 {want} 项, 选项为 {opt_text(q)}")
            return True
        if sl == 3:
            c = g(r"a_n=n\^2[+-](\d+)n")
            c = -c if "n^2-" in stem else c
            check_num(opt_frac(q), 16 + 4 * c, q["id"], fails); return True
        if sl == 5:
            a, b = g2(r"a_n=(\d+)n[+-](\d+)"); m = g(r"a_\{(\d+)\}=")
            check_num(ans_frac(), a * m + sgn(stem, a, b), q["id"], fails); return True
        if sl == 6:
            a, b = g2(r"a_n=(\d+)n[+-](\d+)"); M = g(r"a_k=(\d+)")
            check_num(ans_frac(), (M - sgn(stem, a, b)) // a, q["id"], fails); return True
        if sl == 8:
            m = re.search(r"a_1=(\d+).*?a_2=(\d+)", stem, re.S)
            a1v, a2v = int(m.group(1)), int(m.group(2))
            pp = a2v - a1v - 3; qq = a1v - 1 - pp; a6 = 36 + 6 * pp + qq
            an = ans_nums(ans)
            if pp not in an or qq not in an or a6 not in an:
                fails.append(f"{q['id']}: 期望 p={pp},q={qq},a6={a6}, 答案 {ans}")
            return True
    # ---------- 考点 2 ----------
    if cp == 2:
        if sl == 1:
            a1 = g(r"a_1=(\d+)"); k = g(r"a_\{n\+1\}-a_n=(\d+)n")
            check_num(opt_frac(q), a1 + 6 * k, q["id"], fails); return True
        if sl == 2:
            b = g(r"a_1=(\d+)")
            check_num(opt_frac(q), b * 5, q["id"], fails); return True
        if sl == 3:
            a1 = g(r"a_1=(\d+)"); c = g(r"a_\{n\+1\}=2a_n[+-](\d+)")
            c = -c if "2a_n-" in stem else c
            check_num(opt_frac(q), 2 * (2 * a1 + c) + c, q["id"], fails); return True
        if sl == 5:
            a1 = g(r"a_1=(\d+)"); k = g(r"a_\{n\+1\}-a_n=(\d+)n")
            check_num(ans_frac(), a1 + 15 * k, q["id"], fails); return True
        if sl == 6:
            a1 = g(r"a_1=(\d+)"); c = g(r"a_\{n\+1\}=2a_n[+-](\d+)")
            c = -c if "2a_n-" in stem else c
            a3 = 2 * (2 * a1 + c) + c
            check_num(ans_frac(), 2 * a3 + c, q["id"], fails); return True
        if sl == 7:
            a1 = g(r"a_1=(\d+)"); k = g(r"a_\{n\+1\}-a_n=(\d+)n")
            want = a1 + 45 * k
            if want not in ans_nums(ans):
                fails.append(f"{q['id']}: 期望 a10={want}, 答案 {ans}")
            return True
    # ---------- 考点 3 ----------
    if cp == 3:
        if sl in (1, 5):
            A, B = g2(r"S_n=(\d+)n\^2[+-](\d+)n"); B = -B if f"{A}n^2-" in stem else B
            m = 2 if sl == 1 else 4
            want = (A * m * m + B * m) - (A * (m - 1) ** 2 + B * (m - 1))
            got = opt_frac(q) if sl == 1 else ans_frac()
            check_num(got, want, q["id"], fails); return True
        if sl == 3:
            r = g(r"S_n=(\d+)\^n-1")
            check_num(opt_frac(q), r ** 3 - r ** 2, q["id"], fails); return True
        if sl == 6:
            r = g(r"S_n=(\d+)\^n-1")
            check_num(ans_frac(), (r - 1) * r ** 4, q["id"], fails); return True
        if sl == 8:
            r = g(r"S_n=(\d+)\^n-1")
            if (r ** 6 - 1) not in ans_nums(ans):
                fails.append(f"{q['id']}: 期望 S6={r**6-1}, 答案 {ans}")
            return True
    # ---------- 考点 4 ----------
    if cp == 4:
        if sl in (1, 5, 6):
            k, c = g2(r"a_n=n\^2-(\d+)n\+(\d+)")
            vals = [(t, t * t - k * t + c) for t in range(1, 11)]
            nm, vm = min(vals, key=lambda x: x[1])
            if sl == 1:
                if f"a_{{{nm}}}" not in opt_text(q):
                    fails.append(f"{q['id']}: 期望最小项 a_{nm}, 选项 {opt_text(q)}")
            elif sl == 5:
                check_num(ans_frac(), vm, q["id"], fails)
            else:
                check_num(ans_frac(), nm, q["id"], fails)
            return True
    # ---------- 考点 5 ----------
    if cp == 5:
        if sl in (1, 5):
            a1 = g(r"a_1=(\d+)"); N = int(re.findall(r"a_\{(\d+)\}", stem)[-1])
            seq = [R(a1), R(1) / (1 - R(a1)), (R(a1) - 1) / R(a1)]
            want = seq[(N - 1) % 3]
            got = opt_frac(q) if sl == 1 else ans_frac()
            if got != Fraction(want.p, want.q):
                fails.append(f"{q['id']}: 期望 {want}, 得到 {got}")
            return True
        if sl in (2, 6):
            s6 = [1, 2, 1, -1, -2, -1]
            N = int(re.findall(r"a_\{(\d+)\}", stem)[-1])
            want = s6[(N - 1) % 6]
            got = opt_frac(q) if sl == 2 else ans_frac()
            check_num(got, want, q["id"], fails); return True
    # ---------- 考点 6/7/8/10 ----------
    if cp in (6, 7, 8, 10):
        if cp == 6 and sl == 1:
            a1 = g(r"a_1=(\d+)"); d = g(r"d=(-?\d+)")
            check_num(opt_frac(q), a1 + 7 * d, q["id"], fails); return True
        if cp == 6 and sl == 2:
            a3 = g(r"a_3=(-?\d+)"); a7 = g(r"a_7=(-?\d+)")
            check_num(opt_frac(q), Fraction(a7 - a3, 4), q["id"], fails); return True
        if cp == 6 and sl == 5:
            a1 = g(r"a_1=(\d+)"); d = g(r"d=(-?\d+)")
            check_num(ans_frac(), a1 + 11 * d, q["id"], fails); return True
        if cp == 6 and sl == 6:
            a2 = g(r"a_2=(-?\d+)"); a5 = g(r"a_5=(-?\d+)")
            check_num(ans_frac(), Fraction(a5 - a2, 3), q["id"], fails); return True
        if cp == 7 and sl == 1:
            a6 = g(r"a_6=(-?\d+)")
            check_num(opt_frac(q), 2 * a6, q["id"], fails); return True
        if cp == 7 and sl == 3:
            s = g(r"a_2\+a_8=(-?\d+)")
            check_num(opt_frac(q), s // 2, q["id"], fails); return True
        if cp == 7 and sl == 5:
            a4 = g(r"a_4=(-?\d+)"); a10 = g(r"a_\{10\}=(-?\d+)")
            check_num(ans_frac(), Fraction(a4 + a10, 2), q["id"], fails); return True
        if cp == 8 and sl == 1:
            a1 = g(r"a_1=(\d+)"); d = g(r"d=(-?\d+)")
            check_num(opt_frac(q), 10 * a1 + 45 * d, q["id"], fails); return True
        if cp == 8 and sl == 2:
            a1 = g(r"a_1=(\d+)"); a9 = g(r"a_9=(-?\d+)")
            check_num(opt_frac(q), Fraction(9 * (a1 + a9), 2), q["id"], fails); return True
        if cp == 8 and sl == 5:
            a1 = g(r"a_1=(\d+)"); d = g(r"d=(-?\d+)")
            check_num(ans_frac(), 6 * a1 + 15 * d, q["id"], fails); return True
        if cp == 8 and sl == 8:
            s4 = g(r"S_4=(\d+)"); s8 = g(r"S_8=(\d+)")
            a1s, ds = symbols("a1 d")
            sol = solve([4 * a1s + 6 * ds - s4, 8 * a1s + 28 * ds - s8], (a1s, ds))
            a1v, dv = int(sol[a1s]), int(sol[ds])
            if (12 * a1v + 66 * dv) not in ans_nums(ans):
                fails.append(f"{q['id']}: 期望 S12={12*a1v+66*dv}, 答案 {ans}")
            return True
        if cp == 10 and sl == 5:
            m = re.search(r"S_n=(-?\d+(?:/\d+)?)n\^2", stem)
            A = Fraction(m.group(1))
            check_num(ans_frac(), 2 * A, q["id"], fails); return True
    # ---------- 考点 9 ----------
    if cp == 9:
        if sl in (1, 2, 5, 6):
            a1 = g(r"a_1=(\d+)"); d = -g(r"d=-(\d+)")
            npos = max(t for t in range(1, 60) if a1 + (t - 1) * d >= 0)
            vmax = npos * a1 + npos * (npos - 1) * d // 2
            if sl == 1:
                if f"S_{{{npos}}}" not in opt_text(q):
                    fails.append(f"{q['id']}: 期望 S_{npos}, 选项 {opt_text(q)}")
            elif sl == 2:
                check_num(opt_frac(q), vmax, q["id"], fails)
            elif sl == 5:
                check_num(ans_frac(), vmax, q["id"], fails)
            else:
                check_num(ans_frac(), npos, q["id"], fails)
            return True
    # ---------- 考点 11 ----------
    if cp == 11:
        if sl == 1:
            a1 = g(r"第一排有 \$(\d+)\$ 个"); d = g(r"多 \$(\d+)\$ 个"); n0 = g(r"第 \$(\d+)\$ 排")
            check_num(opt_frac(q), a1 + (n0 - 1) * d, q["id"], fails); return True
        if sl == 2:
            a1 = g(r"第一排有 \$(\d+)\$ 个"); d = g(r"多 \$(\d+)\$ 个"); n0 = g(r"前 \$(\d+)\$ 排")
            check_num(opt_frac(q), n0 * (2 * a1 + (n0 - 1) * d) // 2, q["id"], fails); return True
        if sl == 5:
            a1 = g(r"第一排有 \$(\d+)\$ 个"); d = g(r"多 \$(\d+)\$ 个")
            check_num(ans_frac(), a1 + 19 * d, q["id"], fails); return True
        if sl == 6:
            y1 = g(r"第一年生产 \$(\d+)\$ 台"); yd = g(r"多生产 \$(\d+)\$ 台"); yn = g(r"前 \$(\d+)\$ 年")
            check_num(ans_frac(), yn * (2 * y1 + (yn - 1) * yd) // 2, q["id"], fails); return True
    # ---------- 考点 12/13 ----------
    if cp in (12, 13):
        if cp == 12 and sl == 1:
            a1 = g(r"a_1=(\d+)"); qq = g(r"q=(\d+)")
            check_num(opt_frac(q), a1 * qq ** 4, q["id"], fails); return True
        if cp == 12 and sl == 2:
            a2 = g(r"a_2=(\d+)"); a5 = g(r"a_5=(\d+)")
            check_num(opt_frac(q), round((a5 / a2) ** (1 / 3)), q["id"], fails); return True
        if cp == 12 and sl == 5:
            a1 = g(r"a_1=(\d+)"); qq = g(r"q=(\d+)")
            check_num(ans_frac(), a1 * qq ** 5, q["id"], fails); return True
        if cp == 12 and sl == 6:
            a3 = g(r"a_3=(\d+)"); a6 = g(r"a_6=(\d+)")
            check_num(ans_frac(), round((a6 / a3) ** (1 / 3)), q["id"], fails); return True
        if cp == 13 and sl == 1:
            a5 = g(r"a_5=(\d+)")
            check_num(opt_frac(q), a5 * a5, q["id"], fails); return True
        if cp == 13 and sl == 3:
            prod = g(r"a_2\\cdot a_8=(\d+)")
            check_num(opt_frac(q), int(prod ** 0.5), q["id"], fails); return True
        if cp == 13 and sl == 5:
            a3 = g(r"a_3=(\d+)"); a7 = g(r"a_7=(\d+)")
            check_num(ans_frac(), a3 * a7, q["id"], fails); return True
    return None

if __name__ == "__main__":
    main()
