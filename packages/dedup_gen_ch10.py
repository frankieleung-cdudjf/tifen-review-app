# -*- coding: utf-8 -*-
"""第十章（静电场中的能量）全库去重执行脚本。

任务：packages/dedup-ch10.json 清单中的 804 道重复题全部替换为新题，
使本章 1512 道题干在全库（exact 去空白口径）基本不重复。

方法：
  (A) 数值重生（547 道，全部数值模板）：把 gen_phys_bx3_ch10.py 的模板函数
      复制到此并拓宽参数取值表（只取整数或一位小数的干净值），用新随机种子
      反复调用，直到题干在全库唯一；图用模板自带 svg 函数按新参数重画。
  (C) 全新仿制（257 道，全部概念模板）：按考点主题新写，单选用“新题项 ×
      题干换句式”组合生成，多选用“正确陈述库 × 错误陈述库”按子主题配对
      组合生成；校验 kind 为 fixed。
  (B) 题干改写 0 道：本章重复组内选项也完全相同，不符合 (B) 的适用条件。

用法：python3 packages/dedup_gen_ch10.py
只改写 packages/phys-bx3-ch10.json 与 packages/verify_phys-bx3-ch10.py 的 CHECKS。
"""
import json, math, os, random, re, sys, zlib
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (E0, fmt, sci, mcq_options, multi_options,
                         svg_plot, svg_circuit, svg_plates, FORBIDDEN)

PKG = os.path.dirname(os.path.abspath(__file__))
CH10 = os.path.join(PKG, "phys-bx3-ch10.json")
DEDUP = os.path.join(PKG, "dedup-ch10.json")
KEEPER = os.path.join(PKG, "dedup-keeper-stems.json")
VERIFY = os.path.join(PKG, "verify_phys-bx3-ch10.py")
VB = os.path.join(PKG, "..", "www", "data", "questions", "vector-bank.json")


def exact(s):
    return re.sub(r"\s+", "", str(s))


def norm(s):
    s = str(s).replace("$", " ")
    s = re.sub(r"\d+(\.\d+)?", "#", s)
    s = re.sub(r"\s+", "", s)
    return s


def close(a, b, rel=0.02):
    try:
        a, b = float(a), float(b)
    except Exception:
        return False
    if b == 0:
        return abs(a) < 1e-12
    return abs(a - b) / abs(b) <= rel


# 与 verify 脚本一致的独立重算公式（仅用于本脚本自检）
FORMULAS = {
    "work_qu": lambda p: p["q"] * p["U"],
    "ep_qu": lambda p: p["q"] * p["phi"],
    "u_ed": lambda p: p["E"] * p["d"],
    "e_ud": lambda p: p["U"] / p["d"],
    "cap_def": lambda p: p["Q"] / p["U"],
    "cap_q": lambda p: p["C"] * p["U"],
    "cap_plate": lambda p: E0 * p["epsr"] * p["S"] / p["d"],
    "accel_v": lambda p: (2 * p["q"] * p["U"] / p["m"]) ** 0.5,
    "deflect_y": lambda p: p["q"] * p["U"] * p["L"] ** 2 / (2 * p["m"] * p["d"] * p["v0"] ** 2),
    "deflect_y2": lambda p: p["q"] * p["U"] * p["L"] * (p["L"] / 2 + p["S"]) / (p["m"] * p["d"] * p["v0"] ** 2),
    "dq": lambda p: p["C"] * abs(p["dU"]),
    "balance_q": lambda p: p["m"] * p["g"] * p["d"] / p["U"],
    "quotient": lambda p: p["a"] / p["b"],
}


def svg_phi_x(phi0=10, phi1=2, xmax=5, w=520, h=360):
    xs = [0, xmax]
    ys = [phi0, phi1]
    return svg_plot([{"xs": xs, "ys": ys, "color": "#2563eb", "width": 2.5, "label": "φ-x",
                      "label_at": (xmax * 0.7, phi0 - (phi0 - phi1) * 0.7)}],
                    (0, xmax), (0, phi0 * 1.15),
                    xticks=list(range(0, xmax + 1)), yticks=[t for t in (0, 2, 4, 6, 8, 10) if t < phi0 * 1.15],
                    marks=[(0, phi0, "φA", 8, -8), (xmax, phi1, "φB", -30, 18)],
                    xlabel="x/m", ylabel="φ/V", note="匀强电场中电势沿场强方向线性降低")


def svg_cap_circuit(U=10, w=520, h=300):
    return svg_circuit([("left", 0.5, "battery", f"E={fmt(U)}V"),
                        ("top", 0.5, "capacitor", "C"),
                        ("right", 0.5, "switch", "S")],
                       w=w, h=h, caption="电容器充电电路")


# ================= 拓宽的参数表（只取整数或一位小数的干净值） =================
Q_UC = [0.5, 0.8, 1, 1.2, 1.5, 1.8, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10, 12, 15, 20]
U_V = [5, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300]
E_VM = [40, 50, 60, 80, 100, 120, 150, 200, 240, 250, 300, 400, 500, 600, 800, 1000, 1200, 1500, 2000, 2500]
D_CM = [1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50]
M_MG = [0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]
C_UF = [1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100]


# ================= (A) 单选数值模板（拓宽版） =================
def sc_work_qu(rng, v):
    q = rng.choice(Q_UC) * 1e-6
    U = rng.choice(U_V)
    W = q * U
    scen = ["一电荷量为 $q$ 的正电荷", "一正电荷", "一带电粒子"][v]
    stem = (f"{scen}，电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$，在电场中从 A 点移到 B 点，A、B 两点电势差为 ${fmt(U)}\\ \\mathrm{{V}}$，"
            f"则静电力做的功为（ ）")
    corr = f"${sci(W)}\\ \\mathrm{{J}}$"
    dist = [f"${sci(W*2)}\\ \\mathrm{{J}}$", f"${sci(W/2)}\\ \\mathrm{{J}}$", f"${sci(W*10)}\\ \\mathrm{{J}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $W=qU={fmt(q*1e6)}\\times 10^{{-6}}\\times{fmt(U)}={sci(W)}\\ \\mathrm{{J}}$。"
           f"【得分点】$W=qU$、$q$ 带正负号运算。【易错点】$\\mu\\mathrm{{C}}$ 未换算；电势差正负弄反。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "work_qu",
        "params": {"q": q, "U": U}, "expect": W, "token": sci(W)}


def sc_ep_qu(rng, v):
    q = rng.choice([-9, -8, -7, -6, -5, -4.5, -4, -3.5, -3, -2.5, -2, -1.5, -1,
                    1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]) * 1e-6
    phi = rng.choice([4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100])
    Ep = q * phi
    stem = (f"电场中某点电势为 ${fmt(phi)}\\ \\mathrm{{V}}$，一电荷量为 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$ 的电荷在该点的电势能为（ ）")
    corr = f"${sci(Ep)}\\ \\mathrm{{J}}$"
    dist = [f"${sci(-Ep)}\\ \\mathrm{{J}}$", f"${sci(Ep*2)}\\ \\mathrm{{J}}$", f"${sci(Ep/2)}\\ \\mathrm{{J}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $E_p=q\\varphi={fmt(q*1e6)}\\times 10^{{-6}}\\times{fmt(phi)}={sci(Ep)}\\ \\mathrm{{J}}$。"
           f"【得分点】$E_p=q\\varphi$、电荷正负代入。【易错点】负电荷电势能符号算错；电势与电势能混淆。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "ep_qu",
        "params": {"q": q, "phi": phi}, "expect": Ep, "token": sci(Ep)}


def sc_u_ed(rng, v):
    E = rng.choice(E_VM)
    d_cm = rng.choice(D_CM)
    d = d_cm / 100.0
    U = E * d
    stem = (f"一匀强电场的电场强度为 ${fmt(E)}\\ \\mathrm{{V/m}}$，沿电场线方向两点相距 ${fmt(d_cm)}\\ \\mathrm{{cm}}$，"
            f"则这两点间的电势差为（ ）")
    corr = f"${fmt(U)}\\ \\mathrm{{V}}$"
    dist = [f"${fmt(U*2)}\\ \\mathrm{{V}}$", f"${fmt(U/2)}\\ \\mathrm{{V}}$", f"${fmt(U*10)}\\ \\mathrm{{V}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $U=Ed={fmt(E)}\\times{fmt(d)}={fmt(U)}\\ \\mathrm{{V}}$。"
           f"【得分点】$U=Ed$、$d$ 是沿场强方向的距离。【易错点】$\\mathrm{{cm}}$ 未换算成 $\\mathrm{{m}}$；把非沿场强方向距离代入。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "u_ed",
        "params": {"E": E, "d": d}, "expect": U, "token": fmt(U)}


