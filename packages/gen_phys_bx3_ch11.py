# -*- coding: utf-8 -*-
"""生成物理必修三向量题库·第十一章：56考点 x 3套 x 8道 = 1344道。
数值答案生成时算出并登记 CHECKS；校验脚本独立重算。只写新文件，不改现有文件，不跑 git。
"""
import json, math, os, random, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (K, E0, E_CHARGE, fmt, sci, mcq_options, multi_options,
                         qdict, chap_str, svg_plot, svg_circuit,
                         VERIFY_TEMPLATE, FORBIDDEN, rephrase)

OUT = os.path.dirname(os.path.abspath(__file__))
CHECKS = {}
QUESTIONS = []
CHAPTER = "第十一章 电路及其应用"
PKG_NAME = "phys-bx3-ch11"
TITLE = "物理必修三向量题库·第十一章 电路及其应用"

CPS = [c for c in json.load(open(os.path.join(OUT, "phys_bx3_checkpoints.json"), encoding="utf-8"))
       if c["chapter"] == CHAPTER]


def seed(cp, letter, slot):
    return random.Random(zlib.crc32(f"PHY-BX3-{cp:03d}-{letter}-{slot}".encode()))


def reg(qid, check):
    CHECKS[qid] = check


def svg_series(R1="R1", R2="R2", U="U"):
    return svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "resistor", R1),
                        ("top", 0.7, "resistor", R2),
                        ("bottom", 0.5, "switch", "S")],
                       caption="串联电路")


def svg_parallel(R1="R1", R2="R2"):
    return svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.5, "resistor", R1),
                        ("bottom", 0.5, "resistor", R2)],
                       caption="并联电路（上下两支路）")


def svg_ui_curve(U1, I1, U2, I2, w=520, h=360):
    """U-I 图像：过原点的曲线（非线性元件），标注两点。"""
    xs = [i * U2 / 40 for i in range(41)]
    # I = U/(R0+kU)，由 (U2,I2) 定参数：取 R0 = U1/I1（小电压近似），k 由第二点定
    R0 = U1 / I1
    k = (U2 / I2 - R0) / U2 if U2 else 0
    ys = [x / (R0 + k * x) if (R0 + k * x) > 0 else 0 for x in xs]
    return svg_plot([{"xs": xs, "ys": ys, "color": "#2563eb", "width": 2.5, "label": "I-U",
                      "label_at": (U2 * 0.75, max(ys) * 0.8)}],
                    (0, U2 * 1.15), (0, max(ys) * 1.25),
                    xticks=[0, U1, U2], yticks=[0, I1, I2],
                    marks=[(U1, I1, "A", 8, -8), (U2, I2, "B", 8, -8)],
                    xlabel="U/V", ylabel="I/A", note="某非线性元件的伏安特性曲线")

# ================= 单选模板 =================
def sc_current_def(rng, cp, v):
    q = rng.choice([2, 3, 4, 5, 6, 8, 10, 12])
    t = rng.choice([1, 2, 4, 5, 10])
    I = q / t
    scen = ["一导体横截面在 $t$ 内通过的电荷量", "某段导体在 $t$ 内通过横截面的电荷量", "电解液中在 $t$ 内通过横截面的正负离子电荷量绝对值之和"][v]
    stem = (f"{scen}为 ${fmt(q)}\\ \\mathrm{{C}}$，时间为 ${fmt(t)}\\ \\mathrm{{s}}$，则通过该导体的电流大小为（ ）")
    corr = f"${fmt(I)}\\ \\mathrm{{A}}$"
    dist = [f"${fmt(I*2)}\\ \\mathrm{{A}}$", f"${fmt(I/2)}\\ \\mathrm{{A}}$", f"${fmt(I*10)}\\ \\mathrm{{A}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $I=\\dfrac{{q}}{{t}}=\\dfrac{{{fmt(q)}}}{{{fmt(t)}}}={fmt(I)}\\ \\mathrm{{A}}$。"
           f"【得分点】定义式、电解液中 $q=|q_正|+|q_负|$。【易错点】电解液中只算一种离子电荷量。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "current_def",
        "params": {"q": q, "t": t}, "expect": I, "token": fmt(I)}, ("基础", "基础")


def sc_micro(rng, cp, v):
    n = rng.choice([1, 2, 4, 5, 8]) * 1e28
    S = rng.choice([0.5, 1, 2]) * 1e-6
    vv = rng.choice([0.05, 0.1, 0.2]) * 1e-3
    I = n * E_CHARGE * S * vv
    stem = (f"一铜导线单位体积内自由电子数为 ${fmt(n/1e28)}\\times 10^{{28}}\\ \\mathrm{{m^{{-3}}}}$，横截面积为 ${fmt(S*1e6)}\\ \\mathrm{{mm^2}}$，"
            f"电子定向移动速率为 ${fmt(vv*1e3)}\\ \\mathrm{{mm/s}}$，则导线中的电流大小约为（ ）（元电荷 $e=1.6\\times 10^{{-19}}\\ \\mathrm{{C}}$）")
    corr = f"${fmt(I*1e3)}\\ \\mathrm{{mA}}$"
    dist = [f"${fmt(I*1e3*2)}\\ \\mathrm{{mA}}$", f"${fmt(I*1e3/2)}\\ \\mathrm{{mA}}$", f"${fmt(I*1e3*10)}\\ \\mathrm{{mA}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $I=nqSv={fmt(n/1e28)}\\times 10^{{28}}\\times 1.6\\times 10^{{-19}}\\times{fmt(S*1e6)}\\times 10^{{-6}}\\times{fmt(vv*1e3)}\\times 10^{{-3}}={fmt(I*1e3)}\\times 10^{{-3}}\\ \\mathrm{{A}}={fmt(I*1e3)}\\ \\mathrm{{mA}}$。"
           f"【得分点】微观表达式、四量单位换算。【易错点】$\\mathrm{{mm^2}}$、$\\mathrm{{mm/s}}$ 未换算。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "micro",
        "params": {"n": n, "q": E_CHARGE, "S": S, "v": vv}, "expect": I, "token": fmt(I * 1e3)}, ("中档", "基础")


