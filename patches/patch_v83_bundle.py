#!/usr/bin/env python3
"""PATCH-V8-3 bundle: copy 2022-2026 major-volume papers into www/papers/ (offline)
and tag index entries with "local" in BOTH index copies.
Major volumes: 新高考I/II卷, 全国甲/乙卷, 北京/上海/天津/浙江/山东/广东 (178 entries).
2017-2021 + other provinces stay on-demand via GitHub raw.
"""
import json, os, shutil

APP = "/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app"
MAJOR = {"新高考I卷", "新高考II卷", "全国甲卷", "全国乙卷", "北京", "上海", "天津", "浙江", "山东", "广东"}

idx_path = os.path.join(APP, "packages/papers-index.json")
idx = json.load(open(idx_path, encoding="utf-8"))
sel = [e for e in idx if 2022 <= e["year"] <= 2026 and e["province"] in MAJOR]
print("selected entries:", len(sel))

copied = 0
total = 0
missing = []
for e in sel:
    src = os.path.join(APP, "papers", str(e["year"]), e["filename"])
    dst = os.path.join(APP, "www/papers", str(e["year"]), e["filename"])
    if not os.path.exists(src):
        missing.append(src)
        continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
        shutil.copy2(src, dst)
        copied += 1
    total += os.path.getsize(dst)
    e["local"] = "papers/%d/%s" % (e["year"], e["filename"])

print("copied/updated files:", copied, "total bundled paper bytes:", total, "=", round(total / 1e6, 1), "MB")
print("missing:", missing)
json.dump(idx, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# www/data/papers-index.json: same tagging by filename
idx2_path = os.path.join(APP, "www/data/papers-index.json")
idx2 = json.load(open(idx2_path, encoding="utf-8"))
by_fn = {}
for e in sel:
    by_fn[e["filename"]] = e["local"]
n2 = 0
for e in idx2:
    if e.get("filename") in by_fn:
        e["local"] = by_fn[e["filename"]]
        n2 += 1
json.dump(idx2, open(idx2_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("tagged in www/data/papers-index.json:", n2, "| index2 total:", len(idx2))

# verify byte-identical
bad = 0
for e in sel:
    a = os.path.join(APP, "papers", str(e["year"]), e["filename"])
    b = os.path.join(APP, "www/papers", str(e["year"]), e["filename"])
    if not os.path.exists(b) or os.path.getsize(a) != os.path.getsize(b):
        bad += 1
print("byte-size mismatches:", bad)
print("www/ total now:", sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(os.path.join(APP, "www")) for f in fs) / 1e6, "MB")
