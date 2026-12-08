# -*- coding: utf-8 -*-
"""第十二章（电能 能量守恒定律）全库去重执行脚本。

任务：第十二章共 1608 道，需替换 1041 道（清单 packages/dedup-ch12.json），
替换后本章不同题干数应为 1608。

方法：
(A) 数值重生（数值类模板）：复用 packages/gen_phys_bx3_ch12.py 的原模板函数
    （题干/选项/解析/图的 LaTeX 与格式逐字不变），只把参数取值表拓宽，并用
    SeqRng 按预定顺序向模板函数注入新参数组合。原参数表很小（如 f_pmax 只有
    12 种组合、p_bulb 只有 12 种），拓宽后见下面的 CANDS（只取干净值：整数或
    一位小数；电容电荷量用科学计数法，尾数至多两位小数）。每道题按 qid 种子
    打乱候选组合，取第一个题干（去空白 exact）不在全库 keeper 表
    （packages/dedup-keeper-stems.json，3331 条）且不在本轮已生成新题干中
    的组合；选项干扰项冲突时跳过该组合。
(B) 题干改写（概念类模板 mc_*/sc_dynamic_concept/sc_fault/sc_emf_exp）：
    只改题干，选项/答案/解析/图不动。通用包装题干改写为贴合本组选项内容
    的具体题干（主题词 + 句式组合，逐池枚举），不改变题意、不泄露答案；
    故障/动态类保留原症状与动作语义（滑片方向、开关闭合、支路断开均不动，
    有图者保留“如图所示”，无图者不加）。
(C) 全新仿制：本轮未启用（(A)(B) 均有足量候选）；若某池候选耗尽，脚本会
    报错退出而不是静默降级。

只改 packages/phys-bx3-ch12.json 与 packages/verify_phys-bx3-ch12.py 的
CHECKS 段（(A) 更新对应条目，(B) 不动）；不改其他章、不改 manifest、不提交。
运行：python3 packages/dedup_gen_ch12.py
"""
import itertools
import json
import os
import random
import re
import subprocess
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_phys_bx3_ch12 as GEN  # noqa: E402  （只复用其模板函数，不跑其 main）

BASE = os.path.dirname(os.path.abspath(__file__))
PACK_PATH = os.path.join(BASE, "phys-bx3-ch12.json")
DEDUP_PATH = os.path.join(BASE, "dedup-ch12.json")
KEEPER_PATH = os.path.join(BASE, "dedup-keeper-stems.json")
VERIFY_PATH = os.path.join(BASE, "verify_phys-bx3-ch12.py")
FORBIDDEN_TASK = ["叉乘", "叉积", "混合积", "行列式", "洛必达", "泰勒", "定积分"]


def exact(s):
    return re.sub(r"\s+", "", str(s))


def clean1(x):
    """干净值：整数或一位小数。"""
    if abs(x - round(x)) < 1e-9:
        return True
    return abs(x * 10 - round(x * 10)) < 1e-9


class SeqRng(random.Random):
    """按预定队列回答 rng.choice，其余（shuffle 等）走正常随机。"""

    def __init__(self, seed, queue):
        super().__init__(seed)
        self._q = list(queue)

    def choice(self, seq):
        if self._q:
            return self._q.pop(0)
        return super().choice(seq)


# ================= (A) 拓宽的参数表 =================
# 每项：模板函数名 -> (函数, 候选参数元组列表, 候选元组 -> 注入队列)
# 注入队列顺序必须与原函数内 rng.choice 调用顺序一致（已逐函数核对）。
U_POWER = [3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 24, 30, 36, 48, 60, 110, 220]
I_POWER = [0.2, 0.25, 0.5, 0.8, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]
POWER_CANDS = [(u, i) for u in U_POWER for i in I_POWER]  # 238 组

JOULE_CANDS = [(i, r, t)
               for i in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6]
               for r in [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]
               for t in [5, 10, 15, 20, 30, 45, 60, 90, 120, 180, 240, 300]
               if clean1(i ** 2 * r * t)]  # Q 干净

# 闭合电路电流类：先定电流 I 与总电阻 total，再拆 E=I*total、R=total-r，
# 保证 I、U、P 全是干净值。候选元组 (I, total, r)，注入队列 [E, R, r]。
CLOSED_CANDS = [(i, tot, r)
                for i in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6]
                for tot in [3, 4, 5, 6, 8, 9, 10, 12, 15]
                for r in [0.5, 1, 1.5, 2, 3]
                if tot - r > 0 and clean1(i * tot)]  # 234 组


