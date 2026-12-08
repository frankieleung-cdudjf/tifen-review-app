# -*- coding: utf-8 -*-
"""物理必修三向量题库·第九章 全库去重重生器（dedup-ch9）

任务：替换 packages/dedup-ch9.json 清单中的 417 道重复题，使本章 1248 道题干
全部不同（exact 去空白比较），且与 ch10/ch11/ch12/ch13/cross 及 keeper 表均不重复。

方法：
(A) 数值重生（193 道）：把原模板函数复制到此文件，拓宽参数取值表（只取干净值：
    整数或一位小数；由目标答案反推参数时过滤，保证答案干净、图像点坐标合理），
    用新随机种子反复调用，直到题干在全库唯一。图用模板自带 svg 函数按新参数重画。
    另修一处原模板瑕疵：p_three_charges 的 v=1 分支（左正右负）原配图误画成两正，
    本文件改为 svg_two_charges("+", "-")，与新题干一致。
(B) 题干改写（224 道概念类选择题）：只改题干，选项/答案/解析/图不动。
    每模板按选项组（pool）归类，每组写 3~4 条贴合本组选项内容的具体“焦点语”，
    再套 4 种问法组合成候选题干，按序取用、逐一验重。焦点语只点主题、不泄露答案。
(C) 全新仿制：本章未用（(A)(B) 已覆盖全部 417 道）。

校验：数值重生题的 check（kind/formula/params/expect/token）即新题校验依据，
由本脚本写回 verify_phys-bx3-ch9.py 的 CHECKS；(B) 类不改 CHECKS。
用法：python3 packages/dedup_gen_ch9.py
只改 packages/phys-bx3-ch9.json 与 packages/verify_phys-bx3-ch9.py，不动其他文件。
"""
import json, math, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (K, E_CHARGE, fmt, sci, mcq_options, multi_options,
                         svg_point_charge, svg_two_charges, FORBIDDEN)

PKG = os.path.dirname(os.path.abspath(__file__))
FORBIDDEN_ALL = FORBIDDEN + ["叉乘", "叉积", "混合积", "行列式", "洛必达", "泰勒", "定积分"]


def exact(s):
    return re.sub(r"\s+", "", str(s))


def norm(s):
    s = str(s).replace("$", " ")
    s = re.sub(r"\d+(\.\d+)?", "#", s)
    s = re.sub(r"\s+", "", s)
    return s


def clean1(x):
    """x 是否为整数或一位小数（用于参数干净值判定）。"""
    return abs(x - round(x)) < 1e-9 or abs(x * 10 - round(x * 10)) < 1e-9


class Retry(Exception):
    """本次参数组合不干净/不合要求，换种子重试。"""


def svg_pendulum(theta_deg=30, label_q="q"):
    import math as _m
    w, h = 420, 320
    cx, cy = 210, 40
    L = 170
    th = _m.radians(theta_deg)
    bx, by = cx + L * _m.sin(th), cy + L * _m.cos(th)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="serif" font-size="14">']
    s.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>')
    s.append(f'<line x1="60" y1="{cy}" x2="360" y2="{cy}" stroke="#111827" stroke-width="2"/>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="14" fill="#fef3c7" stroke="#111827" stroke-width="1.6"/>')
    s.append(f'<text x="{bx:.0f}" y="{by+5:.0f}" text-anchor="middle">+</text>')
    s.append(f'<text x="{bx+22:.0f}" y="{by+5:.0f}">{label_q}</text>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+150}" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="5,4"/>')
    s.append(f'<text x="{cx-14}" y="{cy+170}">θ</text>')
    s.append(f'<line x1="{bx:.1f}" y1="{by+16:.1f}" x2="{bx:.1f}" y2="{by+64:.1f}" stroke="#dc2626" stroke-width="1.8"/>')
    s.append(f'<polygon points="{bx:.1f},{by+70:.1f} {bx-5:.1f},{by+58:.1f} {bx+5:.1f},{by+58:.1f}" fill="#dc2626"/>')
    s.append(f'<text x="{bx+10:.1f}" y="{by+52:.1f}" fill="#dc2626">mg</text>')
    s.append(f'<line x1="{bx+16:.1f}" y1="{by:.1f}" x2="{bx+64:.1f}" y2="{by:.1f}" stroke="#2563eb" stroke-width="1.8"/>')
    s.append(f'<polygon points="{bx+70:.1f},{by:.1f} {bx+58:.1f},{by-5:.1f} {bx+58:.1f},{by+5:.1f}" fill="#2563eb"/>')
    s.append(f'<text x="{bx+26:.1f}" y="{by-10:.1f}" fill="#2563eb">F</text>')
    s.append(f'<text x="{w/2}" y="{h-12}" text-anchor="middle" font-size="12" fill="#374151">悬挂带电小球的受力示意</text>')
    s.append('</svg>')
    return "".join(s)

# ================= (A) 数值重生模板：原模板复制 + 拓宽参数表 =================
def sc_coulomb_F(rng, cp, v):
    q1 = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]) * 1e-6
    q2 = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]) * 1e-6
    r = rng.choice([0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6])
    F = K * q1 * q2 / r ** 2
    scen = ["真空中两个点电荷", "真空中有两个静止的点电荷", "两个可视为点电荷的小球"][v]
    stem = (f"{scen}，电荷量分别为 ${fmt(q1*1e6)}\\mu\\mathrm{{C}}$ 和 ${fmt(q2*1e6)}\\mu\\mathrm{{C}}$，"
            f"相距 ${fmt(r)}\\ \\mathrm{{m}}$。它们之间的库仑力大小为（ ）")
    corr = f"${fmt(F)}\\ \\mathrm{{N}}$"
    dist = [f"${fmt(F*2)}\\ \\mathrm{{N}}$", f"${fmt(F/2)}\\ \\mathrm{{N}}$", f"${fmt(F*4)}\\ \\mathrm{{N}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由库仑定律 $F=k\\dfrac{{q_1q_2}}{{r^2}}$，代入 $k=9.0\\times 10^9\\ \\mathrm{{N\\cdot m^2/C^2}}$，"
           f"$q_1={fmt(q1*1e6)}\\mu\\mathrm{{C}}$，$q_2={fmt(q2*1e6)}\\mu\\mathrm{{C}}$，$r={fmt(r)}\\ \\mathrm{{m}}$，"
           f"得 $F={fmt(F)}\\ \\mathrm{{N}}$。【得分点】库仑定律写对、电荷量换算成库仑、距离平方。【易错点】$\\mu\\mathrm{{C}}$ 未换算成 $\\mathrm{{C}}$，或把 $r$ 写成 $r^2$ 的一次方。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "coulomb",
        "params": {"q1": q1, "q2": q2, "r": r}, "expect": F, "token": fmt(F)}, ("基础", "基础")
def sc_e_point(rng, cp, v):
    Q = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]) * 1e-6
    r = rng.choice([0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6])
    E = K * Q / r ** 2
    scen = ["真空中一点电荷", "一孤立点电荷", "一固定点电荷"][v]
    stem = (f"{scen}的电荷量为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，则距它 ${fmt(r)}\\ \\mathrm{{m}}$ 处一点的电场强度大小为（ ）")
    corr = f"${sci(E)}\\ \\mathrm{{N/C}}$"
    dist = [f"${sci(E*2)}\\ \\mathrm{{N/C}}$", f"${sci(E/2)}\\ \\mathrm{{N/C}}$", f"${sci(E*4)}\\ \\mathrm{{N/C}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：点电荷场强 $E=k\\dfrac{{Q}}{{r^2}}=9.0\\times 10^9\\times\\dfrac{{{fmt(Q*1e6)}\\times 10^{{-6}}}}{{{fmt(r)}^2}}"
           f"={sci(E)}\\ \\mathrm{{N/C}}$。【得分点】点电荷场强公式、$r^2$ 在分母。【易错点】把 $E=kQ/r^2$ 与定义式 $E=F/q$ 混用，代入试探电荷电量。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "e_point",
        "params": {"Q": Q, "r": r}, "expect": E, "token": fmt(E)}, ("基础", "基础")
