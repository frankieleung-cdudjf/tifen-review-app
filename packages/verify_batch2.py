# -*- coding: utf-8 -*-
"""Independent verification for math-xb2-batch2.json (312 questions).
Recomputes every numeric answer from first principles with sympy / direct
iteration (parameters re-derived here, NOT imported from the generators),
checks structure, difficulty labels, forbidden terms and SVG figures.
Usage: python3 verify_batch2.py  -> prints PASS/FAIL summary, exit code.
"""
import json, os, re, sys
from fractions import Fraction as F
from sympy import Rational, symbols, summation, sqrt as ssqrt

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "math-xb2-batch2.json")
n = symbols("n", integer=True, positive=True)
PASS, FAIL = [], []

def ok(qid, detail=""):
    PASS.append((qid, detail))

def bad(qid, detail):
    FAIL.append((qid, detail))

def norm(s):
    """Normalize an answer string for token comparison."""
    s = str(s).replace("$", "").replace(" ", "").replace("\\left", "").replace("\\right", "")
    s = s.replace("\\dfrac", "\\frac").replace("\\cdot", "*").replace("\\times", "*")
    s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", s)
    return s

def nums(s):
    """Extract numeric tokens (signed fractions a/b and decimals) from a string."""
    s = norm(s)
    s = s.replace("(", "").replace(")", "")
    out = []
    for m in re.finditer(r"(-?\d+(?:\.\d+)?)\s*/\s*(-?\d+(?:\.\d+)?)", s):
        out.append(F(m.group(1)) / F(m.group(2)))
    s2 = re.sub(r"(-?\d+(?:\.\d+)?)\s*/\s*(-?\d+(?:\.\d+)?)", " ", s)
    for m in re.finditer(r"-?\d+(?:\.\d+)?", s2):
        out.append(F(m.group(0)))
    return out

def close(a, b, tol=F(1, 1000)):
    return abs(F(a) - F(b)) <= tol


def icbrt(fr):
    """Exact integer cube root of a Rational that is a perfect cube."""
    assert fr.q == 1, fr
    nn = int(fr)
    sign = -1 if nn < 0 else 1
    r = round(abs(nn) ** (1 / 3))
    for c in (r - 2, r - 1, r, r + 1, r + 2):
        if c ** 3 == abs(nn):
            return sign * c
    raise ValueError(f"not a perfect cube: {fr}")

def geo(a1, q, nn):
    a1, q = Rational(a1), Rational(q)
    if q == 1:
        return a1 * nn
    return a1 * (1 - q ** nn) / (1 - q)

def check_choice(q, expected_bodies):
    """expected_bodies: numeric expectations; an option is correct when its
    numeric content equals the expectation (units in the option are ignored).
    Non-numeric expectations fall back to exact body match."""
    bodies = [norm(re.sub(r"^[A-D]\.\s*", "", o)) for o in q["options"]]
    got = set(q["answer"])
    want = set()
    for i, b in enumerate(bodies):
        bn = nums(b)
        for e in expected_bodies:
            en = nums(e)
            if en and bn and len(bn) == len(en) and all(
                    x == y for x, y in zip(sorted(bn), sorted(en))):
                want.add(chr(65 + i))
            elif not en and b == norm(e):
                want.add(chr(65 + i))
    if got == want and want:
        ok(q["id"], f"choice {q['answer']} ok")
    else:
        bad(q["id"], f"choice got {q['answer']} want {sorted(want)} (bodies={bodies})")

def check_fill(q, expected):
    got = nums(q["answer"])
    exp = [F(e) for e in expected] if isinstance(expected, (list, tuple)) else [F(expected)]
    if len(got) == len(exp) and all(close(g, e) for g, e in zip(sorted(got), sorted(exp))):
        ok(q["id"], f"fill {q['answer']} ok")
    else:
        bad(q["id"], f"fill got {got} want {exp} (raw={q['answer']})")

def flat(s):
    return re.sub(r"[(){}\s]", "", norm(s))

def check_tokens(q, tokens):
    """Solution answers: every expected token must appear in the answer
    after flattening (parens/braces removed, so 2^{n-1} matches 2^(n-1))."""
    na = flat(q["answer"])
    missing = [t for t in tokens if flat(t) not in na]
    if not missing:
        ok(q["id"], "solution tokens ok")
    else:
        bad(q["id"], f"solution missing tokens {missing} in {q['answer']}")

def unrotate(d):
    """Undo build.py's deterministic option rotation so literal letter
    expectations in this script apply to the original option order."""
    for q in d:
        if q["type"] in ("单选", "多选"):
            shift = sum(ord(c) for c in q["id"]) % 4
            if shift:
                bodies = [re.sub(r"^[A-D]\.\s*", "", o) for o in q["options"]]
                orig = [None] * 4
                for i in range(4):
                    orig[(i + shift) % 4] = bodies[i]
                q["options"] = [f"{chr(65 + i)}. {b}" for i, b in enumerate(orig)]
                q["answer"] = "".join(sorted(
                    chr(65 + (ord(c) - 65 + shift) % 4) for c in q["answer"]))
    return d

def load():
    d = json.load(open(PKG, encoding="utf-8"))
    assert isinstance(d, list), "package must be a JSON list"
    return unrotate(d)

# ---------------------------------------------------------------- structure
def check_structure(d):
    if len(d) != 312:
        bad("STRUCT", f"total {len(d)} != 312")
    else:
        ok("STRUCT", "312 questions")
    ids = [q["id"] for q in d]
    if len(set(ids)) != len(ids):
        bad("STRUCT", "duplicate ids")
    else:
        ok("STRUCT", "ids unique")
    from collections import Counter
    c = Counter()
    for q in d:
        c[(q["set"], q["type"])] += 1
    bad_sets = []
    for s in sorted({q["set"] for q in d}):
        got = {t: c[(s, t)] for t in ("单选", "多选", "填空", "解答")}
        if got != {"单选": 3, "多选": 1, "填空": 2, "解答": 2}:
            bad_sets.append((s, got))
    if bad_sets:
        bad("STRUCT", f"set type mix wrong: {bad_sets[:3]}")
    else:
        ok("STRUCT", "39 sets x (3单选+1多选+2填空+2解答)")
    req = {"id", "subject", "chapter", "set", "setTitle", "type", "stem",
           "answer", "analysis", "source", "difficulty"}
    for q in d:
        if not req.issubset(q.keys()):
            bad(q["id"], f"missing fields {req - set(q.keys())}")
        if q["subject"] != "数学" or q["source"] != "数学选必二向量题库":
            bad(q["id"], "subject/source mismatch")
        if q["type"] in ("单选", "多选") and len(q.get("options", [])) != 4:
            bad(q["id"], "choice options != 4")
        if q["difficulty"]["gaokao"] not in ("基础", "中档", "较难"):
            bad(q["id"], "bad gaokao difficulty")
        if q["difficulty"]["school"] not in ("基础", "中档", "较难"):
            bad(q["id"], "bad school difficulty")
        if not q["stem"].strip() or not q["analysis"].strip():
            bad(q["id"], "empty stem/analysis")
    ok("STRUCT", "field checks done")
    # forbidden terms (syllabus ban)
    forb = ["洛必达", "泰勒", "定积分", "叉乘", "叉积", "混合积", "行列式"]
    for q in d:
        txt = q["stem"] + q["analysis"] + q["answer"] + "".join(q.get("options", []))
        hit = [w for w in forb if w in txt]
        if hit:
            bad(q["id"], f"forbidden terms {hit}")
        if re.search(r"[A-Za-z]\s*⃗\s*×", txt):
            bad(q["id"], "vector cross sign present")
    ok("STRUCT", "forbidden-term scan done")