def _closed_queue(c):
    i, tot, r = c
    return [i * tot, tot - r, r]


TERMINAL_CANDS = [(e, i, r)
                  for e in [3, 4.5, 6, 7.5, 9, 12, 15, 18, 24, 30, 36]
                  for i in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5]
                  for r in [0.5, 1, 1.5, 2, 2.5, 3, 4]
                  if e - i * r > 0 and clean1(e - i * r) and clean1(i * r)]  # 502 组

PMAX_CANDS = [(e, r)
              for e in [3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30, 36, 40, 48, 60]
              for r in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]
              if clean1(e ** 2 / (4 * r)) and clean1(e ** 2 / r)]  # 139 组

EFF_CANDS = [(R, r)
             for R in list(range(1, 31)) + [36, 40, 45, 48, 60, 72]
             for r in list(range(1, 16)) + [18, 20, 24]
             if clean1(100 * R / (R + r))]  # 132 组（干扰项冲突者生成时跳过）

MOTOR_CANDS = [(u, i, r)
               for u in [12, 18, 24, 36, 48, 60, 110, 220, 240]
               for i in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]
               for r in [0.5, 1, 1.5, 2, 3, 4, 5, 6, 8]
               if u * i - i ** 2 * r > 0
               and clean1(u * i - i ** 2 * r) and clean1(i ** 2 * r)]  # 786 组

CAP_CANDS = [(c, R, i)
             for c in [2, 3, 4, 5, 6, 8, 10, 12, 15, 20]
             for R in [1, 2, 3, 4, 5, 6, 8, 10]
             for i in [0.5, 1, 1.5, 2, 2.5, 3]
             if clean1(i * R)]  # 480 组

CAPDQ_CANDS = [(c, du)
               for c in [2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 50]
               for du in [2, 4, 5, 8, 10, 15, 20, 25, 30, 40, 50, 60, 100]]  # 169 组

# p_closed_calc：同闭合电路参数化，另要求 U=I*R、P=I^2*R 干净。
PCLOSED_CANDS = [(i, tot, r)
                 for (i, tot, r) in CLOSED_CANDS
                 if clean1(i * (tot - r)) and clean1(i ** 2 * (tot - r))]

UI_CANDS = [(e, r, i1, d)
            for e in [3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 24]
            for r in [0.5, 1, 1.5, 2, 2.5, 3, 4]
            for i1 in [0.5, 1, 1.5, 2, 3]
            for d in [0.5, 1, 1.5, 2, 3]
            if 0 < (i1 + d) * r < e and clean1(e - i1 * r)
            and clean1(e - (i1 + d) * r)]  # 1288 组

# p_cap_circuit：先定电流 I，E=I*(R1+R2)。候选 (I, R1, R2, C)，注入 [E, R1, R2, C]。
PCAP_CANDS = [(i, r1, r2, c)
              for i in [0.5, 1, 1.5, 2, 2.5, 3]
              for r1 in [1, 2, 3, 4, 5, 6, 8]
              for r2 in [1, 2, 3, 4, 5, 6, 8]
              for c in [2, 3, 4, 5, 6, 8, 10, 12, 15, 20]
              if clean1(i * (r1 + r2)) and clean1(i * r2)]


def _pcap_queue(c):
    i, r1, r2, cc = c
    return [i * (r1 + r2), r1, r2, cc]


# p_dynamic_calc：r=1 固定，R2b=2*R2a；要求调节前后 I、U 全干净。
PDYN_CANDS = [(e, r1, r2a)
              for e in [4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30]
              for r1 in [1, 2, 3, 4, 5, 6, 7, 8]
              for r2a in [1, 2, 3, 4, 5, 6, 7, 8]
              if clean1(e / (r1 + r2a + 1)) and clean1(e / (r1 + 2 * r2a + 1))
              and clean1(e - e / (r1 + r2a + 1))
              and clean1(e - e / (r1 + 2 * r2a + 1))]  # 83 组

BULB_CANDS = [(u0, i0)
              for u0 in [1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7.5, 8, 9, 10, 12, 15, 18]
              for i0 in [0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 0.8,
                         1, 1.25, 1.5, 2, 2.5, 3]
              if clean1(u0 / i0) and clean1(u0 * i0)]  # 144 组

# p_motor：同 sc_motor 参数表，另要求效率百分数干净。
PMOTOR_CANDS = [(u, i, r) for (u, i, r) in MOTOR_CANDS
                if clean1(100 * (u * i - i ** 2 * r) / (u * i))]  # 157 组

