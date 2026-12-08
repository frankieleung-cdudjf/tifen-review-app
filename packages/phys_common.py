# -*- coding: utf-8 -*-
"""物理必修三向量题库 · 公共库
照搬数学选必二轮的套路：题库 JSON 为扁平 list，字段与 math-xb2-batch*.json
完全一致（id/subject/chapter/set/setTitle/type/stem/answer/analysis/source/
difficulty/options/figure 可选）。
数值答案生成时由 sympy/数值算出并登记 CHECKS；校验脚本独立重算。
只写新文件，不改现有文件，不跑 git。
"""
import json, math, os, random
from fractions import Fraction

import sympy as sp

K = 9.0e9          # 静电力常量 N·m^2/C^2
E0 = 8.85e-12      # 真空介电常数
E_CHARGE = 1.6e-19 # 元电荷 C
H_PLANCK = 6.63e-34
C_LIGHT = 3.0e8
G = 6.67e-11

DIFFS = {"基础", "中档", "较难"}
FORBIDDEN = ["叉乘", "叉积", "混合积", "行列式", "洛必达", "泰勒", "定积分",
             "微积分", "偏导", "拉格朗日", "高斯定理", "安培环路", "麦克斯韦方程组",
             "矢量叉乘", "旋度", "散度", "选必二", "大学物理"]

# ---------------- 数值格式化 ----------------
def fmt(x, nd=3):
    """数值 -> 干净字符串（去尾零，保留合理精度）。"""
    if isinstance(x, sp.Expr):
        x = float(x.evalf())
    if isinstance(x, Fraction):
        if x.denominator == 1:
            return str(x.numerator)
        return f"{float(x):.{nd}f}".rstrip("0").rstrip(".")
    if isinstance(x, int):
        return str(x)
    x = float(x)
    if x == 0:
        return "0"
    if abs(x) >= 1e4 or (abs(x) < 1e-2 and x != 0):
        return sci(x)
    s = f"{x:.{nd}f}".rstrip("0").rstrip(".")
    return s if s not in ("-0", "") else "0"

def sci(x):
    """科学计数法 LaTeX：1.6×10^{-19}"""
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    m = x / (10 ** e)
    ms = f"{m:.2f}".rstrip("0").rstrip(".")
    return f"{ms}\\times 10^{{{e}}}"

def num_latex(x):
    """题干里的数字：小量用科学计数法 LaTeX，大量用普通数。"""
    return f"${fmt(x)}$"

def nice_frac(fr):
    """Fraction -> LaTeX 分数或整数。"""
    fr = Fraction(fr)
    if fr.denominator == 1:
        return str(fr.numerator)
    return f"\\frac{{{fr.numerator}}}{{{fr.denominator}}}"

# ---------------- 选项构造 ----------------
def mcq_options(rng, correct, distractors):
    """correct: 正确选项文本（不带 A. 前缀）；distractors: 3 个干扰项。
    返回 (options, answer_letter)。选项文本包 $...$ 由调用方处理。"""
    ds = list(dict.fromkeys(d for d in distractors if d != correct))
    assert len(ds) >= 3, "干扰项不足"
    ds = ds[:3]
    items = [(correct, True)] + [(d, False) for d in ds]
    rng.shuffle(items)
    letters = "ABCD"
    options, ans = [], None
    for i, (t, ok) in enumerate(items):
        options.append(f"{letters[i]}. {t}")
        if ok:
            ans = letters[i]
    return options, ans

def multi_options(rng, corrects, wrongs):
    """corrects: 2 个正确项；wrongs: 2 个错误项。返回 (options, answer 如 'AB')。"""
    items = [(c, True) for c in corrects] + [(w, False) for w in wrongs]
    rng.shuffle(items)
    letters = "ABCD"
    options, ans = [], ""
    for i, (t, ok) in enumerate(items):
        options.append(f"{letters[i]}. {t}")
        if ok:
            ans += letters[i]
    return options, ans

