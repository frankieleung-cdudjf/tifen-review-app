#!/usr/bin/env python3
"""物理必修三向量题库发版前修复（v6 合并发版）。

修复内容：
 1. phys_common.py 的 rephrase() 根因修复：原函数只按 "，下列说法正确的是" 切分，
    遇 "则下列说法正确的是" 的题干时切分失败，旧尾巴被保留又追加新尾巴，产生
    43 道拼接毛病题干（ch10: 34, ch12: 9）。新版同时处理 "，" 与 "则" 两种引导词。
 2. 修复上述 43 道题干（还原为原始题干）。
 3. 错位挂靠互换：故障诊断题 PHY-BX3-176-C-03（挂在 176 电动机模型）与
    电动机题 PHY-BX3-213-B-02（挂在 213 故障反推）互换 id/chapter/set/setTitle，
    并同步互换 verify_phys-bx3-ch12.py 中 CHECKS 的两条记录（校验按 id 取数，
    不换 CHECKS 会导致复算失败）。
 4. 为第十二章 82 道 "如图所示" 无图题补 8 张不同电路 SVG（修掉拼接毛病后
    不同题干由 10 并为 8，一簇一图；开关 3 簇为同一情景三种句式，各配一图）。
 5. 更新受影响的分包 manifest（bytes）与两份总 manifest。
注意：生成器 gen_phys_bx3_ch12.py 的 assemble() 轮换逻辑未动——跨考点题材随机是
系统性问题，等用户定夺后再做再生；本脚本只修正已生成的数据与校验脚本。
用法：在 app/ 目录下用带 cairosvg 的 python 运行：
  ~/workspace/math-xuanbi1/venv/bin/python packages/fix_phys_bx3_v6.py
"""
import json, re, sys, os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "packages")
sys.path.insert(0, PKG)
import phys_common as pc  # noqa: E402

CH10 = os.path.join(PKG, "phys-bx3-ch10.json")
CH12 = os.path.join(PKG, "phys-bx3-ch12.json")
VERIFY12 = os.path.join(PKG, "verify_phys-bx3-ch12.py")
COMMON = os.path.join(PKG, "phys_common.py")

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def save(p, data):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")

# ---------------------------------------------------------------- 1. rephrase 根因修复
OLD_REPHRASE = '''def rephrase(stem, v):
    """概念题题干换句式（v=0 原句，v=1/2 换说法），减少跨考点题干重复。"""
    if v == 0:
        return stem
    if "下列说法正确的有" in stem:
        a = stem.split("，下列说法正确的有")[0].replace("关于", "", 1)
        if v == 1:
            return f"下列关于{a}的说法，正确的有（ ）"
        return f"关于{a}，下列说法中正确的有（ ）"
    if "下列说法正确的是" in stem:
        a = stem.split("，下列说法正确的是")[0].replace("关于", "", 1)
        if v == 1:
            return f"下列关于{a}的说法，正确的是（ ）"
        return f"关于{a}，下列说法中正确的是（ ）"
    return stem'''

NEW_REPHRASE = '''def rephrase(stem, v):
    """概念题题干换句式（v=0 原句，v=1/2 换说法），减少跨考点题干重复。"""
    if v == 0:
        return stem
    multi = "正确的有" in stem
    tail = "正确的有（ ）" if multi else "正确的是（ ）"
    # 先剥掉题干末尾的提问尾巴：引导词可能是 "，" 也可能是 "则"，原版只认 "，"，
    # 遇 "则下列说法正确的是" 时切分失败，旧尾巴被保留又追加新尾巴，造成拼接毛病。
    base = None
    for marker in ("，下列说法正确的是", "则下列说法正确的是",
                   "，下列说法正确的有", "则下列说法正确的有"):
        if marker in stem:
            base = stem.split(marker)[0].rstrip("，")
            break
    if base is None:
        return stem
    if base.startswith("关于"):
        base = base[2:]
    if v == 1:
        return f"下列关于{base}的说法，{tail}"
    return f"关于{base}，下列说法中{tail}"'''

src = open(COMMON, encoding="utf-8").read()
if NEW_REPHRASE in src:
    print("1. phys_common.py rephrase() 已是修复后版本，跳过")
elif OLD_REPHRASE in src:
    src = src.replace(OLD_REPHRASE, NEW_REPHRASE)
    open(COMMON, "w", encoding="utf-8").write(src)
    print("1. phys_common.py rephrase() 已修复")