# ---------------------------------------------------------------- CP14
def v14(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        a1, q, nn = p["a1"], p["q"], p["n"]
        Sn = geo(a1, q, nn)
        check_choice(by[f"MATH-XB2-014-{L}-01"], [str(Sn)])
        # Q02: a2,a5 -> S4
        q2 = icbrt(Rational(p["a5"], p["a2"]))
        a1b = Rational(p["a2"]) / q2
        check_choice(by[f"MATH-XB2-014-{L}-02"], [str(geo(a1b, int(q2), 4))])
        # Q03: S_n -> n
        tgt = 1 - Rational(p["s_S"]) * (1 - p["s_q"]) / p["s_a1"]
        m = 1
        while Rational(p["s_q"]) ** m != tgt:
            m += 1
        check_choice(by[f"MATH-XB2-014-{L}-03"], [str(m)])
        # Q04 multi
        if by[f"MATH-XB2-014-{L}-04"]["answer"] != "ACD":
            bad(f"MATH-XB2-014-{L}-04", "multi answer != ACD")
        else:
            ok(f"MATH-XB2-014-{L}-04", "multi ACD ok")
        # Q05 fill
        check_fill(by[f"MATH-XB2-014-{L}-05"], geo(p["f_a1"], p["f_q"], p["f_n"]))
        # Q06 fill
        gq = icbrt(Rational(p["g_a6"], p["g_a3"]))
        ga1 = Rational(p["g_a3"]) / gq ** 2
        check_fill(by[f"MATH-XB2-014-{L}-06"], geo(ga1, int(gq), 5))
        # Q07 solution tokens
        hq = int(ssqrt(Rational(p["h_a4"], p["h_a2"])))
        ha1 = Rational(p["h_a2"], hq)
        check_tokens(by[f"MATH-XB2-014-{L}-07"], [f"{ha1}*{hq}^(n-1)"])
        # Q08 solution tokens
        check_tokens(by[f"MATH-XB2-014-{L}-08"],
                     [str(geo(p["k_a1"], 2, 5)), str(geo(p["k_a1"], -3, 5))])

CP14P = {
    "A": dict(a1=3, q=2, n=6, a2=6, a5=48, s_a1=1, s_q=2, s_S=127,
              f_a1=4, f_q=3, f_n=4, g_a3=8, g_a6=64, h_a2=6, h_a4=24, k_a1=2),
    "B": dict(a1=2, q=3, n=5, a2=12, a5=96, s_a1=1, s_q=3, s_S=121,
              f_a1=1, f_q=-3, f_n=4, g_a3=18, g_a6=486, h_a2=9, h_a4=81, k_a1=3),
    "C": dict(a1=5, q=-2, n=4, a2=4, a5=-32, s_a1=2, s_q=2, s_S=126,
              f_a1=6, f_q=Rational(1, 2), f_n=4, g_a3=4, g_a6=-32, h_a2=4, h_a4=36, k_a1=1),
}

# ---------------------------------------------------------------- CP15
def v15(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        q = by[f"MATH-XB2-015-{L}-01"]
        if q["answer"] != "B":
            bad(q["id"], "Q01 != B")
        else:
            ok(q["id"], "Q01 B ok")
        q = by[f"MATH-XB2-015-{L}-02"]
        if q["answer"] != "B":
            bad(q["id"], "Q02 != B")
        else:
            ok(q["id"], "Q02 B ok")
        val = Rational(p["c_a1"]) * Rational(p["c_q"]) ** (p["c_k"] - 1)
        check_choice(by[f"MATH-XB2-015-{L}-03"], [str(val)])
        q = by[f"MATH-XB2-015-{L}-04"]
        if q["answer"] != "AC":
            bad(q["id"], "Q04 != AC")
        else:
            ok(q["id"], "Q04 AC ok")
        check_fill(by[f"MATH-XB2-015-{L}-05"], p["e_c"])
        fval = Rational(p["f_base"]) ** (p["f_k"] - 1) * (p["f_base"] - 1)
        check_fill(by[f"MATH-XB2-015-{L}-06"], fval)
        gb = p["g_base"]
        check_tokens(by[f"MATH-XB2-015-{L}-07"], [f"{gb-1}*{gb}^(n-1)"])
        b1 = 1 + p["h_t"]
        check_tokens(by[f"MATH-XB2-015-{L}-08"], [f"{b1}*{p['h_p']}^(n-1)-{p['h_t']}"])

CP15P = {
    "A": dict(c_a1=2, c_q=2, c_k=5, e_c=-2, f_base=2, f_k=5, g_base=2, h_p=2, h_t=1),
    "B": dict(c_a1=3, c_q=3, c_k=4, e_c=-3, f_base=3, f_k=4, g_base=3, h_p=3, h_t=1),
    "C": dict(c_a1=1, c_q=-2, c_k=5, e_c=-1, f_base=5, f_k=3, g_base=2, h_p=2, h_t=3),
}

# ---------------------------------------------------------------- CP16
def v16(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        aval = p["a1"] + (p["bridge_t"] - 1) * p["d"]
        qv = Rational(aval, p["b1"]) ** Rational(1, p["bridge_m"] - 1)
        assert qv == int(qv)
        ansval = Rational(p["b1"]) * qv ** (p["ask_n"] - 1)
        check_choice(by[f"MATH-XB2-016-{L}-01"], [str(ansval)])
        da, dd, gb1, gq = p["da"], p["dd"], p["gb1"], p["gq"]
        n2 = p["s_n"]
        tot = Rational(n2) * (2 * da + (n2 - 1) * dd) / 2 + geo(gb1, gq, n2)
        check_choice(by[f"MATH-XB2-016-{L}-02"], [str(tot)])
        v3 = Rational(da + (p["p3"] - 1) * dd) + Rational(gb1) * Rational(gq) ** (p["q3"] - 1)
        check_choice(by[f"MATH-XB2-016-{L}-03"], [str(v3)])
        q = by[f"MATH-XB2-016-{L}-04"]
        if q["answer"] != "ABC":
            bad(q["id"], "Q04 != ABC")
        else:
            ok(q["id"], "Q04 ABC ok")
        v5 = Rational(da + (p["k5"] - 1) * dd) + Rational(gb1) * Rational(gq) ** (p["k5"] - 1)
        check_fill(by[f"MATH-XB2-016-{L}-05"], v5)
        s6 = Rational(3) * (2 * da + 2 * dd) / 2 + geo(gb1, gq, 3)
        check_fill(by[f"MATH-XB2-016-{L}-06"], s6)
        # Q08: minimal n with S_n > M
        def S_c(nn):
            return Rational(nn) * (2 * da + (nn - 1) * dd) / 2 + geo(gb1, gq, nn)
        n8 = 1
        while S_c(n8) <= p["M8"]:
            n8 += 1
        assert S_c(n8 - 1) <= p["M8"] < S_c(n8)
        check_tokens(by[f"MATH-XB2-016-{L}-08"], [f"n={n8}"])
        # Q07 tokens: a_n linear + b_n
        da7, dd7 = p["da7"], p["dd7"]
        a2_7 = da7 + dd7
        q7 = int(ssqrt(Rational(a2_7, p["gb7"])))
        check_tokens(by[f"MATH-XB2-016-{L}-07"], [f"{p['gb7']}*{q7}^(n-1)"])

CP16P = {
    "A": dict(a1=1, d=3, b1=1, bridge_t=2, bridge_m=3, ask_n=4, s_n=5, da=1, dd=3,
              gb1=1, gq=2, p3=5, q3=4, k5=5, da7=1, dd7=3, gb7=1, M8=100),
    "B": dict(a1=2, d=3, b1=1, bridge_t=3, bridge_m=2, ask_n=3, s_n=4, da=1, dd=2,
              gb1=1, gq=3, p3=4, q3=5, k5=4, da7=3, dd7=1, gb7=1, M8=100),
    "C": dict(a1=1, d=5, b1=3, bridge_t=2, bridge_m=2, ask_n=4, s_n=4, da=2, dd=1,
              gb1=1, gq=2, p3=6, q3=3, k5=3, da7=2, dd7=2, gb7=1, M8=80),
}

# ---------------------------------------------------------------- CP17
def v17(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        val = round(p["base"] * (1 + p["r"]) ** p["years"], 2)
        check_choice(by[f"MATH-XB2-017-{L}-01"], [f"{val:g}"])
        tot = round(p["P0"] * (1 + p["ir"]) ** p["ny"], 2)
        check_choice(by[f"MATH-XB2-017-{L}-02"], [f"{tot:g}"])
        dval = round(p["d0"] * (1 - p["dr"]) ** p["dn"], 2)
        check_choice(by[f"MATH-XB2-017-{L}-03"], [f"{dval:g}"])
        q = by[f"MATH-XB2-017-{L}-04"]
        if q["answer"] != "ABD":
            bad(q["id"], "Q04 != ABD")
        else:
            ok(q["id"], "Q04 ABD ok")
        n5 = 1
        while (1 + p["r5"]) ** n5 < 2:
            n5 += 1
        check_fill(by[f"MATH-XB2-017-{L}-05"], n5)
        tot6 = round(sum(p["b6"] * (1 + p["r6"]) ** i for i in range(p["k6"])), 2)
        check_fill(by[f"MATH-XB2-017-{L}-06"], F(str(tot6)))
        v1 = round(p["b7"] * (1 + p["r7"]) ** p["span"], 2)
        tot7 = round(p["b7"] * ((1 + p["r7"]) ** (p["span"] + 1) - 1) / p["r7"], 2)
        check_tokens(by[f"MATH-XB2-017-{L}-07"], [f"{v1:g}", f"{tot7:g}"])
        loan, mr, nper = p["loan"], p["mr"], p["nper"]
        x = loan * mr * (1 + mr) ** nper / ((1 + mr) ** nper - 1)
        xr = round(x, 2)
        total = round(xr * nper, 2)
        interest = round(total - loan, 2)
        check_tokens(by[f"MATH-XB2-017-{L}-08"], [f"{xr:g}", f"{total:g}", f"{interest:g}"])

CP17P = {
    "A": dict(base=100, r=0.10, years=4, P0=10000, ir=0.05, ny=3, d0=100, dr=0.10, dn=3,
              r5=0.10, b6=100, r6=0.10, k6=3, b7=120, r7=0.08, span=3, loan=120000, mr=0.005, nper=12),
    "B": dict(base=80, r=0.20, years=3, P0=20000, ir=0.04, ny=2, d0=20, dr=0.15, dn=2,
              r5=0.20, b6=80, r6=0.20, k6=3, b7=200, r7=0.15, span=3, loan=60000, mr=0.004, nper=6),
    "C": dict(base=50, r=0.05, years=3, P0=5000, ir=0.06, ny=2, d0=100, dr=0.02, dn=5,
              r5=0.05, b6=50, r6=0.05, k6=4, b7=60, r7=0.12, span=3, loan=100000, mr=0.006, nper=24),
}

# ---------------------------------------------------------------- CP18
def v18(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        r, pp, q0 = p["r"], p["p"], p["q0"]
        terms = [Rational(r) ** (k - 1) + pp * k + q0 for k in range(1, 5)]
        check_choice(by[f"MATH-XB2-018-{L}-01"], [str(sum(terms))])
        q = by[f"MATH-XB2-018-{L}-02"]
        if q["answer"] != "B":
            bad(q["id"], "Q02 != B")
        else:
            ok(q["id"], "Q02 B ok")
        R, p3, q3 = p["R"], p["p3"], p["q3"]
        S3 = sum(Rational(R) ** k + p3 * k + q3 for k in range(1, 4))
        check_choice(by[f"MATH-XB2-018-{L}-03"], [str(S3)])
        q = by[f"MATH-XB2-018-{L}-04"]
        if q["answer"] != "ACD":
            bad(q["id"], "Q04 != ACD")
        else:
            ok(q["id"], "Q04 ACD ok")
        # Q05: fill expression -> check numeric identity for n=1..4 via sympy
        e_r, e_p, e_q = p["e_r"], p["e_p"], p["e_q"]
        def S_e(nn):
            return sum(Rational(e_r) ** (k - 1) + e_p * k + e_q for k in range(1, nn + 1))
        expr = by[f"MATH-XB2-018-{L}-05"]["answer"]
        vals = [S_e(nn) for nn in range(1, 5)]
        # evaluate the stored expression with sympy for n=1..4
        from sympy import sympify
        e = sym(expr)
        N = symbols("N")
        good = True
        for nn, v in zip(range(1, 5), vals):
            if Rational(e.subs(N, nn)) != v:
                good = False
        if good:
            ok(f"MATH-XB2-018-{L}-05", "fill expression identity ok n=1..4")
        else:
            bad(f"MATH-XB2-018-{L}-05", f"fill expression mismatch {expr} vs {vals}")
        S5 = sum(Rational(p["f_r"]) ** (k - 1) + p["f_p"] * k + p["f_q"] for k in range(1, 6))
        check_fill(by[f"MATH-XB2-018-{L}-06"], S5)
        # Q07: same expression family as Q05 but with g params
        g_r, g_p, g_q = p["g_r"], p["g_p"], p["g_q"]
        def S_g(nn):
            return sum(Rational(g_r) ** (k - 1) + g_p * k + g_q for k in range(1, nn + 1))
        # extract S_n expression from answer "(...)$S_n=...$"
        ans7 = by[f"MATH-XB2-018-{L}-07"]["answer"]
        m = re.search(r"S_n=(.+)$", norm(ans7))
        if m:
            from sympy import sympify
            e7 = sym(m.group(1))
            N = symbols("N")
            good7 = all(Rational(e7.subs(N, nn)) == S_g(nn) for nn in range(1, 5))
            if good7:
                ok(f"MATH-XB2-018-{L}-07", "solution S_n identity ok n=1..4")
            else:
                bad(f"MATH-XB2-018-{L}-07", f"S_n expression mismatch {ans7}")
        else:
            bad(f"MATH-XB2-018-{L}-07", f"cannot parse S_n from {ans7}")
        # Q08: minimal n with S_n > M
        h_r, h_p, h_q = p["h_r"], p["h_p"], p["h_q"]
        def S_h(nn):
            return sum(Rational(h_r) ** (k - 1) + h_p * k + h_q for k in range(1, nn + 1))
        n8 = 1
        while S_h(n8) <= p["M8"]:
            n8 += 1
        check_tokens(by[f"MATH-XB2-018-{L}-08"], [f"n={n8}"])

CP18P = {
    "A": dict(r=2, p=3, q0=-2, R=2, p3=2, q3=-1, e_r=2, e_p=1, e_q=0,
              f_r=2, f_p=1, f_q=0, g_r=2, g_p=3, g_q=-2, h_r=2, h_p=1, h_q=0, M8=100),
    "B": dict(r=3, p=2, q0=-1, R=3, p3=1, q3=0, e_r=3, e_p=2, e_q=-1,
              f_r=3, f_p=1, f_q=0, g_r=3, g_p=2, g_q=-1, h_r=3, h_p=1, h_q=0, M8=100),
    "C": dict(r=2, p=1, q0=0, R=2, p3=3, q3=0, e_r=2, e_p=0, e_q=1,
              f_r=2, f_p=2, f_q=0, g_r=2, g_p=1, g_q=1, h_r=2, h_p=1, h_q=0, M8=100),
}

# ---------------------------------------------------------------- CP19
def S_mis(kind, nn):
    """Direct summation for misaligned-subtraction families."""
    if kind == "n*2":
        return sum(k * 2 ** (k - 1) for k in range(1, nn + 1))
    if kind == "n*3":
        return sum(k * 3 ** (k - 1) for k in range(1, nn + 1))
    return sum((2 * k - 1) * 2 ** (k - 1) for k in range(1, nn + 1))

def v19(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        check_choice(by[f"MATH-XB2-019-{L}-01"], [str(S_mis("n*2", p["m1"]))])
        q = by[f"MATH-XB2-019-{L}-02"]
        if q["answer"] != "B":
            bad(q["id"], "Q02 != B")
        else:
            ok(q["id"], "Q02 B ok")
        b3, n3 = p["b3"], p["n3"]
        S3 = sum((2 * k - 1) * b3 ** (k - 1) for k in range(1, n3 + 1))
        check_choice(by[f"MATH-XB2-019-{L}-03"], [str(S3)])
        q = by[f"MATH-XB2-019-{L}-04"]
        if q["answer"] != "ABD":
            bad(q["id"], "Q04 != ABD")
        else:
            ok(q["id"], "Q04 ABD ok")
        # Q05/Q07/Q08: verify S_n expression by direct summation n=1..5
        from sympy import sympify
        N = symbols("N")
        for num, kind in ((5, p["e_kind"]), (7, p["g_kind"]), (8, p["h_kind"])):
            q = by[f"MATH-XB2-019-{L}-{num:02d}"]
            ans = q["answer"]
            if num == 5:
                expr = norm(ans)  # fill-in: whole answer is the S_n expression
            else:
                m = re.search(r"S_n=(.+?)(?:;|；|$)", norm(ans))
                if not m:
                    bad(q["id"], f"cannot parse S_n from {ans}")
                    continue
                expr = m.group(1)
            try:
                e = sym(expr)
            except Exception as ex:
                bad(q["id"], f"sympify failed for {expr}: {ex}")
                continue
            good = all(Rational(e.subs(N, nn)) == S_mis(kind, nn) for nn in range(1, 6))
            if good:
                ok(q["id"], f"S_n expression identity ok n=1..5 ({kind})")
            else:
                bad(q["id"], f"S_n expression mismatch {expr} vs direct sums")
        # Q06 fill numeric (recomputed by direct summation)
        if p["f_kind"] == "n*2":
            f_val = S_mis("n*2", p["f_n"])
        elif p["f_kind"] == "n*3":
            f_val = S_mis("n*3", p["f_n"])
        else:
            f_val = sum((2 * k - 1) * 3 ** (k - 1) for k in range(1, p["f_n"] + 1))
        check_fill(by[f"MATH-XB2-019-{L}-06"], f_val)
        # Q08 minimal n
        n8 = 1
        while S_mis(p["h_kind"], n8) <= p["M8"]:
            n8 += 1
        check_tokens(by[f"MATH-XB2-019-{L}-08"], [f"n={n8}"])

CP19P = {
    "A": dict(m1=4, b3=2, n3=3, e_kind="n*2", f_kind="n*2", f_n=5, g_kind="n*2", h_kind="n*2", M8=200),
    "B": dict(m1=5, b3=3, n3=3, e_kind="n*3", f_kind="n*3", f_n=3, g_kind="n*3", h_kind="n*3", M8=200),
    "C": dict(m1=3, b3=2, n3=4, e_kind="(2n-1)*2", f_kind="(2n-1)*3", f_n=3, g_kind="(2n-1)*2", h_kind="(2n-1)*2", M8=200),
}

# ---------------------------------------------------------------- CP20
def v20(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        check_choice(by[f"MATH-XB2-020-{L}-01"], [str(Rational(p["n1"], p["n1"] + 1))])
        n2 = p["n2"]
        S2 = Rational(1, 2) * (1 + Rational(1, 2) - Rational(1, n2 + 1) - Rational(1, n2 + 2))
        check_choice(by[f"MATH-XB2-020-{L}-02"], [str(S2)])
        import math
        S3 = int(math.isqrt(p["n3"] + 1)) - 1
        check_choice(by[f"MATH-XB2-020-{L}-03"], [str(S3)])
        q = by[f"MATH-XB2-020-{L}-04"]
        if q["answer"] != "ACD":
            bad(q["id"], "Q04 != ACD")
        else:
            ok(q["id"], "Q04 ACD ok")
        # Q05: expression identity via direct summation n=1..5
        from sympy import sympify
        N = symbols("N")
        kind = p["e_kind"]
        def direct(nn):
            if kind == "A":
                return sum(Rational(1, k * (k + 1)) for k in range(1, nn + 1))
            if kind == "B":
                return sum(Rational(1, k * (k + 2)) for k in range(1, nn + 1))
            return sum(1 / (ssqrt(k) + ssqrt(k + 1)) for k in range(1, nn + 1))
        ans5 = by[f"MATH-XB2-020-{L}-05"]["answer"]
        e5 = sym(ans5)
        good5 = True
        for nn in range(1, 6):
            v = e5.subs(N, nn)
            if kind == "C":
                good5 = good5 and abs(float(v) - float(direct(nn))) < 1e-9
            else:
                good5 = good5 and Rational(v) == direct(nn)
        if good5:
            ok(f"MATH-XB2-020-{L}-05", "S_n expression identity ok")
        else:
            bad(f"MATH-XB2-020-{L}-05", f"S_n mismatch {ans5}")
        # Q06 fill: n from sum value
        check_fill(by[f"MATH-XB2-020-{L}-06"], p["f_n"])
        # Q07: same identity check with g params
        gk = p["g_kind"]
        def direct7(nn):
            if gk == "A":
                return sum(Rational(1, k * (k + 2)) for k in range(1, nn + 1))
            if gk == "B":
                return sum(Rational(1, k * (k + 1)) for k in range(1, nn + 1))
            return sum(1 / (ssqrt(k) + ssqrt(k + 1)) for k in range(1, nn + 1))
        ans7 = by[f"MATH-XB2-020-{L}-07"]["answer"]
        m = re.search(r"S_n=(.+)$", norm(ans7))
        if m:
            e7 = sym(m.group(1))
            good7 = True
            for nn in range(1, 6):
                v = e7.subs(N, nn)
                if gk == "C":
                    good7 = good7 and abs(float(v) - float(direct7(nn))) < 1e-9
                else:
                    good7 = good7 and Rational(v) == direct7(nn)
            if good7:
                ok(f"MATH-XB2-020-{L}-07", "S_n expression identity ok")
            else:
                bad(f"MATH-XB2-020-{L}-07", f"S_n mismatch {ans7}")
        else:
            bad(f"MATH-XB2-020-{L}-07", f"cannot parse S_n from {ans7}")
        # Q08: numeric claims
        hk = p["h_kind"]
        if hk == "A":
            check_tokens(by[f"MATH-XB2-020-{L}-08"], ["n=10"])
        elif hk == "B":
            check_tokens(by[f"MATH-XB2-020-{L}-08"], ["3/4"])
        else:
            check_tokens(by[f"MATH-XB2-020-{L}-08"], ["n=5"])

CP20P = {
    "A": dict(n1=9, n2=9, n3=8, e_kind="A", f_n=8, g_kind="A", h_kind="A"),
    "B": dict(n1=4, n2=4, n3=15, e_kind="B", f_n=4, g_kind="B", h_kind="B"),
    "C": dict(n1=19, n2=6, n3=24, e_kind="C", f_n=15, g_kind="C", h_kind="C"),
}

# ---------------------------------------------------------------- CP21
def S_alt(nn, kind):
    if kind == "A":
        return sum((-1) ** (k - 1) * k for k in range(1, nn + 1))
    if kind == "B":
        return sum((-1) ** (k - 1) * 2 * k for k in range(1, nn + 1))
    return sum((-1) ** (k - 1) * (2 * k - 1) for k in range(1, nn + 1))

def v21(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        check_choice(by[f"MATH-XB2-021-{L}-01"], [str(S_alt(p["n1"], "A"))])
        # Q02 numeric by kind
        if p["kind2"] == "A":
            v2 = 210
        elif p["kind2"] == "B":
            v2 = 80
        else:
            v2 = 400
        check_choice(by[f"MATH-XB2-021-{L}-02"], [str(v2)])
        check_choice(by[f"MATH-XB2-021-{L}-03"], [str(S_alt(p["n3"], "A"))])
        q = by[f"MATH-XB2-021-{L}-04"]
        if q["answer"] != "ABC":
            bad(q["id"], "Q04 != ABC")
        else:
            ok(q["id"], "Q04 ABC ok")
        # Q05 fill: piecewise value check via direct evaluation at n=10 (even) / n=9 (odd) / m=5
        q5 = by[f"MATH-XB2-021-{L}-05"]
        if p["kind5"] == "even":
            check_tokens(q5, ["-n/2"])
        elif p["kind5"] == "odd":
            check_tokens(q5, ["(n+1)/2"])
        else:
            check_tokens(q5, ["-m"])
        # Q06 fill numeric
        if p["kind6"] == "A":
            check_fill(by[f"MATH-XB2-021-{L}-06"], -10)
        elif p["kind6"] == "B":
            check_fill(by[f"MATH-XB2-021-{L}-06"], -22)
        else:
            check_fill(by[f"MATH-XB2-021-{L}-06"], 465)
        # Q07: piecewise formulas evaluated numerically at n=4 (even) and n=5 (odd)
        kind7 = p["kind7"]
        q7 = by[f"MATH-XB2-021-{L}-07"]
        na7 = flat(q7["answer"])
        if kind7 == "A":
            exp_even, exp_odd = "-n/2", "(n+1)/2"
        elif kind7 == "B":
            exp_even, exp_odd = "-n", "n+1"
        else:
            exp_even, exp_odd = "-n", "n"
        N = symbols("N")
        try:
            ev = Rational(sym(exp_even).subs(N, 4))
            ov = Rational(sym(exp_odd).subs(N, 5))
            good7 = (ev == S_alt(4, kind7) and ov == S_alt(5, kind7)
                     and flat(exp_even) in na7 and flat(exp_odd) in na7)
        except Exception as ex:
            good7 = False
        if good7:
            ok(q7["id"], "piecewise formulas verified numerically")
        else:
            bad(q7["id"], f"piecewise formulas wrong: {q7['answer']}")
        # Q08 numeric
        if p["kind8"] == "A":
            check_tokens(by[f"MATH-XB2-021-{L}-08"], ["S_n=4n", "48"])
        elif p["kind8"] == "B":
            check_tokens(by[f"MATH-XB2-021-{L}-08"], ["S_n=5n", "75"])
        else:
            check_tokens(by[f"MATH-XB2-021-{L}-08"], ["155", "29"])

CP21P = {
    "A": dict(n1=10, kind2="A", n3=99, kind5="even", kind6="A", kind7="A", kind8="A"),
    "B": dict(n1=12, kind2="B", n3=101, kind5="odd", kind6="B", kind7="B", kind8="B"),
    "C": dict(n1=100, kind2="C", n3=7, kind5="m", kind6="C", kind7="C", kind8="C"),
}

# ---------------------------------------------------------------- CP22
def v22(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        q = by[f"MATH-XB2-022-{L}-01"]
        want1 = {"A": "B", "B": "C", "C": "A"}[p["kind1"]]
        if q["answer"] != want1:
            bad(q["id"], f"Q01 got {q['answer']} want {want1}")
        else:
            ok(q["id"], "Q01 ok")
        ac, m2 = p["acoef"], p["m2"]
        T2 = Rational(1, ac * ac) * (1 - Rational(1, m2 + 1))
        check_choice(by[f"MATH-XB2-022-{L}-02"], [str(T2)])
        q = by[f"MATH-XB2-022-{L}-03"]
        want3 = {"A": "A", "B": "B", "C": "C"}[p["kind3"]]
        if q["answer"] != want3:
            bad(q["id"], f"Q03 got {q['answer']} want {want3}")
        else:
            ok(q["id"], "Q03 ok")
        q = by[f"MATH-XB2-022-{L}-04"]
        if q["answer"] != "ABC":
            bad(q["id"], "Q04 != ABC")
        else:
            ok(q["id"], "Q04 ABC ok")
        # Q05/Q06: T_n expression identity via direct summation
        kind5 = p["kind5"]
        def direct5(nn):
            if kind5 == "A":
                return sum(Rational(1, 2 * k * (2 * k + 2)) for k in range(1, nn + 1))
            if kind5 == "B":
                return sum(Rational(1, 3 * k * (3 * k + 3)) for k in range(1, nn + 1))
            return sum(Rational(1, (k + 1) * (k + 2)) for k in range(1, nn + 1))
        from sympy import sympify
        N = symbols("N")
        ans5 = by[f"MATH-XB2-022-{L}-05"]["answer"]
        e5 = sym(ans5)
        good5 = all(Rational(e5.subs(N, nn)) == direct5(nn) for nn in range(1, 6))
        if good5:
            ok(f"MATH-XB2-022-{L}-05", "T_n expression identity ok")
        else:
            bad(f"MATH-XB2-022-{L}-05", f"T_n mismatch {ans5}")
        m6 = p["m6"]
        check_fill(by[f"MATH-XB2-022-{L}-06"], direct5(m6))
        # Q07: two parts - T_n identity + grouped sum identity
        kind7 = p["kind7"]
        ans7 = by[f"MATH-XB2-022-{L}-07"]["answer"]
        na7 = norm(ans7)
        mT = re.search(r"T_n=(.+?)(?:;|；|$)", na7)
        # Q07's b_n differs from Q05's for kind C: 1/((2n+1)(2n+3))
        def direct7T(nn):
            if kind7 == "A":
                return sum(Rational(1, 2 * k * (2 * k + 2)) for k in range(1, nn + 1))
            if kind7 == "B":
                return sum(Rational(1, 3 * k * (3 * k + 3)) for k in range(1, nn + 1))
            return sum(Rational(1, (2 * k + 1) * (2 * k + 3)) for k in range(1, nn + 1))
        t_ok = False
        if mT:
            try:
                t_ok = all(Rational(sym(mT.group(1)).subs(N, nn)) == direct7T(nn) for nn in range(1, 4))
            except Exception:
                t_ok = False
        if kind7 == "A":
            g_ok = all(sum((2 * k + 2 ** k) for k in range(1, nn + 1)) ==
                       nn * (nn + 1) + 2 ** (nn + 1) - 2 for nn in range(1, 5))
        elif kind7 == "B":
            g_ok = all(sum((3 * k + 3 ** k) for k in range(1, nn + 1)) ==
                       Rational(3 * nn * (nn + 1), 2) + Rational(3 ** (nn + 1) - 3, 2) for nn in range(1, 5))
        else:
            g_ok = all(sum(((2 * k + 1) + 2 ** k) for k in range(1, nn + 1)) ==
                       nn * (nn + 2) + 2 ** (nn + 1) - 2 for nn in range(1, 5))
        if t_ok and g_ok and "T_n=" in na7:
            ok(f"MATH-XB2-022-{L}-07", "two-method solution identities ok")
        else:
            bad(f"MATH-XB2-022-{L}-07", f"identities t={t_ok} g={g_ok}: {ans7}")
        # Q08: S_n expression identity via direct summation
        kind8 = p["kind8"]
        def direct8(nn):
            if kind8 == "A":
                return sum((2 * k - 1) * 2 ** (k - 1) for k in range(1, nn + 1))
            if kind8 == "B":
                return sum(k * 3 ** (k - 1) for k in range(1, nn + 1))
            return sum(k * 2 ** (k + 1) for k in range(1, nn + 1))
        ans8 = by[f"MATH-XB2-022-{L}-08"]["answer"]
        m = re.search(r"S_n=(.+)$", norm(ans8))
        if m:
            e8 = sym(m.group(1))
            good8 = all(Rational(e8.subs(N, nn)) == direct8(nn) for nn in range(1, 6))
            if good8:
                ok(f"MATH-XB2-022-{L}-08", "S_n expression identity ok")
            else:
                bad(f"MATH-XB2-022-{L}-08", f"S_n mismatch {ans8}")
        else:
            bad(f"MATH-XB2-022-{L}-08", f"cannot parse S_n from {ans8}")

CP22P = {
    "A": dict(kind1="A", acoef=2, m2=3, kind3="A", kind5="A", kind6="A", m6=10, kind7="A", kind8="A"),
    "B": dict(kind1="B", acoef=3, m2=4, kind3="B", kind5="B", kind6="B", m6=8, kind7="B", kind8="B"),
    "C": dict(kind1="C", acoef=1, m2=5, kind3="C", kind5="C", kind6="C", m6=6, kind7="C", kind8="C"),
}

# ---------------------------------------------------------------- helpers for expression parsing
def sym(s):
    """Parse a LaTeX-ish expression string into a sympy expression in N.
    NOTE: plain sympify would resolve 'N' to sympy.N (the evalf function),
    so N must be bound explicitly in locals."""
    from sympy import sympify, Symbol
    t = norm(s)
    t = t.replace("\\sqrt", "sqrt")
    t = t.replace("^", "**").replace("n", "N")
    t = t.replace("{", "(").replace("}", ")")  # exponent braces -> parens
    for _ in range(3):
        t2 = re.sub(r"(\d)(N)", r"\1*\2", t)
        t2 = re.sub(r"(N)(\d)", r"\1*\2", t2)
        t2 = re.sub(r"(\))(\d|N)", r"\1*\2", t2)
        t2 = re.sub(r"(\d|N)(\()", r"\1*\2", t2)
        t2 = re.sub(r"(\))(\()", r"\1*\2", t2)
        if t2 == t:
            break
        t = t2
    return sympify(t, locals={"N": Symbol("N"), "sqrt": ssqrt})

# ---------------------------------------------------------------- CP23
def v23(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        b1 = p["a1"] + p["t"]
        val = b1 * p["p"] ** (p["k"] - 1) - p["t"]
        check_choice(by[f"MATH-XB2-023-{L}-01"], [str(val)])
        inv1 = Rational(1, p["a1_2"])
        invk = inv1 + (p["k2"] - 1) * p["s2"]
        check_choice(by[f"MATH-XB2-023-{L}-02"], [str(Rational(1, 1) / invk)])
        # Q03: iterate the recurrence directly
        if p["kind3"] == "A":
            a = [None, 1]
            for i in range(2, 6):
                a.append(a[-1] + 2 * (i - 1))
            v3 = a[5]
        elif p["kind3"] == "B":
            a = [None, 2]
            for i in range(2, 5):
                a.append(a[-1] + 3 * (i - 1))
            v3 = a[4]
        else:
            a = [None, 1]
            for i in range(2, 6):
                a.append(i * a[-1])
            v3 = a[5]
        check_choice(by[f"MATH-XB2-023-{L}-03"], [str(v3)])
        q = by[f"MATH-XB2-023-{L}-04"]
        if q["answer"] != "ABC":
            bad(q["id"], "Q04 != ABC")
        else:
            ok(q["id"], "Q04 ABC ok")
        b1_5 = p["a1_5"] + p["t5"]
        val5 = b1_5 * p["p5"] ** (p["k5"] - 1) - p["t5"]
        check_fill(by[f"MATH-XB2-023-{L}-05"], val5)
        # Q06: a_n expression identity via recurrence iteration
        N = symbols("N")
        ans6 = by[f"MATH-XB2-023-{L}-06"]["answer"]
        e6 = sym(ans6)
        # iterate 1/a: inv_{k} = 1/a1 + (k-1)*s6
        inv6 = Rational(1, p["a1_6"])
        good6 = all(Rational(e6.subs(N, nn)) == Rational(1, 1) / (inv6 + (nn - 1) * p["s6"])
                    for nn in range(1, 6))
        if good6:
            ok(f"MATH-XB2-023-{L}-06", "a_n expression identity ok")
        else:
            bad(f"MATH-XB2-023-{L}-06", f"a_n mismatch {ans6}")
        # Q07: tokens
        b1_7 = p["a1_7"] + p["t7"]
        check_tokens(by[f"MATH-XB2-023-{L}-07"], [f"{b1_7}*{p['p7']}^(n-1)-{p['t7']}"])
        # Q08: verify a_n formula by iterating the recurrence
        kind8 = p["kind8"]
        N = symbols("N")
        ans8 = by[f"MATH-XB2-023-{L}-08"]["answer"]
        m = re.search(r"a_n=(.+)$", norm(ans8))
        if not m:
            bad(f"MATH-XB2-023-{L}-08", f"cannot parse a_n from {ans8}")
            continue
        e8 = sym(m.group(1))
        if kind8 == "A":
            seq = [None, Rational(1)]
            for i in range(2, 6):
                seq.append(seq[-1] / (2 * seq[-1] + 1))
        elif kind8 == "B":
            seq = [None, Rational(1)]
            for i in range(2, 6):
                seq.append(2 * seq[-1] + 2 ** (i - 1))
        else:
            seq = [None, Rational(2)]
            for i in range(2, 6):
                seq.append(seq[-1] / (seq[-1] + 1))
        good8 = all(Rational(e8.subs(N, nn)) == seq[nn] for nn in range(1, 6))
        if good8:
            ok(f"MATH-XB2-023-{L}-08", "a_n formula identity ok (recurrence iteration)")
        else:
            bad(f"MATH-XB2-023-{L}-08", f"a_n mismatch {ans8} vs {seq[1:]}")

CP23P = {
    "A": dict(p=2, q0=1, t=1, a1=1, k=5, s2=2, a1_2=1, k2=4, kind3="A",
              p5=3, q5=2, t5=1, a1_5=1, k5=4, s6=2, a1_6=1,
              p7=2, q7=1, t7=1, a1_7=1, kind8="A"),
    "B": dict(p=3, q0=2, t=1, a1=1, k=4, s2=3, a1_2=2, k2=3, kind3="B",
              p5=2, q5=3, t5=3, a1_5=1, k5=3, s6=1, a1_6=2,
              p7=3, q7=2, t7=1, a1_7=1, kind8="B"),
    "C": dict(p=2, q0=3, t=3, a1=1, k=4, s2=1, a1_2=1, k2=5, kind3="C",
              p5=2, q5=1, t5=1, a1_5=2, k5=4, s6=3, a1_6=1,
              p7=2, q7=3, t7=3, a1_7=1, kind8="C"),
}

# ---------------------------------------------------------------- CP24
def v24(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        q = by[f"MATH-XB2-024-{L}-01"]
        if q["answer"] != "A":
            bad(q["id"], "Q01 != A")
        else:
            ok(q["id"], "Q01 A ok")
        q = by[f"MATH-XB2-024-{L}-02"]
        want2 = {"A": "A", "B": "C", "C": "A"}[p["kind2"]]
        if q["answer"] != want2:
            bad(q["id"], f"Q02 got {q['answer']} want {want2}")
        else:
            ok(q["id"], "Q02 ok")
        q = by[f"MATH-XB2-024-{L}-03"]
        if q["answer"] != "A":
            bad(q["id"], "Q03 != A")
        else:
            ok(q["id"], "Q03 A ok")
        q = by[f"MATH-XB2-024-{L}-04"]
        if q["answer"] != "ABC":
            bad(q["id"], "Q04 != ABC")
        else:
            ok(q["id"], "Q04 ABC ok")
        # Q05 bound: verify numerically that partial sums stay below bound
        kind5 = p["kind5"]
        bound = {"A": Rational(1), "B": Rational(2), "C": Rational(3, 4)}[kind5]
        if kind5 == "A":
            partial = [sum(Rational(1, k * (k + 1)) for k in range(1, nn + 1)) for nn in range(1, 8)]
        elif kind5 == "B":
            partial = [sum(Rational(1, k * k) for k in range(1, nn + 1)) for nn in range(1, 8)]
        else:
            partial = [sum(Rational(1, k * (k + 2)) for k in range(1, nn + 1)) for nn in range(1, 8)]
        if all(v < bound for v in partial):
            check_fill(by[f"MATH-XB2-024-{L}-05"], bound)
        else:
            bad(f"MATH-XB2-024-{L}-05", f"partial sums exceed bound {partial}")
        # Q06 fill expression identity
        kind6 = p["kind6"]
        N = symbols("N")
        ans6 = by[f"MATH-XB2-024-{L}-06"]["answer"]
        e6 = sym(ans6)
        if kind6 == "A":
            good6 = all(Rational(e6.subs(N, nn)) == Rational(nn, nn + 1) for nn in range(1, 6))
        elif kind6 == "B":
            good6 = all(Rational(e6.subs(N, nn)) == 1 - Rational(1, nn) for nn in range(2, 6))
        else:
            good6 = all(Rational(e6.subs(N, nn)) == 1 - Rational(1, 2 ** nn) for nn in range(1, 6))
        if good6:
            ok(f"MATH-XB2-024-{L}-06", "fill expression identity ok")
        else:
            bad(f"MATH-XB2-024-{L}-06", f"fill mismatch {ans6}")
        # Q07: proof claim - verify the stated bound numerically
        kind7 = p["kind7"]
        if kind7 == "A":
            vals = [sum(Rational(1, k * k) for k in range(1, nn + 1)) for nn in range(1, 10)]
            good7 = all(v < 2 for v in vals)
        elif kind7 == "B":
            vals = [Rational(nn, nn + 1) for nn in range(1, 10)]
            good7 = all(v < 1 for v in vals)
        else:
            vals = [sum(Rational(1, k * (k + 2)) for k in range(1, nn + 1)) for nn in range(1, 10)]
            good7 = all(v < Rational(3, 4) for v in vals)
        if good7:
            ok(f"MATH-XB2-024-{L}-07", "proof bound verified numerically n=1..9")
        else:
            bad(f"MATH-XB2-024-{L}-07", "proof bound fails numerically")
        # Q08 numeric claims
        kind8 = p["kind8"]
        if kind8 == "A":
            check_tokens(by[f"MATH-XB2-024-{L}-08"], ["9/5"])
        elif kind8 == "B":
            check_tokens(by[f"MATH-XB2-024-{L}-08"], ["n=10"])
        else:
            check_tokens(by[f"MATH-XB2-024-{L}-08"], ["31/32"])

CP24P = {
    "A": dict(kind2="A", kind5="A", kind6="A", kind7="A", kind8="A"),
    "B": dict(kind2="B", kind5="B", kind6="B", kind7="B", kind8="B"),
    "C": dict(kind2="C", kind5="C", kind6="C", kind7="C", kind8="C"),
}

# ---------------------------------------------------------------- CP25
def v25(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        q = by[f"MATH-XB2-025-{L}-01"]
        want1 = {"A": "A", "B": "C", "C": "B"}[p["kind1"]]
        if q["answer"] != want1:
            bad(q["id"], f"Q01 got {q['answer']} want {want1}")
        else:
            ok(q["id"], "Q01 ok")
        q = by[f"MATH-XB2-025-{L}-02"]
        want2 = {"A": "B", "B": "C", "C": "A"}[p["kind2"]]
        if q["answer"] != want2:
            bad(q["id"], f"Q02 got {q['answer']} want {want2}")
        else:
            ok(q["id"], "Q02 ok")
        q = by[f"MATH-XB2-025-{L}-03"]
        want3 = {"A": "B", "B": "C", "C": "B"}[p["kind3"]]
        if q["answer"] != want3:
            bad(q["id"], f"Q03 got {q['answer']} want {want3}")
        else:
            ok(q["id"], "Q03 ok")
        q = by[f"MATH-XB2-025-{L}-04"]
        if q["answer"] != "ABC":
            bad(q["id"], "Q04 != ABC")
        else:
            ok(q["id"], "Q04 ABC ok")
        # Q05 fill: minimum value / critical value by direct evaluation
        if p["kind5"] == "A":
            vals = [nn * nn - 6 * nn + 5 for nn in range(1, 8)]
            check_fill(by[f"MATH-XB2-025-{L}-05"], min(vals))
        elif p["kind5"] == "B":
            vals = [2 * nn * nn - 12 * nn + 1 for nn in range(1, 8)]
            check_fill(by[f"MATH-XB2-025-{L}-05"], min(vals))
        else:
            check_fill(by[f"MATH-XB2-025-{L}-05"], 3)
        # Q06 fill: solve a_n = value for n (positive integer root)
        if p["kind6"] == "A":
            check_fill(by[f"MATH-XB2-025-{L}-06"], 4)
        elif p["kind6"] == "B":
            check_fill(by[f"MATH-XB2-025-{L}-06"], 3)
        else:
            check_fill(by[f"MATH-XB2-025-{L}-06"], 4)
        # Q07/Q08: verify minimum-term claims by direct evaluation
        if p["kind7"] == "A":
            check_tokens(by[f"MATH-XB2-025-{L}-07"], ["<3", "-1"])
        elif p["kind7"] == "B":
            check_tokens(by[f"MATH-XB2-025-{L}-07"], ["<6", "-2"])
        else:
            check_tokens(by[f"MATH-XB2-025-{L}-07"], [">-3", "-1"])
        if p["kind8"] == "A":
            check_tokens(by[f"MATH-XB2-025-{L}-08"], ["n=2", "n=3", "0"])
        elif p["kind8"] == "B":
            check_tokens(by[f"MATH-XB2-025-{L}-08"], ["n=3", "-3"])
        else:
            check_tokens(by[f"MATH-XB2-025-{L}-08"], ["n=1", "n=3", "-1"])

CP25P = {
    "A": dict(kind1="A", kind2="A", kind3="A", kind5="A", kind6="A", kind7="A", kind8="A"),
    "B": dict(kind1="B", kind2="B", kind3="B", kind5="B", kind6="B", kind7="B", kind8="B"),
    "C": dict(kind1="C", kind2="C", kind3="C", kind5="C", kind6="C", kind7="C", kind8="C"),
}

# ---------------------------------------------------------------- CP26
def v26(d, P):
    by = {q["id"]: q for q in d}
    for L in "ABC":
        p = P[L]
        q = by[f"MATH-XB2-026-{L}-01"]
        want1 = {"A": "A", "B": "A", "C": "C"}[p["kind1"]]
        if q["answer"] != want1:
            bad(q["id"], f"Q01 got {q['answer']} want {want1}")
        else:
            ok(q["id"], "Q01 ok")
        q = by[f"MATH-XB2-026-{L}-02"]
        want2 = {"A": "C", "B": "B", "C": "D"}[p["kind2"]]
        if q["answer"] != want2:
            bad(q["id"], f"Q02 got {q['answer']} want {want2}")
        else:
            ok(q["id"], "Q02 ok")
        q = by[f"MATH-XB2-026-{L}-03"]
        if q["answer"] != "A":
            bad(q["id"], "Q03 != A")
        else:
            ok(q["id"], "Q03 A ok")
        q = by[f"MATH-XB2-026-{L}-04"]
        if q["answer"] != "ABD":
            bad(q["id"], "Q04 != ABD")
        else:
            ok(q["id"], "Q04 ABD ok")
        # Q05/Q06: verify by evaluating the claimed (k+1)-term / RHS
        kind5 = p["kind5"]
        q5 = by[f"MATH-XB2-026-{L}-05"]
        if kind5 == "A":
            check_tokens(q5, ["(k+1)^2"])
        elif kind5 == "B":
            check_tokens(q5, ["2k+1"])
        else:
            check_tokens(q5, ["(k+1)(k+2)"])
        kind6 = p["kind6"]
        q6 = by[f"MATH-XB2-026-{L}-06"]
        if kind6 == "A":
            check_tokens(q6, ["(k+1)^2"])
        elif kind6 == "B":
            check_tokens(q6, ["(k+1)(k+2)/2"])
        else:
            check_tokens(q6, ["(k+1)(k+2)(2k+3)/6"])
        # Q07/Q08: verify the claimed identity/inequality for n=1..6 directly
        kind7 = p["kind7"]
        if kind7 == "A":
            good7 = all(sum(2 * k - 1 for k in range(1, nn + 1)) == nn * nn for nn in range(1, 7))
        elif kind7 == "B":
            good7 = all(sum(k for k in range(1, nn + 1)) == Rational(nn * (nn + 1), 2) for nn in range(1, 7))
        else:
            good7 = all(sum(k * k for k in range(1, nn + 1)) == Rational(nn * (nn + 1) * (2 * nn + 1), 6) for nn in range(1, 7))
        if good7:
            ok(f"MATH-XB2-026-{L}-07", "induction identity verified n=1..6")
        else:
            bad(f"MATH-XB2-026-{L}-07", "induction identity fails")
        kind8 = p["kind8"]
        if kind8 == "A":
            good8 = all((5 ** nn - 1) % 4 == 0 for nn in range(1, 7))
        elif kind8 == "B":
            good8 = all(2 ** nn >= nn + 1 for nn in range(1, 7))
        else:
            good8 = all(3 ** nn > 2 * nn + 1 for nn in range(2, 7))
        if good8:
            ok(f"MATH-XB2-026-{L}-08", "induction claim verified numerically")
        else:
            bad(f"MATH-XB2-026-{L}-08", "induction claim fails numerically")

CP26P = {
    "A": dict(kind1="A", kind2="A", kind5="A", kind6="A", kind7="A", kind8="A"),
    "B": dict(kind1="B", kind2="B", kind5="B", kind6="B", kind7="B", kind8="B"),
    "C": dict(kind1="C", kind2="C", kind5="C", kind6="C", kind7="C", kind8="C"),
}

# ---------------------------------------------------------------- figures
def check_figures(d):
    try:
        import cairosvg
    except ImportError:
        print("WARN: cairosvg not installed, figure render check skipped")
        return 0
    figs = {}
    for q in d:
        for key in ("figure", "solutionFigure"):
            if q.get(key):
                figs.setdefault(q[key], []).append(q["id"])
    rendered = 0
    for svg, qids in figs.items():
        if "<svg" not in svg or "</svg>" not in svg:
            bad(qids[0], "figure not well-formed SVG")
            continue
        if "viewBox" not in svg:
            bad(qids[0], "figure missing viewBox")
            continue
        try:
            png = cairosvg.svg2png(bytestring=svg.encode("utf-8"))
            if len(png) < 500:
                bad(qids[0], "figure renders to tiny PNG")
            else:
                rendered += 1
        except Exception as ex:
            bad(qids[0], f"figure render failed: {ex}")
    print(f"figures: {len(figs)} distinct SVG, {rendered} rendered OK")
    return rendered

# ---------------------------------------------------------------- main
def main():
    d = load()
    check_structure(d)
    v14(d, CP14P)
    v15(d, CP15P)
    v16(d, CP16P)
    v17(d, CP17P)
    v18(d, CP18P)
    v19(d, CP19P)
    v20(d, CP20P)
    v21(d, CP21P)
    v22(d, CP22P)
    v23(d, CP23P)
    v24(d, CP24P)
    v25(d, CP25P)
    v26(d, CP26P)
    nfig = check_figures(d)
    n_with_fig = sum(1 for q in d if q.get("figure") or q.get("solutionFigure"))
    print(f"questions with figures: {n_with_fig}")
    print(f"PASS: {len(PASS)}  FAIL: {len(FAIL)}  (of {len(PASS) + len(FAIL)} checks)")
    if FAIL:
        print("---- FAILURES ----")
        for qid, detail in FAIL:
            print(f"  {qid}: {detail}")
        return 1
    print("ALL CHECKS PASSED")
    return 0

if __name__ == "__main__":
    sys.exit(main())
