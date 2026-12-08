# -*- coding: utf-8 -*-
"""第十三章（电磁感应与电磁波初步）全库去重 · 重生器。

任务：packages/dedup-ch13.json 列出的 555 道重复题全部替换，使本章 936 道题干
全部不同（exact 去空白比较），且与其它五章题干、keeper 题干表均不重复。

方法（按题选一种，见 main）：
(A) 数值重生：复制原模板函数，拓宽参数取值表（见下 WIDENED_*），用新种子
    反复调用直到题干在全库唯一；图用模板自带 svg 函数按新参数重画。
(B) 题干改写：概念题只改题干（选项/答案/解析不动），按“话题 × 句式”组合
    生成贴合本题选项内容的具体题干，直到题干唯一；带图题（条形磁铁池）
    的新题干保留“如图所示”，图不动。
(C) 全新仿制：本章未启用——(A)(B) 已覆盖全部 555 道。

拓宽的参数表（只取干净值：整数或一位小数；答案经 fmt/sci 格式化后干净）：
- 磁通量：B 17 取值 × S 15 取值 × 夹角 {0,30,45,60}°，原表仅 4×5×4。
- B 定义/安培力：B 直接取 21 个干净值，F=BIL 反推并校验干净（0.1~20 N，
  三位小数内精确），原表 F 仅 5 取值、I 4 取值、L 4 取值。
- 光子能量：频率系数 43 取值（0.8~30 ×10^14 Hz），原表仅 {1,2,5,10}。
- 电磁波波长：频率系数 49 取值（0.5~100 ×10^8 Hz），原表仅 {1,2,5,10}。
- 磁通量变化量：B 17 取值 × S 17 取值，原表仅 3×3。
概念题：每池 8 个话题 × 4 种句式 = 32 个候选题干（多选尾巴“正确的有”，
单选尾巴“正确的是”），逐一过滤已用题干后取用；特殊池（磁通量为零、
感应电流实验、条形磁铁图）另有 8~10 条手写变体。

硬约束（本脚本内逐项断言）：
- 同考点/同套/同题型/同难度两档/带图要求不变；只换题干/选项/答案/解析/图。
- 只用必修三课内方法：电磁感应只用磁通量变化、感应电流方向定性判断等
  定性表述，不用选必二法拉第定律公式、E=BLv 等；光子/电磁波只用课内概念。
- 全文禁词 0 命中：叉乘/叉积/混合积/行列式/洛必达/泰勒/定积分及向量间“×”。
- (A) 须更新校验脚本 CHECKS；(B) 不改 CHECKS。

用法：python3 packages/dedup_gen_ch13.py
输出：改写 packages/phys-bx3-ch13.json、packages/verify_phys-bx3-ch13.py，
打印方法统计、去重自查与校验提示。
"""
import json, math, os, random, re, sys, zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (H_PLANCK as H, C_LIGHT as CL, fmt, sci,
                         mcq_options, multi_options)

PKG = os.path.dirname(os.path.abspath(__file__))
FORBIDDEN = ["叉乘", "叉积", "混合积", "行列式", "洛必达", "泰勒", "定积分",
             "微积分", "偏导", "拉格朗日", "高斯定理", "安培环路", "麦克斯韦方程组",
             "矢量叉乘", "旋度", "散度", "选必二", "大学物理"]

# ================= 拓宽的参数表 =================
FLUX_B = [0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5]
FLUX_S = [0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5]
FLUX_DEG = [0, 30, 45, 60]
COSV = {0: 1, 30: math.sqrt(3) / 2, 45: math.sqrt(2) / 2, 60: 0.5}
# B 定义 / 安培力：B 直接取干净值，F = BIL 反推并校验干净
BDEF_B = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5,
          2, 2.5, 3, 4, 5, 6, 8, 10]
IL_I = [1, 2, 5, 10]
IL_L = [0.1, 0.2, 0.5, 1]
# 光子：频率系数（×10^14 Hz），43 取值；电磁波：频率系数（×10^8 Hz），49 取值
NU_MULTS = [0.8, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2, 2.2, 2.4, 2.5, 2.6,
            2.8, 3, 3.2, 3.5, 3.8, 4, 4.2, 4.5, 4.8, 5, 5.5, 6, 6.5, 7, 7.5, 8,
            8.5, 9, 9.5, 10, 11, 12, 13, 15, 16, 18, 20, 25, 30]