def sc_resist(rng, cp, v):
    rho = rng.choice([1.7, 2.8, 10, 110]) * 1e-8
    L = rng.choice([1, 2, 5, 10, 20, 50, 100])
    S = rng.choice([0.5, 1, 2]) * 1e-6
    R = rho * L / S
    mat = {1.7: "铜", 2.8: "铝", 10: "铁", 110: "镍铬合金"}[rho / 1e-8]
    stem = (f"一根{mat}导线长 ${fmt(L)}\\ \\mathrm{{m}}$、横截面积 ${fmt(S*1e6)}\\ \\mathrm{{mm^2}}$，该材料电阻率约为 ${fmt(rho/1e-8)}\\times 10^{{-8}}\\ \\Omega\\cdot\\mathrm{{m}}$，"
            f"则这根导线的电阻约为（ ）")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(R*2)}\\ \\Omega$", f"${fmt(R/2)}\\ \\Omega$", f"${fmt(R*10)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $R=\\rho\\dfrac{{L}}{{S}}={fmt(rho/1e-8)}\\times 10^{{-8}}\\times\\dfrac{{{fmt(L)}}}{{{fmt(S*1e6)}\\times 10^{{-6}}}}={fmt(R)}\\ \\Omega$。"
           f"【得分点】电阻定律、单位换算。【易错点】$\\mathrm{{mm^2}}$ 未换算成 $\\mathrm{{m^2}}$。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "resist",
        "params": {"rho": rho, "L": L, "S": S}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def sc_resist_change(rng, cp, v):
    k = rng.choice([2, 3, 4])
    R0 = rng.choice([2, 3, 4, 5, 6, 10])
    kind = v % 3
    if kind == 0:
        R = R0 * k ** 2
        stem = (f"一根均匀导线电阻为 ${fmt(R0)}\\ \\Omega$，将其均匀拉长到原来的 ${k}$ 倍（体积不变），则拉长后导线的电阻为（ ）")
        ana = (f"解：拉长到 ${k}$ 倍，横截面积变为原来的 $1/{k}$，由 $R=\\rho L/S$，电阻变为原来的 ${k}^2$ 倍，即 ${fmt(R0)}\\times{k}^2={fmt(R)}\\ \\Omega$。"
               f"【得分点】体积不变、$L$ 与 $S$ 同时变。【易错点】只算 $L$ 变化、漏掉 $S$ 变化。")
    elif kind == 1:
        R = R0 / k ** 2
        stem = (f"一根均匀导线电阻为 ${fmt(R0)}\\ \\Omega$，将其对折后并联使用（长度变为原来 $1/{k}$，截面积变为原来 ${k}$ 倍），则对折后导线的电阻为（ ）")
        ana = (f"解：长度变为 $1/{k}$、截面积变为 ${k}$ 倍，由 $R=\\rho L/S$，电阻变为原来的 $1/{k}^2$，即 ${fmt(R0)}/{k}^2={fmt(R)}\\ \\Omega$。"
               f"【得分点】$L$、$S$ 同时变化。【易错点】只算长度变化。")
    else:
        R = R0 * k
        stem = (f"一根均匀导线电阻为 ${fmt(R0)}\\ \\Omega$，将其均匀拉长到原来的 ${k}$ 倍，同时保持横截面积不变，则拉长后导线的电阻为（ ）")
        ana = (f"解：$S$ 不变，$L$ 变为 ${k}$ 倍，由 $R=\\rho L/S$，电阻变为原来的 ${k}$ 倍，即 ${fmt(R)}\\ \\Omega$。"
               f"【得分点】$R\\propto L$（$S$ 不变）。【易错点】与体积不变情形混淆。")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(R0*(k+1))}\\ \\Omega$", f"${fmt(R0/(k+1))}\\ \\Omega$", f"${fmt(R0*k**3)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    check = {"kind": "formula", "formula": "product", "params": {"a": R0, "b": (k ** 2 if kind == 0 else (1 / k ** 2 if kind == 1 else k))}, "expect": R, "token": fmt(R)}
    return stem, ans, ana, opts, None, check, ("中档", "基础")


def sc_series_r(rng, cp, v):
    R1 = rng.choice([2, 3, 4, 5, 6, 8, 10])
    R2 = rng.choice([2, 3, 4, 5, 6, 8, 10])
    R = R1 + R2
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 串联接入电路，则它们的总电阻为（ ）")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(R1*R2/(R1+R2))}\\ \\Omega$", f"${fmt(abs(R1-R2))}\\ \\Omega$", f"${fmt(R*2)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：串联总电阻 $R=R_1+R_2={fmt(R1)}+{fmt(R2)}={fmt(R)}\\ \\Omega$。"
           f"【得分点】串联 $R$ 相加。【易错点】与并联公式混淆。")
    return stem, ans, ana, opts, svg_series(), {"kind": "formula", "formula": "series_r",
        "params": {"Rs": [R1, R2]}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def sc_parallel_r(rng, cp, v):
    R1 = rng.choice([2, 3, 4, 6, 8, 12])
    R2 = rng.choice([2, 3, 4, 6, 8, 12])
    R = R1 * R2 / (R1 + R2)
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 并联接入电路，则它们的总电阻为（ ）")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(R1+R2)}\\ \\Omega$", f"${fmt(R*2)}\\ \\Omega$", f"${fmt(R/2)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：并联总电阻 $\\dfrac{{1}}{{R}}=\\dfrac{{1}}{{R_1}}+\\dfrac{{1}}{{R_2}}$，$R=\\dfrac{{R_1R_2}}{{R_1+R_2}}={fmt(R)}\\ \\Omega$。"
           f"【得分点】并联倒数和、总电阻小于任一分电阻。【易错点】直接相加；$R_1R_2/(R_1+R_2)$ 分子分母颠倒。")
    return stem, ans, ana, opts, svg_parallel(), {"kind": "formula", "formula": "parallel_r",
        "params": {"Rs": [R1, R2]}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def sc_div_v(rng, cp, v):
    U = rng.choice([6, 12, 24])
    R1 = rng.choice([2, 3, 4, 6])
    R2 = rng.choice([2, 3, 4, 6])
    U1 = U * R1 / (R1 + R2)
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 串联接在电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电源两端，"
            f"则 $R_1$ 两端的电压为（ ）")
    corr = f"${fmt(U1)}\\ \\mathrm{{V}}$"
    dist = [f"${fmt(U-U1+1)}\\ \\mathrm{{V}}$", f"${fmt(U1*2)}\\ \\mathrm{{V}}$", f"${fmt(U1/2)}\\ \\mathrm{{V}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：串联分压，$U_1=U\\cdot\\dfrac{{R_1}}{{R_1+R_2}}={fmt(U)}\\times\\dfrac{{{fmt(R1)}}}{{{fmt(R1+R2)}}}={fmt(U1)}\\ \\mathrm{{V}}$。"
           f"【得分点】分压公式、与电阻成正比。【易错点】把 $R_1$ 与 $R_2$ 的分压弄反。")
    return stem, ans, ana, opts, svg_series(), {"kind": "formula", "formula": "div_v",
        "params": {"U": U, "R1": R1, "R2": R2}, "expect": U1, "token": fmt(U1)}, ("基础", "基础")


