# -*- coding: utf-8 -*-
"""生成物理必修三向量题库·第十章：63考点 x 3套 x 8道 = 1512道。
数值答案生成时算出并登记 CHECKS；校验脚本独立重算。只写新文件，不改现有文件，不跑 git。
"""
import json, math, os, random, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (K, E0, E_CHARGE, fmt, sci, mcq_options, multi_options,
                         qdict, chap_str, svg_plot, svg_circuit, svg_plates,
                         VERIFY_TEMPLATE, FORBIDDEN, rephrase)

OUT = os.path.dirname(os.path.abspath(__file__))
CHECKS = {}
QUESTIONS = []
CHAPTER = "第十章 静电场中的能量"
PKG_NAME = "phys-bx3-ch10"
TITLE = "物理必修三向量题库·第十章 静电场中的能量"

CPS = [c for c in json.load(open(os.path.join(OUT, "phys_bx3_checkpoints.json"), encoding="utf-8"))
       if c["chapter"] == CHAPTER]


def seed(cp, letter, slot):
    return random.Random(zlib.crc32(f"PHY-BX3-{cp:03d}-{letter}-{slot}".encode()))


def reg(qid, check):
    CHECKS[qid] = check


def svg_phi_x(phi0=10, phi1=2, xmax=5, w=520, h=360):
    """匀强电场 φ-x 图像：φ 随 x 线性减小。"""
    xs = [0, xmax]
    ys = [phi0, phi1]
    return svg_plot([{"xs": xs, "ys": ys, "color": "#2563eb", "width": 2.5, "label": "φ-x",
                      "label_at": (xmax * 0.7, phi0 - (phi0 - phi1) * 0.7)}],
                    (0, xmax), (0, phi0 * 1.15),
                    xticks=list(range(0, xmax + 1)), yticks=[t for t in (0, 2, 4, 6, 8, 10) if t < phi0 * 1.15],
                    marks=[(0, phi0, "φA", 8, -8), (xmax, phi1, "φB", -30, 18)],
                    xlabel="x/m", ylabel="φ/V", note="匀强电场中电势沿场强方向线性降低")


def svg_cap_circuit(U=10, w=520, h=300):
    return svg_circuit([("left", 0.5, "battery", f"E={U}V"),
                        ("top", 0.5, "capacitor", "C"),
                        ("right", 0.5, "switch", "S")],
                       w=w, h=h, caption="电容器充电电路")

# ================= 单选模板 =================
def sc_work_qu(rng, cp, v):
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]) * 1e-6
    U = rng.choice([10, 20, 25, 50, 100, 200])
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
        "params": {"q": q, "U": U}, "expect": W, "token": sci(W)}, ("基础", "基础")


def sc_ep_qu(rng, cp, v):
    q = rng.choice([1, 2, 3, 4, 5, -2, -3, -4]) * 1e-6
    phi = rng.choice([5, 10, 20, 25, 50])
    Ep = q * phi
    stem = (f"电场中某点电势为 ${fmt(phi)}\\ \\mathrm{{V}}$，一电荷量为 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$ 的电荷在该点的电势能为（ ）")
    corr = f"${sci(Ep)}\\ \\mathrm{{J}}$"
    dist = [f"${sci(-Ep)}\\ \\mathrm{{J}}$", f"${sci(Ep*2)}\\ \\mathrm{{J}}$", f"${sci(Ep/2)}\\ \\mathrm{{J}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $E_p=q\\varphi={fmt(q*1e6)}\\times 10^{{-6}}\\times{fmt(phi)}={sci(Ep)}\\ \\mathrm{{J}}$。"
           f"【得分点】$E_p=q\\varphi$、电荷正负代入。【易错点】负电荷电势能符号算错；电势与电势能混淆。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "ep_qu",
        "params": {"q": q, "phi": phi}, "expect": Ep, "token": sci(Ep)}, ("基础", "基础")


def sc_u_ed(rng, cp, v):
    E = rng.choice([100, 200, 250, 400, 500, 1000])
    d = rng.choice([0.02, 0.04, 0.05, 0.1, 0.2])
    U = E * d
    stem = (f"一匀强电场的电场强度为 ${fmt(E)}\\ \\mathrm{{V/m}}$，沿电场线方向两点相距 ${fmt(d*100)}\\ \\mathrm{{cm}}$，"
            f"则这两点间的电势差为（ ）")
    corr = f"${fmt(U)}\\ \\mathrm{{V}}$"
    dist = [f"${fmt(U*2)}\\ \\mathrm{{V}}$", f"${fmt(U/2)}\\ \\mathrm{{V}}$", f"${fmt(U*10)}\\ \\mathrm{{V}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $U=Ed={fmt(E)}\\times{fmt(d)}={fmt(U)}\\ \\mathrm{{V}}$。"
           f"【得分点】$U=Ed$、$d$ 是沿场强方向的距离。【易错点】$\\mathrm{{cm}}$ 未换算成 $\\mathrm{{m}}$；把非沿场强方向距离代入。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "u_ed",
        "params": {"E": E, "d": d}, "expect": U, "token": fmt(U)}, ("基础", "基础")