def sc_e_ud(rng, v):
    U = rng.choice([4, 5, 6, 8, 10, 12, 15, 20, 24, 25, 30, 40, 50, 60, 80, 100, 120, 150])
    d_cm = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10])
    d = d_cm / 100.0
    E = U / d
    stem = (f"平行板电容器两极板间电压为 ${fmt(U)}\\ \\mathrm{{V}}$，板间距离为 ${fmt(d_cm)}\\ \\mathrm{{cm}}$，"
            f"则两极板间的电场强度大小为（ ）")
    corr = f"${fmt(E)}\\ \\mathrm{{V/m}}$"
    dist = [f"${fmt(E*2)}\\ \\mathrm{{V/m}}$", f"${fmt(E/2)}\\ \\mathrm{{V/m}}$", f"${fmt(E*10)}\\ \\mathrm{{V/m}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $E=\\dfrac{{U}}{{d}}=\\dfrac{{{fmt(U)}}}{{{fmt(d)}}}={fmt(E)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】$E=U/d$、单位换算。【易错点】$\\mathrm{{cm}}$ 未换算；$E$ 与 $U$ 成正比误读。")
    return stem, ans, ana, opts, svg_plates(), {"kind": "formula", "formula": "e_ud",
        "params": {"U": U, "d": d}, "expect": E, "token": fmt(E)}


def sc_cap_def(rng, v):
    Q = rng.choice([4, 5, 6, 8, 10, 12, 15, 20, 24, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200, 240]) * 1e-6
    U = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 100])
    C = Q / U
    stem = (f"一电容器所带电荷量为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，两极板间电压为 ${fmt(U)}\\ \\mathrm{{V}}$，"
            f"则该电容器的电容为（ ）")
    corr = f"${fmt(C*1e6)}\\mu\\mathrm{{F}}$"
    dist = [f"${fmt(C*1e6*2)}\\mu\\mathrm{{F}}$", f"${fmt(C*1e6/2)}\\mu\\mathrm{{F}}$", f"${fmt(C*1e6*10)}\\mu\\mathrm{{F}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $C=\\dfrac{{Q}}{{U}}=\\dfrac{{{fmt(Q*1e6)}\\times 10^{{-6}}}}{{{fmt(U)}}}={fmt(C*1e6)}\\times 10^{{-6}}\\ \\mathrm{{F}}={fmt(C*1e6)}\\mu\\mathrm{{F}}$。"
           f"【得分点】比值定义式、单位换算。【易错点】误认为 $C$ 与 $Q$ 成正比、与 $U$ 成反比。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "cap_def",
        "params": {"Q": Q, "U": U}, "expect": C, "token": fmt(C * 1e6)}


def sc_cap_plate(rng, v):
    S_cm = rng.choice([20, 25, 40, 50, 80, 100, 200, 250, 400, 500])
    d_mm = rng.choice([0.5, 1, 2, 2.5, 4, 5])
    S = S_cm * 1e-4
    d = d_mm * 1e-3
    C = E0 * S / d
    stem = (f"一平行板电容器极板正对面积为 ${fmt(S_cm)}\\ \\mathrm{{cm^2}}$，板间距离为 ${fmt(d_mm)}\\ \\mathrm{{mm}}$，"
            f"极板间为空气，则该电容器的电容约为（ ）（$\\varepsilon_0=8.85\\times 10^{{-12}}\\ \\mathrm{{F/m}}$）")
    corr = f"${fmt(C*1e12)}\\ \\mathrm{{pF}}$"
    dist = [f"${fmt(C*1e12*2)}\\ \\mathrm{{pF}}$", f"${fmt(C*1e12/2)}\\ \\mathrm{{pF}}$", f"${fmt(C*1e12*10)}\\ \\mathrm{{pF}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $C=\\dfrac{{\\varepsilon_0 S}}{{d}}=\\dfrac{{8.85\\times 10^{{-12}}\\times{fmt(S_cm)}\\times 10^{{-4}}}}{{{fmt(d_mm)}\\times 10^{{-3}}}}={fmt(C*1e12)}\\times 10^{{-12}}\\ \\mathrm{{F}}={fmt(C*1e12)}\\ \\mathrm{{pF}}$。"
           f"【得分点】决定式、面积与距离单位换算。【易错点】$\\mathrm{{cm^2}}$、$\\mathrm{{mm}}$ 未换算。")
    return stem, ans, ana, opts, svg_plates(), {"kind": "formula", "formula": "cap_plate",
        "params": {"epsr": 1, "S": S, "d": d}, "expect": C, "token": fmt(C * 1e12)}


def sc_accel_v(rng, v):
    q = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e-6
    m = rng.choice(M_MG) * 1e-3
    U = rng.choice([20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400, 500, 600, 800, 1000])
    vv = math.sqrt(2 * q * U / m)
    scen = ["一带电微粒", "一带电油滴", "一带电粒子"][v]
    stem = (f"{scen}，电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，由静止经电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电场加速后，"
            f"获得的速度大小为（ ）（不计重力）")
    corr = f"${fmt(vv)}\\ \\mathrm{{m/s}}$"
    dist = [f"${fmt(vv*2)}\\ \\mathrm{{m/s}}$", f"${fmt(vv/2)}\\ \\mathrm{{m/s}}$", f"${fmt(vv*math.sqrt(2))}\\ \\mathrm{{m/s}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由动能定理 $qU=\\dfrac{{1}}{{2}}mv^2$，得 $v=\\sqrt{{\\dfrac{{2qU}}{{m}}}}={fmt(vv)}\\ \\mathrm{{m/s}}$。"
           f"【得分点】动能定理、开方。【易错点】漏掉 $2$ 或把 $m$ 的单位弄错。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "accel_v",
        "params": {"q": q, "U": U, "m": m}, "expect": vv, "token": fmt(vv)}


def sc_deflect_y(rng, v):
    for _ in range(200):
        q = rng.choice([0.5, 0.8, 1, 1.5, 2, 2.5, 3, 4, 5]) * 1e-6
        m = rng.choice([0.5, 0.8, 1, 1.5, 2, 2.5, 3, 4, 5]) * 1e-3
        U = rng.choice([10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120])
        L = rng.choice([0.05, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3])
        d = rng.choice([0.008, 0.01, 0.012, 0.015, 0.02, 0.025, 0.03])
        v0 = rng.choice([5, 8, 10, 12, 15, 20, 25, 30])
        y = q * U * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2:
            break
    else:
        raise ValueError("sc_deflect_y 参数抽样失败")
    stem = (f"一带电粒子电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，以初速度 $v_0={fmt(v0)}\\ \\mathrm{{m/s}}$ 垂直进入偏转电场，"
            f"偏转电压 ${fmt(U)}\\ \\mathrm{{V}}$、极板长 ${fmt(L)}\\ \\mathrm{{m}}$、板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$，"
            f"则粒子穿出电场时沿电场方向的偏转位移大小为（ ）")
    corr = f"${fmt(y*1e3)}\\ \\mathrm{{mm}}$"
    dist = [f"${fmt(y*1e3*2)}\\ \\mathrm{{mm}}$", f"${fmt(y*1e3/2)}\\ \\mathrm{{mm}}$", f"${fmt(y*1e3*4)}\\ \\mathrm{{mm}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $y=\\dfrac{{qUL^2}}{{2mdv_0^2}}={fmt(y*1e3)}\\times 10^{{-3}}\\ \\mathrm{{m}}={fmt(y*1e3)}\\ \\mathrm{{mm}}$。"
           f"【得分点】类平抛分解、偏转位移公式。【易错点】$L^2$ 写成 $L$，或 $v_0^2$ 漏平方。")
    return stem, ans, ana, opts, svg_plates(with_particle=True), {"kind": "formula", "formula": "deflect_y",
        "params": {"q": q, "U": U, "L": L, "m": m, "d": d, "v0": v0}, "expect": y, "token": fmt(y * 1e3)}


def sc_phi_x(rng, v):
    phi0 = rng.choice([6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 20, 24])
    phi1 = rng.choice([p for p in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8) if p < phi0])
    xmax = rng.choice([3, 4, 5, 6, 8, 10])
    E = (phi0 - phi1) / xmax
    stem = (f"如图所示为某匀强电场的 $\\varphi$-$x$ 图像，$x=0$ 处电势为 ${fmt(phi0)}\\ \\mathrm{{V}}$，$x={fmt(xmax)}\\ \\mathrm{{m}}$ 处电势为 ${fmt(phi1)}\\ \\mathrm{{V}}$，"
            f"则该匀强电场的电场强度大小为（ ）")
    corr = f"${fmt(E)}\\ \\mathrm{{V/m}}$"
    dist = [f"${fmt(E*2)}\\ \\mathrm{{V/m}}$", f"${fmt(E/2)}\\ \\mathrm{{V/m}}$", f"${fmt(E*xmax)}\\ \\mathrm{{V/m}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：匀强电场中 $E=\\dfrac{{|\\Delta\\varphi|}}{{\\Delta x}}=\\dfrac{{{fmt(phi0)}-{fmt(phi1)}}}{{{fmt(xmax)}}}={fmt(E)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】$\\varphi$-$x$ 图像斜率的绝对值即场强。【易错点】把 $\\varphi$ 值当成 $E$，或斜率正负弄反。")
    return stem, ans, ana, opts, svg_phi_x(phi0, phi1, xmax), {"kind": "formula", "formula": "quotient",
        "params": {"a": phi0 - phi1, "b": xmax}, "expect": E, "token": fmt(E)}

# ================= (A) 填空数值模板（拓宽版） =================
def f_work_qu(rng, v):
    q = rng.choice(Q_UC) * 1e-6
    U = rng.choice(U_V)
    W = q * U
    stem = (f"一电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$ 的正电荷在电场中从 A 点移到 B 点，A、B 两点电势差为 ${fmt(U)}\\ \\mathrm{{V}}$，"
            f"则静电力做的功为 ____$\\ \\mathrm{{J}}$。")
    ans = f"${sci(W)}$"
    ana = (f"解：$W=qU={sci(W)}\\ \\mathrm{{J}}$。【得分点】$W=qU$。【易错点】单位换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "work_qu",
        "params": {"q": q, "U": U}, "expect": W, "token": sci(W)}


