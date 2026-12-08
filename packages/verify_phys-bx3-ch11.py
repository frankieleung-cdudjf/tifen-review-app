#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""物理必修三向量题库·第十一章 电路及其应用 独立校验
不依赖生成器：从包文件读题，用独立公式从题干数字重新推导答案并比对。
检查：总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案/
与 119 道旧向量题库题干不重复/包内题干不重复。
用法：python3 verify_phys-bx3-ch11.py
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "phys-bx3-ch11.json")
CHECKS = {
 "PHY-BX3-116-A-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 10
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-116-A-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 5e-05
  },
  "expect": 0.07999999999999999,
  "token": "80"
 },
 "PHY-BX3-116-A-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 10,
   "S": 1e-06
  },
  "expect": 0.27999999999999997,
  "token": "0.28"
 },
 "PHY-BX3-116-A-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-116-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 4
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-116-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 2,
   "S": 2e-06
  },
  "expect": 0.028,
  "token": "0.028"
 },
 "PHY-BX3-116-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-116-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 1.5707963267948965e-06,
  "token": "1.57\\times 10^{-6}"
 },
 "PHY-BX3-116-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 6,
   "b": 0.25
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-116-B-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    5,
    2
   ]
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-116-B-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    4
   ]
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-116-B-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-116-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 5.026548245743669e-07,
   "L": 1.2
  },
  "expect": 1.2566370614359173e-06,
  "token": "1.26\\times 10^{-6}"
 },
 "PHY-BX3-116-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    8
   ]
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-116-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 3
  },
  "expect": 45,
  "token": "45"
 },
 "PHY-BX3-116-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 2.0
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-116-C-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 4,
   "R2": 2
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-116-C-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-116-C-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 20
  },
  "expect": 26.31578947368421,
  "token": "26.316"
 },
 "PHY-BX3-116-C-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-116-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-116-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 6,
   "R1": 3,
   "R2": 2
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-116-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.3333333333333333
  },
  "expect": 24.0,
  "token": "24"
 },
 "PHY-BX3-116-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 9
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-117-A-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 9
  },
  "expect": 45,
  "token": "45"
 },
 "PHY-BX3-117-A-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    5,
    6
   ]
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-117-A-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    8
   ]
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-117-A-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-117-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 5.026548245743669e-07,
   "L": 1
  },
  "expect": 3.015928947446201e-06,
  "token": "3.02\\times 10^{-6}"
 },
 "PHY-BX3-117-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    18,
    10
   ]
  },
  "expect": 6.428571428571429,
  "token": "6.429"
 },
 "PHY-BX3-117-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 30,
   "b": 2
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-117-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.5
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-117-B-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 4,
   "R2": 6
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-117-B-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-117-B-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 3
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-117-B-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-117-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-117-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 3,
   "R2": 3
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-117-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5714285714285714
  },
  "expect": 7.0,
  "token": "7"
 },
 "PHY-BX3-117-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-117-C-01": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-117-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.5714285714285714
  },
  "expect": 10.5,
  "token": "10.5"
 },
 "PHY-BX3-117-C-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 1
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-117-C-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-117-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 20,
   "t": 10
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-117-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 20,
   "S": 5e-07
  },
  "expect": 0.68,
  "token": "0.68"
 },
 "PHY-BX3-117-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 11,
   "Rg": 350
  },
  "expect": 3500,
  "token": "3500"
 },
 "PHY-BX3-117-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 2.8274333882308133e-07,
   "L": 0.8
  },
  "expect": 1.060287520586555e-06,
  "token": "1.06\\times 10^{-6}"
 },
 "PHY-BX3-118-A-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 4,
   "R2": 4
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-118-A-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-118-A-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 3
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-118-A-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-118-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 50
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-118-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 4,
   "R2": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-118-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3333333333333333
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-118-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 8
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-118-B-01": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-118-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.3333333333333333
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-118-B-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 10
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-118-B-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-118-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 5
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-118-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 50,
   "S": 5e-07
  },
  "expect": 2.8,
  "token": "2.8"
 },
 "PHY-BX3-118-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 5
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-118-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 2.8274333882308133e-07,
   "L": 0.8
  },
  "expect": 1.4137166941154067e-06,
  "token": "1.41\\times 10^{-6}"
 },
 "PHY-BX3-118-C-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 4e+28,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 0.0001
  },
  "expect": 1.2799999999999998,
  "token": "1280"
 },
 "PHY-BX3-118-C-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 10,
   "S": 5e-07
  },
  "expect": 22.0,
  "token": "22"
 },
 "PHY-BX3-118-C-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 4
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-118-C-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-118-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 5.026548245743669e-07,
   "L": 1
  },
  "expect": 4.021238596594935e-06,
  "token": "4.02\\times 10^{-6}"
 },
 "PHY-BX3-118-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    12
   ]
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-118-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 1
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-118-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 2.4
  },
  "expect": 5.4,
  "token": "5.4"
 },
 "PHY-BX3-119-A-01": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-119-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.3333333333333333
  },
  "expect": 24.0,
  "token": "24"
 },
 "PHY-BX3-119-A-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-119-A-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-119-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-119-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 100,
   "S": 1e-06
  },
  "expect": 110.00000000000001,
  "token": "110"
 },
 "PHY-BX3-119-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 100
  },
  "expect": 1900,
  "token": "1900"
 },
 "PHY-BX3-119-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 2.8274333882308133e-07,
   "L": 1.2
  },
  "expect": 1.8849555921538756e-06,
  "token": "1.88\\times 10^{-6}"
 },
 "PHY-BX3-119-B-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 0.0001
  },
  "expect": 0.31999999999999995,
  "token": "320"
 },
 "PHY-BX3-119-B-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 5,
   "S": 2e-06
  },
  "expect": 0.0425,
  "token": "0.043"
 },
 "PHY-BX3-119-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 8,
   "b": 0.027777777777777776
  },
  "expect": 0.2222222222222222,
  "token": "0.222"
 },
 "PHY-BX3-119-B-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-119-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 1.1780972450961724e-06,
  "token": "1.18\\times 10^{-6}"
 },
 "PHY-BX3-119-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    4
   ]
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-119-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-119-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.7142857142857142
  },
  "expect": 5.714285714285714,
  "token": "5.714"
 },
 "PHY-BX3-119-C-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    2,
    6
   ]
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-119-C-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    6
   ]
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-119-C-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 2,
   "R2": 2
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-119-C-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-119-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 200
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-119-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 4,
   "R2": 3
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-119-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3333333333333333
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-119-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 10
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-120-A-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 4e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 5e-05
  },
  "expect": 0.15999999999999998,
  "token": "160"
 },
 "PHY-BX3-120-A-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 1,
   "S": 8e-07
  },
  "expect": 0.07,
  "token": "0.07"
 },
 "PHY-BX3-120-A-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 3,
   "b": 9
  },
  "expect": 27,
  "token": "27"
 },
 "PHY-BX3-120-A-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-120-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 5.026548245743669e-07,
   "L": 0.8
  },
  "expect": 6.283185307179586e-06,
  "token": "6.28\\times 10^{-6}"
 },
 "PHY-BX3-120-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    2
   ]
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-120-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 3
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-120-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 2.0
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-120-B-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    4,
    2
   ]
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-120-B-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    15,
    10
   ]
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-120-B-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 6,
   "R2": 6
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-120-B-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-120-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-120-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 3,
   "R2": 6
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-120-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.75
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-120-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 6
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-120-C-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-120-C-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 20
  },
  "expect": 26.31578947368421,
  "token": "26.316"
 },
 "PHY-BX3-120-C-03": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-120-C-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-120-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 9,
   "t": 4
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-120-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 20,
   "S": 5e-07
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-120-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-120-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 1.9634954084936206e-07,
   "L": 0.8
  },
  "expect": 4.908738521234051e-07,
  "token": "4.91\\times 10^{-7}"
 },
 "PHY-BX3-121-A-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    6,
    8
   ]
  },
  "expect": 14,
  "token": "14"
 },
 "PHY-BX3-121-A-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    2
   ]
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-121-A-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 3,
   "R2": 3
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-121-A-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-121-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-121-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 4,
   "R2": 6
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-121-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.5714285714285714
  },
  "expect": 21.0,
  "token": "21"
 },
 "PHY-BX3-121-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 12
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-121-B-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-121-B-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 10
  },
  "expect": 11.11111111111111,
  "token": "11.111"
 },
 "PHY-BX3-121-B-03": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-121-B-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-121-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 5,
   "t": 4
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-121-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 100,
   "S": 5e-07
  },
  "expect": 5.6,
  "token": "5.6"
 },
 "PHY-BX3-121-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 20
  },
  "expect": 26.31578947368421,
  "token": "26.316"
 },
 "PHY-BX3-121-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 2.8274333882308133e-07,
   "L": 0.5
  },
  "expect": 3.392920065876976e-06,
  "token": "3.39\\times 10^{-6}"
 },
 "PHY-BX3-121-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 0.5714285714285714
  },
  "expect": 28.0,
  "token": "28"
 },
 "PHY-BX3-121-C-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-121-C-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 5e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 0.0001
  },
  "expect": 0.7999999999999999,
  "token": "800"
 },
 "PHY-BX3-121-C-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-121-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 2.8274333882308133e-07,
   "L": 1
  },
  "expect": 8.48230016469244e-07,
  "token": "8.48\\times 10^{-7}"
 },
 "PHY-BX3-121-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    6
   ]
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-121-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 24,
   "b": 1
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-121-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 1.5
  },
  "expect": 3.5,
  "token": "3.5"
 },
 "PHY-BX3-122-A-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-122-A-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 900,
   "n": 3
  },
  "expect": 450.0,
  "token": "450"
 },
 "PHY-BX3-122-A-03": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-122-A-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-122-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-122-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 1,
   "S": 2e-06
  },
  "expect": 0.0085,
  "token": "8.5\\times 10^{-3}"
 },
 "PHY-BX3-122-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-122-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 5.026548245743669e-07,
   "L": 0.5
  },
  "expect": 3.015928947446201e-06,
  "token": "3.02\\times 10^{-6}"
 },
 "PHY-BX3-122-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.5714285714285714
  },
  "expect": 14.0,
  "token": "14"
 },
 "PHY-BX3-122-B-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 1
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-122-B-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 5e-05
  },
  "expect": 0.6399999999999999,
  "token": "640"
 },
 "PHY-BX3-122-B-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-122-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 1.6362461737446838e-06,
  "token": "1.64\\times 10^{-6}"
 },
 "PHY-BX3-122-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    6
   ]
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-122-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 75,
   "b": 5
  },
  "expect": 375,
  "token": "375"
 },
 "PHY-BX3-122-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.3333333333333333
  },
  "expect": 7.333333333333333,
  "token": "7.333"
 },
 "PHY-BX3-122-C-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 1,
   "S": 2e-06
  },
  "expect": 0.014,
  "token": "0.014"
 },
 "PHY-BX3-122-C-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 4,
   "b": 3
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-122-C-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    3,
    3
   ]
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-122-C-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-122-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 50
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-122-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 2,
   "R2": 4
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-122-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.3333333333333333
  },
  "expect": 36.0,
  "token": "36"
 },
 "PHY-BX3-122-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 4
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-123-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.3333333333333333
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-123-A-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-123-A-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 5e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.0002
  },
  "expect": 0.7999999999999999,
  "token": "800"
 },
 "PHY-BX3-123-A-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-123-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 2.8274333882308133e-07,
   "L": 0.8
  },
  "expect": 1.4137166941154067e-06,
  "token": "1.41\\times 10^{-6}"
 },
 "PHY-BX3-123-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    12
   ]
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-123-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 30,
   "b": 4
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-123-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 2.0
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-123-B-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 1,
   "S": 5e-07
  },
  "expect": 0.056,
  "token": "0.056"
 },
 "PHY-BX3-123-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 6,
   "b": 0.0625
  },
  "expect": 0.375,
  "token": "0.375"
 },
 "PHY-BX3-123-B-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    2,
    2
   ]
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-123-B-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-123-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-123-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 4,
   "R2": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-123-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.3333333333333333
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-123-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 8
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-123-C-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    6
   ]
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-123-C-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 2,
   "R2": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-123-C-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-123-C-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-123-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-123-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 2,
   "S": 2e-06
  },
  "expect": 1.1,
  "token": "1.1"
 },
 "PHY-BX3-123-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 200
  },
  "expect": 3800,
  "token": "3800"
 },
 "PHY-BX3-123-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.2566370614359172e-07,
   "L": 1.2
  },
  "expect": 8.377580409572782e-07,
  "token": "8.38\\times 10^{-7}"
 },
 "PHY-BX3-124-A-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 2,
   "S": 1e-06
  },
  "expect": 0.034,
  "token": "0.034"
 },
 "PHY-BX3-124-A-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 3,
   "b": 4
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-124-A-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    3,
    2
   ]
  },
  "expect": 5,
  "token": "5"
 },
 "PHY-BX3-124-A-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-124-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 50
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-124-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 6,
   "R1": 2,
   "R2": 3
  },
  "expect": 3.6,
  "token": "3.6"
 },
 "PHY-BX3-124-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.5714285714285714
  },
  "expect": 10.5,
  "token": "10.5"
 },
 "PHY-BX3-124-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-124-B-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    3
   ]
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-124-B-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 2,
   "R2": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-124-B-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 200
  },
  "expect": 3800,
  "token": "3800"
 },
 "PHY-BX3-124-B-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-124-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 10
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-124-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 50,
   "S": 2e-06
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-124-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 5
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-124-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 1.2566370614359172e-07,
   "L": 1
  },
  "expect": 2.5132741228718345e-07,
  "token": "2.51\\times 10^{-7}"
 },
 "PHY-BX3-124-C-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 5
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-124-C-02": {
  "kind": "fixed",
  "token": "欧姆定律适用于金属导体和"
 },
 "PHY-BX3-124-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.18181818181818182
  },
  "expect": 11.0,
  "token": "11"
 },
 "PHY-BX3-124-C-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-124-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 5.026548245743669e-07,
   "L": 1.2
  },
  "expect": 2.0943951023931957e-06,
  "token": "2.09\\times 10^{-6}"
 },
 "PHY-BX3-124-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    3
   ]
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-124-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 30,
   "b": 3
  },
  "expect": 90,
  "token": "90"
 },
 "PHY-BX3-124-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.2
  },
  "expect": 5.2,
  "token": "5.2"
 },
 "PHY-BX3-125-A-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    8
   ]
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-125-A-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 2,
   "R2": 3
  },
  "expect": 9.6,
  "token": "9.6"
 },
 "PHY-BX3-125-A-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 8,
   "Rg": 350
  },
  "expect": 2450,
  "token": "2450"
 },
 "PHY-BX3-125-A-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-125-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 15,
   "t": 2
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-125-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 20,
   "S": 2e-06
  },
  "expect": 11.0,
  "token": "11"
 },
 "PHY-BX3-125-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 50
  },
  "expect": 450,
  "token": "450"
 },
 "PHY-BX3-125-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 5.026548245743669e-07,
   "L": 0.8
  },
  "expect": 3.7699111843077512e-06,
  "token": "3.77\\times 10^{-6}"
 },
 "PHY-BX3-125-B-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 20
  },
  "expect": 10.526315789473685,
  "token": "10.526"
 },
 "PHY-BX3-125-B-02": {
  "kind": "fixed",
  "token": "欧姆定律适用于金属导体和"
 },
 "PHY-BX3-125-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.46153846153846156
  },
  "expect": 19.5,
  "token": "19.5"
 },
 "PHY-BX3-125-B-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-125-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 9.817477042468105e-07,
  "token": "9.82\\times 10^{-7}"
 },
 "PHY-BX3-125-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    6
   ]
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-125-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-125-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.3333333333333333
  },
  "expect": 5.333333333333333,
  "token": "5.333"
 },
 "PHY-BX3-125-C-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 10
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-125-C-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 5e-05
  },
  "expect": 1.2799999999999998,
  "token": "1280"
 },
 "PHY-BX3-125-C-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 1,
   "S": 1e-06
  },
  "expect": 0.017,
  "token": "0.017"
 },
 "PHY-BX3-125-C-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-125-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 100
  },
  "expect": 1900,
  "token": "1900"
 },
 "PHY-BX3-125-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 6,
   "R2": 4
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-125-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.6666666666666666
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-125-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 7
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-126-A-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 20
  },
  "expect": 2.6315789473684212,
  "token": "2.632"
 },
 "PHY-BX3-126-A-02": {
  "kind": "fixed",
  "token": "欧姆定律适用于金属导体和"
 },
 "PHY-BX3-126-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.7499999999999999
  },
  "expect": 10.666666666666668,
  "token": "10.667"
 },
 "PHY-BX3-126-A-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-126-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 12,
   "S": 6.361725123519333e-07,
   "L": 2
  },
  "expect": 3.8170350741116e-06,
  "token": "3.82\\times 10^{-6}"
 },
 "PHY-BX3-126-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    12
   ]
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-126-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 4
  },
  "expect": 80,
  "token": "80"
 },
 "PHY-BX3-126-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.3333333333333333
  },
  "expect": 4.333333333333333,
  "token": "4.333"
 },
 "PHY-BX3-126-B-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 1
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-126-B-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1.5e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 0.0001
  },
  "expect": 0.24000000000000002,
  "token": "240"
 },
 "PHY-BX3-126-B-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 20,
   "S": 2e-06
  },
  "expect": 11.0,
  "token": "11"
 },
 "PHY-BX3-126-B-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-126-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-126-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 8,
   "R1": 6,
   "R2": 3
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-126-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.4
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-126-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 8
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-126-C-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 3
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-126-C-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    10,
    2
   ]
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-126-C-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    10
   ]
  },
  "expect": 1.6666666666666667,
  "token": "1.667"
 },
 "PHY-BX3-126-C-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-126-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-126-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 10,
   "S": 5e-07
  },
  "expect": 0.34,
  "token": "0.34"
 },
 "PHY-BX3-126-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-126-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.2566370614359172e-07,
   "L": 0.5
  },
  "expect": 2.0106192982974676e-06,
  "token": "2.01\\times 10^{-6}"
 },
 "PHY-BX3-127-A-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-127-A-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 0.0001
  },
  "expect": 2.5599999999999996,
  "token": "2560"
 },
 "PHY-BX3-127-A-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 2,
   "S": 1e-06
  },
  "expect": 0.056,
  "token": "0.056"
 },
 "PHY-BX3-127-A-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-127-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-127-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 3,
   "R2": 3
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-127-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.5714285714285714
  },
  "expect": 14.0,
  "token": "14"
 },
 "PHY-BX3-127-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 9
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-127-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 0.0625
  },
  "expect": 0.3125,
  "token": "0.312"
 },
 "PHY-BX3-127-B-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    5,
    10
   ]
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-127-B-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    6
   ]
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-127-B-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-127-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 10
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-127-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 2,
   "S": 5e-07
  },
  "expect": 4.4,
  "token": "4.4"
 },
 "PHY-BX3-127-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 960,
   "n": 25
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-127-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 5.026548245743669e-07,
   "L": 1
  },
  "expect": 2.0106192982974676e-06,
  "token": "2.01\\times 10^{-6}"
 },
 "PHY-BX3-127-C-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 4,
   "R2": 3
  },
  "expect": 13.714285714285714,
  "token": "13.714"
 },
 "PHY-BX3-127-C-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-127-C-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 3
  },
  "expect": 250.0,
  "token": "250"
 },
 "PHY-BX3-127-C-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-127-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 1.9634954084936205e-06,
  "token": "1.96\\times 10^{-6}"
 },
 "PHY-BX3-127-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    2
   ]
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-127-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 1
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-127-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.2
  },
  "expect": 5.2,
  "token": "5.2"
 },
 "PHY-BX3-128-A-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 25
  },
  "expect": 125,
  "token": "125"
 },
 "PHY-BX3-128-A-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    2,
    9
   ]
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-128-A-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    24,
    2
   ]
  },
  "expect": 1.8461538461538463,
  "token": "1.846"
 },
 "PHY-BX3-128-A-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-128-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 20,
   "t": 2
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-128-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 100,
   "S": 5e-07
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-128-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-128-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 5.026548245743669e-07,
   "L": 1.2
  },
  "expect": 1.2566370614359173e-06,
  "token": "1.26\\times 10^{-6}"
 },
 "PHY-BX3-128-B-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 9,
   "R2": 2
  },
  "expect": 9.818181818181818,
  "token": "9.818"
 },
 "PHY-BX3-128-B-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-128-B-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 98,
   "n": 8
  },
  "expect": 14.0,
  "token": "14"
 },
 "PHY-BX3-128-B-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-128-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 2.8274333882308133e-07,
   "L": 0.8
  },
  "expect": 3.5342917352885163e-06,
  "token": "3.53\\times 10^{-6}"
 },
 "PHY-BX3-128-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    6
   ]
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-128-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 6
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-128-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.7142857142857142
  },
  "expect": 5.714285714285714,
  "token": "5.714"
 },
 "PHY-BX3-128-C-01": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-128-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.4
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-128-C-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-128-C-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-128-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-128-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 4,
   "R2": 6
  },
  "expect": 1.8,
  "token": "1.8"
 },
 "PHY-BX3-128-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.6666666666666666
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-128-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 10
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-129-A-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 3,
   "R2": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-129-A-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-129-A-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 20
  },
  "expect": 26.31578947368421,
  "token": "26.316"
 },
 "PHY-BX3-129-A-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-129-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 7.853981633974482e-07,
  "token": "7.85\\times 10^{-7}"
 },
 "PHY-BX3-129-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    12
   ]
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-129-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 2
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-129-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.3333333333333333
  },
  "expect": 4.333333333333333,
  "token": "4.333"
 },
 "PHY-BX3-129-B-01": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-129-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.4
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-129-B-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-129-B-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-129-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-129-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 4,
   "R2": 3
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-129-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.8888888888888888
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-129-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 6
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-129-C-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 4e+28,
   "q": 1.6e-19,
   "S": 8e-07,
   "v": 8e-05
  },
  "expect": 0.40959999999999996,
  "token": "409.6"
 },
 "PHY-BX3-129-C-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 10,
   "S": 2e-06
  },
  "expect": 5.5,
  "token": "5.5"
 },
 "PHY-BX3-129-C-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-129-C-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-129-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 30,
   "t": 20
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-129-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 100,
   "S": 2e-06
  },
  "expect": 1.4,
  "token": "1.4"
 },
 "PHY-BX3-129-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-129-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 4.908738521234052e-07,
  "token": "4.91\\times 10^{-7}"
 },
 "PHY-BX3-130-A-01": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-130-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.4
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-130-A-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-130-A-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-130-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-130-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 2,
   "R2": 2
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-130-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.18181818181818182
  },
  "expect": 11.0,
  "token": "11"
 },
 "PHY-BX3-130-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 15
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-130-B-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2.5e+28,
   "q": 1.6e-19,
   "S": 1.5e-06,
   "v": 8e-05
  },
  "expect": 0.48,
  "token": "480"
 },
 "PHY-BX3-130-B-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 100,
   "S": 2e-06
  },
  "expect": 55.00000000000001,
  "token": "55"
 },
 "PHY-BX3-130-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 4,
   "b": 0.1111111111111111
  },
  "expect": 0.4444444444444444,
  "token": "0.444"
 },
 "PHY-BX3-130-B-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-130-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 1
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-130-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 5,
   "S": 1e-06
  },
  "expect": 5.5,
  "token": "5.5"
 },
 "PHY-BX3-130-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 20
  },
  "expect": 5.2631578947368425,
  "token": "5.263"
 },
 "PHY-BX3-130-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.9634954084936206e-07,
   "L": 0.8
  },
  "expect": 1.9634954084936205e-06,
  "token": "1.96\\times 10^{-6}"
 },
 "PHY-BX3-130-C-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    10,
    30
   ]
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-130-C-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    30,
    24
   ]
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-130-C-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 18,
   "R1": 2,
   "R2": 2
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-130-C-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-130-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 7.068583470577033e-08,
   "L": 0.5
  },
  "expect": 2.8274333882308133e-07,
  "token": "2.83\\times 10^{-7}"
 },
 "PHY-BX3-130-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    8
   ]
  },
  "expect": 2.1818181818181817,
  "token": "2.182"
 },
 "PHY-BX3-130-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 2
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-130-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.5
  },
  "expect": 5.5,
  "token": "5.5"
 },
 "PHY-BX3-131-A-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 8e-07,
   "v": 8e-05
  },
  "expect": 0.20479999999999998,
  "token": "204.8"
 },
 "PHY-BX3-131-A-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 50,
   "S": 5e-07
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-131-A-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 9
  },
  "expect": 90,
  "token": "90"
 },
 "PHY-BX3-131-A-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-131-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 1
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-131-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 5,
   "S": 2e-06
  },
  "expect": 0.0425,
  "token": "0.043"
 },
 "PHY-BX3-131-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-131-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 2.8274333882308133e-07,
   "L": 1.2
  },
  "expect": 4.712388980384689e-07,
  "token": "4.71\\times 10^{-7}"
 },
 "PHY-BX3-131-B-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    3,
    20
   ]
  },
  "expect": 23,
  "token": "23"
 },
 "PHY-BX3-131-B-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    2
   ]
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-131-B-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 3,
   "R2": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-131-B-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-131-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 12,
   "S": 1.1309733552923253e-06,
   "L": 0.5
  },
  "expect": 2.7143360527015808e-05,
  "token": "2.71\\times 10^{-5}"
 },
 "PHY-BX3-131-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    5,
    15
   ]
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-131-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 30,
   "b": 1
  },
  "expect": 30,
  "token": "30"
 },
 "PHY-BX3-131-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 2.4
  },
  "expect": 4.4,
  "token": "4.4"
 },
 "PHY-BX3-131-C-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-131-C-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 5
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-131-C-03": {
  "kind": "fixed",
  "token": "电阻率只与材料性质和温度"
 },
 "PHY-BX3-131-C-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-131-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 200
  },
  "expect": 3800,
  "token": "3800"
 },
 "PHY-BX3-131-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 6,
   "R2": 3
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-131-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-131-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 9
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-132-A-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    8,
    10
   ]
  },
  "expect": 18,
  "token": "18"
 },
 "PHY-BX3-132-A-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    4
   ]
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-132-A-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 3,
   "R2": 6
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-132-A-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-132-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 5.026548245743669e-07,
   "L": 1
  },
  "expect": 1.5079644737231006e-06,
  "token": "1.51\\times 10^{-6}"
 },
 "PHY-BX3-132-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    6
   ]
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-132-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 1
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-132-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 1.2
  },
  "expect": 3.2,
  "token": "3.2"
 },
 "PHY-BX3-132-B-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-132-B-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 10
  },
  "expect": 22.22222222222222,
  "token": "22.222"
 },
 "PHY-BX3-132-B-03": {
  "kind": "fixed",
  "token": "电阻率只与材料性质和温度"
 },
 "PHY-BX3-132-B-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-132-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 200
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-132-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 3,
   "R2": 6
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-132-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.3333333333333333
  },
  "expect": 27.0,
  "token": "27"
 },
 "PHY-BX3-132-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 6
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-132-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.5714285714285714
  },
  "expect": 7.0,
  "token": "7"
 },
 "PHY-BX3-132-C-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 5,
   "t": 4
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-132-C-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 0.0001
  },
  "expect": 1.2799999999999998,
  "token": "1280"
 },
 "PHY-BX3-132-C-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-132-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 15,
   "t": 5
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-132-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 50,
   "S": 2e-06
  },
  "expect": 27.500000000000004,
  "token": "27.5"
 },
 "PHY-BX3-132-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 50
  },
  "expect": 450,
  "token": "450"
 },
 "PHY-BX3-132-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 1.2566370614359172e-07,
   "L": 0.5
  },
  "expect": 1.2566370614359173e-06,
  "token": "1.26\\times 10^{-6}"
 },
 "PHY-BX3-133-A-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-133-A-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 20
  },
  "expect": 10.526315789473685,
  "token": "10.526"
 },
 "PHY-BX3-133-A-03": {
  "kind": "fixed",
  "token": "电阻率只与材料性质和温度"
 },
 "PHY-BX3-133-A-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-133-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 8,
   "Rg": 980
  },
  "expect": 6860,
  "token": "6860"
 },
 "PHY-BX3-133-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 3,
   "R2": 2
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-133-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 1.0
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-133-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 5
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-133-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.3333333333333333
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-133-B-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 5,
   "t": 5
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-133-B-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 5e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.0001
  },
  "expect": 0.39999999999999997,
  "token": "400"
 },
 "PHY-BX3-133-B-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-133-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 15,
   "t": 1
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-133-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 2,
   "S": 1e-06
  },
  "expect": 0.034,
  "token": "0.034"
 },
 "PHY-BX3-133-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 5
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-133-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 5.026548245743669e-07,
   "L": 1.2
  },
  "expect": 4.188790204786391e-06,
  "token": "4.19\\times 10^{-6}"
 },
 "PHY-BX3-133-C-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 1,
   "S": 5e-07
  },
  "expect": 0.034,
  "token": "0.034"
 },
 "PHY-BX3-133-C-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 2
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-133-C-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    18,
    3
   ]
  },
  "expect": 21,
  "token": "21"
 },
 "PHY-BX3-133-C-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-133-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.9634954084936206e-07,
   "L": 0.8
  },
  "expect": 1.9634954084936205e-06,
  "token": "1.96\\times 10^{-6}"
 },
 "PHY-BX3-133-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    3
   ]
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-133-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 25,
   "b": 8
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-133-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 2.4
  },
  "expect": 8.4,
  "token": "8.4"
 },
 "PHY-BX3-134-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.75
  },
  "expect": 6.666666666666667,
  "token": "6.667"
 },
 "PHY-BX3-134-A-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 5
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-134-A-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.0001
  },
  "expect": 0.07999999999999999,
  "token": "80"
 },
 "PHY-BX3-134-A-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-134-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-134-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 1,
   "S": 1e-06
  },
  "expect": 0.017,
  "token": "0.017"
 },
 "PHY-BX3-134-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-134-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 5.026548245743669e-07,
   "L": 1.2
  },
  "expect": 3.3510321638291128e-06,
  "token": "3.35\\times 10^{-6}"
 },
 "PHY-BX3-134-B-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 4.4e-07,
   "L": 3,
   "S": 8e-07
  },
  "expect": 1.6500000000000001,
  "token": "1.65"
 },
 "PHY-BX3-134-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 0.25
  },
  "expect": 1.25,
  "token": "1.25"
 },
 "PHY-BX3-134-B-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    3,
    4
   ]
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-134-B-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-134-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.9634954084936206e-07,
   "L": 0.8
  },
  "expect": 7.363107781851077e-07,
  "token": "7.36\\times 10^{-7}"
 },
 "PHY-BX3-134-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    18,
    12
   ]
  },
  "expect": 7.2,
  "token": "7.2"
 },
 "PHY-BX3-134-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 6
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-134-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.3333333333333333
  },
  "expect": 7.333333333333333,
  "token": "7.333"
 },
 "PHY-BX3-134-C-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    5,
    8
   ]
  },
  "expect": 3.076923076923077,
  "token": "3.077"
 },
 "PHY-BX3-134-C-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 15,
   "R2": 5
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-134-C-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-134-C-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-134-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 25,
   "Rg": 760
  },
  "expect": 18240,
  "token": "18240"
 },
 "PHY-BX3-134-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 6,
   "R2": 2
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-134-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.75
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-134-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 6
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-135-A-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 50,
   "S": 1e-06
  },
  "expect": 2.8,
  "token": "2.8"
 },
 "PHY-BX3-135-A-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 4,
   "b": 16
  },
  "expect": 64,
  "token": "64"
 },
 "PHY-BX3-135-A-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    2,
    8
   ]
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-135-A-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-135-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.2566370614359172e-07,
   "L": 1
  },
  "expect": 1.0053096491487338e-06,
  "token": "1.01\\times 10^{-6}"
 },
 "PHY-BX3-135-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    4
   ]
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-135-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 36,
   "b": 2
  },
  "expect": 72,
  "token": "72"
 },
 "PHY-BX3-135-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 2.4
  },
  "expect": 5.4,
  "token": "5.4"
 },
 "PHY-BX3-135-B-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    18,
    15
   ]
  },
  "expect": 8.181818181818182,
  "token": "8.182"
 },
 "PHY-BX3-135-B-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 36,
   "R1": 5,
   "R2": 5
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-135-B-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 8,
   "Rg": 570
  },
  "expect": 3990,
  "token": "3990"
 },
 "PHY-BX3-135-B-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-135-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 50
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-135-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 2,
   "R2": 3
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-135-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.18181818181818182
  },
  "expect": 49.5,
  "token": "49.5"
 },
 "PHY-BX3-135-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 9
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-135-C-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 3
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-135-C-02": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-135-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.6666666666666666
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-135-C-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-135-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 36,
   "t": 3
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-135-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 5,
   "S": 2e-06
  },
  "expect": 2.75,
  "token": "2.75"
 },
 "PHY-BX3-135-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-135-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.2566370614359172e-07,
   "L": 0.8
  },
  "expect": 4.712388980384689e-07,
  "token": "4.71\\times 10^{-7}"
 },
 "PHY-BX3-136-A-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    12
   ]
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-136-A-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 2,
   "R2": 4
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-136-A-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 8,
   "Rg": 900
  },
  "expect": 6300,
  "token": "6300"
 },
 "PHY-BX3-136-A-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-136-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-136-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 3,
   "R2": 6
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-136-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.8888888888888888
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-136-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 5
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-136-B-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 20
  },
  "expect": 2.6315789473684212,
  "token": "2.632"
 },
 "PHY-BX3-136-B-02": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-136-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.18181818181818182
  },
  "expect": 27.5,
  "token": "27.5"
 },
 "PHY-BX3-136-B-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-136-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-136-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 4.4e-07,
   "L": 20,
   "S": 2e-06
  },
  "expect": 4.4,
  "token": "4.4"
 },
 "PHY-BX3-136-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 570,
   "n": 11
  },
  "expect": 57.0,
  "token": "57"
 },
 "PHY-BX3-136-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.2566370614359172e-07,
   "L": 0.5
  },
  "expect": 2.5132741228718346e-06,
  "token": "2.51\\times 10^{-6}"
 },
 "PHY-BX3-136-C-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 1
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-136-C-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 5e-05
  },
  "expect": 0.31999999999999995,
  "token": "320"
 },
 "PHY-BX3-136-C-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 50,
   "S": 2e-06
  },
  "expect": 0.7,
  "token": "0.7"
 },
 "PHY-BX3-136-C-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-136-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 2.8274333882308133e-07,
   "L": 1.2
  },
  "expect": 1.4137166941154067e-06,
  "token": "1.41\\times 10^{-6}"
 },
 "PHY-BX3-136-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    15,
    20
   ]
  },
  "expect": 8.571428571428571,
  "token": "8.571"
 },
 "PHY-BX3-136-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 18,
   "b": 9
  },
  "expect": 162,
  "token": "162"
 },
 "PHY-BX3-136-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.2
  },
  "expect": 7.2,
  "token": "7.2"
 },
 "PHY-BX3-137-A-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 10
  },
  "expect": 11.11111111111111,
  "token": "11.111"
 },
 "PHY-BX3-137-A-02": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-137-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 0.6666666666666666
  },
  "expect": 24.0,
  "token": "24"
 },
 "PHY-BX3-137-A-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-137-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 15,
   "t": 4
  },
  "expect": 3.75,
  "token": "3.75"
 },
 "PHY-BX3-137-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 1,
   "S": 1e-06
  },
  "expect": 1.1,
  "token": "1.1"
 },
 "PHY-BX3-137-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-137-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 5.026548245743669e-07,
   "L": 0.8
  },
  "expect": 3.141592653589793e-06,
  "token": "3.14\\times 10^{-6}"
 },
 "PHY-BX3-137-B-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 24,
   "t": 5
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-137-B-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.0002
  },
  "expect": 1.2799999999999998,
  "token": "1280"
 },
 "PHY-BX3-137-B-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 8,
   "S": 1.5e-06
  },
  "expect": 0.29866666666666664,
  "token": "0.299"
 },
 "PHY-BX3-137-B-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-137-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 1.7671458676442586e-06,
   "L": 1
  },
  "expect": 3.534291735288517e-06,
  "token": "3.53\\times 10^{-6}"
 },
 "PHY-BX3-137-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    7
   ]
  },
  "expect": 1.5555555555555556,
  "token": "1.556"
 },
 "PHY-BX3-137-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-137-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 2.4
  },
  "expect": 4.4,
  "token": "4.4"
 },
 "PHY-BX3-137-C-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 2
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-137-C-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    10,
    12
   ]
  },
  "expect": 22,
  "token": "22"
 },
 "PHY-BX3-137-C-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    5
   ]
  },
  "expect": 2.727272727272727,
  "token": "2.727"
 },
 "PHY-BX3-137-C-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-137-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-137-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 6,
   "R1": 3,
   "R2": 6
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-137-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.18181818181818182
  },
  "expect": 33.0,
  "token": "33"
 },
 "PHY-BX3-137-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 6
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-138-A-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 10
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-138-A-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 4e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.0001
  },
  "expect": 0.31999999999999995,
  "token": "320"
 },
 "PHY-BX3-138-A-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 10,
   "S": 2e-06
  },
  "expect": 0.13999999999999999,
  "token": "0.14"
 },
 "PHY-BX3-138-A-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-138-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 1.2566370614359172e-07,
   "L": 1
  },
  "expect": 6.283185307179586e-07,
  "token": "6.28\\times 10^{-7}"
 },
 "PHY-BX3-138-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    8
   ]
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-138-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 9
  },
  "expect": 135,
  "token": "135"
 },
 "PHY-BX3-138-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 2.0
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-138-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 0.1111111111111111
  },
  "expect": 0.5555555555555556,
  "token": "0.556"
 },
 "PHY-BX3-138-B-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    4,
    4
   ]
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-138-B-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    6
   ]
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-138-B-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-138-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 196
  },
  "expect": 1764,
  "token": "1764"
 },
 "PHY-BX3-138-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 4,
   "R2": 4
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-138-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.4615384615384615
  },
  "expect": 21.666666666666668,
  "token": "21.667"
 },
 "PHY-BX3-138-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 24
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-138-C-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 9,
   "R2": 2
  },
  "expect": 4.909090909090909,
  "token": "4.909"
 },
 "PHY-BX3-138-C-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 50
  },
  "expect": 450,
  "token": "450"
 },
 "PHY-BX3-138-C-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 20
  },
  "expect": 2.6315789473684212,
  "token": "2.632"
 },
 "PHY-BX3-138-C-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-138-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 5,
   "t": 1
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-138-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 2,
   "S": 1e-06
  },
  "expect": 0.056,
  "token": "0.056"
 },
 "PHY-BX3-138-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 200
  },
  "expect": 3800,
  "token": "3800"
 },
 "PHY-BX3-138-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 2.8274333882308133e-07,
   "L": 0.8
  },
  "expect": 1.7671458676442582e-06,
  "token": "1.77\\times 10^{-6}"
 },
 "PHY-BX3-139-A-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 4
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-139-A-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    5,
    4
   ]
  },
  "expect": 9,
  "token": "9"
 },
 "PHY-BX3-139-A-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    4
   ]
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-139-A-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-139-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-139-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 6,
   "R2": 6
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-139-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.6666666666666666
  },
  "expect": 13.5,
  "token": "13.5"
 },
 "PHY-BX3-139-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 7
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-139-B-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 3,
   "R2": 2
  },
  "expect": 7.2,
  "token": "7.2"
 },
 "PHY-BX3-139-B-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 50
  },
  "expect": 450,
  "token": "450"
 },
 "PHY-BX3-139-B-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 20
  },
  "expect": 10.526315789473685,
  "token": "10.526"
 },
 "PHY-BX3-139-B-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-139-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 36,
   "t": 6
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-139-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 30,
   "S": 3e-06
  },
  "expect": 0.5599999999999999,
  "token": "0.56"
 },
 "PHY-BX3-139-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 5
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-139-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 1.1780972450961724e-06,
  "token": "1.18\\times 10^{-6}"
 },
 "PHY-BX3-139-C-01": {
  "kind": "fixed",
  "token": "串联电路中各处电流相等，"
 },
 "PHY-BX3-139-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.7499999999999999
  },
  "expect": 5.333333333333334,
  "token": "5.333"
 },
 "PHY-BX3-139-C-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 4
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-139-C-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-139-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 2.8274333882308133e-07,
   "L": 1.2
  },
  "expect": 9.424777960769378e-07,
  "token": "9.42\\times 10^{-7}"
 },
 "PHY-BX3-139-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    2
   ]
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-139-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 8
  },
  "expect": 160,
  "token": "160"
 },
 "PHY-BX3-139-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 1.5
  },
  "expect": 3.5,
  "token": "3.5"
 },
 "PHY-BX3-140-A-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 6,
   "R2": 2
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-140-A-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 100
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-140-A-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 20
  },
  "expect": 5.2631578947368425,
  "token": "5.263"
 },
 "PHY-BX3-140-A-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-140-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 5,
   "t": 10
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-140-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 5,
   "S": 5e-07
  },
  "expect": 0.27999999999999997,
  "token": "0.28"
 },
 "PHY-BX3-140-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-140-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 3.141592653589793e-06,
  "token": "3.14\\times 10^{-6}"
 },
 "PHY-BX3-140-B-01": {
  "kind": "fixed",
  "token": "串联电路中各处电流相等，"
 },
 "PHY-BX3-140-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.75
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-140-B-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-140-B-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-140-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 8.181230868723419e-07,
  "token": "8.18\\times 10^{-7}"
 },
 "PHY-BX3-140-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    2
   ]
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-140-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 4
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-140-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 1.0
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-140-C-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+28,
   "q": 1.6e-19,
   "S": 1.2e-06,
   "v": 0.0005
  },
  "expect": 0.9599999999999997,
  "token": "960"
 },
 "PHY-BX3-140-C-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 50,
   "S": 2e-06
  },
  "expect": 0.42500000000000004,
  "token": "0.425"
 },
 "PHY-BX3-140-C-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 2
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-140-C-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-140-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-140-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 2,
   "R2": 2
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-140-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.5714285714285714
  },
  "expect": 8.75,
  "token": "8.75"
 },
 "PHY-BX3-140-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9,
   "b": 19
  },
  "expect": 0.47368421052631576,
  "token": "0.474"
 },
 "PHY-BX3-141-A-01": {
  "kind": "fixed",
  "token": "串联电路中各处电流相等，"
 },
 "PHY-BX3-141-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 0.8888888888888888
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-141-A-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-141-A-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-141-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 5.026548245743669e-07,
   "L": 0.8
  },
  "expect": 1.256637061435917e-06,
  "token": "1.26\\times 10^{-6}"
 },
 "PHY-BX3-141-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    10,
    20
   ]
  },
  "expect": 6.666666666666667,
  "token": "6.667"
 },
 "PHY-BX3-141-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 75,
   "b": 8
  },
  "expect": 600,
  "token": "600"
 },
 "PHY-BX3-141-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.5
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-141-B-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.0001
  },
  "expect": 0.6399999999999999,
  "token": "640"
 },
 "PHY-BX3-141-B-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 20,
   "S": 2e-06
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-141-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 4,
   "b": 0.25
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-141-B-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-141-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 500
  },
  "expect": 1000,
  "token": "1000"
 },
 "PHY-BX3-141-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 3,
   "R2": 3
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-141-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.75
  },
  "expect": 6.666666666666667,
  "token": "6.667"
 },
 "PHY-BX3-141-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 12
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-141-C-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    6,
    5
   ]
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-141-C-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    6
   ]
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-141-C-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 6,
   "R2": 4
  },
  "expect": 14.4,
  "token": "14.4"
 },
 "PHY-BX3-141-C-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-141-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 4
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-141-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 2,
   "S": 1e-06
  },
  "expect": 2.2,
  "token": "2.2"
 },
 "PHY-BX3-141-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 6,
   "Rg": 570
  },
  "expect": 2850,
  "token": "2850"
 },
 "PHY-BX3-141-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 1.3089969389957471e-06,
  "token": "1.31\\times 10^{-6}"
 },
 "PHY-BX3-142-A-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 5e+28,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 0.0001
  },
  "expect": 1.5999999999999999,
  "token": "1600"
 },
 "PHY-BX3-142-A-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 2,
   "S": 2e-06
  },
  "expect": 0.028,
  "token": "0.028"
 },
 "PHY-BX3-142-A-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 4,
   "b": 9
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-142-A-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-142-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 200
  },
  "expect": 3800,
  "token": "3800"
 },
 "PHY-BX3-142-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 6,
   "R1": 4,
   "R2": 6
  },
  "expect": 3.6,
  "token": "3.6"
 },
 "PHY-BX3-142-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.18181818181818182
  },
  "expect": 55.0,
  "token": "55"
 },
 "PHY-BX3-142-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 10
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-142-B-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    10,
    5
   ]
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-142-B-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    3
   ]
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-142-B-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 3,
   "R2": 6
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-142-B-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-142-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 16,
   "t": 5
  },
  "expect": 3.2,
  "token": "3.2"
 },
 "PHY-BX3-142-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 50,
   "S": 1e-06
  },
  "expect": 0.8500000000000001,
  "token": "0.85"
 },
 "PHY-BX3-142-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 20
  },
  "expect": 10.526315789473685,
  "token": "10.526"
 },
 "PHY-BX3-142-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 2.8274333882308133e-07,
   "L": 1
  },
  "expect": 2.2619467105846507e-06,
  "token": "2.26\\times 10^{-6}"
 },
 "PHY-BX3-142-C-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 200
  },
  "expect": 3800,
  "token": "3800"
 },
 "PHY-BX3-142-C-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 3
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-142-C-03": {
  "kind": "fixed",
  "token": "欧姆定律适用于金属导体和"
 },
 "PHY-BX3-142-C-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-142-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.2566370614359172e-07,
   "L": 0.8
  },
  "expect": 4.712388980384689e-07,
  "token": "4.71\\times 10^{-7}"
 },
 "PHY-BX3-142-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    12
   ]
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-142-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 8
  },
  "expect": 96,
  "token": "96"
 },
 "PHY-BX3-142-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 3.1578947368421053
  },
  "expect": 6.157894736842105,
  "token": "6.158"
 },
 "PHY-BX3-143-A-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    30,
    15
   ]
  },
  "expect": 45,
  "token": "45"
 },
 "PHY-BX3-143-A-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    4
   ]
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-143-A-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 9,
   "R1": 5,
   "R2": 15
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-143-A-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-143-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 6
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-143-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 20,
   "S": 5e-07
  },
  "expect": 44.0,
  "token": "44"
 },
 "PHY-BX3-143-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 360
  },
  "expect": 1440,
  "token": "1440"
 },
 "PHY-BX3-143-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 2.8274333882308133e-07,
   "L": 0.5
  },
  "expect": 1.1309733552923253e-06,
  "token": "1.13\\times 10^{-6}"
 },
 "PHY-BX3-143-B-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 500
  },
  "expect": 1000,
  "token": "1000"
 },
 "PHY-BX3-143-B-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 240,
   "n": 3
  },
  "expect": 120.0,
  "token": "120"
 },
 "PHY-BX3-143-B-03": {
  "kind": "fixed",
  "token": "欧姆定律适用于金属导体和"
 },
 "PHY-BX3-143-B-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-143-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 5.026548245743669e-07,
   "L": 0.5
  },
  "expect": 5.026548245743669e-06,
  "token": "5.03\\times 10^{-6}"
 },
 "PHY-BX3-143-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    7,
    12
   ]
  },
  "expect": 4.421052631578948,
  "token": "4.421"
 },
 "PHY-BX3-143-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 7
  },
  "expect": 105,
  "token": "105"
 },
 "PHY-BX3-143-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.2
  },
  "expect": 4.2,
  "token": "4.2"
 },
 "PHY-BX3-143-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 7.0,
   "b": 0.4
  },
  "expect": 17.5,
  "token": "17.5"
 },
 "PHY-BX3-143-C-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-143-C-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 5e-05
  },
  "expect": 0.31999999999999995,
  "token": "320"
 },
 "PHY-BX3-143-C-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-143-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 200
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-143-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 5,
   "R1": 8,
   "R2": 4
  },
  "expect": 1.6666666666666667,
  "token": "1.667"
 },
 "PHY-BX3-143-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.46153846153846156
  },
  "expect": 26.0,
  "token": "26"
 },
 "PHY-BX3-143-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 8
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-144-A-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 100
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-144-A-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 3
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-144-A-03": {
  "kind": "fixed",
  "token": "欧姆定律适用于金属导体和"
 },
 "PHY-BX3-144-A-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-144-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 1.2566370614359172e-07,
   "L": 0.8
  },
  "expect": 7.853981633974482e-07,
  "token": "7.85\\times 10^{-7}"
 },
 "PHY-BX3-144-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    20,
    10
   ]
  },
  "expect": 6.666666666666667,
  "token": "6.667"
 },
 "PHY-BX3-144-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 25,
   "b": 3
  },
  "expect": 75,
  "token": "75"
 },
 "PHY-BX3-144-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.2
  },
  "expect": 5.2,
  "token": "5.2"
 },
 "PHY-BX3-144-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.5714285714285714
  },
  "expect": 8.75,
  "token": "8.75"
 },
 "PHY-BX3-144-B-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 5
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-144-B-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+29,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 5e-05
  },
  "expect": 0.7999999999999999,
  "token": "800"
 },
 "PHY-BX3-144-B-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-144-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-144-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 4,
   "R2": 3
  },
  "expect": 1.2857142857142858,
  "token": "1.286"
 },
 "PHY-BX3-144-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.46153846153846156
  },
  "expect": 13.0,
  "token": "13"
 },
 "PHY-BX3-144-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 8
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-144-C-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 100,
   "S": 5e-07
  },
  "expect": 3.4000000000000004,
  "token": "3.4"
 },
 "PHY-BX3-144-C-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 2
  },
  "expect": 4,
  "token": "4"
 },
 "PHY-BX3-144-C-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    4,
    5
   ]
  },
  "expect": 9,
  "token": "9"
 },
 "PHY-BX3-144-C-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-144-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 30,
   "t": 4
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-144-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 4.4e-07,
   "L": 2,
   "S": 5e-07
  },
  "expect": 1.7600000000000002,
  "token": "1.76"
 },
 "PHY-BX3-144-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 200
  },
  "expect": 3800,
  "token": "3800"
 },
 "PHY-BX3-144-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 6.544984694978736e-07,
  "token": "6.54\\times 10^{-7}"
 },
 "PHY-BX3-145-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.4
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-145-A-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 24,
   "t": 4
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-145-A-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 5e-05
  },
  "expect": 0.039999999999999994,
  "token": "40"
 },
 "PHY-BX3-145-A-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-145-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 15,
   "Rg": 300
  },
  "expect": 4200,
  "token": "4200"
 },
 "PHY-BX3-145-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 6,
   "R2": 3
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-145-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 7.0,
   "b": 0.4
  },
  "expect": 17.5,
  "token": "17.5"
 },
 "PHY-BX3-145-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 8
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-145-B-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 20,
   "S": 5e-07
  },
  "expect": 0.68,
  "token": "0.68"
 },
 "PHY-BX3-145-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 0.25
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-145-B-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    8,
    6
   ]
  },
  "expect": 14,
  "token": "14"
 },
 "PHY-BX3-145-B-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-145-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 5,
   "t": 5
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-145-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 20,
   "S": 1e-06
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-145-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 5
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-145-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 2.8274333882308133e-07,
   "L": 0.8
  },
  "expect": 2.8274333882308133e-06,
  "token": "2.83\\times 10^{-6}"
 },
 "PHY-BX3-145-C-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    8
   ]
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-145-C-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 4,
   "R2": 6
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-145-C-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 50
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-145-C-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-145-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 5.026548245743669e-07,
   "L": 0.5
  },
  "expect": 6.031857894892402e-06,
  "token": "6.03\\times 10^{-6}"
 },
 "PHY-BX3-145-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    30
   ]
  },
  "expect": 3.5294117647058822,
  "token": "3.529"
 },
 "PHY-BX3-145-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 36,
   "b": 5
  },
  "expect": 180,
  "token": "180"
 },
 "PHY-BX3-145-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.7142857142857142
  },
  "expect": 7.714285714285714,
  "token": "7.714"
 },
 "PHY-BX3-146-A-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 10,
   "S": 1e-06
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-146-A-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 9
  },
  "expect": 135,
  "token": "135"
 },
 "PHY-BX3-146-A-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    8,
    2
   ]
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-146-A-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-146-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 30,
   "t": 10
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-146-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 50,
   "S": 2e-06
  },
  "expect": 0.42500000000000004,
  "token": "0.425"
 },
 "PHY-BX3-146-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 60
  },
  "expect": 540,
  "token": "540"
 },
 "PHY-BX3-146-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 2.8274333882308133e-07,
   "L": 0.8
  },
  "expect": 7.068583470577033e-07,
  "token": "7.07\\times 10^{-7}"
 },
 "PHY-BX3-146-B-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    12
   ]
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-146-B-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 4,
   "R2": 3
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-146-B-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 900
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-146-B-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-146-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 3.926990816987241e-06,
  "token": "3.93\\times 10^{-6}"
 },
 "PHY-BX3-146-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    3
   ]
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-146-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 36,
   "b": 1
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-146-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.7142857142857142
  },
  "expect": 7.714285714285714,
  "token": "7.714"
 },
 "PHY-BX3-146-C-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 5
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-146-C-02": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-146-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.8888888888888888
  },
  "expect": 13.5,
  "token": "13.5"
 },
 "PHY-BX3-146-C-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-146-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-146-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 4,
   "R2": 15
  },
  "expect": 3.1578947368421053,
  "token": "3.158"
 },
 "PHY-BX3-146-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.75
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-146-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9,
   "b": 12
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-147-A-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    5,
    18
   ]
  },
  "expect": 3.9130434782608696,
  "token": "3.913"
 },
 "PHY-BX3-147-A-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 6,
   "R2": 4
  },
  "expect": 7.2,
  "token": "7.2"
 },
 "PHY-BX3-147-A-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-147-A-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-147-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 7.853981633974482e-07,
   "L": 1.2
  },
  "expect": 1.3089969389957471e-06,
  "token": "1.31\\times 10^{-6}"
 },
 "PHY-BX3-147-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    10,
    10
   ]
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-147-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 60,
   "b": 6
  },
  "expect": 360,
  "token": "360"
 },
 "PHY-BX3-147-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 8,
   "b": 2.4
  },
  "expect": 10.4,
  "token": "10.4"
 },
 "PHY-BX3-147-B-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 250,
   "n": 6
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-147-B-02": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-147-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 7.0,
   "b": 0.75
  },
  "expect": 9.333333333333334,
  "token": "9.333"
 },
 "PHY-BX3-147-B-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-147-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-147-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 10,
   "R2": 15
  },
  "expect": 1.8,
  "token": "1.8"
 },
 "PHY-BX3-147-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.18181818181818182
  },
  "expect": 27.5,
  "token": "27.5"
 },
 "PHY-BX3-147-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 10
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-147-C-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-147-C-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2.5e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 0.00025
  },
  "expect": 0.9999999999999999,
  "token": "1000"
 },
 "PHY-BX3-147-C-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 50,
   "S": 2e-06
  },
  "expect": 27.500000000000004,
  "token": "27.5"
 },
 "PHY-BX3-147-C-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-147-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 2
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-147-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 50,
   "S": 1.5e-06
  },
  "expect": 0.9333333333333332,
  "token": "0.933"
 },
 "PHY-BX3-147-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-147-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 7.853981633974482e-07,
   "L": 0.5
  },
  "expect": 9.424777960769379e-06,
  "token": "9.42\\times 10^{-6}"
 },
 "PHY-BX3-148-A-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 10
  },
  "expect": 22.22222222222222,
  "token": "22.222"
 },
 "PHY-BX3-148-A-02": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-148-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.6666666666666666
  },
  "expect": 13.5,
  "token": "13.5"
 },
 "PHY-BX3-148-A-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-148-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 300
  },
  "expect": 2700,
  "token": "2700"
 },
 "PHY-BX3-148-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 2,
   "R2": 12
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-148-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 0.18181818181818182
  },
  "expect": 88.0,
  "token": "88"
 },
 "PHY-BX3-148-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 5
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-148-B-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 5
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-148-B-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2.5e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.00015
  },
  "expect": 0.29999999999999993,
  "token": "300"
 },
 "PHY-BX3-148-B-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 5,
   "S": 2e-06
  },
  "expect": 0.06999999999999999,
  "token": "0.07"
 },
 "PHY-BX3-148-B-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-148-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 4
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-148-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 1,
   "S": 1e-06
  },
  "expect": 0.1,
  "token": "0.1"
 },
 "PHY-BX3-148-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 20
  },
  "expect": 2.6315789473684212,
  "token": "2.632"
 },
 "PHY-BX3-148-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 1.2566370614359172e-07,
   "L": 0.6
  },
  "expect": 8.377580409572782e-07,
  "token": "8.38\\times 10^{-7}"
 },
 "PHY-BX3-148-C-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 3
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-148-C-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    4,
    3
   ]
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-148-C-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    18,
    24
   ]
  },
  "expect": 10.285714285714286,
  "token": "10.286"
 },
 "PHY-BX3-148-C-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-148-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 5.026548245743669e-07,
   "L": 0.8
  },
  "expect": 5.026548245743668e-06,
  "token": "5.03\\times 10^{-6}"
 },
 "PHY-BX3-148-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    4
   ]
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-148-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 40,
   "b": 1
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-148-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.7142857142857142
  },
  "expect": 4.714285714285714,
  "token": "4.714"
 },
 "PHY-BX3-149-A-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 18,
   "t": 3
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-149-A-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 5e-05
  },
  "expect": 0.15999999999999998,
  "token": "160"
 },
 "PHY-BX3-149-A-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 1,
   "S": 1e-06
  },
  "expect": 1.1,
  "token": "1.1"
 },
 "PHY-BX3-149-A-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-149-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 10
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-149-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 100,
   "S": 2e-06
  },
  "expect": 2.8,
  "token": "2.8"
 },
 "PHY-BX3-149-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 11,
   "Rg": 100
  },
  "expect": 1000,
  "token": "1000"
 },
 "PHY-BX3-149-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.1309733552923253e-06,
   "L": 0.5
  },
  "expect": 2.2619467105846507e-05,
  "token": "2.26\\times 10^{-5}"
 },
 "PHY-BX3-149-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 0.027777777777777776
  },
  "expect": 0.4166666666666667,
  "token": "0.417"
 },
 "PHY-BX3-149-B-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    2,
    5
   ]
  },
  "expect": 7,
  "token": "7"
 },
 "PHY-BX3-149-B-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    24,
    8
   ]
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-149-B-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-149-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 1.7671458676442586e-06,
   "L": 1.5
  },
  "expect": 7.068583470577034e-06,
  "token": "7.07\\times 10^{-6}"
 },
 "PHY-BX3-149-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    3
   ]
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-149-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 40,
   "b": 3
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-149-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.5
  },
  "expect": 5.5,
  "token": "5.5"
 },
 "PHY-BX3-149-C-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 36,
   "R1": 9,
   "R2": 6
  },
  "expect": 21.6,
  "token": "21.6"
 },
 "PHY-BX3-149-C-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 50
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-149-C-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 98,
   "n": 15
  },
  "expect": 7.0,
  "token": "7"
 },
 "PHY-BX3-149-C-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-149-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 380
  },
  "expect": 7220,
  "token": "7220"
 },
 "PHY-BX3-149-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 5,
   "R2": 8
  },
  "expect": 2.4615384615384617,
  "token": "2.462"
 },
 "PHY-BX3-149-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.5714285714285714
  },
  "expect": 5.25,
  "token": "5.25"
 },
 "PHY-BX3-149-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 18
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-150-A-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 4
  },
  "expect": 40,
  "token": "40"
 },
 "PHY-BX3-150-A-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    10,
    4
   ]
  },
  "expect": 14,
  "token": "14"
 },
 "PHY-BX3-150-A-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    8
   ]
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-150-A-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-150-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 15,
   "S": 3.8484510006474966e-07,
   "L": 0.5
  },
  "expect": 1.154535300194249e-05,
  "token": "1.15\\times 10^{-5}"
 },
 "PHY-BX3-150-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    18,
    4
   ]
  },
  "expect": 3.272727272727273,
  "token": "3.273"
 },
 "PHY-BX3-150-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 25,
   "b": 7
  },
  "expect": 175,
  "token": "175"
 },
 "PHY-BX3-150-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.7142857142857142
  },
  "expect": 4.714285714285714,
  "token": "4.714"
 },
 "PHY-BX3-150-B-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 2,
   "R2": 3
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-150-B-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 150
  },
  "expect": 600,
  "token": "600"
 },
 "PHY-BX3-150-B-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 150,
   "n": 3
  },
  "expect": 75.0,
  "token": "75"
 },
 "PHY-BX3-150-B-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-150-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 380
  },
  "expect": 1520,
  "token": "1520"
 },
 "PHY-BX3-150-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 2,
   "R2": 12
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-150-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.3333333333333333
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-150-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9,
   "b": 14
  },
  "expect": 0.6428571428571429,
  "token": "0.643"
 },
 "PHY-BX3-150-C-01": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-150-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.18181818181818182
  },
  "expect": 16.5,
  "token": "16.5"
 },
 "PHY-BX3-150-C-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-150-C-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-150-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 5
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-150-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 5,
   "S": 1.5e-06
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-150-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-150-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.2566370614359172e-07,
   "L": 0.8
  },
  "expect": 1.5707963267948965e-06,
  "token": "1.57\\times 10^{-6}"
 },
 "PHY-BX3-151-A-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 3,
   "R2": 4
  },
  "expect": 2.5714285714285716,
  "token": "2.571"
 },
 "PHY-BX3-151-A-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 50,
   "Rg": 250
  },
  "expect": 12250,
  "token": "12250"
 },
 "PHY-BX3-151-A-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 3
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-151-A-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-151-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 500
  },
  "expect": 4500,
  "token": "4500"
 },
 "PHY-BX3-151-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 2,
   "R2": 6
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-151-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 1.0
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-151-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 36,
   "b": 16
  },
  "expect": 2.25,
  "token": "2.25"
 },
 "PHY-BX3-151-B-01": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-151-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.75
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-151-B-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 10
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-151-B-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-151-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 1
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-151-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 10,
   "S": 2e-06
  },
  "expect": 0.13999999999999999,
  "token": "0.14"
 },
 "PHY-BX3-151-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 20
  },
  "expect": 26.31578947368421,
  "token": "26.316"
 },
 "PHY-BX3-151-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 5.026548245743669e-07,
   "L": 1.2
  },
  "expect": 1.6755160819145564e-06,
  "token": "1.68\\times 10^{-6}"
 },
 "PHY-BX3-151-C-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 0.0001
  },
  "expect": 0.6399999999999999,
  "token": "640"
 },
 "PHY-BX3-151-C-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 100,
   "S": 5e-07
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-151-C-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 5,
   "b": 3
  },
  "expect": 15,
  "token": "15"
 },
 "PHY-BX3-151-C-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-151-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 15,
   "S": 5.026548245743669e-07,
   "L": 1.5
  },
  "expect": 5.026548245743669e-06,
  "token": "5.03\\times 10^{-6}"
 },
 "PHY-BX3-151-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    30
   ]
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-151-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 36,
   "b": 4
  },
  "expect": 144,
  "token": "144"
 },
 "PHY-BX3-151-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 2.0
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-152-A-01": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-152-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.4615384615384615
  },
  "expect": 10.833333333333334,
  "token": "10.833"
 },
 "PHY-BX3-152-A-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 8,
   "t": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-152-A-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-152-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 2
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-152-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 2,
   "S": 8e-07
  },
  "expect": 0.07,
  "token": "0.07"
 },
 "PHY-BX3-152-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-152-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 5.026548245743669e-07,
   "L": 1
  },
  "expect": 5.026548245743669e-06,
  "token": "5.03\\times 10^{-6}"
 },
 "PHY-BX3-152-B-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+29,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 0.00015
  },
  "expect": 4.799999999999999,
  "token": "4800"
 },
 "PHY-BX3-152-B-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 2,
   "S": 1.5e-06
  },
  "expect": 0.13333333333333333,
  "token": "0.133"
 },
 "PHY-BX3-152-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 0.0625
  },
  "expect": 0.75,
  "token": "0.75"
 },
 "PHY-BX3-152-B-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-152-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 1.9634954084936206e-07,
   "L": 0.8
  },
  "expect": 1.2271846303085127e-06,
  "token": "1.23\\times 10^{-6}"
 },
 "PHY-BX3-152-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    10,
    7
   ]
  },
  "expect": 4.117647058823529,
  "token": "4.118"
 },
 "PHY-BX3-152-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 60,
   "b": 7
  },
  "expect": 420,
  "token": "420"
 },
 "PHY-BX3-152-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.3333333333333333
  },
  "expect": 5.333333333333333,
  "token": "5.333"
 },
 "PHY-BX3-152-C-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    12,
    15
   ]
  },
  "expect": 27,
  "token": "27"
 },
 "PHY-BX3-152-C-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    9,
    6
   ]
  },
  "expect": 3.6,
  "token": "3.6"
 },
 "PHY-BX3-152-C-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 4,
   "R2": 6
  },
  "expect": 9.6,
  "token": "9.6"
 },
 "PHY-BX3-152-C-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-152-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 100
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-152-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 12,
   "R2": 2
  },
  "expect": 0.2857142857142857,
  "token": "0.286"
 },
 "PHY-BX3-152-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.18181818181818182
  },
  "expect": 16.5,
  "token": "16.5"
 },
 "PHY-BX3-152-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 15
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-153-A-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 0.0001
  },
  "expect": 0.15999999999999998,
  "token": "160"
 },
 "PHY-BX3-153-A-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 100,
   "S": 2e-06
  },
  "expect": 0.8500000000000001,
  "token": "0.85"
 },
 "PHY-BX3-153-A-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 8,
   "b": 4
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-153-A-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-153-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 1.2566370614359172e-07,
   "L": 1.2
  },
  "expect": 4.188790204786391e-07,
  "token": "4.19\\times 10^{-7}"
 },
 "PHY-BX3-153-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    3
   ]
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-153-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 36,
   "b": 9
  },
  "expect": 324,
  "token": "324"
 },
 "PHY-BX3-153-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.7647058823529411
  },
  "expect": 5.764705882352941,
  "token": "5.765"
 },
 "PHY-BX3-153-B-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    4,
    30
   ]
  },
  "expect": 34,
  "token": "34"
 },
 "PHY-BX3-153-B-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    2
   ]
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-153-B-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 12,
   "R2": 4
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-153-B-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-153-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 500
  },
  "expect": 1000,
  "token": "1000"
 },
 "PHY-BX3-153-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 4,
   "R2": 2
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-153-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 7.0,
   "b": 1.0
  },
  "expect": 7.0,
  "token": "7"
 },
 "PHY-BX3-153-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 18
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-153-C-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-153-C-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 98,
   "n": 15
  },
  "expect": 7.0,
  "token": "7"
 },
 "PHY-BX3-153-C-03": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-153-C-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-153-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 20,
   "t": 5
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-153-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 50,
   "S": 2e-06
  },
  "expect": 0.7,
  "token": "0.7"
 },
 "PHY-BX3-153-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 500
  },
  "expect": 4500,
  "token": "4500"
 },
 "PHY-BX3-153-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 5.026548245743669e-07,
   "L": 0.5
  },
  "expect": 5.026548245743669e-06,
  "token": "5.03\\times 10^{-6}"
 },
 "PHY-BX3-154-A-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    7,
    18
   ]
  },
  "expect": 25,
  "token": "25"
 },
 "PHY-BX3-154-A-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    7
   ]
  },
  "expect": 1.5555555555555556,
  "token": "1.556"
 },
 "PHY-BX3-154-A-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 9,
   "R1": 15,
   "R2": 5
  },
  "expect": 6.75,
  "token": "6.75"
 },
 "PHY-BX3-154-A-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-154-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 980
  },
  "expect": 3920,
  "token": "3920"
 },
 "PHY-BX3-154-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 10,
   "R1": 6,
   "R2": 15
  },
  "expect": 7.142857142857143,
  "token": "7.143"
 },
 "PHY-BX3-154-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 1.0
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-154-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 9
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-154-B-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-154-B-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 5
  },
  "expect": 125.0,
  "token": "125"
 },
 "PHY-BX3-154-B-03": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-154-B-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-154-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 20,
   "t": 3
  },
  "expect": 6.666666666666667,
  "token": "6.667"
 },
 "PHY-BX3-154-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 5,
   "S": 3e-06
  },
  "expect": 0.028333333333333335,
  "token": "0.028"
 },
 "PHY-BX3-154-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 980,
   "n": 11
  },
  "expect": 98.0,
  "token": "98"
 },
 "PHY-BX3-154-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 3.8484510006474966e-07,
   "L": 0.6
  },
  "expect": 1.2828170002158323e-06,
  "token": "1.28\\times 10^{-6}"
 },
 "PHY-BX3-154-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.3333333333333333
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-154-C-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-154-C-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 5e+28,
   "q": 1.6e-19,
   "S": 5e-07,
   "v": 5e-05
  },
  "expect": 0.19999999999999998,
  "token": "200"
 },
 "PHY-BX3-154-C-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-154-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 5.026548245743669e-07,
   "L": 0.5
  },
  "expect": 3.015928947446201e-06,
  "token": "3.02\\times 10^{-6}"
 },
 "PHY-BX3-154-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    15,
    8
   ]
  },
  "expect": 5.217391304347826,
  "token": "5.217"
 },
 "PHY-BX3-154-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 30,
   "b": 8
  },
  "expect": 240,
  "token": "240"
 },
 "PHY-BX3-154-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.7142857142857142
  },
  "expect": 5.714285714285714,
  "token": "5.714"
 },
 "PHY-BX3-155-A-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 100
  },
  "expect": 1900,
  "token": "1900"
 },
 "PHY-BX3-155-A-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 20
  },
  "expect": 5.2631578947368425,
  "token": "5.263"
 },
 "PHY-BX3-155-A-03": {
  "kind": "fixed",
  "token": "某些材料在温度降低到某一"
 },
 "PHY-BX3-155-A-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-155-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 24,
   "t": 10
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-155-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 1,
   "S": 5e-07
  },
  "expect": 0.056,
  "token": "0.056"
 },
 "PHY-BX3-155-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 50
  },
  "expect": 450,
  "token": "450"
 },
 "PHY-BX3-155-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 7.853981633974482e-07,
  "token": "7.85\\times 10^{-7}"
 },
 "PHY-BX3-155-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.18181818181818182
  },
  "expect": 66.0,
  "token": "66"
 },
 "PHY-BX3-155-B-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 2
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-155-B-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 8e-07,
   "v": 0.00025
  },
  "expect": 2.5599999999999996,
  "token": "2560"
 },
 "PHY-BX3-155-B-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-155-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 2.8274333882308133e-07,
   "L": 1
  },
  "expect": 5.654866776461627e-07,
  "token": "5.65\\times 10^{-7}"
 },
 "PHY-BX3-155-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    10
   ]
  },
  "expect": 2.857142857142857,
  "token": "2.857"
 },
 "PHY-BX3-155-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 75,
   "b": 3
  },
  "expect": 225,
  "token": "225"
 },
 "PHY-BX3-155-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.5
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-155-C-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 50,
   "S": 1e-06
  },
  "expect": 1.4,
  "token": "1.4"
 },
 "PHY-BX3-155-C-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 4,
   "b": 6
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-155-C-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    12,
    24
   ]
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-155-C-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-155-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 50
  },
  "expect": 450,
  "token": "450"
 },
 "PHY-BX3-155-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 8,
   "R1": 12,
   "R2": 8
  },
  "expect": 3.2,
  "token": "3.2"
 },
 "PHY-BX3-155-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 7.0,
   "b": 0.3333333333333333
  },
  "expect": 21.0,
  "token": "21"
 },
 "PHY-BX3-155-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 14
  },
  "expect": 0.42857142857142855,
  "token": "0.429"
 },
 "PHY-BX3-156-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.6666666666666666
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-156-A-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 1
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-156-A-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 4e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 0.0001
  },
  "expect": 0.6399999999999999,
  "token": "640"
 },
 "PHY-BX3-156-A-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-156-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.9634954084936206e-07,
   "L": 1
  },
  "expect": 1.9634954084936205e-06,
  "token": "1.96\\times 10^{-6}"
 },
 "PHY-BX3-156-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    8
   ]
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-156-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 8,
   "b": 3
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-156-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 2.0
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-156-B-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 100,
   "S": 2e-06
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-156-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 6,
   "b": 0.1111111111111111
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-156-B-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    7,
    3
   ]
  },
  "expect": 10,
  "token": "10"
 },
 "PHY-BX3-156-B-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-156-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-156-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 6,
   "R2": 3
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-156-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.8888888888888888
  },
  "expect": 3.375,
  "token": "3.375"
 },
 "PHY-BX3-156-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 6
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-156-C-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    7,
    6
   ]
  },
  "expect": 3.230769230769231,
  "token": "3.231"
 },
 "PHY-BX3-156-C-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 3,
   "R2": 2
  },
  "expect": 3.6,
  "token": "3.6"
 },
 "PHY-BX3-156-C-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 180
  },
  "expect": 1620,
  "token": "1620"
 },
 "PHY-BX3-156-C-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-156-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 5
  },
  "expect": 0.8,
  "token": "0.8"
 },
 "PHY-BX3-156-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 1,
   "S": 5e-07
  },
  "expect": 2.2,
  "token": "2.2"
 },
 "PHY-BX3-156-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-156-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 9.817477042468105e-07,
  "token": "9.82\\times 10^{-7}"
 },
 "PHY-BX3-157-A-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 20,
   "S": 2e-06
  },
  "expect": 0.17,
  "token": "0.17"
 },
 "PHY-BX3-157-A-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 25
  },
  "expect": 375,
  "token": "375"
 },
 "PHY-BX3-157-A-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    24,
    3
   ]
  },
  "expect": 27,
  "token": "27"
 },
 "PHY-BX3-157-A-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-157-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-157-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 4,
   "R2": 10
  },
  "expect": 0.7142857142857143,
  "token": "0.714"
 },
 "PHY-BX3-157-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.75
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-157-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 14
  },
  "expect": 0.8571428571428571,
  "token": "0.857"
 },
 "PHY-BX3-157-B-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    12
   ]
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-157-B-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 4,
   "R2": 4
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-157-B-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 15,
   "Rg": 475
  },
  "expect": 6650,
  "token": "6650"
 },
 "PHY-BX3-157-B-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-157-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-157-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 5,
   "S": 5e-07
  },
  "expect": 0.17,
  "token": "0.17"
 },
 "PHY-BX3-157-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 10
  },
  "expect": 5.555555555555555,
  "token": "5.556"
 },
 "PHY-BX3-157-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.2566370614359172e-07,
   "L": 1
  },
  "expect": 1.2566370614359173e-06,
  "token": "1.26\\times 10^{-6}"
 },
 "PHY-BX3-157-C-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 10
  },
  "expect": 22.22222222222222,
  "token": "22.222"
 },
 "PHY-BX3-157-C-02": {
  "kind": "fixed",
  "token": "串联电路中各处电流相等，"
 },
 "PHY-BX3-157-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.3333333333333333
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-157-C-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-157-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 15,
   "S": 6.361725123519333e-07,
   "L": 1
  },
  "expect": 9.542587685278999e-06,
  "token": "9.54\\times 10^{-6}"
 },
 "PHY-BX3-157-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    15,
    7
   ]
  },
  "expect": 4.7727272727272725,
  "token": "4.773"
 },
 "PHY-BX3-157-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 50,
   "b": 1
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-157-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.0
  },
  "expect": 7.0,
  "token": "7"
 },
 "PHY-BX3-158-A-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    9,
    5
   ]
  },
  "expect": 3.2142857142857144,
  "token": "3.214"
 },
 "PHY-BX3-158-A-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 4,
   "R2": 2
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-158-A-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-158-A-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-158-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 8
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-158-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 20,
   "S": 1e-06
  },
  "expect": 22.0,
  "token": "22"
 },
 "PHY-BX3-158-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-158-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 1.1309733552923253e-06,
   "L": 0.6
  },
  "expect": 1.5079644737231005e-05,
  "token": "1.51\\times 10^{-5}"
 },
 "PHY-BX3-158-B-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 480,
   "n": 25
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-158-B-02": {
  "kind": "fixed",
  "token": "串联电路中各处电流相等，"
 },
 "PHY-BX3-158-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.8888888888888888
  },
  "expect": 10.125,
  "token": "10.125"
 },
 "PHY-BX3-158-B-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-158-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 1.2566370614359172e-07,
   "L": 1.2
  },
  "expect": 5.235987755982989e-07,
  "token": "5.24\\times 10^{-7}"
 },
 "PHY-BX3-158-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    8
   ]
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-158-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 40,
   "b": 4
  },
  "expect": 160,
  "token": "160"
 },
 "PHY-BX3-158-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.2
  },
  "expect": 4.2,
  "token": "4.2"
 },
 "PHY-BX3-158-C-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 10
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-158-C-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2.5e+28,
   "q": 1.6e-19,
   "S": 2.4999999999999998e-06,
   "v": 8e-05
  },
  "expect": 0.7999999999999999,
  "token": "800"
 },
 "PHY-BX3-158-C-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 20,
   "S": 1e-06
  },
  "expect": 22.0,
  "token": "22"
 },
 "PHY-BX3-158-C-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-158-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 50
  },
  "expect": 950,
  "token": "950"
 },
 "PHY-BX3-158-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 2,
   "R2": 4
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-158-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.6666666666666666
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-158-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 18,
   "b": 9
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-159-A-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 5
  },
  "expect": 50.0,
  "token": "50"
 },
 "PHY-BX3-159-A-02": {
  "kind": "fixed",
  "token": "串联电路中各处电流相等，"
 },
 "PHY-BX3-159-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.75
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-159-A-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-159-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 5.026548245743669e-07,
   "L": 0.5
  },
  "expect": 2.0106192982974676e-06,
  "token": "2.01\\times 10^{-6}"
 },
 "PHY-BX3-159-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    9,
    5
   ]
  },
  "expect": 3.2142857142857144,
  "token": "3.214"
 },
 "PHY-BX3-159-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 4
  },
  "expect": 48,
  "token": "48"
 },
 "PHY-BX3-159-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 2.4
  },
  "expect": 8.4,
  "token": "8.4"
 },
 "PHY-BX3-159-B-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 1
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-159-B-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 3e+28,
   "q": 1.6e-19,
   "S": 1.5e-06,
   "v": 0.0003
  },
  "expect": 2.1599999999999997,
  "token": "2160"
 },
 "PHY-BX3-159-B-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 5,
   "S": 5e-07
  },
  "expect": 0.17,
  "token": "0.17"
 },
 "PHY-BX3-159-B-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-159-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 15,
   "Rg": 196
  },
  "expect": 2744,
  "token": "2744"
 },
 "PHY-BX3-159-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 8,
   "R2": 3
  },
  "expect": 0.5454545454545454,
  "token": "0.545"
 },
 "PHY-BX3-159-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 1.0
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-159-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 18
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-159-C-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 15,
   "b": 4
  },
  "expect": 60,
  "token": "60"
 },
 "PHY-BX3-159-C-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    8,
    5
   ]
  },
  "expect": 13,
  "token": "13"
 },
 "PHY-BX3-159-C-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    12,
    12
   ]
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-159-C-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-159-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 16,
   "t": 1
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-159-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 3,
   "S": 5e-07
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-159-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 11,
   "Rg": 50
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-159-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 5.026548245743669e-07,
   "L": 0.5
  },
  "expect": 6.031857894892402e-06,
  "token": "6.03\\times 10^{-6}"
 },
 "PHY-BX3-160-A-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 2,
   "t": 1
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-160-A-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+28,
   "q": 1.6e-19,
   "S": 2e-06,
   "v": 0.0001
  },
  "expect": 0.31999999999999995,
  "token": "320"
 },
 "PHY-BX3-160-A-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 2,
   "S": 5e-07
  },
  "expect": 4.4,
  "token": "4.4"
 },
 "PHY-BX3-160-A-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-160-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 25,
   "Rg": 60
  },
  "expect": 1440,
  "token": "1440"
 },
 "PHY-BX3-160-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 2,
   "R2": 4
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-160-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.4
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-160-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 10
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-160-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 3,
   "b": 0.1111111111111111
  },
  "expect": 0.3333333333333333,
  "token": "0.333"
 },
 "PHY-BX3-160-B-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    8,
    9
   ]
  },
  "expect": 17,
  "token": "17"
 },
 "PHY-BX3-160-B-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    18,
    12
   ]
  },
  "expect": 7.2,
  "token": "7.2"
 },
 "PHY-BX3-160-B-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-160-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 24,
   "t": 2
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-160-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 10,
   "S": 2e-06
  },
  "expect": 5.5,
  "token": "5.5"
 },
 "PHY-BX3-160-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 5
  },
  "expect": 12.5,
  "token": "12.5"
 },
 "PHY-BX3-160-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.9634954084936206e-07,
   "L": 1
  },
  "expect": 1.9634954084936205e-06,
  "token": "1.96\\times 10^{-6}"
 },
 "PHY-BX3-160-C-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 3,
   "R2": 4
  },
  "expect": 5.142857142857143,
  "token": "5.143"
 },
 "PHY-BX3-160-C-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-160-C-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 240,
   "n": 5
  },
  "expect": 60.0,
  "token": "60"
 },
 "PHY-BX3-160-C-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-160-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 7.853981633974482e-07,
   "L": 1
  },
  "expect": 7.853981633974482e-06,
  "token": "7.85\\times 10^{-6}"
 },
 "PHY-BX3-160-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    10
   ]
  },
  "expect": 1.6666666666666667,
  "token": "1.667"
 },
 "PHY-BX3-160-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 3
  },
  "expect": 300,
  "token": "300"
 },
 "PHY-BX3-160-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 1.0
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-161-A-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 6,
   "b": 25
  },
  "expect": 150,
  "token": "150"
 },
 "PHY-BX3-161-A-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    8,
    3
   ]
  },
  "expect": 11,
  "token": "11"
 },
 "PHY-BX3-161-A-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    3
   ]
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-161-A-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-161-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 20,
   "t": 20
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-161-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 5,
   "S": 1e-06
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-161-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 180
  },
  "expect": 1620,
  "token": "1620"
 },
 "PHY-BX3-161-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 2.8274333882308133e-07,
   "L": 1
  },
  "expect": 5.654866776461627e-07,
  "token": "5.65\\times 10^{-7}"
 },
 "PHY-BX3-161-B-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 6,
   "R2": 3
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-161-B-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 500
  },
  "expect": 2000,
  "token": "2000"
 },
 "PHY-BX3-161-B-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 60,
   "n": 5
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-161-B-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-161-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 2.8274333882308133e-07,
   "L": 0.5
  },
  "expect": 5.654866776461627e-06,
  "token": "5.65\\times 10^{-6}"
 },
 "PHY-BX3-161-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    7,
    8
   ]
  },
  "expect": 3.7333333333333334,
  "token": "3.733"
 },
 "PHY-BX3-161-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 150,
   "b": 4
  },
  "expect": 600,
  "token": "600"
 },
 "PHY-BX3-161-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.0
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-161-C-01": {
  "kind": "fixed",
  "token": "电阻率只与材料性质和温度"
 },
 "PHY-BX3-161-C-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 0.4
  },
  "expect": 40.0,
  "token": "40"
 },
 "PHY-BX3-161-C-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 2
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-161-C-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-161-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 15,
   "Rg": 300
  },
  "expect": 4200,
  "token": "4200"
 },
 "PHY-BX3-161-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 10,
   "R1": 2,
   "R2": 12
  },
  "expect": 8.571428571428571,
  "token": "8.571"
 },
 "PHY-BX3-161-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 1.0
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-161-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 6
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-162-A-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 4,
   "R2": 4
  },
  "expect": 12.0,
  "token": "12"
 },
 "PHY-BX3-162-A-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 500
  },
  "expect": 4500,
  "token": "4500"
 },
 "PHY-BX3-162-A-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 200,
   "n": 3
  },
  "expect": 100.0,
  "token": "100"
 },
 "PHY-BX3-162-A-04": {
  "kind": "fixed",
  "token": "测量金属丝电阻率需测"
 },
 "PHY-BX3-162-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 1.9634954084936206e-07,
   "L": 1
  },
  "expect": 7.853981633974482e-07,
  "token": "7.85\\times 10^{-7}"
 },
 "PHY-BX3-162-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    5,
    24
   ]
  },
  "expect": 4.137931034482759,
  "token": "4.138"
 },
 "PHY-BX3-162-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 8,
   "b": 1
  },
  "expect": 8,
  "token": "8"
 },
 "PHY-BX3-162-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 6,
   "b": 1.5
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-162-B-01": {
  "kind": "fixed",
  "token": "电阻率只与材料性质和温度"
 },
 "PHY-BX3-162-B-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.7499999999999999
  },
  "expect": 2.666666666666667,
  "token": "2.667"
 },
 "PHY-BX3-162-B-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 5
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-162-B-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-162-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 50,
   "Rg": 380
  },
  "expect": 18620,
  "token": "18620"
 },
 "PHY-BX3-162-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 3,
   "R2": 3
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-162-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 5.0,
   "b": 0.6666666666666666
  },
  "expect": 7.5,
  "token": "7.5"
 },
 "PHY-BX3-162-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 15
  },
  "expect": 0.4,
  "token": "0.4"
 },
 "PHY-BX3-162-C-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 6e+28,
   "q": 1.6e-19,
   "S": 3e-06,
   "v": 0.00012
  },
  "expect": 3.456,
  "token": "3456"
 },
 "PHY-BX3-162-C-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 50,
   "S": 5e-07
  },
  "expect": 110.00000000000001,
  "token": "110"
 },
 "PHY-BX3-162-C-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 6,
   "b": 3
  },
  "expect": 18,
  "token": "18"
 },
 "PHY-BX3-162-C-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-162-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 30,
   "t": 15
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-162-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 100,
   "S": 1e-06
  },
  "expect": 1.7000000000000002,
  "token": "1.7"
 },
 "PHY-BX3-162-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 100
  },
  "expect": 900,
  "token": "900"
 },
 "PHY-BX3-162-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 1.9634954084936206e-07,
   "L": 0.8
  },
  "expect": 9.817477042468103e-07,
  "token": "9.82\\times 10^{-7}"
 },
 "PHY-BX3-163-A-01": {
  "kind": "fixed",
  "token": "电阻率只与材料性质和温度"
 },
 "PHY-BX3-163-A-02": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.8888888888888888
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-163-A-03": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 5
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-163-A-04": {
  "kind": "fixed",
  "token": "欧姆表的中值电阻等于"
 },
 "PHY-BX3-163-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 150
  },
  "expect": 600,
  "token": "600"
 },
 "PHY-BX3-163-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 6,
   "R2": 4
  },
  "expect": 1.6,
  "token": "1.6"
 },
 "PHY-BX3-163-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.8888888888888888
  },
  "expect": 13.5,
  "token": "13.5"
 },
 "PHY-BX3-163-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 36,
   "b": 21
  },
  "expect": 1.7142857142857142,
  "token": "1.714"
 },
 "PHY-BX3-163-B-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 1.2e-06,
   "v": 0.0005
  },
  "expect": 7.679999999999998,
  "token": "7680"
 },
 "PHY-BX3-163-B-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 50,
   "S": 1e-06
  },
  "expect": 0.8500000000000001,
  "token": "0.85"
 },
 "PHY-BX3-163-B-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 0.25
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-163-B-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-163-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 6,
   "t": 10
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-163-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 20,
   "S": 1e-06
  },
  "expect": 0.5599999999999999,
  "token": "0.56"
 },
 "PHY-BX3-163-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 5
  },
  "expect": 125.0,
  "token": "125"
 },
 "PHY-BX3-163-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 5,
   "S": 5.026548245743669e-07,
   "L": 1
  },
  "expect": 2.5132741228718346e-06,
  "token": "2.51\\times 10^{-6}"
 },
 "PHY-BX3-163-C-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    3,
    10
   ]
  },
  "expect": 13,
  "token": "13"
 },
 "PHY-BX3-163-C-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    12
   ]
  },
  "expect": 4.8,
  "token": "4.8"
 },
 "PHY-BX3-163-C-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 18,
   "R1": 10,
   "R2": 9
  },
  "expect": 9.473684210526315,
  "token": "9.474"
 },
 "PHY-BX3-163-C-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-163-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.7671458676442586e-06,
   "L": 0.5
  },
  "expect": 3.534291735288517e-05,
  "token": "3.53\\times 10^{-5}"
 },
 "PHY-BX3-163-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    24,
    12
   ]
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-163-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 24,
   "b": 2
  },
  "expect": 48,
  "token": "48"
 },
 "PHY-BX3-163-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.5
  },
  "expect": 5.5,
  "token": "5.5"
 },
 "PHY-BX3-164-A-01": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 1.2e-06,
   "v": 0.00012
  },
  "expect": 1.8431999999999995,
  "token": "1843.2"
 },
 "PHY-BX3-164-A-02": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 3,
   "S": 1e-06
  },
  "expect": 3.3000000000000003,
  "token": "3.3"
 },
 "PHY-BX3-164-A-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 2,
   "b": 16
  },
  "expect": 32,
  "token": "32"
 },
 "PHY-BX3-164-A-04": {
  "kind": "fixed",
  "token": "串联电路中电阻越大，"
 },
 "PHY-BX3-164-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 20
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-164-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 2.8e-08,
   "L": 5,
   "S": 2e-06
  },
  "expect": 0.06999999999999999,
  "token": "0.07"
 },
 "PHY-BX3-164-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-164-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 5.026548245743669e-07,
   "L": 1.2
  },
  "expect": 8.377580409572782e-07,
  "token": "8.38\\times 10^{-7}"
 },
 "PHY-BX3-164-B-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    3,
    18
   ]
  },
  "expect": 21,
  "token": "21"
 },
 "PHY-BX3-164-B-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    20
   ]
  },
  "expect": 5.714285714285714,
  "token": "5.714"
 },
 "PHY-BX3-164-B-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 10,
   "R2": 2
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-164-B-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-164-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 8,
   "S": 6.361725123519333e-07,
   "L": 0.4
  },
  "expect": 1.2723450247038664e-05,
  "token": "1.27\\times 10^{-5}"
 },
 "PHY-BX3-164-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    20,
    9
   ]
  },
  "expect": 6.206896551724138,
  "token": "6.207"
 },
 "PHY-BX3-164-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 150,
   "b": 9
  },
  "expect": 1350,
  "token": "1350"
 },
 "PHY-BX3-164-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.5
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-164-C-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 25,
   "Rg": 900
  },
  "expect": 21600,
  "token": "21600"
 },
 "PHY-BX3-164-C-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 10
  },
  "expect": 55.55555555555556,
  "token": "55.556"
 },
 "PHY-BX3-164-C-03": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-164-C-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-164-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 500
  },
  "expect": 4500,
  "token": "4500"
 },
 "PHY-BX3-164-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 3,
   "R2": 4
  },
  "expect": 0.5714285714285714,
  "token": "0.571"
 },
 "PHY-BX3-164-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 8,
   "b": 0.4
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-164-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 18
  },
  "expect": 1.3333333333333333,
  "token": "1.333"
 },
 "PHY-BX3-165-A-01": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    4,
    10
   ]
  },
  "expect": 14,
  "token": "14"
 },
 "PHY-BX3-165-A-02": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    8
   ]
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-165-A-03": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 12,
   "R1": 6,
   "R2": 2
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-165-A-04": {
  "kind": "fixed",
  "token": "表头满偏电流 $I_"
 },
 "PHY-BX3-165-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 10,
   "S": 1.2566370614359172e-07,
   "L": 0.8
  },
  "expect": 1.5707963267948965e-06,
  "token": "1.57\\times 10^{-6}"
 },
 "PHY-BX3-165-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    3,
    15
   ]
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-165-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 36,
   "b": 6
  },
  "expect": 216,
  "token": "216"
 },
 "PHY-BX3-165-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 4,
   "b": 1.5
  },
  "expect": 5.5,
  "token": "5.5"
 },
 "PHY-BX3-165-B-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 50
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-165-B-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 3
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-165-B-03": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-165-B-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-165-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-165-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 2,
   "R1": 4,
   "R2": 6
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-165-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 0.7499999999999999
  },
  "expect": 21.333333333333336,
  "token": "21.333"
 },
 "PHY-BX3-165-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 6
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-165-C-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 7.0,
   "b": 0.6666666666666666
  },
  "expect": 10.5,
  "token": "10.5"
 },
 "PHY-BX3-165-C-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 5,
   "t": 2
  },
  "expect": 2.5,
  "token": "2.5"
 },
 "PHY-BX3-165-C-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 4e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 0.0002
  },
  "expect": 1.2799999999999998,
  "token": "1280"
 },
 "PHY-BX3-165-C-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-165-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 10
  },
  "expect": 0.3,
  "token": "0.3"
 },
 "PHY-BX3-165-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 2,
   "S": 2e-06
  },
  "expect": 0.017,
  "token": "0.017"
 },
 "PHY-BX3-165-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 500
  },
  "expect": 9500,
  "token": "9500"
 },
 "PHY-BX3-165-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 1.9634954084936206e-07,
   "L": 1.2
  },
  "expect": 3.272492347489368e-07,
  "token": "3.27\\times 10^{-7}"
 },
 "PHY-BX3-166-A-01": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-166-A-02": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 5
  },
  "expect": 125.0,
  "token": "125"
 },
 "PHY-BX3-166-A-03": {
  "kind": "fixed",
  "token": "电压表内阻越大、电流表内"
 },
 "PHY-BX3-166-A-04": {
  "kind": "fixed",
  "token": "伏安法测电阻时应选择"
 },
 "PHY-BX3-166-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 20,
   "Rg": 100
  },
  "expect": 1900,
  "token": "1900"
 },
 "PHY-BX3-166-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 3,
   "R1": 6,
   "R2": 4
  },
  "expect": 1.2,
  "token": "1.2"
 },
 "PHY-BX3-166-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 16,
   "b": 0.8888888888888888
  },
  "expect": 18.0,
  "token": "18"
 },
 "PHY-BX3-166-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 6
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-166-B-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.8888888888888888
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-166-B-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 30,
   "t": 2
  },
  "expect": 15.0,
  "token": "15"
 },
 "PHY-BX3-166-B-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2.5e+28,
   "q": 1.6e-19,
   "S": 1.2e-06,
   "v": 0.0005
  },
  "expect": 2.3999999999999995,
  "token": "2400"
 },
 "PHY-BX3-166-B-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-166-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 16,
   "t": 2
  },
  "expect": 8.0,
  "token": "8"
 },
 "PHY-BX3-166-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 1,
   "S": 1.2e-06
  },
  "expect": 0.9166666666666667,
  "token": "0.917"
 },
 "PHY-BX3-166-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 100,
   "n": 20
  },
  "expect": 5.2631578947368425,
  "token": "5.263"
 },
 "PHY-BX3-166-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.7671458676442586e-06,
   "L": 0.4
  },
  "expect": 1.3253594007331939e-05,
  "token": "1.33\\times 10^{-5}"
 },
 "PHY-BX3-166-C-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 1,
   "S": 2e-06
  },
  "expect": 0.55,
  "token": "0.55"
 },
 "PHY-BX3-166-C-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 3,
   "b": 2
  },
  "expect": 6,
  "token": "6"
 },
 "PHY-BX3-166-C-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    10,
    3
   ]
  },
  "expect": 13,
  "token": "13"
 },
 "PHY-BX3-166-C-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-166-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 1.9634954084936206e-07,
   "L": 1
  },
  "expect": 1.1780972450961724e-06,
  "token": "1.18\\times 10^{-6}"
 },
 "PHY-BX3-166-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    24,
    20
   ]
  },
  "expect": 10.909090909090908,
  "token": "10.909"
 },
 "PHY-BX3-166-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 25,
   "b": 6
  },
  "expect": 150,
  "token": "150"
 },
 "PHY-BX3-166-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 3,
   "b": 1.5
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-167-A-01": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.75
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-167-A-02": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 4,
   "t": 4
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-167-A-03": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+28,
   "q": 1.6e-19,
   "S": 3e-06,
   "v": 0.0005
  },
  "expect": 2.3999999999999995,
  "token": "2400"
 },
 "PHY-BX3-167-A-04": {
  "kind": "fixed",
  "token": "欧姆表测电阻读数应乘"
 },
 "PHY-BX3-167-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 12,
   "t": 8
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-167-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 50,
   "S": 8e-07
  },
  "expect": 68.75,
  "token": "68.75"
 },
 "PHY-BX3-167-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 200
  },
  "expect": 1800,
  "token": "1800"
 },
 "PHY-BX3-167-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 7.853981633974482e-07,
   "L": 0.6
  },
  "expect": 7.853981633974484e-06,
  "token": "7.85\\times 10^{-6}"
 },
 "PHY-BX3-167-B-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 1,
   "S": 2e-06
  },
  "expect": 0.05,
  "token": "0.05"
 },
 "PHY-BX3-167-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 8,
   "b": 0.04
  },
  "expect": 0.32,
  "token": "0.32"
 },
 "PHY-BX3-167-B-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    15,
    6
   ]
  },
  "expect": 21,
  "token": "21"
 },
 "PHY-BX3-167-B-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-167-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 1.5707963267948965e-06,
  "token": "1.57\\times 10^{-6}"
 },
 "PHY-BX3-167-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    24,
    30
   ]
  },
  "expect": 13.333333333333334,
  "token": "13.333"
 },
 "PHY-BX3-167-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 6
  },
  "expect": 600,
  "token": "600"
 },
 "PHY-BX3-167-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 1.3333333333333333
  },
  "expect": 3.333333333333333,
  "token": "3.333"
 },
 "PHY-BX3-167-C-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    6,
    2
   ]
  },
  "expect": 1.5,
  "token": "1.5"
 },
 "PHY-BX3-167-C-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 6,
   "R2": 6
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-167-C-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 25,
   "Rg": 300
  },
  "expect": 7200,
  "token": "7200"
 },
 "PHY-BX3-167-C-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-167-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 10,
   "Rg": 120
  },
  "expect": 1080,
  "token": "1080"
 },
 "PHY-BX3-167-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 6,
   "R1": 6,
   "R2": 6
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-167-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.18181818181818182
  },
  "expect": 66.0,
  "token": "66"
 },
 "PHY-BX3-167-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 10
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-168-A-01": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 5,
   "S": 1e-06
  },
  "expect": 0.5,
  "token": "0.5"
 },
 "PHY-BX3-168-A-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 10,
   "b": 16
  },
  "expect": 160,
  "token": "160"
 },
 "PHY-BX3-168-A-03": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    10,
    6
   ]
  },
  "expect": 16,
  "token": "16"
 },
 "PHY-BX3-168-A-04": {
  "kind": "fixed",
  "token": "串联电路中各处电流相"
 },
 "PHY-BX3-168-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 1.2566370614359172e-07,
   "L": 0.5
  },
  "expect": 1.5079644737231006e-06,
  "token": "1.51\\times 10^{-6}"
 },
 "PHY-BX3-168-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    30,
    7
   ]
  },
  "expect": 5.675675675675675,
  "token": "5.676"
 },
 "PHY-BX3-168-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 24,
   "b": 6
  },
  "expect": 144,
  "token": "144"
 },
 "PHY-BX3-168-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 2.0
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-168-B-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    2,
    15
   ]
  },
  "expect": 1.7647058823529411,
  "token": "1.765"
 },
 "PHY-BX3-168-B-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 24,
   "R1": 8,
   "R2": 4
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-168-B-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 200
  },
  "expect": 800,
  "token": "800"
 },
 "PHY-BX3-168-B-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-168-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 3,
   "Rg": 200
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-168-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 6,
   "R1": 6,
   "R2": 9
  },
  "expect": 3.6,
  "token": "3.6"
 },
 "PHY-BX3-168-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 1.0
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-168-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9,
   "b": 14
  },
  "expect": 0.6428571428571429,
  "token": "0.643"
 },
 "PHY-BX3-168-C-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 5
  },
  "expect": 125.0,
  "token": "125"
 },
 "PHY-BX3-168-C-02": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-168-C-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 10,
   "b": 0.4615384615384615
  },
  "expect": 21.666666666666668,
  "token": "21.667"
 },
 "PHY-BX3-168-C-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-168-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 9,
   "t": 3
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-168-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 50,
   "S": 5e-07
  },
  "expect": 5.6,
  "token": "5.6"
 },
 "PHY-BX3-168-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 6,
   "Rg": 980
  },
  "expect": 4900,
  "token": "4900"
 },
 "PHY-BX3-168-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 12,
   "S": 7.853981633974482e-07,
   "L": 1.5
  },
  "expect": 6.283185307179586e-06,
  "token": "6.28\\times 10^{-6}"
 },
 "PHY-BX3-169-A-01": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    18,
    20
   ]
  },
  "expect": 9.473684210526315,
  "token": "9.474"
 },
 "PHY-BX3-169-A-02": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 2,
   "R2": 2
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-169-A-03": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 25,
   "Rg": 900
  },
  "expect": 21600,
  "token": "21600"
 },
 "PHY-BX3-169-A-04": {
  "kind": "fixed",
  "token": "改装后量程扩大的倍数"
 },
 "PHY-BX3-169-A-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 4,
   "Rg": 98
  },
  "expect": 294,
  "token": "294"
 },
 "PHY-BX3-169-A-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 1,
   "R1": 6,
   "R2": 2
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-169-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 4,
   "b": 0.8888888888888888
  },
  "expect": 4.5,
  "token": "4.5"
 },
 "PHY-BX3-169-A-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 7
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-169-B-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 10
  },
  "expect": 55.55555555555556,
  "token": "55.556"
 },
 "PHY-BX3-169-B-02": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-169-B-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.6666666666666666
  },
  "expect": 9.0,
  "token": "9"
 },
 "PHY-BX3-169-B-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-169-B-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 24,
   "t": 4
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-169-B-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 4.4e-07,
   "L": 3,
   "S": 2.4999999999999998e-06
  },
  "expect": 0.528,
  "token": "0.528"
 },
 "PHY-BX3-169-B-07": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 60,
   "n": 21
  },
  "expect": 3.0,
  "token": "3"
 },
 "PHY-BX3-169-B-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 1.2566370614359172e-07,
   "L": 1.5
  },
  "expect": 2.5132741228718345e-07,
  "token": "2.51\\times 10^{-7}"
 },
 "PHY-BX3-169-C-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 10,
   "t": 2
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-169-C-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 1e+28,
   "q": 1.6e-19,
   "S": 1e-06,
   "v": 5e-05
  },
  "expect": 0.07999999999999999,
  "token": "80"
 },
 "PHY-BX3-169-C-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 50,
   "S": 8e-07
  },
  "expect": 3.5,
  "token": "3.5"
 },
 "PHY-BX3-169-C-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-169-C-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 2,
   "S": 1.9634954084936206e-07,
   "L": 0.8
  },
  "expect": 4.908738521234051e-07,
  "token": "4.91\\times 10^{-7}"
 },
 "PHY-BX3-169-C-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    24,
    5
   ]
  },
  "expect": 4.137931034482759,
  "token": "4.138"
 },
 "PHY-BX3-169-C-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 18,
   "b": 5
  },
  "expect": 90,
  "token": "90"
 },
 "PHY-BX3-169-C-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 12,
   "b": 3.5294117647058822
  },
  "expect": 15.529411764705882,
  "token": "15.529"
 },
 "PHY-BX3-170-A-01": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 50,
   "n": 20
  },
  "expect": 2.6315789473684212,
  "token": "2.632"
 },
 "PHY-BX3-170-A-02": {
  "kind": "fixed",
  "token": "电子定向移动速率很小，电"
 },
 "PHY-BX3-170-A-03": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3.0,
   "b": 0.46153846153846156
  },
  "expect": 6.5,
  "token": "6.5"
 },
 "PHY-BX3-170-A-04": {
  "kind": "fixed",
  "token": "试触法可判断电流表内"
 },
 "PHY-BX3-170-A-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 36,
   "t": 15
  },
  "expect": 2.4,
  "token": "2.4"
 },
 "PHY-BX3-170-A-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1e-07,
   "L": 3,
   "S": 2e-06
  },
  "expect": 0.15,
  "token": "0.15"
 },
 "PHY-BX3-170-A-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 50,
   "Rg": 80
  },
  "expect": 3920,
  "token": "3920"
 },
 "PHY-BX3-170-A-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 4,
   "S": 2.8274333882308133e-07,
   "L": 1.2
  },
  "expect": 9.424777960769378e-07,
  "token": "9.42\\times 10^{-7}"
 },
 "PHY-BX3-170-B-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 3,
   "t": 15
  },
  "expect": 0.2,
  "token": "0.2"
 },
 "PHY-BX3-170-B-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 8e+28,
   "q": 1.6e-19,
   "S": 3e-06,
   "v": 0.00015
  },
  "expect": 5.759999999999998,
  "token": "5760"
 },
 "PHY-BX3-170-B-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.7e-08,
   "L": 2,
   "S": 5e-07
  },
  "expect": 0.068,
  "token": "0.068"
 },
 "PHY-BX3-170-B-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-170-B-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 1.9634954084936206e-07,
   "L": 0.5
  },
  "expect": 2.3561944901923448e-06,
  "token": "2.36\\times 10^{-6}"
 },
 "PHY-BX3-170-B-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    9,
    24
   ]
  },
  "expect": 6.545454545454546,
  "token": "6.545"
 },
 "PHY-BX3-170-B-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 50,
   "b": 8
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-170-B-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 12,
   "b": 3.5294117647058822
  },
  "expect": 15.529411764705882,
  "token": "15.529"
 },
 "PHY-BX3-170-C-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 3,
   "b": 4
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-170-C-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    4,
    8
   ]
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-170-C-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    8,
    4
   ]
  },
  "expect": 2.6666666666666665,
  "token": "2.667"
 },
 "PHY-BX3-170-C-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-170-C-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 15,
   "Rg": 200
  },
  "expect": 2800,
  "token": "2800"
 },
 "PHY-BX3-170-C-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 4,
   "R1": 2,
   "R2": 2
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-170-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 9.0,
   "b": 0.5714285714285714
  },
  "expect": 15.75,
  "token": "15.75"
 },
 "PHY-BX3-170-C-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 24,
   "b": 7
  },
  "expect": 3.4285714285714284,
  "token": "3.429"
 },
 "PHY-BX3-171-A-01": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 9,
   "t": 15
  },
  "expect": 0.6,
  "token": "0.6"
 },
 "PHY-BX3-171-A-02": {
  "kind": "formula",
  "formula": "micro",
  "params": {
   "n": 2e+28,
   "q": 1.6e-19,
   "S": 2.4999999999999998e-06,
   "v": 0.0002
  },
  "expect": 1.5999999999999996,
  "token": "1600"
 },
 "PHY-BX3-171-A-03": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 1.1e-06,
   "L": 1,
   "S": 5e-07
  },
  "expect": 2.2,
  "token": "2.2"
 },
 "PHY-BX3-171-A-04": {
  "kind": "fixed",
  "token": "多用电表测电压、电流"
 },
 "PHY-BX3-171-A-05": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 3,
   "S": 3.8484510006474966e-07,
   "L": 0.8
  },
  "expect": 1.4431691252428112e-06,
  "token": "1.44\\times 10^{-6}"
 },
 "PHY-BX3-171-A-06": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    4,
    4
   ]
  },
  "expect": 2.0,
  "token": "2"
 },
 "PHY-BX3-171-A-07": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 18,
   "b": 8
  },
  "expect": 144,
  "token": "144"
 },
 "PHY-BX3-171-A-08": {
  "kind": "formula",
  "formula": "sum2",
  "params": {
   "a": 2,
   "b": 2.0
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-171-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 4,
   "b": 0.0625
  },
  "expect": 0.25,
  "token": "0.25"
 },
 "PHY-BX3-171-B-02": {
  "kind": "formula",
  "formula": "series_r",
  "params": {
   "Rs": [
    30,
    6
   ]
  },
  "expect": 36,
  "token": "36"
 },
 "PHY-BX3-171-B-03": {
  "kind": "formula",
  "formula": "parallel_r",
  "params": {
   "Rs": [
    5,
    2
   ]
  },
  "expect": 1.4285714285714286,
  "token": "1.429"
 },
 "PHY-BX3-171-B-04": {
  "kind": "fixed",
  "token": "串联分压与电阻成正比"
 },
 "PHY-BX3-171-B-05": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 15,
   "Rg": 50
  },
  "expect": 700,
  "token": "700"
 },
 "PHY-BX3-171-B-06": {
  "kind": "formula",
  "formula": "div_i",
  "params": {
   "I": 8,
   "R1": 2,
   "R2": 6
  },
  "expect": 6.0,
  "token": "6"
 },
 "PHY-BX3-171-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 2,
   "b": 0.5714285714285714
  },
  "expect": 3.5,
  "token": "3.5"
 },
 "PHY-BX3-171-B-08": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 18
  },
  "expect": 0.6666666666666666,
  "token": "0.667"
 },
 "PHY-BX3-171-C-01": {
  "kind": "formula",
  "formula": "div_v",
  "params": {
   "U": 6,
   "R1": 4,
   "R2": 2
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-171-C-02": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 5,
   "Rg": 100
  },
  "expect": 400,
  "token": "400"
 },
 "PHY-BX3-171-C-03": {
  "kind": "formula",
  "formula": "meter_i",
  "params": {
   "Rg": 500,
   "n": 10
  },
  "expect": 55.55555555555556,
  "token": "55.556"
 },
 "PHY-BX3-171-C-04": {
  "kind": "fixed",
  "token": "改装电表时表头本身参"
 },
 "PHY-BX3-171-C-05": {
  "kind": "formula",
  "formula": "current_def",
  "params": {
   "q": 18,
   "t": 5
  },
  "expect": 3.6,
  "token": "3.6"
 },
 "PHY-BX3-171-C-06": {
  "kind": "formula",
  "formula": "resist",
  "params": {
   "rho": 5.6e-08,
   "L": 20,
   "S": 3e-06
  },
  "expect": 0.3733333333333333,
  "token": "0.373"
 },
 "PHY-BX3-171-C-07": {
  "kind": "formula",
  "formula": "meter_v",
  "params": {
   "n": 21,
   "Rg": 240
  },
  "expect": 4800,
  "token": "4800"
 },
 "PHY-BX3-171-C-08": {
  "kind": "formula",
  "formula": "rho_from_r",
  "params": {
   "R": 6,
   "S": 1.2566370614359172e-07,
   "L": 1.2
  },
  "expect": 6.283185307179586e-07,
  "token": "6.28\\times 10^{-7}"
 }
}
EXPECT_TOTAL = 1344
EXPECT_SETS = 168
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