NUMERIC = {
    "sc_power_ui": (GEN.sc_power_ui, POWER_CANDS, lambda c: list(c)),
    "sc_joule": (GEN.sc_joule, JOULE_CANDS, lambda c: list(c)),
    "sc_closed_i": (GEN.sc_closed_i, CLOSED_CANDS, _closed_queue),
    "sc_terminal_u": (GEN.sc_terminal_u, TERMINAL_CANDS, lambda c: list(c)),
    "sc_pmax": (GEN.sc_pmax, PMAX_CANDS, lambda c: list(c)),
    "sc_efficiency": (GEN.sc_efficiency, EFF_CANDS, lambda c: list(c)),
    "sc_motor": (GEN.sc_motor, MOTOR_CANDS, lambda c: list(c)),
    "sc_cap_circuit": (GEN.sc_cap_circuit, CAP_CANDS, lambda c: list(c)),
    "f_power_ui": (GEN.f_power_ui, POWER_CANDS, lambda c: list(c)),
    "f_joule": (GEN.f_joule, JOULE_CANDS, lambda c: list(c)),
    "f_closed_i": (GEN.f_closed_i, CLOSED_CANDS, _closed_queue),
    "f_terminal_u": (GEN.f_terminal_u, TERMINAL_CANDS, lambda c: list(c)),
    "f_pmax": (GEN.f_pmax, PMAX_CANDS, lambda c: list(c)),
    "f_cap_dq": (GEN.f_cap_dq, CAPDQ_CANDS, lambda c: list(c)),
    "p_closed_calc": (GEN.p_closed_calc, PCLOSED_CANDS, _closed_queue),
    "p_ui_graph": (GEN.p_ui_graph, UI_CANDS, lambda c: list(c)),
    "p_cap_circuit": (GEN.p_cap_circuit, PCAP_CANDS, _pcap_queue),
    "p_dynamic_calc": (GEN.p_dynamic_calc, PDYN_CANDS, lambda c: list(c)),
    "p_bulb_workpoint": (GEN.p_bulb_workpoint, BULB_CANDS, lambda c: list(c)),
    "p_motor": (GEN.p_motor, PMOTOR_CANDS, lambda c: list(c)),
}

# ================= (B) 概念题题干改写：主题词 × 句式 =================
# 句式模板（{T} 为主题词）。多选用“正确的有”，单选用“正确的是”。
FRAMING_MULTI = [
    "关于{T}，下列说法正确的有（ ）",
    "下列关于{T}的说法，正确的有（ ）",
    "关于{T}的以下说法，正确的有（ ）",
    "在学习{T}时，下列说法正确的有（ ）",
    "结合{T}，下列说法正确的有（ ）",
    "下列说法中，关于{T}正确的有（ ）",
    "关于{T}，下列说法中正确的有（ ）",
    "判断下列关于{T}的说法，正确的有（ ）",
    "根据所学知识，关于{T}，下列说法正确的有（ ）",
    "运用所学知识判断，关于{T}，下列说法正确的有（ ）",
    "就{T}而言，下列说法正确的有（ ）",
    "下列关于{T}的相关说法，正确的有（ ）",
]
FRAMING_SINGLE = [
    "关于{T}，下列说法正确的是（ ）",
    "下列关于{T}的说法，正确的是（ ）",
    "关于{T}的以下说法，正确的是（ ）",
    "判断下列关于{T}的说法，正确的是（ ）",
    "关于{T}，下列说法中正确的是（ ）",
    "下列说法中，关于{T}正确的是（ ）",
    "在学习{T}时，下列说法正确的是（ ）",
    "根据所学知识，关于{T}，下列说法正确的是（ ）",
    "就{T}而言，下列说法正确的是（ ）",
    "结合{T}，下列说法正确的是（ ）",
    "运用所学知识判断，关于{T}，下列说法正确的是（ ）",
    "关于{T}的相关内容，下列说法正确的是（ ）",
]