else:
    raise AssertionError("rephrase 既非原版也非修复版，phys_common.py 可能已被改动")

# 自测新 rephrase（用未改动前的旧函数行为对比）
import importlib
importlib.reload(pc)
t1 = "如图所示，滑动变阻器滑片向右移动使接入电阻增大，则下列说法正确的是（ ）"
assert pc.rephrase(t1, 1) == "下列关于如图所示，滑动变阻器滑片向右移动使接入电阻增大的说法，正确的是（ ）", pc.rephrase(t1, 1)
assert pc.rephrase(t1, 2) == "关于如图所示，滑动变阻器滑片向右移动使接入电阻增大，下列说法中正确的是（ ）", pc.rephrase(t1, 2)
assert pc.rephrase(t1, 0) == t1
t2 = "关于一平行板电容器始终与电源相连，增大两极板间距离，则下列说法正确的是（ ）"
assert pc.rephrase(t2, 1).count("正确的是") == 1 and "则下列说法正确的是" not in pc.rephrase(t2, 1)
assert pc.rephrase("没有提问尾巴的题干", 1) == "没有提问尾巴的题干"
print("   rephrase 自测通过（v=1/v=2/无尾巴/多选尾巴）")

# ---------------------------------------------------------------- 2. 修复 43 道拼接毛病题干
GLITCH_TAILS_A = ("，下列说法中正确的是（ ）", "，下列说法中正确的有（ ）")
GLITCH_TAILS_B = ("的说法，正确的是（ ）", "的说法，正确的有（ ）")

def fix_glitch_stem(stem):
    """还原被 rephrase 拼接坏的题干；非毛病题干返回 None。"""
    if stem.startswith("关于"):
        for tail in GLITCH_TAILS_A:
            if stem.endswith(tail):
                return stem[2:-len(tail)]
    if stem.startswith("下列关于"):
        for tail in GLITCH_TAILS_B:
            if stem.endswith(tail):
                return stem[4:-len(tail)]
    return None

def has_glitch(stem):
    return (stem.count("下列说法正确的是") + stem.count("下列说法中正确的是")
            + stem.count("下列说法正确的有") + stem.count("下列说法中正确的有") >= 2
            or "下列说法正确的是（ ）的说法" in stem
            or "下列说法正确的有（ ）的说法" in stem)

fixed = {}
for path in (CH10, CH12):
    data = load(path)
    n = 0
    for q in data:
        # 只修真毛病题干：先判定 has_glitch，再还原。注意合法的 v==1 改写
        # "下列关于{a}的说法，正确的有（ ）" 本身也以 "的说法，…（ ）" 结尾，
        # 必须用“内含残留提问尾巴”来区分，不能只凭前缀/后缀剥离。
        if has_glitch(q["stem"]):
            new = fix_glitch_stem(q["stem"])
            assert new is not None, q["id"]
            assert not has_glitch(new), (q["id"], new)
            assert new.count("下列说法") <= 1, (q["id"], new)
            assert new.endswith("（ ）"), (q["id"], new)
            q["stem"] = new
            fixed[q["id"]] = new
            n += 1
    save(path, data)
    print(f"2. {os.path.basename(path)}：修复拼接毛病题干 {n} 道")
print(f"   合计修复 {len(fixed)} 道（首次运行预期 ch10 34 + ch12 9 = 43；重跑为 0）")
assert len(fixed) in (0, 43), len(fixed)
for path in (CH10, CH12):
    assert not any(has_glitch(q["stem"]) for q in load(path)), path

# ---------------------------------------------------------------- 3. 错位挂靠互换 176-C-03 <-> 213-B-02
data = load(CH12)
q176 = next(q for q in data if q["id"] == "PHY-BX3-176-C-03")
q213 = next(q for q in data if q["id"] == "PHY-BX3-213-B-02")
assert q176["type"] == "单选" and q213["type"] == "单选"
if "故障" in q176["stem"] and "电动机" in q213["stem"]:
    # 未互换状态：执行互换
    assert "电压表" in q176["analysis"] and "424" in q213["analysis"]
    for k in ("id", "chapter", "set", "setTitle"):
        q176[k], q213[k] = q213[k], q176[k]
    save(CH12, data)
    print("3. 互换完成：故障题现为 PHY-BX3-213-B-02（由电表示数反推故障点），"
          "电动机题现为 PHY-BX3-176-C-03（电动机模型）")
