# -*- coding: utf-8 -*-
"""生成物理必修三向量题库·第十二章：67考点 x 3套 x 8道 = 1608道。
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
CHAPTER = "第十二章 电能 能量守恒定律"
PKG_NAME = "phys-bx3-ch12"
TITLE = "物理必修三向量题库·第十二章 电能 能量守恒定律"

CPS = [c for c in json.load(open(os.path.join(OUT, "phys_bx3_checkpoints.json"), encoding="utf-8"))
       if c["chapter"] == CHAPTER]


def seed(cp, letter, slot):
    return random.Random(zlib.crc32(f"PHY-BX3-{cp:03d}-{letter}-{slot}".encode()))


def reg(qid, check):
    CHECKS[qid] = check


def svg_ui_source(E, r, I1, U1, I2, U2, w=520, h=360):
    """电源 U-I 图像：U=E-Ir 直线，标两点。"""
    Imax = E / r
    xs = [0, Imax]
    ys = [E, 0]
    return svg_plot([{"xs": xs, "ys": ys, "color": "#2563eb", "width": 2.5, "label": "U=E-Ir",
                      "label_at": (Imax * 0.55, E * 0.55)}],
                    (0, Imax * 1.15), (0, E * 1.15),
                    xticks=[0, I1, I2], yticks=[0, U1, U2, E],
                    marks=[(I1, U1, "A", 8, -8), (I2, U2, "B", 8, -8)],
                    xlabel="I/A", ylabel="U/V", note="电源的 U-I 图像（纵轴表示路端电压）")


def svg_bulb_curve(U0, I0, w=520, h=360):
    """小灯泡伏安特性曲线（过原点上凸曲线），标工作点。"""
    R0 = U0 / I0
    k = 0.4
    xs = [i * U0 * 1.2 / 40 for i in range(41)]
    ys = [x / (R0 + k * x) if (R0 + k * x) > 0 else 0 for x in xs]
    return svg_plot([{"xs": xs, "ys": ys, "color": "#dc2626", "width": 2.5, "label": "小灯泡",
                      "label_at": (U0 * 0.8, max(ys) * 0.85)}],
                    (0, U0 * 1.3), (0, max(ys) * 1.25),
                    xticks=[0, U0], yticks=[0, I0],
                    marks=[(U0, I0, "工作点", 8, -8)],
                    xlabel="U/V", ylabel="I/A", note="小灯泡的伏安特性曲线")

# ================= 单选模板 =================
def sc_power_ui(rng, cp, v):
    U = rng.choice([3, 6, 12, 24, 36, 220])
    I = rng.choice([0.5, 1, 2, 3, 5, 10])
    P = U * I
    stem = (f"一用电器两端电压为 ${fmt(U)}\\ \\mathrm{{V}}$，通过的电流为 ${fmt(I)}\\ \\mathrm{{A}}$，"
            f"则该用电器的电功率为（ ）")
    corr = f"${fmt(P)}\\ \\mathrm{{W}}$"
    dist = [f"${fmt(P*2)}\\ \\mathrm{{W}}$", f"${fmt(P/2)}\\ \\mathrm{{W}}$", f"${fmt(P*10)}\\ \\mathrm{{W}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $P=UI={fmt(U)}\\times{fmt(I)}={fmt(P)}\\ \\mathrm{{W}}$。"
           f"【得分点】$P=UI$ 适用一切电路。【易错点】把 $P=UI$ 与 $P=I^2R$ 适用范围混淆。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "power_ui",
        "params": {"U": U, "I": I}, "expect": P, "token": fmt(P)}, ("基础", "基础")


def sc_joule(rng, cp, v):
    I = rng.choice([1, 2, 3, 4, 5])
    R = rng.choice([2, 3, 4, 5, 6, 10])
    t = rng.choice([10, 30, 60, 120])
    Q = I ** 2 * R * t
    stem = (f"一电阻为 ${fmt(R)}\\ \\Omega$ 的导体通过电流 ${fmt(I)}\\ \\mathrm{{A}}$，通电 ${fmt(t)}\\ \\mathrm{{s}}$ 后产生的热量为（ ）")
    corr = f"${fmt(Q)}\\ \\mathrm{{J}}$"
    dist = [f"${fmt(Q*2)}\\ \\mathrm{{J}}$", f"${fmt(Q/2)}\\ \\mathrm{{J}}$", f"${fmt(Q*3)}\\ \\mathrm{{J}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由焦耳定律 $Q=I^2Rt={fmt(I)}^2\\times{fmt(R)}\\times{fmt(t)}={fmt(Q)}\\ \\mathrm{{J}}$。"
           f"【得分点】$Q=I^2Rt$、$I^2$ 平方。【易错点】$I$ 漏平方；把 $Q=UIt$ 用于非纯电阻算热量。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "joule",
        "params": {"I": I, "R": R, "t": t}, "expect": Q, "token": fmt(Q)}, ("基础", "基础")


def sc_closed_i(rng, cp, v):
    E = rng.choice([3, 6, 9, 12, 24])
    R = rng.choice([2, 4, 5, 8, 10, 11, 22])
    r = rng.choice([1, 2])
    I = E / (R + r)
    stem = (f"一电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，外电路电阻 $R={fmt(R)}\\ \\Omega$，"
            f"则电路中的电流为（ ）")
    corr = f"${fmt(I)}\\ \\mathrm{{A}}$"
    dist = [f"${fmt(E/R)}\\ \\mathrm{{A}}$", f"${fmt(I*3)}\\ \\mathrm{{A}}$", f"${fmt(I/2)}\\ \\mathrm{{A}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由闭合电路欧姆定律 $I=\\dfrac{{E}}{{R+r}}=\\dfrac{{{fmt(E)}}}{{{fmt(R)}+{fmt(r)}}}={fmt(I)}\\ \\mathrm{{A}}$。"
           f"【得分点】分母 $R+r$、能量守恒推导。【易错点】漏掉内阻 $r$。")
    return stem, ans, ana, opts, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.5, "resistor", "R"),
                        ("bottom", 0.5, "switch", "S")],
                       caption="闭合电路"), {"kind": "formula", "formula": "closed_i",
        "params": {"E": E, "R": R, "r": r}, "expect": I, "token": fmt(I)}, ("基础", "基础")


def sc_terminal_u(rng, cp, v):
    E = rng.choice([6, 9, 12, 24])
    I = rng.choice([1, 2])
    r = rng.choice([1, 2])
    U = E - I * r
    stem = (f"一电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，电路中电流为 ${fmt(I)}\\ \\mathrm{{A}}$，"
            f"则路端电压为（ ）")
    corr = f"${fmt(U)}\\ \\mathrm{{V}}$"
    dist = [f"${fmt(E)}\\ \\mathrm{{V}}$", f"${fmt(E+I*r)}\\ \\mathrm{{V}}$", f"${fmt(U/2)}\\ \\mathrm{{V}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：由 $U=E-Ir={fmt(E)}-{fmt(I)}\\times{fmt(r)}={fmt(U)}\\ \\mathrm{{V}}$。"
           f"【得分点】$U=E-Ir$、内电压 $Ir$。【易错点】把路端电压当成电动势；$Ir$ 符号弄反。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "terminal_u",
        "params": {"E": E, "I": I, "r": r}, "expect": U, "token": fmt(U)}, ("基础", "基础")


def sc_pmax(rng, cp, v):
    E = rng.choice([6, 12, 24])
    r = rng.choice([1, 2, 3, 4])
    Pmax = E ** 2 / (4 * r)
    stem = (f"一电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，当外电阻等于内阻时电源输出功率最大，"
            f"则最大输出功率为（ ）")
    corr = f"${fmt(Pmax)}\\ \\mathrm{{W}}$"
    dist = [f"${fmt(Pmax*2)}\\ \\mathrm{{W}}$", f"${fmt(Pmax/2)}\\ \\mathrm{{W}}$", f"${fmt(E**2/r)}\\ \\mathrm{{W}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：$R=r$ 时输出功率最大，$P_{{\\max}}=\\dfrac{{E^2}}{{4r}}=\\dfrac{{{fmt(E)}^2}}{{4\\times{fmt(r)}}}={fmt(Pmax)}\\ \\mathrm{{W}}$。"
           f"【得分点】最大条件 $R=r$、公式 $E^2/4r$。【易错点】把 $P_{{\\max}}$ 写成 $E^2/r$；外电阻不可变时 $R=r$ 不成立。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "pmax",
        "params": {"E": E, "r": r}, "expect": Pmax, "token": fmt(Pmax)}, ("中档", "中档")


def sc_efficiency(rng, cp, v):
    R = rng.choice([2, 3, 4, 6, 9])
    r = rng.choice([1, 2, 3])
    eff = R / (R + r)
    stem = (f"一电源内阻 $r={fmt(r)}\\ \\Omega$，外电路电阻 $R={fmt(R)}\\ \\Omega$，则该电源的效率为（ ）")
    corr = f"${fmt(eff*100)}\\%$"
    dist = [f"${fmt(100-eff*100+10)}\\%$", f"${fmt(eff*100/2)}\\%$", f"${fmt(100)}\\%$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：电源效率 $\\eta=\\dfrac{{P_出}}{{P_总}}=\\dfrac{{R}}{{R+r}}=\\dfrac{{{fmt(R)}}}{{{fmt(R)}+{fmt(r)}}}={fmt(eff)}={fmt(eff*100)}\\%$。"
           f"【得分点】$\\eta=R/(R+r)$、随 $R$ 增大而增大。【易错点】把效率写成 $r/(R+r)$。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "eff",
        "params": {"R": R, "r": r}, "expect": eff, "token": fmt(eff * 100)}, ("中档", "基础")


def sc_motor(rng, cp, v):
    U = rng.choice([24, 36, 220])
    I = rng.choice([1, 2, 3])
    R = rng.choice([1, 2, 4])
    Pout = U * I - I ** 2 * R
    stem = (f"一台直流电动机接在电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电源上，工作电流为 ${fmt(I)}\\ \\mathrm{{A}}$，线圈电阻为 ${fmt(R)}\\ \\Omega$，"
            f"则该电动机输出的机械功率为（ ）")
    corr = f"${fmt(Pout)}\\ \\mathrm{{W}}$"
    dist = [f"${fmt(U*I)}\\ \\mathrm{{W}}$", f"${fmt(Pout+10)}\\ \\mathrm{{W}}$", f"${fmt(Pout*3)}\\ \\mathrm{{W}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：输入功率 $P_入=UI={fmt(U*I)}\\ \\mathrm{{W}}$，热功率 $P_热=I^2R={fmt(I**2*R)}\\ \\mathrm{{W}}$，"
           f"输出机械功率 $P_出=P_入-P_热={fmt(Pout)}\\ \\mathrm{{W}}$。"
           f"【得分点】非纯电阻能量关系 $UI=I^2R+P_出$。【易错点】把 $P=UI$ 当成热功率；电动机卡住时才按纯电阻算。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "motor_out",
        "params": {"U": U, "I": I, "R": R}, "expect": Pout, "token": fmt(Pout)}, ("中档", "中档")


def sc_dynamic_concept(rng, cp, v):
    pools = [
        ("如图所示，滑动变阻器滑片向右移动使接入电阻增大，则下列说法正确的是（ ）",
         "干路电流减小，路端电压增大，小灯泡变暗",
         ["干路电流增大，路端电压减小", "干路电流不变，路端电压不变", "小灯泡变亮"]),
        ("如图所示，开关 S 闭合后与闭合前相比，下列说法正确的是（ ）",
         "外电阻减小，干路电流增大，路端电压减小",
         ["外电阻增大，干路电流减小", "路端电压增大", "电源电动势增大"]),
        ("关于电路动态分析的“串反并同”结论，下列说法正确的是（ ）",
         "与变化电阻串联的元件电流、电压变化与之相反，并联的则相同",
         ["串联的与之相同，并联的与之相反", "该结论适用于一切电路", "该结论与电阻变化方向无关"]),
        ("如图所示，一电阻与灯泡并联，断开该电阻所在支路后，灯泡亮度将（ ）",
         "变亮（外电阻增大，干路电流减小，灯泡分得电压增大）",
         ["变暗", "不变", "先变亮后变暗"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】程序法推理链：$R\\to I\\to U_内\\to U_外\\to$ 支路。【易错点】跳过路端电压直接判断支路；“串反并同”用错对象。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("中档", "中档")


def sc_cap_circuit(rng, cp, v):
    C = rng.choice([2, 4, 5, 10]) * 1e-6
    R = rng.choice([2, 3, 4, 5])
    I = rng.choice([1, 2])
    U = I * R
    Q = C * U
    stem = (f"如图所示，电容器 $C={fmt(C*1e6)}\\mu\\mathrm{{F}}$ 与电阻 $R={fmt(R)}\\ \\Omega$ 并联，电路稳定时通过 $R$ 的电流为 ${fmt(I)}\\ \\mathrm{{A}}$，"
            f"则电容器所带电荷量为（ ）")
    corr = f"${sci(Q)}\\ \\mathrm{{C}}$"
    dist = [f"${sci(Q*2)}\\ \\mathrm{{C}}$", f"${sci(Q/2)}\\ \\mathrm{{C}}$", f"${sci(Q*10)}\\ \\mathrm{{C}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：电路稳定时电容器所在支路无电流，电容器两端电压等于 $R$ 两端电压 $U=IR={fmt(U)}\\ \\mathrm{{V}}$，"
           f"$Q=CU={fmt(C*1e6)}\\times 10^{{-6}}\\times{fmt(U)}={sci(Q)}\\ \\mathrm{{C}}$。"
           f"【得分点】稳态断路、$U_C$ 等于并联部分电压。【易错点】把电容器电压当成电源电动势。")
    return stem, ans, ana, opts, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.5, "resistor", "R"),
                        ("right", 0.5, "capacitor", "C")],
                       caption="含容电路（稳态）"), {"kind": "formula", "formula": "cap_q",
        "params": {"C": C, "U": U}, "expect": Q, "token": sci(Q)}, ("中档", "中档")


def sc_fault(rng, cp, v):
    pools = [
        ("如图所示，闭合开关后灯泡不亮，电流表示数为零，电压表示数接近电源电动势，则电路故障可能是（ ）",
         "灯泡所在支路断路",
         ["灯泡短路", "电流表短路", "电源内阻过大"]),
        ("如图所示，闭合开关后电流表示数很大，灯泡不亮，则电路故障可能是（ ）",
         "灯泡短路",
         ["灯泡断路", "开关断路", "电压表断路"]),
        ("如图所示，电压表示数为零，电流表示数不为零，则故障可能是（ ）",
         "电压表短路或电压表所并联部分短路",
         ["电压表断路", "干路断路", "电源损坏"]),
        ("用多用电表欧姆挡检测电路故障时，下列操作正确的是（ ）",
         "应先断开电源，再逐段测量",
         ["带电测量", "直接测量带电元件", "无需断开电源"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】断路、短路的电表示数特征。【易错点】电压表示数接近电动势即所并联之外断路；电流大即短路。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_emf_exp(rng, cp, v):
    pools = [
        ("在“测量电源电动势和内阻”实验中，下列说法正确的是（ ）",
         "实验原理是 $U=E-Ir$，由 $U$-$I$ 图像的纵轴截距与斜率绝对值求 $E$、$r$",
         ["实验原理是 $I=E/(R+r)$，由 $R$-$I$ 图像求解", "纵轴截距是内阻", "斜率是电动势"]),
        ("关于 $U$-$I$ 图像纵轴不从零开始的处理，下列说法正确的是（ ）",
         "纵轴截距仍为电动势，斜率绝对值仍为内阻，图像不必过原点",
         ["纵轴截距不再是电动势", "斜率不再是内阻", "图像必须过原点才可处理"]),
        ("关于伏安法测 $E$、$r$ 的误差，下列说法正确的是（ ）",
         "电流表外接（相对电源）时，测得电动势偏小、内阻偏小",
         ["电流表外接时电动势偏大", "电流表外接时内阻偏大", "伏安法测 $E$、$r$ 没有系统误差"]),
        ("关于安阻法、伏阻法测 $E$、$r$，下列说法正确的是（ ）",
         "安阻法用电流表与电阻箱，伏阻法用电压表与电阻箱，均可由图像求 $E$、$r$",
         ["安阻法用电压表", "伏阻法用电流表", "安阻法、伏阻法无法测内阻"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】$U=E-Ir$、图像截距斜率、误差分析。【易错点】截距斜率对应关系记反；内外接相对对象弄错。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("中档", "中档")


SC = [sc_power_ui, sc_joule, sc_closed_i, sc_terminal_u, sc_pmax, sc_efficiency,
      sc_motor, sc_dynamic_concept, sc_cap_circuit, sc_fault, sc_emf_exp]

# ================= 多选模板 =================
def mc_closed(rng, cp, v):
    pools = [
        (["电动势在数值上等于电源没有接入电路时两极间的电压", "电动势由电源本身决定，与外电路无关"],
         ["电动势就是路端电压", "电动势随外电阻增大而增大"]),
        (["闭合电路中电流 $I=E/(R+r)$", "路端电压 $U=E-Ir$，随外电阻增大而增大"],
         ["闭合电路中电流 $I=E/R$", "路端电压随外电阻增大而减小"]),
        (["外电路断开时路端电压等于电动势", "外电路短路时电流最大、路端电压为零"],
         ["外电路断开时路端电压为零", "外电路短路时路端电压等于电动势"]),
        (["电源 $U$-$I$ 图像的纵轴截距为电动势", "电源 $U$-$I$ 图像斜率的绝对值为内阻"],
         ["电源 $U$-$I$ 图像纵轴截距为内阻", "电源 $U$-$I$ 图像斜率为电动势"]),
        (["内阻消耗功率 $P_r=I^2r$", "电源总功率 $P_总=EI$"],
         ["内阻消耗功率 $P_r=UI$", "电源总功率 $P_总=I^2R$"]),
        (["两不同电源 $U$-$I$ 图像交点处路端电压与电流相同", "电动势越大，$U$-$I$ 图像纵轴截距越大"],
         ["两电源图像交点处电动势相同", "内阻越大图像越平缓"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于闭合电路欧姆定律，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。$E$、$r$ 是电源的属性，$U$、$I$ 随外电路变。"
           "【得分点】电动势、闭合电路欧姆定律、$U$-$I$ 图像。【易错点】把路端电压当电动势。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_power_eff(rng, cp, v):
    pools = [
        (["电源输出功率 $P_出=UI$，随外电阻 $R$ 先增大后减小", "当 $R=r$ 时电源输出功率最大"],
         ["电源输出功率随 $R$ 单调增大", "当 $R=0$ 时电源输出功率最大"]),
        (["电源效率 $\\eta=R/(R+r)$，随 $R$ 增大而增大", "电源输出功率最大时效率为 $50\\%$"],
         ["电源效率随 $R$ 增大而减小", "电源输出功率最大时效率为 $100\\%$"]),
        (["用电器获得最大功率的条件是其电阻等于电源内阻（纯电阻）", "电动机正常工作时不是纯电阻电路"],
         ["用电器电阻越大获得功率越大", "电动机工作时可用 $P=I^2R$ 算总功率"]),
        (["纯电阻电路中 $P=UI=I^2R=U^2/R$ 都成立", "非纯电阻电路中 $P=UI$ 仍成立"],
         ["非纯电阻电路中 $P=I^2R$ 算总功率", "纯电阻电路中 $P=UI$ 不成立"]),
        (["焦耳热 $Q=I^2Rt$ 适用于一切电路的发热计算", "电功 $W=UIt$ 适用于一切电路"],
         ["焦耳热只适用于纯电阻电路", "电功只适用于纯电阻电路"]),
        (["额定功率是用电器正常工作时的功率", "实际功率由实际电压决定，可大于或小于额定功率"],
         ["额定功率是实际功率的最大值", "实际功率总等于额定功率"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电路的功率与效率，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。$P_出$ 有峰值、$\\eta$ 单调增，两者不要混淆。"
           "【得分点】最大功率条件、效率公式、纯/非纯电阻。【易错点】最大功率时效率只有一半。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


def mc_dynamic(rng, cp, v):
    pools = [
        (["程序法：先判断外电阻变化，再推电流、内电压、路端电压，最后推支路", "外电阻增大时，干路电流减小、路端电压增大"],
         ["程序法可跳过路端电压直接判断支路", "外电阻增大时干路电流增大"]),
        (["“串反并同”：与变化电阻串联的元件变化与之相反，并联的相同", "极限法可把滑动变阻器滑到两端判断"],
         ["“串反并同”中串联的与之相同", "极限法不能用于动态分析"]),
        (["电表示数变化量分析可用 $\\Delta U/\\Delta I$ 结合图像", "灯泡亮度由实际功率决定"],
         ["电表示数变化量与电阻无关", "灯泡亮度由额定功率决定"]),
        (["含电容器的动态电路中，电容器电压随并联部分电压变化", "开关通断会改变电路结构，需重新分析"],
         ["含电容器电路动态分析与普通电路相同", "开关通断不影响电路"]),
        (["滑动变阻器滑片移动时，接入电路的电阻连续变化", "动态分析中电源电动势与内阻视为不变"],
         ["滑片移动时接入电阻突变", "动态分析中电源电动势会变化"]),
        (["电压表内阻很大，并联时可近似认为不影响电路", "电流表内阻很小，串联时可近似认为不影响电路"],
         ["电压表内阻很小", "电流表内阻很大"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电路的动态分析，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。程序法是通用链，结论法是快捷法，两者要会互相验证。"
           "【得分点】程序法、串反并同、极限法。【易错点】结论法适用对象弄错。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


def mc_fault_exp(rng, cp, v):
    pools = [
        (["断路时，断路处电流为零、电压表示数可能接近电动势", "短路时，短路处电流很大、电压为零"],
         ["断路时电流很大", "短路时电流为零"]),
        (["电流表逐段检测法可定位断路点", "用多用电表欧姆挡检测时应断开电源"],
         ["电流表检测法不能定位故障", "用欧姆挡检测可带电操作"]),
        (["伏安法测 $E$、$r$ 时，电流表外接测得 $E$、$r$ 均偏小", "安阻法、伏阻法也可测 $E$、$r$"],
         ["伏安法测 $E$、$r$ 时电流表外接测得值偏大", "安阻法不能测内阻"]),
        (["定值电阻在测 $E$、$r$ 实验中可保护电路、减小误差", "器材选择应使电表示数在量程的 $1/3$ 以上"],
         ["定值电阻在实验中没有作用", "器材选择无需考虑量程"]),
        (["小灯泡伏安特性曲线是曲线，因为灯丝电阻随温度升高而增大", "由曲线可求某电压下灯丝电阻"],
         ["小灯泡伏安特性曲线是直线", "由曲线不能求电阻"]),
        (["能源利用效率越高，能源浪费越少", "节约用电与安全用电都是能源可持续发展的要求"],
         ["能源利用效率与浪费无关", "节约用电不属于可持续发展"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于电路故障与实验、能源，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。故障看电表、实验看原理、能源看效率。"
           "【得分点】断路短路特征、测 $E$/$r$ 误差、伏安特性曲线。【易错点】误差方向、曲线读数。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


MC = [mc_closed, mc_power_eff, mc_dynamic, mc_fault_exp]

# ================= 填空模板 =================
def f_power_ui(rng, cp, v):
    U = rng.choice([3, 6, 12, 24, 36, 220])
    I = rng.choice([0.5, 1, 2, 3, 5, 10])
    P = U * I
    stem = (f"一用电器两端电压为 ${fmt(U)}\\ \\mathrm{{V}}$，通过的电流为 ${fmt(I)}\\ \\mathrm{{A}}$，"
            f"则该用电器的电功率为 ____$\\ \\mathrm{{W}}$。")
    ans = f"${fmt(P)}$"
    ana = (f"解：$P=UI={fmt(P)}\\ \\mathrm{{W}}$。【得分点】$P=UI$。【易错点】适用范围。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "power_ui",
        "params": {"U": U, "I": I}, "expect": P, "token": fmt(P)}, ("基础", "基础")


def f_joule(rng, cp, v):
    I = rng.choice([1, 2, 3, 4, 5])
    R = rng.choice([2, 3, 4, 5, 6, 10])
    t = rng.choice([10, 30, 60, 120])
    Q = I ** 2 * R * t
    stem = (f"一电阻为 ${fmt(R)}\\ \\Omega$ 的导体通过电流 ${fmt(I)}\\ \\mathrm{{A}}$，通电 ${fmt(t)}\\ \\mathrm{{s}}$ 后产生的热量为 ____$\\ \\mathrm{{J}}$。")
    ans = f"${fmt(Q)}$"
    ana = (f"解：$Q=I^2Rt={fmt(Q)}\\ \\mathrm{{J}}$。【得分点】焦耳定律。【易错点】$I$ 漏平方。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "joule",
        "params": {"I": I, "R": R, "t": t}, "expect": Q, "token": fmt(Q)}, ("基础", "基础")


def f_closed_i(rng, cp, v):
    E = rng.choice([3, 6, 9, 12, 24])
    R = rng.choice([2, 4, 5, 8, 10, 11, 22])
    r = rng.choice([1, 2])
    I = E / (R + r)
    stem = (f"一电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，外电路电阻 $R={fmt(R)}\\ \\Omega$，"
            f"则电路中的电流为 ____$\\ \\mathrm{{A}}$。")
    ans = f"${fmt(I)}$"
    ana = (f"解：$I=E/(R+r)={fmt(I)}\\ \\mathrm{{A}}$。【得分点】分母 $R+r$。【易错点】漏内阻。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "closed_i",
        "params": {"E": E, "R": R, "r": r}, "expect": I, "token": fmt(I)}, ("基础", "基础")


def f_terminal_u(rng, cp, v):
    E = rng.choice([6, 9, 12, 24])
    I = rng.choice([1, 2])
    r = rng.choice([1, 2])
    U = E - I * r
    stem = (f"一电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，电路中电流为 ${fmt(I)}\\ \\mathrm{{A}}$，"
            f"则路端电压为 ____$\\ \\mathrm{{V}}$。")
    ans = f"${fmt(U)}$"
    ana = (f"解：$U=E-Ir={fmt(U)}\\ \\mathrm{{V}}$。【得分点】$U=E-Ir$。【易错点】符号。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "terminal_u",
        "params": {"E": E, "I": I, "r": r}, "expect": U, "token": fmt(U)}, ("基础", "基础")


def f_pmax(rng, cp, v):
    E = rng.choice([6, 12, 24])
    r = rng.choice([1, 2, 3, 4])
    Pmax = E ** 2 / (4 * r)
    stem = (f"一电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，当外电阻等于内阻时电源输出功率最大，"
            f"则最大输出功率为 ____$\\ \\mathrm{{W}}$。")
    ans = f"${fmt(Pmax)}$"
    ana = (f"解：$P_{{\\max}}=E^2/(4r)={fmt(Pmax)}\\ \\mathrm{{W}}$。【得分点】最大条件与公式。【易错点】写成 $E^2/r$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "pmax",
        "params": {"E": E, "r": r}, "expect": Pmax, "token": fmt(Pmax)}, ("中档", "中档")


def f_cap_dq(rng, cp, v):
    C = rng.choice([2, 4, 5, 10, 20]) * 1e-6
    dU = rng.choice([5, 10, 20, 50])
    dQ = C * dU
    stem = (f"一电容器电容为 ${fmt(C*1e6)}\\mu\\mathrm{{F}}$，两极板间电压变化了 ${fmt(dU)}\\ \\mathrm{{V}}$，"
            f"则电容器带电荷量的变化量为 ____$\\ \\mathrm{{C}}$。")
    ans = f"${sci(dQ)}$"
    ana = (f"解：$\\Delta Q=C\\Delta U={sci(dQ)}\\ \\mathrm{{C}}$。【得分点】$\\Delta Q=C\\Delta U$。【易错点】$\\mu\\mathrm{{F}}$ 换算。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "dq",
        "params": {"C": C, "dU": dU}, "expect": dQ, "token": sci(dQ)}, ("中档", "基础")


FILL = [f_power_ui, f_joule, f_closed_i, f_terminal_u, f_pmax, f_cap_dq]

# ================= 解答模板 =================
def p_closed_calc(rng, cp, v):
    E = rng.choice([6, 9, 12, 24])
    R = rng.choice([2, 4, 5, 8, 10])
    r = rng.choice([1, 2])
    I = E / (R + r)
    U = E - I * r
    P = I ** 2 * R
    stem = (f"一电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，外电路电阻 $R={fmt(R)}\\ \\Omega$。"
            f"求：（1）电路中的电流；（2）路端电压；（3）外电路消耗的电功率。")
    ans = f"（1）${fmt(I)}\\ \\mathrm{{A}}$；（2）${fmt(U)}\\ \\mathrm{{V}}$；（3）${fmt(P)}\\ \\mathrm{{W}}$。"
    ana = (f"解：（1）由闭合电路欧姆定律 $I=\\dfrac{{E}}{{R+r}}={fmt(I)}\\ \\mathrm{{A}}$。"
           f"（2）$U=E-Ir={fmt(U)}\\ \\mathrm{{V}}$。"
           f"（3）$P=I^2R={fmt(P)}\\ \\mathrm{{W}}$。"
           f"【得分点】（1）分母 $R+r$（3 分）；（2）$U=E-Ir$（2 分）；（3）$P=I^2R$（2 分）。【易错点】漏内阻；路端电压当电动势。")
    return stem, ans, ana, None, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.5, "resistor", "R"),
                        ("bottom", 0.5, "switch", "S")],
                       caption="闭合电路"), {"kind": "formula", "formula": "closed_i",
        "params": {"E": E, "R": R, "r": r}, "expect": I, "token": fmt(I)}, ("中档", "中档")


def p_ui_graph(rng, cp, v):
    E = rng.choice([6, 12])
    r = rng.choice([1, 2])
    for _ in range(100):
        I1 = rng.choice([1, 2])
        I2 = I1 + rng.choice([1, 2])
        if 0 < I2 * r < E:
            break
    U1 = E - I1 * r
    U2 = E - I2 * r
    stem = (f"如图所示为一电源的 $U$-$I$ 图像，图像经过点 A$({fmt(I1)}\\ \\mathrm{{A}},{fmt(U1)}\\ \\mathrm{{V}})$ 和点 B$({fmt(I2)}\\ \\mathrm{{A}},{fmt(U2)}\\ \\mathrm{{V}})$。"
            f"求：（1）该电源的电动势；（2）该电源的内阻。")
    ans = f"（1）${fmt(E)}\\ \\mathrm{{V}}$；（2）${fmt(r)}\\ \\Omega$。"
    ana = (f"解：（1）（2）由 $U=E-Ir$，图线斜率绝对值 $r=\\left|\\dfrac{{\\Delta U}}{{\\Delta I}}\\right|=\\dfrac{{{fmt(U1)}-{fmt(U2)}}}{{{fmt(I2)}-{fmt(I1)}}}={fmt(r)}\\ \\Omega$，"
           f"纵轴截距 $E=U_1+I_1r={fmt(U1)}+{fmt(I1)}\\times{fmt(r)}={fmt(E)}\\ \\mathrm{{V}}$。"
           f"【得分点】（1）纵轴截距（3 分）；（2）斜率绝对值（3 分）。【易错点】截距斜率对应关系记反；$\\Delta U$、$\\Delta I$ 取反。")
    return stem, ans, ana, None, svg_ui_source(E, r, I1, U1, I2, U2), {"kind": "formula", "formula": "ui_r",
        "params": {"U1": U1, "U2": U2, "I1": I1, "I2": I2}, "expect": r, "token": fmt(r)}, ("中档", "中档")


def p_cap_circuit(rng, cp, v):
    E = rng.choice([6, 12, 24])
    R1 = rng.choice([2, 3, 4, 6])
    R2 = rng.choice([2, 3, 4, 6])
    R = R1 + R2
    I = E / R
    U2 = I * R2
    C = rng.choice([2, 4, 5, 10]) * 1e-6
    Q = C * U2
    stem = (f"如图所示，电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$，电阻 $R_1={fmt(R1)}\\ \\Omega$、$R_2={fmt(R2)}\\ \\Omega$ 串联，"
            f"电容器 $C={fmt(C*1e6)}\\mu\\mathrm{{F}}$ 与 $R_2$ 并联。电路稳定后求：（1）电路中的电流；（2）电容器两极板间电压；（3）电容器所带电荷量。")
    ans = f"（1）${fmt(I)}\\ \\mathrm{{A}}$；（2）${fmt(U2)}\\ \\mathrm{{V}}$；（3）${sci(Q)}\\ \\mathrm{{C}}$。"
    ana = (f"解：（1）$I=\\dfrac{{E}}{{R_1+R_2}}={fmt(I)}\\ \\mathrm{{A}}$。"
           f"（2）电容器两端电压等于 $R_2$ 两端电压：$U_C=IR_2={fmt(U2)}\\ \\mathrm{{V}}$。"
           f"（3）$Q=CU_C={sci(Q)}\\ \\mathrm{{C}}$。"
           f"【得分点】（1）串联总电阻（3 分）；（2）稳态断路、$U_C$ 等于并联部分电压（2 分）；（3）$Q=CU$（2 分）。【易错点】把 $U_C$ 当成 $E$。")
    return stem, ans, ana, None, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "resistor", "R1"),
                        ("top", 0.7, "resistor", "R2"),
                        ("bottom", 0.7, "capacitor", "C")],
                       caption="含容电路（电容器与 R2 并联）"), {"kind": "formula", "formula": "cap_q",
        "params": {"C": C, "U": U2}, "expect": Q, "token": sci(Q)}, ("中档", "中档")


def p_dynamic_calc(rng, cp, v):
    E = rng.choice([6, 12])
    r = 1
    R1 = rng.choice([2, 3, 4])
    R2a = rng.choice([2, 3, 4])
    R2b = R2a * 2
    Ra = R1 + R2a
    Rb = R1 + R2b
    Ia = E / (Ra + r)
    Ib = E / (Rb + r)
    Ua = E - Ia * r
    Ub = E - Ib * r
    stem = (f"如图所示，电源电动势 $E={fmt(E)}\\ \\mathrm{{V}}$、内阻 $r={fmt(r)}\\ \\Omega$，定值电阻 $R_1={fmt(R1)}\\ \\Omega$，"
            f"滑动变阻器接入电路的电阻由 ${fmt(R2a)}\\ \\Omega$ 调大到 ${fmt(R2b)}\\ \\Omega$。"
            f"求：（1）调节前电路中的电流与路端电压；（2）调节后电路中的电流与路端电压。")
    ans = f"（1）${fmt(Ia)}\\ \\mathrm{{A}}$、${fmt(Ua)}\\ \\mathrm{{V}}$；（2）${fmt(Ib)}\\ \\mathrm{{A}}$、${fmt(Ub)}\\ \\mathrm{{V}}$。"
    ana = (f"解：（1）调节前总电阻 $R_总={fmt(Ra + r)}\\ \\Omega$，电流 $I_a=\\dfrac{{E}}{{R_总}}={fmt(Ia)}\\ \\mathrm{{A}}$，路端电压 $U_a=E-I_ar={fmt(Ua)}\\ \\mathrm{{V}}$。"
           f"（2）调节后总电阻 $R_总'={fmt(Rb + r)}\\ \\Omega$，电流 $I_b={fmt(Ib)}\\ \\mathrm{{A}}$，路端电压 $U_b={fmt(Ub)}\\ \\mathrm{{V}}$。"
           f"可见外电阻增大时，干路电流减小，路端电压增大。"
           f"【得分点】（1）闭合电路欧姆定律、$U=E-Ir$（4 分）；（2）同前（3 分）。【易错点】只算电流不算路端电压；电阻变化方向说反。")
    return stem, ans, ana, None, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "resistor", "R1"),
                        ("top", 0.7, "resistor", "R")],
                       caption="滑动变阻器调节电路"), {"kind": "formula", "formula": "closed_i",
        "params": {"E": E, "R": Ra, "r": r}, "expect": Ia, "token": fmt(Ia)}, ("中档", "中档")


def p_bulb_workpoint(rng, cp, v):
    U0 = rng.choice([3, 4, 6])
    I0 = rng.choice([0.2, 0.3, 0.4, 0.5])
    R0 = U0 / I0
    P0 = U0 * I0
    stem = (f"如图所示为一小灯泡的伏安特性曲线，将其与一电源连接后工作在图中标出的工作点，"
            f"该点坐标为 $({fmt(U0)}\\ \\mathrm{{V}},{fmt(I0)}\\ \\mathrm{{A}})$。"
            f"求：（1）小灯泡在该工作点时的电阻；（2）小灯泡在该工作点时的实际功率。")
    ans = f"（1）${fmt(R0)}\\ \\Omega$；（2）${fmt(P0)}\\ \\mathrm{{W}}$。"
    ana = (f"解：（1）$R=\\dfrac{{U}}{{I}}=\\dfrac{{{fmt(U0)}}}{{{fmt(I0)}}}={fmt(R0)}\\ \\Omega$。"
           f"（2）$P=UI={fmt(U0)}\\times{fmt(I0)}={fmt(P0)}\\ \\mathrm{{W}}$。"
           f"【得分点】（1）$R=U/I$ 某点值（3 分）；（2）$P=UI$（3 分）。【易错点】用切线斜率求电阻；把工作点坐标读错。")
    return stem, ans, ana, None, svg_bulb_curve(U0, I0), {"kind": "formula", "formula": "quotient",
        "params": {"a": U0, "b": I0}, "expect": R0, "token": fmt(R0)}, ("中档", "中档")


def p_motor(rng, cp, v):
    U = rng.choice([24, 36, 220])
    I = rng.choice([1, 2, 3])
    R = rng.choice([1, 2, 4])
    Pin = U * I
    Pheat = I ** 2 * R
    Pout = Pin - Pheat
    eff = Pout / Pin
    stem = (f"一台直流电动机接在电压为 ${fmt(U)}\\ \\mathrm{{V}}$ 的电源上，工作电流为 ${fmt(I)}\\ \\mathrm{{A}}$，线圈电阻为 ${fmt(R)}\\ \\Omega$。"
            f"求：（1）电动机输入的电功率；（2）线圈的热功率；（3）电动机输出的机械功率；（4）电动机的效率。")
    ans = f"（1）${fmt(Pin)}\\ \\mathrm{{W}}$；（2）${fmt(Pheat)}\\ \\mathrm{{W}}$；（3）${fmt(Pout)}\\ \\mathrm{{W}}$；（4）${fmt(eff*100)}\\%$。"
    ana = (f"解：（1）$P_入=UI={fmt(Pin)}\\ \\mathrm{{W}}$。"
           f"（2）$P_热=I^2R={fmt(Pheat)}\\ \\mathrm{{W}}$。"
           f"（3）$P_出=P_入-P_热={fmt(Pout)}\\ \\mathrm{{W}}$。"
           f"（4）$\\eta=P_出/P_入={fmt(eff*100)}\\%$。"
           f"【得分点】（1）$P=UI$（2 分）；（2）$P=I^2R$（2 分）；（3）能量守恒（2 分）；（4）效率（2 分）。【易错点】把 $P=UI$ 当成热功率。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "motor_out",
        "params": {"U": U, "I": I, "R": R}, "expect": Pout, "token": fmt(Pout)}, ("中档", "中档")


PROB = [p_closed_calc, p_ui_graph, p_cap_circuit, p_dynamic_calc,
        p_bulb_workpoint, p_motor]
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
