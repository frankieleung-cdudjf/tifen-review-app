#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""物理必修三向量题库·第九章 静电场及其应用 独立校验
不依赖生成器：从包文件读题，用独立公式从题干数字重新推导答案并比对。
检查：总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案/
与 119 道旧向量题库题干不重复/包内题干不重复。
用法：python3 verify_phys-bx3-ch9.py
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "phys-bx3-ch9.json")
CHECKS = {
 "PHY-BX3-001-A-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 1e-06,
   "r": 0.4
  },
  "expect": 0.22499999999999995,
  "token": "0.225"
 },
 "PHY-BX3-001-A-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.15
  },
  "expect": 600000.0,
  "token": "6\\times 10^{5}"
 },
 "PHY-BX3-001-A-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.012,
   "q": 6e-06
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-001-A-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-001-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 3e-06,
   "r": 0.15
  },
  "expect": 5.999999999999999,
  "token": "6"
 },
 "PHY-BX3-001-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 6e-06,
   "r": 0.25
  },
  "expect": 864000.0,
  "token": "8.64\\times 10^{5}"
 },
 "PHY-BX3-001-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1619999.9999999998,
   "b": 60750.0
  },
  "expect": 1559249.9999999998,
  "token": "1.56\\times 10^{6}"
 },
 "PHY-BX3-001-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12499999999999999,
   "b": 0.08
  },
  "expect": 1.5624999999999998,
  "token": "1.562"
 },
 "PHY-BX3-001-B-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.2e-06
  },
  "expect": 7500000000000.0,
  "token": "7.5\\times 10^{12}"
 },
 "PHY-BX3-001-B-02": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-001-B-03": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-001-B-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-001-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.004,
   "b": 2500.0
  },
  "expect": 1.6e-06,
  "token": "1.6\\times 10^{-6}"
 },
 "PHY-BX3-001-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.8e-06
  },
  "expect": 48750000000000.0,
  "token": "4.88\\times 10^{13}"
 },
 "PHY-BX3-001-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 40000.0,
   "m": 0.004
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-001-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4e-06,
   "b": 4
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-001-C-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 9
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-001-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.030000000000000002,
   "b": 0.05
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-001-C-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-001-C-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-001-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-001-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01732050807568877,
   "b": 60000.0
  },
  "expect": 2.8867513459481284e-07,
  "token": "2.89\\times 10^{-7}"
 },
 "PHY-BX3-001-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 135.0
  },
  "expect": 16.431676725154983,
  "token": "16.432"
 },
 "PHY-BX3-001-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 3599999.999999999
  },
  "expect": 7199999.999999998,
  "token": "7.2\\times 10^{6}"
 },
 "PHY-BX3-002-A-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.9e-06
  },
  "expect": 43125000000000.0,
  "token": "4.31\\times 10^{13}"
 },
 "PHY-BX3-002-A-02": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-002-A-03": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-002-A-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-002-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.003,
   "b": 1000.0
  },
  "expect": 3e-06,
  "token": "3\\times 10^{-6}"
 },
 "PHY-BX3-002-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9e-06
  },
  "expect": 56250000000000.01,
  "token": "5.63\\times 10^{13}"
 },
 "PHY-BX3-002-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 15000.0,
   "m": 0.004
  },
  "expect": 5.625,
  "token": "5.625"
 },
 "PHY-BX3-002-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4e-06,
   "b": 4
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-002-B-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 5,
   "b": 4
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-002-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24999999999999997,
   "b": 0.05
  },
  "expect": 4.999999999999999,
  "token": "5"
 },
 "PHY-BX3-002-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1349999.9999999998
  },
  "expect": 2699999.9999999995,
  "token": "2.7\\times 10^{6}"
 },
 "PHY-BX3-002-B-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-002-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 9
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-002-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014433756729740644,
   "b": 50000.0
  },
  "expect": 2.886751345948129e-07,
  "token": "2.89\\times 10^{-7}"
 },
 "PHY-BX3-002-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 112.49999999999999
  },
  "expect": 14.999999999999998,
  "token": "15"
 },
 "PHY-BX3-002-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 5399999.999999999
  },
  "expect": 10799999.999999998,
  "token": "1.08\\times 10^{7}"
 },
 "PHY-BX3-002-C-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 50000.0,
   "m": 0.0025
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-002-C-02": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-002-C-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 4e-06,
   "r": 0.5
  },
  "expect": 0.216,
  "token": "0.216"
 },
 "PHY-BX3-002-C-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-002-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 3e-06,
   "r": 0.15
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-002-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.15
  },
  "expect": 1200000.0,
  "token": "1.2\\times 10^{6}"
 },
 "PHY-BX3-002-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 4500000.0,
   "b": 225000.00000000003
  },
  "expect": 4275000.0,
  "token": "4.28\\times 10^{6}"
 },
 "PHY-BX3-002-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.16,
   "b": 0.025
  },
  "expect": 6.3999999999999995,
  "token": "6.4"
 },
 "PHY-BX3-003-A-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-003-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.16,
   "b": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-003-A-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-003-A-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-003-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-003-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.03464101615137754,
   "b": 20000.0
  },
  "expect": 1.732050807568877e-06,
  "token": "1.73\\times 10^{-6}"
 },
 "PHY-BX3-003-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 74.99999999999999
  },
  "expect": 12.247448713915889,
  "token": "12.247"
 },
 "PHY-BX3-003-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1999999.9999999998
  },
  "expect": 3999999.9999999995,
  "token": "4\\times 10^{6}"
 },
 "PHY-BX3-003-B-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 3e-06,
   "E": 10000.0,
   "m": 0.001
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-003-B-02": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-003-B-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.1
  },
  "expect": 26.99999999999999,
  "token": "27"
 },
 "PHY-BX3-003-B-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-003-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 4e-06,
   "r": 0.25
  },
  "expect": 1.4399999999999997,
  "token": "1.44"
 },
 "PHY-BX3-003-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.1
  },
  "expect": 3599999.999999999,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-003-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 450000.00000000006,
   "b": 28125.000000000004
  },
  "expect": 421875.00000000006,
  "token": "4.22\\times 10^{5}"
 },
 "PHY-BX3-003-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.06249999999999999,
   "b": 0.04
  },
  "expect": 1.5624999999999998,
  "token": "1.562"
 },
 "PHY-BX3-003-C-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.25
  },
  "expect": 216000.0,
  "token": "2.16\\times 10^{5}"
 },
 "PHY-BX3-003-C-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.008,
   "q": 3e-06
  },
  "expect": 2666.6666666666665,
  "token": "2666.667"
 },
 "PHY-BX3-003-C-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.5e-06
  },
  "expect": 40625000000000.0,
  "token": "4.06\\times 10^{13}"
 },
 "PHY-BX3-003-C-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-003-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.003,
   "b": 4000.0
  },
  "expect": 7.5e-07,
  "token": "7.5\\times 10^{-7}"
 },
 "PHY-BX3-003-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.2e-06
  },
  "expect": 57500000000000.0,
  "token": "5.75\\times 10^{13}"
 },
 "PHY-BX3-003-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 10000.0,
   "m": 0.0015
  },
  "expect": 6.666666666666667,
  "token": "6.667"
 },
 "PHY-BX3-003-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6e-06,
   "b": 4
  },
  "expect": 1.5e-06,
  "token": "1.5"
 },
 "PHY-BX3-004-A-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 30000.0,
   "m": 0.0025
  },
  "expect": 60.0,
  "token": "60"
 },
 "PHY-BX3-004-A-02": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-004-A-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 1e-06,
   "r": 0.1
  },
  "expect": 5.399999999999999,
  "token": "5.4"
 },
 "PHY-BX3-004-A-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-004-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.25
  },
  "expect": 1.0799999999999998,
  "token": "1.08"
 },
 "PHY-BX3-004-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.2
  },
  "expect": 899999.9999999998,
  "token": "9\\times 10^{5}"
 },
 "PHY-BX3-004-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1296000.0,
   "b": 121500.0
  },
  "expect": 1174500.0,
  "token": "1.17\\times 10^{6}"
 },
 "PHY-BX3-004-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.06,
   "b": 0.02
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-004-B-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.5
  },
  "expect": 89999.99999999999,
  "token": "9\\times 10^{4}"
 },
 "PHY-BX3-004-B-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.007,
   "q": 2e-06
  },
  "expect": 3500.0000000000005,
  "token": "3500"
 },
 "PHY-BX3-004-B-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.9e-06
  },
  "expect": 55625000000000.0,
  "token": "5.56\\times 10^{13}"
 },
 "PHY-BX3-004-B-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-004-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.003,
   "b": 5000.0
  },
  "expect": 6e-07,
  "token": "6\\times 10^{-7}"
 },
 "PHY-BX3-004-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.899999999999999e-06
  },
  "expect": 49374999999999.99,
  "token": "4.94\\times 10^{13}"
 },
 "PHY-BX3-004-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 25000.0,
   "m": 0.004
  },
  "expect": 9.375,
  "token": "9.375"
 },
 "PHY-BX3-004-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-004-C-01": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-004-C-02": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-004-C-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 25,
   "b": 4
  },
  "expect": 6.25,
  "token": "6.25"
 },
 "PHY-BX3-004-C-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-004-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 2,
   "b": 25
  },
  "expect": 0.08,
  "token": "0.08"
 },
 "PHY-BX3-004-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.03464101615137754,
   "b": 60000.0
  },
  "expect": 5.773502691896257e-07,
  "token": "5.77\\times 10^{-7}"
 },
 "PHY-BX3-004-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 449.9999999999999
  },
  "expect": 29.999999999999996,
  "token": "30"
 },
 "PHY-BX3-004-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 800000.0
  },
  "expect": 1600000.0,
  "token": "1.6\\times 10^{6}"
 },
 "PHY-BX3-005-A-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.2
  },
  "expect": 337499.99999999994,
  "token": "3.37\\times 10^{5}"
 },
 "PHY-BX3-005-A-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.012,
   "q": 1e-06
  },
  "expect": 12000.0,
  "token": "1.2\\times 10^{4}"
 },
 "PHY-BX3-005-A-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.9e-06
  },
  "expect": 11875000000000.0,
  "token": "1.19\\times 10^{13}"
 },
 "PHY-BX3-005-A-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-005-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.006,
   "b": 5000.0
  },
  "expect": 1.2e-06,
  "token": "1.2\\times 10^{-6}"
 },
 "PHY-BX3-005-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.6e-06
  },
  "expect": 35000000000000.0,
  "token": "3.5\\times 10^{13}"
 },
 "PHY-BX3-005-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 25000.0,
   "m": 0.0015
  },
  "expect": 66.66666666666666,
  "token": "66.667"
 },
 "PHY-BX3-005-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-005-B-01": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-005-B-02": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-005-B-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 3,
   "b": 16
  },
  "expect": 0.1875,
  "token": "0.188"
 },
 "PHY-BX3-005-B-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-005-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 5,
   "b": 9
  },
  "expect": 0.5555555555555556,
  "token": "0.556"
 },
 "PHY-BX3-005-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.011547005383792514,
   "b": 20000.0
  },
  "expect": 5.773502691896257e-07,
  "token": "5.77\\times 10^{-7}"
 },
 "PHY-BX3-005-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 281.24999999999994
  },
  "expect": 23.717082451262844,
  "token": "23.717"
 },
 "PHY-BX3-005-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 200000.0
  },
  "expect": 400000.0,
  "token": "4\\times 10^{5}"
 },
 "PHY-BX3-005-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.1
  },
  "expect": 0.49999999999999994,
  "token": "0.5"
 },
 "PHY-BX3-005-C-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-005-C-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 20000.0,
   "m": 0.002
  },
  "expect": 49.99999999999999,
  "token": "50"
 },
 "PHY-BX3-005-C-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-005-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 2e-06,
   "r": 0.3
  },
  "expect": 1.5999999999999999,
  "token": "1.6"
 },
 "PHY-BX3-005-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 6e-06,
   "r": 0.12
  },
  "expect": 3750000.0,
  "token": "3.75\\times 10^{6}"
 },
 "PHY-BX3-005-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1296000.0,
   "b": 60750.0
  },
  "expect": 1235250.0,
  "token": "1.24\\times 10^{6}"
 },
 "PHY-BX3-005-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.08
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-006-A-01": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-006-A-02": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-006-A-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 16
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-006-A-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-006-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 16
  },
  "expect": 0.5625,
  "token": "0.562"
 },
 "PHY-BX3-006-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.019999999999999997,
   "b": 60000.0
  },
  "expect": 3.333333333333333e-07,
  "token": "3.33\\times 10^{-7}"
 },
 "PHY-BX3-006-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 124.99999999999999
  },
  "expect": 15.811388300841896,
  "token": "15.811"
 },
 "PHY-BX3-006-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 2400000.0
  },
  "expect": 4800000.0,
  "token": "4.8\\times 10^{6}"
 },
 "PHY-BX3-006-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.02,
   "b": 0.02
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-006-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 400000.0
  },
  "expect": 800000.0,
  "token": "8\\times 10^{5}"
 },
 "PHY-BX3-006-B-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 3e-06,
   "E": 20000.0,
   "m": 0.0015
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-006-B-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-006-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 8e-06,
   "r": 0.2
  },
  "expect": 2.6999999999999993,
  "token": "2.7"
 },
 "PHY-BX3-006-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.3
  },
  "expect": 100000.0,
  "token": "1\\times 10^{5}"
 },
 "PHY-BX3-006-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1012500.0,
   "b": 63281.25
  },
  "expect": 949218.75,
  "token": "9.49\\times 10^{5}"
 },
 "PHY-BX3-006-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.08
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-006-C-01": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-006-C-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.12
  },
  "expect": 3.906249999999999,
  "token": "3.906"
 },
 "PHY-BX3-006-C-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.25
  },
  "expect": 144000.0,
  "token": "1.44\\times 10^{5}"
 },
 "PHY-BX3-006-C-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-006-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01,
   "b": 2000.0
  },
  "expect": 5e-06,
  "token": "5\\times 10^{-6}"
 },
 "PHY-BX3-006-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.7e-06
  },
  "expect": 54375000000000.0,
  "token": "5.44\\times 10^{13}"
 },
 "PHY-BX3-006-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 25000.0,
   "m": 0.001
  },
  "expect": 37.5,
  "token": "37.5"
 },
 "PHY-BX3-006-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6e-06,
   "b": 4
  },
  "expect": 1.5e-06,
  "token": "1.5"
 },
 "PHY-BX3-007-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.19999999999999998,
   "b": 0.02
  },
  "expect": 9.999999999999998,
  "token": "10"
 },
 "PHY-BX3-007-A-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-007-A-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 15000.0,
   "m": 0.0015
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-007-A-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-007-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 3e-06,
   "r": 0.1
  },
  "expect": 16.199999999999996,
  "token": "16.2"
 },
 "PHY-BX3-007-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.12
  },
  "expect": 5000000.0,
  "token": "5\\times 10^{6}"
 },
 "PHY-BX3-007-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1944000.0,
   "b": 40500.0
  },
  "expect": 1903500.0,
  "token": "1.9\\times 10^{6}"
 },
 "PHY-BX3-007-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.19999999999999998,
   "b": 0.05
  },
  "expect": 3.9999999999999996,
  "token": "4"
 },
 "PHY-BX3-007-B-01": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-007-B-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 3e-06,
   "q2": 8e-06,
   "r": 0.25
  },
  "expect": 3.456,
  "token": "3.456"
 },
 "PHY-BX3-007-B-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.25
  },
  "expect": 288000.0,
  "token": "2.88\\times 10^{5}"
 },
 "PHY-BX3-007-B-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-007-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.006,
   "b": 2000.0
  },
  "expect": 3e-06,
  "token": "3\\times 10^{-6}"
 },
 "PHY-BX3-007-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.4999999999999998e-06
  },
  "expect": 15625000000000.0,
  "token": "1.56\\times 10^{13}"
 },
 "PHY-BX3-007-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 25000.0,
   "m": 0.0015
  },
  "expect": 33.33333333333333,
  "token": "33.333"
 },
 "PHY-BX3-007-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2e-06,
   "b": 4
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-007-C-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.004,
   "q": 3e-06
  },
  "expect": 1333.3333333333333,
  "token": "1333.333"
 },
 "PHY-BX3-007-C-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.499999999999999e-06
  },
  "expect": 46875000000000.0,
  "token": "4.69\\times 10^{13}"
 },
 "PHY-BX3-007-C-03": {
  "kind": "fixed",
  "token": "验电器利用同种电荷相互排"
 },
 "PHY-BX3-007-C-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-007-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 5,
   "b": 4
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-007-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014433756729740644,
   "b": 20000.0
  },
  "expect": 7.216878364870322e-07,
  "token": "7.22\\times 10^{-7}"
 },
 "PHY-BX3-007-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 89.99999999999999
  },
  "expect": 13.416407864998737,
  "token": "13.416"
 },
 "PHY-BX3-007-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 432000.0
  },
  "expect": 864000.0,
  "token": "8.64\\times 10^{5}"
 },
 "PHY-BX3-008-A-01": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-008-A-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2e-06,
   "q2": 8e-06,
   "r": 0.4
  },
  "expect": 0.8999999999999998,
  "token": "0.9"
 },
 "PHY-BX3-008-A-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.1
  },
  "expect": 3599999.999999999,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-008-A-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-008-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.009000000000000001,
   "b": 4000.0
  },
  "expect": 2.25e-06,
  "token": "2.25\\times 10^{-6}"
 },
 "PHY-BX3-008-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.299999999999999e-06
  },
  "expect": 58125000000000.0,
  "token": "5.81\\times 10^{13}"
 },
 "PHY-BX3-008-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 20000.0,
   "m": 0.0015
  },
  "expect": 33.33333333333333,
  "token": "33.333"
 },
 "PHY-BX3-008-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6e-06,
   "b": 4
  },
  "expect": 1.5e-06,
  "token": "1.5"
 },
 "PHY-BX3-008-B-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.01,
   "q": 1e-06
  },
  "expect": 10000.0,
  "token": "1\\times 10^{4}"
 },
 "PHY-BX3-008-B-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.7e-06
  },
  "expect": 54375000000000.0,
  "token": "5.44\\times 10^{13}"
 },
 "PHY-BX3-008-B-03": {
  "kind": "fixed",
  "token": "验电器利用同种电荷相互排"
 },
 "PHY-BX3-008-B-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-008-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 3,
   "b": 25
  },
  "expect": 0.12,
  "token": "0.12"
 },
 "PHY-BX3-008-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.02598076211353315,
   "b": 60000.0
  },
  "expect": 4.330127018922192e-07,
  "token": "4.33\\times 10^{-7}"
 },
 "PHY-BX3-008-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 562.4999999999999
  },
  "expect": 33.54101966249684,
  "token": "33.541"
 },
 "PHY-BX3-008-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 400000.0
  },
  "expect": 800000.0,
  "token": "8\\times 10^{5}"
 },
 "PHY-BX3-008-C-01": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-008-C-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 16
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-008-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04,
   "b": 0.1
  },
  "expect": 0.39999999999999997,
  "token": "0.4"
 },
 "PHY-BX3-008-C-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-008-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 8e-06,
   "r": 0.1
  },
  "expect": 57.59999999999999,
  "token": "57.6"
 },
 "PHY-BX3-008-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 6e-06,
   "r": 0.3
  },
  "expect": 600000.0,
  "token": "6\\times 10^{5}"
 },
 "PHY-BX3-008-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 450000.00000000006,
   "b": 42187.50000000001
  },
  "expect": 407812.50000000006,
  "token": "4.08\\times 10^{5}"
 },
 "PHY-BX3-008-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12000000000000001,
   "b": 0.025
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-009-A-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.004,
   "q": 4.9999999999999996e-06
  },
  "expect": 800.0000000000001,
  "token": "800"
 },
 "PHY-BX3-009-A-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.1e-06
  },
  "expect": 19375000000000.0,
  "token": "1.94\\times 10^{13}"
 },
 "PHY-BX3-009-A-03": {
  "kind": "fixed",
  "token": "验电器利用同种电荷相互排"
 },
 "PHY-BX3-009-A-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-009-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 8,
   "b": 25
  },
  "expect": 0.32,
  "token": "0.32"
 },
 "PHY-BX3-009-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.02598076211353315,
   "b": 40000.0
  },
  "expect": 6.495190528383287e-07,
  "token": "6.5\\times 10^{-7}"
 },
 "PHY-BX3-009-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 224.99999999999997
  },
  "expect": 21.213203435596423,
  "token": "21.213"
 },
 "PHY-BX3-009-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1124999.9999999995
  },
  "expect": 2249999.999999999,
  "token": "2.25\\times 10^{6}"
 },
 "PHY-BX3-009-B-01": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-009-B-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 25
  },
  "expect": 0.36,
  "token": "0.36"
 },
 "PHY-BX3-009-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.030000000000000002,
   "b": 0.05
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-009-B-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-009-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 8e-06,
   "r": 0.15
  },
  "expect": 19.2,
  "token": "19.2"
 },
 "PHY-BX3-009-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.25
  },
  "expect": 432000.0,
  "token": "4.32\\times 10^{5}"
 },
 "PHY-BX3-009-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 648000.0,
   "b": 101249.99999999999
  },
  "expect": 546750.0,
  "token": "5.47\\times 10^{5}"
 },
 "PHY-BX3-009-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.3,
   "b": 0.02
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-009-C-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-009-C-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 50000.0,
   "m": 0.0025
  },
  "expect": 19.999999999999996,
  "token": "20"
 },
 "PHY-BX3-009-C-03": {
  "kind": "fixed",
  "token": "油罐车尾部拖地的铁链、印"
 },
 "PHY-BX3-009-C-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-009-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.004,
   "b": 1500.0
  },
  "expect": 2.666666666666667e-06,
  "token": "2.67\\times 10^{-6}"
 },
 "PHY-BX3-009-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.3e-06
  },
  "expect": 39375000000000.0,
  "token": "3.94\\times 10^{13}"
 },
 "PHY-BX3-009-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 20000.0,
   "m": 0.0025
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-009-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-010-A-01": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-010-A-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 16
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-010-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04,
   "b": 0.1
  },
  "expect": 0.39999999999999997,
  "token": "0.4"
 },
 "PHY-BX3-010-A-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-010-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 3e-06,
   "r": 0.2
  },
  "expect": 2.6999999999999993,
  "token": "2.7"
 },
 "PHY-BX3-010-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 6e-06,
   "r": 0.2
  },
  "expect": 1349999.9999999998,
  "token": "1.35\\times 10^{6}"
 },
 "PHY-BX3-010-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1125000.0,
   "b": 28125.000000000004
  },
  "expect": 1096875.0,
  "token": "1.1\\times 10^{6}"
 },
 "PHY-BX3-010-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09999999999999999,
   "b": 0.08
  },
  "expect": 1.2499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-010-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 449999.9999999999
  },
  "expect": 899999.9999999998,
  "token": "9\\times 10^{5}"
 },
 "PHY-BX3-010-B-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 50000.0,
   "m": 0.001
  },
  "expect": 75.0,
  "token": "75"
 },
 "PHY-BX3-010-B-03": {
  "kind": "fixed",
  "token": "油罐车尾部拖地的铁链、印"
 },
 "PHY-BX3-010-B-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-010-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.012,
   "b": 4000.0
  },
  "expect": 3e-06,
  "token": "3\\times 10^{-6}"
 },
 "PHY-BX3-010-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.2999999999999998e-06
  },
  "expect": 8124999999999.999,
  "token": "8.12\\times 10^{12}"
 },
 "PHY-BX3-010-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 15000.0,
   "m": 0.0015
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-010-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-010-C-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 2e-06,
   "r": 0.12
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-010-C-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.4
  },
  "expect": 56249.999999999985,
  "token": "5.62\\times 10^{4}"
 },
 "PHY-BX3-010-C-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.009000000000000001,
   "q": 4.9999999999999996e-06
  },
  "expect": 1800.0000000000005,
  "token": "1800"
 },
 "PHY-BX3-010-C-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-010-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-010-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.03464101615137754,
   "b": 50000.0
  },
  "expect": 6.928203230275508e-07,
  "token": "6.93\\times 10^{-7}"
 },
 "PHY-BX3-010-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 224.99999999999997
  },
  "expect": 21.213203435596423,
  "token": "21.213"
 },
 "PHY-BX3-010-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1799999.9999999995
  },
  "expect": 3599999.999999999,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-011-A-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-011-A-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 30000.0,
   "m": 0.0025
  },
  "expect": 48.0,
  "token": "48"
 },
 "PHY-BX3-011-A-03": {
  "kind": "fixed",
  "token": "油罐车尾部拖地的铁链、印"
 },
 "PHY-BX3-011-A-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-011-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.015,
   "b": 6000.0
  },
  "expect": 2.4999999999999998e-06,
  "token": "2.5\\times 10^{-6}"
 },
 "PHY-BX3-011-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.199999999999999e-06
  },
  "expect": 32499999999999.996,
  "token": "3.25\\times 10^{13}"
 },
 "PHY-BX3-011-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 25000.0,
   "m": 0.004
  },
  "expect": 6.249999999999999,
  "token": "6.25"
 },
 "PHY-BX3-011-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2e-06,
   "b": 4
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-011-B-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1e-06,
   "q2": 4e-06,
   "r": 0.4
  },
  "expect": 0.22499999999999995,
  "token": "0.225"
 },
 "PHY-BX3-011-B-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.3
  },
  "expect": 249999.99999999997,
  "token": "2.5\\times 10^{5}"
 },
 "PHY-BX3-011-B-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.009000000000000001,
   "q": 1e-06
  },
  "expect": 9000.000000000002,
  "token": "9000"
 },
 "PHY-BX3-011-B-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-011-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 16,
   "b": 25
  },
  "expect": 0.64,
  "token": "0.64"
 },
 "PHY-BX3-011-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014999999999999998,
   "b": 50000.0
  },
  "expect": 2.9999999999999993e-07,
  "token": "3\\times 10^{-7}"
 },
 "PHY-BX3-011-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 599.9999999999999
  },
  "expect": 34.64101615137754,
  "token": "34.641"
 },
 "PHY-BX3-011-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 432000.0
  },
  "expect": 864000.0,
  "token": "8.64\\times 10^{5}"
 },
 "PHY-BX3-011-C-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.299999999999999e-06
  },
  "expect": 58125000000000.0,
  "token": "5.81\\times 10^{13}"
 },
 "PHY-BX3-011-C-02": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子在物"
 },
 "PHY-BX3-011-C-03": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-011-C-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-011-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 8e-06,
   "r": 0.15
  },
  "expect": 15.999999999999998,
  "token": "16"
 },
 "PHY-BX3-011-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.12
  },
  "expect": 1875000.0,
  "token": "1.88\\times 10^{6}"
 },
 "PHY-BX3-011-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 972000.0,
   "b": 101249.99999999999
  },
  "expect": 870750.0,
  "token": "8.71\\times 10^{5}"
 },
 "PHY-BX3-011-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.075,
   "b": 0.025
  },
  "expect": 2.9999999999999996,
  "token": "3"
 },
 "PHY-BX3-012-A-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 1.5e-06,
   "r": 0.4
  },
  "expect": 0.42187499999999983,
  "token": "0.422"
 },
 "PHY-BX3-012-A-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.15
  },
  "expect": 800000.0,
  "token": "8\\times 10^{5}"
 },
 "PHY-BX3-012-A-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.003,
   "q": 1e-06
  },
  "expect": 3000.0,
  "token": "3000"
 },
 "PHY-BX3-012-A-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-012-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 4
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-012-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01732050807568877,
   "b": 50000.0
  },
  "expect": 3.464101615137754e-07,
  "token": "3.46\\times 10^{-7}"
 },
 "PHY-BX3-012-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 187.49999999999997
  },
  "expect": 19.364916731037084,
  "token": "19.365"
 },
 "PHY-BX3-012-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 288000.0
  },
  "expect": 576000.0,
  "token": "5.76\\times 10^{5}"
 },
 "PHY-BX3-012-B-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.8e-06
  },
  "expect": 17500000000000.0,
  "token": "1.75\\times 10^{13}"
 },
 "PHY-BX3-012-B-02": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子在物"
 },
 "PHY-BX3-012-B-03": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-012-B-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-012-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2e-06,
   "q2": 8e-06,
   "r": 0.1
  },
  "expect": 14.399999999999997,
  "token": "14.4"
 },
 "PHY-BX3-012-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.35
  },
  "expect": 146938.7755102041,
  "token": "1.47\\times 10^{5}"
 },
 "PHY-BX3-012-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 648000.0,
   "b": 60750.0
  },
  "expect": 587250.0,
  "token": "5.87\\times 10^{5}"
 },
 "PHY-BX3-012-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09999999999999999,
   "b": 0.1
  },
  "expect": 0.9999999999999999,
  "token": "1"
 },
 "PHY-BX3-012-C-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 25
  },
  "expect": 3.24,
  "token": "3.24"
 },
 "PHY-BX3-012-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.08,
   "b": 0.04
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-012-C-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-012-C-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-012-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.008,
   "b": 4000.0
  },
  "expect": 2e-06,
  "token": "2\\times 10^{-6}"
 },
 "PHY-BX3-012-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.499999999999999e-06
  },
  "expect": 59374999999999.99,
  "token": "5.94\\times 10^{13}"
 },
 "PHY-BX3-012-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 20000.0,
   "m": 0.002
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-012-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.5e-06,
   "b": 4
  },
  "expect": 8.75e-07,
  "token": "0.875"
 },
 "PHY-BX3-013-A-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.4e-06
  },
  "expect": 52500000000000.0,
  "token": "5.25\\times 10^{13}"
 },
 "PHY-BX3-013-A-02": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子在物"
 },
 "PHY-BX3-013-A-03": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-013-A-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-013-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 8e-06,
   "r": 0.25
  },
  "expect": 2.8799999999999994,
  "token": "2.88"
 },
 "PHY-BX3-013-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.12
  },
  "expect": 937500.0,
  "token": "9.38\\times 10^{5}"
 },
 "PHY-BX3-013-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 675000.0000000001,
   "b": 70312.5
  },
  "expect": 604687.5000000001,
  "token": "6.05\\times 10^{5}"
 },
 "PHY-BX3-013-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.075,
   "b": 0.05
  },
  "expect": 1.4999999999999998,
  "token": "1.5"
 },
 "PHY-BX3-013-B-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 2,
   "b": 9
  },
  "expect": 0.2222222222222222,
  "token": "0.222"
 },
 "PHY-BX3-013-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.04
  },
  "expect": 1.2499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-013-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 2400000.0
  },
  "expect": 4800000.0,
  "token": "4.8\\times 10^{6}"
 },
 "PHY-BX3-013-B-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-013-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.012,
   "b": 2000.0
  },
  "expect": 6e-06,
  "token": "6\\times 10^{-6}"
 },
 "PHY-BX3-013-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.9e-06
  },
  "expect": 11875000000000.0,
  "token": "1.19\\times 10^{13}"
 },
 "PHY-BX3-013-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 25000.0,
   "m": 0.001
  },
  "expect": 49.99999999999999,
  "token": "50"
 },
 "PHY-BX3-013-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-013-C-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 25000.0,
   "m": 0.0015
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-013-C-02": {
  "kind": "fixed",
  "token": "接地的金属壳既能屏蔽外电"
 },
 "PHY-BX3-013-C-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 6e-06,
   "r": 0.12
  },
  "expect": 9.374999999999998,
  "token": "9.375"
 },
 "PHY-BX3-013-C-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-013-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 12,
   "b": 9
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-013-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.019999999999999997,
   "b": 20000.0
  },
  "expect": 9.999999999999997e-07,
  "token": "1\\times 10^{-6}"
 },
 "PHY-BX3-013-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 299.99999999999994
  },
  "expect": 24.494897427831777,
  "token": "24.495"
 },
 "PHY-BX3-013-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1799999.9999999995
  },
  "expect": 3599999.999999999,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-014-A-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 16,
   "b": 9
  },
  "expect": 1.7777777777777777,
  "token": "1.778"
 },
 "PHY-BX3-014-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.02,
   "b": 0.05
  },
  "expect": 0.39999999999999997,
  "token": "0.4"
 },
 "PHY-BX3-014-A-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-014-A-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-014-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.0045000000000000005,
   "b": 3000.0
  },
  "expect": 1.5e-06,
  "token": "1.5\\times 10^{-6}"
 },
 "PHY-BX3-014-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.1e-06
  },
  "expect": 56875000000000.0,
  "token": "5.69\\times 10^{13}"
 },
 "PHY-BX3-014-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 40000.0,
   "m": 0.0025
  },
  "expect": 24.0,
  "token": "24"
 },
 "PHY-BX3-014-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8e-06,
   "b": 4
  },
  "expect": 2e-06,
  "token": "2"
 },
 "PHY-BX3-014-B-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 20000.0,
   "m": 0.0015
  },
  "expect": 66.66666666666666,
  "token": "66.667"
 },
 "PHY-BX3-014-B-02": {
  "kind": "fixed",
  "token": "接地的金属壳既能屏蔽外电"
 },
 "PHY-BX3-014-B-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 4e-06,
   "r": 0.15
  },
  "expect": 3.9999999999999996,
  "token": "4"
 },
 "PHY-BX3-014-B-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-014-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 9
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-014-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.005773502691896257,
   "b": 25000.0
  },
  "expect": 2.3094010767585028e-07,
  "token": "2.31\\times 10^{-7}"
 },
 "PHY-BX3-014-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 120.0
  },
  "expect": 15.491933384829668,
  "token": "15.492"
 },
 "PHY-BX3-014-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 7199999.999999998
  },
  "expect": 14399999.999999996,
  "token": "1.44\\times 10^{7}"
 },
 "PHY-BX3-014-C-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.2
  },
  "expect": 1124999.9999999995,
  "token": "1.12\\times 10^{6}"
 },
 "PHY-BX3-014-C-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.003,
   "q": 3e-06
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-014-C-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.5e-06
  },
  "expect": 21875000000000.0,
  "token": "2.19\\times 10^{13}"
 },
 "PHY-BX3-014-C-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-014-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 1.5e-06,
   "r": 0.15
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-014-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.45
  },
  "expect": 222222.22222222216,
  "token": "2.22\\times 10^{5}"
 },
 "PHY-BX3-014-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 5400000.000000001,
   "b": 337500.00000000006
  },
  "expect": 5062500.000000001,
  "token": "5.06\\times 10^{6}"
 },
 "PHY-BX3-014-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.3,
   "b": 0.08
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-015-A-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 40000.0,
   "m": 0.0015
  },
  "expect": 106.66666666666667,
  "token": "106.667"
 },
 "PHY-BX3-015-A-02": {
  "kind": "fixed",
  "token": "接地的金属壳既能屏蔽外电"
 },
 "PHY-BX3-015-A-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 8e-06,
   "r": 0.1
  },
  "expect": 17.999999999999993,
  "token": "18"
 },
 "PHY-BX3-015-A-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-015-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 25
  },
  "expect": 0.16,
  "token": "0.16"
 },
 "PHY-BX3-015-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014999999999999998,
   "b": 20000.0
  },
  "expect": 7.499999999999999e-07,
  "token": "7.5\\times 10^{-7}"
 },
 "PHY-BX3-015-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 168.74999999999997
  },
  "expect": 18.371173070873834,
  "token": "18.371"
 },
 "PHY-BX3-015-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 4499999.999999998
  },
  "expect": 8999999.999999996,
  "token": "9\\times 10^{6}"
 },
 "PHY-BX3-015-B-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 6e-06,
   "r": 0.25
  },
  "expect": 864000.0,
  "token": "8.64\\times 10^{5}"
 },
 "PHY-BX3-015-B-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.004,
   "q": 1.5e-06
  },
  "expect": 2666.6666666666665,
  "token": "2666.667"
 },
 "PHY-BX3-015-B-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.899999999999999e-06
  },
  "expect": 36875000000000.0,
  "token": "3.69\\times 10^{13}"
 },
 "PHY-BX3-015-B-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-015-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 3e-06,
   "q2": 8e-06,
   "r": 0.2
  },
  "expect": 5.399999999999999,
  "token": "5.4"
 },
 "PHY-BX3-015-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.4
  },
  "expect": 449999.9999999999,
  "token": "4.5\\times 10^{5}"
 },
 "PHY-BX3-015-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1518750.0,
   "b": 189843.75
  },
  "expect": 1328906.25,
  "token": "1.33\\times 10^{6}"
 },
 "PHY-BX3-015-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09,
   "b": 0.08
  },
  "expect": 1.125,
  "token": "1.125"
 },
 "PHY-BX3-015-C-01": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-015-C-02": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-015-C-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 9
  },
  "expect": 0.4444444444444444,
  "token": "0.444"
 },
 "PHY-BX3-015-C-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-015-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01,
   "b": 1000.0
  },
  "expect": 1e-05,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-015-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.6e-06
  },
  "expect": 22500000000000.0,
  "token": "2.25\\times 10^{13}"
 },
 "PHY-BX3-015-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 25000.0,
   "m": 0.0015
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-015-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.5e-06,
   "b": 4
  },
  "expect": 1.125e-06,
  "token": "1.125"
 },
 "PHY-BX3-016-A-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 9e-06,
   "r": 0.4
  },
  "expect": 506249.9999999999,
  "token": "5.06\\times 10^{5}"
 },
 "PHY-BX3-016-A-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.006,
   "q": 2.4999999999999998e-06
  },
  "expect": 2400.0000000000005,
  "token": "2400"
 },
 "PHY-BX3-016-A-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.8e-06
  },
  "expect": 30000000000000.0,
  "token": "3\\times 10^{13}"
 },
 "PHY-BX3-016-A-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-016-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.15
  },
  "expect": 2.4999999999999996,
  "token": "2.5"
 },
 "PHY-BX3-016-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.5
  },
  "expect": 144000.0,
  "token": "1.44\\times 10^{5}"
 },
 "PHY-BX3-016-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1619999.9999999998,
   "b": 121500.0
  },
  "expect": 1498499.9999999998,
  "token": "1.5\\times 10^{6}"
 },
 "PHY-BX3-016-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.075,
   "b": 0.04
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-016-B-01": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-016-B-02": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-016-B-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 7,
   "b": 36
  },
  "expect": 0.19444444444444445,
  "token": "0.194"
 },
 "PHY-BX3-016-B-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-016-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.007,
   "b": 1000.0
  },
  "expect": 7e-06,
  "token": "7\\times 10^{-6}"
 },
 "PHY-BX3-016-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.6999999999999997e-06
  },
  "expect": 23125000000000.0,
  "token": "2.31\\times 10^{13}"
 },
 "PHY-BX3-016-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 15000.0,
   "m": 0.004
  },
  "expect": 9.375,
  "token": "9.375"
 },
 "PHY-BX3-016-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-016-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.02
  },
  "expect": 2.4999999999999996,
  "token": "2.5"
 },
 "PHY-BX3-016-C-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-016-C-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 3e-06,
   "E": 25000.0,
   "m": 0.004
  },
  "expect": 18.75,
  "token": "18.75"
 },
 "PHY-BX3-016-C-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-016-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 5,
   "b": 36
  },
  "expect": 0.1388888888888889,
  "token": "0.139"
 },
 "PHY-BX3-016-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01732050807568877,
   "b": 40000.0
  },
  "expect": 4.3301270189221923e-07,
  "token": "4.33\\times 10^{-7}"
 },
 "PHY-BX3-016-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 56.24999999999999
  },
  "expect": 10.606601717798211,
  "token": "10.607"
 },
 "PHY-BX3-016-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1200000.0
  },
  "expect": 2400000.0,
  "token": "2.4\\times 10^{6}"
 },
 "PHY-BX3-017-A-01": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-017-A-02": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-017-A-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 25
  },
  "expect": 2.56,
  "token": "2.56"
 },
 "PHY-BX3-017-A-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-017-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.006,
   "b": 2500.0
  },
  "expect": 2.4e-06,
  "token": "2.4\\times 10^{-6}"
 },
 "PHY-BX3-017-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6e-06
  },
  "expect": 37500000000000.0,
  "token": "3.75\\times 10^{13}"
 },
 "PHY-BX3-017-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 20000.0,
   "m": 0.0025
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-017-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2e-06,
   "b": 4
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-017-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.05
  },
  "expect": 0.9999999999999999,
  "token": "1"
 },
 "PHY-BX3-017-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1200000.0
  },
  "expect": 2400000.0,
  "token": "2.4\\times 10^{6}"
 },
 "PHY-BX3-017-B-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 50000.0,
   "m": 0.004
  },
  "expect": 24.999999999999996,
  "token": "25"
 },
 "PHY-BX3-017-B-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-017-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 9
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-017-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.011547005383792514,
   "b": 60000.0
  },
  "expect": 1.9245008972987523e-07,
  "token": "1.92\\times 10^{-7}"
 },
 "PHY-BX3-017-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 67.5
  },
  "expect": 11.61895003862225,
  "token": "11.619"
 },
 "PHY-BX3-017-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1799999.9999999995
  },
  "expect": 3599999.999999999,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-017-C-01": {
  "kind": "fixed",
  "token": "处于静电平衡的导体内部场"
 },
 "PHY-BX3-017-C-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1e-06,
   "q2": 2e-06,
   "r": 0.25
  },
  "expect": 0.288,
  "token": "0.288"
 },
 "PHY-BX3-017-C-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.2
  },
  "expect": 899999.9999999998,
  "token": "9\\times 10^{5}"
 },
 "PHY-BX3-017-C-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-017-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 4e-06,
   "r": 0.15
  },
  "expect": 3.9999999999999996,
  "token": "4"
 },
 "PHY-BX3-017-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.2e-06,
   "r": 0.12
  },
  "expect": 750000.0,
  "token": "7.5\\times 10^{5}"
 },
 "PHY-BX3-017-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1518750.0,
   "b": 158203.12499999997
  },
  "expect": 1360546.875,
  "token": "1.36\\times 10^{6}"
 },
 "PHY-BX3-017-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12499999999999999,
   "b": 0.05
  },
  "expect": 2.4999999999999996,
  "token": "2.5"
 },
 "PHY-BX3-018-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.030000000000000002,
   "b": 0.1
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-018-A-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-018-A-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 20000.0,
   "m": 0.0015
  },
  "expect": 66.66666666666666,
  "token": "66.667"
 },
 "PHY-BX3-018-A-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-018-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 16
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-018-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.009999999999999998,
   "b": 50000.0
  },
  "expect": 1.9999999999999996e-07,
  "token": "2\\times 10^{-7}"
 },
 "PHY-BX3-018-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 135.0
  },
  "expect": 16.431676725154983,
  "token": "16.432"
 },
 "PHY-BX3-018-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 864000.0
  },
  "expect": 1728000.0,
  "token": "1.73\\times 10^{6}"
 },
 "PHY-BX3-018-B-01": {
  "kind": "fixed",
  "token": "处于静电平衡的导体内部场"
 },
 "PHY-BX3-018-B-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1e-06,
   "q2": 3e-06,
   "r": 0.2
  },
  "expect": 0.6749999999999998,
  "token": "0.675"
 },
 "PHY-BX3-018-B-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.15
  },
  "expect": 1600000.0,
  "token": "1.6\\times 10^{6}"
 },
 "PHY-BX3-018-B-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-018-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 2e-06,
   "r": 0.3
  },
  "expect": 0.9999999999999999,
  "token": "1"
 },
 "PHY-BX3-018-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.25
  },
  "expect": 1152000.0,
  "token": "1.15\\times 10^{6}"
 },
 "PHY-BX3-018-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 900000.0000000001,
   "b": 84375.00000000001
  },
  "expect": 815625.0000000001,
  "token": "8.16\\times 10^{5}"
 },
 "PHY-BX3-018-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.04
  },
  "expect": 1.2499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-018-C-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.009000000000000001,
   "q": 3e-06
  },
  "expect": 3000.0000000000005,
  "token": "3000"
 },
 "PHY-BX3-018-C-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2e-06
  },
  "expect": 12500000000000.0,
  "token": "1.25\\times 10^{13}"
 },
 "PHY-BX3-018-C-03": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-018-C-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-018-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.012,
   "b": 1500.0
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-018-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.1e-06
  },
  "expect": 25625000000000.0,
  "token": "2.56\\times 10^{13}"
 },
 "PHY-BX3-018-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 10000.0,
   "m": 0.004
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-018-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.5e-06,
   "b": 4
  },
  "expect": 8.75e-07,
  "token": "0.875"
 },
 "PHY-BX3-019-A-01": {
  "kind": "fixed",
  "token": "处于静电平衡的导体内部场"
 },
 "PHY-BX3-019-A-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.4
  },
  "expect": 0.8437499999999997,
  "token": "0.844"
 },
 "PHY-BX3-019-A-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 6e-06,
   "r": 0.1
  },
  "expect": 5399999.999999999,
  "token": "5.4\\times 10^{6}"
 },
 "PHY-BX3-019-A-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-019-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2e-06,
   "q2": 4e-06,
   "r": 0.2
  },
  "expect": 1.7999999999999996,
  "token": "1.8"
 },
 "PHY-BX3-019-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.4
  },
  "expect": 84374.99999999999,
  "token": "8.44\\times 10^{4}"
 },
 "PHY-BX3-019-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 2700000.0000000005,
   "b": 225000.00000000003
  },
  "expect": 2475000.0000000005,
  "token": "2.48\\times 10^{6}"
 },
 "PHY-BX3-019-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09999999999999999,
   "b": 0.02
  },
  "expect": 4.999999999999999,
  "token": "5"
 },
 "PHY-BX3-019-B-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.003,
   "q": 1e-06
  },
  "expect": 3000.0,
  "token": "3000"
 },
 "PHY-BX3-019-B-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.9e-06
  },
  "expect": 24375000000000.0,
  "token": "2.44\\times 10^{13}"
 },
 "PHY-BX3-019-B-03": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-019-B-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-019-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.004,
   "b": 2000.0
  },
  "expect": 2e-06,
  "token": "2\\times 10^{-6}"
 },
 "PHY-BX3-019-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.7e-06
  },
  "expect": 29375000000000.0,
  "token": "2.94\\times 10^{13}"
 },
 "PHY-BX3-019-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 25000.0,
   "m": 0.001
  },
  "expect": 24.999999999999996,
  "token": "25"
 },
 "PHY-BX3-019-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4e-06,
   "b": 4
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-019-C-01": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-019-C-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 16,
   "b": 16
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-019-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.19999999999999998,
   "b": 0.04
  },
  "expect": 4.999999999999999,
  "token": "5"
 },
 "PHY-BX3-019-C-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-019-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 9
  },
  "expect": 0.4444444444444444,
  "token": "0.444"
 },
 "PHY-BX3-019-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 40000.0
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25\\times 10^{-6}"
 },
 "PHY-BX3-019-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 224.99999999999994
  },
  "expect": 21.213203435596423,
  "token": "21.213"
 },
 "PHY-BX3-019-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 576000.0
  },
  "expect": 1152000.0,
  "token": "1.15\\times 10^{6}"
 },
 "PHY-BX3-020-A-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.003,
   "q": 2.4999999999999998e-06
  },
  "expect": 1200.0000000000002,
  "token": "1200"
 },
 "PHY-BX3-020-A-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.9e-06
  },
  "expect": 24375000000000.0,
  "token": "2.44\\times 10^{13}"
 },
 "PHY-BX3-020-A-03": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-020-A-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-020-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.008,
   "b": 1000.0
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-020-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.2e-06
  },
  "expect": 45000000000000.0,
  "token": "4.5\\times 10^{13}"
 },
 "PHY-BX3-020-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 10000.0,
   "m": 0.002
  },
  "expect": 12.499999999999998,
  "token": "12.5"
 },
 "PHY-BX3-020-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2e-06,
   "b": 4
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-020-B-01": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-020-B-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 6,
   "b": 9
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-020-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.030000000000000002,
   "b": 0.02
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-020-B-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-020-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 2,
   "b": 9
  },
  "expect": 0.2222222222222222,
  "token": "0.222"
 },
 "PHY-BX3-020-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.011547005383792514,
   "b": 30000.0
  },
  "expect": 3.8490017945975045e-07,
  "token": "3.85\\times 10^{-7}"
 },
 "PHY-BX3-020-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 56.24999999999999
  },
  "expect": 10.606601717798211,
  "token": "10.607"
 },
 "PHY-BX3-020-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 864000.0
  },
  "expect": 1728000.0,
  "token": "1.73\\times 10^{6}"
 },
 "PHY-BX3-020-C-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-020-C-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 40000.0,
   "m": 0.001
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-020-C-03": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-020-C-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-020-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 1.5e-06,
   "r": 0.1
  },
  "expect": 5.399999999999999,
  "token": "5.4"
 },
 "PHY-BX3-020-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.12
  },
  "expect": 3124999.9999999995,
  "token": "3.12\\times 10^{6}"
 },
 "PHY-BX3-020-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1350000.0000000002,
   "b": 450000.00000000006
  },
  "expect": 900000.0000000002,
  "token": "9\\times 10^{5}"
 },
 "PHY-BX3-020-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04,
   "b": 0.04
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-021-A-01": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-021-A-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 100,
   "b": 9
  },
  "expect": 11.11111111111111,
  "token": "11.111"
 },
 "PHY-BX3-021-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09,
   "b": 0.1
  },
  "expect": 0.8999999999999999,
  "token": "0.9"
 },
 "PHY-BX3-021-A-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-021-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 9
  },
  "expect": 0.4444444444444444,
  "token": "0.444"
 },
 "PHY-BX3-021-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014999999999999998,
   "b": 60000.0
  },
  "expect": 2.4999999999999994e-07,
  "token": "2.5\\times 10^{-7}"
 },
 "PHY-BX3-021-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 112.49999999999997
  },
  "expect": 14.999999999999998,
  "token": "15"
 },
 "PHY-BX3-021-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1152000.0
  },
  "expect": 2304000.0,
  "token": "2.3\\times 10^{6}"
 },
 "PHY-BX3-021-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 288000.0
  },
  "expect": 576000.0,
  "token": "5.76\\times 10^{5}"
 },
 "PHY-BX3-021-B-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 40000.0,
   "m": 0.004
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-021-B-03": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-021-B-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-021-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.2
  },
  "expect": 1.6874999999999993,
  "token": "1.687"
 },
 "PHY-BX3-021-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.1
  },
  "expect": 2249999.999999999,
  "token": "2.25\\times 10^{6}"
 },
 "PHY-BX3-021-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1800000.0000000002,
   "b": 21093.750000000004
  },
  "expect": 1778906.2500000002,
  "token": "1.78\\times 10^{6}"
 },
 "PHY-BX3-021-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.16,
   "b": 0.02
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-021-C-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 4e-06,
   "r": 0.15
  },
  "expect": 7.999999999999999,
  "token": "8"
 },
 "PHY-BX3-021-C-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.2
  },
  "expect": 224999.99999999994,
  "token": "2.25\\times 10^{5}"
 },
 "PHY-BX3-021-C-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.01,
   "q": 1.5e-06
  },
  "expect": 6666.666666666667,
  "token": "6666.667"
 },
 "PHY-BX3-021-C-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-021-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.007,
   "b": 2500.0
  },
  "expect": 2.8e-06,
  "token": "2.8\\times 10^{-6}"
 },
 "PHY-BX3-021-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.1e-06
  },
  "expect": 6875000000000.001,
  "token": "6.88\\times 10^{12}"
 },
 "PHY-BX3-021-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 20000.0,
   "m": 0.002
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-021-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.5e-06,
   "b": 4
  },
  "expect": 1.125e-06,
  "token": "1.125"
 },
 "PHY-BX3-022-A-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-022-A-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 10000.0,
   "m": 0.005
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-022-A-03": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-022-A-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-022-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 1.5e-06,
   "r": 0.25
  },
  "expect": 1.296,
  "token": "1.296"
 },
 "PHY-BX3-022-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.25
  },
  "expect": 288000.0,
  "token": "2.88\\times 10^{5}"
 },
 "PHY-BX3-022-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 900000.0000000001,
   "b": 56250.00000000001
  },
  "expect": 843750.0000000001,
  "token": "8.44\\times 10^{5}"
 },
 "PHY-BX3-022-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09,
   "b": 0.1
  },
  "expect": 0.8999999999999999,
  "token": "0.9"
 },
 "PHY-BX3-022-B-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 8e-06,
   "r": 0.12
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-022-B-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.25
  },
  "expect": 1152000.0,
  "token": "1.15\\times 10^{6}"
 },
 "PHY-BX3-022-B-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.002,
   "q": 6e-06
  },
  "expect": 333.3333333333333,
  "token": "333.333"
 },
 "PHY-BX3-022-B-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-022-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.004,
   "b": 1000.0
  },
  "expect": 4e-06,
  "token": "4\\times 10^{-6}"
 },
 "PHY-BX3-022-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.4e-06
  },
  "expect": 15000000000000.0,
  "token": "1.5\\times 10^{13}"
 },
 "PHY-BX3-022-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 40000.0,
   "m": 0.002
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-022-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-022-C-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.6999999999999998e-06
  },
  "expect": 10625000000000.0,
  "token": "1.06\\times 10^{13}"
 },
 "PHY-BX3-022-C-02": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-022-C-03": {
  "kind": "fixed",
  "token": "匀强电场的电场线是疏密均"
 },
 "PHY-BX3-022-C-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-022-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 25
  },
  "expect": 1.44,
  "token": "1.44"
 },
 "PHY-BX3-022-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.028867513459481287,
   "b": 20000.0
  },
  "expect": 1.4433756729740645e-06,
  "token": "1.44\\times 10^{-6}"
 },
 "PHY-BX3-022-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 112.49999999999997
  },
  "expect": 14.999999999999998,
  "token": "15"
 },
 "PHY-BX3-022-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1600000.0
  },
  "expect": 3200000.0,
  "token": "3.2\\times 10^{6}"
 },
 "PHY-BX3-023-A-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 4e-06,
   "r": 0.3
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-023-A-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.25
  },
  "expect": 576000.0,
  "token": "5.76\\times 10^{5}"
 },
 "PHY-BX3-023-A-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.06,
   "q": 4.9999999999999996e-06
  },
  "expect": 12000,
  "token": "12000"
 },
 "PHY-BX3-023-A-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-023-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.012,
   "b": 3000.0
  },
  "expect": 4e-06,
  "token": "4\\times 10^{-6}"
 },
 "PHY-BX3-023-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.1e-06
  },
  "expect": 13125000000000.0,
  "token": "1.31\\times 10^{13}"
 },
 "PHY-BX3-023-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 10000.0,
   "m": 0.0015
  },
  "expect": 6.666666666666667,
  "token": "6.667"
 },
 "PHY-BX3-023-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2e-06,
   "b": 4
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-023-B-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.1e-06
  },
  "expect": 25625000000000.0,
  "token": "2.56\\times 10^{13}"
 },
 "PHY-BX3-023-B-02": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-023-B-03": {
  "kind": "fixed",
  "token": "匀强电场的电场线是疏密均"
 },
 "PHY-BX3-023-B-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-023-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 5,
   "b": 25
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-023-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.019999999999999997,
   "b": 50000.0
  },
  "expect": 3.9999999999999993e-07,
  "token": "4\\times 10^{-7}"
 },
 "PHY-BX3-023-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 96.0
  },
  "expect": 13.856406460551018,
  "token": "13.856"
 },
 "PHY-BX3-023-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 899999.9999999998
  },
  "expect": 1799999.9999999995,
  "token": "1.8\\times 10^{6}"
 },
 "PHY-BX3-023-C-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 9
  },
  "expect": 7.111111111111111,
  "token": "7.111"
 },
 "PHY-BX3-023-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04,
   "b": 0.05
  },
  "expect": 0.7999999999999999,
  "token": "0.8"
 },
 "PHY-BX3-023-C-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-023-C-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-023-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 3e-06,
   "q2": 3e-06,
   "r": 0.25
  },
  "expect": 1.296,
  "token": "1.296"
 },
 "PHY-BX3-023-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 9.999999999999999e-06,
   "r": 0.12
  },
  "expect": 6249999.999999999,
  "token": "6.25\\times 10^{6}"
 },
 "PHY-BX3-023-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 450000.00000000006,
   "b": 56250.00000000001
  },
  "expect": 393750.00000000006,
  "token": "3.94\\times 10^{5}"
 },
 "PHY-BX3-023-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24999999999999997,
   "b": 0.02
  },
  "expect": 12.499999999999998,
  "token": "12.5"
 },
 "PHY-BX3-024-A-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.899999999999999e-06
  },
  "expect": 36875000000000.0,
  "token": "3.69\\times 10^{13}"
 },
 "PHY-BX3-024-A-02": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-024-A-03": {
  "kind": "fixed",
  "token": "匀强电场的电场线是疏密均"
 },
 "PHY-BX3-024-A-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-024-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 16
  },
  "expect": 5.0625,
  "token": "5.062"
 },
 "PHY-BX3-024-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.08660254037844384,
   "b": 60000.0
  },
  "expect": 1.443375672974064e-06,
  "token": "1.44\\times 10^{-6}"
 },
 "PHY-BX3-024-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 134.99999999999997
  },
  "expect": 16.431676725154983,
  "token": "16.432"
 },
 "PHY-BX3-024-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1999999.9999999998
  },
  "expect": 3999999.9999999995,
  "token": "4\\times 10^{6}"
 },
 "PHY-BX3-024-B-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 5,
   "b": 25
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-024-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24999999999999997,
   "b": 0.04
  },
  "expect": 6.249999999999999,
  "token": "6.25"
 },
 "PHY-BX3-024-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 674999.9999999999
  },
  "expect": 1349999.9999999998,
  "token": "1.35\\times 10^{6}"
 },
 "PHY-BX3-024-B-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-024-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 1.5e-06,
   "r": 0.3
  },
  "expect": 0.37499999999999994,
  "token": "0.375"
 },
 "PHY-BX3-024-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.3
  },
  "expect": 300000.0,
  "token": "3\\times 10^{5}"
 },
 "PHY-BX3-024-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 3600000.0000000005,
   "b": 112500.00000000001
  },
  "expect": 3487500.0000000005,
  "token": "3.49\\times 10^{6}"
 },
 "PHY-BX3-024-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.18,
   "b": 0.025
  },
  "expect": 7.199999999999999,
  "token": "7.2"
 },
 "PHY-BX3-024-C-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 20000.0,
   "m": 0.001
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-024-C-02": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-024-C-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.2
  },
  "expect": 2.2499999999999996,
  "token": "2.25"
 },
 "PHY-BX3-024-C-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-024-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.005,
   "b": 2000.0
  },
  "expect": 2.5e-06,
  "token": "2.5\\times 10^{-6}"
 },
 "PHY-BX3-024-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.5999999999999997e-06
  },
  "expect": 16249999999999.998,
  "token": "1.62\\times 10^{13}"
 },
 "PHY-BX3-024-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 15000.0,
   "m": 0.0015
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-024-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-025-A-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 100,
   "b": 16
  },
  "expect": 6.25,
  "token": "6.25"
 },
 "PHY-BX3-025-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.02,
   "b": 0.04
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-025-A-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-025-A-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-025-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 2e-06,
   "r": 0.3
  },
  "expect": 0.49999999999999994,
  "token": "0.5"
 },
 "PHY-BX3-025-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.1
  },
  "expect": 7199999.999999998,
  "token": "7.2\\times 10^{6}"
 },
 "PHY-BX3-025-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1350000.0000000002,
   "b": 112500.00000000001
  },
  "expect": 1237500.0000000002,
  "token": "1.24\\times 10^{6}"
 },
 "PHY-BX3-025-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.08,
   "b": 0.02
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-025-B-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 50000.0,
   "m": 0.0015
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-025-B-02": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-025-B-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 1e-06,
   "r": 0.4
  },
  "expect": 0.4499999999999999,
  "token": "0.45"
 },
 "PHY-BX3-025-B-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-025-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.009000000000000001,
   "b": 1500.0
  },
  "expect": 6.000000000000001e-06,
  "token": "6\\times 10^{-6}"
 },
 "PHY-BX3-025-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.9e-06
  },
  "expect": 24375000000000.0,
  "token": "2.44\\times 10^{13}"
 },
 "PHY-BX3-025-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 15000.0,
   "m": 0.0015
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-025-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-025-C-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.4
  },
  "expect": 168749.99999999997,
  "token": "1.69\\times 10^{5}"
 },
 "PHY-BX3-025-C-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.003,
   "q": 1.5e-06
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-025-C-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.5e-06
  },
  "expect": 34375000000000.0,
  "token": "3.44\\times 10^{13}"
 },
 "PHY-BX3-025-C-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-025-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 36
  },
  "expect": 0.1111111111111111,
  "token": "0.111"
 },
 "PHY-BX3-025-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.08660254037844384,
   "b": 20000.0
  },
  "expect": 4.330127018922192e-06,
  "token": "4.33\\times 10^{-6}"
 },
 "PHY-BX3-025-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 149.99999999999997
  },
  "expect": 17.32050807568877,
  "token": "17.321"
 },
 "PHY-BX3-025-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 3200000.0
  },
  "expect": 6400000.0,
  "token": "6.4\\times 10^{6}"
 },
 "PHY-BX3-026-A-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 3e-06,
   "E": 30000.0,
   "m": 0.002
  },
  "expect": 45.0,
  "token": "45"
 },
 "PHY-BX3-026-A-02": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-026-A-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 4e-06,
   "r": 0.1
  },
  "expect": 28.799999999999994,
  "token": "28.8"
 },
 "PHY-BX3-026-A-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-026-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.003,
   "b": 1500.0
  },
  "expect": 2e-06,
  "token": "2\\times 10^{-6}"
 },
 "PHY-BX3-026-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.1e-06
  },
  "expect": 50625000000000.01,
  "token": "5.06\\times 10^{13}"
 },
 "PHY-BX3-026-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 10000.0,
   "m": 0.002
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-026-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-026-B-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.25
  },
  "expect": 144000.0,
  "token": "1.44\\times 10^{5}"
 },
 "PHY-BX3-026-B-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.007,
   "q": 1e-06
  },
  "expect": 7000.000000000001,
  "token": "7000"
 },
 "PHY-BX3-026-B-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.799999999999999e-06
  },
  "expect": 42500000000000.0,
  "token": "4.25\\times 10^{13}"
 },
 "PHY-BX3-026-B-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-026-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 3,
   "b": 9
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-026-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01732050807568877,
   "b": 80000.0
  },
  "expect": 2.1650635094610962e-07,
  "token": "2.17\\times 10^{-7}"
 },
 "PHY-BX3-026-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 281.24999999999994
  },
  "expect": 23.717082451262844,
  "token": "23.717"
 },
 "PHY-BX3-026-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1152000.0
  },
  "expect": 2304000.0,
  "token": "2.3\\times 10^{6}"
 },
 "PHY-BX3-026-C-01": {
  "kind": "fixed",
  "token": "导体导电是因为内部有大量"
 },
 "PHY-BX3-026-C-02": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-026-C-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 4
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-026-C-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-026-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.1
  },
  "expect": 11.249999999999995,
  "token": "11.25"
 },
 "PHY-BX3-026-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.2
  },
  "expect": 1124999.9999999995,
  "token": "1.12\\times 10^{6}"
 },
 "PHY-BX3-026-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 900000.0000000001,
   "b": 70312.5
  },
  "expect": 829687.5000000001,
  "token": "8.3\\times 10^{5}"
 },
 "PHY-BX3-026-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.0375,
   "b": 0.05
  },
  "expect": 0.7499999999999999,
  "token": "0.75"
 },
 "PHY-BX3-027-A-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 9e-06,
   "r": 0.15
  },
  "expect": 3600000.0,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-027-A-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.004,
   "q": 6e-06
  },
  "expect": 666.6666666666666,
  "token": "666.667"
 },
 "PHY-BX3-027-A-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1e-06
  },
  "expect": 6250000000000.0,
  "token": "6.25\\times 10^{12}"
 },
 "PHY-BX3-027-A-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-027-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 6,
   "b": 16
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-027-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.1039230484541326,
   "b": 25000.0
  },
  "expect": 4.156921938165304e-06,
  "token": "4.16\\times 10^{-6}"
 },
 "PHY-BX3-027-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 135.0
  },
  "expect": 16.431676725154983,
  "token": "16.432"
 },
 "PHY-BX3-027-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 249999.99999999997
  },
  "expect": 499999.99999999994,
  "token": "5\\times 10^{5}"
 },
 "PHY-BX3-027-B-01": {
  "kind": "fixed",
  "token": "导体导电是因为内部有大量"
 },
 "PHY-BX3-027-B-02": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-027-B-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-027-B-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-027-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 6e-06,
   "r": 0.3
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-027-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.5
  },
  "expect": 89999.99999999999,
  "token": "9\\times 10^{4}"
 },
 "PHY-BX3-027-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 2025000.0,
   "b": 63281.25
  },
  "expect": 1961718.75,
  "token": "1.96\\times 10^{6}"
 },
 "PHY-BX3-027-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.19999999999999998,
   "b": 0.025
  },
  "expect": 7.999999999999999,
  "token": "8"
 },
 "PHY-BX3-027-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.02,
   "b": 0.05
  },
  "expect": 0.39999999999999997,
  "token": "0.4"
 },
 "PHY-BX3-027-C-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-027-C-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 15000.0,
   "m": 0.0025
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-027-C-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-027-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.015,
   "b": 3000.0
  },
  "expect": 4.9999999999999996e-06,
  "token": "5\\times 10^{-6}"
 },
 "PHY-BX3-027-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.2e-06
  },
  "expect": 26250000000000.0,
  "token": "2.62\\times 10^{13}"
 },
 "PHY-BX3-027-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 40000.0,
   "m": 0.002
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-027-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-028-A-01": {
  "kind": "fixed",
  "token": "导体导电是因为内部有大量"
 },
 "PHY-BX3-028-A-02": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-028-A-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 16
  },
  "expect": 0.5625,
  "token": "0.562"
 },
 "PHY-BX3-028-A-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-028-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 4e-06,
   "r": 0.15
  },
  "expect": 12.799999999999999,
  "token": "12.8"
 },
 "PHY-BX3-028-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.2
  },
  "expect": 1799999.9999999995,
  "token": "1.8\\times 10^{6}"
 },
 "PHY-BX3-028-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 972000.0,
   "b": 81000.0
  },
  "expect": 891000.0,
  "token": "8.91\\times 10^{5}"
 },
 "PHY-BX3-028-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24,
   "b": 0.04
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-028-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01,
   "b": 0.05
  },
  "expect": 0.19999999999999998,
  "token": "0.2"
 },
 "PHY-BX3-028-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1439999.9999999998
  },
  "expect": 2879999.9999999995,
  "token": "2.88\\times 10^{6}"
 },
 "PHY-BX3-028-B-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 25000.0,
   "m": 0.0015
  },
  "expect": 66.66666666666666,
  "token": "66.667"
 },
 "PHY-BX3-028-B-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-028-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.002,
   "b": 2000.0
  },
  "expect": 1e-06,
  "token": "1\\times 10^{-6}"
 },
 "PHY-BX3-028-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.6e-06
  },
  "expect": 28750000000000.0,
  "token": "2.88\\times 10^{13}"
 },
 "PHY-BX3-028-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 10000.0,
   "m": 0.001
  },
  "expect": 24.999999999999996,
  "token": "25"
 },
 "PHY-BX3-028-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-028-C-01": {
  "kind": "fixed",
  "token": "导体靠近带电体时，近端感"
 },
 "PHY-BX3-028-C-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 8e-06,
   "r": 0.4
  },
  "expect": 1.1249999999999996,
  "token": "1.125"
 },
 "PHY-BX3-028-C-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.1
  },
  "expect": 1349999.9999999998,
  "token": "1.35\\times 10^{6}"
 },
 "PHY-BX3-028-C-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-028-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 9
  },
  "expect": 7.111111111111111,
  "token": "7.111"
 },
 "PHY-BX3-028-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.1039230484541326,
   "b": 80000.0
  },
  "expect": 1.2990381056766574e-06,
  "token": "1.3\\times 10^{-6}"
 },
 "PHY-BX3-028-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 108.0
  },
  "expect": 14.696938456699069,
  "token": "14.697"
 },
 "PHY-BX3-028-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 600000.0
  },
  "expect": 1200000.0,
  "token": "1.2\\times 10^{6}"
 },
 "PHY-BX3-029-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.02
  },
  "expect": 2.4999999999999996,
  "token": "2.5"
 },
 "PHY-BX3-029-A-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-029-A-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 20000.0,
   "m": 0.001
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-029-A-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-029-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01,
   "b": 1500.0
  },
  "expect": 6.666666666666667e-06,
  "token": "6.67\\times 10^{-6}"
 },
 "PHY-BX3-029-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.899999999999999e-06
  },
  "expect": 36875000000000.0,
  "token": "3.69\\times 10^{13}"
 },
 "PHY-BX3-029-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 40000.0,
   "m": 0.001
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-029-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4e-06,
   "b": 4
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-029-B-01": {
  "kind": "fixed",
  "token": "导体靠近带电体时，近端感"
 },
 "PHY-BX3-029-B-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2e-06,
   "q2": 1.5e-06,
   "r": 0.12
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-029-B-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.1
  },
  "expect": 3599999.999999999,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-029-B-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-029-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 8,
   "b": 36
  },
  "expect": 0.2222222222222222,
  "token": "0.222"
 },
 "PHY-BX3-029-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.024999999999999998,
   "b": 60000.0
  },
  "expect": 4.166666666666666e-07,
  "token": "4.17\\times 10^{-7}"
 },
 "PHY-BX3-029-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 67.5
  },
  "expect": 11.61895003862225,
  "token": "11.619"
 },
 "PHY-BX3-029-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1152000.0
  },
  "expect": 2304000.0,
  "token": "2.3\\times 10^{6}"
 },
 "PHY-BX3-029-C-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.019999999999999997,
   "q": 2.4999999999999998e-06
  },
  "expect": 8000,
  "token": "8000"
 },
 "PHY-BX3-029-C-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.6e-06
  },
  "expect": 47500000000000.0,
  "token": "4.75\\times 10^{13}"
 },
 "PHY-BX3-029-C-03": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子在物"
 },
 "PHY-BX3-029-C-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-029-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 4e-06,
   "r": 0.1
  },
  "expect": 17.999999999999993,
  "token": "18"
 },
 "PHY-BX3-029-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.25
  },
  "expect": 144000.0,
  "token": "1.44\\times 10^{5}"
 },
 "PHY-BX3-029-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 5400000.000000001,
   "b": 225000.00000000003
  },
  "expect": 5175000.000000001,
  "token": "5.18\\times 10^{6}"
 },
 "PHY-BX3-029-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.3,
   "b": 0.04
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-030-A-01": {
  "kind": "fixed",
  "token": "导体靠近带电体时，近端感"
 },
 "PHY-BX3-030-A-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1e-06,
   "q2": 6e-06,
   "r": 0.12
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-030-A-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.4
  },
  "expect": 449999.9999999999,
  "token": "4.5\\times 10^{5}"
 },
 "PHY-BX3-030-A-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-030-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 16
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-030-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.011547005383792514,
   "b": 25000.0
  },
  "expect": 4.6188021535170056e-07,
  "token": "4.62\\times 10^{-7}"
 },
 "PHY-BX3-030-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 374.99999999999994
  },
  "expect": 27.386127875258303,
  "token": "27.386"
 },
 "PHY-BX3-030-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 3200000.0
  },
  "expect": 6400000.0,
  "token": "6.4\\times 10^{6}"
 },
 "PHY-BX3-030-B-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.012,
   "q": 4.9999999999999996e-06
  },
  "expect": 2400.0000000000005,
  "token": "2400"
 },
 "PHY-BX3-030-B-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.2e-06
  },
  "expect": 13750000000000.002,
  "token": "1.38\\times 10^{13}"
 },
 "PHY-BX3-030-B-03": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子在物"
 },
 "PHY-BX3-030-B-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-030-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1e-06,
   "q2": 7e-06,
   "r": 0.12
  },
  "expect": 4.375,
  "token": "4.375"
 },
 "PHY-BX3-030-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.4
  },
  "expect": 281249.9999999999,
  "token": "2.81\\times 10^{5}"
 },
 "PHY-BX3-030-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1350000.0000000002,
   "b": 84375.00000000001
  },
  "expect": 1265625.0000000002,
  "token": "1.27\\times 10^{6}"
 },
 "PHY-BX3-030-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.19999999999999998,
   "b": 0.025
  },
  "expect": 7.999999999999999,
  "token": "8"
 },
 "PHY-BX3-030-C-01": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-030-C-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 36
  },
  "expect": 1.7777777777777777,
  "token": "1.778"
 },
 "PHY-BX3-030-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.04
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-030-C-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-030-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.012,
   "b": 1000.0
  },
  "expect": 1.2e-05,
  "token": "1.2\\times 10^{-5}"
 },
 "PHY-BX3-030-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.2e-06
  },
  "expect": 38750000000000.0,
  "token": "3.88\\times 10^{13}"
 },
 "PHY-BX3-030-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 15000.0,
   "m": 0.002
  },
  "expect": 11.25,
  "token": "11.25"
 },
 "PHY-BX3-030-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-031-A-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.005,
   "q": 1e-06
  },
  "expect": 5000.0,
  "token": "5000"
 },
 "PHY-BX3-031-A-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.2e-06
  },
  "expect": 13750000000000.002,
  "token": "1.38\\times 10^{13}"
 },
 "PHY-BX3-031-A-03": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子在物"
 },
 "PHY-BX3-031-A-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-031-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.25
  },
  "expect": 1.7999999999999996,
  "token": "1.8"
 },
 "PHY-BX3-031-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.2e-06,
   "r": 0.5
  },
  "expect": 43200.0,
  "token": "4.32\\times 10^{4}"
 },
 "PHY-BX3-031-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 562500.0,
   "b": 21093.750000000004
  },
  "expect": 541406.25,
  "token": "5.41\\times 10^{5}"
 },
 "PHY-BX3-031-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.02
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-031-B-01": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-031-B-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 3,
   "b": 25
  },
  "expect": 0.12,
  "token": "0.12"
 },
 "PHY-BX3-031-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.05
  },
  "expect": 2.9999999999999996,
  "token": "3"
 },
 "PHY-BX3-031-B-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-031-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.009000000000000001,
   "b": 6000.0
  },
  "expect": 1.5e-06,
  "token": "1.5\\times 10^{-6}"
 },
 "PHY-BX3-031-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.4e-06
  },
  "expect": 52500000000000.0,
  "token": "5.25\\times 10^{13}"
 },
 "PHY-BX3-031-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 20000.0,
   "m": 0.004
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-031-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-031-C-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-031-C-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 40000.0,
   "m": 0.005
  },
  "expect": 39.99999999999999,
  "token": "40"
 },
 "PHY-BX3-031-C-03": {
  "kind": "fixed",
  "token": "接地的金属壳既能屏蔽外电"
 },
 "PHY-BX3-031-C-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-031-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 7,
   "b": 16
  },
  "expect": 0.4375,
  "token": "0.438"
 },
 "PHY-BX3-031-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.028867513459481287,
   "b": 60000.0
  },
  "expect": 4.811252243246881e-07,
  "token": "4.81\\times 10^{-7}"
 },
 "PHY-BX3-031-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 960.0
  },
  "expect": 43.81780460041329,
  "token": "43.818"
 },
 "PHY-BX3-031-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1152000.0
  },
  "expect": 2304000.0,
  "token": "2.3\\times 10^{6}"
 },
 "PHY-BX3-032-A-01": {
  "kind": "fixed",
  "token": "只有在电场线为直线且初速"
 },
 "PHY-BX3-032-A-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 25
  },
  "expect": 1.44,
  "token": "1.44"
 },
 "PHY-BX3-032-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.060000000000000005,
   "b": 0.04
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-032-A-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-032-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.0015,
   "b": 1000.0
  },
  "expect": 1.5e-06,
  "token": "1.5\\times 10^{-6}"
 },
 "PHY-BX3-032-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.5e-06
  },
  "expect": 34375000000000.0,
  "token": "3.44\\times 10^{13}"
 },
 "PHY-BX3-032-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 40000.0,
   "m": 0.004
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-032-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.5e-06,
   "b": 4
  },
  "expect": 8.75e-07,
  "token": "0.875"
 },
 "PHY-BX3-032-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 576000.0
  },
  "expect": 1152000.0,
  "token": "1.15\\times 10^{6}"
 },
 "PHY-BX3-032-B-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 3e-06,
   "E": 25000.0,
   "m": 0.005
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-032-B-03": {
  "kind": "fixed",
  "token": "接地的金属壳既能屏蔽外电"
 },
 "PHY-BX3-032-B-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-032-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 25
  },
  "expect": 3.24,
  "token": "3.24"
 },
 "PHY-BX3-032-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.13856406460551016,
   "b": 25000.0
  },
  "expect": 5.542562584220406e-06,
  "token": "5.54\\times 10^{-6}"
 },
 "PHY-BX3-032-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 112.49999999999997
  },
  "expect": 14.999999999999998,
  "token": "15"
 },
 "PHY-BX3-032-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 499999.99999999994
  },
  "expect": 999999.9999999999,
  "token": "1\\times 10^{6}"
 },
 "PHY-BX3-032-C-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 2e-06,
   "r": 0.3
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-032-C-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.5
  },
  "expect": 144000.0,
  "token": "1.44\\times 10^{5}"
 },
 "PHY-BX3-032-C-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.009000000000000001,
   "q": 1e-06
  },
  "expect": 9000.000000000002,
  "token": "9000"
 },
 "PHY-BX3-032-C-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-032-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 3e-06,
   "r": 0.25
  },
  "expect": 1.728,
  "token": "1.728"
 },
 "PHY-BX3-032-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.15
  },
  "expect": 600000.0,
  "token": "6\\times 10^{5}"
 },
 "PHY-BX3-032-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1619999.9999999998,
   "b": 40500.0
  },
  "expect": 1579499.9999999998,
  "token": "1.58\\times 10^{6}"
 },
 "PHY-BX3-032-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.06249999999999999,
   "b": 0.02
  },
  "expect": 3.1249999999999996,
  "token": "3.125"
 },
 "PHY-BX3-033-A-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-033-A-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 80000.0,
   "m": 0.008
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-033-A-03": {
  "kind": "fixed",
  "token": "接地的金属壳既能屏蔽外电"
 },
 "PHY-BX3-033-A-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-033-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-033-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.06928203230275508,
   "b": 25000.0
  },
  "expect": 2.771281292110203e-06,
  "token": "2.77\\times 10^{-6}"
 },
 "PHY-BX3-033-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 90.0
  },
  "expect": 13.416407864998739,
  "token": "13.416"
 },
 "PHY-BX3-033-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1349999.9999999998
  },
  "expect": 2699999.9999999995,
  "token": "2.7\\times 10^{6}"
 },
 "PHY-BX3-033-B-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 6e-06,
   "r": 0.2
  },
  "expect": 3.3749999999999987,
  "token": "3.375"
 },
 "PHY-BX3-033-B-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.15
  },
  "expect": 999999.9999999999,
  "token": "1\\times 10^{6}"
 },
 "PHY-BX3-033-B-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.002,
   "q": 3e-06
  },
  "expect": 666.6666666666666,
  "token": "666.667"
 },
 "PHY-BX3-033-B-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-033-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.5e-06,
   "q2": 8e-06,
   "r": 0.5
  },
  "expect": 1.296,
  "token": "1.296"
 },
 "PHY-BX3-033-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.15
  },
  "expect": 800000.0,
  "token": "8\\times 10^{5}"
 },
 "PHY-BX3-033-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 450000.00000000006,
   "b": 70312.5
  },
  "expect": 379687.50000000006,
  "token": "3.8\\times 10^{5}"
 },
 "PHY-BX3-033-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24999999999999997,
   "b": 0.05
  },
  "expect": 4.999999999999999,
  "token": "5"
 },
 "PHY-BX3-033-C-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.2e-06
  },
  "expect": 51250000000000.0,
  "token": "5.12\\times 10^{13}"
 },
 "PHY-BX3-033-C-02": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-033-C-03": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-033-C-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-033-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.007,
   "b": 1500.0
  },
  "expect": 4.666666666666667e-06,
  "token": "4.67\\times 10^{-6}"
 },
 "PHY-BX3-033-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.3e-06
  },
  "expect": 33125000000000.004,
  "token": "3.31\\times 10^{13}"
 },
 "PHY-BX3-033-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 40000.0,
   "m": 0.0015
  },
  "expect": 53.333333333333336,
  "token": "53.333"
 },
 "PHY-BX3-033-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-034-A-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 6e-06,
   "r": 0.5
  },
  "expect": 0.5399999999999999,
  "token": "0.54"
 },
 "PHY-BX3-034-A-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.15
  },
  "expect": 400000.0,
  "token": "4\\times 10^{5}"
 },
 "PHY-BX3-034-A-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.012,
   "q": 2.4999999999999998e-06
  },
  "expect": 4800.000000000001,
  "token": "4800"
 },
 "PHY-BX3-034-A-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-034-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 6e-06,
   "r": 0.3
  },
  "expect": 1.4999999999999998,
  "token": "1.5"
 },
 "PHY-BX3-034-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.2
  },
  "expect": 562499.9999999998,
  "token": "5.62\\times 10^{5}"
 },
 "PHY-BX3-034-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 2700000.0000000005,
   "b": 168750.00000000003
  },
  "expect": 2531250.0000000005,
  "token": "2.53\\times 10^{6}"
 },
 "PHY-BX3-034-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12,
   "b": 0.04
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-034-B-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.2999999999999996e-06
  },
  "expect": 45625000000000.0,
  "token": "4.56\\times 10^{13}"
 },
 "PHY-BX3-034-B-02": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-034-B-03": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-034-B-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-034-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.008,
   "b": 2000.0
  },
  "expect": 4e-06,
  "token": "4\\times 10^{-6}"
 },
 "PHY-BX3-034-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.2e-06
  },
  "expect": 51250000000000.0,
  "token": "5.12\\times 10^{13}"
 },
 "PHY-BX3-034-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 20000.0,
   "m": 0.002
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-034-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4e-06,
   "b": 4
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-034-C-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 25,
   "b": 9
  },
  "expect": 2.7777777777777777,
  "token": "2.778"
 },
 "PHY-BX3-034-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.08,
   "b": 0.1
  },
  "expect": 0.7999999999999999,
  "token": "0.8"
 },
 "PHY-BX3-034-C-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-034-C-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-034-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 25,
   "b": 9
  },
  "expect": 2.7777777777777777,
  "token": "2.778"
 },
 "PHY-BX3-034-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014999999999999998,
   "b": 30000.0
  },
  "expect": 4.999999999999999e-07,
  "token": "5\\times 10^{-7}"
 },
 "PHY-BX3-034-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 90.0
  },
  "expect": 13.416407864998739,
  "token": "13.416"
 },
 "PHY-BX3-034-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 899999.9999999998
  },
  "expect": 1799999.9999999995,
  "token": "1.8\\times 10^{6}"
 },
 "PHY-BX3-035-A-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.499999999999999e-06
  },
  "expect": 46875000000000.0,
  "token": "4.69\\times 10^{13}"
 },
 "PHY-BX3-035-A-02": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-035-A-03": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-035-A-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-035-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.004999999999999999,
   "b": 1000.0
  },
  "expect": 4.9999999999999996e-06,
  "token": "5\\times 10^{-6}"
 },
 "PHY-BX3-035-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.1e-06
  },
  "expect": 38125000000000.0,
  "token": "3.81\\times 10^{13}"
 },
 "PHY-BX3-035-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 10000.0,
   "m": 0.001
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-035-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4e-06,
   "b": 4
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-035-B-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 2,
   "b": 4
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-035-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.060000000000000005,
   "b": 0.02
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-035-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 864000.0
  },
  "expect": 1728000.0,
  "token": "1.73\\times 10^{6}"
 },
 "PHY-BX3-035-B-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-035-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-035-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.08660254037844384,
   "b": 25000.0
  },
  "expect": 3.4641016151377534e-06,
  "token": "3.46\\times 10^{-6}"
 },
 "PHY-BX3-035-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 149.99999999999997
  },
  "expect": 17.32050807568877,
  "token": "17.321"
 },
 "PHY-BX3-035-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 800000.0
  },
  "expect": 1600000.0,
  "token": "1.6\\times 10^{6}"
 },
 "PHY-BX3-035-C-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 40000.0,
   "m": 0.0025
  },
  "expect": 39.99999999999999,
  "token": "40"
 },
 "PHY-BX3-035-C-02": {
  "kind": "fixed",
  "token": "处于静电平衡的导体内部场"
 },
 "PHY-BX3-035-C-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 4e-06,
   "r": 0.5
  },
  "expect": 0.576,
  "token": "0.576"
 },
 "PHY-BX3-035-C-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-035-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 6e-06,
   "r": 0.1
  },
  "expect": 43.19999999999999,
  "token": "43.2"
 },
 "PHY-BX3-035-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.15
  },
  "expect": 999999.9999999999,
  "token": "1\\times 10^{6}"
 },
 "PHY-BX3-035-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 972000.0,
   "b": 121500.0
  },
  "expect": 850500.0,
  "token": "8.51\\times 10^{5}"
 },
 "PHY-BX3-035-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.05
  },
  "expect": 0.9999999999999999,
  "token": "1"
 },
 "PHY-BX3-036-A-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 25
  },
  "expect": 0.16,
  "token": "0.16"
 },
 "PHY-BX3-036-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.02
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-036-A-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-036-A-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-036-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 25
  },
  "expect": 0.16,
  "token": "0.16"
 },
 "PHY-BX3-036-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.13856406460551016,
   "b": 30000.0
  },
  "expect": 4.618802153517005e-06,
  "token": "4.62\\times 10^{-6}"
 },
 "PHY-BX3-036-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 299.99999999999994
  },
  "expect": 24.494897427831777,
  "token": "24.495"
 },
 "PHY-BX3-036-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 200000.0
  },
  "expect": 400000.0,
  "token": "4\\times 10^{5}"
 },
 "PHY-BX3-036-B-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 3e-06,
   "E": 50000.0,
   "m": 0.005
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-036-B-02": {
  "kind": "fixed",
  "token": "处于静电平衡的导体内部场"
 },
 "PHY-BX3-036-B-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.15
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-036-B-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-036-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 8e-06,
   "r": 0.25
  },
  "expect": 4.608,
  "token": "4.608"
 },
 "PHY-BX3-036-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.2
  },
  "expect": 337499.99999999994,
  "token": "3.37\\times 10^{5}"
 },
 "PHY-BX3-036-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 2025000.0,
   "b": 126562.5
  },
  "expect": 1898437.5,
  "token": "1.9\\times 10^{6}"
 },
 "PHY-BX3-036-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.18,
   "b": 0.02
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-036-C-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.1
  },
  "expect": 4499999.999999998,
  "token": "4.5\\times 10^{6}"
 },
 "PHY-BX3-036-C-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.01,
   "q": 2e-06
  },
  "expect": 5000.0,
  "token": "5000"
 },
 "PHY-BX3-036-C-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.6e-06
  },
  "expect": 28750000000000.0,
  "token": "2.88\\times 10^{13}"
 },
 "PHY-BX3-036-C-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-036-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.019999999999999997,
   "b": 2000.0
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-036-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2e-06
  },
  "expect": 12500000000000.0,
  "token": "1.25\\times 10^{13}"
 },
 "PHY-BX3-036-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 25000.0,
   "m": 0.002
  },
  "expect": 12.499999999999998,
  "token": "12.5"
 },
 "PHY-BX3-036-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2.4999999999999998e-06,
   "b": 4
  },
  "expect": 6.249999999999999e-07,
  "token": "0.625"
 },
 "PHY-BX3-037-A-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 30000.0,
   "m": 0.002
  },
  "expect": 22.5,
  "token": "22.5"
 },
 "PHY-BX3-037-A-02": {
  "kind": "fixed",
  "token": "处于静电平衡的导体内部场"
 },
 "PHY-BX3-037-A-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 3e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.3
  },
  "expect": 0.7499999999999999,
  "token": "0.75"
 },
 "PHY-BX3-037-A-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-037-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 6e-06,
   "r": 0.15
  },
  "expect": 14.4,
  "token": "14.4"
 },
 "PHY-BX3-037-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.6
  },
  "expect": 100000.0,
  "token": "1\\times 10^{5}"
 },
 "PHY-BX3-037-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 3600000.0000000005,
   "b": 84375.00000000001
  },
  "expect": 3515625.0000000005,
  "token": "3.52\\times 10^{6}"
 },
 "PHY-BX3-037-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.06
  },
  "expect": 0.8333333333333333,
  "token": "0.833"
 },
 "PHY-BX3-037-B-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.25
  },
  "expect": 719999.9999999999,
  "token": "7.2\\times 10^{5}"
 },
 "PHY-BX3-037-B-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.002,
   "q": 4e-06
  },
  "expect": 500.00000000000006,
  "token": "500"
 },
 "PHY-BX3-037-B-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.699999999999999e-06
  },
  "expect": 41875000000000.0,
  "token": "4.19\\times 10^{13}"
 },
 "PHY-BX3-037-B-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-037-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.005,
   "b": 2500.0
  },
  "expect": 2e-06,
  "token": "2\\times 10^{-6}"
 },
 "PHY-BX3-037-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.8e-06
  },
  "expect": 17500000000000.0,
  "token": "1.75\\times 10^{13}"
 },
 "PHY-BX3-037-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 25000.0,
   "m": 0.001
  },
  "expect": 49.99999999999999,
  "token": "50"
 },
 "PHY-BX3-037-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-037-C-01": {
  "kind": "fixed",
  "token": "验电器利用同种电荷相互排"
 },
 "PHY-BX3-037-C-02": {
  "kind": "fixed",
  "token": "匀强电场的电场线是疏密均"
 },
 "PHY-BX3-037-C-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 16
  },
  "expect": 5.0625,
  "token": "5.062"
 },
 "PHY-BX3-037-C-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-037-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 5,
   "b": 16
  },
  "expect": 0.3125,
  "token": "0.312"
 },
 "PHY-BX3-037-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.019999999999999997,
   "b": 25000.0
  },
  "expect": 7.999999999999999e-07,
  "token": "8\\times 10^{-7}"
 },
 "PHY-BX3-037-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 562.5
  },
  "expect": 33.54101966249684,
  "token": "33.541"
 },
 "PHY-BX3-037-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1200000.0
  },
  "expect": 2400000.0,
  "token": "2.4\\times 10^{6}"
 },
 "PHY-BX3-038-A-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.5
  },
  "expect": 36000.0,
  "token": "3.6\\times 10^{4}"
 },
 "PHY-BX3-038-A-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.012,
   "q": 2e-06
  },
  "expect": 6000.0,
  "token": "6000"
 },
 "PHY-BX3-038-A-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.5e-06
  },
  "expect": 28125000000000.004,
  "token": "2.81\\times 10^{13}"
 },
 "PHY-BX3-038-A-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-038-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.039999999999999994,
   "b": 8000.0
  },
  "expect": 4.9999999999999996e-06,
  "token": "5\\times 10^{-6}"
 },
 "PHY-BX3-038-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.3e-06
  },
  "expect": 51875000000000.0,
  "token": "5.19\\times 10^{13}"
 },
 "PHY-BX3-038-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 25000.0,
   "m": 0.004
  },
  "expect": 9.375,
  "token": "9.375"
 },
 "PHY-BX3-038-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.5e-06,
   "b": 4
  },
  "expect": 8.75e-07,
  "token": "0.875"
 },
 "PHY-BX3-038-B-01": {
  "kind": "fixed",
  "token": "验电器利用同种电荷相互排"
 },
 "PHY-BX3-038-B-02": {
  "kind": "fixed",
  "token": "匀强电场的电场线是疏密均"
 },
 "PHY-BX3-038-B-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-038-B-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-038-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 36
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-038-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.005773502691896257,
   "b": 20000.0
  },
  "expect": 2.8867513459481284e-07,
  "token": "2.89\\times 10^{-7}"
 },
 "PHY-BX3-038-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 281.24999999999994
  },
  "expect": 23.717082451262844,
  "token": "23.717"
 },
 "PHY-BX3-038-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 4499999.999999998
  },
  "expect": 8999999.999999996,
  "token": "9\\times 10^{6}"
 },
 "PHY-BX3-038-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.08,
   "b": 0.1
  },
  "expect": 0.7999999999999999,
  "token": "0.8"
 },
 "PHY-BX3-038-C-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-038-C-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 15000.0,
   "m": 0.0025
  },
  "expect": 24.0,
  "token": "24"
 },
 "PHY-BX3-038-C-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-038-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 6e-06,
   "r": 0.1
  },
  "expect": 21.599999999999994,
  "token": "21.6"
 },
 "PHY-BX3-038-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.25
  },
  "expect": 719999.9999999999,
  "token": "7.2\\times 10^{5}"
 },
 "PHY-BX3-038-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 337500.00000000006,
   "b": 70312.5
  },
  "expect": 267187.50000000006,
  "token": "2.67\\times 10^{5}"
 },
 "PHY-BX3-038-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12499999999999999,
   "b": 0.025
  },
  "expect": 4.999999999999999,
  "token": "5"
 },
 "PHY-BX3-039-A-01": {
  "kind": "fixed",
  "token": "验电器利用同种电荷相互排"
 },
 "PHY-BX3-039-A-02": {
  "kind": "fixed",
  "token": "匀强电场的电场线是疏密均"
 },
 "PHY-BX3-039-A-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 49,
   "b": 9
  },
  "expect": 5.444444444444445,
  "token": "5.444"
 },
 "PHY-BX3-039-A-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-039-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 4
  },
  "expect": 20.25,
  "token": "20.25"
 },
 "PHY-BX3-039-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01732050807568877,
   "b": 80000.0
  },
  "expect": 2.1650635094610962e-07,
  "token": "2.17\\times 10^{-7}"
 },
 "PHY-BX3-039-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 84.37499999999999
  },
  "expect": 12.990381056766578,
  "token": "12.99"
 },
 "PHY-BX3-039-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 3456000.0
  },
  "expect": 6912000.0,
  "token": "6.91\\times 10^{6}"
 },
 "PHY-BX3-039-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04,
   "b": 0.02
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-039-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 300000.0
  },
  "expect": 600000.0,
  "token": "6\\times 10^{5}"
 },
 "PHY-BX3-039-B-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 25000.0,
   "m": 0.0025
  },
  "expect": 49.99999999999999,
  "token": "50"
 },
 "PHY-BX3-039-B-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-039-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 1.5e-06,
   "r": 0.25
  },
  "expect": 1.728,
  "token": "1.728"
 },
 "PHY-BX3-039-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.6
  },
  "expect": 75000.0,
  "token": "7.5\\times 10^{4}"
 },
 "PHY-BX3-039-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1296000.0,
   "b": 101249.99999999999
  },
  "expect": 1194750.0,
  "token": "1.19\\times 10^{6}"
 },
 "PHY-BX3-039-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.0225,
   "b": 0.06
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-039-C-01": {
  "kind": "fixed",
  "token": "油罐车尾部拖地的铁链、印"
 },
 "PHY-BX3-039-C-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 8e-06,
   "r": 0.12
  },
  "expect": 24.999999999999996,
  "token": "25"
 },
 "PHY-BX3-039-C-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.2
  },
  "expect": 674999.9999999999,
  "token": "6.75\\times 10^{5}"
 },
 "PHY-BX3-039-C-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-039-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.002,
   "b": 4000.0
  },
  "expect": 5e-07,
  "token": "5\\times 10^{-7}"
 },
 "PHY-BX3-039-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.9e-06
  },
  "expect": 43125000000000.0,
  "token": "4.31\\times 10^{13}"
 },
 "PHY-BX3-039-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 20000.0,
   "m": 0.001
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-039-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 1.5e-06,
   "b": 4
  },
  "expect": 3.75e-07,
  "token": "0.375"
 },
 "PHY-BX3-040-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24999999999999997,
   "b": 0.04
  },
  "expect": 6.249999999999999,
  "token": "6.25"
 },
 "PHY-BX3-040-A-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-040-A-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 20000.0,
   "m": 0.0015
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-040-A-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-040-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.1
  },
  "expect": 22.49999999999999,
  "token": "22.5"
 },
 "PHY-BX3-040-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.1
  },
  "expect": 899999.9999999998,
  "token": "9\\times 10^{5}"
 },
 "PHY-BX3-040-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1350000.0000000002,
   "b": 42187.50000000001
  },
  "expect": 1307812.5000000002,
  "token": "1.31\\times 10^{6}"
 },
 "PHY-BX3-040-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.3,
   "b": 0.05
  },
  "expect": 5.999999999999999,
  "token": "6"
 },
 "PHY-BX3-040-B-01": {
  "kind": "fixed",
  "token": "油罐车尾部拖地的铁链、印"
 },
 "PHY-BX3-040-B-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.1
  },
  "expect": 11.249999999999995,
  "token": "11.25"
 },
 "PHY-BX3-040-B-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.4
  },
  "expect": 84374.99999999999,
  "token": "8.44\\times 10^{4}"
 },
 "PHY-BX3-040-B-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-040-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.016,
   "b": 8000.0
  },
  "expect": 2e-06,
  "token": "2\\times 10^{-6}"
 },
 "PHY-BX3-040-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.8e-06
  },
  "expect": 55000000000000.01,
  "token": "5.5\\times 10^{13}"
 },
 "PHY-BX3-040-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 15000.0,
   "m": 0.0025
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-040-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2e-06,
   "b": 4
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-040-C-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.008,
   "q": 6e-06
  },
  "expect": 1333.3333333333333,
  "token": "1333.333"
 },
 "PHY-BX3-040-C-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.4e-06
  },
  "expect": 40000000000000.0,
  "token": "4\\times 10^{13}"
 },
 "PHY-BX3-040-C-03": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-040-C-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-040-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 3,
   "b": 4
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-040-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.008660254037844385,
   "b": 60000.0
  },
  "expect": 1.4433756729740642e-07,
  "token": "1.44\\times 10^{-7}"
 },
 "PHY-BX3-040-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 72.0
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-040-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1600000.0
  },
  "expect": 3200000.0,
  "token": "3.2\\times 10^{6}"
 },
 "PHY-BX3-041-A-01": {
  "kind": "fixed",
  "token": "油罐车尾部拖地的铁链、印"
 },
 "PHY-BX3-041-A-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 3e-06,
   "r": 0.2
  },
  "expect": 1.0124999999999997,
  "token": "1.012"
 },
 "PHY-BX3-041-A-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 6e-06,
   "r": 0.3
  },
  "expect": 600000.0,
  "token": "6\\times 10^{5}"
 },
 "PHY-BX3-041-A-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-041-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.024,
   "b": 6000.0
  },
  "expect": 4e-06,
  "token": "4\\times 10^{-6}"
 },
 "PHY-BX3-041-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.6e-06
  },
  "expect": 60000000000000.0,
  "token": "6\\times 10^{13}"
 },
 "PHY-BX3-041-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 25000.0,
   "m": 0.0015
  },
  "expect": 33.33333333333333,
  "token": "33.333"
 },
 "PHY-BX3-041-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2.4999999999999998e-06,
   "b": 4
  },
  "expect": 6.249999999999999e-07,
  "token": "0.625"
 },
 "PHY-BX3-041-B-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.009000000000000001,
   "q": 3e-06
  },
  "expect": 3000.0000000000005,
  "token": "3000"
 },
 "PHY-BX3-041-B-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.4e-06
  },
  "expect": 8750000000000.0,
  "token": "8.75\\times 10^{12}"
 },
 "PHY-BX3-041-B-03": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-041-B-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-041-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-041-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.005773502691896257,
   "b": 15000.0
  },
  "expect": 3.8490017945975045e-07,
  "token": "3.85\\times 10^{-7}"
 },
 "PHY-BX3-041-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 16.2
  },
  "expect": 5.692099788303083,
  "token": "5.692"
 },
 "PHY-BX3-041-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 216000.0
  },
  "expect": 432000.0,
  "token": "4.32\\times 10^{5}"
 },
 "PHY-BX3-041-C-01": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-041-C-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-041-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24999999999999997,
   "b": 0.05
  },
  "expect": 4.999999999999999,
  "token": "5"
 },
 "PHY-BX3-041-C-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-041-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 3e-06,
   "r": 0.1
  },
  "expect": 21.599999999999994,
  "token": "21.6"
 },
 "PHY-BX3-041-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.2
  },
  "expect": 449999.9999999999,
  "token": "4.5\\times 10^{5}"
 },
 "PHY-BX3-041-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 2531249.9999999995,
   "b": 158203.12499999997
  },
  "expect": 2373046.8749999995,
  "token": "2.37\\times 10^{6}"
 },
 "PHY-BX3-041-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12000000000000001,
   "b": 0.08
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-042-A-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.006,
   "q": 2e-06
  },
  "expect": 3000.0,
  "token": "3000"
 },
 "PHY-BX3-042-A-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.3e-06
  },
  "expect": 51875000000000.0,
  "token": "5.19\\times 10^{13}"
 },
 "PHY-BX3-042-A-03": {
  "kind": "fixed",
  "token": "元电荷是最小的电荷量，任"
 },
 "PHY-BX3-042-A-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-042-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 16
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-042-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.028867513459481287,
   "b": 50000.0
  },
  "expect": 5.773502691896258e-07,
  "token": "5.77\\times 10^{-7}"
 },
 "PHY-BX3-042-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 168.74999999999997
  },
  "expect": 18.371173070873834,
  "token": "18.371"
 },
 "PHY-BX3-042-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1799999.9999999995
  },
  "expect": 3599999.999999999,
  "token": "3.6\\times 10^{6}"
 },
 "PHY-BX3-042-B-01": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-042-B-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 9
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-042-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.19999999999999998,
   "b": 0.02
  },
  "expect": 9.999999999999998,
  "token": "10"
 },
 "PHY-BX3-042-B-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-042-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 3e-06,
   "r": 0.1
  },
  "expect": 13.499999999999995,
  "token": "13.5"
 },
 "PHY-BX3-042-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.4
  },
  "expect": 140624.99999999994,
  "token": "1.41\\times 10^{5}"
 },
 "PHY-BX3-042-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1125000.0,
   "b": 56250.00000000001
  },
  "expect": 1068750.0,
  "token": "1.07\\times 10^{6}"
 },
 "PHY-BX3-042-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.06,
   "b": 0.05
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-042-C-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-042-C-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 20000.0,
   "m": 0.0025
  },
  "expect": 39.99999999999999,
  "token": "40"
 },
 "PHY-BX3-042-C-03": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-042-C-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-042-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01,
   "b": 5000.0
  },
  "expect": 2e-06,
  "token": "2\\times 10^{-6}"
 },
 "PHY-BX3-042-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.1e-06
  },
  "expect": 44375000000000.0,
  "token": "4.44\\times 10^{13}"
 },
 "PHY-BX3-042-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 40000.0,
   "m": 0.0015
  },
  "expect": 53.333333333333336,
  "token": "53.333"
 },
 "PHY-BX3-042-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-043-A-01": {
  "kind": "fixed",
  "token": "正点电荷的电场线从电荷出"
 },
 "PHY-BX3-043-A-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 16,
   "b": 25
  },
  "expect": 0.64,
  "token": "0.64"
 },
 "PHY-BX3-043-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.045,
   "b": 0.03
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-043-A-04": {
  "kind": "fixed",
  "token": "电场线越密的地方场强"
 },
 "PHY-BX3-043-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 6e-06,
   "r": 0.2
  },
  "expect": 8.099999999999998,
  "token": "8.1"
 },
 "PHY-BX3-043-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.15
  },
  "expect": 1999999.9999999998,
  "token": "2\\times 10^{6}"
 },
 "PHY-BX3-043-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 3037500.0,
   "b": 63281.25
  },
  "expect": 2974218.75,
  "token": "2.97\\times 10^{6}"
 },
 "PHY-BX3-043-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09999999999999999,
   "b": 0.025
  },
  "expect": 3.9999999999999996,
  "token": "4"
 },
 "PHY-BX3-043-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 1600000.0
  },
  "expect": 3200000.0,
  "token": "3.2\\times 10^{6}"
 },
 "PHY-BX3-043-B-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 50000.0,
   "m": 0.005
  },
  "expect": 24.999999999999996,
  "token": "25"
 },
 "PHY-BX3-043-B-03": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-043-B-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-043-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.002,
   "b": 5000.0
  },
  "expect": 4e-07,
  "token": "4\\times 10^{-7}"
 },
 "PHY-BX3-043-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 6.799999999999999e-06
  },
  "expect": 42500000000000.0,
  "token": "4.25\\times 10^{13}"
 },
 "PHY-BX3-043-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 10000.0,
   "m": 0.0025
  },
  "expect": 9.999999999999998,
  "token": "10"
 },
 "PHY-BX3-043-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6e-06,
   "b": 4
  },
  "expect": 1.5e-06,
  "token": "1.5"
 },
 "PHY-BX3-043-C-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2e-06,
   "q2": 1e-06,
   "r": 0.3
  },
  "expect": 0.19999999999999998,
  "token": "0.2"
 },
 "PHY-BX3-043-C-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.5
  },
  "expect": 36000.0,
  "token": "3.6\\times 10^{4}"
 },
 "PHY-BX3-043-C-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.005,
   "q": 2e-06
  },
  "expect": 2500.0,
  "token": "2500"
 },
 "PHY-BX3-043-C-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-043-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 6,
   "b": 25
  },
  "expect": 0.24,
  "token": "0.24"
 },
 "PHY-BX3-043-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.07999999999999999,
   "b": 60000.0
  },
  "expect": 1.3333333333333332e-06,
  "token": "1.33\\times 10^{-6}"
 },
 "PHY-BX3-043-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 187.49999999999997
  },
  "expect": 19.364916731037084,
  "token": "19.365"
 },
 "PHY-BX3-043-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 449999.9999999999
  },
  "expect": 899999.9999999998,
  "token": "9\\times 10^{5}"
 },
 "PHY-BX3-044-A-01": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-044-A-02": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 10000.0,
   "m": 0.001
  },
  "expect": 49.99999999999999,
  "token": "50"
 },
 "PHY-BX3-044-A-03": {
  "kind": "fixed",
  "token": "避雷针利用尖端放电原理，"
 },
 "PHY-BX3-044-A-04": {
  "kind": "fixed",
  "token": "摩擦起电的本质是电子"
 },
 "PHY-BX3-044-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01,
   "b": 4000.0
  },
  "expect": 2.5e-06,
  "token": "2.5\\times 10^{-6}"
 },
 "PHY-BX3-044-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 2.2e-06
  },
  "expect": 13750000000000.002,
  "token": "1.38\\times 10^{13}"
 },
 "PHY-BX3-044-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 25000.0,
   "m": 0.001
  },
  "expect": 62.49999999999999,
  "token": "62.5"
 },
 "PHY-BX3-044-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-044-B-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 6e-06,
   "r": 0.12
  },
  "expect": 5.625,
  "token": "5.625"
 },
 "PHY-BX3-044-B-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.3
  },
  "expect": 200000.0,
  "token": "2\\times 10^{5}"
 },
 "PHY-BX3-044-B-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.01,
   "q": 2e-06
  },
  "expect": 5000.0,
  "token": "5000"
 },
 "PHY-BX3-044-B-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-044-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 2,
   "b": 36
  },
  "expect": 0.05555555555555555,
  "token": "0.056"
 },
 "PHY-BX3-044-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014433756729740644,
   "b": 25000.0
  },
  "expect": 5.773502691896258e-07,
  "token": "5.77\\times 10^{-7}"
 },
 "PHY-BX3-044-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 74.99999999999999
  },
  "expect": 12.247448713915889,
  "token": "12.247"
 },
 "PHY-BX3-044-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 899999.9999999998
  },
  "expect": 1799999.9999999995,
  "token": "1.8\\times 10^{6}"
 },
 "PHY-BX3-044-C-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.1e-06
  },
  "expect": 19375000000000.0,
  "token": "1.94\\times 10^{13}"
 },
 "PHY-BX3-044-C-02": {
  "kind": "fixed",
  "token": "导体导电是因为内部有大量"
 },
 "PHY-BX3-044-C-03": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-044-C-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-044-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4.9999999999999996e-06,
   "q2": 4e-06,
   "r": 0.25
  },
  "expect": 2.8799999999999994,
  "token": "2.88"
 },
 "PHY-BX3-044-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.25
  },
  "expect": 216000.0,
  "token": "2.16\\times 10^{5}"
 },
 "PHY-BX3-044-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 5400000.000000001,
   "b": 112500.00000000001
  },
  "expect": 5287500.000000001,
  "token": "5.29\\times 10^{6}"
 },
 "PHY-BX3-044-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.03,
   "b": 0.04
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-045-A-01": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.25
  },
  "expect": 2.88,
  "token": "2.88"
 },
 "PHY-BX3-045-A-02": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.5e-06,
   "r": 0.1
  },
  "expect": 1349999.9999999998,
  "token": "1.35\\times 10^{6}"
 },
 "PHY-BX3-045-A-03": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.007,
   "q": 2e-06
  },
  "expect": 3500.0000000000005,
  "token": "3500"
 },
 "PHY-BX3-045-A-04": {
  "kind": "fixed",
  "token": "两个相同导体接触后电"
 },
 "PHY-BX3-045-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 9,
   "b": 16
  },
  "expect": 0.5625,
  "token": "0.562"
 },
 "PHY-BX3-045-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.005773502691896257,
   "b": 60000.0
  },
  "expect": 9.622504486493761e-08,
  "token": "9.62\\times 10^{-8}"
 },
 "PHY-BX3-045-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 120.0
  },
  "expect": 15.491933384829668,
  "token": "15.492"
 },
 "PHY-BX3-045-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 576000.0
  },
  "expect": 1152000.0,
  "token": "1.15\\times 10^{6}"
 },
 "PHY-BX3-045-B-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.2e-06
  },
  "expect": 45000000000000.0,
  "token": "4.5\\times 10^{13}"
 },
 "PHY-BX3-045-B-02": {
  "kind": "fixed",
  "token": "导体导电是因为内部有大量"
 },
 "PHY-BX3-045-B-03": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-045-B-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-045-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 1.5e-06,
   "r": 0.15
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-045-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.3
  },
  "expect": 400000.0,
  "token": "4\\times 10^{5}"
 },
 "PHY-BX3-045-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 3600000.0000000005,
   "b": 168750.00000000003
  },
  "expect": 3431250.0000000005,
  "token": "3.43\\times 10^{6}"
 },
 "PHY-BX3-045-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04,
   "b": 0.08
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-045-C-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 4
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-045-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.0375,
   "b": 0.025
  },
  "expect": 1.4999999999999998,
  "token": "1.5"
 },
 "PHY-BX3-045-C-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-045-C-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-045-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.030000000000000002,
   "b": 5000.0
  },
  "expect": 6e-06,
  "token": "6\\times 10^{-6}"
 },
 "PHY-BX3-045-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 7.699999999999999e-06
  },
  "expect": 48125000000000.0,
  "token": "4.81\\times 10^{13}"
 },
 "PHY-BX3-045-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4e-06,
   "E": 40000.0,
   "m": 0.008
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-045-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4e-06,
   "b": 4
  },
  "expect": 1e-06,
  "token": "1"
 },
 "PHY-BX3-046-A-01": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 5.5e-06
  },
  "expect": 34375000000000.0,
  "token": "3.44\\times 10^{13}"
 },
 "PHY-BX3-046-A-02": {
  "kind": "fixed",
  "token": "导体导电是因为内部有大量"
 },
 "PHY-BX3-046-A-03": {
  "kind": "fixed",
  "token": "该处电场强度越大，电荷在"
 },
 "PHY-BX3-046-A-04": {
  "kind": "fixed",
  "token": "匀强电场中各点场强大"
 },
 "PHY-BX3-046-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 3e-06,
   "q2": 8e-06,
   "r": 0.3
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-046-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 9e-06,
   "r": 0.5
  },
  "expect": 324000.0,
  "token": "3.24\\times 10^{5}"
 },
 "PHY-BX3-046-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 675000.0000000001,
   "b": 56250.00000000001
  },
  "expect": 618750.0000000001,
  "token": "6.19\\times 10^{5}"
 },
 "PHY-BX3-046-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.09999999999999999,
   "b": 0.025
  },
  "expect": 3.9999999999999996,
  "token": "4"
 },
 "PHY-BX3-046-B-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 8,
   "b": 9
  },
  "expect": 0.8888888888888888,
  "token": "0.889"
 },
 "PHY-BX3-046-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.16,
   "b": 0.04
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-046-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 899999.9999999998
  },
  "expect": 1799999.9999999995,
  "token": "1.8\\times 10^{6}"
 },
 "PHY-BX3-046-B-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-046-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.039999999999999994,
   "b": 4000.0
  },
  "expect": 9.999999999999999e-06,
  "token": "1\\times 10^{-5}"
 },
 "PHY-BX3-046-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3e-06
  },
  "expect": 18750000000000.0,
  "token": "1.88\\times 10^{13}"
 },
 "PHY-BX3-046-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1e-06,
   "E": 40000.0,
   "m": 0.001
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-046-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2e-06,
   "b": 4
  },
  "expect": 5e-07,
  "token": "0.5"
 },
 "PHY-BX3-046-C-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 3e-06,
   "E": 40000.0,
   "m": 0.0015
  },
  "expect": 80.0,
  "token": "80"
 },
 "PHY-BX3-046-C-02": {
  "kind": "fixed",
  "token": "导体靠近带电体时，近端感"
 },
 "PHY-BX3-046-C-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.5
  },
  "expect": 0.5399999999999999,
  "token": "0.54"
 },
 "PHY-BX3-046-C-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-046-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 144,
   "b": 9
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-046-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.008660254037844385,
   "b": 20000.0
  },
  "expect": 4.3301270189221923e-07,
  "token": "4.33\\times 10^{-7}"
 },
 "PHY-BX3-046-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 224.99999999999997
  },
  "expect": 21.213203435596423,
  "token": "21.213"
 },
 "PHY-BX3-046-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 3200000.0
  },
  "expect": 6400000.0,
  "token": "6.4\\times 10^{6}"
 },
 "PHY-BX3-047-A-01": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 49,
   "b": 36
  },
  "expect": 1.3611111111111112,
  "token": "1.361"
 },
 "PHY-BX3-047-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04,
   "b": 0.04
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-047-A-03": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-047-A-04": {
  "kind": "fixed",
  "token": "带电粒子在电场中受力"
 },
 "PHY-BX3-047-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.048,
   "b": 6000.0
  },
  "expect": 8e-06,
  "token": "8\\times 10^{-6}"
 },
 "PHY-BX3-047-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.8e-06
  },
  "expect": 11250000000000.0,
  "token": "1.12\\times 10^{13}"
 },
 "PHY-BX3-047-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 10000.0,
   "m": 0.002
  },
  "expect": 12.499999999999998,
  "token": "12.5"
 },
 "PHY-BX3-047-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-047-B-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 30000.0,
   "m": 0.0025
  },
  "expect": 24.0,
  "token": "24"
 },
 "PHY-BX3-047-B-02": {
  "kind": "fixed",
  "token": "导体靠近带电体时，近端感"
 },
 "PHY-BX3-047-B-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 3e-06,
   "q2": 1e-06,
   "r": 0.12
  },
  "expect": 1.875,
  "token": "1.875"
 },
 "PHY-BX3-047-B-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-047-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-047-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.014433756729740644,
   "b": 15000.0
  },
  "expect": 9.622504486493762e-07,
  "token": "9.62\\times 10^{-7}"
 },
 "PHY-BX3-047-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 224.99999999999994
  },
  "expect": 21.213203435596423,
  "token": "21.213"
 },
 "PHY-BX3-047-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 3599999.999999999
  },
  "expect": 7199999.999999998,
  "token": "7.2\\times 10^{6}"
 },
 "PHY-BX3-047-C-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.5
  },
  "expect": 179999.99999999997,
  "token": "1.8\\times 10^{5}"
 },
 "PHY-BX3-047-C-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.0225,
   "q": 1.5e-06
  },
  "expect": 15000,
  "token": "15000"
 },
 "PHY-BX3-047-C-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.2e-06
  },
  "expect": 7500000000000.0,
  "token": "7.5\\times 10^{12}"
 },
 "PHY-BX3-047-C-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-047-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 4e-06,
   "q2": 4e-06,
   "r": 0.3
  },
  "expect": 1.5999999999999999,
  "token": "1.6"
 },
 "PHY-BX3-047-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.12
  },
  "expect": 1250000.0,
  "token": "1.25\\times 10^{6}"
 },
 "PHY-BX3-047-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 675000.0000000001,
   "b": 84375.00000000001
  },
  "expect": 590625.0000000001,
  "token": "5.91\\times 10^{5}"
 },
 "PHY-BX3-047-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12,
   "b": 0.02
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-048-A-01": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 20000.0,
   "m": 0.0015
  },
  "expect": 53.333333333333336,
  "token": "53.333"
 },
 "PHY-BX3-048-A-02": {
  "kind": "fixed",
  "token": "导体靠近带电体时，近端感"
 },
 "PHY-BX3-048-A-03": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 8e-06,
   "r": 0.12
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-048-A-04": {
  "kind": "fixed",
  "token": "静电平衡时导体内部场"
 },
 "PHY-BX3-048-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 49,
   "b": 36
  },
  "expect": 1.3611111111111112,
  "token": "1.361"
 },
 "PHY-BX3-048-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.029999999999999995,
   "b": 30000.0
  },
  "expect": 9.999999999999997e-07,
  "token": "1\\times 10^{-6}"
 },
 "PHY-BX3-048-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 112.49999999999999
  },
  "expect": 14.999999999999998,
  "token": "15"
 },
 "PHY-BX3-048-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 5399999.999999999
  },
  "expect": 10799999.999999998,
  "token": "1.08\\times 10^{7}"
 },
 "PHY-BX3-048-B-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.3
  },
  "expect": 300000.0,
  "token": "3\\times 10^{5}"
 },
 "PHY-BX3-048-B-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.01,
   "q": 1.5e-06
  },
  "expect": 6666.666666666667,
  "token": "6666.667"
 },
 "PHY-BX3-048-B-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.6999999999999998e-06
  },
  "expect": 10625000000000.0,
  "token": "1.06\\times 10^{13}"
 },
 "PHY-BX3-048-B-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-048-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 6e-06,
   "q2": 2e-06,
   "r": 0.2
  },
  "expect": 2.6999999999999993,
  "token": "2.7"
 },
 "PHY-BX3-048-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 8e-06,
   "r": 0.35
  },
  "expect": 587755.1020408164,
  "token": "5.88\\times 10^{5}"
 },
 "PHY-BX3-048-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 2700000.0000000005,
   "b": 281250.0
  },
  "expect": 2418750.0000000005,
  "token": "2.42\\times 10^{6}"
 },
 "PHY-BX3-048-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.3,
   "b": 0.08
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-048-C-01": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-048-C-02": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-048-C-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 81,
   "b": 9
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-048-C-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-048-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.006,
   "b": 3000.0
  },
  "expect": 2e-06,
  "token": "2\\times 10^{-6}"
 },
 "PHY-BX3-048-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.2e-06
  },
  "expect": 7500000000000.0,
  "token": "7.5\\times 10^{12}"
 },
 "PHY-BX3-048-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 10000.0,
   "m": 0.0025
  },
  "expect": 9.999999999999998,
  "token": "10"
 },
 "PHY-BX3-048-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6e-06,
   "b": 4
  },
  "expect": 1.5e-06,
  "token": "1.5"
 },
 "PHY-BX3-049-A-01": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2e-06,
   "r": 0.5
  },
  "expect": 72000.0,
  "token": "7.2\\times 10^{4}"
 },
 "PHY-BX3-049-A-02": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.006,
   "q": 1e-06
  },
  "expect": 6000.0,
  "token": "6000"
 },
 "PHY-BX3-049-A-03": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.8e-06
  },
  "expect": 23750000000000.0,
  "token": "2.38\\times 10^{13}"
 },
 "PHY-BX3-049-A-04": {
  "kind": "fixed",
  "token": "点电荷是一种理想化模"
 },
 "PHY-BX3-049-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2e-06,
   "q2": 2.4999999999999998e-06,
   "r": 0.3
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-049-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1.2e-06,
   "r": 0.45
  },
  "expect": 53333.33333333333,
  "token": "5.33\\times 10^{4}"
 },
 "PHY-BX3-049-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1619999.9999999998,
   "b": 101249.99999999999
  },
  "expect": 1518749.9999999998,
  "token": "1.52\\times 10^{6}"
 },
 "PHY-BX3-049-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12,
   "b": 0.025
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-049-B-01": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-049-B-02": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-049-B-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 4,
   "b": 16
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-049-B-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-049-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.012499999999999999,
   "b": 5000.0
  },
  "expect": 2.4999999999999998e-06,
  "token": "2.5\\times 10^{-6}"
 },
 "PHY-BX3-049-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 8.9e-06
  },
  "expect": 55625000000000.0,
  "token": "5.56\\times 10^{13}"
 },
 "PHY-BX3-049-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 1.5e-06,
   "E": 40000.0,
   "m": 0.004
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-049-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4.9999999999999996e-06,
   "b": 4
  },
  "expect": 1.2499999999999999e-06,
  "token": "1.25"
 },
 "PHY-BX3-049-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.04
  },
  "expect": 1.2499999999999998,
  "token": "1.25"
 },
 "PHY-BX3-049-C-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-049-C-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4e-06,
   "E": 20000.0,
   "m": 0.004
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-049-C-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-049-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 8,
   "b": 16
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-049-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04330127018922192,
   "b": 40000.0
  },
  "expect": 1.082531754730548e-06,
  "token": "1.08\\times 10^{-6}"
 },
 "PHY-BX3-049-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 179.99999999999994
  },
  "expect": 18.973665961010273,
  "token": "18.974"
 },
 "PHY-BX3-049-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 499999.99999999994
  },
  "expect": 999999.9999999999,
  "token": "1\\times 10^{6}"
 },
 "PHY-BX3-050-A-01": {
  "kind": "fixed",
  "token": "电荷既不能创造也不能消灭"
 },
 "PHY-BX3-050-A-02": {
  "kind": "fixed",
  "token": "电场线起于正电荷、止于负"
 },
 "PHY-BX3-050-A-03": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 100,
   "b": 25
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-050-A-04": {
  "kind": "fixed",
  "token": "电场对放入其中的电荷"
 },
 "PHY-BX3-050-A-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.008,
   "b": 1500.0
  },
  "expect": 5.333333333333334e-06,
  "token": "5.33\\times 10^{-6}"
 },
 "PHY-BX3-050-A-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 3.3999999999999996e-06
  },
  "expect": 21250000000000.0,
  "token": "2.12\\times 10^{13}"
 },
 "PHY-BX3-050-A-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 25000.0,
   "m": 0.002
  },
  "expect": 31.249999999999996,
  "token": "31.25"
 },
 "PHY-BX3-050-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3e-06,
   "b": 4
  },
  "expect": 7.5e-07,
  "token": "0.75"
 },
 "PHY-BX3-050-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.02
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-050-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 249999.99999999997
  },
  "expect": 499999.99999999994,
  "token": "5\\times 10^{5}"
 },
 "PHY-BX3-050-B-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 4.9999999999999996e-06,
   "E": 10000.0,
   "m": 0.0015
  },
  "expect": 33.33333333333333,
  "token": "33.333"
 },
 "PHY-BX3-050-B-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-050-B-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 64,
   "b": 16
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-050-B-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.03464101615137754,
   "b": 20000.0
  },
  "expect": 1.732050807568877e-06,
  "token": "1.73\\times 10^{-6}"
 },
 "PHY-BX3-050-B-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 374.99999999999994
  },
  "expect": 27.386127875258303,
  "token": "27.386"
 },
 "PHY-BX3-050-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 674999.9999999999
  },
  "expect": 1349999.9999999998,
  "token": "1.35\\times 10^{6}"
 },
 "PHY-BX3-050-C-01": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-050-C-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 8e-06,
   "q2": 1e-06,
   "r": 0.15
  },
  "expect": 3.1999999999999997,
  "token": "3.2"
 },
 "PHY-BX3-050-C-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 9e-06,
   "r": 0.4
  },
  "expect": 506249.9999999999,
  "token": "5.06\\times 10^{5}"
 },
 "PHY-BX3-050-C-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-050-C-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 3.5e-06,
   "q2": 3.5e-06,
   "r": 0.5
  },
  "expect": 0.441,
  "token": "0.441"
 },
 "PHY-BX3-050-C-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4e-06,
   "r": 0.4
  },
  "expect": 224999.99999999994,
  "token": "2.25\\times 10^{5}"
 },
 "PHY-BX3-050-C-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1296000.0,
   "b": 81000.0
  },
  "expect": 1215000.0,
  "token": "1.22\\times 10^{6}"
 },
 "PHY-BX3-050-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.04
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-051-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.049999999999999996,
   "b": 0.08
  },
  "expect": 0.6249999999999999,
  "token": "0.625"
 },
 "PHY-BX3-051-A-02": {
  "kind": "fixed",
  "token": "矢量和为零"
 },
 "PHY-BX3-051-A-03": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 40000.0,
   "m": 0.005
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-051-A-04": {
  "kind": "fixed",
  "token": "电场线从正电荷出发，"
 },
 "PHY-BX3-051-A-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 8,
   "b": 9
  },
  "expect": 0.8888888888888888,
  "token": "0.889"
 },
 "PHY-BX3-051-A-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.04330127018922192,
   "b": 60000.0
  },
  "expect": 7.21687836487032e-07,
  "token": "7.22\\times 10^{-7}"
 },
 "PHY-BX3-051-A-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 240.0
  },
  "expect": 21.908902300206645,
  "token": "21.909"
 },
 "PHY-BX3-051-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 2879999.9999999995
  },
  "expect": 5759999.999999999,
  "token": "5.76\\times 10^{6}"
 },
 "PHY-BX3-051-B-01": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-051-B-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 4.9999999999999996e-06,
   "r": 0.12
  },
  "expect": 7.812499999999998,
  "token": "7.812"
 },
 "PHY-BX3-051-B-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 1e-06,
   "r": 0.1
  },
  "expect": 899999.9999999998,
  "token": "9\\times 10^{5}"
 },
 "PHY-BX3-051-B-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-051-B-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 2.4999999999999998e-06,
   "q2": 2e-06,
   "r": 0.1
  },
  "expect": 4.499999999999998,
  "token": "4.5"
 },
 "PHY-BX3-051-B-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 3e-06,
   "r": 0.35
  },
  "expect": 220408.16326530615,
  "token": "2.2\\times 10^{5}"
 },
 "PHY-BX3-051-B-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 675000.0000000001,
   "b": 28125.000000000004
  },
  "expect": 646875.0000000001,
  "token": "6.47\\times 10^{5}"
 },
 "PHY-BX3-051-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.12000000000000001,
   "b": 0.025
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-051-C-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.012,
   "q": 1.5e-06
  },
  "expect": 8000.0,
  "token": "8000"
 },
 "PHY-BX3-051-C-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.7e-06
  },
  "expect": 60625000000000.01,
  "token": "6.06\\times 10^{13}"
 },
 "PHY-BX3-051-C-03": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-051-C-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-051-C-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.01,
   "b": 2500.0
  },
  "expect": 4e-06,
  "token": "4\\times 10^{-6}"
 },
 "PHY-BX3-051-C-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 9.8e-06
  },
  "expect": 61250000000000.0,
  "token": "6.12\\times 10^{13}"
 },
 "PHY-BX3-051-C-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2.4999999999999998e-06,
   "E": 25000.0,
   "m": 0.001
  },
  "expect": 62.49999999999999,
  "token": "62.5"
 },
 "PHY-BX3-051-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6e-06,
   "b": 4
  },
  "expect": 1.5e-06,
  "token": "1.5"
 },
 "PHY-BX3-052-A-01": {
  "kind": "fixed",
  "token": "导体尖端处电荷面密度大、"
 },
 "PHY-BX3-052-A-02": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1e-06,
   "q2": 3e-06,
   "r": 0.45
  },
  "expect": 0.13333333333333333,
  "token": "0.133"
 },
 "PHY-BX3-052-A-03": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 2.4999999999999998e-06,
   "r": 0.35
  },
  "expect": 183673.4693877551,
  "token": "1.84\\times 10^{5}"
 },
 "PHY-BX3-052-A-04": {
  "kind": "fixed",
  "token": "静电除尘利用带电尘粒"
 },
 "PHY-BX3-052-A-05": {
  "kind": "formula",
  "formula": "coulomb",
  "params": {
   "q1": 1.5e-06,
   "q2": 8e-06,
   "r": 0.1
  },
  "expect": 10.799999999999997,
  "token": "10.8"
 },
 "PHY-BX3-052-A-06": {
  "kind": "formula",
  "formula": "e_point",
  "params": {
   "Q": 4.9999999999999996e-06,
   "r": 0.3
  },
  "expect": 499999.99999999994,
  "token": "5\\times 10^{5}"
 },
 "PHY-BX3-052-A-07": {
  "kind": "formula",
  "formula": "diff2",
  "params": {
   "a": 1125000.0,
   "b": 42187.50000000001
  },
  "expect": 1082812.5,
  "token": "1.08\\times 10^{6}"
 },
 "PHY-BX3-052-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.24999999999999997,
   "b": 0.1
  },
  "expect": 2.4999999999999996,
  "token": "2.5"
 },
 "PHY-BX3-052-B-01": {
  "kind": "formula",
  "formula": "e_def",
  "params": {
   "F": 0.007,
   "q": 4e-06
  },
  "expect": 1750.0000000000002,
  "token": "1750"
 },
 "PHY-BX3-052-B-02": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 4.7e-06
  },
  "expect": 29375000000000.0,
  "token": "2.94\\times 10^{13}"
 },
 "PHY-BX3-052-B-03": {
  "kind": "fixed",
  "token": "两个相同导体接触后电荷量"
 },
 "PHY-BX3-052-B-04": {
  "kind": "fixed",
  "token": "点电荷的电荷量可以是"
 },
 "PHY-BX3-052-B-05": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.030000000000000002,
   "b": 10000.0
  },
  "expect": 3e-06,
  "token": "3\\times 10^{-6}"
 },
 "PHY-BX3-052-B-06": {
  "kind": "formula",
  "formula": "electron_num",
  "params": {
   "Q": 1.5e-06
  },
  "expect": 9375000000000.0,
  "token": "9.38\\times 10^{12}"
 },
 "PHY-BX3-052-B-07": {
  "kind": "formula",
  "formula": "accel_a",
  "params": {
   "q": 2e-06,
   "E": 15000.0,
   "m": 0.003
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-052-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6e-06,
   "b": 4
  },
  "expect": 1.5e-06,
  "token": "1.5"
 },
 "PHY-BX3-052-C-01": {
  "kind": "fixed",
  "token": "匀强电场的电场线是疏密均"
 },
 "PHY-BX3-052-C-02": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 36,
   "b": 9
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-052-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.15,
   "b": 0.02
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-052-C-04": {
  "kind": "fixed",
  "token": "电场强度由电场本身决"
 },
 "PHY-BX3-052-C-05": {
  "kind": "formula",
  "formula": "ratio",
  "params": {
   "a": 144,
   "b": 16
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-052-C-06": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 0.039999999999999994,
   "b": 40000.0
  },
  "expect": 9.999999999999997e-07,
  "token": "1\\times 10^{-6}"
 },
 "PHY-BX3-052-C-07": {
  "kind": "formula",
  "formula": "sqrt2",
  "params": {
   "a": 299.99999999999994
  },
  "expect": 24.494897427831777,
  "token": "24.495"
 },
 "PHY-BX3-052-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 864000.0
  },
  "expect": 1728000.0,
  "token": "1.73\\times 10^{6}"
 }
}
EXPECT_TOTAL = 1248
EXPECT_SETS = 156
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
    "pmax": lambda p: p["E"] ** 2 / (4 * p["r"]),
    "eff": lambda p: p["R"] / (p["R"] + p["r"]),
    "flux": lambda p: p["B"] * p["S"] * p["cos"],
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