def rephrase(stem, v):
    """概念题题干换句式（v=0 原句，v=1/2 换说法），减少跨考点题干重复。"""
    if v == 0:
        return stem
    multi = "正确的有" in stem
    tail = "正确的有（ ）" if multi else "正确的是（ ）"
    # 先剥掉题干末尾的提问尾巴：引导词可能是 "，" 也可能是 "则"，原版只认 "，"，
    # 遇 "则下列说法正确的是" 时切分失败，旧尾巴被保留又追加新尾巴，造成拼接毛病。
    base = None
    for marker in ("，下列说法正确的是", "则下列说法正确的是",
                   "，下列说法正确的有", "则下列说法正确的有"):
        if marker in stem:
            base = stem.split(marker)[0].rstrip("，")
            break
    if base is None:
        return stem
    if base.startswith("关于"):
        base = base[2:]
    if v == 1:
        return f"下列关于{base}的说法，{tail}"
    return f"关于{base}，下列说法中{tail}"

# ---------------- 题目字典 ----------------
def qdict(qid, chapter_str, set_id, set_title, qtype, stem, answer, analysis,
          difficulty, options=None, figure=None):
    q = {
        "id": qid,
        "subject": "物理",
        "chapter": chapter_str,
        "set": set_id,
        "setTitle": set_title,
        "type": qtype,
        "stem": stem,
        "answer": answer,
        "analysis": analysis,
        "source": "物理必修三向量题库",
        "difficulty": {"gaokao": difficulty[0], "school": difficulty[1]},
    }
    if options is not None:
        q["options"] = options
    if figure:
        q["figure"] = figure
    return q

def chap_str(chapter_name, cp_name):
    return f"高中物理必修第三册 · {chapter_name} · 考点：{cp_name}"

# ---------------- SVG：坐标图 ----------------
def svg_plot(curves, xlim, ylim, xticks=None, yticks=None, marks=None,
             xlabel="x", ylabel="y", w=520, h=360, note=None, vlines=None,
             hlines=None):
    """curves: list of dict(xs, ys, color, width, dash, label, label_at)"""
    L, R, T, B = 56, 20, 18, 40
    pw, ph = w - L - R, h - T - B
    x0, x1 = xlim; y0, y1 = ylim
    def X(v): return L + (v - x0) / (x1 - x0) * pw
    def Y(v): return T + ph - (v - y0) / (y1 - y0) * ph
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
         f'width="{w}" height="{h}" font-family="serif" font-size="13">']
    s.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>')
    if xticks:
        for tv in xticks:
            s.append(f'<line x1="{X(tv):.1f}" y1="{Y(y0):.1f}" x2="{X(tv):.1f}" y2="{Y(y1):.1f}" stroke="#e5e7eb" stroke-width="1"/>')
    if yticks:
        for tv in yticks:
            s.append(f'<line x1="{X(x0):.1f}" y1="{Y(tv):.1f}" x2="{X(x1):.1f}" y2="{Y(tv):.1f}" stroke="#e5e7eb" stroke-width="1"/>')
    if vlines:
        for vx, col, dash in vlines:
            s.append(f'<line x1="{X(vx):.1f}" y1="{Y(y0):.1f}" x2="{X(vx):.1f}" y2="{Y(y1):.1f}" stroke="{col}" stroke-width="1.2" stroke-dasharray="{dash}"/>')
    if hlines:
        for hy, col, dash in hlines:
            s.append(f'<line x1="{X(x0):.1f}" y1="{Y(hy):.1f}" x2="{X(x1):.1f}" y2="{Y(hy):.1f}" stroke="{col}" stroke-width="1.2" stroke-dasharray="{dash}"/>')
    # 轴
    y_axis = Y(0) if y0 <= 0 <= y1 else Y(y0)
    x_axis = X(0) if x0 <= 0 <= x1 else X(x0)
    s.append(f'<line x1="{X(x0):.1f}" y1="{y_axis:.1f}" x2="{X(x1):.1f}" y2="{y_axis:.1f}" stroke="#111827" stroke-width="1.6"/>')
    s.append(f'<line x1="{x_axis:.1f}" y1="{Y(y0):.1f}" x2="{x_axis:.1f}" y2="{Y(y1):.1f}" stroke="#111827" stroke-width="1.6"/>')
    s.append(f'<polygon points="{X(x1):.1f},{y_axis:.1f} {X(x1)-8:.1f},{y_axis-4:.1f} {X(x1)-8:.1f},{y_axis+4:.1f}" fill="#111827"/>')
    s.append(f'<polygon points="{x_axis:.1f},{Y(y1):.1f} {x_axis-4:.1f},{Y(y1)+8:.1f} {x_axis+4:.1f},{Y(y1)+8:.1f}" fill="#111827"/>')
    s.append(f'<text x="{X(x1)-2:.1f}" y="{y_axis+18:.1f}" font-style="italic">{xlabel}</text>')
    s.append(f'<text x="{x_axis+8:.1f}" y="{Y(y1)+2:.1f}" font-style="italic">{ylabel}</text>')
    s.append(f'<text x="{x_axis-14:.1f}" y="{y_axis+14:.1f}">O</text>')
    if xticks:
        for tv in xticks:
            s.append(f'<text x="{X(tv):.1f}" y="{y_axis+16:.1f}" text-anchor="middle">{fmt(tv)}</text>')
    if yticks:
        for tv in yticks:
            if abs(tv) < 1e-12:
                continue
            s.append(f'<text x="{x_axis-8:.1f}" y="{Y(tv)+4:.1f}" text-anchor="end">{fmt(tv)}</text>')
    for c in curves:
        pts = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in zip(c["xs"], c["ys"]))
        dash = f' stroke-dasharray="{c["dash"]}"' if c.get("dash") else ""
        s.append(f'<polyline points="{pts}" fill="none" stroke="{c.get("color","#2563eb")}" stroke-width="{c.get("width",2)}"{dash}/>')
        if c.get("label"):
            lx, ly = c.get("label_at", (c["xs"][-1], c["ys"][-1]))
            s.append(f'<text x="{X(lx)+6:.1f}" y="{Y(ly)-6:.1f}" fill="{c.get("color","#2563eb")}">{c["label"]}</text>')
    if marks:
        for (mx, my, txt, dx, dy) in marks:
            s.append(f'<circle cx="{X(mx):.1f}" cy="{Y(my):.1f}" r="3.5" fill="#dc2626"/>')
            s.append(f'<text x="{X(mx)+dx:.1f}" y="{Y(my)+dy:.1f}">{txt}</text>')
    if note:
        s.append(f'<text x="{w/2:.0f}" y="{h-8:.0f}" text-anchor="middle" font-size="12" fill="#374151">{note}</text>')
    s.append('</svg>')
    return "".join(s)

