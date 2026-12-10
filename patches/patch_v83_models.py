#!/usr/bin/env python3
"""PATCH-V8-3 models: accordion inline expansion + universal dynamic sim engine +
per-kind animation overlays + electrochemistry lab (galvanic/electrolysis/neutralization).
Applies to ~/workspace/goals/xinjiang-gaokao-physics-tutoring/app/www/index.html
"""
import io

P = "/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app/www/index.html"
s = io.open(P, encoding="utf-8").read()
orig_len = len(s)
n = [0]

def rep(old, new, must=1):
    c = s.count(old)
    assert c == must, "anchor count %d != %d for: %r" % (c, must, old[:100])
    globals()["s"] = s.replace(old, new)
    n[0] += 1

# ---------- A1. DEMO_STATE: openKey / anim / lab ----------
rep('var DEMO_STATE = { subject: "math", grade: "全部", tab: "models", query: "", current: null, raf: 0, three: null, sim: null };',
    'var DEMO_STATE = { subject: "math", grade: "全部", tab: "models", query: "", current: null, raf: 0, three: null, sim: null, openKey: null, anim: null, animLast: null, animPhase: null, lab: null, _diagDrawn: false };')

# ---------- A2. 详情宿主从底部移走：改为手风琴内联 ----------
rep('<div id="g-demo-list"></div>\n<div id="g-demo-detail" style="margin-top:4px"></div>',
    '<div id="g-demo-list"></div>')

# ---------- A3. demoRender：行包 rowwrap + 内联详情宿主 + 打开后回填 ----------
rep('''  if (DEMO_STATE.tab === "papers"){
    host.innerHTML = ''',
'''  if (DEMO_STATE.tab === "papers"){
    DEMO_STATE.openKey = null;
    host.innerHTML = ''')
rep('''      hh += '<div class="g-card g-demo-item" style="display:flex;align-items:center;gap:10px;cursor:pointer" data-demo-pack-dl="' + esc(m.pack) + '">'
''',
'''      hh += '<div class="g-demo-rowwrap" data-demo-rowwrap="' + esc(m.kind + ":" + m.id) + '">';
      hh += '<div class="g-card g-demo-item" style="display:flex;align-items:center;gap:10px;cursor:pointer" data-demo-pack-dl="' + esc(m.pack) + '">'
''')
rep('''      hh += '<button type="button" class="g-card g-demo-item" data-demo-open="' + m.kind + ":" + m.id + '">'
''',
'''      hh += '<div class="g-demo-rowwrap" data-demo-rowwrap="' + esc(m.kind + ":" + m.id) + '">';
      hh += '<button type="button" class="g-card g-demo-item" data-demo-open="' + m.kind + ":" + m.id + '">'
''')
rep(''' + '<span style="flex:none;font-size:13px;color:var(--blue,#0a84ff);font-weight:600">打开</span><span class="g-chev">›</span></button>';
    }
  });
  host.innerHTML = hh;''',
''' + '<span style="flex:none;font-size:13px;color:var(--blue,#0a84ff);font-weight:600">打开</span><span class="g-chev">›</span></button>';
    }
    if (DEMO_STATE.openKey === (m.kind + ":" + m.id)) hh += '<div class="g-demo-inline" id="g-demo-detail"></div>';
    hh += '</div>';
  });
  host.innerHTML = hh;
  if (DEMO_STATE.openKey){ var _ok = list.some(function(x){ return (x.kind + ":" + x.id) === DEMO_STATE.openKey; }); if (_ok) demoOpenFill(DEMO_STATE.openKey); else DEMO_STATE.openKey = null; }''')

# ---------- A4. 点击行：手风琴切换（同行收起 / 异行原位展开 + 滚动到视口） ----------
rep('''if (dmOpen){ var kv = dmOpen.getAttribute("data-demo-open").split(":"); demoOpen(kv[0], kv[1]); return;}''',
'''if (dmOpen){ var kv = dmOpen.getAttribute("data-demo-open").split(":"); var dkey = kv[0] + ":" + kv.slice(1).join(":");
  if (DEMO_STATE.openKey === dkey){ DEMO_STATE.openKey = null; demoStopAll(); demoRender(); }
  else { DEMO_STATE.openKey = dkey; demoRender(); var rw = document.querySelector('[data-demo-rowwrap="' + dkey + '"]'); if (rw) rw.scrollIntoView({ block: "start" }); }
  return;}''')
