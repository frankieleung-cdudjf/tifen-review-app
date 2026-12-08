# -*- coding: utf-8 -*-
"""生成物理必修三向量题库·第九章：52考点 x 3套 x 8道 = 1248道。
每道题的数值答案在生成时由 sympy/数值算出并登记 CHECKS；
校验脚本 verify_phys_bx3_ch9.py 独立重算。只写新文件，不改现有文件，不跑 git。
"""
import json, math, os, random, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (K, E_CHARGE, fmt, sci, mcq_options, multi_options,
                         qdict, chap_str, svg_point_charge, svg_two_charges,
                         svg_plot, VERIFY_TEMPLATE, FORBIDDEN, rephrase)

OUT = os.path.dirname(os.path.abspath(__file__))
CHECKS = {}
QUESTIONS = []
CHAPTER = "第九章 静电场及其应用"
PKG_NAME = "phys-bx3-ch9"
TITLE = "物理必修三向量题库·第九章 静电场及其应用"

CPS = [c for c in json.load(open(os.path.join(OUT, "phys_bx3_checkpoints.json"), encoding="utf-8"))
       if c["chapter"] == CHAPTER]


def seed(cp, letter, slot):
    return random.Random(zlib.crc32(f"PHY-BX3-{cp:03d}-{letter}-{slot}".encode()))


def reg(qid, check):
    CHECKS[qid] = check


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

# ================= 单选模板 =================
def sc_coulomb_F(rng, cp, v):
    q1 = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    q2 = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5])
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
    Q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 9]) * 1e-6
    r = rng.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5])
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
    F = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12]) * 1e-3
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6]) * 1e-6
    E = F / q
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


def sc_concept_charge(rng, cp, v):
    pools = [
        ("关于元电荷，下列说法正确的是（ ）",
         "元电荷是最小的电荷量，任何带电体的电荷量都是元电荷的整数倍",
         ["元电荷就是电子本身", "元电荷的数值可以任意取值", "元电荷就是质子所带的电荷量"]),
        ("关于摩擦起电，下列说法正确的是（ ）",
         "摩擦起电的本质是电子在物体间转移，电荷总量保持不变",
         ["摩擦起电创造了新的电荷", "摩擦起电后两物体带同种电荷", "只有绝缘体才能摩擦起电"]),
        ("关于电荷守恒定律，下列说法正确的是（ ）",
         "电荷既不能创造也不能消灭，只能转移或转化，总量保持不变",
         ["电荷守恒只适用于摩擦起电过程", "电荷可以在不同物体间凭空产生", "正负电荷可以相互抵消后消失"]),
        ("关于验电器，下列说法正确的是（ ）",
         "验电器利用同种电荷相互排斥的原理检验物体是否带电",
         ["验电器可以直接测出物体所带电荷量的数值", "验电器箔片张开说明物体一定带正电", "验电器只能检验负电荷"]),
        ("关于导体与绝缘体，下列说法正确的是（ ）",
         "导体导电是因为内部有大量自由移动的电荷，绝缘体内部自由电荷极少",
         ["绝缘体在任何情况下都不导电", "导体带电后电荷只分布在导体内部", "半导体导电能力与温度无关"]),
        ("关于接触起电，下列说法正确的是（ ）",
         "两个相同导体接触后电荷量平分，接触起电前后电荷总量不变",
         ["接触起电后两导体一定带异种电荷", "接触起电会使电荷总量增加", "不同导体接触后电荷也一定平分"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】概念表述完整准确。【易错点】把元电荷与电子、质子等同；误以为起电过程创造了电荷。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_fieldline_read(rng, cp, v):
    fig = svg_two_charges("+", "-", "r") if v % 2 == 0 else svg_point_charge("+")
    pools = [
        ("如图所示为某电场的电场线分布，关于电场线的说法正确的是（ ）",
         "电场线起于正电荷、止于负电荷，疏密表示场强大小",
         ["电场线是真实存在的曲线", "电场线可以相交", "电场线上每一点的切线方向与该点场强方向垂直"]),
        ("如图所示，电场线越密的地方，下列判断正确的是（ ）",
         "该处电场强度越大，电荷在该处受力越大",
         ["该处电场强度越小", "该处电势一定越高", "电场线越密处电势能一定越大"]),
        ("关于电场线与带电粒子运动轨迹，下列说法正确的是（ ）",
         "只有在电场线为直线且初速度为零（或沿电场线）时，轨迹才与电场线重合",
         ["带电粒子的运动轨迹一定与电场线重合", "电场线就是带电粒子的运动轨迹", "曲线电场线中粒子轨迹必定沿电场线运动"]),
        ("关于点电荷电场线分布，下列说法正确的是（ ）",
         "正点电荷的电场线从电荷出发向外发散，负点电荷的电场线从无穷远处汇入电荷",
         ["正点电荷的电场线向内汇聚", "点电荷的电场线是闭合曲线", "电场线在点电荷处可以相交"]),
        ("关于匀强电场的电场线，下列说法正确的是（ ）",
         "匀强电场的电场线是疏密均匀、互相平行的直线",
         ["匀强电场的电场线是发散的曲线", "匀强电场中电场线越靠近电荷越密", "匀强电场的电场线可以相交"]), 
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】电场线三性：不闭合、不相交、疏密表强弱。【易错点】把电场线当成真实轨迹；认为电场线密处电势一定高。")
    return stem, ans, ana, opts, fig, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_coulomb_ratio(rng, cp, v):
    kq = rng.choice([2, 3, 4, 5, 6, 8, 9])
    kr = rng.choice([2, 3, 4, 5])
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
    m = rng.choice([2, 4, 5, 10]) * 1e-3
    q = rng.choice([1, 2, 3, 4, 5]) * 1e-6
    E = rng.choice([1, 2, 3, 4, 5]) * 1e4
    F = q * E
    theta = math.degrees(math.atan(F / (m * 10)))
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
    Q = rng.choice([2, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.2, 0.3, 0.4, 0.5, 0.6])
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
    m = rng.choice([1, 1.5, 2, 2.5, 4, 5]) * 1e-3
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5]) * 1e-6
    E = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5]) * 1e4
    a = q * E / m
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