def sc_meter_v(rng, cp, v):
    Ig = rng.choice([1, 2, 5, 10]) * 1e-3
    Rg = rng.choice([50, 100, 200, 500])
    n = rng.choice([3, 5, 10, 20])
    R = (n - 1) * Rg
    U = n * Ig * Rg
    stem = (f"一电流表表头满偏电流 $I_g={fmt(Ig*1e3)}\\ \\mathrm{{mA}}$、内阻 $R_g={fmt(Rg)}\\ \\Omega$，"
            f"改装成量程为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电压表，需要串联的电阻为（ ）")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(Rg*(n+1))}\\ \\Omega$", f"${fmt(Rg/n)}\\ \\Omega$", f"${fmt(R*3)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：改装后量程扩大 $n=\\dfrac{{U}}{{I_gR_g}}={fmt(n)}$ 倍，串联电阻 $R=(n-1)R_g={fmt(R)}\\ \\Omega$。"
           f"【得分点】扩倍数 $n$、串联分压。【易错点】把 $(n-1)$ 写成 $n$；电流表改装与电压表改装混淆。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "meter_v",
        "params": {"n": n, "Rg": Rg}, "expect": R, "token": fmt(R)}, ("中档", "中档")


def sc_meter_i(rng, cp, v):
    Ig = rng.choice([1, 2, 5, 10]) * 1e-3
    Rg = rng.choice([50, 100, 200, 500])
    n = rng.choice([3, 5, 10, 20])
    R = Rg / (n - 1)
    stem = (f"一电流表表头满偏电流 $I_g={fmt(Ig*1e3)}\\ \\mathrm{{mA}}$、内阻 $R_g={fmt(Rg)}\\ \\Omega$，"
            f"改装成量程为 ${fmt(n*Ig*1e3)}\\ \\mathrm{{mA}}$ 的电流表，需要并联的电阻为（ ）")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(Rg*(n-1))}\\ \\Omega$", f"${fmt(Rg*n)}\\ \\Omega$", f"${fmt(R*2)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：改装后量程扩大 $n={fmt(n)}$ 倍，并联电阻 $R=\\dfrac{{R_g}}{{n-1}}={fmt(R)}\\ \\Omega$。"
           f"【得分点】扩倍数 $n$、并联分流。【易错点】把 $R_g/(n-1)$ 写成 $(n-1)R_g$。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "meter_i",
        "params": {"Rg": Rg, "n": n}, "expect": R, "token": fmt(R)}, ("中档", "中档")