rep('''if (dmBack){ demoStopAll(); var dd = $("g-demo-detail"); if (dd) dd.innerHTML = ""; demoRender(); window.scrollTo(0, 0); return;}''',
'''if (dmBack){ DEMO_STATE.openKey = null; demoStopAll(); demoRender(); return;}''')

# ---------- A5. closeDemoView / demoStopAll 清理 ----------
rep('''function closeDemoView(){
  demoStopAll();''',
'''function closeDemoView(){
  DEMO_STATE.openKey = null;
  demoStopAll();''')
rep('''function demoStopAll(){
  if (DEMO_STATE.raf){ try { cancelAnimationFrame(DEMO_STATE.raf); } catch (e) {} DEMO_STATE.raf = 0; }''',
'''function demoStopAll(){
  if (DEMO_STATE.anim){ DEMO_STATE.anim.running = false; if (DEMO_STATE.anim.raf){ try { cancelAnimationFrame(DEMO_STATE.anim.raf); } catch (e) {} } DEMO_STATE.anim = null; }
  if (DEMO_STATE.lab){ DEMO_STATE.lab.running = false; if (DEMO_STATE.lab.raf){ try { cancelAnimationFrame(DEMO_STATE.lab.raf); } catch (e) {} } DEMO_STATE.lab = null; }
  DEMO_STATE.animPhase = null; DEMO_STATE._diagDrawn = false;
  if (DEMO_STATE.raf){ try { cancelAnimationFrame(DEMO_STATE.raf); } catch (e) {} DEMO_STATE.raf = 0; }''')

# ---------- A6. demoDetailShell：通用动态演示条（phys2 除外，自带仿真条） ----------
rep('''function demoDetailShell(meta, innerHTML){''',
'''function demoDetailShell(meta, innerHTML, opts){''')
rep('''    + innerHTML
    + '<div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap">''',
'''    + innerHTML
    + ((!opts || !opts.noSimBar) ? demoSimBarHTML(meta) : "")
    + '<div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap">' ''')
rep('''只模拟本模型这一种情形，不宣称通用物理引擎；调参数后点“开始模拟”，静态类模型调参即实时重绘。</p>');''',
'''只模拟本模型这一种情形，不宣称通用物理引擎；调参数后点“开始模拟”，静态类模型调参即实时重绘。</p>', { noSimBar: true });''')

