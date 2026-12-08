# -*- coding: utf-8 -*-
"""第十一章全库去重 · 数值重生与题干改写执行器（dedup_gen_ch11）

任务：packages/dedup-ch11.json 的 598 道替换题（全章 1344 道）。
方法：
(A) 数值重生（415 道）：下文数值模板自 gen_phys_bx3_ch11.py 逐字复制，
    公式/解析/校验口径与原模板完全一致，只拓宽 rng.choice 参数表。
    拓宽后的取值表（只取干净值：整数或一位小数；U-I 图点坐标保证
    R0=U1/I1 干净、R2=R0+U1 干净；电表改装要求 meter_i 的 R 为整数）：
    - 电阻 R：[2,3,4,5,6,7,8,9,10,12,15,18,20,24,30]（串/并联、填空并联）
      分压/分流/串联功率：[2,3,4,5,6,8,9,10,12,15]；混联：[2,3,4,5,6,8,9,12,15]
    - 电压 U：分压/功率 [6,9,12,18,24,36]；混联 [6,12,18,24]
    - 电流定义 q：单选 [2..30] 16 值、填空 [2..40] 18 值；t：[1,2,3,4,5,6,10,15,20]
    - 微观：n 系数 [1,1.5,2,2.5,3,4,5,6,8,10]，S [0.5,0.8,1,1.2,1.5,2,2.5,3] mm²，
      v [0.05,0.08,0.1,0.12,0.15,0.2,0.25,0.3,0.4,0.5] mm/s
    - 电阻定律：rho 系数 [1.7,2.8,5.6,10,44,110]×10^-8（铜/铝/钨/铁/康铜/镍铬），
      L [1,2,3,5,8,10,15,20,30,50,100] m，S [0.5,0.8,1,1.2,1.5,2,2.5,3] mm²
    - 电阻变化：k [2,3,4,5,6]，R0 [2,3,4,5,6,8,10,12,15,20]
    - 电表改装：Ig [1,2,3,5,10] mA，Rg 34 值（50~1000，覆盖 n-1=2..49 的整除情形），
      n [3,4,5,6,8,10,15,20,25,50]；改装电压表量程超过 100 V 的组合丢弃重抽
    - U-I 图：U1 [1,1.5,2,2.5,3,3.5,4,4.5,5,6,8] V，I1 [0.1,0.2,0.25,0.3,0.4,0.5,0.6,0.8,1.0] A
    - 电阻率实验：d [0.3..1.5] mm（一位小数），L [0.4,0.5,0.6,0.8,1,1.2,1.5,2] m，
      R [2,3,4,5,6,8,10,12,15] Ω
    - 欧姆表：Rmid [8,10,12,15,18,20,24,25,30,36,40,50,60,75,100,150] Ω，frac [2..10]
    重生时用确定性种子 Random(f"dedup11-{qid}-{attempt}") 反复调用模板，
    直到题干 exact（去空白）与 keeper 表、其余五章全部题干、旧 119 道向量
    题库、本章 keeper 及已生成新题均不重复，且难度/题型/有图与原题一致、
    token 命中答案+解析、LaTeX 平衡、禁词 0 命中。
(B) 题干改写（183 道概念题：多选 156 + 单选概念 27）：只改题干，选项/
    答案/解析/图不动。通用包装题干改写为“复习语境 + 本题 pool 主题”的
    具体题干（pool 由 (cpno + set序号) % 6 判定，与生成器一致，并用原
    pool 的正确选项文本逐题校验），题干含考点名因而全库唯一。
    CHECKS 不改（kind=fixed，token 仍在解析中）。
(C) 全新仿制：本章未用（(A)(B) 已覆盖全部 598 道）。

用法：python3 packages/dedup_gen_ch11.py
写出：packages/phys-bx3-ch11.json（只改 598 道替换题）、
      packages/verify_phys-bx3-ch11.py（只改 CHECKS 中 415 道 (A) 题的条目）。
随后请跑 python3 packages/verify_phys-bx3-ch11.py 验收。
"""
import json, math, os, random, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (E_CHARGE, fmt, sci, mcq_options, multi_options,
                         svg_plot, svg_circuit, FORBIDDEN)

# ================= 拓宽后的数值模板（自 gen_phys_bx3_ch11.py 逐字复制，仅拓宽 rng.choice 参数表） =================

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



