# -*- coding: utf-8 -*-
"""生成物理必修三向量题库·第十三章：39考点 x 3套 x 8道 = 936道。
数值答案生成时算出并登记 CHECKS；校验脚本独立重算。只写新文件，不改现有文件，不跑 git。
"""
import json, math, os, random, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (K, E0, E_CHARGE, H_PLANCK as H, C_LIGHT as CL, fmt, sci, mcq_options, multi_options,
                         qdict, chap_str, svg_plot,
                         VERIFY_TEMPLATE, FORBIDDEN, rephrase)

OUT = os.path.dirname(os.path.abspath(__file__))
CHECKS = {}
QUESTIONS = []
CHAPTER = "第十三章 电磁感应与电磁波初步"
PKG_NAME = "phys-bx3-ch13"
TITLE = "物理必修三向量题库·第十三章 电磁感应与电磁波初步"

CPS = [c for c in json.load(open(os.path.join(OUT, "phys_bx3_checkpoints.json"), encoding="utf-8"))
       if c["chapter"] == CHAPTER]


def seed(cp, letter, slot):
    return random.Random(zlib.crc32(f"PHY-BX3-{cp:03d}-{letter}-{slot}".encode()))


def reg(qid, check):
    CHECKS[qid] = check


def svg_magnet(w=520, h=300):
    """条形磁铁与磁感线示意图：N 极向外、S 极向内。"""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 300" width="520" height="300" font-family="sans-serif">']
    parts.append('<rect x="170" y="120" width="90" height="60" fill="#dc2626" stroke="#111" stroke-width="2"/>')
    parts.append('<rect x="260" y="120" width="90" height="60" fill="#2563eb" stroke="#111" stroke-width="2"/>')
    parts.append('<text x="215" y="157" font-size="26" fill="#fff" text-anchor="middle">N</text>')
    parts.append('<text x="305" y="157" font-size="26" fill="#fff" text-anchor="middle">S</text>')
    import math as _m
    for dy in (-70, -40, 40, 70):
        y0 = 150 + dy
        parts.append(f'<path d="M 170 {y0} C 90 {y0}, 60 150, 60 150" fill="none" stroke="#666" stroke-width="1.5" marker-end="url(#arr)"/>')
        parts.append(f'<path d="M 350 {y0} C 430 {y0}, 460 150, 460 150" fill="none" stroke="#666" stroke-width="1.5" marker-end="url(#arr)"/>')
    parts.append('<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L7,3 z" fill="#666"/></marker></defs>')
    parts.append('<text x="260" y="280" font-size="15" fill="#333" text-anchor="middle">条形磁铁的磁感线：外部从 N 极出发回到 S 极</text>')
    parts.append('</svg>')
    return "".join(parts)


def svg_flux_loop(B_deg, w=520, h=340):
    """穿过线圈的磁通量示意图：矩形线圈 + 均匀磁场箭头，标夹角。"""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 340" width="520" height="340" font-family="sans-serif">']
    parts.append('<rect x="180" y="90" width="160" height="160" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/>')
    parts.append('<text x="260" y="175" font-size="16" fill="#2563eb" text-anchor="middle">线圈面积 S</text>')
    for x in (140, 200, 260, 320, 380):
        parts.append(f'<line x1="{x}" y1="30" x2="{x}" y2="300" stroke="#dc2626" stroke-width="1.5" marker-end="url(#arr2)"/>')
    parts.append(f'<text x="60" y="40" font-size="16" fill="#dc2626">B（与线圈平面法线夹角 {fmt(B_deg)}°）</text>')
    parts.append('<defs><marker id="arr2" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L7,3 z" fill="#dc2626"/></marker></defs>')
    parts.append('<text x="260" y="325" font-size="15" fill="#333" text-anchor="middle">磁通量 Φ=BS·cosθ，θ 为 B 与线圈平面法线的夹角</text>')
    parts.append('</svg>')
    return "".join(parts)

# ================= 单选模板 =================
def sc_flux(rng, cp, v):
    B = rng.choice([0.2, 0.5, 1, 2])
    S = rng.choice([0.01, 0.02, 0.05, 0.1, 0.2])
    deg = rng.choice([0, 30, 45, 60])
    cosv = {0: 1, 30: math.sqrt(3) / 2, 45: math.sqrt(2) / 2, 60: 0.5}[deg]
    phi = B * S * cosv
    stem = (f"一匀强磁场磁感应强度 $B={fmt(B)}\\ \\mathrm{{T}}$，一面积为 ${fmt(S)}\\ \\mathrm{{m^2}}$ 的线圈平面与磁场方向垂直，"
            f"线圈平面法线与磁场方向的夹角为 ${fmt(deg)}°$，则穿过线圈的磁通量为（ ）")
    corr = f"${sci(phi)}\\ \\mathrm{{Wb}}$"
    dist = [f"${sci(B*S*1.5)}\\ \\mathrm{{Wb}}$", f"${sci(phi*2)}\\ \\mathrm{{Wb}}$", f"${sci(phi/2)}\\ \\mathrm{{Wb}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $\\Phi=BS\\cos\\theta={fmt(B)}\\times{fmt(S)}\\times{fmt(cosv)}={sci(phi)}\\ \\mathrm{{Wb}}$。"
           f"【得分点】$\\theta$ 是 $B$ 与法线的夹角。【易错点】把夹角当成与线圈平面的夹角；漏 $\\cos\\theta$。")
    return stem, ans, ana, opts, svg_flux_loop(deg), {"kind": "formula", "formula": "flux",
        "params": {"B": B, "S": S, "cos": cosv}, "expect": phi, "token": sci(phi)}, ("基础", "基础")