def sc_e_def(rng, cp, v):
    # 由目标场强反推：E 取干净值，q 取干净值，F=E*q 须为干净 mN 数，否则重试
    E = rng.choice([1000, 1200, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 8000, 10000, 12000, 15000, 20000])
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    F = E * q
    if not clean1(F * 1e3):
        raise Retry()
    scen = ["电场中某点放入一试探电荷", "一试探电荷放在电场中的某点", "电场中 A 点放一检验电荷"][v]
    stem = (f"{scen}，电荷量为 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$，受到的电场力为 ${fmt(F*1e3)}\\times 10^{{-3}}\\ \\mathrm{{N}}$，"
            f"则该点的电场强度大小为（ ）")
    corr = f"${fmt(E)}\\ \\mathrm{{N/C}}$"
    dist = [f"${fmt(E*10)}\\ \\mathrm{{N/C}}$", f"${fmt(E/10)}\\ \\mathrm{{N/C}}$", f"${fmt(E*2)}\\ \\mathrm{{N/C}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由定义式 $E=\\dfrac{{F}}{{q}}=\\dfrac{{{fmt(F*1e3)}\\times 10^{{-3}}}}{{{fmt(q*1e6)}\\times 10^{{-6}}}}={fmt(E)}\\ \\mathrm{{N/C}}$。"
           f"【得分点】比值定义式、单位换算。【易错点】误认为 $E$ 与 $q$ 成反比——$E$ 由电场本身决定，与试探电荷无关。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "e_def",
        "params": {"F": F, "q": q}, "expect": E, "token": fmt(E)}, ("基础", "基础")
def sc_electron_num(rng, cp, v):
    n_exp = rng.randint(10, 99)
    Q = n_exp * 1e-7
    n = Q / E_CHARGE
    scen = ["一物体带电荷量", "一带电体所带电荷量", "某小球带电荷量"][v]
    stem = (f"{scen}为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$（元电荷 $e=1.6\\times 10^{{-19}}\\ \\mathrm{{C}}$），"
            f"则该物体缺少（或多余）电子的数目约为（ ）")
    corr = f"${sci(n)}$ 个"
    dist = [f"${sci(n*10)}$ 个", f"${sci(n/10)}$ 个", f"${sci(n*2)}$ 个"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $Q=ne$ 得 $n=\\dfrac{{Q}}{{e}}=\\dfrac{{{fmt(Q*1e6)}\\times 10^{{-6}}}}{{1.6\\times 10^{{-19}}}}={sci(n)}$。"
           f"【得分点】元电荷数值、电荷量量子化 $Q=\\pm ne$。【易错点】$\\mu\\mathrm{{C}}$ 换算成 $\\mathrm{{C}}$ 时指数算错。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "electron_num",
        "params": {"Q": Q}, "expect": n, "token": sci(n)}, ("基础", "基础")
def sc_coulomb_ratio(rng, cp, v):
    kq = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12])
    kr = rng.choice([2, 3, 4, 5, 6])
    if v % 2 == 0:
        ratio = kq ** 2 / kr ** 2
        stem = (f"真空中两点电荷的电荷量均增大到原来的 ${kq}$ 倍，同时它们之间的距离增大到原来的 ${kr}$ 倍，"
                f"则它们之间的库仑力变为原来的（ ）")
        corr = f"${fmt(ratio)}$ 倍"
        dist = [f"${fmt(kq/kr**2)}$ 倍", f"${fmt(kq**2/kr)}$ 倍", f"${fmt(kq**2*kr)}$ 倍"]
        ana = (f"解：由 $F=k\\dfrac{{q_1q_2}}{{r^2}}$，$F\\propto\\dfrac{{q_1q_2}}{{r^2}}$，两电荷量均变为 ${kq}$ 倍，"
               f"分子变为 ${kq}^2$ 倍，分母变为 ${kr}^2$ 倍，故 $F\'=\\dfrac{{{kq}^2}}{{{kr}^2}}F={fmt(ratio)}F$。"
               f"【得分点】两个电荷量都要算、$r^2$ 同时算。【易错点】只算一个电荷量的变化，或把 $r$ 的变化当成一次方。")
        check = {"kind": "formula", "formula": "ratio",
                 "params": {"a": kq ** 2, "b": kr ** 2}, "expect": ratio, "token": fmt(ratio)}
    else:
        ratio = kq / kr ** 2
        stem = (f"真空中两点电荷，其中一个电荷的电荷量变为原来的 ${kq}$ 倍，另一个不变，距离变为原来的 ${kr}$ 倍，"
                f"则它们之间的库仑力变为原来的（ ）")
        corr = f"${fmt(ratio)}$ 倍"
        dist = [f"${fmt(kq*kr)}$ 倍", f"${fmt(kq/kr)}$ 倍", f"${fmt(kq*kr**2)}$ 倍"]
        ana = (f"解：由 $F=k\\dfrac{{q_1q_2}}{{r^2}}$，$F\\propto\\dfrac{{q_1q_2}}{{r^2}}$，故 $F\'=\\dfrac{{{kq}}}{{{kr}^2}}F={fmt(ratio)}F$。"
               f"【得分点】正比、反比关系同时考虑。【易错点】只考虑电荷量变化、漏掉 $r^2$，或把 $r$ 的变化当成一次方。")
        check = {"kind": "formula", "formula": "ratio",
                 "params": {"a": kq, "b": kr ** 2}, "expect": ratio, "token": fmt(ratio)}
    opts, ans = mcq_options(rng, corr, dist)
    return stem, ans, ana, opts, None, check, ("基础", "基础")
def sc_balance_tan(rng, cp, v):
    m = rng.choice([2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e-3
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6]) * 1e-6
    E = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6]) * 1e4
    F = q * E
    theta = math.degrees(math.atan(F / (m * 10)))
    if not (0.25 <= F / (m * 10) <= 5):
        raise Retry()  # 夹角过大/过小，摆线图失真，换参数
    scen = ["用绝缘细线悬挂一带电小球", "一质量为 $m$ 的带电小球用绝缘线悬挂", "一带电小球悬挂在匀强电场中"][v]
    stem = (f"{scen}，小球质量 ${fmt(m*1e3)}\\ \\mathrm{{g}}$、电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$，"
            f"置于水平向右的匀强电场 $E={fmt(E/1e4)}\\times 10^4\\ \\mathrm{{N/C}}$ 中，平衡时细线与竖直方向的夹角 $\\theta$ 满足 $\\tan\\theta$ 约为（ ）（$g$ 取 $10\\ \\mathrm{{m/s^2}}$）")
    _tan = F / (m * 10)
    corr = f"${fmt(_tan)}$"
    dist = [f"${fmt(_tan+1)}$", f"${fmt(_tan+2)}$", f"${fmt(_tan/2)}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：平衡时 $F=qE={fmt(q*1e6)}\\times 10^{{-6}}\\times{fmt(E/1e4)}\\times 10^4={fmt(F)}\\ \\mathrm{{N}}$，"
           f"$\\tan\\theta=\\dfrac{{F}}{{mg}}=\\dfrac{{{fmt(F)}}}{{{fmt(m*1e3)}\\times 10^{{-3}}\\times 10}}={fmt(F/(m*10))}$。"
           f"【得分点】三力平衡、$\\tan\\theta=F/mg$。【易错点】把 $\\tan\\theta$ 写成 $mg/F$，或电场力方向弄反。")
    return stem, ans, ana, opts, svg_pendulum(round(theta)), {"kind": "formula", "formula": "quotient",
        "params": {"a": F, "b": m * 10}, "expect": F / (m * 10), "token": fmt(F / (m * 10))}, ("中档", "中档")