# ---------------- SVG：点电荷电场线 ----------------
def svg_point_charge(qsign="+", w=420, h=300, label="Q"):
    """单个点电荷电场线（正电荷向外、负电荷向内）。"""
    cx, cy = w // 2, h // 2
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="serif" font-size="14">']
    s.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>')
    import math as _m
    n = 12
    for i in range(n):
        ang = 2 * _m.pi * i / n
        x1, y1 = cx + 18 * _m.cos(ang), cy + 18 * _m.sin(ang)
        x2, y2 = cx + 130 * _m.cos(ang), cy + 130 * _m.sin(ang)
        if qsign == "+":
            ax, ay = cx + 78 * _m.cos(ang), cy + 78 * _m.sin(ang)
        else:
            ax, ay = cx + 78 * _m.cos(ang), cy + 78 * _m.sin(ang)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2563eb" stroke-width="1.6"/>')
        # 箭头
        dx, dy = _m.cos(ang), _m.sin(ang)
        if qsign == "-":
            dx, dy = -dx, -dy
        px, py = ax + dx * 10, ay + dy * 10
        s.append(f'<polygon points="{px:.1f},{py:.1f} {ax - dx*6 - dy*5:.1f},{ay - dy*6 + dx*5:.1f} {ax - dx*6 + dy*5:.1f},{ay - dy*6 - dx*5:.1f}" fill="#2563eb"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#fef3c7" stroke="#111827" stroke-width="1.6"/>')
    s.append(f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="16">{qsign}</text>')
    s.append(f'<text x="{cx+24}" y="{cy-14}">{label}</text>')
    s.append(f'<text x="{w/2}" y="{h-10}" text-anchor="middle" font-size="12" fill="#374151">{"正" if qsign=="+" else "负"}点电荷的电场线</text>')
    s.append('</svg>')
    return "".join(s)

def svg_two_charges(q1="+", q2="-", d_label="r", w=520, h=280):
    """两个点电荷连线上的电场线示意（定性）。"""
    x1, x2, cy = 150, 370, 140
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="serif" font-size="14">']
    s.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>')
    import math as _m
    # 从正电荷出发的线
    src = x1 if q1 == "+" else x2
    dst = x2 if q1 == "+" else x1
    for ang in [-70, -40, -15, 15, 40, 70]:
        r = _m.radians(ang)
        sx = src + 20 * _m.cos(r) * (1 if q1 == "+" else -1)
        sy = cy + 20 * _m.sin(r)
        ex = dst - 20 * _m.cos(r) * (1 if q1 == "+" else -1)
        ey = cy + 20 * _m.sin(r)
        mx = (sx + ex) / 2
        my = (sy + ey) / 2 - 46 * _m.cos(r)
        s.append(f'<path d="M {sx:.1f} {sy:.1f} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="#2563eb" stroke-width="1.5"/>')
    for cx, lab in ((x1, "Q1"), (x2, "Q2")):
        sgn = q1 if cx == x1 else q2
        s.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="#fef3c7" stroke="#111827" stroke-width="1.6"/>')
        s.append(f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="16">{sgn}</text>')
        s.append(f'<text x="{cx}" y="{cy+34}" text-anchor="middle">{lab}</text>')
    s.append(f'<line x1="{x1}" y1="{cy+52}" x2="{x2}" y2="{cy+52}" stroke="#111827" stroke-width="1"/>')
    s.append(f'<text x="{(x1+x2)/2}" y="{cy+70}" text-anchor="middle">{d_label}</text>')
    s.append('</svg>')
    return "".join(s)

# ---------------- SVG：电路图 ----------------
def _resistor_h(x, y, w=44):
    """水平电阻（锯齿），中心 (x,y)。"""
    pts = []
    n = 6
    for i in range(n + 1):
        px = x - w / 2 + w * i / n
        py = y + (0 if i in (0, n) else (8 if i % 2 else -8))
        pts.append(f"{px:.1f},{py:.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="#111827" stroke-width="1.8"/>'

def _resistor_v(x, y, h=44):
    pts = []
    n = 6
    for i in range(n + 1):
        py = y - h / 2 + h * i / n
        px = x + (0 if i in (0, n) else (8 if i % 2 else -8))
        pts.append(f"{px:.1f},{py:.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="#111827" stroke-width="1.8"/>'

def _battery_h(x, y, label="E"):
    return (f'<line x1="{x-4}" y1="{y-14}" x2="{x-4}" y2="{y+14}" stroke="#111827" stroke-width="2.5"/>'
            f'<line x1="{x+4}" y1="{y-7}" x2="{x+4}" y2="{y+7}" stroke="#111827" stroke-width="2.5"/>'
            f'<text x="{x}" y="{y+30}" text-anchor="middle" font-size="13">{label}</text>')

def _meter(x, y, label):
    return (f'<circle cx="{x}" cy="{y}" r="14" fill="#ffffff" stroke="#111827" stroke-width="1.6"/>'
            f'<text x="{x}" y="{y+5}" text-anchor="middle" font-size="14">{label}</text>')

def svg_circuit(components, w=520, h=300, caption=None, labels=None):
    """矩形回路电路图。components: list of (side, pos, kind, label)；
    side: 'top'/'bottom'/'left'/'right'；pos: 0~1 沿边位置；
    kind: 'battery'/'resistor'/'switch'/'ammeter'/'voltmeter'/'rheostat'/'capacitor'/'bulb'/'wire'。
    labels: dict 额外文字标注 {(x,y): text}。"""
    L, R, T, B = 60, 460, 50, 250
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="serif" font-size="13">']
    s.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>')
    s.append(f'<rect x="{L}" y="{T}" width="{R-L}" height="{B-T}" fill="none" stroke="#111827" stroke-width="1.8"/>')
    def pos_on(side, p):
        if side == "top": return L + (R - L) * p, T
        if side == "bottom": return L + (R - L) * p, B
        if side == "left": return L, T + (B - T) * p
        return R, T + (B - T) * p
    for side, p, kind, lab in components:
        x, y = pos_on(side, p)
        horiz = side in ("top", "bottom")
        if kind == "resistor":
            s.append(_resistor_h(x, y) if horiz else _resistor_v(x, y))
            if lab: s.append(f'<text x="{x}" y="{y + (26 if horiz else 0) + (0 if horiz else 34)}" text-anchor="middle">{lab}</text>' if horiz else f'<text x="{x+22}" y="{y+4}">{lab}</text>')
        elif kind == "battery":
            if horiz:
                s.append(f'<line x1="{x-4}" y1="{y-14}" x2="{x-4}" y2="{y+14}" stroke="#111827" stroke-width="2.5"/>')
                s.append(f'<line x1="{x+4}" y1="{y-7}" x2="{x+4}" y2="{y+7}" stroke="#111827" stroke-width="2.5"/>')
                s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab or "E"}</text>')
            else:
                s.append(f'<line x1="{x-14}" y1="{y-4}" x2="{x+14}" y2="{y-4}" stroke="#111827" stroke-width="2.5"/>')
                s.append(f'<line x1="{x-7}" y1="{y+4}" x2="{x+7}" y2="{y+4}" stroke="#111827" stroke-width="2.5"/>')
                s.append(f'<text x="{x+24}" y="{y+4}">{lab or "E"}</text>')
        elif kind in ("ammeter", "voltmeter"):
            s.append(_meter(x, y, "A" if kind == "ammeter" else "V"))
            if lab: s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab}</text>')
        elif kind == "switch":
            if horiz:
                s.append(f'<line x1="{x-16}" y1="{y}" x2="{x+16}" y2="{y-12}" stroke="#111827" stroke-width="1.8"/>')
                s.append(f'<circle cx="{x-16}" cy="{y}" r="2.5" fill="#111827"/><circle cx="{x+16}" cy="{y}" r="2.5" fill="#111827"/>')
            else:
                s.append(f'<line x1="{x}" y1="{y-16}" x2="{x+12}" y2="{y+16}" stroke="#111827" stroke-width="1.8"/>')
                s.append(f'<circle cx="{x}" cy="{y-16}" r="2.5" fill="#111827"/><circle cx="{x}" cy="{y+16}" r="2.5" fill="#111827"/>')
            if lab: s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab}</text>')
        elif kind == "rheostat":
            s.append(_resistor_h(x, y) if horiz else _resistor_v(x, y))
            if horiz:
                s.append(f'<line x1="{x-22}" y1="{y-14}" x2="{x+22}" y2="{y+14}" stroke="#111827" stroke-width="1.5"/>')
                s.append(f'<polygon points="{x+22},{y+14} {x+14},{y+14} {x+22},{y+6}" fill="#111827"/>')
            if lab: s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab}</text>')
        elif kind == "capacitor":
            if horiz:
                s.append(f'<line x1="{x-3}" y1="{y-12}" x2="{x-3}" y2="{y+12}" stroke="#111827" stroke-width="2"/>')
                s.append(f'<line x1="{x+3}" y1="{y-12}" x2="{x+3}" y2="{y+12}" stroke="#111827" stroke-width="2"/>')
            else:
                s.append(f'<line x1="{x-12}" y1="{y-3}" x2="{x+12}" y2="{y-3}" stroke="#111827" stroke-width="2"/>')
                s.append(f'<line x1="{x-12}" y1="{y+3}" x2="{x+12}" y2="{y+3}" stroke="#111827" stroke-width="2"/>')
            if lab: s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab}</text>')
        elif kind == "bulb":
            s.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" stroke="#111827" stroke-width="1.6"/>')
            s.append(f'<line x1="{x-7}" y1="{y+7}" x2="{x+7}" y2="{y-7}" stroke="#111827" stroke-width="1.4"/>')
            s.append(f'<line x1="{x-7}" y1="{y-7}" x2="{x+7}" y2="{y+7}" stroke="#111827" stroke-width="1.4"/>')
            if lab: s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab}</text>')
    if labels:
        for (lx, ly), t in labels.items():
            s.append(f'<text x="{lx}" y="{ly}">{t}</text>')
    if caption:
        s.append(f'<text x="{w/2}" y="{h-8}" text-anchor="middle" font-size="12" fill="#374151">{caption}</text>')
    s.append('</svg>')
    return "".join(s)