def sc_e_ud(rng, cp, v):
    U = rng.choice([10, 20, 40, 50, 100])
    d = rng.choice([0.01, 0.02, 0.05, 0.1])
    E = U / d
    stem = (f"平行板电容器两极板间电压为 ${fmt(U)}\\ \\mathrm{{V}}$，板间距离为 ${fmt(d*100)}\\ \\mathrm{{cm}}$，"
            f"则两极板间的电场强度大小为（ ）")
    corr = f"${fmt(E)}\\ \\mathrm{{V/m}}$"
    dist = [f"${fmt(E*2)}\\ \\mathrm{{V/m}}$", f"${fmt(E/2)}\\ \\mathrm{{V/m}}$", f"${fmt(E*10)}\\ \\mathrm{{V/m}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $E=\\dfrac{{U}}{{d}}=\\dfrac{{{fmt(U)}}}{{{fmt(d)}}}={fmt(E)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】$E=U/d$、单位换算。【易错点】$\\mathrm{{cm}}$ 未换算；$E$ 与 $U$ 成正比误读。")
    return stem, ans, ana, opts, svg_plates(), {"kind": "formula", "formula": "e_ud",
        "params": {"U": U, "d": d}, "expect": E, "token": fmt(E)}, ("基础", "基础")


def sc_cap_def(rng, cp, v):
    Q = rng.choice([10, 20, 25, 40, 50, 100]) * 1e-6
    U = rng.choice([5, 10, 20, 25, 50])
    C = Q / U
    stem = (f"一电容器所带电荷量为 ${fmt(Q*1e6)}\\mu\\mathrm{{C}}$，两极板间电压为 ${fmt(U)}\\ \\mathrm{{V}}$，"
            f"则该电容器的电容为（ ）")
    corr = f"${fmt(C*1e6)}\\mu\\mathrm{{F}}$"
    dist = [f"${fmt(C*1e6*2)}\\mu\\mathrm{{F}}$", f"${fmt(C*1e6/2)}\\mu\\mathrm{{F}}$", f"${fmt(C*1e6*10)}\\mu\\mathrm{{F}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $C=\\dfrac{{Q}}{{U}}=\\dfrac{{{fmt(Q*1e6)}\\times 10^{{-6}}}}{{{fmt(U)}}}={fmt(C*1e6)}\\times 10^{{-6}}\\ \\mathrm{{F}}={fmt(C*1e6)}\\mu\\mathrm{{F}}$。"
           f"【得分点】比值定义式、单位换算。【易错点】误认为 $C$ 与 $Q$ 成正比、与 $U$ 成反比。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "cap_def",
        "params": {"Q": Q, "U": U}, "expect": C, "token": fmt(C * 1e6)}, ("基础", "基础")


def sc_cap_plate(rng, cp, v):
    S = rng.choice([50, 100, 200, 400]) * 1e-4
    d = rng.choice([0.5, 1, 2, 4]) * 1e-3
    C = E0 * S / d
    stem = (f"一平行板电容器极板正对面积为 ${fmt(S*1e4)}\\ \\mathrm{{cm^2}}$，板间距离为 ${fmt(d*1e3)}\\ \\mathrm{{mm}}$，"
            f"极板间为空气，则该电容器的电容约为（ ）（$\\varepsilon_0=8.85\\times 10^{{-12}}\\ \\mathrm{{F/m}}$）")
    corr = f"${fmt(C*1e12)}\\ \\mathrm{{pF}}$"
    dist = [f"${fmt(C*1e12*2)}\\ \\mathrm{{pF}}$", f"${fmt(C*1e12/2)}\\ \\mathrm{{pF}}$", f"${fmt(C*1e12*10)}\\ \\mathrm{{pF}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $C=\\dfrac{{\\varepsilon_0 S}}{{d}}=\\dfrac{{8.85\\times 10^{{-12}}\\times{fmt(S*1e4)}\\times 10^{{-4}}}}{{{fmt(d*1e3)}\\times 10^{{-3}}}}={fmt(C*1e12)}\\times 10^{{-12}}\\ \\mathrm{{F}}={fmt(C*1e12)}\\ \\mathrm{{pF}}$。"
           f"【得分点】决定式、面积与距离单位换算。【易错点】$\\mathrm{{cm^2}}$、$\\mathrm{{mm}}$ 未换算。")
    return stem, ans, ana, opts, svg_plates(), {"kind": "formula", "formula": "cap_plate",
        "params": {"epsr": 1, "S": S, "d": d}, "expect": C, "token": fmt(C * 1e12)}, ("中档", "基础")


def sc_accel_v(rng, cp, v):
    q = rng.choice([1, 2, 4, 5]) * 1e-6
    m = rng.choice([1, 2, 4, 5]) * 1e-3
    U = rng.choice([50, 100, 200, 400])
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
        "params": {"q": q, "U": U, "m": m}, "expect": vv, "token": fmt(vv)}, ("基础", "基础")


