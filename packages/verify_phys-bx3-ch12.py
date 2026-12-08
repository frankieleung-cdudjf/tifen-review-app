#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""物理必修三向量题库·第十二章 电能 能量守恒定律 独立校验
不依赖生成器：从包文件读题，用独立公式从题干数字重新推导答案并比对。
检查：总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案/
与 119 道旧向量题库题干不重复/包内题干不重复。
用法：python3 verify_phys-bx3-ch12.py
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "phys-bx3-ch12.json")
CHECKS = {
 "PHY-BX3-172-A-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 1
  },
  "expect": 3,
  "token": "3"
 },
 "PHY-BX3-172-A-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 6,
   "t": 60
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-172-A-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 2
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-172-A-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-172-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 5
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-172-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 3,
   "t": 10
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-172-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 2
  },
  "expect": 0.9,
  "token": "0.9"
 },
 "PHY-BX3-172-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 3,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-172-B-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-172-B-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-172-B-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 3
  },
  "expect": 0.5714285714285714,
  "token": "57.143"
 },
 "PHY-BX3-172-B-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-172-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 2,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-172-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-172-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 9.6
  },
  "expect": 9.599999999999999e-05,
  "token": "9.6\\times 10^{-5}"
 },
 "PHY-BX3-172-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 7,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-172-C-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-172-C-02": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-172-C-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 3
  },
  "expect": 2.9999999999999997e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-172-C-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-172-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-172-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-172-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-172-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 2
  },
  "expect": 218,
  "token": "218"
 },
 "PHY-BX3-173-A-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 1
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-173-A-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-173-A-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 3
  },
  "expect": 0.5714285714285714,
  "token": "57.143"
 },
 "PHY-BX3-173-A-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-173-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 2
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-173-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-173-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 10.285714285714285
  },
  "expect": 5.142857142857142e-05,
  "token": "5.14\\times 10^{-5}"
 },
 "PHY-BX3-173-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-173-B-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-173-B-02": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-173-B-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-173-B-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-173-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-173-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-173-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.5
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-173-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 1
  },
  "expect": 99,
  "token": "99"
 },
 "PHY-BX3-173-C-01": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-173-C-02": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-173-C-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 2
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-173-C-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-173-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 0.5
  },
  "expect": 110.0,
  "token": "110"
 },
 "PHY-BX3-173-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 6,
   "t": 10
  },
  "expect": 540,
  "token": "540"
 },
 "PHY-BX3-173-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 2,
   "r": 1
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-173-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 3,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-174-A-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-174-A-02": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-174-A-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 4
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-174-A-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-174-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-174-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 5
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-174-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.4
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-174-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 1
  },
  "expect": 219,
  "token": "219"
 },
 "PHY-BX3-174-B-01": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-174-B-02": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-174-B-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 5
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-174-B-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-174-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 0.5
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-174-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 10,
   "t": 10
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-174-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-174-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 8,
   "U2": 6,
   "I1": 2,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-174-C-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 6,
   "t": 10
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-174-C-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 11,
   "r": 2
  },
  "expect": 0.6923076923076923,
  "token": "0.692"
 },
 "PHY-BX3-174-C-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 1
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-174-C-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-174-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-174-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 1
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-174-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 6.857142857142857
  },
  "expect": 1.3714285714285712e-05,
  "token": "1.37\\times 10^{-5}"
 },
 "PHY-BX3-174-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-175-A-01": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-175-A-02": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-175-A-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 3
  },
  "expect": 660,
  "token": "660"
 },
 "PHY-BX3-175-A-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-175-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 2
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-175-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 2,
   "t": 120
  },
  "expect": 2160,
  "token": "2160"
 },
 "PHY-BX3-175-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 5,
   "r": 1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-175-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 3,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-175-B-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 10,
   "t": 30
  },
  "expect": 7500,
  "token": "7500"
 },
 "PHY-BX3-175-B-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 2
  },
  "expect": 0.9,
  "token": "0.9"
 },
 "PHY-BX3-175-B-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-175-B-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-175-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-175-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 1
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-175-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10.285714285714285
  },
  "expect": 2.057142857142857e-05,
  "token": "2.06\\times 10^{-5}"
 },
 "PHY-BX3-175-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 7,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-175-C-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-175-C-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 2
  },
  "expect": 0.8181818181818182,
  "token": "81.818"
 },
 "PHY-BX3-175-C-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 2
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-175-C-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-175-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-175-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-175-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-175-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 4
  },
  "expect": 424,
  "token": "424"
 },
 "PHY-BX3-176-A-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 120
  },
  "expect": 19200,
  "token": "19200"
 },
 "PHY-BX3-176-A-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 5,
   "r": 1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-176-A-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-176-A-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-176-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 11,
   "r": 2
  },
  "expect": 0.46153846153846156,
  "token": "0.462"
 },
 "PHY-BX3-176-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 1
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-176-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 2.4
  },
  "expect": 9.6e-06,
  "token": "9.6\\times 10^{-6}"
 },
 "PHY-BX3-176-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 4,
   "r": 1
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-176-B-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-176-B-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 2
  },
  "expect": 0.6,
  "token": "60"
 },
 "PHY-BX3-176-B-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 1
  },
  "expect": 219,
  "token": "219"
 },
 "PHY-BX3-176-B-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-176-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-176-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 50
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-176-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-176-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 1
  },
  "expect": 651,
  "token": "651"
 },
 "PHY-BX3-176-C-01": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-176-C-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 6
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-176-C-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 4
  },
  "expect": 424,
  "token": "424"
 },
 "PHY-BX3-176-C-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-176-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 3
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-176-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 2,
   "t": 30
  },
  "expect": 960,
  "token": "960"
 },
 "PHY-BX3-176-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-176-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-177-A-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-177-A-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "85.714"
 },
 "PHY-BX3-177-A-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 1
  },
  "expect": 651,
  "token": "651"
 },
 "PHY-BX3-177-A-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-177-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-177-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 50
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-177-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.2
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-177-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 1
  },
  "expect": 651,
  "token": "651"
 },
 "PHY-BX3-177-B-01": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-177-B-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-177-B-03": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-177-B-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-177-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 3
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-177-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 4,
   "t": 30
  },
  "expect": 1920,
  "token": "1920"
 },
 "PHY-BX3-177-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-177-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 8,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-177-C-01": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-177-C-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 1
  },
  "expect": 3,
  "token": "3"
 },
 "PHY-BX3-177-C-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 2,
   "t": 60
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-177-C-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-177-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 2,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-177-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-177-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 12.0
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-177-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-178-A-01": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-178-A-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-178-A-03": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-178-A-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-178-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 5
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-178-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 3,
   "t": 60
  },
  "expect": 2880,
  "token": "2880"
 },
 "PHY-BX3-178-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-178-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 9,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-178-B-01": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-178-B-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 1
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-178-B-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 5,
   "t": 30
  },
  "expect": 3750,
  "token": "3750"
 },
 "PHY-BX3-178-B-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-178-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 2
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-178-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-178-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 2.4
  },
  "expect": 1.1999999999999999e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-178-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-178-C-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 22,
   "r": 1
  },
  "expect": 0.391304347826087,
  "token": "0.391"
 },
 "PHY-BX3-178-C-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-178-C-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-178-C-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-178-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-178-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-178-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-178-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-179-A-01": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-179-A-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 5
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-179-A-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 4,
   "t": 60
  },
  "expect": 6000,
  "token": "6000"
 },
 "PHY-BX3-179-A-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-179-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 1
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-179-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-179-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 14.399999999999999
  },
  "expect": 5.759999999999999e-05,
  "token": "5.76\\times 10^{-5}"
 },
 "PHY-BX3-179-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-179-B-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 1
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-179-B-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-179-B-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-179-B-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-179-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-179-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-179-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.4
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-179-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 4
  },
  "expect": 216,
  "token": "216"
 },
 "PHY-BX3-179-C-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "85.714"
 },
 "PHY-BX3-179-C-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-179-C-03": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-179-C-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-179-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 3
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-179-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 2,
   "t": 60
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-179-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 1
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-179-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 3,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-180-A-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 22,
   "r": 2
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-180-A-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-180-A-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-180-A-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-180-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-180-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-180-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-180-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 4
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-180-B-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 3
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-180-B-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 4
  },
  "expect": 424,
  "token": "424"
 },
 "PHY-BX3-180-B-03": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-180-B-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-180-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 3
  },
  "expect": 9,
  "token": "9"
 },
 "PHY-BX3-180-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 60
  },
  "expect": 9600,
  "token": "9600"
 },
 "PHY-BX3-180-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 2
  },
  "expect": 1.2857142857142858,
  "token": "1.286"
 },
 "PHY-BX3-180-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-180-C-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 6
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-180-C-02": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-180-C-03": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-180-C-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-180-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 11,
   "r": 2
  },
  "expect": 1.8461538461538463,
  "token": "1.846"
 },
 "PHY-BX3-180-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-180-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 12.0
  },
  "expect": 4.8e-05,
  "token": "4.8\\times 10^{-5}"
 },
 "PHY-BX3-180-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-181-A-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "85.714"
 },
 "PHY-BX3-181-A-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 2
  },
  "expect": 642,
  "token": "642"
 },
 "PHY-BX3-181-A-03": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-181-A-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-181-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 1
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-181-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 3,
   "t": 60
  },
  "expect": 1620,
  "token": "1620"
 },
 "PHY-BX3-181-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 2,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-181-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-181-B-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 3
  },
  "expect": 2.9999999999999997e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-181-B-02": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-181-B-03": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-181-B-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-181-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-181-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-181-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 18.0
  },
  "expect": 3.6e-05,
  "token": "3.6\\times 10^{-5}"
 },
 "PHY-BX3-181-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-181-C-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 3
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-181-C-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 30
  },
  "expect": 4800,
  "token": "4800"
 },
 "PHY-BX3-181-C-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 10,
   "r": 2
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-181-C-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-181-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-181-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-181-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.2
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-181-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 2
  },
  "expect": 34,
  "token": "34"
 },
 "PHY-BX3-182-A-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 4
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-182-A-02": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-182-A-03": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-182-A-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-182-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-182-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-182-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 16.0
  },
  "expect": 3.2e-05,
  "token": "3.2\\times 10^{-5}"
 },
 "PHY-BX3-182-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-182-B-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 5
  },
  "expect": 1100,
  "token": "1100"
 },
 "PHY-BX3-182-B-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 3,
   "t": 60
  },
  "expect": 1620,
  "token": "1620"
 },
 "PHY-BX3-182-B-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-182-B-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-182-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-182-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-182-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-182-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 1
  },
  "expect": 44,
  "token": "44"
 },
 "PHY-BX3-182-C-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-182-C-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-182-C-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 3
  },
  "expect": 0.5714285714285714,
  "token": "57.143"
 },
 "PHY-BX3-182-C-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-182-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 0.5
  },
  "expect": 110.0,
  "token": "110"
 },
 "PHY-BX3-182-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 6,
   "t": 60
  },
  "expect": 1440,
  "token": "1440"
 },
 "PHY-BX3-182-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-182-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 6,
   "I1": 1,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-183-A-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 2
  },
  "expect": 440,
  "token": "440"
 },
 "PHY-BX3-183-A-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 2,
   "t": 60
  },
  "expect": 480,
  "token": "480"
 },
 "PHY-BX3-183-A-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 11,
   "r": 1
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-183-A-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-183-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-183-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 5
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-183-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-183-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 2
  },
  "expect": 54,
  "token": "54"
 },
 "PHY-BX3-183-B-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-183-B-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-183-B-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-183-B-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-183-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 5
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-183-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 6,
   "t": 10
  },
  "expect": 540,
  "token": "540"
 },
 "PHY-BX3-183-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-183-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-183-C-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 4
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-183-C-02": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-183-C-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 6
  },
  "expect": 2.4e-05,
  "token": "2.4\\times 10^{-5}"
 },
 "PHY-BX3-183-C-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-183-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 1
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-183-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-183-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 7.199999999999999
  },
  "expect": 1.4399999999999998e-05,
  "token": "1.44\\times 10^{-5}"
 },
 "PHY-BX3-183-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 4,
   "r": 1
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-184-A-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 2
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-184-A-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-184-A-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-184-A-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-184-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 3
  },
  "expect": 9,
  "token": "9"
 },
 "PHY-BX3-184-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 5,
   "t": 120
  },
  "expect": 2400,
  "token": "2400"
 },
 "PHY-BX3-184-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-184-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-184-B-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 1
  },
  "expect": 436,
  "token": "436"
 },
 "PHY-BX3-184-B-02": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-184-B-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 4
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-184-B-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-184-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 22,
   "r": 1
  },
  "expect": 0.13043478260869565,
  "token": "0.13"
 },
 "PHY-BX3-184-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-184-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 8.0
  },
  "expect": 3.2e-05,
  "token": "3.2\\times 10^{-5}"
 },
 "PHY-BX3-184-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-184-C-01": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-184-C-02": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-184-C-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 1
  },
  "expect": 220,
  "token": "220"
 },
 "PHY-BX3-184-C-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-184-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-184-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-184-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-184-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 4
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-185-A-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 2
  },
  "expect": 34,
  "token": "34"
 },
 "PHY-BX3-185-A-02": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-185-A-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 5
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-185-A-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-185-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 2
  },
  "expect": 1.2857142857142858,
  "token": "1.286"
 },
 "PHY-BX3-185-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 1
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-185-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 8.0
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-185-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-185-B-01": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-185-B-02": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-185-B-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 0.5
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-185-B-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-185-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-185-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-185-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-185-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-185-C-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 3,
   "t": 60
  },
  "expect": 2880,
  "token": "2880"
 },
 "PHY-BX3-185-C-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 22,
   "r": 2
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-185-C-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-185-C-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-185-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 0.5
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-185-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 5,
   "t": 60
  },
  "expect": 300,
  "token": "300"
 },
 "PHY-BX3-185-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 1
  },
  "expect": 2.1818181818181817,
  "token": "2.182"
 },
 "PHY-BX3-185-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 9,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-186-A-01": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-186-A-02": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-186-A-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 5
  },
  "expect": 1100,
  "token": "1100"
 },
 "PHY-BX3-186-A-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-186-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-186-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 5
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-186-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-186-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 4
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-186-B-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 3,
   "t": 10
  },
  "expect": 750,
  "token": "750"
 },
 "PHY-BX3-186-B-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 11,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-186-B-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-186-B-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-186-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 2
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-186-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 6,
   "t": 60
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-186-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 2
  },
  "expect": 1.2857142857142858,
  "token": "1.286"
 },
 "PHY-BX3-186-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 6,
   "I1": 1,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-186-C-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-186-C-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 2
  },
  "expect": 0.8181818181818182,
  "token": "81.818"
 },
 "PHY-BX3-186-C-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 1
  },
  "expect": 99,
  "token": "99"
 },
 "PHY-BX3-186-C-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-186-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-186-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-186-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 3.0
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-186-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 7,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-187-A-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 2,
   "t": 10
  },
  "expect": 320,
  "token": "320"
 },
 "PHY-BX3-187-A-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-187-A-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-187-A-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-187-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 2
  },
  "expect": 48,
  "token": "48"
 },
 "PHY-BX3-187-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 10
  },
  "expect": 1600,
  "token": "1600"
 },
 "PHY-BX3-187-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-187-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 9,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-187-B-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-187-B-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 2
  },
  "expect": 0.6,
  "token": "60"
 },
 "PHY-BX3-187-B-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 4
  },
  "expect": 216,
  "token": "216"
 },
 "PHY-BX3-187-B-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-187-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 22,
   "r": 2
  },
  "expect": 0.125,
  "token": "0.125"
 },
 "PHY-BX3-187-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-187-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 8.0
  },
  "expect": 3.2e-05,
  "token": "3.2\\times 10^{-5}"
 },
 "PHY-BX3-187-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-187-C-01": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-187-C-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 2
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-187-C-03": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-187-C-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-187-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-187-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-187-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-187-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 1
  },
  "expect": 436,
  "token": "436"
 },
 "PHY-BX3-188-A-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-188-A-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 3
  },
  "expect": 0.5714285714285714,
  "token": "57.143"
 },
 "PHY-BX3-188-A-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 1
  },
  "expect": 68,
  "token": "68"
 },
 "PHY-BX3-188-A-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-188-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 22,
   "r": 2
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-188-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-188-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 4.8
  },
  "expect": 4.7999999999999994e-05,
  "token": "4.8\\times 10^{-5}"
 },
 "PHY-BX3-188-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 7,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-188-B-01": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-188-B-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 4
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-188-B-03": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-188-B-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-188-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-188-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 50
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-188-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.2
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-188-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 2
  },
  "expect": 34,
  "token": "34"
 },
 "PHY-BX3-188-C-01": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-188-C-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 2
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-188-C-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 10,
   "t": 30
  },
  "expect": 1200,
  "token": "1200"
 },
 "PHY-BX3-188-C-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-188-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 1
  },
  "expect": 3,
  "token": "3"
 },
 "PHY-BX3-188-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 2,
   "t": 120
  },
  "expect": 240,
  "token": "240"
 },
 "PHY-BX3-188-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-188-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-189-A-01": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-189-A-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 3
  },
  "expect": 6e-06,
  "token": "6\\times 10^{-6}"
 },
 "PHY-BX3-189-A-03": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-189-A-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-189-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-189-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-189-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.4
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-189-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 4
  },
  "expect": 624,
  "token": "624"
 },
 "PHY-BX3-189-B-01": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-189-B-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 5
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-189-B-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 3,
   "t": 60
  },
  "expect": 4500,
  "token": "4500"
 },
 "PHY-BX3-189-B-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-189-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 10
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-189-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 2,
   "t": 60
  },
  "expect": 1080,
  "token": "1080"
 },
 "PHY-BX3-189-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-189-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 11,
   "U2": 9,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-189-C-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 2
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-189-C-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-189-C-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-189-C-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-189-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 8,
   "r": 2
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-189-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 1
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-189-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 16.0
  },
  "expect": 0.00015999999999999999,
  "token": "1.6\\times 10^{-4}"
 },
 "PHY-BX3-189-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 1
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-190-A-01": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-190-A-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 3
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-190-A-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 10,
   "t": 10
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-190-A-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-190-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 10
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-190-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 4,
   "t": 60
  },
  "expect": 6000,
  "token": "6000"
 },
 "PHY-BX3-190-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-190-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 3,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-190-B-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 22,
   "r": 1
  },
  "expect": 0.5217391304347826,
  "token": "0.522"
 },
 "PHY-BX3-190-B-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-190-B-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-190-B-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-190-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 22,
   "r": 1
  },
  "expect": 0.2608695652173913,
  "token": "0.261"
 },
 "PHY-BX3-190-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-190-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 2.0
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-190-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-190-C-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 2
  },
  "expect": 0.6,
  "token": "60"
 },
 "PHY-BX3-190-C-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 2
  },
  "expect": 432,
  "token": "432"
 },
 "PHY-BX3-190-C-03": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-190-C-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-190-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-190-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-190-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-190-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-191-A-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-191-A-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-191-A-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-191-A-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-191-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-191-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-191-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 6.0
  },
  "expect": 2.4e-05,
  "token": "2.4\\times 10^{-5}"
 },
 "PHY-BX3-191-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-191-B-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 2
  },
  "expect": 0.5,
  "token": "50"
 },
 "PHY-BX3-191-B-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-191-B-03": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-191-B-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-191-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-191-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-191-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.4
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-191-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 4
  },
  "expect": 56,
  "token": "56"
 },
 "PHY-BX3-191-C-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 4
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-191-C-02": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-191-C-03": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-191-C-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-191-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 2
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-191-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 2,
   "t": 30
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-191-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 2
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-191-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 9,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-192-A-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 3
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-192-A-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 4
  },
  "expect": 624,
  "token": "624"
 },
 "PHY-BX3-192-A-03": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-192-A-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-192-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-192-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-192-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-192-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 2
  },
  "expect": 34,
  "token": "34"
 },
 "PHY-BX3-192-B-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 6
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-192-B-02": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-192-B-03": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-192-B-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-192-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 10
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-192-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 4,
   "t": 30
  },
  "expect": 1920,
  "token": "1920"
 },
 "PHY-BX3-192-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 4,
   "r": 2
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-192-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 3,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-192-C-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 10
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-192-C-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 2,
   "t": 60
  },
  "expect": 480,
  "token": "480"
 },
 "PHY-BX3-192-C-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 2
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-192-C-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-192-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-192-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-192-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 4.8
  },
  "expect": 9.6e-06,
  "token": "9.6\\times 10^{-6}"
 },
 "PHY-BX3-192-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-193-A-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 6
  },
  "expect": 2.9999999999999997e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-193-A-02": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-193-A-03": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-193-A-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-193-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 3
  },
  "expect": 18,
  "token": "18"
 },
 "PHY-BX3-193-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 5,
   "t": 60
  },
  "expect": 7500,
  "token": "7500"
 },
 "PHY-BX3-193-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-193-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 9,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-193-B-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 10
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-193-B-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 6,
   "t": 120
  },
  "expect": 6480,
  "token": "6480"
 },
 "PHY-BX3-193-B-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 2
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-193-B-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-193-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 1
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-193-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-193-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 3.0
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-193-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 7,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-193-C-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 2
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-193-C-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-193-C-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 2
  },
  "expect": 0.5,
  "token": "50"
 },
 "PHY-BX3-193-C-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-193-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-193-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 5
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-193-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.2
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-193-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 4
  },
  "expect": 624,
  "token": "624"
 },
 "PHY-BX3-194-A-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 2
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-194-A-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 4,
   "t": 10
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-194-A-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 1
  },
  "expect": 0.8181818181818182,
  "token": "0.818"
 },
 "PHY-BX3-194-A-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-194-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 22,
   "r": 2
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-194-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-194-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 3.5999999999999996
  },
  "expect": 7.199999999999999e-06,
  "token": "7.2\\times 10^{-6}"
 },
 "PHY-BX3-194-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-194-B-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-194-B-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-194-B-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-194-B-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-194-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-194-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 5
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-194-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.5
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-194-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 1
  },
  "expect": 436,
  "token": "436"
 },
 "PHY-BX3-194-C-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 2
  },
  "expect": 432,
  "token": "432"
 },
 "PHY-BX3-194-C-02": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-194-C-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 4
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-194-C-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-194-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 5
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-194-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 6,
   "t": 120
  },
  "expect": 11520,
  "token": "11520"
 },
 "PHY-BX3-194-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-194-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 6,
   "I1": 1,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-195-A-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-195-A-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-195-A-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 3
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-195-A-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-195-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-195-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-195-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-195-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 2
  },
  "expect": 642,
  "token": "642"
 },
 "PHY-BX3-195-B-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 4
  },
  "expect": 624,
  "token": "624"
 },
 "PHY-BX3-195-B-02": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-195-B-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 2
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-195-B-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-195-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 1
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-195-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 5,
   "t": 30
  },
  "expect": 600,
  "token": "600"
 },
 "PHY-BX3-195-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-195-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-195-C-01": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-195-C-02": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-195-C-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 3
  },
  "expect": 9,
  "token": "9"
 },
 "PHY-BX3-195-C-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-195-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 11,
   "r": 2
  },
  "expect": 0.23076923076923078,
  "token": "0.231"
 },
 "PHY-BX3-195-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-195-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 3.5999999999999996
  },
  "expect": 7.199999999999999e-06,
  "token": "7.2\\times 10^{-6}"
 },
 "PHY-BX3-195-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 7,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-196-A-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 2
  },
  "expect": 218,
  "token": "218"
 },
 "PHY-BX3-196-A-02": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-196-A-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-196-A-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-196-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-196-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 5,
   "t": 10
  },
  "expect": 1250,
  "token": "1250"
 },
 "PHY-BX3-196-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 2
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-196-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 4,
   "I1": 1,
   "I2": 2
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-196-B-01": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-196-B-02": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-196-B-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 5
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-196-B-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-196-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-196-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-196-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 8.0
  },
  "expect": 1.6e-05,
  "token": "1.6\\times 10^{-5}"
 },
 "PHY-BX3-196-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-196-C-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 5,
   "t": 30
  },
  "expect": 2400,
  "token": "2400"
 },
 "PHY-BX3-196-C-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 11,
   "r": 2
  },
  "expect": 0.6923076923076923,
  "token": "0.692"
 },
 "PHY-BX3-196-C-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-196-C-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-196-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-196-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-196-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.4
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-196-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 2
  },
  "expect": 432,
  "token": "432"
 },
 "PHY-BX3-197-A-01": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-197-A-02": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-197-A-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-197-A-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-197-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 1
  },
  "expect": 2.1818181818181817,
  "token": "2.182"
 },
 "PHY-BX3-197-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-197-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 3.0
  },
  "expect": 6e-06,
  "token": "6\\times 10^{-6}"
 },
 "PHY-BX3-197-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 7,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-197-B-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 2,
   "t": 60
  },
  "expect": 3000,
  "token": "3000"
 },
 "PHY-BX3-197-B-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 10,
   "r": 1
  },
  "expect": 1.0909090909090908,
  "token": "1.091"
 },
 "PHY-BX3-197-B-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 2
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-197-B-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-197-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-197-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-197-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.5
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-197-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 2
  },
  "expect": 54,
  "token": "54"
 },
 "PHY-BX3-197-C-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-197-C-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 3
  },
  "expect": 0.5714285714285714,
  "token": "57.143"
 },
 "PHY-BX3-197-C-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 1
  },
  "expect": 44,
  "token": "44"
 },
 "PHY-BX3-197-C-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-197-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 0.5
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-197-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 5,
   "t": 60
  },
  "expect": 4800,
  "token": "4800"
 },
 "PHY-BX3-197-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 4,
   "r": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-197-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-198-A-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 120
  },
  "expect": 19200,
  "token": "19200"
 },
 "PHY-BX3-198-A-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 2,
   "r": 1
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-198-A-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-198-A-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-198-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-198-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-198-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.2
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-198-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 4
  },
  "expect": 56,
  "token": "56"
 },
 "PHY-BX3-198-B-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-198-B-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 3
  },
  "expect": 0.4,
  "token": "40"
 },
 "PHY-BX3-198-B-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-198-B-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-198-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 10
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-198-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 5,
   "t": 120
  },
  "expect": 2400,
  "token": "2400"
 },
 "PHY-BX3-198-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 2,
   "r": 1
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-198-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 8,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-198-C-01": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-198-C-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-198-C-03": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-198-C-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-198-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 2
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-198-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 2
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-198-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 3.0
  },
  "expect": 6e-06,
  "token": "6\\times 10^{-6}"
 },
 "PHY-BX3-198-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 7,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-199-A-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-199-A-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 1
  },
  "expect": 0.9,
  "token": "90"
 },
 "PHY-BX3-199-A-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 4
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-199-A-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-199-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 2
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-199-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 3,
   "t": 120
  },
  "expect": 3240,
  "token": "3240"
 },
 "PHY-BX3-199-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 1
  },
  "expect": 0.8181818181818182,
  "token": "0.818"
 },
 "PHY-BX3-199-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-199-B-01": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-199-B-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-199-B-03": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-199-B-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-199-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 11,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-199-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-199-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 6.0
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-199-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 4,
   "r": 1
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-199-C-01": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-199-C-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 0.5
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-199-C-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 6,
   "t": 60
  },
  "expect": 3240,
  "token": "3240"
 },
 "PHY-BX3-199-C-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-199-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 1
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-199-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 5
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-199-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-199-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 1
  },
  "expect": 219,
  "token": "219"
 },
 "PHY-BX3-200-A-01": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-200-A-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 6
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-200-A-03": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-200-A-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-200-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 22,
   "r": 1
  },
  "expect": 0.2608695652173913,
  "token": "0.261"
 },
 "PHY-BX3-200-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 1
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-200-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 4.0
  },
  "expect": 1.6e-05,
  "token": "1.6\\times 10^{-5}"
 },
 "PHY-BX3-200-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-200-B-01": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-200-B-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 10
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-200-B-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 3,
   "t": 60
  },
  "expect": 4500,
  "token": "4500"
 },
 "PHY-BX3-200-B-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-200-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-200-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-200-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-200-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 4
  },
  "expect": 624,
  "token": "624"
 },
 "PHY-BX3-200-C-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 11,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-200-C-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 1
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-200-C-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-200-C-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-200-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-200-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 5,
   "t": 120
  },
  "expect": 600,
  "token": "600"
 },
 "PHY-BX3-200-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 1
  },
  "expect": 2.1818181818181817,
  "token": "2.182"
 },
 "PHY-BX3-200-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-201-A-01": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-201-A-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 10
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-201-A-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 60
  },
  "expect": 9600,
  "token": "9600"
 },
 "PHY-BX3-201-A-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-201-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-201-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-201-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-201-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 1
  },
  "expect": 651,
  "token": "651"
 },
 "PHY-BX3-201-B-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 2
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-201-B-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-201-B-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-201-B-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-201-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 3
  },
  "expect": 9,
  "token": "9"
 },
 "PHY-BX3-201-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 3,
   "t": 30
  },
  "expect": 810,
  "token": "810"
 },
 "PHY-BX3-201-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 4,
   "r": 1
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-201-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-201-C-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 1
  },
  "expect": 0.9,
  "token": "90"
 },
 "PHY-BX3-201-C-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 2
  },
  "expect": 218,
  "token": "218"
 },
 "PHY-BX3-201-C-03": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-201-C-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-201-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 2,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-201-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-201-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 6.0
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-201-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-202-A-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 2
  },
  "expect": 0.9,
  "token": "0.9"
 },
 "PHY-BX3-202-A-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-202-A-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-202-A-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-202-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 2
  },
  "expect": 440,
  "token": "440"
 },
 "PHY-BX3-202-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 3,
   "t": 60
  },
  "expect": 4500,
  "token": "4500"
 },
 "PHY-BX3-202-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 2
  },
  "expect": 1.2857142857142858,
  "token": "1.286"
 },
 "PHY-BX3-202-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-202-B-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 3
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-202-B-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 1
  },
  "expect": 436,
  "token": "436"
 },
 "PHY-BX3-202-B-03": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-202-B-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-202-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-202-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-202-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 4.0
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-202-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-202-C-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 4
  },
  "expect": 1.6e-05,
  "token": "1.6\\times 10^{-5}"
 },
 "PHY-BX3-202-C-02": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-202-C-03": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-202-C-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-202-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-202-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-202-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.5
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-202-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-203-A-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 2
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-203-A-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 1
  },
  "expect": 219,
  "token": "219"
 },
 "PHY-BX3-203-A-03": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-203-A-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-203-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-203-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-203-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 4.8
  },
  "expect": 2.3999999999999997e-05,
  "token": "2.4\\times 10^{-5}"
 },
 "PHY-BX3-203-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-203-B-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 4
  },
  "expect": 1.6e-05,
  "token": "1.6\\times 10^{-5}"
 },
 "PHY-BX3-203-B-02": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-203-B-03": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-203-B-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-203-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-203-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-203-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-203-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 2
  },
  "expect": 218,
  "token": "218"
 },
 "PHY-BX3-203-C-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 10
  },
  "expect": 240,
  "token": "240"
 },
 "PHY-BX3-203-C-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 5,
   "t": 120
  },
  "expect": 5400,
  "token": "5400"
 },
 "PHY-BX3-203-C-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 10,
   "r": 2
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-203-C-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-203-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 1
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-203-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 2,
   "t": 60
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-203-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 2,
   "r": 1
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-203-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-204-A-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 2
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-204-A-02": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-204-A-03": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-204-A-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-204-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-204-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 5
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-204-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-204-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 2
  },
  "expect": 432,
  "token": "432"
 },
 "PHY-BX3-204-B-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 1
  },
  "expect": 3,
  "token": "3"
 },
 "PHY-BX3-204-B-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 2,
   "t": 10
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-204-B-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 22,
   "r": 2
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-204-B-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-204-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-204-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 4,
   "t": 60
  },
  "expect": 3840,
  "token": "3840"
 },
 "PHY-BX3-204-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 2,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-204-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 11,
   "U2": 10,
   "I1": 1,
   "I2": 2
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-204-C-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-204-C-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-204-C-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 1
  },
  "expect": 0.8,
  "token": "80"
 },
 "PHY-BX3-204-C-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-204-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 4,
   "r": 1
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-204-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 1
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-204-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 8.0
  },
  "expect": 3.2e-05,
  "token": "3.2\\times 10^{-5}"
 },
 "PHY-BX3-204-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 7,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-205-A-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 5
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-205-A-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 5,
   "t": 60
  },
  "expect": 300,
  "token": "300"
 },
 "PHY-BX3-205-A-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 2
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-205-A-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-205-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 1
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-205-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 4,
   "t": 120
  },
  "expect": 1920,
  "token": "1920"
 },
 "PHY-BX3-205-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 1
  },
  "expect": 2.1818181818181817,
  "token": "2.182"
 },
 "PHY-BX3-205-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 11,
   "U2": 9,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-205-B-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-205-B-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-205-B-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 1
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-205-B-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-205-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 2
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-205-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-205-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 6.0
  },
  "expect": 2.9999999999999997e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-205-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-205-C-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 4
  },
  "expect": 624,
  "token": "624"
 },
 "PHY-BX3-205-C-02": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-205-C-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 2
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-205-C-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-205-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 1
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-205-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-205-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-205-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 4
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-206-A-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-206-A-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-206-A-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 1
  },
  "expect": 0.8,
  "token": "80"
 },
 "PHY-BX3-206-A-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-206-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-206-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-206-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 16.0
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-206-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-206-B-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 2
  },
  "expect": 642,
  "token": "642"
 },
 "PHY-BX3-206-B-02": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-206-B-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-206-B-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-206-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-206-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-206-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-206-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 1
  },
  "expect": 99,
  "token": "99"
 },
 "PHY-BX3-206-C-01": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-206-C-02": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-206-C-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 1
  },
  "expect": 220,
  "token": "220"
 },
 "PHY-BX3-206-C-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-206-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 3
  },
  "expect": 660,
  "token": "660"
 },
 "PHY-BX3-206-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 10,
   "t": 30
  },
  "expect": 7500,
  "token": "7500"
 },
 "PHY-BX3-206-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 2
  },
  "expect": 0.9,
  "token": "0.9"
 },
 "PHY-BX3-206-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-207-A-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 1
  },
  "expect": 99,
  "token": "99"
 },
 "PHY-BX3-207-A-02": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-207-A-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-207-A-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-207-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-207-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-207-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-207-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 2
  },
  "expect": 64,
  "token": "64"
 },
 "PHY-BX3-207-B-01": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-207-B-02": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-207-B-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 2
  },
  "expect": 48,
  "token": "48"
 },
 "PHY-BX3-207-B-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-207-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 2
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-207-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 4,
   "t": 60
  },
  "expect": 2160,
  "token": "2160"
 },
 "PHY-BX3-207-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-207-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 3,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-207-C-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 5,
   "t": 60
  },
  "expect": 300,
  "token": "300"
 },
 "PHY-BX3-207-C-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 8,
   "r": 1
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-207-C-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-207-C-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-207-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-207-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 1
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-207-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 6.857142857142857
  },
  "expect": 1.3714285714285712e-05,
  "token": "1.37\\times 10^{-5}"
 },
 "PHY-BX3-207-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-208-A-01": {
  "kind": "fixed",
  "token": "灯泡所在支路断路"
 },
 "PHY-BX3-208-A-02": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-208-A-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 3
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-208-A-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-208-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 10
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-208-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 6,
   "t": 10
  },
  "expect": 1500,
  "token": "1500"
 },
 "PHY-BX3-208-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 2,
   "r": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-208-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-208-B-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 5,
   "t": 10
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-208-B-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 2,
   "r": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-208-B-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-208-B-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-208-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 2,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-208-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-208-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 8.0
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-208-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-208-C-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-208-C-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 1
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-208-C-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 1
  },
  "expect": 99,
  "token": "99"
 },
 "PHY-BX3-208-C-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-208-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-208-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-208-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-208-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 2
  },
  "expect": 432,
  "token": "432"
 },
 "PHY-BX3-209-A-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 4,
   "t": 30
  },
  "expect": 1080,
  "token": "1080"
 },
 "PHY-BX3-209-A-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 2
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-209-A-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-209-A-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-209-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 10,
   "r": 2
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-209-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-209-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 4.8
  },
  "expect": 2.3999999999999997e-05,
  "token": "2.4\\times 10^{-5}"
 },
 "PHY-BX3-209-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-209-B-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-209-B-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 3
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-209-B-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-209-B-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-209-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 1
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-209-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-209-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.5
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-209-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 4
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-209-C-01": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-209-C-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 4
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-209-C-03": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-209-C-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-209-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 5
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-209-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 3,
   "t": 30
  },
  "expect": 1440,
  "token": "1440"
 },
 "PHY-BX3-209-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 4,
   "r": 2
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-209-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 6,
   "I1": 1,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-210-A-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-210-A-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-210-A-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-210-A-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-210-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-210-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-210-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-210-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 1
  },
  "expect": 35,
  "token": "35"
 },
 "PHY-BX3-210-B-01": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-210-B-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 6
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-210-B-03": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-210-B-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-210-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 1
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-210-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 4,
   "t": 60
  },
  "expect": 6000,
  "token": "6000"
 },
 "PHY-BX3-210-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 2
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-210-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-210-C-01": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-210-C-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 0.5
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-210-C-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 10,
   "t": 10
  },
  "expect": 2500,
  "token": "2500"
 },
 "PHY-BX3-210-C-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-210-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 5,
   "r": 1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-210-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-210-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 4.8
  },
  "expect": 4.7999999999999994e-05,
  "token": "4.8\\times 10^{-5}"
 },
 "PHY-BX3-210-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 1
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-211-A-01": {
  "kind": "fixed",
  "token": "变亮（外电阻增大，干路电"
 },
 "PHY-BX3-211-A-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 6
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-211-A-03": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-211-A-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-211-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-211-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 10,
   "t": 30
  },
  "expect": 2700,
  "token": "2700"
 },
 "PHY-BX3-211-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 2
  },
  "expect": 0.9,
  "token": "0.9"
 },
 "PHY-BX3-211-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-211-B-01": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-211-B-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 10
  },
  "expect": 2200,
  "token": "2200"
 },
 "PHY-BX3-211-B-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 4,
   "t": 120
  },
  "expect": 12000,
  "token": "12000"
 },
 "PHY-BX3-211-B-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-211-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 1
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-211-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 2
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-211-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 2.0
  },
  "expect": 4e-06,
  "token": "4\\times 10^{-6}"
 },
 "PHY-BX3-211-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 1
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-211-C-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 1
  },
  "expect": 2.1818181818181817,
  "token": "2.182"
 },
 "PHY-BX3-211-C-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-211-C-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-211-C-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-211-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-211-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-211-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.2
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-211-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 1
  },
  "expect": 436,
  "token": "436"
 },
 "PHY-BX3-212-A-01": {
  "kind": "fixed",
  "token": "实验原理是 $U=E-I"
 },
 "PHY-BX3-212-A-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 5
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-212-A-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 6,
   "t": 10
  },
  "expect": 960,
  "token": "960"
 },
 "PHY-BX3-212-A-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-212-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 22,
   "r": 2
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-212-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-212-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 3.0
  },
  "expect": 1.4999999999999999e-05,
  "token": "1.5\\times 10^{-5}"
 },
 "PHY-BX3-212-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-212-B-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-212-B-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-212-B-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-212-B-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-212-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-212-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-212-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.2
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-212-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 1
  },
  "expect": 219,
  "token": "219"
 },
 "PHY-BX3-212-C-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-212-C-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 1
  },
  "expect": 68,
  "token": "68"
 },
 "PHY-BX3-212-C-03": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-212-C-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-212-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 10
  },
  "expect": 2200,
  "token": "2200"
 },
 "PHY-BX3-212-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 6,
   "t": 60
  },
  "expect": 3240,
  "token": "3240"
 },
 "PHY-BX3-212-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 10,
   "r": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-212-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 8,
   "U2": 6,
   "I1": 2,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-213-A-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 2,
   "r": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-213-A-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-213-A-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-213-A-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-213-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-213-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 5
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-213-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-213-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 1
  },
  "expect": 99,
  "token": "99"
 },
 "PHY-BX3-213-B-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-213-B-02": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-213-B-03": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-213-B-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-213-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 10
  },
  "expect": 240,
  "token": "240"
 },
 "PHY-BX3-213-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 4,
   "t": 120
  },
  "expect": 480,
  "token": "480"
 },
 "PHY-BX3-213-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-213-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 8,
   "U2": 6,
   "I1": 2,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-213-C-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-213-C-02": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-213-C-03": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-213-C-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-213-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-213-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-213-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 12.0
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-213-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 7,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-214-A-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 3
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-214-A-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 2
  },
  "expect": 34,
  "token": "34"
 },
 "PHY-BX3-214-A-03": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-214-A-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-214-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 10
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-214-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 3,
   "t": 10
  },
  "expect": 480,
  "token": "480"
 },
 "PHY-BX3-214-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 4,
   "r": 2
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-214-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-214-B-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-214-B-02": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-214-B-03": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-214-B-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-214-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 11,
   "r": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-214-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-214-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 8.0
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-214-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-214-C-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 0.5
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-214-C-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 5,
   "t": 10
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-214-C-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 22,
   "r": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-214-C-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-214-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-214-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-214-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-214-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-215-A-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-215-A-02": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-215-A-03": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-215-A-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-215-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 2
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-215-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-215-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 8.0
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-215-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-215-B-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 5
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-215-B-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 3,
   "t": 30
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-215-B-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 8,
   "r": 2
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-215-B-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-215-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-215-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-215-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.4
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-215-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 4
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-215-C-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-215-C-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-215-C-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 1
  },
  "expect": 0.8,
  "token": "80"
 },
 "PHY-BX3-215-C-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-215-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 3
  },
  "expect": 108,
  "token": "108"
 },
 "PHY-BX3-215-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 2,
   "t": 30
  },
  "expect": 960,
  "token": "960"
 },
 "PHY-BX3-215-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 2
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-215-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 8,
   "U2": 6,
   "I1": 2,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-216-A-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 1
  },
  "expect": 220,
  "token": "220"
 },
 "PHY-BX3-216-A-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 10,
   "t": 10
  },
  "expect": 2500,
  "token": "2500"
 },
 "PHY-BX3-216-A-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 2
  },
  "expect": 0.9,
  "token": "0.9"
 },
 "PHY-BX3-216-A-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-216-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-216-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-216-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-216-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 2
  },
  "expect": 432,
  "token": "432"
 },
 "PHY-BX3-216-B-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-216-B-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-216-B-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-216-B-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-216-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-216-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 10,
   "t": 30
  },
  "expect": 1200,
  "token": "1200"
 },
 "PHY-BX3-216-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-216-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 8,
   "U2": 6,
   "I1": 2,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-216-C-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 1
  },
  "expect": 68,
  "token": "68"
 },
 "PHY-BX3-216-C-02": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-216-C-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 8
  },
  "expect": 1.6e-05,
  "token": "1.6\\times 10^{-5}"
 },
 "PHY-BX3-216-C-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-216-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 22,
   "r": 1
  },
  "expect": 0.5217391304347826,
  "token": "0.522"
 },
 "PHY-BX3-216-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 1
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-216-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 4.8
  },
  "expect": 4.7999999999999994e-05,
  "token": "4.8\\times 10^{-5}"
 },
 "PHY-BX3-216-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-217-A-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-217-A-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-217-A-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 1
  },
  "expect": 0.8,
  "token": "80"
 },
 "PHY-BX3-217-A-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-217-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 10
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-217-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 5,
   "t": 60
  },
  "expect": 2700,
  "token": "2700"
 },
 "PHY-BX3-217-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-217-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-217-B-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-217-B-02": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-217-B-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 2
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-217-B-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-217-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 4,
   "r": 1
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-217-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 1
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-217-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 12.0
  },
  "expect": 2.4e-05,
  "token": "2.4\\times 10^{-5}"
 },
 "PHY-BX3-217-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-217-C-01": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-217-C-02": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-217-C-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 10
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-217-C-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-217-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-217-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-217-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-217-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 2
  },
  "expect": 218,
  "token": "218"
 },
 "PHY-BX3-218-A-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 1
  },
  "expect": 63,
  "token": "63"
 },
 "PHY-BX3-218-A-02": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-218-A-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-218-A-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-218-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 22,
   "r": 2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-218-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 1
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-218-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 4.8
  },
  "expect": 2.3999999999999997e-05,
  "token": "2.4\\times 10^{-5}"
 },
 "PHY-BX3-218-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-218-B-01": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-218-B-02": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-218-B-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 3
  },
  "expect": 108,
  "token": "108"
 },
 "PHY-BX3-218-B-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-218-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-218-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-218-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-218-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 2
  },
  "expect": 54,
  "token": "54"
 },
 "PHY-BX3-218-C-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 3,
   "t": 120
  },
  "expect": 5760,
  "token": "5760"
 },
 "PHY-BX3-218-C-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-218-C-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-218-C-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-218-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 10
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-218-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 4,
   "t": 60
  },
  "expect": 6000,
  "token": "6000"
 },
 "PHY-BX3-218-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-218-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-219-A-01": {
  "kind": "fixed",
  "token": "应先断开电源，再逐段测量"
 },
 "PHY-BX3-219-A-02": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-219-A-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 5
  },
  "expect": 1100,
  "token": "1100"
 },
 "PHY-BX3-219-A-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-219-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-219-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-219-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-219-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 1
  },
  "expect": 44,
  "token": "44"
 },
 "PHY-BX3-219-B-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 5,
   "t": 10
  },
  "expect": 1250,
  "token": "1250"
 },
 "PHY-BX3-219-B-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 2
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-219-B-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-219-B-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-219-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 5
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-219-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 2,
   "t": 30
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-219-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 1
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-219-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 3,
   "I1": 2,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-219-C-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-219-C-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 3
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-219-C-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 2
  },
  "expect": 90,
  "token": "90"
 },
 "PHY-BX3-219-C-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-219-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-219-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-219-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 8.0
  },
  "expect": 3.2e-05,
  "token": "3.2\\times 10^{-5}"
 },
 "PHY-BX3-219-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-220-A-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 3,
   "t": 60
  },
  "expect": 2880,
  "token": "2880"
 },
 "PHY-BX3-220-A-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 2,
   "r": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-220-A-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-220-A-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-220-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-220-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 60
  },
  "expect": 9600,
  "token": "9600"
 },
 "PHY-BX3-220-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 1
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-220-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 3,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-220-B-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-220-B-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-220-B-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 4
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-220-B-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-220-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 1
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-220-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-220-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 3.4285714285714284
  },
  "expect": 3.4285714285714284e-05,
  "token": "3.43\\times 10^{-5}"
 },
 "PHY-BX3-220-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 7,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-220-C-01": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-220-C-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 6
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-220-C-03": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-220-C-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-220-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-220-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-220-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-220-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 1
  },
  "expect": 68,
  "token": "68"
 },
 "PHY-BX3-221-A-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-221-A-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 3
  },
  "expect": 0.4,
  "token": "40"
 },
 "PHY-BX3-221-A-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 4
  },
  "expect": 216,
  "token": "216"
 },
 "PHY-BX3-221-A-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-221-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 2
  },
  "expect": 1.2857142857142858,
  "token": "1.286"
 },
 "PHY-BX3-221-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-221-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 16.0
  },
  "expect": 3.2e-05,
  "token": "3.2\\times 10^{-5}"
 },
 "PHY-BX3-221-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-221-B-01": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-221-B-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 8
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-221-B-03": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-221-B-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-221-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-221-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-221-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.5
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-221-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 4
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-221-C-01": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-221-C-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 2
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-221-C-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 6,
   "t": 30
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-221-C-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-221-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 1
  },
  "expect": 220,
  "token": "220"
 },
 "PHY-BX3-221-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 3,
   "t": 30
  },
  "expect": 810,
  "token": "810"
 },
 "PHY-BX3-221-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 10,
   "r": 1
  },
  "expect": 1.0909090909090908,
  "token": "1.091"
 },
 "PHY-BX3-221-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-222-A-01": {
  "kind": "fixed",
  "token": "与变化电阻串联的元件电流"
 },
 "PHY-BX3-222-A-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 6
  },
  "expect": 2.9999999999999997e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-222-A-03": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-222-A-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-222-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-222-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 50
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-222-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-222-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 1
  },
  "expect": 44,
  "token": "44"
 },
 "PHY-BX3-222-B-01": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-222-B-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 2
  },
  "expect": 48,
  "token": "48"
 },
 "PHY-BX3-222-B-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 4,
   "t": 30
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-222-B-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-222-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 0.5
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-222-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 3,
   "t": 10
  },
  "expect": 270,
  "token": "270"
 },
 "PHY-BX3-222-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-222-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 8,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-222-C-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 2
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-222-C-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-222-C-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-222-C-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-222-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 22,
   "r": 1
  },
  "expect": 1.0434782608695652,
  "token": "1.043"
 },
 "PHY-BX3-222-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 2
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-222-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 5.142857142857142
  },
  "expect": 1.0285714285714285e-05,
  "token": "1.03\\times 10^{-5}"
 },
 "PHY-BX3-222-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-223-A-01": {
  "kind": "fixed",
  "token": "安阻法用电流表与电阻箱，"
 },
 "PHY-BX3-223-A-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 0.5
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-223-A-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 4,
   "t": 30
  },
  "expect": 3000,
  "token": "3000"
 },
 "PHY-BX3-223-A-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-223-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 5
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-223-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 10,
   "t": 60
  },
  "expect": 15000,
  "token": "15000"
 },
 "PHY-BX3-223-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 2
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-223-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 6,
   "I1": 1,
   "I2": 3
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-223-B-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 11,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-223-B-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 2
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-223-B-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-223-B-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-223-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 22,
   "r": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-223-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-223-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 3.0
  },
  "expect": 1.4999999999999999e-05,
  "token": "1.5\\times 10^{-5}"
 },
 "PHY-BX3-223-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-223-C-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 2,
   "r": 2
  },
  "expect": 0.5,
  "token": "50"
 },
 "PHY-BX3-223-C-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 1
  },
  "expect": 68,
  "token": "68"
 },
 "PHY-BX3-223-C-03": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-223-C-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-223-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-223-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 5
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-223-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.2
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-223-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 1,
   "R": 4
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-224-A-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 2,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-224-A-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-224-A-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-224-A-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-224-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-224-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-224-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 6.0
  },
  "expect": 2.9999999999999997e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-224-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-224-B-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 3
  },
  "expect": 0.5,
  "token": "50"
 },
 "PHY-BX3-224-B-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 2
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-224-B-03": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-224-B-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-224-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 4
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-224-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-224-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.5
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-224-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 4
  },
  "expect": 56,
  "token": "56"
 },
 "PHY-BX3-224-C-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 4
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-224-C-02": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-224-C-03": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-224-C-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-224-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 1
  },
  "expect": 220,
  "token": "220"
 },
 "PHY-BX3-224-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 10,
   "t": 10
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-224-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 2
  },
  "expect": 0.9,
  "token": "0.9"
 },
 "PHY-BX3-224-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 11,
   "U2": 10,
   "I1": 1,
   "I2": 2
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-225-A-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 3
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-225-A-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 4
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-225-A-03": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-225-A-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-225-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-225-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-225-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-225-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 2
  },
  "expect": 642,
  "token": "642"
 },
 "PHY-BX3-225-B-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-225-B-02": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-225-B-03": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-225-B-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-225-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 0.5
  },
  "expect": 110.0,
  "token": "110"
 },
 "PHY-BX3-225-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 6,
   "t": 60
  },
  "expect": 1440,
  "token": "1440"
 },
 "PHY-BX3-225-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 10,
   "r": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-225-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 8,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-225-C-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 5
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-225-C-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 2,
   "t": 120
  },
  "expect": 960,
  "token": "960"
 },
 "PHY-BX3-225-C-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 22,
   "r": 2
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-225-C-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-225-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 2,
   "r": 1
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-225-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-225-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 4.8
  },
  "expect": 1.92e-05,
  "token": "1.92\\times 10^{-5}"
 },
 "PHY-BX3-225-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-226-A-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 3
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-226-A-02": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-226-A-03": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-226-A-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-226-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 1
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-226-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 3,
   "t": 120
  },
  "expect": 9000,
  "token": "9000"
 },
 "PHY-BX3-226-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-226-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 8,
   "U2": 4,
   "I1": 2,
   "I2": 4
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-226-B-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 0.5
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-226-B-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 4,
   "t": 120
  },
  "expect": 12000,
  "token": "12000"
 },
 "PHY-BX3-226-B-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 11,
   "r": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-226-B-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-226-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-226-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-226-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 9.6
  },
  "expect": 4.7999999999999994e-05,
  "token": "4.8\\times 10^{-5}"
 },
 "PHY-BX3-226-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-226-C-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-226-C-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-226-C-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 2
  },
  "expect": 0.8181818181818182,
  "token": "81.818"
 },
 "PHY-BX3-226-C-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-226-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 1
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-226-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-226-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-226-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 2
  },
  "expect": 90,
  "token": "90"
 },
 "PHY-BX3-227-A-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 5
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-227-A-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 3,
   "t": 30
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-227-A-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 11,
   "r": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-227-A-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-227-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 1
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-227-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-227-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 3.5999999999999996
  },
  "expect": 7.199999999999999e-06,
  "token": "7.2\\times 10^{-6}"
 },
 "PHY-BX3-227-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-227-B-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-227-B-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-227-B-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-227-B-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-227-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-227-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-227-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-227-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-227-C-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 2
  },
  "expect": 218,
  "token": "218"
 },
 "PHY-BX3-227-C-02": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-227-C-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 3
  },
  "expect": 1.4999999999999999e-05,
  "token": "1.5\\times 10^{-5}"
 },
 "PHY-BX3-227-C-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-227-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 1
  },
  "expect": 3,
  "token": "3"
 },
 "PHY-BX3-227-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 10,
   "t": 120
  },
  "expect": 10800,
  "token": "10800"
 },
 "PHY-BX3-227-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 2
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-227-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-228-A-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 1
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-228-A-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-228-A-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 3
  },
  "expect": 0.5,
  "token": "50"
 },
 "PHY-BX3-228-A-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-228-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-228-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 5
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-228-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-228-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 1
  },
  "expect": 44,
  "token": "44"
 },
 "PHY-BX3-228-B-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 1
  },
  "expect": 651,
  "token": "651"
 },
 "PHY-BX3-228-B-02": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-228-B-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-228-B-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-228-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 3
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-228-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 10,
   "t": 10
  },
  "expect": 2500,
  "token": "2500"
 },
 "PHY-BX3-228-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 1
  },
  "expect": 0.8181818181818182,
  "token": "0.818"
 },
 "PHY-BX3-228-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-228-C-01": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-228-C-02": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-228-C-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 1
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-228-C-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-228-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 5,
   "r": 2
  },
  "expect": 1.2857142857142858,
  "token": "1.286"
 },
 "PHY-BX3-228-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-228-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 2.0
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-228-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-229-A-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-229-A-02": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-229-A-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-229-A-04": {
  "kind": "fixed",
  "token": "电源效率 $\\eta"
 },
 "PHY-BX3-229-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 0.5
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-229-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 6,
   "t": 10
  },
  "expect": 1500,
  "token": "1500"
 },
 "PHY-BX3-229-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 2,
   "r": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-229-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-229-B-01": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-229-B-02": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-229-B-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 2
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-229-B-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-229-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 8,
   "r": 1
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-229-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-229-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 4.0
  },
  "expect": 1.6e-05,
  "token": "1.6\\times 10^{-5}"
 },
 "PHY-BX3-229-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 5,
   "r": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-229-C-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 2,
   "t": 120
  },
  "expect": 6000,
  "token": "6000"
 },
 "PHY-BX3-229-C-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 10,
   "r": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-229-C-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 1
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-229-C-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-229-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-229-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-229-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-229-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 4
  },
  "expect": 56,
  "token": "56"
 },
 "PHY-BX3-230-A-01": {
  "kind": "fixed",
  "token": "电压表短路或电压表所并联"
 },
 "PHY-BX3-230-A-02": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-230-A-03": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 1
  },
  "expect": 220,
  "token": "220"
 },
 "PHY-BX3-230-A-04": {
  "kind": "fixed",
  "token": "电表示数变化量分析可"
 },
 "PHY-BX3-230-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 4,
   "r": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-230-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-230-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 3.5999999999999996
  },
  "expect": 1.4399999999999998e-05,
  "token": "1.44\\times 10^{-5}"
 },
 "PHY-BX3-230-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 7,
   "r": 1
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-230-B-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 3,
   "t": 30
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-230-B-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 22,
   "r": 2
  },
  "expect": 0.125,
  "token": "0.125"
 },
 "PHY-BX3-230-B-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-230-B-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-230-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 2
  },
  "expect": 72.0,
  "token": "72"
 },
 "PHY-BX3-230-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-230-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.2
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-230-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 1
  },
  "expect": 436,
  "token": "436"
 },
 "PHY-BX3-230-C-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-230-C-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 1
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-230-C-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 4
  },
  "expect": 424,
  "token": "424"
 },
 "PHY-BX3-230-C-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-230-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 0.5
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-230-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 3,
   "t": 60
  },
  "expect": 720,
  "token": "720"
 },
 "PHY-BX3-230-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 8,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-230-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 3,
   "I1": 1,
   "I2": 3
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-231-A-01": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 10,
   "t": 30
  },
  "expect": 1200,
  "token": "1200"
 },
 "PHY-BX3-231-A-02": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 10,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-231-A-03": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-231-A-04": {
  "kind": "fixed",
  "token": "定值电阻在测 $E$"
 },
 "PHY-BX3-231-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-231-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-231-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-231-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 2
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-231-B-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-231-B-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 6,
   "r": 2
  },
  "expect": 0.75,
  "token": "75"
 },
 "PHY-BX3-231-B-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 2
  },
  "expect": 64,
  "token": "64"
 },
 "PHY-BX3-231-B-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-231-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 5
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-231-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 3,
   "t": 30
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-231-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-231-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-231-C-01": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-231-C-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 8
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-231-C-03": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-231-C-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-231-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 22,
   "r": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-231-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-231-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 13.714285714285714
  },
  "expect": 2.7428571428571425e-05,
  "token": "2.74\\times 10^{-5}"
 },
 "PHY-BX3-231-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-232-A-01": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 1
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-232-A-02": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-232-A-03": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 3,
   "R": 1
  },
  "expect": 99,
  "token": "99"
 },
 "PHY-BX3-232-A-04": {
  "kind": "fixed",
  "token": "内阻消耗功率 $P_"
 },
 "PHY-BX3-232-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 5
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-232-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 2,
   "t": 120
  },
  "expect": 960,
  "token": "960"
 },
 "PHY-BX3-232-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 1
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-232-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 11,
   "U2": 10,
   "I1": 1,
   "I2": 2
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-232-B-01": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-232-B-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 4
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-232-B-03": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-232-B-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-232-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 1
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-232-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 1
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-232-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 12.0
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-232-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-232-C-01": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-232-C-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 3
  },
  "expect": 18,
  "token": "18"
 },
 "PHY-BX3-232-C-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 6,
   "t": 60
  },
  "expect": 9000,
  "token": "9000"
 },
 "PHY-BX3-232-C-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-232-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 1
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-232-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-232-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-232-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 1
  },
  "expect": 651,
  "token": "651"
 },
 "PHY-BX3-233-A-01": {
  "kind": "fixed",
  "token": "外电阻减小，干路电流增大"
 },
 "PHY-BX3-233-A-02": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 4
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-233-A-03": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-233-A-04": {
  "kind": "fixed",
  "token": "额定功率是用电器正常"
 },
 "PHY-BX3-233-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 22,
   "r": 1
  },
  "expect": 0.13043478260869565,
  "token": "0.13"
 },
 "PHY-BX3-233-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 1,
   "r": 2
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-233-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 18.0
  },
  "expect": 8.999999999999999e-05,
  "token": "9\\times 10^{-5}"
 },
 "PHY-BX3-233-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 7,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-233-B-01": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-233-B-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 12,
   "I": 5
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-233-B-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 6,
   "t": 10
  },
  "expect": 960,
  "token": "960"
 },
 "PHY-BX3-233-B-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-233-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-233-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-233-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.2
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-233-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 2,
   "R": 2
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-233-C-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 8,
   "r": 1
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-233-C-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 1
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-233-C-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-233-C-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-233-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 24,
   "I": 5
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-233-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 4,
   "t": 60
  },
  "expect": 2160,
  "token": "2160"
 },
 "PHY-BX3-233-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 1
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-233-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-234-A-01": {
  "kind": "fixed",
  "token": "电流表外接（相对电源）时"
 },
 "PHY-BX3-234-A-02": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 2
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-234-A-03": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 6,
   "t": 30
  },
  "expect": 1620,
  "token": "1620"
 },
 "PHY-BX3-234-A-04": {
  "kind": "fixed",
  "token": "程序法：先判断外电阻"
 },
 "PHY-BX3-234-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-234-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 50
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-234-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-234-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 4
  },
  "expect": 216,
  "token": "216"
 },
 "PHY-BX3-234-B-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 4,
   "r": 2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-234-B-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-234-B-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-234-B-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-234-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 1
  },
  "expect": 220,
  "token": "220"
 },
 "PHY-BX3-234-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 2,
   "R": 5,
   "t": 60
  },
  "expect": 1200,
  "token": "1200"
 },
 "PHY-BX3-234-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 4,
   "r": 1
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-234-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 10,
   "U2": 8,
   "I1": 2,
   "I2": 4
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-234-C-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-234-C-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 1,
   "R": 2
  },
  "expect": 34,
  "token": "34"
 },
 "PHY-BX3-234-C-03": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-234-C-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-234-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 1
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-234-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-234-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 6.0
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-234-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 6,
   "r": 1
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-235-A-01": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 22,
   "r": 1
  },
  "expect": 1.0434782608695652,
  "token": "1.043"
 },
 "PHY-BX3-235-A-02": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 1,
   "r": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-235-A-03": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 3
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-235-A-04": {
  "kind": "fixed",
  "token": "电流表逐段检测法可定"
 },
 "PHY-BX3-235-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 3
  },
  "expect": 660,
  "token": "660"
 },
 "PHY-BX3-235-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 6,
   "t": 60
  },
  "expect": 9000,
  "token": "9000"
 },
 "PHY-BX3-235-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 2
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-235-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 4,
   "I1": 1,
   "I2": 2
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-235-B-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 9,
   "r": 1
  },
  "expect": 0.9,
  "token": "90"
 },
 "PHY-BX3-235-B-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 1
  },
  "expect": 651,
  "token": "651"
 },
 "PHY-BX3-235-B-03": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-235-B-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-235-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 5,
   "r": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-235-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 2,
   "r": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-235-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 2.0
  },
  "expect": 4e-06,
  "token": "4\\times 10^{-6}"
 },
 "PHY-BX3-235-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 8,
   "r": 1
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-235-C-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-235-C-02": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-235-C-03": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-235-C-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-235-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 1
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-235-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 5
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-235-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-235-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 3,
   "R": 4
  },
  "expect": 624,
  "token": "624"
 },
 "PHY-BX3-236-A-01": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 2
  },
  "expect": 0.6666666666666666,
  "token": "66.667"
 },
 "PHY-BX3-236-A-02": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 2
  },
  "expect": 54,
  "token": "54"
 },
 "PHY-BX3-236-A-03": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-236-A-04": {
  "kind": "fixed",
  "token": "外电路断开时路端电压"
 },
 "PHY-BX3-236-A-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 9,
   "R": 11,
   "r": 2
  },
  "expect": 0.6923076923076923,
  "token": "0.692"
 },
 "PHY-BX3-236-A-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 2,
   "r": 1
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-236-A-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 9.6
  },
  "expect": 1.92e-05,
  "token": "1.92\\times 10^{-5}"
 },
 "PHY-BX3-236-A-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 4,
   "r": 1
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-236-B-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 3
  },
  "expect": 2.9999999999999997e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-236-B-02": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-236-B-03": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-236-B-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-236-B-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-236-B-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 20
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-236-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.2
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-236-B-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 1,
   "R": 1
  },
  "expect": 219,
  "token": "219"
 },
 "PHY-BX3-236-C-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 3,
   "I": 0.5
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-236-C-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 1,
   "R": 3,
   "t": 60
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-236-C-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 11,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-236-C-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-236-C-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 36,
   "I": 3
  },
  "expect": 108,
  "token": "108"
 },
 "PHY-BX3-236-C-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 5,
   "t": 120
  },
  "expect": 5400,
  "token": "5400"
 },
 "PHY-BX3-236-C-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 8,
   "r": 1
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-236-C-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 4,
   "U2": 2,
   "I1": 1,
   "I2": 2
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-237-A-01": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-237-A-02": {
  "kind": "fixed",
  "token": "灯泡短路"
 },
 "PHY-BX3-237-A-03": {
  "kind": "fixed",
  "token": "纵轴截距仍为电动势，斜率"
 },
 "PHY-BX3-237-A-04": {
  "kind": "fixed",
  "token": "纯电阻电路中 $P="
 },
 "PHY-BX3-237-A-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-237-A-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-237-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.2
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-237-A-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 36,
   "I": 2,
   "R": 4
  },
  "expect": 56,
  "token": "56"
 },
 "PHY-BX3-237-B-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 10
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-237-B-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 3,
   "R": 4,
   "t": 10
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-237-B-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 24,
   "R": 5,
   "r": 1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-237-B-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-237-B-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 3
  },
  "expect": 660,
  "token": "660"
 },
 "PHY-BX3-237-B-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 10,
   "t": 120
  },
  "expect": 19200,
  "token": "19200"
 },
 "PHY-BX3-237-B-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 2,
   "r": 1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-237-B-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 5,
   "U2": 4,
   "I1": 1,
   "I2": 2
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-237-C-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 9,
   "I": 1,
   "r": 2
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-237-C-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 6,
   "r": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-237-C-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 4,
   "r": 3
  },
  "expect": 0.5714285714285714,
  "token": "57.143"
 },
 "PHY-BX3-237-C-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-237-C-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 11,
   "r": 1
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-237-C-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 24,
   "I": 2,
   "r": 1
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-237-C-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 12.0
  },
  "expect": 4.8e-05,
  "token": "4.8\\times 10^{-5}"
 },
 "PHY-BX3-237-C-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 12,
   "R": 6,
   "r": 1
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-238-A-01": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 220,
   "I": 10
  },
  "expect": 2200,
  "token": "2200"
 },
 "PHY-BX3-238-A-02": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 4,
   "R": 5,
   "t": 30
  },
  "expect": 2400,
  "token": "2400"
 },
 "PHY-BX3-238-A-03": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 5,
   "r": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-238-A-04": {
  "kind": "fixed",
  "token": "滑动变阻器滑片移动时"
 },
 "PHY-BX3-238-A-05": {
  "kind": "formula",
  "formula": "power_ui",
  "params": {
   "U": 6,
   "I": 10
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-238-A-06": {
  "kind": "formula",
  "formula": "joule",
  "params": {
   "I": 5,
   "R": 5,
   "t": 10
  },
  "expect": 1250,
  "token": "1250"
 },
 "PHY-BX3-238-A-07": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 10,
   "r": 1
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-238-A-08": {
  "kind": "formula",
  "formula": "ui_r",
  "params": {
   "U1": 11,
   "U2": 10,
   "I1": 1,
   "I2": 2
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-238-B-01": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 12,
   "I": 2,
   "r": 2
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-238-B-02": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 24,
   "r": 1
  },
  "expect": 144.0,
  "token": "144"
 },
 "PHY-BX3-238-B-03": {
  "kind": "formula",
  "formula": "eff",
  "params": {
   "R": 3,
   "r": 2
  },
  "expect": 0.6,
  "token": "60"
 },
 "PHY-BX3-238-B-04": {
  "kind": "fixed",
  "token": "能源利用效率越高，能"
 },
 "PHY-BX3-238-B-05": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 3,
   "R": 2,
   "r": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-238-B-06": {
  "kind": "formula",
  "formula": "terminal_u",
  "params": {
   "E": 6,
   "I": 1,
   "r": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-238-B-07": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 5.142857142857142
  },
  "expect": 2.571428571428571e-05,
  "token": "2.57\\times 10^{-5}"
 },
 "PHY-BX3-238-B-08": {
  "kind": "formula",
  "formula": "closed_i",
  "params": {
   "E": 6,
   "R": 7,
   "r": 1
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-238-C-01": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 24,
   "I": 3,
   "R": 2
  },
  "expect": 54,
  "token": "54"
 },
 "PHY-BX3-238-C-02": {
  "kind": "fixed",
  "token": "干路电流减小，路端电压增"
 },
 "PHY-BX3-238-C-03": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-238-C-04": {
  "kind": "fixed",
  "token": "电动势在数值上等于电"
 },
 "PHY-BX3-238-C-05": {
  "kind": "formula",
  "formula": "pmax",
  "params": {
   "E": 12,
   "r": 2
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-238-C-06": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-238-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-238-C-08": {
  "kind": "formula",
  "formula": "motor_out",
  "params": {
   "U": 220,
   "I": 2,
   "R": 2
  },
  "expect": 432,
  "token": "432"
 }
}
EXPECT_TOTAL = 1608
EXPECT_SETS = 201
FORBIDDEN = ["叉乘", "叉积", "混合积", "行列式", "洛必达", "泰勒", "定积分", "微积分", "偏导", "拉格朗日", "高斯定理", "安培环路", "麦克斯韦方程组", "矢量叉乘", "旋度", "散度", "选必二", "大学物理"]
DIFFS = {"基础", "中档", "较难"}
K = 9.0e9
E0 = 8.85e-12
EC = 1.6e-19
H = 6.63e-34
CL = 3.0e8

def close(a, b, rel=0.02):
    try:
        a, b = float(a), float(b)
    except Exception:
        return False
    if b == 0:
        return abs(a) < 1e-12
    return abs(a - b) / abs(b) <= rel

def norm(s):
    s = str(s).replace("$", " ")
    s = re.sub(r"\d+(\.\d+)?", "#", s)
    s = re.sub(r"\s+", "", s)
    return s

def exact(s):
    return re.sub(r"\s+", "", str(s))

def fnum(x):
    try:
        return float(Fraction(str(x)))
    except Exception:
        return float(x)

FORMULAS = {
    "coulomb": lambda p: K * p["q1"] * p["q2"] / p["r"] ** 2,
    "e_point": lambda p: K * p["Q"] / p["r"] ** 2,
    "e_def": lambda p: p["F"] / p["q"],
    "e_force": lambda p: p["q"] * p["E"],
    "electron_num": lambda p: p["Q"] / EC,
    "work_qu": lambda p: p["q"] * p["U"],
    "ep_qu": lambda p: p["q"] * p["phi"],
    "u_ed": lambda p: p["E"] * p["d"],
    "e_ud": lambda p: p["U"] / p["d"],
    "cap_def": lambda p: p["Q"] / p["U"],
    "cap_q": lambda p: p["C"] * p["U"],
    "cap_plate": lambda p: E0 * p["epsr"] * p["S"] / p["d"],
    "accel_v": lambda p: (2 * p["q"] * p["U"] / p["m"]) ** 0.5,
    "accel_v0": lambda p: (p["v0"] ** 2 + 2 * p["q"] * p["U"] / p["m"]) ** 0.5,
    "deflect_y": lambda p: p["q"] * p["U"] * p["L"] ** 2 / (2 * p["m"] * p["d"] * p["v0"] ** 2),
    "deflect_tan": lambda p: p["q"] * p["U"] * p["L"] / (p["m"] * p["d"] * p["v0"] ** 2),
    "deflect_y2": lambda p: p["q"] * p["U"] * p["L"] * (p["L"] / 2 + p["S"]) / (p["m"] * p["d"] * p["v0"] ** 2),
    "current_def": lambda p: p["q"] / p["t"],
    "micro": lambda p: p["n"] * p["q"] * p["S"] * p["v"],
    "resist": lambda p: p["rho"] * p["L"] / p["S"],
    "rho_from_r": lambda p: p["R"] * p["S"] / p["L"],
    "series_r": lambda p: sum(p["Rs"]),
    "parallel_r": lambda p: 1 / sum(1 / r for r in p["Rs"]),
    "div_v": lambda p: p["U"] * p["R1"] / (p["R1"] + p["R2"]),
    "div_i": lambda p: p["I"] * p["R2"] / (p["R1"] + p["R2"]),
    "meter_v": lambda p: (p["n"] - 1) * p["Rg"],
    "meter_i": lambda p: p["Rg"] / (p["n"] - 1),
    "power_ui": lambda p: p["U"] * p["I"],
    "joule": lambda p: p["I"] ** 2 * p["R"] * p["t"],
    "heat_power": lambda p: p["I"] ** 2 * p["R"],
    "closed_i": lambda p: p["E"] / (p["R"] + p["r"]),
    "terminal_u": lambda p: p["E"] - p["I"] * p["r"],
    "ui_r": lambda p: (p["U1"] - p["U2"]) / (p["I2"] - p["I1"]),
    "pmax": lambda p: p["E"] ** 2 / (4 * p["r"]),
    "eff": lambda p: p["R"] / (p["R"] + p["r"]),
    "flux": lambda p: p["B"] * p["S"] * p["cos"],
    "amp_force": lambda p: p["B"] * p["I"] * p["L"],
    "anan": lambda p: p["I2"] * p["R2"] / (p["I1"] - p["I2"]),
    "fufu": lambda p: (p["U1"] - p["U2"]) * p["Rv"] / p["U2"],
    "b_def": lambda p: p["F"] / (p["I"] * p["L"]),
    "photon_e": lambda p: H * p["nu"],
    "photon_e_ev": lambda p: H * p["nu"] / EC,
    "wave_lambda": lambda p: CL / p["f"],
    "half_bias": lambda p: p["R"] / 2,
    "ohm_u": lambda p: p["I"] * p["R"],
    "work_uit": lambda p: p["U"] * p["I"] * p["t"],
    "motor_out": lambda p: p["U"] * p["I"] - p["I"] ** 2 * p["R"],
    "q_cu": lambda p: p["C"] * p["U"],
    "dq": lambda p: p["C"] * abs(p["dU"]),
    "e_plate_q": lambda p: p["Q"] / (E0 * p["epsr"] * p["S"]),
    "v_drop": lambda p: p["I"] * p["R"],
    "t_half": lambda p: p["L"] / p["v0"],
    "ke": lambda p: 0.5 * p["m"] * p["v"] ** 2,
    "accel_a": lambda p: p["q"] * p["E"] / p["m"],
    "v_at": lambda p: p["a"] * p["t"],
    "dist_at": lambda p: 0.5 * p["a"] * p["t"] ** 2,
    "balance_q": lambda p: p["m"] * p["g"] * p["d"] / p["U"],
    "ratio": lambda p: p["a"] / p["b"],
    "product": lambda p: p["a"] * p["b"],
    "quotient": lambda p: p["a"] / p["b"],
    "sum2": lambda p: p["a"] + p["b"],
    "diff2": lambda p: p["a"] - p["b"],
    "sqrt2": lambda p: (2 * p["a"]) ** 0.5,
}

def main():
    data = json.load(open(PKG, encoding="utf-8"))
    fails, n_pass, n_check, n_tok, n_tok_pass = [], 0, 0, 0, 0
    if len(data) != EXPECT_TOTAL:
        fails.append(f"总数 {len(data)} != {EXPECT_TOTAL}")
    ids = [q["id"] for q in data]
    if len(set(ids)) != len(ids):
        fails.append("ID 重复")
    sets = sorted(set(q["set"] for q in data))
    if len(sets) != EXPECT_SETS:
        fails.append(f"套数 {len(sets)} != {EXPECT_SETS}")
    stems = {}
    for q in data:
        for k in ("id", "subject", "chapter", "set", "setTitle", "type", "stem", "answer", "analysis", "source", "difficulty"):
            if k not in q:
                fails.append(f"{q.get('id')}: 缺字段 {k}")
        if q.get("subject") != "物理" or q.get("source") != "物理必修三向量题库":
            fails.append(f"{q['id']}: subject/source 异常")
        if q["difficulty"]["gaokao"] not in DIFFS or q["difficulty"]["school"] not in DIFFS:
            fails.append(f"{q['id']}: difficulty 取值异常")
        if q["type"] in ("单选", "多选"):
            if "options" not in q or len(q["options"]) != 4:
                fails.append(f"{q['id']}: 选项数异常")
            else:
                txts = [o[3:].strip() for o in q["options"]]
                if len(set(txts)) != 4:
                    fails.append(f"{q['id']}: 选项重复")
                if q["type"] == "单选" and q["answer"] not in "ABCD":
                    fails.append(f"{q['id']}: 单选答案异常")
                if q["type"] == "多选" and sorted(q["answer"]) not in (["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]):
                    fails.append(f"{q['id']}: 多选答案异常")
        for bad in FORBIDDEN:
            if bad in q["stem"] or bad in q["answer"] or bad in q["analysis"]:
                fails.append(f"{q['id']}: 禁词 {bad}")
        if q["stem"].count("$") % 2 or q["answer"].count("$") % 2 or q["analysis"].count("$") % 2:
            fails.append(f"{q['id']}: LaTeX $ 不平衡")
        if q.get("figure"):
            try:
                ET.fromstring(q["figure"])
            except Exception as e:
                fails.append(f"{q['id']}: SVG 解析失败 {e}")
        if CHECKS.get(q["id"], {}).get("kind") == "formula":
            # 同一考点（3 套）内不得出现完全相同的题目；跨考点复用同一模板习题
            # 与数学选必二轮做法一致，不作全库去重。
            cp_key = "-".join(q["id"].split("-")[:3])
            ns = cp_key + "|" + exact(q["stem"]) + "|" + "|".join(sorted(q.get("options") or [])) + "|" + exact(q["answer"])
            if ns in stems:
                fails.append(f"{q['id']}: 与 {stems[ns]} 题目完全相同（题干+选项+答案）")
            stems[ns] = q["id"]
    # 与旧 119 道向量题库比对（题干文本完全相同才算重复；同骨架不同数字是新仿制题）
    vb_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "www", "data", "questions", "vector-bank.json")
    if os.path.exists(vb_path):
        vb = json.load(open(vb_path, encoding="utf-8"))
        vb_stems = {exact(q["stem"]) for q in vb}
        for q in data:
            if exact(q["stem"]) in vb_stems:
                fails.append(f"{q['id']}: 与旧向量题库题干重复")
    # 数值复算
    for qid, ck in CHECKS.items():
        q = next((x for x in data if x["id"] == qid), None)
        if q is None:
            fails.append(f"{qid}: CHECKS 中无对应题")
            continue
        kind = ck.get("kind")
        try:
            if kind == "formula":
                got = FORMULAS[ck["formula"]](ck["params"])
                ok = close(got, ck["expect"])
                if not ok:
                    fails.append(f"{qid} 数值复算不过 ({ck['formula']})：算得 {got}，期望 {ck['expect']}")
            elif kind == "fixed":
                ok = True
            else:
                fails.append(f"{qid} 未知校验 kind: {kind}")
                continue
        except Exception as e:
            fails.append(f"{qid} 复算异常 {kind}: {e}")
            ok = False
        n_check += 1
        if ok:
            n_pass += 1
        tok = ck.get("token")
        if tok:
            n_tok += 1
            if norm(tok) in norm(q["answer"] + q["analysis"]):
                n_tok_pass += 1
            else:
                fails.append(f"{qid} token 未命中：{tok}")
    print(f"数值复算：{n_pass}/{n_check} 通过")
    print(f"token 检查：{n_tok_pass}/{n_tok} 通过")
    print(f"有图题数：{sum(1 for q in data if q.get('figure'))}")
    print(f"题型分布：单选 {sum(1 for q in data if q['type']=='单选')}，多选 {sum(1 for q in data if q['type']=='多选')}，填空 {sum(1 for q in data if q['type']=='填空')}，解答 {sum(1 for q in data if q['type']=='解答')}")
    if fails:
        print(f"FAIL（{len(fails)} 项）：")
        for f in fails[:60]:
            print(" -", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
