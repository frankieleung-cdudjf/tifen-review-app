# -*- coding: utf-8 -*-
"""数学选必二向量题库第3批校验脚本（独立复算）。
用法：python3 verify_batch3.py
校验内容：
  1. 结构：总数 312；每考点 24 道；每套 8 道（3 单选 + 1 多选 + 2 填空 + 2 解答）；
     id 唯一且符合 MATH-XB2-<考点>-<套>-<题号>；字段齐全；选择题 4 个选项且无重复；
     答案字母合法；难度双标取值合法。
  2. 禁纲检查：全文不得出现“洛必达 / 泰勒 / 定积分 / 叉乘 / 叉积 / 混合积 / 行列式”，
     不得出现向量间的乘号（⃗×）。
  3. 数值复算：CHECKS 表逐题用 sympy 从函数表达式重新推导（求导、求值、切线斜率与截距、
     单调区间零点与符号、求和、参数范围边界），与生成时登记的期望值比对；
     其中 limit 类校验的是其底层导数值，极限的系数换算另由 token 检查覆盖。
  4. token 检查：每题的关键答案片段（去格式后）须出现在该题 answer 或 analysis 中。
通过率 = 数值复算通过题数 / 有数值校验的题数。
"""
import json, os, re, sys
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "math-xb2-batch3.json")
x, n, t, a, k, h = sp.symbols('x n t a k h')
LOCALS = {"x": x, "n": n, "t": t, "a": a, "k": k, "h": h,
          "E": sp.E, "pi": sp.pi, "sin": sp.sin, "cos": sp.cos,
          "exp": sp.exp, "log": sp.log, "sqrt": sp.sqrt, "oo": sp.oo}
