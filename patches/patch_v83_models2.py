#!/usr/bin/env python3
"""PATCH-V8-3 models part2: electrochemistry lab renderer + anim/lab event wiring +
HIG (hybrid) CSS/JS + paper-row keyboard support.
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

LAB = r'''
/* ================= PATCH-V8-3: 电化学 / 中和互动实验台 =================
 * 标准：@看见化学 互动课件——可上手点：开关、电流表指针、电子/离子流动、标注、步骤、实时现象。 */
function demoLabCv(){ var cv = $("g-demo-canvas"); if (!cv) return null; var ctx = cv.getContext("2d"); ctx.clearRect(0, 0, 680, 440); ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, 680, 440); return { cv: cv, ctx: ctx }; }
function demoLabLabel(ctx, x, y, text, color){ ctx.fillStyle = color || "#111"; ctx.font = "13px sans-serif"; ctx.textAlign = "left"; ctx.fillText(text, x, y); }
function demoLabBeaker(ctx, x, y, w, h, fill, label){ ctx.fillStyle = fill; ctx.fillRect(x + 3, y + h * 0.45, w - 6, h * 0.55 - 3); ctx.strokeStyle = "#6b7280"; ctx.lineWidth = 2; ctx.strokeRect(x, y, w, h); ctx.fillStyle = "#111"; ctx.font = "13px sans-serif"; ctx.textAlign = "center"; ctx.fillText(label, x + w / 2, y + h + 16); }
function demoOpenLab(id){
  demoStopAll();
  var meta = null; DEMO_CHEM.forEach(function(m){ if (m.id === id) meta = m; });
  if (!meta){ toast("找不到该实验模型"); return; }
  DEMO_STATE.current = { kind: "lab", id: id, meta: meta };
  var host = $("g-demo-detail"); if (!host) return;
  var ctrls = "";
  if (id === "galvanic"){
    ctrls = '<label class="fx-pl">Cu²⁺ 浓度 <input type="range" data-demo-lab-param="cu" min="0.1" max="2" step="0.1" value="1"><span data-demo-lab-param-val="cu">1.0</span> mol/L</label>'
      + '<label class="fx-pl">Zn²⁺ 浓度 <input type="range" data-demo-lab-param="zn" min="0.1" max="2" step="0.1" value="1"><span data-demo-lab-param-val="zn">1.0</span> mol/L</label>'
      + '<label class="fx-pl">外电阻 R <input type="range" data-demo-lab-param="R" min="1" max="20" step="1" value="5"><span data-demo-lab-param-val="R">5</span> Ω</label>';
  } else if (id === "electrolysis"){
    ctrls = '<label class="fx-pl">电源电压 <input type="range" data-demo-lab-param="V" min="6" max="12" step="1" value="9"><span data-demo-lab-param-val="V">9</span> V</label>';
  } else {
    ctrls = '<label class="fx-pl">NaOH 浓度 <input type="range" data-demo-lab-param="C" min="0.05" max="0.2" step="0.05" value="0.1"><span data-demo-lab-param-val="C">0.10</span> mol/L</label>'
      + '<button class="g-btn small" type="button" data-demo-lab-drop>滴加 1 mL</button>';
  }
  var swLabel = id === "neutralization" ? "开始自动滴定" : "接通导线";
  host.innerHTML = demoDetailShell(meta,
    '<p style="margin:10px 0 0;font-size:16px;font-weight:600">' + esc(meta.eq) + '</p>'
    + '<p class="g-note" style="margin:6px 0 0">' + esc(meta.note) + '</p>'
    + '<div class="g-simbar"><button class="g-btn small" type="button" data-demo-lab-switch>' + swLabel + '</button>'
    + '<button class="g-btn ghost small" type="button" data-demo-lab-start>▶ 开始</button>'
    + '<button class="g-btn ghost small" type="button" data-demo-lab-pause>⏸ 暂停</button>'
    + '<button class="g-btn ghost small" type="button" data-demo-lab-reset>↺ 重置</button></div>'
    + '<div class="fx-params">' + ctrls + '</div>'
    + '<div class="fx-canvas-wrap"><canvas id="g-demo-canvas" width="680" height="440"></canvas></div>'
    + '<div class="g-sim-live" id="g-demo-lab-readout"></div><div class="g-sim-phenom" id="g-demo-lab-phenom"></div>',
    { noSimBar: true });
  DEMO_STATE.lab = { id: id, connected: false, running: true, t: 0, raf: 0, last: 0, charge: 0, h2: 0, o2: 0, naoh: 0, dropY: -1, dropT: 0, bubbles: [], _bubT: 0, lastDom: 0, params: id === "galvanic" ? { cu: 1, zn: 1, R: 5 } : (id === "electrolysis" ? { V: 9 } : { C: 0.1 }) };
  demoLabDraw();
  demoLabReadout();
  function tick(now){ var L = DEMO_STATE.lab; if (!L) return; var dt = Math.min(0.05, (now - L.last) / 1000); L.last = now; if (L.running){ L.t += dt; demoLabStep(dt); } demoLabDraw(); if (now - L.lastDom > 150){ L.lastDom = now; demoLabReadout(); } L.raf = requestAnimationFrame(tick); }
  DEMO_STATE.lab.last = performance.now();
  DEMO_STATE.lab.raf = requestAnimationFrame(tick);
}
function demoLabStep(dt){
  var L = DEMO_STATE.lab; if (!L) return;
  if (L.id === "galvanic"){
    if (L.connected){ var E = 1.10 + 0.0296 * Math.log(Math.max(0.05, L.params.cu / L.params.zn)) / Math.LN10; var I = E / (L.params.R + 1); L.charge += I * dt; }
  } else if (L.id === "electrolysis"){
    if (L.connected){ var rate = (L.params.V / 9) * 0.02; L.h2 += rate * dt; L.o2 = L.h2 / 2; L._bubT += dt; if (L._bubT > 0.15){ L._bubT = 0; L.bubbles.push({ x: 240, y: 330, r: 3 + Math.random() * 2, side: "h" }); if (Math.random() < 0.5) L.bubbles.push({ x: 440, y: 330, r: 2 + Math.random() * 2, side: "o" }); } }
    L.bubbles.forEach(function(b){ b.y -= 42 * dt; }); L.bubbles = L.bubbles.filter(function(b){ return b.y > 250; });
  } else if (L.id === "neutralization"){
    if (L.connected){ L.dropT += dt; if (L.dropT > 0.9){ L.dropT = 0; L.dropY = 195; } }
    if (L.dropY >= 0){ L.dropY += 260 * dt; if (L.dropY >= 300){ L.dropY = -1; L.naoh += 0.5; } }
  }
}
function demoLabDraw(){
  var L = DEMO_STATE.lab; if (!L) return;
  var g = demoLabCv(); if (!g) return; var ctx = g.ctx;
  if (L.id === "galvanic") demoLabDrawGalvanic(ctx, L);
  else if (L.id === "electrolysis") demoLabDrawElectrolysis(ctx, L);
  else demoLabDrawNeutralization(ctx, L);
}
function demoLabDrawGalvanic(ctx, L){
  var E = 1.10 + 0.0296 * Math.log(Math.max(0.05, L.params.cu / L.params.zn)) / Math.LN10;
  var I = L.connected ? E / (L.params.R + 1) : 0;
  demoLabBeaker(ctx, 40, 170, 190, 180, "rgba(147,197,253,.45)", "ZnSO₄ 溶液");
  demoLabBeaker(ctx, 450, 170, 190, 180, "rgba(59,130,246,.5)", "CuSO₄ 溶液");
  ctx.strokeStyle = "#6b7280"; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(232, 210); ctx.lineTo(232, 130); ctx.lineTo(448, 130); ctx.lineTo(448, 210); ctx.stroke();
  ctx.strokeStyle = "rgba(34,197,94,.8)"; ctx.lineWidth = 8;
  ctx.beginPath(); ctx.moveTo(232, 205); ctx.lineTo(232, 135); ctx.lineTo(448, 135); ctx.lineTo(448, 205); ctx.stroke();
  demoLabLabel(ctx, 300, 118, "盐桥（KCl）", "#166534");
  if (L.connected){ var n = 6; for (var i = 0; i < n; i++){ var s = ((L.t * 0.25 + i / n) % 1); var bx = 232 + s * 216; ctx.fillStyle = i % 2 ? "#22c55e" : "#a16207"; ctx.beginPath(); ctx.arc(bx, 132 + Math.sin(s * 9) * 2, 3.5, 0, Math.PI * 2); ctx.fill(); } }
  var znW = 30 - Math.min(10, L.charge * 0.02), cuW = 30 + Math.min(8, L.charge * 0.02);
  ctx.fillStyle = "#9ca3af"; ctx.fillRect(100, 90, znW, 210);
  ctx.fillStyle = "#b45309"; ctx.fillRect(540, 90, cuW, 210);
  demoLabLabel(ctx, 78, 78, "锌片 Zn（负极）", "#374151");
  demoLabLabel(ctx, 520, 78, "铜片 Cu（正极）", "#7c2d12");
  if (L.connected){
    for (var j = 0; j < 5; j++){ var jy = 300 - ((L.t * 30 + j * 40) % 120); ctx.fillStyle = "#7c3aed"; ctx.beginPath(); ctx.arc(150 + (j % 2) * 30, jy, 4, 0, Math.PI * 2); ctx.fill(); ctx.fillStyle = "#fff"; ctx.font = "8px sans-serif"; ctx.textAlign = "center"; ctx.fillText("2+", 150 + (j % 2) * 30, jy + 3); }
    for (var k = 0; k < 5; k++){ var kx = 620 - ((L.t * 36 + k * 46) % 130); ctx.fillStyle = "#1d4ed8"; ctx.beginPath(); ctx.arc(kx, 250 + (k % 2) * 40, 4, 0, Math.PI * 2); ctx.fill(); }
  }
  ctx.strokeStyle = "#374151"; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(115, 90); ctx.lineTo(115, 50); ctx.lineTo(200, 50); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(240, 50); ctx.lineTo(300, 50); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(380, 50); ctx.lineTo(555, 50); ctx.lineTo(555, 90); ctx.stroke();
  ctx.fillStyle = "#374151"; ctx.beginPath(); ctx.arc(200, 50, 4, 0, Math.PI * 2); ctx.arc(240, 50, 4, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = "#374151"; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(200, 50);
  if (L.connected) ctx.lineTo(240, 50); else ctx.lineTo(232, 26); ctx.stroke();
  demoLabLabel(ctx, 196, 18, L.connected ? "开关：接通" : "开关：断开", "#374151");
  ctx.fillStyle = "#fff"; ctx.strokeStyle = "#374151"; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.arc(340, 50, 24, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  var ang = (-50 + 100 * Math.min(1, I / 0.5)) * Math.PI / 180;
  ctx.strokeStyle = "#dc2626"; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(340, 50); ctx.lineTo(340 + 18 * Math.sin(ang), 50 - 18 * Math.cos(ang)); ctx.stroke();
  ctx.fillStyle = "#111"; ctx.font = "bold 13px sans-serif"; ctx.textAlign = "center"; ctx.fillText("A", 340, 78);
  demoLabLabel(ctx, 306, 100, "电流表", "#374151");
  if (L.connected){
    var pts = [[115, 90], [115, 50], [300, 50], [380, 50], [555, 50], [555, 90]];
    var total = 0, segs = [];
    for (var s0 = 0; s0 < pts.length - 1; s0++){ var dx = pts[s0 + 1][0] - pts[s0][0], dy = pts[s0 + 1][1] - pts[s0][1]; var ln = Math.sqrt(dx * dx + dy * dy); segs.push(ln); total += ln; }
    for (var e = 0; e < 8; e++){ var d = ((L.t * 90 + e * total / 8) % total); var acc = 0, ex = pts[0][0], ey = pts[0][1];
      for (var s1 = 0; s1 < segs.length; s1++){ if (d <= acc + segs[s1]){ var f = (d - acc) / segs[s1]; ex = pts[s1][0] + (pts[s1 + 1][0] - pts[s1][0]) * f; ey = pts[s1][1] + (pts[s1 + 1][1] - pts[s1][1]) * f; break; } acc += segs[s1]; }
      ctx.fillStyle = "#ea580c"; ctx.beginPath(); ctx.arc(ex, ey, 4.5, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "#fff"; ctx.font = "8px sans-serif"; ctx.textAlign = "center"; ctx.fillText("e", ex, ey + 3);
    }
    demoLabLabel(ctx, 120, 40, "电子 e⁻：锌片 → 导线 → 铜片", "#ea580c");
  }
  demoLabLabel(ctx, 40, 400, "负极：Zn − 2e⁻ ═══ Zn²⁺（锌片溶解）", "#374151");
  demoLabLabel(ctx, 40, 420, "正极：Cu²⁺ + 2e⁻ ═══ Cu（铜析出）", "#374151");
}
function demoLabDrawElectrolysis(ctx, L){
  demoLabBeaker(ctx, 150, 150, 380, 210, "rgba(147,197,253,.35)", "水（加少量 H₂SO₄ 增强导电）");
  ctx.fillStyle = "#4b5563"; ctx.fillRect(230, 80, 20, 220);
  ctx.fillStyle = "#4b5563"; ctx.fillRect(430, 80, 20, 220);
  demoLabLabel(ctx, 196, 70, "阴极（−）", "#374151");
  demoLabLabel(ctx, 402, 70, "阳极（+）", "#374151");
  ctx.strokeStyle = "#374151"; ctx.lineWidth = 2; ctx.strokeRect(300, 30, 80, 34);
  demoLabLabel(ctx, 312, 52, "直流电源", "#111");
  ctx.beginPath(); ctx.moveTo(240, 80); ctx.lineTo(240, 47); ctx.lineTo(300, 47); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(380, 47); ctx.lineTo(440, 47); ctx.lineTo(440, 80); ctx.stroke();
  ctx.fillStyle = "#374151"; ctx.beginPath(); ctx.arc(400, 47, 3.5, 0, Math.PI * 2); ctx.arc(420, 47, 3.5, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = "#374151"; ctx.beginPath(); ctx.moveTo(400, 47); if (L.connected) ctx.lineTo(420, 47); else ctx.lineTo(414, 28); ctx.stroke();
  demoLabLabel(ctx, 392, 20, L.connected ? "接通" : "断开", "#374151");
  L.bubbles.forEach(function(b){ ctx.fillStyle = b.side === "h" ? "rgba(59,130,246,.7)" : "rgba(34,197,94,.7)"; ctx.beginPath(); ctx.arc(b.x, b.y, b.r, 0, Math.PI * 2); ctx.fill(); ctx.strokeStyle = "rgba(255,255,255,.9)"; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(b.x - 1, b.y - 1, b.r * 0.5, 0, Math.PI * 2); ctx.stroke(); });
  demoLabLabel(ctx, 200, 330, "H₂↑", "#1d4ed8");
  demoLabLabel(ctx, 420, 330, "O₂↑", "#15803d");
  demoLabLabel(ctx, 40, 400, "2H₂O ═通电═ 2H₂↑ + O₂↑", "#374151");
  demoLabLabel(ctx, 40, 420, "阴极产生 H₂，阳极产生 O₂，体积比约 2 : 1", "#374151");
}
function demoLabPh(V, C){ var Veq = 20 * 0.1 / C; var nH = Math.max(0, 2 - V * C), nOH = Math.max(0, V * C - 2), tot = 20 + V; if (nH > 0) return -Math.log10(nH / tot); if (nOH > 0) return 14 + Math.log10(nOH / tot); return 7; }
function demoLabDrawNeutralization(ctx, L){
  var C = L.params.C, Veq = 20 * 0.1 / C, V = L.naoh, ph = demoLabPh(V, C);
  ctx.strokeStyle = "#6b7280"; ctx.lineWidth = 2; ctx.strokeRect(320, 40, 30, 150);
  ctx.fillStyle = "rgba(59,130,246,.5)"; var lvl = Math.max(50, 185 - V * 3); ctx.fillRect(323, 45, 24, lvl - 45);
  demoLabLabel(ctx, 360, 60, "NaOH " + C.toFixed(2) + " mol/L", "#1d4ed8");
  demoLabLabel(ctx, 360, 80, "已加 " + V.toFixed(1) + " mL", "#374151");
  if (L.dropY >= 0){ ctx.fillStyle = "#3b82f6"; ctx.beginPath(); ctx.arc(335, L.dropY, 5, 0, Math.PI * 2); ctx.fill(); }
  var pink = ph >= 8.2 ? Math.min(0.55, (ph - 8.2) * 0.25) : 0;
  var fill = pink > 0 ? "rgba(219,39,119," + pink.toFixed(2) + ")" : "rgba(147,197,253,.25)";
  demoLabBeaker(ctx, 220, 210, 240, 150, fill, "HCl 20 mL（酚酞）");
  ctx.fillStyle = "#111827"; ctx.fillRect(500, 60, 130, 64);
  ctx.fillStyle = "#4ade80"; ctx.font = "bold 26px monospace"; ctx.textAlign = "center";
  ctx.fillText("pH " + ph.toFixed(2), 565, 102);
  demoLabLabel(ctx, 500, 145, "pH 计", "#374151");
  ctx.strokeStyle = "#9ca3af"; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(50, 390); ctx.lineTo(50, 430); ctx.lineTo(630, 430); ctx.stroke();
  ctx.strokeStyle = "#2F6FED"; ctx.lineWidth = 2; ctx.beginPath();
  for (var vx = 0; vx <= 40; vx += 0.5){ var p2 = 1 + 12 / (1 + Math.exp(-(vx - Veq) / 1.2)); var px = 50 + vx / 40 * 580, py = 430 - (p2 - 1) / 13 * 40; if (vx === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py); }
  ctx.stroke();
  var cxp = 50 + Math.min(40, V) / 40 * 580, cyp = 430 - (ph - 1) / 13 * 40;
  ctx.fillStyle = "#E8734A"; ctx.beginPath(); ctx.arc(cxp, cyp, 6, 0, Math.PI * 2); ctx.fill();
  demoLabLabel(ctx, 50, 385, "滴定曲线（红点为当前点，突跃点 " + Veq.toFixed(0) + " mL）", "#374151");
}
function demoLabReadout(){
  var L = DEMO_STATE.lab; if (!L) return;
  var ro = $("g-demo-lab-readout"), ph = $("g-demo-lab-phenom"); if (!ro || !ph) return;
  if (L.id === "galvanic"){
    var E = 1.10 + 0.0296 * Math.log(Math.max(0.05, L.params.cu / L.params.zn)) / Math.LN10;
    var I = L.connected ? E / (L.params.R + 1) : 0;
    var znLost = L.charge / 96485 * 65.38, cuGain = L.charge / 96485 * 63.55;
    ro.innerHTML = "电动势 E = 1.10 + 0.0296·lg([Cu²⁺]/[Zn²⁺]) = " + E.toFixed(3) + " V · 电流 I = E/(R+1) = " + I.toFixed(3) + " A<br>已通过电量 " + L.charge.toFixed(1) + " C · 锌片溶解 " + znLost.toFixed(3) + " g · 铜片析出 " + cuGain.toFixed(3) + " g";
    ph.innerHTML = L.connected ? "🟢 接通导线：电流表指针偏转（I=" + I.toFixed(2) + " A），电子从锌片经导线流向铜片；锌片失电子溶解，Cu²⁺ 在铜片得电子析出。调 Cu²⁺/Zn²⁺ 浓度看 E 变化，调 R 看电流变化。" : "🔴 断开导线：指针回零，电子停下，Zn 不再溶解、Cu²⁺ 不再析出，反应停止。点「接通导线」开始。";
  } else if (L.id === "electrolysis"){
    ro.innerHTML = "电源电压 " + L.params.V + " V · 通电时间 " + L.t.toFixed(1) + " s · V(H₂) = " + L.h2.toFixed(2) + " mL · V(O₂) = " + L.o2.toFixed(2) + " mL · 体积比 H₂ : O₂ ≈ 2 : 1";
    ph.innerHTML = L.connected ? "🟢 通电中：阴极冒气泡快（H₂），阳极冒气泡慢（O₂）；调电压，气泡速度跟着变。" : "🔴 未通电：没有气泡。点「接通导线」开始电解。";
  } else {
    var C = L.params.C, Veq = 20 * 0.1 / C, V = L.naoh, pH = demoLabPh(V, C);
    ro.innerHTML = "已加 NaOH " + V.toFixed(1) + " mL（浓度 " + C.toFixed(2) + " mol/L）· 滴定终点约 " + Veq.toFixed(0) + " mL · 当前 pH = " + pH.toFixed(2);
    ph.innerHTML = (V < Veq - 1) ? "🟢 未到终点：溶液无色，pH < 7，继续滴加。" : (Math.abs(V - Veq) <= 1 ? "🟠 接近终点：pH 突跃，溶液刚变浅红，半滴都关键。" : "🔴 已过终点：溶液变红，pH > 7；点「重置」可重做。");
  }
}
function demoLabToggleSwitch(){ var L = DEMO_STATE.lab; if (!L) return; L.connected = !L.connected; var b = document.querySelector("[data-demo-lab-switch]"); if (b) b.textContent = L.id === "neutralization" ? (L.connected ? "停止自动滴定" : "开始自动滴定") : (L.connected ? "断开导线" : "接通导线"); demoLabReadout(); }
function demoLabStart(){ var L = DEMO_STATE.lab; if (!L) return; L.running = true; }
function demoLabPause(){ var L = DEMO_STATE.lab; if (!L) return; L.running = false; }
function demoLabReset(){ var L = DEMO_STATE.lab; if (!L) return; L.connected = false; L.t = 0; L.charge = 0; L.h2 = 0; L.o2 = 0; L.naoh = 0; L.dropY = -1; L.bubbles = []; var b = document.querySelector("[data-demo-lab-switch]"); if (b) b.textContent = L.id === "neutralization" ? "开始自动滴定" : "接通导线"; demoLabDraw(); demoLabReadout(); }
function demoLabDropOnce(){ var L = DEMO_STATE.lab; if (!L || L.id !== "neutralization") return; L.dropY = 195; }
function demoLabParam(k, v){ var L = DEMO_STATE.lab; if (!L || !isFinite(v)) return; L.params[k] = v; var lab = document.querySelector('[data-demo-lab-param-val="' + k + '"]'); if (lab) lab.textContent = (k === "C") ? v.toFixed(2) : ((k === "cu" || k === "zn") ? v.toFixed(1) : v); demoLabReadout(); }
'''

rep('''function demoOpen(kind, id){''', LAB + '''
function demoOpen(kind, id){''')

# ---------- B. 演示条 / 实验台事件分发 ----------
rep('''if (dmReset){ if (DEMO_STATE.current && DEMO_STATE.current.kind === "phys2"){ demoPhys2Reset(); return;} if (DEMO_STATE.sim){ DEMO_STATE.sim.running = false; DEMO_STATE.sim.t = 0;} if (DEMO_STATE.raf){ try { cancelAnimationFrame(DEMO_STATE.raf);} catch (e) {} DEMO_STATE.raf = 0;} demoDrawPhysStatic(); return;}''',
'''if (dmReset){ if (DEMO_STATE.current && DEMO_STATE.current.kind === "phys2"){ demoPhys2Reset(); return;} if (DEMO_STATE.sim){ DEMO_STATE.sim.running = false; DEMO_STATE.sim.t = 0;} if (DEMO_STATE.raf){ try { cancelAnimationFrame(DEMO_STATE.raf);} catch (e) {} DEMO_STATE.raf = 0;} demoDrawPhysStatic(); return;}
var dmAnimPlay = t.closest? t.closest("[data-demo-anim-play]"): null;
if (dmAnimPlay){ demoAnimStart(); return; }
var dmAnimPause = t.closest? t.closest("[data-demo-anim-pause]"): null;
if (dmAnimPause){ demoAnimStop(); toast("已暂停"); return; }
var dmAnimReset = t.closest? t.closest("[data-demo-anim-reset]"): null;
if (dmAnimReset){ demoAnimReset(); return; }
var dmLabSw = t.closest? t.closest("[data-demo-lab-switch]"): null;
if (dmLabSw){ demoLabToggleSwitch(); return; }
var dmLabStart = t.closest? t.closest("[data-demo-lab-start]"): null;
if (dmLabStart){ demoLabStart(); return; }
var dmLabPause = t.closest? t.closest("[data-demo-lab-pause]"): null;
if (dmLabPause){ demoLabPause(); return; }
var dmLabReset = t.closest? t.closest("[data-demo-lab-reset]"): null;
if (dmLabReset){ demoLabReset(); return; }
var dmLabDrop = t.closest? t.closest("[data-demo-lab-drop]"): null;
if (dmLabDrop){ demoLabDropOnce(); return; }''')

# ---------- C. 演示条速度 / 实验台滑杆输入 ----------
rep('''    if (t && t.id === "g-demo-sim-speed" && DEMO_STATE.sim){
      DEMO_STATE.sim.speed = parseFloat(t.value) || 1;
      var sv = $("g-demo-sim-speed-val"); if (sv) sv.textContent = t.value + "×";
    }''',
'''    if (t && t.id === "g-demo-sim-speed" && DEMO_STATE.sim){
      DEMO_STATE.sim.speed = parseFloat(t.value) || 1;
      var sv = $("g-demo-sim-speed-val"); if (sv) sv.textContent = t.value + "×";
    }
    if (t && t.id === "g-demo-anim-speed" && DEMO_STATE.anim){ DEMO_STATE.anim.speed = parseFloat(t.value) || 1; var sv2 = $("g-demo-anim-speed-val"); if (sv2) sv2.textContent = t.value + "×"; }
    if (t && t.getAttribute && t.getAttribute("data-demo-lab-param")){ demoLabParam(t.getAttribute("data-demo-lab-param"), parseFloat(t.value)); }''')

# ---------- D. HIG（混合版）：Tab 随滚动收起 + 键盘操作 ----------
rep('''  document.addEventListener("touchcancel", function(){ if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); }, { passive: true }); /* PATCH-V8-3-longpress: 手势取消即失焦，防 :active 残留 */''',
'''  document.addEventListener("touchcancel", function(){ if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); }, { passive: true }); /* PATCH-V8-3-longpress: 手势取消即失焦，防 :active 残留 */
  var _tabHideY = 0;
  window.addEventListener("scroll", function(){ var y = window.scrollY || 0; var tb = $("g-tabbar"); if (tb){ if (y > _tabHideY + 24 && y > 120) tb.classList.add("g-tab-hidden"); else if (y < _tabHideY - 24 || y < 60) tb.classList.remove("g-tab-hidden"); } _tabHideY = y; }, { passive: true }); /* PATCH-V8-3-HIG: Tab 栏随滚动收起、上滑展开（系统行为） */
  document.addEventListener("keydown", function(ev){ if ((ev.key === "Enter" || ev.key === " ") && ev.target && ev.target.getAttribute && (ev.target.getAttribute("data-paper-preview") || ev.target.getAttribute("data-demo-open"))){ ev.preventDefault(); ev.target.click(); } }); /* PATCH-V8-3-HIG: 可点击卡片支持键盘操作 */''')

# ---------- E. HIG CSS：系统字号 / 44pt 热区 / 仅预览页可双指缩放 / Tab 收起动画 ----------
rep('[data-br-private-toggle].on{background:#111;color:#fff}',
'''[data-br-private-toggle].on{background:#111;color:#fff}
/* PATCH-V8-3-HIG: iOS 27 HIG 混合版落地（安全区已用 env()；字号跟随系统；热区 44pt；仅预览页可双指缩放） */
body{font:-apple-system-body;-webkit-text-size-adjust:100%}
.g-note,.g-t span{overflow-wrap:break-word}
.g-btn,.br-nav-btn{min-height:44px}
.g-chip,.paper-chip{position:relative}
.g-chip::after,.paper-chip::after{content:"";position:absolute;left:0;right:0;top:-7px;bottom:-7px}
.br-tab{min-height:44px}
.fx-canvas-wrap,#g-paper-viewer-body{touch-action:pan-x pan-y pinch-zoom}
#g-tabbar{transition:transform .38s cubic-bezier(.34,1.56,.64,1)}
#g-tabbar.g-tab-hidden{transform:translateY(115%)}
@media (prefers-contrast:more){.glass-card,.g-card{border-color:currentColor}}''')

# ---------- F. 真题行：键盘可操作（HIG） ----------
rep('''var h = '<div class="paper-row g-card glass-card" data-paper-preview="' + esc(p.id) + '">';''',
'''var h = '<div class="paper-row g-card glass-card" role="button" tabindex="0" data-paper-preview="' + esc(p.id) + '">';''')

io.open(P, "w", encoding="utf-8").write(s)
print("OK models patch part2: %d replacements, %d -> %d bytes" % (n[0], orig_len, len(s)))