def f_u_ed(rng, v):
    E = rng.choice(E_VM)
    d_cm = rng.choice(D_CM)
    d = d_cm / 100.0
    U = E * d
    stem = (f"一匀强电场电场强度为 ${fmt(E)}\\ \\mathrm{{V/m}}$，沿电场线方向两点相距 ${fmt(d_cm)}\\ \\mathrm{{cm}}$，"
            f"则这两点间的电势差为 ____$\\ \\mathrm{{V}}$。")
    ans = f"${fmt(U)}$"
    ana = (f"解：$U=Ed={fmt(U)}\\ \\mathrm{{V}}$。【得分点】$U=Ed$、$d$ 沿场强方向。【易错点】单位换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "u_ed",
        "params": {"E": E, "d": d}, "expect": U, "token": fmt(U)}


def f_cap_q(rng, v):
    C = rng.choice(C_UF) * 1e-6
    U = rng.choice([4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120])
    Q = C * U
    stem = (f"一电容器电容为 ${fmt(C*1e6)}\\mu\\mathrm{{F}}$，两极板间电压为 ${fmt(U)}\\ \\mathrm{{V}}$，"
            f"则该电容器所带电荷量为 ____$\\ \\mathrm{{C}}$。")
    ans = f"${sci(Q)}$"
    ana = (f"解：$Q=CU={fmt(C*1e6)}\\times 10^{{-6}}\\times{fmt(U)}={sci(Q)}\\ \\mathrm{{C}}$。【得分点】$Q=CU$。【易错点】$\\mu\\mathrm{{F}}$ 换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "cap_q",
        "params": {"C": C, "U": U}, "expect": Q, "token": sci(Q)}


def f_accel_v(rng, v):
    q = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e-6
    m = rng.choice(M_MG) * 1e-3
    U = rng.choice([20, 25, 30, 40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400, 500, 600, 800, 1000])
    vv = math.sqrt(2 * q * U / m)
    stem = (f"一带电微粒电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，由静止经电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电场加速后，"
            f"获得的速度大小为 ____$\\ \\mathrm{{m/s}}$。（不计重力）")
    ans = f"${fmt(vv)}$"
    ana = (f"解：由 $qU=\\dfrac{{1}}{{2}}mv^2$，$v=\\sqrt{{\\dfrac{{2qU}}{{m}}}}={fmt(vv)}\\ \\mathrm{{m/s}}$。【得分点】动能定理。【易错点】漏掉 $2$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "accel_v",
        "params": {"q": q, "U": U, "m": m}, "expect": vv, "token": fmt(vv)}


def f_deflect_y(rng, v):
    for _ in range(200):
        q = rng.choice([0.5, 0.8, 1, 1.5, 2, 2.5, 3, 4, 5]) * 1e-6
        m = rng.choice([0.5, 0.8, 1, 1.5, 2, 2.5, 3, 4, 5]) * 1e-3
        U = rng.choice([10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120])
        L = rng.choice([0.05, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3])
        d = rng.choice([0.008, 0.01, 0.012, 0.015, 0.02, 0.025, 0.03])
        v0 = rng.choice([5, 8, 10, 12, 15, 20, 25, 30])
        y = q * U * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2:
            break
    else:
        raise ValueError("f_deflect_y 参数抽样失败")
    stem = (f"一带电粒子电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，以 $v_0={fmt(v0)}\\ \\mathrm{{m/s}}$ 垂直进入偏转电场，"
            f"偏转电压 ${fmt(U)}\\ \\mathrm{{V}}$、极板长 ${fmt(L)}\\ \\mathrm{{m}}$、板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$，"
            f"则粒子穿出电场时的偏转位移为 ____$\\ \\mathrm{{mm}}$。")
    ans = f"${fmt(y*1e3)}$"
    ana = (f"解：$y=\\dfrac{{qUL^2}}{{2mdv_0^2}}={fmt(y*1e3)}\\ \\mathrm{{mm}}$。【得分点】偏转位移公式。【易错点】$L^2$、$v_0^2$ 漏平方。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "deflect_y",
        "params": {"q": q, "U": U, "L": L, "m": m, "d": d, "v0": v0}, "expect": y, "token": fmt(y * 1e3)}


def f_droplet_q(rng, v):
    m_mg = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20])
    m = m_mg * 1e-6
    d_cm = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 4, 5])
    d = d_cm / 100.0
    U = rng.choice([40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400, 500, 600, 800, 1000])
    q = m * 10 * d / U
    stem = (f"一质量 ${fmt(m_mg)}\\ \\mathrm{{mg}}$ 的带电液滴在平行板电容器两极板间处于平衡状态，板间距离 ${fmt(d_cm)}\\ \\mathrm{{cm}}$、"
            f"两极板间电压 ${fmt(U)}\\ \\mathrm{{V}}$，则液滴的电荷量为 ____$\\ \\mathrm{{C}}$。（$g$ 取 $10\\ \\mathrm{{m/s^2}}$）")
    ans = f"${sci(q)}$"
    ana = (f"解：平衡时 $qE=mg$，$E=\\dfrac{{U}}{{d}}$，故 $q=\\dfrac{{mgd}}{{U}}={sci(q)}\\ \\mathrm{{C}}$。"
           f"【得分点】平衡条件、$E=U/d$。【易错点】$\\mathrm{{mg}}$、$\\mathrm{{cm}}$ 单位换算。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "balance_q",
        "params": {"m": m, "g": 10, "d": d, "U": U}, "expect": q, "token": sci(q)}


# ================= (A) 解答数值模板（拓宽版） =================
def p_accel_deflect(rng, v):
    for _ in range(200):
        q = rng.choice([0.5, 1, 1.5, 2, 3, 4]) * 1e-6
        m = rng.choice([0.5, 1, 1.5, 2, 3, 4]) * 1e-3
        U1 = rng.choice([200, 300, 400, 500, 600, 800, 1000, 1200, 1500, 2000])
        U2 = rng.choice([5, 8, 10, 12, 15, 20, 25, 30, 40])
        L = rng.choice([0.04, 0.05, 0.06, 0.08, 0.1, 0.12, 0.15])
        d = rng.choice([0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05])
        v0 = math.sqrt(2 * q * U1 / m)
        y = q * U2 * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2:
            break
    else:
        raise ValueError("p_accel_deflect 参数抽样失败")
    tan = q * U2 * L / (m * d * v0 ** 2)
    stem = (f"一带电粒子电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，由静止经加速电压 $U_1={fmt(U1)}\\ \\mathrm{{V}}$ 的电场加速后，"
            f"垂直进入偏转电场，偏转电压 $U_2={fmt(U2)}\\ \\mathrm{{V}}$、极板长 ${fmt(L)}\\ \\mathrm{{m}}$、板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$。"
            f"求：（1）粒子进入偏转电场时的速度大小；（2）粒子穿出偏转电场时的偏转位移与偏转角的正切值。（不计重力）")
    ans = f"（1）${fmt(v0)}\\ \\mathrm{{m/s}}$；（2）偏转位移 ${fmt(y*1e3)}\\ \\mathrm{{mm}}$，$\\tan\\theta={fmt(tan)}$。"
    ana = (f"解：（1）加速过程由动能定理 $qU_1=\\dfrac{{1}}{{2}}mv_0^2$，得 $v_0=\\sqrt{{\\dfrac{{2qU_1}}{{m}}}}={fmt(v0)}\\ \\mathrm{{m/s}}$。"
           f"（2）偏转过程类平抛：$y=\\dfrac{{qU_2L^2}}{{2mdv_0^2}}={fmt(y*1e3)}\\ \\mathrm{{mm}}$；"
           f"$\\tan\\theta=\\dfrac{{qU_2L}}{{mdv_0^2}}={fmt(tan)}$。"
           f"【得分点】（1）动能定理（3 分）；（2）类平抛分解、两式各 2 分。【易错点】把加速电压与偏转电压混用；$L^2$、$v_0^2$ 漏平方。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "accel_v",
        "params": {"q": q, "U": U1, "m": m}, "expect": v0, "token": fmt(v0)}


def p_cap_delta_q(rng, v):
    C = rng.choice(C_UF) * 1e-6
    U1 = rng.choice([5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60])
    U2 = U1 * rng.choice([1.5, 2, 2.5, 3, 4, 5])
    dQ = C * abs(U2 - U1)
    stem = (f"一平行板电容器电容为 ${fmt(C*1e6)}\\mu\\mathrm{{F}}$，始终与电源相连，两极板间电压由 ${fmt(U1)}\\ \\mathrm{{V}}$ 增大到 ${fmt(U2)}\\ \\mathrm{{V}}$。"
            f"求：（1）电容器带电荷量的变化量；（2）通过电源的电荷量。")
    ans = f"（1）${sci(dQ)}\\ \\mathrm{{C}}$；（2）${sci(dQ)}\\ \\mathrm{{C}}$。"
    ana = (f"解：（1）由 $Q=CU$，$\\Delta Q=C\\Delta U={fmt(C*1e6)}\\times 10^{{-6}}\\times({fmt(U2)}-{fmt(U1)})={sci(dQ)}\\ \\mathrm{{C}}$。"
           f"（2）电容器增加的电荷由电源提供，通过电源的电荷量等于 $\\Delta Q={sci(dQ)}\\ \\mathrm{{C}}$。"
           f"【得分点】（1）$\\Delta Q=C\\Delta U$（3 分）；（2）电源供荷（3 分）。【易错点】把 $\\Delta U$ 写成 $U_2$；漏掉电源与电容器的电荷关系。")
    return stem, ans, ana, None, svg_cap_circuit(U2), {"kind": "formula", "formula": "dq",
        "params": {"C": C, "dU": U2 - U1}, "expect": dQ, "token": sci(dQ)}