def sc_current_def(rng, cp, v):
    q = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30])
    t = rng.choice([1, 2, 3, 4, 5, 6, 10, 15, 20])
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
    n = rng.choice([1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) * 1e28
    S = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3]) * 1e-6
    vv = rng.choice([0.05, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5]) * 1e-3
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
    rho = rng.choice([1.7, 2.8, 5.6, 10, 44, 110]) * 1e-8
    L = rng.choice([1, 2, 3, 5, 8, 10, 15, 20, 30, 50, 100])
    S = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3]) * 1e-6
    R = rho * L / S
    mat = {1.7: "铜", 2.8: "铝", 5.6: "钨", 10: "铁", 44: "康铜", 110: "镍铬合金"}[rho / 1e-8]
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
    k = rng.choice([2, 3, 4, 5, 6])
    R0 = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15, 20])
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
    R1 = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 20, 24, 30])
    R2 = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 20, 24, 30])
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
    R1 = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 20, 24, 30])
    R2 = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 20, 24, 30])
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
    U = rng.choice([6, 9, 12, 18, 24, 36])
    R1 = rng.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
    R2 = rng.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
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
    Ig = rng.choice([1, 2, 3, 5, 10]) * 1e-3
    Rg = rng.choice([50, 60, 80, 90, 95, 98, 100, 120, 150, 180, 190, 196, 200, 240, 250, 300, 350, 360, 380, 400, 475, 480, 490, 500, 570, 600, 700, 720, 760, 900, 950, 960, 980, 1000])
    n = rng.choice([3, 4, 5, 6, 8, 10, 15, 20, 25, 50])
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
    Ig = rng.choice([1, 2, 3, 5, 10]) * 1e-3
    Rg = rng.choice([50, 60, 80, 90, 95, 98, 100, 120, 150, 180, 190, 196, 200, 240, 250, 300, 350, 360, 380, 400, 475, 480, 490, 500, 570, 600, 700, 720, 760, 900, 950, 960, 980, 1000])
    n = rng.choice([3, 4, 5, 6, 8, 10, 15, 20, 25, 50])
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



def sc_ui_graph(rng, cp, v):
    U1 = rng.choice([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 8])
    I1 = rng.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0])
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



def f_current_def(rng, cp, v):
    q = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30, 36, 40])
    t = rng.choice([1, 2, 3, 4, 5, 6, 8, 10, 15, 20])
    I = q / t
    stem = (f"一导体横截面在 ${fmt(t)}\\ \\mathrm{{s}}$ 内通过的电荷量为 ${fmt(q)}\\ \\mathrm{{C}}$，"
            f"则通过该导体的电流为 ____$\\ \\mathrm{{A}}$。")
    ans = f"${fmt(I)}$"
    ana = (f"解：$I=q/t={fmt(I)}\\ \\mathrm{{A}}$。【得分点】定义式。【易错点】电解液中电荷量是正负离子绝对值之和。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "current_def",
        "params": {"q": q, "t": t}, "expect": I, "token": fmt(I)}, ("基础", "基础")



def f_resist(rng, cp, v):
    rho = rng.choice([1.7, 2.8, 5.6, 10, 44, 110]) * 1e-8
    L = rng.choice([1, 2, 3, 5, 8, 10, 15, 20, 30, 50, 100])
    S = rng.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3]) * 1e-6
    R = rho * L / S
    stem = (f"一根导线长 ${fmt(L)}\\ \\mathrm{{m}}$、横截面积 ${fmt(S*1e6)}\\ \\mathrm{{mm^2}}$，材料电阻率约为 ${fmt(rho/1e-8)}\\times 10^{{-8}}\\ \\Omega\\cdot\\mathrm{{m}}$，"
            f"则这根导线的电阻约为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：$R=\\rho L/S={fmt(R)}\\ \\Omega$。【得分点】电阻定律、单位换算。【易错点】$\\mathrm{{mm^2}}$ 未换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "resist",
        "params": {"rho": rho, "L": L, "S": S}, "expect": R, "token": fmt(R)}, ("基础", "基础")



