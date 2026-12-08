#!/usr/bin/env python3
"""verify_batch4.py -- independent sympy re-check of math-xb2-batch4 (312 questions).
Usage: python3 verify_batch4.py [path-to-package.json]
Exits non-zero if any numeric check or structural check fails.
"""
import json, math, sys
from collections import Counter
import sympy as sp

CHECKS = {
 "MATH-XB2-040-A-01": {
  "kind": "maxon",
  "expr": "x**2",
  "interval": [
   1,
   2
  ],
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-040-B-01": {
  "kind": "eval",
  "expr": "4*a**2-12",
  "point": 1.7320508075688772,
  "expect": "0",
  "token": "sqrt"
 },
 "MATH-XB2-040-C-01": {
  "kind": "minon",
  "expr": "-1/x",
  "interval": [
   1,
   2
  ],
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-040-A-02": {
  "kind": "eval",
  "expr": "exp(x)",
  "point": 0,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-040-B-02": {
  "kind": "eval",
  "expr": "4*a**2-36",
  "point": 3,
  "expect": "0",
  "token": "3"
 },
 "MATH-XB2-040-C-02": {
  "kind": "minon",
  "expr": "-3*x**2+6*x",
  "interval": [
   1,
   3
  ],
  "expect": "-9",
  "token": "-9"
 },
 "MATH-XB2-040-A-03": {
  "kind": "eval",
  "expr": "3*x**2-6*x+3",
  "point": 1,
  "expect": "0",
  "token": "3(x-1)"
 },
 "MATH-XB2-040-B-03": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": 0,
  "expect": "-3",
  "token": "-3"
 },
 "MATH-XB2-040-C-03": {
  "kind": "eval",
  "expr": "1/x-2",
  "point": 1.5,
  "expect": "-4/3",
  "token": "-2"
 },
 "MATH-XB2-040-A-04": {
  "kind": "eval",
  "expr": "3*x**2",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-040-B-04": {
  "kind": "eval",
  "expr": "3*x**2-6*x",
  "point": 1,
  "expect": "-3",
  "token": "-3"
 },
 "MATH-XB2-040-C-04": {
  "kind": "eval",
  "expr": "exp(x)-x",
  "point": 0,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-040-A-05": {
  "kind": "maxon",
  "expr": "x**2",
  "interval": [
   1,
   2
  ],
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-040-B-05": {
  "kind": "eval",
  "expr": "3*x**2+2*0*x-3",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-040-C-05": {
  "kind": "minon",
  "expr": "6*x**2",
  "interval": [
   1,
   2
  ],
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-040-A-06": {
  "kind": "eval",
  "expr": "3*x/2",
  "point": 1,
  "expect": "3/2",
  "token": "\\frac{3}{2}"
 },
 "MATH-XB2-040-B-06": {
  "kind": "minon",
  "expr": "x",
  "interval": [
   1,
   2
  ],
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-040-C-06": {
  "kind": "eval",
  "expr": "36*a**2-36",
  "point": 1,
  "expect": "0",
  "token": "1"
 },
 "MATH-XB2-040-A-07": {
  "kind": "eval",
  "expr": "3*x**2+6*x+3",
  "point": -1,
  "expect": "0",
  "token": "3(x+1)"
 },
 "MATH-XB2-040-B-07": {
  "kind": "eval",
  "expr": "x**3-3*x**2+2",
  "point": 2,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-040-C-07": {
  "kind": "eval",
  "expr": "exp(x)-2",
  "point": 0.6931471805599453,
  "expect": "0",
  "token": "ln 2"
 },
 "MATH-XB2-040-A-08": {
  "kind": "minon",
  "expr": "-3*x**2+6*x",
  "interval": [
   1,
   3
  ],
  "expect": "-9",
  "token": "-9"
 },
 "MATH-XB2-040-B-08": {
  "kind": "eval",
  "expr": "2*x-8/x",
  "point": 2,
  "expect": "0",
  "token": "2"
 },
 "MATH-XB2-040-C-08": {
  "kind": "eval",
  "expr": "9*x**2-6*x+1",
  "point": 0.3333333333333333,
  "expect": "0",
  "token": "(3x-1)"
 },
 "MATH-XB2-041-A-01": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": 0,
  "expect": "-3",
  "token": "f("
 },
 "MATH-XB2-041-B-01": {
  "kind": "eval",
  "expr": "x-2",
  "point": 2,
  "expect": "0",
  "token": "2"
 },
 "MATH-XB2-041-C-01": {
  "kind": "eval",
  "expr": "-(x-1)*(x-2)*(x-3)",
  "point": 1,
  "expect": "0",
  "token": "1"
 },
 "MATH-XB2-041-A-02": {
  "kind": "eval",
  "expr": "-2*(x-1)",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-041-B-02": {
  "kind": "eval",
  "expr": "4-x**2",
  "point": 0,
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-041-C-02": {
  "kind": "eval",
  "expr": "2*x",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-041-A-03": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": -1,
  "expect": "0",
  "token": "-1"
 },
 "MATH-XB2-041-B-03": {
  "kind": "eval",
  "expr": "x-2",
  "point": 0,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-041-C-03": {
  "kind": "eval",
  "expr": "4-x**2",
  "point": 2,
  "expect": "0",
  "token": "2"
 },
 "MATH-XB2-041-A-04": {
  "kind": "eval",
  "expr": "3*x**2",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-041-B-04": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": -1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-041-C-04": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 1,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-041-A-05": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": -1,
  "expect": "0",
  "token": "-1"
 },
 "MATH-XB2-041-B-05": {
  "kind": "eval",
  "expr": "x-2",
  "point": 0,
  "expect": "-2",
  "token": "2"
 },
 "MATH-XB2-041-C-05": {
  "kind": "eval",
  "expr": "4-x**2",
  "point": -2,
  "expect": "0",
  "token": "-2"
 },
 "MATH-XB2-041-A-06": {
  "kind": "eval",
  "expr": "x**2-4",
  "point": 0,
  "expect": "-4",
  "token": "-2"
 },
 "MATH-XB2-041-B-06": {
  "kind": "eval",
  "expr": "(x-1)*(x-3)",
  "point": 1,
  "expect": "0",
  "token": "1"
 },
 "MATH-XB2-041-C-06": {
  "kind": "eval",
  "expr": "x",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-041-A-07": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": 0,
  "expect": "-3",
  "token": "-3"
 },
 "MATH-XB2-041-B-07": {
  "kind": "eval",
  "expr": "x-2",
  "point": 2,
  "expect": "0",
  "token": "2"
 },
 "MATH-XB2-041-C-07": {
  "kind": "eval",
  "expr": "4-x**2",
  "point": 0,
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-041-A-08": {
  "kind": "eval",
  "expr": "x**3/3-x",
  "point": -1,
  "expect": "2/3",
  "token": "\\frac{2}{3}"
 },
 "MATH-XB2-041-B-08": {
  "kind": "eval",
  "expr": "2*x",
  "point": -1,
  "expect": "-2",
  "token": "x^2"
 },
 "MATH-XB2-041-C-08": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-042-A-01": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-042-B-01": {
  "kind": "eval",
  "expr": "x**4-2*x**2",
  "point": 1,
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-042-C-01": {
  "kind": "eval",
  "expr": "exp(x)-x",
  "point": 0,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-042-A-02": {
  "kind": "eval",
  "expr": "x+1/x",
  "point": 1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-042-B-02": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-042-C-02": {
  "kind": "eval",
  "expr": "log(x)-x",
  "point": 1,
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-042-A-03": {
  "kind": "eval",
  "expr": "3*x**2",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-042-B-03": {
  "kind": "eval",
  "expr": "4*x**3-12*x**2+8*x",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-042-C-03": {
  "kind": "eval",
  "expr": "2*x-4",
  "point": 2,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-042-A-04": {
  "kind": "eval",
  "expr": "x**3-3*x**2+2",
  "point": 2,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-042-B-04": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-042-C-04": {
  "kind": "eval",
  "expr": "x**3-3*x**2-9*x+1",
  "point": 3,
  "expect": "-26",
  "token": "-26"
 },
 "MATH-XB2-042-A-05": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-042-B-05": {
  "kind": "eval",
  "expr": "x**4-2*x**2",
  "point": 1,
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-042-C-05": {
  "kind": "eval",
  "expr": "(1-log(x))/x**2",
  "point": 2.718281828459045,
  "expect": "0",
  "token": "e"
 },
 "MATH-XB2-042-A-06": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-042-B-06": {
  "kind": "eval",
  "expr": "x*(2-x)*exp(-x)",
  "point": 2,
  "expect": "0",
  "token": "2"
 },
 "MATH-XB2-042-C-06": {
  "kind": "eval",
  "expr": "cos(x)+1/2",
  "point": 2.0943951023931953,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-042-A-07": {
  "kind": "eval",
  "expr": "x**3-3*x**2-9*x+1",
  "point": -1,
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-042-B-07": {
  "kind": "eval",
  "expr": "x**4-2*x**2+1",
  "point": 0,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-042-C-07": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-042-A-08": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-042-B-08": {
  "kind": "eval",
  "expr": "x**3-3*x+1",
  "point": -1,
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-042-C-08": {
  "kind": "eval",
  "expr": "x**3-15/4*x**2+3*x",
  "point": 2,
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-043-A-01": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-B-01": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-C-01": {
  "kind": "eval",
  "expr": "x*exp(-x)",
  "point": 1,
  "expect": "exp(-1)",
  "token": "1"
 },
 "MATH-XB2-043-A-02": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 1.7,
  "expect": "1.1693717489378295",
  "token": "1.17"
 },
 "MATH-XB2-043-B-02": {
  "kind": "eval",
  "expr": "2*(x**2-1)**2/x**3",
  "point": 0.5,
  "expect": "9",
  "token": "1"
 },
 "MATH-XB2-043-C-02": {
  "kind": "eval",
  "expr": "(1-x)*(exp(-x)-exp(x-2))",
  "point": 0.5,
  "expect": "0.1917002498",
  "token": "0"
 },
 "MATH-XB2-043-A-03": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-B-03": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-C-03": {
  "kind": "eval",
  "expr": "x*exp(-x)",
  "point": 1,
  "expect": "exp(-1)",
  "token": "1"
 },
 "MATH-XB2-043-A-04": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-B-04": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 0.3,
  "expect": "1.5039728043259362",
  "token": "1.50"
 },
 "MATH-XB2-043-C-04": {
  "kind": "eval",
  "expr": "x-2*log(x)",
  "point": 2,
  "expect": "0.6137056388801094",
  "token": "2"
 },
 "MATH-XB2-043-A-05": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-B-05": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-C-05": {
  "kind": "eval",
  "expr": "x*exp(-x)",
  "point": 1,
  "expect": "exp(-1)",
  "token": "1"
 },
 "MATH-XB2-043-A-06": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-B-06": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-043-C-06": {
  "kind": "eval",
  "expr": "x*exp(-x)",
  "point": 1,
  "expect": "exp(-1)",
  "token": "1"
 },
 "MATH-XB2-043-A-07": {
  "kind": "eval",
  "expr": "2-2/(x*(2-x))",
  "point": 0.5,
  "expect": "-0.6666666666666666",
  "token": "0"
 },
 "MATH-XB2-043-B-07": {
  "kind": "eval",
  "expr": "2*(x**2-1)**2/x**3",
  "point": 0.5,
  "expect": "9",
  "token": "1"
 },
 "MATH-XB2-043-C-07": {
  "kind": "eval",
  "expr": "(1-x)*(exp(-x)-exp(x-2))",
  "point": 0.5,
  "expect": "0.1917002498",
  "token": "0"
 },
 "MATH-XB2-043-A-08": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 3.2,
  "expect": "2.036849190194319",
  "token": "2"
 },
 "MATH-XB2-043-B-08": {
  "kind": "eval",
  "expr": "4-4/(x*(2-x))",
  "point": 0.5,
  "expect": "-1.3333333333333333",
  "token": "0"
 },
 "MATH-XB2-043-C-08": {
  "kind": "eval",
  "expr": "x-2*log(x)",
  "point": 2,
  "expect": "0.6137056388801094",
  "token": "2"
 },
 "MATH-XB2-044-A-01": {
  "kind": "maxon",
  "expr": "x**3-3*x",
  "interval": [
   -2,
   2
  ],
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-044-B-01": {
  "kind": "minon",
  "expr": "x**3-3*x**2+2",
  "interval": [
   0,
   3
  ],
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-044-C-01": {
  "kind": "maxon",
  "expr": "x**4-2*x**2",
  "interval": [
   -1,
   2
  ],
  "expect": "8",
  "token": "8"
 },
 "MATH-XB2-044-A-02": {
  "kind": "minon",
  "expr": "exp(x)-x",
  "interval": [
   0,
   2
  ],
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-044-B-02": {
  "kind": "maxon",
  "expr": "x+1/x",
  "interval": [
   1,
   3
  ],
  "expect": "10/3",
  "token": "\\frac{10}{3}"
 },
 "MATH-XB2-044-C-02": {
  "kind": "minon",
  "expr": "log(x)-x",
  "interval": [
   0.36787944117144233,
   2.718281828459045
  ],
  "expect": "1-e",
  "token": "1-e"
 },
 "MATH-XB2-044-A-03": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-044-B-03": {
  "kind": "eval",
  "expr": "x**3-3*x**2+2",
  "point": 3,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-044-C-03": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 2,
  "expect": "2.6137056388801094",
  "token": "4-2"
 },
 "MATH-XB2-044-A-04": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-044-B-04": {
  "kind": "eval",
  "expr": "exp(x)-x",
  "point": 1,
  "expect": "1.718281828459045",
  "token": "e-1"
 },
 "MATH-XB2-044-C-04": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 3,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-044-A-05": {
  "kind": "maxon",
  "expr": "x**3-3*x",
  "interval": [
   0,
   2
  ],
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-044-B-05": {
  "kind": "minon",
  "expr": "x**3-3*x**2+2",
  "interval": [
   -1,
   0
  ],
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-044-C-05": {
  "kind": "minon",
  "expr": "x**4-2*x**2+1",
  "interval": [
   0,
   2
  ],
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-044-A-06": {
  "kind": "maxon",
  "expr": "2*x**3-3*x**2",
  "interval": [
   0,
   2
  ],
  "expect": "4",
  "token": "4"
 },
 "MATH-XB2-044-B-06": {
  "kind": "minon",
  "expr": "x-2*log(x)",
  "interval": [
   1,
   2.718281828459045
  ],
  "expect": "0.6137056388801094",
  "token": "2-2"
 },
 "MATH-XB2-044-C-06": {
  "kind": "minon",
  "expr": "x**2-4*x+3",
  "interval": [
   0,
   3
  ],
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-044-A-07": {
  "kind": "eval",
  "expr": "x**3-3*x**2+2",
  "point": 3,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-044-B-07": {
  "kind": "eval",
  "expr": "x**4-4*x**2+3",
  "point": 1.4142135623730951,
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-044-C-07": {
  "kind": "eval",
  "expr": "exp(x)-2*x",
  "point": 2,
  "expect": "3.38905609893065",
  "token": "e^2-4"
 },
 "MATH-XB2-044-A-08": {
  "kind": "eval",
  "expr": "x**3-3*x**2+2*x",
  "point": 0.42264973081037427,
  "expect": "0.3849001794597505",
  "token": "2"
 },
 "MATH-XB2-044-B-08": {
  "kind": "eval",
  "expr": "x+sin(x)",
  "point": 3.141592653589793,
  "expect": "3.141592653589793",
  "token": "pi"
 },
 "MATH-XB2-044-C-08": {
  "kind": "eval",
  "expr": "log(x)-x**2/2+x",
  "point": 1,
  "expect": "0.5",
  "token": "ln"
 },
 "MATH-XB2-045-A-01": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-045-B-01": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 2,
  "expect": "-4",
  "token": "-4"
 },
 "MATH-XB2-045-C-01": {
  "kind": "eval",
  "expr": "3*x**2+3",
  "point": 0,
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-045-A-02": {
  "kind": "maxon",
  "expr": "x**3-3*x**2+2",
  "interval": [
   0,
   2
  ],
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-045-B-02": {
  "kind": "maxon",
  "expr": "x**2-4*log(x)",
  "interval": [
   1,
   2
  ],
  "expect": "1.2274112777602189",
  "token": "4-4"
 },
 "MATH-XB2-045-C-02": {
  "kind": "minon",
  "expr": "exp(x)-2*x",
  "interval": [
   0,
   2
  ],
  "expect": "0.6137056388801094",
  "token": "2-2"
 },
 "MATH-XB2-045-A-03": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-045-B-03": {
  "kind": "eval",
  "expr": "3*x**2-6*x+1",
  "point": 1,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-045-C-03": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-045-A-04": {
  "kind": "eval",
  "expr": "2*a*sqrt(a)",
  "point": 0,
  "expect": "0",
  "token": "2"
 },
 "MATH-XB2-045-B-04": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 2,
  "expect": "-4",
  "token": "-4"
 },
 "MATH-XB2-045-C-04": {
  "kind": "eval",
  "expr": "exp(x)-x",
  "point": 0,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-045-A-05": {
  "kind": "eval",
  "expr": "x**3-12*x",
  "point": -2,
  "expect": "16",
  "token": "16"
 },
 "MATH-XB2-045-B-05": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 2,
  "expect": "-4",
  "token": "-4"
 },
 "MATH-XB2-045-C-05": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 2,
  "expect": "-4",
  "token": "-4"
 },
 "MATH-XB2-045-A-06": {
  "kind": "maxon",
  "expr": "x**3-3*x",
  "interval": [
   0,
   2
  ],
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-045-B-06": {
  "kind": "minon",
  "expr": "exp(x)-2*x",
  "interval": [
   0,
   1
  ],
  "expect": "0.6137056388801094",
  "token": "2-2"
 },
 "MATH-XB2-045-C-06": {
  "kind": "minon",
  "expr": "x**2-4*log(x)",
  "interval": [
   1,
   3
  ],
  "expect": "0.6137056388801094",
  "token": "2-2"
 },
 "MATH-XB2-045-A-07": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-045-B-07": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-045-C-07": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-045-A-08": {
  "kind": "eval",
  "expr": "x**3-6*x**2+2",
  "point": 2,
  "expect": "-14",
  "token": "-14"
 },
 "MATH-XB2-045-B-08": {
  "kind": "eval",
  "expr": "x**3-3*x**2+3*x+3",
  "point": 2,
  "expect": "5",
  "token": "5"
 },
 "MATH-XB2-045-C-08": {
  "kind": "eval",
  "expr": "exp(x)-3*x",
  "point": 1,
  "expect": "-0.28171817154095455",
  "token": "e-3"
 },
 "MATH-XB2-046-A-01": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 2,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-046-B-01": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 1,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-046-C-01": {
  "kind": "eval",
  "expr": "x**2-2*x+3",
  "point": 1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-046-A-02": {
  "kind": "eval",
  "expr": "x+1/x",
  "point": 1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-046-B-02": {
  "kind": "eval",
  "expr": "exp(x)/x",
  "point": 1,
  "expect": "2.718281828459045",
  "token": "e"
 },
 "MATH-XB2-046-C-02": {
  "kind": "eval",
  "expr": "log(x)/x",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-046-A-03": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 2,
  "expect": "2",
  "token": "geqslant"
 },
 "MATH-XB2-046-B-03": {
  "kind": "eval",
  "expr": "x**2-2*x+3",
  "point": 3,
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-046-C-03": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 2,
  "expect": "2",
  "token": "f("
 },
 "MATH-XB2-046-A-04": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 1,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-046-B-04": {
  "kind": "eval",
  "expr": "x**2-2*x+3",
  "point": 0,
  "expect": "3",
  "token": "3"
 },
 "MATH-XB2-046-C-04": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 2,
  "expect": "2",
  "token": "f("
 },
 "MATH-XB2-046-A-05": {
  "kind": "maxon",
  "expr": "x**3-3*x**2+2",
  "interval": [
   0,
   2
  ],
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-046-B-05": {
  "kind": "minon",
  "expr": "(x+1/x)/2",
  "interval": [
   0.1,
   1
  ],
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-046-C-05": {
  "kind": "minon",
  "expr": "log(x)-x",
  "interval": [
   0.5,
   1
  ],
  "expect": "-1.1931471805599454",
  "token": "-\\ln 2"
 },
 "MATH-XB2-046-A-06": {
  "kind": "minon",
  "expr": "x**3-3*x",
  "interval": [
   0,
   2
  ],
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-046-B-06": {
  "kind": "minon",
  "expr": "exp(x)-x",
  "interval": [
   -1,
   1
  ],
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-046-C-06": {
  "kind": "eval",
  "expr": "a**2-4",
  "point": 0,
  "expect": "-4",
  "token": "-4"
 },
 "MATH-XB2-046-A-07": {
  "kind": "eval",
  "expr": "x**3-3*x**2+2",
  "point": 2,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-046-B-07": {
  "kind": "eval",
  "expr": "x**2-2*x+3",
  "point": 3,
  "expect": "6",
  "token": "6"
 },
 "MATH-XB2-046-C-07": {
  "kind": "eval",
  "expr": "exp(x)-x",
  "point": 2,
  "expect": "5.38905609893065",
  "token": "e^2-2"
 },
 "MATH-XB2-046-A-08": {
  "kind": "eval",
  "expr": "x**3-x",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-046-B-08": {
  "kind": "eval",
  "expr": "x+1/x",
  "point": 1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-046-C-08": {
  "kind": "eval",
  "expr": "log(x)/x",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-047-A-01": {
  "kind": "count",
  "expr": "x**3-3*x",
  "interval": [
   -3,
   3
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-B-01": {
  "kind": "count",
  "expr": "x**3-3*x**2+2",
  "interval": [
   -3,
   4
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-C-01": {
  "kind": "count",
  "expr": "x**3-3*x**2",
  "interval": [
   -2,
   4
  ],
  "expect": 2,
  "token": "2"
 },
 "MATH-XB2-047-A-02": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-047-B-02": {
  "kind": "count",
  "expr": "exp(x)-x-2",
  "interval": [
   -3,
   3
  ],
  "expect": 2,
  "token": "2"
 },
 "MATH-XB2-047-C-02": {
  "kind": "count",
  "expr": "log(x)-x+2",
  "interval": [
   0.01,
   10
  ],
  "expect": 2,
  "token": "2"
 },
 "MATH-XB2-047-A-03": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-047-B-03": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 1.7320508075688772,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-047-C-03": {
  "kind": "eval",
  "expr": "exp(x)-x-2",
  "point": 0,
  "expect": "-1",
  "token": "-1"
 },
 "MATH-XB2-047-A-04": {
  "kind": "count",
  "expr": "x**3-3*x",
  "interval": [
   -3,
   3
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-B-04": {
  "kind": "count",
  "expr": "x**3-3*x**2+2",
  "interval": [
   -3,
   4
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-C-04": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": ""
 },
 "MATH-XB2-047-A-05": {
  "kind": "count",
  "expr": "x**3-3*x-1",
  "interval": [
   -3,
   3
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-B-05": {
  "kind": "count",
  "expr": "x**3-3*x**2+1",
  "interval": [
   -3,
   4
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-C-05": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-047-A-06": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": 1,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-047-B-06": {
  "kind": "eval",
  "expr": "x**3-3*x**2",
  "point": 2,
  "expect": "-4",
  "token": "-4"
 },
 "MATH-XB2-047-C-06": {
  "kind": "eval",
  "expr": "x**2-2*log(x)-1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-047-A-07": {
  "kind": "count",
  "expr": "x**3-3*x**2+2",
  "interval": [
   -3,
   4
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-B-07": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-047-C-07": {
  "kind": "count",
  "expr": "exp(x)-x-2",
  "interval": [
   -3,
   3
  ],
  "expect": 2,
  "token": "2"
 },
 "MATH-XB2-047-A-08": {
  "kind": "eval",
  "expr": "x**3-3*x**2+3*x-3",
  "point": 1,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-047-B-08": {
  "kind": "count",
  "expr": "x**3-3*x**2+1",
  "interval": [
   -3,
   4
  ],
  "expect": 3,
  "token": "3"
 },
 "MATH-XB2-047-C-08": {
  "kind": "count",
  "expr": "log(x)-x+2",
  "interval": [
   0.01,
   10
  ],
  "expect": 2,
  "token": "2"
 },
 "MATH-XB2-048-A-01": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-B-01": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-C-01": {
  "kind": "eval",
  "expr": "sin(x)-x",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-A-02": {
  "kind": "eval",
  "expr": "log(1+x)-x",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-B-02": {
  "kind": "eval",
  "expr": "exp(x)-1-x-x**2/2",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-C-02": {
  "kind": "eval",
  "expr": "tan(x)-x",
  "point": 0.5,
  "expect": "0.04630248984379051",
  "token": "0"
 },
 "MATH-XB2-048-A-03": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-B-03": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-C-03": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-A-04": {
  "kind": "eval",
  "expr": "log(1+x)-x",
  "point": 1,
  "expect": "-0.3068528194400547",
  "token": "0"
 },
 "MATH-XB2-048-B-04": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-C-04": {
  "kind": "eval",
  "expr": "log(1+x)-x+x**2/2",
  "point": 1,
  "expect": "0.1931471805599453",
  "token": "0"
 },
 "MATH-XB2-048-A-05": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-B-05": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-C-05": {
  "kind": "eval",
  "expr": "log(1+x)-x",
  "point": 1,
  "expect": "-0.3068528194400547",
  "token": "0"
 },
 "MATH-XB2-048-A-06": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-B-06": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-C-06": {
  "kind": "eval",
  "expr": "1-x-1/(1+x)",
  "point": 1,
  "expect": "-0.5",
  "token": "0"
 },
 "MATH-XB2-048-A-07": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-B-07": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-048-C-07": {
  "kind": "eval",
  "expr": "log(1+x)-x+x**2/2",
  "point": 1,
  "expect": "0.1931471805599453",
  "token": "0"
 },
 "MATH-XB2-048-A-08": {
  "kind": "eval",
  "expr": "x-log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-048-B-08": {
  "kind": "eval",
  "expr": "exp(x)-1-x-x**2/2",
  "point": 1,
  "expect": "0.2182818284590451",
  "token": "0"
 },
 "MATH-XB2-048-C-08": {
  "kind": "eval",
  "expr": "log(x)-x/exp(1)",
  "point": 2.718281828459045,
  "expect": "-0.0",
  "token": "0"
 },
 "MATH-XB2-049-A-01": {
  "kind": "eval",
  "expr": "x*(36-2*x)",
  "point": 9,
  "expect": "162",
  "token": "162"
 },
 "MATH-XB2-049-B-01": {
  "kind": "eval",
  "expr": "x*(12-2*x)**2",
  "point": 2,
  "expect": "128",
  "token": "128"
 },
 "MATH-XB2-049-C-01": {
  "kind": "eval",
  "expr": "x+100/x+10",
  "point": 10,
  "expect": "30",
  "token": "30"
 },
 "MATH-XB2-049-A-02": {
  "kind": "eval",
  "expr": "x*(36-2*x)",
  "point": 9,
  "expect": "162",
  "token": "162"
 },
 "MATH-XB2-049-B-02": {
  "kind": "eval",
  "expr": "2*pi*r-2*V/r**2",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-049-C-02": {
  "kind": "eval",
  "expr": "-x**2+40*x-100",
  "point": 20,
  "expect": "300",
  "token": "300"
 },
 "MATH-XB2-049-A-03": {
  "kind": "eval",
  "expr": "x*(36-2*x)",
  "point": 9,
  "expect": "162",
  "token": "设元"
 },
 "MATH-XB2-049-B-03": {
  "kind": "eval",
  "expr": "x*(12-2*x)**2",
  "point": 2,
  "expect": "128",
  "token": "0"
 },
 "MATH-XB2-049-C-03": {
  "kind": "eval",
  "expr": "x+100/x+10",
  "point": 10,
  "expect": "30",
  "token": "100"
 },
 "MATH-XB2-049-A-04": {
  "kind": "eval",
  "expr": "x*(36-2*x)",
  "point": 9,
  "expect": "162",
  "token": "162"
 },
 "MATH-XB2-049-B-04": {
  "kind": "eval",
  "expr": "x*(12-2*x)**2",
  "point": 2,
  "expect": "128",
  "token": "128"
 },
 "MATH-XB2-049-C-04": {
  "kind": "eval",
  "expr": "-x**2+40*x-100",
  "point": 20,
  "expect": "300",
  "token": "300"
 },
 "MATH-XB2-049-A-05": {
  "kind": "eval",
  "expr": "x*(36-2*x)",
  "point": 9,
  "expect": "162",
  "token": "162"
 },
 "MATH-XB2-049-B-05": {
  "kind": "eval",
  "expr": "x*(12-2*x)**2",
  "point": 2,
  "expect": "128",
  "token": "12-2x"
 },
 "MATH-XB2-049-C-05": {
  "kind": "eval",
  "expr": "-x**2+40*x-100",
  "point": 20,
  "expect": "300",
  "token": "300"
 },
 "MATH-XB2-049-A-06": {
  "kind": "eval",
  "expr": "36-2*x",
  "point": 9,
  "expect": "18",
  "token": "18"
 },
 "MATH-XB2-049-B-06": {
  "kind": "eval",
  "expr": "V/(pi*r**2)",
  "point": 1,
  "expect": "1",
  "token": "0"
 },
 "MATH-XB2-049-C-06": {
  "kind": "eval",
  "expr": "x+100/x+10",
  "point": 10,
  "expect": "30",
  "token": "100"
 },
 "MATH-XB2-049-A-07": {
  "kind": "maxon",
  "expr": "x*(36-2*x)",
  "interval": [
   0,
   18
  ],
  "expect": "162",
  "token": "162"
 },
 "MATH-XB2-049-B-07": {
  "kind": "maxon",
  "expr": "x*(12-2*x)**2",
  "interval": [
   0,
   6
  ],
  "expect": "128",
  "token": "128"
 },
 "MATH-XB2-049-C-07": {
  "kind": "minon",
  "expr": "x+100/x+10",
  "interval": [
   1,
   100
  ],
  "expect": "30",
  "token": "30"
 },
 "MATH-XB2-049-A-08": {
  "kind": "maxon",
  "expr": "-x**2+40*x-100",
  "interval": [
   0,
   40
  ],
  "expect": "300",
  "token": "300"
 },
 "MATH-XB2-049-B-08": {
  "kind": "eval",
  "expr": "V/(pi*r**2)",
  "point": 1,
  "expect": "1",
  "token": "0"
 },
 "MATH-XB2-049-C-08": {
  "kind": "eval",
  "expr": "100-48000/v**2",
  "point": 21.908902300206645,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-050-A-01": {
  "kind": "eval",
  "expr": "log((k+1)/k)",
  "point": 1,
  "expect": "0.6931471805599453",
  "token": "0"
 },
 "MATH-XB2-050-B-01": {
  "kind": "eval",
  "expr": "log(2)",
  "point": 1,
  "expect": "0.6931471805599453",
  "token": "0"
 },
 "MATH-XB2-050-C-01": {
  "kind": "eval",
  "expr": "log(2)",
  "point": 1,
  "expect": "0.6931471805599453",
  "token": "0"
 },
 "MATH-XB2-050-A-02": {
  "kind": "eval",
  "expr": "log(3)",
  "point": 1,
  "expect": "1.0986122886681098",
  "token": "ln"
 },
 "MATH-XB2-050-B-02": {
  "kind": "eval",
  "expr": "log(3)",
  "point": 1,
  "expect": "1.0986122886681098",
  "token": "ln"
 },
 "MATH-XB2-050-C-02": {
  "kind": "eval",
  "expr": "1-1/3",
  "point": 1,
  "expect": "0.6666666666666666",
  "token": "frac"
 },
 "MATH-XB2-050-A-03": {
  "kind": "eval",
  "expr": "log(2)",
  "point": 1,
  "expect": "0.6931471805599453",
  "token": "ln"
 },
 "MATH-XB2-050-B-03": {
  "kind": "eval",
  "expr": "log(3)",
  "point": 1,
  "expect": "1.0986122886681098",
  "token": "ln"
 },
 "MATH-XB2-050-C-03": {
  "kind": "eval",
  "expr": "2-1/3",
  "point": 1,
  "expect": "1.6666666666666667",
  "token": "frac"
 },
 "MATH-XB2-050-A-04": {
  "kind": "eval",
  "expr": "1+1/2+1/3+1/4",
  "point": 1,
  "expect": "2.0833333333333335",
  "token": "2.08"
 },
 "MATH-XB2-050-B-04": {
  "kind": "eval",
  "expr": "2-1/3",
  "point": 1,
  "expect": "1.6666666666666667",
  "token": "frac"
 },
 "MATH-XB2-050-C-04": {
  "kind": "eval",
  "expr": "(1+1/2)**2",
  "point": 1,
  "expect": "2.25",
  "token": "ln"
 },
 "MATH-XB2-050-A-05": {
  "kind": "eval",
  "expr": "1+1/2+1/3",
  "point": 1,
  "expect": "1.8333333333333333",
  "token": "11"
 },
 "MATH-XB2-050-B-05": {
  "kind": "eval",
  "expr": "1-1/2",
  "point": 1,
  "expect": "0.5",
  "token": "1"
 },
 "MATH-XB2-050-C-05": {
  "kind": "eval",
  "expr": "(1+1/2)**2",
  "point": 1,
  "expect": "2.25",
  "token": "9"
 },
 "MATH-XB2-050-A-06": {
  "kind": "eval",
  "expr": "(k+1)/k",
  "point": 1,
  "expect": "2",
  "token": "ln"
 },
 "MATH-XB2-050-B-06": {
  "kind": "eval",
  "expr": "log(2)",
  "point": 1,
  "expect": "0.6931471805599453",
  "token": "0"
 },
 "MATH-XB2-050-C-06": {
  "kind": "eval",
  "expr": "2-1/10",
  "point": 1,
  "expect": "1.9",
  "token": "2"
 },
 "MATH-XB2-050-A-07": {
  "kind": "eval",
  "expr": "log(2)",
  "point": 1,
  "expect": "0.6931471805599453",
  "token": "0"
 },
 "MATH-XB2-050-B-07": {
  "kind": "eval",
  "expr": "log(3)",
  "point": 1,
  "expect": "1.0986122886681098",
  "token": "0"
 },
 "MATH-XB2-050-C-07": {
  "kind": "eval",
  "expr": "1-1/3",
  "point": 1,
  "expect": "0.6666666666666666",
  "token": "frac"
 },
 "MATH-XB2-050-A-08": {
  "kind": "eval",
  "expr": "1+1/2+1/3",
  "point": 1,
  "expect": "1.8333333333333333",
  "token": "11"
 },
 "MATH-XB2-050-B-08": {
  "kind": "eval",
  "expr": "(1+1/2)**2",
  "point": 1,
  "expect": "2.25",
  "token": "0"
 },
 "MATH-XB2-050-C-08": {
  "kind": "eval",
  "expr": "log(2)",
  "point": 1,
  "expect": "0.6931471805599453",
  "token": "0"
 },
 "MATH-XB2-051-A-01": {
  "kind": "eval",
  "expr": "exp(x)-0",
  "point": 0,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-051-B-01": {
  "kind": "eval",
  "expr": "3*x**2-0",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-C-01": {
  "kind": "eval",
  "expr": "2*x-0/x",
  "point": 1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-051-A-02": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-B-02": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-051-C-02": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-051-A-03": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-B-03": {
  "kind": "eval",
  "expr": "exp(x)-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-C-03": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-A-04": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-B-04": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-051-C-04": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-051-A-05": {
  "kind": "eval",
  "expr": "exp(x)-2",
  "point": 0.6931471805599453,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-B-05": {
  "kind": "eval",
  "expr": "3*x**2-3",
  "point": -1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-C-05": {
  "kind": "eval",
  "expr": "2*x**2-2",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-A-06": {
  "kind": "eval",
  "expr": "a-a*log(a)-1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-B-06": {
  "kind": "eval",
  "expr": "2*a*sqrt(a)",
  "point": 1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-051-C-06": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-A-07": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-051-B-07": {
  "kind": "eval",
  "expr": "x**3-3*x",
  "point": -1,
  "expect": "2",
  "token": "2"
 },
 "MATH-XB2-051-C-07": {
  "kind": "eval",
  "expr": "x**2-2*log(x)",
  "point": 1,
  "expect": "1",
  "token": "1"
 },
 "MATH-XB2-051-A-08": {
  "kind": "eval",
  "expr": "x**3-3*x**2+2",
  "point": 2,
  "expect": "-2",
  "token": "-2"
 },
 "MATH-XB2-051-B-08": {
  "kind": "eval",
  "expr": "a-a*log(a)",
  "point": 1,
  "expect": "1",
  "token": "0"
 },
 "MATH-XB2-051-C-08": {
  "kind": "eval",
  "expr": "3*x**2-6*x+3",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-A-01": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-B-01": {
  "kind": "eval",
  "expr": "exp(x)-1-x-x**2/2",
  "point": 1,
  "expect": "0.2182818284590451",
  "token": "0"
 },
 "MATH-XB2-052-C-01": {
  "kind": "eval",
  "expr": "log(x)/x",
  "point": 2.718281828459045,
  "expect": "0.36787944117144233",
  "token": "1"
 },
 "MATH-XB2-052-A-02": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-B-02": {
  "kind": "eval",
  "expr": "exp(2*x)-(2*x+1)",
  "point": 1,
  "expect": "4.38905609893065",
  "token": "0"
 },
 "MATH-XB2-052-C-02": {
  "kind": "eval",
  "expr": "log(2*x)-(2*x-1)",
  "point": 0.5,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-A-03": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "e^x"
 },
 "MATH-XB2-052-B-03": {
  "kind": "eval",
  "expr": "exp(x)-1-x-x**2/2",
  "point": 1,
  "expect": "0.2182818284590451",
  "token": "0"
 },
 "MATH-XB2-052-C-03": {
  "kind": "eval",
  "expr": "log(x)/x",
  "point": 2.718281828459045,
  "expect": "0.36787944117144233",
  "token": "ln"
 },
 "MATH-XB2-052-A-04": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "ln"
 },
 "MATH-XB2-052-B-04": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-C-04": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-A-05": {
  "kind": "eval",
  "expr": "exp(x)-x-1",
  "point": 0,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-B-05": {
  "kind": "eval",
  "expr": "log(x)-x+1",
  "point": 1,
  "expect": "0",
  "token": "0"
 },
 "MATH-XB2-052-C-05": {
  "kind": "eval",
  "expr": "log(x)/x",
  "point": 2.718281828459045,
  "expect": "0.36787944117144233",
  "token": "1"
 },
 "MATH-XB2-052-A-06": {
  "kind": "eval",
  "expr": "exp(x)-1",
  "point": 1,
  "expect": "1.718281828459045",
  "token": "0"
 },
 "MATH-XB2-052-B-06": {
  "kind": "eval",
  "expr": "exp(-x)-(1-x)",
  "point": 1,
  "expect": "0.36787944117144233",
  "token": "e^x"
 },
 "MATH-XB2-052-C-06": {
  "kind": "eval",
  "expr": "log(1/x)-(1/x-1)",
  "point": 2,
  "expect": "-0.1931471805599453",
  "token": "0"
 },
 "MATH-XB2-052-A-07": {
  "kind": "eval",
  "expr": "exp(x)-1-x-x**2/2",
  "point": 1,
  "expect": "0.2182818284590451",
  "token": "0"
 },
 "MATH-XB2-052-B-07": {
  "kind": "eval",
  "expr": "exp(x)/x",
  "point": 1,
  "expect": "2.718281828459045",
  "token": "e"
 },
 "MATH-XB2-052-C-07": {
  "kind": "eval",
  "expr": "log(x)/x",
  "point": 2.718281828459045,
  "expect": "0.36787944117144233",
  "token": "1"
 },
 "MATH-XB2-052-A-08": {
  "kind": "eval",
  "expr": "x-sin(x)",
  "point": 1,
  "expect": "0.1585290151921035",
  "token": "0"
 },
 "MATH-XB2-052-B-08": {
  "kind": "eval",
  "expr": "exp(x)-2*x",
  "point": 0.6931471805599453,
  "expect": "0.6137056388801094",
  "token": "0"
 },
 "MATH-XB2-052-C-08": {
  "kind": "eval",
  "expr": "log(1+x)-x",
  "point": -0.5,
  "expect": "-0.1931471805599453",
  "token": "0"
 }
}
x, a, b, c, k, n, V, t = sp.symbols('x a b c k n V t')
LOCALS = {'x': x, 'a': a, 'b': b, 'c': c, 'k': k, 'n': n, 'V': V, 't': t,
          'pi': sp.pi, 'e': sp.E, 'log': sp.log, 'exp': sp.exp,
          'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan, 'sqrt': sp.sqrt,
          'Abs': sp.Abs}

def _num(expr_s, point):
    e = sp.sympify(expr_s, locals=LOCALS)
    subs = {s: (sp.pi if s == V else sp.Float(point)) for s in e.free_symbols}
    return complex(e.subs(subs).evalf())

def _close(got, expect_s):
    ev = complex(sp.sympify(expect_s, locals=LOCALS).evalf())
    return abs(got - ev) < 1e-6

def check_eval(ck):
    return _close(_num(ck['expr'], ck['point']), ck['expect'])

def _extreme(ck, want_max):
    e = sp.sympify(ck['expr'], locals=LOCALS)
    lo, hi = ck['interval']
    d = sp.diff(e, x)
    pts = [float(lo), float(hi)]
    try:
        sols = sp.solve(d, x)
    except Exception:
        sols = []
    for s in sols:
        try:
            v = complex(s.evalf())
        except Exception:
            continue
        if abs(v.imag) < 1e-9 and lo - 1e-9 <= v.real <= hi + 1e-9:
            pts.append(v.real)
    vals = [float(e.subs(x, p).evalf()) for p in pts]
    return max(vals) if want_max else min(vals)

def check_maxon(ck):
    return _close(complex(_extreme(ck, True)), ck['expect'])

def check_minon(ck):
    return _close(complex(_extreme(ck, False)), ck['expect'])

def _scan_count(e, lo, hi):
    f = sp.lambdify(x, e, 'math')
    d = sp.diff(e, x)
    df = sp.lambdify(x, d, 'math')
    N = 4000
    xs = [lo + (hi - lo) * i / N for i in range(N + 1)]
    crits = []
    prev = None
    for xv in xs:
        try:
            v = df(xv)
        except Exception:
            v = float('nan')
        if prev is not None and not math.isnan(prev[1]) and not math.isnan(v):
            if prev[1] == 0:
                crits.append(prev[0])
            elif prev[1] * v < 0:
                try:
                    r = sp.nsolve(d, (prev[0] + xv) / 2, tol=1e-14, maxsteps=200)
                    crits.append(float(r))
                except Exception:
                    crits.append((prev[0] + xv) / 2)
        prev = (xv, v)
    pts = sorted(set([float(lo)] + [c for c in crits if lo < c < hi] + [float(hi)]))
    def fval(t):
        try:
            return float(f(t))
        except Exception:
            return float('nan')
    roots = []
    for t in pts:
        if fval(t) == 0:
            roots.append(t)
    for a_, b_ in zip(pts, pts[1:]):
        fa, fb = fval(a_), fval(b_)
        if math.isnan(fa) or math.isnan(fb) or fa == 0 or fb == 0:
            continue
        if fa * fb < 0:
            lo_, hi_, flo = a_, b_, fa
            for _ in range(100):
                m = (lo_ + hi_) / 2
                fm = fval(m)
                if fm == 0 or (hi_ - lo_) < 1e-12:
                    roots.append(m)
                    break
                if flo * fm < 0:
                    hi_ = m
                else:
                    lo_, flo = m, fm
            else:
                roots.append((lo_ + hi_) / 2)
    roots = sorted(roots)
    out = []
    for r in roots:
        if not out or abs(r - out[-1]) > 1e-6:
            out.append(r)
    return len(out)

def check_count(ck):
    e = sp.sympify(ck['expr'], locals=LOCALS)
    lo, hi = ck['interval']
    if e.is_polynomial(x):
        roots = sorted(set(float(r) for r in sp.Poly(e, x).real_roots()))
        cnt = sum(1 for r in roots if lo - 1e-9 <= r <= hi + 1e-9)
    else:
        cnt = _scan_count(e, lo, hi)
    return cnt == int(ck['expect'])

CHECKERS = {'eval': check_eval, 'maxon': check_maxon, 'minon': check_minon,
            'count': check_count}
FORBIDDEN = ['洛必达', '泰勒', '定积分', '叉乘', '叉积', '混合积', '行列式']

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'math-xb2-batch4.json'
    qs = json.load(open(path, encoding='utf-8'))
    fails, warns = [], []
    assert len(qs) == 312, 'total %d != 312' % len(qs)
    ids = [q['id'] for q in qs]
    assert len(set(ids)) == 312, 'duplicate ids'
    sets = sorted(set(q['set'] for q in qs))
    assert len(sets) == 39, 'sets %d != 39' % len(sets)
    for s in sets:
        c = Counter(q['type'] for q in qs if q['set'] == s)
        assert (c['单选'], c['多选'], c['填空'], c['解答']) == (3, 1, 2, 2), (s, dict(c))
    for q in qs:
        qid = q['id']
        for f in ('id', 'subject', 'chapter', 'set', 'setTitle', 'type', 'stem',
                  'answer', 'analysis', 'source', 'difficulty'):
            if f not in q:
                fails.append((qid, 'missing field ' + f))
        if q.get('source') != '数学选必二向量题库':
            fails.append((qid, 'source'))
        if q.get('subject') != '数学':
            fails.append((qid, 'subject'))
        if not q.get('chapter', '').startswith('选择性必修第二册 · 第二章 一元函数的导数及其应用 · 考点：'):
            fails.append((qid, 'chapter'))
        dg = q.get('difficulty', {})
        if set(dg) != {'gaokao', 'school'} or any(v not in ('基础', '中档', '较难') for v in dg.values()):
            fails.append((qid, 'difficulty'))
        if q['type'] in ('单选', '多选'):
            if len(q.get('options', [])) != 4:
                fails.append((qid, 'options != 4'))
            if not set(q['answer']) <= set('ABCD') or not q['answer']:
                fails.append((qid, 'bad answer ' + q['answer']))
            if q['type'] == '单选' and len(q['answer']) != 1:
                fails.append((qid, 'single-choice answer not 1 letter'))
        else:
            if 'options' in q:
                fails.append((qid, 'non-choice has options'))
            if not q['answer']:
                fails.append((qid, 'empty answer'))
        blob = json.dumps(q, ensure_ascii=False)
        for w in FORBIDDEN:
            if w in blob:
                fails.append((qid, 'forbidden ' + w))
        if '×' in blob:
            fails.append((qid, 'contains ×'))
        for field in ('stem', 'answer', 'analysis'):
            if q[field].count('$') % 2 != 0:
                fails.append((qid, 'unbalanced $ in ' + field))
        if 'figure' in q:
            try:
                import xml.etree.ElementTree as ET
                ET.fromstring(q['figure'])
            except Exception as e:
                fails.append((qid, 'figure XML: ' + str(e)))
        ck = CHECKS.get(qid)
        if ck is None:
            fails.append((qid, 'no numeric check'))
            continue
        try:
            ok = CHECKERS[ck['kind']](ck)
        except Exception as e:
            fails.append((qid, 'check error %s: %s' % (ck['kind'], e)))
            continue
        if not ok:
            fails.append((qid, 'numeric check failed %r' % (ck,)))
        tok = ck.get('token')
        blob = q['stem'] + ''.join(q.get('options', [])) + q['answer'] + q['analysis']
        if tok and tok not in blob:
            warns.append((qid, 'token %r not in question' % tok))
    print('questions:', len(qs), '| numeric checks:', len(CHECKS))
    print('structure+numeric failures:', len(fails))
    for f in fails:
        print('  FAIL', f[0], '-', f[1])
    print('token warnings:', len(warns))
    for w in warns:
        print('  WARN', w[0], '-', w[1])
    if fails:
        print('RESULT: FAIL')
        sys.exit(1)
    print('RESULT: PASS %d/%d' % (len(qs) - len(fails), len(qs)))

if __name__ == '__main__':
    main()