def p_plate_dynamic(rng, v):
    S_cm = rng.choice([50, 80, 100, 120, 150, 200, 240, 250, 300, 400, 500, 600])
    d0_mm = rng.choice([0.5, 0.6, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5])
    U = rng.choice([5, 6, 8, 10, 12, 15, 20, 24, 25, 30, 40, 50, 60])
    ratio = rng.choice([2, 2.5, 3, 4])
    S = S_cm * 1e-4
    d0 = d0_mm * 1e-3
    d1 = d0 * ratio
    C0 = E0 * S / d0
    C1 = E0 * S / d1
    Q0 = C0 * U
    Q1 = C1 * U
    E0v = U / d0
    E1v = U / d1
    stem = (f"一平行板电容器极板正对面积 $S={fmt(S_cm)}\\ \\mathrm{{cm^2}}$，始终与电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电源相连，"
            f"板间距离由 ${fmt(d0_mm)}\\ \\mathrm{{mm}}$ 增大到 ${fmt(d1*1e3)}\\ \\mathrm{{mm}}$。"
            f"求：（1）电容的变化量；（2）极板带电荷量的变化量；（3）板间场强的变化。")
    ans = (f"（1）电容由 ${fmt(C0*1e12)}\\ \\mathrm{{pF}}$ 减小到 ${fmt(C1*1e12)}\\ \\mathrm{{pF}}$；"
           f"（2）带电荷量由 ${sci(Q0)}\\ \\mathrm{{C}}$ 减小到 ${sci(Q1)}\\ \\mathrm{{C}}$；"
           f"（3）场强由 ${fmt(E0v)}\\ \\mathrm{{V/m}}$ 减小到 ${fmt(E1v)}\\ \\mathrm{{V/m}}$。")
    ana = (f"解：始终接电源，$U$ 不变。由 $C=\\dfrac{{\\varepsilon_0 S}}{{d}}$，$C_0={fmt(C0*1e12)}\\ \\mathrm{{pF}}$，$d$ 增大到原来的 ${fmt(ratio)}$ 倍后 $C_1=\\dfrac{{C_0}}{{{fmt(ratio)}}}={fmt(C1*1e12)}\\ \\mathrm{{pF}}$。"
           f"由 $Q=CU$，$Q_0={sci(Q0)}\\ \\mathrm{{C}}$，$Q_1={sci(Q1)}\\ \\mathrm{{C}}$。"
           f"由 $E=\\dfrac{{U}}{{d}}$，$E_0={fmt(E0v)}\\ \\mathrm{{V/m}}$，$E_1={fmt(E1v)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】（1）决定式（2 分）；（2）$Q=CU$（2 分）；（3）$E=U/d$（2 分）。【易错点】先定 $U$ 不变还是 $Q$ 不变。")
    return stem, ans, ana, None, svg_plates(), {"kind": "formula", "formula": "cap_plate",
        "params": {"epsr": 1, "S": S, "d": d0}, "expect": C0, "token": fmt(C0 * 1e12)}


def p_droplet(rng, v):
    m_mg = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20])
    m = m_mg * 1e-6
    d_cm = rng.choice([1, 1.2, 1.5, 2, 2.5, 3, 4, 5])
    d = d_cm / 100.0
    U = rng.choice([40, 50, 60, 80, 100, 120, 150, 200, 250, 300, 400, 500, 600, 800, 1000])
    q = m * 10 * d / U
    E = U / d
    stem = (f"一质量 ${fmt(m_mg)}\\ \\mathrm{{mg}}$ 的带电液滴在平行板电容器两极板间处于静止状态，板间距离 ${fmt(d_cm)}\\ \\mathrm{{cm}}$、"
            f"两极板间电压 ${fmt(U)}\\ \\mathrm{{V}}$。求：（1）液滴的电荷量；（2）板间电场强度大小。（$g$ 取 $10\\ \\mathrm{{m/s^2}}$）")
    ans = f"（1）${sci(q)}\\ \\mathrm{{C}}$；（2）${fmt(E)}\\ \\mathrm{{V/m}}$。"
    ana = (f"解：（1）液滴平衡时 $qE=mg$，$E=\\dfrac{{U}}{{d}}$，故 $q=\\dfrac{{mgd}}{{U}}=\\dfrac{{{fmt(m_mg)}\\times 10^{{-6}}\\times 10\\times{fmt(d)}}}{{{fmt(U)}}}={sci(q)}\\ \\mathrm{{C}}$。"
           f"（2）$E=\\dfrac{{U}}{{d}}={fmt(E)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】（1）平衡条件、$E=U/d$（4 分）；（2）场强公式（2 分）。【易错点】$\\mathrm{{mg}}$、$\\mathrm{{cm}}$ 单位换算；电荷正负判断。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "balance_q",
        "params": {"m": m, "g": 10, "d": d, "U": U}, "expect": q, "token": sci(q)}


def p_screen(rng, v):
    for _ in range(200):
        q = rng.choice([0.5, 1, 1.5, 2, 3]) * 1e-6
        m = rng.choice([0.5, 1, 1.5, 2, 3]) * 1e-3
        U = rng.choice([10, 15, 20, 25, 30, 40, 50, 60, 80, 100])
        L = rng.choice([0.05, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25])
        d = rng.choice([0.008, 0.01, 0.015, 0.02, 0.025])
        v0 = rng.choice([5, 8, 10, 12, 15, 20, 25])
        S = rng.choice([0.05, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3])
        y2 = q * U * L * (L / 2 + S) / (m * d * v0 ** 2)
        y = q * U * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2 and y2 < 0.5:
            break
    else:
        raise ValueError("p_screen 参数抽样失败")
    stem = (f"示波管中一带电粒子以初速度 $v_0={fmt(v0)}\\ \\mathrm{{m/s}}$ 垂直进入偏转电场，偏转电压 ${fmt(U)}\\ \\mathrm{{V}}$、极板长 ${fmt(L)}\\ \\mathrm{{m}}$、"
            f"板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$，极板末端到荧光屏的距离为 ${fmt(S)}\\ \\mathrm{{m}}$。"
            f"已知粒子电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，求：（1）粒子穿出电场时的偏转位移；"
            f"（2）粒子打在荧光屏上的侧移大小。")
    ans = f"（1）${fmt(y*1e3)}\\ \\mathrm{{mm}}$；（2）${fmt(y2*1e3)}\\ \\mathrm{{mm}}$。"
    ana = (f"解：（1）$y=\\dfrac{{qUL^2}}{{2mdv_0^2}}={fmt(y*1e3)}\\ \\mathrm{{mm}}$。"
           f"（2）穿出后粒子做匀速直线运动，速度反向延长线过水平位移中点，"
           f"$Y=y+\\left(\\dfrac{{L}}{{2}}+S\\right)\\tan\\theta=\\dfrac{{qUL}}{{mdv_0^2}}\\left(\\dfrac{{L}}{{2}}+S\\right)={fmt(y2*1e3)}\\ \\mathrm{{mm}}$。"
           f"【得分点】（1）偏转位移（3 分）；（2）反向延长线过中点、$Y$ 公式（3 分）。【易错点】把 $S$ 当成从极板入口算起；漏掉 $L/2$。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "deflect_y2",
        "params": {"q": q, "U": U, "L": L, "S": S, "m": m, "d": d, "v0": v0}, "expect": y2, "token": fmt(y2 * 1e3)}


def p_energy_work(rng, v):
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e-6
    U1 = rng.choice([5, 6, 8, 10, 12, 15, 20, 25, 30, 40])
    dU = rng.choice([5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60])
    U2 = U1 + dU
    W = q * dU
    m = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3, 4, 5]) * 1e-3
    vv = math.sqrt(2 * W / m)
    stem = (f"一电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$ 的带电粒子，在电场中从电势为 ${fmt(U2)}\\ \\mathrm{{V}}$ 的 A 点运动到电势为 ${fmt(U1)}\\ \\mathrm{{V}}$ 的 B 点，"
            f"初速度为零。求：（1）静电力做的功；（2）粒子到达 B 点时的速度大小。（不计重力）")
    ans = f"（1）${sci(W)}\\ \\mathrm{{J}}$；（2）${fmt(vv)}\\ \\mathrm{{m/s}}$。"
    ana = (f"解：（1）$U_{{AB}}=\\varphi_A-\\varphi_B={fmt(U2)}-{fmt(U1)}={fmt(dU)}\\ \\mathrm{{V}}$，"
           f"$W=qU_{{AB}}={fmt(q*1e6)}\\times 10^{{-6}}\\times{fmt(dU)}={sci(W)}\\ \\mathrm{{J}}$（正功，电势能减少）。"
           f"（2）由动能定理 $W=\\dfrac{{1}}{{2}}mv^2$，$v=\\sqrt{{\\dfrac{{2W}}{{m}}}}={fmt(vv)}\\ \\mathrm{{m/s}}$。"
           f"【得分点】（1）电势差正负、$W=qU$（3 分）；（2）动能定理（3 分）。【易错点】$U_{{AB}}$ 正负弄反；把电势高低与做功正负弄反。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "work_qu",
        "params": {"q": q, "U": dU}, "expect": W, "token": sci(W)}