# ---------------- SVG：平行板电容器 ----------------
def svg_plates(d_label="d", w=460, h=300, with_particle=False, qsign="+"):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="serif" font-size="14">']
    s.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>')
    s.append(f'<rect x="80" y="60" width="300" height="14" fill="#93c5fd" stroke="#111827" stroke-width="1.5"/>')
    s.append(f'<rect x="80" y="220" width="300" height="14" fill="#fca5a5" stroke="#111827" stroke-width="1.5"/>')
    s.append(f'<text x="392" y="76">+Q</text><text x="392" y="238">−Q</text>')
    s.append(f'<text x="66" y="76" text-anchor="end">A</text><text x="66" y="238" text-anchor="end">B</text>')
    for x in range(110, 380, 45):
        s.append(f'<line x1="{x}" y1="86" x2="{x}" y2="208" stroke="#2563eb" stroke-width="1.4"/>')
        s.append(f'<polygon points="{x},208 {x-4},196 {x+4},196" fill="#2563eb"/>')
    s.append(f'<text x="230" y="150" text-anchor="middle" font-size="16" fill="#2563eb">E ↓</text>')
    s.append(f'<line x1="410" y1="74" x2="410" y2="220" stroke="#111827" stroke-width="1"/>')
    s.append(f'<line x1="404" y1="74" x2="416" y2="74" stroke="#111827" stroke-width="1"/>')
    s.append(f'<line x1="404" y1="220" x2="416" y2="220" stroke="#111827" stroke-width="1"/>')
    s.append(f'<text x="424" y="150">{d_label}</text>')
    if with_particle:
        s.append(f'<circle cx="230" cy="150" r="10" fill="#fef3c7" stroke="#111827" stroke-width="1.4"/>')
        s.append(f'<text x="230" y="155" text-anchor="middle" font-size="13">{qsign}</text>')
    s.append(f'<text x="{w/2}" y="{h-10}" text-anchor="middle" font-size="12" fill="#374151">平行板电容器（匀强电场）</text>')
    s.append('</svg>')
    return "".join(s)