def sc_midpoint_field(rng, cp, v):
    Q = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.2, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6])
    E1 = K * Q / (r / 2) ** 2
    kind = v % 3
    if kind == 0:
        stem = (f"真空中两个等量同种点电荷，电荷量均为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，相距 ${fmt(r)}\\ \\mathrm{{m}}$，"
                f"则它们连线中点处的电场强度大小为（ ）")
        corr = "$0$"
        dist = [f"${sci(E1)}\\ \\mathrm{{N/C}}$", f"${sci(E1/2)}\\ \\mathrm{{N/C}}$", f"${sci(2*E1)}\\ \\mathrm{{N/C}}$"]
        ana = ("解：两等量同种电荷在连线中点处产生的场强大小相等、方向相反，矢量和为零。"
               "【得分点】场强是矢量、叠加看方向。【易错点】只算大小相加，漏掉方向相反。")
        check = {"kind": "fixed", "token": "矢量和为零"}
        fig = svg_two_charges("+", "+")
    elif kind == 1:
        E = 2 * E1
        stem = (f"真空中两个等量异种点电荷，电荷量大小均为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，相距 ${fmt(r)}\\ \\mathrm{{m}}$，"
                f"则它们连线中点处的电场强度大小为（ ）")
        corr = f"${sci(E)}\\ \\mathrm{{N/C}}$"
        dist = ["$0$", f"${sci(E1)}\\ \\mathrm{{N/C}}$", f"${sci(4*E1)}\\ \\mathrm{{N/C}}$"]
        ana = (f"解：两电荷在中点处场强大小均为 $E_1=k\\dfrac{{Q}}{{(r/2)^2}}={sci(E1)}\\ \\mathrm{{N/C}}$，方向相同（均指向负电荷），"
               f"故 $E=2E_1={sci(E)}\\ \\mathrm{{N/C}}$。【得分点】中点到两电荷距离均为 $r/2$、方向相同相加。【易错点】误用 $r$ 代替 $r/2$。")
        check = {"kind": "formula", "formula": "product", "params": {"a": 2, "b": E1}, "expect": E, "token": sci(E)}
        fig = svg_two_charges("+", "-")
    else:
        stem = (f"真空中两个等量同种点电荷，电荷量均为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，相距 ${fmt(r)}\\ \\mathrm{{m}}$，"
                f"则它们连线中点处的电场强度大小为（ ）")
        corr = "$0$"
        dist = [f"${sci(E1)}\\ \\mathrm{{N/C}}$", f"${sci(2*E1)}\\ \\mathrm{{N/C}}$", f"${sci(E1/2)}\\ \\mathrm{{N/C}}$"]
        ana = ("解：两等量同种电荷在连线中点处产生的场强大小相等、方向相反，矢量和为零。"
               "【得分点】场强是矢量、叠加看方向。【易错点】只算大小相加，漏掉方向相反。")
        check = {"kind": "fixed", "token": "矢量和为零"}
        fig = svg_two_charges("+", "+")
    opts, ans = mcq_options(rng, corr, dist)
    return stem, ans, ana, opts, fig, check, ("中档", "基础")
def sc_dynamics_a(rng, cp, v):
    # 由目标加速度反推：a 取干净值，m、E 取干净值，q=a*m/E 须为干净 μC 数
    a = rng.choice([5, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200])
    m = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-3
    E = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e4
    q = a * m / E
    if not (0.5e-6 <= q <= 10e-6 and clean1(q * 1e6)):
        raise Retry()
    scen = ["一质量为 $m$ 的带电粒子", "一带电微粒", "一带电油滴"][v]
    stem = (f"{scen}，质量 ${fmt(m*1e3)}\\ \\mathrm{{g}}$、电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$，"
            f"在场强 $E={fmt(E/1e4)}\\times 10^4\\ \\mathrm{{N/C}}$ 的匀强电场中由静止释放（不计重力），"
            f"则它的加速度大小为（ ）")
    corr = f"${fmt(a)}\\ \\mathrm{{m/s^2}}$"
    dist = [f"${fmt(a*10)}\\ \\mathrm{{m/s^2}}$", f"${fmt(a/10)}\\ \\mathrm{{m/s^2}}$", f"${fmt(a*2)}\\ \\mathrm{{m/s^2}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：$F=qE={fmt(q*E)}\\ \\mathrm{{N}}$，由牛顿第二定律 $a=\\dfrac{{F}}{{m}}=\\dfrac{{qE}}{{m}}={fmt(a)}\\ \\mathrm{{m/s^2}}$。"
           f"【得分点】$F=qE$、$a=F/m$ 两式联立。【易错点】质量单位 $\\mathrm{{g}}$ 未换算成 $\\mathrm{{kg}}$。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "accel_a",
        "params": {"q": q, "E": E, "m": m}, "expect": a, "token": fmt(a)}, ("基础", "基础")

# ================= 填空模板 =================
def f_coulomb(rng, cp, v):
    q1 = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]) * 1e-6
    q2 = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]) * 1e-6
    r = rng.choice([0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5])
    F = K * q1 * q2 / r ** 2
    stem = (f"真空中两点电荷电荷量分别为 ${fmt(q1*1e6)}\\mu\\mathrm{{C}}$、${fmt(q2*1e6)}\\mu\\mathrm{{C}}$，"
            f"相距 ${fmt(r)}\\ \\mathrm{{m}}$，它们之间的库仑力大小为 ____$\\ \\mathrm{{N}}$。")
    ans = f"${fmt(F)}$"
    ana = (f"解：$F=k\\dfrac{{q_1q_2}}{{r^2}}=9.0\\times 10^9\\times\\dfrac{{{fmt(q1*1e6)}\\times 10^{{-6}}\\times{fmt(q2*1e6)}\\times 10^{{-6}}}}{{{fmt(r)}^2}}={fmt(F)}\\ \\mathrm{{N}}$。"
           f"【得分点】公式、换算、$r^2$。【易错点】$\\mu\\mathrm{{C}}$ 未换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "coulomb",
        "params": {"q1": q1, "q2": q2, "r": r}, "expect": F, "token": fmt(F)}, ("基础", "基础")
def f_e_point(rng, cp, v):
    Q = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]) * 1e-6
    r = rng.choice([0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6])
    E = K * Q / r ** 2
    stem = (f"真空中一点电荷电荷量为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，距它 ${fmt(r)}\\ \\mathrm{{m}}$ 处的电场强度大小为 ____$\\ \\mathrm{{N/C}}$。")
    ans = f"${sci(E)}$"
    ana = (f"解：$E=k\\dfrac{{Q}}{{r^2}}={sci(E)}\\ \\mathrm{{N/C}}$。【得分点】点电荷场强公式。【易错点】把 $r$ 当成 $r^2$ 的一次方。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "e_point",
        "params": {"Q": Q, "r": r}, "expect": E, "token": sci(E)}, ("基础", "基础")