def sc_concept_circuit(rng, cp, v):
    pools = [
        ("关于部分电路欧姆定律，下列说法正确的是（ ）",
         "欧姆定律适用于金属导体和电解液等纯电阻电路，不适用于气体导电和某些半导体元件",
         ["欧姆定律适用于一切导体", "由 $R=U/I$ 可知电阻与电压成正比、与电流成反比", "欧姆定律只适用于串联电路"]),
        ("关于电阻率，下列说法正确的是（ ）",
         "电阻率只与材料性质和温度有关，与导体的形状、尺寸无关",
         ["电阻率与导体长度成正比", "电阻率与导体横截面积成反比", "所有材料的电阻率都随温度升高而增大"]),
        ("关于电流的三种速率，下列说法正确的是（ ）",
         "电子定向移动速率很小，电流传导速率接近光速，电子热运动速率很大",
         ["电子定向移动速率接近光速", "电流传导速率等于电子定向移动速率", "电子热运动速率很小"]),
        ("关于串联与并联电路，下列说法正确的是（ ）",
         "串联电路中各处电流相等，并联电路中各支路电压相等",
         ["串联电路中各电阻电压相等", "并联电路中各支路电流相等", "串联总电阻小于任一分电阻"]),
        ("关于电压表与电流表接入电路，下列说法正确的是（ ）",
         "电压表内阻越大、电流表内阻越小，测量误差越小",
         ["电压表应串联接入电路", "电流表应并联接入电路", "电压表内阻越小越好"]),
        ("关于超导现象，下列说法正确的是（ ）",
         "某些材料在温度降低到某一临界温度以下时电阻变为零",
         ["超导材料的电阻在任何温度下都为零", "超导现象只发生在金属中", "超导体的电阻随温度升高而变为零"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】概念表述完整准确。【易错点】由定义式误读正反比关系；适用条件不清。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_ui_graph(rng, cp, v):
    U1 = rng.choice([2, 3, 4])
    I1 = rng.choice([0.2, 0.4])
    U2 = U1 * 2
    R0 = U1 / I1
    k = 0.5
    I2 = U2 / (R0 + k * U2)
    R2 = U2 / I2
    stem = (f"如图所示为某非线性元件的伏安特性曲线，曲线上 A 点坐标为 $({fmt(U1)}\\ \\mathrm{{V}},{fmt(I1)}\\ \\mathrm{{A}})$，B 点坐标为 $({fmt(U2)}\\ \\mathrm{{V}},{fmt(I2)}\\ \\mathrm{{A}})$，"
            f"则该元件在 B 点的电阻约为（ ）")
    corr = f"${fmt(R2)}\\ \\Omega$"
    dist = [f"${fmt(U1/I1)}\\ \\Omega$", f"${fmt(R2*2)}\\ \\Omega$", f"${fmt(R2/2)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：非线性元件某点的电阻等于该点电压与电流之比，$R_B=\\dfrac{{U_B}}{{I_B}}=\\dfrac{{{fmt(U2)}}}{{{fmt(I2)}}}={fmt(R2)}\\ \\Omega$。"
           f"【得分点】$R=U/I$ 是某点的割线斜率倒数。【易错点】用切线斜率或用 A 点电阻代替 B 点电阻。")
    return stem, ans, ana, opts, svg_ui_curve(U1, I1, U2, I2), {"kind": "formula", "formula": "quotient",
        "params": {"a": U2, "b": I2}, "expect": R2, "token": fmt(R2)}, ("中档", "中档")


SC = [sc_current_def, sc_micro, sc_resist, sc_resist_change, sc_series_r,
      sc_parallel_r, sc_div_v, sc_meter_v, sc_meter_i, sc_concept_circuit, sc_ui_graph]

# ================= 多选模板 =================
def mc_series_parallel(rng, cp, v):
    pools = [
        (["串联电路中各处电流相等", "串联电路总电阻等于各分电阻之和"],
         ["串联电路中各电阻两端电压相等", "串联电路总电阻小于任一分电阻"]),
        (["并联电路中各支路两端电压相等", "并联电路总电阻小于任一分电阻"],
         ["并联电路中各支路电流相等", "并联电路总电阻大于任一分电阻"]),
        (["串联电路中电阻越大，分得的电压越大", "并联电路中电阻越大，分得的电流越小"],
         ["串联电路中电阻越大分压越小", "并联电路中电阻越大分流越大"]),
        (["串联电路总功率等于各部分功率之和", "并联电路总功率等于各支路功率之和"],
         ["串联电路总功率小于各部分功率之和", "并联电路总功率只由干路决定"]),
        (["串联分压与电阻成正比", "并联分流与电阻成反比"],
         ["串联分压与电阻成反比", "并联分流与电阻成正比"]),
        (["混联电路可先算支路等效电阻再串联", "电压表、电流表接入电路会改变原电路状态"],
         ["混联电路不能简化", "电表接入电路对原电路没有影响"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于串联与并联电路，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。串联看电流、并联看电压是分析混联电路的入口。"
           "【得分点】串并联电流电压电阻功率规律。【易错点】分压分流正反比弄反。")
    return stem, ans, ana, opts, svg_series(), {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_meter(rng, cp, v):
    pools = [
        (["改装电压表需串联电阻", "改装电流表需并联电阻"],
         ["改装电压表需并联电阻", "改装电流表需串联电阻"]),
        (["改装后量程扩大的倍数 $n=U/U_g$（电压表）", "改装电流表并联电阻 $R=R_g/(n-1)$"],
         ["改装电压表串联电阻 $R=R_g/(n-1)$", "改装电流表并联电阻 $R=(n-1)R_g$"]),
        (["双量程电压表共用一个表头，不同量程串联不同电阻", "改装电表校准时需与标准电表比对"],
         ["双量程电压表需两个表头", "改装电表无需校准"]),
        (["表头满偏电流 $I_g$ 越小，改装灵敏度越高", "改装后电表的内阻随量程变化"],
         ["表头内阻越大改装越灵敏", "改装后电表内阻不变"]),
        (["电流表改装后内阻很小，近似短路使用", "电压表改装后内阻很大，近似断路使用"],
         ["电流表改装后内阻很大", "电压表改装后内阻很小"]),
        (["改装电表时表头本身参数 $I_g$、$R_g$ 不变", "扩大量程需分流或分压元件"],
         ["改装会改变表头的 $I_g$", "扩大量程不需额外元件"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电表的改装，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。电压表串联分压、电流表并联分流是改装的两条路线。"
           "【得分点】串并联改装、倍率公式。【易错点】$(n-1)$ 与 $n$ 混淆、串并联接反。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


def mc_resistivity_exp(rng, cp, v):
    pools = [
        (["测量金属丝电阻率需测直径、长度与电阻", "螺旋测微器读数需估读到 $0.001\\ \\mathrm{mm}$"],
         ["测量电阻率只需测电阻", "螺旋测微器读数不需要估读"]),
        (["待测电阻较小时宜用电流表外接法", "滑动变阻器限流接法适用于负载电阻较小情形"],
         ["待测电阻较小时宜用电流表内接法", "滑动变阻器分压接法适用于负载电阻较小情形"]),
        (["试触法可判断电流表内接还是外接", "内接法测得电阻偏大、外接法测得电阻偏小"],
         ["试触法不能判断接法", "内接法测得电阻偏小、外接法测得电阻偏大"]),
        (["金属丝有效长度应为接入电路部分的长度", "多次测量取平均可减小偶然误差"],
         ["金属丝长度应为整根长度", "多次测量不能减小误差"]),
        (["伏安法测电阻时应选择合适挡位与量程", "实验前应检查电路、把滑片置于阻值最大处"],
         ["伏安法测电阻无需选择量程", "实验前滑片位置任意"]),
        (["用图像法求电阻可减小偶然误差", "电阻率计算需注意有效数字"],
         ["图像法会增大误差", "电阻率计算无需注意有效数字"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于导体电阻率的测量实验，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。内外接看阻值大小、分压限流看负载与调节范围。"
           "【得分点】实验原理、接法判据、误差分析。【易错点】内外接误差方向记反。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


def mc_multimeter(rng, cp, v):
    pools = [
        (["欧姆表刻度不均匀，越往左越密", "欧姆表使用前需机械调零与欧姆调零"],
         ["欧姆表刻度均匀", "欧姆表使用前无需调零"]),
        (["欧姆表的中值电阻等于其内阻", "换挡后需重新欧姆调零"],
         ["欧姆表的中值电阻等于表头内阻", "换挡后无需重新调零"]),
        (["用欧姆表测电阻时，待测电阻应与电路断开", "欧姆表红表笔接内部电源正极"],
         ["用欧姆表可带电测电阻", "欧姆表黑表笔接内部电源正极"]),
        (["多用电表测电压、电流时应选择合适量程", "测直流电压时红表笔接高电势处"],
         ["多用电表测电压无需选量程", "测直流电压时黑表笔接高电势处"]),
        (["用多用电表可判断二极管的正负极", "二极管正向电阻小、反向电阻大"],
         ["多用电表不能判断二极管极性", "二极管正反向电阻相同"]),
        (["欧姆表测电阻读数应乘以倍率", "指针指在刻度中央附近时读数较准确"],
         ["欧姆表读数无需乘倍率", "指针偏角越小读数越准确"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于多用电表的使用，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。欧姆挡先调零、后读数、乘倍率；红进黑出看极性。"
           "【得分点】欧姆表原理、调零、读数规则。【易错点】红黑表笔极性、换挡不调零。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


MC = [mc_series_parallel, mc_meter, mc_resistivity_exp, mc_multimeter]

# ================= 填空模板 =================
def f_current_def(rng, cp, v):
    q = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20])
    t = rng.choice([1, 2, 4, 5, 10])
    I = q / t
    stem = (f"一导体横截面在 ${fmt(t)}\\ \\mathrm{{s}}$ 内通过的电荷量为 ${fmt(q)}\\ \\mathrm{{C}}$，"
            f"则通过该导体的电流为 ____$\\ \\mathrm{{A}}$。")
    ans = f"${fmt(I)}$"
    ana = (f"解：$I=q/t={fmt(I)}\\ \\mathrm{{A}}$。【得分点】定义式。【易错点】电解液中电荷量是正负离子绝对值之和。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "current_def",
        "params": {"q": q, "t": t}, "expect": I, "token": fmt(I)}, ("基础", "基础")


def f_resist(rng, cp, v):
    rho = rng.choice([1.7, 2.8, 10, 110]) * 1e-8
    L = rng.choice([1, 2, 5, 10, 20, 50, 100])
    S = rng.choice([0.5, 1, 2]) * 1e-6
    R = rho * L / S
    stem = (f"一根导线长 ${fmt(L)}\\ \\mathrm{{m}}$、横截面积 ${fmt(S*1e6)}\\ \\mathrm{{mm^2}}$，材料电阻率约为 ${fmt(rho/1e-8)}\\times 10^{{-8}}\\ \\Omega\\cdot\\mathrm{{m}}$，"
            f"则这根导线的电阻约为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：$R=\\rho L/S={fmt(R)}\\ \\Omega$。【得分点】电阻定律、单位换算。【易错点】$\\mathrm{{mm^2}}$ 未换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "resist",
        "params": {"rho": rho, "L": L, "S": S}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def f_rho_from_r(rng, cp, v):
    d = rng.choice([0.4, 0.5, 0.6, 0.8]) * 1e-3
    L = rng.choice([0.5, 0.8, 1, 1.2])
    R = rng.choice([2, 3, 4, 5, 6, 8, 10])
    S = math.pi * d ** 2 / 4
    rho = R * S / L
    stem = (f"一金属丝直径 $d={fmt(d*1e3)}\\ \\mathrm{{mm}}$、长度 $L={fmt(L)}\\ \\mathrm{{m}}$，测得电阻 $R={fmt(R)}\\ \\Omega$，"
            f"则该金属的电阻率约为 ____$\\ \\Omega\\cdot\\mathrm{{m}}$。")
    ans = f"${sci(rho)}$"
    ana = (f"解：由 $R=\\rho\\dfrac{{L}}{{S}}$，$S=\\dfrac{{\\pi d^2}}{{4}}$，得 $\\rho=\\dfrac{{RS}}{{L}}={sci(rho)}\\ \\Omega\\cdot\\mathrm{{m}}$。"
           f"【得分点】合成式 $\\rho=\\pi d^2R/(4L)$。【易错点】直径当半径、$\\mathrm{{mm}}$ 未换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "rho_from_r",
        "params": {"R": R, "S": S, "L": L}, "expect": rho, "token": sci(rho)}, ("中档", "中档")


def f_parallel_r(rng, cp, v):
    R1 = rng.choice([2, 3, 4, 6, 8, 12])
    R2 = rng.choice([2, 3, 4, 6, 8, 12])
    R = R1 * R2 / (R1 + R2)
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 并联，则它们的总电阻为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：$R=\\dfrac{{R_1R_2}}{{R_1+R_2}}={fmt(R)}\\ \\Omega$。【得分点】并联公式。【易错点】直接相加。")
    return stem, ans, ana, None, svg_parallel(), {"kind": "formula", "formula": "parallel_r",
        "params": {"Rs": [R1, R2]}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def f_meter_v(rng, cp, v):
    Ig = rng.choice([1, 2, 5, 10]) * 1e-3
    Rg = rng.choice([50, 100, 200, 500])
    n = rng.choice([3, 5, 10, 20])
    R = (n - 1) * Rg
    stem = (f"一电流表表头满偏电流 $I_g={fmt(Ig*1e3)}\\ \\mathrm{{mA}}$、内阻 $R_g={fmt(Rg)}\\ \\Omega$，改装成量程为 ${fmt(n*Ig*Rg)}\\ \\mathrm{{V}}$ 的电压表，"
            f"需要串联的电阻为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：量程扩大 $n={fmt(n)}$ 倍，串联电阻 $R=(n-1)R_g={fmt(R)}\\ \\Omega$。【得分点】扩倍数、串联分压。【易错点】$(n-1)$ 写成 $n$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "meter_v",
        "params": {"n": n, "Rg": Rg}, "expect": R, "token": fmt(R)}, ("中档", "中档")


def f_div_i(rng, cp, v):
    I = rng.choice([1, 2, 3, 4, 6])
    R1 = rng.choice([2, 3, 4, 6])
    R2 = rng.choice([2, 3, 4, 6])
    I1 = I * R2 / (R1 + R2)
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 并联，干路电流为 ${fmt(I)}\\ \\mathrm{{A}}$，"
            f"则通过 $R_1$ 的电流为 ____$\\ \\mathrm{{A}}$。")
    ans = f"${fmt(I1)}$"
    ana = (f"解：并联分流，$I_1=I\\cdot\\dfrac{{R_2}}{{R_1+R_2}}={fmt(I1)}\\ \\mathrm{{A}}$。【得分点】分流公式、与电阻成反比。【易错点】把 $R_1$ 与 $R_2$ 的分流弄反。")
    return stem, ans, ana, None, svg_parallel(), {"kind": "formula", "formula": "div_i",
        "params": {"I": I, "R1": R1, "R2": R2}, "expect": I1, "token": fmt(I1)}, ("基础", "基础")


FILL = [f_current_def, f_resist, f_rho_from_r, f_parallel_r, f_meter_v, f_div_i]

# ================= 解答模板 =================
def p_meter_mod(rng, cp, v):
    Ig = rng.choice([1, 2, 5, 10]) * 1e-3
    Rg = rng.choice([50, 100, 200, 500])
    n = rng.choice([5, 10, 20])
    if v % 2 == 0:
        U = n * Ig * Rg
        R = (n - 1) * Rg
        stem = (f"一电流表表头满偏电流 $I_g={fmt(Ig*1e3)}\\ \\mathrm{{mA}}$、内阻 $R_g={fmt(Rg)}\\ \\Omega$。"
                f"求：（1）改装成量程为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电压表，需要串联多大的电阻？（2）改装后电压表的内阻为多少？")
        ans = f"（1）${fmt(R)}\\ \\Omega$；（2）${fmt(R + Rg)}\\ \\Omega$。"
        ana = (f"解：（1）量程扩大 $n=\\dfrac{{U}}{{I_gR_g}}={fmt(n)}$ 倍，串联电阻 $R=(n-1)R_g={fmt(R)}\\ \\Omega$。"
               f"（2）改装后电压表内阻 $R_V=R+R_g={fmt(R + Rg)}\\ \\Omega$。"
               f"【得分点】（1）扩倍数、串联分压（3 分）；（2）内阻相加（3 分）。【易错点】把 $(n-1)$ 写成 $n$；改装后内阻漏加 $R_g$。")
        check = {"kind": "formula", "formula": "meter_v", "params": {"n": n, "Rg": Rg}, "expect": R, "token": fmt(R)}
    else:
        I = n * Ig
        R = Rg / (n - 1)
        stem = (f"一电流表表头满偏电流 $I_g={fmt(Ig*1e3)}\\ \\mathrm{{mA}}$、内阻 $R_g={fmt(Rg)}\\ \\Omega$。"
                f"求：（1）改装成量程为 ${fmt(I*1e3)}\\ \\mathrm{{mA}}$ 的电流表，需要并联多大的电阻？（2）改装后电流表的内阻为多少？")
        ans = f"（1）${fmt(R)}\\ \\Omega$；（2）${fmt(R*Rg/(R+Rg))}\\ \\Omega$。"
        ana = (f"解：（1）量程扩大 $n={fmt(n)}$ 倍，并联电阻 $R=\\dfrac{{R_g}}{{n-1}}={fmt(R)}\\ \\Omega$。"
               f"（2）改装后电流表内阻为 $R$ 与 $R_g$ 并联：$R_A=\\dfrac{{RR_g}}{{R+R_g}}={fmt(R*Rg/(R+Rg))}\\ \\Omega$。"
               f"【得分点】（1）扩倍数、并联分流（3 分）；（2）并联求内阻（3 分）。【易错点】把 $R_g/(n-1)$ 写成 $(n-1)R_g$。")
        check = {"kind": "formula", "formula": "meter_i", "params": {"Rg": Rg, "n": n}, "expect": R, "token": fmt(R)}
    return stem, ans, ana, None, None, check, ("中档", "中档")


def p_resistivity_exp(rng, cp, v):
    d = rng.choice([0.4, 0.5, 0.6, 0.8]) * 1e-3
    L = rng.choice([0.5, 0.8, 1, 1.2])
    R = rng.choice([2, 3, 4, 5, 6, 8, 10])
    S = math.pi * d ** 2 / 4
    rho = R * S / L
    d_int = int(round(d * 1e3 * 10))
    d_mm = d_int // 10
    d_tenth = d_int % 10
    stem = (f"在“测量导体电阻率”实验中，用螺旋测微器测得金属丝直径为 ${fmt(d_mm)}.{fmt(d_tenth)}\\ \\mathrm{{mm}}$（已估读），"
            f"用毫米刻度尺测得金属丝有效长度 $L={fmt(L)}\\ \\mathrm{{m}}$，用伏安法测得金属丝电阻 $R={fmt(R)}\\ \\Omega$。"
            f"求：（1）金属丝的横截面积；（2）该金属的电阻率。")
    ans = f"（1）${sci(S)}\\ \\mathrm{{m^2}}$；（2）${sci(rho)}\\ \\Omega\\cdot\\mathrm{{m}}$。"
    ana = (f"解：（1）$S=\\dfrac{{\\pi d^2}}{{4}}=\\dfrac{{3.14\\times({fmt(d*1e3)}\\times 10^{{-3}})^2}}{{4}}={sci(S)}\\ \\mathrm{{m^2}}$。"
           f"（2）由 $R=\\rho\\dfrac{{L}}{{S}}$，$\\rho=\\dfrac{{RS}}{{L}}={sci(rho)}\\ \\Omega\\cdot\\mathrm{{m}}$。"
           f"【得分点】（1）面积公式、直径换算（3 分）；（2）合成式（3 分）。【易错点】直径当半径；$\\mathrm{{mm}}$ 未换算成 $\\mathrm{{m}}$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "rho_from_r",
        "params": {"R": R, "S": S, "L": L}, "expect": rho, "token": sci(rho)}, ("中档", "中档")


def p_multimeter_ohm(rng, cp, v):
    Rmid = rng.choice([10, 15, 20, 30])
    frac = rng.choice([2, 3, 4, 5])
    Rx = Rmid * (frac - 1)
    stem = (f"用多用电表欧姆挡（中值电阻为 ${fmt(Rmid)}\\ \\Omega$）测量一电阻，指针指在满偏电流的 $1/{fmt(frac)}$ 处。"
            f"求：（1）待测电阻的阻值；（2）若换用倍率更大的挡位，指针偏角将如何变化？")
    ans = f"（1）${fmt(Rx)}\\ \\Omega$；（2）偏角变小（指针向左偏）。".replace("（1）", "（1）")
    ans = f"（1）${fmt(Rx)}\\ \\Omega$；（2）偏角变小。"
    ana = (f"解：（1）欧姆表原理 $I=\\dfrac{{E}}{{R_中+R_x}}$，满偏时 $I_g=\\dfrac{{E}}{{R_中}}$，"
           f"指针在 $1/{fmt(frac)}$ 处时 $\\dfrac{{I}}{{I_g}}=\\dfrac{{R_中}}{{R_中+R_x}}=\\dfrac{{1}}{{{fmt(frac)}}}$，"
           f"得 $R_x=({fmt(frac)}-1)R_中={fmt(Rx)}\\ \\Omega$。"
           f"（2）换用更大倍率挡，中值电阻变大，同样 $R_x$ 下电流更小，指针偏角变小。"
           f"【得分点】（1）中值电阻关系式（4 分）；（2）倍率与偏角关系（2 分）。【易错点】把 $R_x=(n-1)R_中$ 的 $n$ 当成倍率挡倍数。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "product",
        "params": {"a": Rmid, "b": frac - 1}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def p_mixed_circuit(rng, cp, v):
    R1 = rng.choice([2, 3, 4, 6])
    R2 = rng.choice([2, 3, 4, 6])
    R3 = rng.choice([2, 3, 4, 6])
    Rp = R2 * R3 / (R2 + R3)
    R = R1 + Rp
    U = rng.choice([6, 12])
    I = U / R
    I2 = I * R3 / (R2 + R3)
    stem = (f"如图所示，电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$、$R_3={fmt(R3)}\\ \\Omega$ 的并联组合串联，"
            f"接在电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电源两端。求：（1）电路的总电阻；（2）干路电流；（3）通过 $R_2$ 的电流。")
    ans = f"（1）${fmt(R)}\\ \\Omega$；（2）${fmt(I)}\\ \\mathrm{{A}}$；（3）${fmt(I2)}\\ \\mathrm{{A}}$。"
    ana = (f"解：（1）$R_2$、$R_3$ 并联：$R_{{23}}=\\dfrac{{R_2R_3}}{{R_2+R_3}}={fmt(Rp)}\\ \\Omega$，总电阻 $R=R_1+R_{{23}}={fmt(R)}\\ \\Omega$。"
           f"（2）干路电流 $I=\\dfrac{{U}}{{R}}={fmt(I)}\\ \\mathrm{{A}}$。"
           f"（3）并联分流，$I_2=I\\cdot\\dfrac{{R_3}}{{R_2+R_3}}={fmt(I2)}\\ \\mathrm{{A}}$。"
           f"【得分点】（1）先并后串（3 分）；（2）欧姆定律（2 分）；（3）分流公式（2 分）。【易错点】混联简化顺序颠倒；分流电阻弄反。")
    return stem, ans, ana, None, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "resistor", "R1"),
                        ("top", 0.7, "resistor", "R2"),
                        ("bottom", 0.7, "resistor", "R3")],
                       caption="混联电路（R2、R3 并联后再与 R1 串联）"), {"kind": "formula", "formula": "sum2",
        "params": {"a": R1, "b": Rp}, "expect": R, "token": fmt(R)}, ("中档", "中档")


def p_ui_workpoint(rng, cp, v):
    U1 = rng.choice([2, 3, 4])
    I1 = rng.choice([0.2, 0.4])
    U2 = U1 * 2
    R0 = U1 / I1
    k = 0.5
    I2 = U2 / (R0 + k * U2)
    R2 = U2 / I2
    P2 = U2 * I2
    stem = (f"如图所示为某小灯泡的伏安特性曲线，曲线上 A 点坐标为 $({fmt(U1)}\\ \\mathrm{{V}},{fmt(I1)}\\ \\mathrm{{A}})$，B 点坐标为 $({fmt(U2)}\\ \\mathrm{{V}},{fmt(I2)}\\ \\mathrm{{A}})$。"
            f"求：（1）小灯泡在 B 点的电阻；（2）小灯泡在 B 点的实际功率。")
    ans = f"（1）${fmt(R2)}\\ \\Omega$；（2）${fmt(P2)}\\ \\mathrm{{W}}$。"
    ana = (f"解：（1）$R_B=\\dfrac{{U_B}}{{I_B}}=\\dfrac{{{fmt(U2)}}}{{{fmt(I2)}}}={fmt(R2)}\\ \\Omega$。"
           f"（2）$P_B=U_BI_B={fmt(U2)}\\times{fmt(I2)}={fmt(P2)}\\ \\mathrm{{W}}$。"
           f"【得分点】（1）$R=U/I$ 某点值（3 分）；（2）$P=UI$（3 分）。【易错点】用切线斜率求电阻；把 A 点功率当 B 点功率。")
    return stem, ans, ana, None, svg_ui_curve(U1, I1, U2, I2), {"kind": "formula", "formula": "quotient",
        "params": {"a": U2, "b": I2}, "expect": R2, "token": fmt(R2)}, ("中档", "中档")


def p_series_power(rng, cp, v):
    U = rng.choice([6, 12, 24])
    R1 = rng.choice([2, 3, 4, 6])
    R2 = rng.choice([2, 3, 4, 6])
    R = R1 + R2
    I = U / R
    P1 = I ** 2 * R1
    P2 = I ** 2 * R2
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 串联接在电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电源两端。"
            f"求：（1）电路中的电流；（2）$R_1$、$R_2$ 消耗的电功率各为多少？")
    ans = f"（1）${fmt(I)}\\ \\mathrm{{A}}$；（2）$R_1$ 消耗 ${fmt(P1)}\\ \\mathrm{{W}}$，$R_2$ 消耗 ${fmt(P2)}\\ \\mathrm{{W}}$。"
    ana = (f"解：（1）总电阻 $R=R_1+R_2={fmt(R)}\\ \\Omega$，电流 $I=\\dfrac{{U}}{{R}}={fmt(I)}\\ \\mathrm{{A}}$。"
           f"（2）$P_1=I^2R_1={fmt(P1)}\\ \\mathrm{{W}}$，$P_2=I^2R_2={fmt(P2)}\\ \\mathrm{{W}}$。"
           f"【得分点】（1）串联总电阻、欧姆定律（3 分）；（2）$P=I^2R$ 各 2 分。【易错点】串联功率按电压分配误算。")
    return stem, ans, ana, None, svg_series(), {"kind": "formula", "formula": "quotient",
        "params": {"a": U, "b": R}, "expect": I, "token": fmt(I)}, ("中档", "基础")


PROB = [p_meter_mod, p_resistivity_exp, p_multimeter_ohm, p_mixed_circuit,
        p_ui_workpoint, p_series_power]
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