# ---------- A7. 通用动态演示引擎 + demoOpenFill（插在圆锥曲线段之前） ----------
rep('''/* ---------- 圆锥曲线 ---------- */''',
'''/* ================= PATCH-V8-3: 通用动态演示引擎 =================
 * 质量标尺（用户 2026-12-11 要求）：每个模型 >=2 个可交互控件 + 1 个动态过程 + 1 个实时读数；
 * 详情紧贴所点行下方手风琴展开；电化学实验台按 @看见化学 互动课件标准做（开关/电流表/电子离子流动）。 */
function demoSimBarHTML(meta){
  return '<div class="g-simbar">'
    + '<button class="g-btn small" type="button" data-demo-anim-play>▶ 播放</button>'
    + '<button class="g-btn ghost small" type="button" data-demo-anim-pause>⏸ 暂停</button>'
    + '<button class="g-btn ghost small" type="button" data-demo-anim-reset>↺ 重置</button>'
    + '<label class="fx-pl" style="margin:0">速度 <input type="range" id="g-demo-anim-speed" min="0.25" max="3" step="0.25" value="1"><span id="g-demo-anim-speed-val">1×</span></label>'
    + '</div><div class="g-sim-live" id="g-demo-sim-live"></div><div class="g-sim-phenom" id="g-demo-sim-phenom"></div>';
}
function demoOpenFill(key){ var kv = String(key || "").split(":"); if (kv.length < 2) return; try { demoOpen(kv[0], kv.slice(1).join(":")); } catch (e) { try { localStorage.setItem("tifen-js-err-v1", JSON.stringify({ at: Date.now(), where: "demoOpen:" + key, msg: String((e && e.message) || e) })); } catch (e2) {} toast("该模型打开失败，已记录"); return; } if (typeof demoAnimInit === "function") demoAnimInit(); }
function demoAnimSetText(id, html){ var el = $(id); if (el) el.innerHTML = html; }
function demoAnimInit(){ var cur = DEMO_STATE.current; if (!cur) return; if (!DEMO_STATE.anim) DEMO_STATE.anim = { t: 0, speed: 1, running: false, raf: 0, last: 0, lastMathDraw: -1 }; DEMO_STATE.anim.t = 0; DEMO_STATE.anim.running = false; demoAnimFrame(0); }
function demoAnimStart(){ var cur = DEMO_STATE.current; if (!cur) return; var a = DEMO_STATE.anim || (DEMO_STATE.anim = { t: 0, speed: 1, running: false, raf: 0, last: 0, lastMathDraw: -1 }); if (a.running) return; a.running = true; a.last = performance.now(); demoAnimSetText("g-demo-sim-phenom", "▶ 播放中：调参数，画面会立即跟着动。"); function tick(now){ if (!DEMO_STATE.anim || !DEMO_STATE.anim.running) return; var dt = Math.min(0.05, (now - a.last) / 1000) * a.speed; a.last = now; a.t += dt; demoAnimFrame(a.t); a.raf = requestAnimationFrame(tick); } a.raf = requestAnimationFrame(tick); }
function demoAnimStop(){ if (DEMO_STATE.anim){ DEMO_STATE.anim.running = false; if (DEMO_STATE.anim.raf){ try { cancelAnimationFrame(DEMO_STATE.anim.raf); } catch (e) {} DEMO_STATE.anim.raf = 0; } } demoAnimSetText("g-demo-sim-phenom", "⏸ 已暂停：画面停在当前状态，调参数后点 ▶ 继续。"); }
function demoAnimReset(){ var a = DEMO_STATE.anim; if (a){ a.t = 0; a.lastMathDraw = -1; } DEMO_STATE.animPhase = null; DEMO_STATE._diagDrawn = false; demoAnimFrame(0); demoAnimSetText("g-demo-sim-phenom", "↺ 已重置到初始状态。"); }
function demoAnimFrame(t){
  var cur = DEMO_STATE.current; if (!cur) return; var k = cur.kind, a = DEMO_STATE.anim;
  if (k === "math"){ if (!a || t - (a.lastMathDraw == null ? -1 : a.lastMathDraw) >= 0.05){ demoDrawMath(); if (a) a.lastMathDraw = t; } var L = DEMO_STATE.animLast; demoAnimSetText("g-demo-sim-live", (a && a.running && L) ? ("动点沿曲线移动：x = " + L.x.toFixed(2) + "，y = f(x) = " + (isFinite(L.y) ? L.y.toFixed(2) : "—") + " · 调 A/B/C/D 看曲线实时变形") : "调上方滑杆，曲线与特征点实时变化；点 ▶ 播放，看动点沿曲线移动。"); }
  else if (k === "conic"){ demoDrawConic(); var L2 = DEMO_STATE.animLast; demoAnimSetText("g-demo-sim-live", (a && a.running && L2) ? ("动点沿曲线运动：当前点 (" + L2.x.toFixed(2) + ", " + L2.y.toFixed(2) + ") · 调参数看图形实时变形") : "调上方参数，图形与特征数据实时变化；点 ▶ 播放，看动点沿曲线运动。"); }
  else if (k === "solid"){ demoAnimRotate3D(t); demoAnimSetText("g-demo-sim-live", "立体图形持续旋转：调参数改尺寸，隐藏棱用虚线效果表示，顶点字母见下方特征；拖动可手动旋转。"); }
  else if (k === "vector"){ demoDrawVector(); demoAnimSetText("g-demo-sim-live", "调上方参数，向量与合成结果实时变化；点 ▶ 播放，看合向量由 0 增长到完整长度的动画。"); }
  else if (k === "chart"){ demoDrawChart(); var cv = $("g-demo-canvas"); if (cv){ var cx2 = cv.getContext("2d"); if (cx2){ var sx = 60 + ((t % 4) / 4) * (cv.width - 90); cx2.strokeStyle = "#E8734A"; cx2.setLineDash([4, 4]); cx2.lineWidth = 1.5; cx2.beginPath(); cx2.moveTo(sx, 20); cx2.lineTo(sx, cv.height - 50); cx2.stroke(); cx2.setLineDash([]); } } demoAnimSetText("g-demo-sim-live", "橙色扫描线从左向右扫过图表：调上方参数，图表实时重绘。"); }
  else if (k === "diagram"){ demoAnimDiagram(t); }
  else if (k === "mol" || k === "reaction"){ demoAnimMol(t); }
  else if (k === "chem"){ demoAnimChem(t); }
}
function demoAnimRotate3D(t){ var th = DEMO_STATE.three; if (th && th.scene && th.renderer){ try { th.scene.rotation.y = t * 0.5; th.renderer.render(th.scene, th.camera); } catch (e) {} } }
function demoAnimDiagram(t){
  var cur = DEMO_STATE.current; if (!cur || cur.kind !== "diagram") return; var meta = cur.meta, d = meta.data || {};
  var arr = d.phases || d.steps || []; if (!arr.length) return;
  var idx = Math.floor(t / 2) % arr.length;
  if (DEMO_STATE.animPhase !== idx || !DEMO_STATE._diagDrawn){ DEMO_STATE.animPhase = idx; demoDrawDiagram(); DEMO_STATE._diagDrawn = true; }
  var next = arr[(idx + 1) % arr.length];
  demoAnimSetText("g-demo-sim-live", "当前阶段 " + (idx + 1) + " / " + arr.length + "：" + esc(arr[idx]));
  demoAnimSetText("g-demo-sim-phenom", "▶ 播放中：阶段每 2 秒自动推进，下一步是「" + esc(next) + "」；也可直接拖动上方阶段滑杆跳转。");
}
function demoAnimMol(t){
  demoAnimRotate3D(t);
  var cur = DEMO_STATE.current; if (!cur) return; var meta = cur.meta, d = meta.data || {};
  var atoms = d.atoms || [], bonds = d.bonds || [];
  var legend = {}; atoms.forEach(function(a){ legend[a[0]] = 1; });
  var leg = Object.keys(legend).map(function(el){ var c = DEMO_MOL_COLORS[el] || 0x9e9e9e; return '<span style="color:#' + ("000000" + c.toString(16)).slice(-6) + '">●</span> ' + el; }).join(" · ");
  var angleTxt = "";
  if (atoms.length >= 3){ var A = atoms[0], B = atoms[1], C = atoms[2]; var v1 = [B[1] - A[1], B[2] - A[2], B[3] - A[3]], v2 = [C[1] - A[1], C[2] - A[2], C[3] - A[3]]; var dot = v1[0] * v2[0] + v1[1] * v2[1] + v1[2] * v2[2]; var n1 = Math.sqrt(v1[0] * v1[0] + v1[1] * v1[1] + v1[2] * v1[2]), n2 = Math.sqrt(v2[0] * v2[0] + v2[1] * v2[1] + v2[2] * v2[2]); if (n1 > 0 && n2 > 0){ var ang = Math.acos(Math.max(-1, Math.min(1, dot / (n1 * n2)))) * 180 / Math.PI; angleTxt = " · 键角约 " + ang.toFixed(1) + "°"; } }
  demoAnimSetText("g-demo-sim-live", "原子 " + atoms.length + " 个 · 化学键 " + bonds.length + " 条" + angleTxt + "<br>图例：" + (leg || "—"));
  demoAnimSetText("g-demo-sim-phenom", "▶ 分子持续旋转：拖动可手动旋转、双指捏合缩放；调上方参数，结构实时变化。");
}
var DEMO_CHEM_FACTS = { nacl: "Na⁺ : Cl⁻ = 1 : 1 · 配位数 6 · 离子晶体，硬而脆", ch4: "键角 109°28′ · 正四面体 · 非极性分子", nh3: "键角 107° · 三角锥 · 有一对孤电子对 · 极性分子", h2o: "键角约 104.5° · V 形 · 极性分子", co2: "键角 180° · 直线形 · 非极性分子", diamond: "每个 C 与 4 个 C 以共价键结合 · 空间网状结构 · 硬度大" };
function demoAnimChem(t){
  demoAnimRotate3D(t);
  var cur = DEMO_STATE.current; if (!cur) return;
  demoAnimSetText("g-demo-sim-live", DEMO_CHEM_FACTS[cur.id] || "");
  demoAnimSetText("g-demo-sim-phenom", "▶ 结构持续旋转：拖动可手动旋转、双指捏合缩放；点 ▶ / ⏸ 控制转动。");
}

/* ---------- 圆锥曲线 ---------- */''')