def sc_induction(rng, cp, v):
    pools = [
        ("关于静电感应，下列说法正确的是（ ）",
         "导体靠近带电体时，近端感应出异种电荷、远端感应出同种电荷",
         ["静电感应中导体内部的自由电子不发生移动", "感应起电后导体整体带电量一定为零", "静电感应只能发生在绝缘体上"]),
        ("关于静电平衡，下列说法正确的是（ ）",
         "处于静电平衡的导体内部场强处处为零，电荷只分布在外表面",
         ["静电平衡时导体内部仍有电荷定向移动", "静电平衡的导体一定不带电", "静电平衡时导体表面各处电荷面密度相同"]),
        ("关于避雷针，下列说法正确的是（ ）",
         "避雷针利用尖端放电原理，把雷云电荷导入大地",
         ["避雷针能把雷电完全消除", "避雷针应安装在建筑物内部", "避雷针越粗越能防止雷击"]),
        ("关于静电屏蔽，下列说法正确的是（ ）",
         "接地的金属壳既能屏蔽外电场对壳内的影响，也能屏蔽壳内电荷对外界的影响",
         ["金属网不能起屏蔽作用", "静电屏蔽是因为金属壳把电荷全部吸收了", "屏蔽效果与金属壳是否接地无关"]),
        ("关于尖端放电，下列说法正确的是（ ）",
         "导体尖端处电荷面密度大、场强强，容易使空气电离而放电",
         ["导体表面越平坦处越容易放电", "尖端放电是因为尖端处电荷量最多", "尖端放电只发生在负电荷尖端"]),
        ("关于静电的防止，下列说法正确的是（ ）",
         "油罐车尾部拖地的铁链、印染车间保持湿度都是防止静电危害的措施",
         ["静电在任何场合都有害，应彻底消除", "增加空气湿度会加重静电危害", "静电防止就是不让物体带电"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】静电感应、静电平衡、尖端放电、屏蔽的概念完整。【易错点】混淆感应起电与接触起电；认为屏蔽就是隔绝电荷。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


SC = [sc_coulomb_F, sc_e_point, sc_e_def, sc_electron_num, sc_concept_charge,
      sc_fieldline_read, sc_coulomb_ratio, sc_balance_tan, sc_midpoint_field,
      sc_dynamics_a, sc_induction]

# ================= 多选模板 =================
def mc_coulomb(rng, cp, v):
    pools = [
        (["库仑定律适用于真空中的点电荷", "库仑力与两电荷电荷量的乘积成正比"],
         ["库仑力只存在于同种电荷之间", "库仑力与距离成正比"]),
        (["点电荷是一种理想化模型", "当带电体尺寸远小于距离时可视为点电荷"],
         ["点电荷就是体积很小的带电体", "任何带电体在任何情况下都是点电荷"]),
        (["静电力常量 $k$ 的数值由实验测得", "库仑力是矢量，遵循平行四边形定则"],
         ["库仑力是标量，只有大小", "库仑定律只适用于同种电荷"]),
        (["两个相同导体接触后电荷量平分", "库仑力大小与两电荷间距离的平方成反比"],
         ["接触后电荷量一定变为零", "库仑力大小与距离成正比"]),
        (["真空中两点电荷间的作用力与它们的电荷量乘积成正比", "库仑力也是一种相互作用力，遵循牛顿第三定律"],
         ["库仑力只作用在较大电荷上", "库仑力与万有引力没有相似之处"]),
        (["点电荷的电荷量可以是 $1.6\\times 10^{-19}\\ \\mathrm{C}$ 的整数倍", "库仑扭秤实验巧妙地把微小力放大测量"],
         ["点电荷的电荷量可以任意小", "库仑扭秤直接测出了电荷量数值"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于库仑定律和点电荷，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。选项错误处：点电荷是理想化模型，须满足尺寸远小于间距；库仑力与距离平方成反比，是矢量。"
           "【得分点】适用条件、理想化模型、矢量性三点齐全。【易错点】把点电荷当成小体积带电体。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_field(rng, cp, v):
    pools = [
        (["电场强度由电场本身决定，与试探电荷无关", "电场强度是矢量，方向与正试探电荷受力方向相同"],
         ["电场强度与试探电荷的电荷量成反比", "电场中某点没有试探电荷时该点场强为零"]),
        (["点电荷的场强大小与距离的平方成反比", "匀强电场中各点场强大小和方向都相同"],
         ["场强越大的地方电势一定越高", "电场线越密的地方电势一定越低"]),
        (["电场对放入其中的电荷有力的作用", "电场是客观存在的特殊物质"],
         ["电场是人们假想出来的，不真实存在", "电场只能通过电场线来描述"]),
        (["试探电荷的电荷量应足够小，以免影响原电场", "电场强度方向与负试探电荷受力方向相反"],
         ["试探电荷的体积越大测量越准确", "电场强度方向与负试探电荷受力方向相同"]),
        (["匀强电场中各点场强大小和方向都相同", "点电荷场强公式 $E=kQ/r^2$ 中 $Q$ 是场源电荷的电荷量"],
         ["匀强电场中各点场强大小不同", "点电荷场强公式中 $Q$ 是试探电荷的电荷量"]),
        (["电场力 $F=qE$ 中 $q$ 有正负，力方向随之改变", "电场强度单位 $\\mathrm{N/C}$ 与 $\\mathrm{V/m}$ 是等价的"],
         ["电场力方向与电荷正负无关", "电场强度单位只能是 $\\mathrm{N/C}$"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电场与电场强度，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。场强与电势是两个不同概念：场强大处电势未必高。"
           "【得分点】比值定义法、矢量性、物质性。【易错点】由 $E=F/q$ 误认 $E$ 与 $q$ 有关。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_fieldline(rng, cp, v):
    pools = [
        (["电场线起于正电荷、止于负电荷", "电场线在电场中不相交、不闭合"],
         ["电场线是真实存在的", "电场线上各点切线方向与场强方向垂直"]),
        (["电场线越密的地方场强越大", "沿电场线方向电势逐渐降低"],
         ["电场线越密的地方电势越高", "电场线密的地方电荷的电势能一定大"]),
        (["正电荷在电场中受力方向沿电场线切线方向", "电场线可用来定性描述电场强弱与方向"],
         ["带电粒子的轨迹一定沿电场线", "电场线就是电荷的运动轨迹"]),
        (["电场线从正电荷出发，到负电荷终止", "等量异种电荷连线中垂线上场强方向与连线平行"],
         ["电场线可以从负电荷出发到正电荷终止", "等量同种电荷连线中点场强最大"]),
        (["电场线越密，电场强度越大", "沿电场线方向电势逐渐降低"],
         ["电场线越密，电势越高", "逆着电场线方向电势降低"]),
        (["带电粒子在电场中受力方向沿场强方向（正电荷）", "电场线与等势面处处垂直"],
         ["带电粒子受力方向总与电场线垂直", "电场线与等势面处处平行"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电场线，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。电场线是假想曲线，轨迹与电场线重合有严格条件。"
           "【得分点】起止、疏密、不相交三性。【易错点】把电场线当轨迹、把疏密当电势高低。")
    return stem, ans, ana, opts, svg_two_charges("+", "-"), {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_static(rng, cp, v):
    pools = [
        (["静电平衡时导体内部场强为零", "静电平衡时电荷只分布在导体外表面"],
         ["静电平衡时导体内部仍有电荷定向移动", "导体越尖锐处电荷密度越小"]),
        (["避雷针利用尖端放电", "静电除尘利用带电粒子在电场中受力运动"],
         ["避雷针可以消除雷云中的电荷", "静电复印与电场力无关"]),
        (["摩擦起电的本质是电子转移", "感应起电时导体两端带异种电荷"],
         ["摩擦起电创造了电荷", "感应起电后导体两端带同种电荷"]),
        (["静电平衡时导体是等势体，表面是等势面", "导体尖端处电荷密度大、场强强"],
         ["静电平衡时导体内部电势处处不同", "导体表面平坦处电荷密度最大"]),
        (["静电除尘利用带电尘粒在电场中受力运动", "静电喷涂利用带电油漆微粒被工件吸附"],
         ["静电除尘利用磁场力", "静电喷涂与电场力无关"]),
        (["验电器箔片张角越大，带电体电荷量越多（定性）", "接地可以把导体上多余电荷导走"],
         ["验电器箔片张角与电荷量无关", "接地会使导体带上更多电荷"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于静电现象，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。尖端放电是曲率大处场强大、空气被电离。"
           "【得分点】静电平衡、尖端放电、静电利用。【易错点】认为屏蔽是吸收电荷、避雷针消除雷电。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


MC = [mc_coulomb, mc_field, mc_fieldline, mc_static]

# ================= 填空模板 =================
def f_coulomb(rng, cp, v):
    q1 = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    q2 = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.1, 0.15, 0.2, 0.25, 0.3])
    F = K * q1 * q2 / r ** 2
    stem = (f"真空中两点电荷电荷量分别为 ${fmt(q1*1e6)}\\mu\\mathrm{{C}}$、${fmt(q2*1e6)}\\mu\\mathrm{{C}}$，"
            f"相距 ${fmt(r)}\\ \\mathrm{{m}}$，它们之间的库仑力大小为 ____$\\ \\mathrm{{N}}$。")
    ans = f"${fmt(F)}$"
    ana = (f"解：$F=k\\dfrac{{q_1q_2}}{{r^2}}=9.0\\times 10^9\\times\\dfrac{{{fmt(q1*1e6)}\\times 10^{{-6}}\\times{fmt(q2*1e6)}\\times 10^{{-6}}}}{{{fmt(r)}^2}}={fmt(F)}\\ \\mathrm{{N}}$。"
           f"【得分点】公式、换算、$r^2$。【易错点】$\\mu\\mathrm{{C}}$ 未换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "coulomb",
        "params": {"q1": q1, "q2": q2, "r": r}, "expect": F, "token": fmt(F)}, ("基础", "基础")


def f_e_point(rng, cp, v):
    Q = rng.choice([1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.4])
    E = K * Q / r ** 2
    stem = (f"真空中一点电荷电荷量为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，距它 ${fmt(r)}\\ \\mathrm{{m}}$ 处的电场强度大小为 ____$\\ \\mathrm{{N/C}}$。")
    ans = f"${sci(E)}$"
    ana = (f"解：$E=k\\dfrac{{Q}}{{r^2}}={sci(E)}\\ \\mathrm{{N/C}}$。【得分点】点电荷场强公式。【易错点】把 $r$ 当成 $r^2$ 的一次方。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "e_point",
        "params": {"Q": Q, "r": r}, "expect": E, "token": sci(E)}, ("基础", "基础")


def f_q_from_FE(rng, cp, v):
    F = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12]) * 1e-3
    E = rng.choice([1, 1.5, 2, 2.5, 4, 5]) * 1e3
    q = F / E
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
    kq = rng.choice([2, 3, 4, 5, 6, 8, 9])
    kr = rng.choice([2, 3, 4, 5])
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
    m = rng.choice([1, 1.5, 2, 2.5, 5]) * 1e-3
    E = rng.choice([2, 2.5, 4, 5, 6]) * 1e4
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


FILL = [f_coulomb, f_e_point, f_q_from_FE, f_electron_num, f_force_ratio, f_balance_q]

# ================= 解答模板 =================
def p_two_charges_field(rng, cp, v):
    Q1 = rng.choice([2, 3, 4, 5, 6]) * 1e-6
    Q2 = rng.choice([2, 3, 4, 5, 6]) * 1e-6
    r = rng.choice([0.3, 0.4, 0.5, 0.6])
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
    m = rng.choice([2, 2.5, 4, 5, 8]) * 1e-3
    q = rng.choice([2, 2.5, 3, 4, 5, 6]) * 1e-6
    E = rng.choice([2, 2.5, 3, 4, 5, 6]) * 1e4
    F = q * E
    T = math.hypot(F, m * 10)
    theta = math.degrees(math.atan(F / (m * 10)))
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
    m = rng.choice([1, 1.5, 2, 2.5, 4]) * 1e-3
    q = rng.choice([1, 1.5, 2, 2.5, 4]) * 1e-6
    E = rng.choice([1, 1.5, 2, 2.5, 4]) * 1e4
    t = rng.choice([1, 2, 3, 5]) * 1e-2
    a = q * E / m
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
    r = rng.choice([0.2, 0.3, 0.4, 0.5])
    Q = rng.choice([2, 3, 4, 5, 6]) * 1e-6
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
    return stem, ans, ana, None, svg_two_charges("+", "+") if v % 2 == 0 else svg_two_charges("+", "-"), {"kind": "formula", "formula": "quotient",
        "params": {"a": Q, "b": 4}, "expect": Q2, "token": fmt(Q2 * 1e6)}, ("较难", "中档")


def p_coulomb_energy(rng, cp, v):
    q1 = rng.choice([2, 2.5, 3, 4, 5]) * 1e-6
    q2 = rng.choice([2, 2.5, 3, 4, 5]) * 1e-6
    m = rng.choice([1, 1.5, 2, 2.5, 4]) * 1e-3
    r1 = rng.choice([0.1, 0.15, 0.2])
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
    Q = rng.choice([2, 3, 4, 5, 6, 8]) * 1e-6
    r = rng.choice([0.2, 0.3, 0.4, 0.5, 0.6])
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


PROB = [p_two_charges_field, p_balance_ball, p_dynamics, p_three_charges,
        p_coulomb_energy, p_superposition_calc]

# ================= 组装 =================
def assemble():
    for ci, cp in enumerate(CPS):
        cpno = cp["cp"]
        ch_str = chap_str(CHAPTER, cp["point"])
        for si, letter in enumerate("ABC"):
            set_id = f"PHY-BX3-{cpno:03d}-{letter}"
            set_title = f"{cp['point']} 第{letter}套"
            sc_idx = [(ci * 3 + si * 3 + i) % len(SC) for i in range(3)]
            mc_idx = (ci + si) % len(MC)
            f_idx = [(ci * 2 + si * 2 + i) % len(FILL) for i in range(2)]
            p_idx = [(ci * 2 + si * 2 + i) % len(PROB) for i in range(2)]
            slots = ([("单选", SC[j], k) for k, j in enumerate(sc_idx)]
                     + [("多选", MC[mc_idx], 3)]
                     + [("填空", FILL[j], 4 + k) for k, j in enumerate(f_idx)]
                     + [("解答", PROB[j], 6 + k) for k, j in enumerate(p_idx)])
            for qtype, fn, slot in slots:
                rng = seed(cpno, letter, slot)
                stem, ans, ana, opts, fig, check, diff = fn(rng, cpno, si)
                qid = f"{set_id}-{slot+1:02d}"
                reg(qid, check)
                QUESTIONS.append(qdict(qid, ch_str, set_id, set_title, qtype,
                                       stem, ans, ana, diff, opts, fig))


def _json_safe(o):
    if isinstance(o, dict):
        return {k: _json_safe(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_json_safe(v) for v in o]
    if isinstance(o, (str, int, float, bool)) or o is None:
        return o
    return str(o)


def main():
    assemble()
    pkg_path = os.path.join(OUT, PKG_NAME + ".json")
    with open(pkg_path, "w", encoding="utf-8") as f:
        json.dump(QUESTIONS, f, ensure_ascii=False, indent=2)
    n_bytes = os.path.getsize(pkg_path)
    manifest = {
        "id": PKG_NAME,
        "title": TITLE,
        "subject": "物理",
        "chapter": f"高中物理必修第三册 · {CHAPTER}",
        "count": len(QUESTIONS),
        "structured": len(QUESTIONS),
        "pdfPacks": 0,
        "file": f"packages/{PKG_NAME}.json",
        "bytes": n_bytes,
        "downloadUrl": f"https://raw.githubusercontent.com/frankieleung-cdudjf/tifen-review-app/main/packages/{PKG_NAME}.json",
    }
    with open(os.path.join(OUT, f"manifest-{PKG_NAME}.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    verify_src = (VERIFY_TEMPLATE
                  .replace("__TITLE__", TITLE)
                  .replace("__SCRIPT__", f"verify_{PKG_NAME}.py")
                  .replace("__PKG__", PKG_NAME + ".json")
                  .replace("__CHECKS_JSON__", json.dumps(_json_safe(CHECKS), ensure_ascii=False, indent=1))
                  .replace("__TOTAL__", str(len(QUESTIONS)))
                  .replace("__SETS__", str(len(CPS) * 3))
                  .replace("__FORBIDDEN__", json.dumps(FORBIDDEN, ensure_ascii=False)))
    with open(os.path.join(OUT, f"verify_{PKG_NAME}.py"), "w", encoding="utf-8") as f:
        f.write(verify_src)
    from collections import Counter
    print("total:", len(QUESTIONS))
    print("by type:", dict(Counter(q["type"] for q in QUESTIONS)))
    print("figures:", sum(1 for q in QUESTIONS if q.get("figure")))
    print("checks:", len(CHECKS))
    print("bytes:", n_bytes)


if __name__ == "__main__":
    main()
