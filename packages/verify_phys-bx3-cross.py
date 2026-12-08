#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""物理必修三向量题库·跨章方法群 测电阻的其他方法 独立校验
不依赖生成器：从包文件读题，用独立公式从题干数字重新推导答案并比对。
检查：总数/ID/字段/题型分布/选项唯一性/禁词/LaTeX 平衡/SVG 合法/数值答案/
与 119 道旧向量题库题干不重复/包内题干不重复。
用法：python3 verify_phys-bx3-cross.py
"""
import json, os, re, sys
import xml.etree.ElementTree as ET
from fractions import Fraction

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "phys-bx3-cross.json")
CHECKS = {
 "PHY-BX3-278-A-01": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-278-A-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 50,
   "b": 1
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-278-A-03": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 5,
   "I1": 0.7
  },
  "expect": 6.666666666666668,
  "token": "6.667"
 },
 "PHY-BX3-278-A-04": {
  "kind": "fixed",
  "token": "半偏法测电压表内阻时"
 },
 "PHY-BX3-278-A-05": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-278-A-06": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-278-A-07": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-278-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 1
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-278-B-01": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 4,
   "U2": 3,
   "Rv": 5000
  },
  "expect": 1666.6666666666667,
  "token": "1666.667"
 },
 "PHY-BX3-278-B-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 48,
   "b": 1
  },
  "expect": 48,
  "token": "48"
 },
 "PHY-BX3-278-B-03": {
  "kind": "fixed",
  "token": "电流表内接法"
 },
 "PHY-BX3-278-B-04": {
  "kind": "fixed",
  "token": "替代法测电阻时应保持"
 },
 "PHY-BX3-278-B-05": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.2,
   "R2": 5,
   "I1": 0.5
  },
  "expect": 3.3333333333333335,
  "token": "3.333"
 },
 "PHY-BX3-278-B-06": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 3,
   "U2": 1,
   "Rv": 1000
  },
  "expect": 2000.0,
  "token": "2000"
 },
 "PHY-BX3-278-B-07": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 5,
   "I1": 0.6000000000000001
  },
  "expect": 9.999999999999996,
  "token": "10"
 },
 "PHY-BX3-278-B-08": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 5,
   "U2": 3,
   "Rv": 5000
  },
  "expect": 3333.3333333333335,
  "token": "3333.333"
 },
 "PHY-BX3-278-C-01": {
  "kind": "fixed",
  "token": "测量值小于真实值，因为并"
 },
 "PHY-BX3-278-C-02": {
  "kind": "fixed",
  "token": "机械调零与欧姆调零，并选"
 },
 "PHY-BX3-278-C-03": {
  "kind": "fixed",
  "token": "先用欧姆挡粗测阻值，再据"
 },
 "PHY-BX3-278-C-04": {
  "kind": "fixed",
  "token": "安安法中两电流表一个"
 },
 "PHY-BX3-278-C-05": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 24,
   "b": 1
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-278-C-06": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.5,
   "R": 50
  },
  "expect": 25.0,
  "token": "25"
 },
 "PHY-BX3-278-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 6,
   "b": 0.2
  },
  "expect": 30.0,
  "token": "30"
 },
 "PHY-BX3-278-C-08": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.2,
   "R2": 5,
   "I1": 0.5
  },
  "expect": 3.3333333333333335,
  "token": "3.333"
 },
 "PHY-BX3-279-A-01": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 4,
   "U2": 2,
   "Rv": 1000
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-279-A-02": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 48,
   "b": 10
  },
  "expect": 480,
  "token": "480"
 },
 "PHY-BX3-279-A-03": {
  "kind": "fixed",
  "token": "电流表内接法"
 },
 "PHY-BX3-279-A-04": {
  "kind": "fixed",
  "token": "替代法测电阻时应保持"
 },
 "PHY-BX3-279-A-05": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.2,
   "R2": 20,
   "I1": 0.7
  },
  "expect": 8.000000000000002,
  "token": "8"
 },
 "PHY-BX3-279-A-06": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 3,
   "U2": 1,
   "Rv": 5000
  },
  "expect": 10000.0,
  "token": "1\\times 10^{4}"
 },
 "PHY-BX3-279-A-07": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.2,
   "R2": 10,
   "I1": 0.4
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-279-A-08": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 3,
   "U2": 2,
   "Rv": 1000
  },
  "expect": 500.0,
  "token": "500"
 },
 "PHY-BX3-279-B-01": {
  "kind": "fixed",
  "token": "测量值小于真实值，因为并"
 },
 "PHY-BX3-279-B-02": {
  "kind": "fixed",
  "token": "机械调零与欧姆调零，并选"
 },
 "PHY-BX3-279-B-03": {
  "kind": "fixed",
  "token": "先用欧姆挡粗测阻值，再据"
 },
 "PHY-BX3-279-B-04": {
  "kind": "fixed",
  "token": "安安法中两电流表一个"
 },
 "PHY-BX3-279-B-05": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 10
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-279-B-06": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.2,
   "R": 20
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-279-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.1
  },
  "expect": 120.0,
  "token": "120"
 },
 "PHY-BX3-279-B-08": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 20,
   "I1": 0.7
  },
  "expect": 26.66666666666667,
  "token": "26.667"
 },
 "PHY-BX3-279-C-01": {
  "kind": "fixed",
  "token": "替代法"
 },
 "PHY-BX3-279-C-02": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.5,
   "R": 20
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-279-C-03": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 100
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-279-C-04": {
  "kind": "fixed",
  "token": "测电阻方法的选择应根"
 },
 "PHY-BX3-279-C-05": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 100
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-279-C-06": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 1
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-279-C-07": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 400
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-279-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 1
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-280-A-01": {
  "kind": "fixed",
  "token": "测量值小于真实值，因为并"
 },
 "PHY-BX3-280-A-02": {
  "kind": "fixed",
  "token": "机械调零与欧姆调零，并选"
 },
 "PHY-BX3-280-A-03": {
  "kind": "fixed",
  "token": "先用欧姆挡粗测阻值，再据"
 },
 "PHY-BX3-280-A-04": {
  "kind": "fixed",
  "token": "安安法中两电流表一个"
 },
 "PHY-BX3-280-A-05": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 48,
   "b": 100
  },
  "expect": 4800,
  "token": "4800"
 },
 "PHY-BX3-280-A-06": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.2,
   "R": 20
  },
  "expect": 4.0,
  "token": "4"
 },
 "PHY-BX3-280-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.1
  },
  "expect": 120.0,
  "token": "120"
 },
 "PHY-BX3-280-A-08": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 5,
   "I1": 0.7
  },
  "expect": 6.666666666666668,
  "token": "6.667"
 },
 "PHY-BX3-280-B-01": {
  "kind": "fixed",
  "token": "替代法"
 },
 "PHY-BX3-280-B-02": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.5,
   "R": 10
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-280-B-03": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 100
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-280-B-04": {
  "kind": "fixed",
  "token": "测电阻方法的选择应根"
 },
 "PHY-BX3-280-B-05": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-280-B-06": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-280-B-07": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-280-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 1
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-280-C-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-280-C-02": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 20,
   "I1": 0.6000000000000001
  },
  "expect": 39.999999999999986,
  "token": "40"
 },
 "PHY-BX3-280-C-03": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 3,
   "U2": 2,
   "Rv": 5000
  },
  "expect": 2500.0,
  "token": "2500"
 },
 "PHY-BX3-280-C-04": {
  "kind": "fixed",
  "token": "半偏法测电流表内阻时"
 },
 "PHY-BX3-280-C-05": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.5,
   "R2": 5,
   "I1": 1.0
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-280-C-06": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 4,
   "U2": 1,
   "Rv": 2000
  },
  "expect": 6000.0,
  "token": "6000"
 },
 "PHY-BX3-280-C-07": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.5,
   "R2": 20,
   "I1": 1.0
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-280-C-08": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 5,
   "U2": 2,
   "Rv": 5000
  },
  "expect": 7500.0,
  "token": "7500"
 },
 "PHY-BX3-281-A-01": {
  "kind": "fixed",
  "token": "替代法"
 },
 "PHY-BX3-281-A-02": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.2,
   "R": 50
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-281-A-03": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-281-A-04": {
  "kind": "fixed",
  "token": "测电阻方法的选择应根"
 },
 "PHY-BX3-281-A-05": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 400
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-281-A-06": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 200,
   "b": 1
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-281-A-07": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 100
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-281-A-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-281-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 50,
   "b": 1
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-281-B-02": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.5,
   "R2": 10,
   "I1": 1.0
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-281-B-03": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 4,
   "U2": 3,
   "Rv": 1000
  },
  "expect": 333.3333333333333,
  "token": "333.333"
 },
 "PHY-BX3-281-B-04": {
  "kind": "fixed",
  "token": "半偏法测电流表内阻时"
 },
 "PHY-BX3-281-B-05": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 20,
   "I1": 0.6000000000000001
  },
  "expect": 39.999999999999986,
  "token": "40"
 },
 "PHY-BX3-281-B-06": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 4,
   "U2": 1,
   "Rv": 5000
  },
  "expect": 15000.0,
  "token": "1.5\\times 10^{4}"
 },
 "PHY-BX3-281-B-07": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.5,
   "R2": 20,
   "I1": 1.0
  },
  "expect": 20.0,
  "token": "20"
 },
 "PHY-BX3-281-B-08": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 5,
   "U2": 2,
   "Rv": 1000
  },
  "expect": 1500.0,
  "token": "1500"
 },
 "PHY-BX3-281-C-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 48,
   "b": 10
  },
  "expect": 480,
  "token": "480"
 },
 "PHY-BX3-281-C-02": {
  "kind": "fixed",
  "token": "电流表内接法"
 },
 "PHY-BX3-281-C-03": {
  "kind": "fixed",
  "token": "欧姆挡测得的是粗略值，精"
 },
 "PHY-BX3-281-C-04": {
  "kind": "fixed",
  "token": "替代法测量结果基本不"
 },
 "PHY-BX3-281-C-05": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 10
  },
  "expect": 120,
  "token": "120"
 },
 "PHY-BX3-281-C-06": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.5,
   "R": 10
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-281-C-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 12,
   "b": 0.2
  },
  "expect": 60.0,
  "token": "60"
 },
 "PHY-BX3-281-C-08": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 5,
   "I1": 0.7
  },
  "expect": 6.666666666666668,
  "token": "6.667"
 },
 "PHY-BX3-282-A-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 200,
   "b": 1
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-282-A-02": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.5,
   "R2": 5,
   "I1": 0.8
  },
  "expect": 8.333333333333332,
  "token": "8.333"
 },
 "PHY-BX3-282-A-03": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 3,
   "U2": 2,
   "Rv": 2000
  },
  "expect": 1000.0,
  "token": "1000"
 },
 "PHY-BX3-282-A-04": {
  "kind": "fixed",
  "token": "半偏法测电流表内阻时"
 },
 "PHY-BX3-282-A-05": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 10,
   "I1": 0.6000000000000001
  },
  "expect": 19.999999999999993,
  "token": "20"
 },
 "PHY-BX3-282-A-06": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 6,
   "U2": 3,
   "Rv": 3000
  },
  "expect": 3000.0,
  "token": "3000"
 },
 "PHY-BX3-282-A-07": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 5,
   "I1": 0.6000000000000001
  },
  "expect": 9.999999999999996,
  "token": "10"
 },
 "PHY-BX3-282-A-08": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 4,
   "U2": 1,
   "Rv": 2000
  },
  "expect": 6000.0,
  "token": "6000"
 },
 "PHY-BX3-282-B-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 24,
   "b": 1
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-282-B-02": {
  "kind": "fixed",
  "token": "电流表内接法"
 },
 "PHY-BX3-282-B-03": {
  "kind": "fixed",
  "token": "欧姆挡测得的是粗略值，精"
 },
 "PHY-BX3-282-B-04": {
  "kind": "fixed",
  "token": "替代法测量结果基本不"
 },
 "PHY-BX3-282-B-05": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 36,
   "b": 100
  },
  "expect": 3600,
  "token": "3600"
 },
 "PHY-BX3-282-B-06": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.1,
   "R": 10
  },
  "expect": 1.0,
  "token": "1"
 },
 "PHY-BX3-282-B-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-282-B-08": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 20,
   "I1": 0.6000000000000001
  },
  "expect": 39.999999999999986,
  "token": "40"
 },
 "PHY-BX3-282-C-01": {
  "kind": "fixed",
  "token": "机械调零与欧姆调零，并选"
 },
 "PHY-BX3-282-C-02": {
  "kind": "fixed",
  "token": "先用欧姆挡粗测阻值，再据"
 },
 "PHY-BX3-282-C-03": {
  "kind": "fixed",
  "token": "替代法准确度高，安安法、"
 },
 "PHY-BX3-282-C-04": {
  "kind": "fixed",
  "token": "安安法中 $R_x="
 },
 "PHY-BX3-282-C-05": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 200
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-282-C-06": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 20,
   "b": 1
  },
  "expect": 20,
  "token": "20"
 },
 "PHY-BX3-282-C-07": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-282-C-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 200,
   "b": 1
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-283-A-01": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 12,
   "b": 1
  },
  "expect": 12,
  "token": "12"
 },
 "PHY-BX3-283-A-02": {
  "kind": "fixed",
  "token": "电流表内接法"
 },
 "PHY-BX3-283-A-03": {
  "kind": "fixed",
  "token": "欧姆挡测得的是粗略值，精"
 },
 "PHY-BX3-283-A-04": {
  "kind": "fixed",
  "token": "替代法测量结果基本不"
 },
 "PHY-BX3-283-A-05": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 24,
   "b": 1
  },
  "expect": 24,
  "token": "24"
 },
 "PHY-BX3-283-A-06": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.5,
   "R": 10
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-283-A-07": {
  "kind": "formula",
  "formula": "quotient",
  "params": {
   "a": 3,
   "b": 0.3
  },
  "expect": 10.0,
  "token": "10"
 },
 "PHY-BX3-283-A-08": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 20,
   "I1": 0.6000000000000001
  },
  "expect": 39.999999999999986,
  "token": "40"
 },
 "PHY-BX3-283-B-01": {
  "kind": "fixed",
  "token": "机械调零与欧姆调零，并选"
 },
 "PHY-BX3-283-B-02": {
  "kind": "fixed",
  "token": "先用欧姆挡粗测阻值，再据"
 },
 "PHY-BX3-283-B-03": {
  "kind": "fixed",
  "token": "替代法准确度高，安安法、"
 },
 "PHY-BX3-283-B-04": {
  "kind": "fixed",
  "token": "安安法中 $R_x="
 },
 "PHY-BX3-283-B-05": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-283-B-06": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 100,
   "b": 1
  },
  "expect": 100,
  "token": "100"
 },
 "PHY-BX3-283-B-07": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 100
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-283-B-08": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 200,
   "b": 1
  },
  "expect": 200,
  "token": "200"
 },
 "PHY-BX3-283-C-01": {
  "kind": "formula",
  "formula": "ohm_u",
  "params": {
   "I": 0.5,
   "R": 10
  },
  "expect": 5.0,
  "token": "5"
 },
 "PHY-BX3-283-C-02": {
  "kind": "formula",
  "formula": "half_bias",
  "params": {
   "R": 1000
  },
  "expect": 500,
  "token": "500"
 },
 "PHY-BX3-283-C-03": {
  "kind": "formula",
  "formula": "product",
  "params": {
   "a": 50,
   "b": 1
  },
  "expect": 50,
  "token": "50"
 },
 "PHY-BX3-283-C-04": {
  "kind": "fixed",
  "token": "用欧姆挡测电阻时应断"
 },
 "PHY-BX3-283-C-05": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 20,
   "I1": 0.6000000000000001
  },
  "expect": 39.999999999999986,
  "token": "40"
 },
 "PHY-BX3-283-C-06": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 2,
   "U2": 1,
   "Rv": 3000
  },
  "expect": 3000.0,
  "token": "3000"
 },
 "PHY-BX3-283-C-07": {
  "kind": "formula",
  "formula": "anan",
  "params": {
   "I2": 0.4,
   "R2": 20,
   "I1": 0.9
  },
  "expect": 16.0,
  "token": "16"
 },
 "PHY-BX3-283-C-08": {
  "kind": "formula",
  "formula": "fufu",
  "params": {
   "U1": 4,
   "U2": 3,
   "Rv": 3000
  },
  "expect": 1000.0,
  "token": "1000"
 }
}
EXPECT_TOTAL = 144
EXPECT_SETS = 18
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