def f_rho_from_r(rng, cp, v):
    d = rng.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.5]) * 1e-3
    L = rng.choice([0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5, 2])
    R = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15])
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
    R1 = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 20, 24, 30])
    R2 = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 20, 24, 30])
    R = R1 * R2 / (R1 + R2)
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 并联，则它们的总电阻为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：$R=\\dfrac{{R_1R_2}}{{R_1+R_2}}={fmt(R)}\\ \\Omega$。【得分点】并联公式。【易错点】直接相加。")
    return stem, ans, ana, None, svg_parallel(), {"kind": "formula", "formula": "parallel_r",
        "params": {"Rs": [R1, R2]}, "expect": R, "token": fmt(R)}, ("基础", "基础")



def f_meter_v(rng, cp, v):
    Ig = rng.choice([1, 2, 3, 5, 10]) * 1e-3
    Rg = rng.choice([50, 60, 80, 90, 95, 98, 100, 120, 150, 180, 190, 196, 200, 240, 250, 300, 350, 360, 380, 400, 475, 480, 490, 500, 570, 600, 700, 720, 760, 900, 950, 960, 980, 1000])
    n = rng.choice([3, 4, 5, 6, 8, 10, 15, 20, 25, 50])
    R = (n - 1) * Rg
    stem = (f"一电流表表头满偏电流 $I_g={fmt(Ig*1e3)}\\ \\mathrm{{mA}}$、内阻 $R_g={fmt(Rg)}\\ \\Omega$，改装成量程为 ${fmt(n*Ig*Rg)}\\ \\mathrm{{V}}$ 的电压表，"
            f"需要串联的电阻为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：量程扩大 $n={fmt(n)}$ 倍，串联电阻 $R=(n-1)R_g={fmt(R)}\\ \\Omega$。【得分点】扩倍数、串联分压。【易错点】$(n-1)$ 写成 $n$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "meter_v",
        "params": {"n": n, "Rg": Rg}, "expect": R, "token": fmt(R)}, ("中档", "中档")



def f_div_i(rng, cp, v):
    I = rng.choice([1, 2, 3, 4, 5, 6, 8, 10])
    R1 = rng.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
    R2 = rng.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
    I1 = I * R2 / (R1 + R2)
    stem = (f"电阻 $R_1={fmt(R1)}\\ \\Omega$ 与 $R_2={fmt(R2)}\\ \\Omega$ 并联，干路电流为 ${fmt(I)}\\ \\mathrm{{A}}$，"
            f"则通过 $R_1$ 的电流为 ____$\\ \\mathrm{{A}}$。")
    ans = f"${fmt(I1)}$"
    ana = (f"解：并联分流，$I_1=I\\cdot\\dfrac{{R_2}}{{R_1+R_2}}={fmt(I1)}\\ \\mathrm{{A}}$。【得分点】分流公式、与电阻成反比。【易错点】把 $R_1$ 与 $R_2$ 的分流弄反。")
    return stem, ans, ana, None, svg_parallel(), {"kind": "formula", "formula": "div_i",
        "params": {"I": I, "R1": R1, "R2": R2}, "expect": I1, "token": fmt(I1)}, ("基础", "基础")



def p_meter_mod(rng, cp, v):
    Ig = rng.choice([1, 2, 3, 5, 10]) * 1e-3
    Rg = rng.choice([50, 60, 80, 90, 95, 98, 100, 120, 150, 180, 190, 196, 200, 240, 250, 300, 350, 360, 380, 400, 475, 480, 490, 500, 570, 600, 700, 720, 760, 900, 950, 960, 980, 1000])
    n = rng.choice([5, 6, 10, 11, 20, 21, 25, 50])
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
    d = rng.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.5]) * 1e-3
    L = rng.choice([0.4, 0.5, 0.6, 0.8, 1, 1.2, 1.5, 2])
    R = rng.choice([2, 3, 4, 5, 6, 8, 10, 12, 15])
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
    Rmid = rng.choice([8, 10, 12, 15, 18, 20, 24, 25, 30, 36, 40, 50, 60, 75, 100, 150])
    frac = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10])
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
    R1 = rng.choice([2, 3, 4, 5, 6, 8, 9, 12, 15])
    R2 = rng.choice([2, 3, 4, 5, 6, 8, 9, 12, 15])
    R3 = rng.choice([2, 3, 4, 5, 6, 8, 9, 12, 15])
    Rp = R2 * R3 / (R2 + R3)
    R = R1 + Rp
    U = rng.choice([6, 12, 18, 24])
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
    U1 = rng.choice([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 8])
    I1 = rng.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0])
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
    U = rng.choice([6, 9, 12, 18, 24, 36])
    R1 = rng.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
    R2 = rng.choice([2, 3, 4, 5, 6, 8, 9, 10, 12, 15])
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