# 多选模板：(识别关键词, 主题词表)。关键词在“正确选项文本”中匹配。
MC_TOPICS = {
    "mc_closed": [
        ("没有接入电路", ["电源电动势的含义与决定因素", "电源电动势的概念与决定因素",
                        "电动势的意义及其决定因素"]),
        ("闭合电路中电流 $I=E/(R+r)$", ["闭合电路欧姆定律与路端电压的变化",
                                      "闭合电路中电流与路端电压的规律",
                                      "闭合电路欧姆定律及其路端电压关系"]),
        ("外电路断开时路端电压等于电动势", ["电路断开与短路时的路端电压和电流",
                                        "断路与短路状态下的路端电压和电流",
                                        "外电路断开和短路两种特殊状态"]),
        ("纵轴截距为电动势", ["电源 U-I 图像的截距与斜率",
                            "电源 U-I 图像中截距和斜率的含义",
                            "由电源 U-I 图像读取电动势和内阻"]),
        ("内阻消耗功率", ["电源的总功率与内阻消耗的功率",
                        "电源总功率和内阻热功率的计算",
                        "电源功率分配：总功率与内阻功率"]),
        ("交点处路端电压与电流相同", ["不同电源 U-I 图像交点的含义",
                                    "两条电源 U-I 图线的交点比较",
                                    "不同电源 U-I 图像的纵轴截距比较"]),
    ],
    "mc_power_eff": [
        ("先增大后减小", ["电源输出功率随外电阻的变化规律",
                        "电源输出功率的最大值条件",
                        "电源输出功率与外电阻的关系"]),
        ("效率为 $50", ["电源效率随外电阻的变化规律",
                       "电源输出功率最大时的效率",
                       "电源效率与输出功率最大值的联系"]),
        ("用电器获得最大功率的条件", ["用电器获得最大功率的条件",
                                    "用电器功率最大的条件与电动机的能量关系",
                                    "用电器最大功率条件及电动机的工作特点"]),
        ("都成立", ["纯电阻与非纯电阻电路的功率公式",
                   "纯电阻电路和非纯电阻电路中功率公式的适用范围",
                   "不同电路中电功率公式的适用情况"]),
        ("适用于一切电路的发热计算", ["焦耳热与电功公式的适用范围",
                                    "电功和焦耳热公式的适用对象",
                                    "电功与焦耳热的计算公式"]),
        ("额定功率是用电器正常工作时的功率", ["用电器的额定功率与实际功率",
                                            "额定功率和实际功率的区别与联系",
                                            "用电器额定功率与实际功率的关系"]),
    ],
    "mc_dynamic": [
        ("程序法：先判断", ["电路动态分析的程序法",
                          "动态电路分析的推理步骤",
                          "用程序法分析电路动态变化"]),
        ("串反并同", ["电路动态分析中的“串反并同”结论",
                    "动态分析结论“串反并同”的适用",
                    "“串反并同”与极限法在动态分析中的应用"]),
        ("变化量分析可用", ["电表示数变化量的分析方法",
                          "灯泡亮度与电表示数变化量的判断",
                          "电表示数变化量与灯泡亮度的分析"]),
        ("含电容器的动态电路中", ["含电容器动态电路的分析",
                                "含电容器电路与开关通断的动态分析",
                                "含电容器电路的动态变化特点"]),
        ("接入电路的电阻连续变化", ["滑动变阻器滑片移动时的动态分析",
                                  "滑片移动与电源电动势在动态分析中的处理",
                                  "滑动变阻器调节过程中的电路变化"]),
        ("电压表内阻很大", ["电压表与电流表内阻对电路的影响",
                          "电表内阻在电路分析中的近似处理",
                          "电压表和电流表接入电路时的特点"]),
    ],
    "mc_fault_exp": [
        ("断路时，断路处电流为零", ["电路断路与短路的电表示数特征",
                                  "断路和短路故障的判断依据",
                                  "电路故障时断路与短路的特点"]),
        ("逐段检测法", ["电路故障的检测方法",
                      "用电流表与多用电表检测电路故障",
                      "电路故障检测的操作方法"]),
        ("均偏小", ["伏安法测电动势和内阻的误差",
                  "安阻法与伏阻法测电动势和内阻",
                  "测量电源电动势和内阻的实验方法与误差"]),
        ("可保护电路、减小误差", ["测电动势和内阻实验中的器材选择",
                                "测量电源电动势和内阻实验的器材作用",
                                "测电动势和内阻实验中定值电阻的作用"]),
        ("伏安特性曲线是曲线", ["小灯泡伏安特性曲线的特点",
                              "由小灯泡伏安特性曲线求电阻",
                              "小灯泡伏安特性曲线及其应用"]),
        ("能源利用效率越高", ["能源利用效率与节约用电",
                            "能源的可持续发展与节约用电",
                            "能源利用效率和节约用电的要求"]),
    ],
}

