# -*- coding: utf-8 -*-
"""跨章方法群去重重生脚本（dedup-cross.json 的 46 道替换题）。

方法 A（数值重生，28 道）：把原模板函数复制到此，拓宽参数取值表后按
PARAMS 逐题取新参数组合；只取干净值（整数或一位小数），保证答案干净、
干扰项互不相同且不等于正确答案。
  原表 -> 拓宽后（本脚本实际取用的值见 PARAMS）：
  - 半偏法 R2：[50,100,200,500] -> [50,80,100,120,150,200,250,300,400,500,600]
  - 替代法 R：[10,20,50,100,200] -> [10,20,30,40,50,60,80,100,150,200,300]
  - 欧姆表读数 n：[12,24,36,48] -> [12,15,18,20,24,25,30,36,40,48,60]；k 仍 [1,10,100]
  - 安安法 R2：[5,10,20] -> [5,10,15,20,25,40]；I2：[0.2,0.4,0.5] -> [0.2,0.3,0.4,0.5,0.6]；
    Ix=I1-I2：[0.2,0.3,0.5] 保持，只保留 Rx 为干净整数/一位小数的组合
  - 安安法电压 U=IR：R2：[10,20,50] -> [10,15,20,25,40,50]；I2：[0.1,0.2,0.5] -> [0.1,0.2,0.3,0.4,0.5]
  - 组合题 p_combo：n/k 同欧姆表拓宽表；U：[3,6,12] -> [3,6,9,12]；I 保持 [0.1,0.2,0.3]，
    只保留 Rx=U/I 为干净值的组合
  - 方法选择题 p_method_choice：安安法参数同上，只保留 Rx 干净的组合
  图：p_anan 的图为模板自带 svg_circuit 安安法电路图（无数值参数），按原样重画，
  与新题干数据一致（电路结构不变，图中不含具体数值）。
方法 B（题干改写，18 道）：只改题干，选项/答案/解析/CHECKS 不动；把通用包装
题干改写为贴合本题选项内容的具体题干，与选项、答案、解析严格一致，
不改变题意、不泄露答案（不把正确选项原文写进题干）。
方法 C：0 道。

用法：python3 dedup_gen_cross.py
  改写 packages/phys-bx3-cross.json 与 packages/verify_phys-bx3-cross.py 的 CHECKS，
  改前先做全库判重（本章其余题干 + 其余五章全部题干 + keeper 表），不通过则报错退出。
"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phys_common import fmt, mcq_options, svg_circuit

HERE = os.path.dirname(os.path.abspath(__file__))
FORBIDDEN = ["叉乘", "叉积", "混合积", "行列式", "洛必达", "泰勒", "定积分"]

def exact(s):
    return re.sub(r"\s+", "", str(s))

# ---------------- 方法 A：逐题新参数 ----------------
PARAMS = {
    "PHY-BX3-281-A-03": ("sc_halfbias", {"R2": 300}),
    "PHY-BX3-283-C-02": ("sc_halfbias", {"R2": 80}),
    "PHY-BX3-280-B-03": ("sc_halfbias", {"R2": 150}),
    "PHY-BX3-281-B-01": ("sc_substitute", {"R": 80}),
    "PHY-BX3-283-C-03": ("sc_substitute", {"R": 30}),
    "PHY-BX3-280-B-05": ("f_halfbias", {"R2": 250}),
    "PHY-BX3-283-B-05": ("f_halfbias", {"R2": 120}),
    "PHY-BX3-280-B-06": ("f_substitute", {"R": 60}),
    "PHY-BX3-282-C-06": ("f_substitute", {"R": 150}),
    "PHY-BX3-283-B-06": ("f_substitute", {"R": 40}),
    "PHY-BX3-280-B-07": ("p_halfbias", {"R2": 600}),
    "PHY-BX3-282-C-07": ("p_halfbias", {"R2": 120}),
    "PHY-BX3-283-B-07": ("p_halfbias", {"R2": 400}),
    "PHY-BX3-279-C-08": ("p_substitute", {"R": 150}),
    "PHY-BX3-280-B-08": ("p_substitute", {"R": 60}),
    "PHY-BX3-283-B-08": ("p_substitute", {"R": 300}),
    "PHY-BX3-281-C-01": ("sc_multi_read", {"n": 30, "k": 10}),
    "PHY-BX3-283-A-05": ("f_multi_read", {"n": 18, "k": 1}),
    "PHY-BX3-281-C-05": ("f_multi_read", {"n": 25, "k": 10}),
    "PHY-BX3-280-A-06": ("f_anan_u", {"R2": 40, "I2": 0.3}),
    "PHY-BX3-283-A-06": ("f_anan_u", {"R2": 15, "I2": 0.4}),
    "PHY-BX3-283-C-01": ("sc_anan2", {"R2": 25, "I2": 0.4}),
    "PHY-BX3-283-C-05": ("f_anan", {"R2": 10, "I2": 0.3, "I1": 0.5}),
    "PHY-BX3-281-C-08": ("p_method_choice", {"R2": 10, "I2": 0.3, "I1": 0.5}),
    "PHY-BX3-283-A-08": ("p_method_choice", {"R2": 15, "I2": 0.4, "I1": 0.6}),
    "PHY-BX3-282-A-07": ("p_anan", {"R2": 10, "I2": 0.3, "I1": 0.8}),
    "PHY-BX3-281-B-07": ("p_anan", {"R2": 10, "I2": 0.6, "I1": 0.9}),
    "PHY-BX3-283-A-07": ("p_combo", {"n": 15, "k": 100, "U": 9, "I": 0.3}),
}

def anan_fig():
    return svg_circuit([("left", 0.5, "battery", "E"),
                        ("top", 0.3, "ammeter", "A1"),
                        ("top", 0.7, "ammeter", "A2"),
                        ("bottom", 0.7, "resistor", "Rx")],
                       caption="安安法（A2 与 Rx 并联）")

def gen_A(qid, rng):
    tmpl, p = PARAMS[qid]
    if tmpl == "sc_halfbias":
        R2 = p["R2"]
        stem = (f"用半偏法测电流表内阻时，先调电阻箱 $R_1$ 使电流表满偏，再调电阻箱 $R_2={fmt(R2)}\\ \\Omega$ 使电流表半偏，"
                f"则电流表内阻的测量值约为（ ）")
        corr = f"${fmt(R2)}\\ \\Omega$"
        dist = [f"${fmt(R2*2)}\\ \\Omega$", f"${fmt(R2/2)}\\ \\Omega$", f"${fmt(R2*10)}\\ \\Omega$"]
        opts, ans = mcq_options(rng, corr, dist)
        ana = (f"解：半偏时 $R_g\\approx R_2={fmt(R2)}\\ \\Omega$。"
               f"【得分点】半偏法原理 $R_g\\approx R_2$。【易错点】半偏法测得值偏小（因 $R_1$ 不变时总电阻变大，干路电流略小于满偏电流）；$R_1$ 应远大于 $R_g$。")
        return stem, ans, ana, opts, None, {"kind": "formula", "formula": "half_bias",
            "params": {"R": R2 * 2}, "expect": R2, "token": fmt(R2)}
    if tmpl == "sc_substitute":
        R = p["R"]
        stem = (f"用替代法测电阻时，先把待测电阻接入电路记下电流表示数，再用电阻箱替代待测电阻，调节电阻箱至电流表示数相同，"
                f"此时电阻箱示数为 ${fmt(R)}\\ \\Omega$，则待测电阻的阻值为（ ）")
        corr = f"${fmt(R)}\\ \\Omega$"
        dist = [f"${fmt(R*2)}\\ \\Omega$", f"${fmt(R/2)}\\ \\Omega$", f"${fmt(R+15)}\\ \\Omega$"]
        opts, ans = mcq_options(rng, corr, dist)
        ana = (f"解：替代法等效，$R_x=R_箱={fmt(R)}\\ \\Omega$。"
               f"【得分点】等效替代思想。【易错点】替代前后电源、电表状态不变；替代法测量准确度高。")
        return stem, ans, ana, opts, None, {"kind": "formula", "formula": "product",
            "params": {"a": R, "b": 1}, "expect": R, "token": fmt(R)}
    if tmpl == "f_halfbias":
        R2 = p["R2"]
        stem = (f"用半偏法测电流表内阻时，先调电阻箱 $R_1$ 使电流表满偏，再调电阻箱 $R_2={fmt(R2)}\\ \\Omega$ 使电流表半偏，"
                f"则电流表内阻的测量值约为 ____$\\ \\Omega$。")
        ans = f"${fmt(R2)}$"
        ana = (f"解：$R_g\\approx R_2={fmt(R2)}\\ \\Omega$。【得分点】半偏法原理。【易错点】测得值偏小。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "half_bias",
            "params": {"R": R2 * 2}, "expect": R2, "token": fmt(R2)}
    if tmpl == "f_substitute":
        R = p["R"]
        stem = (f"用替代法测电阻时，电阻箱替代待测电阻后调节至电流表示数相同，此时电阻箱示数为 ${fmt(R)}\\ \\Omega$，"
                f"则待测电阻的阻值为 ____$\\ \\Omega$。")
        ans = f"${fmt(R)}$"
        ana = (f"解：$R_x=R_箱={fmt(R)}\\ \\Omega$。【得分点】等效替代。【易错点】替代前后状态不变。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "product",
            "params": {"a": R, "b": 1}, "expect": R, "token": fmt(R)}
    if tmpl == "p_halfbias":
        R2 = p["R2"]
        stem = (f"用半偏法测电流表内阻：先调电阻箱 $R_1$ 使电流表满偏，再保持 $R_1$ 不变，调电阻箱 $R_2={fmt(R2)}\\ \\Omega$ 使电流表半偏。"
                f"求：（1）电流表内阻的测量值；（2）测量值与真实值相比是偏大还是偏小？简述理由。")
        ans = f"（1）${fmt(R2)}\\ \\Omega$；（2）偏小。"
        ana = (f"解：（1）半偏时 $R_g\\approx R_2={fmt(R2)}\\ \\Omega$。"
               f"（2）偏小。理由：并联 $R_2$ 后总电阻减小，干路电流略大于满偏电流，"
               f"通过 $R_2$ 的电流略大于半偏电流，故 $R_2$ 略小于 $R_g$。"
               f"【得分点】（1）$R_g\\approx R_2$（3 分）；（2）偏小与理由（3 分）。【易错点】误差方向说反；$R_1$ 应远大于 $R_g$。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "half_bias",
            "params": {"R": R2 * 2}, "expect": R2, "token": fmt(R2)}
    if tmpl == "p_substitute":
        R = p["R"]
        stem = (f"用替代法测一未知电阻：先把待测电阻接入电路，记下电流表示数 $I_0$；再用电阻箱替代待测电阻，"
                f"调节电阻箱至电流表示数仍为 $I_0$，此时电阻箱示数为 ${fmt(R)}\\ \\Omega$。"
                f"求：（1）待测电阻的阻值；（2）说明替代法测量准确度较高的原因。")
        ans = f"（1）${fmt(R)}\\ \\Omega$；（2）替代前后电路状态相同，电表内阻的影响被抵消。"
        ana = (f"解：（1）等效替代，$R_x=R_箱={fmt(R)}\\ \\Omega$。"
               f"（2）替代前后电源、电表状态不变，电流表示数相同说明两次接入的电阻对电路的影响相同，"
               f"故测量结果基本不受电表内阻影响，准确度较高。"
               f"【得分点】（1）等效替代（3 分）；（2）状态不变、影响抵消（3 分）。【易错点】替代后改变电源或量程。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "product",
            "params": {"a": R, "b": 1}, "expect": R, "token": fmt(R)}
    if tmpl == "sc_multi_read":
        n, k = p["n"], p["k"]
        R = n * k
        stem = (f"用多用电表欧姆挡（倍率为 $\\times{fmt(k)}$）粗测一电阻，指针指在表盘刻度 ${fmt(n)}$ 处，"
                f"则该电阻的阻值约为（ ）")
        corr = f"${fmt(R)}\\ \\Omega$"
        dist = [f"${fmt(R*10)}\\ \\Omega$", f"${fmt(R/10)}\\ \\Omega$", f"${fmt(R*5)}\\ \\Omega$"]
        opts, ans = mcq_options(rng, corr, dist)
        ana = (f"解：读数 $=$ 表盘示数 $\\times$ 倍率 $={fmt(n)}\\times{fmt(k)}={fmt(R)}\\ \\Omega$。"
               f"【得分点】欧姆挡读数规则。【易错点】忘记乘倍率；指针在表盘中值附近读数最准确。")
        return stem, ans, ana, opts, None, {"kind": "formula", "formula": "product",
            "params": {"a": n, "b": k}, "expect": R, "token": fmt(R)}
    if tmpl == "f_multi_read":
        n, k = p["n"], p["k"]
        R = n * k
        stem = (f"用多用电表欧姆挡（倍率为 $\\times{fmt(k)}$）粗测一电阻，指针指在表盘刻度 ${fmt(n)}$ 处，"
                f"则该电阻的阻值约为 ____$\\ \\Omega$。")
        ans = f"${fmt(R)}$"
        ana = (f"解：读数 $=$ 表盘示数 $\\times$ 倍率 $={fmt(R)}\\ \\Omega$。【得分点】读数规则。【易错点】忘记乘倍率。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "product",
            "params": {"a": n, "b": k}, "expect": R, "token": fmt(R)}
    if tmpl == "f_anan_u":
        R2, I2 = p["R2"], p["I2"]
        U = I2 * R2
        stem = (f"安安法中，已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，"
                f"则它两端的电压为 ____$\\ \\mathrm{{V}}$。")
        ans = f"${fmt(U)}$"
        ana = (f"解：$U=I_2R_2={fmt(U)}\\ \\mathrm{{V}}$。【得分点】已知内阻电流表当电压表用。【易错点】把电流表示数当电压。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "ohm_u",
            "params": {"I": I2, "R": R2}, "expect": U, "token": fmt(U)}
    if tmpl == "sc_anan2":
        R2, I2 = p["R2"], p["I2"]
        U = I2 * R2
        stem = (f"安安法中，已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，"
                f"则它两端的电压为（ ）")
        corr = f"${fmt(U)}\\ \\mathrm{{V}}$"
        dist = [f"${fmt(U*2)}\\ \\mathrm{{V}}$", f"${fmt(U/2)}\\ \\mathrm{{V}}$", f"${fmt(U*10)}\\ \\mathrm{{V}}$"]
        opts, ans = mcq_options(rng, corr, dist)
        ana = (f"解：$U=I_2R_2={fmt(U)}\\ \\mathrm{{V}}$，已知内阻电流表可当电压表用。"
               f"【得分点】$U=IR$、安安法原理。【易错点】把电流表示数当电压。")
        return stem, ans, ana, opts, None, {"kind": "formula", "formula": "ohm_u",
            "params": {"I": I2, "R": R2}, "expect": U, "token": fmt(U)}
    if tmpl == "f_anan":
        R2, I2, I1 = p["R2"], p["I2"], p["I1"]
        Ix = I1 - I2
        Rx = I2 * R2 / Ix
        assert abs(Rx - round(Rx, 3)) < 1e-9, "Rx 不干净"
        stem = (f"用安安法测电阻：已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）与待测电阻 $R_x$ 并联，"
                f"电流表 A₁ 测干路电流。测得 A₂ 示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，A₁ 示数为 ${fmt(I1)}\\ \\mathrm{{A}}$，"
                f"则 $R_x$ 为 ____$\\ \\Omega$。")
        ans = f"${fmt(Rx)}$"
        ana = (f"解：$R_x=I_2R_2/(I_1-I_2)={fmt(Rx)}\\ \\Omega$。【得分点】$I_x$ 减法。【易错点】把 $I_2R_2/I_1$ 当 $R_x$。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "anan",
            "params": {"I2": I2, "R2": R2, "I1": I1}, "expect": Rx, "token": fmt(Rx)}
    if tmpl == "p_method_choice":
        R2, I2, I1 = p["R2"], p["I2"], p["I1"]
        Ix = I1 - I2
        Rx = I2 * R2 / Ix
        assert abs(Rx - round(Rx, 3)) < 1e-9, "Rx 不干净"
        stem = (f"实验室只有电流表（无电压表），其中一电流表内阻已知为 ${fmt(R2)}\\ \\Omega$。"
                f"现要测一未知电阻 $R_x$，设计实验并求解："
                f"若已知内阻电流表示数为 ${fmt(I2)}\\ \\mathrm{{A}}$、干路电流表示数为 ${fmt(I1)}\\ \\mathrm{{A}}$，"
                f"求：（1）应选用什么方法？（2）$R_x$ 的阻值。")
        ans = f"（1）安安法；（2）${fmt(Rx)}\\ \\Omega$。"
        ana = (f"解：（1）只有电流表、无电压表时，选用安安法：已知内阻的电流表与 $R_x$ 并联当电压表用，另一电流表测干路电流。"
               f"（2）$U=I_2R_2={fmt(I2*R2)}\\ \\mathrm{{V}}$，$I_x=I_1-I_2={fmt(Ix)}\\ \\mathrm{{A}}$，$R_x=U/I_x={fmt(Rx)}\\ \\Omega$。"
               f"【得分点】（1）方法选择（2 分）；（2）原理与计算（4 分）。【易错点】方法与器材对应关系；$I_x$ 减法。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "anan",
            "params": {"I2": I2, "R2": R2, "I1": I1}, "expect": Rx, "token": fmt(Rx)}
    if tmpl == "p_anan":
        R2, I2, I1 = p["R2"], p["I2"], p["I1"]
        Ix = I1 - I2
        Rx = I2 * R2 / Ix
        assert abs(Rx - round(Rx, 3)) < 1e-9, "Rx 不干净"
        stem = (f"用安安法测电阻：已知内阻的电流表 A₂（内阻 ${fmt(R2)}\\ \\Omega$）与待测电阻 $R_x$ 并联，"
                f"电流表 A₁ 测干路电流。测得 A₂ 示数为 ${fmt(I2)}\\ \\mathrm{{A}}$，A₁ 示数为 ${fmt(I1)}\\ \\mathrm{{A}}$。"
                f"求：（1）$R_x$ 两端的电压；（2）通过 $R_x$ 的电流；（3）$R_x$ 的阻值。")
        ans = f"（1）${fmt(I2*R2)}\\ \\mathrm{{V}}$；（2）${fmt(Ix)}\\ \\mathrm{{A}}$；（3）${fmt(Rx)}\\ \\Omega$。"
        ana = (f"解：（1）A₂ 与 $R_x$ 并联，$U=I_2R_2={fmt(I2*R2)}\\ \\mathrm{{V}}$。"
               f"（2）$I_x=I_1-I_2={fmt(Ix)}\\ \\mathrm{{A}}$。"
               f"（3）$R_x=U/I_x={fmt(Rx)}\\ \\Omega$。"
               f"【得分点】（1）已知内阻电流表当电压表（2 分）；（2）并联分流（2 分）；（3）欧姆定律（2 分）。【易错点】$I_x$ 漏减 $I_2$。")
        return stem, ans, ana, None, anan_fig(), {"kind": "formula", "formula": "anan",
            "params": {"I2": I2, "R2": R2, "I1": I1}, "expect": Rx, "token": fmt(Rx)}
    if tmpl == "p_combo":
        n, k, U, I = p["n"], p["k"], p["U"], p["I"]
        Rr = n * k
        Rx = U / I
        assert abs(Rx - round(Rx, 3)) < 1e-9, "Rx 不干净"
        stem = (f"测一未知电阻：先用多用电表欧姆挡（倍率为 $\\times{fmt(k)}$）粗测，指针指在表盘刻度 ${fmt(n)}$ 处；"
                f"再用伏安法精测，测得待测电阻两端电压为 ${fmt(U)}\\ \\mathrm{{V}}$，通过的电流为 ${fmt(I)}\\ \\mathrm{{A}}$。"
                f"求：（1）欧姆挡粗测值；（2）伏安法精测值；（3）说明粗测值与精测值不一致时应以哪个为准。")
        ans = f"（1）${fmt(Rr)}\\ \\Omega$；（2）${fmt(Rx)}\\ \\Omega$；（3）以伏安法精测值为准。"
        ana = (f"解：（1）粗测值 $=$ 表盘示数 $\\times$ 倍率 $={fmt(n)}\\times{fmt(k)}={fmt(Rr)}\\ \\Omega$。"
               f"（2）精测值 $R_x=U/I={fmt(U)}/{fmt(I)}={fmt(Rx)}\\ \\Omega$。"
               f"（3）以伏安法精测值为准。欧姆挡测得的是粗略值，表盘刻度不均匀、读数误差大；伏安法直接测 $U$、$I$，精度更高。"
               f"【得分点】（1）读数规则（2 分）；（2）$R=U/I$（2 分）；（3）精度比较（2 分）。【易错点】把粗测值当精确值。")
        return stem, ans, ana, None, None, {"kind": "formula", "formula": "quotient",
            "params": {"a": U, "b": I}, "expect": Rx, "token": fmt(Rx)}
    raise ValueError(tmpl)

# ---------------- 方法 B：逐题新题干（选项/答案/解析不动） ----------------
B_STEMS = {
    "PHY-BX3-282-A-04": "半偏法测电流表内阻时，先调电阻箱 $R_1$ 使电流表满偏，再并联电阻箱 $R_2$ 使电流表半偏。关于 $R_g$ 与 $R_2$ 的关系以及 $R_1$ 的选取，下列说法正确的有（ ）",
    "PHY-BX3-279-A-03": "用伏安法测电阻时，待测电阻的阻值很大，电压表的内阻相比之下很小，电流表的内阻相比之下很大。为减小由电表内阻引起的系统误差，应选用（ ）",
    "PHY-BX3-281-C-02": "某同学用伏安法测一只阻值较大的电阻，所用电压表内阻远小于待测电阻，所用电流表内阻远大于待测电阻。综合考虑分流与分压的影响，应选用（ ）",
    "PHY-BX3-282-B-02": "实验室用伏安法测电阻，已知待测电阻远大于电压表内阻，同时远小于电流表内阻。按内外接法的选择原则，应选用（ ）",
    "PHY-BX3-283-A-02": "用伏安法测电阻时，若待测电阻与电压表内阻、电流表内阻的大小关系为：远大于电压表内阻、远小于电流表内阻，则电流表的接法应选用（ ）",
    "PHY-BX3-282-B-04": "用替代法测电阻时，电阻箱替代待测电阻后调节到电流表示数不变。关于这种方法的测量准确度与电表内阻的影响，下列说法正确的有（ ）",
    "PHY-BX3-283-A-04": "替代法测电阻以等效替代为原理，关于它能否消除电表内阻带来的误差、准确度是否较高，下列说法正确的有（ ）",
    "PHY-BX3-279-B-02": "用多用电表欧姆挡测量一只未知电阻，测量前发现指针不在表盘左端零刻度处，且尚未选择倍率挡。为保证读数可靠，测量前应进行的操作是（ ）",
    "PHY-BX3-280-A-02": "第一次使用一块多用电表测电阻，表笔短接后指针不在欧姆零刻度处。正式测量一只电阻之前，应进行的操作是（ ）",
    "PHY-BX3-282-C-01": "用多用电表欧姆挡粗测电阻前，需要先让表针指零并选好量程。关于测量前的准备工作，应进行的操作是（ ）",
    "PHY-BX3-283-B-01": "某同学拿起多用电表准备测电阻，欧姆挡的倍率尚未选定，指针也没有调到零位。开始测量之前，应进行的操作是（ ）",
    "PHY-BX3-282-C-02": "测一只未知电阻时，先用多用电表欧姆挡粗测，再用伏安法精测。关于先粗测后精测这一组合流程的合理做法，下列说法中正确的是（ ）",
    "PHY-BX3-283-B-02": "用伏安法精测电阻之前，先用多用电表欧姆挡粗测一遍，粗测得到的阻值大小对精测时的接法与量程选择有什么作用，下列说法中正确的是（ ）",
    "PHY-BX3-282-C-04": "安安法中 $R_x$ 的分母是 $I_1-I_2$，伏伏法中 $R_x$ 的分子是 $U_1-U_2$，两个减法都不能漏。关于这两个公式的正误，下列说法中正确的有（ ）",
    "PHY-BX3-283-B-04": "已知内阻的电流表与电压表分别在安安法、伏伏法中当另一块表用，两种方法的计算公式各不相同。关于这两个公式，下列说法中正确的有（ ）",
    "PHY-BX3-280-B-01": "安安法、伏伏法、替代法与半偏法测电压表内阻这几种方法中，哪一种方法在实验时不需要事先知道电表的内阻（ ）",
    "PHY-BX3-281-A-01": "比较几种测电阻方法对已知条件的要求：有的要已知电流表内阻，有的要已知电压表内阻。下列方法中不需要已知电表内阻的是（ ）",
    "PHY-BX3-283-C-04": "用多用电表欧姆挡粗测电阻时，待测电阻应不应该带电测量，换挡之后应不应该重新调零，下列说法中正确的有（ ）",
}

def main():
    rep = json.load(open(os.path.join(HERE, "dedup-cross.json"), encoding="utf-8"))
    assert len(PARAMS) + len(B_STEMS) == rep["to_replace_count"] == 46, (len(PARAMS), len(B_STEMS))
    assert set(PARAMS) | set(B_STEMS) == {r["qid"] for r in rep["replacements"]}
    assert not (set(PARAMS) & set(B_STEMS))

    data = json.load(open(os.path.join(HERE, "phys-bx3-cross.json"), encoding="utf-8"))
    by_id = {q["id"]: q for q in data}
    # 全库判重基准：本章 keeper 题干 + 其余五章全部题干 + keeper 表
    other_stems = set()
    for ch in ("ch9", "ch10", "ch11", "ch12", "ch13"):
        for q in json.load(open(os.path.join(HERE, f"phys-bx3-{ch}.json"), encoding="utf-8")):
            other_stems.add(exact(q["stem"]))
    keeper = json.load(open(os.path.join(HERE, "dedup-keeper-stems.json"), encoding="utf-8"))
    keeper_stems = {exact(s) for s in keeper["stems"]}
    replaced = set(PARAMS) | set(B_STEMS)
    base_stems = {exact(q["stem"]) for q in data if q["id"] not in replaced}
    new_checks = {}
    nA = nB = 0
    for qid in sorted(replaced):
        q = by_id[qid]
        rng = random.Random(qid)  # 确定性洗牌
        if qid in PARAMS:
            stem, ans, ana, opts, fig, check = gen_A(qid, rng)
            # 独立复算（与校验脚本同公式）
            f = check["formula"]; prm = check["params"]
            if f == "half_bias":
                got = prm["R"] / 2
            elif f == "product":
                got = prm["a"] * prm["b"]
            elif f == "ohm_u":
                got = prm["I"] * prm["R"]
            elif f == "anan":
                got = prm["I2"] * prm["R2"] / (prm["I1"] - prm["I2"])
            elif f == "quotient":
                got = prm["a"] / prm["b"]
            else:
                raise ValueError(f)
            assert abs(got - check["expect"]) <= 0.02 * abs(check["expect"]), (qid, got, check)
            q["stem"], q["answer"], q["analysis"] = stem, ans, ana
            if opts is not None:
                assert len({o[3:].strip() for o in opts}) == 4, qid
                q["options"] = opts
            else:
                q.pop("options", None)
            if fig is not None:
                q["figure"] = fig
            else:
                q.pop("figure", None)
            new_checks[qid] = check
            nA += 1
        else:
            stem = B_STEMS[qid]
            q["stem"] = stem
            nB += 1
        # 判重：新题干与三者均不重复
        es = exact(stem)
        assert es not in base_stems, f"{qid} 与本章其他题干重复"
        assert es not in other_stems, f"{qid} 与其余五章题干重复"
        assert es not in keeper_stems, f"{qid} 与 keeper 表重复"
        base_stems.add(es)
        for bad in FORBIDDEN:
            assert bad not in q["stem"] + q["answer"] + q["analysis"], (qid, bad)
        assert "×" not in q["stem"] + q["answer"] + q["analysis"], qid
        assert q["stem"].count("$") % 2 == 0 and q["answer"].count("$") % 2 == 0 and q["analysis"].count("$") % 2 == 0, qid
    # 本章不同题干数自查
    stems = [exact(q["stem"]) for q in data]
    print("本章不同题干数：", len(set(stems)), "/", len(stems))
    assert len(set(stems)) == len(stems), "本章内仍有重复题干"

    with open(os.path.join(HERE, "phys-bx3-cross.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    # 更新校验脚本 CHECKS（仅 A 类；B 类不动）
    vpath = os.path.join(HERE, "verify_phys-bx3-cross.py")
    src = open(vpath, encoding="utf-8").read()
    m = re.search(r"CHECKS = \{.*?\n\}\n(?=EXPECT_TOTAL)", src, re.S)
    assert m, "未找到 CHECKS 段"
    checks = json.loads(m.group(0)[len("CHECKS = "):])
    assert len(checks) == 144
    checks.update(new_checks)
    src = src[:m.start()] + "CHECKS = " + json.dumps(checks, ensure_ascii=False, indent=1) + "\n" + src[m.end():]
    with open(vpath, "w", encoding="utf-8") as f:
        f.write(src)
    print(f"替换完成：A={nA}，B={nB}，C=0，共 {nA+nB} 道；CHECKS 更新 {len(new_checks)} 条")

if __name__ == "__main__":
    main()