def f_q_from_FE(rng, cp, v):
    # 由目标电荷量反推：q 取干净值，E 取干净值，F=q*E 须为干净 mN 数
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e-6
    E = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e3
    F = q * E
    if not clean1(F * 1e3):
        raise Retry()
    stem = (f"电场中某点电场强度为 ${fmt(E/1e3)}\\times 10^3\\ \\mathrm{{N/C}}$，一电荷在该点受到的电场力为 ${fmt(F*1e3)}\\times 10^{{-3}}\\ \\mathrm{{N}}$，"
            f"则该电荷的电荷量为 ____$\\ \\mathrm{{C}}$。")
    ans = f"${sci(q)}$"
    ana = (f"解：由 $F=qE$ 得 $q=\\dfrac{{F}}{{E}}=\\dfrac{{{fmt(F*1e3)}\\times 10^{{-3}}}}{{{fmt(E/1e3)}\\times 10^3}}={sci(q)}\\ \\mathrm{{C}}$。"
           f"【得分点】$F=qE$ 变形。【易错点】$F$、$E$ 数量级相除时指数算错。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "quotient",
        "params": {"a": F, "b": E}, "expect": q, "token": sci(q)}, ("基础", "基础")
def f_electron_num(rng, cp, v):
    n_exp = rng.randint(10, 99)
    Q = n_exp * 1e-7
    n = Q / E_CHARGE
    stem = (f"一物体带电荷量 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，元电荷 $e=1.6\\times 10^{{-19}}\\ \\mathrm{{C}}$，"
            f"则它多余（或缺少）电子的数目约为 ____个。")
    ans = f"${sci(n)}$"
    ana = (f"解：$n=\\dfrac{{Q}}{{e}}={sci(n)}$。【得分点】$Q=ne$。【易错点】指数换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "electron_num",
        "params": {"Q": Q}, "expect": n, "token": sci(n)}, ("基础", "基础")
def f_force_ratio(rng, cp, v):
    kq = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12])
    kr = rng.choice([2, 3, 4, 5, 6])
    both = rng.choice([True, False])
    if both:
        ratio = kq ** 2 / kr ** 2
        stem = (f"真空中两点电荷的电荷量均变为原来的 ${kq}$ 倍，同时距离变为原来的 ${kr}$ 倍，"
                f"则它们之间的库仑力变为原来的 ____倍。")
        ana = (f"解：$F\\propto q_1q_2/r^2$，两电荷量均变 ${kq}$ 倍，分子变 ${kq}^2$ 倍，分母变 ${kr}^2$ 倍，"
               f"$F\'=\\dfrac{{{kq}^2}}{{{kr}^2}}F={fmt(ratio)}F$。【得分点】两个电荷量都要算。【易错点】只算一个电荷量、漏掉平方。")
        params = {"a": kq ** 2, "b": kr ** 2}
    else:
        ratio = kq / kr ** 2
        stem = (f"真空中两点电荷，一个电荷的电荷量变为原来的 ${kq}$ 倍，另一个不变，距离变为原来的 ${kr}$ 倍，"
                f"则它们之间的库仑力变为原来的 ____倍。")
        ana = (f"解：$F\\propto q_1q_2/r^2$，$F\'=\\dfrac{{{kq}}}{{{kr}^2}}F={fmt(ratio)}F$。【得分点】正反比同时算。【易错点】漏掉平方。")
        params = {"a": kq, "b": kr ** 2}
    ans = f"${fmt(ratio)}$"
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "ratio",
        "params": params, "expect": ratio, "token": fmt(ratio)}, ("基础", "基础")
def f_balance_q(rng, cp, v):
    m = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-3
    E = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e4
    theta = rng.choice([30, 45, 60])
    tan = math.tan(math.radians(theta))
    q = m * 10 * tan / E
    stem = (f"一质量 ${fmt(m*1e3)}\\ \\mathrm{{g}}$ 的带电小球用绝缘线悬挂在水平匀强电场 $E={fmt(E/1e4)}\\times 10^4\\ \\mathrm{{N/C}}$ 中，"
            f"平衡时细线与竖直方向成 ${theta}^\\circ$ 角，则小球的电荷量为 ____$\\ \\mathrm{{C}}$。（$g$ 取 $10\\ \\mathrm{{m/s^2}}$，$\\tan {theta}^\\circ={fmt(tan)}$）")
    ans = f"${sci(q)}$"
    ana = (f"解：平衡时 $qE=mg\\tan\\theta$，$q=\\dfrac{{mg\\tan\\theta}}{{E}}=\\dfrac{{{fmt(m*1e3)}\\times 10^{{-3}}\\times 10\\times{fmt(tan)}}}{{{fmt(E/1e4)}\\times 10^4}}={sci(q)}\\ \\mathrm{{C}}$。"
           f"【得分点】三力平衡列式。【易错点】$\\tan\\theta$ 与 $\\sin\\theta$ 混用。")
    return stem, ans, ana, None, svg_pendulum(theta), {"kind": "formula", "formula": "quotient",
        "params": {"a": m * 10 * tan, "b": E}, "expect": q, "token": sci(q)}, ("中档", "中档")

# ================= 解答模板 =================
def p_two_charges_field(rng, cp, v):
    Q1 = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    Q2 = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.3, 0.6])  # 只取 0.3 的倍数，使 x=r/3 为干净值（0.1/0.2）
    x = r / 3
    E1b = K * Q1 / x ** 2
    E2b = K * Q2 / (r + x) ** 2
    E = abs(E1b - E2b)
    stem = (f"真空中 A、B 两点固定有电荷量分别为 $Q_1={fmt(Q1*1e6)}\\mu\\mathrm{{C}}$、$Q_2={fmt(Q2*1e6)}\\mu\\mathrm{{C}}$ 的正点电荷，"
            f"A、B 相距 ${fmt(r)}\\ \\mathrm{{m}}$。求：（1）A 点左侧、距 A ${fmt(x)}\\ \\mathrm{{m}}$ 处 P 点的电场强度大小；"
            f"（2）若在 P 点放入电荷量 $q=2\\mu\\mathrm{{C}}$ 的正电荷，它受到的电场力大小。")
    Fq = E * 2e-6
    ans = f"（1）${sci(E)}\\ \\mathrm{{N/C}}$；（2）${fmt(Fq)}\\ \\mathrm{{N}}$。"
    ana = (f"解：（1）$Q_1$ 在 P 点产生的场强 $E_1=k\\dfrac{{Q_1}}{{x^2}}={sci(E1b)}\\ \\mathrm{{N/C}}$，方向向左；"
           f"$Q_2$ 在 P 点产生的场强 $E_2=k\\dfrac{{Q_2}}{{(r+x)^2}}={sci(E2b)}\\ \\mathrm{{N/C}}$，方向向右；"
           f"两场强方向相反，$E=|E_1-E_2|={sci(E)}\\ \\mathrm{{N/C}}$。"
           f"（2）$F=qE=2\\times 10^{{-6}}\\times{sci(E)}={fmt(Fq)}\\ \\mathrm{{N}}$。"
           f"【得分点】（1）两场强各算对、方向判断、矢量相减（4 分）；（2）$F=qE$ 代入（2 分）。【易错点】把 $r+x$ 写成 $r-x$，或大小直接相加。")
    return stem, ans, ana, None, svg_two_charges("+", "+", "r"), {"kind": "formula", "formula": "diff2",
        "params": {"a": E1b, "b": E2b}, "expect": E, "token": sci(E)}, ("中档", "中档")