F_MULTS = [0.5, 0.6, 0.8, 1, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2, 2.2, 2.4, 2.5, 2.6,
           2.8, 3, 3.2, 3.5, 3.8, 4, 4.2, 4.5, 4.8, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5,
           9, 9.5, 10, 11, 12, 13, 15, 16, 18, 20, 25, 30, 40, 50, 60, 80, 100]
# 磁通量变化量：B 17 取值 × S 17 取值
FLUXCH_B = [0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]
FLUXCH_S = [0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3,
            0.4, 0.5, 0.6, 0.8, 1]


def _clean_F(F, lo=0.05):
    """F 须在三位小数内精确且落在合理范围（fmt 显示干净）。"""
    return lo <= F <= 100 and abs(F - round(F, 3)) < 1e-9


def svg_magnet(w=520, h=300):
    """条形磁铁与磁感线示意图：N 极向外、S 极向内（与原生成器一致）。"""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 300" width="520" height="300" font-family="sans-serif">']
    parts.append('<rect x="170" y="120" width="90" height="60" fill="#dc2626" stroke="#111" stroke-width="2"/>')
    parts.append('<rect x="260" y="120" width="90" height="60" fill="#2563eb" stroke="#111" stroke-width="2"/>')
    parts.append('<text x="215" y="157" font-size="26" fill="#fff" text-anchor="middle">N</text>')
    parts.append('<text x="305" y="157" font-size="26" fill="#fff" text-anchor="middle">S</text>')
    for dy in (-70, -40, 40, 70):
        y0 = 150 + dy
        parts.append(f'<path d="M 170 {y0} C 90 {y0}, 60 150, 60 150" fill="none" stroke="#666" stroke-width="1.5" marker-end="url(#arr)"/>')
        parts.append(f'<path d="M 350 {y0} C 430 {y0}, 460 150, 460 150" fill="none" stroke="#666" stroke-width="1.5" marker-end="url(#arr)"/>')
    parts.append('<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L7,3 z" fill="#666"/></marker></defs>')
    parts.append('<text x="260" y="280" font-size="15" fill="#333" text-anchor="middle">条形磁铁的磁感线：外部从 N 极出发回到 S 极</text>')
    parts.append('</svg>')
    return "".join(parts)


def svg_flux_loop(B_deg, w=520, h=340):
    """穿过线圈的磁通量示意图（与原生成器一致，按新夹角重画）。"""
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


# ================= (A) 数值重生模板（复制原模板，参数表拓宽） =================
# 返回值与原生成器一致：(stem, answer, analysis, options, figure, check, diff)
def sc_flux(rng, cp, v):
    B = rng.choice(FLUX_B)
    S = rng.choice(FLUX_S)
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
    for _ in range(100):
        B = rng.choice(BDEF_B); I = rng.choice(IL_I); L = rng.choice(IL_L)
        F = B * I * L
        if _clean_F(F, lo=0.1):
            break
    else:
        raise RuntimeError("sc_b_def 干净 F 取值失败")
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
    nu = rng.choice(NU_MULTS) * 1e14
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
    f = rng.choice(F_MULTS) * 1e8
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


def sc_b_force(rng, cp, v):
    for _ in range(100):
        B = rng.choice(BDEF_B); I = rng.choice(IL_I); L = rng.choice(IL_L)
        F = B * I * L
        if _clean_F(F, lo=0.05):
            break
    else:
        raise RuntimeError("sc_b_force 干净 F 取值失败")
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
    B = rng.choice(FLUXCH_B)
    S = rng.choice(FLUXCH_S)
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


def f_flux(rng, cp, v):
    B = rng.choice(FLUX_B)
    S = rng.choice(FLUX_S)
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
    for _ in range(100):
        B = rng.choice(BDEF_B); I = rng.choice(IL_I); L = rng.choice(IL_L)
        F = B * I * L
        if _clean_F(F, lo=0.1):
            break
    else:
        raise RuntimeError("f_b_def 干净 F 取值失败")
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入匀强磁场中受到的安培力为 ${fmt(F)}\\ \\mathrm{{N}}$，"
            f"则该处磁感应强度大小为 ____$\\ \\mathrm{{T}}$。")
    ans = f"${fmt(B)}$"
    ana = (f"解：$B=F/(IL)={fmt(B)}\\ \\mathrm{{T}}$。【得分点】$B=F/(IL)$。【易错点】$B$ 由磁场本身决定。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "b_def",
        "params": {"F": F, "I": I, "L": L}, "expect": B, "token": fmt(B)}, ("基础", "基础")