def sc_b_def(rng, cp, v):
    F = rng.choice([0.2, 0.4, 0.5, 1, 2])
    I = rng.choice([1, 2, 5, 10])
    L = rng.choice([0.1, 0.2, 0.5, 1])
    B = F / (I * L)
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入匀强磁场中受到的安培力为 ${fmt(F)}\\ \\mathrm{{N}}$，"
            f"则该处磁感应强度大小为（ ）")
    corr = f"${fmt(B)}\\ \\mathrm{{T}}$"
    dist = [f"${fmt(B*2)}\\ \\mathrm{{T}}$", f"${fmt(B/2)}\\ \\mathrm{{T}}$", f"${fmt(B*10)}\\ \\mathrm{{T}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $B=\\dfrac{{F}}{{IL}}=\\dfrac{{{fmt(F)}}}{{{fmt(I)}\\times{fmt(L)}}}={fmt(B)}\\ \\mathrm{{T}}$。"
           f"【得分点】$B=F/(IL)$ 仅当导线垂直于磁场。【易错点】$B$ 由磁场本身决定，不是 $F$、$I$、$L$ 的函数。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "b_def",
        "params": {"F": F, "I": I, "L": L}, "expect": B, "token": fmt(B)}, ("基础", "基础")


def sc_photon(rng, cp, v):
    nu = rng.choice([1, 2, 5, 10]) * 1e14
    E = H * nu
    stem = (f"一束光的频率为 $\\nu={fmt(nu/1e14)}\\times 10^{{14}}\\ \\mathrm{{Hz}}$，普朗克常量 $h=6.63\\times 10^{{-34}}\\ \\mathrm{{J\\cdot s}}$，"
            f"则单个光子的能量约为（ ）")
    corr = f"${sci(E)}\\ \\mathrm{{J}}$"
    dist = [f"${sci(E*2)}\\ \\mathrm{{J}}$", f"${sci(E/2)}\\ \\mathrm{{J}}$", f"${sci(E*10)}\\ \\mathrm{{J}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $E=h\\nu=6.63\\times 10^{{-34}}\\times{fmt(nu/1e14)}\\times 10^{{14}}={sci(E)}\\ \\mathrm{{J}}$。"
           f"【得分点】$E=h\\nu$、能量量子化。【易错点】频率与波长混淆；数量级算错。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "photon_e",
        "params": {"nu": nu}, "expect": E, "token": sci(E)}, ("基础", "基础")


def sc_wave_lambda(rng, cp, v):
    f = rng.choice([1, 2, 5, 10]) * 1e8
    lam = CL / f
    stem = (f"一电磁波的频率为 $f={fmt(f/1e8)}\\times 10^{{8}}\\ \\mathrm{{Hz}}$，真空中的光速 $c=3.0\\times 10^{{8}}\\ \\mathrm{{m/s}}$，"
            f"则该电磁波在真空中的波长为（ ）")
    corr = f"${fmt(lam)}\\ \\mathrm{{m}}$"
    dist = [f"${fmt(lam*2)}\\ \\mathrm{{m}}$", f"${fmt(lam/2)}\\ \\mathrm{{m}}$", f"${fmt(lam*10)}\\ \\mathrm{{m}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $\\lambda=\\dfrac{{c}}{{f}}=\\dfrac{{3.0\\times 10^8}}{{{fmt(f/1e8)}\\times 10^8}}={fmt(lam)}\\ \\mathrm{{m}}$。"
           f"【得分点】$c=\\lambda f$、真空光速。【易错点】$\\lambda$ 与 $f$ 关系写反。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "wave_lambda",
        "params": {"f": f}, "expect": lam, "token": fmt(lam)}, ("基础", "基础")