# ---------- A8. 数学：动点覆盖层 ----------
rep('''  if (feat) feat.innerHTML = demoMathFeaturesHTML(m, cur, zeros, extrema, aux);
}''',
'''  if (feat) feat.innerHTML = demoMathFeaturesHTML(m, cur, zeros, extrema, aux);
  if (DEMO_STATE.anim && DEMO_STATE.anim.running){
    var at = DEMO_STATE.anim.t % 6, ax = -10 + 20 * (at / 6);
    var ay = demoEvalAt(parsed.fn, ax);
    if (isFinite(ay) && ay > y0 - 3 && ay < y1 + 3){
      ctx.strokeStyle = "#E8734A"; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.moveTo(px(ax), py(0)); ctx.lineTo(px(ax), py(ay)); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = "#E8734A"; ctx.beginPath(); ctx.arc(px(ax), py(ay), 7, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(px(ax), py(ay), 3, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#E8734A"; ctx.font = "bold 13px sans-serif"; ctx.textAlign = "left";
      ctx.fillText("(" + ax.toFixed(1) + ", " + ay.toFixed(2) + ")", Math.min(px(ax) + 10, W - 110), Math.max(py(ay) - 10, 16));
    }
    DEMO_STATE.animLast = { x: ax, y: ay };
  }
}''')