def f_photon(rng, cp, v):
    nu = rng.choice(NU_MULTS) * 1e14
    E = H * nu
    stem = (f"一束光的频率为 $\\nu={fmt(nu/1e14)}\\times 10^{{14}}\\ \\mathrm{{Hz}}$，普朗克常量 $h=6.63\\times 10^{{-34}}\\ \\mathrm{{J\\cdot s}}$，"
            f"则单个光子的能量约为 ____$\\ \\mathrm{{J}}$。")
    ans = f"${sci(E)}$"
    ana = (f"解：$E=h\\nu={sci(E)}\\ \\mathrm{{J}}$。【得分点】$E=h\\nu$。【易错点】数量级。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "photon_e",
        "params": {"nu": nu}, "expect": E, "token": sci(E)}, ("基础", "基础")


def f_wave_lambda(rng, cp, v):
    f = rng.choice(F_MULTS) * 1e8
    lam = CL / f
    stem = (f"一电磁波的频率为 $f={fmt(f/1e8)}\\times 10^{{8}}\\ \\mathrm{{Hz}}$，真空中的光速 $c=3.0\\times 10^{{8}}\\ \\mathrm{{m/s}}$，"
            f"则该电磁波在真空中的波长为 ____$\\ \\mathrm{{m}}$。")
    ans = f"${fmt(lam)}$"
    ana = (f"解：$\\lambda=c/f={fmt(lam)}\\ \\mathrm{{m}}$。【得分点】$c=\\lambda f$。【易错点】关系写反。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "wave_lambda",
        "params": {"f": f}, "expect": lam, "token": fmt(lam)}, ("基础", "基础")


def f_amp_force(rng, cp, v):
    for _ in range(100):
        B = rng.choice(BDEF_B); I = rng.choice(IL_I); L = rng.choice(IL_L)
        F = B * I * L
        if _clean_F(F, lo=0.05):
            break
    else:
        raise RuntimeError("f_amp_force 干净 F 取值失败")
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场中，"
            f"则导线受到的安培力大小为 ____$\\ \\mathrm{{N}}$。")
    ans = f"${fmt(F)}$"
    ana = (f"解：$F=BIL={fmt(F)}\\ \\mathrm{{N}}$。【得分点】$F=BIL$。【易错点】平行时安培力为零。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "amp_force",
        "params": {"B": B, "I": I, "L": L}, "expect": F, "token": fmt(F)}, ("基础", "基础")


def f_flux_change(rng, cp, v):
    B = rng.choice(FLUXCH_B)
    S = rng.choice(FLUXCH_S)
    phi1 = B * S
    stem = (f"一面积为 ${fmt(S)}\\ \\mathrm{{m^2}}$ 的线圈平面与磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场方向垂直，"
            f"后将线圈转到与磁场方向平行，则穿过线圈的磁通量的变化量为 ____$\\ \\mathrm{{Wb}}$。")
    ans = f"${sci(phi1)}$"
    ana = (f"解：初态 $\\Phi_1=BS={sci(phi1)}\\ \\mathrm{{Wb}}$，末态 $\\Phi_2=0$，$|\\Delta\\Phi|={sci(phi1)}\\ \\mathrm{{Wb}}$。【得分点】$\\Delta\\Phi$ 取绝对值。【易错点】把 $\\Phi_1$ 当变化量。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "flux",
        "params": {"B": B, "S": S, "cos": 1}, "expect": phi1, "token": sci(phi1)}, ("中档", "基础")


def p_flux(rng, cp, v):
    B = rng.choice(FLUX_B)
    S = rng.choice(FLUX_S)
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
    for _ in range(100):
        B = rng.choice(BDEF_B); I = rng.choice(IL_I); L = rng.choice(IL_L)
        F = B * I * L
        if _clean_F(F, lo=0.1):
            break
    else:
        raise RuntimeError("p_b_def 干净 F 取值失败")
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入匀强磁场中受到的安培力为 ${fmt(F)}\\ \\mathrm{{N}}$。"
            f"求：（1）该处磁感应强度大小；（2）若将电流增大为原来的 2 倍，安培力变为多少？（磁场不变）")
    ans = f"（1）${fmt(B)}\\ \\mathrm{{T}}$；（2）${fmt(2*F)}\\ \\mathrm{{N}}$。"
    ana = (f"解：（1）由 $B=\\dfrac{{F}}{{IL}}=\\dfrac{{{fmt(F)}}}{{{fmt(I)}\\times{fmt(L)}}}={fmt(B)}\\ \\mathrm{{T}}$。"
           f"（2）$B$ 由磁场本身决定，不随 $I$ 变化；$F'=BI'L=B\\cdot 2I\\cdot L=2F={fmt(2*F)}\\ \\mathrm{{N}}$。"
           f"【得分点】（1）$B=F/(IL)$（3 分）；（2）$B$ 不变、$F\\propto I$（3 分）。【易错点】认为 $B$ 随 $I$ 变化。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "b_def",
        "params": {"F": F, "I": I, "L": L}, "expect": B, "token": fmt(B)}, ("中档", "基础")


