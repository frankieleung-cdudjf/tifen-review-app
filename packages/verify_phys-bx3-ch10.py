#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""物理必修三向量题库·第十章 静电场中的能量 独立校验
不依赖生成器：从包文件读题，用独立公式从题干数字重新推导答案并比对。
检查：总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案/
与 119 道旧向量题库题干不重复/包内题干不重复。
用法：python3 verify_phys-bx3-ch10.py
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "phys-bx3-ch10.json")
CHECKS = {
 "PHY-BX3-053-A-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-053-A-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 50
  },
  "expect": -0.00015000000000000001,
  "token": "-1.5\\times 10^{-4}"
 },
 "PHY-BX3-053-A-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.05
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-053-A-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-053-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 200
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-053-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.02
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-053-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-053-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 40
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-053-B-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.05
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-053-B-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 20
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-053-B-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.004
  },
  "expect": 1.10625e-11,
  "token": "11.062"
 },
 "PHY-BX3-053-B-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-053-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-053-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-053-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-053-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-053-C-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 50,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-053-C-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0004,
  "token": "0.4"
 },
 "PHY-BX3-053-C-03": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-053-C-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-053-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-053-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 3.9999999999999996e-10,
  "token": "4\\times 10^{-10}"
 },
 "PHY-BX3-053-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0012000000000000001,
  "token": "1.2"
 },
 "PHY-BX3-053-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-054-A-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.05
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-054-A-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "20"
 },
 "PHY-BX3-054-A-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-054-A-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-054-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 5
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-054-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-054-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-054-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-054-B-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 200,
   "m": 0.005
  },
  "expect": 0.565685424949238,
  "token": "0.566"
 },
 "PHY-BX3-054-B-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-054-B-03": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-054-B-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-054-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-054-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 1.9999999999999998e-10,
  "token": "2\\times 10^{-10}"
 },
 "PHY-BX3-054-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0007999999999999999,
  "token": "0.8"
 },
 "PHY-BX3-054-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-054-C-01": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-054-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-054-C-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 200
  },
  "expect": 0.0006000000000000001,
  "token": "6\\times 10^{-4}"
 },
 "PHY-BX3-054-C-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-054-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 25
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-054-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.02
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-054-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-054-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-055-A-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-055-A-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-055-A-03": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-055-A-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-055-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-055-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-055-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.002,
  "token": "2"
 },
 "PHY-BX3-055-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-055-B-01": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-055-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-055-B-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 200
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-055-B-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-055-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 25
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-055-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-055-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-055-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-055-C-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 3e-06,
   "phi": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-055-C-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.05
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-055-C-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.1
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-055-C-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-055-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-055-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-055-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-055-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-056-A-01": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-056-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-056-A-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 200
  },
  "expect": 0.00030000000000000003,
  "token": "3\\times 10^{-4}"
 },
 "PHY-BX3-056-A-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-056-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 20
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-056-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.1
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-056-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-056-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-056-B-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -2e-06,
   "phi": 25
  },
  "expect": -4.9999999999999996e-05,
  "token": "-5\\times 10^{-5}"
 },
 "PHY-BX3-056-B-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.02
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-056-B-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.05
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-056-B-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-056-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-056-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.005
  },
  "expect": 0.19999999999999998,
  "token": "0.2"
 },
 "PHY-BX3-056-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-056-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-056-C-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 25
  },
  "expect": 4e-07,
  "token": "0.4"
 },
 "PHY-BX3-056-C-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.004
  },
  "expect": 1.10625e-11,
  "token": "11.062"
 },
 "PHY-BX3-056-C-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 200,
   "m": 0.004
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-056-C-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-056-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-056-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 7.999999999999999e-09,
  "token": "8\\times 10^{-9}"
 },
 "PHY-BX3-056-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0024000000000000002,
  "token": "2.4"
 },
 "PHY-BX3-056-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-057-A-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "phi": 25
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-057-A-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.1
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-057-A-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.1
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-057-A-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-057-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 100
  },
  "expect": 0.0024999999999999996,
  "token": "2.5\\times 10^{-3}"
 },
 "PHY-BX3-057-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-057-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-057-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-057-B-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 10
  },
  "expect": 4e-06,
  "token": "4"
 },
 "PHY-BX3-057-B-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.002
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-057-B-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 50,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-057-B-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-057-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-057-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-057-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0024999999999999996,
  "token": "2.5"
 },
 "PHY-BX3-057-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-057-C-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-057-C-02": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-057-C-03": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-057-C-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-057-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 100
  },
  "expect": 0.00030000000000000003,
  "token": "3\\times 10^{-4}"
 },
 "PHY-BX3-057-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.2
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-057-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-057-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-058-A-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 10
  },
  "expect": 9.999999999999999e-06,
  "token": "10"
 },
 "PHY-BX3-058-A-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.002
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-058-A-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-058-A-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-058-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-058-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-058-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0015,
  "token": "1.5"
 },
 "PHY-BX3-058-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-058-B-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-058-B-02": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-058-B-03": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-058-B-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-058-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 50
  },
  "expect": 7.500000000000001e-05,
  "token": "7.5\\times 10^{-5}"
 },
 "PHY-BX3-058-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.05
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-058-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-058-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 10
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-058-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-058-C-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-058-C-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 5
  },
  "expect": -1.5e-05,
  "token": "-1.5\\times 10^{-5}"
 },
 "PHY-BX3-058-C-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-058-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 100
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-058-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 200,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-058-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-058-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-059-A-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-059-A-02": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-059-A-03": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-059-A-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-059-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 20
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-059-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.05
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-059-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-059-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 50
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-059-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-059-B-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-059-B-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-059-B-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-059-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 10
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-059-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 100,
   "m": 0.004
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-059-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-059-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-059-C-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.1
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-059-C-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.02
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-059-C-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 2.4999999999999998e-05,
   "U": 5
  },
  "expect": 4.9999999999999996e-06,
  "token": "5"
 },
 "PHY-BX3-059-C-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-059-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-059-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-059-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0015,
  "token": "1.5"
 },
 "PHY-BX3-059-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-060-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-060-A-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 8e-06,
   "U": 25
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-060-A-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-060-A-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-060-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 20
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-060-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.005
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-060-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-060-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-060-B-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.05
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-060-B-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.01
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-060-B-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 25
  },
  "expect": 4e-07,
  "token": "0.4"
 },
 "PHY-BX3-060-B-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-060-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-060-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 2.5e-09,
  "token": "2.5\\times 10^{-9}"
 },
 "PHY-BX3-060-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0006249999999999999,
  "token": "0.625"
 },
 "PHY-BX3-060-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-060-C-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.002
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-060-C-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 200,
   "m": 0.001
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-060-C-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-060-C-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-060-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-060-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.2
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-060-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-060-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 40
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-061-A-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.1
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-061-A-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.1
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-061-A-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 20
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-061-A-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-061-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-061-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-061-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0012499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-061-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-061-B-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.001
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-061-B-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.004
  },
  "expect": 0.22360679774997896,
  "token": "0.224"
 },
 "PHY-BX3-061-B-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-061-B-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-061-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 25
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-061-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.1
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-061-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 1000,
   "m": 0.002
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-061-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 100
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-061-C-01": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-061-C-02": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-061-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-061-C-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-061-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-061-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.002
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-061-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-061-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 7.999999999999999e-09,
  "token": "8\\times 10^{-9}"
 },
 "PHY-BX3-062-A-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.0005
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-062-A-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 50,
   "m": 0.002
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-062-A-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-062-A-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-062-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 200
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-062-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.05
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-062-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-062-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 10
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-062-B-01": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-062-B-02": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-062-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-062-B-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-062-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-062-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 200,
   "m": 0.005
  },
  "expect": 0.565685424949238,
  "token": "0.566"
 },
 "PHY-BX3-062-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-062-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-062-C-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 100
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-062-C-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 5
  },
  "expect": -1.5e-05,
  "token": "-1.5\\times 10^{-5}"
 },
 "PHY-BX3-062-C-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.1
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-062-C-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-062-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-062-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-062-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.1,
   "S": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00075,
  "token": "0.75"
 },
 "PHY-BX3-062-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-063-A-01": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-063-A-02": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-063-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-063-A-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-063-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-063-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-063-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-063-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-063-B-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 100
  },
  "expect": 0.00030000000000000003,
  "token": "3\\times 10^{-4}"
 },
 "PHY-BX3-063-B-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 2e-06,
   "phi": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-063-B-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.02
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-063-B-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-063-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-063-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-063-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-063-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-063-C-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.02
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-063-C-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 50
  },
  "expect": 8e-07,
  "token": "0.8"
 },
 "PHY-BX3-063-C-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.0005
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-063-C-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-063-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 25
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-063-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.2
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-063-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-063-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-064-A-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 10
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-064-A-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 10
  },
  "expect": -3e-05,
  "token": "-3\\times 10^{-5}"
 },
 "PHY-BX3-064-A-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.02
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-064-A-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-064-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-064-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-064-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.004,
  "token": "4"
 },
 "PHY-BX3-064-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-064-B-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.05
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-064-B-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 10
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-064-B-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-064-B-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-064-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 50
  },
  "expect": 7.500000000000001e-05,
  "token": "7.5\\times 10^{-5}"
 },
 "PHY-BX3-064-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.04
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-064-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-064-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 100
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-064-C-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 200,
   "m": 0.004
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-064-C-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-064-C-03": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-064-C-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-064-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 5
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-064-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-064-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-064-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-065-A-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.02
  },
  "expect": 5000.0,
  "token": "5000"
 },
 "PHY-BX3-065-A-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 50
  },
  "expect": 4e-07,
  "token": "0.4"
 },
 "PHY-BX3-065-A-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.004
  },
  "expect": 1.10625e-11,
  "token": "11.062"
 },
 "PHY-BX3-065-A-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-065-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 200
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-065-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.04
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-065-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-065-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-065-B-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-065-B-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-065-B-03": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-065-B-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-065-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 25
  },
  "expect": 0.0006249999999999999,
  "token": "6.25\\times 10^{-4}"
 },
 "PHY-BX3-065-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 100,
   "m": 0.001
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-065-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-065-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-065-C-01": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-065-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-065-C-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 20
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-065-C-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-065-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-065-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 7.999999999999999e-10,
  "token": "8\\times 10^{-10}"
 },
 "PHY-BX3-065-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0012499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-065-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-066-A-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-066-A-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-066-A-03": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-066-A-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-066-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-066-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.004
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-066-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-066-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-066-B-01": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-066-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-066-B-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 20
  },
  "expect": 0.00012,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-066-B-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-066-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-066-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 2.5e-09,
  "token": "2.5\\times 10^{-9}"
 },
 "PHY-BX3-066-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.1,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00030000000000000003,
  "token": "0.3"
 },
 "PHY-BX3-066-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-066-C-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 2e-06,
   "phi": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-066-C-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.2
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-066-C-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.02
  },
  "expect": 2500.0,
  "token": "2500"
 },
 "PHY-BX3-066-C-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-066-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-066-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.04
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-066-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-066-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-067-A-01": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-067-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-067-A-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-067-A-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-067-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-067-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-067-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0006000000000000001,
  "token": "0.6"
 },
 "PHY-BX3-067-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-067-B-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 10
  },
  "expect": -3e-05,
  "token": "-3\\times 10^{-5}"
 },
 "PHY-BX3-067-B-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.1
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-067-B-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.1
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-067-B-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-067-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 50
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-067-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.1
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-067-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 1000,
   "m": 0.001
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-067-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 20
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-067-C-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 4.9999999999999996e-05,
   "U": 20
  },
  "expect": 2.4999999999999998e-06,
  "token": "2.5"
 },
 "PHY-BX3-067-C-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.0005
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-067-C-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.005
  },
  "expect": 0.565685424949238,
  "token": "0.566"
 },
 "PHY-BX3-067-C-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-067-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-067-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.001
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-067-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-067-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-068-A-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 2e-06,
   "phi": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-068-A-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.05
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-068-A-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.01
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-068-A-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-068-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-068-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.02
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-068-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 1000,
   "m": 0.002
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-068-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-068-B-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 50
  },
  "expect": 8e-07,
  "token": "0.8"
 },
 "PHY-BX3-068-B-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.0005
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-068-B-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.005
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-068-B-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-068-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 20
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-068-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 100,
   "m": 0.005
  },
  "expect": 0.39999999999999997,
  "token": "0.4"
 },
 "PHY-BX3-068-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-068-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-068-C-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-068-C-02": {
  "kind": "fixed",
  "token": "电势差是标量，有正负之分"
 },
 "PHY-BX3-068-C-03": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-068-C-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-068-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-068-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-068-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.002,
  "token": "2"
 },
 "PHY-BX3-068-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-069-A-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 2.4999999999999998e-05,
   "U": 10
  },
  "expect": 2.4999999999999998e-06,
  "token": "2.5"
 },
 "PHY-BX3-069-A-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.0005
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-069-A-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-069-A-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-069-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-069-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-069-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-069-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-069-B-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-069-B-02": {
  "kind": "fixed",
  "token": "电势差是标量，有正负之分"
 },
 "PHY-BX3-069-B-03": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-069-B-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-069-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-069-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 7.999999999999999e-10,
  "token": "8\\times 10^{-10}"
 },
 "PHY-BX3-069-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0006249999999999999,
  "token": "0.625"
 },
 "PHY-BX3-069-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-069-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-069-C-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-069-C-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -2e-06,
   "phi": 10
  },
  "expect": -1.9999999999999998e-05,
  "token": "-2\\times 10^{-5}"
 },
 "PHY-BX3-069-C-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-069-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-069-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.1
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-069-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-069-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-070-A-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0008,
  "token": "0.8"
 },
 "PHY-BX3-070-A-02": {
  "kind": "fixed",
  "token": "电势差是标量，有正负之分"
 },
 "PHY-BX3-070-A-03": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-070-A-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-070-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-070-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 1.5999999999999999e-09,
  "token": "1.6\\times 10^{-9}"
 },
 "PHY-BX3-070-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.1,
   "S": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00030000000000000003,
  "token": "0.3"
 },
 "PHY-BX3-070-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-070-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-070-B-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-070-B-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -2e-06,
   "phi": 50
  },
  "expect": -9.999999999999999e-05,
  "token": "-1\\times 10^{-4}"
 },
 "PHY-BX3-070-B-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-070-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-070-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.02
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-070-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-070-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-070-C-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.02
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-070-C-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.02
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-070-C-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 5
  },
  "expect": 8e-06,
  "token": "8"
 },
 "PHY-BX3-070-C-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-070-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 100
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-070-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.005
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-070-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-070-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-071-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-071-A-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 8e-06,
   "U": 25
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-071-A-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 1e-06,
   "phi": 25
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-071-A-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-071-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 100
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-071-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.05
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-071-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 1000,
   "m": 0.001
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-071-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 100
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-071-B-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.05
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-071-B-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.01
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-071-B-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 4.9999999999999996e-05,
   "U": 25
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-071-B-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-071-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-071-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.005
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-071-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-071-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-071-C-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.004
  },
  "expect": 1.10625e-11,
  "token": "11.062"
 },
 "PHY-BX3-071-C-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.004
  },
  "expect": 0.22360679774997896,
  "token": "0.224"
 },
 "PHY-BX3-071-C-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-071-C-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-071-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-071-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-071-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00039999999999999996,
  "token": "0.4"
 },
 "PHY-BX3-071-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-072-A-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.04
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-072-A-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.05
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-072-A-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 2.4999999999999998e-05,
   "U": 25
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-072-A-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-072-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 100
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-072-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 50,
   "m": 0.005
  },
  "expect": 0.1414213562373095,
  "token": "0.141"
 },
 "PHY-BX3-072-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-072-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-072-B-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-072-B-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.005
  },
  "expect": 0.7999999999999999,
  "token": "0.8"
 },
 "PHY-BX3-072-B-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-072-B-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-072-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-072-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 7.999999999999999e-10,
  "token": "8\\times 10^{-10}"
 },
 "PHY-BX3-072-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0006000000000000001,
  "token": "0.6"
 },
 "PHY-BX3-072-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-072-C-01": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-072-C-02": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-072-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-072-C-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-072-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 200
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-072-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.1
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-072-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-072-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-073-A-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.001
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-073-A-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 50,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-073-A-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-073-A-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-073-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-073-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-073-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.1,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-073-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-073-B-01": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-073-B-02": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-073-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-073-B-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-073-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-073-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.2
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-073-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 1000,
   "m": 0.001
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-073-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-073-C-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 8e-06,
   "U": 20
  },
  "expect": 0.00015999999999999999,
  "token": "1.6\\times 10^{-4}"
 },
 "PHY-BX3-073-C-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -2e-06,
   "phi": 10
  },
  "expect": -1.9999999999999998e-05,
  "token": "-2\\times 10^{-5}"
 },
 "PHY-BX3-073-C-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.1
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-073-C-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-073-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-073-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 50,
   "m": 0.004
  },
  "expect": 0.15811388300841897,
  "token": "0.158"
 },
 "PHY-BX3-073-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-073-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-074-A-01": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-074-A-02": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-074-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 5
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-074-A-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-074-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 100
  },
  "expect": 0.00030000000000000003,
  "token": "3\\times 10^{-4}"
 },
 "PHY-BX3-074-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.02
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-074-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-074-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 100
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-074-B-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 10
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-074-B-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 1e-06,
   "phi": 25
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-074-B-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.1
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-074-B-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-074-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 50
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-074-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-074-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-074-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-074-C-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.05
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-074-C-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 10
  },
  "expect": 4e-06,
  "token": "4"
 },
 "PHY-BX3-074-C-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.001
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-074-C-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-074-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-074-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 2.5e-09,
  "token": "2.5\\times 10^{-9}"
 },
 "PHY-BX3-074-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.002,
  "token": "2"
 },
 "PHY-BX3-074-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-075-A-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 200
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-075-A-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-075-A-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.2
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-075-A-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-075-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-075-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-075-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-075-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-075-B-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.1
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-075-B-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 50
  },
  "expect": 2e-07,
  "token": "0.2"
 },
 "PHY-BX3-075-B-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.0005
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-075-B-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-075-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-075-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-075-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-075-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-075-C-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-075-C-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.004,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-075-C-03": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-075-C-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-075-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 100
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-075-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.02
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-075-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-075-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-076-A-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.01
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-076-A-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 4.9999999999999996e-05,
   "U": 20
  },
  "expect": 2.4999999999999998e-06,
  "token": "2.5"
 },
 "PHY-BX3-076-A-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.004
  },
  "expect": 1.10625e-11,
  "token": "11.062"
 },
 "PHY-BX3-076-A-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-076-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.004000000000000001,
  "token": "4"
 },
 "PHY-BX3-076-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-076-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.1,
   "S": 0.1,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.000375,
  "token": "0.375"
 },
 "PHY-BX3-076-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-076-B-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 200,
   "m": 0.005
  },
  "expect": 0.39999999999999997,
  "token": "0.4"
 },
 "PHY-BX3-076-B-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-076-B-03": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-076-B-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-076-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 10
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-076-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.02
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-076-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 1000,
   "m": 0.001
  },
  "expect": 2.8284271247461903,
  "token": "2.828"
 },
 "PHY-BX3-076-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 100
  },
  "expect": 0.002,
  "token": "2\\times 10^{-3}"
 },
 "PHY-BX3-076-C-01": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-076-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-076-C-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-076-C-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-076-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-076-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-076-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-076-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-077-A-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 50,
   "m": 0.004
  },
  "expect": 0.22360679774997896,
  "token": "0.224"
 },
 "PHY-BX3-077-A-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-077-A-03": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-077-A-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-077-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-077-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.2
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-077-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-077-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-077-B-01": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-077-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-077-B-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 8e-06,
   "U": 100
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-077-B-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-077-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-077-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-077-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-077-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-077-C-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 20
  },
  "expect": -6e-05,
  "token": "-6\\times 10^{-5}"
 },
 "PHY-BX3-077-C-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.04
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-077-C-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.05
  },
  "expect": 800.0,
  "token": "800"
 },
 "PHY-BX3-077-C-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-077-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-077-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-077-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0012000000000000001,
  "token": "1.2"
 },
 "PHY-BX3-077-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-078-A-01": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-078-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-078-A-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 200
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-078-A-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-078-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-078-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.005
  },
  "expect": 0.565685424949238,
  "token": "0.566"
 },
 "PHY-BX3-078-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-078-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-078-B-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-078-B-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.05
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-078-B-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.02
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-078-B-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-078-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-078-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-078-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0012499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-078-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-078-C-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 20
  },
  "expect": 4.9999999999999996e-06,
  "token": "5"
 },
 "PHY-BX3-078-C-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.002
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-078-C-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-078-C-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-078-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 20
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-078-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-078-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-078-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 40
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-079-A-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "phi": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-079-A-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.05
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-079-A-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.05
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-079-A-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-079-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-079-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-079-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.004999999999999999,
  "token": "5"
 },
 "PHY-BX3-079-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 30
  },
  "expect": 9e-05,
  "token": "9\\times 10^{-5}"
 },
 "PHY-BX3-079-B-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 25
  },
  "expect": 4e-07,
  "token": "0.4"
 },
 "PHY-BX3-079-B-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.004
  },
  "expect": 1.10625e-11,
  "token": "11.062"
 },
 "PHY-BX3-079-B-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-079-B-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-079-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 25
  },
  "expect": 7.500000000000001e-05,
  "token": "7.5\\times 10^{-5}"
 },
 "PHY-BX3-079-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.04
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-079-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-079-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-079-C-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-079-C-02": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-079-C-03": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-079-C-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-079-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-079-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.005
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-079-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-079-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-080-A-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 25
  },
  "expect": 4e-06,
  "token": "4"
 },
 "PHY-BX3-080-A-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.004
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-080-A-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-080-A-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-080-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-080-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.02
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-080-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 1000,
   "m": 0.001
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-080-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-080-B-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0004,
  "token": "0.4"
 },
 "PHY-BX3-080-B-02": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-080-B-03": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-080-B-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-080-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 20
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-080-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.001
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-080-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-080-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-080-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-080-C-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 8e-06,
   "U": 100
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-080-C-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 2e-06,
   "phi": 25
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-080-C-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-080-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-080-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-080-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0015,
  "token": "1.5"
 },
 "PHY-BX3-080-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-081-A-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-081-A-02": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-081-A-03": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-081-A-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-081-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 50
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-081-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-081-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-081-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-081-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-081-B-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 200
  },
  "expect": 0.0006000000000000001,
  "token": "6\\times 10^{-4}"
 },
 "PHY-BX3-081-B-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -2e-06,
   "phi": 20
  },
  "expect": -3.9999999999999996e-05,
  "token": "-4\\times 10^{-5}"
 },
 "PHY-BX3-081-B-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-081-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-081-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-081-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0012499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-081-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-081-C-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.1
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-081-C-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.1
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-081-C-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 25
  },
  "expect": 4e-06,
  "token": "4"
 },
 "PHY-BX3-081-C-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-081-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 25
  },
  "expect": 7.500000000000001e-05,
  "token": "7.5\\times 10^{-5}"
 },
 "PHY-BX3-081-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.1
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-081-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-081-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-082-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-082-A-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 100
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-082-A-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 3e-06,
   "phi": 25
  },
  "expect": 7.500000000000001e-05,
  "token": "7.5\\times 10^{-5}"
 },
 "PHY-BX3-082-A-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-082-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-082-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 3.9999999999999996e-10,
  "token": "4\\times 10^{-10}"
 },
 "PHY-BX3-082-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0024000000000000002,
  "token": "2.4"
 },
 "PHY-BX3-082-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-082-B-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.05
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-082-B-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.01
  },
  "expect": 10000.0,
  "token": "1\\times 10^{4}"
 },
 "PHY-BX3-082-B-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 25
  },
  "expect": 1.6e-06,
  "token": "1.6"
 },
 "PHY-BX3-082-B-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-082-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-082-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.05
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-082-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-082-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-082-C-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.004
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-082-C-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-082-C-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-082-C-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-082-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-082-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.004
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-082-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-082-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-083-A-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.05
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-083-A-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.02
  },
  "expect": 2500.0,
  "token": "2500"
 },
 "PHY-BX3-083-A-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 50
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-083-A-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-083-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 25
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-083-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.25
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-083-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 1000,
   "m": 0.001
  },
  "expect": 2.8284271247461903,
  "token": "2.828"
 },
 "PHY-BX3-083-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 50
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-083-B-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-083-B-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 50,
   "m": 0.004
  },
  "expect": 0.15811388300841897,
  "token": "0.158"
 },
 "PHY-BX3-083-B-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-083-B-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-083-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-083-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-083-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-083-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-083-C-01": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-083-C-02": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-083-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 5
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-083-C-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-083-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-083-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-083-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.1,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.001,
  "token": "1"
 },
 "PHY-BX3-083-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-084-A-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.002
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-084-A-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 50,
   "m": 0.001
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-084-A-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-084-A-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-084-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-084-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-084-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-084-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 2.4999999999999996e-10,
  "token": "2.5\\times 10^{-10}"
 },
 "PHY-BX3-084-B-01": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-084-B-02": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-084-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-084-B-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-084-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-084-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 7.999999999999999e-10,
  "token": "8\\times 10^{-10}"
 },
 "PHY-BX3-084-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0015,
  "token": "1.5"
 },
 "PHY-BX3-084-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-084-C-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 8e-06,
   "U": 100
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-084-C-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -2e-06,
   "phi": 5
  },
  "expect": -9.999999999999999e-06,
  "token": "-1\\times 10^{-5}"
 },
 "PHY-BX3-084-C-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.04
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-084-C-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-084-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 25
  },
  "expect": 6.25e-05,
  "token": "6.25\\times 10^{-5}"
 },
 "PHY-BX3-084-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.2
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-084-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-084-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-085-A-01": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-085-A-02": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-085-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-085-A-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-085-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-085-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-085-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.003,
  "token": "3"
 },
 "PHY-BX3-085-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-085-B-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 100
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-085-B-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -4e-06,
   "phi": 20
  },
  "expect": -7.999999999999999e-05,
  "token": "-8\\times 10^{-5}"
 },
 "PHY-BX3-085-B-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-085-B-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-085-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 25
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-085-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.02
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-085-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-085-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 40
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-085-C-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.02
  },
  "expect": 5000.0,
  "token": "5000"
 },
 "PHY-BX3-085-C-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 5
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-085-C-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.004
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-085-C-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-085-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 50
  },
  "expect": 0.0012499999999999998,
  "token": "1.25\\times 10^{-3}"
 },
 "PHY-BX3-085-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.005
  },
  "expect": 0.565685424949238,
  "token": "0.566"
 },
 "PHY-BX3-085-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-085-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-086-A-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-086-A-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 2e-06,
   "phi": 50
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-086-A-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.05
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-086-A-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-086-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 200
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-086-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.02
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-086-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-086-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-086-B-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.01
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-086-B-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 20
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-086-B-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.001
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-086-B-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-086-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 50
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-086-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 200,
   "m": 0.004
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-086-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-086-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-086-C-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 100,
   "m": 0.005
  },
  "expect": 0.39999999999999997,
  "token": "0.4"
 },
 "PHY-BX3-086-C-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-086-C-03": {
  "kind": "fixed",
  "token": "电势差是标量，有正负之分"
 },
 "PHY-BX3-086-C-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-086-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-086-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1e-08,
  "token": "1\\times 10^{-8}"
 },
 "PHY-BX3-086-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0006249999999999999,
  "token": "0.625"
 },
 "PHY-BX3-086-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-087-A-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.1
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-087-A-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "20"
 },
 "PHY-BX3-087-A-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-087-A-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-087-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-087-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-087-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-087-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-087-B-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.001
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-087-B-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-087-B-03": {
  "kind": "fixed",
  "token": "电势差是标量，有正负之分"
 },
 "PHY-BX3-087-B-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-087-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-087-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 1.25e-09,
  "token": "1.25\\times 10^{-9}"
 },
 "PHY-BX3-087-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.003,
  "token": "3"
 },
 "PHY-BX3-087-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-087-C-01": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-087-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-087-C-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 25
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-087-C-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-087-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 10
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-087-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.25
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-087-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-087-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 100
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-088-A-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 200,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-088-A-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-088-A-03": {
  "kind": "fixed",
  "token": "电势差是标量，有正负之分"
 },
 "PHY-BX3-088-A-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-088-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-088-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-088-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0015,
  "token": "1.5"
 },
 "PHY-BX3-088-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 30
  },
  "expect": 9e-05,
  "token": "9\\times 10^{-5}"
 },
 "PHY-BX3-088-B-01": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-088-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-088-B-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 100
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-088-B-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-088-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 100
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-088-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.1
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-088-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 1000,
   "m": 0.004
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-088-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 40
  },
  "expect": 0.00015999999999999999,
  "token": "1.6\\times 10^{-4}"
 },
 "PHY-BX3-088-C-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -4e-06,
   "phi": 25
  },
  "expect": -9.999999999999999e-05,
  "token": "-1\\times 10^{-4}"
 },
 "PHY-BX3-088-C-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-088-C-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.02
  },
  "expect": 5000.0,
  "token": "5000"
 },
 "PHY-BX3-088-C-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-088-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-088-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-088-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-088-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-089-A-01": {
  "kind": "fixed",
  "token": "电容减小，两极板间电压增"
 },
 "PHY-BX3-089-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-089-A-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 200
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-089-A-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-089-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 10
  },
  "expect": 1.5e-05,
  "token": "1.5\\times 10^{-5}"
 },
 "PHY-BX3-089-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.25
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-089-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-089-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-089-B-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 2e-06,
   "phi": 25
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-089-B-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.04
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-089-B-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.01
  },
  "expect": 10000.0,
  "token": "1\\times 10^{4}"
 },
 "PHY-BX3-089-B-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-089-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 10
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-089-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-089-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-089-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-089-C-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 20
  },
  "expect": 4.9999999999999996e-06,
  "token": "5"
 },
 "PHY-BX3-089-C-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.0005
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-089-C-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-089-C-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-089-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-089-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-089-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.1,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.000375,
  "token": "0.375"
 },
 "PHY-BX3-089-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-090-A-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 25
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-090-A-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.02
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-090-A-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.01
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-090-A-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-090-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 25
  },
  "expect": 0.0006249999999999999,
  "token": "6.25\\times 10^{-4}"
 },
 "PHY-BX3-090-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.005
  },
  "expect": 0.19999999999999998,
  "token": "0.2"
 },
 "PHY-BX3-090-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-090-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-090-B-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "20"
 },
 "PHY-BX3-090-B-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.0005
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-090-B-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-090-B-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-090-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-090-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-090-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0006249999999999999,
  "token": "0.625"
 },
 "PHY-BX3-090-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-090-C-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0008,
  "token": "0.8"
 },
 "PHY-BX3-090-C-02": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-090-C-03": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-090-C-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-090-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 50
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-090-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.2
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-090-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-090-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 10
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-091-A-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 50
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-091-A-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.004
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-091-A-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-091-A-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-091-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-091-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-091-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.1,
   "m": 0.002,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-091-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-091-B-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-091-B-02": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-091-B-03": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-091-B-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-091-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 50
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-091-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.04
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-091-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 1000,
   "m": 0.004
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-091-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-091-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-091-C-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 20
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-091-C-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-091-C-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-091-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-091-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-091-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-091-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-092-A-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-092-A-02": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-092-A-03": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-092-A-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-092-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 100
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-092-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.2
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-092-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-092-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-092-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-092-B-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-092-B-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -4e-06,
   "phi": 25
  },
  "expect": -9.999999999999999e-05,
  "token": "-1\\times 10^{-4}"
 },
 "PHY-BX3-092-B-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-092-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 10
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-092-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.002
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-092-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-092-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-092-C-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.2
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-092-C-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.02
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-092-C-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 4.9999999999999996e-05,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "10"
 },
 "PHY-BX3-092-C-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-092-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-092-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-092-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-092-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 30
  },
  "expect": 9e-05,
  "token": "9\\times 10^{-5}"
 },
 "PHY-BX3-093-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-093-A-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 100
  },
  "expect": 0.0006000000000000001,
  "token": "6\\times 10^{-4}"
 },
 "PHY-BX3-093-A-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 3e-06,
   "phi": 5
  },
  "expect": 1.5e-05,
  "token": "1.5\\times 10^{-5}"
 },
 "PHY-BX3-093-A-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-093-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 10
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-093-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 2.5298221281347035,
  "token": "2.53"
 },
 "PHY-BX3-093-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-093-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-093-B-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.04
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-093-B-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.1
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-093-B-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 25
  },
  "expect": 4e-07,
  "token": "0.4"
 },
 "PHY-BX3-093-B-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-093-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-093-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-093-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-093-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-093-C-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.002
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-093-C-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.001
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-093-C-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-093-C-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-093-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 200
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-093-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.2
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-093-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 1000,
   "m": 0.002
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-093-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-094-A-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.2
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-094-A-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.05
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-094-A-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 50
  },
  "expect": 8e-07,
  "token": "0.8"
 },
 "PHY-BX3-094-A-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-094-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-094-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-094-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.000375,
  "token": "0.375"
 },
 "PHY-BX3-094-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-094-B-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.004
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-094-B-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.001
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-094-B-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-094-B-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-094-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 25
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-094-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.2
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-094-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-094-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-094-C-01": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-094-C-02": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-094-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-094-C-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-094-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 100
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-094-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-094-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-094-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-095-A-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.0005
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-095-A-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 50,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-095-A-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-095-A-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-095-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-095-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.05
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-095-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-095-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-095-B-01": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-095-B-02": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-095-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-095-B-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-095-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 10
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-095-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 100,
   "m": 0.005
  },
  "expect": 0.282842712474619,
  "token": "0.283"
 },
 "PHY-BX3-095-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-095-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 7.999999999999999e-09,
  "token": "8\\times 10^{-9}"
 },
 "PHY-BX3-095-C-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 200
  },
  "expect": 0.0006000000000000001,
  "token": "6\\times 10^{-4}"
 },
 "PHY-BX3-095-C-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -2e-06,
   "phi": 20
  },
  "expect": -3.9999999999999996e-05,
  "token": "-4\\times 10^{-5}"
 },
 "PHY-BX3-095-C-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.02
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-095-C-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-095-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-095-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 7.999999999999999e-10,
  "token": "8\\times 10^{-10}"
 },
 "PHY-BX3-095-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-095-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-096-A-01": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-096-A-02": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-096-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-096-A-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-096-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 10
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-096-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-096-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-096-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-096-B-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 50
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-096-B-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 20
  },
  "expect": -6e-05,
  "token": "-6\\times 10^{-5}"
 },
 "PHY-BX3-096-B-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.02
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-096-B-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-096-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-096-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-096-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.003,
  "token": "3"
 },
 "PHY-BX3-096-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-096-C-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.05
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-096-C-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 25
  },
  "expect": 8e-07,
  "token": "0.8"
 },
 "PHY-BX3-096-C-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.004
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-096-C-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-096-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 200
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-096-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.2
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-096-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 2.5298221281347035,
  "token": "2.53"
 },
 "PHY-BX3-096-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 20
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-097-A-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 50
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-097-A-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-097-A-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.02
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-097-A-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-097-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0004,
  "token": "0.4"
 },
 "PHY-BX3-097-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-097-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0006000000000000001,
  "token": "0.6"
 },
 "PHY-BX3-097-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 30
  },
  "expect": 9e-05,
  "token": "9\\times 10^{-5}"
 },
 "PHY-BX3-097-B-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.05
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-097-B-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 10
  },
  "expect": 4e-06,
  "token": "4"
 },
 "PHY-BX3-097-B-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.004
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-097-B-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-097-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-097-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.05
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-097-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-097-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 100
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-097-C-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-097-C-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0004,
  "token": "0.4"
 },
 "PHY-BX3-097-C-03": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-097-C-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-097-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 100
  },
  "expect": 0.0024999999999999996,
  "token": "2.5\\times 10^{-3}"
 },
 "PHY-BX3-097-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.005
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-097-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-097-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-098-A-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.05
  },
  "expect": 800.0,
  "token": "800"
 },
 "PHY-BX3-098-A-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 2.4999999999999998e-05,
   "U": 25
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-098-A-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.004
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-098-A-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-098-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 200
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-098-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.2
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-098-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-098-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 100
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-098-B-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-098-B-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-098-B-03": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-098-B-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-098-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 5
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-098-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-098-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-098-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-098-C-01": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-098-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 5
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-098-C-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-098-C-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-098-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-098-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 7.999999999999999e-10,
  "token": "8\\times 10^{-10}"
 },
 "PHY-BX3-098-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.008,
  "token": "8"
 },
 "PHY-BX3-098-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-099-A-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 50,
   "m": 0.001
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-099-A-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.004000000000000001,
  "token": "4"
 },
 "PHY-BX3-099-A-03": {
  "kind": "fixed",
  "token": "等势面与电场线处处垂直，"
 },
 "PHY-BX3-099-A-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-099-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 25
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-099-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.005
  },
  "expect": 0.19999999999999998,
  "token": "0.2"
 },
 "PHY-BX3-099-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-099-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-099-B-01": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-099-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-099-B-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 200
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-099-B-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-099-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-099-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-099-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.002,
  "token": "2"
 },
 "PHY-BX3-099-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-099-C-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-099-C-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.02
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-099-C-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.05
  },
  "expect": 800.0,
  "token": "800"
 },
 "PHY-BX3-099-C-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-099-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 20
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-099-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.2
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-099-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-099-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-100-A-01": {
  "kind": "fixed",
  "token": "电容减小，极板带电荷量减"
 },
 "PHY-BX3-100-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-100-A-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 10
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-100-A-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-100-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-100-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-100-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.1,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0024999999999999996,
  "token": "2.5"
 },
 "PHY-BX3-100-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-100-B-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 5
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-100-B-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.1
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-100-B-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.1
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-100-B-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-100-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 50
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-100-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.05
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-100-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-100-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-100-C-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 50
  },
  "expect": 2e-07,
  "token": "0.2"
 },
 "PHY-BX3-100-C-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.004
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-100-C-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 100,
   "m": 0.001
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-100-C-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-100-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 10
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-100-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 50,
   "m": 0.001
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-100-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-100-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 7.999999999999999e-09,
  "token": "8\\times 10^{-9}"
 },
 "PHY-BX3-101-A-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 5
  },
  "expect": -1.5e-05,
  "token": "-1.5\\times 10^{-5}"
 },
 "PHY-BX3-101-A-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.1
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-101-A-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.1
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-101-A-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-101-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-101-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.1
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-101-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 1000,
   "m": 0.004
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-101-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 10
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-101-B-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 5
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-101-B-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-101-B-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 100,
   "m": 0.001
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-101-B-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-101-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 50
  },
  "expect": 0.0012499999999999998,
  "token": "1.25\\times 10^{-3}"
 },
 "PHY-BX3-101-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-101-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-101-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-101-C-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-101-C-02": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-101-C-03": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-101-C-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-101-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-101-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-101-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0012499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-101-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-102-A-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 50
  },
  "expect": 4e-07,
  "token": "0.4"
 },
 "PHY-BX3-102-A-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.0005
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-102-A-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 50,
   "m": 0.004
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-102-A-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-102-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 20
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-102-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 50,
   "m": 0.005
  },
  "expect": 0.1414213562373095,
  "token": "0.141"
 },
 "PHY-BX3-102-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-102-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-102-B-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0008,
  "token": "0.8"
 },
 "PHY-BX3-102-B-02": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-102-B-03": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-102-B-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-102-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-102-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 7.999999999999999e-10,
  "token": "8\\times 10^{-10}"
 },
 "PHY-BX3-102-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.012,
  "token": "12"
 },
 "PHY-BX3-102-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-102-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-102-C-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-102-C-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 3e-06,
   "phi": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-102-C-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-102-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 25
  },
  "expect": 3.7500000000000003e-05,
  "token": "3.75\\times 10^{-5}"
 },
 "PHY-BX3-102-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.25
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-102-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 1000,
   "m": 0.004
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-102-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 40
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-103-A-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-103-A-02": {
  "kind": "fixed",
  "token": "静电力做功与路径无关，只"
 },
 "PHY-BX3-103-A-03": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-103-A-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-103-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-103-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 5e-09,
  "token": "5\\times 10^{-9}"
 },
 "PHY-BX3-103-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0012000000000000001,
  "token": "1.2"
 },
 "PHY-BX3-103-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-103-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-103-B-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 100
  },
  "expect": 9.999999999999999e-05,
  "token": "1\\times 10^{-4}"
 },
 "PHY-BX3-103-B-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4e-06,
   "phi": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-103-B-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-103-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 200
  },
  "expect": 0.0012000000000000001,
  "token": "1.2\\times 10^{-3}"
 },
 "PHY-BX3-103-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.1
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-103-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-103-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 40
  },
  "expect": 0.00015999999999999999,
  "token": "1.6\\times 10^{-4}"
 },
 "PHY-BX3-103-C-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 400,
   "d": 0.05
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-103-C-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 10,
   "d": 0.02
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-103-C-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 25
  },
  "expect": 8e-07,
  "token": "0.8"
 },
 "PHY-BX3-103-C-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-103-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4.9999999999999996e-06,
   "U": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-103-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-103-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-103-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-104-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-104-A-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 10
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-104-A-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 5
  },
  "expect": -1.5e-05,
  "token": "-1.5\\times 10^{-5}"
 },
 "PHY-BX3-104-A-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-104-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-104-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.05
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-104-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-104-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 100
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-104-B-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.1
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-104-B-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.1
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-104-B-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 2.4999999999999998e-05,
   "U": 5
  },
  "expect": 4.9999999999999996e-06,
  "token": "5"
 },
 "PHY-BX3-104-B-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-104-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 20
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-104-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.005
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-104-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-104-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-104-C-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.0005
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-104-C-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-104-C-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-104-C-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-104-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-104-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 1.5999999999999999e-09,
  "token": "1.6\\times 10^{-9}"
 },
 "PHY-BX3-104-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.001,
  "token": "1"
 },
 "PHY-BX3-104-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-105-A-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.02
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-105-A-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 50,
   "d": 0.05
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-105-A-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 10
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-105-A-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-105-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 50
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-105-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 50,
   "m": 0.004
  },
  "expect": 0.22360679774997896,
  "token": "0.224"
 },
 "PHY-BX3-105-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-105-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-105-B-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.001
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-105-B-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-105-B-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-105-B-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-105-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-105-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1e-08,
  "token": "1\\times 10^{-8}"
 },
 "PHY-BX3-105-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.1,
   "S": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0005,
  "token": "0.5"
 },
 "PHY-BX3-105-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 30
  },
  "expect": 0.00011999999999999999,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-105-C-01": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-105-C-02": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-105-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-105-C-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-105-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 100
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-105-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-105-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 1000,
   "m": 0.001
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-105-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 40
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-106-A-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.002
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-106-A-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 50,
   "m": 0.001
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-106-A-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-106-A-04": {
  "kind": "fixed",
  "token": "插入电介质可增大电容"
 },
 "PHY-BX3-106-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-106-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 2.5e-09,
  "token": "2.5\\times 10^{-9}"
 },
 "PHY-BX3-106-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.000375,
  "token": "0.375"
 },
 "PHY-BX3-106-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 30
  },
  "expect": 5.9999999999999995e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-106-B-01": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-106-B-02": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-106-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 5
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-106-B-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-106-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-106-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 1000,
   "d": 0.2
  },
  "expect": 200.0,
  "token": "200"
 },
 "PHY-BX3-106-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-106-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 50
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-106-C-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4e-06,
   "U": 10
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-106-C-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 50
  },
  "expect": -0.00015000000000000001,
  "token": "-1.5\\times 10^{-4}"
 },
 "PHY-BX3-106-C-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.05
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-106-C-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-106-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 25
  },
  "expect": 0.00025,
  "token": "2.5\\times 10^{-4}"
 },
 "PHY-BX3-106-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-106-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-106-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-107-A-01": {
  "kind": "fixed",
  "token": "充电时电容器两极板分别带"
 },
 "PHY-BX3-107-A-02": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-107-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-107-A-04": {
  "kind": "fixed",
  "token": "带电粒子在匀强电场中"
 },
 "PHY-BX3-107-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-107-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.05
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-107-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-107-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4e-06,
   "dU": 20
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-107-B-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 20
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-107-B-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 3e-06,
   "phi": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-107-B-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.05
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-107-B-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-107-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 1.9999999999999998e-05,
   "U": 50
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-107-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-107-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-107-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-107-C-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.1
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-107-C-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-06,
   "U": 20
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-107-C-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.004
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-107-C-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-107-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-107-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 1.5999999999999999e-09,
  "token": "1.6\\times 10^{-9}"
 },
 "PHY-BX3-107-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0012000000000000001,
  "token": "1.2"
 },
 "PHY-BX3-107-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-108-A-01": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 25
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-108-A-02": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 5
  },
  "expect": -1.5e-05,
  "token": "-1.5\\times 10^{-5}"
 },
 "PHY-BX3-108-A-03": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 250,
   "d": 0.2
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-108-A-04": {
  "kind": "fixed",
  "token": "电场力做功等于电势能"
 },
 "PHY-BX3-108-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-108-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 200,
   "m": 0.005
  },
  "expect": 0.282842712474619,
  "token": "0.283"
 },
 "PHY-BX3-108-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-108-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 400
  },
  "expect": 4.999999999999999e-10,
  "token": "5\\times 10^{-10}"
 },
 "PHY-BX3-108-B-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.01
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-108-B-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 5
  },
  "expect": 4e-06,
  "token": "4"
 },
 "PHY-BX3-108-B-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.002
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-108-B-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-108-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-108-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-108-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 50,
   "L": 0.2,
   "S": 0.1,
   "m": 0.002,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.001,
  "token": "1"
 },
 "PHY-BX3-108-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-108-C-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.005
  },
  "expect": 0.565685424949238,
  "token": "0.566"
 },
 "PHY-BX3-108-C-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-108-C-03": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-108-C-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-108-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-108-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.1
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-108-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-108-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 10
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-109-A-01": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.05
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-109-A-02": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 1.9999999999999998e-05,
   "U": 50
  },
  "expect": 4e-07,
  "token": "0.4"
 },
 "PHY-BX3-109-A-03": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.001
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-109-A-04": {
  "kind": "fixed",
  "token": "静电力做功与路径无关"
 },
 "PHY-BX3-109-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-109-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-109-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00039999999999999996,
  "token": "0.4"
 },
 "PHY-BX3-109-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 10
  },
  "expect": 1.9999999999999998e-05,
  "token": "2\\times 10^{-5}"
 },
 "PHY-BX3-109-B-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-109-B-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-109-B-03": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-109-B-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-109-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-109-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.25
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-109-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.001
  },
  "expect": 2.5298221281347035,
  "token": "2.53"
 },
 "PHY-BX3-109-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-109-C-01": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-109-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 5
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-109-C-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 8e-06,
   "U": 100
  },
  "expect": 0.0007999999999999999,
  "token": "8\\times 10^{-4}"
 },
 "PHY-BX3-109-C-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-109-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 5
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-109-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-109-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-109-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-110-A-01": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 0.8944271909999159,
  "token": "0.894"
 },
 "PHY-BX3-110-A-02": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0020000000000000005,
  "token": "2"
 },
 "PHY-BX3-110-A-03": {
  "kind": "fixed",
  "token": "电势能是相对的，其数值与"
 },
 "PHY-BX3-110-A-04": {
  "kind": "fixed",
  "token": "电容器充电后两极板带"
 },
 "PHY-BX3-110-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-110-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 2000,
   "d": 0.25
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-110-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-110-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 10
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-110-B-01": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-110-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-110-B-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2.4999999999999998e-06,
   "U": 50
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-110-B-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-110-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 50
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-110-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-110-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.001
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-110-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 2e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-110-C-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 2e-06,
   "phi": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-110-C-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.02
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-110-C-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.02
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-110-C-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-110-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-110-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 7.999999999999999e-09,
  "token": "8\\times 10^{-9}"
 },
 "PHY-BX3-110-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.008,
  "token": "8"
 },
 "PHY-BX3-110-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-111-A-01": {
  "kind": "fixed",
  "token": "电容增大，两极板间电压减"
 },
 "PHY-BX3-111-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-111-A-03": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 25
  },
  "expect": 7.500000000000001e-05,
  "token": "7.5\\times 10^{-5}"
 },
 "PHY-BX3-111-A-04": {
  "kind": "fixed",
  "token": "粒子恰好穿出电场是偏"
 },
 "PHY-BX3-111-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 20
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-111-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 50,
   "m": 0.001
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-111-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-111-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-111-B-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": 4.9999999999999996e-06,
   "phi": 25
  },
  "expect": 0.000125,
  "token": "1.25\\times 10^{-4}"
 },
 "PHY-BX3-111-B-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-111-B-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.1
  },
  "expect": 400.0,
  "token": "400"
 },
 "PHY-BX3-111-B-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-111-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0004,
  "token": "0.4"
 },
 "PHY-BX3-111-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.01,
   "U": 500
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 },
 "PHY-BX3-111-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0015,
  "token": "1.5"
 },
 "PHY-BX3-111-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 20
  },
  "expect": 6e-05,
  "token": "6\\times 10^{-5}"
 },
 "PHY-BX3-111-C-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 9.999999999999999e-05,
   "U": 10
  },
  "expect": 9.999999999999999e-06,
  "token": "10"
 },
 "PHY-BX3-111-C-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.04,
   "d": 0.001
  },
  "expect": 3.54e-10,
  "token": "354"
 },
 "PHY-BX3-111-C-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.004
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-111-C-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-111-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 20
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-111-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.02
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-111-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-111-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 100
  },
  "expect": 0.002,
  "token": "2\\times 10^{-3}"
 },
 "PHY-BX3-112-A-01": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 20
  },
  "expect": -6e-05,
  "token": "-6\\times 10^{-5}"
 },
 "PHY-BX3-112-A-02": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.05
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-112-A-03": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 20,
   "d": 0.02
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-112-A-04": {
  "kind": "fixed",
  "token": "电场中的功能关系：合"
 },
 "PHY-BX3-112-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.004,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00012500000000000003,
  "token": "0.125"
 },
 "PHY-BX3-112-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 500
  },
  "expect": 3.9999999999999996e-10,
  "token": "4\\times 10^{-10}"
 },
 "PHY-BX3-112-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 2e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00030000000000000003,
  "token": "0.3"
 },
 "PHY-BX3-112-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-112-B-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 2.4999999999999998e-05,
   "U": 25
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-112-B-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.001
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-112-B-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-112-B-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-112-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 20
  },
  "expect": 0.00012,
  "token": "1.2\\times 10^{-4}"
 },
 "PHY-BX3-112-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.04
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-112-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.001
  },
  "expect": 1.2649110640673518,
  "token": "1.265"
 },
 "PHY-BX3-112-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 9.999999999999999e-06,
   "dU": 100
  },
  "expect": 0.001,
  "token": "1\\times 10^{-3}"
 },
 "PHY-BX3-112-C-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.2,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.0010000000000000002,
  "token": "1"
 },
 "PHY-BX3-112-C-02": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-112-C-03": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-112-C-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-112-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 2.4999999999999998e-05,
   "U": 25
  },
  "expect": 0.0006249999999999999,
  "token": "6.25\\times 10^{-4}"
 },
 "PHY-BX3-112-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 100,
   "m": 0.001
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-112-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.01,
   "d": 0.002
  },
  "expect": 4.425e-11,
  "token": "44.25"
 },
 "PHY-BX3-112-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-113-A-01": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 50
  },
  "expect": 8e-07,
  "token": "0.8"
 },
 "PHY-BX3-113-A-02": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-113-A-03": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 100,
   "m": 0.002
  },
  "expect": 0.31622776601683794,
  "token": "0.316"
 },
 "PHY-BX3-113-A-04": {
  "kind": "fixed",
  "token": "匀强电场中 $U=E"
 },
 "PHY-BX3-113-A-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 100
  },
  "expect": 0.0006000000000000001,
  "token": "6\\times 10^{-4}"
 },
 "PHY-BX3-113-A-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.02
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-113-A-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 400,
   "m": 0.004
  },
  "expect": 0.4472135954999579,
  "token": "0.447"
 },
 "PHY-BX3-113-A-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 2e-06,
   "dU": 40
  },
  "expect": 7.999999999999999e-05,
  "token": "8\\times 10^{-5}"
 },
 "PHY-BX3-113-B-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 100,
   "L": 0.1,
   "m": 0.002,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-113-B-02": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-113-B-03": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-113-B-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-113-B-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 100
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-113-B-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 400,
   "m": 0.005
  },
  "expect": 0.565685424949238,
  "token": "0.566"
 },
 "PHY-BX3-113-B-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-113-B-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-113-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 5
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-113-C-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1.5e-06,
   "U": 10
  },
  "expect": 1.5e-05,
  "token": "1.5\\times 10^{-5}"
 },
 "PHY-BX3-113-C-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -4e-06,
   "phi": 5
  },
  "expect": -1.9999999999999998e-05,
  "token": "-2\\times 10^{-5}"
 },
 "PHY-BX3-113-C-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-113-C-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 2e-06,
   "U": 100,
   "L": 0.2,
   "m": 0.002,
   "d": 0.02,
   "v0": 20
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-113-C-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 1.9999999999999997e-09,
  "token": "2\\times 10^{-9}"
 },
 "PHY-BX3-113-C-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 100,
   "L": 0.1,
   "S": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.00075,
  "token": "0.75"
 },
 "PHY-BX3-113-C-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 3e-06,
   "U": 10
  },
  "expect": 3e-05,
  "token": "3\\times 10^{-5}"
 },
 "PHY-BX3-114-A-01": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.2,
   "m": 0.004,
   "d": 0.01,
   "v0": 20
  },
  "expect": 0.0001,
  "token": "0.1"
 },
 "PHY-BX3-114-A-02": {
  "kind": "fixed",
  "token": "沿电场线方向电势逐渐降低"
 },
 "PHY-BX3-114-A-03": {
  "kind": "fixed",
  "token": "电容增大，极板带电荷量增"
 },
 "PHY-BX3-114-A-04": {
  "kind": "fixed",
  "token": "电容是描述电容器容纳"
 },
 "PHY-BX3-114-A-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 4e-06,
   "U": 100
  },
  "expect": 0.00039999999999999996,
  "token": "4\\times 10^{-4}"
 },
 "PHY-BX3-114-A-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 1.4142135623730951,
  "token": "1.414"
 },
 "PHY-BX3-114-A-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.001
  },
  "expect": 1.77e-10,
  "token": "177"
 },
 "PHY-BX3-114-A-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4e-06,
   "g": 10,
   "d": 0.01,
   "U": 100
  },
  "expect": 3.9999999999999994e-09,
  "token": "4\\times 10^{-9}"
 },
 "PHY-BX3-114-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-114-B-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 25
  },
  "expect": 2.4999999999999998e-05,
  "token": "2.5\\times 10^{-5}"
 },
 "PHY-BX3-114-B-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 5
  },
  "expect": -1.5e-05,
  "token": "-1.5\\times 10^{-5}"
 },
 "PHY-BX3-114-B-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-114-B-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0005000000000000001,
  "token": "0.5"
 },
 "PHY-BX3-114-B-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 100
  },
  "expect": 1e-08,
  "token": "1\\times 10^{-8}"
 },
 "PHY-BX3-114-B-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 20,
   "L": 0.2,
   "S": 0.2,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0006000000000000001,
  "token": "0.6"
 },
 "PHY-BX3-114-B-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-114-C-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.2
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-114-C-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 100,
   "d": 0.01
  },
  "expect": 10000.0,
  "token": "1\\times 10^{4}"
 },
 "PHY-BX3-114-C-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 3.9999999999999996e-05,
   "U": 20
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-114-C-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-114-C-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 1e-06,
   "U": 50
  },
  "expect": 4.9999999999999996e-05,
  "token": "5\\times 10^{-5}"
 },
 "PHY-BX3-114-C-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 200,
   "d": 0.05
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-114-C-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4e-06,
   "U": 800,
   "m": 0.002
  },
  "expect": 1.7888543819998317,
  "token": "1.789"
 },
 "PHY-BX3-114-C-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 4.9999999999999996e-06,
   "dU": 100
  },
  "expect": 0.0005,
  "token": "5\\times 10^{-4}"
 },
 "PHY-BX3-115-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-115-A-02": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 25
  },
  "expect": 0.00015000000000000001,
  "token": "1.5\\times 10^{-4}"
 },
 "PHY-BX3-115-A-03": {
  "kind": "formula",
  "formula": "ep_qu",
  "params": {
   "q": -3e-06,
   "phi": 50
  },
  "expect": -0.00015000000000000001,
  "token": "-1.5\\times 10^{-4}"
 },
 "PHY-BX3-115-A-04": {
  "kind": "fixed",
  "token": "偏转角正切 $\\ta"
 },
 "PHY-BX3-115-A-05": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 20,
   "L": 0.1,
   "m": 0.001,
   "d": 0.02,
   "v0": 10
  },
  "expect": 0.0002,
  "token": "0.2"
 },
 "PHY-BX3-115-A-06": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 4.9999999999999996e-06,
   "g": 10,
   "d": 0.02,
   "U": 400
  },
  "expect": 2.5e-09,
  "token": "2.5\\times 10^{-9}"
 },
 "PHY-BX3-115-A-07": {
  "kind": "formula",
  "formula": "deflect_y2",
  "params": {
   "q": 1e-06,
   "U": 50,
   "L": 0.1,
   "S": 0.1,
   "m": 0.001,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00075,
  "token": "0.75"
 },
 "PHY-BX3-115-A-08": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 2e-06,
   "U": 20
  },
  "expect": 3.9999999999999996e-05,
  "token": "4\\times 10^{-5}"
 },
 "PHY-BX3-115-B-01": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 100,
   "d": 0.02
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-115-B-02": {
  "kind": "formula",
  "formula": "e_ud",
  "params": {
   "U": 40,
   "d": 0.05
  },
  "expect": 800.0,
  "token": "800"
 },
 "PHY-BX3-115-B-03": {
  "kind": "formula",
  "formula": "cap_def",
  "params": {
   "Q": 4.9999999999999996e-05,
   "U": 5
  },
  "expect": 9.999999999999999e-06,
  "token": "10"
 },
 "PHY-BX3-115-B-04": {
  "kind": "fixed",
  "token": "密立根实验通过油滴平"
 },
 "PHY-BX3-115-B-05": {
  "kind": "formula",
  "formula": "work_qu",
  "params": {
   "q": 6e-06,
   "U": 200
  },
  "expect": 0.0012000000000000001,
  "token": "1.2\\times 10^{-3}"
 },
 "PHY-BX3-115-B-06": {
  "kind": "formula",
  "formula": "u_ed",
  "params": {
   "E": 500,
   "d": 0.1
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-115-B-07": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 1e-06,
   "U": 800,
   "m": 0.004
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-115-B-08": {
  "kind": "formula",
  "formula": "dq",
  "params": {
   "C": 1.9999999999999998e-05,
   "dU": 100
  },
  "expect": 0.002,
  "token": "2\\times 10^{-3}"
 },
 "PHY-BX3-115-C-01": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.005,
   "d": 0.002
  },
  "expect": 2.2125e-11,
  "token": "22.125"
 },
 "PHY-BX3-115-C-02": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 4.9999999999999996e-06,
   "U": 200,
   "m": 0.004
  },
  "expect": 0.7071067811865476,
  "token": "0.707"
 },
 "PHY-BX3-115-C-03": {
  "kind": "formula",
  "formula": "deflect_y",
  "params": {
   "q": 4e-06,
   "U": 50,
   "L": 0.1,
   "m": 0.004,
   "d": 0.01,
   "v0": 10
  },
  "expect": 0.00025000000000000006,
  "token": "0.25"
 },
 "PHY-BX3-115-C-04": {
  "kind": "fixed",
  "token": "电势差的数值与零势能"
 },
 "PHY-BX3-115-C-05": {
  "kind": "formula",
  "formula": "cap_q",
  "params": {
   "C": 9.999999999999999e-06,
   "U": 20
  },
  "expect": 0.00019999999999999998,
  "token": "2\\times 10^{-4}"
 },
 "PHY-BX3-115-C-06": {
  "kind": "formula",
  "formula": "accel_v",
  "params": {
   "q": 2e-06,
   "U": 200,
   "m": 0.002
  },
  "expect": 0.6324555320336759,
  "token": "0.632"
 },
 "PHY-BX3-115-C-07": {
  "kind": "formula",
  "formula": "cap_plate",
  "params": {
   "epsr": 1,
   "S": 0.02,
   "d": 0.002
  },
  "expect": 8.85e-11,
  "token": "88.5"
 },
 "PHY-BX3-115-C-08": {
  "kind": "formula",
  "formula": "balance_q",
  "params": {
   "m": 1e-06,
   "g": 10,
   "d": 0.02,
   "U": 200
  },
  "expect": 9.999999999999999e-10,
  "token": "1\\times 10^{-9}"
 }
}
EXPECT_TOTAL = 1512
EXPECT_SETS = 189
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