NUMERIC = {
    "sc_work_qu": sc_work_qu, "sc_ep_qu": sc_ep_qu, "sc_u_ed": sc_u_ed,
    "sc_e_ud": sc_e_ud, "sc_cap_def": sc_cap_def, "sc_cap_plate": sc_cap_plate,
    "sc_accel_v": sc_accel_v, "sc_deflect_y": sc_deflect_y, "sc_phi_x": sc_phi_x,
    "f_work_qu": f_work_qu, "f_u_ed": f_u_ed, "f_cap_q": f_cap_q,
    "f_accel_v": f_accel_v, "f_deflect_y": f_deflect_y, "f_droplet_q": f_droplet_q,
    "p_accel_deflect": p_accel_deflect, "p_cap_delta_q": p_cap_delta_q,
    "p_plate_dynamic": p_plate_dynamic, "p_droplet": p_droplet,
    "p_screen": p_screen, "p_energy_work": p_energy_work,
}

# ================= (C) 概念单选：sc_concept_potential 新题项库 =================
# 每项：topic（用于题干换句式）、corr（正确表述）、dist（3 个错误表述）、note（解析要点）
SC_CONCEPT_ITEMS = [
    ("电势的标量性与正负", "电势是标量，有正负之分，电势的正负表示比零势能点高还是低",
     ["电势是矢量，有方向", "电势没有正负之分", "电势的正负表示电势的方向"],
     "电势只有大小、没有方向，正负是相对零势能点而言的。"),
    ("沿电场线电势的变化", "沿电场线方向电势逐渐降低",
     ["沿电场线方向电势逐渐升高", "沿电场线方向电势保持不变", "逆着电场线方向电势逐渐降低"],
     "电场线指向电势降低最快的方向。"),
    ("静电力做功与路径的关系", "静电力做功与路径无关，只与初、末位置的电势差有关",
     ["静电力做功与路径有关", "静电力做功只与初位置有关", "静电力做功与电荷运动的时间有关"],
     "静电力是保守力，做功只由初、末位置决定。"),
    ("静电力做功与电势能变化", "静电力做正功，电荷的电势能减少；做负功，电势能增加",
     ["静电力做正功，电势能增加", "静电力做功多少与电势能变化无关", "静电力做负功，电势能减少"],
     "静电力做功等于电势能的减少量。"),
    ("电势能的相对性", "电势能是相对的，其数值与零势能参考点的选取有关",
     ["电势能是绝对的，与参考点选取无关", "电势能是矢量，有方向", "同一电荷在不同位置的电势能一定相等"],
     "零势能点可以任意选取，电势能数值随之改变，但电势能的变化量不变。"),
    ("正、负电荷的电势能与电势", "正电荷在电势高处电势能大，负电荷在电势低处电势能大",
     ["正电荷在电势低处电势能大", "负电荷在电势高处电势能大", "电势能大小与电荷正负无关"],
     "由 $E_p=q\\varphi$，电荷正负不同，电势能随电势的变化趋势相反。"),
    ("等势面的特点", "等势面与电场线处处垂直，沿等势面移动电荷静电力不做功",
     ["等势面与电场线平行", "等势面可以相交", "沿等势面移动电荷静电力做正功"],
     "等势面上各点电势相等，移动电荷时电势差为零。"),
    ("电势差的定义与性质", "电势差是标量，有正负之分，其数值与零势能点选取无关",
     ["电势差是矢量", "电势差的数值随零势能点改变", "A、B 两点电势差等于 B、A 两点电势差"],
     "$U_{AB}=\\varphi_A-\\varphi_B=-U_{BA}$，与零势能点选取无关。"),
    ("电势与场强的关系", "场强为零处电势未必为零，电势为零处场强未必为零",
     ["电势为零处电场强度一定为零", "电场强度为零处电势一定为零", "场强越大的地方电势一定越高"],
     "电势与场强是两个概念，不能由一个量的大小推断另一个。"),
    ("公式 U=Ed 的适用条件", "公式 $U=Ed$ 只适用于匀强电场，$d$ 是沿场强方向的距离",
     ["$U=Ed$ 适用于任何电场", "$U=Ed$ 中的 $d$ 是任意两点间的距离", "非匀强电场中也可以直接用 $U=Ed$ 计算"],
     "非匀强电场中只能用 $U/d$ 定性比较场强大小。"),
    ("电容器的充电过程", "充电时电容器两极板分别带上等量异种电荷，充电过程电路中有短暂电流",
     ["充电时电容器电容增大", "充电时两极板带同种电荷", "充电过程电路中没有电流"],
     "充电结束时电流为零，两极板带等量异种电荷。"),
    ("电容的比值定义", "电容由电容器本身结构决定，与所带电荷量和两极板间电压无关",
     ["电容与所带电荷量成正比", "电容与两极板间电压成反比", "电容器的电容随所带电荷量增大而增大"],
     "$C=Q/U$ 是比值定义式，$C$ 由电容器本身决定。"),
    ("平行板电容器的决定式", "平行板电容器的电容与正对面积成正比，与板间距离成反比",
     ["电容与正对面积成反比", "电容与板间距离成正比", "电容与板间距离无关"],
     "决定式 $C=\\varepsilon_r S/4\\pi kd$，$S$ 越大、$d$ 越小，$C$ 越大。"),
    ("击穿电压与额定电压", "电容器的击穿电压是其能承受的最大电压，工作电压不得超过它",
     ["电容器的工作电压可以超过击穿电压", "额定电压就是击穿电压的两倍", "击穿电压与电容器所带电荷量有关"],
     "击穿电压由电容器本身结构决定，超过它电介质会被击穿。"),
    ("匀强电场的 φ-x 图像", "匀强电场的 $\\varphi$-$x$ 图像是一条倾斜直线，其斜率的绝对值等于场强大小",
     ["$\\varphi$-$x$ 图像的纵坐标表示场强", "匀强电场的 $\\varphi$-$x$ 图像是一条水平直线", "$\\varphi$-$x$ 图像斜率的正负表示电势的正负"],
     "$E=|\\Delta\\varphi/\\Delta x|$，即图像斜率的绝对值。"),
    ("点电荷周围的电势", "正点电荷周围电势为正，离电荷越远电势越低；负点电荷周围电势为负，离电荷越远电势越高",
     ["正点电荷周围电势为负", "点电荷周围各点电势都相等", "负点电荷周围离电荷越远电势越低"],
     "取无穷远处电势为零，$\\varphi=kQ/r$，正负由 $Q$ 的正负决定。"),
    ("带电粒子在电场中的加速", "带电粒子由静止经电场加速，获得的动能等于静电力做的功 $qU$",
     ["带电粒子经电场加速获得的动能与加速电压无关", "带电粒子加速后速度与比荷无关", "电场加速时重力做功一定不能忽略"],
     "由动能定理 $qU=\\frac{1}{2}mv^2$，速度由比荷与加速电压共同决定。"),
    ("带电粒子在偏转电场中的运动", "带电粒子垂直进入匀强电场做类平抛运动，水平方向匀速、竖直方向匀加速",
     ["带电粒子在偏转电场中做匀速直线运动", "带电粒子在偏转电场中做匀速圆周运动", "带电粒子偏转时水平方向做匀加速运动"],
     "垂直电场方向不受力，沿电场方向受恒定电场力。"),
    ("示波管的工作原理", "示波管中电子先经加速电场加速，再经偏转电场偏转，最后打在荧光屏上",
     ["示波管中电子只偏转不加速", "示波管中电子只加速不偏转", "示波管的荧光屏用来加速电子"],
     "加速电极提供初速度，偏转电极控制偏转，荧光屏显示亮点。"),
    ("电场中的功能关系", "只有电场力做功时，电荷的电势能与动能之和保持不变",
     ["电场力做功等于电势能的增加量", "电场力做功时电势能与动能之和一定增大", "电荷在电场中运动时机械能一定守恒"],
     "电势能属于电场能，不属于机械能；功能关系要分清做功的力。"),
    ("电容器储存的能量", "电容器储存的电场能随其带电荷量的增大而增大",
     ["电容器储存的能量与带电荷量无关", "电容器储存的能量随电压增大而减小", "电容器放电后仍储存同样多的能量"],
     "储存的能量 $W=Q^2/2C$，随 $Q$ 增大而增大。"),
    ("等量异种电荷连线的中垂线", "等量异种电荷连线中垂线上各点电势均为零",
     ["等量异种电荷连线中垂线上场强处处为零", "等量异种电荷连线中点电势最高", "等量异种电荷连线中垂线上电势不相等"],
     "中垂线上各点到两电荷距离相等，正负电荷电势叠加后为零。"),
    ("电势差与静电力做功的计算", "已知电荷量与初、末位置电势差，可用 $W=qU$ 求静电力做的功",
     ["静电力做功只能用 $W=Fs$ 计算", "电势差越大，静电力做的功一定越小", "电荷量越大，静电力做的功一定越小"],
     "$W=qU$ 中 $q$、$U$ 均带正负号运算。"),
    ("匀强电场的等势面", "匀强电场的等势面是与电场线垂直的一组等间距平行平面",
     ["匀强电场的等势面是同心球面", "匀强电场的等势面与电场线平行", "匀强电场中不存在等势面"],
     "匀强电场中电势沿场强方向均匀降低，等势面等间距。"),
]