# ---------- A9. 圆锥曲线：动点覆盖层 ----------
rep('''  var f = $("g-demo-features"); if (f) f.innerHTML = '<div style="font-size:14px;line-height:1.8"><b>重要特征</b>（虚线为辅助线、实线为主曲线；<span style="color:#E8734A">●</span> 焦点、<span style="color:#0E9F6E">●</span> 顶点）<br>' + esc(feat) + '</div>';
}''',
'''  var f = $("g-demo-features"); if (f) f.innerHTML = '<div style="font-size:14px;line-height:1.8"><b>重要特征</b>（虚线为辅助线、实线为主曲线；<span style="color:#E8734A">●</span> 焦点、<span style="color:#0E9F6E">●</span> 顶点）<br>' + esc(feat) + '</div>';
  if (DEMO_STATE.anim && DEMO_STATE.anim.running){
    var th = DEMO_STATE.anim.t % (Math.PI * 2), qx = 0, qy = 0;
    if (type === "circle"){ var rr = P.r || 3; qx = rr * Math.cos(th); qy = rr * Math.sin(th); }
    else if (type === "ellipse"){ var ea = P.a || 5, eb = P.b || 3; if (P.e != null) eb = ea * Math.sqrt(Math.max(0.01, 1 - P.e * P.e)); if (eb > ea){ var _t = ea; ea = eb; eb = _t; } qx = ea * Math.cos(th); qy = eb * Math.sin(th); }
    else if (type === "parabola"){ var pp = P.p || 2, s2 = Math.sin(th) * 6; qy = s2; qx = s2 * s2 / (2 * pp); }
    else if (type === "hyperbola"){ var ha = P.a || 3, hb = P.b || 2; var u = (DEMO_STATE.anim.t % 4) - 2; qx = ha + Math.abs(u) * 1.5; qy = hb * Math.sqrt(Math.max(0, qx * qx / (ha * ha) - 1)) * (u >= 0 ? 1 : -1); }
    demoDot(ctx, px(qx), py(qy), 7, "#E8734A");
    ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(px(qx), py(qy), 3, 0, Math.PI * 2); ctx.fill();
    demoDashed(ctx, function(){ ctx.strokeStyle = "#E8734A"; ctx.beginPath(); ctx.moveTo(px(qx), cy); ctx.lineTo(px(qx), py(qy)); ctx.stroke(); ctx.beginPath(); ctx.moveTo(cx, py(qy)); ctx.lineTo(px(qx), py(qy)); ctx.stroke(); });
    DEMO_STATE.animLast = { x: qx, y: qy };
  }
}''')

# ---------- A10. 向量：合向量生长动画 ----------
rep('''  var f = $("g-demo-features"); if (f) f.innerHTML = '<div style="font-size:14px;line-height:1.8"><b>重要特征</b>（虚线为辅助线、实线为向量）<br>' + esc(feat) + '</div>';
}''',
'''  var f = $("g-demo-features"); if (f) f.innerHTML = '<div style="font-size:14px;line-height:1.8"><b>重要特征</b>（虚线为辅助线、实线为向量）<br>' + esc(feat) + '</div>';
  if (DEMO_STATE.anim && DEMO_STATE.anim.running && type === "add"){
    var ph = (DEMO_STATE.anim.t % 2) / 2, ex = (ax + bx) * ph, ey = (ay + by) * ph;
    var ep = V(ex, ey);
    ctx.strokeStyle = "#0E9F6E"; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(ep[0], ep[1]); ctx.stroke();
    demoDot(ctx, ep[0], ep[1], 7, "#0E9F6E");
    ctx.fillStyle = "#0E9F6E"; ctx.font = "bold 13px sans-serif"; ctx.textAlign = "left";
    ctx.fillText("合向量生长中 " + Math.round(ph * 100) + "%", ep[0] + 10, ep[1] - 10);
  }
}''')