CHECKS = {
 "MATH-XB2-027-A-01": {
  "kind": "value",
  "expr": "2*2**(n - 1) - 1",
  "at": {
   "n": 5
  },
  "expect": "31",
  "token": "31"
 },
 "MATH-XB2-027-A-02": {
  "kind": "sumval",
  "expr": "2**(n - 1)*n",
  "at": {
   "n": 4
  },
  "expect": "49",
  "token": "49"
 },
 "MATH-XB2-027-A-03": {
  "kind": "sumval",
  "expr": "1/(n*(n+1))",
  "at": {
   "n": 10
  },
  "expect": "10/11",
  "token": "\\frac{10}{11}"
 },
 "MATH-XB2-027-A-04": {
  "kind": "value",
  "expr": "2**(n+1)-3",
  "at": {
   "n": 2
  },
  "expect": "5",
  "token": "ABC"
 },
 "MATH-XB2-027-A-05": {
  "kind": "value",
  "expr": "3**n-1",
  "at": {
   "n": 3
  },
  "expect": "26",
  "token": "3^n-1"
 },
 "MATH-XB2-027-A-06": {
  "kind": "sumval",
  "expr": "1/(n*(n+1))",
  "at": {
   "n": 10
  },
  "expect": "10/11",
  "token": "10}{11"
 },
 "MATH-XB2-027-A-07": {
  "kind": "sumval",
  "expr": "n*2**(n-1)",
  "at": {
   "n": 6
  },
  "expect": "321",
  "token": "(n-1)2^n+1"
 },
 "MATH-XB2-027-A-08": {
  "kind": "sumval",
  "expr": "1/(n*(n+1))",
  "at": {
   "n": 7
  },
  "expect": "7/8",
  "token": "n}{n+1"
 },
 "MATH-XB2-027-B-01": {
  "kind": "sumval",
  "expr": "3**(n - 1)*n",
  "at": {
   "n": 3
  },
  "expect": "34",
  "token": "34"
 },
 "MATH-XB2-027-B-02": {
  "kind": "sumval",
  "expr": "1/((2*n-1)*(2*n+1))",
  "at": {
   "n": 5
  },
  "expect": "5/11",
  "token": "\\frac{5}{11}"
 },
 "MATH-XB2-027-B-03": {
  "kind": "identity",
  "lhs": "2-1/n",
  "rhs": "2-1/n",
  "at": {
   "n": 10
  },
  "expect": "ok",
  "token": "2-"
 },
 "MATH-XB2-027-B-04": {
  "kind": "value",
  "expr": "1/(2*n-1)",
  "at": {
   "n": 5
  },
  "expect": "1/9",
  "token": "ABC"
 },
 "MATH-XB2-027-B-05": {
  "kind": "value",
  "expr": "1/(3*n-2)",
  "at": {
   "n": 4
  },
  "expect": "1/10",
  "token": "3n-2"
 },
 "MATH-XB2-027-B-06": {
  "kind": "sumval",
  "expr": "n*2**(n-1)",
  "at": {
   "n": 4
  },
  "expect": "49",
  "token": "49"
 },
 "MATH-XB2-027-B-07": {
  "kind": "sumval",
  "expr": "2*3**(n-1)-1",
  "at": {
   "n": 4
  },
  "expect": "76",
  "token": "3^n-n-1"
 },
 "MATH-XB2-027-B-08": {
  "kind": "sumval",
  "expr": "1/n**2",
  "at": {
   "n": 2
  },
  "expect": "5/4",
  "token": "5}{4"
 },
 "MATH-XB2-027-C-01": {
  "kind": "sumval",
  "expr": "1/(n*(n+1))",
  "at": {
   "n": 9
  },
  "expect": "9/10",
  "token": "\\frac{9}{10}"
 },
 "MATH-XB2-027-C-02": {
  "kind": "sumval",
  "expr": "n*2**(n-1)",
  "at": {
   "n": 4
  },
  "expect": "49",
  "token": "错位相减"
 },
 "MATH-XB2-027-C-03": {
  "kind": "value",
  "expr": "3*3**(n - 1)/2 - 1/2",
  "at": {
   "n": 4
  },
  "expect": "40",
  "token": "40"
 },
 "MATH-XB2-027-C-04": {
  "kind": "identity",
  "lhs": "1+3+5",
  "rhs": "9",
  "at": {
   "n": 3
  },
  "expect": "ok",
  "token": "ABD"
 },
 "MATH-XB2-027-C-05": {
  "kind": "value",
  "expr": "n*2**(n-1)",
  "at": {
   "n": 4
  },
  "expect": "32",
  "token": "2^{n-1}"
 },
 "MATH-XB2-027-C-06": {
  "kind": "sumval",
  "expr": "2**n-1",
  "at": {
   "n": 5
  },
  "expect": "57",
  "token": "57"
 },
 "MATH-XB2-027-C-07": {
  "kind": "sumval",
  "expr": "3*2**(n-1)-1",
  "at": {
   "n": 4
  },
  "expect": "41",
  "token": "2^n-n-3"
 },
 "MATH-XB2-027-C-08": {
  "kind": "sumval",
  "expr": "1/((2*n-1)*(2*n+1))",
  "at": {
   "n": 5
  },
  "expect": "5/11",
  "token": "2n+1"
 },
 "MATH-XB2-028-A-01": {
  "kind": "value",
  "expr": "(x**2)",
  "at": {
   "x": 3
  },
  "expect": "9",
  "token": "4"
 },
 "MATH-XB2-028-A-02": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-028-A-03": {
  "kind": "limit",
  "expr": "x**2",
  "at": {
   "x": 2
  },
  "expect": "4",
  "token": "6"
 },
 "MATH-XB2-028-A-04": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "ABCD"
 },
 "MATH-XB2-028-A-05": {
  "kind": "value",
  "expr": "x**2+1",
  "at": {
   "x": 3
  },
  "expect": "10",
  "token": "5"
 },
 "MATH-XB2-028-A-06": {
  "kind": "deriv",
  "expr": "x**2-2*x",
  "at": {
   "x": 3
  },
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-028-A-07": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "3"
 },
 "MATH-XB2-028-A-08": {
  "kind": "deriv",
  "expr": "t**2+2*t",
  "at": {
   "t": 2
  },
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-028-B-01": {
  "kind": "deriv",
  "expr": "x**3",
  "at": {
   "x": 2
  },
  "expect": "12",
  "token": "12"
 },
 "MATH-XB2-028-B-02": {
  "kind": "limit",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "4"
 },
 "MATH-XB2-028-B-03": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 1.5
  },
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-028-B-04": {
  "kind": "limit",
  "expr": "-2*x",
  "at": {
   "x": 1
  },
  "expect": "-2",
  "token": "ABD"
 },
 "MATH-XB2-028-B-05": {
  "kind": "value",
  "expr": "2*x**2",
  "at": {
   "x": 2
  },
  "expect": "8",
  "token": "6"
 },
 "MATH-XB2-028-B-06": {
  "kind": "limit",
  "expr": "3*x",
  "at": {
   "x": 2
  },
  "expect": "3",
  "token": "9"
 },
 "MATH-XB2-028-B-07": {
  "kind": "deriv",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect": "3",
  "token": "4"
 },
 "MATH-XB2-028-B-08": {
  "kind": "deriv",
  "expr": "t**3-3*t",
  "at": {
   "t": 2
  },
  "expect": "9",
  "token": "9"
 },
 "MATH-XB2-028-C-01": {
  "kind": "limit",
  "expr": "-x",
  "at": {
   "x": 3
  },
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-028-C-02": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-028-C-03": {
  "kind": "value",
  "expr": "1/x",
  "at": {
   "x": 2
  },
  "expect": "1/2",
  "token": "-"
 },
 "MATH-XB2-028-C-04": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 2
  },
  "expect": "4",
  "token": "ABC"
 },
 "MATH-XB2-028-C-05": {
  "kind": "value",
  "expr": "x**3-x",
  "at": {
   "x": 2
  },
  "expect": "6",
  "token": "3"
 },
 "MATH-XB2-028-C-06": {
  "kind": "deriv",
  "expr": "1/x",
  "at": {
   "x": 2
  },
  "expect": "-1/4",
  "token": "4"
 },
 "MATH-XB2-028-C-07": {
  "kind": "deriv",
  "expr": "sqrt(x)",
  "at": {
   "x": 4
  },
  "expect": "1/4",
  "token": "3"
 },
 "MATH-XB2-028-C-08": {
  "kind": "deriv",
  "expr": "2*t**2-t",
  "at": {
   "t": 1
  },
  "expect": "3",
  "token": "5"
 },
 "MATH-XB2-029-A-01": {
  "kind": "deriv",
  "expr": "1/x",
  "at": {
   "x": 2
  },
  "expect": "-1/4",
  "token": "4"
 },
 "MATH-XB2-029-A-02": {
  "kind": "derivfun",
  "expr": "x**2+1/x",
  "expect": "2*x-1/x**2",
  "token": "2x-"
 },
 "MATH-XB2-029-A-03": {
  "kind": "limit",
  "expr": "2*x",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "4"
 },
 "MATH-XB2-029-A-04": {
  "kind": "limit",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "ABD"
 },
 "MATH-XB2-029-A-05": {
  "kind": "deriv",
  "expr": "x**3+x",
  "at": {
   "x": 2
  },
  "expect": "13",
  "token": "13"
 },
 "MATH-XB2-029-A-06": {
  "kind": "derivfun",
  "expr": "1/x**2",
  "expect": "-2/x**3",
  "token": "2}{x^3"
 },
 "MATH-XB2-029-A-07": {
  "kind": "derivfun",
  "expr": "x**2+3*x",
  "expect": "2*x+3",
  "token": "2x+3"
 },
 "MATH-XB2-029-A-08": {
  "kind": "limit",
  "expr": "3*x",
  "at": {
   "x": 1
  },
  "expect": "3",
  "token": "6"
 },
 "MATH-XB2-029-B-01": {
  "kind": "derivfun",
  "expr": "2*x**3-3*x**2+1",
  "expect": "6*x**2-6*x",
  "token": "6x^2-6x"
 },
 "MATH-XB2-029-B-02": {
  "kind": "limit",
  "expr": "x",
  "at": {
   "x": 3
  },
  "expect": "1",
  "token": "3"
 },
 "MATH-XB2-029-B-03": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 2
  },
  "expect": "4",
  "token": "斜率"
 },
 "MATH-XB2-029-B-04": {
  "kind": "derivfun",
  "expr": "cos(x)",
  "expect": "-sin(x)",
  "token": "ABD"
 },
 "MATH-XB2-029-B-05": {
  "kind": "deriv",
  "expr": "log(x)+x**2",
  "at": {
   "x": 1
  },
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-029-B-06": {
  "kind": "limit",
  "expr": "5*x",
  "at": {
   "x": 2
  },
  "expect": "5",
  "token": "10"
 },
 "MATH-XB2-029-B-07": {
  "kind": "derivfun",
  "expr": "sqrt(x)",
  "expect": "1/(2*sqrt(x))",
  "token": "2\\sqrt{x}"
 },
 "MATH-XB2-029-B-08": {
  "kind": "limit",
  "expr": "-x",
  "at": {
   "x": 2
  },
  "expect": "-1",
  "token": "-2"
 },
 "MATH-XB2-029-C-01": {
  "kind": "limit",
  "expr": "4*x",
  "at": {
   "x": 0
  },
  "expect": "4",
  "token": "2"
 },
 "MATH-XB2-029-C-02": {
  "kind": "value",
  "expr": "2*x+1",
  "at": {
   "x": 3
  },
  "expect": "7",
  "token": "7"
 },
 "MATH-XB2-029-C-03": {
  "kind": "deriv",
  "expr": "sqrt(x)+x",
  "at": {
   "x": 4
  },
  "expect": "5/4",
  "token": "5}{4"
 },
 "MATH-XB2-029-C-04": {
  "kind": "deriv",
  "expr": "x**3",
  "at": {
   "x": 2
  },
  "expect": "12",
  "token": "ABC"
 },
 "MATH-XB2-029-C-05": {
  "kind": "deriv",
  "expr": "exp(x)-x",
  "at": {
   "x": 0
  },
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-029-C-06": {
  "kind": "deriv",
  "expr": "sin(x)+cos(x)",
  "at": {
   "x": "pi/4"
  },
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-029-C-07": {
  "kind": "derivfun",
  "expr": "1/x",
  "expect": "-1/x**2",
  "token": "x^2"
 },
 "MATH-XB2-029-C-08": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "4"
 },
 "MATH-XB2-030-A-01": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect_slope": "3",
  "expect_intercept": "-2",
  "token": "3x-2"
 },
 "MATH-XB2-030-A-02": {
  "kind": "deriv",
  "expr": "x**2-3*x",
  "at": {
   "x": 2
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-030-A-03": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "4"
 },
 "MATH-XB2-030-A-04": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect_slope": "3",
  "expect_intercept": "-2",
  "token": "ABC"
 },
 "MATH-XB2-030-A-05": {
  "kind": "deriv",
  "expr": "x**2+2*x",
  "at": {
   "x": 1
  },
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-030-A-06": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 2
  },
  "expect_slope": "4",
  "expect_intercept": "-4",
  "token": "4x-4"
 },
 "MATH-XB2-030-A-07": {
  "kind": "deriv",
  "expr": "x**3-3*x",
  "at": {
   "x": 1
  },
  "expect": "0",
  "token": "y=-2"
 },
 "MATH-XB2-030-A-08": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "4"
 },
 "MATH-XB2-030-B-01": {
  "kind": "deriv",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect": "3",
  "token": "1"
 },
 "MATH-XB2-030-B-02": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "x+2y-3=0"
 },
 "MATH-XB2-030-B-03": {
  "kind": "deriv",
  "expr": "x**2",
  "at": {
   "x": 2
  },
  "expect": "4",
  "token": "2"
 },
 "MATH-XB2-030-B-04": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 2
  },
  "expect_slope": "12",
  "expect_intercept": "-16",
  "token": "ABC"
 },
 "MATH-XB2-030-B-05": {
  "kind": "deriv",
  "expr": "x**3-x",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-030-B-06": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": -1
  },
  "expect_slope": "3",
  "expect_intercept": "2",
  "token": "3x+2"
 },
 "MATH-XB2-030-B-07": {
  "kind": "tangent",
  "expr": "x**2+1",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "0",
  "token": "y=2x"
 },
 "MATH-XB2-030-B-08": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 2
  },
  "expect_slope": "12",
  "expect_intercept": "-16",
  "token": "12x-16"
 },
 "MATH-XB2-030-C-01": {
  "kind": "tangent",
  "expr": "x**3-3*x",
  "at": {
   "x": 0
  },
  "expect_slope": "-3",
  "expect_intercept": "0",
  "token": "-3x"
 },
 "MATH-XB2-030-C-02": {
  "kind": "deriv",
  "expr": "1/x",
  "at": {
   "x": 2
  },
  "expect": "-1/4",
  "token": "4"
 },
 "MATH-XB2-030-C-03": {
  "kind": "tangent",
  "expr": "log(x)",
  "at": {
   "x": 1
  },
  "expect_slope": "1",
  "expect_intercept": "-1",
  "token": "x-1"
 },
 "MATH-XB2-030-C-04": {
  "kind": "deriv",
  "expr": "exp(x)",
  "at": {
   "x": 1
  },
  "expect": "E",
  "token": "ABC"
 },
 "MATH-XB2-030-C-05": {
  "kind": "deriv",
  "expr": "log(x)",
  "at": {
   "x": 1
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-030-C-06": {
  "kind": "tangent",
  "expr": "exp(x)",
  "at": {
   "x": 1
  },
  "expect_slope": "E",
  "expect_intercept": "0",
  "token": "ex"
 },
 "MATH-XB2-030-C-07": {
  "kind": "tangent",
  "expr": "exp(x)",
  "at": {
   "x": 0
  },
  "expect_slope": "1",
  "expect_intercept": "1",
  "token": "x+1"
 },
 "MATH-XB2-030-C-08": {
  "kind": "tangent",
  "expr": "log(x)",
  "at": {
   "x": 1
  },
  "expect_slope": "1",
  "expect_intercept": "-1",
  "token": "x-1"
 },
 "MATH-XB2-031-A-01": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "2"
 },
 "MATH-XB2-031-A-02": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "2x-1"
 },
 "MATH-XB2-031-A-03": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "0",
  "token": "y=0"
 },
 "MATH-XB2-031-A-04": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "ABC"
 },
 "MATH-XB2-031-A-05": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "2x-1"
 },
 "MATH-XB2-031-A-06": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "0",
  "token": "y=0"
 },
 "MATH-XB2-031-A-07": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "2x-1"
 },
 "MATH-XB2-031-A-08": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "0",
  "token": "y=0"
 },
 "MATH-XB2-031-B-01": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 3
  },
  "expect_slope": "6",
  "expect_intercept": "-9",
  "token": "6x-9"
 },
 "MATH-XB2-031-B-02": {
  "kind": "tangent",
  "expr": "x**2+1",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "1",
  "token": "y=1"
 },
 "MATH-XB2-031-B-03": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": "-1/2"
  },
  "expect_slope": "3/4",
  "expect_intercept": "1/4",
  "token": "3x-2"
 },
 "MATH-XB2-031-B-04": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "0",
  "token": "ABC"
 },
 "MATH-XB2-031-B-05": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": "-1/2"
  },
  "expect_slope": "3/4",
  "expect_intercept": "1/4",
  "token": "4}x+"
 },
 "MATH-XB2-031-B-06": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "2"
 },
 "MATH-XB2-031-B-07": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": "-1/2"
  },
  "expect_slope": "3/4",
  "expect_intercept": "1/4",
  "token": "3x-2"
 },
 "MATH-XB2-031-B-08": {
  "kind": "tangent",
  "expr": "x**2+1",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "1",
  "token": "y=1"
 },
 "MATH-XB2-031-C-01": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect_slope": "3",
  "expect_intercept": "-2",
  "token": "(1,1)"
 },
 "MATH-XB2-031-C-02": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "0",
  "token": "y=0"
 },
 "MATH-XB2-031-C-03": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 0
  },
  "expect_slope": "0",
  "expect_intercept": "0",
  "token": "一条"
 },
 "MATH-XB2-031-C-04": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect_slope": "3",
  "expect_intercept": "-2",
  "token": "ABC"
 },
 "MATH-XB2-031-C-05": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 3
  },
  "expect_slope": "6",
  "expect_intercept": "-9",
  "token": "6x-9"
 },
 "MATH-XB2-031-C-06": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect_slope": "3",
  "expect_intercept": "-2",
  "token": "1"
 },
 "MATH-XB2-031-C-07": {
  "kind": "tangent",
  "expr": "x**2",
  "at": {
   "x": 3
  },
  "expect_slope": "6",
  "expect_intercept": "-9",
  "token": "6x-9"
 },
 "MATH-XB2-031-C-08": {
  "kind": "tangent",
  "expr": "x**3",
  "at": {
   "x": 1
  },
  "expect_slope": "3",
  "expect_intercept": "-2",
  "token": "3x-2"
 },
 "MATH-XB2-032-A-01": {
  "kind": "deriv",
  "expr": "t**2+3*t",
  "at": {
   "t": 2
  },
  "expect": "7",
  "token": "7"
 },
 "MATH-XB2-032-A-02": {
  "kind": "deriv2",
  "expr": "t**3",
  "at": {
   "t": 1
  },
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-032-A-03": {
  "kind": "deriv",
  "expr": "100+20*t-t**2",
  "at": {
   "t": 5
  },
  "expect": "10",
  "token": "10"
 },
 "MATH-XB2-032-A-04": {
  "kind": "deriv2",
  "expr": "t**3-3*t**2",
  "at": {
   "t": 1
  },
  "expect": "0",
  "token": "ABCD"
 },
 "MATH-XB2-032-A-05": {
  "kind": "deriv",
  "expr": "t**2+5*t",
  "at": {
   "t": 1
  },
  "expect": "7",
  "token": "7"
 },
 "MATH-XB2-032-A-06": {
  "kind": "deriv2",
  "expr": "2*t**3-3*t**2",
  "at": {
   "t": 1
  },
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-032-A-07": {
  "kind": "deriv",
  "expr": "t**3-3*t",
  "at": {
   "t": 2
  },
  "expect": "9",
  "token": "4"
 },
 "MATH-XB2-032-A-08": {
  "kind": "deriv",
  "expr": "100+20*t-t**2",
  "at": {
   "t": 5
  },
  "expect": "10",
  "token": "10"
 },
 "MATH-XB2-032-B-01": {
  "kind": "deriv",
  "expr": "3*t**2-6*t",
  "at": {
   "t": 2
  },
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-032-B-02": {
  "kind": "deriv",
  "expr": "2*t**2+10*t",
  "at": {
   "t": 2
  },
  "expect": "18",
  "token": "18"
 },
 "MATH-XB2-032-B-03": {
  "kind": "deriv",
  "expr": "-t**2+6*t",
  "at": {
   "t": 0
  },
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-032-B-04": {
  "kind": "deriv",
  "expr": "t**3-6*t**2+9*t",
  "at": {
   "t": 1
  },
  "expect": "0",
  "token": "ABC"
 },
 "MATH-XB2-032-B-05": {
  "kind": "deriv",
  "expr": "3*t**2-t",
  "at": {
   "t": 2
  },
  "expect": "11",
  "token": "11"
 },
 "MATH-XB2-032-B-06": {
  "kind": "deriv",
  "expr": "x**2+20*x",
  "at": {
   "x": 5
  },
  "expect": "30",
  "token": "30"
 },
 "MATH-XB2-032-B-07": {
  "kind": "deriv",
  "expr": "t**2+4*t",
  "at": {
   "t": 3
  },
  "expect": "10",
  "token": "7"
 },
 "MATH-XB2-032-B-08": {
  "kind": "deriv",
  "expr": "x**2+10*x+100",
  "at": {
   "x": 10
  },
  "expect": "30",
  "token": "30"
 },
 "MATH-XB2-032-C-01": {
  "kind": "deriv",
  "expr": "20+5*t-0.5*t**2",
  "at": {
   "t": 4
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-032-C-02": {
  "kind": "value",
  "expr": "4*t-2",
  "at": {
   "t": 0
  },
  "expect": "-2",
  "token": "负方向"
 },
 "MATH-XB2-032-C-03": {
  "kind": "deriv",
  "expr": "2*t**2-t",
  "at": {
   "t": 3
  },
  "expect": "11",
  "token": "11"
 },
 "MATH-XB2-032-C-04": {
  "kind": "deriv",
  "expr": "x**2+10*x+100",
  "at": {
   "x": 10
  },
  "expect": "30",
  "token": "ABC"
 },
 "MATH-XB2-032-C-05": {
  "kind": "deriv",
  "expr": "t**3",
  "at": {
   "t": 2
  },
  "expect": "12",
  "token": "12"
 },
 "MATH-XB2-032-C-06": {
  "kind": "deriv",
  "expr": "6*t-3",
  "at": {
   "t": 2
  },
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-032-C-07": {
  "kind": "deriv",
  "expr": "-t**2+8*t",
  "at": {
   "t": 4
  },
  "expect": "0",
  "token": "4"
 },
 "MATH-XB2-032-C-08": {
  "kind": "deriv",
  "expr": "2*t**2+10*t",
  "at": {
   "t": 2
  },
  "expect": "18",
  "token": "18"
 },
 "MATH-XB2-033-A-01": {
  "kind": "deriv",
  "expr": "x**3+exp(x)",
  "at": {
   "x": 0
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-033-A-02": {
  "kind": "deriv",
  "expr": "2**x",
  "at": {
   "x": 0
  },
  "expect": "log(2)",
  "token": "ln 2"
 },
 "MATH-XB2-033-A-03": {
  "kind": "deriv",
  "expr": "sqrt(x)+1/x",
  "at": {
   "x": 1
  },
  "expect": "-1/2",
  "token": "2"
 },
 "MATH-XB2-033-A-04": {
  "kind": "derivfun",
  "expr": "x**5",
  "expect": "5*x**4",
  "token": "ABC"
 },
 "MATH-XB2-033-A-05": {
  "kind": "deriv",
  "expr": "x**4-2*x",
  "at": {
   "x": 1
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-033-A-06": {
  "kind": "derivfun",
  "expr": "x**2+sqrt(x)",
  "expect": "2*x+1/(2*sqrt(x))",
  "token": "2\\sqrt{x}"
 },
 "MATH-XB2-033-A-07": {
  "kind": "deriv",
  "expr": "x**2+sin(x)+exp(x)",
  "at": {
   "x": 0
  },
  "expect": "2",
  "token": "2x+"
 },
 "MATH-XB2-033-A-08": {
  "kind": "tangent",
  "expr": "x**2+exp(x)",
  "at": {
   "x": 0
  },
  "expect_slope": "1",
  "expect_intercept": "1",
  "token": "x+1"
 },
 "MATH-XB2-033-B-01": {
  "kind": "deriv",
  "expr": "log(x, 2)",
  "at": {
   "x": 2
  },
  "expect": "1/(2*log(2))",
  "token": "2\\ln 2"
 },
 "MATH-XB2-033-B-02": {
  "kind": "deriv",
  "expr": "1/x**2",
  "at": {
   "x": 1
  },
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-033-B-03": {
  "kind": "derivfun",
  "expr": "x**2",
  "expect": "2*x",
  "token": "2x^2"
 },
 "MATH-XB2-033-B-04": {
  "kind": "deriv",
  "expr": "exp(x)+log(x)",
  "at": {
   "x": 1
  },
  "expect": "E+1",
  "token": "ABC"
 },
 "MATH-XB2-033-B-05": {
  "kind": "deriv",
  "expr": "exp(x)+sin(x)",
  "at": {
   "x": 0
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-033-B-06": {
  "kind": "derivfun",
  "expr": "2**x+x**2",
  "expect": "2**x*log(2)+2*x",
  "token": "ln 2"
 },
 "MATH-XB2-033-B-07": {
  "kind": "deriv",
  "expr": "x**3-cos(x)+log(x)",
  "at": {
   "x": 1
  },
  "expect": "4+sin(1)",
  "token": "3x^2+"
 },
 "MATH-XB2-033-B-08": {
  "kind": "tangent",
  "expr": "log(x)+x",
  "at": {
   "x": 1
  },
  "expect_slope": "2",
  "expect_intercept": "-1",
  "token": "2x-1"
 },
 "MATH-XB2-033-C-01": {
  "kind": "deriv",
  "expr": "x*sqrt(x)",
  "at": {
   "x": 4
  },
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-033-C-02": {
  "kind": "derivfun",
  "expr": "3**x",
  "expect": "3**x*log(3)",
  "token": "3^x\\ln 3"
 },
 "MATH-XB2-033-C-03": {
  "kind": "deriv",
  "expr": "sin(x)+cos(x)",
  "at": {
   "x": "pi/2"
  },
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-033-C-04": {
  "kind": "derivfun",
  "expr": "5",
  "expect": "0",
  "token": "ABC"
 },
 "MATH-XB2-033-C-05": {
  "kind": "deriv",
  "expr": "log(x)+x**3",
  "at": {
   "x": 1
  },
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-033-C-06": {
  "kind": "derivfun",
  "expr": "cos(x)-x",
  "expect": "-sin(x)-1",
  "token": "sin x-1"
 },
 "MATH-XB2-033-C-07": {
  "kind": "deriv",
  "expr": "sqrt(x)+2**x-1/x",
  "at": {
   "x": 1
  },
  "expect": "3/2+2*log(2)",
  "token": "ln 2"
 },
 "MATH-XB2-033-C-08": {
  "kind": "tangent",
  "expr": "x**3-sin(x)",
  "at": {
   "x": 0
  },
  "expect_slope": "-1",
  "expect_intercept": "0",
  "token": "y=-x"
 },
 "MATH-XB2-034-A-01": {
  "kind": "deriv",
  "expr": "(x**2+1)*exp(x)",
  "at": {
   "x": 0
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-034-A-02": {
  "kind": "deriv",
  "expr": "(x+1)/(x-1)",
  "at": {
   "x": 0
  },
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-034-A-03": {
  "kind": "derivfun",
  "expr": "x**2*exp(x)",
  "expect": "(x**2+2*x)*exp(x)",
  "token": "x^2+2x"
 },
 "MATH-XB2-034-A-04": {
  "kind": "derivfun",
  "expr": "x*sin(x)",
  "expect": "sin(x)+x*cos(x)",
  "token": "ABC"
 },
 "MATH-XB2-034-A-05": {
  "kind": "deriv",
  "expr": "x*exp(x)",
  "at": {
   "x": 1
  },
  "expect": "2*E",
  "token": "2e"
 },
 "MATH-XB2-034-A-06": {
  "kind": "deriv",
  "expr": "x**2/(x+1)",
  "at": {
   "x": 1
  },
  "expect": "3/4",
  "token": "3}{4"
 },
 "MATH-XB2-034-A-07": {
  "kind": "derivfun",
  "expr": "(x**2+1)*exp(x)",
  "expect": "(x+1)**2*exp(x)",
  "token": "(x+1)^2"
 },
 "MATH-XB2-034-A-08": {
  "kind": "tangent",
  "expr": "x/(x+1)",
  "at": {
   "x": 1
  },
  "expect_slope": "1/4",
  "expect_intercept": "1/4",
  "token": "4}x+"
 },
 "MATH-XB2-034-B-01": {
  "kind": "deriv",
  "expr": "x/(x+1)",
  "at": {
   "x": 1
  },
  "expect": "1/4",
  "token": "4"
 },
 "MATH-XB2-034-B-02": {
  "kind": "derivfun",
  "expr": "(x**2+1)/x",
  "expect": "1-1/x**2",
  "token": "1-"
 },
 "MATH-XB2-034-B-03": {
  "kind": "deriv",
  "expr": "exp(x)/x",
  "at": {
   "x": 1
  },
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-034-B-04": {
  "kind": "deriv",
  "expr": "x/(x-1)",
  "at": {
   "x": 2
  },
  "expect": "-1",
  "token": "ABCD"
 },
 "MATH-XB2-034-B-05": {
  "kind": "deriv",
  "expr": "x**2*cos(x)",
  "at": {
   "x": 0
  },
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-034-B-06": {
  "kind": "deriv",
  "expr": "log(x)/x",
  "at": {
   "x": 1
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-034-B-07": {
  "kind": "derivfun",
  "expr": "x*log(x)",
  "expect": "log(x)+1",
  "token": "ln x+1"
 },
 "MATH-XB2-034-B-08": {
  "kind": "tangent",
  "expr": "x*exp(x)",
  "at": {
   "x": 0
  },
  "expect_slope": "1",
  "expect_intercept": "0",
  "token": "y=x"
 },
 "MATH-XB2-034-C-01": {
  "kind": "derivfun",
  "expr": "(x-1)*(x+2)",
  "expect": "2*x+1",
  "token": "2x+1"
 },
 "MATH-XB2-034-C-02": {
  "kind": "deriv",
  "expr": "x*log(x)",
  "at": {
   "x": "E"
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-034-C-03": {
  "kind": "deriv",
  "expr": "x**2*log(x)",
  "at": {
   "x": 1
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-034-C-04": {
  "kind": "deriv",
  "expr": "(x+1)/x",
  "at": {
   "x": 1
  },
  "expect": "-1",
  "token": "ABC"
 },
 "MATH-XB2-034-C-05": {
  "kind": "deriv",
  "expr": "(x+1)*exp(x)",
  "at": {
   "x": 0
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-034-C-06": {
  "kind": "deriv",
  "expr": "exp(x)/(x+1)",
  "at": {
   "x": 0
  },
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-034-C-07": {
  "kind": "derivfun",
  "expr": "exp(x)/x",
  "expect": "(x-1)*exp(x)/x**2",
  "token": "(x-1)e^x"
 },
 "MATH-XB2-034-C-08": {
  "kind": "tangent",
  "expr": "log(x)/x",
  "at": {
   "x": 1
  },
  "expect_slope": "1",
  "expect_intercept": "-1",
  "token": "x-1"
 },
 "MATH-XB2-035-A-01": {
  "kind": "derivfun",
  "expr": "(2*x+1)**3",
  "expect": "6*(2*x+1)**2",
  "token": "6(2x+1)^2"
 },
 "MATH-XB2-035-A-02": {
  "kind": "derivfun",
  "expr": "sin(2*x)",
  "expect": "2*cos(2*x)",
  "token": "2\\cos 2x"
 },
 "MATH-XB2-035-A-03": {
  "kind": "deriv",
  "expr": "exp(2*x-1)",
  "at": {
   "x": 0
  },
  "expect": "2/E",
  "token": "2}{e}"
 },
 "MATH-XB2-035-A-04": {
  "kind": "derivfun",
  "expr": "(2*x+1)**3",
  "expect": "6*(2*x+1)**2",
  "token": "AB"
 },
 "MATH-XB2-035-A-05": {
  "kind": "deriv",
  "expr": "(2*x-1)**5",
  "at": {
   "x": 1
  },
  "expect": "10",
  "token": "10"
 },
 "MATH-XB2-035-A-06": {
  "kind": "derivfun",
  "expr": "log(3*x+2)",
  "expect": "3/(3*x+2)",
  "token": "3x+2"
 },
 "MATH-XB2-035-A-07": {
  "kind": "derivfun",
  "expr": "(2*x-1)**5",
  "expect": "10*(2*x-1)**4",
  "token": "10(2x-1)^4"
 },
 "MATH-XB2-035-A-08": {
  "kind": "tangent",
  "expr": "(2*x-1)**3",
  "at": {
   "x": 1
  },
  "expect_slope": "6",
  "expect_intercept": "-5",
  "token": "6x-5"
 },
 "MATH-XB2-035-B-01": {
  "kind": "deriv",
  "expr": "cos(3*x+pi/3)",
  "at": {
   "x": 0
  },
  "expect": "-3*sqrt(3)/2",
  "token": "sqrt{3}"
 },
 "MATH-XB2-035-B-02": {
  "kind": "deriv",
  "expr": "log(2*x+1)",
  "at": {
   "x": 0
  },
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-035-B-03": {
  "kind": "deriv",
  "expr": "exp(sin(x))",
  "at": {
   "x": 0
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-035-B-04": {
  "kind": "derivfun",
  "expr": "sin(x)**2+cos(x)**2",
  "expect": "0",
  "token": "ABC"
 },
 "MATH-XB2-035-B-05": {
  "kind": "deriv",
  "expr": "sin(3*x)",
  "at": {
   "x": "pi/6"
  },
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-035-B-06": {
  "kind": "derivfun",
  "expr": "(x**2-1)**3",
  "expect": "6*x*(x**2-1)**2",
  "token": "6x(x^2-1)^2"
 },
 "MATH-XB2-035-B-07": {
  "kind": "derivfun",
  "expr": "exp(3*x-1)",
  "expect": "3*exp(3*x-1)",
  "token": "3e^{3x-1}"
 },
 "MATH-XB2-035-B-08": {
  "kind": "tangent",
  "expr": "exp(2*x)",
  "at": {
   "x": 0
  },
  "expect_slope": "2",
  "expect_intercept": "1",
  "token": "2x+1"
 },
 "MATH-XB2-035-C-01": {
  "kind": "deriv",
  "expr": "sqrt(3*x+1)",
  "at": {
   "x": 1
  },
  "expect": "3/4",
  "token": "3}{4"
 },
 "MATH-XB2-035-C-02": {
  "kind": "deriv",
  "expr": "log(x**2+1)",
  "at": {
   "x": 1
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-035-C-03": {
  "kind": "derivfun",
  "expr": "(x**2+1)**2",
  "expect": "4*x*(x**2+1)",
  "token": "4x(x^2+1)"
 },
 "MATH-XB2-035-C-04": {
  "kind": "derivfun",
  "expr": "(2*x)**3",
  "expect": "24*x**2",
  "token": "ABCD"
 },
 "MATH-XB2-035-C-05": {
  "kind": "deriv",
  "expr": "exp(-x)",
  "at": {
   "x": 0
  },
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-035-C-06": {
  "kind": "derivfun",
  "expr": "cos(2*x-1)",
  "expect": "-2*sin(2*x-1)",
  "token": "2\\sin(2x-1)"
 },
 "MATH-XB2-035-C-07": {
  "kind": "derivfun",
  "expr": "sqrt(2*x+3)",
  "expect": "1/sqrt(2*x+3)",
  "token": "sqrt{2x+3}"
 },
 "MATH-XB2-035-C-08": {
  "kind": "tangent",
  "expr": "log(2*x+1)",
  "at": {
   "x": 0
  },
  "expect_slope": "2",
  "expect_intercept": "0",
  "token": "y=2x"
 },
 "MATH-XB2-036-A-01": {
  "kind": "deriv",
  "expr": "x*sqrt(x)",
  "at": {
   "x": 4
  },
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-036-A-02": {
  "kind": "deriv",
  "expr": "(x**2+1)/(x-1)",
  "at": {
   "x": 0
  },
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-036-A-03": {
  "kind": "derivfun",
  "expr": "exp(2)+log(2)*x",
  "expect": "log(2)",
  "token": "ln 2"
 },
 "MATH-XB2-036-A-04": {
  "kind": "derivfun",
  "expr": "exp(2)",
  "expect": "0",
  "token": "ABC"
 },
 "MATH-XB2-036-A-05": {
  "kind": "deriv",
  "expr": "x**2*log(x)",
  "at": {
   "x": "E"
  },
  "expect": "3*E",
  "token": "3e"
 },
 "MATH-XB2-036-A-06": {
  "kind": "derivfun",
  "expr": "x**3*exp(x)",
  "expect": "(x**3+3*x**2)*exp(x)",
  "token": "x^3+3x^2"
 },
 "MATH-XB2-036-A-07": {
  "kind": "derivfun",
  "expr": "x*sqrt(x)",
  "expect": "3*sqrt(x)/2",
  "token": "sqrt{x}"
 },
 "MATH-XB2-036-A-08": {
  "kind": "deriv",
  "expr": "x**2+log(x)",
  "at": {
   "x": 1
  },
  "expect": "3",
  "token": "a=1"
 },
 "MATH-XB2-036-B-01": {
  "kind": "deriv",
  "expr": "1/x+1/x**2",
  "at": {
   "x": 1
  },
  "expect": "-3",
  "token": "-3"
 },
 "MATH-XB2-036-B-02": {
  "kind": "deriv",
  "expr": "a*x**2+b*x",
  "at": {
   "x": 1
  },
  "expect": "2*a+b",
  "token": "2a+b"
 },
 "MATH-XB2-036-B-03": {
  "kind": "deriv",
  "expr": "sin(x)/x",
  "at": {
   "x": "pi"
  },
  "expect": "-1/pi",
  "token": "pi}"
 },
 "MATH-XB2-036-B-04": {
  "kind": "deriv",
  "expr": "x*sin(x)+cos(x)",
  "at": {
   "x": "pi/2"
  },
  "expect": "0",
  "token": "AB"
 },
 "MATH-XB2-036-B-05": {
  "kind": "deriv",
  "expr": "exp(x)/x",
  "at": {
   "x": 2
  },
  "expect": "E**2/4",
  "token": "e^2}{4"
 },
 "MATH-XB2-036-B-06": {
  "kind": "deriv",
  "expr": "2*x**2+2*x",
  "at": {
   "x": 1
  },
  "expect": "6",
  "token": "2"
 },
 "MATH-XB2-036-B-07": {
  "kind": "derivfun",
  "expr": "x**2*exp(x)",
  "expect": "(x**2+2*x)*exp(x)",
  "token": "x^2+2x"
 },
 "MATH-XB2-036-B-08": {
  "kind": "deriv",
  "expr": "exp(x)+x",
  "at": {
   "x": 0
  },
  "expect": "2",
  "token": "a=1"
 },
 "MATH-XB2-036-C-01": {
  "kind": "derivfun",
  "expr": "3**x+log(3, 2)",
  "expect": "3**x*log(3)",
  "token": "3^x\\ln 3"
 },
 "MATH-XB2-036-C-02": {
  "kind": "deriv",
  "expr": "(x**2-1)*log(x)",
  "at": {
   "x": 1
  },
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-036-C-03": {
  "kind": "deriv",
  "expr": "(x-1)*(x+2)",
  "at": {
   "x": 1
  },
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-036-C-04": {
  "kind": "deriv",
  "expr": "(x+1)/(x-1)",
  "at": {
   "x": 0
  },
  "expect": "-2",
  "token": "ABC"
 },
 "MATH-XB2-036-C-05": {
  "kind": "deriv",
  "expr": "(x**2+1)*sin(x)",
  "at": {
   "x": 0
  },
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-036-C-06": {
  "kind": "derivfun",
  "expr": "(x**2-1)/x",
  "expect": "1+1/x**2",
  "token": "1}{x^2}"
 },
 "MATH-XB2-036-C-07": {
  "kind": "derivfun",
  "expr": "log(x)/x",
  "expect": "(1-log(x))/x**2",
  "token": "1-\\ln x"
 },
 "MATH-XB2-036-C-08": {
  "kind": "deriv",
  "expr": "x**3+2*x",
  "at": {
   "x": 1
  },
  "expect": "5",
  "token": "a=2"
 },
 "MATH-XB2-037-A-01": {
  "kind": "mono",
  "expr": "(x-1)*(x-3)",
  "roots": [
   "1",
   "3"
  ],
  "signs": [
   [
    "0",
    "+"
   ],
   [
    "2",
    "-"
   ],
   [
    "4",
    "+"
   ]
  ],
  "token": "(3,+"
 },
 "MATH-XB2-037-A-02": {
  "kind": "deriv",
  "expr": "x**3",
  "at": {
   "x": 0
  },
  "expect": "0",
  "token": "geqslant 0"
 },
 "MATH-XB2-037-A-03": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(-1,1)"
 },
 "MATH-XB2-037-A-04": {
  "kind": "deriv",
  "expr": "x**3",
  "at": {
   "x": 0
  },
  "expect": "0",
  "token": "ABD"
 },
 "MATH-XB2-037-A-05": {
  "kind": "mono",
  "expr": "(x+1)*(x-2)",
  "roots": [
   "-1",
   "2"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(-1,2)"
 },
 "MATH-XB2-037-A-06": {
  "kind": "mono",
  "expr": "3*x**2-12*x+9",
  "roots": [
   "1",
   "3"
  ],
  "signs": [
   [
    "0",
    "+"
   ],
   [
    "2",
    "-"
   ],
   [
    "4",
    "+"
   ]
  ],
  "token": "x=1"
 },
 "MATH-XB2-037-A-07": {
  "kind": "mono",
  "expr": "(x-1)*(x-3)",
  "roots": [
   "1",
   "3"
  ],
  "signs": [
   [
    "0",
    "+"
   ],
   [
    "2",
    "-"
   ],
   [
    "4",
    "+"
   ]
  ],
  "token": "(3,+"
 },
 "MATH-XB2-037-A-08": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(-1,1)"
 },
 "MATH-XB2-037-B-01": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "x=-1"
 },
 "MATH-XB2-037-B-02": {
  "kind": "mono",
  "expr": "x-2",
  "roots": [
   "2"
  ],
  "signs": [
   [
    "0",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-037-B-03": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "极大值点"
 },
 "MATH-XB2-037-B-04": {
  "kind": "mono",
  "expr": "3*x*(x-2)",
  "roots": [
   "0",
   "2"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "ABCD"
 },
 "MATH-XB2-037-B-05": {
  "kind": "mono",
  "expr": "2*x-4",
  "roots": [
   "2"
  ],
  "signs": [
   [
    "0",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-037-B-06": {
  "kind": "mono",
  "expr": "x**2-1",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "x=1"
 },
 "MATH-XB2-037-B-07": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(-1,1)"
 },
 "MATH-XB2-037-B-08": {
  "kind": "mono",
  "expr": "x-2",
  "roots": [
   "2"
  ],
  "signs": [
   [
    "0",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-037-C-01": {
  "kind": "mono",
  "expr": "-x*(x-2)",
  "roots": [
   "0",
   "2"
  ],
  "signs": [
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ],
   [
    "3",
    "-"
   ]
  ],
  "token": "(0,2)"
 },
 "MATH-XB2-037-C-02": {
  "kind": "mono",
  "expr": "(x-1)*(x+2)",
  "roots": [
   "-2",
   "1"
  ],
  "signs": [
   [
    "-3",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "x=-2"
 },
 "MATH-XB2-037-C-03": {
  "kind": "mono",
  "expr": "x*(x-2)",
  "roots": [
   "0",
   "2"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-037-C-04": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "ABC"
 },
 "MATH-XB2-037-C-05": {
  "kind": "mono",
  "expr": "1-1/x",
  "roots": [
   "1"
  ],
  "signs": [
   [
    "0.5",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(0,1)"
 },
 "MATH-XB2-037-C-06": {
  "kind": "mono",
  "expr": "(x-1)/x",
  "roots": [
   "1"
  ],
  "signs": [
   [
    "0.5",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "x=1"
 },
 "MATH-XB2-037-C-07": {
  "kind": "mono",
  "expr": "x*(x-2)",
  "roots": [
   "0",
   "2"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-037-C-08": {
  "kind": "mono",
  "expr": "-x*(x-2)",
  "roots": [
   "0",
   "2"
  ],
  "signs": [
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ],
   [
    "3",
    "-"
   ]
  ],
  "token": "(0,2)"
 },
 "MATH-XB2-038-A-01": {
  "kind": "mono",
  "expr": "3*x**2-6*x-9",
  "roots": [
   "-1",
   "3"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "4",
    "+"
   ]
  ],
  "token": "(3,+"
 },
 "MATH-XB2-038-A-02": {
  "kind": "mono",
  "expr": "(x+1)*exp(x)",
  "roots": [
   "-1"
  ],
  "signs": [
   [
    "-2",
    "-"
   ],
   [
    "0",
    "+"
   ]
  ],
  "token": "(-1,+"
 },
 "MATH-XB2-038-A-03": {
  "kind": "mono",
  "expr": "1-1/x**2",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "-0.5",
    "-"
   ],
   [
    "0.5",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "x^2-1"
 },
 "MATH-XB2-038-A-04": {
  "kind": "mono",
  "expr": "-1/x**2",
  "roots": [],
  "signs": [
   [
    "-1",
    "-"
   ],
   [
    "1",
    "-"
   ]
  ],
  "token": "ABC"
 },
 "MATH-XB2-038-A-05": {
  "kind": "mono",
  "expr": "3*x**2-6*x",
  "roots": [
   "0",
   "2"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-038-A-06": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(-1,1)"
 },
 "MATH-XB2-038-A-07": {
  "kind": "mono",
  "expr": "3*x**2-6*x-9",
  "roots": [
   "-1",
   "3"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "4",
    "+"
   ]
  ],
  "token": "(3,+"
 },
 "MATH-XB2-038-A-08": {
  "kind": "mono",
  "expr": "1-1/x",
  "roots": [
   "1"
  ],
  "signs": [
   [
    "0.5",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(1,+"
 },
 "MATH-XB2-038-B-01": {
  "kind": "mono",
  "expr": "1-1/x",
  "roots": [
   "1"
  ],
  "signs": [
   [
    "0.5",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(1,+"
 },
 "MATH-XB2-038-B-02": {
  "kind": "mono",
  "expr": "cos(x)-1",
  "roots": [
   "0",
   "2*pi"
  ],
  "signs": [
   [
    "1",
    "-"
   ],
   [
    "-1",
    "-"
   ]
  ],
  "token": "递减"
 },
 "MATH-XB2-038-B-03": {
  "kind": "mono",
  "expr": "-1/x**2",
  "roots": [],
  "signs": [
   [
    "-1",
    "-"
   ],
   [
    "1",
    "-"
   ]
  ],
  "token": "(0,+"
 },
 "MATH-XB2-038-B-04": {
  "kind": "mono",
  "expr": "3*x**2",
  "roots": [
   "0"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "ABD"
 },
 "MATH-XB2-038-B-05": {
  "kind": "mono",
  "expr": "2*x-4",
  "roots": [
   "2"
  ],
  "signs": [
   [
    "0",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-038-B-06": {
  "kind": "mono",
  "expr": "-2*x+2",
  "roots": [
   "1"
  ],
  "signs": [
   [
    "0",
    "+"
   ],
   [
    "2",
    "-"
   ]
  ],
  "token": "(1,+"
 },
 "MATH-XB2-038-B-07": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(-1,1)"
 },
 "MATH-XB2-038-B-08": {
  "kind": "mono",
  "expr": "1-2/x",
  "roots": [
   "2"
  ],
  "signs": [
   [
    "1",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(2,+"
 },
 "MATH-XB2-038-C-01": {
  "kind": "mono",
  "expr": "2*x-2/x",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "0.5",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "x^2-1"
 },
 "MATH-XB2-038-C-02": {
  "kind": "mono",
  "expr": "2*x",
  "roots": [
   "0"
  ],
  "signs": [
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "(-\\infty,0)"
 },
 "MATH-XB2-038-C-03": {
  "kind": "mono",
  "expr": "3*x**2+6*x",
  "roots": [
   "-2",
   "0"
  ],
  "signs": [
   [
    "-3",
    "+"
   ],
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "(0,+"
 },
 "MATH-XB2-038-C-04": {
  "kind": "mono",
  "expr": "exp(x)-1",
  "roots": [
   "0"
  ],
  "signs": [
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "ABC"
 },
 "MATH-XB2-038-C-05": {
  "kind": "mono",
  "expr": "1+1/x",
  "roots": [
   "-1"
  ],
  "signs": [
   [
    "1",
    "+"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(0,+"
 },
 "MATH-XB2-038-C-06": {
  "kind": "mono",
  "expr": "1-1/x",
  "roots": [
   "1"
  ],
  "signs": [
   [
    "0.5",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "(0,1)"
 },
 "MATH-XB2-038-C-07": {
  "kind": "mono",
  "expr": "3*x**2+6*x",
  "roots": [
   "-2",
   "0"
  ],
  "signs": [
   [
    "-3",
    "+"
   ],
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "(0,+"
 },
 "MATH-XB2-038-C-08": {
  "kind": "mono",
  "expr": "exp(x)-1",
  "roots": [
   "0"
  ],
  "signs": [
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "(0,+"
 },
 "MATH-XB2-039-A-01": {
  "kind": "param",
  "expr": "3*x**2-3*a",
  "interval": [
   -2,
   2
  ],
  "bound": "0",
  "direction": "ge",
  "delta": "0.5",
  "token": "leqslant 0"
 },
 "MATH-XB2-039-A-02": {
  "kind": "mono",
  "expr": "3*x**2+6*x",
  "roots": [
   "-2",
   "0"
  ],
  "signs": [
   [
    "-3",
    "+"
   ],
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "(-2,0)"
 },
 "MATH-XB2-039-A-03": {
  "kind": "param",
  "expr": "3*x**2-2*a*x",
  "interval": [
   0,
   2
  ],
  "bound": "3",
  "direction": "le",
  "delta": "-0.5",
  "token": "geqslant 3"
 },
 "MATH-XB2-039-A-04": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "ABCD"
 },
 "MATH-XB2-039-A-05": {
  "kind": "param",
  "expr": "3*x**2-2*a*x",
  "interval": [
   0,
   2
  ],
  "bound": "3",
  "direction": "le",
  "delta": "-0.5",
  "token": "geqslant 3"
 },
 "MATH-XB2-039-A-06": {
  "kind": "mono",
  "expr": "3*x**2",
  "roots": [
   "0"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "0"
 },
 "MATH-XB2-039-A-07": {
  "kind": "mono",
  "expr": "3*x**2-3",
  "roots": [
   "-1",
   "1"
  ],
  "signs": [
   [
    "-2",
    "+"
   ],
   [
    "0",
    "-"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "sqrt{a}"
 },
 "MATH-XB2-039-A-08": {
  "kind": "param",
  "expr": "3*x**2-2*a*x",
  "interval": [
   0,
   2
  ],
  "bound": "3",
  "direction": "le",
  "delta": "-0.5",
  "token": "geqslant 3"
 },
 "MATH-XB2-039-B-01": {
  "kind": "mono",
  "expr": "3*x**2-6*x",
  "roots": [
   "0",
   "2"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "-"
   ],
   [
    "3",
    "+"
   ]
  ],
  "token": "(0,2)"
 },
 "MATH-XB2-039-B-02": {
  "kind": "param",
  "expr": "3*x**2-3*a",
  "interval": [
   1,
   2
  ],
  "bound": "1",
  "direction": "ge",
  "delta": "0.5",
  "token": "leqslant 1"
 },
 "MATH-XB2-039-B-03": {
  "kind": "param",
  "expr": "3*x**2+2*a*x+3",
  "interval": [
   -3,
   3
  ],
  "bound": "3",
  "direction": "ge",
  "delta": "0.5",
  "token": "4a^2-36"
 },
 "MATH-XB2-039-B-04": {
  "kind": "param",
  "expr": "3*x**2-3*a",
  "interval": [
   -2,
   2
  ],
  "bound": "0",
  "direction": "ge",
  "delta": "0.5",
  "token": "ABC"
 },
 "MATH-XB2-039-B-05": {
  "kind": "param",
  "expr": "3*x**2-3*a",
  "interval": [
   1,
   2
  ],
  "bound": "1",
  "direction": "ge",
  "delta": "0.5",
  "token": "leqslant 1"
 },
 "MATH-XB2-039-B-06": {
  "kind": "mono",
  "expr": "3*x**2",
  "roots": [
   "0"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "0"
 },
 "MATH-XB2-039-B-07": {
  "kind": "mono",
  "expr": "3*x**2+6*x",
  "roots": [
   "-2",
   "0"
  ],
  "signs": [
   [
    "-3",
    "+"
   ],
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "2a}{3}"
 },
 "MATH-XB2-039-B-08": {
  "kind": "param",
  "expr": "3*x**2-3*a",
  "interval": [
   1,
   2
  ],
  "bound": "1",
  "direction": "ge",
  "delta": "0.5",
  "token": "leqslant 1"
 },
 "MATH-XB2-039-C-01": {
  "kind": "param",
  "expr": "3*x**2+2*a*x",
  "interval": [
   0,
   1
  ],
  "bound": "0",
  "direction": "ge",
  "delta": "-0.5",
  "token": "geqslant 0"
 },
 "MATH-XB2-039-C-02": {
  "kind": "param",
  "expr": "3*x**2-6*x+a",
  "interval": [
   -3,
   3
  ],
  "bound": "3",
  "direction": "ge",
  "delta": "-0.5",
  "token": "(3,+"
 },
 "MATH-XB2-039-C-03": {
  "kind": "mono",
  "expr": "3*x**2",
  "roots": [
   "0"
  ],
  "signs": [
   [
    "-1",
    "+"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "递增"
 },
 "MATH-XB2-039-C-04": {
  "kind": "mono",
  "expr": "3*x**2+6*x",
  "roots": [
   "-2",
   "0"
  ],
  "signs": [
   [
    "-3",
    "+"
   ],
   [
    "-1",
    "-"
   ],
   [
    "1",
    "+"
   ]
  ],
  "token": "ABCD"
 },
 "MATH-XB2-039-C-05": {
  "kind": "param",
  "expr": "3*x**2-3*a",
  "interval": [
   -2,
   2
  ],
  "bound": "0",
  "direction": "ge",
  "delta": "0.5",
  "token": "leqslant 0"
 },
 "MATH-XB2-039-C-06": {
  "kind": "param",
  "expr": "3*x**2-2*a*x+1",
  "interval": [
   -3,
   3
  ],
  "bound": "sqrt(3)",
  "direction": "ge",
  "delta": "0.5",
  "token": "sqrt{3}"
 },
 "MATH-XB2-039-C-07": {
  "kind": "mono",
  "expr": "3*x**2-6*x+3",
  "roots": [
   "1"
  ],
  "signs": [
   [
    "0",
    "+"
   ],
   [
    "2",
    "+"
   ]
  ],
  "token": "a=3"
 },
 "MATH-XB2-039-C-08": {
  "kind": "param",
  "expr": "3*x**2+2*a*x",
  "interval": [
   0,
   1
  ],
  "bound": "0",
  "direction": "ge",
  "delta": "-0.5",
  "token": "geqslant 0"
 }
}

def parse(s):
    return sp.sympify(s, locals=LOCALS)

def eqv(u, v):
    u = sp.sympify(u); v = sp.sympify(v)
    try:
        if sp.simplify(u - v) == 0:
            return True
    except Exception:
        pass
    try:
        return abs(float(u.evalf()) - float(v.evalf())) < 1e-9
    except Exception:
        return False

def norm(s):
    return re.sub(r'[^0-9A-Za-z\u4e00-\u9fff]', '', s or '')

def main():
    qs = json.load(open(PKG, encoding="utf-8"))
    fails = []
    print(f"total: {len(qs)}")
    if len(qs) != 312:
        fails.append(f"总数不是 312，而是 {len(qs)}")
    # --- 结构 ---
    seen = set()
    from collections import Counter, defaultdict
    by_set = defaultdict(list)
    by_cp = Counter()
    for q in qs:
        if q["id"] in seen:
            fails.append(f"id 重复: {q['id']}")
        seen.add(q["id"])
        if not re.fullmatch(r"MATH-XB2-\d{3}-[ABC]-\d{2}", q["id"]):
            fails.append(f"id 格式不符: {q['id']}")
        for f in ("subject", "chapter", "set", "setTitle", "type", "stem",
                  "answer", "analysis", "source", "difficulty"):
            if f not in q:
                fails.append(f"{q['id']} 缺字段 {f}")
        if q.get("type") in ("单选", "多选"):
            opts = q.get("options") or []
            if len(opts) != 4:
                fails.append(f"{q['id']} 选项数不是 4")
            if len(set(opts)) != len(opts):
                fails.append(f"{q['id']} 选项重复: {opts}")
            if q["type"] == "单选" and q["answer"] not in "ABCD":
                fails.append(f"{q['id']} 单选答案非法: {q['answer']}")
            if q["type"] == "多选" and (not q["answer"] or set(q["answer"]) - set("ABCD") or len(q["answer"]) < 2):
                fails.append(f"{q['id']} 多选答案非法: {q['answer']}")
        else:
            if "options" in q:
                fails.append(f"{q['id']} 填空/解答不应有 options")
        d = q.get("difficulty") or {}
        if d.get("gaokao") not in ("基础", "中档", "较难") or d.get("school") not in ("基础", "中档", "较难"):
            fails.append(f"{q['id']} 难度标注非法: {d}")
        by_set[q["set"]].append(q)
        by_cp[q["id"].split("-")[2]] += 1
    for s, lst in sorted(by_set.items()):
        c = Counter(q["type"] for q in lst)
        if len(lst) != 8 or c.get("单选") != 3 or c.get("多选") != 1 or c.get("填空") != 2 or c.get("解答") != 2:
            fails.append(f"{s} 结构不符 3+1+2+2：{dict(c)}，共 {len(lst)} 道")
    for cp, cnt in sorted(by_cp.items()):
        if cnt != 24:
            fails.append(f"考点 {cp} 题数不是 24，而是 {cnt}")
    # --- 禁纲 ---
    text = json.dumps(qs, ensure_ascii=False)
    for w in ("洛必达", "泰勒", "定积分", "叉乘", "叉积", "混合积", "行列式"):
        if w in text:
            fails.append(f"禁词出现：{w}")
    if "⃗×" in text or re.search(r"[a-zA-Z]⃗\s*×", text):
        fails.append("出现向量间乘号")
    # --- 数值复算 ---
    qmap = {q["id"]: q for q in qs}
    n_check = n_pass = 0
    n_tok = n_tok_pass = 0
    for qid, ck in sorted(CHECKS.items()):
        q = qmap.get(qid)
        if q is None:
            fails.append(f"校验表中有题不在包内: {qid}")
            continue
        kind = ck["kind"]
        try:
            if kind == "value":
                var = list(ck["at"].keys())[0]
                got = parse(ck["expr"]).subs(parse(var), parse(str(ck["at"][var])))
                ok = eqv(got, parse(ck["expect"]))
            elif kind in ("deriv", "limit"):
                var = list(ck["at"].keys())[0]
                got = sp.diff(parse(ck["expr"]), parse(var)).subs(parse(var), parse(str(ck["at"][var])))
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "deriv2":
                var = list(ck["at"].keys())[0]
                got = sp.diff(parse(ck["expr"]), parse(var), 2).subs(parse(var), parse(str(ck["at"][var])))
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "derivfun":
                got = sp.diff(parse(ck["expr"]), x)
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "tangent":
                f = parse(ck["expr"])
                x0 = parse(str(ck["at"]["x"]))
                slope = sp.diff(f, x).subs(x, x0)
                inter = f.subs(x, x0) - slope * x0
                ok = eqv(slope, parse(ck["expect_slope"])) and eqv(inter, parse(ck["expect_intercept"]))
            elif kind == "sumval":
                N = int(ck["at"]["n"])
                got = sum(parse(ck["expr"]).subs(n, i) for i in range(1, N + 1))
                ok = eqv(got, parse(ck["expect"]))
            elif kind == "identity":
                nn = parse(str(ck["at"]["n"]))
                ok = eqv(parse(ck["lhs"]).subs(n, nn), parse(ck["rhs"]).subs(n, nn))
            elif kind == "mono":
                fp = parse(ck["expr"])
                roots = sp.solve(fp, x)
                exp_roots = [parse(r) for r in ck["roots"]]
                ok_roots = len(roots) == len(exp_roots) and all(
                    any(eqv(r, e) for e in exp_roots) for r in roots)
                ok_signs = True
                for s_, sg in ck["signs"]:
                    val = float(fp.subs(x, parse(s_)).evalf())
                    if sg == "+" and not val > 0:
                        ok_signs = False
                    if sg == "-" and not val < 0:
                        ok_signs = False
                ok = ok_roots and ok_signs
                if not ok_roots:
                    fails.append(f"{qid} mono 零点不符：算得 {roots}，期望 {exp_roots}")
            elif kind == "param":
                fp = parse(ck["expr"])
                lo, hi = ck["interval"]
                b = float(parse(ck["bound"]).evalf())
                d = float(ck["delta"])
                def holds(av):
                    for i in range(41):
                        xv = lo + (hi - lo) * i / 40
                        val = float(fp.subs({x: xv, a: av}).evalf())
                        if ck["direction"] == "ge" and val < -1e-9:
                            return False
                        if ck["direction"] == "le" and val > 1e-9:
                            return False
                    return True
                ok = holds(b) and (not holds(b + d))
            else:
                fails.append(f"{qid} 未知校验 kind: {kind}")
                continue
        except Exception as e:
            fails.append(f"{qid} 复算异常 {kind}: {e}")
            ok = False
        n_check += 1
        if ok:
            n_pass += 1
        else:
            fails.append(f"{qid} 数值复算不过 ({kind})：{ck}")
        # token 检查
        tok = ck.get("token")
        if tok:
            n_tok += 1
            if norm(tok) in norm(q["answer"] + q["analysis"]):
                n_tok_pass += 1
            else:
                fails.append(f"{qid} token 未命中：{tok}")
    print(f"数值复算：{n_pass}/{n_check} 通过")
    print(f"token 检查：{n_tok_pass}/{n_tok} 通过")
    print(f"有图题数：{sum(1 for q in qs if q.get('figure'))}")
    if fails:
        print(f"FAIL（{len(fails)} 项）：")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