def p_balance_ball(rng, cp, v):
    m = rng.choice([2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e-3
    q = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    E = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e4
    F = q * E
    T = math.hypot(F, m * 10)
    theta = math.degrees(math.atan(F / (m * 10)))
    if not (0.25 <= F / (m * 10) <= 5):
        raise Retry()
    stem = (f"用长为 $0.5\\ \\mathrm{{m}}$ 的绝缘细线悬挂一质量 ${fmt(m*1e3)}\\ \\mathrm{{g}}$、电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$ 的带电小球，"
            f"置于水平向右的匀强电场 $E={fmt(E/1e4)}\\times 10^4\\ \\mathrm{{N/C}}$ 中。求小球平衡时：（1）细线与竖直方向的夹角 $\\theta$ 的正切值；"
            f"（2）细线的拉力大小。（$g$ 取 $10\\ \\mathrm{{m/s^2}}$）")
    ans = f"（1）$\\tan\\theta={fmt(F/(m*10))}$；（2）${fmt(T)}\\ \\mathrm{{N}}$。"
    ana = (f"解：小球受重力 $mg$、电场力 $F=qE$、拉力 $T$ 三力平衡。"
           f"（1）$F=qE={fmt(F)}\\ \\mathrm{{N}}$，$\\tan\\theta=\\dfrac{{F}}{{mg}}=\\dfrac{{{fmt(F)}}}{{{fmt(m*1e3)}\\times 10^{{-3}}\\times 10}}={fmt(F/(m*10))}$。"
           f"（2）$T=\\sqrt{{F^2+(mg)^2}}=\\sqrt{{{fmt(F)}^2+{fmt(m*10)}^2}}={fmt(T)}\\ \\mathrm{{N}}$。"
           f"【得分点】（1）受力分析、电场力、$\\tan\\theta=F/mg$（3 分）；（2）勾股求合力（3 分）。【易错点】拉力误写成 $mg/\\cos\\theta$ 时 $\\theta$ 取错，或漏掉电场力。")
    return stem, ans, ana, None, svg_pendulum(round(theta)), {"kind": "formula", "formula": "quotient",
        "params": {"a": F, "b": m * 10}, "expect": F / (m * 10), "token": fmt(F / (m * 10))}, ("中档", "中档")
def p_dynamics(rng, cp, v):
    # 由目标加速度反推 q（与 sc_dynamics_a 同法），t 取干净值
    a = rng.choice([5, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200])
    m = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-3
    E = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e4
    t = rng.choice([1, 2, 3, 4, 5]) * 1e-2
    q = a * m / E
    if not (0.5e-6 <= q <= 10e-6 and clean1(q * 1e6)):
        raise Retry()
    vv = a * t
    s = 0.5 * a * t ** 2
    stem = (f"一质量 ${fmt(m*1e3)}\\ \\mathrm{{g}}$、电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$ 的带电粒子，在场强 $E={fmt(E/1e4)}\\times 10^4\\ \\mathrm{{N/C}}$ 的匀强电场中由静止开始运动（不计重力）。求："
            f"（1）粒子的加速度大小；（2）经过 ${fmt(t*1e2)}\\times 10^{{-2}}\\ \\mathrm{{s}}$ 后粒子的速度大小和位移大小。")
    ans = f"（1）${fmt(a)}\\ \\mathrm{{m/s^2}}$；（2）速度 ${fmt(vv)}\\ \\mathrm{{m/s}}$，位移 ${fmt(s)}\\ \\mathrm{{m}}$。"
    ana = (f"解：（1）$F=qE$，$a=\\dfrac{{qE}}{{m}}={fmt(a)}\\ \\mathrm{{m/s^2}}$。"
           f"（2）$v=at={fmt(a)}\\times{fmt(t*1e2)}\\times 10^{{-2}}={fmt(vv)}\\ \\mathrm{{m/s}}$；"
           f"$x=\\dfrac{{1}}{{2}}at^2={fmt(s)}\\ \\mathrm{{m}}$。"
           f"【得分点】（1）$F=qE$ 与 $a=F/m$（3 分）；（2）匀加速公式各 2 分。【易错点】$t$ 的 $10^{{-2}}$ 数量级漏乘。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "accel_a",
        "params": {"q": q, "E": E, "m": m}, "expect": a, "token": fmt(a)}, ("中档", "基础")
def p_three_charges(rng, cp, v):
    r = rng.choice([0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6])
    Q = rng.choice([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 8]) * 1e-6
    Q2 = Q / 4
    if v % 2 == 0:
        stem = (f"真空中有三个点电荷排在一条直线上，两端固定两个电荷量均为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$ 的正电荷，相距 ${fmt(r)}\\ \\mathrm{{m}}$。"
                f"现要在它们连线中点放入第三个点电荷，使三个电荷都处于平衡状态。求第三个点电荷的电性与电荷量。")
        ans = f"带负电，电荷量为 ${fmt(Q2*1e6)}\\mu\\mathrm{{C}}$。"
        ana = (f"解：按“三电荷平衡”规律“两同夹异、两大夹小”，中间电荷应带负电。设中间电荷量为 $Q_2$，"
               f"对左端电荷：$k\\dfrac{{QQ_2}}{{(r/2)^2}}=k\\dfrac{{Q^2}}{{r^2}}$，得 $Q_2=\\dfrac{{Q}}{{4}}={fmt(Q2*1e6)}\\mu\\mathrm{{C}}$。"
               f"中间电荷受两侧等大反向库仑力，合力为零，也平衡。"
               f"【得分点】“两同夹异”定电性（2 分）；对端电荷列平衡方程（3 分）；$Q_2=Q/4$（2 分）。【易错点】只对中间电荷列方程得不出电荷量；把 $r/2$ 写成 $r$。")
    else:
        stem = (f"真空中有三个点电荷排在一条直线上，左端固定电荷量为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$ 的正电荷，右端固定电荷量为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$ 的负电荷，两者相距 ${fmt(r)}\\ \\mathrm{{m}}$。"
                f"现要在它们连线中点放入第三个点电荷，使三个电荷都处于平衡状态。求第三个点电荷的电性与电荷量。")
        ans = f"带正电，电荷量为 ${fmt(Q2*1e6)}\\mu\\mathrm{{C}}$。"
        ana = (f"解：设中间电荷为 $Q_2$。对左端正电荷：它受右端负电荷的引力向右，须受中间电荷向左的斥力平衡，故中间电荷带正电；"
               f"由 $k\\dfrac{{QQ_2}}{{(r/2)^2}}=k\\dfrac{{Q^2}}{{r^2}}$，得 $Q_2=\\dfrac{{Q}}{{4}}={fmt(Q2*1e6)}\\mu\\mathrm{{C}}$。"
               f"同理可验算右端与中间电荷也平衡。"
               f"【得分点】由受力方向定电性（2 分）；对端电荷列平衡方程（3 分）；$Q_2=Q/4$（2 分）。【易错点】只对中间电荷列方程得不出电荷量；把 $r/2$ 写成 $r$。")
    fig = svg_two_charges("+", "+") if v % 2 == 0 else svg_two_charges("+", "-")  # 修正原模板瑕疵：左正右负不得画成两正
    return stem, ans, ana, None, fig, {"kind": "formula", "formula": "quotient",
        "params": {"a": Q, "b": 4}, "expect": Q2, "token": fmt(Q2 * 1e6)}, ("较难", "中档")
def p_coulomb_energy(rng, cp, v):
    q1 = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    q2 = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    m = rng.choice([1, 1.5, 2, 2.5, 4, 5]) * 1e-3
    r1 = rng.choice([0.1, 0.12, 0.15, 0.2, 0.25])
    r2 = r1 * 2
    dU = K * q1 * q2 * (1 / r1 - 1 / r2)
    vv = math.sqrt(2 * dU / m)
    stem = (f"真空中固定一点电荷 $Q={fmt(q1*1e6)}\\mu\\mathrm{{C}}$，另一质量 ${fmt(m*1e3)}\\ \\mathrm{{g}}$、电荷量 ${fmt(q2*1e6)}\\mu\\mathrm{{C}}$ 的点电荷"
            f"从距 $Q$ 为 ${fmt(r1)}\\ \\mathrm{{m}}$ 处由静止释放（不计重力）。求它运动到距 $Q$ 为 ${fmt(r2)}\\ \\mathrm{{m}}$ 处时的速度大小。")
    ans = f"${fmt(vv)}\\ \\mathrm{{m/s}}$。"
    ana = (f"解：库仑力做功等于电势能减少：$W=kQq\\left(\\dfrac{{1}}{{r_1}}-\\dfrac{{1}}{{r_2}}\\right)={fmt(dU)}\\ \\mathrm{{J}}$。"
           f"由动能定理 $W=\\dfrac{{1}}{{2}}mv^2$，得 $v=\\sqrt{{\\dfrac{{2W}}{{m}}}}={fmt(vv)}\\ \\mathrm{{m/s}}$。"
           f"【得分点】电势能差公式（3 分）；动能定理（3 分）。【易错点】把 $1/r_1-1/r_2$ 写成 $1/(r_2-r_1)$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "sqrt2",
        "params": {"a": dU / m}, "expect": vv, "token": fmt(vv)}, ("较难", "较难")
def p_superposition_calc(rng, cp, v):
    Q = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6])
    E1 = K * Q / (r / 2) ** 2
    E = 2 * E1
    fac = rng.choice([0.25, 0.5, 0.75])
    stem = (f"真空中两个等量异种点电荷，电荷量大小均为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，相距 ${fmt(r)}\\ \\mathrm{{m}}$。"
            f"求：（1）连线中点处电场强度的大小与方向；（2）连线中垂线上距中点 ${fmt(r*fac)}\\ \\mathrm{{m}}$ 处场强的定性判断（比中点处大还是小）。")
    ans = f"（1）${sci(E)}\\ \\mathrm{{N/C}}$，方向由正电荷指向负电荷；（2）比中点处小。"
    ana = (f"解：（1）中点到两电荷距离均为 $r/2={fmt(r/2)}\\ \\mathrm{{m}}$，每一点电荷在中点产生的场强大小均为 "
           f"$E_1=k\\dfrac{{Q}}{{(r/2)^2}}={sci(E1)}\\ \\mathrm{{N/C}}$，方向均由正电荷指向负电荷，故合场强 $E=2E_1={sci(E)}\\ \\mathrm{{N/C}}$。"
           f"（2）中垂线上离中点越远，场强越小，故该处场强比中点处小。"
           f"【得分点】（1）$r/2$、方向相同相加（4 分）；（2）中垂线场强分布规律（2 分）。【易错点】中点距离误用 $r$。")
    return stem, ans, ana, None, svg_two_charges("+", "-"), {"kind": "formula", "formula": "product",
        "params": {"a": 2, "b": E1}, "expect": E, "token": sci(E)}, ("中档", "中档")