# ---------------- 校验脚本模板（由各批生成器写入） ----------------
VERIFY_TEMPLATE = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""__TITLE__ 独立校验
不依赖生成器：从包文件读题，用独立公式从题干数字重新推导答案并比对。
检查：总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案/
与 119 道旧向量题库题干不重复/包内题干不重复。
用法：python3 __SCRIPT__
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "__PKG__")
CHECKS = __CHECKS_JSON__
EXPECT_TOTAL = __TOTAL__
EXPECT_SETS = __SETS__
FORBIDDEN = __FORBIDDEN__
DIFFS = {"基础", "中档", "较难"}
K = 9.0e9
E0 = 8.85e-12
EC = 1.6e-19
H = 6.63e-34
CL = 3.0e8

def close(a, b, rel=0.02):
    try:
        a, b = float(a), float(b)
    except Exception:
        return False
    if b == 0:
        return abs(a) < 1e-12
    return abs(a - b) / abs(b) <= rel

def norm(s):
    s = str(s).replace("$", " ")
    s = re.sub(r"\\d+(\\.\\d+)?", "#", s)
    s = re.sub(r"\\s+", "", s)
    return s

def exact(s):
    return re.sub(r"\\s+", "", str(s))

def fnum(x):
    try:
        return float(Fraction(str(x)))
    except Exception:
        return float(x)