def sc_concept_stem(topic, variant):
    if variant == 0:
        return f"关于{topic}，下列说法正确的是（ ）"
    if variant == 1:
        return f"下列关于{topic}的说法，正确的是（ ）"
    if variant == 2:
        return f"在静电场中，关于{topic}，下列说法中正确的是（ ）"
    return f"关于{topic}的描述，下列说法正确的是（ ）"


def gen_sc_concept(rng, used_combo):
    """从 24 项 × 4 种题干句式中取未用过的组合，生成一道新单选概念题。"""
    order = list(range(len(SC_CONCEPT_ITEMS)))
    rng.shuffle(order)
    for idx in order:
        topic, corr, dist, note = SC_CONCEPT_ITEMS[idx]
        variants = list(range(4))
        rng.shuffle(variants)
        for variant in variants:
            if (idx, variant) in used_combo:
                continue
            used_combo.add((idx, variant))
            stem = sc_concept_stem(topic, variant)
            opts, ans = mcq_options(rng, corr, list(dist))
            ana = (f"解：{corr}。{note}【得分点】概念表述完整准确。"
                   f"【易错点】电势与场强、电势能三者关系混淆；正负电荷分开讨论。")
            return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}
    raise ValueError("sc_concept_potential 组合已用完")

# ================= (C) 概念单选：sc_cap_dynamic 场景组合生成 =================
# 变化量取值：增大 / 减小 / 不变；W：接电源时 W∝C，断开电源时 W∝1/C
CAP_DYN_SCEN = [
    # (条件, 操作, {C, Q, U, E, W})
    ("始终与电源相连", "增大两极板间距离", {"C": "减小", "Q": "减小", "U": "不变", "E": "减小", "W": "减小"}),
    ("始终与电源相连", "减小两极板间距离", {"C": "增大", "Q": "增大", "U": "不变", "E": "增大", "W": "增大"}),
    ("始终与电源相连", "增大极板正对面积", {"C": "增大", "Q": "增大", "U": "不变", "E": "不变", "W": "增大"}),
    ("始终与电源相连", "减小极板正对面积", {"C": "减小", "Q": "减小", "U": "不变", "E": "不变", "W": "减小"}),
    ("始终与电源相连", "在两极板间插入电介质", {"C": "增大", "Q": "增大", "U": "不变", "E": "不变", "W": "增大"}),
    ("始终与电源相连", "抽出两极板间的电介质", {"C": "减小", "Q": "减小", "U": "不变", "E": "不变", "W": "减小"}),
    ("充电后断开电源", "增大两极板间距离", {"C": "减小", "Q": "不变", "U": "增大", "E": "不变", "W": "增大"}),
    ("充电后断开电源", "减小两极板间距离", {"C": "增大", "Q": "不变", "U": "减小", "E": "不变", "W": "减小"}),
    ("充电后断开电源", "增大极板正对面积", {"C": "增大", "Q": "不变", "U": "减小", "E": "减小", "W": "减小"}),
    ("充电后断开电源", "减小极板正对面积", {"C": "减小", "Q": "不变", "U": "增大", "E": "增大", "W": "增大"}),
    ("充电后断开电源", "在两极板间插入电介质", {"C": "增大", "Q": "不变", "U": "减小", "E": "减小", "W": "减小"}),
    ("充电后断开电源", "抽出两极板间的电介质", {"C": "减小", "Q": "不变", "U": "增大", "E": "增大", "W": "增大"}),
]
CAP_DYN_QNAME = {"C": "电容", "Q": "极板带电荷量", "U": "两极板间电压", "E": "板间场强", "W": "电容器储存的能量"}
CAP_DYN_FOCUS = [("C", "Q", "U"), ("C", "Q", "E"), ("C", "U", "E"), ("Q", "U", "W")]


def _flip(change):
    return {"增大": "减小", "减小": "增大", "不变": "增大"}[change]


def gen_sc_cap_dynamic(rng, used_combo):
    scen_idx = list(range(len(CAP_DYN_SCEN)))
    rng.shuffle(scen_idx)
    for si in scen_idx:
        cond, op, chg = CAP_DYN_SCEN[si]
        focuses = list(range(len(CAP_DYN_FOCUS)))
        rng.shuffle(focuses)
        for fi in focuses:
            focus = CAP_DYN_FOCUS[fi]
            variants = list(range(6))
            rng.shuffle(variants)
            for variant in variants:
                if (si, fi, variant) in used_combo:
                    continue
                used_combo.add((si, fi, variant))
                corr = "，".join(f"{CAP_DYN_QNAME[k]}{chg[k]}" for k in focus)
                dist = []
                for j, k in enumerate(focus):
                    wrong = dict(chg)
                    wrong[k] = _flip(chg[k])
                    dist.append("，".join(f"{CAP_DYN_QNAME[kk]}{wrong[kk]}" for kk in focus))
                if variant == 0:
                    stem = f"一平行板电容器{cond}，{op}，则下列说法正确的是（ ）"
                elif variant == 1:
                    stem = f"一平行板电容器{cond}，{op}后，下列说法正确的是（ ）"
                elif variant == 2:
                    stem = f"一平行板电容器{cond}，{op}。下列说法中正确的是（ ）"
                elif variant == 3:
                    qnames = "、".join(CAP_DYN_QNAME[k] for k in focus)
                    stem = f"一平行板电容器{cond}，{op}，关于{qnames}的变化，下列说法正确的是（ ）"
                elif variant == 4:
                    stem = f"一平行板电容器{cond}，{op}，下列说法正确的是（ ）"
                else:
                    stem = f"一平行板电容器{cond}，{op}时，下列说法正确的是（ ）"
                opts, ans = mcq_options(rng, corr, dist)
                ana = (f"解：{corr}。【得分点】先定 $U$ 不变还是 $Q$ 不变，再用 $C=\\varepsilon S/4\\pi kd$、$Q=CU$、$E=U/d$ 推演。"
                       f"【易错点】不断开电源却按 $Q$ 不变分析，或反之。")
                return stem, ans, ana, opts, svg_plates(), {"kind": "fixed", "token": corr[:12]}
    raise ValueError("sc_cap_dynamic 组合已用完")