def sc_deflect_y(rng, cp, v):
    for _ in range(100):
        q = rng.choice([1, 2, 4]) * 1e-6
        m = rng.choice([1, 2, 4]) * 1e-3
        U = rng.choice([20, 50, 100])
        L = rng.choice([0.1, 0.2])
        d = rng.choice([0.01, 0.02])
        v0 = rng.choice([10, 20])
        y = q * U * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2:
            break
    stem = (f"一带电粒子电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，以初速度 $v_0={fmt(v0)}\\ \\mathrm{{m/s}}$ 垂直进入偏转电场，"
            f"偏转电压 ${fmt(U)}\\ \\mathrm{{V}}$、极板长 ${fmt(L)}\\ \\mathrm{{m}}$、板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$，"
            f"则粒子穿出电场时沿电场方向的偏转位移大小为（ ）")
    corr = f"${fmt(y*1e3)}\\ \\mathrm{{mm}}$"
    dist = [f"${fmt(y*1e3*2)}\\ \\mathrm{{mm}}$", f"${fmt(y*1e3/2)}\\ \\mathrm{{mm}}$", f"${fmt(y*1e3*4)}\\ \\mathrm{{mm}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $y=\\dfrac{{qUL^2}}{{2mdv_0^2}}={fmt(y*1e3)}\\times 10^{{-3}}\\ \\mathrm{{m}}={fmt(y*1e3)}\\ \\mathrm{{mm}}$。"
           f"【得分点】类平抛分解、偏转位移公式。【易错点】$L^2$ 写成 $L$，或 $v_0^2$ 漏平方。")
    return stem, ans, ana, opts, svg_plates(with_particle=True), {"kind": "formula", "formula": "deflect_y",
        "params": {"q": q, "U": U, "L": L, "m": m, "d": d, "v0": v0}, "expect": y, "token": fmt(y * 1e3)}, ("中档", "中档")