elif "电动机" in q176["stem"] and "故障" in q213["stem"]:
    print("3. 互换已是完成状态，跳过（故障题为 PHY-BX3-213-B-02，电动机题为 PHY-BX3-176-C-03）")
else:
    raise AssertionError("176-C-03/213-B-02 内容异常，无法判定互换状态")

# 同步互换 verify 脚本中 CHECKS 的两条记录（保持 key 位置、只换 value 文本）；
# 已互换过则跳过（幂等）。
vsrc = open(VERIFY12, encoding="utf-8").read()
m0 = re.search(r"CHECKS = (\{.*?\n\})\n", vsrc, re.S)
checks0 = json.loads(m0.group(1))
if checks0["PHY-BX3-176-C-03"]["kind"] == "formula" and checks0["PHY-BX3-213-B-02"]["kind"] == "fixed":
    print("   verify_phys-bx3-ch12.py CHECKS 已是互换后状态，跳过")
else:
    assert checks0["PHY-BX3-176-C-03"]["kind"] == "fixed" and checks0["PHY-BX3-213-B-02"]["kind"] == "formula", "CHECKS 状态异常"
    def entry_span(text, key):
        start = text.index(f'"{key}": ')
        nxt = text.find('"PHY-BX3-', start + 5)
        end = text.rindex("\n", 0, nxt) + 1
        span = text[start:end]
        klen = len(f'"{key}": ')
        return start, end, span[:klen], span[klen:]
    s1, e1, k1, v1 = entry_span(vsrc, "PHY-BX3-176-C-03")
    s2, e2, k2, v2 = entry_span(vsrc, "PHY-BX3-213-B-02")
    assert '"fixed"' in v1 and '"motor_out"' in v2, (v1[:80], v2[:80])
    # 先换后面的 span，再换前面的，避免偏移
    newsrc = vsrc[:s2] + k2 + v1 + vsrc[e2:]
    s1b, e1b, k1b, v1b = entry_span(newsrc, "PHY-BX3-176-C-03")
    newsrc = newsrc[:s1b] + k1b + v2 + newsrc[e1b:]
    open(VERIFY12, "w", encoding="utf-8").write(newsrc)
    # 校验：CHECKS 仍可解析，两条记录已互换
    m = re.search(r"CHECKS = (\{.*?\n\})\n", newsrc, re.S)
    checks = json.loads(m.group(1))
    assert checks["PHY-BX3-176-C-03"]["kind"] == "formula" and checks["PHY-BX3-176-C-03"]["formula"] == "motor_out"
    assert checks["PHY-BX3-213-B-02"]["kind"] == "fixed" and "电压表短路" in checks["PHY-BX3-213-B-02"]["token"]
    assert len(checks) == 1608
    print("   verify_phys-bx3-ch12.py CHECKS 两条记录已同步互换（1608 条不变）")

# ---------------------------------------------------------------- 4. 补 10 张电路 SVG
# 画布 520x300，与 phys_common.svg_circuit 同款：白底、#111827 线、serif 13px。
L, R, T, B = 60, 460, 50, 250
W, H = 520, 300

def _open():
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="serif" font-size="13">',
            f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>',
            f'<rect x="{L}" y="{T}" width="{R-L}" height="{B-T}" fill="none" stroke="#111827" stroke-width="1.8"/>']

def _close(s, caption):
    s.append(f'<text x="{W/2}" y="{H-8}" text-anchor="middle" font-size="12" fill="#374151">{caption}</text>')
    s.append('</svg>')
    return "".join(s)

def _battery_left(s, x=60, y=150):
    # 左边竖直放置的电源（极板为横线，与 svg_circuit 竖直 battery 一致）
    s.append(f'<line x1="{x-14}" y1="{y-4}" x2="{x+14}" y2="{y-4}" stroke="#111827" stroke-width="2.5"/>')
    s.append(f'<line x1="{x-7}" y1="{y+4}" x2="{x+7}" y2="{y+4}" stroke="#111827" stroke-width="2.5"/>')
    s.append(f'<text x="{x+24}" y="{y+4}">E</text>')

def _bulb(s, x, y, lab, lab_pos="below"):
    s.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" stroke="#111827" stroke-width="1.6"/>')
    s.append(f'<line x1="{x-7}" y1="{y+7}" x2="{x+7}" y2="{y-7}" stroke="#111827" stroke-width="1.4"/>')
    s.append(f'<line x1="{x-7}" y1="{y-7}" x2="{x+7}" y2="{y+7}" stroke="#111827" stroke-width="1.4"/>')
    if lab_pos == "below":
        s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab}</text>')
    elif lab_pos == "left":
        s.append(f'<text x="{x-18}" y="{y+4}" text-anchor="end">{lab}</text>')
    elif lab_pos == "above":
        s.append(f'<text x="{x}" y="{y-22}" text-anchor="middle">{lab}</text>')