# ================= (C) 概念多选：四主题陈述库 =================
# 每子主题 ≥2 条正确陈述、≥2 条错误陈述；每题取 2 个子主题，各取 1 正 1 误。
MC_BANKS = {
    "mc_potential": {
        "tail": "电势与场强是两个概念：场强大处电势未必高，电势为零处场强未必为零。【得分点】电势、电势能、电势差三者关系。【易错点】正负电荷分开讨论。",
        "figure": None,
        "topics": {
            "沿电场线电势变化": {
                "correct": ["沿电场线方向电势逐渐降低", "逆着电场线方向电势逐渐升高"],
                "wrong": ["沿电场线方向电势逐渐升高", "沿电场线方向电势保持不变"]},
            "电势的标量性": {
                "correct": ["电势是标量，有正负之分", "电势的正负表示比零势能点高还是低"],
                "wrong": ["电势是矢量，有方向", "电势没有正负之分"]},
            "静电力做功": {
                "correct": ["静电力做功与路径无关", "静电力做正功，电势能减少", "静电力做功等于电势能的减少量"],
                "wrong": ["静电力做功与路径有关", "静电力做正功，电势能增加"]},
            "正、负电荷的电势能": {
                "correct": ["正电荷在电势高处电势能大", "负电荷在电势低处电势能大"],
                "wrong": ["正电荷在电势低处电势能大", "负电荷在电势高处电势能大", "电势能大小与电荷正负无关"]},
            "电势能的相对性": {
                "correct": ["电势能是相对的，其数值与零势能参考点的选取有关", "电势能为零的参考点可以任意选取"],
                "wrong": ["电势能是绝对的，与参考点选取无关", "电势能是矢量，有方向"]},
            "电势差": {
                "correct": ["电势差的数值与零势能点选取无关", "电势差 $U_{AB}=\\varphi_A-\\varphi_B$", "电势差有正负之分"],
                "wrong": ["电势差是矢量", "电势差的数值随零势能点改变", "A、B 两点电势差等于 B、A 两点电势差"]},
            "等势面": {
                "correct": ["等势面与电场线处处垂直", "沿等势面移动电荷静电力不做功", "等势面一定不会相交"],
                "wrong": ["等势面与电场线平行", "等势面可以相交", "电场线越密处等势面越稀疏"]},
            "公式 U=Ed": {
                "correct": ["匀强电场中 $U=Ed$，$d$ 是沿场强方向的距离", "场强单位 $\\mathrm{V/m}$ 与 $\\mathrm{N/C}$ 等价"],
                "wrong": ["$U=Ed$ 适用于任何电场", "$U=Ed$ 中的 $d$ 是任意两点间的距离"]},
            "场强与电势的关系": {
                "correct": ["场强为零处电势未必为零", "电势为零处场强未必为零"],
                "wrong": ["场强越大的地方电势一定越高", "电势越高的地方场强一定越大", "电势为零处场强一定为零", "场强为零处电势一定为零"]},
        },
    },
    "mc_capacitor": {
        "tail": "先定 $U$ 不变还是 $Q$ 不变，再用决定式与定义式推演。【得分点】比值定义法、决定式、两类动态。【易错点】把 $C$ 当成由 $Q$、$U$ 决定。",
        "figure": "plates",
        "topics": {
            "电容的定义": {
                "correct": ["电容是描述电容器容纳电荷本领的物理量", "电容由电容器本身结构决定，与 $Q$、$U$ 无关"],
                "wrong": ["电容与所带电荷量成正比", "电容与两极板间电压成反比"]},
            "平行板电容器的决定式": {
                "correct": ["平行板电容器电容与正对面积成正比", "平行板电容器电容与板间距离成反比"],
                "wrong": ["电容与正对面积成反比", "电容与板间距离成正比"]},
            "电容器的充电与放电": {
                "correct": ["电容器充电后两极板带等量异种电荷", "充电时电路中有短暂电流，充电结束后电流为零"],
                "wrong": ["电容器充电后两极板带同种电荷", "电容器充电过程没有电流"]},
            "电容器的两类动态变化": {
                "correct": ["始终接电源时电容器两极板间电压不变", "充电后断开电源时电容器带电荷量不变"],
                "wrong": ["始终接电源时带电荷量不变", "充电后断开电源时电压不变"]},
            "电介质的作用": {
                "correct": ["插入电介质可增大电容", "电介质的相对介电常数越大，电容器的电容越大"],
                "wrong": ["插入电介质会减小电容", "抽出电介质会增大电容"]},
            "击穿电压与额定电压": {
                "correct": ["电容器的击穿电压是其能承受的最大电压", "电容器的额定电压是其长期工作时所能承受的电压"],
                "wrong": ["电容器的工作电压可以超过击穿电压", "击穿电压与电容器所带电荷量有关"]},
            "电容器储存的能量与单位": {
                "correct": ["电容器储存的电场能随电荷量增大而增大", "电容的单位法拉，$1\\ \\mathrm{F}=10^6\\mu\\mathrm{F}$"],
                "wrong": ["电容器储存的能量与电荷量无关", "电容的单位是库仑"]},
        },
    },
    "mc_deflect": {
        "tail": "类平抛分解是偏转题的通用方法。【得分点】类平抛、偏转公式、临界条件。【易错点】把 $y$ 与 $L$ 当成正比；漏掉速度反向延长线过中点。",
        "figure": "plates_particle",
        "topics": {
            "带电粒子在偏转电场中的运动性质": {
                "correct": ["带电粒子在偏转电场中做类平抛运动", "带电粒子在偏转电场中水平方向做匀速直线运动"],
                "wrong": ["带电粒子在偏转电场中做匀速直线运动", "带电粒子在偏转电场中做匀速圆周运动"]},
            "偏转位移": {
                "correct": ["偏转位移 $y$ 与偏转电压 $U$ 成正比", "偏转位移 $y$ 与极板长度平方成正比"],
                "wrong": ["偏转位移与初速度成正比", "偏转位移与极板长度成正比"]},
            "偏转角": {
                "correct": ["偏转角正切 $\\tan\\theta$ 与 $U$ 成正比", "偏转角正切 $\\tan\\theta$ 与初速度平方成反比"],
                "wrong": ["偏转角与 $U$ 成反比", "偏转角与初速度成正比"]},
            "速度反向延长线": {
                "correct": ["速度反向延长线过水平位移中点", "粒子穿出电场后做匀速直线运动"],
                "wrong": ["速度反向延长线过极板末端", "粒子穿出电场后做匀加速直线运动"]},
            "同一加速电场中的偏转": {
                "correct": ["经同一电场加速后，不同比荷粒子偏转量相同", "经同一电场加速的粒子偏转量只与加速电压、偏转电压有关"],
                "wrong": ["经同一电场加速后偏转量与比荷有关", "经同一电场加速后偏转量与粒子质量有关"]},
            "偏转的临界条件": {
                "correct": ["粒子恰好穿出电场是偏转问题的临界条件之一", "粒子恰好不打在极板上时偏转位移等于板间距的一半"],
                "wrong": ["粒子打在极板上仍算穿出", "粒子恰好穿出时偏转位移等于板间距"]},
            "示波管": {
                "correct": ["示波管中电子先加速后偏转", "示波管的偏转电极用来控制电子束的偏转"],
                "wrong": ["示波管中电子只偏转不加速", "示波管中电子只加速不偏转"]},
        },
    },
    "mc_energy": {
        "tail": "功能关系是电场综合题的通用工具。【得分点】电场力做功、能量守恒、动能定理。【易错点】把电势能变化方向弄反。",
        "figure": None,
        "topics": {
            "电场力做功与电势能": {
                "correct": ["电场力做功等于电势能的减少量", "电场力做功可用 $W=qU$ 计算"],
                "wrong": ["电场力做功等于电势能的增加量", "电场力做功只能用 $W=Fs$ 计算"]},
            "电场中的动能定理": {
                "correct": ["带电粒子在电场中运动时，动能定理仍然适用", "合外力做功等于粒子动能的变化量"],
                "wrong": ["电场中动能定理不适用", "合外力做功等于电势能的变化量"]},
            "油滴平衡与密立根实验": {
                "correct": ["密立根实验通过油滴平衡测出元电荷", "带电液滴在板间平衡时 $qE=mg$"],
                "wrong": ["密立根实验测出了电子质量", "带电液滴平衡时 $qE$ 与 $mg$ 方向相同"]},
            "电场中的功能关系": {
                "correct": ["只有电场力做功时，电势能与动能之和守恒", "重力与电场力做功都与路径无关"],
                "wrong": ["电场力做功与路径有关", "电场力做功时机械能一定守恒"]},
            "交变电场与粒子轨迹": {
                "correct": ["交变电场中带电粒子的运动与电场变化周期有关", "带电粒子在电场中的轨迹由受力与初速度共同决定"],
                "wrong": ["交变电场中粒子运动与周期无关", "带电粒子轨迹只由电场线决定"]},
            "等量电荷的电势与场强": {
                "correct": ["等量异种电荷连线中垂线上电势为零", "等量同种电荷连线中点场强为零"],
                "wrong": ["等量异种电荷连线中点场强为零", "等量同种电荷连线中点电势为零"]},
            "带电粒子运动的综合应用": {
                "correct": ["带电粒子在电场中加速获得的动能等于静电力做的功", "电容器两极板间带电粒子的运动可用牛顿运动定律与动能定理分析"],
                "wrong": ["带电粒子加速获得的动能与加速电压无关", "电场中带电粒子的运动不能用牛顿运动定律分析"]},
        },
    },
}


def gen_mc(rng, theme, used_combo):
    """多选概念题：取 2 个子主题 × 1 正 1 误 × 3 种题干句式，组合未用过者。"""
    bank = MC_BANKS[theme]
    topics = list(bank["topics"].keys())
    pairs = [(i, j) for i in range(len(topics)) for j in range(i + 1, len(topics))]
    rng.shuffle(pairs)
    for (i, j) in pairs:
        t1, t2 = topics[i], topics[j]
        c1s = bank["topics"][t1]["correct"]
        c2s = bank["topics"][t2]["correct"]
        w1s = bank["topics"][t1]["wrong"]
        w2s = bank["topics"][t2]["wrong"]
        ci1 = list(range(len(c1s))); rng.shuffle(ci1)
        ci2 = list(range(len(c2s))); rng.shuffle(ci2)
        wi1 = list(range(len(w1s))); rng.shuffle(wi1)
        wi2 = list(range(len(w2s))); rng.shuffle(wi2)
        for a in ci1:
            for b in ci2:
                for c in wi1:
                    for d in wi2:
                        variants = list(range(3)); rng.shuffle(variants)
                        for variant in variants:
                            key = (i, j, a, b, c, d, variant)
                            if key in used_combo:
                                continue
                            used_combo.add(key)
                            corrects = [c1s[a], c2s[b]]
                            wrongs = [w1s[c], w2s[d]]
                            if variant == 0:
                                stem = f"关于{t1}与{t2}，下列说法正确的有（ ）"
                            elif variant == 1:
                                stem = f"下列关于{t1}与{t2}的说法，正确的有（ ）"
                            else:
                                stem = f"关于{t1}、{t2}的说法，下列说法中正确的有（ ）"
                            opts, ans = multi_options(rng, corrects, wrongs)
                            ana = "解：" + "；".join(corrects) + "。" + bank["tail"]
                            fig = None
                            if bank["figure"] == "plates":
                                fig = svg_plates()
                            elif bank["figure"] == "plates_particle":
                                fig = svg_plates(with_particle=True)
                            return stem, ans, ana, opts, fig, {"kind": "fixed", "token": corrects[0][:10]}
    raise ValueError(f"{theme} 组合已用完")