# ---------- A11. 生物/地理图解：播放时用 animPhase ----------
rep('''function demoDiagramValues(meta){
  var P = demoReadParams(meta);
  var vals = {};''',
'''function demoDiagramValues(meta){
  var P = demoReadParams(meta);
  var vals = {};
  if (DEMO_STATE.anim && DEMO_STATE.anim.running && DEMO_STATE.animPhase != null){ P.phase = DEMO_STATE.animPhase; P.step = DEMO_STATE.animPhase; }''')

# ---------- A12. 数学详情：演示条（3D 切换行之前） ----------
rep('''    + '<div id="g-demo-features" style="margin-top:10px"></div>'
    + '<div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap"><button class="g-btn small" type="button" data-demo-goto-match="' + esc(m.q || m.name) + '">练相关题 ›</button>''',
'''    + '<div id="g-demo-features" style="margin-top:10px"></div>'
    + demoSimBarHTML(m)
    + '<div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap"><button class="g-btn small" type="button" data-demo-goto-match="' + esc(m.q || m.name) + '">练相关题 ›</button>''')

# ---------- A13. 化学：新增锌铜原电池模型 + 实验台分流 + 演示条 + 说明更新 ----------
rep('''  { id: "neutralization", name: "酸碱中和反应", grade: "高二", kw: "酸碱中和 盐酸 氢氧化钠 中和反应", eq: "HCl + NaOH ═══ NaCl + H₂O", note: "现象：放热；实质是 H⁺ + OH⁻ ═══ H₂O。" }''',
'''  { id: "neutralization", name: "酸碱中和反应", grade: "高二", kw: "酸碱中和 盐酸 氢氧化钠 中和反应", eq: "HCl + NaOH ═══ NaCl + H₂O", note: "现象：放热；实质是 H⁺ + OH⁻ ═══ H₂O。" },
  { id: "galvanic", name: "锌铜原电池", grade: "高二", kw: "原电池 锌铜 电化学 电流表 电子", eq: "Zn + Cu²⁺ ═══ Zn²⁺ + Cu", note: "点“接通导线”：电流表指针偏转，电子从锌片流向铜片；断开则指针回零、电子停下。" }''')
rep('''  } /* PATCH-V8-1: 新化学模型走通用球棍引擎 */
  demoStopAll();''',
'''  } /* PATCH-V8-1: 新化学模型走通用球棍引擎 */
  if (id === "galvanic" || id === "electrolysis" || id === "neutralization"){ demoOpenLab(id); return; } /* PATCH-V8-3: 电化学/中和互动实验台 */
  demoStopAll();''')
rep('''    + '<div class="fx-canvas-wrap"><canvas id="g-demo-canvas" width="680" height="440"></canvas></div>'
    + '<p class="g-note" style="margin-top:8px">3D 视图 · 拖动旋转、滚轮缩放（Three.js 本地库）。' + esc(demoChemNote()) + '</p>''',
'''    + '<div class="fx-canvas-wrap"><canvas id="g-demo-canvas" width="680" height="440"></canvas></div>'
    + demoSimBarHTML(meta)
    + '<p class="g-note" style="margin-top:8px">3D 视图 · 拖动旋转、滚轮缩放（Three.js 本地库）。' + esc(demoChemNote()) + '</p>' ''')
rep('''function demoChemNote(){ return "化学模拟本轮只做策展式预制模型（33 个：分子结构 24 个、反应 9 个），未实现通用化学模拟，原因是每种反应需单独建模：任意输入物质与仪器就自动模拟反应本轮不做。"; }''',
'''function demoChemNote(){ return "化学模型分两类：分子结构用球棍 3D（可旋转、自动转动、带键角读数）；原电池 / 电解水 / 酸碱中和是互动实验台（可开关、调参、看电流表指针与实时现象）。通用“任意物质自动模拟”仍不做，每种反应需单独建模。"; }''')

io.open(P, "w", encoding="utf-8").write(s)
print("OK models patch part1: %d replacements, %d -> %d bytes" % (n[0], orig_len, len(s)))