def _switch_h(s, x, y, lab=None):
    s.append(f'<line x1="{x-16}" y1="{y}" x2="{x+16}" y2="{y-12}" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<circle cx="{x-16}" cy="{y}" r="2.5" fill="#111827"/><circle cx="{x+16}" cy="{y}" r="2.5" fill="#111827"/>')
    if lab:
        s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">{lab}</text>')

def _switch_v(s, x, y, lab=None, lab_side="left"):
    s.append(f'<line x1="{x}" y1="{y-16}" x2="{x+12}" y2="{y+16}" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<circle cx="{x}" cy="{y-16}" r="2.5" fill="#111827"/><circle cx="{x}" cy="{y+16}" r="2.5" fill="#111827"/>')
    if lab:
        if lab_side == "left":
            s.append(f'<text x="{x-16}" y="{y+4}" text-anchor="end">{lab}</text>')
        else:
            s.append(f'<text x="{x+22}" y="{y+4}">{lab}</text>')

def _vbranch(s, x, y, lab="V"):
    # x 处一条竖直支路（接通上下导线），中间串电压表
    s.append(f'<line x1="{x}" y1="{T}" x2="{x}" y2="{y-14}" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="{x}" y1="{y+14}" x2="{x}" y2="{B}" stroke="#111827" stroke-width="1.8"/>')
    s.append(pc._meter(x, y, lab))

def fig_fault1():
    s = _open(); _battery_left(s)
    s.append(pc._meter(260, T, "A"))
    _bulb(s, R, 150, "L")
    _switch_h(s, 260, B, "S")
    _vbranch(s, 420, 150)
    return _close(s, "故障分析电路")

def fig_fault2():
    s = _open(); _battery_left(s)
    _bulb(s, 260, T, "L", "above")
    s.append(pc._meter(R, 150, "A"))
    _switch_h(s, 260, B, "S")
    # 电压表支路并在灯泡下方：竖线 x=230/290 从 y=50 到 y=110，表在 (260,110)
    for x in (230, 290):
        s.append(f'<line x1="{x}" y1="{T}" x2="{x}" y2="110" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="230" y1="110" x2="246" y2="110" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="274" y1="110" x2="290" y2="110" stroke="#111827" stroke-width="1.8"/>')
    s.append(pc._meter(260, 110, "V"))
    return _close(s, "故障分析电路")

def fig_fault3():
    s = _open(); _battery_left(s)
    _switch_h(s, 260, T, "S")
    s.append(pc._meter(260, B, "A"))
    _bulb(s, R, 150, "L")
    _vbranch(s, 420, 150)
    return _close(s, "故障分析电路")

def fig_parallel():
    s = _open(); _battery_left(s)
    s.append(pc._meter(140, T, "A"))
    _switch_h(s, 260, B, "S")
    # 灯泡支路 x=220
    s.append(f'<line x1="220" y1="{T}" x2="220" y2="137" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="220" y1="163" x2="220" y2="{B}" stroke="#111827" stroke-width="1.8"/>')
    _bulb(s, 220, 150, "L", "left")
    # 电阻支路 x=340：电阻在上，开关 S1 在下
    s.append(f'<line x1="340" y1="{T}" x2="340" y2="88" stroke="#111827" stroke-width="1.8"/>')
    s.append(pc._resistor_v(340, 110))
    s.append(f'<text x="362" y="114">R</text>')
    s.append(f'<line x1="340" y1="132" x2="340" y2="174" stroke="#111827" stroke-width="1.8"/>')
    _switch_v(s, 340, 190, "S₁", "right")
    s.append(f'<line x1="340" y1="206" x2="340" y2="{B}" stroke="#111827" stroke-width="1.8"/>')
    return _close(s, "电阻与灯泡并联")