# ================= 概念题 pools（自 gen_phys_bx3_ch11.py 逐字复制，仅供方法 B 判定 pool 用） =================

POOLS_mc_series_parallel = [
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


POOLS_mc_meter = [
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


POOLS_mc_resistivity_exp = [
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


POOLS_mc_multimeter = [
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


POOLS_sc_concept_circuit = [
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


# ================= 方法 B：概念题题干改写 =================
# 每个 pool 一个主题短语（只描述本题正确选项涉及的主题，不复述正误判断，不泄露答案）。
MC_TOPICS = {
    "mc_series_parallel": [
        "串联电路的电流与总电阻",
        "并联电路的电压与总电阻",
        "串联分压与并联分流的大小关系",
        "串联与并联电路的总功率",
        "串联分压、并联分流的正反比关系",
        "混联电路的分析方法与电表接入的影响",
    ],
    "mc_meter": [
        "改装电压表与电流表的串并联接法",
        "改装电表的扩倍数与串并联电阻公式",
        "双量程电压表与改装电表的校准",
        "表头满偏电流、灵敏度与改装后内阻",
        "改装后电流表、电压表的内阻大小",
        "改装电表时表头参数与扩大量程的方法",
    ],
    "mc_resistivity_exp": [
        "测量电阻率需测的物理量与螺旋测微器读数",
        "电流表内外接法与滑动变阻器的接法选择",
        "试触法与电流表内外接法的测量误差",
        "金属丝有效长度与多次测量的作用",
        "伏安法测电阻的量程选择与实验前准备",
        "图像法求电阻与电阻率计算的有效数字",
    ],
    "mc_multimeter": [
        "欧姆表的刻度特点与调零",
        "欧姆表的中值电阻与换挡调零",
        "欧姆表测电阻的断电要求与表笔极性",
        "多用电表测电压、电流的量程与表笔接法",
        "多用电表判断二极管极性",
        "欧姆表的读数规则与指针位置",
    ],
}
SC_CONCEPT_TOPICS = [
    "部分电路欧姆定律的适用范围",
    "电阻率的影响因素",
    "电子定向移动速率、电流传导速率与电子热运动速率",
    "串联与并联电路的电流、电压规律",
    "电压表、电流表接入电路的要求",
    "超导现象的发生条件",
]
# 复习语境引导句（按套 A/B/C 轮换，含考点名以保证跨章唯一；只作语境，不改题意）。
FRAMES = [
    "在复习“{point}”时，同学们讨论了以下说法。",
    "在梳理“{point}”这一考点时，同学们归纳了以下说法。",
    "为巩固“{point}”这一考点的知识，同学们列出了以下说法。",
]

CONCEPT_MC = {"mc_series_parallel", "mc_meter", "mc_resistivity_exp", "mc_multimeter"}
NUMERIC_TEMPLATES = {
    "sc_current_def", "sc_micro", "sc_resist", "sc_resist_change",
    "sc_series_r", "sc_parallel_r", "sc_div_v", "sc_meter_v",
    "sc_meter_i", "sc_ui_graph",
    "f_current_def", "f_resist", "f_rho_from_r", "f_parallel_r",
    "f_meter_v", "f_div_i",
    "p_meter_mod", "p_resistivity_exp", "p_multimeter_ohm",
    "p_mixed_circuit", "p_ui_workpoint", "p_series_power",
}


def exact(s):
    return re.sub(r"\s+", "", str(s))


def norm(s):
    s = str(s).replace("$", " ")
    s = re.sub(r"\d+(\.\d+)?", "#", s)
    s = re.sub(r"\s+", "", s)
    return s


def forbidden_hits(*texts):
    return [b for b in FORBIDDEN if any(b in t for t in texts)]


def latex_ok(*texts):
    return all(t.count("$") % 2 == 0 for t in texts)


def main():
    HERE = os.path.dirname(os.path.abspath(__file__))
    pack_path = os.path.join(HERE, "phys-bx3-ch11.json")
    plan = json.load(open(os.path.join(HERE, "dedup-ch11.json"), encoding="utf-8"))
    pack = json.load(open(pack_path, encoding="utf-8"))
    keeper = json.load(open(os.path.join(HERE, "dedup-keeper-stems.json"), encoding="utf-8"))["stems"]
    others = []
    for n in ("ch9", "ch10", "ch12", "ch13", "cross"):
        others += json.load(open(os.path.join(HERE, f"phys-bx3-{n}.json"), encoding="utf-8"))
    vb_path = os.path.join(os.path.dirname(HERE), "www", "data", "questions", "vector-bank.json")
    vb = json.load(open(vb_path, encoding="utf-8")) if os.path.exists(vb_path) else []

    # ---- 判重集合：keeper 表 + 其余五章全部题干 + 旧 119 道题干 + 本章 keeper 题干 ----
    used = {exact(s) for s in keeper}
    used |= {exact(q["stem"]) for q in others}
    used |= {exact(q["stem"]) for q in vb}
    replace_ids = {r["qid"] for r in plan["replacements"]}
    used |= {exact(q["stem"]) for q in pack if q["id"] not in replace_ids}

    # ---- 读校验脚本的 CHECKS（JSON 对象） ----
    vpath = os.path.join(HERE, "verify_phys-bx3-ch11.py")
    vsrc = open(vpath, encoding="utf-8").read()
    cstart = vsrc.index("CHECKS = ") + len("CHECKS = ")
    dec = json.JSONDecoder()
    checks, cend_rel = dec.raw_decode(vsrc[cstart:])
    cend = cstart + cend_rel

    qmap = {q["id"]: q for q in pack}
    counts = {"A": 0, "B": 0, "C": 0, "skip": 0}
    failures = []
    attempts_total = 0

    for r in plan["replacements"]:
        qid = r["qid"]
        q = qmap[qid]
        tmpl = r["template"]
        if q["stem"] != r["old_stem"]:
            counts["skip"] += 1
            continue  # 已处理过（重跑本脚本时跳过）
        cpno = int(qid.split("-")[2])
        letter = q["set"].split("-")[-1]
        si = "ABC".index(letter)
        point = q["chapter"].split("考点：")[-1]
        pool_idx = (cpno + si) % 6

        if tmpl in CONCEPT_MC:
            # ---- (B) 多选概念题：只改题干 ----
            pools = globals()["POOLS_" + tmpl]
            pool = pools[pool_idx]
            corr = set(pool[0])
            opts = q.get("options") or []
            got = {o[3:].strip() for o, L in zip(opts, "ABCD") if L in q["answer"]}
            assert got == corr, (qid, "pool 不匹配", got, corr)
            topic = MC_TOPICS[tmpl][pool_idx]
            done = False
            for vi in range(3):
                stem = FRAMES[(si + vi) % 3].format(point=point) + f"关于{topic}，下列说法正确的有（ ）"
                if exact(stem) in used:
                    continue
                assert not forbidden_hits(stem) and latex_ok(stem), qid
                q["stem"] = stem
                used.add(exact(stem))
                counts["B"] += 1
                done = True
                break
            if not done:
                failures.append(qid)
        elif tmpl == "sc_concept_circuit":
            # ---- (B) 单选概念题：只改题干 ----
            pool = POOLS_sc_concept_circuit[pool_idx]
            corr_text = q["options"]["ABCD".index(q["answer"])][3:].strip()
            assert corr_text == pool[1], (qid, "pool 不匹配", corr_text, pool[1])
            topic = SC_CONCEPT_TOPICS[pool_idx]
            done = False
            for vi in range(3):
                stem = FRAMES[(si + vi) % 3].format(point=point) + f"关于{topic}，下列说法正确的是（ ）"
                if exact(stem) in used:
                    continue
                assert not forbidden_hits(stem) and latex_ok(stem), qid
                q["stem"] = stem
                used.add(exact(stem))
                counts["B"] += 1
                done = True
                break
            if not done:
                failures.append(qid)
        elif tmpl in NUMERIC_TEMPLATES:
            # ---- (A) 数值重生 ----
            fn = globals()[tmpl]
            ok = False
            for attempt in range(3000):
                attempts_total += 1
                rng = random.Random(f"dedup11-{qid}-{attempt}")
                try:
                    stem, ans, ana, opts, fig, check, diff = fn(rng, cpno, si)
                except AssertionError:
                    continue
                if (diff[0], diff[1]) != (q["difficulty"]["gaokao"], q["difficulty"]["school"]):
                    continue
                if exact(stem) in used:
                    continue
                if bool(fig) != bool(r["has_figure"]):
                    continue
                if check.get("kind") != "formula":
                    continue
                if check.get("formula") == "meter_i" and abs(check["expect"] - round(check["expect"])) > 1e-9:
                    continue  # 并联改装电阻要求整数
                m = re.search(r"量程为 \$([0-9.]+)\\ \\mathrm\{V\}\$", stem)
                if m and float(m.group(1)) > 100:
                    continue  # 改装电压表量程不超过原模板最大值 100 V
                texts = [stem, ans, ana] + (opts or [])
                if forbidden_hits(*texts):
                    continue
                if not latex_ok(*texts):
                    continue
                if norm(check["token"]) not in norm(ans + ana):
                    continue
                if q["type"] in ("单选", "多选"):
                    if not opts or len(opts) != 4:
                        continue
                    if len({o[3:].strip() for o in opts}) != 4:
                        continue
                q["stem"] = stem
                q["answer"] = ans
                q["analysis"] = ana
                if opts is not None:
                    q["options"] = opts
                if fig:
                    q["figure"] = fig
                elif "figure" in q:
                    del q["figure"]
                checks[qid] = check
                used.add(exact(stem))
                counts["A"] += 1
                ok = True
                break
            if not ok:
                failures.append(qid)
        else:
            failures.append(qid)

    # ---- 写回题库（只改 598 道替换题；其余题目逐字不动） ----
    with open(pack_path, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=2)

    # ---- 写回校验脚本 CHECKS（只替换该 JSON 对象段落，其余内容不动） ----
    new_checks = json.dumps(checks, ensure_ascii=False, indent=1)
    new_vsrc = vsrc[:cstart] + new_checks + vsrc[cend:]
    assert new_vsrc[cstart + len(new_checks):] == vsrc[cend:], "校验脚本 CHECKS 段落外内容被改动"
    with open(vpath, "w", encoding="utf-8") as f:
        f.write(new_vsrc)

    # ---- 去重自查 ----
    stems = [exact(q["stem"]) for q in pack]
    dup_groups = {}
    for q, s in zip(pack, stems):
        dup_groups.setdefault(s, []).append(q["id"])
    remaining_dups = {s: ids for s, ids in dup_groups.items() if len(ids) > 1}
    cross = []
    other_stems = {exact(q["stem"]) for q in others}
    keeper_set = {exact(s) for s in keeper}
    vb_stems = {exact(q["stem"]) for q in vb}
    for q in pack:
        s = exact(q["stem"])
        if s in other_stems:
            cross.append((q["id"], "与其他章题干重复"))
        elif s in vb_stems:
            cross.append((q["id"], "与旧 119 道向量题库题干重复"))
        elif q["id"] in replace_ids and s in keeper_set:
            cross.append((q["id"], "与 keeper 表题干重复"))
    bad = forbidden_hits(*[t for q in pack for t in (q["stem"], q["answer"], q["analysis"])])
    # 同一考点 3 套内完全相同题目（题干+选项+答案）
    seen, triple_dups = set(), []
    for q in pack:
        if q["id"] not in checks or checks[q["id"]].get("kind") != "formula":
            continue
        cp_key = "-".join(q["id"].split("-")[:3])
        k = cp_key + "|" + exact(q["stem"]) + "|" + "|".join(sorted(q.get("options") or [])) + "|" + exact(q["answer"])
        if k in seen:
            triple_dups.append(q["id"])
        seen.add(k)

    summary = {
        "chapter": "ch11",
        "total": len(pack),
        "distinct_stems": len(set(stems)),
        "replaced": counts,
        "failures": failures,
        "attempts_total": attempts_total,
        "remaining_dup_groups_in_chapter": {s[:60]: ids for s, ids in remaining_dups.items()},
        "cross_chapter_issues": cross,
        "same_checkpoint_triple_dups": triple_dups,
        "forbidden_hits_in_pack": bad,
        "checks_entries": len(checks),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    with open("/tmp/dedup_ch11_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    if failures or remaining_dups or cross or triple_dups or bad:
        print("注意：存在未解决项，见上方 summary。")
        sys.exit(2)
    print("去重完成：本章不同题干数 = %d / %d" % (len(set(stems)), len(pack)))


if __name__ == "__main__":
    main()