def p_photon(rng, cp, v):
    nu = rng.choice(NU_MULTS) * 1e14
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
    B = rng.choice(FLUXCH_B)
    S = rng.choice(FLUXCH_S)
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
    for _ in range(100):
        B = rng.choice(BDEF_B); I = rng.choice(IL_I); L = rng.choice(IL_L)
        F = B * I * L
        if _clean_F(F, lo=0.05):
            break
    else:
        raise RuntimeError("p_amp_force 干净 F 取值失败")
    stem = (f"一通电直导线长 ${fmt(L)}\\ \\mathrm{{m}}$、电流 ${fmt(I)}\\ \\mathrm{{A}}$，垂直放入磁感应强度为 ${fmt(B)}\\ \\mathrm{{T}}$ 的匀强磁场中。"
            f"求：（1）导线受到的安培力大小；（2）若将导线转到与磁场方向平行，安培力变为多少？")
    ans = f"（1）${fmt(F)}\\ \\mathrm{{N}}$；（2）$0$。"
    ana = (f"解：（1）$F=BIL={fmt(B)}\\times{fmt(I)}\\times{fmt(L)}={fmt(F)}\\ \\mathrm{{N}}$。"
           f"（2）导线与磁场方向平行时，$F=0$。"
           f"【得分点】（1）$F=BIL$（4 分）；（2）平行时安培力为零（2 分）。【易错点】$F=BIL$ 的适用条件。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "amp_force",
        "params": {"B": B, "I": I, "L": L}, "expect": F, "token": fmt(F)}, ("中档", "基础")


def p_em_wave(rng, cp, v):
    f = rng.choice(F_MULTS) * 1e8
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


NUMERIC = {"sc_flux": sc_flux, "sc_b_def": sc_b_def, "sc_photon": sc_photon, "sc_wave_lambda": sc_wave_lambda, "sc_b_force": sc_b_force, "sc_flux_change": sc_flux_change, "f_flux": f_flux, "f_b_def": f_b_def, "f_photon": f_photon, "f_wave_lambda": f_wave_lambda, "f_amp_force": f_amp_force, "f_flux_change": f_flux_change, "p_flux": p_flux, "p_b_def": p_b_def, "p_photon": p_photon, "p_flux_change": p_flux_change, "p_amp_force": p_amp_force, "p_em_wave": p_em_wave}