# sc_emf_exp：(识别关键词, 主题词表)，单选句式。
EMF_TOPICS = [
    ("纵轴截距与斜率绝对值求", ["测量电源电动势和内阻的实验原理",
                              "用 U-I 图像测量电源电动势和内阻的方法",
                              "测量电源电动势和内阻实验中 U-I 图像的应用"]),
    ("纵轴截距仍为电动势", ["U-I 图像纵轴不从零开始时的处理",
                          "电源 U-I 图像纵轴截距的读取方法",
                          "U-I 图像不过原点时的电动势与内阻求法"]),
    ("测得电动势偏小、内阻偏小", ["伏安法测电动势和内阻的误差",
                                "伏安法测量电源电动势和内阻时的系统误差",
                                "电流表外接时测电动势和内阻的误差方向"]),
    ("安阻法用电流表与电阻箱", ["安阻法与伏阻法测量电源电动势和内阻",
                              "用安阻法和伏阻法测量电源电动势和内阻",
                              "安阻法、伏阻法测电动势和内阻的原理与器材"]),
]

# sc_fault：按正确选项识别池；各池症状分句变体（顺序与语义保持不变）。
FAULT_POOLS = [
    ("灯泡所在支路断路", {  # 池1：灯不亮、电流表为零、电压表近电动势
        "opener": ["如图所示，闭合开关后", "如图所示，开关闭合后", "如图所示，接通电路后",
                   "在如图所示的电路中，闭合开关后", "在如图所示的电路中，开关闭合后"],
        "lamp": ["灯泡不亮", "小灯泡 L 不亮", "灯 L 不亮", "灯泡 L 不亮"],
        "amp": ["电流表示数为零", "电流表无示数", "电流表读数为零", "电流表示数是零"],
        "volt": ["电压表示数接近电源电动势", "电压表读数接近电源电动势",
                 "电压表示数几乎等于电源电动势", "电压表读数几乎等于电动势"],
        "tail": ["则电路故障可能是（ ）", "则最可能发生的故障是（ ）",
                 "则该电路的故障可能是（ ）", "则电路最可能出现的故障是（ ）"],
        "fmt": "{opener}{lamp}，{amp}，{volt}，{tail}",
    }),
    ("灯泡短路", {  # 池2：电流表示数很大、灯泡不亮（正确选项文本恰为“灯泡短路”）
        "opener": ["如图所示，闭合开关后", "如图所示，开关闭合后", "如图所示，接通电路后",
                   "在如图所示的电路中，闭合开关后", "在如图所示的电路中，开关闭合后"],
        "amp": ["电流表示数很大", "电流表读数很大", "电流表示数远大于正常值",
                "电流表指针偏转很大"],
        "lamp": ["灯泡不亮", "小灯泡 L 不亮", "灯 L 不亮", "灯泡 L 不亮"],
        "tail": ["则电路故障可能是（ ）", "则最可能发生的故障是（ ）",
                 "则该电路的故障可能是（ ）", "则电路最可能出现的故障是（ ）"],
        "fmt": "{opener}{amp}，{lamp}，{tail}",
    }),
    ("电压表短路或电压表所并联部分短路", {  # 池3：电压表为零、电流表不为零
        "opener": ["如图所示，", "在如图所示的电路中，", "如图所示电路中，"],
        "volt": ["电压表示数为零", "电压表无示数", "电压表读数为零", "电压表示数是零"],
        "amp": ["电流表示数不为零", "电流表有示数", "电流表读数不为零",
                "电流表示数不是零"],
        "tail": ["则故障可能是（ ）", "则最可能发生的故障是（ ）",
                 "则该电路的故障可能是（ ）", "则电路最可能出现的故障是（ ）"],
        "fmt": "{opener}{volt}，{amp}，{tail}",
    }),
    ("应先断开电源，再逐段测量", {  # 池4：多用电表欧姆挡操作，无图
        "topics": ["用多用电表欧姆挡检测电路故障的操作要求",
                   "多用电表欧姆挡检测故障时的正确操作",
                   "使用多用电表欧姆挡排查电路故障的方法",
                   "多用电表欧姆挡检测电路故障时应注意的操作"],
        "fmt": None,
    }),
]

