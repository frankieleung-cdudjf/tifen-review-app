#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""物理必修三向量题库·第十三章 电磁感应与电磁波初步 独立校验
不依赖生成器：从包文件读题，用独立公式从题干数字重新推导答案并比对。
检查：总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案/
与 119 道旧向量题库题干不重复/包内题干不重复。
用法：python3 verify_phys-bx3-ch13.py
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "phys-bx3-ch13.json")
CHECKS = {
 "PHY-BX3-239-A-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.04,
  "token": "4\\times 10^{-2}"
 },
 "PHY-BX3-239-A-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 1,
   "L": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-239-A-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 200000000000000.0
  },
  "expect": 1.326e-19,
  "token": "1.33\\times 10^{-19}"
 },
 "PHY-BX3-239-A-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-239-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 0.8660254037844386
  },
  "expect": 0.08660254037844387,
  "token": "8.66\\times 10^{-2}"
 },
 "PHY-BX3-239-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 0.2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-239-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 0.5
  },
  "expect": 0.005,
  "token": "5\\times 10^{-3}"
 },
 "PHY-BX3-239-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 10,
   "L": 1
  },
  "expect": 0.04,
  "token": "0.04"
 },
 "PHY-BX3-239-B-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 200000000.0
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-239-B-02": {
  "kind": "fixed",
  "token": "磁感线是为形象描述磁场而"
 },
 "PHY-BX3-239-B-03": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-239-B-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-239-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1000000000000000.0
  },
  "expect": 6.63e-19,
  "token": "6.63\\times 10^{-19}"
 },
 "PHY-BX3-239-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 100000000.0
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-239-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 500000000000000.0
  },
  "expect": 3.315e-19,
  "token": "3.31\\times 10^{-19}"
 },
 "PHY-BX3-239-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-239-C-01": {
  "kind": "fixed",
  "token": "穿过闭合回路的磁通量发生"
 },
 "PHY-BX3-239-C-02": {
  "kind": "fixed",
  "token": "按波长由长到短依次为无线"
 },
 "PHY-BX3-239-C-03": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-239-C-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-239-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 0.5
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-239-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-239-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 5,
   "L": 0.5
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-239-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1000000000.0
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-240-A-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 8000000000.0
  },
  "expect": 0.0375,
  "token": "0.037"
 },
 "PHY-BX3-240-A-02": {
  "kind": "fixed",
  "token": "磁感线是为形象描述磁场而"
 },
 "PHY-BX3-240-A-03": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-240-A-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-240-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 420000000000000.0
  },
  "expect": 2.7846e-19,
  "token": "2.78\\times 10^{-19}"
 },
 "PHY-BX3-240-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 500000000.0
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-240-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 100000000000000.0
  },
  "expect": 6.63e-20,
  "token": "6.63\\times 10^{-20}"
 },
 "PHY-BX3-240-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.25,
   "cos": 1
  },
  "expect": 1.0,
  "token": "1\\times 10^{0}"
 },
 "PHY-BX3-240-B-01": {
  "kind": "fixed",
  "token": "穿过闭合回路的磁通量发生"
 },
 "PHY-BX3-240-B-02": {
  "kind": "fixed",
  "token": "按波长由长到短依次为无线"
 },
 "PHY-BX3-240-B-03": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-240-B-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-240-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-240-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.5,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.09,
  "token": "9\\times 10^{-2}"
 },
 "PHY-BX3-240-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-240-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 200000000.0
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-240-C-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 5,
   "L": 0.5
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-240-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.025,
  "token": "2.5\\times 10^{-2}"
 },
 "PHY-BX3-240-C-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.04000000000000001,
  "token": "4\\times 10^{-2}"
 },
 "PHY-BX3-240-C-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-240-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 0.7071067811865476
  },
  "expect": 0.14142135623730953,
  "token": "1.41\\times 10^{-1}"
 },
 "PHY-BX3-240-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 2,
   "L": 0.2
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-240-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.02,
   "cos": 0.7071067811865476
  },
  "expect": 0.014142135623730952,
  "token": "1.41\\times 10^{-2}"
 },
 "PHY-BX3-240-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 2,
   "L": 1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-241-A-01": {
  "kind": "fixed",
  "token": "穿过闭合回路的磁通量发生"
 },
 "PHY-BX3-241-A-02": {
  "kind": "fixed",
  "token": "按波长由长到短依次为无线"
 },
 "PHY-BX3-241-A-03": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-241-A-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-241-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 10,
   "L": 1
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-241-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-241-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 10,
   "L": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-241-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 260000000.0
  },
  "expect": 1.1538461538461537,
  "token": "1.154"
 },
 "PHY-BX3-241-B-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.04000000000000001,
  "token": "0.04"
 },
 "PHY-BX3-241-B-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.4,
  "token": "4\\times 10^{-1}"
 },
 "PHY-BX3-241-B-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.1,
   "cos": 0.5
  },
  "expect": 0.010000000000000002,
  "token": "1\\times 10^{-2}"
 },
 "PHY-BX3-241-B-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-241-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 0.7071067811865476
  },
  "expect": 0.02828427124746191,
  "token": "2.83\\times 10^{-2}"
 },
 "PHY-BX3-241-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 10,
   "L": 0.1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-241-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.05,
   "cos": 0.7071067811865476
  },
  "expect": 0.07071067811865477,
  "token": "7.07\\times 10^{-2}"
 },
 "PHY-BX3-241-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 10,
   "L": 0.5
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-241-C-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 10,
   "L": 1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-241-C-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1000000000000000.0
  },
  "expect": 6.63e-19,
  "token": "6.63\\times 10^{-19}"
 },
 "PHY-BX3-241-C-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 2000000000.0
  },
  "expect": 0.15,
  "token": "0.15"
 },
 "PHY-BX3-241-C-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-241-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 800000000000000.0
  },
  "expect": 5.304e-19,
  "token": "5.3\\times 10^{-19}"
 },
 "PHY-BX3-241-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 120000000.0
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-241-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 260000000000000.0
  },
  "expect": 1.7238e-19,
  "token": "1.72\\times 10^{-19}"
 },
 "PHY-BX3-241-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.4,
  "token": "4\\times 10^{-1}"
 },
 "PHY-BX3-242-A-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.020000000000000004,
  "token": "0.02"
 },
 "PHY-BX3-242-A-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-242-A-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.02,
   "cos": 0.7071067811865476
  },
  "expect": 0.014142135623730952,
  "token": "1.41\\times 10^{-2}"
 },
 "PHY-BX3-242-A-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-242-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.1,
   "cos": 0.8660254037844386
  },
  "expect": 0.017320508075688777,
  "token": "1.73\\times 10^{-2}"
 },
 "PHY-BX3-242-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-242-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 0.5
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-242-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 5,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-242-B-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 2,
   "L": 0.5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-242-B-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 450000000000000.0
  },
  "expect": 2.9835e-19,
  "token": "2.98\\times 10^{-19}"
 },
 "PHY-BX3-242-B-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 50000000.0
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-242-B-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-242-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 500000000000000.0
  },
  "expect": 3.315e-19,
  "token": "3.31\\times 10^{-19}"
 },
 "PHY-BX3-242-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 240000000.0
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-242-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 200000000000000.0
  },
  "expect": 1.326e-19,
  "token": "1.33\\times 10^{-19}"
 },
 "PHY-BX3-242-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.025,
  "token": "2.5\\times 10^{-2}"
 },
 "PHY-BX3-242-C-01": {
  "kind": "fixed",
  "token": "磁感线是为形象描述磁场而"
 },
 "PHY-BX3-242-C-02": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-242-C-03": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-242-C-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-242-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.04000000000000001,
  "token": "0.04"
 },
 "PHY-BX3-242-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-242-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 10,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-242-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 5000000000.0
  },
  "expect": 0.06,
  "token": "0.06"
 },
 "PHY-BX3-243-A-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 2,
   "L": 0.1
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-243-A-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 130000000000000.0
  },
  "expect": 8.619e-20,
  "token": "8.62\\times 10^{-20}"
 },
 "PHY-BX3-243-A-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 500000000.0
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-243-A-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-243-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1500000000000000.0
  },
  "expect": 9.945e-19,
  "token": "9.95\\times 10^{-19}"
 },
 "PHY-BX3-243-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1000000000.0
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-243-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 600000000000000.0
  },
  "expect": 3.978e-19,
  "token": "3.98\\times 10^{-19}"
 },
 "PHY-BX3-243-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 8,
   "S": 0.15,
   "cos": 1
  },
  "expect": 1.2,
  "token": "1.2\\times 10^{0}"
 },
 "PHY-BX3-243-B-01": {
  "kind": "fixed",
  "token": "磁感线是为形象描述磁场而"
 },
 "PHY-BX3-243-B-02": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-243-B-03": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-243-B-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-243-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 1,
   "L": 0.2
  },
  "expect": 0.04000000000000001,
  "token": "0.04"
 },
 "PHY-BX3-243-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-243-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 1
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-243-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 350000000.0
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-243-C-01": {
  "kind": "fixed",
  "token": "按波长由长到短依次为无线"
 },
 "PHY-BX3-243-C-02": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-243-C-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 1,
   "L": 1
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-243-C-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-243-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.01,
   "cos": 0.7071067811865476
  },
  "expect": 0.003535533905932738,
  "token": "3.54\\times 10^{-3}"
 },
 "PHY-BX3-243-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 2,
   "L": 0.2
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-243-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 0.7071067811865476
  },
  "expect": 0.03535533905932738,
  "token": "3.54\\times 10^{-2}"
 },
 "PHY-BX3-243-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 5,
   "L": 1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-244-A-01": {
  "kind": "fixed",
  "token": "磁感线是为形象描述磁场而"
 },
 "PHY-BX3-244-A-02": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-244-A-03": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-244-A-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-244-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 10,
   "L": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-244-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.6,
   "cos": 1
  },
  "expect": 2.4,
  "token": "2.4\\times 10^{0}"
 },
 "PHY-BX3-244-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 1,
   "L": 0.5
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-244-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 750000000.0
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-244-B-01": {
  "kind": "fixed",
  "token": "按波长由长到短依次为无线"
 },
 "PHY-BX3-244-B-02": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-244-B-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-244-B-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-244-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.05,
   "cos": 0.5
  },
  "expect": 0.0125,
  "token": "1.25\\times 10^{-2}"
 },
 "PHY-BX3-244-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 5,
   "L": 0.1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-244-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.05,
   "cos": 0.7071067811865476
  },
  "expect": 0.007071067811865477,
  "token": "7.07\\times 10^{-3}"
 },
 "PHY-BX3-244-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 2,
   "L": 0.2
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-244-C-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-244-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 0.5
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-244-C-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 1,
   "L": 0.2
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-244-C-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-244-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 900000000000000.0
  },
  "expect": 5.967e-19,
  "token": "5.97\\times 10^{-19}"
 },
 "PHY-BX3-244-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 200000000.0
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-244-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1600000000000000.0
  },
  "expect": 1.0608e-18,
  "token": "1.06\\times 10^{-18}"
 },
 "PHY-BX3-244-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2.5,
   "S": 0.5,
   "cos": 1
  },
  "expect": 1.25,
  "token": "1.25\\times 10^{0}"
 },
 "PHY-BX3-245-A-01": {
  "kind": "fixed",
  "token": "按波长由长到短依次为无线"
 },
 "PHY-BX3-245-A-02": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-245-A-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-245-A-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-245-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.05,
   "cos": 0.5
  },
  "expect": 0.005000000000000001,
  "token": "5\\times 10^{-3}"
 },
 "PHY-BX3-245-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-245-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 0.8660254037844386
  },
  "expect": 0.17320508075688773,
  "token": "1.73\\times 10^{-1}"
 },
 "PHY-BX3-245-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-245-B-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.2,
   "cos": 1
  },
  "expect": 1.0,
  "token": "1\\times 10^{0}"
 },
 "PHY-BX3-245-B-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.2,
   "cos": 0.8660254037844386
  },
  "expect": 0.08660254037844387,
  "token": "8.66\\times 10^{-2}"
 },
 "PHY-BX3-245-B-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 10,
   "L": 0.2
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-245-B-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-245-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 260000000000000.0
  },
  "expect": 1.7238e-19,
  "token": "1.72\\times 10^{-19}"
 },
 "PHY-BX3-245-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 50000000.0
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-245-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 150000000000000.0
  },
  "expect": 9.945e-20,
  "token": "9.95\\times 10^{-20}"
 },
 "PHY-BX3-245-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.03,
   "cos": 1
  },
  "expect": 0.18,
  "token": "1.8\\times 10^{-1}"
 },
 "PHY-BX3-245-C-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 500000000000000.0
  },
  "expect": 3.315e-19,
  "token": "3.31\\times 10^{-19}"
 },
 "PHY-BX3-245-C-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 100000000.0
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-245-C-03": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-245-C-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-245-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 10,
   "L": 0.5
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-245-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 8,
   "S": 0.8,
   "cos": 1
  },
  "expect": 6.4,
  "token": "6.4\\times 10^{0}"
 },
 "PHY-BX3-245-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.6,
   "I": 10,
   "L": 1
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-245-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 600000000.0
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-246-A-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.4,
   "cos": 1
  },
  "expect": 0.08000000000000002,
  "token": "8\\times 10^{-2}"
 },
 "PHY-BX3-246-A-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.01,
   "cos": 0.7071067811865476
  },
  "expect": 0.014142135623730952,
  "token": "1.41\\times 10^{-2}"
 },
 "PHY-BX3-246-A-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 1,
   "L": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-246-A-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-246-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 100000000000000.0
  },
  "expect": 6.63e-20,
  "token": "6.63\\times 10^{-20}"
 },
 "PHY-BX3-246-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 480000000.0
  },
  "expect": 0.625,
  "token": "0.625"
 },
 "PHY-BX3-246-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 380000000000000.0
  },
  "expect": 2.5194e-19,
  "token": "2.52\\times 10^{-19}"
 },
 "PHY-BX3-246-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-246-B-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 100000000000000.0
  },
  "expect": 6.63e-20,
  "token": "6.63\\times 10^{-20}"
 },
 "PHY-BX3-246-B-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 400000000.0
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-246-B-03": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-246-B-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-246-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 10,
   "L": 0.5
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-246-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 1,
   "cos": 1
  },
  "expect": 0.5,
  "token": "5\\times 10^{-1}"
 },
 "PHY-BX3-246-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 1,
   "L": 0.2
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-246-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 10000000000.0
  },
  "expect": 0.03,
  "token": "0.03"
 },
 "PHY-BX3-246-C-01": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-246-C-02": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-246-C-03": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-246-C-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-246-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 0.7071067811865476
  },
  "expect": 0.007071067811865476,
  "token": "7.07\\times 10^{-3}"
 },
 "PHY-BX3-246-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 2,
   "L": 0.5
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-246-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 0.8660254037844386
  },
  "expect": 0.04330127018922193,
  "token": "4.33\\times 10^{-2}"
 },
 "PHY-BX3-246-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-247-A-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 139999999999999.98
  },
  "expect": 9.281999999999999e-20,
  "token": "9.28\\times 10^{-20}"
 },
 "PHY-BX3-247-A-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 800000000.0
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-247-A-03": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-247-A-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-247-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 5,
   "L": 0.5
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-247-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.025,
  "token": "2.5\\times 10^{-2}"
 },
 "PHY-BX3-247-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-247-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 130000000.0
  },
  "expect": 2.3076923076923075,
  "token": "2.308"
 },
 "PHY-BX3-247-B-01": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-247-B-02": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-247-B-03": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-247-B-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-247-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.01,
  "token": "1\\times 10^{-2}"
 },
 "PHY-BX3-247-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-247-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-247-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 2,
   "L": 0.5
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-247-C-01": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-247-C-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-247-C-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-247-C-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-247-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 80000000000000.0
  },
  "expect": 5.304e-20,
  "token": "5.3\\times 10^{-20}"
 },
 "PHY-BX3-247-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 250000000.0
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-247-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 300000000000000.0
  },
  "expect": 1.989e-19,
  "token": "1.99\\times 10^{-19}"
 },
 "PHY-BX3-247-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-248-A-01": {
  "kind": "fixed",
  "token": "磁通量是标量，其正负表示"
 },
 "PHY-BX3-248-A-02": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-248-A-03": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-248-A-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-248-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.01,
   "cos": 0.8660254037844386
  },
  "expect": 0.004330127018922193,
  "token": "4.33\\times 10^{-3}"
 },
 "PHY-BX3-248-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 1,
   "L": 0.5
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-248-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.02,
   "cos": 0.8660254037844386
  },
  "expect": 0.017320508075688773,
  "token": "1.73\\times 10^{-2}"
 },
 "PHY-BX3-248-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 2,
   "L": 0.2
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-248-B-01": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-248-B-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-248-B-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.3,
   "cos": 1
  },
  "expect": 1.5,
  "token": "1.5\\times 10^{0}"
 },
 "PHY-BX3-248-B-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-248-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 200000000000000.0
  },
  "expect": 1.326e-19,
  "token": "1.33\\times 10^{-19}"
 },
 "PHY-BX3-248-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 380000000.0
  },
  "expect": 0.7894736842105263,
  "token": "0.789"
 },
 "PHY-BX3-248-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 750000000000000.0
  },
  "expect": 4.9725e-19,
  "token": "4.97\\times 10^{-19}"
 },
 "PHY-BX3-248-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.6,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.06,
  "token": "6\\times 10^{-2}"
 },
 "PHY-BX3-248-C-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 0.8660254037844386
  },
  "expect": 0.03464101615137755,
  "token": "3.46\\times 10^{-2}"
 },
 "PHY-BX3-248-C-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 5,
   "L": 0.2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-248-C-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 850000000000000.0
  },
  "expect": 5.6355e-19,
  "token": "5.64\\times 10^{-19}"
 },
 "PHY-BX3-248-C-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-248-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-248-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.5,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-248-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-248-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 400000000.0
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-249-A-01": {
  "kind": "fixed",
  "token": "光既具有波动性又具有粒子"
 },
 "PHY-BX3-249-A-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 0.5
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-249-A-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-249-A-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-249-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1800000000000000.0
  },
  "expect": 1.1934e-18,
  "token": "1.19\\times 10^{-18}"
 },
 "PHY-BX3-249-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 60000000.0
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-249-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 180000000000000.0
  },
  "expect": 1.1934e-19,
  "token": "1.19\\times 10^{-19}"
 },
 "PHY-BX3-249-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-249-B-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-249-B-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 2,
   "L": 0.1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-249-B-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 150000000000000.0
  },
  "expect": 9.945e-20,
  "token": "9.95\\times 10^{-20}"
 },
 "PHY-BX3-249-B-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-249-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-249-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.4,
  "token": "4\\times 10^{-1}"
 },
 "PHY-BX3-249-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-249-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 100000000.0
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-249-C-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1300000000.0
  },
  "expect": 0.23076923076923078,
  "token": "0.231"
 },
 "PHY-BX3-249-C-02": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-249-C-03": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-249-C-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-249-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.01,
   "cos": 0.5
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-249-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 40,
   "I": 5,
   "L": 1
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-249-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 0.8660254037844386
  },
  "expect": 0.08660254037844387,
  "token": "8.66\\times 10^{-2}"
 },
 "PHY-BX3-249-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 1,
   "L": 0.1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-250-A-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.01,
   "cos": 0.5
  },
  "expect": 0.01,
  "token": "1\\times 10^{-2}"
 },
 "PHY-BX3-250-A-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 5,
   "L": 0.5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-250-A-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 120000000000000.0
  },
  "expect": 7.956e-20,
  "token": "7.96\\times 10^{-20}"
 },
 "PHY-BX3-250-A-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-250-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-250-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.6,
   "S": 0.8,
   "cos": 1
  },
  "expect": 0.48,
  "token": "4.8\\times 10^{-1}"
 },
 "PHY-BX3-250-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 1,
   "L": 0.2
  },
  "expect": 0.04000000000000001,
  "token": "0.04"
 },
 "PHY-BX3-250-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 420000000.0
  },
  "expect": 0.7142857142857143,
  "token": "0.714"
 },
 "PHY-BX3-250-B-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 3000000000.0
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-250-B-02": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-250-B-03": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-250-B-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-250-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-250-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 2,
   "L": 0.1
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-250-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.025,
  "token": "2.5\\times 10^{-2}"
 },
 "PHY-BX3-250-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 2,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-250-C-01": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-250-C-02": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-250-C-03": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-250-C-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-250-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 2000000000000000.0
  },
  "expect": 1.326e-18,
  "token": "1.33\\times 10^{-18}"
 },
 "PHY-BX3-250-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 6000000000.0
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-250-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 800000000000000.0
  },
  "expect": 5.304e-19,
  "token": "5.3\\times 10^{-19}"
 },
 "PHY-BX3-250-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 8,
   "S": 0.04,
   "cos": 1
  },
  "expect": 0.32,
  "token": "3.2\\times 10^{-1}"
 },
 "PHY-BX3-251-A-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 350000000.0
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-251-A-02": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-251-A-03": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-251-A-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-251-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.4,
   "S": 0.08,
   "cos": 0.5
  },
  "expect": 0.016,
  "token": "1.6\\times 10^{-2}"
 },
 "PHY-BX3-251-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 5,
   "L": 0.5
  },
  "expect": 0.08,
  "token": "0.08"
 },
 "PHY-BX3-251-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.02,
   "cos": 0.7071067811865476
  },
  "expect": 0.0028284271247461905,
  "token": "2.83\\times 10^{-3}"
 },
 "PHY-BX3-251-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 10,
   "L": 0.5
  },
  "expect": 0.04,
  "token": "0.04"
 },
 "PHY-BX3-251-B-01": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-251-B-02": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-251-B-03": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-251-B-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-251-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1200000000000000.0
  },
  "expect": 7.956e-19,
  "token": "7.96\\times 10^{-19}"
 },
 "PHY-BX3-251-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 150000000.0
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-251-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 130000000000000.0
  },
  "expect": 8.619e-20,
  "token": "8.62\\times 10^{-20}"
 },
 "PHY-BX3-251-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.8,
   "cos": 1
  },
  "expect": 1.6,
  "token": "1.6\\times 10^{0}"
 },
 "PHY-BX3-251-C-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 1
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-251-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.3,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.006,
  "token": "6\\times 10^{-3}"
 },
 "PHY-BX3-251-C-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.03,
   "cos": 1
  },
  "expect": 0.006,
  "token": "6\\times 10^{-3}"
 },
 "PHY-BX3-251-C-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-251-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 1
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-251-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.5,
   "S": 0.3,
   "cos": 1
  },
  "expect": 0.44999999999999996,
  "token": "4.5\\times 10^{-1}"
 },
 "PHY-BX3-251-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 10,
   "I": 2,
   "L": 0.2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-251-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1100000000.0
  },
  "expect": 0.2727272727272727,
  "token": "0.273"
 },
 "PHY-BX3-252-A-01": {
  "kind": "fixed",
  "token": "闭合回路中磁通量发生变化"
 },
 "PHY-BX3-252-A-02": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-252-A-03": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-252-A-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-252-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 480000000000000.0
  },
  "expect": 3.1824e-19,
  "token": "3.18\\times 10^{-19}"
 },
 "PHY-BX3-252-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 800000000.0
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-252-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 220000000000000.03
  },
  "expect": 1.4586e-19,
  "token": "1.46\\times 10^{-19}"
 },
 "PHY-BX3-252-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.8,
   "cos": 1
  },
  "expect": 4.800000000000001,
  "token": "4.8\\times 10^{0}"
 },
 "PHY-BX3-252-B-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-252-B-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.3,
   "S": 0.04,
   "cos": 1
  },
  "expect": 0.012,
  "token": "1.2\\times 10^{-2}"
 },
 "PHY-BX3-252-B-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 0.5
  },
  "expect": 0.025,
  "token": "2.5\\times 10^{-2}"
 },
 "PHY-BX3-252-B-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-252-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 1
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-252-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.5,
   "S": 0.12,
   "cos": 1
  },
  "expect": 0.18,
  "token": "1.8\\times 10^{-1}"
 },
 "PHY-BX3-252-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-252-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 4000000000.0
  },
  "expect": 0.075,
  "token": "0.075"
 },
 "PHY-BX3-252-C-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 10,
   "L": 1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-252-C-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1800000000000000.0
  },
  "expect": 1.1934e-18,
  "token": "1.19\\times 10^{-18}"
 },
 "PHY-BX3-252-C-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 4000000000.0
  },
  "expect": 0.075,
  "token": "0.075"
 },
 "PHY-BX3-252-C-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-252-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 0.8660254037844386
  },
  "expect": 0.17320508075688773,
  "token": "1.73\\times 10^{-1}"
 },
 "PHY-BX3-252-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 1,
   "L": 0.2
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-252-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-252-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-253-A-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 2,
   "L": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-253-A-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-253-A-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.01,
   "cos": 0.8660254037844386
  },
  "expect": 0.017320508075688773,
  "token": "1.73\\times 10^{-2}"
 },
 "PHY-BX3-253-A-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-253-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 3,
   "I": 5,
   "L": 0.2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-253-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 10,
   "S": 0.12,
   "cos": 1
  },
  "expect": 1.2,
  "token": "1.2\\times 10^{0}"
 },
 "PHY-BX3-253-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-253-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 900000000.0
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-253-B-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 10,
   "L": 0.5
  },
  "expect": 0.08,
  "token": "0.08"
 },
 "PHY-BX3-253-B-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 550000000000000.0
  },
  "expect": 3.6465e-19,
  "token": "3.65\\times 10^{-19}"
 },
 "PHY-BX3-253-B-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 600000000.0
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-253-B-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-253-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 0.8660254037844386
  },
  "expect": 0.04330127018922193,
  "token": "4.33\\times 10^{-2}"
 },
 "PHY-BX3-253-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 2,
   "L": 0.1
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-253-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-253-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 10,
   "L": 1
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-253-C-01": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-253-C-02": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-253-C-03": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-253-C-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-253-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 150000000000000.0
  },
  "expect": 9.945e-20,
  "token": "9.95\\times 10^{-20}"
 },
 "PHY-BX3-253-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1300000000.0
  },
  "expect": 0.23076923076923078,
  "token": "0.231"
 },
 "PHY-BX3-253-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 700000000000000.0
  },
  "expect": 4.641e-19,
  "token": "4.64\\times 10^{-19}"
 },
 "PHY-BX3-253-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 8,
   "S": 0.8,
   "cos": 1
  },
  "expect": 6.4,
  "token": "6.4\\times 10^{0}"
 },
 "PHY-BX3-254-A-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 1,
   "L": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-254-A-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 110000000000000.02
  },
  "expect": 7.293e-20,
  "token": "7.29\\times 10^{-20}"
 },
 "PHY-BX3-254-A-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1800000000.0
  },
  "expect": 0.16666666666666666,
  "token": "0.167"
 },
 "PHY-BX3-254-A-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-254-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.02,
   "cos": 0.5
  },
  "expect": 0.02,
  "token": "2\\times 10^{-2}"
 },
 "PHY-BX3-254-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 10,
   "L": 0.2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-254-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.4,
  "token": "4\\times 10^{-1}"
 },
 "PHY-BX3-254-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 5,
   "L": 0.1
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-254-B-01": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-254-B-02": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-254-B-03": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-254-B-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-254-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 180000000000000.0
  },
  "expect": 1.1934e-19,
  "token": "1.19\\times 10^{-19}"
 },
 "PHY-BX3-254-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 700000000.0
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-254-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1000000000000000.0
  },
  "expect": 6.63e-19,
  "token": "6.63\\times 10^{-19}"
 },
 "PHY-BX3-254-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-254-C-01": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-254-C-02": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-254-C-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.4,
   "I": 2,
   "L": 0.5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-254-C-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-254-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-254-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 3,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.06,
  "token": "6\\times 10^{-2}"
 },
 "PHY-BX3-254-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 0.5
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-254-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1200000000.0
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-255-A-01": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理南极"
 },
 "PHY-BX3-255-A-02": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-255-A-03": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-255-A-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-255-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 650000000000000.0
  },
  "expect": 4.3095e-19,
  "token": "4.31\\times 10^{-19}"
 },
 "PHY-BX3-255-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 400000000.0
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-255-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 550000000000000.0
  },
  "expect": 3.6465e-19,
  "token": "3.65\\times 10^{-19}"
 },
 "PHY-BX3-255-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-255-B-01": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-255-B-02": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-255-B-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-255-B-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-255-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 10,
   "L": 0.5
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-255-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-255-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 5,
   "L": 0.5
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-255-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 500000000.0
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-255-C-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.3,
   "S": 0.08,
   "cos": 1
  },
  "expect": 0.024,
  "token": "2.4\\times 10^{-2}"
 },
 "PHY-BX3-255-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.3,
   "cos": 0.5
  },
  "expect": 0.15,
  "token": "1.5\\times 10^{-1}"
 },
 "PHY-BX3-255-C-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 1,
   "L": 0.1
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-255-C-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-255-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.05,
   "cos": 0.5
  },
  "expect": 0.025,
  "token": "2.5\\times 10^{-2}"
 },
 "PHY-BX3-255-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 10,
   "L": 1
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-255-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.05,
   "cos": 0.5
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-255-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1.2000000000000002,
   "I": 2,
   "L": 0.1
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-256-A-01": {
  "kind": "fixed",
  "token": "电磁波是横波，能在真空中"
 },
 "PHY-BX3-256-A-02": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-256-A-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 1,
   "L": 0.2
  },
  "expect": 0.04000000000000001,
  "token": "0.04"
 },
 "PHY-BX3-256-A-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-256-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-256-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.3,
   "cos": 1
  },
  "expect": 0.3,
  "token": "3\\times 10^{-1}"
 },
 "PHY-BX3-256-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.08000000000000002,
  "token": "0.08"
 },
 "PHY-BX3-256-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 240000000.0
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-256-B-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 10,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-256-B-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.08,
   "cos": 1
  },
  "expect": 0.04,
  "token": "4\\times 10^{-2}"
 },
 "PHY-BX3-256-B-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 2,
   "L": 1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-256-B-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-256-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-256-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 1,
   "L": 0.2
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-256-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-256-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-256-C-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 80000000000000.0
  },
  "expect": 5.304e-20,
  "token": "5.3\\times 10^{-20}"
 },
 "PHY-BX3-256-C-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 450000000.0
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-256-C-03": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-256-C-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-256-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 139999999999999.98
  },
  "expect": 9.281999999999999e-20,
  "token": "9.28\\times 10^{-20}"
 },
 "PHY-BX3-256-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 350000000.0
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-256-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 3000000000000000.0
  },
  "expect": 1.989e-18,
  "token": "1.99\\times 10^{-18}"
 },
 "PHY-BX3-256-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.6,
   "cos": 1
  },
  "expect": 2.4,
  "token": "2.4\\times 10^{0}"
 },
 "PHY-BX3-257-A-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.4,
  "token": "4\\times 10^{-1}"
 },
 "PHY-BX3-257-A-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 0.7071067811865476
  },
  "expect": 0.03535533905932738,
  "token": "3.54\\times 10^{-2}"
 },
 "PHY-BX3-257-A-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 10,
   "L": 1
  },
  "expect": 0.02,
  "token": "0.02"
 },
 "PHY-BX3-257-A-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-257-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 0.5
  },
  "expect": 0.005,
  "token": "5\\times 10^{-3}"
 },
 "PHY-BX3-257-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 1,
   "L": 0.5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-257-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.2,
   "cos": 0.8660254037844386
  },
  "expect": 0.34641016151377546,
  "token": "3.46\\times 10^{-1}"
 },
 "PHY-BX3-257-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 10,
   "L": 0.2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-257-B-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1500000000000000.0
  },
  "expect": 9.945e-19,
  "token": "9.95\\times 10^{-19}"
 },
 "PHY-BX3-257-B-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 420000000.0
  },
  "expect": 0.7142857142857143,
  "token": "0.714"
 },
 "PHY-BX3-257-B-03": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-257-B-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-257-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 350000000000000.0
  },
  "expect": 2.3205e-19,
  "token": "2.32\\times 10^{-19}"
 },
 "PHY-BX3-257-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 850000000.0
  },
  "expect": 0.35294117647058826,
  "token": "0.353"
 },
 "PHY-BX3-257-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 120000000000000.0
  },
  "expect": 7.956e-20,
  "token": "7.96\\times 10^{-20}"
 },
 "PHY-BX3-257-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-257-C-01": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-257-C-02": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-257-C-03": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-257-C-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-257-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-257-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.010000000000000002,
  "token": "1\\times 10^{-2}"
 },
 "PHY-BX3-257-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 4,
   "I": 5,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-257-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 180000000.0
  },
  "expect": 1.6666666666666667,
  "token": "1.667"
 },
 "PHY-BX3-258-A-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 250000000000000.0
  },
  "expect": 1.6575e-19,
  "token": "1.66\\times 10^{-19}"
 },
 "PHY-BX3-258-A-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1000000000.0
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-258-A-03": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-258-A-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-258-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 220000000000000.03
  },
  "expect": 1.4586e-19,
  "token": "1.46\\times 10^{-19}"
 },
 "PHY-BX3-258-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1800000000.0
  },
  "expect": 0.16666666666666666,
  "token": "0.167"
 },
 "PHY-BX3-258-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 160000000000000.0
  },
  "expect": 1.0608e-19,
  "token": "1.06\\times 10^{-19}"
 },
 "PHY-BX3-258-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.12,
  "token": "1.2\\times 10^{-1}"
 },
 "PHY-BX3-258-B-01": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-258-B-02": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-258-B-03": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-258-B-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-258-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 1
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-258-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.5,
   "cos": 1
  },
  "expect": 0.5,
  "token": "5\\times 10^{-1}"
 },
 "PHY-BX3-258-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 4,
   "I": 10,
   "L": 0.2
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-258-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1300000000.0
  },
  "expect": 0.23076923076923078,
  "token": "0.231"
 },
 "PHY-BX3-258-C-01": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-258-C-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-258-C-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.5,
  "token": "5\\times 10^{-1}"
 },
 "PHY-BX3-258-C-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-258-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.01,
   "cos": 0.5
  },
  "expect": 0.005,
  "token": "5\\times 10^{-3}"
 },
 "PHY-BX3-258-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-258-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 0.8660254037844386
  },
  "expect": 0.17320508075688773,
  "token": "1.73\\times 10^{-1}"
 },
 "PHY-BX3-258-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-259-A-01": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（Wb"
 },
 "PHY-BX3-259-A-02": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-259-A-03": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-259-A-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-259-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 5,
   "L": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-259-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 10,
   "S": 1,
   "cos": 1
  },
  "expect": 10,
  "token": "1\\times 10^{1}"
 },
 "PHY-BX3-259-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 1
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-259-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 380000000.0
  },
  "expect": 0.7894736842105263,
  "token": "0.789"
 },
 "PHY-BX3-259-B-01": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-259-B-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 5,
   "L": 0.5
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-259-B-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.3,
  "token": "3\\times 10^{-1}"
 },
 "PHY-BX3-259-B-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-259-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.4,
  "token": "4\\times 10^{-1}"
 },
 "PHY-BX3-259-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-259-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.2,
   "cos": 0.5
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-259-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-259-C-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.05,
   "cos": 0.7071067811865476
  },
  "expect": 0.01767766952966369,
  "token": "1.77\\times 10^{-2}"
 },
 "PHY-BX3-259-C-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 12.5,
   "I": 10,
   "L": 0.5
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-259-C-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 480000000000000.0
  },
  "expect": 3.1824e-19,
  "token": "3.18\\times 10^{-19}"
 },
 "PHY-BX3-259-C-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-259-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1300000000000000.0
  },
  "expect": 8.619e-19,
  "token": "8.62\\times 10^{-19}"
 },
 "PHY-BX3-259-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 450000000.0
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-259-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 650000000000000.0
  },
  "expect": 4.3095e-19,
  "token": "4.31\\times 10^{-19}"
 },
 "PHY-BX3-259-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.2,
   "S": 0.03,
   "cos": 1
  },
  "expect": 0.036,
  "token": "3.6\\times 10^{-2}"
 },
 "PHY-BX3-260-A-01": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份一份"
 },
 "PHY-BX3-260-A-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1.2,
   "I": 10,
   "L": 0.1
  },
  "expect": 1.2000000000000002,
  "token": "1.2"
 },
 "PHY-BX3-260-A-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 8,
   "S": 0.15,
   "cos": 1
  },
  "expect": 1.2,
  "token": "1.2\\times 10^{0}"
 },
 "PHY-BX3-260-A-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-260-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.04000000000000001,
  "token": "4\\times 10^{-2}"
 },
 "PHY-BX3-260-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 2,
   "L": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-260-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.4,
   "S": 0.01,
   "cos": 0.5
  },
  "expect": 0.002,
  "token": "2\\times 10^{-3}"
 },
 "PHY-BX3-260-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 1,
   "L": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-260-B-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.15,
   "S": 0.01,
   "cos": 1
  },
  "expect": 0.0015,
  "token": "1.5\\times 10^{-3}"
 },
 "PHY-BX3-260-B-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-260-B-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 220000000000000.03
  },
  "expect": 1.4586e-19,
  "token": "1.46\\times 10^{-19}"
 },
 "PHY-BX3-260-B-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-260-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 600000000000000.0
  },
  "expect": 3.978e-19,
  "token": "3.98\\times 10^{-19}"
 },
 "PHY-BX3-260-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 550000000.0
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-260-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 110000000000000.02
  },
  "expect": 7.293e-20,
  "token": "7.29\\times 10^{-20}"
 },
 "PHY-BX3-260-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.30000000000000004,
  "token": "3\\times 10^{-1}"
 },
 "PHY-BX3-260-C-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 950000000.0
  },
  "expect": 0.3157894736842105,
  "token": "0.316"
 },
 "PHY-BX3-260-C-02": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-260-C-03": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-260-C-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-260-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 5,
   "I": 2,
   "L": 0.2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-260-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.8,
   "S": 0.08,
   "cos": 1
  },
  "expect": 0.064,
  "token": "6.4\\times 10^{-2}"
 },
 "PHY-BX3-260-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.020000000000000004,
  "token": "0.02"
 },
 "PHY-BX3-260-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 700000000.0
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-261-A-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 0.5
  },
  "expect": 0.005,
  "token": "5\\times 10^{-3}"
 },
 "PHY-BX3-261-A-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.1,
   "I": 1,
   "L": 0.2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-261-A-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 260000000000000.0
  },
  "expect": 1.7238e-19,
  "token": "1.72\\times 10^{-19}"
 },
 "PHY-BX3-261-A-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-261-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 300000000000000.0
  },
  "expect": 1.989e-19,
  "token": "1.99\\times 10^{-19}"
 },
 "PHY-BX3-261-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 280000000.0
  },
  "expect": 1.0714285714285714,
  "token": "1.071"
 },
 "PHY-BX3-261-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 950000000000000.0
  },
  "expect": 6.2985e-19,
  "token": "6.3\\times 10^{-19}"
 },
 "PHY-BX3-261-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.3,
   "cos": 1
  },
  "expect": 1.7999999999999998,
  "token": "1.8\\times 10^{0}"
 },
 "PHY-BX3-261-B-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 750000000.0
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-261-B-02": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-261-B-03": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-261-B-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-261-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-261-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.01,
  "token": "1\\times 10^{-2}"
 },
 "PHY-BX3-261-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2.5,
   "I": 2,
   "L": 0.5
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-261-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 160000000.0
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-261-C-01": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-261-C-02": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-261-C-03": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-261-C-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-261-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.02,
   "cos": 0.7071067811865476
  },
  "expect": 0.014142135623730952,
  "token": "1.41\\times 10^{-2}"
 },
 "PHY-BX3-261-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 1,
   "L": 0.1
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-261-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.2,
   "cos": 0.7071067811865476
  },
  "expect": 0.07071067811865477,
  "token": "7.07\\times 10^{-2}"
 },
 "PHY-BX3-261-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 10,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-262-A-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 80000000.0
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-262-A-02": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-262-A-03": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-262-A-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-262-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.8,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-262-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.03,
   "cos": 1
  },
  "expect": 0.15,
  "token": "1.5\\times 10^{-1}"
 },
 "PHY-BX3-262-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 10,
   "L": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-262-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1600000000.0
  },
  "expect": 0.1875,
  "token": "0.188"
 },
 "PHY-BX3-262-B-01": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-262-B-02": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-262-B-03": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-262-B-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-262-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.1,
   "cos": 0.7071067811865476
  },
  "expect": 0.014142135623730954,
  "token": "1.41\\times 10^{-2}"
 },
 "PHY-BX3-262-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-262-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.04,
  "token": "4\\times 10^{-2}"
 },
 "PHY-BX3-262-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.6000000000000001,
   "I": 1,
   "L": 0.1
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-262-C-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-262-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 8,
   "S": 0.6,
   "cos": 1
  },
  "expect": 4.8,
  "token": "4.8\\times 10^{0}"
 },
 "PHY-BX3-262-C-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-262-C-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-262-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 850000000000000.0
  },
  "expect": 5.6355e-19,
  "token": "5.64\\times 10^{-19}"
 },
 "PHY-BX3-262-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 900000000.0
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-262-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 850000000000000.0
  },
  "expect": 5.6355e-19,
  "token": "5.64\\times 10^{-19}"
 },
 "PHY-BX3-262-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2.5,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.125,
  "token": "1.25\\times 10^{-1}"
 },
 "PHY-BX3-263-A-01": {
  "kind": "fixed",
  "token": "感应电动势由磁通量的变化"
 },
 "PHY-BX3-263-A-02": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-263-A-03": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-263-A-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-263-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.2,
   "cos": 0.5
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-263-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 10,
   "L": 1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-263-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.4,
   "S": 0.03,
   "cos": 0.5
  },
  "expect": 0.006,
  "token": "6\\times 10^{-3}"
 },
 "PHY-BX3-263-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 3.75,
   "I": 5,
   "L": 0.5
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-263-B-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 1
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-263-B-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.6,
   "S": 0.25,
   "cos": 1
  },
  "expect": 0.15,
  "token": "1.5\\times 10^{-1}"
 },
 "PHY-BX3-263-B-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.01,
  "token": "1\\times 10^{-2}"
 },
 "PHY-BX3-263-B-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-263-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 550000000000000.0
  },
  "expect": 3.6465e-19,
  "token": "3.65\\times 10^{-19}"
 },
 "PHY-BX3-263-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1500000000.0
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-263-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 450000000000000.0
  },
  "expect": 2.9835e-19,
  "token": "2.98\\times 10^{-19}"
 },
 "PHY-BX3-263-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.04,
   "cos": 1
  },
  "expect": 0.008,
  "token": "8\\times 10^{-3}"
 },
 "PHY-BX3-263-C-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-263-C-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 420000000000000.0
  },
  "expect": 2.7846e-19,
  "token": "2.78\\times 10^{-19}"
 },
 "PHY-BX3-263-C-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 160000000.0
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-263-C-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-263-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2.5,
   "I": 2,
   "L": 1
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-263-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-263-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 3,
   "I": 5,
   "L": 0.2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-263-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 50000000.0
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-264-A-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 1,
   "L": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-264-A-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-264-A-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.01,
   "cos": 0.8660254037844386
  },
  "expect": 0.004330127018922193,
  "token": "4.33\\times 10^{-3}"
 },
 "PHY-BX3-264-A-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-264-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 110000000000000.02
  },
  "expect": 7.293e-20,
  "token": "7.29\\times 10^{-20}"
 },
 "PHY-BX3-264-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 300000000.0
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-264-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 320000000000000.0
  },
  "expect": 2.1216e-19,
  "token": "2.12\\times 10^{-19}"
 },
 "PHY-BX3-264-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.6,
   "cos": 1
  },
  "expect": 0.6,
  "token": "6\\times 10^{-1}"
 },
 "PHY-BX3-264-B-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 2,
   "L": 0.5
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-264-B-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 2000000000000000.0
  },
  "expect": 1.326e-18,
  "token": "1.33\\times 10^{-18}"
 },
 "PHY-BX3-264-B-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 300000000.0
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-264-B-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-264-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 10,
   "L": 0.2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-264-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.3,
   "cos": 1
  },
  "expect": 0.15,
  "token": "1.5\\times 10^{-1}"
 },
 "PHY-BX3-264-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 10,
   "L": 0.5
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-264-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 2000000000.0
  },
  "expect": 0.15,
  "token": "0.15"
 },
 "PHY-BX3-264-C-01": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-264-C-02": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-264-C-03": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-264-C-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-264-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.6,
   "S": 0.01,
   "cos": 1
  },
  "expect": 0.006,
  "token": "6\\times 10^{-3}"
 },
 "PHY-BX3-264-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1.2000000000000002,
   "I": 2,
   "L": 0.2
  },
  "expect": 3,
  "token": "3"
 },
 "PHY-BX3-264-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.15,
   "cos": 0.5
  },
  "expect": 0.3,
  "token": "3\\times 10^{-1}"
 },
 "PHY-BX3-264-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 4.0,
   "I": 10,
   "L": 0.1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-265-A-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 2,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-265-A-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 600000000000000.0
  },
  "expect": 3.978e-19,
  "token": "3.98\\times 10^{-19}"
 },
 "PHY-BX3-265-A-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 130000000.0
  },
  "expect": 2.3076923076923075,
  "token": "2.308"
 },
 "PHY-BX3-265-A-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-265-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 5,
   "L": 0.1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-265-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.25,
   "cos": 1
  },
  "expect": 0.25,
  "token": "2.5\\times 10^{-1}"
 },
 "PHY-BX3-265-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 10,
   "L": 0.5
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-265-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 220000000.00000003
  },
  "expect": 1.3636363636363635,
  "token": "1.364"
 },
 "PHY-BX3-265-B-01": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-265-B-02": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-265-B-03": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-265-B-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-265-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.2,
   "cos": 0.8660254037844386
  },
  "expect": 0.6928203230275509,
  "token": "6.93\\times 10^{-1}"
 },
 "PHY-BX3-265-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 6.0,
   "I": 2,
   "L": 0.5
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-265-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 0.8660254037844386
  },
  "expect": 0.03464101615137755,
  "token": "3.46\\times 10^{-2}"
 },
 "PHY-BX3-265-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 2,
   "L": 0.2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-265-C-01": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-265-C-02": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-265-C-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 10,
   "L": 0.5
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-265-C-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-265-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 320000000000000.0
  },
  "expect": 2.1216e-19,
  "token": "2.12\\times 10^{-19}"
 },
 "PHY-BX3-265-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 180000000.0
  },
  "expect": 1.6666666666666667,
  "token": "1.667"
 },
 "PHY-BX3-265-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 139999999999999.98
  },
  "expect": 9.281999999999999e-20,
  "token": "9.28\\times 10^{-20}"
 },
 "PHY-BX3-265-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.2,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.024,
  "token": "2.4\\times 10^{-2}"
 },
 "PHY-BX3-266-A-01": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N 极"
 },
 "PHY-BX3-266-A-02": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-266-A-03": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-266-A-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-266-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.5,
   "cos": 0.8660254037844386
  },
  "expect": 0.21650635094610965,
  "token": "2.17\\times 10^{-1}"
 },
 "PHY-BX3-266-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 2,
   "L": 1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-266-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.2,
   "cos": 0.7071067811865476
  },
  "expect": 0.28284271247461906,
  "token": "2.83\\times 10^{-1}"
 },
 "PHY-BX3-266-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.12,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-266-B-01": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-266-B-02": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-266-B-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 1,
   "L": 0.2
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-266-B-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-266-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 450000000000000.0
  },
  "expect": 2.9835e-19,
  "token": "2.98\\times 10^{-19}"
 },
 "PHY-BX3-266-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 10000000000.0
  },
  "expect": 0.03,
  "token": "0.03"
 },
 "PHY-BX3-266-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1800000000000000.0
  },
  "expect": 1.1934e-18,
  "token": "1.19\\times 10^{-18}"
 },
 "PHY-BX3-266-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.3,
  "token": "3\\times 10^{-1}"
 },
 "PHY-BX3-266-C-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.5,
   "cos": 1
  },
  "expect": 2.5,
  "token": "2.5\\times 10^{0}"
 },
 "PHY-BX3-266-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.2,
   "S": 0.3,
   "cos": 1
  },
  "expect": 0.36,
  "token": "3.6\\times 10^{-1}"
 },
 "PHY-BX3-266-C-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 10,
   "L": 0.5
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-266-C-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-266-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.3,
   "I": 2,
   "L": 1
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-266-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 1,
   "cos": 1
  },
  "expect": 4,
  "token": "4\\times 10^{0}"
 },
 "PHY-BX3-266-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 1,
   "L": 1
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-266-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 480000000.0
  },
  "expect": 0.625,
  "token": "0.625"
 },
 "PHY-BX3-267-A-01": {
  "kind": "fixed",
  "token": "红外线具有热效应，紫外线"
 },
 "PHY-BX3-267-A-02": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-267-A-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 0.5
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-267-A-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-267-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 240000000000000.0
  },
  "expect": 1.5912e-19,
  "token": "1.59\\times 10^{-19}"
 },
 "PHY-BX3-267-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 600000000.0
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-267-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 350000000000000.0
  },
  "expect": 2.3205e-19,
  "token": "2.32\\times 10^{-19}"
 },
 "PHY-BX3-267-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.4,
   "S": 0.4,
   "cos": 1
  },
  "expect": 0.16000000000000003,
  "token": "1.6\\times 10^{-1}"
 },
 "PHY-BX3-267-B-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.8,
   "S": 0.8,
   "cos": 1
  },
  "expect": 0.6400000000000001,
  "token": "6.4\\times 10^{-1}"
 },
 "PHY-BX3-267-B-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-267-B-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-267-B-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-267-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 1,
   "L": 1
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-267-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.08,
   "cos": 1
  },
  "expect": 0.16,
  "token": "1.6\\times 10^{-1}"
 },
 "PHY-BX3-267-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.8,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-267-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1500000000.0
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-267-C-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 240000000000000.0
  },
  "expect": 1.5912e-19,
  "token": "1.59\\times 10^{-19}"
 },
 "PHY-BX3-267-C-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 240000000.0
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-267-C-03": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-267-C-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-267-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.05,
   "cos": 0.7071067811865476
  },
  "expect": 0.03535533905932738,
  "token": "3.54\\times 10^{-2}"
 },
 "PHY-BX3-267-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 10,
   "L": 1
  },
  "expect": 0.04,
  "token": "0.04"
 },
 "PHY-BX3-267-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 0.7071067811865476
  },
  "expect": 0.02828427124746191,
  "token": "2.83\\times 10^{-2}"
 },
 "PHY-BX3-267-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 0.2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-268-A-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 10,
   "S": 0.15,
   "cos": 1
  },
  "expect": 1.5,
  "token": "1.5\\times 10^{0}"
 },
 "PHY-BX3-268-A-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.01,
   "cos": 0.7071067811865476
  },
  "expect": 0.007071067811865476,
  "token": "7.07\\times 10^{-3}"
 },
 "PHY-BX3-268-A-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 10,
   "L": 0.5
  },
  "expect": 0.04,
  "token": "0.04"
 },
 "PHY-BX3-268-A-04": {
  "kind": "fixed",
  "token": "磁通量的单位是韦伯（"
 },
 "PHY-BX3-268-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.08000000000000002,
  "token": "0.08"
 },
 "PHY-BX3-268-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.8,
   "S": 0.4,
   "cos": 1
  },
  "expect": 0.32000000000000006,
  "token": "3.2\\times 10^{-1}"
 },
 "PHY-BX3-268-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-268-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 250000000.0
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-268-B-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 400000000000000.0
  },
  "expect": 2.652e-19,
  "token": "2.65\\times 10^{-19}"
 },
 "PHY-BX3-268-B-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 5000000000.0
  },
  "expect": 0.06,
  "token": "0.06"
 },
 "PHY-BX3-268-B-03": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-268-B-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-268-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 5,
   "S": 0.12,
   "cos": 0.8660254037844386
  },
  "expect": 0.5196152422706631,
  "token": "5.2\\times 10^{-1}"
 },
 "PHY-BX3-268-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 5,
   "L": 1
  },
  "expect": 0.08,
  "token": "0.08"
 },
 "PHY-BX3-268-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.6,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.06,
  "token": "6\\times 10^{-2}"
 },
 "PHY-BX3-268-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 5.0,
   "I": 5,
   "L": 0.1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-268-C-01": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-268-C-02": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-268-C-03": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-268-C-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-268-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 700000000000000.0
  },
  "expect": 4.641e-19,
  "token": "4.64\\times 10^{-19}"
 },
 "PHY-BX3-268-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 3000000000.0
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-268-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 480000000000000.0
  },
  "expect": 3.1824e-19,
  "token": "3.18\\times 10^{-19}"
 },
 "PHY-BX3-268-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.12,
   "cos": 1
  },
  "expect": 0.06,
  "token": "6\\times 10^{-2}"
 },
 "PHY-BX3-269-A-01": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 3000000000000000.0
  },
  "expect": 1.989e-18,
  "token": "1.99\\times 10^{-18}"
 },
 "PHY-BX3-269-A-02": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 6000000000.0
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-269-A-03": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-269-A-04": {
  "kind": "fixed",
  "token": "电磁波能传递信息，如"
 },
 "PHY-BX3-269-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 0.7071067811865476
  },
  "expect": 0.14142135623730953,
  "token": "1.41\\times 10^{-1}"
 },
 "PHY-BX3-269-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-269-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 0.5
  },
  "expect": 0.025,
  "token": "2.5\\times 10^{-2}"
 },
 "PHY-BX3-269-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 80,
   "I": 10,
   "L": 1
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-269-B-01": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-269-B-02": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-269-B-03": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-269-B-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-269-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 160000000000000.0
  },
  "expect": 1.0608e-19,
  "token": "1.06\\times 10^{-19}"
 },
 "PHY-BX3-269-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 650000000.0
  },
  "expect": 0.46153846153846156,
  "token": "0.462"
 },
 "PHY-BX3-269-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1200000000000000.0
  },
  "expect": 7.956e-19,
  "token": "7.96\\times 10^{-19}"
 },
 "PHY-BX3-269-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.04000000000000001,
  "token": "4\\times 10^{-2}"
 },
 "PHY-BX3-269-C-01": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-269-C-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1.2,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.24,
  "token": "0.24"
 },
 "PHY-BX3-269-C-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.36,
  "token": "3.6\\times 10^{-1}"
 },
 "PHY-BX3-269-C-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-269-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 2,
   "L": 1
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-269-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.3,
   "cos": 1
  },
  "expect": 1.7999999999999998,
  "token": "1.8\\times 10^{0}"
 },
 "PHY-BX3-269-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-269-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 320000000.0
  },
  "expect": 0.9375,
  "token": "0.938"
 },
 "PHY-BX3-270-A-01": {
  "kind": "fixed",
  "token": "零"
 },
 "PHY-BX3-270-A-02": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-270-A-03": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-270-A-04": {
  "kind": "fixed",
  "token": "普朗克提出能量是一份"
 },
 "PHY-BX3-270-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 750000000000000.0
  },
  "expect": 4.9725e-19,
  "token": "4.97\\times 10^{-19}"
 },
 "PHY-BX3-270-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 160000000.0
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-270-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 420000000000000.0
  },
  "expect": 2.7846e-19,
  "token": "2.78\\times 10^{-19}"
 },
 "PHY-BX3-270-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.4,
   "cos": 1
  },
  "expect": 2.4000000000000004,
  "token": "2.4\\times 10^{0}"
 },
 "PHY-BX3-270-B-01": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-270-B-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1.2,
   "I": 10,
   "L": 1
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-270-B-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.004,
  "token": "4\\times 10^{-3}"
 },
 "PHY-BX3-270-B-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-270-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 1,
   "L": 0.2
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-270-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.8,
   "cos": 1
  },
  "expect": 0.16000000000000003,
  "token": "1.6\\times 10^{-1}"
 },
 "PHY-BX3-270-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.8,
   "I": 10,
   "L": 0.2
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-270-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 6000000000.0
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-270-C-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.4,
   "S": 0.05,
   "cos": 0.8660254037844386
  },
  "expect": 0.017320508075688777,
  "token": "1.73\\times 10^{-2}"
 },
 "PHY-BX3-270-C-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 2,
   "L": 1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-270-C-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 380000000000000.0
  },
  "expect": 2.5194e-19,
  "token": "2.52\\times 10^{-19}"
 },
 "PHY-BX3-270-C-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-270-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.02,
   "cos": 0.7071067811865476
  },
  "expect": 0.0028284271247461905,
  "token": "2.83\\times 10^{-3}"
 },
 "PHY-BX3-270-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1.2000000000000002,
   "I": 1,
   "L": 0.2
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-270-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.3,
   "S": 0.01,
   "cos": 1
  },
  "expect": 0.003,
  "token": "3\\times 10^{-3}"
 },
 "PHY-BX3-270-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 2,
   "L": 0.1
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-271-A-01": {
  "kind": "fixed",
  "token": "光子没有静止质量，光子的"
 },
 "PHY-BX3-271-A-02": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 1,
   "L": 1
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-271-A-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.6,
   "cos": 1
  },
  "expect": 3.5999999999999996,
  "token": "3.6\\times 10^{0}"
 },
 "PHY-BX3-271-A-04": {
  "kind": "fixed",
  "token": "磁体外部磁感线从 N"
 },
 "PHY-BX3-271-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 8,
   "I": 2,
   "L": 0.2
  },
  "expect": 3.2,
  "token": "3.2"
 },
 "PHY-BX3-271-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.3,
   "S": 0.4,
   "cos": 1
  },
  "expect": 0.12,
  "token": "1.2\\times 10^{-1}"
 },
 "PHY-BX3-271-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-271-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 150000000.0
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-271-B-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-271-B-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 1,
   "L": 0.5
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-271-B-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 279999999999999.97
  },
  "expect": 1.8563999999999997e-19,
  "token": "1.86\\times 10^{-19}"
 },
 "PHY-BX3-271-B-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-271-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 0.5
  },
  "expect": 0.020000000000000004,
  "token": "2\\times 10^{-2}"
 },
 "PHY-BX3-271-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.4,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-271-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.05,
   "cos": 0.8660254037844386
  },
  "expect": 0.04330127018922193,
  "token": "4.33\\times 10^{-2}"
 },
 "PHY-BX3-271-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.16000000000000003,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-271-C-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 480000000.0
  },
  "expect": 0.625,
  "token": "0.625"
 },
 "PHY-BX3-271-C-02": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-271-C-03": {
  "kind": "fixed",
  "token": "磁通量变化可由磁感应强度"
 },
 "PHY-BX3-271-C-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-271-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 950000000000000.0
  },
  "expect": 6.2985e-19,
  "token": "6.3\\times 10^{-19}"
 },
 "PHY-BX3-271-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1100000000.0
  },
  "expect": 0.2727272727272727,
  "token": "0.273"
 },
 "PHY-BX3-271-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1100000000000000.0
  },
  "expect": 7.293e-19,
  "token": "7.29\\times 10^{-19}"
 },
 "PHY-BX3-271-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.6,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.036,
  "token": "3.6\\times 10^{-2}"
 },
 "PHY-BX3-272-A-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.02,
   "cos": 0.5
  },
  "expect": 0.02,
  "token": "2\\times 10^{-2}"
 },
 "PHY-BX3-272-A-02": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 5,
   "L": 0.5
  },
  "expect": 0.08,
  "token": "0.08"
 },
 "PHY-BX3-272-A-03": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 700000000000000.0
  },
  "expect": 4.641e-19,
  "token": "4.64\\times 10^{-19}"
 },
 "PHY-BX3-272-A-04": {
  "kind": "fixed",
  "token": "磁通量变化可由 $B"
 },
 "PHY-BX3-272-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.02,
   "cos": 0.5
  },
  "expect": 0.002,
  "token": "2\\times 10^{-3}"
 },
 "PHY-BX3-272-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.24,
   "I": 1,
   "L": 0.2
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-272-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.05,
   "cos": 0.7071067811865476
  },
  "expect": 0.01767766952966369,
  "token": "1.77\\times 10^{-2}"
 },
 "PHY-BX3-272-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 10,
   "L": 1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-272-B-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 180000000.0
  },
  "expect": 1.6666666666666667,
  "token": "1.667"
 },
 "PHY-BX3-272-B-02": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-272-B-03": {
  "kind": "fixed",
  "token": "磁通量变化可由磁感应强度"
 },
 "PHY-BX3-272-B-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-272-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1100000000000000.0
  },
  "expect": 7.293e-19,
  "token": "7.29\\times 10^{-19}"
 },
 "PHY-BX3-272-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 2000000000.0
  },
  "expect": 0.15,
  "token": "0.15"
 },
 "PHY-BX3-272-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 400000000000000.0
  },
  "expect": 2.652e-19,
  "token": "2.65\\times 10^{-19}"
 },
 "PHY-BX3-272-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 8,
   "S": 0.12,
   "cos": 1
  },
  "expect": 0.96,
  "token": "9.6\\times 10^{-1}"
 },
 "PHY-BX3-272-C-01": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-272-C-02": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-272-C-03": {
  "kind": "fixed",
  "token": "黑体辐射的实验规律无法用"
 },
 "PHY-BX3-272-C-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-272-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2.5,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-272-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.1,
  "token": "1\\times 10^{-1}"
 },
 "PHY-BX3-272-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 1,
   "L": 1
  },
  "expect": 1,
  "token": "1"
 },
 "PHY-BX3-272-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 2500000000.0
  },
  "expect": 0.12,
  "token": "0.12"
 },
 "PHY-BX3-273-A-01": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 320000000.0
  },
  "expect": 0.9375,
  "token": "0.938"
 },
 "PHY-BX3-273-A-02": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-273-A-03": {
  "kind": "fixed",
  "token": "磁通量变化可由磁感应强度"
 },
 "PHY-BX3-273-A-04": {
  "kind": "fixed",
  "token": "红外线具有显著的热效"
 },
 "PHY-BX3-273-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 3000000000000000.0
  },
  "expect": 1.989e-18,
  "token": "1.99\\times 10^{-18}"
 },
 "PHY-BX3-273-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 80000000.0
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-273-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 900000000000000.0
  },
  "expect": 5.967e-19,
  "token": "5.97\\times 10^{-19}"
 },
 "PHY-BX3-273-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.2,
   "S": 0.3,
   "cos": 1
  },
  "expect": 0.36,
  "token": "3.6\\times 10^{-1}"
 },
 "PHY-BX3-273-B-01": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-273-B-02": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-273-B-03": {
  "kind": "fixed",
  "token": "黑体辐射的实验规律无法用"
 },
 "PHY-BX3-273-B-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-273-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.4,
   "I": 10,
   "L": 0.1
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-273-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 1,
   "cos": 1
  },
  "expect": 6,
  "token": "6\\times 10^{0}"
 },
 "PHY-BX3-273-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-273-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 850000000.0
  },
  "expect": 0.35294117647058826,
  "token": "0.353"
 },
 "PHY-BX3-273-C-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 10,
   "L": 0.2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-273-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.8,
   "S": 0.6,
   "cos": 1
  },
  "expect": 0.48,
  "token": "4.8\\times 10^{-1}"
 },
 "PHY-BX3-273-C-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 0.7071067811865476
  },
  "expect": 0.02828427124746191,
  "token": "2.83\\times 10^{-2}"
 },
 "PHY-BX3-273-C-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-273-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.01,
   "cos": 0.5
  },
  "expect": 0.01,
  "token": "1\\times 10^{-2}"
 },
 "PHY-BX3-273-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 2,
   "L": 0.1
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-273-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.02,
   "cos": 0.5
  },
  "expect": 0.02,
  "token": "2\\times 10^{-2}"
 },
 "PHY-BX3-273-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 2,
   "L": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-274-A-01": {
  "kind": "fixed",
  "token": "闭合线圈在磁场中转动，穿"
 },
 "PHY-BX3-274-A-02": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-274-A-03": {
  "kind": "fixed",
  "token": "黑体辐射的实验规律无法用"
 },
 "PHY-BX3-274-A-04": {
  "kind": "fixed",
  "token": "光电效应实验中光电子"
 },
 "PHY-BX3-274-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-274-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.012,
  "token": "1.2\\times 10^{-2}"
 },
 "PHY-BX3-274-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 5,
   "L": 0.1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-274-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 280000000.0
  },
  "expect": 1.0714285714285714,
  "token": "1.071"
 },
 "PHY-BX3-274-B-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 1,
   "L": 0.1
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-274-B-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.5,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.30000000000000004,
  "token": "3\\times 10^{-1}"
 },
 "PHY-BX3-274-B-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.05,
   "cos": 0.5
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-274-B-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-274-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 0.8660254037844386
  },
  "expect": 0.03464101615137755,
  "token": "3.46\\times 10^{-2}"
 },
 "PHY-BX3-274-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2.0,
   "I": 2,
   "L": 0.5
  },
  "expect": 2,
  "token": "2"
 },
 "PHY-BX3-274-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 2,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-274-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.30000000000000004,
   "I": 1,
   "L": 0.1
  },
  "expect": 3,
  "token": "3"
 },
 "PHY-BX3-274-C-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 5,
   "L": 0.1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-274-C-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 300000000000000.0
  },
  "expect": 1.989e-19,
  "token": "1.99\\times 10^{-19}"
 },
 "PHY-BX3-274-C-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 650000000.0
  },
  "expect": 0.46153846153846156,
  "token": "0.462"
 },
 "PHY-BX3-274-C-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-274-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 120000000000000.0
  },
  "expect": 7.956e-20,
  "token": "7.96\\times 10^{-20}"
 },
 "PHY-BX3-274-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 1600000000.0
  },
  "expect": 0.1875,
  "token": "0.188"
 },
 "PHY-BX3-274-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 2500000000000000.0
  },
  "expect": 1.6575e-18,
  "token": "1.66\\times 10^{-18}"
 },
 "PHY-BX3-274-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.6,
   "cos": 1
  },
  "expect": 3.5999999999999996,
  "token": "3.6\\times 10^{0}"
 },
 "PHY-BX3-275-A-01": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 1,
   "I": 2,
   "L": 0.1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-275-A-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1.2,
   "S": 0.25,
   "cos": 1
  },
  "expect": 0.3,
  "token": "3\\times 10^{-1}"
 },
 "PHY-BX3-275-A-03": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 1,
   "S": 0.1,
   "cos": 0.5
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-275-A-04": {
  "kind": "fixed",
  "token": "磁场对放入其中的通电"
 },
 "PHY-BX3-275-A-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.02,
   "cos": 1
  },
  "expect": 0.004,
  "token": "4\\times 10^{-3}"
 },
 "PHY-BX3-275-A-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 10,
   "L": 0.5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-275-A-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.15,
   "S": 0.05,
   "cos": 1
  },
  "expect": 0.0075,
  "token": "7.5\\times 10^{-3}"
 },
 "PHY-BX3-275-A-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 1,
   "I": 10,
   "L": 0.1
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-275-B-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 2,
   "L": 0.1
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-275-B-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 650000000000000.0
  },
  "expect": 4.3095e-19,
  "token": "4.31\\times 10^{-19}"
 },
 "PHY-BX3-275-B-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 850000000.0
  },
  "expect": 0.35294117647058826,
  "token": "0.353"
 },
 "PHY-BX3-275-B-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-275-B-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 250000000000000.0
  },
  "expect": 1.6575e-19,
  "token": "1.66\\times 10^{-19}"
 },
 "PHY-BX3-275-B-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 5000000000.0
  },
  "expect": 0.06,
  "token": "0.06"
 },
 "PHY-BX3-275-B-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 1500000000000000.0
  },
  "expect": 9.945e-19,
  "token": "9.95\\times 10^{-19}"
 },
 "PHY-BX3-275-B-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 6,
   "S": 0.12,
   "cos": 1
  },
  "expect": 0.72,
  "token": "7.2\\times 10^{-1}"
 },
 "PHY-BX3-275-C-01": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-275-C-02": {
  "kind": "fixed",
  "token": "磁通量变化可由磁感应强度"
 },
 "PHY-BX3-275-C-03": {
  "kind": "fixed",
  "token": "穿过闭合回路的磁通量发生"
 },
 "PHY-BX3-275-C-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-275-C-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 8,
   "I": 2,
   "L": 0.5
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-275-C-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.3,
   "S": 0.04,
   "cos": 1
  },
  "expect": 0.012,
  "token": "1.2\\times 10^{-2}"
 },
 "PHY-BX3-275-C-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 5,
   "L": 0.5
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-275-C-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 3000000000.0
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-276-A-01": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 5,
   "L": 0.1
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-276-A-02": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 350000000000000.0
  },
  "expect": 2.3205e-19,
  "token": "2.32\\times 10^{-19}"
 },
 "PHY-BX3-276-A-03": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 10000000000.0
  },
  "expect": 0.03,
  "token": "0.03"
 },
 "PHY-BX3-276-A-04": {
  "kind": "fixed",
  "token": "磁通量 $\\Phi="
 },
 "PHY-BX3-276-A-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 380000000000000.0
  },
  "expect": 2.5194e-19,
  "token": "2.52\\times 10^{-19}"
 },
 "PHY-BX3-276-A-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 130000000.0
  },
  "expect": 2.3076923076923075,
  "token": "2.308"
 },
 "PHY-BX3-276-A-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 240000000000000.0
  },
  "expect": 1.5912e-19,
  "token": "1.59\\times 10^{-19}"
 },
 "PHY-BX3-276-A-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 1,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-276-B-01": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-276-B-02": {
  "kind": "fixed",
  "token": "磁通量变化可由磁感应强度"
 },
 "PHY-BX3-276-B-03": {
  "kind": "fixed",
  "token": "穿过闭合回路的磁通量发生"
 },
 "PHY-BX3-276-B-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-276-B-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 8,
   "I": 10,
   "L": 0.5
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-276-B-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 1,
   "cos": 1
  },
  "expect": 0.2,
  "token": "2\\times 10^{-1}"
 },
 "PHY-BX3-276-B-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 2,
   "I": 2,
   "L": 0.5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-276-B-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 800000000.0
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-276-C-01": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-276-C-02": {
  "kind": "fixed",
  "token": "黑体辐射的实验规律无法用"
 },
 "PHY-BX3-276-C-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.5,
   "I": 10,
   "L": 0.2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-276-C-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-276-C-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.1,
   "cos": 1
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-276-C-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2.4000000000000004,
   "I": 10,
   "L": 0.2
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-276-C-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.4,
   "S": 0.06,
   "cos": 1
  },
  "expect": 0.024,
  "token": "2.4\\times 10^{-2}"
 },
 "PHY-BX3-276-C-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 2,
   "L": 1
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-277-A-01": {
  "kind": "fixed",
  "token": "磁感应强度是矢量，方向与"
 },
 "PHY-BX3-277-A-02": {
  "kind": "fixed",
  "token": "磁通量变化可由磁感应强度"
 },
 "PHY-BX3-277-A-03": {
  "kind": "fixed",
  "token": "穿过闭合回路的磁通量发生"
 },
 "PHY-BX3-277-A-04": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波"
 },
 "PHY-BX3-277-A-05": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.4,
   "I": 1,
   "L": 1
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-277-A-06": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 4,
   "S": 0.8,
   "cos": 1
  },
  "expect": 3.2,
  "token": "3.2\\times 10^{0}"
 },
 "PHY-BX3-277-A-07": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.05,
   "I": 5,
   "L": 0.2
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-277-A-08": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 550000000.0
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-277-B-01": {
  "kind": "fixed",
  "token": "麦克斯韦预言了电磁波，赫"
 },
 "PHY-BX3-277-B-02": {
  "kind": "fixed",
  "token": "黑体辐射的实验规律无法用"
 },
 "PHY-BX3-277-B-03": {
  "kind": "formula",
  "formula": "amp_force",
  "params": {
   "B": 0.2,
   "I": 2,
   "L": 0.2
  },
  "expect": 0.08000000000000002,
  "token": "0.08"
 },
 "PHY-BX3-277-B-04": {
  "kind": "fixed",
  "token": "光子的能量 $E=h"
 },
 "PHY-BX3-277-B-05": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.02,
   "cos": 0.8660254037844386
  },
  "expect": 0.008660254037844387,
  "token": "8.66\\times 10^{-3}"
 },
 "PHY-BX3-277-B-06": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.5,
   "I": 1,
   "L": 1
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-277-B-07": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.2,
   "S": 0.2,
   "cos": 1
  },
  "expect": 0.04000000000000001,
  "token": "4\\times 10^{-2}"
 },
 "PHY-BX3-277-B-08": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 2,
   "I": 1,
   "L": 0.1
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-277-C-01": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.4,
   "S": 0.6,
   "cos": 1
  },
  "expect": 0.24,
  "token": "2.4\\times 10^{-1}"
 },
 "PHY-BX3-277-C-02": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 0.5,
   "S": 0.2,
   "cos": 0.5
  },
  "expect": 0.05,
  "token": "5\\times 10^{-2}"
 },
 "PHY-BX3-277-C-03": {
  "kind": "formula",
  "formula": "b_def",
  "params": {
   "F": 0.2,
   "I": 1,
   "L": 1
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-277-C-04": {
  "kind": "fixed",
  "token": "地磁场 N 极在地理"
 },
 "PHY-BX3-277-C-05": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 2500000000000000.0
  },
  "expect": 1.6575e-18,
  "token": "1.66\\times 10^{-18}"
 },
 "PHY-BX3-277-C-06": {
  "kind": "formula",
  "formula": "wave_lambda",
  "params": {
   "f": 220000000.00000003
  },
  "expect": 1.3636363636363635,
  "token": "1.364"
 },
 "PHY-BX3-277-C-07": {
  "kind": "formula",
  "formula": "photon_e",
  "params": {
   "nu": 279999999999999.97
  },
  "expect": 1.8563999999999997e-19,
  "token": "1.86\\times 10^{-19}"
 },
 "PHY-BX3-277-C-08": {
  "kind": "formula",
  "formula": "flux",
  "params": {
   "B": 3,
   "S": 0.25,
   "cos": 1
  },
  "expect": 0.75,
  "token": "7.5\\times 10^{-1}"
 }
}
EXPECT_TOTAL = 936
EXPECT_SETS = 117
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