NUMERIC = {
    "sc_coulomb_F": sc_coulomb_F, "sc_e_point": sc_e_point, "sc_e_def": sc_e_def,
    "sc_electron_num": sc_electron_num, "sc_coulomb_ratio": sc_coulomb_ratio,
    "sc_balance_tan": sc_balance_tan, "sc_midpoint_field": sc_midpoint_field,
    "sc_dynamics_a": sc_dynamics_a,
    "f_coulomb": f_coulomb, "f_e_point": f_e_point, "f_q_from_FE": f_q_from_FE,
    "f_electron_num": f_electron_num, "f_force_ratio": f_force_ratio,
    "f_balance_q": f_balance_q,
    "p_two_charges_field": p_two_charges_field, "p_balance_ball": p_balance_ball,
    "p_dynamics": p_dynamics, "p_three_charges": p_three_charges,
    "p_coulomb_energy": p_coulomb_energy, "p_superposition_calc": p_superposition_calc,
}
# ================= (B) 概念题题干改写：选项组（pool）焦点语库 =================
# 每组 key 为该组正确选项的特征子串（用于从现题选项中识别所属组）；
# focuses 为贴合本组选项内容的具体焦点语（只点主题、不泄露答案）；
# 问法 frames 与焦点语组合成候选题干，按序取用、逐一验重。
SC_FRAMES = [
    "下列关于{focus}的说法，正确的是（ ）",
    "关于{focus}，下列说法中正确的是（ ）",
    "下列说法中，关于{focus}正确的是（ ）",
    "关于{focus}的下列说法，正确的是（ ）",
]
MC_FRAMES = [
    "下列关于{focus}的说法，正确的有（ ）",
    "关于{focus}，下列说法中正确的有（ ）",
    "下列说法中，关于{focus}正确的有（ ）",
    "关于{focus}的下列说法，正确的有（ ）",
]
FL_FRAMES = [
    "如图所示为某电场的电场线分布，下列关于{focus}的说法，正确的是（ ）",
    "如图所示为某电场的电场线分布，关于{focus}，下列说法中正确的是（ ）",
    "如图所示的电场线分布中，关于{focus}，下列说法正确的是（ ）",
    "如图所示为某电场的电场线分布，关于{focus}的下列说法，正确的是（ ）",
]