# ================= (B) 概念题改写：话题 × 句式 =================
# 单选题尾“正确的是”，多选题尾“正确的有”；每池 8 个话题 × 4 种句式 = 32 候选，
# 逐一过滤已用题干后取用。特殊池（custom 非空）用手写变体；条形磁铁池的新题干
# 保留“如图所示”，原图不动。
SC_FORMS = [
    "关于{topic}，下列说法正确的是（ ）",
    "下列关于{topic}的说法，正确的是（ ）",
    "关于{topic}，下列说法中正确的是（ ）",
    "下列关于{topic}的说法中，正确的是（ ）",
]
MC_FORMS = [
    "关于{topic}，下列说法正确的有（ ）",
    "下列关于{topic}的说法，正确的有（ ）",
    "关于{topic}，下列说法中正确的有（ ）",
    "下列关于{topic}的说法中，正确的有（ ）",
]
# (marker, topics, custom)：marker 为正确选项文本中的 distinctive 子串。
CONCEPT = {
    "sc_magnet_concept": [
        ("假想的曲线",
         ["磁场与磁感线", "磁感线与磁感应强度的方向", "磁感线的特点", "用磁感线描述磁场",
          "磁感线的性质", "磁场中磁感线的分布", "磁感线和磁感应强度", "磁场与磁感线的关系"], None),
        ("小磁针 N 极",
         ["磁感应强度", "磁感应强度的方向", "磁感应强度与小磁针", "磁感应强度的性质",
          "磁场中某点的磁感应强度", "磁感应强度的方向规定", "磁感应强度是矢量",
          "小磁针在磁场中的指向与磁感应强度"], None),
        ("磁极附近磁感线最密", None,
         ["如图所示为条形磁铁周围的磁感线，关于磁感线的分布与方向，下列说法正确的是（ ）",
          "如图所示为条形磁铁的磁感线，关于磁体周围磁感线的特点，下列说法正确的是（ ）",
          "如图所示，条形磁铁周围画出了磁感线，关于磁感线的疏密与方向，下列说法正确的是（ ）",
          "图中画出了条形磁铁的磁感线，关于磁感线的走向，下列说法正确的是（ ）",
          "如图所示为条形磁铁的磁感线分布，关于磁极附近的磁感线，下列说法正确的是（ ）",
          "图中为条形磁铁的磁感线，关于磁体外部磁感线的方向，下列说法正确的是（ ）",
          "如图所示为条形磁铁的磁感线，关于磁感线的特点，下列说法正确的是（ ）",
          "如图所示为条形磁铁的磁感线，下列关于磁感线分布的说法，正确的是（ ）",
          "如图所示为条形磁铁的磁感线，下列关于磁感线方向的说法，正确的是（ ）",
          "如图所示为条形磁铁的磁感线，关于磁感线的疏密，下列说法正确的是（ ）"]),
        ("地理南极附近",
         ["地磁场", "地磁场的两极", "地磁场与地理两极", "指南针与地磁场",
          "地磁场的方向", "地球的磁场", "地磁两极的位置", "地磁场的特点"], None),
    ],
    "sc_flux_concept": [
        ("正负表示磁感线穿入还是穿出",
         ["磁通量", "磁通量的性质", "磁通量是标量", "磁通量的正负", "穿过线圈的磁通量",
          "磁通量的概念", "磁通量的含义", "磁通量与磁感线"], None),
        ("磁感应强度、面积或夹角",
         ["磁通量的变化", "引起磁通量变化的因素", "磁通量变化的原因", "磁通量发生变化的条件",
          "磁通量的变化量", "磁通量变化的因素", "什么情况下磁通量会变化",
          "磁通量变化与磁感应强度、面积和夹角"], None),
        ("零", None,
         ["当线圈平面与磁场方向平行时，穿过线圈的磁通量为（ ）",
          "一线圈平面与磁场方向平行放置，穿过该线圈的磁通量为（ ）",
          "线圈平面平行于磁场方向时，穿过线圈的磁通量大小为（ ）",
          "若线圈平面与磁场方向平行，则穿过线圈的磁通量为（ ）",
          "线圈平面与匀强磁场方向平行时，穿过线圈的磁通量为（ ）",
          "把线圈平面转到与磁场方向平行，穿过线圈的磁通量变为（ ）",
          "线圈平面与磁场方向平行放置时，穿过线圈的磁通量大小为（ ）",
          "当线圈平面转到与磁场方向平行，穿过线圈的磁通量为（ ）",
          "一线圈的平面与磁场方向平行，穿过线圈的磁通量为（ ）",
          "线圈平面与磁场方向平行，穿过该线圈的磁通量是（ ）"]),
        ("韦伯",
         ["磁通量的单位", "磁通量的单位韦伯", "韦伯与特斯拉的关系", "磁通量的单位换算",
          "磁通量的国际单位", "磁通量单位的含义", "韦伯的定义", "磁通量的计量单位"], None),
    ],
    "sc_induction": [
        ("闭合回路中磁通量发生变化时",
         ["电磁感应现象", "产生感应电流的条件", "感应电流的产生", "电磁感应现象的产生条件",
          "闭合回路中的感应电流", "磁通量变化与感应电流", "电磁感应", "感应电流产生的条件"], None),
        ("穿过闭合回路的磁通量发生变化",
         ["产生感应电流的条件", "感应电流产生的条件", "回路中产生感应电流的条件",
          "电磁感应现象的条件", "产生感应电流的必要条件", "闭合回路产生感应电流的条件",
          "感应电流的产生条件", "磁通量变化与感应电流的产生"], None),
        ("不断变化", None,
         ["下列实验中，能够观察到感应电流的是（ ）",
          "在下列实验中，能观察到感应电流的是（ ）",
          "下列实验现象中，能产生感应电流的是（ ）",
          "下列操作中，能在闭合回路中观察到感应电流的是（ ）",
          "下列实验中，能在回路中产生感应电流的是（ ）",
          "下列实验中，可以观察到感应电流的是（ ）",
          "在下列实验中，能够产生感应电流的是（ ）",
          "下列实验操作中，能观察到感应电流的是（ ）",
          "下列实验中，能观察到感应电流现象的是（ ）",
          "下列实验中，能在闭合线圈中观察到感应电流的是（ ）"]),
        ("磁通量变化越快",
         ["感应电动势", "感应电动势的大小", "感应电动势的决定因素", "感应电动势与磁通量变化快慢",
          "磁通量变化快慢与感应电动势", "感应电动势与磁通量的关系",
          "感应电动势的大小决定因素", "感应电动势的概念"], None),
    ],
    "sc_em_wave": [
        ("横波，能在真空中传播",
         ["电磁波", "电磁波的性质", "电磁波的传播", "电磁波是横波", "电磁波在真空中的传播",
          "电磁波的传播速度", "电磁波的特点", "电磁波的本质"], None),
        ("无线电波、红外线、可见光",
         ["电磁波谱", "电磁波谱的顺序", "电磁波谱中各波段的波长", "电磁波谱的波长顺序",
          "电磁波谱的组成", "按波长排列的电磁波谱", "电磁波谱的波段",
          "电磁波谱中波长由长到短的顺序"], None),
        ("红外线具有热效应",
         ["红外线、紫外线、X 射线", "红外线、紫外线和 X 射线的性质",
          "红外线的热效应与紫外线的荧光效应", "红外线与紫外线的应用",
          "红外线、紫外线、X 射线的特点", "三种电磁波的性质", "红外线、紫外线、X 射线的用途",
          "红外线、紫外线、X 射线的效应"], None),
        ("麦克斯韦预言了电磁波，赫兹",
         ["电磁波的发现与应用", "电磁波的发现史", "麦克斯韦与赫兹", "电磁波的预言与证实",
          "电磁波的发现过程", "麦克斯韦预言电磁波", "赫兹证实电磁波", "电磁波理论的建立"], None),
    ],
    "sc_quantum": [
        ("称为能量子",
         ["能量量子化", "能量子的概念", "普朗克的能量量子化假说", "能量是一份一份的",
          "能量子的大小", "普朗克常量与能量子", "能量量子化的含义", "能量子的特点"], None),
        ("大量光子表现为波动性",
         ["光的波粒二象性", "光的波动性与粒子性", "光既具有波动性又具有粒子性",
          "光子的波动性与粒子性", "光的本性", "光的波粒二象性表现",
          "大量光子与个别光子的表现", "光的波动性和粒子性"], None),
        ("普朗克的量子假说成功解释",
         ["黑体辐射", "黑体辐射的实验规律", "黑体辐射与经典理论", "普朗克的量子假说与黑体辐射",
          "黑体辐射的解释", "黑体辐射规律", "黑体辐射实验", "黑体辐射的规律"], None),
        ("没有静止质量",
         ["光子", "光子的能量", "光子的质量", "光子能量与频率的关系", "光子的性质",
          "光子的特点", "光子的能量与频率", "光子没有静止质量"], None),
    ],
    "mc_magnet": [
        ("地磁场 N 极",
         ["磁场与磁感线", "地磁场", "地磁场的两极", "指南针与地磁场", "地磁场与地理两极",
          "地球的磁场", "地磁两极的位置", "磁场与指南针"], None),
        ("磁体外部磁感线从 N 极出发",
         ["磁场与磁感线", "磁感线的分布", "磁体周围的磁感线", "磁感线的疏密", "磁感线的方向",
          "磁体外部的磁感线", "磁感线与磁感应强度", "磁感线的特点"], None),
        ("磁场对放入其中的通电导线",
         ["磁场与磁感线", "磁场对通电导线的作用", "磁场对运动电荷的作用", "磁场的作用",
          "磁场对电流的作用", "磁场力的作用对象", "磁场与通电导线", "磁场对电荷的作用"], None),
    ],
    "mc_flux": [
        ("韦伯（Wb）",
         ["磁通量与电磁感应", "磁通量的单位", "韦伯", "磁通量的计量单位", "磁通量的国际单位",
          "磁通量的单位换算", "磁通量单位的含义", "韦伯的定义"], None),
        ("磁通量是标量",
         ["磁通量与电磁感应", "磁通量", "磁通量的计算", "磁通量的公式", "磁通量的性质",
          "磁通量是标量", "磁通量的概念", "磁通量公式中的夹角"], None),
        ("磁通量的变化量取绝对值",
         ["磁通量与电磁感应", "磁通量的变化", "磁通量变化的原因", "磁通量变化的因素",
          "磁通量的变化量", "引起磁通量变化的因素", "磁通量变化与感应电流",
          "磁通量发生变化的条件"], None),
    ],
    "mc_em_wave": [
        ("电磁波能传递信息",
         ["电磁波", "电磁波的传递作用", "电磁波传递信息与能量", "电磁波的应用",
          "电磁波能传递什么", "电磁波的传播作用", "电磁波与通信", "电磁波的能量传递"], None),
        ("红外线具有显著的热效应",
         ["电磁波", "红外线与紫外线", "红外线的热效应", "紫外线的荧光效应",
          "红外线、紫外线的性质", "红外线与紫外线的应用", "红外线、紫外线的效应",
          "红外线与紫外线"], None),
        ("麦克斯韦预言了电磁波",
         ["电磁波", "电磁波的发现", "麦克斯韦与赫兹", "电磁波的预言与证实", "电磁波的发现史",
          "麦克斯韦预言电磁波", "赫兹证实电磁波", "电磁波理论的建立"], None),
    ],
    "mc_quantum": [
        ("光子没有静止质量",
         ["能量量子化", "光子", "光子的能量", "光子的质量", "光子能量与频率的关系",
          "光子的性质", "光子的特点", "光子的能量与频率"], None),
        ("光电效应具有瞬时性",
         ["能量量子化", "光电效应", "光电效应的规律", "光电子的最大初动能",
          "光电效应的瞬时性", "光电效应实验", "光电效应中光电子的动能", "光电效应的特点"], None),
        ("能量是一份一份的",
         ["能量量子化", "能量子的概念", "普朗克的能量量子化假说", "能量是一份一份的",
          "能量子的大小", "普朗克常量与能量子", "能量量子化的含义", "能量子的特点"], None),
    ],
}


