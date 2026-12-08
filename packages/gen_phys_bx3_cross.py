# -*- coding: utf-8 -*-
"""生成物理必修三向量题库·跨章方法群：6考点 x 3套 x 8道 = 144道。
数值答案生成时算出并登记 CHECKS；校验脚本独立重算。只写新文件，不改现有文件，不跑 git。
"""
import json, math, os, random, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import (K, E0, E_CHARGE, fmt, sci, mcq_options, multi_options,
                         qdict, chap_str, svg_circuit,
                         VERIFY_TEMPLATE, FORBIDDEN, rephrase)

OUT = os.path.dirname(os.path.abspath(__file__))
CHECKS = {}
QUESTIONS = []
CHAPTER = "跨章方法群"
PKG_NAME = "phys-bx3-cross"
TITLE = "物理必修三向量题库·跨章方法群 测电阻的其他方法"

CPS = [c for c in json.load(open(os.path.join(OUT, "phys_bx3_checkpoints.json"), encoding="utf-8"))
       if c["chapter"] == CHAPTER]


def seed(cp, letter, slot):
    return random.Random(zlib.crc32(f"PHY-BX3-{cp:03d}-{letter}-{slot}".encode()))


def reg(qid, check):
    CHECKS[qid] = check

# ================= 单选模板 =================
def sc_halfbias(rng, cp, v):
    R2 = rng.choice([50, 100, 200, 500])
    stem = (f"用半偏法测电流表内阻时，先调电阻箱 $R_1$ 使电流表满偏，再调电阻箱 $R_2={fmt(R2)}\\ \\Omega$ 使电流表半偏，"
            f"则电流表内阻的测量值约为（ ）")
    corr = f"${fmt(R2)}\\ \\Omega$"
    dist = [f"${fmt(R2*2)}\\ \\Omega$", f"${fmt(R2/2)}\\ \\Omega$", f"${fmt(R2*10)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：半偏时 $R_g\\approx R_2={fmt(R2)}\\ \\Omega$。"
           f"【得分点】半偏法原理 $R_g\\approx R_2$。【易错点】半偏法测得值偏小（因 $R_1$ 不变时总电阻变大，干路电流略小于满偏电流）；$R_1$ 应远大于 $R_g$。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "half_bias",
        "params": {"R": R2 * 2}, "expect": R2, "token": fmt(R2)}, ("中档", "中档")