CONCEPT_POOLS = {
    "sc_concept_charge": {"frames": SC_FRAMES, "pools": [
        {"key": "元电荷是最小的电荷量",
         "focuses": ["元电荷的含义与带电体电荷量的取值", "元电荷与电子、质子的区别", "元电荷数值的特点"]},
        {"key": "摩擦起电的本质是电子在物体间转移",
         "focuses": ["摩擦起电的本质与电荷总量", "摩擦起电后两物体所带电荷的异同", "摩擦起电的适用对象"]},
        {"key": "电荷既不能创造也不能消灭",
         "focuses": ["电荷守恒定律的内容与适用范围", "电荷守恒定律中电荷的转移与转化", "正负电荷抵消后电荷总量的变化"]},
        {"key": "验电器利用同种电荷相互排斥",
         "focuses": ["验电器的工作原理与功能", "验电器箔片张开说明的问题", "验电器能否测出电荷量数值"]},
        {"key": "导体导电是因为内部有大量自由移动的电荷",
         "focuses": ["导体与绝缘体导电能力的差别", "导体导电的原因", "半导体导电能力与温度的关系"]},
        {"key": "两个相同导体接触后电荷量平分",
         "focuses": ["接触起电后电荷量的分配规律", "不同导体接触后电荷是否平分", "接触起电前后电荷总量的变化"]},
    ]},
    "sc_fieldline_read": {"frames": FL_FRAMES, "pools": [
        {"key": "电场线起于正电荷、止于负电荷",
         "focuses": ["电场线的起止、疏密与场强的关系", "电场线疏密表示的物理意义", "电场线各点切线方向的含义"]},
        {"key": "该处电场强度越大，电荷在该处受力越大",
         "focuses": ["电场线疏密与场强大小、电荷受力的关系", "电场线越密处场强与受力的变化", "电场线疏密与电势高低的关系"]},
        {"key": "只有在电场线为直线且初速度为零",
         "focuses": ["带电粒子运动轨迹与电场线重合的条件", "电场线与带电粒子运动轨迹的区别", "曲线电场线中粒子轨迹的走向"]},
        {"key": "正点电荷的电场线从电荷出发向外发散",
         "focuses": ["正、负点电荷电场线的分布特点", "点电荷电场线的形状与起止", "点电荷处电场线是否相交"]},
        {"key": "匀强电场的电场线是疏密均匀",
         "focuses": ["匀强电场电场线的分布特点", "匀强电场电场线的疏密与形状", "匀强电场中电场线与电荷位置的关系"]},
    ]},
    "sc_induction": {"frames": SC_FRAMES, "pools": [
        {"key": "导体靠近带电体时，近端感应出异种电荷",
         "focuses": ["静电感应现象中导体两端的电荷分布", "静电感应时导体内部自由电子的移动", "感应起电后导体整体的带电情况"]},
        {"key": "处于静电平衡的导体内部场强处处为零",
         "focuses": ["静电平衡导体的内部场强与电荷分布", "静电平衡时导体表面电荷面密度的特点", "静电平衡导体是否一定不带电"]},
        {"key": "避雷针利用尖端放电原理",
         "focuses": ["避雷针的工作原理与作用", "避雷针的安装位置与防雷效果", "避雷针能否消除雷电"]},
        {"key": "接地的金属壳既能屏蔽外电场对壳内的影响",
         "focuses": ["静电屏蔽的作用与接地的影响", "金属网能否起屏蔽作用", "静电屏蔽的原理"]},
        {"key": "导体尖端处电荷面密度大、场强强",
         "focuses": ["尖端放电发生的原因与条件", "导体表面曲率与放电难易的关系", "尖端放电与尖端电荷量的关系"]},
        {"key": "油罐车尾部拖地的铁链",
         "focuses": ["防止静电危害的常见措施", "空气湿度对静电危害的影响", "静电防止的目的与方法"]},
    ]},
    "mc_coulomb": {"frames": MC_FRAMES, "pools": [
        {"key": "点电荷是一种理想化模型",
         "focuses": ["点电荷理想化模型的含义与适用条件", "把带电体看作点电荷的条件", "点电荷模型与带电体体积的关系", "点电荷概念的理解"]},
        {"key": "两个相同导体接触后电荷量平分",
         "focuses": ["接触起电后电荷量的分配与库仑力大小关系", "相同导体接触后的电荷分配", "库仑力大小与距离的关系", "库仑定律中的平方反比关系"]},
        {"key": "点电荷的电荷量可以是",
         "focuses": ["点电荷电荷量的取值规律与库仑扭秤实验", "电荷量的量子化与库仑扭秤实验的作用", "库仑扭秤实验的测量思想", "元电荷整数倍规律与扭秤实验"]},
    ]},
    "mc_field": {"frames": MC_FRAMES, "pools": [
        {"key": "电场强度由电场本身决定",
         "focuses": ["电场强度的决定因素与矢量方向", "电场强度与试探电荷的关系", "电场强度的矢量性", "比值定义式 E=F/q 的理解"]},
        {"key": "点电荷场强公式",
         "focuses": ["匀强电场的场强特点与点电荷场强公式", "点电荷场强公式中 Q 的含义", "匀强电场各点场强的异同", "E=kQ/r² 的适用对象"]},
        {"key": "电场是客观存在的特殊物质",
         "focuses": ["电场的物质性与电场力的作用", "电场是否真实存在", "电场的基本性质", "电场与电场线的关系"]},
    ]},
    "mc_fieldline": {"frames": MC_FRAMES, "pools": [
        {"key": "电场线越密的地方场强越大",
         "focuses": ["电场线疏密与场强大小、电势变化的关系", "电场线疏密表示的场强强弱", "沿电场线方向电势的变化", "电场线与电势高低的关系"]},
        {"key": "电场线与等势面处处垂直",
         "focuses": ["带电粒子受力方向与电场线、等势面的关系", "电场线与等势面的位置关系", "正电荷在电场中的受力方向", "电场线方向与带电粒子受力的关系"]},
        {"key": "电场线从正电荷出发，到负电荷终止",
         "focuses": ["电场线的起止与等量异种电荷中垂线场强方向", "电场线从正电荷到负电荷的起止规律", "等量异种电荷连线中垂线上的场强方向", "电场线起止规律与中垂线场强"]},
    ]},
    "mc_static": {"frames": MC_FRAMES, "pools": [
        {"key": "摩擦起电的本质是电子转移",
         "focuses": ["摩擦起电与感应起电的本质", "摩擦起电过程中的电子转移", "感应起电后导体两端的电荷分布", "两种起电方式的比较"]},
        {"key": "静电平衡时导体内部场强为零",
         "focuses": ["静电平衡时导体内部场强与电荷分布", "静电平衡导体的场强特点", "静电平衡时电荷的分布位置", "导体静电平衡的规律"]},
        {"key": "静电除尘利用带电尘粒在电场中受力运动",
         "focuses": ["静电除尘与静电喷涂的工作原理", "静电在除尘中的应用", "静电喷涂中带电微粒的运动", "静电现象的实际应用"]},
    ]},
}

# 独立复算（与校验脚本 FORMULAS 同义，本地先验一遍）
K9 = 9.0e9
EC19 = 1.6e-19
FORMULAS = {
    "coulomb": lambda p: K9 * p["q1"] * p["q2"] / p["r"] ** 2,
    "e_point": lambda p: K9 * p["Q"] / p["r"] ** 2,
    "e_def": lambda p: p["F"] / p["q"],
    "electron_num": lambda p: p["Q"] / EC19,
    "accel_a": lambda p: p["q"] * p["E"] / p["m"],
    "ratio": lambda p: p["a"] / p["b"],
    "product": lambda p: p["a"] * p["b"],
    "quotient": lambda p: p["a"] / p["b"],
    "diff2": lambda p: p["a"] - p["b"],
    "sqrt2": lambda p: (2 * p["a"]) ** 0.5,
}


def close(a, b, rel=0.02):
    a, b = float(a), float(b)
    if b == 0:
        return abs(a) < 1e-12
    return abs(a - b) / abs(b) <= rel