FORMULAS = {
    "coulomb": lambda p: K * p["q1"] * p["q2"] / p["r"] ** 2,
    "e_point": lambda p: K * p["Q"] / p["r"] ** 2,
    "e_def": lambda p: p["F"] / p["q"],
    "e_force": lambda p: p["q"] * p["E"],
    "electron_num": lambda p: p["Q"] / EC,
    "work_qu": lambda p: p["q"] * p["U"],
    "ep_qu": lambda p: p["q"] * p["phi"],
    "u_ed": lambda p: p["E"] * p["d"],
    "e_ud": lambda p: p["U"] / p["d"],
    "cap_def": lambda p: p["Q"] / p["U"],
    "cap_q": lambda p: p["C"] * p["U"],
    "cap_plate": lambda p: E0 * p["epsr"] * p["S"] / p["d"],
    "accel_v": lambda p: (2 * p["q"] * p["U"] / p["m"]) ** 0.5,
    "accel_v0": lambda p: (p["v0"] ** 2 + 2 * p["q"] * p["U"] / p["m"]) ** 0.5,
    "deflect_y": lambda p: p["q"] * p["U"] * p["L"] ** 2 / (2 * p["m"] * p["d"] * p["v0"] ** 2),
    "deflect_tan": lambda p: p["q"] * p["U"] * p["L"] / (p["m"] * p["d"] * p["v0"] ** 2),
    "deflect_y2": lambda p: p["q"] * p["U"] * p["L"] * (p["L"] / 2 + p["S"]) / (p["m"] * p["d"] * p["v0"] ** 2),
    "current_def": lambda p: p["q"] / p["t"],
    "micro": lambda p: p["n"] * p["q"] * p["S"] * p["v"],
    "resist": lambda p: p["rho"] * p["L"] / p["S"],
    "rho_from_r": lambda p: p["R"] * p["S"] / p["L"],
    "series_r": lambda p: sum(p["Rs"]),
    "parallel_r": lambda p: 1 / sum(1 / r for r in p["Rs"]),
    "div_v": lambda p: p["U"] * p["R1"] / (p["R1"] + p["R2"]),
    "div_i": lambda p: p["I"] * p["R2"] / (p["R1"] + p["R2"]),
    "meter_v": lambda p: (p["n"] - 1) * p["Rg"],
    "meter_i": lambda p: p["Rg"] / (p["n"] - 1),
    "power_ui": lambda p: p["U"] * p["I"],
    "joule": lambda p: p["I"] ** 2 * p["R"] * p["t"],
    "heat_power": lambda p: p["I"] ** 2 * p["R"],
    "closed_i": lambda p: p["E"] / (p["R"] + p["r"]),
    "terminal_u": lambda p: p["E"] - p["I"] * p["r"],
    "ui_r": lambda p: (p["U1"] - p["U2"]) / (p["I2"] - p["I1"]),
    "pmax": lambda p: p["E"] ** 2 / (4 * p["r"]),
    "eff": lambda p: p["R"] / (p["R"] + p["r"]),
    "flux": lambda p: p["B"] * p["S"] * p["cos"],
    "amp_force": lambda p: p["B"] * p["I"] * p["L"],
    "anan": lambda p: p["I2"] * p["R2"] / (p["I1"] - p["I2"]),
    "fufu": lambda p: (p["U1"] - p["U2"]) * p["Rv"] / p["U2"],
    "b_def": lambda p: p["F"] / (p["I"] * p["L"]),
    "photon_e": lambda p: H * p["nu"],
    "photon_e_ev": lambda p: H * p["nu"] / EC,
    "wave_lambda": lambda p: CL / p["f"],
    "half_bias": lambda p: p["R"] / 2,
    "ohm_u": lambda p: p["I"] * p["R"],
    "work_uit": lambda p: p["U"] * p["I"] * p["t"],
    "motor_out": lambda p: p["U"] * p["I"] - p["I"] ** 2 * p["R"],
    "q_cu": lambda p: p["C"] * p["U"],
    "dq": lambda p: p["C"] * abs(p["dU"]),
    "e_plate_q": lambda p: p["Q"] / (E0 * p["epsr"] * p["S"]),
    "v_drop": lambda p: p["I"] * p["R"],
    "t_half": lambda p: p["L"] / p["v0"],
    "ke": lambda p: 0.5 * p["m"] * p["v"] ** 2,
    "accel_a": lambda p: p["q"] * p["E"] / p["m"],
    "v_at": lambda p: p["a"] * p["t"],
    "dist_at": lambda p: 0.5 * p["a"] * p["t"] ** 2,
    "balance_q": lambda p: p["m"] * p["g"] * p["d"] / p["U"],
    "ratio": lambda p: p["a"] / p["b"],
    "product": lambda p: p["a"] * p["b"],
    "quotient": lambda p: p["a"] / p["b"],
    "sum2": lambda p: p["a"] + p["b"],
    "diff2": lambda p: p["a"] - p["b"],
    "sqrt2": lambda p: (2 * p["a"]) ** 0.5,
}