def sc_magnet_concept(rng, cp, v):
    pools = [
        ("关于磁场与磁感线，下列说法正确的是（ ）",
         "磁感线是为形象描述磁场而假想的曲线，磁场中某点磁感应强度的方向与该点磁感线的切线方向相同",
         ["磁感线是真实存在的曲线", "磁感线可以相交", "磁感线从 S 极出发回到 N 极（磁体外部）"]),
        ("关于磁感应强度，下列说法正确的是（ ）",
         "磁感应强度是矢量，方向与小磁针 N 极在该点的受力方向相同",
         ["磁感应强度是标量", "磁感应强度方向与小磁针 S 极受力方向相同", "磁感应强度由通电导线决定"]),
        ("如图所示为条形磁铁的磁感线，下列说法正确的是（ ）",
         "磁体外部磁感线从 N 极出发回到 S 极，磁极附近磁感线最密",
         ["磁体内部磁感线从 N 极指向 S 极", "磁感线越稀疏处磁感应强度越大", "磁感线是闭合曲线所以磁体外部不存在"]),
        ("关于地磁场，下列说法正确的是（ ）",
         "地磁场 N 极在地理南极附近，S 极在地理北极附近",
         ["地磁场 N 极在地理北极附近", "地磁场与地理极完全重合", "指南针 N 极指向地理南极"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    fig = svg_magnet() if "条形磁铁" in stem else None
    ana = (f"解：{corr}。【得分点】磁感线性质、$B$ 的方向规定。【易错点】磁感线是假想曲线；地磁两极与地理两极相反。")
    return stem, ans, ana, opts, fig, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_flux_concept(rng, cp, v):
    pools = [
        ("关于磁通量，下列说法正确的是（ ）",
         "磁通量是标量，其正负表示磁感线穿入还是穿出某面",
         ["磁通量是矢量", "磁通量只与磁场强弱有关", "磁通量为零处磁感应强度一定为零"]),
        ("关于磁通量的变化，下列说法正确的是（ ）",
         "磁通量变化可由磁感应强度、面积或夹角变化引起",
         ["磁通量变化只能由磁场变化引起", "面积变化时磁通量一定不变", "夹角变化时磁通量一定不变"]),
        ("线圈平面与磁场方向平行时，穿过线圈的磁通量为（ ）",
         "零",
         ["最大", "BS", "BS/2"]),
        ("关于磁通量的单位，下列说法正确的是（ ）",
         "磁通量的单位是韦伯（Wb），$1\\ \\mathrm{{Wb}}=1\\ \\mathrm{{T\\cdot m^2}}$",
         ["磁通量的单位是特斯拉", "磁通量的单位是安培", "$1\\ \\mathrm{{Wb}}=1\\ \\mathrm{{T/m^2}}$"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】$\\Phi=BS\\cos\\theta$、标量性。【易错点】把磁通量当矢量；$\\Phi=0$ 不代表 $B=0$。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_induction(rng, cp, v):
    pools = [
        ("关于电磁感应现象，下列说法正确的是（ ）",
         "闭合回路中磁通量发生变化时，回路中会产生感应电流",
         ["只要磁场存在就有感应电流", "不闭合的回路中磁通量变化也能产生感应电流", "磁通量不变时也有感应电流"]),
        ("关于产生感应电流的条件，下列说法正确的是（ ）",
         "穿过闭合回路的磁通量发生变化",
         ["穿过回路的磁通量不为零", "回路中有磁场", "回路是导体即可"]),
        ("下列实验中能观察到感应电流的是（ ）",
         "闭合线圈在磁场中转动，穿过它的磁通量不断变化",
         ["闭合线圈静止在匀强磁场中", "闭合线圈在磁场中平动且磁通量不变", "断开的线圈在磁场中转动"]),
        ("关于感应电动势，下列说法正确的是（ ）",
         "感应电动势由磁通量的变化快慢决定，磁通量变化越快，感应电动势越大",
         ["感应电动势由磁通量大小决定", "感应电动势与磁通量变化快慢无关", "磁通量变化越慢感应电动势越大"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】感应电流条件是 $\\Delta\\Phi\\neq 0$ 且回路闭合。【易错点】把“有磁通量”当成“磁通量变化”。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("中档", "基础")


def sc_em_wave(rng, cp, v):
    pools = [
        ("关于电磁波，下列说法正确的是（ ）",
         "电磁波是横波，能在真空中传播，传播速度等于光速",
         ["电磁波是纵波", "电磁波传播需要介质", "电磁波在真空中速度小于光速"]),
        ("关于电磁波谱，下列说法正确的是（ ）",
         "按波长由长到短依次为无线电波、红外线、可见光、紫外线、X 射线、γ 射线",
         ["按波长由长到短依次为 γ 射线、X 射线、紫外线、可见光、红外线、无线电波", "可见光波长最长", "无线电波频率最高"]),
        ("关于电磁波的发现与应用，下列说法正确的是（ ）",
         "麦克斯韦预言了电磁波，赫兹用实验证实了电磁波的存在",
         ["赫兹预言了电磁波，麦克斯韦用实验证实", "法拉第发现了电磁波", "电磁波是牛顿发现的"]),
        ("关于红外线、紫外线、X 射线，下列说法正确的是（ ）",
         "红外线具有热效应，紫外线有荧光效应，X 射线穿透能力强",
         ["红外线穿透能力最强", "紫外线热效应最强", "X 射线不能用于医学检查"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】电磁波性质、电磁波谱顺序、发现史。【易错点】波长与频率顺序记反；预言与证实人物弄反。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_quantum(rng, cp, v):
    pools = [
        ("关于能量量子化，下列说法正确的是（ ）",
         "普朗克提出能量是一份一份的，每份能量 $E=h\\nu$，称为能量子",
         ["能量是连续变化的", "能量子的大小与频率无关", "普朗克提出的是光电效应方程"]),
        ("关于光的波粒二象性，下列说法正确的是（ ）",
         "光既具有波动性又具有粒子性，大量光子表现为波动性，个别光子表现为粒子性",
         ["光只具有波动性", "光只具有粒子性", "光的波动性与粒子性不能同时存在"]),
        ("关于黑体辐射，下列说法正确的是（ ）",
         "黑体辐射的实验规律无法用经典理论解释，普朗克的量子假说成功解释了它",
         ["黑体辐射可用经典理论完全解释", "黑体辐射与温度无关", "普朗克的量子假说与黑体辐射无关"]),
        ("关于光子，下列说法正确的是（ ）",
         "光子没有静止质量，光子的能量与频率成正比",
         ["光子有静止质量", "光子能量与频率成反比", "光子能量与波长成正比"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】$E=h\\nu$、量子假说、波粒二象性。【易错点】能量子大小与频率成正比；人物与理论对应。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_b_force(rng, cp, v):
    B = rng.choice([0.2, 0.5, 1, 2])
    I = rng.choice([1, 2, 5, 10])
    L = rng.choice([0.1, 0.2, 0.5, 1])
    F = B * I * L
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场中，"
            f"则导线受到的安培力大小为（ ）")
    corr = f"${fmt(F)}\\ \\mathrm{{N}}$"
    dist = [f"${fmt(F*2)}\\ \\mathrm{{N}}$", f"${fmt(F/2)}\\ \\mathrm{{N}}$", f"${fmt(F*10)}\\ \\mathrm{{N}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $F=BIL={fmt(B)}\\times{fmt(I)}\\times{fmt(L)}={fmt(F)}\\ \\mathrm{{N}}$。"
           f"【得分点】$F=BIL$ 仅当导线垂直于磁场。【易错点】导线与磁场平行时安培力为零。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "amp_force",
        "params": {"B": B, "I": I, "L": L}, "expect": F, "token": fmt(F)}, ("基础", "基础")


def sc_flux_change(rng, cp, v):
    B = rng.choice([0.5, 1, 2])
    S = rng.choice([0.05, 0.1, 0.2])
    phi1 = B * S
    phi2 = 0
    dphi = abs(phi2 - phi1)
    stem = (f"一面积为 ${fmt(S)}\\ \\mathrm{{m^2}}$ 的线圈平面与磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场方向垂直，"
            f"后将线圈转到与磁场方向平行，则穿过线圈的磁通量的变化量为（ ）")
    corr = f"${sci(dphi)}\\ \\mathrm{{Wb}}$"
    dist = [f"${sci(dphi*2)}\\ \\mathrm{{Wb}}$", f"${sci(dphi/2)}\\ \\mathrm{{Wb}}$", f"${sci(dphi*10)}\\ \\mathrm{{Wb}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：初态 $\\Phi_1=BS={sci(phi1)}\\ \\mathrm{{Wb}}$，末态 $\\Phi_2=0$，变化量 $|\\Delta\\Phi|=|\\Phi_2-\\Phi_1|={sci(dphi)}\\ \\mathrm{{Wb}}$。"
           f"【得分点】$\\Delta\\Phi$ 取绝对值。【易错点】把 $\\Phi_1$ 当成变化量。")
    return stem, ans, ana, opts, svg_flux_loop(0), {"kind": "formula", "formula": "flux",
        "params": {"B": B, "S": S, "cos": 1}, "expect": phi1, "token": sci(dphi)}, ("中档", "基础")


SC = [sc_flux, sc_b_def, sc_photon, sc_wave_lambda, sc_magnet_concept,
      sc_flux_concept, sc_induction, sc_em_wave, sc_quantum, sc_b_force,
      sc_flux_change]

# ================= 多选模板 =================
def mc_magnet(rng, cp, v):
    pools = [
        (["磁感线是为形象描述磁场而假想的曲线", "磁感线上某点的切线方向表示该点磁感应强度的方向"],
         ["磁感线是真实存在的", "磁感线可以相交"]),
        (["磁体外部磁感线从 N 极出发回到 S 极", "磁感线越密处磁感应强度越大"],
         ["磁体内部磁感线从 N 极指向 S 极", "磁感线越稀疏处磁感应强度越大"]),
        (["磁感应强度是矢量", "小磁针静止时 N 极所指方向就是该点磁感应强度的方向"],
         ["磁感应强度是标量", "小磁针静止时 S 极所指方向是磁感应强度方向"]),
        (["地磁场 N 极在地理南极附近", "指南针能指南北是因为受到地磁场的作用"],
         ["地磁场 N 极在地理北极附近", "指南针能指南北与地磁场无关"]),
        (["通电直导线周围存在磁场", "电流的磁场方向可用安培定则判断"],
         ["通电直导线周围没有磁场", "电流的磁场方向可用左手定则判断"]),
        (["磁场对放入其中的通电导线有力的作用", "磁场对运动电荷有力的作用"],
         ["磁场对静止电荷有力的作用", "磁场对放入其中的磁体没有作用"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于磁场与磁感线，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。磁感线是假想曲线，疏密表强弱，切线表方向。"
           "【得分点】磁感线性质、安培定则。【易错点】磁感线真实性；地磁两极位置。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_flux(rng, cp, v):
    pools = [
        (["磁通量 $\\Phi=BS\\cos\\theta$，$\\theta$ 为 $B$ 与线圈平面法线的夹角", "磁通量是标量"],
         ["磁通量是矢量", "磁通量只与磁感应强度有关"]),
        (["线圈平面与磁场垂直时磁通量最大", "线圈平面与磁场平行时磁通量为零"],
         ["线圈平面与磁场垂直时磁通量为零", "线圈平面与磁场平行时磁通量最大"]),
        (["磁通量变化可由 $B$、$S$ 或 $\\theta$ 变化引起", "磁通量的变化量取绝对值"],
         ["磁通量变化只能由 $B$ 变化引起", "磁通量变化量一定为正"]),
        (["穿过闭合回路的磁通量变化时回路中产生感应电流", "磁通量不变时回路中没有感应电流"],
         ["穿过回路的磁通量不为零就有感应电流", "磁通量不变时也有感应电流"]),
        (["磁通量的单位是韦伯（Wb）", "$1\\ \\mathrm{Wb}=1\\ \\mathrm{T\\cdot m^2}$"],
         ["磁通量的单位是特斯拉", "$1\\ \\mathrm{Wb}=1\\ \\mathrm{T/m^2}$"]),
        (["感应电动势由磁通量变化的快慢决定", "导体切割磁感线时也可产生感应电动势"],
         ["感应电动势由磁通量大小决定", "导体切割磁感线时一定不产生感应电动势"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于磁通量与电磁感应，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。$\\Phi$ 看 $B$、$S$、$\\theta$ 三要素，感应看 $\\Delta\\Phi$。"
           "【得分点】磁通量公式、感应条件。【易错点】夹角取法；“有磁通量”与“磁通量变化”。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "基础")


def mc_em_wave(rng, cp, v):
    pools = [
        (["电磁波是横波", "电磁波能在真空中传播，速度等于光速"],
         ["电磁波是纵波", "电磁波传播必须依靠介质"]),
        (["麦克斯韦预言了电磁波", "赫兹用实验证实了电磁波的存在"],
         ["赫兹预言了电磁波", "麦克斯韦用实验证实了电磁波"]),
        (["电磁波谱中无线电波波长最长、频率最低", "γ 射线波长最短、频率最高"],
         ["无线电波频率最高", "γ 射线波长最长"]),
        (["红外线具有显著的热效应", "紫外线有荧光效应，可用于防伪"],
         ["红外线穿透能力最强", "紫外线热效应最强"]),
        (["可见光是电磁波谱的一部分", "X 射线可用于医学透视"],
         ["可见光不是电磁波", "X 射线不能穿透人体"]),
        (["电磁波能传递信息，如广播、电视、移动通信", "电磁波能传递能量，如微波炉加热"],
         ["电磁波不能传递信息", "电磁波不能传递能量"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电磁波，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。电磁波谱按波长由长到短：无线电波、红外线、可见光、紫外线、X 射线、γ 射线。"
           "【得分点】电磁波性质、波谱顺序、发现史。【易错点】波长频率顺序记反。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_quantum(rng, cp, v):
    pools = [
        (["普朗克提出能量是一份一份的，每份能量 $E=h\\nu$", "能量子的大小与辐射频率成正比"],
         ["能量是连续变化的", "能量子的大小与频率无关"]),
        (["光既具有波动性又具有粒子性", "大量光子表现为波动性，个别光子表现为粒子性"],
         ["光只具有波动性", "光只具有粒子性"]),
        (["光子的能量 $E=h\\nu$，与频率成正比", "光子没有静止质量"],
         ["光子的能量与波长成正比", "光子有静止质量"]),
        (["黑体辐射的实验规律无法用经典理论解释", "普朗克的量子假说成功解释了黑体辐射"],
         ["黑体辐射可用经典理论完全解释", "普朗克的量子假说与黑体辐射无关"]),
        (["光电效应实验中光电子的最大初动能随入射光频率增大而增大", "光电效应具有瞬时性"],
         ["光电效应中光电子动能随光强增大而增大", "光电效应需要较长时间积累能量"]),
        (["能量量子化思想是量子力学的基础之一", "普朗克常量 $h$ 是自然界的基本常量"],
         ["能量量子化思想与量子力学无关", "普朗克常量可由经典理论导出"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于能量量子化，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。$E=h\\nu$ 是量子化的核心，波粒二象性是光的本性。"
           "【得分点】能量子、波粒二象性、光电效应。【易错点】能量子与频率关系；光电子动能决定因素。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


MC = [mc_magnet, mc_flux, mc_em_wave, mc_quantum]

# ================= 填空模板 =================
def f_flux(rng, cp, v):
    B = rng.choice([0.2, 0.5, 1, 2])
    S = rng.choice([0.01, 0.02, 0.05, 0.1, 0.2])
    deg = rng.choice([0, 30, 45, 60])
    cosv = {0: 1, 30: math.sqrt(3) / 2, 45: math.sqrt(2) / 2, 60: 0.5}[deg]
    phi = B * S * cosv
    stem = (f"一匀强磁场磁感应强度 $B={fmt(B)}\\ \\mathrm{{T}}$，一面积为 ${fmt(S)}\\ \\mathrm{{m^2}}$ 的线圈平面与磁场方向垂直，"
            f"线圈平面法线与磁场方向的夹角为 ${fmt(deg)}°$，则穿过线圈的磁通量为 ____$\\ \\mathrm{{Wb}}$。")
    ans = f"${sci(phi)}$"
    ana = (f"解：$\\Phi=BS\\cos\\theta={sci(phi)}\\ \\mathrm{{Wb}}$。【得分点】夹角取法。【易错点】漏 $\\cos\\theta$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "flux",
        "params": {"B": B, "S": S, "cos": cosv}, "expect": phi, "token": sci(phi)}, ("基础", "基础")


def f_b_def(rng, cp, v):
    F = rng.choice([0.2, 0.4, 0.5, 1, 2])
    I = rng.choice([1, 2, 5, 10])
    L = rng.choice([0.1, 0.2, 0.5, 1])
    B = F / (I * L)
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入匀强磁场中受到的安培力为 ${fmt(F)}\\ \\mathrm{{N}}$，"
            f"则该处磁感应强度大小为 ____$\\ \\mathrm{{T}}$。")
    ans = f"${fmt(B)}$"
    ana = (f"解：$B=F/(IL)={fmt(B)}\\ \\mathrm{{T}}$。【得分点】$B=F/(IL)$。【易错点】$B$ 由磁场本身决定。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "b_def",
        "params": {"F": F, "I": I, "L": L}, "expect": B, "token": fmt(B)}, ("基础", "基础")


def f_photon(rng, cp, v):
    nu = rng.choice([1, 2, 5, 10]) * 1e14
    E = H * nu
    stem = (f"一束光的频率为 $\\nu={fmt(nu/1e14)}\\times 10^{{14}}\\ \\mathrm{{Hz}}$，普朗克常量 $h=6.63\\times 10^{{-34}}\\ \\mathrm{{J\\cdot s}}$，"
            f"则单个光子的能量约为 ____$\\ \\mathrm{{J}}$。")
    ans = f"${sci(E)}$"
    ana = (f"解：$E=h\\nu={sci(E)}\\ \\mathrm{{J}}$。【得分点】$E=h\\nu$。【易错点】数量级。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "photon_e",
        "params": {"nu": nu}, "expect": E, "token": sci(E)}, ("基础", "基础")


def f_wave_lambda(rng, cp, v):
    f = rng.choice([1, 2, 5, 10]) * 1e8
    lam = CL / f
    stem = (f"一电磁波的频率为 $f={fmt(f/1e8)}\\times 10^{{8}}\\ \\mathrm{{Hz}}$，真空中的光速 $c=3.0\\times 10^{{8}}\\ \\mathrm{{m/s}}$，"
            f"则该电磁波在真空中的波长为 ____$\\ \\mathrm{{m}}$。")
    ans = f"${fmt(lam)}$"
    ana = (f"解：$\\lambda=c/f={fmt(lam)}\\ \\mathrm{{m}}$。【得分点】$c=\\lambda f$。【易错点】关系写反。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "wave_lambda",
        "params": {"f": f}, "expect": lam, "token": fmt(lam)}, ("基础", "基础")


def f_amp_force(rng, cp, v):
    B = rng.choice([0.2, 0.5, 1, 2])
    I = rng.choice([1, 2, 5, 10])
    L = rng.choice([0.1, 0.2, 0.5, 1])
    F = B * I * L
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场中，"
            f"则导线受到的安培力大小为 ____$\\ \\mathrm{{N}}$。")
    ans = f"${fmt(F)}$"
    ana = (f"解：$F=BIL={fmt(F)}\\ \\mathrm{{N}}$。【得分点】$F=BIL$。【易错点】平行时安培力为零。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "amp_force",
        "params": {"B": B, "I": I, "L": L}, "expect": F, "token": fmt(F)}, ("基础", "基础")


def f_flux_change(rng, cp, v):
    B = rng.choice([0.5, 1, 2])
    S = rng.choice([0.05, 0.1, 0.2])
    phi1 = B * S
    stem = (f"一面积为 ${fmt(S)}\\ \\mathrm{{m^2}}$ 的线圈平面与磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场方向垂直，"
            f"后将线圈转到与磁场方向平行，则穿过线圈的磁通量的变化量为 ____$\\ \\mathrm{{Wb}}$。")
    ans = f"${sci(phi1)}$"
    ana = (f"解：初态 $\\Phi_1=BS={sci(phi1)}\\ \\mathrm{{Wb}}$，末态 $\\Phi_2=0$，$|\\Delta\\Phi|={sci(phi1)}\\ \\mathrm{{Wb}}$。【得分点】$\\Delta\\Phi$ 取绝对值。【易错点】把 $\\Phi_1$ 当变化量。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "flux",
        "params": {"B": B, "S": S, "cos": 1}, "expect": phi1, "token": sci(phi1)}, ("中档", "基础")


FILL = [f_flux, f_b_def, f_photon, f_wave_lambda, f_amp_force, f_flux_change]

# ================= 解答模板 =================
def p_flux(rng, cp, v):
    B = rng.choice([0.2, 0.5, 1, 2])
    S = rng.choice([0.02, 0.05, 0.1, 0.2])
    deg = rng.choice([0, 30, 45, 60])
    cosv = {0: 1, 30: math.sqrt(3) / 2, 45: math.sqrt(2) / 2, 60: 0.5}[deg]
    phi = B * S * cosv
    stem = (f"一匀强磁场磁感应强度 $B={fmt(B)}\\ \\mathrm{{T}}$，一面积为 ${fmt(S)}\\ \\mathrm{{m^2}}$ 的线圈平面与磁场方向垂直，"
            f"线圈平面法线与磁场方向的夹角为 ${fmt(deg)}°$。"
            f"求：（1）穿过线圈的磁通量；（2）若将线圈转到与磁场方向平行，穿过线圈的磁通量变为多少？")
    ans = f"（1）${sci(phi)}\\ \\mathrm{{Wb}}$；（2）$0$。"
    ana = (f"解：（1）由 $\\Phi=BS\\cos\\theta={fmt(B)}\\times{fmt(S)}\\times{fmt(cosv)}={sci(phi)}\\ \\mathrm{{Wb}}$。"
           f"（2）线圈平面与磁场方向平行时，$\\theta=90°$，$\\cos\\theta=0$，$\\Phi=0$。"
           f"【得分点】（1）$\\Phi=BS\\cos\\theta$（4 分）；（2）平行时磁通量为零（2 分）。【易错点】夹角取法；把 $\\Phi$ 当矢量。")
    return stem, ans, ana, None, svg_flux_loop(deg), {"kind": "formula", "formula": "flux",
        "params": {"B": B, "S": S, "cos": cosv}, "expect": phi, "token": sci(phi)}, ("中档", "基础")


def p_b_def(rng, cp, v):
    F = rng.choice([0.2, 0.4, 0.5, 1, 2])
    I = rng.choice([1, 2, 5, 10])
    L = rng.choice([0.1, 0.2, 0.5, 1])
    B = F / (I * L)
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入匀强磁场中受到的安培力为 ${fmt(F)}\\ \\mathrm{{N}}$。"
            f"求：（1）该处磁感应强度大小；（2）若将电流增大为原来的 2 倍，安培力变为多少？（磁场不变）")
    ans = f"（1）${fmt(B)}\\ \\mathrm{{T}}$；（2）${fmt(2*F)}\\ \\mathrm{{N}}$。"
    ana = (f"解：（1）由 $B=\\dfrac{{F}}{{IL}}=\\dfrac{{{fmt(F)}}}{{{fmt(I)}\\times{fmt(L)}}}={fmt(B)}\\ \\mathrm{{T}}$。"
           f"（2）$B$ 由磁场本身决定，不随 $I$ 变化；$F'=BI'L=B\\cdot 2I\\cdot L=2F={fmt(2*F)}\\ \\mathrm{{N}}$。"
           f"【得分点】（1）$B=F/(IL)$（3 分）；（2）$B$ 不变、$F\\propto I$（3 分）。【易错点】认为 $B$ 随 $I$ 变化。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "b_def",
        "params": {"F": F, "I": I, "L": L}, "expect": B, "token": fmt(B)}, ("中档", "基础")


def p_photon(rng, cp, v):
    nu = rng.choice([1, 2, 5, 10]) * 1e14
    E = H * nu
    lam = CL / nu
    stem = (f"一束光的频率为 $\\nu={fmt(nu/1e14)}\\times 10^{{14}}\\ \\mathrm{{Hz}}$，普朗克常量 $h=6.63\\times 10^{{-34}}\\ \\mathrm{{J\\cdot s}}$，"
            f"真空中的光速 $c=3.0\\times 10^{{8}}\\ \\mathrm{{m/s}}$。"
            f"求：（1）单个光子的能量；（2）该光在真空中的波长。")
    ans = f"（1）${sci(E)}\\ \\mathrm{{J}}$；（2）${fmt(lam)}\\ \\mathrm{{m}}$。"
    ana = (f"解：（1）$E=h\\nu=6.63\\times 10^{{-34}}\\times{fmt(nu/1e14)}\\times 10^{{14}}={sci(E)}\\ \\mathrm{{J}}$。"
           f"（2）$\\lambda=\\dfrac{{c}}{{\\nu}}=\\dfrac{{3.0\\times 10^8}}{{{fmt(nu/1e14)}\\times 10^{{14}}}}={fmt(lam)}\\ \\mathrm{{m}}$。"
           f"【得分点】（1）$E=h\\nu$（3 分）；（2）$c=\\lambda\\nu$（3 分）。【易错点】频率与波长混淆；数量级。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "photon_e",
        "params": {"nu": nu}, "expect": E, "token": sci(E)}, ("中档", "中档")


def p_flux_change(rng, cp, v):
    B = rng.choice([0.5, 1, 2])
    S = rng.choice([0.05, 0.1, 0.2])
    phi1 = B * S
    stem = (f"一面积为 ${fmt(S)}\\ \\mathrm{{m^2}}$ 的线圈平面与磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场方向垂直，"
            f"后将线圈转到与磁场方向平行。"
            f"求：（1）初始穿过线圈的磁通量；（2）穿过线圈的磁通量的变化量。")
    ans = f"（1）${sci(phi1)}\\ \\mathrm{{Wb}}$；（2）${sci(phi1)}\\ \\mathrm{{Wb}}$。"
    ana = (f"解：（1）$\\Phi_1=BS={fmt(B)}\\times{fmt(S)}={sci(phi1)}\\ \\mathrm{{Wb}}$。"
           f"（2）末态 $\\Phi_2=0$，$|\\Delta\\Phi|=|\\Phi_2-\\Phi_1|={sci(phi1)}\\ \\mathrm{{Wb}}$。"
           f"【得分点】（1）$\\Phi=BS$（3 分）；（2）$\\Delta\\Phi$ 取绝对值（3 分）。【易错点】把 $\\Phi_1$ 当变化量。")
    return stem, ans, ana, None, svg_flux_loop(0), {"kind": "formula", "formula": "flux",
        "params": {"B": B, "S": S, "cos": 1}, "expect": phi1, "token": sci(phi1)}, ("中档", "基础")


def p_amp_force(rng, cp, v):
    B = rng.choice([0.2, 0.5, 1, 2])
    I = rng.choice([1, 2, 5, 10])
    L = rng.choice([0.1, 0.2, 0.5, 1])
    F = B * I * L
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场中。"
            f"求：（1）导线受到的安培力大小；（2）若将导线转到与磁场方向平行，安培力变为多少？")
    ans = f"（1）${fmt(F)}\\ \\mathrm{{N}}$；（2）$0$。"
    ana = (f"解：（1）$F=BIL={fmt(B)}\\times{fmt(I)}\\times{fmt(L)}={fmt(F)}\\ \\mathrm{{N}}$。"
           f"（2）导线与磁场方向平行时，$F=0$。"
           f"【得分点】（1）$F=BIL$（4 分）；（2）平行时安培力为零（2 分）。【易错点】$F=BIL$ 的适用条件。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "amp_force",
        "params": {"B": B, "I": I, "L": L}, "expect": F, "token": fmt(F)}, ("中档", "基础")


def p_em_wave(rng, cp, v):
    f = rng.choice([1, 2, 5, 10]) * 1e8
    lam = CL / f
    E = H * f
    stem = (f"一电磁波的频率为 $f={fmt(f/1e8)}\\times 10^{{8}}\\ \\mathrm{{Hz}}$，真空中的光速 $c=3.0\\times 10^{{8}}\\ \\mathrm{{m/s}}$，"
            f"普朗克常量 $h=6.63\\times 10^{{-34}}\\ \\mathrm{{J\\cdot s}}$。"
            f"求：（1）该电磁波在真空中的波长；（2）单个光子的能量。")
    ans = f"（1）${fmt(lam)}\\ \\mathrm{{m}}$；（2）${sci(E)}\\ \\mathrm{{J}}$。"
    ana = (f"解：（1）$\\lambda=\\dfrac{{c}}{{f}}={fmt(lam)}\\ \\mathrm{{m}}$。"
           f"（2）$E=hf={sci(E)}\\ \\mathrm{{J}}$。"
           f"【得分点】（1）$c=\\lambda f$（3 分）；（2）$E=hf$（3 分）。【易错点】$\\lambda$ 与 $f$ 关系写反。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "wave_lambda",
        "params": {"f": f}, "expect": lam, "token": fmt(lam)}, ("中档", "中档")


PROB = [p_flux, p_b_def, p_photon, p_flux_change, p_amp_force, p_em_wave]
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