def sc_substitute(rng, cp, v):
    R = rng.choice([10, 20, 50, 100, 200])
    stem = (f"用替代法测电阻时，先把待测电阻接入电路记下电流表示数，再用电阻箱替代待测电阻，调节电阻箱至电流表示数相同，"
            f"此时电阻箱示数为 ${fmt(R)}\\ \\Omega$，则待测电阻的阻值为（ ）")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(R*2)}\\ \\Omega$", f"${fmt(R/2)}\\ \\Omega$", f"${fmt(R+15)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：替代法等效，$R_x=R_箱={fmt(R)}\\ \\Omega$。"
           f"【得分点】等效替代思想。【易错点】替代前后电源、电表状态不变；替代法测量准确度高。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "product",
        "params": {"a": R, "b": 1}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def sc_anan(rng, cp, v):
    R2 = rng.choice([5, 10, 20])
    I2 = rng.choice([0.2, 0.4, 0.5])
    I1 = I2 + rng.choice([0.2, 0.3, 0.5])
    Ix = I1 - I2
    Rx = I2 * R2 / Ix
    stem = (f"用安安法测电阻：已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）与待测电阻 $R_x$ 并联，"
            f"电流表 A₁ 测干路电流。测得 A₂ 示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，A₁ 示数为 ${fmt(I1)}\\ \\mathrm{{A}}$，"
            f"则 $R_x$ 为（ ）")
    corr = f"${fmt(Rx)}\\ \\Omega$"
    dist = [f"${fmt(I2*R2/I1)}\\ \\Omega$", f"${fmt(I1*R2/I2)}\\ \\Omega$", f"${fmt(Rx*3)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：A₂ 与 $R_x$ 并联电压相等，$U=I_2R_2={fmt(I2*R2)}\\ \\mathrm{{V}}$，通过 $R_x$ 的电流 $I_x=I_1-I_2={fmt(Ix)}\\ \\mathrm{{A}}$，"
           f"$R_x=U/I_x={fmt(Rx)}\\ \\Omega$。"
           f"【得分点】已知内阻电流表当电压表用、并联分流。【易错点】$I_x$ 漏减 $I_2$；把 $I_2R_2/I_1$ 当 $R_x$。")
    return stem, ans, ana, opts, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "ammeter", "A1"),
                        ("top", 0.7, "ammeter", "A2"),
                        ("bottom", 0.7, "resistor", "Rx")],
                       caption="安安法（A2 与 Rx 并联）"), {"kind": "formula", "formula": "anan",
        "params": {"I2": I2, "R2": R2, "I1": I1}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def sc_fufu(rng, cp, v):
    Rv = rng.choice([1000, 2000, 3000, 5000])
    U2 = rng.choice([1, 2, 3])
    U1 = U2 + rng.choice([1, 2, 3])
    Ux = U1 - U2
    Rx = Ux * Rv / U2
    stem = (f"用伏伏法测电阻：已知内阻的电压表 V₂（内阻 ${fmt(Rv)}\\ \\Omega$）与待测电阻 $R_x$ 串联，"
            f"电压表 V₁ 测总电压。测得 V₂ 示数为 ${fmt(U2)}\\ \\mathrm{{V}}$，V₁ 示数为 ${fmt(U1)}\\ \\mathrm{{V}}$，"
            f"则 $R_x$ 为（ ）")
    corr = f"${fmt(Rx)}\\ \\Omega$"
    dist = [f"${fmt(U1*Rv/U2)}\\ \\Omega$", f"${fmt(U2*Rv/U1)}\\ \\Omega$", f"${fmt(Rx+700)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：V₂ 与 $R_x$ 串联电流相等，$I=U_2/R_{{V2}}={sci(U2/Rv)}\\ \\mathrm{{A}}$，$R_x$ 两端电压 $U_x=U_1-U_2={fmt(Ux)}\\ \\mathrm{{V}}$，"
           f"$R_x=U_x/I={fmt(Rx)}\\ \\Omega$。"
           f"【得分点】已知内阻电压表当电流表用、串联分压。【易错点】$U_x$ 漏减 $U_2$；把 $U_1R_{{V2}}/U_2$ 当 $R_x$。")
    return stem, ans, ana, opts, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "voltmeter", "V1"),
                        ("top", 0.7, "voltmeter", "V2"),
                        ("bottom", 0.7, "resistor", "Rx")],
                       caption="伏伏法（V2 与 Rx 串联）"), {"kind": "formula", "formula": "fufu",
        "params": {"U1": U1, "U2": U2, "Rv": Rv}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def sc_multi_read(rng, cp, v):
    n = rng.choice([12, 24, 36, 48])
    k = rng.choice([1, 10, 100])
    R = n * k
    stem = (f"用多用电表欧姆挡（倍率为 $\\times{fmt(k)}$）粗测一电阻，指针指在表盘刻度 ${fmt(n)}$ 处，"
            f"则该电阻的阻值约为（ ）")
    corr = f"${fmt(R)}\\ \\Omega$"
    dist = [f"${fmt(R*10)}\\ \\Omega$", f"${fmt(R/10)}\\ \\Omega$", f"${fmt(R*5)}\\ \\Omega$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：读数 $=$ 表盘示数 $\\times$ 倍率 $={fmt(n)}\\times{fmt(k)}={fmt(R)}\\ \\Omega$。"
           f"【得分点】欧姆挡读数规则。【易错点】忘记乘倍率；指针在表盘中值附近读数最准确。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "product",
        "params": {"a": n, "b": k}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def sc_method_choice(rng, cp, v):
    pools = [
        ("待测电阻阻值约为 $100\\ \\Omega$，手头只有电流表（无电压表），应选用的方法是（ ）",
         "安安法（用已知内阻的电流表当电压表）",
         ["伏伏法", "半偏法测电流表内阻", "直接用欧姆表精测"]),
        ("待测电阻阻值约为 $10\\ \\mathrm{k\\Omega}$，手头只有电压表（无电流表），应选用的方法是（ ）",
         "伏伏法（用已知内阻的电压表当电流表）",
         ["安安法", "半偏法测电压表内阻", "直接用欧姆表精测"]),
        ("用伏安法测电阻时，若待测电阻远小于电压表内阻、远大于电流表内阻，应选用（ ）",
         "电流表外接法",
         ["电流表内接法", "安安法", "伏伏法"]),
        ("用伏安法测电阻时，若待测电阻远大于电压表内阻、远小于电流表内阻，应选用（ ）",
         "电流表内接法",
         ["电流表外接法", "安安法", "伏伏法"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】方法选择看器材与阻值大小关系。【易错点】内外接选择条件记反；安安/伏伏适用器材弄混。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("中档", "中档")


def sc_halfbias_err(rng, cp, v):
    pools = [
        ("关于半偏法测电流表内阻的误差，下列说法正确的是（ ）",
         "测量值小于真实值，因为并联电阻箱后干路电流略大于满偏电流",
         ["测量值大于真实值", "测量值等于真实值", "误差与 $R_1$ 大小无关"]),
        ("关于半偏法测电压表内阻，下列说法正确的是（ ）",
         "用串联电阻箱使电压表示数减半，$R_V\\approx R_2$，测量值大于真实值",
         ["测量值小于真实值", "测量值等于真实值", "半偏法不能测电压表内阻"]),
        ("关于替代法测电阻的误差，下列说法正确的是（ ）",
         "替代法测量结果基本不受电表内阻影响，准确度较高",
         ["替代法误差很大", "替代法结果受电表内阻影响很大", "替代法不能测电阻"]),
        ("关于多用电表欧姆挡粗测，下列说法正确的是（ ）",
         "欧姆挡测得的是粗略值，精确测量还需伏安法",
         ["欧姆挡测得的是精确值", "欧姆挡测电阻无需调零", "欧姆挡换挡后无需调零"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】半偏法误差方向、替代法准确度、欧姆挡粗测。【易错点】半偏法误差方向；换挡后要重新调零。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("中档", "中档")


def sc_ohm_zero(rng, cp, v):
    pools = [
        ("用多用电表欧姆挡测电阻前，应进行的操作是（ ）",
         "机械调零与欧姆调零，并选择合适的倍率挡",
         ["直接测量", "只需机械调零", "只需欧姆调零"]),
        ("用多用电表欧姆挡测电阻时，下列说法正确的是（ ）",
         "测量时待测电阻应与电源断开，指针在中值附近读数最准确",
         ["测量时待测电阻可带电", "指针在表盘两端读数最准确", "测量时手可同时接触两表笔金属部分"]),
        ("多用电表欧姆挡换挡后，应进行的操作是（ ）",
         "重新进行欧姆调零",
         ["直接测量", "重新机械调零", "无需任何操作"]),
        ("用多用电表测电阻时指针偏角过小，说明（ ）",
         "倍率选得过小，应换用更大倍率的挡位并重新调零",
         ["倍率选得过大，应换用更小倍率", "待测电阻太小", "多用电表损坏"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】欧姆挡使用规范：调零、断电、选挡、读数。【易错点】换挡后重调零；手不接触表笔金属部分。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("基础", "基础")


def sc_va_precision(rng, cp, v):
    pools = [
        ("关于“多用电表粗测 + 伏安法精测”的组合流程，下列说法正确的是（ ）",
         "先用欧姆挡粗测阻值，再据此选择伏安法的内外接与电表量程",
         ["先用伏安法精测，再用欧姆挡粗测", "粗测结果可直接作为精确值", "组合流程没有必要"]),
        ("伏安法精测前用欧姆挡粗测的主要目的是（ ）",
         "大致了解阻值大小，以便选择接法与量程、保护电表",
         ["得到精确阻值", "代替伏安法", "校验欧姆表"]),
        ("关于伏安法测电阻的误差，下列说法正确的是（ ）",
         "电流表外接时测量值小于真实值，内接时测量值大于真实值",
         ["电流表外接时测量值大于真实值", "电流表内接时测量值小于真实值", "伏安法没有系统误差"]),
        ("关于滑动变阻器的选择，下列说法正确的是（ ）",
         "限流接法应选阻值与待测电阻相近的变阻器，分压接法应选阻值较小的变阻器",
         ["限流接法应选阻值很大的变阻器", "分压接法应选阻值很大的变阻器", "变阻器选择与接法无关"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】粗测定接法、内外接误差方向、变阻器选择。【易错点】内外接误差方向记反。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("中档", "中档")


def sc_compare(rng, cp, v):
    pools = [
        ("关于各种测电阻方法的比较，下列说法正确的是（ ）",
         "替代法准确度高，安安法、伏伏法适用于缺少对应电表的场合，半偏法测电表内阻方便",
         ["半偏法准确度最高", "安安法适用于缺少电流表的场合", "伏伏法适用于缺少电压表的场合"]),
        ("下列方法中不需要已知电表内阻的是（ ）",
         "替代法",
         ["安安法", "伏伏法", "半偏法测电压表内阻"]),
        ("下列方法中需要已知电表内阻的是（ ）",
         "安安法与伏伏法",
         ["替代法", "半偏法", "欧姆表法"]),
        ("关于测电阻方法的选择，下列说法正确的是（ ）",
         "应根据现有器材、待测阻值大小与精度要求综合选择",
         ["应一律选用伏安法", "应一律选用替代法", "方法选择与器材无关"]),
    ]
    stem, corr, dist = pools[(cp + v) % len(pools)]
    stem = rephrase(stem, v)
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：{corr}。【得分点】各方法适用条件与优缺点。【易错点】安安法缺电压表、伏伏法缺电流表。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": corr[:12]}, ("中档", "中档")


def sc_anan2(rng, cp, v):
    R2 = rng.choice([10, 20, 50])
    I2 = rng.choice([0.1, 0.2, 0.5])
    U = I2 * R2
    stem = (f"安安法中，已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，"
            f"则它两端的电压为（ ）")
    corr = f"${fmt(U)}\\ \\mathrm{{V}}$"
    dist = [f"${fmt(U*2)}\\ \\mathrm{{V}}$", f"${fmt(U/2)}\\ \\mathrm{{V}}$", f"${fmt(U*10)}\\ \\mathrm{{V}}$"]
    opts, ans = mcq_options(rng, corr, dist)
    ana = (f"解：$U=I_2R_2={fmt(U)}\\ \\mathrm{{V}}$，已知内阻电流表可当电压表用。"
           f"【得分点】$U=IR$、安安法原理。【易错点】把电流表示数当电压。")
    return stem, ans, ana, opts, None, {"kind": "formula", "formula": "ohm_u",
        "params": {"I": I2, "R": R2}, "expect": U, "token": fmt(U)}, ("基础", "基础")


SC = [sc_halfbias, sc_substitute, sc_anan, sc_fufu, sc_multi_read,
      sc_method_choice, sc_halfbias_err, sc_ohm_zero, sc_va_precision,
      sc_compare, sc_anan2]

# ================= 多选模板 =================
def mc_halfbias(rng, cp, v):
    pools = [
        (["半偏法测电流表内阻时，$R_g\\approx R_2$", "半偏法要求 $R_1$ 远大于 $R_g$，以减小误差"],
         ["半偏法测得的 $R_g$ 等于真实值", "半偏法中 $R_1$ 越小越好"]),
        (["半偏法测电流表内阻的测量值小于真实值", "并联电阻箱后干路电流略大于满偏电流"],
         ["半偏法测量值大于真实值", "并联电阻箱后干路电流不变"]),
        (["半偏法测电压表内阻时，$R_V\\approx R_2$", "半偏法测电压表内阻的测量值大于真实值"],
         ["半偏法测电压表内阻的测量值小于真实值", "半偏法不能测电压表内阻"]),
        (["半偏法测电表内阻的原理是电流（或电压）减半", "半偏法中电阻箱的示数即为电表内阻的测量值"],
         ["半偏法测电表内阻无需调节电阻箱", "半偏法中电阻箱示数与电表内阻无关"]),
        (["半偏法测 $R_g$ 时应先调 $R_1$ 使电流表满偏", "半偏法测 $R_g$ 时调节 $R_2$ 使电流表半偏"],
         ["半偏法测 $R_g$ 时应先调 $R_2$", "半偏法测 $R_g$ 时电流表不必满偏"]),
        (["半偏法测电表内阻是近似测量", "减小半偏法误差可使 $R_1$ 远大于 $R_g$"],
         ["半偏法是精确测量", "半偏法误差与 $R_1$ 无关"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于半偏法测电表内阻，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。半偏法是近似测量，误差方向要分清电流表与电压表。"
           "【得分点】半偏法原理、误差方向。【易错点】电流表半偏测得值偏小、电压表半偏测得值偏大。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


def mc_substitute(rng, cp, v):
    pools = [
        (["替代法测电阻的原理是等效替代", "替代前后电路其他部分状态不变"],
         ["替代法测电阻需要已知电表内阻", "替代前后电源电压必须改变"]),
        (["替代法测量结果基本不受电表内阻影响", "替代法准确度较高"],
         ["替代法误差很大", "替代法结果受电表内阻影响很大"]),
        (["替代法中电阻箱的示数即为待测电阻的阻值", "替代法可用电流表或电压表示数作为判断标准"],
         ["替代法中电阻箱示数与待测电阻无关", "替代法不能用电压表示数判断"]),
        (["替代法测电阻时应保持电源电压不变", "替代法测电阻时应保持电表量程不变"],
         ["替代法测电阻时电源电压可随意改变", "替代法测电阻时电表量程可随意改变"]),
        (["替代法可用于测量未知电阻", "替代法可用于测量电表内阻"],
         ["替代法只能测电阻，不能测电表内阻", "替代法不能测未知电阻"]),
        (["替代法与等效思想密切相关", "替代法是物理实验中常用的方法"],
         ["替代法与等效思想无关", "替代法不是实验方法"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于替代法测电阻，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。等效替代是替代法的核心，状态不变是前提。"
           "【得分点】等效替代、准确度。【易错点】替代前后状态变化。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("基础", "基础")


def mc_anan_fufu(rng, cp, v):
    pools = [
        (["安安法用已知内阻的电流表当电压表用", "伏伏法用已知内阻的电压表当电流表用"],
         ["安安法用已知内阻的电压表", "伏伏法用已知内阻的电流表"]),
        (["安安法适用于缺少电压表的场合", "伏伏法适用于缺少电流表的场合"],
         ["安安法适用于缺少电流表的场合", "伏伏法适用于缺少电压表的场合"]),
        (["安安法中 $R_x=I_2R_2/(I_1-I_2)$", "伏伏法中 $R_x=(U_1-U_2)R_{V2}/U_2$"],
         ["安安法中 $R_x=I_2R_2/I_1$", "伏伏法中 $R_x=U_1R_{V2}/U_2$"]),
        (["安安法、伏伏法都需要已知电表的内阻", "安安法、伏伏法都利用了串并联规律"],
         ["安安法、伏伏法都不需要已知电表内阻", "安安法、伏伏法都不用串并联规律"]),
        (["安安法中两电流表一个测干路电流、一个测支路电流", "伏伏法中两电压表一个测总电压、一个测支路电压"],
         ["安安法中两电流表都测干路电流", "伏伏法中两电压表都测总电压"]),
        (["安安法测得的 $R_x$ 是精确值（理想情况下）", "伏伏法测得的 $R_x$ 是精确值（理想情况下）"],
         ["安安法测得的 $R_x$ 是近似值", "伏伏法测得的 $R_x$ 是近似值"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于安安法与伏伏法，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。安安缺电压表、伏伏缺电流表，公式中的减法不能漏。"
           "【得分点】两种方法的原理与公式。【易错点】$I_x$、$U_x$ 的减法。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


def mc_multi_va(rng, cp, v):
    pools = [
        (["先用欧姆挡粗测阻值，再据此选择伏安法的内外接与量程", "欧姆挡测得的是粗略值，精确测量还需伏安法"],
         ["先用伏安法精测，再用欧姆挡粗测", "欧姆挡测得的是精确值"]),
        (["电流表外接时测量值小于真实值", "电流表内接时测量值大于真实值"],
         ["电流表外接时测量值大于真实值", "电流表内接时测量值小于真实值"]),
        (["待测电阻远小于电压表内阻时宜用电流表外接法", "待测电阻远大于电压表内阻时宜用电流表内接法"],
         ["待测电阻远小于电压表内阻时宜用内接法", "待测电阻远大于电压表内阻时宜用外接法"]),
        (["用欧姆挡测电阻时应断开电源", "用欧姆挡换挡后应重新调零"],
         ["用欧姆挡测电阻时可带电测量", "用欧姆挡换挡后无需调零"]),
        (["限流接法应选阻值与待测电阻相近的变阻器", "分压接法应选阻值较小的变阻器"],
         ["限流接法应选阻值很大的变阻器", "分压接法应选阻值很大的变阻器"]),
        (["测电阻方法的选择应根据器材、阻值与精度要求综合决定", "没有一种方法适用于所有场合"],
         ["测电阻应一律选用伏安法", "方法选择与器材无关"]),
    ]
    c, w = pools[(cp + v) % len(pools)]
    stem = rephrase("关于多用电表粗测与伏安法精测的组合流程，下列说法正确的有（ ）", v)
    opts, ans = multi_options(rng, c, w)
    ana = ("解：" + "；".join(c) + "。粗测定接法、精测求准确值，两步缺一不可。"
           "【得分点】组合流程、内外接误差方向。【易错点】内外接误差方向记反。")
    return stem, ans, ana, opts, None, {"kind": "fixed", "token": c[0][:10]}, ("中档", "中档")


MC = [mc_halfbias, mc_substitute, mc_anan_fufu, mc_multi_va]

# ================= 填空模板 =================
def f_halfbias(rng, cp, v):
    R2 = rng.choice([50, 100, 200, 500])
    stem = (f"用半偏法测电流表内阻时，先调电阻箱 $R_1$ 使电流表满偏，再调电阻箱 $R_2={fmt(R2)}\\ \\Omega$ 使电流表半偏，"
            f"则电流表内阻的测量值约为 ____$\\ \\Omega$。")
    ans = f"${fmt(R2)}$"
    ana = (f"解：$R_g\\approx R_2={fmt(R2)}\\ \\Omega$。【得分点】半偏法原理。【易错点】测得值偏小。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "half_bias",
        "params": {"R": R2 * 2}, "expect": R2, "token": fmt(R2)}, ("中档", "中档")


def f_substitute(rng, cp, v):
    R = rng.choice([10, 20, 50, 100, 200])
    stem = (f"用替代法测电阻时，电阻箱替代待测电阻后调节至电流表示数相同，此时电阻箱示数为 ${fmt(R)}\\ \\Omega$，"
            f"则待测电阻的阻值为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：$R_x=R_箱={fmt(R)}\\ \\Omega$。【得分点】等效替代。【易错点】替代前后状态不变。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "product",
        "params": {"a": R, "b": 1}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def f_anan(rng, cp, v):
    R2 = rng.choice([5, 10, 20])
    I2 = rng.choice([0.2, 0.4, 0.5])
    I1 = I2 + rng.choice([0.2, 0.3, 0.5])
    Ix = I1 - I2
    Rx = I2 * R2 / Ix
    stem = (f"用安安法测电阻：已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）与待测电阻 $R_x$ 并联，"
            f"电流表 A₁ 测干路电流。测得 A₂ 示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，A₁ 示数为 ${fmt(I1)}\\ \\mathrm{{A}}$，"
            f"则 $R_x$ 为 ____$\\ \\Omega$。")
    ans = f"${fmt(Rx)}$"
    ana = (f"解：$R_x=I_2R_2/(I_1-I_2)={fmt(Rx)}\\ \\Omega$。【得分点】$I_x$ 减法。【易错点】把 $I_2R_2/I_1$ 当 $R_x$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "anan",
        "params": {"I2": I2, "R2": R2, "I1": I1}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def f_fufu(rng, cp, v):
    Rv = rng.choice([1000, 2000, 3000, 5000])
    U2 = rng.choice([1, 2, 3])
    U1 = U2 + rng.choice([1, 2, 3])
    Ux = U1 - U2
    Rx = Ux * Rv / U2
    stem = (f"用伏伏法测电阻：已知内阻的电压表 V₂（内阻 ${fmt(Rv)}\\ \\Omega$）与待测电阻 $R_x$ 串联，"
            f"电压表 V₁ 测总电压。测得 V₂ 示数为 ${fmt(U2)}\\ \\mathrm{{V}}$，V₁ 示数为 ${fmt(U1)}\\ \\mathrm{{V}}$，"
            f"则 $R_x$ 为 ____$\\ \\Omega$。")
    ans = f"${fmt(Rx)}$"
    ana = (f"解：$R_x=(U_1-U_2)R_{{V2}}/U_2={fmt(Rx)}\\ \\Omega$。【得分点】$U_x$ 减法。【易错点】把 $U_1R_{{V2}}/U_2$ 当 $R_x$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "fufu",
        "params": {"U1": U1, "U2": U2, "Rv": Rv}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def f_multi_read(rng, cp, v):
    n = rng.choice([12, 24, 36, 48])
    k = rng.choice([1, 10, 100])
    R = n * k
    stem = (f"用多用电表欧姆挡（倍率为 $\\times{fmt(k)}$）粗测一电阻，指针指在表盘刻度 ${fmt(n)}$ 处，"
            f"则该电阻的阻值约为 ____$\\ \\Omega$。")
    ans = f"${fmt(R)}$"
    ana = (f"解：读数 $=$ 表盘示数 $\\times$ 倍率 $={fmt(R)}\\ \\Omega$。【得分点】读数规则。【易错点】忘记乘倍率。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "product",
        "params": {"a": n, "b": k}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def f_anan_u(rng, cp, v):
    R2 = rng.choice([10, 20, 50])
    I2 = rng.choice([0.1, 0.2, 0.5])
    U = I2 * R2
    stem = (f"安安法中，已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，"
            f"则它两端的电压为 ____$\\ \\mathrm{{V}}$。")
    ans = f"${fmt(U)}$"
    ana = (f"解：$U=I_2R_2={fmt(U)}\\ \\mathrm{{V}}$。【得分点】已知内阻电流表当电压表用。【易错点】把电流表示数当电压。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "ohm_u",
        "params": {"I": I2, "R": R2}, "expect": U, "token": fmt(U)}, ("基础", "基础")


FILL = [f_halfbias, f_substitute, f_anan, f_fufu, f_multi_read, f_anan_u]

# ================= 解答模板 =================
def p_halfbias(rng, cp, v):
    R2 = rng.choice([50, 100, 200, 500])
    stem = (f"用半偏法测电流表内阻：先调电阻箱 $R_1$ 使电流表满偏，再保持 $R_1$ 不变，调电阻箱 $R_2={fmt(R2)}\\ \\Omega$ 使电流表半偏。"
            f"求：（1）电流表内阻的测量值；（2）测量值与真实值相比是偏大还是偏小？简述理由。")
    ans = f"（1）${fmt(R2)}\\ \\Omega$；（2）偏小。"
    ana = (f"解：（1）半偏时 $R_g\\approx R_2={fmt(R2)}\\ \\Omega$。"
           f"（2）偏小。理由：并联 $R_2$ 后总电阻减小，干路电流略大于满偏电流，"
           f"通过 $R_2$ 的电流略大于半偏电流，故 $R_2$ 略小于 $R_g$。"
           f"【得分点】（1）$R_g\\approx R_2$（3 分）；（2）偏小与理由（3 分）。【易错点】误差方向说反；$R_1$ 应远大于 $R_g$。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "half_bias",
        "params": {"R": R2 * 2}, "expect": R2, "token": fmt(R2)}, ("中档", "中档")


def p_substitute(rng, cp, v):
    R = rng.choice([10, 20, 50, 100, 200])
    stem = (f"用替代法测一未知电阻：先把待测电阻接入电路，记下电流表示数 $I_0$；再用电阻箱替代待测电阻，"
            f"调节电阻箱至电流表示数仍为 $I_0$，此时电阻箱示数为 ${fmt(R)}\\ \\Omega$。"
            f"求：（1）待测电阻的阻值；（2）说明替代法测量准确度较高的原因。")
    ans = f"（1）${fmt(R)}\\ \\Omega$；（2）替代前后电路状态相同，电表内阻的影响被抵消。"
    ana = (f"解：（1）等效替代，$R_x=R_箱={fmt(R)}\\ \\Omega$。"
           f"（2）替代前后电源、电表状态不变，电流表示数相同说明两次接入的电阻对电路的影响相同，"
           f"故测量结果基本不受电表内阻影响，准确度较高。"
           f"【得分点】（1）等效替代（3 分）；（2）状态不变、影响抵消（3 分）。【易错点】替代后改变电源或量程。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "product",
        "params": {"a": R, "b": 1}, "expect": R, "token": fmt(R)}, ("基础", "基础")


def p_anan(rng, cp, v):
    R2 = rng.choice([5, 10, 20])
    I2 = rng.choice([0.2, 0.4, 0.5])
    I1 = I2 + rng.choice([0.2, 0.3, 0.5])
    Ix = I1 - I2
    Rx = I2 * R2 / Ix
    stem = (f"用安安法测电阻：已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）与待测电阻 $R_x$ 并联，"
            f"电流表 A₁ 测干路电流。测得 A₂ 示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，A₁ 示数为 ${fmt(I1)}\\ \\mathrm{{A}}$。"
            f"求：（1）$R_x$ 两端的电压；（2）通过 $R_x$ 的电流；（3）$R_x$ 的阻值。")
    ans = f"（1）${fmt(I2*R2)}\\ \\mathrm{{V}}$；（2）${fmt(Ix)}\\ \\mathrm{{A}}$；（3）${fmt(Rx)}\\ \\Omega$。"
    ana = (f"解：（1）A₂ 与 $R_x$ 并联，$U=I_2R_2={fmt(I2*R2)}\\ \\mathrm{{V}}$。"
           f"（2）$I_x=I_1-I_2={fmt(Ix)}\\ \\mathrm{{A}}$。"
           f"（3）$R_x=U/I_x={fmt(Rx)}\\ \\Omega$。"
           f"【得分点】（1）已知内阻电流表当电压表（2 分）；（2）并联分流（2 分）；（3）欧姆定律（2 分）。【易错点】$I_x$ 漏减 $I_2$。")
    return stem, ans, ana, None, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "ammeter", "A1"),
                        ("top", 0.7, "ammeter", "A2"),
                        ("bottom", 0.7, "resistor", "Rx")],
                       caption="安安法（A2 与 Rx 并联）"), {"kind": "formula", "formula": "anan",
        "params": {"I2": I2, "R2": R2, "I1": I1}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def p_fufu(rng, cp, v):
    Rv = rng.choice([1000, 2000, 3000, 5000])
    U2 = rng.choice([1, 2, 3])
    U1 = U2 + rng.choice([1, 2, 3])
    Ux = U1 - U2
    Rx = Ux * Rv / U2
    stem = (f"用伏伏法测电阻：已知内阻的电压表 V₂（内阻 ${fmt(Rv)}\\ \\Omega$）与待测电阻 $R_x$ 串联，"
            f"电压表 V₁ 测总电压。测得 V₂ 示数为 ${fmt(U2)}\\ \\mathrm{{V}}$，V₁ 示数为 ${fmt(U1)}\\ \\mathrm{{V}}$。"
            f"求：（1）通过 $R_x$ 的电流；（2）$R_x$ 两端的电压；（3）$R_x$ 的阻值。")
    ans = f"（1）${sci(U2/Rv)}\\ \\mathrm{{A}}$；（2）${fmt(Ux)}\\ \\mathrm{{V}}$；（3）${fmt(Rx)}\\ \\Omega$。"
    ana = (f"解：（1）V₂ 与 $R_x$ 串联，$I=U_2/R_{{V2}}={sci(U2/Rv)}\\ \\mathrm{{A}}$。"
           f"（2）$U_x=U_1-U_2={fmt(Ux)}\\ \\mathrm{{V}}$。"
           f"（3）$R_x=U_x/I={fmt(Rx)}\\ \\Omega$。"
           f"【得分点】（1）已知内阻电压表当电流表（2 分）；（2）串联分压（2 分）；（3）欧姆定律（2 分）。【易错点】$U_x$ 漏减 $U_2$。")
    return stem, ans, ana, None, svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "voltmeter", "V1"),
                        ("top", 0.7, "voltmeter", "V2"),
                        ("bottom", 0.7, "resistor", "Rx")],
                       caption="伏伏法（V2 与 Rx 串联）"), {"kind": "formula", "formula": "fufu",
        "params": {"U1": U1, "U2": U2, "Rv": Rv}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def p_combo(rng, cp, v):
    n = rng.choice([12, 24, 36, 48])
    k = rng.choice([10, 100])
    Rr = n * k
    U = rng.choice([3, 6, 12])
    I = rng.choice([0.1, 0.2, 0.3])
    Rx = U / I
    stem = (f"测一未知电阻：先用多用电表欧姆挡（倍率为 $\\times{fmt(k)}$）粗测，指针指在表盘刻度 ${fmt(n)}$ 处；"
            f"再用伏安法精测，测得待测电阻两端电压为 ${fmt(U)}\\ \\mathrm{{V}}$，通过的电流为 ${fmt(I)}\\ \\mathrm{{A}}$。"
            f"求：（1）欧姆挡粗测值；（2）伏安法精测值；（3）说明粗测值与精测值不一致时应以哪个为准。")
    ans = f"（1）${fmt(Rr)}\\ \\Omega$；（2）${fmt(Rx)}\\ \\Omega$；（3）以伏安法精测值为准。"
    ana = (f"解：（1）粗测值 $=$ 表盘示数 $\\times$ 倍率 $={fmt(n)}\\times{fmt(k)}={fmt(Rr)}\\ \\Omega$。"
           f"（2）精测值 $R_x=U/I={fmt(U)}/{fmt(I)}={fmt(Rx)}\\ \\Omega$。"
           f"（3）以伏安法精测值为准。欧姆挡测得的是粗略值，表盘刻度不均匀、读数误差大；伏安法直接测 $U$、$I$，精度更高。"
           f"【得分点】（1）读数规则（2 分）；（2）$R=U/I$（2 分）；（3）精度比较（2 分）。【易错点】把粗测值当精确值。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "quotient",
        "params": {"a": U, "b": I}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


def p_method_choice(rng, cp, v):
    R2 = rng.choice([5, 10, 20])
    I2 = rng.choice([0.2, 0.4])
    I1 = I2 + rng.choice([0.2, 0.3])
    Ix = I1 - I2
    Rx = I2 * R2 / Ix
    stem = (f"实验室只有电流表（无电压表），其中一电流表内阻已知为 ${fmt(R2)}\\ \\Omega$。"
            f"现要测一未知电阻 $R_x$，设计实验并求解："
            f"若已知内阻电流表示数为 ${fmt(I2)}\\ \\mathrm{{A}}$、干路电流表示数为 ${fmt(I1)}\\ \\mathrm{{A}}$，"
            f"求：（1）应选用什么方法？（2）$R_x$ 的阻值。")
    ans = f"（1）安安法；（2）${fmt(Rx)}\\ \\Omega$。"
    ana = (f"解：（1）只有电流表、无电压表时，选用安安法：已知内阻的电流表与 $R_x$ 并联当电压表用，另一电流表测干路电流。"
           f"（2）$U=I_2R_2={fmt(I2*R2)}\\ \\mathrm{{V}}$，$I_x=I_1-I_2={fmt(Ix)}\\ \\mathrm{{A}}$，$R_x=U/I_x={fmt(Rx)}\\ \\Omega$。"
           f"【得分点】（1）方法选择（2 分）；（2）原理与计算（4 分）。【易错点】方法与器材对应关系；$I_x$ 减法。")
    return stem, ans, ana, None, None, {"kind": "formula", "formula": "anan",
        "params": {"I2": I2, "R2": R2, "I1": I1}, "expect": Rx, "token": fmt(Rx)}, ("中档", "中档")


PROB = [p_halfbias, p_substitute, p_anan, p_fufu, p_combo, p_method_choice]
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