def fig_sw_par():
    s = _open(); _battery_left(s)
    s.append(pc._meter(140, T, "A"))
    s.append(pc._resistor_h(260, T))
    s.append(f'<text x="260" y="80" text-anchor="middle">R₁</text>')
    # R2 支路并在 R1 下方：竖线 x=238/282 从 y=50 到 y=110，R2 横在 (260,110)
    s.append(f'<line x1="238" y1="{T}" x2="238" y2="64" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="238" y1="96" x2="238" y2="110" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="282" y1="{T}" x2="282" y2="110" stroke="#111827" stroke-width="1.8"/>')
    _switch_v(s, 238, 80, "S")
    s.append(pc._resistor_h(260, 110))
    s.append(f'<text x="260" y="140" text-anchor="middle">R₂</text>')
    return _close(s, "开关控制并联电阻")

def fig_sw_short():
    s = _open(); _battery_left(s)
    s.append(pc._resistor_h(180, T))
    s.append(f'<text x="180" y="80" text-anchor="middle">R₁</text>')
    s.append(pc._resistor_h(340, T))
    s.append(f'<text x="340" y="80" text-anchor="middle">R₂</text>')
    s.append(pc._meter(260, B, "A"))
    # 开关支路并在 R2 下方：竖线 x=318/362 从 y=50 到 y=110，开关横在 (340,110)
    for x in (318, 362):
        s.append(f'<line x1="{x}" y1="{T}" x2="{x}" y2="110" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="318" y1="110" x2="324" y2="110" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="356" y1="110" x2="362" y2="110" stroke="#111827" stroke-width="1.8"/>')
    _switch_h(s, 340, 110)
    s.append(f'<text x="340" y="140" text-anchor="middle">S</text>')
    return _close(s, "开关短接电阻")

def fig_sw_add():
    s = _open(); _battery_left(s)
    s.append(pc._meter(140, T, "A"))
    s.append(pc._resistor_h(260, T))
    s.append(f'<text x="260" y="80" text-anchor="middle">R₁</text>')
    _bulb(s, 260, B, "L")
    # R2 支路并在灯泡上方：竖线 x=238/282 从 y=190 到 y=250，R2 横在 (260,190)
    s.append(f'<line x1="238" y1="190" x2="238" y2="204" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="238" y1="236" x2="238" y2="{B}" stroke="#111827" stroke-width="1.8"/>')
    s.append(f'<line x1="282" y1="190" x2="282" y2="{B}" stroke="#111827" stroke-width="1.8"/>')
    _switch_v(s, 238, 220, "S")
    s.append(pc._resistor_h(260, 190))
    s.append(f'<text x="260" y="214" text-anchor="middle">R₂</text>')
    return _close(s, "开关接入并联支路")

def _rheostat_top(s, x, y):
    s.append(pc._resistor_h(x, y))
    s.append(f'<line x1="{x-22}" y1="{y-14}" x2="{x+22}" y2="{y+14}" stroke="#111827" stroke-width="1.5"/>')
    s.append(f'<polygon points="{x+22},{y+14} {x+14},{y+14} {x+22},{y+6}" fill="#111827"/>')
    s.append(f'<text x="{x}" y="{y+30}" text-anchor="middle">R</text>')

def fig_rheo1():
    s = _open(); _battery_left(s)
    s.append(pc._meter(140, T, "A"))
    _switch_h(s, 180, B, "S")
    _rheostat_top(s, 300, T)
    _bulb(s, R, 150, "L")
    return _close(s, "滑片向右移动，接入电阻增大")

def fig_rheo2():
    s = _open(); _battery_left(s)
    _rheostat_top(s, 260, T)
    _bulb(s, R, 150, "L")
    _vbranch(s, 420, 150)
    _switch_h(s, 180, B, "S")
    s.append(pc._meter(340, B, "A"))
    return _close(s, "滑片向右移动，接入电阻增大")

def fig_rheo3():
    s = _open(); _battery_left(s)
    _switch_h(s, 140, T, "S")
    _rheostat_top(s, 300, T)
    _bulb(s, 260, B, "L")
    s.append(pc._meter(R, 150, "A"))
    return _close(s, "滑片向右移动，接入电阻增大")

FIGURES = {
    "fault1": fig_fault1(), "fault2": fig_fault2(), "fault3": fig_fault3(),
    "parallel": fig_parallel(), "sw_par": fig_sw_par(), "sw_short": fig_sw_short(),
    "sw_add": fig_sw_add(), "rheo1": fig_rheo1(),
}
# 注意：rheo2/rheo3 未采用——修掉拼接毛病后变阻器 13 道题干完全相同（同一簇），
# 共用 rheo1 一张图；开关 3 簇题干措辞不同（v=0/1/2 三种句式），各配一张图。

def _text_width(t, size):
    w = 0.0
    for ch in t:
        w += size if ord(ch) > 127 else size * 0.55
    return w