# ================= 主驱动 =================
def main():
    ch9 = json.load(open(os.path.join(PKG, "phys-bx3-ch9.json"), encoding="utf-8"))
    ded = json.load(open(os.path.join(PKG, "dedup-ch9.json"), encoding="utf-8"))
    keeper = json.load(open(os.path.join(PKG, "dedup-keeper-stems.json"), encoding="utf-8"))
    qmap = {q["id"]: q for q in ch9}
    # 全库题干集合：本章全部 + 其余五章全部 + keeper 表（keeper 即全库不同题干表）
    global_stems = set(keeper["stems"])
    for name in ["ch9", "ch10", "ch11", "ch12", "ch13", "cross"]:
        d = json.load(open(os.path.join(PKG, f"phys-bx3-{name}.json"), encoding="utf-8"))
        global_stems |= {exact(q["stem"]) for q in d}
    print(f"global stems: {len(global_stems)}")

    new_stems = set()
    new_checks = {}   # qid -> check（仅 A/C 类）
    methods = {"A": 0, "B": 0, "C": 0}
    per_template = {}
    exceptions = []
    updates = {}      # qid -> dict(stem=..., answer=..., analysis=..., options=..., figure=.../None)

    def validate_common(qid, stem, ans, ana, opts, fig, has_figure, old_q):
        if exact(stem) in global_stems:
            return "stem 与全库现有题干重复"
        if exact(stem) in new_stems:
            return "stem 与本批已生成新题重复"
        for txt in [stem, ans, ana] + list(opts or []):
            if txt.count("$") % 2:
                return f"LaTeX $ 不平衡：{txt[:40]}"
            for bad in FORBIDDEN_ALL:
                if bad in txt:
                    return f"禁词 {bad}"
        if opts is not None:
            txts = [o[3:].strip() for o in opts]
            if len(set(txts)) != 4:
                return "选项重复"
        if bool(fig) != has_figure:
            return "有图要求不符"
        return None

    for rep in ded["replacements"]:
        qid, tpl = rep["qid"], rep["template"]
        old_q = qmap[qid]
        per_template[tpl] = per_template.get(tpl, 0) + 1
        m = re.match(r"PHY-BX3-(\d{3})-([ABC])-(\d{2})", qid)
        cpno, letter = int(m.group(1)), m.group(2)
        v = "ABC".index(letter)
        if tpl in NUMERIC:
            fn = NUMERIC[tpl]
            done = None
            for attempt in range(500):
                rng = random.Random(f"dedup9|{qid}|{attempt}")
                try:
                    stem, ans, ana, opts, fig, check, diff = fn(rng, cpno, v)
                except Retry:
                    continue
                except AssertionError as e:
                    raise RuntimeError(f"{qid} 模板断言失败：{e}")
                err = validate_common(qid, stem, ans, ana, opts, fig, rep["has_figure"], old_q)
                if err:
                    continue
                if (diff[0], diff[1]) != (old_q["difficulty"]["gaokao"], old_q["difficulty"]["school"]):
                    raise RuntimeError(f"{qid} 难度与原题不符：{diff}")
                if check["kind"] == "formula":
                    try:
                        got = FORMULAS[check["formula"]](check["params"])
                    except Exception as e:
                        raise RuntimeError(f"{qid} 复算公式异常：{e}")
                    if not close(got, check["expect"]):
                        raise RuntimeError(f"{qid} 本地复算不过：{got} vs {check['expect']}")
                    if norm(check["token"]) not in norm(ans + ana):
                        raise RuntimeError(f"{qid} token 未命中：{check['token']}")
                elif check["kind"] == "fixed":
                    if norm(check["token"]) not in norm(ans + ana):
                        raise RuntimeError(f"{qid} fixed token 未命中：{check['token']}")
                else:
                    raise RuntimeError(f"{qid} 未知 check kind")
                done = (stem, ans, ana, opts, fig, check)
                break
            if done is None:
                exceptions.append({"qid": qid, "reason": "500 次尝试未生成全库唯一题干"})
                continue
            stem, ans, ana, opts, fig, check = done
            new_stems.add(exact(stem))
            new_checks[qid] = check
            updates[qid] = {"stem": stem, "answer": ans, "analysis": ana,
                            "options": opts, "figure": fig}
            methods["A"] += 1
        elif tpl in CONCEPT_POOLS:
            spec = CONCEPT_POOLS[tpl]
            opt_text = " ".join(old_q.get("options") or [])
            pool = None
            for p in spec["pools"]:
                if p["key"] in opt_text:
                    pool = p
                    break
            if pool is None:
                exceptions.append({"qid": qid, "reason": "未匹配到选项组"})
                continue
            picked = None
            for focus in pool["focuses"]:
                for frame in spec["frames"]:
                    stem = frame.format(focus=focus)
                    if exact(stem) in global_stems or exact(stem) in new_stems:
                        continue
                    err = validate_common(qid, stem, old_q["answer"], old_q["analysis"],
                                          old_q.get("options"), old_q.get("figure"),
                                          rep["has_figure"], old_q)
                    if err:
                        continue
                    picked = stem
                    break
                if picked:
                    break
            if picked is None:
                exceptions.append({"qid": qid, "reason": "焦点语×问法组合已耗尽，仍有重复"})
                continue
            new_stems.add(exact(picked))
            updates[qid] = {"stem": picked}
            methods["B"] += 1
        else:
            exceptions.append({"qid": qid, "reason": f"未知模板 {tpl}，未处理"})
    print(f"methods: {methods}")
    print(f"per_template: {json.dumps(per_template, ensure_ascii=False, sort_keys=True)}")
    print(f"exceptions: {exceptions}")
    if exceptions:
        raise SystemExit(f"有 {len(exceptions)} 道未完成，停止写回：{exceptions[:5]}")
    assert len(updates) == len(ded["replacements"]) == 417, (len(updates), len(ded["replacements"]))

    # ---- 写回 ch9 JSON（保持原格式：indent=2、无尾换行）----
    for q in ch9:
        u = updates.get(q["id"])
        if not u:
            continue
        for k in ("stem", "answer", "analysis"):
            if k in u:
                q[k] = u[k]
        if "options" in u:
            if u["options"] is not None:
                q["options"] = u["options"]
            else:
                q.pop("options", None)
        if "figure" in u:
            if u["figure"]:
                q["figure"] = u["figure"]
            else:
                q.pop("figure", None)
    with open(os.path.join(PKG, "phys-bx3-ch9.json"), "w", encoding="utf-8") as f:
        f.write(json.dumps(ch9, ensure_ascii=False, indent=2))

    # ---- 更新校验脚本 CHECKS（仅 A 类条目；B 类不动）----
    vpath = os.path.join(PKG, "verify_phys-bx3-ch9.py")
    vsrc = open(vpath, encoding="utf-8").read()
    m = re.search(r"^CHECKS = (\{.*?\n\})\nEXPECT_TOTAL", vsrc, re.S | re.M)
    assert m, "未找到 CHECKS 段"
    checks = json.loads(m.group(1))
    assert len(checks) == 1248
    for qid, ck in new_checks.items():
        checks[qid] = ck
    new_block = json.dumps(checks, ensure_ascii=False, indent=1)
    new_src = vsrc[:m.start(1)] + new_block + vsrc[m.end(1):]
    # 确认除 CHECKS 段外无任何改动
    import difflib
    old_lines, new_lines = vsrc.splitlines(), new_src.splitlines()
    diffs = [l for l in difflib.unified_diff(old_lines, new_lines, lineterm="")]
    changed = [l for l in diffs if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    assert changed, "CHECKS 未变化？"
    with open(vpath, "w", encoding="utf-8") as f:
        f.write(new_src)
    print(f"verify CHECKS updated: {len(new_checks)} entries; changed lines in verify file: {len(changed)}")

    # ---- 本章去重自查 ----
    stems = [exact(q["stem"]) for q in ch9]
    print(f"本章不同题干数：{len(set(stems))} / {len(stems)}")
    other = set()
    for name in ["ch10", "ch11", "ch12", "ch13", "cross"]:
        d = json.load(open(os.path.join(PKG, f"phys-bx3-{name}.json"), encoding="utf-8"))
        other |= {exact(q["stem"]) for q in d}
    cross_dup = [q["id"] for q in ch9 if exact(q["stem"]) in other]
    print(f"与他章题干重复：{cross_dup}")
    bad_words = []
    for q in ch9:
        for txt in [q["stem"], q["answer"], q["analysis"]] + list(q.get("options") or []):
            for bad in FORBIDDEN_ALL:
                if bad in txt:
                    bad_words.append((q["id"], bad))
    print(f"禁词命中：{bad_words}")
    print("DONE")


if __name__ == "__main__":
    main()