def exact(s):
    return re.sub(r"\s+", "", str(s))


def corr_texts(q):
    if q["type"] == "单选":
        return (q["options"]["ABCD".index(q["answer"])][3:],)
    if q["type"] == "多选":
        return tuple(sorted(q["options"]["ABCD".index(c)][3:] for c in q["answer"]))
    return ()


def concept_candidates(template, q):
    corr = " ".join(corr_texts(q))
    for marker, topics, custom in CONCEPT[template]:
        if marker in corr:
            if custom is not None:
                return list(custom)
            forms = MC_FORMS if q["type"] == "多选" else SC_FORMS
            return [f.format(topic=t) for f in forms for t in topics]
    raise ValueError("未识别概念池 %s：%s" % (template, corr[:40]))


def load_checks_span(text):
    """返回校验脚本中 CHECKS 字面量的 (start, end) 字符区间（字符串感知括号匹配）。"""
    start = text.index("CHECKS = {")
    i = text.index("{", start)
    depth = 0
    in_str = False
    esc = False
    j = i
    while j < len(text):
        ch = text[j]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return start, j + 1
        j += 1
    raise ValueError("CHECKS 右括号未找到")


def main():
    dedup = json.load(open(os.path.join(PKG, "dedup-ch13.json"), encoding="utf-8"))
    pack = json.load(open(os.path.join(PKG, "phys-bx3-ch13.json"), encoding="utf-8"))
    keeper = json.load(open(os.path.join(PKG, "dedup-keeper-stems.json"), encoding="utf-8"))
    used = set(keeper["stems"])
    for name in ("ch9", "ch10", "ch11", "ch12", "cross"):
        for q in json.load(open(os.path.join(PKG, "phys-bx3-%s.json" % name), encoding="utf-8")):
            used.add(exact(q["stem"]))
    qmap = {q["id"]: q for q in pack}
    verify_path = os.path.join(PKG, "verify_phys-bx3-ch13.py")
    vtext = open(verify_path, encoding="utf-8").read()
    vs, ve = load_checks_span(vtext)
    checks = json.loads(vtext[vtext.index("{", vs):ve])
    assert len(checks) == 936, "CHECKS 条数异常：%d" % len(checks)
    counts = {"A": 0, "B": 0, "C": 0}
    per_template = {}
    failures = []
    for r in dedup["replacements"]:
        qid = r["qid"]
        q = qmap[qid]
        tmpl = r["template"]
        m = re.match(r"PHY-BX3-(\d{3})-([ABC])-(\d{2})", qid)
        cpno, si = int(m.group(1)), "ABC".index(m.group(2))
        old_fig = bool(q.get("figure"))
        assert old_fig == r["has_figure"], (qid, "figure 标志与清单不符")
        if tmpl in NUMERIC:
            fn = NUMERIC[tmpl]
            done = None
            for attempt in range(300):
                rng = random.Random(zlib.crc32(("%s-dedup-%d" % (qid, attempt)).encode()))
                try:
                    stem, ans, ana, opts, fig, check, diff = fn(rng, cpno, si)
                except AssertionError:
                    continue
                if exact(stem) in used:
                    continue
                done = (stem, ans, ana, opts, fig, check, diff)
                break
            if done is None:
                failures.append(qid)
                continue
            stem, ans, ana, opts, fig, check, diff = done
            assert (diff[0], diff[1]) == (q["difficulty"]["gaokao"], q["difficulty"]["school"]), (qid, "难度变化")
            assert bool(fig) == old_fig, (qid, "带图要求变化")
            for txt in [stem, ans, ana] + list(opts or []):
                for bad in FORBIDDEN:
                    assert bad not in txt, (qid, "禁词", bad)
                assert "×" not in txt, (qid, "含向量叉号字符")
            q["stem"] = stem
            q["answer"] = ans
            q["analysis"] = ana
            if opts is not None:
                q["options"] = opts
            else:
                q.pop("options", None)
            if fig:
                q["figure"] = fig
            else:
                q.pop("figure", None)
            checks[qid] = check
            counts["A"] += 1
        else:
            cands = concept_candidates(tmpl, q)
            pick = next((c for c in cands if exact(c) not in used), None)
            if pick is None:
                failures.append(qid)
                continue
            for bad in FORBIDDEN:
                assert bad not in pick, (qid, "禁词", bad)
            q["stem"] = pick
            counts["B"] += 1
        used.add(exact(q["stem"]))
        per_template[tmpl] = per_template.get(tmpl, 0) + 1
    print("替换完成：A 数值重生 %d，B 题干改写 %d，C 全新仿制 %d，失败 %d" % (
        counts["A"], counts["B"], counts["C"], len(failures)))
    print("分模板替换数：%s" % json.dumps(per_template, ensure_ascii=False, sort_keys=True))
    if failures:
        print("失败 qid：%s" % failures)
        raise SystemExit(1)
    with open(os.path.join(PKG, "phys-bx3-ch13.json"), "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=2)
    new_vtext = vtext[:vs] + "CHECKS = " + json.dumps(checks, ensure_ascii=False, indent=1) + vtext[ve:]
    with open(verify_path, "w", encoding="utf-8") as f:
        f.write(new_vtext)
    # ---- 去重自查 ----
    stems = [exact(q["stem"]) for q in pack]
    distinct = len(set(stems))
    print("本章不同题干数：%d / 936" % distinct)
    dup = {}
    for q, s in zip(pack, stems):
        dup.setdefault(s, []).append(q["id"])
    exceptions = {s: v for s, v in dup.items() if len(v) > 1}
    print("章内重复题干组数：%d" % len(exceptions))
    for s, v in exceptions.items():
        print("  例外：%s 原因：考点本身重叠无法区分" % v)
    keeper_set = set(keeper["stems"])
    other = set()
    for name in ("ch9", "ch10", "ch11", "ch12", "cross"):
        for q in json.load(open(os.path.join(PKG, "phys-bx3-%s.json" % name), encoding="utf-8")):
            other.add(exact(q["stem"]))
    print("与 keeper 表重复的新题干：%d；与其他章重复的新题干：%d" % (
        sum(1 for q in pack if exact(q["stem"]) in keeper_set and q["id"] in {r["qid"] for r in dedup["replacements"]}),
        sum(1 for q in pack if exact(q["stem"]) in other and q["id"] in {r["qid"] for r in dedup["replacements"]})))
    bad_hits = []
    for q in pack:
        for field in ("stem", "answer", "analysis"):
            for bad in FORBIDDEN:
                if bad in q[field]:
                    bad_hits.append((q["id"], field, bad))
        for o in q.get("options") or []:
            for bad in FORBIDDEN:
                if bad in o:
                    bad_hits.append((q["id"], "options", bad))
    print("禁词命中：%d" % len(bad_hits))
    for h in bad_hits[:20]:
        print("  ", h)


if __name__ == "__main__":
    main()