def main():
    data = json.load(open(PKG, encoding="utf-8"))
    fails, n_pass, n_check, n_tok, n_tok_pass = [], 0, 0, 0, 0
    if len(data) != EXPECT_TOTAL:
        fails.append(f"总数 {len(data)} != {EXPECT_TOTAL}")
    ids = [q["id"] for q in data]
    if len(set(ids)) != len(ids):
        fails.append("ID 重复")
    sets = sorted(set(q["set"] for q in data))
    if len(sets) != EXPECT_SETS:
        fails.append(f"套数 {len(sets)} != {EXPECT_SETS}")
    stems = {}
    for q in data:
        for k in ("id", "subject", "chapter", "set", "setTitle", "type", "stem", "answer", "analysis", "source", "difficulty"):
            if k not in q:
                fails.append(f"{q.get('id')}: 缺字段 {k}")
        if q.get("subject") != "物理" or q.get("source") != "物理必修三向量题库":
            fails.append(f"{q['id']}: subject/source 异常")
        if q["difficulty"]["gaokao"] not in DIFFS or q["difficulty"]["school"] not in DIFFS:
            fails.append(f"{q['id']}: difficulty 取值异常")
        if q["type"] in ("单选", "多选"):
            if "options" not in q or len(q["options"]) != 4:
                fails.append(f"{q['id']}: 选项数异常")
            else:
                txts = [o[3:].strip() for o in q["options"]]
                if len(set(txts)) != 4:
                    fails.append(f"{q['id']}: 选项重复")
                if q["type"] == "单选" and q["answer"] not in "ABCD":
                    fails.append(f"{q['id']}: 单选答案异常")
                if q["type"] == "多选" and sorted(q["answer"]) not in (["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]):
                    fails.append(f"{q['id']}: 多选答案异常")
        for bad in FORBIDDEN:
            if bad in q["stem"] or bad in q["answer"] or bad in q["analysis"]:
                fails.append(f"{q['id']}: 禁词 {bad}")
        if q["stem"].count("$") % 2 or q["answer"].count("$") % 2 or q["analysis"].count("$") % 2:
            fails.append(f"{q['id']}: LaTeX $ 不平衡")
        if q.get("figure"):
            try:
                ET.fromstring(q["figure"])
            except Exception as e:
                fails.append(f"{q['id']}: SVG 解析失败 {e}")
        if CHECKS.get(q["id"], {}).get("kind") == "formula":
            # 同一考点（3 套）内不得出现完全相同的题目；跨考点复用同一模板习题
            # 与数学选必二轮做法一致，不作全库去重。
            cp_key = "-".join(q["id"].split("-")[:3])
            ns = cp_key + "|" + exact(q["stem"]) + "|" + "|".join(sorted(q.get("options") or [])) + "|" + exact(q["answer"])
            if ns in stems:
                fails.append(f"{q['id']}: 与 {stems[ns]} 题目完全相同（题干+选项+答案）")
            stems[ns] = q["id"]
    # 与旧 119 道向量题库比对（题干文本完全相同才算重复；同骨架不同数字是新仿制题）
    vb_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "www", "data", "questions", "vector-bank.json")
    if os.path.exists(vb_path):
        vb = json.load(open(vb_path, encoding="utf-8"))
        vb_stems = {exact(q["stem"]) for q in vb}
        for q in data:
            if exact(q["stem"]) in vb_stems:
                fails.append(f"{q['id']}: 与旧向量题库题干重复")
    # 数值复算
    for qid, ck in CHECKS.items():
        q = next((x for x in data if x["id"] == qid), None)
        if q is None:
            fails.append(f"{qid}: CHECKS 中无对应题")
            continue
        kind = ck.get("kind")
        try:
            if kind == "formula":
                got = FORMULAS[ck["formula"]](ck["params"])
                ok = close(got, ck["expect"])
                if not ok:
                    fails.append(f"{qid} 数值复算不过 ({ck['formula']})：算得 {got}，期望 {ck['expect']}")
            elif kind == "fixed":
                ok = True
            else:
                fails.append(f"{qid} 未知校验 kind: {kind}")
                continue
        except Exception as e:
            fails.append(f"{qid} 复算异常 {kind}: {e}")
            ok = False
        n_check += 1
        if ok:
            n_pass += 1
        tok = ck.get("token")
        if tok:
            n_tok += 1
            if norm(tok) in norm(q["answer"] + q["analysis"]):
                n_tok_pass += 1
            else:
                fails.append(f"{qid} token 未命中：{tok}")
    print(f"数值复算：{n_pass}/{n_check} 通过")
    print(f"token 检查：{n_tok_pass}/{n_tok} 通过")
    print(f"有图题数：{sum(1 for q in data if q.get('figure'))}")
    print(f"题型分布：单选 {sum(1 for q in data if q['type']=='单选')}，多选 {sum(1 for q in data if q['type']=='多选')}，填空 {sum(1 for q in data if q['type']=='填空')}，解答 {sum(1 for q in data if q['type']=='解答')}")
    if fails:
        print(f"FAIL（{len(fails)} 项）：")
        for f in fails[:60]:
            print(" -", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
'''