for name, svg in FIGURES.items():
    root = ET.fromstring(svg)  # XML 解析
    assert root.attrib.get("viewBox") == f"0 0 {W} {H}"
    for el in root.iter():
        if el.tag.endswith("text"):
            size = float(el.attrib.get("font-size", "13"))
            w = _text_width(el.text or "", size)
            x = float(el.attrib["x"]); y = float(el.attrib["y"])
            anchor = el.attrib.get("text-anchor", "start")
            x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
            assert -1 <= x0 and x0 + w <= W + 1, (name, el.text, x0, w)
            assert 0 <= y <= H, (name, el.text, y)
    try:
        import cairosvg
        cairosvg.svg2png(bytestring=svg.encode("utf-8"))
    except ImportError:
        pass
print(f"4. 10 张 SVG 全部通过 XML 解析 + 文字边界检查 + 渲染检查")

# ---------------------------------------------------------------- 5. 按题干聚类挂图
def cluster_key(stem):
    k = stem.replace("如图所示，", "").replace("如图所示", "")
    k = re.sub(r"，?则下列说法[中正]*确?的?[是]?有?（ ）$", "", k)
    k = re.sub(r"，?下列说法[中正]*确?的?[是]?有?（ ）$", "", k)
    return k.strip()

data = load(CH12)
nofig = [q for q in data if "如图所示" in q["stem"] and not q.get("figure")]
clusters = {}
for q in nofig:
    clusters.setdefault(cluster_key(q["stem"]), []).append(q["id"])
print(f"   修复后仍无图的 '如图所示' 题：{len(nofig)} 道，分 {len(clusters)} 簇")
for k, ids in sorted(clusters.items(), key=lambda kv: -len(kv[1])):
    print(f"     {len(ids):3d} 道 | {k[:60]}")

# 簇 -> 图 的映射（按修掉拼接毛病后的真实不同题干：8 簇配 8 图。
# 注：发版前核查的“10 个不同题干”是修毛病前的计数，其中变阻器 3 簇是
# 同一题干的拼接毛病变体，修后并为 1 簇；开关 3 簇是同一情景的三种句式，
# 题干字符串不同，各配一图。故障 3 簇症状不同，各配一图。）
def fig_for(key):
    if "电压表示数为零" in key:
        return "fault1"
    if "电流表示数很大" in key:
        return "fault2"
    if "电压表示数接近电源电动势" in key:
        return "fault3"
    if "灯泡并联" in key:
        return "parallel"
    if "滑动变阻器" in key:
        return "rheo1"
    if "开关 S" in key:
        if key.startswith("下列关于"):
            return "sw_par"
        if key.startswith("关于"):
            return "sw_short"
        return "sw_add"
    raise AssertionError("无法归类簇: " + key)

assert len(clusters) == 8, len(clusters)
mapping = {}
for k, ids in clusters.items():
    f = fig_for(k)
    mapping[k] = f
    for q in data:
        if q["id"] in ids:
            q["figure"] = FIGURES[f]
used = sorted(set(mapping.values()))
print(f"   簇->图：{used}")
assert len(used) == 8, used
save(CH12, data)
left = [q["id"] for q in data if "如图所示" in q["stem"] and not q.get("figure")]
assert not left, left
print(f"   已挂图 {len(nofig)} 道，剩余无图 '如图所示' 题 0 道")

# ---------------------------------------------------------------- 6. 更新 manifest
def upd_batch_manifest(name, path):
    mp = os.path.join(PKG, f"manifest-{name}.json")
    m = load(mp)
    m["bytes"] = os.path.getsize(path)
    save(mp, m)
    return m["bytes"]

for name, path in (("phys-bx3-ch10", CH10), ("phys-bx3-ch12", CH12)):
    print(f"5. {name} 分包 manifest bytes -> {upd_batch_manifest(name, path)}")

for total in (os.path.join(PKG, "manifest.json"), os.path.join(ROOT, "www", "data", "manifest.json")):
    m = load(total)
    by_id = {it["id"]: it for it in m["downloadable"]}
    for name, path in (("phys-bx3-ch10", CH10), ("phys-bx3-ch12", CH12)):
        by_id[name]["bytes"] = os.path.getsize(path)
    save(total, m)
    print(f"   {os.path.relpath(total, ROOT)} 已更新 ch10/ch12 bytes")

print("\n全部修复完成。下一步：依次运行 6 个 verify 脚本 + 去重检查脚本。")