# sc_dynamic_concept：按正确选项识别池。
DYNAMIC_POOLS = [
    ("小灯泡变暗", {  # 池1：滑片向右、接入电阻增大
        "opener": ["如图所示，", "在如图所示的电路中，", "如图所示电路中，"],
        "slider": ["滑动变阻器滑片向右移动", "滑动变阻器的滑片向右滑动",
                   "将滑动变阻器的滑片向右移动", "滑动变阻器滑片向右滑"],
        "effect": ["使接入电路的电阻增大", "接入电路的电阻变大",
                   "使接入电阻增大", "使接入电路的电阻变大"],
        "tail": ["则下列说法正确的是（ ）", "则下列说法中正确的是（ ）",
                 "下列说法正确的是（ ）", "则下列说法中，正确的是（ ）"],
        "fmt": "{opener}{slider}{effect}，{tail}",
    }),
    ("外电阻减小，干路电流增大", {  # 池2：开关 S 闭合前后对比
        "opener": ["如图所示，", "在如图所示的电路中，", "如图所示电路中，"],
        "switch": ["开关 S 闭合后与闭合前相比", "开关 S 闭合前后相比",
                   "将开关 S 闭合后与闭合前相比", "开关 S 由断开变为闭合后，与闭合前相比"],
        "tail": ["则下列说法正确的是（ ）", "则下列说法中正确的是（ ）",
                 "下列说法正确的是（ ）", "则下列说法中，正确的是（ ）"],
        "fmt": "{opener}{switch}，{tail}",
    }),
    ("串联的元件电流、电压变化与之相反", {  # 池3：“串反并同”结论，无图
        "topics": ["电路动态分析中的“串反并同”结论",
                   "动态电路分析的“串反并同”规律",
                   "“串反并同”在电路动态分析中的应用",
                   "电路动态分析结论“串反并同”的内容"],
        "fmt": None,
    }),
    ("变亮（外电阻增大", {  # 池4：电阻与灯泡并联、断开该支路
        "opener": ["如图所示，", "在如图所示的电路中，", "如图所示电路中，"],
        "pair": ["一电阻与灯泡并联", "某电阻与小灯泡并联",
                 "一个电阻与灯泡并联在电路中", "一电阻与灯泡并联在电路中"],
        "disc": ["断开该电阻所在支路后", "将该电阻所在支路断开后",
                 "断开该电阻的支路后", "将该电阻所在支路断开以后"],
        "bright": ["灯泡亮度将", "灯泡的亮度将", "小灯泡的亮度将", "灯泡亮度将会"],
        "fmt": "{opener}{pair}，{disc}，{bright}（ ）",
    }),
]


def correct_texts(q):
    """按答案字母取正确选项文本（去 'A. ' 前缀）。"""
    opts = q.get("options") or []
    letters = q["answer"]
    out = []
    for ch in letters:
        if ch in "ABCD":
            out.append(opts[ord(ch) - 65][3:].strip())
    return out


def _pick_pool(pools, corr_joined, qid):
    for key, spec in pools:
        if key in corr_joined:
            return key, spec
    raise RuntimeError(f"{qid}: 无法识别概念池，正确选项={corr_joined!r}")


def _iter_topic_stems(framings, topics, seed):
    combos = [(f, t) for f in framings for t in topics]
    random.Random(seed).shuffle(combos)
    for f, t in combos:
        yield f.format(T=t)


def _iter_clause_stems(spec, seed):
    """按池的 fmt 模板组合分句。fmt 占位符即分句键名（topics 池走句式×主题）。"""
    if "topics" in spec:
        yield from _iter_topic_stems(FRAMING_SINGLE, spec["topics"], seed)
        return
    fmt = spec["fmt"]
    keys = [k for k in spec if k not in ("fmt",)]
    combos = list(itertools.product(*[spec[k] for k in keys]))
    random.Random(seed).shuffle(combos)
    for combo in combos:
        parts = dict(zip(keys, combo))
        yield fmt.format(**parts)