CONCEPT_GEN = {
    "sc_concept_potential": lambda rng, uc: gen_sc_concept(rng, uc),
    "sc_cap_dynamic": lambda rng, uc: gen_sc_cap_dynamic(rng, uc),
    "mc_potential": lambda rng, uc: gen_mc(rng, "mc_potential", uc),
    "mc_capacitor": lambda rng, uc: gen_mc(rng, "mc_capacitor", uc),
    "mc_deflect": lambda rng, uc: gen_mc(rng, "mc_deflect", uc),
    "mc_energy": lambda rng, uc: gen_mc(rng, "mc_energy", uc),
}
# ================= 主驱动 =================
def validate(qid, orig, stem, ans, ana, opts, fig, check, used):
    errs = []
    if exact(stem) in used:
        errs.append("题干重复")
    if (fig is not None) != bool(orig.get("figure")):
        errs.append("有图与否与原题不符")
    qtype = orig["type"]
    if qtype in ("单选", "多选"):
        if not opts or len(opts) != 4:
            errs.append("选项数异常")
        else:
            txts = [o[3:].strip() for o in opts]
            if len(set(txts)) != 4:
                errs.append("选项重复")
            for o in opts:
                if o.count("$") % 2:
                    errs.append("选项 LaTeX $ 不平衡")
        if qtype == "单选" and ans not in "ABCD":
            errs.append("单选答案异常")
        if qtype == "多选" and sorted(ans) not in (["A", "B"], ["A", "C"], ["A", "D"],
                                                   ["B", "C"], ["B", "D"], ["C", "D"]):
            errs.append("多选答案异常")
    for field in [stem, ans, ana] + (opts or []):
        for bad in FORBIDDEN:
            if bad in field:
                errs.append(f"禁词 {bad}")
        if "×" in field:
            errs.append("含 × 号")
    for field in (stem, ans, ana):
        if field.count("$") % 2:
            errs.append("LaTeX $ 不平衡")
    if fig:
        try:
            ET.fromstring(fig)
        except Exception as e:
            errs.append(f"SVG 解析失败 {e}")
    kind = check.get("kind")
    if kind == "formula":
        try:
            got = FORMULAS[check["formula"]](check["params"])
            if not close(got, check["expect"]):
                errs.append(f"数值复算不过：算得 {got}，期望 {check['expect']}")
        except Exception as e:
            errs.append(f"复算异常 {e}")
    elif kind == "fixed":
        pass
    else:
        errs.append(f"未知校验 kind: {kind}")
    tok = check.get("token")
    if tok and norm(tok) not in norm(ans + ana):
        errs.append(f"token 未命中：{tok}")
    return errs


def main():
    pack = json.load(open(CH10, encoding="utf-8"))
    by_id = {q["id"]: q for q in pack}
    dedup = json.load(open(DEDUP, encoding="utf-8"))
    reps = dedup["replacements"]
    keeper = json.load(open(KEEPER, encoding="utf-8"))
    used = {exact(s) for s in keeper["stems"]}
    for fn in ["phys-bx3-ch9.json", "phys-bx3-ch11.json", "phys-bx3-ch12.json",
               "phys-bx3-ch13.json", "phys-bx3-cross.json"]:
        for q in json.load(open(os.path.join(PKG, fn), encoding="utf-8")):
            used.add(exact(q["stem"]))
    if os.path.exists(VB):
        for q in json.load(open(VB, encoding="utf-8")):
            used.add(exact(q["stem"]))
    for q in pack:
        used.add(exact(q["stem"]))
    print(f"判重基线：keeper {len(keeper['stems'])} 条 + 其余五章 + 旧向量库 + 本章现行题干，"
          f"去重后 used 集合共 {len(used)} 条")

    # 读出现行 CHECKS（保持原顺序，只替换被改条目）
    vsrc = open(VERIFY, encoding="utf-8").read()
    m = re.search(r"CHECKS = (\{.*?\n\})\nEXPECT_TOTAL", vsrc, re.S)
    assert m, "未找到 CHECKS 块"
    checks = json.loads(m.group(1))
    assert len(checks) == 1512, f"CHECKS 条数异常：{len(checks)}"

    used_combo = {t: set() for t in CONCEPT_GEN}
    new_questions = {}
    new_checks = {}
    counts = {"A": 0, "C": 0}
    per_template = {}
    failures = []
    for rep in reps:
        qid = rep["qid"]
        orig = by_id[qid]
        assert orig["stem"] == rep["old_stem"], f"{qid} 原题干与清单不符"
        assert orig["type"] == rep["type"], f"{qid} 题型与清单不符"
        assert orig["difficulty"] == rep["difficulty"], f"{qid} 难度与清单不符"
        assert bool(orig.get("figure")) == rep["has_figure"], f"{qid} 有图与清单不符"
        letter = qid.split("-")[3]
        v = "ABC".index(letter)
        template = rep["template"]
        method = "A" if template in NUMERIC else "C"
        done = None
        last_errs = []
        for attempt in range(200):
            rng = random.Random(zlib.crc32(f"dedup-ch10-{qid}-{attempt}".encode()))
            try:
                if method == "A":
                    stem, ans, ana, opts, fig, check = NUMERIC[template](rng, v)
                else:
                    stem, ans, ana, opts, fig, check = CONCEPT_GEN[template](rng, used_combo[template])
            except Exception as e:
                last_errs = [f"生成异常 {type(e).__name__}: {e}"]
                continue
            last_errs = validate(qid, orig, stem, ans, ana, opts, fig, check, used)
            if not last_errs:
                done = (stem, ans, ana, opts, fig, check)
                break
        if done is None:
            failures.append((qid, template, last_errs))
            continue
        stem, ans, ana, opts, fig, check = done
        used.add(exact(stem))
        q = {
            "id": orig["id"],
            "subject": orig["subject"],
            "chapter": orig["chapter"],
            "set": orig["set"],
            "setTitle": orig["setTitle"],
            "type": orig["type"],
            "stem": stem,
            "answer": ans,
            "analysis": ana,
            "source": orig["source"],
            "difficulty": orig["difficulty"],
        }
        if opts is not None:
            q["options"] = opts
        if fig:
            q["figure"] = fig
        new_questions[qid] = q
        new_checks[qid] = check
        counts[method] += 1
        per_template[template] = per_template.get(template, 0) + 1

    print(f"生成完成：A={counts['A']}，C={counts['C']}，失败 {len(failures)}")
    for t, n in sorted(per_template.items()):
        print(f"  {t}: {n}")
    if failures:
        for qid, template, errs in failures:
            print(f"  失败 {qid} ({template}): {errs}")
        print("存在失败题，未写回任何文件。")
        sys.exit(1)

    # 写回包文件（保持原顺序，只替换被改条目）
    out = [new_questions.get(q["id"], q) for q in pack]
    assert len(out) == 1512
    with open(CH10, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    # 更新 CHECKS（只替换被改条目，其余条目原样保留）
    for qid, ck in new_checks.items():
        checks[qid] = ck
    new_block = "CHECKS = " + json.dumps(checks, ensure_ascii=False, indent=1)
    new_src = vsrc[:m.start()] + new_block + vsrc[m.end(1):]
    with open(VERIFY, "w", encoding="utf-8") as f:
        f.write(new_src)

    # 去重自查
    stems = [exact(q["stem"]) for q in out]
    distinct = len(set(stems))
    print(f"本章去重自查：总数 {len(out)}，不同题干 {distinct}，仍重复 {len(out) - distinct}")
    from collections import Counter
    dup = {s: n for s, n in Counter(stems).items() if n > 1}
    for s, n in dup.items():
        ids = [q["id"] for q in out if exact(q["stem"]) == s]
        print(f"  例外：{n} 次 {ids} | {s[:80]}")
    # 与全库其他题干比对
    rest = set()
    for fn in ["phys-bx3-ch9.json", "phys-bx3-ch11.json", "phys-bx3-ch12.json",
               "phys-bx3-ch13.json", "phys-bx3-cross.json"]:
        for q in json.load(open(os.path.join(PKG, fn), encoding="utf-8")):
            rest.add(exact(q["stem"]))
    cross = [q["id"] for q in out if exact(q["stem"]) in rest]
    print(f"与其它五章题干重叠：{len(cross)} 道 {cross[:10]}")
    # 同一考点 3 套内完全相同题目（题干+选项+答案）
    seen = set()
    full_dup = 0
    for q in out:
        cp_key = "-".join(q["id"].split("-")[:3])
        k = cp_key + "|" + exact(q["stem"]) + "|" + "|".join(sorted(q.get("options") or [])) + "|" + exact(q["answer"])
        if k in seen:
            full_dup += 1
        seen.add(k)
    print(f"同一考点 3 套内完全相同题目：{full_dup} 道")
    # 禁词复核（题干/选项/答案/解析）
    bad_hits = []
    for q in out:
        for field in [q["stem"], q["answer"], q["analysis"]] + (q.get("options") or []):
            for bad in FORBIDDEN:
                if bad in field:
                    bad_hits.append((q["id"], bad))
            if "×" in field:
                bad_hits.append((q["id"], "×"))
    print(f"禁词命中：{len(bad_hits)} 处 {bad_hits[:10]}")
    print("写回完成：packages/phys-bx3-ch10.json、packages/verify_phys-bx3-ch10.py")


if __name__ == "__main__":
    main()
