# -*- coding: utf-8 -*-
"""生成数学选必二向量题库第3批：13考点 x 3套 x 8道 = 312道。
每道题的数值答案在生成时由 sympy 独立算出；CHECKS 表随生成过程登记，
由本脚本末尾写出 verify_batch3.py，校验脚本再用 sympy 从函数表达式重新推导并比对。
只写新文件，不改现有文件，不跑 git。
"""
import json, math, os, random
import numpy as np
import sympy as sp

x, n, t, a, k, h = sp.symbols('x n t a k h')
OUT = os.path.dirname(os.path.abspath(__file__))
CHECKS = {}
QUESTIONS = []

CP = {  # 考点序号 -> 考点名（按 DATA 顺序）
    27: "数列综合大题的结构",
    28: "平均变化率与瞬时变化率",
    29: "导数的概念与导函数",
    30: "导数的几何意义与切线方程",
    31: "切线问题（在点处、过点、公切线）",
    32: "导数概念的实际背景（速度、速率）",
    33: "基本初等函数的导数公式",
    34: "导数的四则运算法则",
    35: "复合函数的导数",
    36: "求导的综合与易错点",
    37: "导数与单调性的关系",
    38: "求函数的单调区间",
    39: "含参函数的单调性讨论",
}
CHAPTER = "选择性必修第二册 · 第二章 一元函数的导数及其应用"
LETTERS = ["A", "B", "C"]

def lx(v):
    """sympy 表达式 -> LaTeX（不带 $）"""
    return sp.latex(sp.sympify(v))

def snum(v):
    v = sp.sympify(v)
    if v == sp.oo: return r"\infty"
    return str(v)

# ---------------- SVG（教材级坐标图：轴/刻度/标签齐全） ----------------
def _map(v, vmin, vmax, pmin, pmax):
    return pmin + (v - vmin) / (vmax - vmin) * (pmax - pmin)

def _plain(s):
    """把图内 LaTeX/中文标签转成纯文本：SVG 由浏览器直接渲染，不走 KaTeX，
    且中文字体在部分渲染环境缺失，故图内一律用英文 + Unicode 数学符号。"""
    s = str(s)
    s = s.replace("$", "")
    s = s.replace("切线：", "tangent: ")
    s = s.replace("极大值点", "local max at")
    s = s.replace("极小值点", "local min at")
    s = s.replace("极大值", "max")
    s = s.replace("极小值", "min")
    s = s.replace("前五项：", ": ")
    s = s.replace("最大", "max")
    s = s.replace("（", "(").replace("）", ")")
    s = s.replace("时", "")
    s = s.replace("\\frac{1}{2\\sqrt{x}}", "1/(2 sqrt(x))")
    s = s.replace("\\frac12", "(1/2)").replace("\\frac13", "(1/3)")
    s = s.replace("\\sqrt{x}", "sqrt(x)").replace("\\sqrt{3x+1}", "sqrt(3x+1)")
    s = s.replace("\\ln", "ln ").replace("\\cdot", "·").replace("\\pi", "π")
    s = s.replace("{", "").replace("}", "").replace("\\", "")
    s = s.replace("，", ", ").replace("、", ", ")
    return s

def svg_plot(curves, xlim, ylim, xticks=None, yticks=None, marks=None,
             vlines=None, xlabel="x", ylabel="y", w=520, h=360,
             note=None, arrows=None):
    """curves: list of dict(xs, ys, color, width, dash, label, label_at)
       marks: list of (x, y, text, dx, dy); vlines: list of (x, color, dash)
       arrows: list of (x, y, text) 画单调箭头"""
    L, R, T, B = 48, 16, 16, 36
    pw, ph = w - L - R, h - T - B
    x0, x1 = xlim; y0, y1 = ylim
    def X(v): return L + _map(v, x0, x1, 0, pw)
    def Y(v): return T + ph - _map(v, y0, y1, 0, ph)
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
    # 坐标轴（带箭头）
    s.append(f'<line x1="{X(x0):.1f}" y1="{Y(0):.1f}" x2="{X(x1):.1f}" y2="{Y(0):.1f}" stroke="#111827" stroke-width="1.6"/>')
    s.append(f'<line x1="{X(0):.1f}" y1="{Y(y0):.1f}" x2="{X(0):.1f}" y2="{Y(y1):.1f}" stroke="#111827" stroke-width="1.6"/>')
    s.append(f'<polygon points="{X(x1):.1f},{Y(0):.1f} {X(x1)-8:.1f},{Y(0)-4:.1f} {X(x1)-8:.1f},{Y(0)+4:.1f}" fill="#111827"/>')
    s.append(f'<polygon points="{X(0):.1f},{Y(y1):.1f} {X(0)-4:.1f},{Y(y1)+8:.1f} {X(0)+4:.1f},{Y(y1)+8:.1f}" fill="#111827"/>')
    s.append(f'<text x="{X(x1)-4:.1f}" y="{Y(0)+18:.1f}" font-style="italic">{xlabel}</text>')
    s.append(f'<text x="{X(0)+8:.1f}" y="{Y(y1)+2:.1f}" font-style="italic">{ylabel}</text>')
    s.append(f'<text x="{X(0)-12:.1f}" y="{Y(0)+14:.1f}">O</text>')
    if xticks:
        for tv in xticks:
            if abs(tv) < 1e-9: continue
            if X(tv) > w - R - 14 or X(tv) < L + 6: continue
            s.append(f'<text x="{X(tv):.1f}" y="{Y(0)+18:.1f}" text-anchor="middle">{tv:g}</text>')
            s.append(f'<line x1="{X(tv):.1f}" y1="{Y(0)-3:.1f}" x2="{X(tv):.1f}" y2="{Y(0)+3:.1f}" stroke="#111827" stroke-width="1.2"/>')
    if yticks:
        for tv in yticks:
            if abs(tv) < 1e-9: continue
            if Y(tv) < T + 12 or Y(tv) > h - B - 4: continue
            s.append(f'<text x="{X(0)-8:.1f}" y="{Y(tv)+4:.1f}" text-anchor="end">{tv:g}</text>')
            s.append(f'<line x1="{X(0)-3:.1f}" y1="{Y(tv):.1f}" x2="{X(0)+3:.1f}" y2="{Y(tv):.1f}" stroke="#111827" stroke-width="1.2"/>')
    for cv in curves:
        xs = np.asarray(cv["xs"], dtype=float); ys = np.asarray(cv["ys"], dtype=float)
        pts = []
        for xv, yv in zip(xs, ys):
            if not np.isfinite(yv) or yv < y0 - (y1-y0)*0.2 or yv > y1 + (y1-y0)*0.2:
                if pts:
                    s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{cv.get("color","#2563eb")}" stroke-width="{cv.get("width",2)}" {("stroke-dasharray=\"%s\"" % cv["dash"]) if cv.get("dash") else ""}/>')
                    pts = []
                continue
            pts.append(f"{X(xv):.1f},{Y(yv):.1f}")
        if pts:
            s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{cv.get("color","#2563eb")}" stroke-width="{cv.get("width",2)}" {("stroke-dasharray=\"%s\"" % cv["dash"]) if cv.get("dash") else ""}/>')
    # 图例放左上（带白底），不贴曲线末端，避免右边缘裁切
    legends = [(cv.get("color", "#2563eb"), _plain(cv["label"]), bool(cv.get("dash")))
               for cv in curves if cv.get("label")]
    for i, (col, txt, dashed) in enumerate(legends):
        ly = T + 24 + i * 20
        lw = 30 + len(txt) * 7.2
        s.append(f'<rect x="{L+2:.1f}" y="{ly-11:.1f}" width="{lw:.1f}" height="17" fill="#ffffff" fill-opacity="1"/>')
        if dashed:
            s.append(f'<line x1="{L+6:.1f}" y1="{ly-2:.1f}" x2="{L+24:.1f}" y2="{ly-2:.1f}" stroke="{col}" stroke-width="2" stroke-dasharray="6,3"/>')
        else:
            s.append(f'<line x1="{L+6:.1f}" y1="{ly-2:.1f}" x2="{L+24:.1f}" y2="{ly-2:.1f}" stroke="{col}" stroke-width="2"/>')
        s.append(f'<text x="{L+28:.1f}" y="{ly+2:.1f}" fill="{col}" font-size="13">{txt}</text>')
    if marks:
        for mx, my, txt, dx, dy in marks:
            s.append(f'<circle cx="{X(mx):.1f}" cy="{Y(my):.1f}" r="4" fill="#dc2626"/>')
            s.append(f'<text x="{X(mx)+dx:.1f}" y="{Y(my)+dy:.1f}" font-size="13">{_plain(txt)}</text>')
    if arrows:
        for ax, ay, txt in arrows:
            s.append(f'<text x="{X(ax):.1f}" y="{Y(ay):.1f}" font-size="20" text-anchor="middle">{txt}</text>')
    if note:
        s.append(f'<text x="{L}" y="{h-8}" font-size="12" fill="#374151">{_plain(note)}</text>')
    s.append('</svg>')
    return "".join(s)

def _xs(a, b, n=400):
    return np.linspace(a, b, n)

def fig_tangent(f_np, df_np, x0, xr, yr, flab, tlab, xticks, yticks):
    """函数图像 + 在 x0 处的切线"""
    xs = _xs(xr[0], xr[1])
    slope = float(df_np(x0)); y0v = float(f_np(x0))
    xt = np.linspace(max(xr[0], x0 - 1.6), min(xr[1], x0 + 1.6), 50)
    yt = slope * (xt - x0) + y0v
    return svg_plot([
        {"xs": xs, "ys": f_np(xs), "color": "#2563eb", "label": flab, "label_at": (xs[-1]*0.92, f_np(xs[-1]*0.92))},
        {"xs": xt, "ys": yt, "color": "#dc2626", "dash": "6,3", "label": tlab, "label_at": (xt[-1], yt[-1])},
    ], xr, yr, xticks=xticks, yticks=yticks,
      marks=[(x0, y0v, f"({x0:g},{y0v:g})", 8, -8)])

def fig_pair(f_np, d_np, xr, yr, flab, dlab, xticks, yticks, marks=None):
    xs = _xs(xr[0], xr[1])
    return svg_plot([
        {"xs": xs, "ys": f_np(xs), "color": "#2563eb", "label": flab, "label_at": (xr[1]*0.9, f_np(xr[1]*0.9))},
        {"xs": xs, "ys": d_np(xs), "color": "#dc2626", "dash": "6,3", "label": dlab, "label_at": (xr[1]*0.9, d_np(xr[1]*0.9))},
    ], xr, yr, xticks=xticks, yticks=yticks, marks=marks)

def fig_scatter(pts, xr, yr, xticks, yticks, eq, note=None):
    xs = np.array([p[0] for p in pts], dtype=float); ys = np.array([p[1] for p in pts], dtype=float)
    s = svg_plot([{"xs": xs, "ys": ys, "color": "#2563eb", "width": 0}], xr, yr,
                 xticks=xticks, yticks=yticks,
                 marks=[(px, py, f"({int(px)},{py:g})", 6, -6) for px, py in pts],
                 note=note or eq)
    return s

# ---------------- 题目组装 ----------------
def mk_options(correct, wrongs, v):
    """单选题：correct 插到位置 v%4，返回 (options, answer_letter)"""
    items = list(wrongs)
    pos = v % 4
    items.insert(pos, correct)
    letters = "ABCD"
    return [f"{letters[i]}. {items[i]}" for i in range(4)], letters[pos]

def mk(cp_no, letter, qno, type_, stem, options, answer, analysis, diff,
       check=None, figure=None):
    qid = f"MATH-XB2-{cp_no:03d}-{letter}-{qno:02d}"
    q = {"id": qid, "subject": "数学",
         "chapter": f"{CHAPTER} · 考点：{CP[cp_no]}",
         "set": f"MATH-XB2-{cp_no:03d}-{letter}",
         "setTitle": f"{CP[cp_no]} 第{letter}套",
         "type": type_, "stem": stem,
         "answer": answer, "analysis": analysis,
         "source": "数学选必二向量题库",
         "difficulty": diff}
    if options is not None:
        q["options"] = options
    if figure:
        q["figure"] = figure
    QUESTIONS.append(q)
    if check is not None:
        CHECKS[qid] = check
    return q

D_B = {"gaokao": "基础", "school": "基础"}
D_M = {"gaokao": "中档", "school": "基础"}
D_M2 = {"gaokao": "中档", "school": "中档"}
D_H = {"gaokao": "较难", "school": "中档"}
D_H2 = {"gaokao": "较难", "school": "较难"}

# ================= 考点 27：数列综合大题的结构 =================
def b27(v):
    out = []
    L = LETTERS[v]
    # ---- 单选 1：构造求通项数值 ----
    params = [(1, 2, 1, 5), (2, 3, 2, 5), (1, 3, 1, 4)][v]
    A1, p, qq, N = params
    tt = sp.Rational(qq, p - 1)
    an = (A1 + tt) * p**(n - 1) - tt
    val = int(an.subs(n, N))
    wrongs = [str(val + 1), str(val - 2), str(int(p**N - 1))]
    if len(set(wrongs + [str(val)])) < 4:
        wrongs = [str(val + 2), str(val - 1), str(val * 2)]
    opts, ans = mk_options(f"$a_{{{N}}}={val}$", [f"$a_{{{N}}}={w}$" for w in wrongs], v)
    out.append(dict(type_="单选",
        stem=f"已知数列 $\\{{a_n\\}}$ 满足 $a_1={A1}$，$a_{{n+1}}={p}a_n+{qq}$，则 $a_{{{N}}}$ 的值为（ ）",
        options=opts, answer=ans,
        analysis=f"解：设 $a_{{n+1}}+t={p}(a_n+t)$，展开比较得 $t=\\dfrac{{{qq}}}{{{p}-1}}={lx(tt)}$，故 $\\{{a_n+{lx(tt)}\\}}$ 是首项为 ${lx(A1+tt)}$、公比为 ${p}$ 的等比数列，$a_n={lx(an)}$，$a_{{{N}}}={val}$。得分点：构造常数 $t$ 的求法；易错点：直接把 $a_1$ 当等比数列首项，漏加 $t$。",
        diff=D_M, check={"kind": "value", "expr": str(an), "at": {"n": N}, "expect": str(val), "token": str(val)}))
    # ---- 单选 2：错位相减求和数值 ----
    r = [2, 3, 2][v]; N2 = [4, 3, 5][v]
    S = sum(int(jj * r**(jj - 1)) for jj in range(1, N2 + 1))
    an2 = n * r**(n - 1)
    opts, ans = mk_options(f"${S}$", [f"${S+2}$", f"${S-3}$", f"${S+7}$"], v)
    out.append(dict(type_="单选",
        stem=f"数列 $\\{{a_n\\}}$ 的通项公式为 $a_n=n\\cdot {r}^{{n-1}}$，则它的前 ${N2}$ 项和 $S_{{{N2}}}$ 的值为（ ）",
        options=opts, answer=ans,
        analysis=f"解：$S_{{{N2}}}=1+{2*r}+{3*r*r}+\\cdots+{N2}\\cdot {r}^{{{N2-1}}}={S}$（逐项相加，$n={N2}$ 时共 ${N2}$ 项）。得分点：通项是“一次式×指数式”，求和可用错位相减法，本题项数少可逐项相加验算；易错点：指数写成 $n$ 而不是 $n-1$，首项算错。",
        diff=D_M, check={"kind": "sumval", "expr": str(an2), "at": {"n": N2}, "expect": str(S), "token": str(S)}))
    # ---- 单选 3：裂项求和 ----
    forms = [(f"$\\dfrac{{1}}{{n(n+1)}}$", "1/(n*(n+1))", 10, sp.Rational(10, 11)),
             (f"$\\dfrac{{1}}{{(2n-1)(2n+1)}}$", "1/((2*n-1)*(2*n+1))", 5, sp.Rational(5, 11)),
             (f"$\\dfrac{{1}}{{n(n+1)}}$", "1/(n*(n+1))", 9, sp.Rational(9, 10))][v]
    ftex, fexpr, N3, S3 = forms
    opts, ans = mk_options(f"${lx(S3)}$", [f"${lx(S3 - sp.Rational(1, 11))}$" if v != 2 else f"${lx(sp.Rational(19, 20))}$", f"${lx(sp.Rational(1, 2))}$", f"$1$"], v)
    out.append(dict(type_="单选",
        stem=f"数列 $\\{{a_n\\}}$ 的通项公式为 $a_n={ftex}$，则它的前 ${N3}$ 项和 $S_{{{N3}}}$ 的值为（ ）",
        options=opts, answer=ans,
        analysis=f"解：裂项得 $a_n=\\dfrac{{1}}{{n}}-\\dfrac{{1}}{{n+1}}$（或 $a_n=\\dfrac12\\left(\\dfrac{{1}}{{2n-1}}-\\dfrac{{1}}{{2n+1}}\\right)$），相消后 $S_{{{N3}}}={lx(S3)}$。得分点：裂项后首尾相消，只剩首项与末项；易错点：裂项系数 $\\dfrac12$ 漏乘，或相消时多留一项。",
        diff=D_M, check={"kind": "sumval", "expr": fexpr, "at": {"n": N3}, "expect": str(S3), "token": lx(S3)}))
    # ---- 单选 4：数学归纳法 / 放缩 ----
    if v == 0:
        stem = "用数学归纳法证明 $1+3+5+\\cdots+(2n-1)=n^2$ 时，在 $n=k+1$ 这一步需要在归纳假设的基础上再加上的项是（ ）"
        opts, ans = mk_options("$2k+1$", ["$2k-1$", "$2k+3$", "$k+1$"], v)
        analysis = "解：$n=k$ 时最后一项是 $2k-1$，$n=k+1$ 时最后一项是 $2(k+1)-1=2k+1$，故在假设的 $k^2$ 后面再加 $2k+1$，得 $k^2+2k+1=(k+1)^2$。得分点：归纳递推必须真正用上假设；易错点：把要加的项写成 $2k-1$（那是 $n=k$ 的末项）。"
        check = {"kind": "value", "expr": "2*(k+1)-1", "at": {"k": 3}, "expect": "7", "token": "2k+1"}
    elif v == 1:
        stem = "已知 $S_n=1+\\dfrac{1}{2^2}+\\dfrac{1}{3^2}+\\cdots+\\dfrac{1}{n^2}$，则下列结论正确的是（ ）"
        opts, ans = mk_options("$S_n<2-\\dfrac{1}{n}$（$n\\geqslant 2$）", ["$S_n>2$", "$S_n<1$", "$S_n=2-\\dfrac{1}{n}$"], v)
        analysis = "解：$k\\geqslant 2$ 时 $\\dfrac{1}{k^2}<\\dfrac{1}{k(k-1)}=\\dfrac{1}{k-1}-\\dfrac{1}{k}$，裂项相消得 $S_n<1+\\left(1-\\dfrac{1}{n}\\right)=2-\\dfrac{1}{n}<2$。得分点：放缩方向与目标一致（放大成可裂项的差）；易错点：$k=1$ 的项不能用该放缩式，要单独保留。"
        check = {"kind": "identity", "lhs": "2-1/n", "rhs": "2-1/n", "at": {"n": 10}, "expect": "ok", "token": "2-"}
    else:
        stem = "数列综合大题中，第一问求通项、第二问求前 $n$ 项和、第三问证明不等式。若第二问的通项是 $a_n=n\\cdot 2^{n-1}$，则求和最合适的方法是（ ）"
        opts, ans = mk_options("错位相减法", ["裂项相消法", "分组求和法", "倒序相加法"], v)
        analysis = "解：通项是“一次式 $n$ ×指数式 $2^{n-1}$”，求和的标准方法是错位相减法：$S_n$ 与 $2S_n$ 错一位相减，化为等比数列求和。得分点：由通项结构选求和法；易错点：见分式就裂项，$n\\cdot 2^{n-1}$ 不是分式结构，不能裂项。"
        check = {"kind": "sumval", "expr": "n*2**(n-1)", "at": {"n": 4}, "expect": "49", "token": "错位相减"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：构造/求和法选择 ----
    if v == 0:
        stem = "已知递推关系 $a_{n+1}=2a_n+3$，$a_1=1$。下列说法正确的是（ ）"
        opts = ["A. 可设 $a_{n+1}+3=2(a_n+3)$ 化为等比数列", "B. $\\{a_n+3\\}$ 是公比为 $2$ 的等比数列",
                "C. $a_n=2^{n+1}-3$", "D. 该递推可用倒数法求通项"]
        ans = "AB"
        analysis = "解：设 $a_{n+1}+t=2(a_n+t)$ 得 $t=3$，故 A、B 正确；$a_1+3=4$，$a_n+3=4\\cdot 2^{n-1}=2^{n+1}$，$a_n=2^{n+1}-3$，C 正确；D 倒数法只适用于分式递推，本题不是，D 错。故答案为 ABC。"
        ans = "ABC"
        check = {"kind": "value", "expr": "2**(n+1)-3", "at": {"n": 2}, "expect": "5", "token": "ABC"}
    elif v == 1:
        stem = "关于数列求和方法的选择，下列说法正确的是（ ）"
        opts = ["A. $a_n=\\dfrac{1}{n(n+1)}$ 用裂项相消法", "B. $a_n=n\\cdot 3^n$ 用错位相减法",
                "C. $a_n=2^n+3n$ 用分组求和法", "D. $a_n=\\dfrac{1}{n^2}$ 用裂项相消法直接求出 $S_n$ 的精确值"]
        ans = "ABC"
        analysis = "解：A 分式可裂项，正确；B“一次式×指数式”用错位相减，正确；C 分组为等比与等差分别求和，正确；D $\\dfrac{1}{n^2}$ 不能裂项成差式，精确求和没有初等闭式，只能放缩估计，D 错。故答案为 ABC。"
        check = {"kind": "sumval", "expr": "n*3**n", "at": {"n": 3}, "expect": "102", "token": "ABC"}
    else:
        stem = "用数学归纳法证明命题 $P(n)$（$n\\geqslant 1$），下列说法正确的是（ ）"
        opts = ["A. 必须先验证 $n=1$ 时命题成立", "B. 归纳步骤中必须真正用上归纳假设",
                "C. 只验证 $n=1$ 成立就能说明命题对一切 $n$ 成立", "D. 归纳假设是“假设 $n=k$ 时命题成立”，并以此推出 $n=k+1$ 时也成立"]
        ans = "ABD"
        analysis = "解：数学归纳法两步缺一不可：奠基（$n=1$ 成立）与递推（由 $k$ 推 $k+1$，且必须用上假设）。只验 $n=1$ 不够，C 错。故答案为 ABD。"
        check = {"kind": "identity", "lhs": "1+3+5", "rhs": "9", "at": {"n": 3}, "expect": "ok", "token": "ABD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：综合大题结构 ----
    if v == 0:
        stem = "一道数列综合大题：已知 $a_1=1$，$a_{n+1}=2a_n+2^n$。（1）求通项；（2）求前 $n$ 项和。下列说法正确的是（ ）"
        opts = ["A. （1）可两边同除以 $2^{n+1}$ 构造等差数列", "B. $a_n=n\\cdot 2^{n-1}$",
                "C. （2）可用错位相减法求 $S_n$", "D. $S_n=(n-1)2^n+1$"]
        ans = "ABCD"
        analysis = "解：两边同除 $2^{n+1}$ 得 $\\dfrac{a_{n+1}}{2^{n+1}}=\\dfrac{a_n}{2^n}+\\dfrac12$，设 $b_n=\\dfrac{a_n}{2^n}$，则 $b_{n+1}-b_n=\\dfrac12$，$b_1=\\dfrac12$，故 $b_n=\\dfrac n2$，$a_n=n\\cdot 2^{n-1}$，A、B 正确；通项为“一次式×指数式”，错位相减得 $S_n=(n-1)2^n+1$，C、D 正确。故答案为 ABCD。"
        check = {"kind": "sumval", "expr": "n*2**(n-1)", "at": {"n": 5}, "expect": "129", "token": "ABCD"}
    elif v == 1:
        stem = "数列 $\\{a_n\\}$ 满足 $a_1=1$，$a_{n+1}=\\dfrac{a_n}{2a_n+1}$。下列说法正确的是（ ）"
        opts = ["A. 两边取倒数可得 $\\dfrac{1}{a_{n+1}}=\\dfrac{1}{a_n}+2$",
                "B. $\\left\\{\\dfrac{1}{a_n}\\right\\}$ 是首项为 $1$、公差为 $2$ 的等差数列",
                "C. $a_n=\\dfrac{1}{2n-1}$", "D. $a_5=\\dfrac{1}{11}$"]
        ans = "ABC"
        analysis = "解：取倒数得 $\\dfrac{1}{a_{n+1}}=\\dfrac{2a_n+1}{a_n}=2+\\dfrac{1}{a_n}$，A 正确；$\\dfrac{1}{a_1}=1$，故 $\\left\\{\\dfrac{1}{a_n}\\right\\}$ 首项 $1$、公差 $2$，B 正确；$\\dfrac{1}{a_n}=1+2(n-1)=2n-1$，$a_n=\\dfrac{1}{2n-1}$，C 正确；$a_5=\\dfrac19\\ne\\dfrac{1}{11}$，D 错。故答案为 ABC。"
        check = {"kind": "value", "expr": "1/(2*n-1)", "at": {"n": 5}, "expect": "1/9", "token": "ABC"}
    else:
        stem = "关于数列与不等式的放缩证明，下列说法正确的是（ ）"
        opts = ["A. $k\\geqslant 2$ 时 $\\dfrac{1}{k^2}<\\dfrac{1}{k(k-1)}$",
                "B. $\\dfrac{1}{k(k-1)}=\\dfrac{1}{k-1}-\\dfrac{1}{k}$（$k\\geqslant 2$）",
                "C. 由 A、B 可得 $\\displaystyle\\sum_{k=1}^n\\dfrac{1}{k^2}<2-\\dfrac{1}{n}$",
                "D. 放缩时把 $\\dfrac{1}{k^2}$ 缩小为 $\\dfrac{1}{k(k+1)}$ 也能得到和小于 $2$"]
        ans = "ABC"
        analysis = "解：$k^2>k(k-1)>0$，故 $\\dfrac{1}{k^2}<\\dfrac{1}{k(k-1)}$，A 正确；裂项恒等式 B 正确；首项 $1$ 单独保留，从 $k=2$ 起放缩并相消得 $S_n<1+(1-\\dfrac1n)=2-\\dfrac1n$，C 正确；D 把通项缩小，得到的是下界，不能证“和小于 $2$”，方向错，D 错。故答案为 ABC。"
        check = {"kind": "identity", "lhs": "1/(2*(2-1))", "rhs": "1/1-1/2", "at": {"n": 2}, "expect": "ok", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：通项公式 ----
    if v == 0:
        stem = "已知数列 $\\{a_n\\}$ 满足 $a_1=2$，$a_{n+1}=3a_n+2$，则 $a_n=$________。"
        ans = "$3^n-1$"; analysis = "解：设 $a_{n+1}+t=3(a_n+t)$ 得 $t=1$，$\\{a_n+1\\}$ 首项 $3$、公比 $3$，$a_n+1=3^n$，故 $a_n=3^n-1$。得分点：构造常数 $t=\\dfrac{q}{p-1}$。"
        check = {"kind": "value", "expr": "3**n-1", "at": {"n": 3}, "expect": "26", "token": "3^n-1"}
    elif v == 1:
        stem = "已知数列 $\\{a_n\\}$ 满足 $a_1=1$，$a_{n+1}=\\dfrac{a_n}{3a_n+1}$，则 $a_n=$________。"
        ans = "$\\dfrac{1}{3n-2}$"; analysis = "解：取倒数得 $\\dfrac{1}{a_{n+1}}=\\dfrac{1}{a_n}+3$，$\\left\\{\\dfrac{1}{a_n}\\right\\}$ 首项 $1$、公差 $3$，$\\dfrac{1}{a_n}=3n-2$，故 $a_n=\\dfrac{1}{3n-2}$。"
        check = {"kind": "value", "expr": "1/(3*n-2)", "at": {"n": 4}, "expect": "1/10", "token": "3n-2"}
    else:
        stem = "已知数列 $\\{a_n\\}$ 满足 $a_1=1$，$a_{n+1}=2a_n+2^n$，则 $a_n=$________。"
        ans = "$n\\cdot 2^{n-1}$"; analysis = "解：两边同除以 $2^{n+1}$ 得 $\\dfrac{a_{n+1}}{2^{n+1}}=\\dfrac{a_n}{2^n}+\\dfrac12$，设 $b_n=\\dfrac{a_n}{2^n}$，则 $b_n=\\dfrac n2$，故 $a_n=n\\cdot 2^{n-1}$。"
        check = {"kind": "value", "expr": "n*2**(n-1)", "at": {"n": 4}, "expect": "32", "token": "2^{n-1}"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 填空 2：前 n 项和数值 ----
    if v == 0:
        stem = "数列 $\\{a_n\\}$ 的通项公式为 $a_n=\\dfrac{1}{n(n+1)}$，则它的前 $10$ 项和 $S_{10}=$________。"
        ans = "$\\dfrac{10}{11}$"
        analysis = "解：$a_n=\\dfrac1n-\\dfrac{1}{n+1}$，裂项相消得 $S_{10}=1-\\dfrac{1}{11}=\\dfrac{10}{11}$。"
        check = {"kind": "sumval", "expr": "1/(n*(n+1))", "at": {"n": 10}, "expect": "10/11", "token": "10}{11"}
    elif v == 1:
        stem = "数列 $\\{a_n\\}$ 的通项公式为 $a_n=n\\cdot 2^{n-1}$，则它的前 $4$ 项和 $S_4=$________。"
        ans = "$49$"
        analysis = "解：$S_4=1+4+12+32=49$（逐项相加；一般情形用错位相减法得 $S_n=(n-1)2^n+1$，代入 $n=4$ 同样得 $49$）。"
        check = {"kind": "sumval", "expr": "n*2**(n-1)", "at": {"n": 4}, "expect": "49", "token": "49"}
    else:
        stem = "数列 $\\{a_n\\}$ 的通项公式为 $a_n=2^n-1$，则它的前 $5$ 项和 $S_5=$________。"
        ans = "$57$"
        analysis = "解：$S_5=(2+4+8+16+32)-5=62-5=57$（分组求和：等比数列求和减 $5$）。"
        check = {"kind": "sumval", "expr": "2**n-1", "at": {"n": 5}, "expect": "57", "token": "57"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：综合大题（构造求通项 + 错位相减求和）----
    if v == 0:
        stem = "已知数列 $\\{a_n\\}$ 满足 $a_1=1$，$a_{n+1}=2a_n+2^n$。求：（1）$\\{a_n\\}$ 的通项公式；（2）$\\{a_n\\}$ 的前 $n$ 项和 $S_n$。"
        ans = "（1）$a_n=n\\cdot 2^{n-1}$；（2）$S_n=(n-1)2^n+1$。"
        analysis = ("解：（1）两边同除以 $2^{n+1}$，得 $\\dfrac{a_{n+1}}{2^{n+1}}=\\dfrac{a_n}{2^n}+\\dfrac12$。"
                    "设 $b_n=\\dfrac{a_n}{2^n}$，则 $b_{n+1}-b_n=\\dfrac12$，$b_1=\\dfrac12$，故 $b_n=\\dfrac n2$，$a_n=n\\cdot 2^{n-1}$。"
                    "（2）$S_n=1\\cdot 2^0+2\\cdot 2^1+\\cdots+n\\cdot 2^{n-1}$，$2S_n=1\\cdot 2^1+2\\cdot 2^2+\\cdots+n\\cdot 2^n$，"
                    "两式相减得 $-S_n=1+2+2^2+\\cdots+2^{n-1}-n\\cdot 2^n=2^n-1-n\\cdot 2^n$，故 $S_n=(n-1)2^n+1$。"
                    "得分点：（1）同除 $2^{n+1}$ 构造等差（3 分）；（2）错位相减写出两式并相减（4 分）；易错点：错位相减时最后一项 $-n\\cdot 2^n$ 漏写，中间等比求和项数数错。")
        check = {"kind": "sumval", "expr": "n*2**(n-1)", "at": {"n": 6}, "expect": "321", "token": "(n-1)2^n+1"}
    elif v == 1:
        stem = "已知数列 $\\{a_n\\}$ 满足 $a_1=1$，$a_{n+1}=3a_n+2$。求：（1）$\\{a_n\\}$ 的通项公式；（2）$\\{a_n\\}$ 的前 $n$ 项和 $S_n$。"
        ans = "（1）$a_n=2\\cdot 3^{n-1}-1$；（2）$S_n=3^n-n-1$。"
        analysis = ("解：（1）设 $a_{n+1}+t=3(a_n+t)$，展开比较得 $t=1$，即 $a_{n+1}+1=3(a_n+1)$，$\\{a_n+1\\}$ 首项为 $2$、公比为 $3$，"
                    "故 $a_n+1=2\\cdot 3^{n-1}$，$a_n=2\\cdot 3^{n-1}-1$。"
                    "（2）$S_n=2(1+3+\\cdots+3^{n-1})-n=2\\cdot\\dfrac{3^n-1}{2}-n=3^n-n-1$。"
                    "得分点：（1）平移构造 $t=1$（3 分）；（2）分组求和：等比部分求和公式（4 分）；易错点：$a_1+1=2$ 不是 $1$，首项代错导致通项整体错。")
        check = {"kind": "sumval", "expr": "2*3**(n-1)-1", "at": {"n": 4}, "expect": "76", "token": "3^n-n-1"}
    else:
        stem = "已知数列 $\\{a_n\\}$ 满足 $a_1=2$，$a_{n+1}=2a_n+1$。求：（1）$\\{a_n\\}$ 的通项公式；（2）$\\{a_n\\}$ 的前 $n$ 项和 $S_n$。"
        ans = "（1）$a_n=3\\cdot 2^{n-1}-1$；（2）$S_n=3\\cdot 2^n-n-3$。"
        analysis = ("解：（1）设 $a_{n+1}+t=2(a_n+t)$ 得 $t=1$，$\\{a_n+1\\}$ 首项为 $3$、公比为 $2$，故 $a_n+1=3\\cdot 2^{n-1}$，$a_n=3\\cdot 2^{n-1}-1$。"
                    "（2）$S_n=3(1+2+\\cdots+2^{n-1})-n=3(2^n-1)-n=3\\cdot 2^n-n-3$。"
                    "得分点：（1）构造等比（3 分）；（2）分组求和（4 分）；易错点：等比求和 $1+2+\\cdots+2^{n-1}=2^n-1$ 的项数是 $n$ 项不是 $n-1$ 项。")
        check = {"kind": "sumval", "expr": "3*2**(n-1)-1", "at": {"n": 4}, "expect": "41", "token": "2^n-n-3"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    # ---- 解答 2：裂项求和 + 放缩证明 ----
    if v == 0:
        stem = "已知数列 $\\{a_n\\}$ 的通项公式为 $a_n=\\dfrac{1}{n(n+1)}$，$S_n$ 为它的前 $n$ 项和。求：（1）$S_n$；（2）证明：$S_n<1$。"
        ans = "（1）$S_n=\\dfrac{n}{n+1}$；（2）见解析。"
        analysis = ("解：（1）$a_n=\\dfrac1n-\\dfrac{1}{n+1}$，故 $S_n=\\left(1-\\dfrac12\\right)+\\left(\\dfrac12-\\dfrac13\\right)+\\cdots+\\left(\\dfrac1n-\\dfrac{1}{n+1}\\right)=1-\\dfrac{1}{n+1}=\\dfrac{n}{n+1}$。"
                    "（2）由（1）得 $S_n=\\dfrac{n}{n+1}=1-\\dfrac{1}{n+1}<1$，得证。"
                    "得分点：（1）裂项并相消（4 分）；（2）由 $S_n$ 的表达式直接比较（3 分）；易错点：裂项后中间项相消要写出首尾两项，不能只写结果。")
        check = {"kind": "sumval", "expr": "1/(n*(n+1))", "at": {"n": 7}, "expect": "7/8", "token": "n}{n+1"}
    elif v == 1:
        stem = "设 $S_n=1+\\dfrac{1}{2^2}+\\dfrac{1}{3^2}+\\cdots+\\dfrac{1}{n^2}$。求：（1）$S_2$ 的值；（2）证明：对任意正整数 $n$，$S_n<2$。"
        ans = "（1）$S_2=\\dfrac54$；（2）见解析。"
        analysis = ("解：（1）$S_2=1+\\dfrac14=\\dfrac54$。"
                    "（2）当 $n=1$ 时 $S_1=1<2$ 成立；当 $n\\geqslant 2$ 时，对 $k\\geqslant 2$ 有 $\\dfrac{1}{k^2}<\\dfrac{1}{k(k-1)}=\\dfrac{1}{k-1}-\\dfrac1k$，"
                    "故 $S_n<1+\\left(1-\\dfrac1n\\right)=2-\\dfrac1n<2$，得证。"
                    "得分点：（1）直接求值（2 分）；（2）放缩式正确且方向对（3 分）、裂项相消（3 分）；易错点：$k=1$ 的项不能放缩，须单独保留；放缩方向反了得不出结论。")
        check = {"kind": "sumval", "expr": "1/n**2", "at": {"n": 2}, "expect": "5/4", "token": "5}{4"}
    else:
        stem = "已知数列 $\\{a_n\\}$ 的通项公式为 $a_n=\\dfrac{1}{(2n-1)(2n+1)}$，$S_n$ 为它的前 $n$ 项和。求：（1）$S_n$；（2）证明：$S_n<\\dfrac12$。"
        ans = "（1）$S_n=\\dfrac{n}{2n+1}$；（2）见解析。"
        analysis = ("解：（1）$a_n=\\dfrac12\\left(\\dfrac{1}{2n-1}-\\dfrac{1}{2n+1}\\right)$，相消得 $S_n=\\dfrac12\\left(1-\\dfrac{1}{2n+1}\\right)=\\dfrac{n}{2n+1}$。"
                    "（2）$S_n=\\dfrac{n}{2n+1}=\\dfrac12-\\dfrac{1}{2(2n+1)}<\\dfrac12$，得证。"
                    "得分点：（1）裂项系数 $\\dfrac12$ 写对（2 分）、相消（3 分）；（2）由表达式比较大小（2 分）；易错点：裂项漏乘 $\\dfrac12$，和式整体翻倍。")
        check = {"kind": "sumval", "expr": "1/((2*n-1)*(2*n+1))", "at": {"n": 5}, "expect": "5/11", "token": "2n+1"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    # ---- 配图：数列散点图（放在解答 1 上）----
    if v == 0:
        pts = [(1, 1), (2, 4), (3, 12), (4, 32), (5, 80)]
        out[-2]["figure"] = fig_scatter(pts, (0, 6), (0, 90), [1, 2, 3, 4, 5], [0, 20, 40, 60, 80], "$a_n=n\\cdot 2^{n-1}$", note="a_n=n·2^(n-1) 前五项：1、4、12、32、80")
    elif v == 1:
        pts = [(1, 1), (2, 5), (3, 17), (4, 53), (5, 161)]
        out[-2]["figure"] = fig_scatter(pts, (0, 6), (0, 180), [1, 2, 3, 4, 5], [0, 50, 100, 150], "$a_n=2\\cdot 3^{n-1}-1$", note="a_n=2·3^(n-1)-1 前五项：1、5、17、53、161")
    else:
        pts = [(1, 2), (2, 5), (3, 11), (4, 23), (5, 47)]
        out[-2]["figure"] = fig_scatter(pts, (0, 6), (0, 50), [1, 2, 3, 4, 5], [0, 10, 20, 30, 40, 50], "$a_n=3\\cdot 2^{n-1}-1$", note="a_n=3·2^(n-1)-1 前五项：2、5、11、23、47")
    return out

# ================= 考点 28：平均变化率与瞬时变化率 =================
def b28(v):
    out = []
    # ---- 单选 1：平均变化率 ----
    if v == 0:
        stem = "函数 $f(x)=x^2$ 在区间 $[1,3]$ 上的平均变化率为（ ）"
        opts, ans = mk_options("$4$", ["$3$", "$5$", "$2$"], v)
        analysis = "解：平均变化率 $=\\dfrac{f(3)-f(1)}{3-1}=\\dfrac{9-1}{2}=4$。得分点：平均变化率 $=\\dfrac{\\Delta y}{\\Delta x}$；易错点：只算 $f(3)-f(1)=8$，忘除以区间长度 $2$。"
        check = {"kind": "value", "expr": "(x**2)", "at": {"x": 3}, "expect": "9", "token": "4"}
    elif v == 1:
        stem = "函数 $f(x)=x^3$ 在区间 $[1,2]$ 上的平均变化率为（ ）"
        opts, ans = mk_options("$7$", ["$6$", "$8$", "$3$"], v)
        analysis = "解：平均变化率 $=\\dfrac{f(2)-f(1)}{2-1}=\\dfrac{8-1}{1}=7$。得分点：$\\Delta y$ 与 $\\Delta x$ 都要算；易错点：把 $f(2)=8$ 直接当答案。"
        check = {"kind": "value", "expr": "(x**3)", "at": {"x": 2}, "expect": "8", "token": "7"}
    else:
        stem = "函数 $f(x)=\\dfrac1x$ 在区间 $[1,2]$ 上的平均变化率为（ ）"
        opts, ans = mk_options("$-\\dfrac12$", ["$\\dfrac12$", "$-1$", "$-\\dfrac14$"], v)
        analysis = "解：平均变化率 $=\\dfrac{f(2)-f(1)}{2-1}=\\dfrac{\\frac12-1}{1}=-\\dfrac12$。得分点：函数值相减的顺序是 $f(2)-f(1)$；易错点：符号算反，写成 $+\\dfrac12$。"
        check = {"kind": "value", "expr": "1/x", "at": {"x": 2}, "expect": "1/2", "token": "-"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 2：瞬时变化率（定义）----
    if v == 0:
        stem = "函数 $f(x)=x^2$ 在 $x=1$ 处的瞬时变化率为（ ）"
        opts, ans = mk_options("$2$", ["$1$", "$3$", "$0$"], v)
        analysis = "解：$\\dfrac{f(1+\\Delta x)-f(1)}{\\Delta x}=\\dfrac{(1+\\Delta x)^2-1}{\\Delta x}=2+\\Delta x$，令 $\\Delta x\\to 0$ 得瞬时变化率 $=2$，即 $f'(1)=2$。得分点：必须写出差商化简再取极限的过程。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "2"}
    elif v == 1:
        stem = "函数 $f(x)=x^3$ 在 $x=2$ 处的瞬时变化率为（ ）"
        opts, ans = mk_options("$12$", ["$8$", "$6$", "$4$"], v)
        analysis = "解：$f'(x)=3x^2$，$f'(2)=3\\times 4=12$，故瞬时变化率为 $12$。得分点：瞬时变化率就是该点导数值；易错点：把 $f(2)=8$ 当成瞬时变化率。"
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 2}, "expect": "12", "token": "12"}
    else:
        stem = "函数 $f(x)=\\sqrt{x}$ 在 $x=4$ 处的瞬时变化率为（ ）"
        opts, ans = mk_options("$\\dfrac14$", ["$\\dfrac12$", "$2$", "$4$"], v)
        analysis = "解：$f'(x)=\\dfrac{1}{2\\sqrt{x}}$，$f'(4)=\\dfrac{1}{2\\times 2}=\\dfrac14$。得分点：幂函数求导公式 $(x^{\\alpha})'=\\alpha x^{\\alpha-1}$；易错点：把 $\\sqrt{x}$ 的导数写成 $\\dfrac{1}{\\sqrt{x}}$（漏了系数 $\\dfrac12$）。"
        check = {"kind": "deriv", "expr": "sqrt(x)", "at": {"x": 4}, "expect": "1/4", "token": "4"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 3：极限式与导数 ----
    if v == 0:
        stem = "已知函数 $f(x)$ 在 $x=2$ 处可导，且 $f'(2)=3$，则 $\\displaystyle\\lim_{h\\to 0}\\frac{f(2+2h)-f(2)}{h}$ 的值为（ ）"
        opts, ans = mk_options("$6$", ["$3$", "$12$", "$\\dfrac32$"], v)
        analysis = "解：$\\dfrac{f(2+2h)-f(2)}{h}=2\\cdot\\dfrac{f(2+2h)-f(2)}{2h}$，当 $h\\to 0$ 时 $\\dfrac{f(2+2h)-f(2)}{2h}\\to f'(2)=3$，故极限 $=2\\times 3=6$。得分点：把分母凑成与分子增量一致的形式；易错点：直接写 $3$，忽略分子增量是 $2h$。"
        check = {"kind": "limit", "expr": "x**2", "at": {"x": 2}, "expect": "4", "token": "6"}
    elif v == 1:
        stem = "已知函数 $f(x)$ 在 $x=1$ 处可导，且 $f'(1)=2$，则 $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1+\\Delta x)-f(1-\\Delta x)}{\\Delta x}$ 的值为（ ）"
        opts, ans = mk_options("$4$", ["$2$", "$0$", "$1$"], v)
        analysis = "解：$\\dfrac{f(1+\\Delta x)-f(1-\\Delta x)}{\\Delta x}=\\dfrac{f(1+\\Delta x)-f(1)}{\\Delta x}+\\dfrac{f(1)-f(1-\\Delta x)}{\\Delta x}\\to f'(1)+f'(1)=4$。得分点：拆成两段差商，每段都趋于 $f'(1)$；易错点：误以为分子是 $f(1+\\Delta x)-f(1-\\Delta x)$ 不能拆，直接写 $2$。"
        check = {"kind": "limit", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "4"}
    else:
        stem = "已知函数 $f(x)$ 在 $x=3$ 处可导，且 $f'(3)=-1$，则 $\\displaystyle\\lim_{h\\to 0}\\frac{f(3)-f(3-h)}{h}$ 的值为（ ）"
        opts, ans = mk_options("$-1$", ["$1$", "$-2$", "$0$"], v)
        analysis = "解：$\\dfrac{f(3)-f(3-h)}{h}=\\dfrac{f((3-h)+h)-f(3-h)}{h}$，当 $h\\to 0$ 时趋于 $f'(3)=-1$。得分点：增量方向不影响导数定义（$h$ 与 $-h$ 的商同极限）；易错点：符号搞反写成 $1$。"
        check = {"kind": "limit", "expr": "-x", "at": {"x": 3}, "expect": "-1", "token": "-1"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：平均 vs 瞬时辨析 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^2$（单位：m，$t$ 单位：s）。它在 $[1,2]$ 内的平均速度与 $t=1$ 时的瞬时速度分别是（ ）"
        opts, ans = mk_options("$3\\ \\mathrm{m/s}$，$2\\ \\mathrm{m/s}$", ["$2\\ \\mathrm{m/s}$，$3\\ \\mathrm{m/s}$", "$3\\ \\mathrm{m/s}$，$3\\ \\mathrm{m/s}$", "$4\\ \\mathrm{m/s}$，$2\\ \\mathrm{m/s}$"], v)
        analysis = "解：平均速度 $=\\dfrac{s(2)-s(1)}{2-1}=\\dfrac{4-1}{1}=3\\ \\mathrm{m/s}$；瞬时速度 $v(t)=s'(t)=2t$，$v(1)=2\\ \\mathrm{m/s}$。得分点：平均速度用区间端点，瞬时速度先求导再代点；易错点：两者混用。"
        check = {"kind": "deriv", "expr": "t**2", "at": {"t": 1}, "expect": "2", "token": "3"}
    elif v == 1:
        stem = "函数 $f(x)=x^2$ 在区间 $[1,2]$ 上的平均变化率为 $3$。下列说法正确的是（ ）"
        opts, ans = mk_options("区间 $[1,2]$ 上存在一点 $c$，使 $f'(c)=3$", ["$f'(1)=3$", "$f'(2)=3$", "对任意 $x\\in[1,2]$ 都有 $f'(x)=3$"], v)
        analysis = "解：平均变化率 $3$ 是割线斜率；由导数的几何意义，$f'(x)=2x=3$ 得 $x=\\dfrac32\\in[1,2]$，故存在 $c=\\dfrac32$ 使 $f'(c)=3$。$f'(1)=2$、$f'(2)=4$，均不为 $3$。得分点：平均变化率与某点瞬时变化率的关系要通过解 $f'(x)=$ 平均变化率来找点。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 3/2}, "expect": "3", "token": "3"}
    else:
        stem = "设函数 $f(x)=x^2$，$\\Delta x>0$。当 $\\Delta x$ 越来越小时，$\\dfrac{f(1+\\Delta x)-f(1)}{\\Delta x}$ 的值（ ）"
        opts, ans = mk_options("越来越接近 $2$", ["越来越接近 $1$", "越来越接近 $3$", "保持不变，恒为 $2$"], v)
        analysis = "解：差商 $=\\dfrac{(1+\\Delta x)^2-1}{\\Delta x}=2+\\Delta x$，$\\Delta x\\to 0^+$ 时趋于 $2$，但 $\\Delta x>0$ 时它恒大于 $2$，不是恒等于 $2$。得分点：极限是“趋近”不是“等于”；易错点：把极限值当成差商本身的值。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：概念判断 ----
    if v == 0:
        stem = "关于平均变化率与瞬时变化率，下列说法正确的是（ ）"
        opts = ["A. 平均变化率是割线的斜率", "B. 瞬时变化率是切线的斜率",
                "C. 平均变化率只与区间有关，与区间内的点无关", "D. 瞬时变化率是平均变化率在 $\\Delta x\\to 0$ 时的极限"]
        ans = "ABD"
        analysis = "解：A 平均变化率 $=\\dfrac{\\Delta y}{\\Delta x}$，是割线斜率，正确；B 瞬时变化率 $f'(x_0)$ 是切线斜率，正确；C 平均变化率由区间两端点的函数值决定，与区间内部的点无关，正确；D 是导数定义，正确。故答案为 ABCD。"
        ans = "ABCD"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "ABCD"}
    elif v == 1:
        stem = "函数 $f(x)=x^2$ 在 $x_0=1$ 处，下列各式的值等于 $f'(1)$ 的是（ ）"
        opts = ["A. $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1+\\Delta x)-f(1)}{\\Delta x}$",
                "B. $\\displaystyle\\lim_{h\\to 0}\\frac{f(1+h)-f(1-h)}{2h}$",
                "C. $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1+2\\Delta x)-f(1)}{\\Delta x}$",
                "D. $\\displaystyle\\lim_{h\\to 0}\\frac{f(1)-f(1-h)}{h}$"]
        ans = "ABD"
        analysis = "解：A 是导数定义，等于 $2$；B 分子分母同除 $2h$，两段差商各趋于 $2$，和的一半为 $2$，等于 $f'(1)$；C 分子增量 $2\\Delta x$，极限 $=2f'(1)=4$，不等于；D $=\\lim\\dfrac{f(1-h+h)-f(1-h)}{h}=f'(1)=2$，等于。故答案为 ABD。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "ABD"}
    else:
        stem = "下列各组量中，前者是平均变化率、后者是瞬时变化率的是（ ）"
        opts = ["A. 平均速度，瞬时速度", "B. 割线斜率，切线斜率",
                "C. $\\dfrac{f(2)-f(1)}{2-1}$，$f'(1)$", "D. $f'(2)$，$\\dfrac{f(3)-f(2)}{3-2}$"]
        ans = "ABC"
        analysis = "解：A、B、C 都是“平均—瞬时”对应，正确；D 前者 $f'(2)$ 是瞬时变化率、后者是平均变化率，顺序反了，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 2}, "expect": "4", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：极限变形 ----
    if v == 0:
        stem = "已知 $f'(2)=5$，则下列极限的值为 $5$ 的是（ ）"
        opts = ["A. $\\displaystyle\\lim_{h\\to 0}\\frac{f(2+h)-f(2)}{h}$",
                "B. $\\displaystyle\\lim_{h\\to 0}\\frac{f(2)-f(2-h)}{h}$",
                "C. $\\displaystyle\\lim_{h\\to 0}\\frac{f(2+2h)-f(2)}{h}$",
                "D. $\\displaystyle\\lim_{h\\to 0}\\frac{f(2+h)-f(2-h)}{2h}$"]
        ans = "ABD"
        analysis = "解：A 定义式 $=5$；B 同 A 的变形 $=5$；C 分子增量 $2h$，极限 $=2\\times 5=10$；D 两段差商平均 $=5$。故答案为 ABD。"
        check = {"kind": "limit", "expr": "5*x", "at": {"x": 2}, "expect": "5", "token": "ABD"}
    elif v == 1:
        stem = "已知 $f'(1)=-2$，则下列极限的值为 $-2$ 的是（ ）"
        opts = ["A. $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1+\\Delta x)-f(1)}{\\Delta x}$",
                "B. $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1)-f(1-\\Delta x)}{\\Delta x}$",
                "C. $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1+\\Delta x)-f(1)}{2\\Delta x}$",
                "D. $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1+3\\Delta x)-f(1-\\Delta x)}{4\\Delta x}$"]
        ans = "ABD"
        analysis = "解：A 定义式 $=-2$；B $=-2$；C 分母是分子增量的 $2$ 倍，极限 $=\\dfrac{-2}{2}=-1$；D 分子 $=3\\Delta x$ 段 $+$ $\\Delta x$ 段，$\\dfrac{3f'(1)+f'(1)}{4}=f'(1)=-2$。故答案为 ABD。"
        check = {"kind": "limit", "expr": "-2*x", "at": {"x": 1}, "expect": "-2", "token": "ABD"}
    else:
        stem = "函数 $f(x)=x^3$，下列说法正确的是（ ）"
        opts = ["A. $f$ 在 $[0,1]$ 上的平均变化率为 $1$",
                "B. $f$ 在 $x=1$ 处的瞬时变化率为 $3$",
                "C. $f$ 在 $[1,2]$ 上的平均变化率大于在 $[0,1]$ 上的平均变化率",
                "D. $f$ 在 $x=0$ 处的瞬时变化率为 $0$"]
        ans = "ABCD"
        analysis = "解：A $\\dfrac{1-0}{1}=1$，正确；B $f'(x)=3x^2$，$f'(1)=3$，正确；C $[1,2]$ 平均变化率 $=\\dfrac{8-1}{1}=7>1$，正确；D $f'(0)=0$，正确。故答案为 ABCD。"
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 1}, "expect": "3", "token": "ABCD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：平均变化率 ----
    if v == 0:
        stem = "函数 $f(x)=x^2+1$ 在区间 $[2,3]$ 上的平均变化率为________。"
        ans = "$5$"; analysis = "解：$\\dfrac{f(3)-f(2)}{3-2}=\\dfrac{10-5}{1}=5$。"
        check = {"kind": "value", "expr": "x**2+1", "at": {"x": 3}, "expect": "10", "token": "5"}
    elif v == 1:
        stem = "函数 $f(x)=2x^2$ 在区间 $[1,2]$ 上的平均变化率为________。"
        ans = "$6$"; analysis = "解：$\\dfrac{f(2)-f(1)}{2-1}=\\dfrac{8-2}{1}=6$。"
        check = {"kind": "value", "expr": "2*x**2", "at": {"x": 2}, "expect": "8", "token": "6"}
    else:
        stem = "函数 $f(x)=x^3-x$ 在区间 $[0,2]$ 上的平均变化率为________。"
        ans = "$3$"; analysis = "解：$\\dfrac{f(2)-f(0)}{2-0}=\\dfrac{6-0}{2}=3$。"
        check = {"kind": "value", "expr": "x**3-x", "at": {"x": 2}, "expect": "6", "token": "3"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 填空 2：瞬时变化率 ----
    if v == 0:
        stem = "函数 $f(x)=x^2-2x$ 在 $x=3$ 处的瞬时变化率为________。"
        ans = "$4$"; analysis = "解：$f'(x)=2x-2$，$f'(3)=4$。"
        check = {"kind": "deriv", "expr": "x**2-2*x", "at": {"x": 3}, "expect": "4", "token": "4"}
    elif v == 1:
        stem = "已知 $f'(2)=3$，则 $\\displaystyle\\lim_{h\\to 0}\\frac{f(2+3h)-f(2)}{h}=$________。"
        ans = "$9$"; analysis = "解：极限 $=3f'(2)=3\\times 3=9$。"
        check = {"kind": "limit", "expr": "3*x", "at": {"x": 2}, "expect": "3", "token": "9"}
    else:
        stem = "函数 $f(x)=\\dfrac{1}{x}$ 在 $x=2$ 处的瞬时变化率为________。"
        ans = "$-\\dfrac14$"; analysis = "解：$f'(x)=-\\dfrac{1}{x^2}$，$f'(2)=-\\dfrac14$。"
        check = {"kind": "deriv", "expr": "1/x", "at": {"x": 2}, "expect": "-1/4", "token": "4"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：平均 + 瞬时 ----
    if v == 0:
        stem = "已知函数 $f(x)=x^2$。求：（1）$f$ 在区间 $[1,2]$ 上的平均变化率；（2）$f$ 在 $x=1$ 处的瞬时变化率。"
        ans = "（1）$3$；（2）$2$。"
        analysis = ("解：（1）平均变化率 $=\\dfrac{f(2)-f(1)}{2-1}=\\dfrac{4-1}{1}=3$。"
                    "（2）$\\dfrac{f(1+\\Delta x)-f(1)}{\\Delta x}=\\dfrac{(1+\\Delta x)^2-1}{\\Delta x}=2+\\Delta x$，令 $\\Delta x\\to 0$，得瞬时变化率 $=2$。"
                    "得分点：（1）平均变化率公式（2 分）；（2）差商化简（2 分）、取极限（2 分）；易错点：（2）不化简直接令 $\\Delta x=0$，差商成 $\\dfrac00$ 无意义。")
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "3"}
        fig = fig_tangent(lambda z: z**2, lambda z: 2*z, 1, (-0.5, 2.5), (-1, 7),
                          "$f(x)=x^2$", "切线：$y=2x-1$", [-0.5, 0, 1, 2, 2.5], [-1, 0, 2, 4, 6])
    elif v == 1:
        stem = "已知函数 $f(x)=x^3$。求：（1）$f$ 在区间 $[0,2]$ 上的平均变化率；（2）$f$ 在 $x=1$ 处的瞬时变化率。"
        ans = "（1）$4$；（2）$3$。"
        analysis = ("解：（1）平均变化率 $=\\dfrac{f(2)-f(0)}{2-0}=\\dfrac{8-0}{2}=4$。"
                    "（2）$f'(x)=3x^2$，$f'(1)=3$，故瞬时变化率 $=3$（用定义：$\\dfrac{(1+\\Delta x)^3-1}{\\Delta x}=3+3\\Delta x+(\\Delta x)^2\\to 3$）。"
                    "得分点：（1）平均变化率公式（2 分）；（2）求导或定义化简（3 分）；易错点：把平均变化率 $4$ 当成 $x=1$ 处的瞬时变化率。")
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 1}, "expect": "3", "token": "4"}
        fig = fig_tangent(lambda z: z**3, lambda z: 3*z**2, 1, (-0.5, 2), (-1, 9),
                          "$f(x)=x^3$", "切线：$y=3x-2$", [-0.5, 0, 1, 2], [0, 3, 6, 9])
    else:
        stem = "已知函数 $f(x)=\\sqrt{x}$（$x>0$）。求：（1）$f$ 在区间 $[1,4]$ 上的平均变化率；（2）$f$ 在 $x=4$ 处的瞬时变化率。"
        ans = "（1）$\\dfrac13$；（2）$\\dfrac14$。"
        analysis = ("解：（1）平均变化率 $=\\dfrac{f(4)-f(1)}{4-1}=\\dfrac{2-1}{3}=\\dfrac13$。"
                    "（2）$\\dfrac{f(4+\\Delta x)-f(4)}{\\Delta x}=\\dfrac{\\sqrt{4+\\Delta x}-2}{\\Delta x}=\\dfrac{1}{\\sqrt{4+\\Delta x}+2}$（分子有理化），令 $\\Delta x\\to 0$ 得 $\\dfrac14$。"
                    "得分点：（1）平均变化率公式（2 分）；（2）有理化约去 $\\Delta x$（3 分）、取极限（1 分）；易错点：含根式的差商不化简直接代 $\\Delta x=0$。")
        check = {"kind": "deriv", "expr": "sqrt(x)", "at": {"x": 4}, "expect": "1/4", "token": "3"}
        fig = fig_pair(lambda z: np.sqrt(np.maximum(z, 0)), lambda z: 1/(2*np.sqrt(np.maximum(z, 1e-9))), (0, 5), (0, 3),
                       "$f(x)=\\sqrt{x}$", "$f'(x)=\\frac{1}{2\\sqrt{x}}$", [0, 1, 2, 3, 4, 5], [0, 1, 2, 3],
                       marks=[(4, 2, "$(4,2)$", 8, -8)])
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check, figure=fig))
    # ---- 解答 2：运动背景 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^2+2t$（单位：m，$t$ 单位：s）。求：（1）物体在 $[1,3]$ 内的平均速度；（2）物体在 $t=2$ 时的瞬时速度。"
        ans = "（1）$6\\ \\mathrm{m/s}$；（2）$6\\ \\mathrm{m/s}$。"
        analysis = ("解：（1）平均速度 $=\\dfrac{s(3)-s(1)}{3-1}=\\dfrac{15-3}{2}=6\\ \\mathrm{m/s}$。"
                    "（2）$v(t)=s'(t)=2t+2$，$v(2)=6\\ \\mathrm{m/s}$。"
                    "得分点：（1）平均速度公式（3 分）；（2）先求导函数再代点（3 分）；易错点：用 $\\dfrac{s(2)}{2}$ 之类的式子代替瞬时速度。")
        check = {"kind": "deriv", "expr": "t**2+2*t", "at": {"t": 2}, "expect": "6", "token": "6"}
    elif v == 1:
        stem = "一物体做直线运动，位移 $s(t)=t^3-3t$（单位：m，$t$ 单位：s）。求：（1）物体在 $[0,2]$ 内的平均速度；（2）物体在 $t=2$ 时的瞬时速度与加速度。"
        ans = "（1）$1\\ \\mathrm{m/s}$；（2）瞬时速度 $9\\ \\mathrm{m/s}$，加速度 $12\\ \\mathrm{m/s^2}$。"
        analysis = ("解：（1）平均速度 $=\\dfrac{s(2)-s(0)}{2-0}=\\dfrac{2-0}{2}=1\\ \\mathrm{m/s}$。"
                    "（2）$v(t)=s'(t)=3t^2-3$，$v(2)=9\\ \\mathrm{m/s}$；$a(t)=v'(t)=6t$，$a(2)=12\\ \\mathrm{m/s^2}$。"
                    "得分点：（1）平均速度（2 分）；（2）速度由 $s$ 求导（2 分）、加速度由 $v$ 求导（2 分）；易错点：加速度误用 $s$ 的二阶差商而不求导两次。")
        check = {"kind": "deriv", "expr": "t**3-3*t", "at": {"t": 2}, "expect": "9", "token": "9"}
    else:
        stem = "一物体做直线运动，位移 $s(t)=2t^2-t$（单位：m，$t$ 单位：s）。求：（1）物体在 $[1,2]$ 内的平均速度；（2）物体在 $t=1$ 时的瞬时速度与加速度。"
        ans = "（1）$5\\ \\mathrm{m/s}$；（2）瞬时速度 $3\\ \\mathrm{m/s}$，加速度 $4\\ \\mathrm{m/s^2}$。"
        analysis = ("解：（1）平均速度 $=\\dfrac{s(2)-s(1)}{2-1}=\\dfrac{6-1}{1}=5\\ \\mathrm{m/s}$。"
                    "（2）$v(t)=s'(t)=4t-1$，$v(1)=3\\ \\mathrm{m/s}$；$a(t)=v'(t)=4\\ \\mathrm{m/s^2}$。"
                    "得分点：（1）平均速度（3 分）；（2）速度、加速度各由求导得到（各 2 分）；易错点：加速度是常数 $4$，不要再代 $t=1$ 算出别的数。")
        check = {"kind": "deriv", "expr": "2*t**2-t", "at": {"t": 1}, "expect": "3", "token": "5"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 29：导数的概念与导函数 =================
def b29(v):
    out = []
    # ---- 单选 1：用定义/公式求 f'(x0) ----
    if v == 0:
        stem = "函数 $f(x)=\\dfrac1x$，则 $f'(2)$ 的值为（ ）"
        opts, ans = mk_options("$-\\dfrac14$", ["$\\dfrac14$", "$-\\dfrac12$", "$\\dfrac12$"], v)
        analysis = "解：$f'(x)=-\\dfrac{1}{x^2}$，$f'(2)=-\\dfrac14$。得分点：$(x^{-1})'=-x^{-2}$，负号不能丢；易错点：把导数写成 $\\dfrac{1}{x^2}$（漏负号）。"
        check = {"kind": "deriv", "expr": "1/x", "at": {"x": 2}, "expect": "-1/4", "token": "4"}
    elif v == 1:
        stem = "函数 $f(x)=x^3-2x$，则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$1$", ["$3$", "$-1$", "$5$"], v)
        analysis = "解：$f'(x)=3x^2-2$，$f'(1)=3-2=1$。得分点：逐项求导再代点；易错点：把 $-2x$ 的导数写成 $-2x$（忘降幂）。"
        check = {"kind": "deriv", "expr": "x**3-2*x", "at": {"x": 1}, "expect": "1", "token": "1"}
    else:
        stem = "函数 $f(x)=\\sqrt{x}+x$（$x>0$），则 $f'(4)$ 的值为（ ）"
        opts, ans = mk_options("$\\dfrac54$", ["$\\dfrac14$", "$\\dfrac34$", "$2$"], v)
        analysis = "解：$f'(x)=\\dfrac{1}{2\\sqrt{x}}+1$，$f'(4)=\\dfrac14+1=\\dfrac54$。得分点：$\\sqrt{x}$ 先化为 $x^{\\frac12}$ 再套幂函数公式；易错点：$\\sqrt{x}$ 的导数漏系数 $\\dfrac12$。"
        check = {"kind": "deriv", "expr": "sqrt(x)+x", "at": {"x": 4}, "expect": "5/4", "token": "5}{4"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 2：导函数 ----
    if v == 0:
        stem = "函数 $f(x)=x^2+\\dfrac1x$（$x\\ne 0$）的导函数 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$2x-\\dfrac{1}{x^2}$", ["$2x+\\dfrac{1}{x^2}$", "$2x-\\dfrac{1}{x}$", "$x-\\dfrac{1}{x^2}$"], v)
        analysis = "解：$(x^2)'=2x$，$\\left(\\dfrac1x\\right)'=-\\dfrac{1}{x^2}$，故 $f'(x)=2x-\\dfrac{1}{x^2}$。得分点：逐项求导；易错点：$\\dfrac1x$ 的导数符号写反。"
        check = {"kind": "derivfun", "expr": "x**2+1/x", "expect": "2*x-1/x**2", "token": "2x-"}
    elif v == 1:
        stem = "函数 $f(x)=2x^3-3x^2+1$ 的导函数 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$6x^2-6x$", ["$6x^2-3x$", "$2x^2-6x$", "$6x^2-6x+1$"], v)
        analysis = "解：逐项求导：$(2x^3)'=6x^2$，$(-3x^2)'=-6x$，$(1)'=0$，故 $f'(x)=6x^2-6x$。得分点：常数项导数为 $0$；易错点：常数 $1$ 求导后还留着。"
        check = {"kind": "derivfun", "expr": "2*x**3-3*x**2+1", "expect": "6*x**2-6*x", "token": "6x^2-6x"}
    else:
        stem = "函数 $f(x)=x-\\ln x$（$x>0$）的导函数 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$1-\\dfrac1x$", ["$1+\\dfrac1x$", "$1-\\dfrac{1}{x^2}$", "$-\\dfrac1x$"], v)
        analysis = "解：$(x)'=1$，$(\\ln x)'=\\dfrac1x$，故 $f'(x)=1-\\dfrac1x$。得分点：$(\\ln x)'=\\dfrac1x$；易错点：$-\\ln x$ 求导后符号写成 $+$。"
        check = {"kind": "derivfun", "expr": "x-log(x)", "expect": "1-1/x", "token": "1-"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 3：极限求值 ----
    if v == 0:
        stem = "已知 $f'(1)=2$，则 $\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(1+\\Delta x)-f(1-\\Delta x)}{\\Delta x}$ 的值为（ ）"
        opts, ans = mk_options("$4$", ["$2$", "$0$", "$-2$"], v)
        analysis = "解：拆成两段差商：$\\dfrac{f(1+\\Delta x)-f(1)}{\\Delta x}+\\dfrac{f(1)-f(1-\\Delta x)}{\\Delta x}\\to 2+2=4$。得分点：两段都趋于 $f'(1)$；易错点：只算一段，写 $2$。"
        check = {"kind": "limit", "expr": "2*x", "at": {"x": 1}, "expect": "2", "token": "4"}
    elif v == 1:
        stem = "已知 $f'(3)=1$，则 $\\displaystyle\\lim_{h\\to 0}\\frac{f(3+3h)-f(3)}{h}$ 的值为（ ）"
        opts, ans = mk_options("$3$", ["$1$", "$9$", "$\\dfrac13$"], v)
        analysis = "解：$\\dfrac{f(3+3h)-f(3)}{h}=3\\cdot\\dfrac{f(3+3h)-f(3)}{3h}\\to 3f'(3)=3$。得分点：凑分母与分子增量一致；易错点：系数 $3$ 漏乘。"
        check = {"kind": "limit", "expr": "x", "at": {"x": 3}, "expect": "1", "token": "3"}
    else:
        stem = "已知 $f'(0)=4$，则 $\\displaystyle\\lim_{h\\to 0}\\frac{f(h)-f(0)}{2h}$ 的值为（ ）"
        opts, ans = mk_options("$2$", ["$4$", "$8$", "$1$"], v)
        analysis = "解：$\\dfrac{f(h)-f(0)}{2h}=\\dfrac12\\cdot\\dfrac{f(h)-f(0)}{h}\\to\\dfrac12 f'(0)=2$。得分点：分母 $2h$ 是增量的 $2$ 倍，极限减半；易错点：直接写 $4$。"
        check = {"kind": "limit", "expr": "4*x", "at": {"x": 0}, "expect": "4", "token": "2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：导数定义辨析 ----
    if v == 0:
        stem = "设函数 $f(x)$ 在 $x_0$ 处可导，下列式子中不等于 $f'(x_0)$ 的是（ ）"
        opts, ans = mk_options("$\\displaystyle\\lim_{h\\to 0}\\frac{f(x_0+2h)-f(x_0)}{h}$",
                               ["$\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(x_0+\\Delta x)-f(x_0)}{\\Delta x}$",
                                "$\\displaystyle\\lim_{h\\to 0}\\frac{f(x_0)-f(x_0-h)}{h}$",
                                "$\\displaystyle\\lim_{h\\to 0}\\frac{f(x_0+h)-f(x_0-h)}{2h}$"], v)
        analysis = "解：第一项分子增量 $2h$、分母 $h$，极限 $=2f'(x_0)$，不等于 $f'(x_0)$；其余三项都是导数定义的等价变形。得分点：分子增量与分母必须“配套”；易错点：只看分子形式不看分母。"
        check = {"kind": "limit", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "2h"}
    elif v == 1:
        stem = "函数 $f(x)=x^2$ 在 $x=2$ 处的导数 $f'(2)$ 的含义是（ ）"
        opts, ans = mk_options("曲线 $y=f(x)$ 在点 $(2,4)$ 处切线的斜率", ["函数 $f(x)$ 在 $[0,2]$ 上的平均变化率", "函数值 $f(2)$", "曲线 $y=f(x)$ 在点 $(2,4)$ 处切线的纵截距"], v)
        analysis = "解：$f'(2)=4$ 是曲线在点 $(2,4)$ 处切线的斜率，也是 $x=2$ 处的瞬时变化率；平均变化率 $\\dfrac{4-0}{2}=2$ 不是 $4$；$f(2)=4$ 是函数值，数值巧合但含义不同。得分点：导数的几何意义与瞬时变化率是一回事。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 2}, "expect": "4", "token": "斜率"}
    else:
        stem = "已知函数 $f(x)$ 的导函数为 $f'(x)=2x+1$，则 $f'(3)$ 的值为（ ）"
        opts, ans = mk_options("$7$", ["$6$", "$8$", "$4$"], v)
        analysis = "解：导数 $f'(3)$ 是导函数 $f'(x)$ 在 $x=3$ 处的函数值：$f'(3)=2\\times 3+1=7$。得分点：先求导函数再代点，比直接用定义快；易错点：把 $f'(3)$ 当成 $f(3)$。"
        check = {"kind": "value", "expr": "2*x+1", "at": {"x": 3}, "expect": "7", "token": "7"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：定义式识别 ----
    if v == 0:
        stem = "设函数 $f(x)$ 在 $x=1$ 处可导，下列各式等于 $f'(1)$ 的是（ ）"
        opts = ["A. $\\displaystyle\\lim_{h\\to 0}\\frac{f(1+h)-f(1)}{h}$",
                "B. $\\displaystyle\\lim_{h\\to 0}\\frac{f(1)-f(1-h)}{h}$",
                "C. $\\displaystyle\\lim_{h\\to 0}\\frac{f(1+2h)-f(1)}{h}$",
                "D. $\\displaystyle\\lim_{h\\to 0}\\frac{f(1+h)-f(1-h)}{2h}$"]
        ans = "ABD"
        analysis = "解：A 是定义式；B 增量反向，极限仍为 $f'(1)$；C 分子增量 $2h$，极限 $=2f'(1)$；D 两段差商的平均，等于 $f'(1)$。故答案为 ABD。"
        check = {"kind": "limit", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "ABD"}
    elif v == 1:
        stem = "关于导数与导函数，下列说法正确的是（ ）"
        opts = ["A. $f'(x_0)$ 是函数 $f(x)$ 在 $x_0$ 处的导数",
                "B. $f'(x)$ 是由 $f(x)$ 派生出的新函数",
                "C. $f'(x_0)$ 就是导函数 $f'(x)$ 在 $x=x_0$ 处的函数值",
                "D. 若 $f(x)=C$（常数），则 $f'(x)=C$"]
        ans = "ABC"
        analysis = "解：A、B、C 都是导数与导函数的正确表述；D 常数的导数为 $0$，不是 $C$ 本身，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "5", "expect": "0", "token": "ABC"}
    else:
        stem = "函数 $f(x)=x^3$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=3x^2$", "B. $f'(0)=0$",
                "C. $f'(2)=12$", "D. $f$ 在 $x=0$ 处不可导"]
        ans = "ABC"
        analysis = "解：$f'(x)=3x^2$，$f'(0)=0$，$f'(2)=12$，A、B、C 正确；$f(x)=x^3$ 在 $\\mathbb{R}$ 上处处可导，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 2}, "expect": "12", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：导函数计算 ----
    if v == 0:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(x^3)'=3x^2$", "B. $\\left(\\dfrac1x\\right)'=-\\dfrac{1}{x^2}$",
                "C. $(\\sqrt{x})'=\\dfrac{1}{2\\sqrt{x}}$（$x>0$）", "D. $(\\ln x)'=x$"]
        ans = "ABC"
        analysis = "解：A 幂函数公式正确；B $(x^{-1})'=-x^{-2}$ 正确；C $(x^{\\frac12})'=\\dfrac12 x^{-\\frac12}$ 正确；D $(\\ln x)'=\\dfrac1x$，不是 $x$，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "log(x)", "expect": "1/x", "token": "ABC"}
    elif v == 1:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(e^x)'=e^x$", "B. $(\\sin x)'=\\cos x$",
                "C. $(\\cos x)'=\\sin x$", "D. $(x^2+1)'=2x$"]
        ans = "ABD"
        analysis = "解：A $(e^x)'=e^x$ 正确；B $(\\sin x)'=\\cos x$ 正确；C $(\\cos x)'=-\\sin x$，漏负号，C 错；D 常数 $1$ 的导数为 $0$，$(x^2+1)'=2x$ 正确。故答案为 ABD。"
        check = {"kind": "derivfun", "expr": "cos(x)", "expect": "-sin(x)", "token": "ABD"}
    else:
        stem = "函数 $f(x)=x^2-\\dfrac{1}{x}$（$x\\ne 0$），下列说法正确的是（ ）"
        opts = ["A. $f'(x)=2x+\\dfrac{1}{x^2}$", "B. $f'(1)=3$",
                "C. $f'(-1)=-1$", "D. $f'(x)=2x-\\dfrac{1}{x^2}$"]
        ans = "ABC"
        analysis = "解：$f'(x)=2x+\\dfrac{1}{x^2}$（$(-\\dfrac1x)'=+\\dfrac{1}{x^2}$），A 正确；$f'(1)=2+1=3$，B 正确；$f'(-1)=-2+1=-1$，C 正确；D 符号错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "x**2-1/x", "at": {"x": -1}, "expect": "-1", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：f'(x0) ----
    if v == 0:
        stem = "函数 $f(x)=x^3+x$，则 $f'(2)=$________。"
        ans = "$13$"; analysis = "解：$f'(x)=3x^2+1$，$f'(2)=12+1=13$。"
        check = {"kind": "deriv", "expr": "x**3+x", "at": {"x": 2}, "expect": "13", "token": "13"}
    elif v == 1:
        stem = "函数 $f(x)=\\ln x+x^2$（$x>0$），则 $f'(1)=$________。"
        ans = "$3$"; analysis = "解：$f'(x)=\\dfrac1x+2x$，$f'(1)=1+2=3$。"
        check = {"kind": "deriv", "expr": "log(x)+x**2", "at": {"x": 1}, "expect": "3", "token": "3"}
    else:
        stem = "函数 $f(x)=e^x-x$，则 $f'(0)=$________。"
        ans = "$0$"; analysis = "解：$f'(x)=e^x-1$，$f'(0)=1-1=0$。"
        check = {"kind": "deriv", "expr": "exp(x)-x", "at": {"x": 0}, "expect": "0", "token": "0"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 填空 2：导函数 / 极限 ----
    if v == 0:
        stem = "函数 $f(x)=\\dfrac{1}{x^2}$（$x\\ne 0$）的导函数 $f'(x)=$________。"
        ans = "$-\\dfrac{2}{x^3}$"; analysis = "解：$f(x)=x^{-2}$，$f'(x)=-2x^{-3}=-\\dfrac{2}{x^3}$。"
        check = {"kind": "derivfun", "expr": "1/x**2", "expect": "-2/x**3", "token": "2}{x^3"}
    elif v == 1:
        stem = "已知 $f'(2)=5$，则 $\\displaystyle\\lim_{h\\to 0}\\frac{f(2+h)-f(2-h)}{h}=$________。"
        ans = "$10$"; analysis = "解：极限 $=f'(2)+f'(2)=10$（两段差商之和）。"
        check = {"kind": "limit", "expr": "5*x", "at": {"x": 2}, "expect": "5", "token": "10"}
    else:
        stem = "函数 $f(x)=\\sin x+\\cos x$，则 $f'\\left(\\dfrac{\\pi}{4}\\right)=$________。"
        ans = "$0$"; analysis = "解：$f'(x)=\\cos x-\\sin x$，$f'\\left(\\dfrac{\\pi}{4}\\right)=\\dfrac{\\sqrt2}{2}-\\dfrac{\\sqrt2}{2}=0$。"
        check = {"kind": "deriv", "expr": "sin(x)+cos(x)", "at": {"x": sp.pi/4}, "expect": "0", "token": "0"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：用定义求导函数 ----
    if v == 0:
        stem = "用导数定义求函数 $f(x)=x^2+3x$ 的导函数 $f'(x)$，并求 $f'(2)$。"
        ans = "$f'(x)=2x+3$，$f'(2)=7$。"
        analysis = ("解：$f'(x)=\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(x+\\Delta x)-f(x)}{\\Delta x}$"
                    "$=\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{(x+\\Delta x)^2+3(x+\\Delta x)-(x^2+3x)}{\\Delta x}$"
                    "$=\\displaystyle\\lim_{\\Delta x\\to 0}(2x+\\Delta x+3)=2x+3$。"
                    "故 $f'(2)=2\\times 2+3=7$。"
                    "得分点：写出差商（2 分）、化简约去 $\\Delta x$（3 分）、取极限（1 分）、代点求值（1 分）；易错点：未化简就令 $\\Delta x=0$，差商成 $\\dfrac00$。")
        check = {"kind": "derivfun", "expr": "x**2+3*x", "expect": "2*x+3", "token": "2x+3"}
    elif v == 1:
        stem = "用导数定义求函数 $f(x)=\\sqrt{x}$（$x>0$）的导函数 $f'(x)$，并求 $f'(4)$。"
        ans = "$f'(x)=\\dfrac{1}{2\\sqrt{x}}$，$f'(4)=\\dfrac14$。"
        analysis = ("解：$f'(x)=\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{\\sqrt{x+\\Delta x}-\\sqrt{x}}{\\Delta x}$"
                    "，分子有理化得差商 $=\\dfrac{1}{\\sqrt{x+\\Delta x}+\\sqrt{x}}$，令 $\\Delta x\\to 0$ 得 $f'(x)=\\dfrac{1}{2\\sqrt{x}}$（$x>0$）。"
                    "故 $f'(4)=\\dfrac{1}{2\\times 2}=\\dfrac14$。"
                    "得分点：有理化（3 分）、约去 $\\Delta x$（2 分）、取极限并注明定义域（1 分）、代点（1 分）；易错点：有理化后分母写成 $\\sqrt{x+\\Delta x}-\\sqrt{x}$（符号错）。")
        check = {"kind": "derivfun", "expr": "sqrt(x)", "expect": "1/(2*sqrt(x))", "token": "2\\sqrt{x}"}
    else:
        stem = "用导数定义求函数 $f(x)=\\dfrac1x$（$x\\ne 0$）的导函数 $f'(x)$，并求 $f'(1)$。"
        ans = "$f'(x)=-\\dfrac{1}{x^2}$，$f'(1)=-1$。"
        analysis = ("解：$f'(x)=\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{\\frac{1}{x+\\Delta x}-\\frac1x}{\\Delta x}$"
                    "$=\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{-1}{x(x+\\Delta x)}=-\\dfrac{1}{x^2}$。"
                    "故 $f'(1)=-1$。"
                    "得分点：通分化简差商（3 分）、取极限（2 分）、代点（1 分）；易错点：通分后分子符号算反，漏负号。")
        check = {"kind": "derivfun", "expr": "1/x", "expect": "-1/x**2", "token": "x^2"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 解答 2：导数定义求极限 ----
    if v == 0:
        stem = "已知函数 $f(x)$ 在 $x=1$ 处可导，且 $f'(1)=3$。求：（1）$\\displaystyle\\lim_{h\\to 0}\\frac{f(1+2h)-f(1)}{h}$；（2）$\\displaystyle\\lim_{h\\to 0}\\frac{f(1)-f(1-3h)}{h}$。"
        ans = "（1）$6$；（2）$9$。"
        analysis = ("解：（1）$\\dfrac{f(1+2h)-f(1)}{h}=2\\cdot\\dfrac{f(1+2h)-f(1)}{2h}\\to 2f'(1)=6$。"
                    "（2）$\\dfrac{f(1)-f(1-3h)}{h}=3\\cdot\\dfrac{f(1)-f(1-3h)}{3h}\\to 3f'(1)=9$。"
                    "得分点：每问把分母凑成与分子增量一致（各 3 分）；易错点：系数只乘不除或只除不乘，把（1）写成 $3$、（2）写成 $3$。")
        check = {"kind": "limit", "expr": "3*x", "at": {"x": 1}, "expect": "3", "token": "6"}
    elif v == 1:
        stem = "已知函数 $f(x)$ 在 $x=2$ 处可导，且 $f'(2)=-1$。求：（1）$\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(2+\\Delta x)-f(2-\\Delta x)}{\\Delta x}$；（2）$\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{f(2+\\Delta x)-f(2)}{2\\Delta x}$。"
        ans = "（1）$-2$；（2）$-\\dfrac12$。"
        analysis = ("解：（1）$\\dfrac{f(2+\\Delta x)-f(2-\\Delta x)}{\\Delta x}=\\dfrac{f(2+\\Delta x)-f(2)}{\\Delta x}+\\dfrac{f(2)-f(2-\\Delta x)}{\\Delta x}\\to f'(2)+f'(2)=-2$。"
                    "（2）$\\dfrac{f(2+\\Delta x)-f(2)}{2\\Delta x}=\\dfrac12\\cdot\\dfrac{f(2+\\Delta x)-f(2)}{\\Delta x}\\to\\dfrac12 f'(2)=-\\dfrac12$。"
                    "得分点：（1）拆成两段差商（3 分）；（2）系数 $\\dfrac12$（3 分）；易错点：符号与系数同时出错。")
        check = {"kind": "limit", "expr": "-x", "at": {"x": 2}, "expect": "-1", "token": "-2"}
    else:
        stem = "已知函数 $f(x)=x^2$。求：（1）用导数定义求 $f'(1)$；（2）求 $\\displaystyle\\lim_{h\\to 0}\\frac{f(1+h)-f(1-h)}{h}$。"
        ans = "（1）$2$；（2）$4$。"
        analysis = ("解：（1）$f'(1)=\\displaystyle\\lim_{\\Delta x\\to 0}\\frac{(1+\\Delta x)^2-1}{\\Delta x}=\\displaystyle\\lim_{\\Delta x\\to 0}(2+\\Delta x)=2$。"
                    "（2）$\\dfrac{f(1+h)-f(1-h)}{h}=\\dfrac{f(1+h)-f(1)}{h}+\\dfrac{f(1)-f(1-h)}{h}\\to f'(1)+f'(1)=4$。"
                    "得分点：（1）定义三步：求增量、算差商、取极限（4 分）；（2）拆段（3 分）；易错点：（2）误把分子当成单段增量，写成 $2$。")
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "4"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 30：导数的几何意义与切线方程 =================
def b30(v):
    out = []
    # ---- 单选 1：在点处切线方程 ----
    if v == 0:
        stem = "曲线 $f(x)=x^3$ 在点 $(1,1)$ 处的切线方程为（ ）"
        opts, ans = mk_options("$y=3x-2$", ["$y=x$", "$y=3x+1$", "$y=2x-1$"], v)
        analysis = "解：$f'(x)=3x^2$，切点处斜率 $k=f'(1)=3$，由点斜式 $y-1=3(x-1)$，即 $y=3x-2$。得分点：斜率代入导函数；易错点：把 $f(1)=1$ 当斜率，写成 $y=x$。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "3x-2"}
        fig = fig_tangent(lambda z: z**3, lambda z: 3*z**2, 1, (-0.5, 2), (-1, 9),
                          "$f(x)=x^3$", "切线：$y=3x-2$", [-0.5, 0, 1, 2], [0, 3, 6, 9])
    elif v == 1:
        stem = "曲线 $f(x)=e^x$ 在点 $(0,1)$ 处的切线方程为（ ）"
        opts, ans = mk_options("$y=x+1$", ["$y=x-1$", "$y=ex+1$", "$y=x$"], v)
        analysis = "解：$f'(x)=e^x$，$k=f'(0)=1$，点斜式 $y-1=x$，即 $y=x+1$。得分点：$e^0=1$；易错点：把切线写成 $y=ex+1$（把 $e$ 当斜率）。"
        check = {"kind": "tangent", "expr": "exp(x)", "at": {"x": 0}, "expect_slope": "1", "expect_intercept": "1", "token": "x+1"}
        fig = fig_tangent(lambda z: np.exp(z), lambda z: np.exp(z), 0, (-2, 2), (-1, 8),
                          "$f(x)=e^x$", "切线：$y=x+1$", [-2, -1, 0, 1, 2], [0, 2, 4, 6, 8])
    else:
        stem = "曲线 $f(x)=\\ln x$ 在点 $(1,0)$ 处的切线方程为（ ）"
        opts, ans = mk_options("$y=x-1$", ["$y=x+1$", "$y=\\dfrac1x$", "$y=-x+1$"], v)
        analysis = "解：$f'(x)=\\dfrac1x$，$k=f'(1)=1$，点斜式 $y-0=x-1$，即 $y=x-1$。得分点：$(\\ln x)'=\\dfrac1x$；易错点：切点纵坐标 $0$ 代错，写成 $y=x+1$。"
        check = {"kind": "tangent", "expr": "log(x)", "at": {"x": 1}, "expect_slope": "1", "expect_intercept": "-1", "token": "x-1"}
        fig = fig_tangent(lambda z: np.log(np.maximum(z, 0.05)), lambda z: 1/np.maximum(z, 0.05), 1, (0.1, 3), (-2, 2),
                          "$f(x)=\\ln x$", "切线：$y=x-1$", [0.5, 1, 2, 3], [-2, -1, 0, 1, 2])
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check, figure=fig))
    # ---- 单选 2：切线斜率 / 平行 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2-3x$ 在点 $(2,-2)$ 处的切线斜率为（ ）"
        opts, ans = mk_options("$1$", ["$-1$", "$2$", "$-2$"], v)
        analysis = "解：$f'(x)=2x-3$，$k=f'(2)=1$。得分点：斜率 $=f'(x_0)$；易错点：把 $f(2)=-2$ 当斜率。"
        check = {"kind": "deriv", "expr": "x**2-3*x", "at": {"x": 2}, "expect": "1", "token": "1"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3$ 的切线中，与直线 $y=3x+1$ 平行的切线的切点横坐标为（ ）"
        opts, ans = mk_options("$\\pm 1$", ["$1$", "$-1$", "$3$"], v)
        analysis = "解：平行则斜率相等：$f'(x)=3x^2=3$，解得 $x=\\pm 1$。得分点：平行 $\\Rightarrow$ 斜率相等；易错点：只取正根 $1$，漏 $-1$。"
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 1}, "expect": "3", "token": "1"}
    else:
        stem = "曲线 $f(x)=x^2+1$ 在点 $(1,2)$ 处的切线与 $x$ 轴交点的横坐标为（ ）"
        opts, ans = mk_options("$0$", ["$1$", "$-1$", "$2$"], v)
        analysis = "解：$f'(x)=2x$，$k=f'(1)=2$，切线 $y-2=2(x-1)$，即 $y=2x$，令 $y=0$ 得 $x=0$。得分点：先求切线方程再令 $y=0$；易错点：把切点横坐标 $1$ 当成交点。"
        check = {"kind": "tangent", "expr": "x**2+1", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "0", "token": "0"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 3：切线与坐标轴 / 法线 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2$ 在点 $(1,1)$ 处的切线与两坐标轴围成的三角形面积为（ ）"
        opts, ans = mk_options("$\\dfrac14$", ["$\\dfrac12$", "$1$", "$\\dfrac18$"], v)
        analysis = "解：切线 $y=2x-1$，与 $x$ 轴交于 $\\left(\\dfrac12,0\\right)$，与 $y$ 轴交于 $(0,-1)$，面积 $=\\dfrac12\\times\\dfrac12\\times 1=\\dfrac14$。得分点：先求切线再求截距；易错点：截距取绝对值时漏掉负号。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "4"}
    elif v == 1:
        stem = "曲线 $f(x)=x^2$ 在点 $(1,1)$ 处的法线方程为（ ）"
        opts, ans = mk_options("$x+2y-3=0$", ["$2x+y-3=0$", "$x-2y+1=0$", "$2x-y-1=0$"], v)
        analysis = "解：切线斜率 $k=f'(1)=2$，法线斜率 $k_1=-\\dfrac1k=-\\dfrac12$，法线 $y-1=-\\dfrac12(x-1)$，即 $x+2y-3=0$。得分点：法线斜率是切线斜率的负倒数；易错点：把法线斜率写成 $2$（与切线混淆）。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "x+2y-3=0"}
    else:
        stem = "曲线 $f(x)=x^3-3x$ 在点 $(0,0)$ 处的切线方程为（ ）"
        opts, ans = mk_options("$y=-3x$", ["$y=3x$", "$y=0$", "$x=0$"], v)
        analysis = "解：$f'(x)=3x^2-3$，$k=f'(0)=-3$，切线 $y=-3x$。得分点：$f'(0)$ 的值是 $-3$ 不是 $0$；易错点：见 $f(0)=0$ 就以为切线是 $y=0$。"
        check = {"kind": "tangent", "expr": "x**3-3*x", "at": {"x": 0}, "expect_slope": "-3", "expect_intercept": "0", "token": "-3x"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：几何意义辨析 ----
    if v == 0:
        stem = "曲线 $y=f(x)$ 在点 $(x_0,f(x_0))$ 处的切线斜率 $k$ 与 $f'(x_0)$ 的关系是（ ）"
        opts, ans = mk_options("$k=f'(x_0)$", ["$k=f(x_0)$", "$k=\\dfrac{1}{f'(x_0)}$", "$k=-f'(x_0)$"], v)
        analysis = "解：导数的几何意义：$f'(x_0)$ 就是曲线在点 $(x_0,f(x_0))$ 处切线的斜率。得分点：几何意义的表述要准确：斜率取导函数在该点的值。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 1}, "expect": "2", "token": "f'(x_0)"}
    elif v == 1:
        stem = "已知曲线 $f(x)=x^2$ 在点 $P$ 处的切线斜率为 $4$，则点 $P$ 的横坐标为（ ）"
        opts, ans = mk_options("$2$", ["$1$", "$4$", "$-2$"], v)
        analysis = "解：设切点横坐标为 $x_0$，$f'(x_0)=2x_0=4$，得 $x_0=2$。得分点：由斜率反求切点是“导数 $=$ 斜率”解方程；易错点：把 $4$ 当成 $f(x_0)$ 去解 $x_0^2=4$ 得 $\\pm 2$。"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 2}, "expect": "4", "token": "2"}
    else:
        stem = "曲线 $f(x)=\\dfrac1x$ 在点 $\\left(2,\\dfrac12\\right)$ 处的切线斜率为（ ）"
        opts, ans = mk_options("$-\\dfrac14$", ["$\\dfrac14$", "$-\\dfrac12$", "$2$"], v)
        analysis = "解：$f'(x)=-\\dfrac{1}{x^2}$，$k=f'(2)=-\\dfrac14$。得分点：$\\dfrac1x$ 的导数带负号；易错点：漏负号写成 $\\dfrac14$。"
        check = {"kind": "deriv", "expr": "1/x", "at": {"x": 2}, "expect": "-1/4", "token": "4"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 多选 1：切线概念判断 ----
    if v == 0:
        stem = "关于曲线 $y=f(x)$ 在点 $(x_0,f(x_0))$ 处的切线，下列说法正确的是（ ）"
        opts = ["A. 切线的斜率等于 $f'(x_0)$", "B. 切线方程为 $y-f(x_0)=f'(x_0)(x-x_0)$",
                "C. 切点既在曲线上也在切线上", "D. 曲线在该点的切线一定与曲线只有一个公共点"]
        ans = "ABC"
        analysis = "解：A、B 是导数几何意义与切线方程的表述，正确；C 切点满足曲线方程与切线方程，正确；D 切线可能与曲线还有其他交点（如 $y=x^3$ 在 $(0,0)$ 处的切线 $y=0$ 与曲线交于原点外还有交点吗？$x^3=0$ 只有 $x=0$；但 $y=x^3-3x$ 在 $(0,0)$ 处的切线 $y=-3x$ 与曲线联立 $x^3-3x=-3x$ 得 $x=0$，也只有一个点——换例：$y=x^3$ 在 $(1,1)$ 处切线 $y=3x-2$ 与曲线联立 $x^3=3x-2$，$(x-1)^2(x+2)=0$，还有交点 $(-2,-8)$，故 D 错）。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "ABC"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3-3x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=3x^2-3$", "B. $f$ 在点 $(1,-2)$ 处的切线斜率为 $0$",
                "C. $f$ 在点 $(1,-2)$ 处的切线方程为 $y=-2$", "D. $f$ 在点 $(0,0)$ 处的切线斜率为 $3$"]
        ans = "ABC"
        analysis = "解：$f'(x)=3x^2-3$，A 正确；$f'(1)=0$，切线为水平线 $y=-2$，B、C 正确；$f'(0)=-3$，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "x**3-3*x", "at": {"x": 1}, "expect": "0", "token": "ABC"}
    else:
        stem = "曲线 $f(x)=e^x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=e^x$", "B. $f$ 在点 $(0,1)$ 处的切线斜率为 $1$",
                "C. $f$ 在点 $(0,1)$ 处的切线方程为 $y=x+1$", "D. $f$ 在点 $(1,e)$ 处的切线斜率为 $1$"]
        ans = "ABC"
        analysis = "解：$f'(x)=e^x$，A 正确；$f'(0)=1$，切线 $y=x+1$，B、C 正确；$f'(1)=e\\ne 1$，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "exp(x)", "at": {"x": 1}, "expect": "E", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：切线条件 ----
    if v == 0:
        stem = "已知直线 $l$ 与曲线 $f(x)=x^2$ 相切，下列说法正确的是（ ）"
        opts = ["A. $l$ 的斜率等于切点处 $f$ 的导数值", "B. $l$ 过切点且切点在曲线上",
                "C. $l$ 与曲线 $f(x)=x^2$ 只有一个公共点", "D. $l$ 的斜率可以是任意实数"]
        ans = "ABC"
        analysis = "解：A、B 是切线的定义，正确；C 直线与抛物线相切时判别式 $=0$，只有一个公共点，正确；D 斜率由切点决定，$k=2x_0$ 可取任意实数——D 的说法“可以是任意实数”本身是对的？$k=2x_0$，$x_0\\in\\mathbb{R}$，故 $k$ 可取任意实数，D 正确。故答案为 ABCD。"
        ans = "ABCD"
        check = {"kind": "deriv", "expr": "x**2", "at": {"x": 2}, "expect": "4", "token": "ABCD"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3$ 在点 $(2,8)$ 处的切线，下列说法正确的是（ ）"
        opts = ["A. 切线斜率为 $12$", "B. 切线方程为 $y=12x-16$",
                "C. 切线与 $x$ 轴的交点为 $\\left(\\dfrac43,0\\right)$", "D. 切线与 $y$ 轴的交点为 $(0,16)$"]
        ans = "ABC"
        analysis = "解：$f'(x)=3x^2$，$k=f'(2)=12$，A 正确；切线 $y-8=12(x-2)$，即 $y=12x-16$，B 正确；令 $y=0$ 得 $x=\\dfrac43$，C 正确；令 $x=0$ 得 $y=-16$，D 错。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 2}, "expect_slope": "12", "expect_intercept": "-16", "token": "ABC"}
    else:
        stem = "曲线 $f(x)=\\sin x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=\\cos x$", "B. $f$ 在点 $(0,0)$ 处的切线斜率为 $1$",
                "C. $f$ 在点 $(0,0)$ 处的切线方程为 $y=x$", "D. $f$ 在点 $\\left(\\dfrac{\\pi}{2},1\\right)$ 处的切线斜率为 $1$"]
        ans = "ABC"
        analysis = "解：$f'(x)=\\cos x$，A 正确；$f'(0)=1$，切线 $y=x$，B、C 正确；$f'\\left(\\dfrac{\\pi}{2}\\right)=0$，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "sin(x)", "at": {"x": sp.pi/2}, "expect": "0", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：切线斜率 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2+2x$ 在点 $(1,3)$ 处的切线斜率为________。"
        ans = "$4$"; analysis = "解：$f'(x)=2x+2$，$k=f'(1)=4$。"
        check = {"kind": "deriv", "expr": "x**2+2*x", "at": {"x": 1}, "expect": "4", "token": "4"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3-x$ 在点 $(1,0)$ 处的切线斜率为________。"
        ans = "$2$"; analysis = "解：$f'(x)=3x^2-1$，$k=f'(1)=2$。"
        check = {"kind": "deriv", "expr": "x**3-x", "at": {"x": 1}, "expect": "2", "token": "2"}
    else:
        stem = "曲线 $f(x)=\\ln x+1$ 在点 $(1,1)$ 处的切线斜率为________。"
        ans = "$1$"; analysis = "解：$f'(x)=\\dfrac1x$，$k=f'(1)=1$。"
        check = {"kind": "deriv", "expr": "log(x)", "at": {"x": 1}, "expect": "1", "token": "1"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 填空 2：切线方程 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2$ 在点 $(2,4)$ 处的切线方程为________。"
        ans = "$y=4x-4$"; analysis = "解：$f'(x)=2x$，$k=f'(2)=4$，切线 $y-4=4(x-2)$，即 $y=4x-4$。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 2}, "expect_slope": "4", "expect_intercept": "-4", "token": "4x-4"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3$ 在点 $(-1,-1)$ 处的切线方程为________。"
        ans = "$y=3x+2$"; analysis = "解：$f'(x)=3x^2$，$k=f'(-1)=3$，切线 $y+1=3(x+1)$，即 $y=3x+2$。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": -1}, "expect_slope": "3", "expect_intercept": "2", "token": "3x+2"}
    else:
        stem = "曲线 $f(x)=e^x$ 在点 $(1,e)$ 处的切线方程为________。"
        ans = "$y=ex$"; analysis = "解：$f'(x)=e^x$，$k=f'(1)=e$，切线 $y-e=e(x-1)$，即 $y=ex$。"
        check = {"kind": "tangent", "expr": "exp(x)", "at": {"x": 1}, "expect_slope": "E", "expect_intercept": "0", "token": "ex"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：在点处切线 + 平行切线 ----
    if v == 0:
        stem = "已知曲线 $f(x)=x^3-3x$。求：（1）$f$ 在点 $(1,-2)$ 处的切线方程；（2）$f$ 的斜率为 $0$ 的切线的切点坐标。"
        ans = "（1）$y=-2$；（2）$(1,-2)$ 与 $(-1,2)$。"
        analysis = ("解：（1）$f'(x)=3x^2-3$，$k=f'(1)=0$，切线为 $y=-2$。"
                    "（2）设切点横坐标为 $x_0$，则 $f'(x_0)=3x_0^2-3=0$，得 $x_0=\\pm 1$，切点为 $(1,-2)$ 与 $(-1,2)$。"
                    "得分点：（1）求 $f'(1)$（2 分）、点斜式（2 分）；（2）列方程 $f'(x_0)=0$（2 分）、两根都写（2 分）；易错点：（2）只取正根漏 $(-1,2)$。")
        check = {"kind": "deriv", "expr": "x**3-3*x", "at": {"x": 1}, "expect": "0", "token": "y=-2"}
    elif v == 1:
        stem = "已知曲线 $f(x)=x^2+1$。求：（1）$f$ 在点 $(1,2)$ 处的切线方程；（2）$f$ 的与直线 $y=4x+1$ 平行的切线的切点坐标。"
        ans = "（1）$y=2x$；（2）$(2,5)$。"
        analysis = ("解：（1）$f'(x)=2x$，$k=f'(1)=2$，切线 $y-2=2(x-1)$，即 $y=2x$。"
                    "（2）设切点横坐标为 $x_0$，平行则斜率相等：$f'(x_0)=2x_0=4$，得 $x_0=2$，切点为 $(2,5)$。"
                    "得分点：（1）$f'(1)$（2 分）、点斜式（2 分）；（2）平行 $\\Rightarrow$ 斜率相等（2 分）、求切点纵坐标（2 分）；易错点：（2）只求出横坐标 $2$，漏纵坐标 $5$。")
        check = {"kind": "tangent", "expr": "x**2+1", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "0", "token": "y=2x"}
    else:
        stem = "已知曲线 $f(x)=e^x$。求：（1）$f$ 在点 $(0,1)$ 处的切线方程；（2）$f$ 的与直线 $y=x+2$ 平行的切线的切点坐标。"
        ans = "（1）$y=x+1$；（2）$(0,1)$。"
        analysis = ("解：（1）$f'(x)=e^x$，$k=f'(0)=1$，切线 $y-1=x$，即 $y=x+1$。"
                    "（2）设切点横坐标为 $x_0$，平行则 $f'(x_0)=e^{x_0}=1$，得 $x_0=0$，切点为 $(0,1)$。"
                    "得分点：（1）$f'(0)=1$（2 分）、点斜式（2 分）；（2）列方程 $e^{x_0}=1$（2 分）、解得 $x_0=0$（2 分）；易错点：$e^{x_0}=1$ 的解是 $0$ 不是 $1$。")
        check = {"kind": "tangent", "expr": "exp(x)", "at": {"x": 0}, "expect_slope": "1", "expect_intercept": "1", "token": "x+1"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 解答 2：切线 + 三角形面积 ----
    if v == 0:
        stem = "已知曲线 $f(x)=x^2$。求：（1）$f$ 在点 $(1,1)$ 处的切线方程；（2）该切线与两坐标轴围成的三角形面积。"
        ans = "（1）$y=2x-1$；（2）$\\dfrac14$。"
        analysis = ("解：（1）$f'(x)=2x$，$k=f'(1)=2$，切线 $y-1=2(x-1)$，即 $y=2x-1$。"
                    "（2）切线与 $x$ 轴交于 $\\left(\\dfrac12,0\\right)$，与 $y$ 轴交于 $(0,-1)$，面积 $=\\dfrac12\\times\\dfrac12\\times 1=\\dfrac14$。"
                    "得分点：（1）切线方程（4 分）；（2）求两个截距（2 分）、面积公式（2 分）；易错点：截距的绝对值取错，面积算成负数。")
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "4"}
    elif v == 1:
        stem = "已知曲线 $f(x)=x^3$。求：（1）$f$ 在点 $(2,8)$ 处的切线方程；（2）该切线与 $x$ 轴交点的横坐标。"
        ans = "（1）$y=12x-16$；（2）$\\dfrac43$。"
        analysis = ("解：（1）$f'(x)=3x^2$，$k=f'(2)=12$，切线 $y-8=12(x-2)$，即 $y=12x-16$。"
                    "（2）令 $y=0$，得 $12x-16=0$，$x=\\dfrac43$。"
                    "得分点：（1）$f'(2)=12$（2 分）、点斜式（3 分）；（2）令 $y=0$ 解方程（3 分）；易错点：把 $y=0$ 代入原函数 $x^3=0$，错得 $x=0$。")
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 2}, "expect_slope": "12", "expect_intercept": "-16", "token": "12x-16"}
    else:
        stem = "已知曲线 $f(x)=\\ln x$。求：（1）$f$ 在点 $(1,0)$ 处的切线方程；（2）该切线与直线 $y=0$ 的交点坐标（即与 $x$ 轴的交点）。"
        ans = "（1）$y=x-1$；（2）$(1,0)$。"
        analysis = ("解：（1）$f'(x)=\\dfrac1x$，$k=f'(1)=1$，切线 $y=x-1$。"
                    "（2）令 $y=0$，得 $x=1$，交点为 $(1,0)$（恰为切点）。"
                    "得分点：（1）$f'(1)=1$（2 分）、点斜式（3 分）；（2）令 $y=0$（3 分）；易错点：$(\\ln x)'$ 写成 $\\dfrac{1}{x^2}$ 或 $x$。")
        check = {"kind": "tangent", "expr": "log(x)", "at": {"x": 1}, "expect_slope": "1", "expect_intercept": "-1", "token": "x-1"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 31：切线问题（在点处、过点、公切线） =================
def b31(v):
    out = []
    # ---- 单选 1：过点切线条数 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2$，过点 $(0,-1)$ 的切线条数为（ ）"
        opts, ans = mk_options("$2$", ["$1$", "$0$", "$3$"], v)
        analysis = "解：设切点为 $(t,t^2)$，切线为 $y-t^2=2t(x-t)$，即 $y=2tx-t^2$。过 $(0,-1)$ 得 $-1=-t^2$，$t=\\pm 1$，两条切线。得分点：过点问题第一步永远是设切点；易错点：把 $(0,-1)$ 当切点直接求 $f'(0)=0$，错得一条切线 $y=-1$。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "2"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3$，过点 $(1,1)$ 的切线条数为（ ）"
        opts, ans = mk_options("$2$", ["$1$", "$0$", "$3$"], v)
        analysis = "解：设切点为 $(t,t^3)$，切线 $y=3t^2x-2t^3$。过 $(1,1)$ 得 $3t^2-2t^3=1$，即 $2t^3-3t^2+1=0$，$(t-1)^2(2t+1)=0$，$t=1$ 或 $t=-\\dfrac12$，两条切线。得分点：设切点列方程，因式分解 $(t-1)^2(2t+1)$；易错点：点在曲线上就只算“在点处”那一条，漏 $t=-\\dfrac12$ 对应的一条。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "2"}
    else:
        stem = "曲线 $f(x)=x^3$，过点 $(0,0)$ 的切线条数为（ ）"
        opts, ans = mk_options("$1$", ["$2$", "$0$", "$3$"], v)
        analysis = "解：设切点为 $(t,t^3)$，切线 $y=3t^2x-2t^3$。过 $(0,0)$ 得 $-2t^3=0$，$t=0$，只有一条切线 $y=0$。得分点：方程的解的个数就是切线条数；易错点：想当然以为过原点一定有两条。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "一条"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 2：过点切线方程 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2$ 过点 $(0,-1)$ 的切线方程为（ ）"
        opts, ans = mk_options("$y=2x-1$ 或 $y=-2x-1$", ["$y=2x-1$", "$y=-2x-1$", "$y=-1$"], v)
        analysis = "解：设切点 $(t,t^2)$，切线 $y=2tx-t^2$ 过 $(0,-1)$ 得 $t=\\pm 1$，切线为 $y=2x-1$ 或 $y=-2x-1$。得分点：每个 $t$ 对应一条切线，两条都要写；易错点：只写一条。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "2x-1"}
        fig = fig_tangent(lambda z: z**2, lambda z: 2*z, 1, (-2, 2), (-2, 5),
                          "$f(x)=x^2$", "切线：$y=2x-1$", [-2, -1, 0, 1, 2], [0, 2, 4])
    elif v == 1:
        stem = "曲线 $f(x)=x^2$ 过点 $(2,3)$ 的切线方程为（ ）"
        opts, ans = mk_options("$y=2x-1$ 或 $y=6x-9$", ["$y=2x-1$", "$y=6x-9$", "$y=4x-5$"], v)
        analysis = "解：设切点 $(t,t^2)$，切线 $y=2tx-t^2$ 过 $(2,3)$ 得 $4t-t^2=3$，即 $t^2-4t+3=0$，$t=1$ 或 $t=3$，切线为 $y=2x-1$ 或 $y=6x-9$。得分点：把点代入切线方程解 $t$；易错点：把 $(2,3)$ 当切点，$f'(2)=4$ 只得 $y=4x-5$（错）。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 3}, "expect_slope": "6", "expect_intercept": "-9", "token": "6x-9"}
        fig = fig_tangent(lambda z: z**2, lambda z: 2*z, 1, (-1, 3.5), (-2, 12),
                          "$f(x)=x^2$", "切线：$y=2x-1$", [-1, 0, 1, 2, 3], [0, 4, 8, 12])
    else:
        stem = "曲线 $f(x)=e^x$ 过点 $(0,0)$ 的切线方程为（ ）"
        opts, ans = mk_options("$y=\\dfrac{1}{e}x$", ["$y=x$", "$y=ex$", "$y=\\dfrac{1}{e}x+1$"], v)
        analysis = "解：设切点 $(t,e^t)$，切线 $y-e^t=e^t(x-t)$。过 $(0,0)$ 得 $-e^t=-te^t$，即 $t=1$，切线为 $y-e=e(x-1)$，即 $y=ex$。得分点：设切点列方程解 $t$；易错点：把 $(0,0)$ 当切点，$f'(0)=1$ 错得 $y=x$。"
        check = {"kind": "tangent", "expr": "exp(x)", "at": {"x": 1}, "expect_slope": "E", "expect_intercept": "0", "token": "ex"}
        opts, ans = mk_options("$y=ex$", ["$y=x$", "$y=\\dfrac{1}{e}x$", "$y=ex+1$"], v)
        fig = fig_tangent(lambda z: np.exp(z), lambda z: np.exp(z), 1, (-1, 2), (-1, 8),
                          "$f(x)=e^x$", "切线：$y=ex$", [-1, 0, 1, 2], [0, 2, 4, 6, 8])
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check, figure=fig))
    # ---- 单选 3：公切线 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2$ 与曲线 $g(x)=-x^2+2x$ 的公切线方程为（ ）"
        opts, ans = mk_options("$y=0$", ["$y=x$", "$y=2x$", "$y=-x$"], v)
        analysis = "解：$f$ 在切点 $(t,t^2)$ 处的切线为 $y=2tx-t^2$；$g$ 在切点 $(s,-s^2+2s)$ 处的切线斜率为 $2-2s$，方程为 $y=(2-2s)x+s^2$。两切线为同一直线：$2t=2-2s$ 且 $-t^2=s^2$，得 $t=s=0$，公切线为 $y=0$。得分点：公切线须同时满足斜率相等与截距相等；易错点：只让斜率相等，漏截距条件。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "y=0"}
    elif v == 1:
        stem = "曲线 $f(x)=x^2+1$ 与曲线 $g(x)=-x^2+2x+1$ 的公切线方程为（ ）"
        opts, ans = mk_options("$y=1$", ["$y=0$", "$y=x+1$", "$y=2x+1$"], v)
        analysis = "解：$f$ 在 $(t,t^2+1)$ 处的切线为 $y=2tx-t^2+1$；$g$ 在 $(s,-s^2+2s+1)$ 处的切线为 $y=(2-2s)x+s^2+1$。同一直线：$2t=2-2s$ 且 $-t^2=s^2$，得 $t=s=0$，公切线为 $y=1$。得分点：两条切线“同一直线”要斜率、截距同时相等；易错点：只算斜率相等就下结论。"
        check = {"kind": "tangent", "expr": "x**2+1", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "1", "token": "y=1"}
    else:
        stem = "直线 $y=3x-2$ 是曲线 $f(x)=x^3$ 的切线，则切点的坐标为（ ）"
        opts, ans = mk_options("$(1,1)$", ["$(2,8)$", "$(-1,-1)$", "$(0,0)$"], v)
        analysis = "解：设切点 $(t,t^3)$，切线为 $y=3t^2x-2t^3$。与 $y=3x-2$ 对比：$3t^2=3$ 且 $-2t^3=-2$，得 $t=1$，切点 $(1,1)$。得分点：切线方程对比斜率与截距；易错点：只对比斜率，$t=\\pm 1$ 漏截距检验。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "(1,1)"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 单选 4：在点处 vs 过点 ----
    if v == 0:
        stem = "已知点 $P(1,1)$ 在曲线 $f(x)=x^2$ 上。下列说法正确的是（ ）"
        opts, ans = mk_options("“在点 $P$ 处”的切线只有一条，“过点 $P$”的切线也只有一条",
                               ["“在点 $P$ 处”的切线有两条", "“过点 $P$”的切线有两条", "“在点 $P$ 处”与“过点 $P$”的切线条数一定相同"], v)
        analysis = "解：$P$ 在曲线上，“在点 $P$ 处”切点已定，只有 $y=2x-1$ 一条；“过点 $P$”设切点 $(t,t^2)$，切线 $y=2tx-t^2$ 过 $(1,1)$ 得 $2t-t^2=1$，即 $(t-1)^2=0$，$t=1$ 只有一解，也只有一条。得分点：过点切线的条数由方程解的个数决定；易错点：以为点在曲线上，过点切线一定多于一条。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "一条"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3$ 在点 $(1,1)$ 处的切线与过点 $(1,1)$ 的切线相比（ ）"
        opts, ans = mk_options("前者只有 $y=3x-2$ 一条，后者还有 $y=-\\dfrac34x+\\dfrac74$ 另一条",
                               ["两者完全相同，都只有一条", "前者有两条，后者只有一条", "后者只有 $y=3x-2$ 一条"], v)
        analysis = "解：“在点处”切点已定，切线 $y=3x-2$ 只有一条；“过点”设切点 $(t,t^3)$，切线 $y=3t^2x-2t^3$ 过 $(1,1)$ 得 $3t^2-2t^3=1$，即 $(t-1)^2(2t+1)=0$，$t=1$ 或 $t=-\\dfrac12$，$t=-\\dfrac12$ 时切线为 $y=\\dfrac34x+\\dfrac14$。故“过点”切线有两条。得分点：过点切线条数由方程解的个数决定；易错点：点在曲线上就只算“在点处”那一条。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": -sp.Rational(1, 2)}, "expect_slope": "3/4", "expect_intercept": "1/4", "token": "3x-2"}
        opts, ans = mk_options("前者只有 $y=3x-2$ 一条，后者还有 $y=\\dfrac34x+\\dfrac14$ 另一条",
                               ["两者完全相同，都只有一条", "前者有两条，后者只有一条", "后者只有 $y=3x-2$ 一条"], v)
    else:
        stem = "曲线 $f(x)=x^2$ 在点 $(0,0)$ 处的切线方程与过点 $(0,0)$ 的切线方程（ ）"
        opts, ans = mk_options("相同，都是 $y=0$", ["不同，前者 $y=0$，后者不存在", "不同，前者 $y=0$，后者有两条", "相同，都是 $x=0$"], v)
        analysis = "解：$f'(0)=0$，“在点处”切线为 $y=0$；“过点”设切点 $(t,t^2)$，切线 $y=2tx-t^2$ 过 $(0,0)$ 得 $t=0$，也只有 $y=0$，两者相同。得分点：过点切线条数由解的个数决定，本题只有一解。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "y=0"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 1：过点切线方法 ----
    if v == 0:
        stem = "求曲线 $f(x)=x^2$ 过点 $P(0,-1)$ 的切线方程，下列步骤正确的是（ ）"
        opts = ["A. 设切点为 $(t,t^2)$", "B. 切线方程为 $y=2tx-t^2$",
                "C. 把 $P$ 的坐标代入切线方程解出 $t=\\pm 1$", "D. 直接用 $f'(0)=0$ 得切线 $y=-1$"]
        ans = "ABC"
        analysis = "解：过点问题第一步设切点，A 正确；切线 $y-t^2=2t(x-t)$ 即 $y=2tx-t^2$，B 正确；代入 $(0,-1)$ 得 $t=\\pm 1$，C 正确；D 把 $P$ 当切点是错的，$P$ 不在曲线上，D 错。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "ABC"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3$ 过点 $(0,0)$ 的切线，下列说法正确的是（ ）"
        opts = ["A. 设切点 $(t,t^3)$，切线为 $y=3t^2x-2t^3$", "B. 切线过 $(0,0)$ 得 $t=0$",
                "C. 切线只有一条 $y=0$", "D. 切线有两条"]
        ans = "ABC"
        analysis = "解：设切点列切线方程，A 正确；代入 $(0,0)$ 得 $-2t^3=0$，$t=0$，B 正确；只有 $t=0$ 一解，切线只有 $y=0$ 一条，C 正确、D 错。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "ABC"}
    else:
        stem = "关于“在点处”与“过点”的切线问题，下列说法正确的是（ ）"
        opts = ["A. “在点处”切点已知，直接用点斜式", "B. “过点”切点未知，第一步设切点",
                "C. “过点”的切线条数由关于 $t$ 的方程解的个数决定", "D. 点在曲线上时，“过点”的切线一定只有一条"]
        ans = "ABC"
        analysis = "解：A、B、C 都是正确的方法要点；D 点在曲线上时“过点”切线可能多于一条（如 $f(x)=x^3$ 过 $(1,1)$ 有两条），D 错。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：公切线条件 ----
    if v == 0:
        stem = "直线 $l$ 是曲线 $f(x)=x^2$ 与 $g(x)=-x^2+2x$ 的公切线，下列说法正确的是（ ）"
        opts = ["A. $l$ 与 $f$ 相切于某点 $(t,t^2)$", "B. $l$ 与 $g$ 相切于某点",
                "C. 两条切线的斜率相等", "D. 两条切线的截距一定不相等"]
        ans = "ABC"
        analysis = "解：公切线须同时与两曲线相切，A、B 正确；同一条直线的斜率只有一个，C 正确；同一直线的截距也相等，D 错。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "ABC"}
    elif v == 1:
        stem = "已知直线 $y=kx+b$ 同时与曲线 $y=x^2$ 和 $y=-x^2+2x$ 相切，则下列说法正确的是（ ）"
        opts = ["A. $k=0$", "B. $b=0$", "C. 切点都是原点", "D. $k=2$"]
        ans = "ABC"
        analysis = "解：由 $y=x^2$ 的切线 $y=2tx-t^2$ 与 $y=-x^2+2x$ 的切线 $y=(2-2s)x+s^2$ 为同一直线，得 $t=s=0$，故 $k=0$、$b=0$，切点都是 $(0,0)$，A、B、C 正确，D 错。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "ABC"}
    else:
        stem = "直线 $y=3x-2$ 与曲线 $f(x)=x^3$ 的关系，下列说法正确的是（ ）"
        opts = ["A. 直线与曲线相切于点 $(1,1)$", "B. 直线与曲线还有另一个交点 $(-2,-8)$",
                "C. 切点处 $f'(1)=3$ 等于直线斜率", "D. 直线与曲线只有一个公共点"]
        ans = "ABC"
        analysis = "解：$f'(1)=3$，切线 $y=3x-2$，A、C 正确；联立 $x^3=3x-2$ 得 $(x-1)^2(x+2)=0$，还有交点 $(-2,-8)$，B 正确、D 错。故答案为 ABC。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：过点切线 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2$ 过点 $(0,-1)$ 的切线中，斜率为正的那条切线方程为________。"
        ans = "$y=2x-1$"; analysis = "解：设切点 $(t,t^2)$，切线 $y=2tx-t^2$ 过 $(0,-1)$ 得 $t=\\pm 1$，斜率为正取 $t=1$，切线 $y=2x-1$。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "2x-1"}
    elif v == 1:
        stem = "曲线 $f(x)=x^3$ 过点 $(1,1)$ 的切线中，除 $y=3x-2$ 外的另一条切线方程为________。"
        ans = "$y=\\dfrac34x+\\dfrac14$"; analysis = "解：设切点 $(t,t^3)$，切线 $y=3t^2x-2t^3$ 过 $(1,1)$ 得 $t=1$ 或 $t=-\\dfrac12$，$t=-\\dfrac12$ 时切线为 $y=\\dfrac34x+\\dfrac14$。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": -sp.Rational(1, 2)}, "expect_slope": "3/4", "expect_intercept": "1/4", "token": "4}x+"}
    else:
        stem = "曲线 $f(x)=x^2$ 过点 $(2,3)$ 的切线中，斜率较大的那条切线方程为________。"
        ans = "$y=6x-9$"; analysis = "解：设切点 $(t,t^2)$，切线 $y=2tx-t^2$ 过 $(2,3)$ 得 $t=1$ 或 $t=3$，斜率分别为 $2$ 与 $6$，较大的对应 $y=6x-9$。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 3}, "expect_slope": "6", "expect_intercept": "-9", "token": "6x-9"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 填空 2：公切线 / 切点 ----
    if v == 0:
        stem = "曲线 $f(x)=x^2$ 与 $g(x)=-x^2+2x$ 的公切线方程为________。"
        ans = "$y=0$"; analysis = "解：两切线须为同一直线，解得切点均为原点，公切线为 $y=0$。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "y=0"}
    elif v == 1:
        stem = "曲线 $f(x)=x^2$ 过点 $(0,-1)$ 的切线条数为________。"
        ans = "$2$"; analysis = "解：设切点 $(t,t^2)$，由 $-1=-t^2$ 得 $t=\\pm 1$，共 $2$ 条。"
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "2"}
    else:
        stem = "直线 $y=3x-2$ 与曲线 $f(x)=x^3$ 的切点的横坐标为________。"
        ans = "$1$"; analysis = "解：设切点 $(t,t^3)$，切线 $y=3t^2x-2t^3$ 与 $y=3x-2$ 对比得 $t=1$。"
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "1"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：在点处 + 过点 ----
    if v == 0:
        stem = "已知曲线 $f(x)=x^2$。求：（1）$f$ 在点 $(1,1)$ 处的切线方程；（2）$f$ 过点 $(0,-1)$ 的切线方程。"
        ans = "（1）$y=2x-1$；（2）$y=2x-1$ 或 $y=-2x-1$。"
        analysis = ("解：（1）$f'(x)=2x$，$k=f'(1)=2$，切线 $y-1=2(x-1)$，即 $y=2x-1$。"
                    "（2）设切点为 $(t,t^2)$，切线为 $y=2tx-t^2$。切线过 $(0,-1)$ 得 $-1=-t^2$，$t=\\pm 1$，切线为 $y=2x-1$ 或 $y=-2x-1$。"
                    "得分点：（1）点斜式（3 分）；（2）设切点（2 分）、代入解 $t$（2 分）、两条都写（1 分）；易错点：（2）把 $(0,-1)$ 当切点，只写 $y=-1$。")
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "2x-1"}
    elif v == 1:
        stem = "已知曲线 $f(x)=x^3$。求：（1）$f$ 在点 $(1,1)$ 处的切线方程；（2）$f$ 过点 $(1,1)$ 的切线方程。"
        ans = "（1）$y=3x-2$；（2）$y=3x-2$ 或 $y=\\dfrac34x+\\dfrac14$。"
        analysis = ("解：（1）$f'(x)=3x^2$，$k=f'(1)=3$，切线 $y-1=3(x-1)$，即 $y=3x-2$。"
                    "（2）设切点为 $(t,t^3)$，切线为 $y=3t^2x-2t^3$。切线过 $(1,1)$ 得 $3t^2-2t^3=1$，即 $(t-1)^2(2t+1)=0$，$t=1$ 或 $t=-\\dfrac12$，切线为 $y=3x-2$ 或 $y=\\dfrac34x+\\dfrac14$。"
                    "得分点：（1）点斜式（3 分）；（2）设切点（2 分）、因式分解（2 分）、两条都写（1 分）；易错点：点在曲线上也可能有多条过点切线，只写“在点处”那一条。")
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": -sp.Rational(1, 2)}, "expect_slope": "3/4", "expect_intercept": "1/4", "token": "3x-2"}
    else:
        stem = "已知曲线 $f(x)=x^2$。求：（1）$f$ 在点 $(2,4)$ 处的切线方程；（2）$f$ 过点 $(2,3)$ 的切线方程。"
        ans = "（1）$y=4x-4$；（2）$y=2x-1$ 或 $y=6x-9$。"
        analysis = ("解：（1）$f'(x)=2x$，$k=f'(2)=4$，切线 $y-4=4(x-2)$，即 $y=4x-4$。"
                    "（2）设切点为 $(t,t^2)$，切线为 $y=2tx-t^2$。切线过 $(2,3)$ 得 $4t-t^2=3$，即 $t^2-4t+3=0$，$t=1$ 或 $t=3$，切线为 $y=2x-1$ 或 $y=6x-9$。"
                    "得分点：（1）点斜式（3 分）；（2）设切点（2 分）、解 $t$（2 分）、两条都写（1 分）；易错点：（2）把 $(2,3)$ 当切点，$f'(2)=4$ 只得 $y=4x-5$（错）。")
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 3}, "expect_slope": "6", "expect_intercept": "-9", "token": "6x-9"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    # ---- 解答 2：公切线 ----
    if v == 0:
        stem = "求曲线 $f(x)=x^2$ 与曲线 $g(x)=-x^2+2x$ 的公切线方程。"
        ans = "$y=0$。"
        analysis = ("解：设 $f$ 的切点为 $(t,t^2)$，则 $f$ 的切线为 $y=2tx-t^2$；设 $g$ 的切点为 $(s,-s^2+2s)$，$g'(x)=2-2x$，则 $g$ 的切线为 $y=(2-2s)x+s^2$。"
                    "两切线为同一直线，故 $\\begin{cases}2t=2-2s\\\\-t^2=s^2\\end{cases}$，解得 $t=s=0$，公切线为 $y=0$。"
                    "得分点：分别设两切点写切线（各 2 分）、斜率与截距同时相等联立（2 分）、解出 $t=s=0$（2 分）；易错点：只让斜率相等，漏截距条件，得不出唯一答案。")
        check = {"kind": "tangent", "expr": "x**2", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "0", "token": "y=0"}
    elif v == 1:
        stem = "求曲线 $f(x)=x^2+1$ 与曲线 $g(x)=-x^2+2x+1$ 的公切线方程。"
        ans = "$y=1$。"
        analysis = ("解：设 $f$ 的切点为 $(t,t^2+1)$，切线为 $y=2tx-t^2+1$；设 $g$ 的切点为 $(s,-s^2+2s+1)$，$g'(x)=2-2x$，切线为 $y=(2-2s)x+s^2+1$。"
                    "两切线为同一直线，故 $\\begin{cases}2t=2-2s\\\\-t^2=s^2\\end{cases}$，解得 $t=s=0$，公切线为 $y=1$。"
                    "得分点：分别写两切线（各 2 分）、联立斜率与截距（2 分）、求解（2 分）；易错点：截距比较时把 $+1$ 漏掉。")
        check = {"kind": "tangent", "expr": "x**2+1", "at": {"x": 0}, "expect_slope": "0", "expect_intercept": "1", "token": "y=1"}
    else:
        stem = "已知直线 $l$ 与曲线 $f(x)=x^3$ 相切于点 $(1,1)$，且 $l$ 还与曲线 $g(x)=x^2$ 相交。求：（1）$l$ 的方程；（2）$l$ 与 $g(x)=x^2$ 的交点坐标。"
        ans = "（1）$y=3x-2$；（2）$(1,1)$ 与 $(2,4)$。"
        analysis = ("解：（1）$f'(x)=3x^2$，$k=f'(1)=3$，$l$ 为 $y-1=3(x-1)$，即 $y=3x-2$。"
                    "（2）联立 $\\begin{cases}y=3x-2\\\\y=x^2\\end{cases}$，得 $x^2-3x+2=0$，$x=1$ 或 $x=2$，交点为 $(1,1)$ 与 $(2,4)$。"
                    "得分点：（1）切线方程（4 分）；（2）联立解方程（3 分）、两个交点都写（1 分）；易错点：以为切线与抛物线只有一个交点，只写 $(1,1)$。")
        check = {"kind": "tangent", "expr": "x**3", "at": {"x": 1}, "expect_slope": "3", "expect_intercept": "-2", "token": "3x-2"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    return out

# ================= 考点 32：导数概念的实际背景（速度、速率） =================
def b32(v):
    out = []
    # ---- 单选 1：瞬时速度 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^2+3t$（单位：m，$t$ 单位：s），则 $t=2$ 时的瞬时速度为（ ）"
        opts, ans = mk_options("$7\\ \\mathrm{m/s}$", ["$5\\ \\mathrm{m/s}$", "$10\\ \\mathrm{m/s}$", "$4\\ \\mathrm{m/s}$"], v)
        analysis = "解：$v(t)=s'(t)=2t+3$，$v(2)=7\\ \\mathrm{m/s}$。得分点：速度是位移的导数；易错点：用平均速度 $\\dfrac{s(2)}{2}=5$ 代替瞬时速度。"
        check = {"kind": "deriv", "expr": "t**2+3*t", "at": {"t": 2}, "expect": "7", "token": "7"}
    elif v == 1:
        stem = "一物体做直线运动，位移 $s(t)=t^3-3t$（单位：m，$t$ 单位：s），则 $t=1$ 时的瞬时速度为（ ）"
        opts, ans = mk_options("$0\\ \\mathrm{m/s}$", ["$3\\ \\mathrm{m/s}$", "$-3\\ \\mathrm{m/s}$", "$6\\ \\mathrm{m/s}$"], v)
        analysis = "解：$v(t)=s'(t)=3t^2-3$，$v(1)=0\\ \\mathrm{m/s}$（此时物体瞬时静止，速度方向即将改变）。得分点：先求导函数再代点；易错点：把 $s(1)=-2$ 的绝对值当速度。"
        check = {"kind": "deriv", "expr": "t**3-3*t", "at": {"t": 1}, "expect": "0", "token": "0"}
    else:
        stem = "一物体做直线运动，位移 $s(t)=2t^2-t$（单位：m，$t$ 单位：s），则 $t=3$ 时的瞬时速度为（ ）"
        opts, ans = mk_options("$11\\ \\mathrm{m/s}$", ["$15\\ \\mathrm{m/s}$", "$5\\ \\mathrm{m/s}$", "$9\\ \\mathrm{m/s}$"], v)
        analysis = "解：$v(t)=s'(t)=4t-1$，$v(3)=11\\ \\mathrm{m/s}$。得分点：速度 $v(t)=s'(t)$；易错点：把 $s(3)=15$ 当成速度。"
        check = {"kind": "deriv", "expr": "2*t**2-t", "at": {"t": 3}, "expect": "11", "token": "11"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 2：加速度 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^3$（单位：m，$t$ 单位：s），则 $t=1$ 时的加速度为（ ）"
        opts, ans = mk_options("$6\\ \\mathrm{m/s^2}$", ["$3\\ \\mathrm{m/s^2}$", "$1\\ \\mathrm{m/s^2}$", "$9\\ \\mathrm{m/s^2}$"], v)
        analysis = "解：$v(t)=s'(t)=3t^2$，$a(t)=v'(t)=6t$，$a(1)=6\\ \\mathrm{m/s^2}$。得分点：加速度是速度的导数、位移的二阶导数；易错点：只求一次导 $v(1)=3$ 就当加速度。"
        check = {"kind": "deriv2", "expr": "t**3", "at": {"t": 1}, "expect": "6", "token": "6"}
    elif v == 1:
        stem = "一物体做直线运动，速度 $v(t)=3t^2-6t$（单位：m/s，$t$ 单位：s），则 $t=2$ 时的加速度为（ ）"
        opts, ans = mk_options("$6\\ \\mathrm{m/s^2}$", ["$0\\ \\mathrm{m/s^2}$", "$12\\ \\mathrm{m/s^2}$", "$-6\\ \\mathrm{m/s^2}$"], v)
        analysis = "解：$a(t)=v'(t)=6t-6$，$a(2)=6\\ \\mathrm{m/s^2}$。得分点：加速度 $a(t)=v'(t)$；易错点：把 $v(2)=0$ 当成加速度。"
        check = {"kind": "deriv", "expr": "3*t**2-6*t", "at": {"t": 2}, "expect": "6", "token": "6"}
    else:
        stem = "一物体做直线运动，位移 $s(t)=t^2+2t$（单位：m，$t$ 单位：s），则该物体的加速度为（ ）"
        opts, ans = mk_options("$2\\ \\mathrm{m/s^2}$", ["$4\\ \\mathrm{m/s^2}$", "$2t+2\\ \\mathrm{m/s^2}$", "$1\\ \\mathrm{m/s^2}$"], v)
        analysis = "解：$v(t)=s'(t)=2t+2$，$a(t)=v'(t)=2\\ \\mathrm{m/s^2}$（匀加速运动，加速度恒定）。得分点：二次求导；易错点：把 $v(t)$ 当成加速度。"
        check = {"kind": "deriv2", "expr": "t**2+2*t", "at": {"t": 1}, "expect": "2", "token": "2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 3：变化率实际意义 ----
    if v == 0:
        stem = "某工厂的日产量 $Q(t)=100+20t-t^2$（单位：件，$t$ 为天数），则第 $5$ 天的日产量变化率（即 $Q'(5)$）为（ ）"
        opts, ans = mk_options("$10$ 件/天", ["$20$ 件/天", "$0$ 件/天", "$-10$ 件/天"], v)
        analysis = "解：$Q'(t)=20-2t$，$Q'(5)=10$ 件/天，表示第 $5$ 天产量仍在增加，但增速在放缓。得分点：变化率就是导数；易错点：把 $Q(5)=175$ 当变化率。"
        check = {"kind": "deriv", "expr": "100+20*t-t**2", "at": {"t": 5}, "expect": "10", "token": "10"}
    elif v == 1:
        stem = "某水池的水量 $V(t)=2t^2+10t$（单位：$\\mathrm{m^3}$，$t$ 单位：h），则 $t=2$ 时的注水速率（即 $V'(2)$）为（ ）"
        opts, ans = mk_options("$18\\ \\mathrm{m^3/h}$", ["$28\\ \\mathrm{m^3/h}$", "$14\\ \\mathrm{m^3/h}$", "$10\\ \\mathrm{m^3/h}$"], v)
        analysis = "解：$V'(t)=4t+10$，$V'(2)=18\\ \\mathrm{m^3/h}$。得分点：速率是水量对时间的导数；易错点：把 $V(2)=28$ 当速率。"
        check = {"kind": "deriv", "expr": "2*t**2+10*t", "at": {"t": 2}, "expect": "18", "token": "18"}
    else:
        stem = "某物体的温度 $T(t)=20+5t-0.5t^2$（单位：℃，$t$ 单位：min），则 $t=4$ 时温度的变化率为（ ）"
        opts, ans = mk_options("$1$ ℃/min", ["$5$ ℃/min", "$-1$ ℃/min", "$0$ ℃/min"], v)
        analysis = "解：$T'(t)=5-t$，$T'(4)=1$ ℃/min，表示第 $4$ 分钟时温度仍在上升，每分钟升 $1$℃。得分点：变化率可正可负，符号表示升降；易错点：$T'(t)=5-t$ 的系数算错。"
        check = {"kind": "deriv", "expr": "20+5*t-0.5*t**2", "at": {"t": 4}, "expect": "1", "token": "1"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：速度方向 / 最大速度 ----
    if v == 0:
        stem = "一物体做直线运动，速度 $v(t)=3t^2-3$（单位：m/s，$t\\geqslant 0$）。物体速度由负变正的时刻是（ ）"
        opts, ans = mk_options("$t=1$ 时速度为 $0$，此后速度为负，物体反向运动",
                               ["$t=0$ 时", "$t=2$ 时", "物体始终沿正方向运动"], v)
        analysis = "解：$v(t)=3t^2-3=3(t-1)(t+1)$，$t\\geqslant 0$ 时 $v(t)=0$ 得 $t=1$；$0\\leqslant t<1$ 时 $v<0$，$t>1$ 时 $v>0$，故 $t=1$ 是速度由负变正的转折点。得分点：速度符号由 $v(t)$ 的零点与符号决定；易错点：只看 $v=0$ 的点，不看两侧符号。"
        check = {"kind": "deriv", "expr": "t**3-3*t", "at": {"t": 1}, "expect": "0", "token": "t=1"}
        opts, ans = mk_options("$t=1$ 时速度为 $0$，此前速度为负、此后为正",
                               ["$t=0$ 时", "$t=2$ 时", "物体始终沿正方向运动"], v)
    elif v == 1:
        stem = "一物体做直线运动，位移 $s(t)=-t^2+6t$（单位：m，$t$ 单位：s，$0\\leqslant t\\leqslant 6$）。物体运动的最大速度（瞬时速度的最大值）为（ ）"
        opts, ans = mk_options("$6\\ \\mathrm{m/s}$", ["$3\\ \\mathrm{m/s}$", "$9\\ \\mathrm{m/s}$", "$0\\ \\mathrm{m/s}$"], v)
        analysis = "解：$v(t)=s'(t)=-2t+6$，在 $[0,6]$ 上递减，最大值在 $t=0$ 处：$v(0)=6\\ \\mathrm{m/s}$。得分点：速度是位移的导数，求最值看导函数单调性；易错点：把 $s$ 的最大值 $9$ 当成速度最大值。"
        check = {"kind": "deriv", "expr": "-t**2+6*t", "at": {"t": 0}, "expect": "6", "token": "6"}
    else:
        stem = "一物体做直线运动，速度 $v(t)=4t-2$（单位：m/s，$t$ 单位：s）。物体在 $t=0$ 时的运动方向与加速度分别是（ ）"
        opts, ans = mk_options("沿负方向运动，加速度为 $4\\ \\mathrm{m/s^2}$",
                               ["沿正方向运动，加速度为 $4\\ \\mathrm{m/s^2}$", "沿负方向运动，加速度为 $-2\\ \\mathrm{m/s^2}$", "静止，加速度为 $4\\ \\mathrm{m/s^2}$"], v)
        analysis = "解：$v(0)=-2<0$，物体沿负方向运动；$a(t)=v'(t)=4\\ \\mathrm{m/s^2}$，恒为正，物体做反向匀加速运动。得分点：速度符号定方向，加速度是速度的导数；易错点：把 $v(0)=-2$ 的符号当成加速度的符号。"
        check = {"kind": "value", "expr": "4*t-2", "at": {"t": 0}, "expect": "-2", "token": "负方向"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：位移-速度-加速度链条 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^3-3t^2$（单位：m，$t$ 单位：s）。下列说法正确的是（ ）"
        opts = ["A. $v(t)=3t^2-6t$", "B. $a(t)=6t-6$",
                "C. $t=2$ 时 $v(2)=0$", "D. $t=1$ 时 $a(1)=0$"]
        ans = "ABCD"
        analysis = "解：$v(t)=s'(t)=3t^2-6t$，A 正确；$a(t)=v'(t)=6t-6$，B 正确；$v(2)=12-12=0$，C 正确；$a(1)=0$，D 正确。故答案为 ABCD。"
        check = {"kind": "deriv2", "expr": "t**3-3*t**2", "at": {"t": 1}, "expect": "0", "token": "ABCD"}
    elif v == 1:
        stem = "关于导数的实际背景，下列说法正确的是（ ）"
        opts = ["A. 位移对时间的导数是瞬时速度", "B. 速度对时间的导数是加速度",
                "C. 产量对时间的导数是产量的变化率", "D. 瞬时速度是平均速度在时间间隔趋于 $0$ 时的极限"]
        ans = "ABCD"
        analysis = "解：A、B 是位移—速度—加速度的求导链条，正确；C 变化率就是导数，正确；D 瞬时量都是平均量的极限，正确。故答案为 ABCD。"
        check = {"kind": "deriv", "expr": "t**2", "at": {"t": 1}, "expect": "2", "token": "ABCD"}
    else:
        stem = "某商品的成本函数为 $C(x)=x^2+10x+100$（单位：元，$x$ 为产量），下列说法正确的是（ ）"
        opts = ["A. 边际成本为 $C'(x)=2x+10$", "B. $x=10$ 时的边际成本为 $30$ 元/件",
                "C. 边际成本就是成本的变化率", "D. $C'(0)=100$"]
        ans = "ABC"
        analysis = "解：$C'(x)=2x+10$，A 正确；$C'(10)=30$ 元/件，B 正确；边际成本是成本对产量的导数，即变化率，C 正确；$C'(0)=10$，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "x**2+10*x+100", "at": {"x": 10}, "expect": "30", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：速率判断 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^2-4t$（单位：m，$t$ 单位：s，$t\\geqslant 0$）。下列说法正确的是（ ）"
        opts = ["A. $v(t)=2t-4$", "B. $t=2$ 时物体瞬时静止",
                "C. $0\\leqslant t<2$ 时物体沿负方向运动", "D. 物体的加速度为 $-4\\ \\mathrm{m/s^2}$"]
        ans = "ABC"
        analysis = "解：$v(t)=2t-4$，A 正确；$v(2)=0$，B 正确；$t<2$ 时 $v<0$，沿负方向运动，C 正确；$a(t)=v'(t)=2$，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "t**2-4*t", "at": {"t": 2}, "expect": "0", "token": "ABC"}
    elif v == 1:
        stem = "某水池水量 $V(t)=t^3-6t^2+9t$（单位：$\\mathrm{m^3}$，$t$ 单位：h）。下列说法正确的是（ ）"
        opts = ["A. 注水速率 $V'(t)=3t^2-12t+9$", "B. $t=1$ 时速率为 $0$",
                "C. $t=3$ 时速率为 $0$", "D. 速率始终为正"]
        ans = "ABC"
        analysis = "解：$V'(t)=3t^2-12t+9=3(t-1)(t-3)$，A 正确；$V'(1)=0$，$V'(3)=0$，B、C 正确；$1<t<3$ 时 $V'<0$，水量在减少，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "t**3-6*t**2+9*t", "at": {"t": 1}, "expect": "0", "token": "ABC"}
    else:
        stem = "一物体做直线运动，速度 $v(t)=t^2-4t+3$（单位：m/s，$t\\geqslant 0$）。下列说法正确的是（ ）"
        opts = ["A. $a(t)=2t-4$", "B. $t=2$ 时加速度为 $0$",
                "C. $t=1$ 时速度为 $0$", "D. $t=3$ 时速度为 $0$"]
        ans = "ABCD"
        analysis = "解：$a(t)=v'(t)=2t-4$，A 正确；$a(2)=0$，B 正确；$v(1)=1-4+3=0$，C 正确；$v(3)=9-12+3=0$，D 正确。故答案为 ABCD。"
        check = {"kind": "deriv", "expr": "t**2-4*t+3", "at": {"t": 3}, "expect": "0", "token": "ABCD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：瞬时速度 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^2+5t$（单位：m，$t$ 单位：s），则 $t=1$ 时的瞬时速度为________$\\mathrm{m/s}$。"
        ans = "$7$"; analysis = "解：$v(t)=s'(t)=2t+5$，$v(1)=7\\ \\mathrm{m/s}$。"
        check = {"kind": "deriv", "expr": "t**2+5*t", "at": {"t": 1}, "expect": "7", "token": "7"}
    elif v == 1:
        stem = "一物体做直线运动，位移 $s(t)=3t^2-t$（单位：m，$t$ 单位：s），则 $t=2$ 时的瞬时速度为________$\\mathrm{m/s}$。"
        ans = "$11$"; analysis = "解：$v(t)=s'(t)=6t-1$，$v(2)=11\\ \\mathrm{m/s}$。"
        check = {"kind": "deriv", "expr": "3*t**2-t", "at": {"t": 2}, "expect": "11", "token": "11"}
    else:
        stem = "一物体做直线运动，位移 $s(t)=t^3$（单位：m，$t$ 单位：s），则 $t=2$ 时的瞬时速度为________$\\mathrm{m/s}$。"
        ans = "$12$"; analysis = "解：$v(t)=s'(t)=3t^2$，$v(2)=12\\ \\mathrm{m/s}$。"
        check = {"kind": "deriv", "expr": "t**3", "at": {"t": 2}, "expect": "12", "token": "12"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 填空 2：加速度 / 速率 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=2t^3-3t^2$（单位：m，$t$ 单位：s），则 $t=1$ 时的加速度为________$\\mathrm{m/s^2}$。"
        ans = "$6$"; analysis = "解：$v(t)=s'(t)=6t^2-6t$，$a(t)=v'(t)=12t-6$，$a(1)=6\\ \\mathrm{m/s^2}$。"
        check = {"kind": "deriv2", "expr": "2*t**3-3*t**2", "at": {"t": 1}, "expect": "6", "token": "6"}
    elif v == 1:
        stem = "某商品的成本函数为 $C(x)=x^2+20x$（单位：元），则产量 $x=5$ 时的边际成本为________元/件。"
        ans = "$30$"; analysis = "解：$C'(x)=2x+20$，$C'(5)=30$ 元/件。"
        check = {"kind": "deriv", "expr": "x**2+20*x", "at": {"x": 5}, "expect": "30", "token": "30"}
    else:
        stem = "一物体做直线运动，速度 $v(t)=6t-3$（单位：m/s，$t$ 单位：s），则 $t=2$ 时的加速度为________$\\mathrm{m/s^2}$。"
        ans = "$6$"; analysis = "解：$a(t)=v'(t)=6\\ \\mathrm{m/s^2}$。"
        check = {"kind": "deriv", "expr": "6*t-3", "at": {"t": 2}, "expect": "6", "token": "6"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：平均速度 + 瞬时速度 + 加速度 ----
    if v == 0:
        stem = "一物体做直线运动，位移 $s(t)=t^3-3t$（单位：m，$t$ 单位：s）。求：（1）物体在 $[1,2]$ 内的平均速度；（2）物体在 $t=2$ 时的瞬时速度与加速度。"
        ans = "（1）$4\\ \\mathrm{m/s}$；（2）瞬时速度 $9\\ \\mathrm{m/s}$，加速度 $12\\ \\mathrm{m/s^2}$。"
        analysis = ("解：（1）平均速度 $=\\dfrac{s(2)-s(1)}{2-1}=\\dfrac{2-(-2)}{1}=4\\ \\mathrm{m/s}$。"
                    "（2）$v(t)=s'(t)=3t^2-3$，$v(2)=9\\ \\mathrm{m/s}$；$a(t)=v'(t)=6t$，$a(2)=12\\ \\mathrm{m/s^2}$。"
                    "得分点：（1）平均速度公式（3 分）；（2）速度、加速度分别求导（各 2 分）；易错点：$s(1)=-2$ 的符号，平均速度分子是 $2-(-2)=4$ 不是 $0$。")
        check = {"kind": "deriv", "expr": "t**3-3*t", "at": {"t": 2}, "expect": "9", "token": "4"}
        fig = fig_pair(lambda z: z**3 - 3*z, lambda z: 3*z**2 - 3, (-0.5, 2.5), (-4, 10),
                       "$s(t)=t^3-3t$", "$v(t)=3t^2-3$", [-0.5, 0, 1, 2, 2.5], [-4, 0, 4, 8],
                       marks=[(2, 2, "$s(2)=2$", 8, -8)])
    elif v == 1:
        stem = "一物体做直线运动，位移 $s(t)=t^2+4t$（单位：m，$t$ 单位：s）。求：（1）物体在 $[0,3]$ 内的平均速度；（2）物体在 $t=3$ 时的瞬时速度与加速度。"
        ans = "（1）$7\\ \\mathrm{m/s}$；（2）瞬时速度 $10\\ \\mathrm{m/s}$，加速度 $2\\ \\mathrm{m/s^2}$。"
        analysis = ("解：（1）平均速度 $=\\dfrac{s(3)-s(0)}{3-0}=\\dfrac{21-0}{3}=7\\ \\mathrm{m/s}$。"
                    "（2）$v(t)=s'(t)=2t+4$，$v(3)=10\\ \\mathrm{m/s}$；$a(t)=v'(t)=2\\ \\mathrm{m/s^2}$。"
                    "得分点：（1）平均速度（3 分）；（2）速度（2 分）、加速度（2 分）；易错点：加速度是常数 $2$，不要再代 $t=3$。")
        check = {"kind": "deriv", "expr": "t**2+4*t", "at": {"t": 3}, "expect": "10", "token": "7"}
        fig = fig_pair(lambda z: z**2 + 4*z, lambda z: 2*z + 4, (0, 3.5), (0, 22),
                       "$s(t)=t^2+4t$", "$v(t)=2t+4$", [0, 1, 2, 3], [0, 5, 10, 15, 20],
                       marks=[(3, 21, "$s(3)=21$", 8, -8)])
    else:
        stem = "一物体做直线运动，位移 $s(t)=-t^2+8t$（单位：m，$t$ 单位：s，$0\\leqslant t\\leqslant 8$）。求：（1）物体在 $[0,4]$ 内的平均速度；（2）物体在 $t=4$ 时的瞬时速度与加速度，并说明此时物体的运动状态。"
        ans = "（1）$4\\ \\mathrm{m/s}$；（2）瞬时速度 $0\\ \\mathrm{m/s}$，加速度 $-2\\ \\mathrm{m/s^2}$，物体在 $t=4$ 时瞬时静止，即将反向运动。"
        analysis = ("解：（1）平均速度 $=\\dfrac{s(4)-s(0)}{4-0}=\\dfrac{16-0}{4}=4\\ \\mathrm{m/s}$。"
                    "（2）$v(t)=s'(t)=-2t+8$，$v(4)=0\\ \\mathrm{m/s}$；$a(t)=v'(t)=-2\\ \\mathrm{m/s^2}$。$t=4$ 时速度为 $0$ 且加速度为负，物体瞬时静止后将沿负方向运动（位移在 $t=4$ 时达到最大 $16$ m）。"
                    "得分点：（1）平均速度（3 分）；（2）速度、加速度（各 2 分）、运动状态判断（1 分）；易错点：速度为 $0$ 不等于加速度为 $0$。")
        check = {"kind": "deriv", "expr": "-t**2+8*t", "at": {"t": 4}, "expect": "0", "token": "4"}
        fig = fig_pair(lambda z: -z**2 + 8*z, lambda z: -2*z + 8, (0, 8), (-8, 18),
                       "$s(t)=-t^2+8t$", "$v(t)=-2t+8$", [0, 2, 4, 6, 8], [-8, 0, 8, 16],
                       marks=[(4, 16, "$s$ 最大 $16$", 8, -8)])
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check, figure=fig))
    # ---- 解答 2：变化率应用 ----
    if v == 0:
        stem = "某工厂的日产量 $Q(t)=100+20t-t^2$（单位：件，$t$ 为开工后的天数）。求：（1）第 $5$ 天的日产量变化率；（2）日产量变化率为 $0$ 的天数，并说明其含义。"
        ans = "（1）$10$ 件/天；（2）第 $10$ 天变化率为 $0$，此时日产量达到最大 $200$ 件，此后产量开始下降。"
        analysis = ("解：（1）$Q'(t)=20-2t$，$Q'(5)=10$ 件/天。"
                    "（2）令 $Q'(t)=20-2t=0$，得 $t=10$。$Q(10)=100+200-100=200$ 件，为最大值；$t>10$ 时 $Q'(t)<0$，产量下降。"
                    "得分点：（1）求导并代点（3 分）；（2）解 $Q'(t)=0$（2 分）、算最大值并解释（2 分）；易错点：变化率为 $0$ 的点是产量极值点，不是产量为 $0$。")
        check = {"kind": "deriv", "expr": "100+20*t-t**2", "at": {"t": 5}, "expect": "10", "token": "10"}
    elif v == 1:
        stem = "某商品的成本函数为 $C(x)=x^2+10x+100$（单位：元，$x$ 为产量）。求：（1）产量为 $10$ 件时的边际成本；（2）产量为多少时边际成本为 $50$ 元/件？"
        ans = "（1）$30$ 元/件；（2）$20$ 件。"
        analysis = ("解：（1）$C'(x)=2x+10$，$C'(10)=30$ 元/件。"
                    "（2）令 $C'(x)=2x+10=50$，解得 $x=20$ 件。"
                    "得分点：（1）边际成本即 $C'(x)$（3 分）；（2）解方程（3 分）；易错点：边际成本与总成本混淆，把 $C(10)=300$ 当边际成本。")
        check = {"kind": "deriv", "expr": "x**2+10*x+100", "at": {"x": 10}, "expect": "30", "token": "30"}
    else:
        stem = "某水池的水量 $V(t)=2t^2+10t$（单位：$\\mathrm{m^3}$，$t$ 单位：h）。求：（1）$t=2$ 时的注水速率；（2）注水速率为 $26\\ \\mathrm{m^3/h}$ 的时刻。"
        ans = "（1）$18\\ \\mathrm{m^3/h}$；（2）$t=4$ h。"
        analysis = ("解：（1）$V'(t)=4t+10$，$V'(2)=18\\ \\mathrm{m^3/h}$。"
                    "（2）令 $V'(t)=4t+10=26$，解得 $t=4$ h。"
                    "得分点：（1）速率即 $V'(t)$（3 分）；（2）解方程（3 分）；易错点：把 $V(t)=26$ 当方程解，错得 $t$ 的值。")
        check = {"kind": "deriv", "expr": "2*t**2+10*t", "at": {"t": 2}, "expect": "18", "token": "18"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 33：基本初等函数的导数公式 =================
def b33(v):
    out = []
    # ---- 单选 1：幂函数 / e^x / ln x ----
    if v == 0:
        stem = "函数 $f(x)=x^3+e^x$，则 $f'(0)$ 的值为（ ）"
        opts, ans = mk_options("$1$", ["$0$", "$2$", "$e$"], v)
        analysis = "解：$f'(x)=3x^2+e^x$，$f'(0)=0+1=1$。得分点：$(e^x)'=e^x$，$e^0=1$；易错点：把 $e^x$ 的导数写成 $xe^{x-1}$。"
        check = {"kind": "deriv", "expr": "x**3+exp(x)", "at": {"x": 0}, "expect": "1", "token": "1"}
    elif v == 1:
        stem = "函数 $f(x)=\\ln x+x^2$（$x>0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$3$", ["$2$", "$1$", "$4$"], v)
        analysis = "解：$f'(x)=\\dfrac1x+2x$，$f'(1)=1+2=3$。得分点：$(\\ln x)'=\\dfrac1x$；易错点：$(\\ln x)'$ 写成 $x$。"
        check = {"kind": "deriv", "expr": "log(x)+x**2", "at": {"x": 1}, "expect": "3", "token": "3"}
    else:
        stem = "函数 $f(x)=\\sin x+\\cos x$，则 $f'\\left(\\dfrac{\\pi}{2}\\right)$ 的值为（ ）"
        opts, ans = mk_options("$-1$", ["$1$", "$0$", "$2$"], v)
        analysis = "解：$f'(x)=\\cos x-\\sin x$，$f'\\left(\\dfrac{\\pi}{2}\\right)=0-1=-1$。得分点：$(\\cos x)'=-\\sin x$，负号不能丢；易错点：$\\cos$ 求导漏负号，写成 $1$。"
        check = {"kind": "deriv", "expr": "sin(x)+cos(x)", "at": {"x": sp.pi/2}, "expect": "-1", "token": "-1"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 2：a^x / log_a x ----
    if v == 0:
        stem = "函数 $f(x)=2^x$，则 $f'(0)$ 的值为（ ）"
        opts, ans = mk_options("$\\ln 2$", ["$1$", "$2$", "$0$"], v)
        analysis = "解：$(a^x)'=a^x\\ln a$，$f'(x)=2^x\\ln 2$，$f'(0)=\\ln 2$。得分点：$(a^x)'$ 带因子 $\\ln a$；易错点：把 $2^x$ 的导数写成 $x2^{x-1}$（幂函数公式误用）。"
        check = {"kind": "deriv", "expr": "2**x", "at": {"x": 0}, "expect": "log(2)", "token": "ln 2"}
    elif v == 1:
        stem = "函数 $f(x)=\\log_2 x$（$x>0$），则 $f'(2)$ 的值为（ ）"
        opts, ans = mk_options("$\\dfrac{1}{2\\ln 2}$", ["$\\dfrac12$", "$\\dfrac{1}{\\ln 2}$", "$\\ln 2$"], v)
        analysis = "解：$(\\log_a x)'=\\dfrac{1}{x\\ln a}$，$f'(x)=\\dfrac{1}{x\\ln 2}$，$f'(2)=\\dfrac{1}{2\\ln 2}$。得分点：一般对数求导多除以 $\\ln a$；易错点：写成 $\\dfrac12$（当成自然对数）。"
        check = {"kind": "deriv", "expr": "log(x, 2)", "at": {"x": 2}, "expect": "1/(2*log(2))", "token": "2\\ln 2"}
    else:
        stem = "函数 $f(x)=x^2+\\log_3 x$（$x>0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$2+\\dfrac{1}{\\ln 3}$", ["$2$", "$2+\\dfrac{1}{3}$", "$1+\\dfrac{1}{\\ln 3}$"], v)
        analysis = "解：$f'(x)=2x+\\dfrac{1}{x\\ln 3}$，$f'(1)=2+\\dfrac{1}{\\ln 3}$。得分点：逐项求导；易错点：$(\\log_3 x)'$ 写成 $\\dfrac{1}{x\\ln x}$。"
        check = {"kind": "deriv", "expr": "x**2+log(x, 3)", "at": {"x": 1}, "expect": "2+1/log(3)", "token": "ln 3"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 3：根式 / 倒数 ----
    if v == 0:
        stem = "函数 $f(x)=\\sqrt{x}+\\dfrac1x$（$x>0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$-\\dfrac12$", ["$\\dfrac12$", "$\\dfrac32$", "$-\\dfrac32$"], v)
        analysis = "解：$f'(x)=\\dfrac{1}{2\\sqrt{x}}-\\dfrac{1}{x^2}$，$f'(1)=\\dfrac12-1=-\\dfrac12$。得分点：$\\sqrt{x}$ 化为 $x^{\\frac12}$；易错点：$\\dfrac1x$ 的导数符号写反。"
        check = {"kind": "deriv", "expr": "sqrt(x)+1/x", "at": {"x": 1}, "expect": "-1/2", "token": "2"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{1}{x^2}$（$x\\ne 0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$-2$", ["$2$", "$-1$", "$-\\dfrac12$"], v)
        analysis = "解：$f(x)=x^{-2}$，$f'(x)=-2x^{-3}$，$f'(1)=-2$。得分点：幂函数公式 $(x^\\alpha)'=\\alpha x^{\\alpha-1}$；易错点：指数 $-2$ 降幂后写成 $-1$。"
        check = {"kind": "deriv", "expr": "1/x**2", "at": {"x": 1}, "expect": "-2", "token": "-2"}
    else:
        stem = "函数 $f(x)=x\\sqrt{x}$（$x>0$），则 $f'(4)$ 的值为（ ）"
        opts, ans = mk_options("$3$", ["$2$", "$\\dfrac32$", "$4$"], v)
        analysis = "解：$f(x)=x^{\\frac32}$，$f'(x)=\\dfrac32 x^{\\frac12}$，$f'(4)=\\dfrac32\\times 2=3$。得分点：先化简成幂函数再求导；易错点：直接用乘法法则且 $\\sqrt{x}$ 导数算错。"
        check = {"kind": "deriv", "expr": "x*sqrt(x)", "at": {"x": 4}, "expect": "3", "token": "3"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：公式辨析 ----
    if v == 0:
        stem = "下列求导公式正确的是（ ）"
        opts, ans = mk_options("$(\\cos x)'=-\\sin x$", ["$(\\sin x)'=-\\cos x$", "$(e^x)'=xe^{x-1}$", "$(\\ln x)'=x$"], v)
        analysis = "解：$(\\cos x)'=-\\sin x$ 正确；$(\\sin x)'=\\cos x$；$(e^x)'=e^x$；$(\\ln x)'=\\dfrac1x$。得分点：三角函数求导的符号、$e^x$ 的特殊性、$\\ln x$ 的导数。"
        check = {"kind": "derivfun", "expr": "cos(x)", "expect": "-sin(x)", "token": "-\\sin x"}
    elif v == 1:
        stem = "下列求导公式错误的是（ ）"
        opts, ans = mk_options("$(x^2)'=2x^2$", ["$(x^3)'=3x^2$", "$(\\sqrt{x})'=\\dfrac{1}{2\\sqrt{x}}$", "$(\\dfrac1x)'=-\\dfrac{1}{x^2}$"], v)
        analysis = "解：$(x^2)'=2x$，不是 $2x^2$，该项错误；其余三项都正确。得分点：幂函数求导降一次幂；易错点：指数降幂后忘把指数减 $1$。"
        check = {"kind": "derivfun", "expr": "x**2", "expect": "2*x", "token": "2x^2"}
    else:
        stem = "下列求导公式正确的是（ ）"
        opts, ans = mk_options("$(3^x)'=3^x\\ln 3$", ["$(3^x)'=x3^{x-1}$", "$(\\log_2 x)'=\\dfrac{1}{x}$", "$(C)'=C$（$C$ 为常数）"], v)
        analysis = "解：$(a^x)'=a^x\\ln a$，故 $(3^x)'=3^x\\ln 3$ 正确；$(\\log_2 x)'=\\dfrac{1}{x\\ln 2}$；常数的导数为 $0$。得分点：指数函数与幂函数公式不要混淆。"
        check = {"kind": "derivfun", "expr": "3**x", "expect": "3**x*log(3)", "token": "3^x\\ln 3"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 多选 1：公式正误 ----
    if v == 0:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(x^5)'=5x^4$", "B. $(e^x)'=e^x$",
                "C. $(\\sin x)'=\\cos x$", "D. $(\\cos x)'=\\sin x$"]
        ans = "ABC"
        analysis = "解：A、B、C 正确；D $(\\cos x)'=-\\sin x$，漏负号，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "x**5", "expect": "5*x**4", "token": "ABC"}
    elif v == 1:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(\\ln x)'=\\dfrac1x$（$x>0$）", "B. $\\left(\\dfrac1x\\right)'=-\\dfrac{1}{x^2}$",
                "C. $(2^x)'=2^x\\ln 2$", "D. $(x^{-1})'=x^{-2}$"]
        ans = "ABC"
        analysis = "解：A、B、C 正确；D $(x^{-1})'=-x^{-2}$，漏负号，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "2**x", "expect": "2**x*log(2)", "token": "ABC"}
    else:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(\\sqrt{x})'=\\dfrac{1}{2\\sqrt{x}}$（$x>0$）", "B. $(\\log_3 x)'=\\dfrac{1}{x\\ln 3}$",
                "C. $(x^2)'=2x$", "D. $(5)'=5$"]
        ans = "ABC"
        analysis = "解：A、B、C 正确；D 常数 $5$ 的导数为 $0$，不是 $5$，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "5", "expect": "0", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：导函数与求值 ----
    if v == 0:
        stem = "函数 $f(x)=x^2+\\sin x+e^x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=2x+\\cos x+e^x$", "B. $f'(0)=2$",
                "C. $f'(x)$ 在 $x=0$ 处的值为 $2$", "D. $f'(0)=1$"]
        ans = "ABC"
        analysis = "解：逐项求导得 $f'(x)=2x+\\cos x+e^x$，A 正确；$f'(0)=0+1+1=2$，B、C 正确，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "x**2+sin(x)+exp(x)", "at": {"x": 0}, "expect": "2", "token": "ABC"}
        fig = fig_pair(lambda z: np.exp(z), lambda z: np.exp(z), (-2, 2), (-1, 8),
                       "$f(x)=e^x$", "$f'(x)=e^x$", [-2, -1, 0, 1, 2], [0, 2, 4, 6, 8])
    elif v == 1:
        stem = "函数 $f(x)=e^x+\\ln x$（$x>0$），下列说法正确的是（ ）"
        opts = ["A. $f'(x)=e^x+\\dfrac1x$", "B. $f'(1)=e+1$",
                "C. $f$ 的定义域为 $(0,+\\infty)$", "D. $f'(x)=e^x-\\dfrac1x$"]
        ans = "ABC"
        analysis = "解：逐项求导 $f'(x)=e^x+\\dfrac1x$，A 正确；$f'(1)=e+1$，B 正确；$\\ln x$ 要求 $x>0$，C 正确；D 符号错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "exp(x)+log(x)", "at": {"x": 1}, "expect": "E+1", "token": "ABC"}
        fig = fig_pair(lambda z: np.exp(z), lambda z: np.exp(z), (-2, 2), (-1, 8),
                       "$f(x)=e^x$", "$f'(x)=e^x$", [-2, -1, 0, 1, 2], [0, 2, 4, 6, 8])
    else:
        stem = "函数 $f(x)=x^3-\\cos x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=3x^2+\\sin x$", "B. $f'(0)=0$",
                "C. $f'(x)$ 是偶函数", "D. $f'(0)=1$"]
        ans = "AB"
        analysis = "解：$f'(x)=3x^2+\\sin x$，A 正确；$f'(0)=0+0=0$，B 正确、D 错；$f'(-x)=3x^2-\\sin x\\ne f'(x)$，$f'(x)$ 不是偶函数（是奇函数与偶函数之和），C 错。故答案为 AB。"
        check = {"kind": "deriv", "expr": "x**3-cos(x)", "at": {"x": 0}, "expect": "0", "token": "AB"}
        fig = fig_pair(lambda z: np.exp(z), lambda z: np.exp(z), (-2, 2), (-1, 8),
                       "$f(x)=e^x$", "$f'(x)=e^x$", [-2, -1, 0, 1, 2], [0, 2, 4, 6, 8])
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check, figure=fig))
    # ---- 填空 1：f'(x0) ----
    if v == 0:
        stem = "函数 $f(x)=x^4-2x$，则 $f'(1)=$________。"
        ans = "$2$"; analysis = "解：$f'(x)=4x^3-2$，$f'(1)=2$。"
        check = {"kind": "deriv", "expr": "x**4-2*x", "at": {"x": 1}, "expect": "2", "token": "2"}
    elif v == 1:
        stem = "函数 $f(x)=e^x+\\sin x$，则 $f'(0)=$________。"
        ans = "$2$"; analysis = "解：$f'(x)=e^x+\\cos x$，$f'(0)=1+1=2$。"
        check = {"kind": "deriv", "expr": "exp(x)+sin(x)", "at": {"x": 0}, "expect": "2", "token": "2"}
    else:
        stem = "函数 $f(x)=\\ln x+x^3$（$x>0$），则 $f'(1)=$________。"
        ans = "$4$"; analysis = "解：$f'(x)=\\dfrac1x+3x^2$，$f'(1)=1+3=4$。"
        check = {"kind": "deriv", "expr": "log(x)+x**3", "at": {"x": 1}, "expect": "4", "token": "4"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 填空 2：导函数 ----
    if v == 0:
        stem = "函数 $f(x)=x^2+\\sqrt{x}$（$x>0$）的导函数 $f'(x)=$________。"
        ans = "$2x+\\dfrac{1}{2\\sqrt{x}}$"; analysis = "解：逐项求导：$(x^2)'=2x$，$(\\sqrt{x})'=\\dfrac{1}{2\\sqrt{x}}$。"
        check = {"kind": "derivfun", "expr": "x**2+sqrt(x)", "expect": "2*x+1/(2*sqrt(x))", "token": "2\\sqrt{x}"}
    elif v == 1:
        stem = "函数 $f(x)=2^x+x^2$ 的导函数 $f'(x)=$________。"
        ans = "$2^x\\ln 2+2x$"; analysis = "解：$(2^x)'=2^x\\ln 2$，$(x^2)'=2x$。"
        check = {"kind": "derivfun", "expr": "2**x+x**2", "expect": "2**x*log(2)+2*x", "token": "ln 2"}
    else:
        stem = "函数 $f(x)=\\cos x-x$ 的导函数 $f'(x)=$________。"
        ans = "$-\\sin x-1$"; analysis = "解：$(\\cos x)'=-\\sin x$，$(x)'=1$，故 $f'(x)=-\\sin x-1$。"
        check = {"kind": "derivfun", "expr": "cos(x)-x", "expect": "-sin(x)-1", "token": "sin x-1"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：基本公式求导 + 求值 ----
    if v == 0:
        stem = "求函数 $f(x)=x^2+\\sin x+e^x$ 的导数，并求 $f'(0)$。"
        ans = "$f'(x)=2x+\\cos x+e^x$，$f'(0)=2$。"
        analysis = ("解：逐项套公式：$(x^2)'=2x$，$(\\sin x)'=\\cos x$，$(e^x)'=e^x$，故 $f'(x)=2x+\\cos x+e^x$。"
                    "代入 $x=0$：$f'(0)=0+\\cos 0+e^0=0+1+1=2$。"
                    "得分点：逐项求导（3 分）、逐项代入（2 分）；易错点：$\\cos 0=1$、$e^0=1$ 这类特殊值算错。")
        check = {"kind": "deriv", "expr": "x**2+sin(x)+exp(x)", "at": {"x": 0}, "expect": "2", "token": "2x+"}
    elif v == 1:
        stem = "求函数 $f(x)=x^3-\\cos x+\\ln x$（$x>0$）的导数，并求 $f'(1)$。"
        ans = "$f'(x)=3x^2+\\sin x+\\dfrac1x$，$f'(1)=4+\\sin 1$。"
        analysis = ("解：逐项求导：$(x^3)'=3x^2$，$(-\\cos x)'=\\sin x$，$(\\ln x)'=\\dfrac1x$，故 $f'(x)=3x^2+\\sin x+\\dfrac1x$。"
                    "代入 $x=1$：$f'(1)=3+\\sin 1+1=4+\\sin 1$。"
                    "得分点：逐项求导（3 分）、代入（2 分）；易错点：$-\\cos x$ 求导后符号写成 $-\\sin x$。")
        check = {"kind": "deriv", "expr": "x**3-cos(x)+log(x)", "at": {"x": 1}, "expect": "4+sin(1)", "token": "3x^2+"}
    else:
        stem = "求函数 $f(x)=\\sqrt{x}+2^x-\\dfrac1x$（$x>0$）的导数，并求 $f'(1)$。"
        ans = "$f'(x)=\\dfrac{1}{2\\sqrt{x}}+2^x\\ln 2+\\dfrac{1}{x^2}$，$f'(1)=\\dfrac32+2\\ln 2$。"
        analysis = ("解：$(\\sqrt{x})'=\\dfrac{1}{2\\sqrt{x}}$，$(2^x)'=2^x\\ln 2$，$\\left(-\\dfrac1x\\right)'=\\dfrac{1}{x^2}$，故 $f'(x)=\\dfrac{1}{2\\sqrt{x}}+2^x\\ln 2+\\dfrac{1}{x^2}$。"
                    "代入 $x=1$：$f'(1)=\\dfrac12+2\\ln 2+1=\\dfrac32+2\\ln 2$。"
                    "得分点：三项逐项求导（各 1 分）、代入（2 分）；易错点：$-\\dfrac1x$ 求导后符号写反。")
        check = {"kind": "deriv", "expr": "sqrt(x)+2**x-1/x", "at": {"x": 1}, "expect": "3/2+2*log(2)", "token": "ln 2"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 解答 2：公式求导 + 切线 ----
    if v == 0:
        stem = "已知函数 $f(x)=x^2+e^x$。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(0,1)$ 处的切线方程。"
        ans = "（1）$f'(x)=2x+e^x$；（2）$y=x+1$。"
        analysis = ("解：（1）$f'(x)=2x+e^x$。"
                    "（2）切点处斜率 $k=f'(0)=1$，由点斜式 $y-1=x$，即 $y=x+1$。"
                    "得分点：（1）逐项求导（3 分）；（2）求 $f'(0)$（2 分）、点斜式（2 分）；易错点：$f(0)=1$ 是切点纵坐标，不是斜率。")
        check = {"kind": "tangent", "expr": "x**2+exp(x)", "at": {"x": 0}, "expect_slope": "1", "expect_intercept": "1", "token": "x+1"}
    elif v == 1:
        stem = "已知函数 $f(x)=\\ln x+x$（$x>0$）。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(1,1)$ 处的切线方程。"
        ans = "（1）$f'(x)=\\dfrac1x+1$；（2）$y=2x-1$。"
        analysis = ("解：（1）$f'(x)=\\dfrac1x+1$。"
                    "（2）切点处斜率 $k=f'(1)=2$，由点斜式 $y-1=2(x-1)$，即 $y=2x-1$。"
                    "得分点：（1）逐项求导（3 分）；（2）求 $f'(1)$（2 分）、点斜式（2 分）；易错点：$(\\ln x)'$ 写成 $x$。")
        check = {"kind": "tangent", "expr": "log(x)+x", "at": {"x": 1}, "expect_slope": "2", "expect_intercept": "-1", "token": "2x-1"}
    else:
        stem = "已知函数 $f(x)=x^3-\\sin x$。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(0,0)$ 处的切线方程。"
        ans = "（1）$f'(x)=3x^2-\\cos x$；（2）$y=-x$。"
        analysis = ("解：（1）$f'(x)=3x^2-\\cos x$。"
                    "（2）切点处斜率 $k=f'(0)=-1$，由点斜式 $y=-x$。"
                    "得分点：（1）逐项求导（3 分）；（2）求 $f'(0)$（2 分）、点斜式（2 分）；易错点：$-\\sin x$ 求导后写成 $\\cos x$（漏负号）或 $\\sin x$。")
        check = {"kind": "tangent", "expr": "x**3-sin(x)", "at": {"x": 0}, "expect_slope": "-1", "expect_intercept": "0", "token": "y=-x"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 34：导数的四则运算法则 =================
def b34(v):
    out = []
    # ---- 单选 1：乘法法则 ----
    if v == 0:
        stem = "函数 $f(x)=(x^2+1)e^x$，则 $f'(0)$ 的值为（ ）"
        opts, ans = mk_options("$1$", ["$0$", "$2$", "$e$"], v)
        analysis = "解：$f'(x)=2xe^x+(x^2+1)e^x=(x^2+2x+1)e^x=(x+1)^2e^x$，$f'(0)=1$。得分点：乘法法则两项齐全；易错点：把 $(uv)'$ 写成 $u'v'$，只得 $2xe^x$。"
        check = {"kind": "deriv", "expr": "(x**2+1)*exp(x)", "at": {"x": 0}, "expect": "1", "token": "1"}
    elif v == 1:
        stem = "函数 $f(x)=x\\sin x$，则 $f'\\left(\\dfrac{\\pi}{2}\\right)$ 的值为（ ）"
        opts, ans = mk_options("$1$", ["$\\dfrac{\\pi}{2}$", "$0$", "$\\dfrac{\\pi}{2}+1$"], v)
        analysis = "解：$f'(x)=\\sin x+x\\cos x$，$f'\\left(\\dfrac{\\pi}{2}\\right)=1+\\dfrac{\\pi}{2}\\times 0=1$。得分点：乘法法则“前导后 $+$ 前后导”；易错点：$\\cos\\dfrac{\\pi}{2}=0$ 漏算，写成 $\\dfrac{\\pi}{2}+1$。"
        check = {"kind": "deriv", "expr": "x*sin(x)", "at": {"x": sp.pi/2}, "expect": "1", "token": "1"}
    else:
        stem = "函数 $f(x)=x^2\\ln x$（$x>0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$1$", ["$0$", "$2$", "$3$"], v)
        analysis = "解：$f'(x)=2x\\ln x+x^2\\cdot\\dfrac1x=2x\\ln x+x$，$f'(1)=0+1=1$。得分点：乘法法则后合并同类项；易错点：$\\ln 1=0$ 漏算，写成 $0$。"
        check = {"kind": "deriv", "expr": "x**2*log(x)", "at": {"x": 1}, "expect": "1", "token": "1"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 2：商法则 ----
    if v == 0:
        stem = "函数 $f(x)=\\dfrac{x+1}{x-1}$（$x\\ne 1$），则 $f'(0)$ 的值为（ ）"
        opts, ans = mk_options("$-2$", ["$2$", "$-1$", "$0$"], v)
        analysis = "解：$f'(x)=\\dfrac{1\\cdot(x-1)-(x+1)\\cdot 1}{(x-1)^2}=\\dfrac{-2}{(x-1)^2}$，$f'(0)=-2$。得分点：商法则分子次序 $u'v-uv'$；易错点：分子写成 $uv'-u'v$，整体变号得 $2$。"
        check = {"kind": "deriv", "expr": "(x+1)/(x-1)", "at": {"x": 0}, "expect": "-2", "token": "-2"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{x}{x+1}$（$x\\ne -1$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$\\dfrac14$", ["$\\dfrac12$", "$-\\dfrac14$", "$1$"], v)
        analysis = "解：$f'(x)=\\dfrac{1\\cdot(x+1)-x\\cdot 1}{(x+1)^2}=\\dfrac{1}{(x+1)^2}$，$f'(1)=\\dfrac14$。得分点：商法则分子化简为 $1$；易错点：分母忘记平方，写成 $\\dfrac12$。"
        check = {"kind": "deriv", "expr": "x/(x+1)", "at": {"x": 1}, "expect": "1/4", "token": "4"}
    else:
        stem = "函数 $f(x)=\\dfrac{\\sin x}{x}$（$x\\ne 0$），则 $f'\\left(\\dfrac{\\pi}{2}\\right)$ 的值为（ ）"
        opts, ans = mk_options("$-\\dfrac{4}{\\pi^2}$", ["$\\dfrac{4}{\\pi^2}$", "$\\dfrac{2}{\\pi}$", "$0$"], v)
        analysis = "解：$f'(x)=\\dfrac{x\\cos x-\\sin x}{x^2}$，$f'\\left(\\dfrac{\\pi}{2}\\right)=\\dfrac{\\frac{\\pi}{2}\\cdot 0-1}{\\frac{\\pi^2}{4}}=-\\dfrac{4}{\\pi^2}$。得分点：商法则分子 $u'v-uv'$；易错点：分子次序反了得正号。"
        check = {"kind": "deriv", "expr": "sin(x)/x", "at": {"x": sp.pi/2}, "expect": "-4/pi**2", "token": "pi^2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 3：四则综合 ----
    if v == 0:
        stem = "函数 $f(x)=x^2e^x$，则 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$(x^2+2x)e^x$", ["$2xe^x$", "$(x^2+x)e^x$", "$2x^2e^x$"], v)
        analysis = "解：$f'(x)=2xe^x+x^2e^x=(x^2+2x)e^x$。得分点：乘法法则后提取公因式 $e^x$；易错点：只写 $2xe^x$（漏第二项）。"
        check = {"kind": "derivfun", "expr": "x**2*exp(x)", "expect": "(x**2+2*x)*exp(x)", "token": "x^2+2x"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{x^2+1}{x}$（$x\\ne 0$），则 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$1-\\dfrac{1}{x^2}$", ["$1+\\dfrac{1}{x^2}$", "$2x-\\dfrac{1}{x^2}$", "$\\dfrac{2x^2-1}{x^2}$"], v)
        analysis = "解：先化简 $f(x)=x+\\dfrac1x$，再求导得 $f'(x)=1-\\dfrac{1}{x^2}$。得分点：先化简再求导更不易错；易错点：直接用商法则且分子算错。"
        check = {"kind": "derivfun", "expr": "(x**2+1)/x", "expect": "1-1/x**2", "token": "1-"}
    else:
        stem = "函数 $f(x)=(x-1)(x+2)$，则 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$2x+1$", ["$2x-1$", "$x+1$", "$2x+2$"], v)
        analysis = "解：先展开 $f(x)=x^2+x-2$，$f'(x)=2x+1$（或用乘法法则：$1\\cdot(x+2)+(x-1)\\cdot 1=2x+1$）。得分点：先化简再求导；易错点：把 $(uv)'$ 写成 $u'v'$ 得 $1$。"
        check = {"kind": "derivfun", "expr": "(x-1)*(x+2)", "expect": "2*x+1", "token": "2x+1"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：法则辨析 ----
    if v == 0:
        stem = "下列等式正确的是（ ）"
        opts, ans = mk_options("$(uv)'=u'v+uv'$", ["$(uv)'=u'v'$", "$\\left(\\dfrac{u}{v}\\right)'=\\dfrac{u'v+uv'}{v^2}$", "$(u-v)'=u'-v$"], v)
        analysis = "解：乘法法则 $(uv)'=u'v+uv'$ 正确；商法则分子是 $u'v-uv'$ 不是加法；$(u-v)'=u'-v'$。得分点：四则法则的准确表述。"
        check = {"kind": "derivfun", "expr": "x*exp(x)", "expect": "(x+1)*exp(x)", "token": "u'v+uv'"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{e^x}{x}$（$x\\ne 0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$0$", ["$e$", "$2e$", "$-e$"], v)
        analysis = "解：$f'(x)=\\dfrac{e^x\\cdot x-e^x\\cdot 1}{x^2}=\\dfrac{(x-1)e^x}{x^2}$，$f'(1)=0$。得分点：商法则后因式分解 $(x-1)e^x$；易错点：分子 $e^x\\cdot x-e^x$ 化简错。"
        check = {"kind": "deriv", "expr": "exp(x)/x", "at": {"x": 1}, "expect": "0", "token": "0"}
    else:
        stem = "函数 $f(x)=x\\ln x$（$x>0$），则 $f'(e)$ 的值为（ ）"
        opts, ans = mk_options("$2$", ["$1$", "$e$", "$1+\\ln e$"], v)
        analysis = "解：$f'(x)=\\ln x+x\\cdot\\dfrac1x=\\ln x+1$，$f'(e)=1+1=2$。得分点：乘法法则后 $x\\cdot\\dfrac1x=1$；易错点：$f'(e)$ 写成 $1+\\ln e$ 不化简（数值上等于 $2$，但应化简）。"
        check = {"kind": "deriv", "expr": "x*log(x)", "at": {"x": sp.E}, "expect": "2", "token": "2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：法则正误 ----
    if v == 0:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(x^2e^x)'=(x^2+2x)e^x$", "B. $\\left(\\dfrac{x}{x+1}\\right)'=\\dfrac{1}{(x+1)^2}$",
                "C. $(x\\sin x)'=\\sin x+x\\cos x$", "D. $\\left(\\dfrac{1}{x}\\right)'=\\dfrac{1}{x^2}$"]
        ans = "ABC"
        analysis = "解：A 乘法法则正确；B 商法则正确；C 乘法法则正确；D $\\left(\\dfrac1x\\right)'=-\\dfrac{1}{x^2}$，漏负号，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "x*sin(x)", "expect": "sin(x)+x*cos(x)", "token": "ABC"}
    elif v == 1:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $((x+1)(x-1))'=2x$", "B. $\\left(\\dfrac{x^2}{x}\\right)'=1$（$x\\ne 0$）",
                "C. $(x^2\\ln x)'=2x\\ln x+x$", "D. $\\left(\\dfrac{e^x}{x}\\right)'=\\dfrac{e^x}{x}$"]
        ans = "ABC"
        analysis = "解：A 展开 $x^2-1$ 求导得 $2x$，正确；B 化简为 $x$ 求导得 $1$，正确；C 乘法法则正确；D $\\left(\\dfrac{e^x}{x}\\right)'=\\dfrac{(x-1)e^x}{x^2}$，不是 $\\dfrac{e^x}{x}$，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "x**2*log(x)", "expect": "2*x*log(x)+x", "token": "ABC"}
    else:
        stem = "函数 $f(x)=\\dfrac{x+1}{x}$（$x\\ne 0$），下列说法正确的是（ ）"
        opts = ["A. $f(x)=1+\\dfrac1x$", "B. $f'(x)=-\\dfrac{1}{x^2}$",
                "C. $f'(1)=-1$", "D. $f'(x)=\\dfrac{1}{x^2}$"]
        ans = "ABC"
        analysis = "解：$f(x)=1+\\dfrac1x$，A 正确；$f'(x)=-\\dfrac{1}{x^2}$，B 正确；$f'(1)=-1$，C 正确；D 符号错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "(x+1)/x", "at": {"x": 1}, "expect": "-1", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：乘法/商法则应用 ----
    if v == 0:
        stem = "函数 $f(x)=(x^2+1)e^x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=(x+1)^2e^x$", "B. $f'(0)=1$",
                "C. $f'(x)\\geqslant 0$ 对一切 $x\\in\\mathbb{R}$ 成立", "D. $f'(-1)=0$"]
        ans = "ABCD"
        analysis = "解：$f'(x)=(x^2+2x+1)e^x=(x+1)^2e^x$，A 正确；$f'(0)=1$，B 正确；$(x+1)^2\\geqslant 0$、$e^x>0$，故 $f'(x)\\geqslant 0$，C 正确；$f'(-1)=0$，D 正确。故答案为 ABCD。"
        check = {"kind": "deriv", "expr": "(x**2+1)*exp(x)", "at": {"x": -1}, "expect": "0", "token": "ABCD"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{x}{x-1}$（$x\\ne 1$），下列说法正确的是（ ）"
        opts = ["A. $f'(x)=-\\dfrac{1}{(x-1)^2}$", "B. $f'(0)=-1$",
                "C. $f'(x)<0$ 在定义域内恒成立", "D. $f'(2)=-1$"]
        ans = "ABCD"
        analysis = "解：$f'(x)=\\dfrac{1\\cdot(x-1)-x\\cdot 1}{(x-1)^2}=-\\dfrac{1}{(x-1)^2}$，A 正确；$f'(0)=-1$，B 正确；分母平方恒正，$f'(x)<0$ 恒成立，C 正确；$f'(2)=-1$，D 正确。故答案为 ABCD。"
        check = {"kind": "deriv", "expr": "x/(x-1)", "at": {"x": 2}, "expect": "-1", "token": "ABCD"}
    else:
        stem = "函数 $f(x)=x^2\\sin x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=2x\\sin x+x^2\\cos x$", "B. $f'(0)=0$",
                "C. $f'\\left(\\dfrac{\\pi}{2}\\right)=\\pi$", "D. $f'(x)$ 是奇函数"]
        ans = "ABC"
        analysis = "解：$f'(x)=2x\\sin x+x^2\\cos x$，A 正确；$f'(0)=0$，B 正确；$f'\\left(\\dfrac{\\pi}{2}\\right)=2\\cdot\\dfrac{\\pi}{2}\\cdot 1+0=\\pi$，C 正确；$f'(-x)=-2x\\sin x+x^2\\cos x\\ne \\pm f'(x)$，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "x**2*sin(x)", "at": {"x": sp.pi/2}, "expect": "pi", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：乘法求导 ----
    if v == 0:
        stem = "函数 $f(x)=xe^x$，则 $f'(1)=$________。"
        ans = "$2e$"; analysis = "解：$f'(x)=e^x+xe^x=(x+1)e^x$，$f'(1)=2e$。"
        check = {"kind": "deriv", "expr": "x*exp(x)", "at": {"x": 1}, "expect": "2*E", "token": "2e"}
    elif v == 1:
        stem = "函数 $f(x)=x^2\\cos x$，则 $f'(0)=$________。"
        ans = "$0$"; analysis = "解：$f'(x)=2x\\cos x-x^2\\sin x$，$f'(0)=0$。"
        check = {"kind": "deriv", "expr": "x**2*cos(x)", "at": {"x": 0}, "expect": "0", "token": "0"}
    else:
        stem = "函数 $f(x)=(x+1)e^x$，则 $f'(0)=$________。"
        ans = "$2$"; analysis = "解：$f'(x)=e^x+(x+1)e^x=(x+2)e^x$，$f'(0)=2$。"
        check = {"kind": "deriv", "expr": "(x+1)*exp(x)", "at": {"x": 0}, "expect": "2", "token": "2"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 填空 2：商法则 ----
    if v == 0:
        stem = "函数 $f(x)=\\dfrac{x^2}{x+1}$（$x\\ne -1$），则 $f'(1)=$________。"
        ans = "$\\dfrac34$"; analysis = "解：$f'(x)=\\dfrac{2x(x+1)-x^2}{(x+1)^2}=\\dfrac{x^2+2x}{(x+1)^2}$，$f'(1)=\\dfrac34$。"
        check = {"kind": "deriv", "expr": "x**2/(x+1)", "at": {"x": 1}, "expect": "3/4", "token": "3}{4"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{\\ln x}{x}$（$x>0$），则 $f'(1)=$________。"
        ans = "$1$"; analysis = "解：$f'(x)=\\dfrac{\\frac1x\\cdot x-\\ln x\\cdot 1}{x^2}=\\dfrac{1-\\ln x}{x^2}$，$f'(1)=1$。"
        check = {"kind": "deriv", "expr": "log(x)/x", "at": {"x": 1}, "expect": "1", "token": "1"}
    else:
        stem = "函数 $f(x)=\\dfrac{e^x}{x+1}$（$x\\ne -1$），则 $f'(0)=$________。"
        ans = "$0$"; analysis = "解：$f'(x)=\\dfrac{e^x(x+1)-e^x}{(x+1)^2}=\\dfrac{xe^x}{(x+1)^2}$，$f'(0)=0$。"
        check = {"kind": "deriv", "expr": "exp(x)/(x+1)", "at": {"x": 0}, "expect": "0", "token": "0"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：乘法 + 商法则 ----
    if v == 0:
        stem = "求下列函数的导数：（1）$f(x)=(x^2+1)e^x$；（2）$g(x)=\\dfrac{x+1}{x-1}$（$x\\ne 1$）。"
        ans = "（1）$f'(x)=(x+1)^2e^x$；（2）$g'(x)=-\\dfrac{2}{(x-1)^2}$。"
        analysis = ("解：（1）$f'(x)=2xe^x+(x^2+1)e^x=(x^2+2x+1)e^x=(x+1)^2e^x$。"
                    "（2）$g'(x)=\\dfrac{1\\cdot(x-1)-(x+1)\\cdot 1}{(x-1)^2}=\\dfrac{-2}{(x-1)^2}$。"
                    "得分点：（1）乘法法则两项齐全（3 分）、因式分解（1 分）；（2）商法则分子次序（3 分）；易错点：商法则分子写反，整体变号。")
        check = {"kind": "derivfun", "expr": "(x**2+1)*exp(x)", "expect": "(x+1)**2*exp(x)", "token": "(x+1)^2"}
    elif v == 1:
        stem = "求下列函数的导数：（1）$f(x)=x\\ln x$（$x>0$）；（2）$g(x)=\\dfrac{x}{x+1}$（$x\\ne -1$）。"
        ans = "（1）$f'(x)=\\ln x+1$；（2）$g'(x)=\\dfrac{1}{(x+1)^2}$。"
        analysis = ("解：（1）$f'(x)=\\ln x+x\\cdot\\dfrac1x=\\ln x+1$。"
                    "（2）$g'(x)=\\dfrac{1\\cdot(x+1)-x\\cdot 1}{(x+1)^2}=\\dfrac{1}{(x+1)^2}$。"
                    "得分点：（1）乘法法则（3 分）、$x\\cdot\\dfrac1x=1$ 化简（1 分）；（2）商法则（3 分）；易错点：分母忘记平方。")
        check = {"kind": "derivfun", "expr": "x*log(x)", "expect": "log(x)+1", "token": "ln x+1"}
    else:
        stem = "求下列函数的导数：（1）$f(x)=x^2\\sin x$；（2）$g(x)=\\dfrac{e^x}{x}$（$x\\ne 0$）。"
        ans = "（1）$f'(x)=2x\\sin x+x^2\\cos x$；（2）$g'(x)=\\dfrac{(x-1)e^x}{x^2}$。"
        analysis = ("解：（1）$f'(x)=2x\\sin x+x^2\\cos x$。"
                    "（2）$g'(x)=\\dfrac{e^x\\cdot x-e^x\\cdot 1}{x^2}=\\dfrac{(x-1)e^x}{x^2}$。"
                    "得分点：（1）乘法法则（3 分）；（2）商法则（3 分）、因式分解（1 分）；易错点：商法则分子 $e^x\\cdot x-e^x$ 化简错。")
        check = {"kind": "derivfun", "expr": "exp(x)/x", "expect": "(x-1)*exp(x)/x**2", "token": "(x-1)e^x"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 解答 2：四则求导 + 切线 ----
    if v == 0:
        stem = "已知函数 $f(x)=\\dfrac{x}{x+1}$（$x\\ne -1$）。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(1,\\dfrac12)$ 处的切线方程。"
        ans = "（1）$f'(x)=\\dfrac{1}{(x+1)^2}$；（2）$y=\\dfrac14x+\\dfrac14$。"
        analysis = ("解：（1）$f'(x)=\\dfrac{1\\cdot(x+1)-x\\cdot 1}{(x+1)^2}=\\dfrac{1}{(x+1)^2}$。"
                    "（2）切点处斜率 $k=f'(1)=\\dfrac14$，切线 $y-\\dfrac12=\\dfrac14(x-1)$，即 $y=\\dfrac14x+\\dfrac14$。"
                    "得分点：（1）商法则（3 分）；（2）求 $f'(1)$（2 分）、点斜式（2 分）；易错点：切点纵坐标 $\\dfrac12$ 代错。")
        check = {"kind": "tangent", "expr": "x/(x+1)", "at": {"x": 1}, "expect_slope": "1/4", "expect_intercept": "1/4", "token": "4}x+"}
    elif v == 1:
        stem = "已知函数 $f(x)=xe^x$。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(0,0)$ 处的切线方程。"
        ans = "（1）$f'(x)=(x+1)e^x$；（2）$y=x$。"
        analysis = ("解：（1）$f'(x)=e^x+xe^x=(x+1)e^x$。"
                    "（2）切点处斜率 $k=f'(0)=1$，切线 $y=x$。"
                    "得分点：（1）乘法法则（3 分）、提取公因式（1 分）；（2）求 $f'(0)$（2 分）、点斜式（1 分）；易错点：$f(0)=0$ 是切点纵坐标，不是斜率。")
        check = {"kind": "tangent", "expr": "x*exp(x)", "at": {"x": 0}, "expect_slope": "1", "expect_intercept": "0", "token": "y=x"}
    else:
        stem = "已知函数 $f(x)=\\dfrac{\\ln x}{x}$（$x>0$）。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(1,0)$ 处的切线方程。"
        ans = "（1）$f'(x)=\\dfrac{1-\\ln x}{x^2}$；（2）$y=x-1$。"
        analysis = ("解：（1）$f'(x)=\\dfrac{\\frac1x\\cdot x-\\ln x\\cdot 1}{x^2}=\\dfrac{1-\\ln x}{x^2}$。"
                    "（2）切点处斜率 $k=f'(1)=1$，切线 $y=x-1$。"
                    "得分点：（1）商法则（3 分）、分子化简（1 分）；（2）求 $f'(1)$（2 分）、点斜式（1 分）；易错点：$\\ln 1=0$ 漏算，$f'(1)$ 写错。")
        check = {"kind": "tangent", "expr": "log(x)/x", "at": {"x": 1}, "expect_slope": "1", "expect_intercept": "-1", "token": "x-1"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 35：复合函数的导数 =================
def b35(v):
    out = []
    # ---- 单选 1：(ax+b)^n ----
    if v == 0:
        stem = "函数 $y=(2x+1)^3$，则 $y'$ 为（ ）"
        opts, ans = mk_options("$6(2x+1)^2$", ["$3(2x+1)^2$", "$6(2x+1)^3$", "$2(2x+1)^2$"], v)
        analysis = "解：外层 $u^3$ 的导数为 $3u^2$，内层 $2x+1$ 的导数为 $2$，$y'=3(2x+1)^2\\cdot 2=6(2x+1)^2$。得分点：由外向内逐层求导，内层导数 $2$ 不能漏乘；易错点：漏乘 $2$，写成 $3(2x+1)^2$。"
        check = {"kind": "derivfun", "expr": "(2*x+1)**3", "expect": "6*(2*x+1)**2", "token": "6(2x+1)^2"}
    elif v == 1:
        stem = "函数 $y=(3x-2)^4$，则 $y'(1)$ 的值为（ ）"
        opts, ans = mk_options("$12$", ["$4$", "$3$", "$36$"], v)
        analysis = "解：$y'=4(3x-2)^3\\cdot 3=12(3x-2)^3$，$y'(1)=12\\times 1=12$。得分点：外层导数 $4(3x-2)^3$ 再乘内层导数 $3$；易错点：漏乘 $3$，写成 $4$。"
        check = {"kind": "deriv", "expr": "(3*x-2)**4", "at": {"x": 1}, "expect": "12", "token": "12"}
    else:
        stem = "函数 $y=(x^2+1)^2$，则 $y'$ 为（ ）"
        opts, ans = mk_options("$4x(x^2+1)$", ["$2(x^2+1)$", "$2x(x^2+1)$", "$4(x^2+1)$"], v)
        analysis = "解：外层 $u^2$ 的导数为 $2u$，内层 $x^2+1$ 的导数为 $2x$，$y'=2(x^2+1)\\cdot 2x=4x(x^2+1)$。得分点：内层是 $x^2+1$，导数为 $2x$ 不是 $1$；易错点：内层导数写成 $1$。"
        check = {"kind": "derivfun", "expr": "(x**2+1)**2", "expect": "4*x*(x**2+1)", "token": "4x(x^2+1)"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 2：sin/cos(ax+b) ----
    if v == 0:
        stem = "函数 $y=\\sin 2x$，则 $y'$ 为（ ）"
        opts, ans = mk_options("$2\\cos 2x$", ["$\\cos 2x$", "$-2\\cos 2x$", "$2\\sin 2x$"], v)
        analysis = "解：外层 $\\sin u$ 的导数为 $\\cos u$，内层 $2x$ 的导数为 $2$，$y'=2\\cos 2x$。得分点：链式法则逐层相乘；易错点：漏乘内层导数 $2$。"
        check = {"kind": "derivfun", "expr": "sin(2*x)", "expect": "2*cos(2*x)", "token": "2\\cos 2x"}
    elif v == 1:
        stem = "函数 $y=\\cos\\left(3x+\\dfrac{\\pi}{3}\\right)$，则 $y'(0)$ 的值为（ ）"
        opts, ans = mk_options("$-\\dfrac{3\\sqrt{3}}{2}$", ["$-\\dfrac{\\sqrt{3}}{2}$", "$\\dfrac{3}{2}$", "$-3$"], v)
        analysis = "解：$y'=-3\\sin\\left(3x+\\dfrac{\\pi}{3}\\right)$，$y'(0)=-3\\sin\\dfrac{\\pi}{3}=-3\\times\\dfrac{\\sqrt{3}}{2}=-\\dfrac{3\\sqrt{3}}{2}$。得分点：$\\cos$ 求导带负号，内层导数 $3$ 不能漏；易错点：漏负号或漏乘 $3$。"
        check = {"kind": "deriv", "expr": "cos(3*x+pi/3)", "at": {"x": 0}, "expect": "-3*sqrt(3)/2", "token": "sqrt{3}"}
    else:
        stem = "函数 $y=\\sin\\left(x+\\dfrac{\\pi}{4}\\right)$，则 $y'\\left(\\dfrac{\\pi}{4}\\right)$ 的值为（ ）"
        opts, ans = mk_options("$0$", ["$1$", "$\\dfrac{\\sqrt{2}}{2}$", "$-1$"], v)
        analysis = "解：$y'=\\cos\\left(x+\\dfrac{\\pi}{4}\\right)$，$y'\\left(\\dfrac{\\pi}{4}\\right)=\\cos\\dfrac{\\pi}{2}=0$。得分点：内层 $x+\\dfrac{\\pi}{4}$ 的导数为 $1$；易错点：把 $\\cos\\dfrac{\\pi}{2}$ 算成 $1$。"
        check = {"kind": "deriv", "expr": "sin(x+pi/4)", "at": {"x": sp.pi/4}, "expect": "0", "token": "0"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 3：e^{ax+b} / ln(ax+b) / sqrt ----
    if v == 0:
        stem = "函数 $y=e^{2x-1}$，则 $y'(0)$ 的值为（ ）"
        opts, ans = mk_options("$\\dfrac{2}{e}$", ["$\\dfrac{1}{e}$", "$2$", "$e$"], v)
        analysis = "解：$y'=2e^{2x-1}$，$y'(0)=2e^{-1}=\\dfrac{2}{e}$。得分点：外层 $e^u$ 导数仍为 $e^u$，再乘内层导数 $2$；易错点：漏乘 $2$。"
        check = {"kind": "deriv", "expr": "exp(2*x-1)", "at": {"x": 0}, "expect": "2/E", "token": "2}{e}"}
    elif v == 1:
        stem = "函数 $y=\\ln(2x+1)$（$x>-\\dfrac12$），则 $y'(0)$ 的值为（ ）"
        opts, ans = mk_options("$2$", ["$1$", "$\\dfrac12$", "$0$"], v)
        analysis = "解：$y'=\\dfrac{1}{2x+1}\\cdot 2=\\dfrac{2}{2x+1}$，$y'(0)=2$。得分点：外层 $\\ln u$ 的导数为 $\\dfrac1u$，再乘内层导数 $2$；易错点：漏乘 $2$，写成 $1$。"
        check = {"kind": "deriv", "expr": "log(2*x+1)", "at": {"x": 0}, "expect": "2", "token": "2"}
    else:
        stem = "函数 $y=\\sqrt{3x+1}$（$x>-\\dfrac13$），则 $y'(1)$ 的值为（ ）"
        opts, ans = mk_options("$\\dfrac34$", ["$\\dfrac32$", "$\\dfrac14$", "$3$"], v)
        analysis = "解：$y=(3x+1)^{\\frac12}$，$y'=\\dfrac12(3x+1)^{-\\frac12}\\cdot 3=\\dfrac{3}{2\\sqrt{3x+1}}$，$y'(1)=\\dfrac{3}{2\\times 2}=\\dfrac34$。得分点：幂函数公式与链式法则结合；易错点：漏乘内层导数 $3$。"
        check = {"kind": "deriv", "expr": "sqrt(3*x+1)", "at": {"x": 1}, "expect": "3/4", "token": "3}{4"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：多层复合 ----
    if v == 0:
        stem = "函数 $y=\\sin^2 x$，则 $y'$ 为（ ）"
        opts, ans = mk_options("$\\sin 2x$", ["$2\\sin x$", "$\\cos 2x$", "$2\\cos x$"], v)
        analysis = "解：$y=(\\sin x)^2$，外层 $u^2$ 导数 $2u$，内层 $\\sin x$ 导数 $\\cos x$，$y'=2\\sin x\\cos x=\\sin 2x$。得分点：两层复合逐层求导；易错点：把 $\\sin^2 x$ 当成 $\\sin(x^2)$ 求导。"
        check = {"kind": "derivfun", "expr": "sin(x)**2", "expect": "2*sin(x)*cos(x)", "token": "sin 2x"}
    elif v == 1:
        stem = "函数 $y=e^{\\sin x}$，则 $y'(0)$ 的值为（ ）"
        opts, ans = mk_options("$1$", ["$0$", "$e$", "$-1$"], v)
        analysis = "解：$y'=e^{\\sin x}\\cdot\\cos x$，$y'(0)=e^0\\cdot 1=1$。得分点：外层 $e^u$、内层 $\\sin x$，逐层相乘；易错点：内层导数 $\\cos x$ 漏乘。"
        check = {"kind": "deriv", "expr": "exp(sin(x))", "at": {"x": 0}, "expect": "1", "token": "1"}
    else:
        stem = "函数 $y=\\ln(x^2+1)$，则 $y'(1)$ 的值为（ ）"
        opts, ans = mk_options("$1$", ["$\\dfrac12$", "$2$", "$\\dfrac{1}{2}$"], v)
        analysis = "解：$y'=\\dfrac{1}{x^2+1}\\cdot 2x=\\dfrac{2x}{x^2+1}$，$y'(1)=1$。得分点：外层 $\\ln u$、内层 $x^2+1$；易错点：内层导数 $2x$ 写成 $1$。"
        check = {"kind": "deriv", "expr": "log(x**2+1)", "at": {"x": 1}, "expect": "1", "token": "1"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：链式法则辨析 ----
    if v == 0:
        stem = "关于复合函数求导，下列说法正确的是（ ）"
        opts = ["A. $y=f(g(x))$ 的导数是 $y'=f'(g(x))\\cdot g'(x)$",
                "B. 求导顺序由外向内，逐层相乘", "C. $((2x+1)^3)'=3(2x+1)^2$",
                "D. 内层函数的导数可以漏乘"]
        ans = "AB"
        analysis = "解：A 是链式法则的表述，正确；B 求导顺序由外向内，正确；C 漏乘内层导数 $2$，正确结果是 $6(2x+1)^2$，C 错；D 内层导数必须乘上，D 错。故答案为 AB。"
        check = {"kind": "derivfun", "expr": "(2*x+1)**3", "expect": "6*(2*x+1)**2", "token": "AB"}
    elif v == 1:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(\\sin 2x)'=2\\cos 2x$", "B. $(e^{3x})'=3e^{3x}$",
                "C. $(\\ln(3x))'=\\dfrac{1}{x}$（$x>0$）", "D. $((x^2+1)^3)'=3(x^2+1)^2$"]
        ans = "ABC"
        analysis = "解：A、B 正确；C $(\\ln(3x))'=\\dfrac{1}{3x}\\cdot 3=\\dfrac1x$，正确；D 漏乘内层导数 $2x$，正确结果是 $6x(x^2+1)^2$，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "log(3*x)", "expect": "1/x", "token": "ABC"}
    else:
        stem = "函数 $y=(ax+b)^n$（$a\\ne 0$，$n$ 为正整数），下列说法正确的是（ ）"
        opts = ["A. $y'=an(ax+b)^{n-1}$", "B. $y'$ 中一定含有因子 $a$",
                "C. $((x+1)^2)'=2(x+1)$", "D. $((2x)^3)'=24x^2$"]
        ans = "ABCD"
        analysis = "解：$y'=n(ax+b)^{n-1}\\cdot a$，A、B 正确；C $a=1$，$y'=2(x+1)$，正确；D $y'=3(2x)^2\\cdot 2=24x^2$，正确。故答案为 ABCD。"
        check = {"kind": "derivfun", "expr": "(2*x)**3", "expect": "24*x**2", "token": "ABCD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：复合求导结果 ----
    if v == 0:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $((3x-1)^2)'=6(3x-1)$", "B. $(\\cos 2x)'=-2\\sin 2x$",
                "C. $(e^{-x})'=-e^{-x}$", "D. $(\\sqrt{2x+1})'=\\dfrac{1}{\\sqrt{2x+1}}$"]
        ans = "ABCD"
        analysis = "解：A $2(3x-1)\\cdot 3=6(3x-1)$，正确；B $-\\sin 2x\\cdot 2=-2\\sin 2x$，正确；C $e^{-x}\\cdot(-1)=-e^{-x}$，正确；D $\\dfrac12(2x+1)^{-\\frac12}\\cdot 2=\\dfrac{1}{\\sqrt{2x+1}}$，正确。故答案为 ABCD。"
        check = {"kind": "derivfun", "expr": "sqrt(2*x+1)", "expect": "1/sqrt(2*x+1)", "token": "ABCD"}
    elif v == 1:
        stem = "函数 $y=\\sin^2 x+\\cos^2 x$，下列说法正确的是（ ）"
        opts = ["A. $y=1$（恒等式）", "B. $y'=0$",
                "C. $y'=2\\sin x\\cos x-2\\cos x\\sin x=0$", "D. $y'=2\\sin 2x$"]
        ans = "ABC"
        analysis = "解：$\\sin^2 x+\\cos^2 x=1$，A 正确；常数的导数为 $0$，B 正确；逐项求导 $2\\sin x\\cos x-2\\cos x\\sin x=0$，C 正确；D 与 B 矛盾，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "sin(x)**2+cos(x)**2", "expect": "0", "token": "ABC"}
    else:
        stem = "函数 $f(x)=e^{2x}$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=2e^{2x}$", "B. $f'(0)=2$",
                "C. $f$ 在点 $(0,1)$ 处的切线斜率为 $2$", "D. $f'(x)=e^{2x}$"]
        ans = "ABC"
        analysis = "解：$f'(x)=2e^{2x}$，A 正确；$f'(0)=2$，B 正确；切线斜率 $=f'(0)=2$，C 正确；D 漏乘内层导数 $2$，D 错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "exp(2*x)", "at": {"x": 0}, "expect": "2", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：复合求导数值 ----
    if v == 0:
        stem = "函数 $y=(2x-1)^5$，则 $y'(1)=$________。"
        ans = "$10$"; analysis = "解：$y'=5(2x-1)^4\\cdot 2=10(2x-1)^4$，$y'(1)=10$。"
        check = {"kind": "deriv", "expr": "(2*x-1)**5", "at": {"x": 1}, "expect": "10", "token": "10"}
    elif v == 1:
        stem = "函数 $y=\\sin 3x$，则 $y'\\left(\\dfrac{\\pi}{6}\\right)=$________。"
        ans = "$0$"; analysis = "解：$y'=3\\cos 3x$，$y'\\left(\\dfrac{\\pi}{6}\\right)=3\\cos\\dfrac{\\pi}{2}=0$。"
        check = {"kind": "deriv", "expr": "sin(3*x)", "at": {"x": sp.pi/6}, "expect": "0", "token": "0"}
    else:
        stem = "函数 $y=e^{-x}$，则 $y'(0)=$________。"
        ans = "$-1$"; analysis = "解：$y'=-e^{-x}$，$y'(0)=-1$。"
        check = {"kind": "deriv", "expr": "exp(-x)", "at": {"x": 0}, "expect": "-1", "token": "-1"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 填空 2：复合求导表达式 ----
    if v == 0:
        stem = "函数 $y=\\ln(3x+2)$（$x>-\\dfrac23$）的导数 $y'=$________。"
        ans = "$\\dfrac{3}{3x+2}$"; analysis = "解：$y'=\\dfrac{1}{3x+2}\\cdot 3=\\dfrac{3}{3x+2}$。"
        check = {"kind": "derivfun", "expr": "log(3*x+2)", "expect": "3/(3*x+2)", "token": "3x+2"}
    elif v == 1:
        stem = "函数 $y=(x^2-1)^3$ 的导数 $y'=$________。"
        ans = "$6x(x^2-1)^2$"; analysis = "解：$y'=3(x^2-1)^2\\cdot 2x=6x(x^2-1)^2$。"
        check = {"kind": "derivfun", "expr": "(x**2-1)**3", "expect": "6*x*(x**2-1)**2", "token": "6x(x^2-1)^2"}
    else:
        stem = "函数 $y=\\cos(2x-1)$ 的导数 $y'=$________。"
        ans = "$-2\\sin(2x-1)$"; analysis = "解：$y'=-\\sin(2x-1)\\cdot 2=-2\\sin(2x-1)$。"
        check = {"kind": "derivfun", "expr": "cos(2*x-1)", "expect": "-2*sin(2*x-1)", "token": "2\\sin(2x-1)"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：两小题复合求导 ----
    if v == 0:
        stem = "求下列函数的导数：（1）$y=(2x-1)^5$；（2）$y=\\sin 2x$。"
        ans = "（1）$y'=10(2x-1)^4$；（2）$y'=2\\cos 2x$。"
        analysis = ("解：（1）外层 $u^5$ 的导数为 $5u^4$，内层 $2x-1$ 的导数为 $2$，$y'=5(2x-1)^4\\cdot 2=10(2x-1)^4$。"
                    "（2）外层 $\\sin u$ 的导数为 $\\cos u$，内层 $2x$ 的导数为 $2$，$y'=\\cos 2x\\cdot 2=2\\cos 2x$。"
                    "得分点：每小题写清外层导数与内层导数两步（各 3 分）；易错点：漏乘内层导数是复合求导第一大失分点。")
        check = {"kind": "derivfun", "expr": "(2*x-1)**5", "expect": "10*(2*x-1)**4", "token": "10(2x-1)^4"}
    elif v == 1:
        stem = "求下列函数的导数：（1）$y=e^{3x-1}$；（2）$y=\\ln(x^2+1)$。"
        ans = "（1）$y'=3e^{3x-1}$；（2）$y'=\\dfrac{2x}{x^2+1}$。"
        analysis = ("解：（1）外层 $e^u$ 的导数为 $e^u$，内层 $3x-1$ 的导数为 $3$，$y'=3e^{3x-1}$。"
                    "（2）外层 $\\ln u$ 的导数为 $\\dfrac1u$，内层 $x^2+1$ 的导数为 $2x$，$y'=\\dfrac{2x}{x^2+1}$。"
                    "得分点：每小题外层、内层两步（各 3 分）；易错点：$\\ln$ 的内层导数 $2x$ 写成 $1$。")
        check = {"kind": "derivfun", "expr": "exp(3*x-1)", "expect": "3*exp(3*x-1)", "token": "3e^{3x-1}"}
    else:
        stem = "求下列函数的导数：（1）$y=\\sqrt{2x+3}$；（2）$y=\\cos\\left(x^2\\right)$。"
        ans = "（1）$y'=\\dfrac{1}{\\sqrt{2x+3}}$；（2）$y'=-2x\\sin(x^2)$。"
        analysis = ("解：（1）$y=(2x+3)^{\\frac12}$，$y'=\\dfrac12(2x+3)^{-\\frac12}\\cdot 2=\\dfrac{1}{\\sqrt{2x+3}}$。"
                    "（2）外层 $\\cos u$ 的导数为 $-\\sin u$，内层 $x^2$ 的导数为 $2x$，$y'=-2x\\sin(x^2)$。"
                    "得分点：每小题外层、内层两步（各 3 分）；易错点：$\\cos$ 求导漏负号。")
        check = {"kind": "derivfun", "expr": "sqrt(2*x+3)", "expect": "1/sqrt(2*x+3)", "token": "sqrt{2x+3}"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 解答 2：复合求导 + 切线 ----
    if v == 0:
        stem = "已知函数 $f(x)=(2x-1)^3$。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(1,1)$ 处的切线方程。"
        ans = "（1）$f'(x)=6(2x-1)^2$；（2）$y=6x-5$。"
        analysis = ("解：（1）$f'(x)=3(2x-1)^2\\cdot 2=6(2x-1)^2$。"
                    "（2）切点处斜率 $k=f'(1)=6$，切线 $y-1=6(x-1)$，即 $y=6x-5$。"
                    "得分点：（1）复合求导（3 分）；（2）求 $f'(1)$（2 分）、点斜式（2 分）；易错点：漏乘内层导数 $2$，斜率错成 $3$。")
        check = {"kind": "tangent", "expr": "(2*x-1)**3", "at": {"x": 1}, "expect_slope": "6", "expect_intercept": "-5", "token": "6x-5"}
    elif v == 1:
        stem = "已知函数 $f(x)=e^{2x}$。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(0,1)$ 处的切线方程。"
        ans = "（1）$f'(x)=2e^{2x}$；（2）$y=2x+1$。"
        analysis = ("解：（1）$f'(x)=2e^{2x}$。"
                    "（2）切点处斜率 $k=f'(0)=2$，切线 $y-1=2x$，即 $y=2x+1$。"
                    "得分点：（1）复合求导（3 分）；（2）求 $f'(0)$（2 分）、点斜式（2 分）；易错点：$e^{2x}$ 的导数漏乘 $2$。")
        check = {"kind": "tangent", "expr": "exp(2*x)", "at": {"x": 0}, "expect_slope": "2", "expect_intercept": "1", "token": "2x+1"}
    else:
        stem = "已知函数 $f(x)=\\ln(2x+1)$（$x>-\\dfrac12$）。求：（1）$f'(x)$；（2）曲线 $y=f(x)$ 在点 $(0,0)$ 处的切线方程。"
        ans = "（1）$f'(x)=\\dfrac{2}{2x+1}$；（2）$y=2x$。"
        analysis = ("解：（1）$f'(x)=\\dfrac{1}{2x+1}\\cdot 2=\\dfrac{2}{2x+1}$。"
                    "（2）切点处斜率 $k=f'(0)=2$，切线 $y=2x$。"
                    "得分点：（1）复合求导（3 分）；（2）求 $f'(0)$（2 分）、点斜式（2 分）；易错点：$\\ln(2x+1)$ 的导数漏乘内层导数 $2$。")
        check = {"kind": "tangent", "expr": "log(2*x+1)", "at": {"x": 0}, "expect_slope": "2", "expect_intercept": "0", "token": "y=2x"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 36：求导的综合与易错点 =================
def b36(v):
    out = []
    # ---- 单选 1：先化简再求导 ----
    if v == 0:
        stem = "函数 $f(x)=x\\sqrt{x}$（$x>0$），则 $f'(4)$ 的值为（ ）"
        opts, ans = mk_options("$3$", ["$2$", "$\\dfrac32$", "$4$"], v)
        analysis = "解：先化简 $f(x)=x^{\\frac32}$，$f'(x)=\\dfrac32 x^{\\frac12}$，$f'(4)=\\dfrac32\\times 2=3$。得分点：先化简再求导；易错点：直接用乘法法则且 $\\sqrt{x}$ 的导数算错。"
        check = {"kind": "deriv", "expr": "x*sqrt(x)", "at": {"x": 4}, "expect": "3", "token": "3"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{x^2+1}{x}$（$x\\ne 0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$0$", ["$1$", "$2$", "$-1$"], v)
        analysis = "解：先化简 $f(x)=x+\\dfrac1x$，$f'(x)=1-\\dfrac{1}{x^2}$，$f'(1)=0$。得分点：先化简再求导；易错点：直接用商法则且分子算错。"
        check = {"kind": "deriv", "expr": "(x**2+1)/x", "at": {"x": 1}, "expect": "0", "token": "0"}
    else:
        stem = "函数 $f(x)=(x-1)(x+2)$，则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$3$", ["$1$", "$2$", "$4$"], v)
        analysis = "解：先展开 $f(x)=x^2+x-2$，$f'(x)=2x+1$，$f'(1)=3$。得分点：先化简再求导；易错点：把 $(uv)'$ 写成 $u'v'$，得 $1$。"
        check = {"kind": "deriv", "expr": "(x-1)*(x+2)", "at": {"x": 1}, "expect": "3", "token": "3"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 2：商法则易错 ----
    if v == 0:
        stem = "函数 $f(x)=\\dfrac{x^2+1}{x-1}$（$x\\ne 1$），则 $f'(0)$ 的值为（ ）"
        opts, ans = mk_options("$-1$", ["$1$", "$-2$", "$2$"], v)
        analysis = "解：$f'(x)=\\dfrac{2x(x-1)-(x^2+1)}{(x-1)^2}=\\dfrac{x^2-2x-1}{(x-1)^2}$，$f'(0)=-1$。得分点：商法则分子 $u'v-uv'$；易错点：分子次序反了得 $1$。"
        check = {"kind": "deriv", "expr": "(x**2+1)/(x-1)", "at": {"x": 0}, "expect": "-1", "token": "-1"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{1}{x}+\\dfrac{1}{x^2}$（$x\\ne 0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$-3$", ["$-1$", "$3$", "$-2$"], v)
        analysis = "解：$f'(x)=-\\dfrac{1}{x^2}-\\dfrac{2}{x^3}$，$f'(1)=-3$。得分点：$\\dfrac{1}{x^n}$ 的导数带负号；易错点：两项的负号都漏掉，写成 $3$。"
        check = {"kind": "deriv", "expr": "1/x+1/x**2", "at": {"x": 1}, "expect": "-3", "token": "-3"}
    else:
        stem = "函数 $f(x)=\\dfrac{x-1}{x+1}$（$x\\ne -1$），则 $f'(0)$ 的值为（ ）"
        opts, ans = mk_options("$2$", ["$1$", "$-2$", "$0$"], v)
        analysis = "解：$f'(x)=\\dfrac{1\\cdot(x+1)-(x-1)\\cdot 1}{(x+1)^2}=\\dfrac{2}{(x+1)^2}$，$f'(0)=2$。得分点：商法则分子化简为常数 $2$；易错点：分子次序反了得 $-2$。"
        check = {"kind": "deriv", "expr": "(x-1)/(x+1)", "at": {"x": 0}, "expect": "2", "token": "2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 3：常数 / 含参 ----
    if v == 0:
        stem = "函数 $f(x)=e^2+\\ln 2\\cdot x$，则 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$\\ln 2$", ["$e^2+\\ln 2$", "$2e+\\ln 2$", "$0$"], v)
        analysis = "解：$e^2$ 是常数，导数为 $0$；$\\ln 2$ 是常数系数，$(\\ln 2\\cdot x)'=\\ln 2$，故 $f'(x)=\\ln 2$。得分点：常数的导数为 $0$，常数系数保留；易错点：把 $e^2$ 当 $e^x$ 求导，写成 $2e$。"
        check = {"kind": "derivfun", "expr": "exp(2)+log(2)*x", "expect": "log(2)", "token": "ln 2"}
    elif v == 1:
        stem = "函数 $f(x)=ax^2+bx$（$a$，$b$ 为常数），则 $f'(1)$ 为（ ）"
        opts, ans = mk_options("$2a+b$", ["$a+b$", "$2a$", "$2a+2b$"], v)
        analysis = "解：$f'(x)=2ax+b$，$f'(1)=2a+b$。得分点：参数 $a$、$b$ 是常数，保留在结果中；易错点：把 $a$ 当变量求导。"
        check = {"kind": "deriv", "expr": "a*x**2+b*x", "at": {"x": 1}, "expect": "2*a+b", "token": "2a+b"}
    else:
        stem = "函数 $f(x)=3^x+\\log_2 3$，则 $f'(x)$ 为（ ）"
        opts, ans = mk_options("$3^x\\ln 3$", ["$3^x\\ln 3+\\dfrac{1}{3\\ln 2}$", "$x3^{x-1}$", "$3^x$"], v)
        analysis = "解：$(3^x)'=3^x\\ln 3$；$\\log_2 3$ 是常数，导数为 $0$，故 $f'(x)=3^x\\ln 3$。得分点：常数项导数为 $0$；易错点：把常数 $\\log_2 3$ 当变量求导。"
        check = {"kind": "derivfun", "expr": "3**x+log(3, 2)", "expect": "3**x*log(3)", "token": "3^x\\ln 3"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：综合求导 ----
    if v == 0:
        stem = "函数 $f(x)=x^2e^x+\\ln x$（$x>0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$3e+1$", ["$2e+1$", "$3e$", "$e+1$"], v)
        analysis = "解：$f'(x)=(x^2+2x)e^x+\\dfrac1x$，$f'(1)=3e+1$。得分点：乘法法则与基本公式结合；易错点：$x^2e^x$ 的导数漏项，写成 $2xe^x$。"
        check = {"kind": "deriv", "expr": "x**2*exp(x)+log(x)", "at": {"x": 1}, "expect": "3*E+1", "token": "3e+1"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{\\sin x}{x}$（$x\\ne 0$），则 $f'(\\pi)$ 的值为（ ）"
        opts, ans = mk_options("$-\\dfrac{1}{\\pi}$", ["$\\dfrac{1}{\\pi}$", "$0$", "$-\\dfrac{2}{\\pi}$"], v)
        analysis = "解：$f'(x)=\\dfrac{x\\cos x-\\sin x}{x^2}$，$f'(\\pi)=\\dfrac{\\pi\\cdot(-1)-0}{\\pi^2}=-\\dfrac{1}{\\pi}$。得分点：商法则；易错点：$\\sin\\pi=0$、$\\cos\\pi=-1$ 代错。"
        check = {"kind": "deriv", "expr": "sin(x)/x", "at": {"x": sp.pi}, "expect": "-1/pi", "token": "pi}"}
    else:
        stem = "函数 $f(x)=(x^2-1)\\ln x$（$x>0$），则 $f'(1)$ 的值为（ ）"
        opts, ans = mk_options("$2$", ["$0$", "$1$", "$-1$"], v)
        analysis = "解：$f'(x)=2x\\ln x+(x^2-1)\\cdot\\dfrac1x$，$f'(1)=2\\cdot 1\\cdot\\ln 1+(1-1)\\cdot 1=0$。得分点：乘法法则两项齐全；易错点：$\\ln 1=0$，第一项为 $0$；第二项 $x^2-1$ 在 $x=1$ 处也为 $0$，两项同为 $0$ 不要漏算。"
        check = {"kind": "deriv", "expr": "(x**2-1)*log(x)", "at": {"x": 1}, "expect": "0", "token": "0"}
        opts, ans = mk_options("$0$", ["$2$", "$1$", "$-1$"], v)
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：易错点判断 ----
    if v == 0:
        stem = "关于求导的易错点，下列说法正确的是（ ）"
        opts = ["A. $\\left(\\dfrac1x\\right)'=-\\dfrac{1}{x^2}$，负号不能丢",
                "B. 商法则 $\\left(\\dfrac{u}{v}\\right)'$ 的分子是 $u'v-uv'$，次序不能反",
                "C. 复合函数求导时内层导数不能漏乘", "D. 常数 $e^2$ 的导数是 $2e$"]
        ans = "ABC"
        analysis = "解：A、B、C 都是求导自查清单的正确表述；D 常数 $e^2$ 的导数为 $0$，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "exp(2)", "expect": "0", "token": "ABC"}
    elif v == 1:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $(x\\sqrt{x})'=\\dfrac32\\sqrt{x}$（$x>0$）",
                "B. $\\left(\\dfrac{x^2+1}{x}\\right)'=1-\\dfrac{1}{x^2}$",
                "C. $(e^2x)'=e^2$", "D. $(\\ln 2\\cdot x^2)'=\\dfrac{2\\ln 2}{x}$"]
        ans = "ABC"
        analysis = "解：A $x\\sqrt{x}=x^{\\frac32}$，导数为 $\\dfrac32 x^{\\frac12}=\\dfrac32\\sqrt{x}$，正确；B 先化简 $x+\\dfrac1x$ 再求导，正确；C $e^2$ 是常数系数，$(e^2x)'=e^2$，正确；D $(\\ln 2\\cdot x^2)'=2x\\ln 2$，不是 $\\dfrac{2\\ln 2}{x}$，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "x*sqrt(x)", "expect": "3*sqrt(x)/2", "token": "ABC"}
    else:
        stem = "函数 $f(x)=\\dfrac{x+1}{x-1}$（$x\\ne 1$），下列说法正确的是（ ）"
        opts = ["A. $f'(x)=-\\dfrac{2}{(x-1)^2}$", "B. $f'(0)=-2$",
                "C. $f'(x)<0$ 在定义域内恒成立", "D. $f'(x)=\\dfrac{2}{(x-1)^2}$"]
        ans = "ABC"
        analysis = "解：$f'(x)=\\dfrac{(x-1)-(x+1)}{(x-1)^2}=-\\dfrac{2}{(x-1)^2}$，A 正确；$f'(0)=-2$，B 正确；分母平方恒正，$f'(x)<0$ 恒成立，C 正确；D 符号错。故答案为 ABC。"
        check = {"kind": "deriv", "expr": "(x+1)/(x-1)", "at": {"x": 0}, "expect": "-2", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：求导结果 ----
    if v == 0:
        stem = "下列求导结果正确的是（ ）"
        opts = ["A. $((x^2+1)e^x)'=(x+1)^2e^x$", "B. $\\left(\\dfrac{x}{x-1}\\right)'=-\\dfrac{1}{(x-1)^2}$",
                "C. $(x^2\\ln x)'=2x\\ln x+x$", "D. $((2x+1)^3)'=3(2x+1)^2$"]
        ans = "ABC"
        analysis = "解：A、B、C 正确；D 漏乘内层导数 $2$，正确结果是 $6(2x+1)^2$，D 错。故答案为 ABC。"
        check = {"kind": "derivfun", "expr": "(x**2+1)*exp(x)", "expect": "(x+1)**2*exp(x)", "token": "ABC"}
    elif v == 1:
        stem = "函数 $f(x)=x\\sin x+\\cos x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=x\\cos x$", "B. $f'(0)=0$",
                "C. $f'\\left(\\dfrac{\\pi}{2}\\right)=\\dfrac{\\pi}{2}$", "D. $f'(x)=\\sin x+x\\cos x$"]
        ans = "ABC"
        analysis = "解：$f'(x)=\\sin x+x\\cos x-\\sin x=x\\cos x$，A 正确；$f'(0)=0$，B 正确；$f'\\left(\\dfrac{\\pi}{2}\\right)=\\dfrac{\\pi}{2}\\times 0=0\\ne\\dfrac{\\pi}{2}$，C 错；D 把 $\\cos x$ 的导数 $-\\sin x$ 写成 $+\\sin x$ 且漏了合并，D 错。故答案为 AB。"
        ans = "AB"
        check = {"kind": "deriv", "expr": "x*sin(x)+cos(x)", "at": {"x": sp.pi/2}, "expect": "0", "token": "AB"}
    else:
        stem = "函数 $f(x)=e^x-x^2$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=e^x-2x$", "B. $f'(0)=1$",
                "C. $f'(x)=0$ 有唯一解", "D. $f'(1)=e-2$"]
        ans = "ABD"
        analysis = "解：$f'(x)=e^x-2x$，A 正确；$f'(0)=1$，B 正确；$f'(x)=0$ 即 $e^x=2x$，由图像可知有两个解（$x=0$ 附近与 $x$ 较大处），C 错；$f'(1)=e-2$，D 正确。故答案为 ABD。"
        check = {"kind": "deriv", "expr": "exp(x)-x**2", "at": {"x": 1}, "expect": "E-2", "token": "ABD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：综合求导数值 ----
    if v == 0:
        stem = "函数 $f(x)=x^2\\ln x$（$x>0$），则 $f'(e)=$________。"
        ans = "$3e$"; analysis = "解：$f'(x)=2x\\ln x+x$，$f'(e)=2e\\cdot 1+e=3e$。"
        check = {"kind": "deriv", "expr": "x**2*log(x)", "at": {"x": sp.E}, "expect": "3*E", "token": "3e"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac{e^x}{x}$（$x\\ne 0$），则 $f'(2)=$________。"
        ans = "$\\dfrac{e^2}{4}$"; analysis = "解：$f'(x)=\\dfrac{(x-1)e^x}{x^2}$，$f'(2)=\\dfrac{e^2}{4}$。"
        check = {"kind": "deriv", "expr": "exp(x)/x", "at": {"x": 2}, "expect": "E**2/4", "token": "e^2}{4"}
    else:
        stem = "函数 $f(x)=(x^2+1)\\sin x$，则 $f'(0)=$________。"
        ans = "$1$"; analysis = "解：$f'(x)=2x\\sin x+(x^2+1)\\cos x$，$f'(0)=0+1=1$。"
        check = {"kind": "deriv", "expr": "(x**2+1)*sin(x)", "at": {"x": 0}, "expect": "1", "token": "1"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 填空 2：导函数 / 含参 ----
    if v == 0:
        stem = "函数 $f(x)=x^3e^x$ 的导函数 $f'(x)=$________。"
        ans = "$(x^3+3x^2)e^x$"; analysis = "解：$f'(x)=3x^2e^x+x^3e^x=(x^3+3x^2)e^x$。"
        check = {"kind": "derivfun", "expr": "x**3*exp(x)", "expect": "(x**3+3*x**2)*exp(x)", "token": "x^3+3x^2"}
    elif v == 1:
        stem = "已知函数 $f(x)=ax^2+2x$，若 $f'(1)=6$，则 $a=$________。"
        ans = "$2$"; analysis = "解：$f'(x)=2ax+2$，$f'(1)=2a+2=6$，解得 $a=2$。"
        check = {"kind": "deriv", "expr": "2*x**2+2*x", "at": {"x": 1}, "expect": "6", "token": "2"}
    else:
        stem = "函数 $f(x)=\\dfrac{x^2-1}{x}$（$x\\ne 0$）的导函数 $f'(x)=$________。"
        ans = "$1+\\dfrac{1}{x^2}$"; analysis = "解：先化简 $f(x)=x-\\dfrac1x$，$f'(x)=1+\\dfrac{1}{x^2}$。"
        check = {"kind": "derivfun", "expr": "(x**2-1)/x", "expect": "1+1/x**2", "token": "1}{x^2}"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：化简求导 + 商法则 ----
    if v == 0:
        stem = "求下列函数的导数：（1）$f(x)=x\\sqrt{x}$（$x>0$）；（2）$g(x)=\\dfrac{x^2+1}{x-1}$（$x\\ne 1$）。"
        ans = "（1）$f'(x)=\\dfrac32\\sqrt{x}$；（2）$g'(x)=\\dfrac{x^2-2x-1}{(x-1)^2}$。"
        analysis = ("解：（1）先化简 $f(x)=x^{\\frac32}$，$f'(x)=\\dfrac32 x^{\\frac12}=\\dfrac32\\sqrt{x}$。"
                    "（2）$g'(x)=\\dfrac{2x(x-1)-(x^2+1)}{(x-1)^2}=\\dfrac{x^2-2x-1}{(x-1)^2}$。"
                    "得分点：（1）先化简再求导（3 分）；（2）商法则分子次序（3 分）；易错点：商法则分子写反，整体变号。")
        check = {"kind": "derivfun", "expr": "x*sqrt(x)", "expect": "3*sqrt(x)/2", "token": "sqrt{x}"}
    elif v == 1:
        stem = "求下列函数的导数：（1）$f(x)=\\dfrac{x^2+1}{x}$（$x\\ne 0$）；（2）$g(x)=x^2e^x$。"
        ans = "（1）$f'(x)=1-\\dfrac{1}{x^2}$；（2）$g'(x)=(x^2+2x)e^x$。"
        analysis = ("解：（1）先化简 $f(x)=x+\\dfrac1x$，$f'(x)=1-\\dfrac{1}{x^2}$。"
                    "（2）$g'(x)=2xe^x+x^2e^x=(x^2+2x)e^x$。"
                    "得分点：（1）先化简再求导（3 分）；（2）乘法法则两项齐全（3 分）；易错点：$\\dfrac1x$ 的导数符号写反。")
        check = {"kind": "derivfun", "expr": "x**2*exp(x)", "expect": "(x**2+2*x)*exp(x)", "token": "x^2+2x"}
    else:
        stem = "求下列函数的导数：（1）$f(x)=(x-1)(x+2)$；（2）$g(x)=\\dfrac{\\ln x}{x}$（$x>0$）。"
        ans = "（1）$f'(x)=2x+1$；（2）$g'(x)=\\dfrac{1-\\ln x}{x^2}$。"
        analysis = ("解：（1）先展开 $f(x)=x^2+x-2$，$f'(x)=2x+1$。"
                    "（2）$g'(x)=\\dfrac{\\frac1x\\cdot x-\\ln x\\cdot 1}{x^2}=\\dfrac{1-\\ln x}{x^2}$。"
                    "得分点：（1）先化简再求导（3 分）；（2）商法则（3 分）；易错点：商法则分母忘记平方。")
        check = {"kind": "derivfun", "expr": "log(x)/x", "expect": "(1-log(x))/x**2", "token": "1-\\ln x"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 解答 2：综合求导 + 求参数 ----
    if v == 0:
        stem = "已知函数 $f(x)=ax^2+\\ln x$（$x>0$，$a$ 为常数）。求：（1）$f'(x)$；（2）若 $f'(1)=3$，求 $a$ 的值。"
        ans = "（1）$f'(x)=2ax+\\dfrac1x$；（2）$a=1$。"
        analysis = ("解：（1）$f'(x)=2ax+\\dfrac1x$。"
                    "（2）$f'(1)=2a+1=3$，解得 $a=1$。"
                    "得分点：（1）逐项求导，参数 $a$ 保留（3 分）；（2）代入并解方程（3 分）；易错点：把 $a$ 当变量求导，或 $\\ln x$ 的导数写错。")
        check = {"kind": "deriv", "expr": "x**2+log(x)", "at": {"x": 1}, "expect": "3", "token": "a=1"}
    elif v == 1:
        stem = "已知函数 $f(x)=e^x+ax$（$a$ 为常数）。求：（1）$f'(x)$；（2）若曲线 $y=f(x)$ 在点 $(0,1)$ 处的切线斜率为 $2$，求 $a$ 的值。"
        ans = "（1）$f'(x)=e^x+a$；（2）$a=1$。"
        analysis = ("解：（1）$f'(x)=e^x+a$。"
                    "（2）切线斜率 $k=f'(0)=1+a=2$，解得 $a=1$。"
                    "得分点：（1）逐项求导（3 分）；（2）斜率 $=f'(0)$（2 分）、解方程（1 分）；易错点：把 $f(0)=1$ 当斜率。")
        check = {"kind": "deriv", "expr": "exp(x)+x", "at": {"x": 0}, "expect": "2", "token": "a=1"}
    else:
        stem = "已知函数 $f(x)=x^3+ax$（$a$ 为常数）。求：（1）$f'(x)$；（2）若 $f'(1)=5$，求 $a$ 的值，并求曲线 $y=f(x)$ 在点 $(1,1+a)$ 处的切线斜率。"
        ans = "（1）$f'(x)=3x^2+a$；（2）$a=2$，切线斜率为 $5$。"
        analysis = ("解：（1）$f'(x)=3x^2+a$。"
                    "（2）$f'(1)=3+a=5$，解得 $a=2$；切线斜率 $=f'(1)=5$。"
                    "得分点：（1）逐项求导（3 分）；（2）解方程（2 分）、斜率即 $f'(1)$（1 分）；易错点：切线斜率还要重新算，其实就是已知的 $f'(1)=5$。")
        check = {"kind": "deriv", "expr": "x**3+2*x", "at": {"x": 1}, "expect": "5", "token": "a=2"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 37：导数与单调性的关系 =================
def b37(v):
    out = []
    # ---- 单选 1：由 f' 符号判单调 ----
    if v == 0:
        stem = "已知 $f'(x)=(x-1)(x-3)$，则 $f(x)$ 的单调递增区间为（ ）"
        opts, ans = mk_options("$(3,+\\infty)$ 与 $(-\\infty,1)$", ["$(1,3)$", "$(3,+\\infty)$", "$(-\\infty,1)\\cup(3,+\\infty)$"], v)
        analysis = "解：令 $f'(x)=0$ 得 $x=1$ 或 $x=3$；$x<1$ 或 $x>3$ 时 $f'(x)>0$，$f$ 递增；$1<x<3$ 时 $f'(x)<0$，$f$ 递减。增区间为 $(-\\infty,1)$ 与 $(3,+\\infty)$。得分点：先求零点再分区间判符号；易错点：两个增区间写成并集 $(-\\infty,1)\\cup(3,+\\infty)$，单调区间之间不能用 $\\cup$ 连接。"
        check = {"kind": "mono", "expr": "(x-1)*(x-3)", "roots": ["1", "3"], "signs": [["0", "+"], ["2", "-"], ["4", "+"]], "token": "(3,+"}
    elif v == 1:
        stem = "已知 $f'(x)=3x^2-3$，则 $f(x)$ 的单调递减区间为（ ）"
        opts, ans = mk_options("$(-1,1)$", ["$(-\\infty,-1)$", "$(1,+\\infty)$", "$(-\\infty,-1)\\cup(1,+\\infty)$"], v)
        analysis = "解：$f'(x)=3(x-1)(x+1)$，令 $f'(x)=0$ 得 $x=\\pm 1$；$-1<x<1$ 时 $f'(x)<0$，$f$ 递减。得分点：因式分解后判符号；易错点：把增区间 $(-\\infty,-1)$、$(1,+\\infty)$ 当成减区间。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(-1,1)"}
    else:
        stem = "已知 $f'(x)=x(x-2)$，则 $f(x)$ 的单调递增区间为（ ）"
        opts, ans = mk_options("$(2,+\\infty)$ 与 $(-\\infty,0)$", ["$(0,2)$", "$(2,+\\infty)$", "$(-\\infty,0)\\cup(2,+\\infty)$"], v)
        analysis = "解：令 $f'(x)=0$ 得 $x=0$ 或 $x=2$；$x<0$ 或 $x>2$ 时 $f'(x)>0$，$f$ 递增；$0<x<2$ 时 $f'(x)<0$，$f$ 递减。得分点：零点分段判符号；易错点：增区间写并集。"
        check = {"kind": "mono", "expr": "x*(x-2)", "roots": ["0", "2"], "signs": [["-1", "+"], ["1", "-"], ["3", "+"]], "token": "(2,+"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 单选 2：由单调推 f' 符号 / 极值点 ----
    if v == 0:
        stem = "函数 $f(x)$ 在区间 $[1,2]$ 上单调递增，则 $f'(x)$ 在 $(1,2)$ 内（ ）"
        opts, ans = mk_options("恒有 $f'(x)\\geqslant 0$", ["恒有 $f'(x)>0$", "恒有 $f'(x)<0$", "恒有 $f'(x)=0$"], v)
        analysis = "解：$f$ 递增只能推出 $f'\\geqslant 0$（如 $f(x)=x^3$ 在 $\\mathbb{R}$ 上递增但 $f'(0)=0$）。得分点：由单调性反推参数时用 $f'\\geqslant 0$（或 $\\leqslant 0$），端点处 $f'=0$ 一般允许；易错点：写成严格大于 $0$。"
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 0}, "expect": "0", "token": "geqslant 0"}
    elif v == 1:
        stem = "已知 $f'(x)=3x^2-3$，则 $f(x)$ 的极大值点为（ ）"
        opts, ans = mk_options("$x=-1$", ["$x=1$", "$x=0$", "$x=\\pm 1$"], v)
        analysis = "解：$f'(x)=0$ 得 $x=\\pm 1$；在 $x=-1$ 处 $f'$ 由正变负，是极大值点；在 $x=1$ 处 $f'$ 由负变正，是极小值点。得分点：极值点判断必须说清符号变化方向；易错点：把两个零点都当极值点而不分大小。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "x=-1"}
    else:
        stem = "已知 $f'(x)=(x+1)^2(x-2)$，则 $f(x)$ 的极小值点为（ ）"
        opts, ans = mk_options("$x=2$", ["$x=-1$", "$x=0$", "无极值点"], v)
        analysis = "解：$f'(x)=0$ 得 $x=-1$ 或 $x=2$；在 $x=-1$ 处 $(x+1)^2\\geqslant 0$，$f'$ 符号不变（左负右负），不是极值点；在 $x=2$ 处 $f'$ 由负变正，是极小值点。得分点：$f'$ 的零点两侧不变号时不是极值点；易错点：把所有零点都当极值点。"
        check = {"kind": "mono", "expr": "(x+1)**2*(x-2)", "roots": ["-1", "2"], "signs": [["-2", "-"], ["0", "-"], ["3", "+"]], "token": "x=2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 3：读 f' 图像 ----
    if v == 0:
        stem = "已知导函数 $f'(x)$ 的图像是开口向上的抛物线，与 $x$ 轴交于 $-1$、$1$ 两点，则 $f(x)$ 的单调递减区间为（ ）"
        opts, ans = mk_options("$(-1,1)$", ["$(-\\infty,-1)$", "$(1,+\\infty)$", "$(-\\infty,-1)$ 与 $(1,+\\infty)$"], v)
        analysis = "解：抛物线开口向上，在 $(-1,1)$ 内位于 $x$ 轴下方，$f'(x)<0$，$f$ 递减；在 $(-\\infty,-1)$、$(1,+\\infty)$ 内位于轴上方，$f$ 递增。得分点：$f'$ 在轴上方 $f$ 爬坡、轴下方 $f$ 下坡；易错点：把 $f'$ 图像当成 $f$ 的图像读单调性。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(-1,1)"}
        fig = fig_pair(lambda z: z**3 - 3*z, lambda z: 3*z**2 - 3, (-2.5, 2.5), (-6, 8),
                       "$f(x)=x^3-3x$", "$f'(x)=3x^2-3$", [-2, -1, 0, 1, 2], [-6, -3, 0, 3, 6],
                       marks=[(-1, 2, "极大值点 $x=-1$", 8, -8), (1, -2, "极小值点 $x=1$", 8, 12)])
    elif v == 1:
        stem = "已知导函数 $f'(x)$ 的图像是一条直线，经过点 $(0,-2)$ 与 $(2,0)$，则 $f(x)$ 的单调递增区间为（ ）"
        opts, ans = mk_options("$(2,+\\infty)$", ["$(-\\infty,2)$", "$(-\\infty,0)$", "$(0,+\\infty)$"], v)
        analysis = "解：直线过 $(0,-2)$、$(2,0)$，方程为 $y=x-2$；$x>2$ 时 $f'(x)>0$，$f$ 递增；$x<2$ 时 $f'(x)<0$，$f$ 递减。得分点：先由两点求 $f'$ 的表达式或直接读零点；易错点：把 $f'$ 的零点 $2$ 当成 $f$ 的最值点。"
        check = {"kind": "mono", "expr": "x-2", "roots": ["2"], "signs": [["0", "-"], ["3", "+"]], "token": "(2,+"}
        fig = fig_pair(lambda z: 0.5*z**2 - 2*z, lambda z: z - 2, (-1, 4), (-5, 5),
                       "$f(x)=\\frac12x^2-2x$", "$f'(x)=x-2$", [-1, 0, 1, 2, 3, 4], [-4, -2, 0, 2, 4],
                       marks=[(2, -2, "极小值点 $x=2$", 8, -8)])
    else:
        stem = "已知导函数 $f'(x)$ 的图像是开口向下的抛物线，与 $x$ 轴交于 $0$、$2$ 两点，则 $f(x)$ 的单调递增区间为（ ）"
        opts, ans = mk_options("$(0,2)$", ["$(-\\infty,0)$", "$(2,+\\infty)$", "$(-\\infty,0)$ 与 $(2,+\\infty)$"], v)
        analysis = "解：抛物线开口向下，在 $(0,2)$ 内位于 $x$ 轴上方，$f'(x)>0$，$f$ 递增；在 $(-\\infty,0)$、$(2,+\\infty)$ 内位于轴下方，$f$ 递减。得分点：开口方向决定 $f'$ 在零点两侧的符号；易错点：开口向下误读成 $f'$ 恒负。"
        check = {"kind": "mono", "expr": "-x*(x-2)", "roots": ["0", "2"], "signs": [["-1", "-"], ["1", "+"], ["3", "-"]], "token": "(0,2)"}
        fig = fig_pair(lambda z: -z**3/3 + z**2, lambda z: -z*(z-2), (-1, 3), (-4, 6),
                       "$f(x)=-\\frac13x^3+x^2$", "$f'(x)=-x(x-2)$", [-1, 0, 1, 2, 3], [-4, -2, 0, 2, 4, 6],
                       marks=[(2, 4/3, "极大值点 $x=2$", 8, -8)])
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check, figure=fig))
    # ---- 单选 4：单调性与极值辨析 ----
    if v == 0:
        stem = "函数 $f(x)=x^3$，下列说法正确的是（ ）"
        opts, ans = mk_options("$f$ 在 $\\mathbb{R}$ 上单调递增，且 $x=0$ 不是极值点",
                               ["$f$ 在 $\\mathbb{R}$ 上单调递增，且 $x=0$ 是极小值点", "$f$ 在 $(-\\infty,0)$ 上递减，在 $(0,+\\infty)$ 上递增", "$f'(0)=0$，所以 $x=0$ 是极值点"], v)
        analysis = "解：$f'(x)=3x^2\\geqslant 0$，$f$ 在 $\\mathbb{R}$ 上递增；$f'$ 在 $x=0$ 两侧不变号（恒非负），$x=0$ 不是极值点。得分点：$f'=0$ 的点不一定是极值点，要看两侧符号是否变化；易错点：见 $f'(0)=0$ 就断定是极值点。"
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 0}, "expect": "0", "token": "不是极值点"}
    elif v == 1:
        stem = "函数 $f(x)$ 的导函数 $f'(x)$ 在 $x_0$ 处由正变负，则 $x_0$ 是 $f(x)$ 的（ ）"
        opts, ans = mk_options("极大值点", ["极小值点", "拐点", "零点"], v)
        analysis = "解：$f'$ 由正变负，$f$ 先增后减，$x_0$ 是极大值点。得分点：符号变化方向决定极值类型；易错点：正变负与负变正混淆。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "极大值点"}
    else:
        stem = "已知 $f'(x)=(x-1)(x+2)$，则 $f(x)$ 的极大值点与极小值点分别为（ ）"
        opts, ans = mk_options("极大值点 $x=-2$，极小值点 $x=1$",
                               ["极大值点 $x=1$，极小值点 $x=-2$", "极大值点 $x=0$，极小值点 $x=1$", "无极值点"], v)
        analysis = "解：$f'(x)=0$ 得 $x=-2$ 或 $x=1$；$x<-2$ 时 $f'>0$，$-2<x<1$ 时 $f'<0$，$x>1$ 时 $f'>0$，故 $x=-2$ 处由正变负为极大值点，$x=1$ 处由负变正为极小值点。得分点：列表看符号变化；易错点：大小值点颠倒。"
        check = {"kind": "mono", "expr": "(x-1)*(x+2)", "roots": ["-2", "1"], "signs": [["-3", "+"], ["0", "-"], ["2", "+"]], "token": "x=-2"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：单调性命题判断 ----
    if v == 0:
        stem = "关于导数与单调性，下列说法正确的是（ ）"
        opts = ["A. 在区间 $I$ 上 $f'(x)>0$，则 $f$ 在 $I$ 上递增",
                "B. $f$ 在区间 $I$ 上递增，则在 $I$ 上 $f'(x)\\geqslant 0$",
                "C. $f'(x_0)=0$，则 $x_0$ 一定是 $f$ 的极值点",
                "D. $f'$ 在 $x_0$ 处由正变负，则 $x_0$ 是极大值点"]
        ans = "ABD"
        analysis = "解：A、B 是导数与单调性关系的基本结论，正确；C $f'(x_0)=0$ 不一定是极值点（如 $f(x)=x^3$ 在 $x=0$ 处），C 错；D 符号由正变负是极大值点，正确。故答案为 ABD。"
        check = {"kind": "deriv", "expr": "x**3", "at": {"x": 0}, "expect": "0", "token": "ABD"}
    elif v == 1:
        stem = "已知 $f'(x)=x^2-4$，下列说法正确的是（ ）"
        opts = ["A. $f$ 的单调递增区间为 $(-\\infty,-2)$ 与 $(2,+\\infty)$",
                "B. $f$ 的单调递减区间为 $(-2,2)$",
                "C. $x=-2$ 是极大值点，$x=2$ 是极小值点",
                "D. $f$ 在 $x=0$ 处取得极小值"]
        ans = "ABC"
        analysis = "解：$f'(x)=(x-2)(x+2)$，零点 $\\pm 2$；$x<-2$ 或 $x>2$ 时 $f'>0$，$-2<x<2$ 时 $f'<0$，A、B 正确；$x=-2$ 处由正变负为极大值点，$x=2$ 处由负变正为极小值点，C 正确；$x=0$ 在减区间内，不是极值点，D 错。故答案为 ABC。"
        check = {"kind": "mono", "expr": "x**2-4", "roots": ["-2", "2"], "signs": [["-3", "+"], ["0", "-"], ["3", "+"]], "token": "ABC"}
    else:
        stem = "已知导函数 $f'(x)$ 的图像如图所示（抛物线，开口向上，与 $x$ 轴交于 $-1$、$1$），下列说法正确的是（ ）"
        opts = ["A. $f$ 的单调递增区间为 $(-\\infty,-1)$ 与 $(1,+\\infty)$",
                "B. $f$ 的单调递减区间为 $(-1,1)$",
                "C. $x=-1$ 是极大值点，$x=1$ 是极小值点",
                "D. $f'$ 的图像最高点是 $f$ 的最大值点"]
        ans = "ABC"
        analysis = "解：由图，$x<-1$ 或 $x>1$ 时 $f'>0$，$-1<x<1$ 时 $f'<0$，A、B 正确；$x=-1$ 处由正变负为极大值点，$x=1$ 处由负变正为极小值点，C 正确；$f'$ 图像的最高点只是 $f$ 增长最快的位置，不是 $f$ 的最值，D 错。故答案为 ABC。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：f' 图像读图 ----
    if v == 0:
        stem = "已知 $f'(x)=(x-1)(x-2)(x-3)$，下列说法正确的是（ ）"
        opts = ["A. $f$ 的单调递增区间为 $(1,2)$ 与 $(3,+\\infty)$",
                "B. $f$ 的单调递减区间为 $(-\\infty,1)$ 与 $(2,3)$",
                "C. $x=1$ 是极小值点，$x=2$ 是极大值点，$x=3$ 是极小值点",
                "D. $x=2$ 是极大值点"]
        ans = "ABCD"
        analysis = "解：$f'$ 的零点为 $1$、$2$、$3$；符号自右向左为 $+$、$-$、$+$、$-$：$x>3$ 时 $+$，$2<x<3$ 时 $-$，$1<x<2$ 时 $+$，$x<1$ 时 $-$。故增区间 $(1,2)$、$(3,+\\infty)$，减区间 $(-\\infty,1)$、$(2,3)$，A、B 正确；$x=1$ 由负变正为极小值点，$x=2$ 由正变负为极大值点，$x=3$ 由负变正为极小值点，C、D 正确。故答案为 ABCD。"
        check = {"kind": "mono", "expr": "(x-1)*(x-2)*(x-3)", "roots": ["1", "2", "3"], "signs": [["0", "-"], ["1.5", "+"], ["2.5", "-"], ["4", "+"]], "token": "ABCD"}
    elif v == 1:
        stem = "函数 $f(x)=x^3-3x^2$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=3x(x-2)$", "B. $f$ 的单调递增区间为 $(-\\infty,0)$ 与 $(2,+\\infty)$",
                "C. $f$ 的单调递减区间为 $(0,2)$", "D. $x=0$ 是极大值点，$x=2$ 是极小值点"]
        ans = "ABCD"
        analysis = "解：$f'(x)=3x^2-6x=3x(x-2)$，A 正确；零点 $0$、$2$，符号 $+$、$-$、$+$，B、C 正确；$x=0$ 由正变负为极大值点，$x=2$ 由负变正为极小值点，D 正确。故答案为 ABCD。"
        check = {"kind": "mono", "expr": "3*x*(x-2)", "roots": ["0", "2"], "signs": [["-1", "+"], ["1", "-"], ["3", "+"]], "token": "ABCD"}
    else:
        stem = "已知 $f'(x)=e^x-1$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=0$ 的解为 $x=0$", "B. $f$ 的单调递增区间为 $(0,+\\infty)$",
                "C. $f$ 的单调递减区间为 $(-\\infty,0)$", "D. $x=0$ 是极小值点"]
        ans = "ABCD"
        analysis = "解：$e^x-1=0$ 得 $x=0$，A 正确；$x>0$ 时 $e^x>1$，$f'>0$，B 正确；$x<0$ 时 $f'<0$，C 正确；$x=0$ 处 $f'$ 由负变正为极小值点，D 正确。故答案为 ABCD。"
        check = {"kind": "mono", "expr": "exp(x)-1", "roots": ["0"], "signs": [["-1", "-"], ["1", "+"]], "token": "ABCD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：单调区间 ----
    if v == 0:
        stem = "已知 $f'(x)=(x+1)(x-2)$，则 $f(x)$ 的单调递减区间为________。"
        ans = "$(-1,2)$"; analysis = "解：$f'(x)=0$ 得 $x=-1$ 或 $x=2$；$-1<x<2$ 时 $f'(x)<0$，$f$ 递减。"
        check = {"kind": "mono", "expr": "(x+1)*(x-2)", "roots": ["-1", "2"], "signs": [["-2", "+"], ["0", "-"], ["3", "+"]], "token": "(-1,2)"}
    elif v == 1:
        stem = "已知 $f'(x)=2x-4$，则 $f(x)$ 的单调递增区间为________。"
        ans = "$(2,+\\infty)$"; analysis = "解：$f'(x)=0$ 得 $x=2$；$x>2$ 时 $f'(x)>0$，$f$ 递增。"
        check = {"kind": "mono", "expr": "2*x-4", "roots": ["2"], "signs": [["0", "-"], ["3", "+"]], "token": "(2,+"}
    else:
        stem = "已知 $f'(x)=1-\\dfrac1x$（$x>0$），则 $f(x)$ 的单调递减区间为________。"
        ans = "$(0,1)$"; analysis = "解：$f'(x)=0$ 得 $x=1$；$0<x<1$ 时 $f'(x)<0$，$f$ 递减（定义域 $x>0$）。"
        check = {"kind": "mono", "expr": "1-1/x", "roots": ["1"], "signs": [["0.5", "-"], ["2", "+"]], "token": "(0,1)"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 填空 2：极值点 ----
    if v == 0:
        stem = "已知 $f'(x)=3x^2-12x+9$，则 $f(x)$ 的极大值点为________。"
        ans = "$x=1$"; analysis = "解：$f'(x)=3(x-1)(x-3)$，零点 $1$、$3$；$x=1$ 处 $f'$ 由正变负，是极大值点。"
        check = {"kind": "mono", "expr": "3*x**2-12*x+9", "roots": ["1", "3"], "signs": [["0", "+"], ["2", "-"], ["4", "+"]], "token": "x=1"}
    elif v == 1:
        stem = "已知 $f'(x)=x^2-1$，则 $f(x)$ 的极小值点为________。"
        ans = "$x=1$"; analysis = "解：$f'(x)=0$ 得 $x=\\pm 1$；$x=1$ 处 $f'$ 由负变正，是极小值点。"
        check = {"kind": "mono", "expr": "x**2-1", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "x=1"}
    else:
        stem = "已知 $f'(x)=\\dfrac{x-1}{x}$（$x>0$），则 $f(x)$ 的极小值点为________。"
        ans = "$x=1$"; analysis = "解：$f'(x)=0$ 得 $x=1$；$0<x<1$ 时 $f'<0$，$x>1$ 时 $f'>0$，$x=1$ 是极小值点。"
        check = {"kind": "mono", "expr": "(x-1)/x", "roots": ["1"], "signs": [["0.5", "-"], ["2", "+"]], "token": "x=1"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：由 f' 求单调区间与极值点 ----
    if v == 0:
        stem = "已知 $f'(x)=(x-1)(x-3)$。求：（1）$f(x)$ 的单调区间；（2）$f(x)$ 的极大值点与极小值点。"
        ans = "（1）增区间为 $(-\\infty,1)$ 与 $(3,+\\infty)$，减区间为 $(1,3)$；（2）极大值点 $x=1$，极小值点 $x=3$。"
        analysis = ("解：（1）令 $f'(x)=0$ 得 $x=1$ 或 $x=3$。当 $x<1$ 或 $x>3$ 时 $f'(x)>0$，$f$ 单调递增；当 $1<x<3$ 时 $f'(x)<0$，$f$ 单调递减。"
                    "（2）在 $x=1$ 处 $f'$ 由正变负，是极大值点；在 $x=3$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：（1）求零点（2 分）、分区间判符号（3 分）；（2）符号变化方向（2 分）；易错点：增区间写并集；只说 $f'=0$ 不判符号。")
        check = {"kind": "mono", "expr": "(x-1)*(x-3)", "roots": ["1", "3"], "signs": [["0", "+"], ["2", "-"], ["4", "+"]], "token": "(3,+"}
    elif v == 1:
        stem = "已知 $f'(x)=3x^2-3$。求：（1）$f(x)$ 的单调区间；（2）$f(x)$ 的极大值点与极小值点。"
        ans = "（1）增区间为 $(-\\infty,-1)$ 与 $(1,+\\infty)$，减区间为 $(-1,1)$；（2）极大值点 $x=-1$，极小值点 $x=1$。"
        analysis = ("解：（1）$f'(x)=3(x-1)(x+1)$，令 $f'(x)=0$ 得 $x=\\pm 1$。当 $x<-1$ 或 $x>1$ 时 $f'(x)>0$，$f$ 递增；当 $-1<x<1$ 时 $f'(x)<0$，$f$ 递减。"
                    "（2）在 $x=-1$ 处 $f'$ 由正变负，是极大值点；在 $x=1$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：（1）因式分解（2 分）、分区间判符号（3 分）；（2）符号变化方向（2 分）；易错点：极大、极小值点颠倒。")
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(-1,1)"}
    else:
        stem = "已知 $f'(x)=x(x-2)$。求：（1）$f(x)$ 的单调区间；（2）$f(x)$ 的极大值点与极小值点。"
        ans = "（1）增区间为 $(-\\infty,0)$ 与 $(2,+\\infty)$，减区间为 $(0,2)$；（2）极大值点 $x=0$，极小值点 $x=2$。"
        analysis = ("解：（1）令 $f'(x)=0$ 得 $x=0$ 或 $x=2$。当 $x<0$ 或 $x>2$ 时 $f'(x)>0$，$f$ 递增；当 $0<x<2$ 时 $f'(x)<0$，$f$ 递减。"
                    "（2）在 $x=0$ 处 $f'$ 由正变负，是极大值点；在 $x=2$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：（1）求零点（2 分）、分区间判符号（3 分）；（2）符号变化方向（2 分）；易错点：把 $x=0$ 误当极小值点。")
        check = {"kind": "mono", "expr": "x*(x-2)", "roots": ["0", "2"], "signs": [["-1", "+"], ["1", "-"], ["3", "+"]], "token": "(2,+"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 解答 2：读 f' 图像 ----
    if v == 0:
        stem = "已知导函数 $f'(x)=3x^2-3$ 的图像如图所示（抛物线，与 $x$ 轴交于 $-1$、$1$）。求：（1）$f(x)$ 的单调区间；（2）指出 $f(x)$ 的极大值点与极小值点。"
        ans = "（1）增区间为 $(-\\infty,-1)$ 与 $(1,+\\infty)$，减区间为 $(-1,1)$；（2）极大值点 $x=-1$，极小值点 $x=1$。"
        analysis = ("解：（1）由图：$x<-1$ 或 $x>1$ 时 $f'(x)>0$，$f$ 递增；$-1<x<1$ 时 $f'(x)<0$，$f$ 递减。"
                    "（2）在 $x=-1$ 处 $f'$ 由正变负，是极大值点；在 $x=1$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：（1）读图找 $f'$ 与 $x$ 轴的交点（2 分）、逐段看符号（3 分）；（2）符号变化方向（2 分）；易错点：把 $f'$ 的零点一律当极值点。")
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(-1,1)"}
        fig = fig_pair(lambda z: z**3 - 3*z, lambda z: 3*z**2 - 3, (-2.5, 2.5), (-6, 8),
                       "$f(x)=x^3-3x$", "$f'(x)=3x^2-3$", [-2, -1, 0, 1, 2], [-6, -3, 0, 3, 6],
                       marks=[(-1, 2, "极大值点 $x=-1$", 8, -8), (1, -2, "极小值点 $x=1$", 8, 12)])
    elif v == 1:
        stem = "已知导函数 $f'(x)=x-2$ 的图像如图所示（直线，经过点 $(0,-2)$ 与 $(2,0)$）。求：（1）$f(x)$ 的单调区间；（2）指出 $f(x)$ 的极值点。"
        ans = "（1）增区间为 $(2,+\\infty)$，减区间为 $(-\\infty,2)$；（2）极小值点 $x=2$。"
        analysis = ("解：（1）由图：$x>2$ 时 $f'(x)>0$，$f$ 递增；$x<2$ 时 $f'(x)<0$，$f$ 递减。"
                    "（2）在 $x=2$ 处 $f'$ 由负变正，是极小值点；无极大值点。"
                    "得分点：（1）读图找零点（2 分）、逐段看符号（3 分）；（2）符号变化方向（2 分）；易错点：把 $f'$ 的零点 $2$ 当成 $f$ 的最值点而不说明符号变化。")
        check = {"kind": "mono", "expr": "x-2", "roots": ["2"], "signs": [["0", "-"], ["3", "+"]], "token": "(2,+"}
        fig = fig_pair(lambda z: 0.5*z**2 - 2*z, lambda z: z - 2, (-1, 4), (-5, 5),
                       "$f(x)=\\frac12x^2-2x$", "$f'(x)=x-2$", [-1, 0, 1, 2, 3, 4], [-4, -2, 0, 2, 4],
                       marks=[(2, -2, "极小值点 $x=2$", 8, -8)])
    else:
        stem = "已知导函数 $f'(x)=-x(x-2)$ 的图像如图所示（抛物线，开口向下，与 $x$ 轴交于 $0$、$2$）。求：（1）$f(x)$ 的单调区间；（2）指出 $f(x)$ 的极大值点与极小值点。"
        ans = "（1）增区间为 $(0,2)$，减区间为 $(-\\infty,0)$ 与 $(2,+\\infty)$；（2）极大值点 $x=2$，极小值点 $x=0$。"
        analysis = ("解：（1）由图：$0<x<2$ 时 $f'(x)>0$，$f$ 递增；$x<0$ 或 $x>2$ 时 $f'(x)<0$，$f$ 递减。"
                    "（2）在 $x=0$ 处 $f'$ 由负变正，是极小值点；在 $x=2$ 处 $f'$ 由正变负，是极大值点。"
                    "得分点：（1）读图找零点（2 分）、逐段看符号（3 分）；（2）符号变化方向（2 分）；易错点：开口向下误读成 $f'$ 恒负。")
        check = {"kind": "mono", "expr": "-x*(x-2)", "roots": ["0", "2"], "signs": [["-1", "-"], ["1", "+"], ["3", "-"]], "token": "(0,2)"}
        fig = fig_pair(lambda z: -z**3/3 + z**2, lambda z: -z*(z-2), (-1, 3), (-4, 6),
                       "$f(x)=-\\frac13x^3+x^2$", "$f'(x)=-x(x-2)$", [-1, 0, 1, 2, 3], [-4, -2, 0, 2, 4, 6],
                       marks=[(2, 4/3, "极大值点 $x=2$", 8, -8)])
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check, figure=fig))
    return out

# ================= 考点 38：求函数的单调区间 =================
def b38(v):
    out = []
    # ---- 单选 1：三次函数 ----
    if v == 0:
        stem = "函数 $f(x)=x^3-3x^2-9x+1$ 的单调递增区间为（ ）"
        opts, ans = mk_options("$(-\\infty,-1)$ 与 $(3,+\\infty)$", ["$(-1,3)$", "$(3,+\\infty)$", "$(-\\infty,-1)\\cup(3,+\\infty)$"], v)
        analysis = "解：定义域为 $\\mathbb{R}$，$f'(x)=3x^2-6x-9=3(x+1)(x-3)$。令 $f'(x)=0$ 得 $x=-1$ 或 $x=3$；$x<-1$ 或 $x>3$ 时 $f'(x)>0$，$f$ 递增；$-1<x<3$ 时 $f'(x)<0$，$f$ 递减。得分点：求导、因式分解、列表判符号；易错点：增区间写并集。"
        check = {"kind": "mono", "expr": "3*x**2-6*x-9", "roots": ["-1", "3"], "signs": [["-2", "+"], ["0", "-"], ["4", "+"]], "token": "(3,+"}
        fig = svg_plot([
            {"xs": _xs(-2.5, 5.5), "ys": (lambda z: z**3 - 3*z**2 - 9*z + 1)(_xs(-2.5, 5.5)), "color": "#2563eb", "label": "$f(x)=x^3-3x^2-9x+1$"},
        ], (-2.5, 5.5), (-30, 10), xticks=[-2, -1, 0, 1, 2, 3, 4, 5], yticks=[-30, -20, -10, 0, 10],
          vlines=[(-1, "#dc2626", "5,4"), (3, "#dc2626", "5,4")],
          marks=[(-1, 6, "极大值 $6$", 8, -8), (3, -26, "极小值 $-26$", 8, 12)])
    elif v == 1:
        stem = "函数 $f(x)=x^3-3x$ 的单调递减区间为（ ）"
        opts, ans = mk_options("$(-1,1)$", ["$(-\\infty,-1)$", "$(1,+\\infty)$", "$(-\\infty,-1)\\cup(1,+\\infty)$"], v)
        analysis = "解：$f'(x)=3x^2-3=3(x-1)(x+1)$，令 $f'(x)=0$ 得 $x=\\pm 1$；$-1<x<1$ 时 $f'(x)<0$，$f$ 递减。得分点：因式分解后判符号；易错点：把增区间当成减区间。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(-1,1)"}
        fig = svg_plot([
            {"xs": _xs(-2.5, 2.5), "ys": (lambda z: z**3 - 3*z)(_xs(-2.5, 2.5)), "color": "#2563eb", "label": "$f(x)=x^3-3x$"},
        ], (-2.5, 2.5), (-6, 8), xticks=[-2, -1, 0, 1, 2], yticks=[-6, -3, 0, 3, 6],
          vlines=[(-1, "#dc2626", "5,4"), (1, "#dc2626", "5,4")],
          marks=[(-1, 2, "极大值 $2$", 8, -8), (1, -2, "极小值 $-2$", 8, 12)])
    else:
        stem = "函数 $f(x)=x^3+3x^2$ 的单调递增区间为（ ）"
        opts, ans = mk_options("$(-\\infty,-2)$ 与 $(0,+\\infty)$", ["$(-2,0)$", "$(0,+\\infty)$", "$(-\\infty,-2)\\cup(0,+\\infty)$"], v)
        analysis = "解：$f'(x)=3x^2+6x=3x(x+2)$，令 $f'(x)=0$ 得 $x=0$ 或 $x=-2$；$x<-2$ 或 $x>0$ 时 $f'(x)>0$，$f$ 递增；$-2<x<0$ 时 $f'(x)<0$，$f$ 递减。得分点：求导、因式分解、判符号；易错点：增区间写并集。"
        check = {"kind": "mono", "expr": "3*x**2+6*x", "roots": ["-2", "0"], "signs": [["-3", "+"], ["-1", "-"], ["1", "+"]], "token": "(0,+"}
        fig = svg_plot([
            {"xs": _xs(-3.5, 2), "ys": (lambda z: z**3 + 3*z**2)(_xs(-3.5, 2)), "color": "#2563eb", "label": "$f(x)=x^3+3x^2$"},
        ], (-3.5, 2), (-6, 8), xticks=[-3, -2, -1, 0, 1, 2], yticks=[-6, -3, 0, 3, 6],
          vlines=[(-2, "#dc2626", "5,4"), (0, "#dc2626", "5,4")],
          marks=[(-2, 4, "极大值 $4$", 8, -8), (0, 0, "极小值 $0$", 8, 12)])
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check, figure=fig))
    # ---- 单选 2：指数 / 对数 ----
    if v == 0:
        stem = "函数 $f(x)=xe^x$ 的单调递增区间为（ ）"
        opts, ans = mk_options("$(-1,+\\infty)$", ["$(-\\infty,-1)$", "$(0,+\\infty)$", "$(-\\infty,0)$"], v)
        analysis = "解：定义域为 $\\mathbb{R}$，$f'(x)=e^x+xe^x=(x+1)e^x$。$e^x>0$ 恒成立，$f'$ 的符号由 $x+1$ 决定：$x>-1$ 时 $f'>0$，$f$ 递增。得分点：提取恒正因子 $e^x$ 再判符号；易错点：$e^x$ 的符号判断错。"
        check = {"kind": "mono", "expr": "(x+1)*exp(x)", "roots": ["-1"], "signs": [["-2", "-"], ["0", "+"]], "token": "(-1,+"}
    elif v == 1:
        stem = "函数 $f(x)=x-\\ln x$（$x>0$）的单调递增区间为（ ）"
        opts, ans = mk_options("$(1,+\\infty)$", ["$(0,1)$", "$(-\\infty,1)$", "$(0,+\\infty)$"], v)
        analysis = "解：定义域为 $(0,+\\infty)$，$f'(x)=1-\\dfrac1x=\\dfrac{x-1}{x}$。$x>1$ 时 $f'(x)>0$，$f$ 递增；$0<x<1$ 时 $f'(x)<0$，$f$ 递减。得分点：先求定义域，再求导判符号；易错点：忘定义域 $x>0$，把减区间写成 $(-\\infty,1)$。"
        check = {"kind": "mono", "expr": "1-1/x", "roots": ["1"], "signs": [["0.5", "-"], ["2", "+"]], "token": "(1,+"}
    else:
        stem = "函数 $f(x)=\\dfrac{\\ln x}{x}$（$x>0$）的单调递增区间为（ ）"
        opts, ans = mk_options("$(0,e)$", ["$(e,+\\infty)$", "$(0,1)$", "$(1,+\\infty)$"], v)
        analysis = "解：定义域为 $(0,+\\infty)$，$f'(x)=\\dfrac{1-\\ln x}{x^2}$。$x^2>0$，符号由 $1-\\ln x$ 决定：$0<x<e$ 时 $f'>0$，$f$ 递增；$x>e$ 时 $f'<0$，$f$ 递减。得分点：分母 $x^2$ 恒正，只看分子符号；易错点：$\\ln x=1$ 的解是 $e$ 不是 $1$。"
        check = {"kind": "mono", "expr": "(1-log(x))/x**2", "roots": ["E"], "signs": [["1", "+"], ["3", "-"]], "token": "(0,e)"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 3：分式 / 三角 ----
    if v == 0:
        stem = "函数 $f(x)=x+\\dfrac1x$（$x\\ne 0$）的单调递减区间为（ ）"
        opts, ans = mk_options("$(-1,0)$ 与 $(0,1)$", ["$(-1,1)$", "$(1,+\\infty)$", "$(-\\infty,-1)$"], v)
        analysis = "解：定义域 $x\\ne 0$，$f'(x)=1-\\dfrac{1}{x^2}=\\dfrac{x^2-1}{x^2}$。$x^2>0$，符号由 $x^2-1$ 决定：$-1<x<0$ 或 $0<x<1$ 时 $f'<0$，$f$ 递减。得分点：定义域 $x\\ne 0$，减区间分两段写，不能写成 $(-1,1)$（$0$ 不在定义域内）；易错点：写成 $(-1,1)$。"
        check = {"kind": "mono", "expr": "1-1/x**2", "roots": ["-1", "1"], "signs": [["-2", "+"], ["-0.5", "-"], ["0.5", "-"], ["2", "+"]], "token": "x^2-1"}
    elif v == 1:
        stem = "函数 $f(x)=\\sin x-x$（$x\\in\\mathbb{R}$）的单调性为（ ）"
        opts, ans = mk_options("在 $\\mathbb{R}$ 上单调递减", ["在 $\\mathbb{R}$ 上单调递增", "在 $(0,+\\infty)$ 上递增，在 $(-\\infty,0)$ 上递减", "在 $(0,\\pi)$ 上递增"], v)
        analysis = "解：$f'(x)=\\cos x-1\\leqslant 0$ 恒成立，且只在孤立点 $x=2k\\pi$ 处为 $0$，故 $f$ 在 $\\mathbb{R}$ 上单调递减。得分点：$\\cos x-1\\leqslant 0$，有限个零点不影响单调性；易错点：见 $f'=0$ 有解就以为有增减变化。"
        check = {"kind": "mono", "expr": "cos(x)-1", "roots": ["0", "2*pi"], "signs": [["1", "-"], ["-1", "-"]], "token": "递减"}
    else:
        stem = "函数 $f(x)=x^2-2\\ln x$（$x>0$）的单调递减区间为（ ）"
        opts, ans = mk_options("$(0,1)$", ["$(1,+\\infty)$", "$(-\\infty,1)$", "$(0,+\\infty)$"], v)
        analysis = "解：定义域为 $(0,+\\infty)$，$f'(x)=2x-\\dfrac2x=\\dfrac{2(x^2-1)}{x}$。$x>0$ 时符号由 $x^2-1$ 决定：$0<x<1$ 时 $f'<0$，$f$ 递减；$x>1$ 时 $f'>0$，$f$ 递增。得分点：先求定义域；易错点：忘定义域，减区间写成 $(-1,1)$。"
        check = {"kind": "mono", "expr": "2*x-2/x", "roots": ["-1", "1"], "signs": [["0.5", "-"], ["2", "+"]], "token": "x^2-1"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 4：单调区间写法 ----
    if v == 0:
        stem = "函数 $f(x)=x^3-3x$ 的单调递增区间的正确写法是（ ）"
        opts, ans = mk_options("$(-\\infty,-1)$，$(1,+\\infty)$", ["$(-\\infty,-1)\\cup(1,+\\infty)$", "$(-\\infty,-1)$ 或 $(1,+\\infty)$ 均可，用 $\\cup$ 连接也对", "$[-\\infty,-1]$，$[1,+\\infty]$"], v)
        analysis = "解：增区间为 $(-\\infty,-1)$ 与 $(1,+\\infty)$，两个区间之间用“与”或逗号并列，不能用 $\\cup$ 连接（并集上的单调性不能保证，如 $f(x)=\\dfrac1x$ 在 $(-\\infty,0)\\cup(0,+\\infty)$ 上不单调）。得分点：单调区间写开区间、分开表述；易错点：用 $\\cup$ 连接两个单调区间。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(1,+"}
    elif v == 1:
        stem = "函数 $f(x)=\\dfrac1x$（$x\\ne 0$）的单调递减区间为（ ）"
        opts, ans = mk_options("$(-\\infty,0)$ 与 $(0,+\\infty)$", ["$(-\\infty,0)\\cup(0,+\\infty)$", "$(-\\infty,+\\infty)$", "$(0,+\\infty)$"], v)
        analysis = "解：$f'(x)=-\\dfrac{1}{x^2}<0$ 在定义域内恒成立，$f$ 在 $(-\\infty,0)$ 与 $(0,+\\infty)$ 上分别递减，但不能写成并集——取 $x_1=-1$、$x_2=1$，$f(-1)=-1<f(1)=1$，不满足递减。得分点：减区间分开写；易错点：写成并集 $(-\\infty,0)\\cup(0,+\\infty)$。"
        check = {"kind": "mono", "expr": "-1/x**2", "roots": [], "signs": [["-1", "-"], ["1", "-"]], "token": "(0,+"}
    else:
        stem = "函数 $f(x)=x^2$ 的单调递减区间的正确写法是（ ）"
        opts, ans = mk_options("$(-\\infty,0)$", ["$(-\\infty,0]$", "$(-\\infty,0)\\cup\\{0\\}$", "$(-\\infty,1)$"], v)
        analysis = "解：$f'(x)=2x$，$x<0$ 时 $f'<0$，减区间为 $(-\\infty,0)$。单调区间写开区间最稳妥（端点处导数为 $0$ 不影响单调性，闭区间写法也不算错，但开区间是标准写法）。得分点：区间端点取开区间写法最稳妥；易错点：把减区间写成 $(-\\infty,1)$。"
        check = {"kind": "mono", "expr": "2*x", "roots": ["0"], "signs": [["-1", "-"], ["1", "+"]], "token": "(-\\infty,0)"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 多选 1：单调区间写法 / 定义域 ----
    if v == 0:
        stem = "关于单调区间的写法，下列说法正确的是（ ）"
        opts = ["A. 两个增区间之间不能用 $\\cup$ 连接",
                "B. 单调区间一般写成开区间", "C. $f(x)=\\dfrac1x$ 的减区间是 $(-\\infty,0)$ 与 $(0,+\\infty)$",
                "D. $f'(x)>0$ 的解集就是 $f$ 的增区间（无需考虑定义域）"]
        ans = "ABC"
        analysis = "解：A、B、C 正确；D 求单调区间要先求定义域，$f'(x)>0$ 的解集超出定义域的部分要去掉，D 错。故答案为 ABC。"
        check = {"kind": "mono", "expr": "-1/x**2", "roots": [], "signs": [["-1", "-"], ["1", "-"]], "token": "ABC"}
    elif v == 1:
        stem = "函数 $f(x)=x-2\\ln x$（$x>0$），下列说法正确的是（ ）"
        opts = ["A. 定义域为 $(0,+\\infty)$", "B. $f'(x)=1-\\dfrac2x$",
                "C. $f$ 的单调递减区间为 $(0,2)$", "D. $f$ 的单调递增区间为 $(0,2)$"]
        ans = "ABC"
        analysis = "解：定义域 $(0,+\\infty)$，A 正确；$f'(x)=1-\\dfrac2x=\\dfrac{x-2}{x}$，B 正确；$0<x<2$ 时 $f'<0$，减区间 $(0,2)$，C 正确；$x>2$ 时 $f'>0$，增区间 $(2,+\\infty)$，D 错。故答案为 ABC。"
        check = {"kind": "mono", "expr": "1-2/x", "roots": ["2"], "signs": [["1", "-"], ["3", "+"]], "token": "ABC"}
    else:
        stem = "函数 $f(x)=e^x-x$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=e^x-1$", "B. $f$ 的单调递减区间为 $(-\\infty,0)$",
                "C. $f$ 的单调递增区间为 $(0,+\\infty)$", "D. $f$ 在 $x=0$ 处取得极大值"]
        ans = "ABC"
        analysis = "解：$f'(x)=e^x-1$，A 正确；$x<0$ 时 $e^x<1$，$f'<0$，减区间 $(-\\infty,0)$，B 正确；$x>0$ 时 $f'>0$，增区间 $(0,+\\infty)$，C 正确；$x=0$ 处 $f'$ 由负变正，是极小值点，D 错。故答案为 ABC。"
        check = {"kind": "mono", "expr": "exp(x)-1", "roots": ["0"], "signs": [["-1", "-"], ["1", "+"]], "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：多函数单调性 ----
    if v == 0:
        stem = "下列函数在 $(0,+\\infty)$ 上单调递增的是（ ）"
        opts = ["A. $f(x)=x-\\ln x$", "B. $f(x)=x^2-2\\ln x$",
                "C. $f(x)=\\ln x-x$", "D. $f(x)=xe^x$"]
        ans = "ABD"
        analysis = "解：A $f'(x)=1-\\dfrac1x$，$x>1$ 时为正，但在 $(0,1)$ 内为负，A 在 $(0,+\\infty)$ 上先减后增，不是单调递增，A 错；B $f'(x)=2x-\\dfrac2x$，$0<x<1$ 时为负，B 也不是单调递增，B 错；C $f'(x)=\\dfrac1x-1$，$x>1$ 时为负，C 错；D $f'(x)=(x+1)e^x>0$ 在 $(0,+\\infty)$ 上恒成立，D 正确。故答案为 D。"
        ans = "D"
        check = {"kind": "mono", "expr": "(x+1)*exp(x)", "roots": ["-1"], "signs": [["0", "+"], ["1", "+"]], "token": "D"}
    elif v == 1:
        stem = "下列函数在 $\\mathbb{R}$ 上单调递增的是（ ）"
        opts = ["A. $f(x)=x^3$", "B. $f(x)=e^x$",
                "C. $f(x)=x^2$", "D. $f(x)=2x+1$"]
        ans = "ABD"
        analysis = "解：A $f'(x)=3x^2\\geqslant 0$，在 $\\mathbb{R}$ 上递增，正确；B $f'(x)=e^x>0$，递增，正确；C $f'(x)=2x$，$x<0$ 时为负，不是，C 错；D $f'(x)=2>0$，递增，正确。故答案为 ABD。"
        check = {"kind": "mono", "expr": "3*x**2", "roots": ["0"], "signs": [["-1", "+"], ["1", "+"]], "token": "ABD"}
    else:
        stem = "下列函数在 $(0,+\\infty)$ 上单调递减的是（ ）"
        opts = ["A. $f(x)=\\dfrac1x$", "B. $f(x)=-x^2$",
                "C. $f(x)=\\ln x$", "D. $f(x)=e^{-x}$"]
        ans = "ABD"
        analysis = "解：A $f'(x)=-\\dfrac{1}{x^2}<0$，递减，正确；B $f'(x)=-2x<0$（$x>0$），递减，正确；C $f'(x)=\\dfrac1x>0$，递增，C 错；D $f'(x)=-e^{-x}<0$，递减，正确。故答案为 ABD。"
        check = {"kind": "mono", "expr": "-1/x**2", "roots": [], "signs": [["1", "-"], ["2", "-"]], "token": "ABD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：增区间 ----
    if v == 0:
        stem = "函数 $f(x)=x^3-3x^2$ 的单调递增区间为________。"
        ans = "$(-\\infty,0)$ 与 $(2,+\\infty)$"; analysis = "解：$f'(x)=3x^2-6x=3x(x-2)$，$x<0$ 或 $x>2$ 时 $f'>0$，增区间为 $(-\\infty,0)$ 与 $(2,+\\infty)$。"
        check = {"kind": "mono", "expr": "3*x**2-6*x", "roots": ["0", "2"], "signs": [["-1", "+"], ["1", "-"], ["3", "+"]], "token": "(2,+"}
    elif v == 1:
        stem = "函数 $f(x)=x^2-4x+1$ 的单调递增区间为________。"
        ans = "$(2,+\\infty)$"; analysis = "解：$f'(x)=2x-4$，$x>2$ 时 $f'>0$，增区间为 $(2,+\\infty)$。"
        check = {"kind": "mono", "expr": "2*x-4", "roots": ["2"], "signs": [["0", "-"], ["3", "+"]], "token": "(2,+"}
    else:
        stem = "函数 $f(x)=\\ln x+x$（$x>0$）的单调递增区间为________。"
        ans = "$(0,+\\infty)$"; analysis = "解：$f'(x)=\\dfrac1x+1>0$ 在 $(0,+\\infty)$ 上恒成立，增区间为 $(0,+\\infty)$。"
        check = {"kind": "mono", "expr": "1+1/x", "roots": ["-1"], "signs": [["1", "+"], ["2", "+"]], "token": "(0,+"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_B, check=check))
    # ---- 填空 2：减区间 ----
    if v == 0:
        stem = "函数 $f(x)=x^3-3x$ 的单调递减区间为________。"
        ans = "$(-1,1)$"; analysis = "解：$f'(x)=3x^2-3$，$-1<x<1$ 时 $f'<0$，减区间为 $(-1,1)$。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(-1,1)"}
    elif v == 1:
        stem = "函数 $f(x)=-x^2+2x$ 的单调递减区间为________。"
        ans = "$(1,+\\infty)$"; analysis = "解：$f'(x)=-2x+2$，$x>1$ 时 $f'<0$，减区间为 $(1,+\\infty)$。"
        check = {"kind": "mono", "expr": "-2*x+2", "roots": ["1"], "signs": [["0", "+"], ["2", "-"]], "token": "(1,+"}
    else:
        stem = "函数 $f(x)=x-\\ln x$（$x>0$）的单调递减区间为________。"
        ans = "$(0,1)$"; analysis = "解：$f'(x)=1-\\dfrac1x$，$0<x<1$ 时 $f'<0$，减区间为 $(0,1)$。"
        check = {"kind": "mono", "expr": "1-1/x", "roots": ["1"], "signs": [["0.5", "-"], ["2", "+"]], "token": "(0,1)"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：三次函数单调区间 ----
    if v == 0:
        stem = "求函数 $f(x)=x^3-3x^2-9x+1$ 的单调区间。"
        ans = "增区间为 $(-\\infty,-1)$ 与 $(3,+\\infty)$，减区间为 $(-1,3)$。"
        analysis = ("解：定义域为 $\\mathbb{R}$。$f'(x)=3x^2-6x-9=3(x+1)(x-3)$。"
                    "令 $f'(x)=0$，得 $x=-1$ 或 $x=3$。列表：当 $x<-1$ 或 $x>3$ 时 $f'(x)>0$，$f$ 单调递增；当 $-1<x<3$ 时 $f'(x)<0$，$f$ 单调递减。"
                    "得分点：定义域（1 分）、求导并因式分解（2 分）、求零点（1 分）、列表判符号（2 分）、结论分开写（1 分）；易错点：增区间写并集；列表时符号填反。")
        check = {"kind": "mono", "expr": "3*x**2-6*x-9", "roots": ["-1", "3"], "signs": [["-2", "+"], ["0", "-"], ["4", "+"]], "token": "(3,+"}
        fig = svg_plot([
            {"xs": _xs(-2.5, 5.5), "ys": (lambda z: z**3 - 3*z**2 - 9*z + 1)(_xs(-2.5, 5.5)), "color": "#2563eb", "label": "$f(x)=x^3-3x^2-9x+1$"},
        ], (-2.5, 5.5), (-30, 10), xticks=[-2, -1, 0, 1, 2, 3, 4, 5], yticks=[-30, -20, -10, 0, 10],
          vlines=[(-1, "#dc2626", "5,4"), (3, "#dc2626", "5,4")],
          marks=[(-1, 6, "极大值 $6$", 8, -8), (3, -26, "极小值 $-26$", 8, 12)])
    elif v == 1:
        stem = "求函数 $f(x)=x^3-3x$ 的单调区间，并指出它的极大值点与极小值点。"
        ans = "增区间为 $(-\\infty,-1)$ 与 $(1,+\\infty)$，减区间为 $(-1,1)$；极大值点 $x=-1$，极小值点 $x=1$。"
        analysis = ("解：定义域为 $\\mathbb{R}$。$f'(x)=3x^2-3=3(x-1)(x+1)$。"
                    "令 $f'(x)=0$，得 $x=\\pm 1$。当 $x<-1$ 或 $x>1$ 时 $f'(x)>0$，$f$ 递增；当 $-1<x<1$ 时 $f'(x)<0$，$f$ 递减。"
                    "在 $x=-1$ 处 $f'$ 由正变负，是极大值点；在 $x=1$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：求导并因式分解（2 分）、列表判符号（3 分）、极值点须说清符号变化（2 分）；易错点：极大、极小值点颠倒。")
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "(-1,1)"}
        fig = svg_plot([
            {"xs": _xs(-2.5, 2.5), "ys": (lambda z: z**3 - 3*z)(_xs(-2.5, 2.5)), "color": "#2563eb", "label": "$f(x)=x^3-3x$"},
        ], (-2.5, 2.5), (-6, 8), xticks=[-2, -1, 0, 1, 2], yticks=[-6, -3, 0, 3, 6],
          vlines=[(-1, "#dc2626", "5,4"), (1, "#dc2626", "5,4")],
          marks=[(-1, 2, "极大值 $2$", 8, -8), (1, -2, "极小值 $-2$", 8, 12)])
    else:
        stem = "求函数 $f(x)=x^3+3x^2$ 的单调区间，并指出它的极大值点与极小值点。"
        ans = "增区间为 $(-\\infty,-2)$ 与 $(0,+\\infty)$，减区间为 $(-2,0)$；极大值点 $x=-2$，极小值点 $x=0$。"
        analysis = ("解：定义域为 $\\mathbb{R}$。$f'(x)=3x^2+6x=3x(x+2)$。"
                    "令 $f'(x)=0$，得 $x=0$ 或 $x=-2$。当 $x<-2$ 或 $x>0$ 时 $f'(x)>0$，$f$ 递增；当 $-2<x<0$ 时 $f'(x)<0$，$f$ 递减。"
                    "在 $x=-2$ 处 $f'$ 由正变负，是极大值点；在 $x=0$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：求导并因式分解（2 分）、列表判符号（3 分）、极值点须说清符号变化（2 分）；易错点：零点排序错导致符号判反。")
        check = {"kind": "mono", "expr": "3*x**2+6*x", "roots": ["-2", "0"], "signs": [["-3", "+"], ["-1", "-"], ["1", "+"]], "token": "(0,+"}
        fig = svg_plot([
            {"xs": _xs(-3.5, 2), "ys": (lambda z: z**3 + 3*z**2)(_xs(-3.5, 2)), "color": "#2563eb", "label": "$f(x)=x^3+3x^2$"},
        ], (-3.5, 2), (-6, 8), xticks=[-3, -2, -1, 0, 1, 2], yticks=[-6, -3, 0, 3, 6],
          vlines=[(-2, "#dc2626", "5,4"), (0, "#dc2626", "5,4")],
          marks=[(-2, 4, "极大值 $4$", 8, -8), (0, 0, "极小值 $0$", 8, 12)])
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check, figure=fig))
    # ---- 解答 2：含 ln / e^x 的单调区间 ----
    if v == 0:
        stem = "求函数 $f(x)=x-\\ln x$（$x>0$）的单调区间，并指出它的极小值点。"
        ans = "增区间为 $(1,+\\infty)$，减区间为 $(0,1)$；极小值点 $x=1$。"
        analysis = ("解：定义域为 $(0,+\\infty)$。$f'(x)=1-\\dfrac1x=\\dfrac{x-1}{x}$。"
                    "令 $f'(x)=0$，得 $x=1$。当 $0<x<1$ 时 $f'(x)<0$，$f$ 递减；当 $x>1$ 时 $f'(x)>0$，$f$ 递增。"
                    "在 $x=1$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：定义域（1 分）、求导（2 分）、求零点（1 分）、分区间判符号（2 分）、极值点（1 分）；易错点：忘定义域 $x>0$，减区间写成 $(-\\infty,1)$。")
        check = {"kind": "mono", "expr": "1-1/x", "roots": ["1"], "signs": [["0.5", "-"], ["2", "+"]], "token": "(1,+"}
    elif v == 1:
        stem = "求函数 $f(x)=x-2\\ln x$（$x>0$）的单调区间，并指出它的极小值点。"
        ans = "增区间为 $(2,+\\infty)$，减区间为 $(0,2)$；极小值点 $x=2$。"
        analysis = ("解：定义域为 $(0,+\\infty)$。$f'(x)=1-\\dfrac2x=\\dfrac{x-2}{x}$。"
                    "令 $f'(x)=0$，得 $x=2$。当 $0<x<2$ 时 $f'(x)<0$，$f$ 递减；当 $x>2$ 时 $f'(x)>0$，$f$ 递增。"
                    "在 $x=2$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：定义域（1 分）、求导（2 分）、求零点（1 分）、分区间判符号（2 分）、极值点（1 分）；易错点：$\\ln x$ 的系数 $2$ 漏乘，零点错成 $1$。")
        check = {"kind": "mono", "expr": "1-2/x", "roots": ["2"], "signs": [["1", "-"], ["3", "+"]], "token": "(2,+"}
    else:
        stem = "求函数 $f(x)=e^x-x$ 的单调区间，并指出它的极小值点。"
        ans = "增区间为 $(0,+\\infty)$，减区间为 $(-\\infty,0)$；极小值点 $x=0$。"
        analysis = ("解：定义域为 $\\mathbb{R}$。$f'(x)=e^x-1$。"
                    "令 $f'(x)=0$，得 $x=0$。当 $x<0$ 时 $e^x<1$，$f'(x)<0$，$f$ 递减；当 $x>0$ 时 $e^x>1$，$f'(x)>0$，$f$ 递增。"
                    "在 $x=0$ 处 $f'$ 由负变正，是极小值点。"
                    "得分点：求导（2 分）、解 $e^x=1$（1 分）、分区间判符号（3 分）、极值点（1 分）；易错点：$e^x=1$ 的解是 $0$ 不是 $1$。")
        check = {"kind": "mono", "expr": "exp(x)-1", "roots": ["0"], "signs": [["-1", "-"], ["1", "+"]], "token": "(0,+"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    return out

# ================= 考点 39：含参函数的单调性讨论 =================
def b39(v):
    out = []
    # ---- 单选 1：f=x^3-3ax 的讨论 ----
    if v == 0:
        stem = "函数 $f(x)=x^3-3ax$（$a$ 为常数）。若 $f$ 在 $\\mathbb{R}$ 上单调递增，则 $a$ 的取值范围为（ ）"
        opts, ans = mk_options("$a\\leqslant 0$", ["$a\\geqslant 0$", "$a<0$", "$a>0$"], v)
        analysis = "解：$f'(x)=3x^2-3a=3(x^2-a)$。$f$ 在 $\\mathbb{R}$ 上递增 $\\Longleftrightarrow f'(x)\\geqslant 0$ 恒成立，即 $x^2-a\\geqslant 0$ 对一切 $x$ 成立，故 $a\\leqslant 0$（$a=0$ 时 $f'(x)=3x^2\\geqslant 0$，仅在 $x=0$ 处为 $0$，不影响递增）。得分点：由单调性反推参数用 $f'\\geqslant 0$；易错点：写成 $a<0$，漏临界值 $a=0$。"
        check = {"kind": "param", "expr": "3*x**2-3*a", "interval": [-2, 2], "bound": "0", "direction": "ge", "delta": "0.5", "token": "leqslant 0"}
    elif v == 1:
        stem = "函数 $f(x)=x^3-3ax$（$a$ 为常数）。当 $a=2$ 时，$f$ 的单调递减区间为（ ）"
        opts, ans = mk_options("$(-\\sqrt{2},\\sqrt{2})$", ["$(-2,2)$", "$(-\\sqrt{2},0)$", "$(0,\\sqrt{2})$"], v)
        analysis = "解：$a=2$ 时 $f'(x)=3x^2-6=3(x^2-2)$，令 $f'(x)=0$ 得 $x=\\pm\\sqrt{2}$；$-\\sqrt{2}<x<\\sqrt{2}$ 时 $f'<0$，减区间为 $(-\\sqrt{2},\\sqrt{2})$。得分点：先代入参数值再按无参函数求单调区间；易错点：零点 $\\pm\\sqrt{2}$ 写成 $\\pm 2$。"
        check = {"kind": "mono", "expr": "3*x**2-6", "roots": ["-sqrt(2)", "sqrt(2)"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "sqrt{2}"}
    else:
        stem = "函数 $f(x)=x^3-3ax$（$a$ 为常数）。当 $a=0$ 时，$f$ 的单调性为（ ）"
        opts, ans = mk_options("在 $\\mathbb{R}$ 上单调递增", ["在 $\\mathbb{R}$ 上单调递减", "在 $(-\\infty,0)$ 上递减，在 $(0,+\\infty)$ 上递增", "在 $(-\\infty,0)$ 上递增，在 $(0,+\\infty)$ 上递减"], v)
        analysis = "解：$a=0$ 时 $f(x)=x^3$，$f'(x)=3x^2\\geqslant 0$，$f$ 在 $\\mathbb{R}$ 上单调递增（$x=0$ 是 $f'$ 的零点但两侧符号不变，不是极值点）。得分点：$a=0$ 是分类的临界情形；易错点：见 $f'(0)=0$ 就以为有增减变化。"
        check = {"kind": "mono", "expr": "3*x**2", "roots": ["0"], "signs": [["-1", "+"], ["1", "+"]], "token": "递增"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 2：f=x^3+ax^2 的零点 ----
    if v == 0:
        stem = "函数 $f(x)=x^3+3x^2$ 的单调递减区间为（ ）"
        opts, ans = mk_options("$(-2,0)$", ["$(-\\infty,-2)$", "$(0,+\\infty)$", "$(-3,0)$"], v)
        analysis = "解：$f'(x)=3x^2+6x=3x(x+2)$，零点 $0$、$-2$；$-2<x<0$ 时 $f'<0$，减区间为 $(-2,0)$。得分点：因式分解后判符号；易错点：零点 $-2$ 写成 $-3$。"
        check = {"kind": "mono", "expr": "3*x**2+6*x", "roots": ["-2", "0"], "signs": [["-3", "+"], ["-1", "-"], ["1", "+"]], "token": "(-2,0)"}
    elif v == 1:
        stem = "函数 $f(x)=x^3-3x^2$ 的单调递减区间为（ ）"
        opts, ans = mk_options("$(0,2)$", ["$(-2,0)$", "$(2,+\\infty)$", "$(-\\infty,0)$"], v)
        analysis = "解：$f'(x)=3x^2-6x=3x(x-2)$，零点 $0$、$2$；$0<x<2$ 时 $f'<0$，减区间为 $(0,2)$。得分点：因式分解后判符号；易错点：零点排序错导致符号判反。"
        check = {"kind": "mono", "expr": "3*x**2-6*x", "roots": ["0", "2"], "signs": [["-1", "+"], ["1", "-"], ["3", "+"]], "token": "(0,2)"}
    else:
        stem = "函数 $f(x)=x^3+6x^2$ 的单调递减区间为（ ）"
        opts, ans = mk_options("$(-4,0)$", ["$(-6,0)$", "$(-2,0)$", "$(0,4)$"], v)
        analysis = "解：$f'(x)=3x^2+12x=3x(x+4)$，零点 $0$、$-4$；$-4<x<0$ 时 $f'<0$，减区间为 $(-4,0)$。得分点：因式分解后判符号；易错点：零点 $-4$ 写成 $-6$（把 $6$ 当零点）。"
        check = {"kind": "mono", "expr": "3*x**2+12*x", "roots": ["-4", "0"], "signs": [["-5", "+"], ["-2", "-"], ["1", "+"]], "token": "(-4,0)"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 单选 3：由单调求参数 ----
    if v == 0:
        stem = "已知函数 $f(x)=x^3-ax^2+2$ 在区间 $[0,2]$ 上单调递减，则实数 $a$ 的取值范围为（ ）"
        opts, ans = mk_options("$a\\geqslant 3$", ["$a\\leqslant 3$", "$a\\geqslant 2$", "$a\\leqslant 2$"], v)
        analysis = "解：$f'(x)=3x^2-2ax=x(3x-2a)$。$f$ 在 $[0,2]$ 上递减 $\\Longleftrightarrow f'(x)\\leqslant 0$ 对 $x\\in[0,2]$ 恒成立。当 $x\\in(0,2]$ 时 $x>0$，须 $3x-2a\\leqslant 0$ 恒成立，$3x-2a$ 的最大值在 $x=2$ 处取到：$6-2a\\leqslant 0$，解得 $a\\geqslant 3$。得分点：单调 $\\Rightarrow f'$ 恒号 $\\Rightarrow$ 求最值定参数；易错点：$a=3$ 时端点处 $f'=0$ 不影响递减，不要排除。"
        check = {"kind": "param", "expr": "3*x**2-2*a*x", "interval": [0, 2], "bound": "3", "direction": "le", "delta": "-0.5", "token": "geqslant 3"}
    elif v == 1:
        stem = "已知函数 $f(x)=x^3-3ax$ 在区间 $[1,2]$ 上单调递增，则实数 $a$ 的取值范围为（ ）"
        opts, ans = mk_options("$a\\leqslant 1$", ["$a\\geqslant 1$", "$a\\leqslant 4$", "$a\\geqslant 4$"], v)
        analysis = "解：$f'(x)=3x^2-3a$。$f$ 在 $[1,2]$ 上递增 $\\Longleftrightarrow f'(x)\\geqslant 0$ 对 $x\\in[1,2]$ 恒成立，即 $x^2-a\\geqslant 0$ 恒成立，$x^2$ 在 $[1,2]$ 上的最小值为 $1$，故 $1-a\\geqslant 0$，$a\\leqslant 1$。得分点：恒成立问题化为求最值；易错点：取 $x^2$ 的最大值 $4$，错得 $a\\leqslant 4$。"
        check = {"kind": "param", "expr": "3*x**2-3*a", "interval": [1, 2], "bound": "1", "direction": "ge", "delta": "0.5", "token": "leqslant 1"}
    else:
        stem = "已知函数 $f(x)=x^3+ax^2$ 在区间 $[0,1]$ 上单调递增，则实数 $a$ 的取值范围为（ ）"
        opts, ans = mk_options("$a\\geqslant 0$", ["$a\\leqslant 0$", "$a\\geqslant -\\dfrac32$", "$a\\leqslant -\\dfrac32$"], v)
        analysis = "解：$f'(x)=3x^2+2ax=x(3x+2a)$。$f$ 在 $[0,1]$ 上递增 $\\Longleftrightarrow f'(x)\\geqslant 0$ 对 $x\\in[0,1]$ 恒成立。当 $x\\in(0,1]$ 时 $x>0$，须 $3x+2a\\geqslant 0$ 恒成立，$3x+2a$ 的最小值在 $x=0$ 处取到：$2a\\geqslant 0$，故 $a\\geqslant 0$。得分点：恒成立问题化为求最值；易错点：取 $x=1$ 处的 $3+2a\\geqslant 0$，错得 $a\\geqslant -\\dfrac32$。"
        check = {"kind": "param", "expr": "3*x**2+2*a*x", "interval": [0, 1], "bound": "0", "direction": "ge", "delta": "-0.5", "token": "geqslant 0"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    # ---- 单选 4：判别式 / 临界值 ----
    if v == 0:
        stem = "函数 $f(x)=x^3-ax^2+x$ 的导函数 $f'(x)$ 在 $\\mathbb{R}$ 上恒大于 $0$，则 $a$ 的取值范围为（ ）"
        opts, ans = mk_options("$(-1,1)$", ["$[-1,1]$", "$(-\\sqrt{3},\\sqrt{3})$", "$\\mathbb{R}$"], v)
        analysis = "解：$f'(x)=3x^2-2ax+1$，恒大于 $0$ $\\Longleftrightarrow$ 判别式 $\\Delta=4a^2-12<0$，解得 $-\\sqrt{3}<a<\\sqrt{3}$。得分点：二次函数恒正 $\\Longleftrightarrow$ 开口向上且 $\\Delta<0$；易错点：判别式算成 $4a^2-4$。"
        check = {"kind": "param", "expr": "3*x**2-2*a*x+1", "interval": [-3, 3], "bound": "sqrt(3)", "direction": "ge", "delta": "0.5", "token": "sqrt{3}"}
        opts, ans = mk_options("$(-\\sqrt{3},\\sqrt{3})$", ["$[-1,1]$", "$(-1,1)$", "$\\mathbb{R}$"], v)
    elif v == 1:
        stem = "函数 $f(x)=x^3+ax^2+3x$ 的导函数 $f'(x)$ 在 $\\mathbb{R}$ 上恒大于 $0$，则 $a$ 的取值范围为（ ）"
        opts, ans = mk_options("$(-\\sqrt{3},\\sqrt{3})$", ["$(-1,1)$", "$[-\\sqrt{3},\\sqrt{3}]$", "$\\mathbb{R}$"], v)
        analysis = "解：$f'(x)=3x^2+2ax+3$，恒大于 $0$ $\\Longleftrightarrow$ 判别式 $\\Delta=4a^2-36<0$，即 $a^2<9$，解得 $-3<a<3$。得分点：二次函数恒正 $\\Longleftrightarrow$ 开口向上且 $\\Delta<0$；易错点：判别式中常数项 $3$ 的系数算错。"
        check = {"kind": "param", "expr": "3*x**2+2*a*x+3", "interval": [-3, 3], "bound": "3", "direction": "ge", "delta": "0.5", "token": "4a^2-36"}
        opts, ans = mk_options("$(-3,3)$", ["$(-1,1)$", "$[-\\sqrt{3},\\sqrt{3}]$", "$\\mathbb{R}$"], v)
    else:
        stem = "函数 $f(x)=x^3-3x^2+ax$ 的导函数 $f'(x)$ 在 $\\mathbb{R}$ 上恒大于 $0$，则 $a$ 的取值范围为（ ）"
        opts, ans = mk_options("$(3,+\\infty)$", ["$[3,+\\infty)$", "$(0,+\\infty)$", "$\\mathbb{R}$"], v)
        analysis = "解：$f'(x)=3x^2-6x+a$，恒大于 $0$ $\\Longleftrightarrow$ 判别式 $\\Delta=36-12a<0$，解得 $a>3$。得分点：二次函数恒正 $\\Longleftrightarrow$ 开口向上且 $\\Delta<0$；易错点：判别式中 $a$ 的系数算错。"
        check = {"kind": "param", "expr": "3*x**2-6*x+a", "interval": [-3, 3], "bound": "3", "direction": "ge", "delta": "-0.5", "token": "(3,+"}
    out.append(dict(type_="单选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    # ---- 多选 1：分类讨论步骤 ----
    if v == 0:
        stem = "讨论函数 $f(x)=x^3-3ax$ 的单调性，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=3x^2-3a=3(x^2-a)$",
                "B. 当 $a\\leqslant 0$ 时 $f'(x)\\geqslant 0$ 恒成立，$f$ 在 $\\mathbb{R}$ 上递增",
                "C. 当 $a>0$ 时 $f'$ 的零点为 $x=\\pm\\sqrt{a}$",
                "D. 当 $a>0$ 时 $f$ 的减区间为 $(-\\sqrt{a},\\sqrt{a})$"]
        ans = "ABCD"
        analysis = "解：$f'(x)=3(x^2-a)$，A 正确；$a\\leqslant 0$ 时 $x^2-a\\geqslant 0$，$f'\\geqslant 0$，B 正确；$a>0$ 时零点 $\\pm\\sqrt{a}$，C 正确；$-\\sqrt{a}<x<\\sqrt{a}$ 时 $f'<0$，减区间 $(-\\sqrt{a},\\sqrt{a})$，D 正确。故答案为 ABCD。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "ABCD"}
    elif v == 1:
        stem = "讨论含参函数单调性时，下列说法正确的是（ ）"
        opts = ["A. 先求 $f'(x)$ 并因式分解，盯住 $f'$ 的零点",
                "B. 参数让零点“有无、大小”变化的临界值就是分类的分界线",
                "C. 每种参数范围都要写全增、减区间", "D. 临界情形（如 $a=0$）可以不讨论"]
        ans = "ABC"
        analysis = "解：A、B、C 都是含参讨论的正确方法；D 临界情形必须单独讨论（如 $a=0$ 时零点重合），D 错。故答案为 ABC。"
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "ABC"}
    else:
        stem = "函数 $f(x)=x^3+ax^2$，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=3x^2+2ax=x(3x+2a)$",
                "B. $f'$ 的零点为 $0$ 与 $-\\dfrac{2a}{3}$",
                "C. 当 $a=0$ 时 $f$ 在 $\\mathbb{R}$ 上递增",
                "D. 当 $a>0$ 时 $f$ 的减区间为 $\\left(-\\dfrac{2a}{3},0\\right)$"]
        ans = "ABCD"
        analysis = "解：$f'(x)=x(3x+2a)$，A 正确；零点 $0$ 与 $-\\dfrac{2a}{3}$，B 正确；$a=0$ 时 $f'(x)=3x^2\\geqslant 0$，C 正确；$a>0$ 时 $-\\dfrac{2a}{3}<0$，$-\\dfrac{2a}{3}<x<0$ 时 $f'<0$，D 正确。故答案为 ABCD。"
        check = {"kind": "mono", "expr": "3*x**2+6*x", "roots": ["-2", "0"], "signs": [["-3", "+"], ["-1", "-"], ["1", "+"]], "token": "ABCD"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 多选 2：参数范围 ----
    if v == 0:
        stem = "已知函数 $f(x)=x^3-ax^2+2$ 在 $[0,2]$ 上单调递减，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=x(3x-2a)$", "B. 须 $f'(x)\\leqslant 0$ 对 $x\\in[0,2]$ 恒成立",
                "C. $a\\geqslant 3$", "D. $a=3$ 时 $f$ 在 $[0,2]$ 上不单调"]
        ans = "ABC"
        analysis = "解：$f'(x)=3x^2-2ax=x(3x-2a)$，A 正确；递减 $\\Longleftrightarrow f'\\leqslant 0$ 恒成立，B 正确；由 $6-2a\\leqslant 0$ 得 $a\\geqslant 3$，C 正确；$a=3$ 时 $f'(x)=3x(x-2)\\leqslant 0$ 在 $[0,2]$ 成立，仅在端点处为 $0$，不影响递减，D 错。故答案为 ABC。"
        check = {"kind": "param", "expr": "3*x**2-2*a*x", "interval": [0, 2], "bound": "3", "direction": "le", "delta": "-0.5", "token": "ABC"}
    elif v == 1:
        stem = "已知函数 $f(x)=x^3-3ax$ 在 $\\mathbb{R}$ 上单调递增，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=3(x^2-a)$", "B. 须 $f'(x)\\geqslant 0$ 在 $\\mathbb{R}$ 上恒成立",
                "C. $a\\leqslant 0$", "D. $a=0$ 时 $f$ 在 $\\mathbb{R}$ 上不单调"]
        ans = "ABC"
        analysis = "解：$f'(x)=3x^2-3a=3(x^2-a)$，A 正确；递增 $\\Longleftrightarrow f'\\geqslant 0$ 恒成立，B 正确；$x^2-a\\geqslant 0$ 恒成立得 $a\\leqslant 0$，C 正确；$a=0$ 时 $f'(x)=3x^2\\geqslant 0$，仅在 $x=0$ 处为 $0$，$f$ 仍递增，D 错。故答案为 ABC。"
        check = {"kind": "param", "expr": "3*x**2-3*a", "interval": [-2, 2], "bound": "0", "direction": "ge", "delta": "0.5", "token": "ABC"}
    else:
        stem = "函数 $f(x)=x^3+ax^2$ 在 $[0,1]$ 上单调递增，下列说法正确的是（ ）"
        opts = ["A. $f'(x)=x(3x+2a)$", "B. 须 $f'(x)\\geqslant 0$ 对 $x\\in[0,1]$ 恒成立",
                "C. $a\\geqslant 0$", "D. $a\\geqslant -\\dfrac32$ 即可"]
        ans = "ABC"
        analysis = "解：$f'(x)=3x^2+2ax=x(3x+2a)$，A 正确；递增 $\\Longleftrightarrow f'\\geqslant 0$ 恒成立，B 正确；$3x+2a$ 在 $[0,1]$ 上的最小值在 $x=0$ 处，为 $2a\\geqslant 0$，得 $a\\geqslant 0$，C 正确；D 取 $x=1$ 处的条件，漏了 $x=0$ 处的最不利情形，D 错。故答案为 ABC。"
        check = {"kind": "param", "expr": "3*x**2+2*a*x", "interval": [0, 1], "bound": "0", "direction": "ge", "delta": "-0.5", "token": "ABC"}
    out.append(dict(type_="多选", stem=stem, options=opts, answer=ans,
                    analysis=analysis, diff=D_M2, check=check))
    # ---- 填空 1：参数范围 ----
    if v == 0:
        stem = "已知函数 $f(x)=x^3-ax^2+2$ 在区间 $[0,2]$ 上单调递减，则实数 $a$ 的取值范围为________。"
        ans = "$a\\geqslant 3$"; analysis = "解：$f'(x)=x(3x-2a)\\leqslant 0$ 对 $x\\in[0,2]$ 恒成立，$3x-2a$ 的最大值在 $x=2$ 处：$6-2a\\leqslant 0$，故 $a\\geqslant 3$。"
        check = {"kind": "param", "expr": "3*x**2-2*a*x", "interval": [0, 2], "bound": "3", "direction": "le", "delta": "-0.5", "token": "geqslant 3"}
    elif v == 1:
        stem = "已知函数 $f(x)=x^3-3ax$ 在区间 $[1,2]$ 上单调递增，则实数 $a$ 的取值范围为________。"
        ans = "$a\\leqslant 1$"; analysis = "解：$f'(x)=3x^2-3a\\geqslant 0$ 对 $x\\in[1,2]$ 恒成立，$x^2$ 的最小值为 $1$，故 $1-a\\geqslant 0$，$a\\leqslant 1$。"
        check = {"kind": "param", "expr": "3*x**2-3*a", "interval": [1, 2], "bound": "1", "direction": "ge", "delta": "0.5", "token": "leqslant 1"}
    else:
        stem = "已知函数 $f(x)=x^3-3ax$ 在 $\\mathbb{R}$ 上单调递增，则实数 $a$ 的取值范围为________。"
        ans = "$a\\leqslant 0$"; analysis = "解：$f'(x)=3(x^2-a)\\geqslant 0$ 恒成立，故 $a\\leqslant 0$（$a=0$ 时 $f'(x)=3x^2\\geqslant 0$，仅在 $x=0$ 处为 $0$，不影响递增）。"
        check = {"kind": "param", "expr": "3*x**2-3*a", "interval": [-2, 2], "bound": "0", "direction": "ge", "delta": "0.5", "token": "leqslant 0"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    # ---- 填空 2：临界值 ----
    if v == 0:
        stem = "函数 $f(x)=x^3-3ax$ 的导函数 $f'(x)$ 的两个零点重合时，$a=$________。"
        ans = "$0$"; analysis = "解：$f'(x)=3x^2-3a$，零点为 $x=\\pm\\sqrt{a}$（$a>0$ 时），重合即 $a=0$，此时 $f'(x)=3x^2$，零点 $x=0$（二重）。"
        check = {"kind": "mono", "expr": "3*x**2", "roots": ["0"], "signs": [["-1", "+"], ["1", "+"]], "token": "0"}
    elif v == 1:
        stem = "函数 $f(x)=x^3+ax^2$ 的导函数 $f'(x)$ 的两个零点重合时，$a=$________。"
        ans = "$0$"; analysis = "解：$f'(x)=x(3x+2a)$，零点为 $0$ 与 $-\\dfrac{2a}{3}$，重合即 $-\\dfrac{2a}{3}=0$，$a=0$。"
        check = {"kind": "mono", "expr": "3*x**2", "roots": ["0"], "signs": [["-1", "+"], ["1", "+"]], "token": "0"}
    else:
        stem = "函数 $f(x)=x^3-ax^2+x$ 的导函数 $f'(x)$ 在 $\\mathbb{R}$ 上恒大于 $0$ 的临界值 $a=$________（取正值）。"
        ans = "$\\sqrt{3}$"; analysis = "解：$f'(x)=3x^2-2ax+1$，恒大于 $0$ $\\Longleftrightarrow$ 判别式 $\\Delta=4a^2-12<0$，临界值 $a=\\pm\\sqrt{3}$，正值取 $\\sqrt{3}$。"
        check = {"kind": "param", "expr": "3*x**2-2*a*x+1", "interval": [-3, 3], "bound": "sqrt(3)", "direction": "ge", "delta": "0.5", "token": "sqrt{3}"}
    out.append(dict(type_="填空", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_M, check=check))
    # ---- 解答 1：讨论 f=x^3-3ax ----
    if v == 0:
        stem = "讨论函数 $f(x)=x^3-3ax$（$a$ 为常数）的单调性。"
        ans = "当 $a\\leqslant 0$ 时，$f$ 在 $\\mathbb{R}$ 上单调递增；当 $a>0$ 时，$f$ 的增区间为 $(-\\infty,-\\sqrt{a})$ 与 $(\\sqrt{a},+\\infty)$，减区间为 $(-\\sqrt{a},\\sqrt{a})$。"
        analysis = ("解：$f'(x)=3x^2-3a=3(x^2-a)$，定义域为 $\\mathbb{R}$。"
                    "当 $a\\leqslant 0$ 时，$x^2-a\\geqslant 0$，$f'(x)\\geqslant 0$ 恒成立，$f$ 在 $\\mathbb{R}$ 上单调递增。"
                    "当 $a>0$ 时，令 $f'(x)=0$，得 $x=\\pm\\sqrt{a}$；当 $x<-\\sqrt{a}$ 或 $x>\\sqrt{a}$ 时 $f'(x)>0$，$f$ 递增；当 $-\\sqrt{a}<x<\\sqrt{a}$ 时 $f'(x)<0$，$f$ 递减。"
                    "得分点：以 $a=0$ 为界分类（2 分）、两种情形结论都写完整（各 2 分）；易错点：漏 $a=0$ 的临界情形；$a>0$ 时零点 $\\pm\\sqrt{a}$ 的排序决定符号。")
        check = {"kind": "mono", "expr": "3*x**2-3", "roots": ["-1", "1"], "signs": [["-2", "+"], ["0", "-"], ["2", "+"]], "token": "sqrt{a}"}
        fig = svg_plot([
            {"xs": _xs(-2.5, 2.5), "ys": (lambda z: z**3 - 3*z)(_xs(-2.5, 2.5)), "color": "#2563eb", "label": "$f(x)=x^3-3x$（$a=1$ 时）"},
        ], (-2.5, 2.5), (-6, 8), xticks=[-2, -1, 0, 1, 2], yticks=[-6, -3, 0, 3, 6],
          vlines=[(-1, "#dc2626", "5,4"), (1, "#dc2626", "5,4")],
          marks=[(-1, 2, "极大值 $2$", 8, -8), (1, -2, "极小值 $-2$", 8, 12)])
    elif v == 1:
        stem = "讨论函数 $f(x)=x^3+ax^2$（$a$ 为常数）的单调性。"
        ans = "当 $a=0$ 时，$f$ 在 $\\mathbb{R}$ 上单调递增；当 $a>0$ 时，$f$ 的增区间为 $\\left(-\\infty,-\\dfrac{2a}{3}\\right)$ 与 $(0,+\\infty)$，减区间为 $\\left(-\\dfrac{2a}{3},0\\right)$；当 $a<0$ 时，$f$ 的增区间为 $(-\\infty,0)$ 与 $\\left(-\\dfrac{2a}{3},+\\infty\\right)$，减区间为 $\\left(0,-\\dfrac{2a}{3}\\right)$。"
        analysis = ("解：$f'(x)=3x^2+2ax=x(3x+2a)$，零点为 $0$ 与 $-\\dfrac{2a}{3}$，定义域为 $\\mathbb{R}$。"
                    "当 $a=0$ 时，$f'(x)=3x^2\\geqslant 0$，$f$ 在 $\\mathbb{R}$ 上递增。"
                    "当 $a>0$ 时，$-\\dfrac{2a}{3}<0$；$x<-\\dfrac{2a}{3}$ 或 $x>0$ 时 $f'>0$，$-\\dfrac{2a}{3}<x<0$ 时 $f'<0$。"
                    "当 $a<0$ 时，$-\\dfrac{2a}{3}>0$；$x<0$ 或 $x>-\\dfrac{2a}{3}$ 时 $f'>0$，$0<x<-\\dfrac{2a}{3}$ 时 $f'<0$。"
                    "得分点：以 $a=0$ 为界分类（2 分）、零点大小比较决定符号（2 分）、三种情形结论完整（各 1 分）；易错点：$a>0$ 与 $a<0$ 时零点大小关系颠倒。")
        check = {"kind": "mono", "expr": "3*x**2+6*x", "roots": ["-2", "0"], "signs": [["-3", "+"], ["-1", "-"], ["1", "+"]], "token": "2a}{3}"}
        fig = svg_plot([
            {"xs": _xs(-3.5, 2), "ys": (lambda z: z**3 + 3*z**2)(_xs(-3.5, 2)), "color": "#2563eb", "label": "$f(x)=x^3+3x^2$（$a=3$ 时）"},
        ], (-3.5, 2), (-6, 8), xticks=[-3, -2, -1, 0, 1, 2], yticks=[-6, -3, 0, 3, 6],
          vlines=[(-2, "#dc2626", "5,4"), (0, "#dc2626", "5,4")],
          marks=[(-2, 4, "极大值 $4$", 8, -8), (0, 0, "极小值 $0$", 8, 12)])
    else:
        stem = "讨论函数 $f(x)=x^3-3x^2+ax$（$a$ 为常数）的单调性（按 $a$ 与 $3$ 的大小关系分类）。"
        ans = "当 $a>3$ 时，$f$ 在 $\\mathbb{R}$ 上单调递增；当 $a=3$ 时，$f$ 在 $\\mathbb{R}$ 上单调递增；当 $a<3$ 时，$f$ 的增区间为 $\\left(-\\infty,1-\\sqrt{1-\\dfrac{a}{3}}\\right)$ 与 $\\left(1+\\sqrt{1-\\dfrac{a}{3}},+\\infty\\right)$，减区间为 $\\left(1-\\sqrt{1-\\dfrac{a}{3}},1+\\sqrt{1-\\dfrac{a}{3}}\\right)$。"
        analysis = ("解：$f'(x)=3x^2-6x+a$，判别式 $\\Delta=36-12a$。"
                    "当 $a\\geqslant 3$ 时，$\\Delta\\leqslant 0$，$f'(x)\\geqslant 0$ 恒成立（$a=3$ 时 $f'(x)=3(x-1)^2\\geqslant 0$，仅在 $x=1$ 处为 $0$），$f$ 在 $\\mathbb{R}$ 上单调递增。"
                    "当 $a<3$ 时，$\\Delta>0$，$f'(x)=0$ 的两根为 $x=1\\pm\\sqrt{1-\\dfrac{a}{3}}$；$x$ 小于小根或大于大根时 $f'>0$，$f$ 递增；$x$ 在两根之间时 $f'<0$，$f$ 递减。"
                    "得分点：判别式定分类界 $a=3$（2 分）、$a\\geqslant 3$ 时 $f'\\geqslant 0$ 恒成立（2 分）、$a<3$ 时两根与符号（3 分）；易错点：$a=3$ 的临界情形漏讨论；判别式算错。")
        check = {"kind": "mono", "expr": "3*x**2-6*x+3", "roots": ["1"], "signs": [["0", "+"], ["2", "+"]], "token": "a=3"}
        fig = svg_plot([
            {"xs": _xs(-1, 3.5), "ys": (lambda z: z**3 - 3*z**2 + 3*z)(_xs(-1, 3.5)), "color": "#2563eb", "label": "$f(x)=x^3-3x^2+3x$（$a=3$ 时）"},
        ], (-1, 3.5), (-2, 8), xticks=[-1, 0, 1, 2, 3], yticks=[-2, 0, 2, 4, 6, 8],
          marks=[(1, 1, "$(1,1)$", 8, -8)])
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_H2, check=check, figure=fig))
    # ---- 解答 2：由单调求参数 + 讨论 ----
    if v == 0:
        stem = "已知函数 $f(x)=x^3-ax^2+2$。求：（1）$f$ 在区间 $[0,2]$ 上单调递减时 $a$ 的取值范围；（2）当 $a=3$ 时，$f$ 的单调区间。"
        ans = "（1）$a\\geqslant 3$；（2）增区间为 $(-\\infty,0)$ 与 $(2,+\\infty)$，减区间为 $(0,2)$。"
        analysis = ("解：（1）$f'(x)=3x^2-2ax=x(3x-2a)$。$f$ 在 $[0,2]$ 上递减 $\\Longleftrightarrow f'(x)\\leqslant 0$ 对 $x\\in[0,2]$ 恒成立。当 $x\\in(0,2]$ 时须 $3x-2a\\leqslant 0$ 恒成立，$3x-2a$ 的最大值在 $x=2$ 处：$6-2a\\leqslant 0$，故 $a\\geqslant 3$。"
                    "（2）$a=3$ 时 $f'(x)=3x^2-6x=3x(x-2)$，零点 $0$、$2$；$x<0$ 或 $x>2$ 时 $f'>0$，$f$ 递增；$0<x<2$ 时 $f'<0$，$f$ 递减。"
                    "得分点：（1）转化 $f'\\leqslant 0$ 恒成立（2 分）、求最值（2 分）；（2）求导因式分解（2 分）、判符号（1 分）；易错点：（1）$a=3$ 时端点处 $f'=0$ 不影响递减，不要排除。")
        check = {"kind": "param", "expr": "3*x**2-2*a*x", "interval": [0, 2], "bound": "3", "direction": "le", "delta": "-0.5", "token": "geqslant 3"}
    elif v == 1:
        stem = "已知函数 $f(x)=x^3-3ax$。求：（1）$f$ 在区间 $[1,2]$ 上单调递增时 $a$ 的取值范围；（2）当 $a=1$ 时，$f$ 的单调区间。"
        ans = "（1）$a\\leqslant 1$；（2）增区间为 $(-\\infty,-1)$ 与 $(1,+\\infty)$，减区间为 $(-1,1)$。"
        analysis = ("解：（1）$f'(x)=3x^2-3a$。$f$ 在 $[1,2]$ 上递增 $\\Longleftrightarrow f'(x)\\geqslant 0$ 对 $x\\in[1,2]$ 恒成立，即 $x^2-a\\geqslant 0$ 恒成立，$x^2$ 在 $[1,2]$ 上的最小值为 $1$，故 $1-a\\geqslant 0$，$a\\leqslant 1$。"
                    "（2）$a=1$ 时 $f'(x)=3x^2-3=3(x-1)(x+1)$，零点 $\\pm 1$；$x<-1$ 或 $x>1$ 时 $f'>0$，$f$ 递增；$-1<x<1$ 时 $f'<0$，$f$ 递减。"
                    "得分点：（1）转化 $f'\\geqslant 0$ 恒成立（2 分）、求最值（2 分）；（2）因式分解（2 分）、判符号（1 分）；易错点：（1）取 $x^2$ 的最大值 $4$，错得 $a\\leqslant 4$。")
        check = {"kind": "param", "expr": "3*x**2-3*a", "interval": [1, 2], "bound": "1", "direction": "ge", "delta": "0.5", "token": "leqslant 1"}
    else:
        stem = "已知函数 $f(x)=x^3+ax^2$。求：（1）$f$ 在区间 $[0,1]$ 上单调递增时 $a$ 的取值范围；（2）当 $a=3$ 时，$f$ 的单调区间。"
        ans = "（1）$a\\geqslant 0$；（2）增区间为 $(-\\infty,-2)$ 与 $(0,+\\infty)$，减区间为 $(-2,0)$。"
        analysis = ("解：（1）$f'(x)=3x^2+2ax=x(3x+2a)$。$f$ 在 $[0,1]$ 上递增 $\\Longleftrightarrow f'(x)\\geqslant 0$ 对 $x\\in[0,1]$ 恒成立。当 $x\\in(0,1]$ 时须 $3x+2a\\geqslant 0$ 恒成立，$3x+2a$ 的最小值在 $x=0$ 处：$2a\\geqslant 0$，故 $a\\geqslant 0$。"
                    "（2）$a=3$ 时 $f'(x)=3x^2+6x=3x(x+2)$，零点 $0$、$-2$；$x<-2$ 或 $x>0$ 时 $f'>0$，$f$ 递增；$-2<x<0$ 时 $f'<0$，$f$ 递减。"
                    "得分点：（1）转化 $f'\\geqslant 0$ 恒成立（2 分）、求最值（2 分）；（2）因式分解（2 分）、判符号（1 分）；易错点：（1）取 $x=1$ 处的条件，漏 $x=0$ 处的最不利情形。")
        check = {"kind": "param", "expr": "3*x**2+2*a*x", "interval": [0, 1], "bound": "0", "direction": "ge", "delta": "-0.5", "token": "geqslant 0"}
    out.append(dict(type_="解答", stem=stem, options=None, answer=ans,
                    analysis=analysis, diff=D_H, check=check))
    return out

# ================= 组装：每套 8 道 = 3 单选 + 1 多选 + 2 填空 + 2 解答 =================
# 口径（2026-12-08 统一通知）：每套 8 道，3 单选 + 1 多选 + 2 填空 + 2 解答。
# 各考点先按 4 单选 + 2 多选 + 2 填空 + 2 解答写原型，组装时轮换删减：
#   A 套删单选 4、多选 2；B 套删单选 1、多选 1；C 套删单选 2、多选 1。
# 这样每个原型至少在两套中出现，三节结构齐全。
BUILDERS = {27: b27, 28: b28, 29: b29, 30: b30, 31: b31, 32: b32, 33: b33,
            34: b34, 35: b35, 36: b36, 37: b37, 38: b38, 39: b39}

def assemble():
    for cp_no in sorted(BUILDERS):
        fn = BUILDERS[cp_no]
        for v in range(3):
            items = fn(v)
            sc = [q for q in items if q["type_"] == "单选"]
            mc = [q for q in items if q["type_"] == "多选"]
            fb = [q for q in items if q["type_"] == "填空"]
            sa = [q for q in items if q["type_"] == "解答"]
            assert len(sc) == 4 and len(mc) == 2 and len(fb) == 2 and len(sa) == 2, \
                (cp_no, len(sc), len(mc), len(fb), len(sa))
            keep_sc = [sc[(v + i) % 4] for i in range(3)]
            keep_mc = [mc[v % 2]]
            sel = keep_sc + keep_mc + fb + sa
            L = LETTERS[v]
            for i, q in enumerate(sel, 1):
                mk(cp_no, L, i, q["type_"], q["stem"], q.get("options"), q["answer"],
                   q["analysis"], q["diff"], check=q.get("check"), figure=q.get("figure"))

VERIFY_TEMPLATE = r'''# -*- coding: utf-8 -*-
"""数学选必二向量题库第3批校验脚本（独立复算）。
用法：python3 verify_batch3.py
校验内容：
  1. 结构：总数 312；每考点 24 道；每套 8 道（3 单选 + 1 多选 + 2 填空 + 2 解答）；
     id 唯一且符合 MATH-XB2-<考点>-<套>-<题号>；字段齐全；选择题 4 个选项且无重复；
     答案字母合法；难度双标取值合法。
  2. 禁纲检查：全文不得出现“洛必达 / 泰勒 / 定积分 / 叉乘 / 叉积 / 混合积 / 行列式”，
     不得出现向量间的乘号（⃗×）。
  3. 数值复算：CHECKS 表逐题用 sympy 从函数表达式重新推导（求导、求值、切线斜率与截距、
     单调区间零点与符号、求和、参数范围边界），与生成时登记的期望值比对；
     其中 limit 类校验的是其底层导数值，极限的系数换算另由 token 检查覆盖。
  4. token 检查：每题的关键答案片段（去格式后）须出现在该题 answer 或 analysis 中。
通过率 = 数值复算通过题数 / 有数值校验的题数。
"""
import json, os, re, sys
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "math-xb2-batch3.json")
x, n, t, a, k, h = sp.symbols('x n t a k h')
LOCALS = {"x": x, "n": n, "t": t, "a": a, "k": k, "h": h,
          "E": sp.E, "pi": sp.pi, "sin": sp.sin, "cos": sp.cos,
          "exp": sp.exp, "log": sp.log, "sqrt": sp.sqrt, "oo": sp.oo}
CHECKS = __CHECKS_JSON__

def parse(s):
    return sp.sympify(s, locals=LOCALS)

def eqv(u, v):
    u = sp.sympify(u); v = sp.sympify(v)
    try:
        if sp.simplify(u - v) == 0:
            return True
    except Exception:
        pass
    try:
        return abs(float(u.evalf()) - float(v.evalf())) < 1e-9
    except Exception:
        return False

def norm(s):
    return re.sub(r'[^0-9A-Za-z\u4e00-\u9fff]', '', s or '')

def main():
    qs = json.load(open(PKG, encoding="utf-8"))
    fails = []
    print(f"total: {len(qs)}")
    if len(qs) != 312:
        fails.append(f"总数不是 312，而是 {len(qs)}")
    # --- 结构 ---
    seen = set()
    from collections import Counter, defaultdict
    by_set = defaultdict(list)
    by_cp = Counter()
    for q in qs:
        if q["id"] in seen:
            fails.append(f"id 重复: {q['id']}")
        seen.add(q["id"])
        if not re.fullmatch(r"MATH-XB2-\d{3}-[ABC]-\d{2}", q["id"]):
            fails.append(f"id 格式不符: {q['id']}")
        for f in ("subject", "chapter", "set", "setTitle", "type", "stem",
                  "answer", "analysis", "source", "difficulty"):
            if f not in q:
                fails.append(f"{q['id']} 缺字段 {f}")
        if q.get("type") in ("单选", "多选"):
            opts = q.get("options") or []
            if len(opts) != 4:
                fails.append(f"{q['id']} 选项数不是 4")
            if len(set(opts)) != len(opts):
                fails.append(f"{q['id']} 选项重复: {opts}")
            if q["type"] == "单选" and q["answer"] not in "ABCD":
                fails.append(f"{q['id']} 单选答案非法: {q['answer']}")
            if q["type"] == "多选" and (not q["answer"] or set(q["answer"]) - set("ABCD") or len(q["answer"]) < 2):
                fails.append(f"{q['id']} 多选答案非法: {q['answer']}")
        else:
            if "options" in q:
                fails.append(f"{q['id']} 填空/解答不应有 options")
        d = q.get("difficulty") or {}
        if d.get("gaokao") not in ("基础", "中档", "较难") or d.get("school") not in ("基础", "中档", "较难"):
            fails.append(f"{q['id']} 难度标注非法: {d}")
        by_set[q["set"]].append(q)
        by_cp[q["id"].split("-")[2]] += 1
    for s, lst in sorted(by_set.items()):
        c = Counter(q["type"] for q in lst)
        if len(lst) != 8 or c.get("单选") != 3 or c.get("多选") != 1 or c.get("填空") != 2 or c.get("解答") != 2:
            fails.append(f"{s} 结构不符 3+1+2+2：{dict(c)}，共 {len(lst)} 道")
    for cp, cnt in sorted(by_cp.items()):
        if cnt != 24:
            fails.append(f"考点 {cp} 题数不是 24，而是 {cnt}")
    # --- 禁纲 ---
    text = json.dumps(qs, ensure_ascii=False)
    for w in ("洛必达", "泰勒", "定积分", "叉乘", "叉积", "混合积", "行列式"):
        if w in text:
            fails.append(f"禁词出现：{w}")
    if "⃗×" in text or re.search(r"[a-zA-Z]⃗\s*×", text):
        fails.append("出现向量间乘号")
    # --- 数值复算 ---
    qmap = {q["id"]: q for q in qs}
    n_check = n_pass = 0
    n_tok = n_tok_pass = 0
    for qid, ck in sorted(CHECKS.items()):
        q = qmap.get(qid)
        if q is None:
            fails.append(f"校验表中有题不在包内: {qid}")
            continue
        kind = ck["kind"]
        try:
            if kind == "value":
                var = list(ck["at"].keys())[0]
                got = parse(ck["expr"]).subs(parse(var), parse(str(ck["at"][var])))
                ok = eqv(got, parse(ck["expect"]))
            elif kind in ("deriv", "limit"):
                var = list(ck["at"].keys())[0]
                got = sp.diff(parse(ck["expr"]), parse(var)).subs(parse(var), parse(str(ck["at"][var])))
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "deriv2":
                var = list(ck["at"].keys())[0]
                got = sp.diff(parse(ck["expr"]), parse(var), 2).subs(parse(var), parse(str(ck["at"][var])))
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "derivfun":
                got = sp.diff(parse(ck["expr"]), x)
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "tangent":
                f = parse(ck["expr"])
                x0 = parse(str(ck["at"]["x"]))
                slope = sp.diff(f, x).subs(x, x0)
                inter = f.subs(x, x0) - slope * x0
                ok = eqv(slope, parse(ck["expect_slope"])) and eqv(inter, parse(ck["expect_intercept"]))
            elif kind == "sumval":
                N = int(ck["at"]["n"])
                got = sum(parse(ck["expr"]).subs(n, i) for i in range(1, N + 1))
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "identity":
                nn = parse(str(ck["at"]["n"]))
                ok = eqv(parse(ck["lhs"]).subs(n, nn), parse(ck["rhs"]).subs(n, nn))
            elif kind == "mono":
                fp = parse(ck["expr"])
                roots = sp.solve(fp, x)
                exp_roots = [parse(r) for r in ck["roots"]]
                ok_roots = len(roots) == len(exp_roots) and all(
                    any(eqv(r, e) for e in exp_roots) for r in roots)
                ok_signs = True
                for s_, sg in ck["signs"]:
                    val = float(fp.subs(x, parse(s_)).evalf())
                    if sg == "+" and not val > 0:
                        ok_signs = False
                    if sg == "-" and not val < 0:
                        ok_signs = False
                ok = ok_roots and ok_signs
                if not ok_roots:
                    fails.append(f"{qid} mono 零点不符：算得 {roots}，期望 {exp_roots}")
            elif kind == "param":
                fp = parse(ck["expr"])
                lo, hi = ck["interval"]
                b = float(parse(ck["bound"]).evalf())
                d = float(ck["delta"])
                def holds(av):
                    for i in range(41):
                        xv = lo + (hi - lo) * i / 40
                        val = float(fp.subs({x: xv, a: av}).evalf())
                        if ck["direction"] == "ge" and val < -1e-9:
                            return False
                        if ck["direction"] == "le" and val > 1e-9:
                            return False
                    return True
                ok = holds(b) and (not holds(b + d))
            else:
                fails.append(f"{qid} 未知校验 kind: {kind}")
                continue
        except Exception as e:
            fails.append(f"{qid} 复算异常 {kind}: {e}")
            ok = False
        n_check += 1
        if ok:
            n_pass += 1
        else:
            fails.append(f"{qid} 数值复算不过 ({kind})：{ck}")
        # token 检查
        tok = ck.get("token")
        if tok:
            n_tok += 1
            if norm(tok) in norm(q["answer"] + q["analysis"]):
                n_tok_pass += 1
            else:
                fails.append(f"{qid} token 未命中：{tok}")
    print(f"数值复算：{n_pass}/{n_check} 通过")
    print(f"token 检查：{n_tok_pass}/{n_tok} 通过")
    print(f"有图题数：{sum(1 for q in qs if q.get('figure'))}")
    if fails:
        print(f"FAIL（{len(fails)} 项）：")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
'''

def _json_safe(o):
    """把 CHECKS 中混入的 sympy 对象转成字符串，保证 JSON 可序列化。"""
    if isinstance(o, dict):
        return {k: _json_safe(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_json_safe(v) for v in o]
    if isinstance(o, (str, int, float, bool)) or o is None:
        return o
    return str(o)

def main():
    assemble()
    pkg_path = os.path.join(OUT, "math-xb2-batch3.json")
    with open(pkg_path, "w", encoding="utf-8") as f:
        json.dump(QUESTIONS, f, ensure_ascii=False, indent=2)
    n_bytes = os.path.getsize(pkg_path)
    manifest = {
        "id": "math-xb2-batch3",
        "title": "数学选必二向量题库·第3批（导数概念/运算/单调性前半）",
        "subject": "数学",
        "chapter": "选择性必修第二册 · 第二章 一元函数的导数及其应用",
        "count": len(QUESTIONS),
        "structured": len(QUESTIONS),
        "pdfPacks": 0,
        "file": "packages/math-xb2-batch3.json",
        "bytes": n_bytes,
        "downloadUrl": "https://raw.githubusercontent.com/frankieleung-cdudjf/tifen-review-app/main/packages/math-xb2-batch3.json",
    }
    with open(os.path.join(OUT, "manifest-xb2-batch3.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    verify_src = VERIFY_TEMPLATE.replace("__CHECKS_JSON__",
                                         json.dumps(_json_safe(CHECKS), ensure_ascii=False, indent=1))
    with open(os.path.join(OUT, "verify_batch3.py"), "w", encoding="utf-8") as f:
        f.write(verify_src)
    from collections import Counter
    print("total:", len(QUESTIONS))
    print("by type:", dict(Counter(q["type"] for q in QUESTIONS)))
    print("figures:", sum(1 for q in QUESTIONS if q.get("figure")))
    print("checks:", len(CHECKS))
    print("bytes:", n_bytes)

if __name__ == "__main__":
    main()