def gen_concept_stem(tpl, q, seed):
    """返回 (stem 生成器, 池标识)。只产题干，不动选项/答案/解析/图。"""
    corr = correct_texts(q)
    joined = "|".join(corr)
    if tpl in MC_TOPICS:
        key, topics = None, None
        for kw, tps in MC_TOPICS[tpl]:
            if kw in joined:
                key, topics = kw, tps
                break
        if topics is None:
            raise RuntimeError(f"{q['id']}: 多选池无法识别，正确选项={joined!r}")
        return _iter_topic_stems(FRAMING_MULTI, topics, seed), f"mc:{key[:12]}"
    if tpl == "sc_emf_exp":
        for kw, tps in EMF_TOPICS:
            if kw in joined:
                return _iter_topic_stems(FRAMING_SINGLE, tps, seed), f"emf:{kw[:12]}"
        raise RuntimeError(f"{q['id']}: 实验池无法识别，正确选项={joined!r}")
    if tpl == "sc_fault":
        for key, spec in FAULT_POOLS:
            hit = (corr[0] == "灯泡短路") if key == "灯泡短路" else (key in joined)
            if hit:
                return _iter_clause_stems(spec, seed), f"fault:{key[:12]}"
        raise RuntimeError(f"{q['id']}: 故障池无法识别，正确选项={joined!r}")
    if tpl == "sc_dynamic_concept":
        for key, spec in DYNAMIC_POOLS:
            if key in joined:
                return _iter_clause_stems(spec, seed), f"dyn:{key[:12]}"
        raise RuntimeError(f"{q['id']}: 动态池无法识别，正确选项={joined!r}")
    raise RuntimeError(f"{q['id']}: 未知概念模板 {tpl}")

# ================= 主驱动 =================
VERIFY_FORBIDDEN_EXTRA = ["微积分", "偏导", "拉格朗日", "高斯定理", "安培环路",
                          "麦克斯韦方程组", "矢量叉乘", "旋度", "散度",
                          "选必二", "大学物理"]