def sc_concept_potential(rng, cp, v):
    pools = [
        ("关于电势，下列说法正确的是（ ）",
         "沿电场线方向电势逐渐降低，电势是标量，有正负之分",
         ["电势为零处电场强度一定为零", "电场强度为零处电势一定为零", "电势越高，电荷在该处的电势能越大"]),
        ("关于静电力做功，下列说法正确的是（ ）",
         "静电力做功与路径无关，只与初、末位置的电势差有关",
         ["静电力做功与路径有关", "静电力做正功，电势能一定增加", "静电力做功只与电荷量有关"]),
        ("关于电势能，下列说法正确的是（ ）",
         "电势能是相对的，其数值与零势能参考点的选取有关",
         ["电势能是矢量，有方向", "正电荷在电势高处电势能一定大，负电荷也是", "电势能为零处电场强度一定为零"]),
        ("关于等势面，下列说法正确的是（ ）",
         "等势面与电场线处处垂直，沿等势面移动电荷静电力不做功",
         ["等势面与电场线平行", "等势面可以相交", "电场线越密处等势面越稀疏"]),
        ("关于电势差，下列说法正确的是（ ）",
         "电势差是标量，有正负之分，其数值与零势能点选取无关",
         ["电势差是矢量", "电势差的数值随零势能点改变", "A、B 两点电势差等于 B、A 两点电势差"]),
        ("关于电容器充电与放电，下列说法正确的是（ ）",
         "充电时电容器两极板分别带上等量异种电荷，放电时电荷中和、电流反向",
         ["充电时电容器电容增大", "放电时电容器两极板电荷量不变", "充电过程没有电流"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】概念表述完整准确。【易错点】电势与场强、电势能三者关系混淆；正负电荷分开讨论。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_cap_dynamic(rng, cp, v):
    pools = [
        ("一平行板电容器始终与电源相连，增大两极板间距离，则下列说法正确的是（ ）",
         "电容减小，极板带电荷量减小，板间场强减小",
         ["电容增大，带电荷量增大", "电容不变，带电荷量不变", "板间场强增大"]),
        ("一平行板电容器充电后断开电源，增大两极板间距离，则下列说法正确的是（ ）",
         "电容减小，两极板间电压增大，板间场强不变",
         ["电容增大，电压减小", "板间场强增大", "极板带电荷量增大"]),
        ("一平行板电容器始终与电源相连，在两极板间插入电介质，则下列说法正确的是（ ）",
         "电容增大，极板带电荷量增大，板间场强不变",
         ["电容减小，带电荷量减小", "板间场强增大", "极板间电压增大"]),
        ("一平行板电容器充电后断开电源，在两极板间插入电介质，则下列说法正确的是（ ）",
         "电容增大，两极板间电压减小，板间场强减小",
         ["电容减小，电压增大", "板间场强不变", "极板带电荷量增大"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】先定 $U$ 不变还是 $Q$ 不变，再用 $C=\\varepsilon S/4\\pi kd$、$Q=CU$、$E=U/d$ 推演。"
           f"【易错点】不断开电源却按 $Q$ 不变分析，或反之。")
    return stem, ans, ana, opts, svg_plates(), {"kind": "fixed", "token": corr[:12]}, ("中档", "中档")


def sc_phi_x(rng, cp, v):
    phi0 = rng.choice([8, 10, 12])
    phi1 = rng.choice([2, 4])
    xmax = rng.choice([4, 5])
    E = (phi0 - phi1) / xmax
    stem = (f"如图所示为某匀强电场的 $\\varphi$-$x$ 图像，$x=0$ 处电势为 ${fmt(phi0)}\\ \\mathrm{{V}}$，$x={fmt(xmax)}\\ \\mathrm{{m}}$ 处电势为 ${fmt(phi1)}\\ \\mathrm{{V}}$，"
            f"则该匀强电场的电场强度大小为（ ）")
    corr = f"${fmt(E)}\\ \\mathrm{{V/m}}$"
    dist = [f"${fmt(E*2)}\\ \\mathrm{{V/m}}$", f"${fmt(E/2)}\\ \\mathrm{{V/m}}$", f"${fmt(E*xmax)}\\ \\mathrm{{V/m}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：匀强电场中 $E=\\dfrac{{|\\Delta\\varphi|}}{{\\Delta x}}=\\dfrac{{{fmt(phi0)}-{fmt(phi1)}}}{{{fmt(xmax)}}}={fmt(E)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】$\\varphi$-$x$ 图像斜率的绝对值即场强。【易错点】把 $\\varphi$ 值当成 $E$，或斜率正负弄反。")
    return stem, ans, ana, opts, svg_phi_x(phi0, phi1, xmax), {"kind": "formula", "formula": "quotient",
        "params": {"a": phi0 - phi1, "b": xmax}, "expect": E, "token": fmt(E)}, ("中档", "基础")


SC = [sc_work_qu, sc_ep_qu, sc_u_ed, sc_e_ud, sc_cap_def, sc_cap_plate,
      sc_accel_v, sc_deflect_y, sc_concept_potential, sc_cap_dynamic, sc_phi_x]

# ================= 多选模板 =================
def mc_potential(rng, cp, v):
    pools = [
        (["沿电场线方向电势逐渐降低", "电势是标量，有正负之分"],
         ["电势为零处场强一定为零", "场强为零处电势一定为零"]),
        (["静电力做功与路径无关", "静电力做正功，电势能减少"],
         ["静电力做功与路径有关", "静电力做正功，电势能增加"]),
        (["正电荷在电势高处电势能大", "负电荷在电势低处电势能大"],
         ["正电荷在电势低处电势能大", "电势能与电荷正负无关"]),
        (["电势差的数值与零势能点选取无关", "电势差 $U_{AB}=\\varphi_A-\\varphi_B$"],
         ["电势差是矢量", "电势差随零势能点改变"]),
        (["等势面与电场线处处垂直", "沿等势面移动电荷静电力不做功"],
         ["等势面与电场线平行", "等势面可以相交"]),
        (["匀强电场中 $U=Ed$，$d$ 是沿场强方向的距离", "场强单位 $\\mathrm{V/m}$ 与 $\\mathrm{N/C}$ 等价"],
         ["$U=Ed$ 适用于任何电场", "$d$ 是任意两点间的距离"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电势、电势差与电势能，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。电势与场强是两个概念：场强大处电势未必高，电势为零处场强未必为零。"
           "【得分点】电势、电势能、电势差三者关系。【易错点】正负电荷分开讨论。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_capacitor(rng, cp, v):
    pools = [
        (["电容是描述电容器容纳电荷本领的物理量", "电容由电容器本身结构决定，与 $Q$、$U$ 无关"],
         ["电容与所带电荷量成正比", "电容与两极板间电压成反比"]),
        (["平行板电容器电容与正对面积成正比", "平行板电容器电容与板间距离成反比"],
         ["电容与正对面积成反比", "电容与板间距离成正比"]),
        (["电容器充电后两极板带等量异种电荷", "电容器的击穿电压是其能承受的最大电压"],
         ["电容器充电后两极板带同种电荷", "电容器的工作电压可以超过击穿电压"]),
        (["始终接电源时电容器两极板间电压不变", "充电后断开电源时电容器带电荷量不变"],
         ["始终接电源时带电荷量不变", "充电后断开电源时电压不变"]),
        (["插入电介质可增大电容", "电容器储存的电场能随电荷量增大而增大"],
         ["插入电介质会减小电容", "电容器储存的能量与电荷量无关"]),
        (["可变电容器的电容可以通过改变正对面积调节", "电解电容器有正负极之分，使用时注意极性"],
         ["可变电容器的电容不可调节", "电解电容器没有极性之分"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电容器与电容，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。先定 $U$ 不变还是 $Q$ 不变，再用决定式与定义式推演。"
           "【得分点】比值定义法、决定式、两类动态。【易错点】把 $C$ 当成由 $Q$、$U$ 决定。")
    return stem, ans, ana, opts, svg_plates(), {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_deflect(rng, cp, v):
    pools = [
        (["带电粒子在偏转电场中做类平抛运动", "偏转位移 $y$ 与偏转电压 $U$ 成正比"],
         ["带电粒子在偏转电场中做匀速直线运动", "偏转位移与初速度成正比"]),
        (["偏转角正切 $\\tan\\theta$ 与 $U$ 成正比", "速度反向延长线过水平位移中点"],
         ["偏转角与 $U$ 成反比", "速度反向延长线过极板末端"]),
        (["经同一电场加速后，不同比荷粒子偏转量相同（只与加速电压、偏转电压有关）", "示波管中电子先加速后偏转"],
         ["经同一电场加速后偏转量与比荷有关", "示波管中电子只偏转不加速"]),
        (["粒子恰好穿出电场是偏转问题的临界条件之一", "偏转位移 $y$ 与极板长度平方成正比"],
         ["粒子打在极板上仍算穿出", "偏转位移与极板长度成正比"]),
        (["偏转电场中粒子的加速度由 $qE/m$ 决定", "偏转时间由水平位移与初速度决定"],
         ["偏转电场中粒子加速度为零", "偏转时间由偏转电压决定"]),
        (["带电粒子在匀强电场中的运动可分解为水平匀速与竖直匀加速", "电场力做功等于粒子动能增量"],
         ["带电粒子在电场中做匀速圆周运动", "电场力不做功"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于带电粒子在电场中的偏转，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。类平抛分解是偏转题的通用方法。"
           "【得分点】类平抛、偏转公式、临界条件。【易错点】把 $y$ 与 $L$ 当成正比；漏掉速度反向延长线过中点。")
    return stem, ans, ana, opts, svg_plates(with_particle=True), {"kind": "fixed", "token": c[0][:10]}, ("中档", "基础")


def mc_energy(rng, cp, v):
    pools = [
        (["电场力做功等于电势能的减少量", "只有电场力做功时，电势能与动能之和守恒"],
         ["电场力做功等于电势能的增加量", "电场力做功时机械能一定守恒"]),
        (["带电粒子在电场中运动时，动能定理仍然适用", "电场力做功可用 $W=qU$ 计算"],
         ["电场中动能定理不适用", "电场力做功只能用 $W=Fs$ 计算"]),
        (["密立根实验通过油滴平衡测出元电荷", "带电液滴在板间平衡时 $qE=mg$"],
         ["密立根实验测出了电子质量", "带电液滴平衡时 $qE$ 与 $mg$ 方向相同"]),
        (["交变电场中带电粒子的运动与电场变化周期有关", "带电粒子在电场中的轨迹由受力与初速度共同决定"],
         ["交变电场中粒子运动与周期无关", "带电粒子轨迹只由电场线决定"]),
        (["电场中的功能关系：合外力做功等于动能变化", "重力与电场力做功都与路径无关"],
         ["电场力做功与路径有关", "重力做功与路径有关"]),
        (["等量异种电荷连线中垂线上电势为零", "等量同种电荷连线中点场强为零"],
         ["等量异种电荷连线中点场强为零", "等量同种电荷连线中点电势为零"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电场中的能量与综合应用，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。功能关系是电场综合题的通用工具。"
           "【得分点】电场力做功、能量守恒、动能定理。【易错点】把电势能变化方向弄反。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


MC = [mc_potential, mc_capacitor, mc_deflect, mc_energy]

# ================= 填空模板 =================
def f_work_qu(rng, cp, v):
    q = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6]) * 1e-6
    U = rng.choice([10, 20, 25, 50, 100, 200])
    W = q * U
    stem = (f"一电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$ 的正电荷在电场中从 A 点移到 B 点，A、B 两点电势差为 ${fmt(U)}\\ \\mathrm{{V}}$，"
            f"则静电力做的功为 ____$\\ \\mathrm{{J}}$。")
    ans = f"${sci(W)}$"
    ana = (f"解：$W=qU={sci(W)}\\ \\mathrm{{J}}$。【得分点】$W=qU$。【易错点】单位换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "work_qu",
        "params": {"q": q, "U": U}, "expect": W, "token": sci(W)}, ("基础", "基础")


def f_u_ed(rng, cp, v):
    E = rng.choice([100, 200, 250, 400, 500, 1000, 2000])
    d = rng.choice([0.02, 0.04, 0.05, 0.1, 0.2, 0.25])
    U = E * d
    stem = (f"一匀强电场电场强度为 ${fmt(E)}\\ \\mathrm{{V/m}}$，沿电场线方向两点相距 ${fmt(d*100)}\\ \\mathrm{{cm}}$，"
            f"则这两点间的电势差为 ____$\\ \\mathrm{{V}}$。")
    ans = f"${fmt(U)}$"
    ana = (f"解：$U=Ed={fmt(U)}\\ \\mathrm{{V}}$。【得分点】$U=Ed$、$d$ 沿场强方向。【易错点】单位换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "u_ed",
        "params": {"E": E, "d": d}, "expect": U, "token": fmt(U)}, ("基础", "基础")


def f_cap_q(rng, cp, v):
    C = rng.choice([2, 4, 5, 10, 20, 25]) * 1e-6
    U = rng.choice([5, 10, 20, 25, 50, 100])
    Q = C * U
    stem = (f"一电容器电容为 ${fmt(C*1e6)}\\mu\\mathrm{{F}}$，两极板间电压为 ${fmt(U)}\\ \\mathrm{{V}}$，"
            f"则该电容器所带电荷量为 ____$\\ \\mathrm{{C}}$。")
    ans = f"${sci(Q)}$"
    ana = (f"解：$Q=CU={fmt(C*1e6)}\\times 10^{{-6}}\\times{fmt(U)}={sci(Q)}\\ \\mathrm{{C}}$。【得分点】$Q=CU$。【易错点】$\\mu\\mathrm{{F}}$ 换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "cap_q",
        "params": {"C": C, "U": U}, "expect": Q, "token": sci(Q)}, ("基础", "基础")


def f_accel_v(rng, cp, v):
    q = rng.choice([1, 2, 4, 5]) * 1e-6
    m = rng.choice([1, 2, 4, 5]) * 1e-3
    U = rng.choice([50, 100, 200, 400, 800])
    vv = math.sqrt(2 * q * U / m)
    stem = (f"一带电微粒电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，由静止经电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电场加速后，"
            f"获得的速度大小为 ____$\\ \\mathrm{{m/s}}$。（不计重力）")
    ans = f"${fmt(vv)}$"
    ana = (f"解：由 $qU=\\dfrac{{1}}{{2}}mv^2$，$v=\\sqrt{{\\dfrac{{2qU}}{{m}}}}={fmt(vv)}\\ \\mathrm{{m/s}}$。【得分点】动能定理。【易错点】漏掉 $2$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "accel_v",
        "params": {"q": q, "U": U, "m": m}, "expect": vv, "token": fmt(vv)}, ("基础", "基础")


def f_deflect_y(rng, cp, v):
    for _ in range(100):
        q = rng.choice([1, 2, 4]) * 1e-6
        m = rng.choice([1, 2, 4]) * 1e-3
        U = rng.choice([20, 50, 100])
        L = rng.choice([0.1, 0.2])
        d = rng.choice([0.01, 0.02])
        v0 = rng.choice([10, 20])
        y = q * U * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2:
            break
    stem = (f"一带电粒子电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$，以 $v_0={fmt(v0)}\\ \\mathrm{{m/s}}$ 垂直进入偏转电场，"
            f"偏转电压 ${fmt(U)}\\ \\mathrm{{V}}$、极板长 ${fmt(L)}\\ \\mathrm{{m}}$、板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$，"
            f"则粒子穿出电场时的偏转位移为 ____$\\ \\mathrm{{mm}}$。")
    ans = f"${fmt(y*1e3)}$"
    ana = (f"解：$y=\\dfrac{{qUL^2}}{{2mdv_0^2}}={fmt(y*1e3)}\\ \\mathrm{{mm}}$。【得分点】偏转位移公式。【易错点】$L^2$、$v_0^2$ 漏平方。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "deflect_y",
        "params": {"q": q, "U": U, "L": L, "m": m, "d": d, "v0": v0}, "expect": y, "token": fmt(y * 1e3)}, ("中档", "中档")


def f_droplet_q(rng, cp, v):
    m = rng.choice([1, 2, 4, 5]) * 1e-6
    d = rng.choice([0.01, 0.02])
    U = rng.choice([100, 200, 400, 500])
    q = m * 10 * d / U
    stem = (f"一质量 ${fmt(m*1e6)}\\ \\mathrm{{mg}}$ 的带电液滴在平行板电容器两极板间处于平衡状态，板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$、"
            f"两极板间电压 ${fmt(U)}\\ \\mathrm{{V}}$，则液滴的电荷量为 ____$\\ \\mathrm{{C}}$。（$g$ 取 $10\\ \\mathrm{{m/s^2}}$）")
    ans = f"${sci(q)}$"
    ana = (f"解：平衡时 $qE=mg$，$E=\\dfrac{{U}}{{d}}$，故 $q=\\dfrac{{mgd}}{{U}}={sci(q)}\\ \\mathrm{{C}}$。"
           f"【得分点】平衡条件、$E=U/d$。【易错点】$\\mathrm{{mg}}$、$\\mathrm{{cm}}$ 单位换算。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "balance_q",
        "params": {"m": m, "g": 10, "d": d, "U": U}, "expect": q, "token": sci(q)}, ("中档", "中档")


FILL = [f_work_qu, f_u_ed, f_cap_q, f_accel_v, f_deflect_y, f_droplet_q]

# ================= 解答模板 =================
def p_accel_deflect(rng, cp, v):
    for _ in range(100):
        q = rng.choice([1, 2, 4]) * 1e-6
        m = rng.choice([1, 2, 4]) * 1e-3
        U1 = rng.choice([400, 800, 1000])
        U2 = rng.choice([5, 10, 20])
        L = rng.choice([0.05, 0.1])
        d = rng.choice([0.02, 0.05])
        v0 = math.sqrt(2 * q * U1 / m)
        y = q * U2 * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2:
            break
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
        "params": {"q": q, "U": U1, "m": m}, "expect": v0, "token": fmt(v0)}, ("中档", "中档")


def p_cap_delta_q(rng, cp, v):
    C = rng.choice([2, 4, 5, 10, 20]) * 1e-6
    U1 = rng.choice([10, 20, 50])
    U2 = U1 * rng.choice([2, 3])
    dQ = C * abs(U2 - U1)
    stem = (f"一平行板电容器电容为 ${fmt(C*1e6)}\\mu\\mathrm{{F}}$，始终与电源相连，两极板间电压由 ${fmt(U1)}\\ \\mathrm{{V}}$ 增大到 ${fmt(U2)}\\ \\mathrm{{V}}$。"
            f"求：（1）电容器带电荷量的变化量；（2）通过电源的电荷量。")
    ans = f"（1）${sci(dQ)}\\ \\mathrm{{C}}$；（2）${sci(dQ)}\\ \\mathrm{{C}}$。"
    ana = (f"解：（1）由 $Q=CU$，$\\Delta Q=C\\Delta U={fmt(C*1e6)}\\times 10^{{-6}}\\times({fmt(U2)}-{fmt(U1)})={sci(dQ)}\\ \\mathrm{{C}}$。"
           f"（2）电容器增加的电荷由电源提供，通过电源的电荷量等于 $\\Delta Q={sci(dQ)}\\ \\mathrm{{C}}$。"
           f"【得分点】（1）$\\Delta Q=C\\Delta U$（3 分）；（2）电源供荷（3 分）。【易错点】把 $\\Delta U$ 写成 $U_2$；漏掉电源与电容器的电荷关系。")
    return stem, ans, ana, None, svg_cap_circuit(U2), {"kind": "formula", "formula": "dq",
        "params": {"C": C, "dU": U2 - U1}, "expect": dQ, "token": sci(dQ)}, ("中档", "基础")


def p_plate_dynamic(rng, cp, v):
    S = rng.choice([100, 200]) * 1e-4
    d0 = rng.choice([1, 2]) * 1e-3
    U = rng.choice([10, 20])
    C0 = E0 * S / d0
    d1 = d0 * 2
    C1 = E0 * S / d1
    Q0 = C0 * U
    Q1 = C1 * U
    E0v = U / d0
    E1v = U / d1
    stem = (f"一平行板电容器极板正对面积 $S={fmt(S*1e4)}\\ \\mathrm{{cm^2}}$，始终与电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电源相连，"
            f"板间距离由 ${fmt(d0*1e3)}\\ \\mathrm{{mm}}$ 增大到 ${fmt(d1*1e3)}\\ \\mathrm{{mm}}$。"
            f"求：（1）电容的变化量；（2）极板带电荷量的变化量；（3）板间场强的变化。")
    ans = (f"（1）电容由 ${fmt(C0*1e12)}\\ \\mathrm{{pF}}$ 减小到 ${fmt(C1*1e12)}\\ \\mathrm{{pF}}$；"
           f"（2）带电荷量由 ${sci(Q0)}\\ \\mathrm{{C}}$ 减小到 ${sci(Q1)}\\ \\mathrm{{C}}$；"
           f"（3）场强由 ${fmt(E0v)}\\ \\mathrm{{V/m}}$ 减小到 ${fmt(E1v)}\\ \\mathrm{{V/m}}$。")
    ana = (f"解：始终接电源，$U$ 不变。由 $C=\\dfrac{{\\varepsilon_0 S}}{{d}}$，$C_0={fmt(C0*1e12)}\\ \\mathrm{{pF}}$，$d$ 加倍后 $C_1=\\dfrac{{C_0}}{{2}}={fmt(C1*1e12)}\\ \\mathrm{{pF}}$。"
           f"由 $Q=CU$，$Q_0={sci(Q0)}\\ \\mathrm{{C}}$，$Q_1={sci(Q1)}\\ \\mathrm{{C}}$。"
           f"由 $E=\\dfrac{{U}}{{d}}$，$E_0={fmt(E0v)}\\ \\mathrm{{V/m}}$，$E_1={fmt(E1v)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】（1）决定式（2 分）；（2）$Q=CU$（2 分）；（3）$E=U/d$（2 分）。【易错点】先定 $U$ 不变还是 $Q$ 不变。")
    return stem, ans, ana, None, svg_plates(), {"kind": "formula", "formula": "cap_plate",
        "params": {"epsr": 1, "S": S, "d": d0}, "expect": C0, "token": fmt(C0 * 1e12)}, ("中档", "中档")


def p_droplet(rng, cp, v):
    m = rng.choice([1, 2, 4]) * 1e-6
    d = rng.choice([0.01, 0.02])
    U = rng.choice([100, 200, 400])
    q = m * 10 * d / U
    E = U / d
    stem = (f"一质量 ${fmt(m*1e6)}\\ \\mathrm{{mg}}$ 的带电液滴在平行板电容器两极板间处于静止状态，板间距离 ${fmt(d*100)}\\ \\mathrm{{cm}}$、"
            f"两极板间电压 ${fmt(U)}\\ \\mathrm{{V}}$。求：（1）液滴的电荷量；（2）板间电场强度大小。（$g$ 取 $10\\ \\mathrm{{m/s^2}}$）")
    ans = f"（1）${sci(q)}\\ \\mathrm{{C}}$；（2）${fmt(E)}\\ \\mathrm{{V/m}}$。"
    ana = (f"解：（1）液滴平衡时 $qE=mg$，$E=\\dfrac{{U}}{{d}}$，故 $q=\\dfrac{{mgd}}{{U}}=\\dfrac{{{fmt(m*1e6)}\\times 10^{{-6}}\\times 10\\times{fmt(d)}}}{{{fmt(U)}}}={sci(q)}\\ \\mathrm{{C}}$。"
           f"（2）$E=\\dfrac{{U}}{{d}}={fmt(E)}\\ \\mathrm{{V/m}}$。"
           f"【得分点】（1）平衡条件、$E=U/d$（4 分）；（2）场强公式（2 分）。【易错点】$\\mathrm{{mg}}$、$\\mathrm{{cm}}$ 单位换算；电荷正负判断。")
    return stem, ans, ana, None, svg_plates(with_particle=True), {"kind": "formula", "formula": "balance_q",
        "params": {"m": m, "g": 10, "d": d, "U": U}, "expect": q, "token": sci(q)}, ("中档", "基础")


def p_screen(rng, cp, v):
    for _ in range(100):
        q = rng.choice([1, 2]) * 1e-6
        m = rng.choice([1, 2]) * 1e-3
        U = rng.choice([20, 50, 100])
        L = rng.choice([0.1, 0.2])
        d = rng.choice([0.01, 0.02])
        v0 = rng.choice([10, 20])
        S = rng.choice([0.1, 0.2])
        y2 = q * U * L * (L / 2 + S) / (m * d * v0 ** 2)
        y = q * U * L ** 2 / (2 * m * d * v0 ** 2)
        if 1e-4 <= y < d / 2 and y2 < 0.5:
            break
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
        "params": {"q": q, "U": U, "L": L, "S": S, "m": m, "d": d, "v0": v0}, "expect": y2, "token": fmt(y2 * 1e3)}, ("较难", "中档")


def p_energy_work(rng, cp, v):
    q = rng.choice([2, 3, 4]) * 1e-6
    U1 = rng.choice([10, 20])
    U2 = U1 + rng.choice([10, 20, 30])
    W = q * (U2 - U1)
    m = rng.choice([1, 2]) * 1e-3
    vv = math.sqrt(2 * W / m)
    stem = (f"一电荷量 ${fmt(q*1e6)}\\mu\\mathrm{{C}}$、质量 ${fmt(m*1e3)}\\ \\mathrm{{mg}}$ 的带电粒子，在电场中从电势为 ${fmt(U2)}\\ \\mathrm{{V}}$ 的 A 点运动到电势为 ${fmt(U1)}\\ \\mathrm{{V}}$ 的 B 点，"
            f"初速度为零。求：（1）静电力做的功；（2）粒子到达 B 点时的速度大小。（不计重力）")
    ans = f"（1）${sci(W)}\\ \\mathrm{{J}}$；（2）${fmt(vv)}\\ \\mathrm{{m/s}}$。"
    ana = (f"解：（1）$U_{{AB}}=\\varphi_A-\\varphi_B={fmt(U2)}-{fmt(U1)}={fmt(U2-U1)}\\ \\mathrm{{V}}$，"
           f"$W=qU_{{AB}}={fmt(q*1e6)}\\times 10^{{-6}}\\times{fmt(U2-U1)}={sci(W)}\\ \\mathrm{{J}}$（正功，电势能减少）。"
           f"（2）由动能定理 $W=\\dfrac{{1}}{{2}}mv^2$，$v=\\sqrt{{\\dfrac{{2W}}{{m}}}}={fmt(vv)}\\ \\mathrm{{m/s}}$。"
           f"【得分点】（1）电势差正负、$W=qU$（3 分）；（2）动能定理（3 分）。【易错点】$U_{{AB}}$ 正负弄反；把电势高低与做功正负弄反。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "work_qu",
        "params": {"q": q, "U": U2 - U1}, "expect": W, "token": sci(W)}, ("中档", "中档")


PROB = [p_accel_deflect, p_cap_delta_q, p_plate_dynamic, p_droplet, p_screen, p_energy_work]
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