def _json_safe(o):
    if isinstance(o, dict):
        return {k: _json_safe(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_json_safe(v) for v in o]
    if isinstance(o, (str, int, float, bool)) or o is None:
        return o
    return str(o)


def load_checks():
    src = open(VERIFY_PATH, encoding="utf-8").read()
    i = src.index("CHECKS = {")
    j = src.index("\n}\n", i)
    start = i + len("CHECKS = ")
    span = src[start:j + 2]
    return json.loads(span), src, start, j + 2


def gen_numeric(tpl, qid, q, forbidden):
    fn, cands, to_queue = NUMERIC[tpl]
    order = list(cands)
    random.Random(zlib.crc32(qid.encode())).shuffle(order)
    orig_diff = (q["difficulty"]["gaokao"], q["difficulty"]["school"])
    orig_has_fig = bool(q.get("figure"))
    for cand in order:
        rng = SeqRng(f"{qid}|{cand!r}", to_queue(cand))
        try:
            stem, ans, ana, opts, fig, check, diff = fn(rng, 172, 0)
        except AssertionError:
            continue  # 干扰项冲突，换下一组参数
        if exact(stem) in forbidden:
            continue
        if diff != orig_diff:
            raise RuntimeError(f"{qid}: 模板难度 {diff} 与原题 {orig_diff} 不符")
        if bool(fig) != orig_has_fig:
            raise RuntimeError(f"{qid}: 模板有图 {bool(fig)} 与原题 {orig_has_fig} 不符")
        if stem.count("$") % 2 or ans.count("$") % 2 or ana.count("$") % 2:
            raise RuntimeError(f"{qid}: 新题 LaTeX $ 不平衡")
        for bad in FORBIDDEN_TASK + VERIFY_FORBIDDEN_EXTRA:
            if bad in stem or bad in ans or bad in ana:
                raise RuntimeError(f"{qid}: 新题含禁词 {bad}")
        return stem, ans, ana, opts, fig, check, cand
    raise RuntimeError(f"{qid}: 模板 {tpl} 候选参数耗尽")


def gen_concept(tpl, qid, q, forbidden):
    seed = zlib.crc32(qid.encode())
    gen, pool = gen_concept_stem(tpl, q, seed)
    orig_has_fig = bool(q.get("figure"))
    for stem in gen:
        if exact(stem) in forbidden:
            continue
        if ("如图所示" in stem) != orig_has_fig:
            continue
        if stem.count("$") % 2:
            continue
        if any(bad in stem for bad in FORBIDDEN_TASK + VERIFY_FORBIDDEN_EXTRA):
            continue
        return stem, pool
    raise RuntimeError(f"{qid}: 模板 {tpl} 题干变体耗尽")


def main():
    pack = json.load(open(PACK_PATH, encoding="utf-8"))
    orig_pack = json.load(open(PACK_PATH, encoding="utf-8"))
    by_id = {q["id"]: q for q in pack}
    ded = json.load(open(DEDUP_PATH, encoding="utf-8"))
    keeper = {exact(s) for s in json.load(open(KEEPER_PATH, encoding="utf-8"))["stems"]}
    checks, verify_src, cstart, cend = load_checks()
    assert len(pack) == 1608 and len(checks) == 1608
    forbidden = set(keeper)
    rep_ids = [r["qid"] for r in ded["replacements"]]
    assert len(rep_ids) == ded["to_replace_count"] == 1041
    assert len(set(rep_ids)) == 1041
    from collections import Counter
    method_count = Counter()
    per_template = Counter()
    pool_count = Counter()
    for r in ded["replacements"]:
        qid, tpl = r["qid"], r["template"]
        q = by_id[qid]
        assert q["type"] == r["type"], f"{qid}: 题型 {q['type']} != 清单 {r['type']}"
        assert (q["difficulty"]["gaokao"], q["difficulty"]["school"]) == (
            r["difficulty"]["gaokao"], r["difficulty"]["school"])
        assert bool(q.get("figure")) == r["has_figure"], f"{qid}: 有图标志不符"
        if tpl in NUMERIC:
            stem, ans, ana, opts, fig, check, cand = gen_numeric(tpl, qid, q, forbidden)
            q["stem"], q["answer"], q["analysis"] = stem, ans, ana
            if opts is not None:
                q["options"] = opts
            else:
                q.pop("options", None)
            if fig:
                q["figure"] = fig
            else:
                q.pop("figure", None)
            checks[qid] = _json_safe(check)
            method_count["A"] += 1
        else:
            stem, pool = gen_concept(tpl, qid, q, forbidden)
            q["stem"] = stem  # 只改题干；选项/答案/解析/图与 CHECKS 均不动
            method_count["B"] += 1
            pool_count[f"B:{tpl}:{pool}"] += 1
        per_template[tpl] += 1
        forbidden.add(exact(q["stem"]))
    # 两道互换挂靠题的内容核对（清单 template 字段已按内容标注）
    assert "电压表" in by_id["PHY-BX3-213-B-02"]["stem"], "213-B-02 应为故障题"
    assert "电动机" in by_id["PHY-BX3-176-C-03"]["stem"], "176-C-03 应为电动机题"
    # 未替换题必须原样不动
    rep_set = set(rep_ids)
    for qo, qn in zip(orig_pack, pack):
        if qo["id"] not in rep_set:
            assert qo == qn, f"非替换题被改动：{qo['id']}"
    assert len(pack) == 1608
    # 写回题库
    with open(PACK_PATH, "w", encoding="utf-8") as f:
        json.dump(pack, f, ensure_ascii=False, indent=2)
    # 写回校验脚本 CHECKS 段（indent=1，与原格式一致）
    new_checks_json = json.dumps(checks, ensure_ascii=False, indent=1)
    new_src = verify_src[:cstart] + new_checks_json + verify_src[cend:]
    with open(VERIFY_PATH, "w", encoding="utf-8") as f:
        f.write(new_src)
    # 自查：本章不同题干数
    stems = [exact(q["stem"]) for q in pack]
    distinct = len(set(stems))
    from collections import Counter as _C
    dup = {s: c for s, c in _C(stems).items() if c > 1}
    print("替换完成：A 数值重生", method_count["A"], "道；B 题干改写",
          method_count["B"], "道；C 全新仿制 0 道；合计",
          sum(method_count.values()), "道")
    print("分模板替换数：", dict(sorted(per_template.items())))
    print("本章不同题干数：", distinct, "/ 1608",
          "；仍重复题干组数：", len(dup))
    for s, c in dup.items():
        ids = [q["id"] for q in pack if exact(q["stem"]) == s]
        print("  例外：", ids, "×", c, "题干：", s[:60])
    # 禁词自查（任务清单 + 校验脚本禁词表）
    bad_hits = []
    for q in pack:
        for bad in FORBIDDEN_TASK + VERIFY_FORBIDDEN_EXTRA:
            if bad in q["stem"] or bad in q["answer"] or bad in q["analysis"]:
                bad_hits.append((q["id"], bad))
    print("禁词命中：", bad_hits if bad_hits else "0")
    # 跑本章校验脚本
    r = subprocess.run([sys.executable, VERIFY_PATH],
                       capture_output=True, text=True, cwd=BASE)
    print("---- verify_phys-bx3-ch12.py ----")
    print(r.stdout)
    if r.stderr:
        print("STDERR:", r.stderr)
    print("校验脚本退出码：", r.returncode)
    if r.returncode != 0 or distinct != 1608 or bad_hits:
        print("RESULT: NEEDS ATTENTION")
        sys.exit(1)
    print("RESULT: ALL DONE")


if __name__ == "__main__":
    main()
