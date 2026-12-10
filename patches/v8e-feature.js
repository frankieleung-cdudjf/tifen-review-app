/* ===== PATCH-V8E-v1（v8 新增功能组 E：第 1、2、3、5、6 项）=====
 * 1 删除：v2 单机功能脚本整块已删除（见文件顶部注释）；本块只做升级时取消旧提醒排程。
 * 2 做实：错题/收藏写入新键 tifen-ex-fav-v2 / tifen-ex-wrong-v2（旧 v1 一次性迁移），
 *   “我的”页聚合 4 个真实入口（收藏习题/错题本/试卷收藏/考点收藏）。
 * 3 试卷收藏：新键 tifen-paper-fav-v1，只存索引 id。
 * 5 公式搜索：数据 www/data/formulas.json（140 条，39 个考点主题），本地 KaTeX 渲染，
 *   导出图片/PDF 走本地 jsPDF + canvas（无外部 CDN）。
 * 6 图形演示：函数 DIY（自研表达式解析器 + 2D Canvas + 本地 Three.js 3D）、
 *   物理参数化模拟（平抛/斜抛、匀变速直线、圆周运动、碰撞）、化学策展式预制模型 8 个。
 *   生物本轮未做模型；通用化学模拟未实现（每种反应需单独建模），见 demoChemNote。
 * 全部新增功能只用本地库（vendor/katex、vendor/three、vendor/jspdf、vendor/pdfjs、vendor/html2canvas），
 * 索引与试卷文件只走 GitHub raw，不引新境外主机。 */
/* ---------- §1 升级时取消旧提醒排程（只跑一次，不再新排） ---------- */
function cancelLegacyReminders(){
  try {
    if (localStorage.getItem("tifen-remind-cancelled-v8e") === "1") return;
    localStorage.setItem("tifen-remind-cancelled-v8e", "1");
    var ln = capPlugin("LocalNotifications");
    if (!ln || !isNative()) return;
    var ids = [{ id: 1 }];
    for (var i = 0; i < 20; i++) ids.push({ id: 9101 + i });
    try { ln.cancel({ notifications: ids }).catch(function(){}); } catch (e) {}
  } catch (e) {}
}

/* ---------- §2/§3 “我的”聚合 + 试卷收藏 ---------- */
var PAPER_FAV_KEY = "tifen-paper-fav-v1";
function loadPaperFav(){ var v = loadJSON(PAPER_FAV_KEY, []); return Array.isArray(v) ? v : []; }
function savePaperFav(v){ saveJSON(PAPER_FAV_KEY, v); }
function isPaperFav(id){ return loadPaperFav().indexOf(id) >= 0; }
function togglePaperFav(id){
  var f = loadPaperFav(), i = f.indexOf(id);
  if (i >= 0){ f.splice(i, 1); toast("已取消试卷收藏"); }
  else { f.push(id); toast("已收藏试卷"); }
  savePaperFav(f);
  if (typeof paperRender === "function") paperRender();
  renderPaperFavCard(); renderMeCollections();
}
function paperFavMeta(id){
  if (typeof PAPER_STATE !== "undefined" && PAPER_STATE.byId && PAPER_STATE.byId[id]) return PAPER_STATE.byId[id];
  var idx = (typeof paperIndex === "function") ? paperIndex() : [];
  for (var i = 0; i < idx.length; i++) if (idx[i].id === id) return idx[i];
  return null;
}
function renderPaperFavCard(){
  var card = $("g-paper-fav-card"); if (!card) return;
  var fav = loadPaperFav();
  if (!fav.length){
    card.innerHTML = '<div class="g-empty" style="padding:26px 16px"><div class="g-note">还没有收藏的试卷。<br>在“搜索”页每条试卷结果点 ☆ 即可收藏，只存索引，不复制 PDF。</div></div>';
    return;
  }
  if (typeof PAPER_STATE !== "undefined" && !PAPER_STATE.index && !PAPER_STATE.error){
    card.innerHTML = '<div class="g-empty" style="padding:20px 16px"><div class="g-note">正在加载真题索引…</div></div>';
    if (typeof paperLoadIndex === "function") paperLoadIndex().then(function(){ renderPaperFavCard(); });
    return;
  }
  var h = "", n = 0;
  fav.forEach(function(id){
    var p = paperFavMeta(id); if (!p) return; n++;
    h += '<div class="g-fav-item" style="cursor:default"><div class="g-t"><b>' + esc(p.filename || p.id) + '</b>'
      + '<span>' + esc(p.year) + ' · ' + esc(p.province || "") + ' · ' + esc(p.subject || "") + ' · ' + (p.kind === "answer" ? "答案解析" : "试卷") + '</span></div>'
      + '<span style="display:flex;gap:4px;flex:none">'
      + '<button class="g-btn ghost small" type="button" data-paper-preview="' + esc(p.id) + '">预览</button>'
      + '<button class="g-btn ghost small" type="button" data-paper-download="' + esc(p.id) + '">下载</button>'
      + '<button class="g-btn ghost small" type="button" data-paper-practice="' + esc(p.id) + '">演练</button>'
      + '<button type="button" data-paper-fav="' + esc(p.id) + '" style="background:none;border:0;font-size:19px;color:#FF9500" aria-label="取消收藏">★</button>'
      + '</span></div>';
  });
  card.innerHTML = h || '<div class="g-empty" style="padding:20px 16px"><div class="g-note">收藏的试卷索引已失效（索引更新后可能变化）。</div></div>';
}
function renderMeCollections(){
  function set(id, txt){ var el = $(id); if (el) el.textContent = txt; }
  var favN = 0, wrongN = 0;
  try { favN = (typeof EX !== "undefined" && EX.favorites) ? EX.favorites.length : 0; } catch (e) {}
  try { wrongN = (typeof EX !== "undefined" && EX.wrong) ? EX.wrong.length : 0; } catch (e) {}
  var pointN = 0;
  try { pointN = Object.keys(loadFav()).length; } catch (e) {}
  set("g-me-coll-fav-sub", "已收藏 " + favN + " 道 · 点击查看");
  set("g-me-coll-wrong-sub", "错题 " + wrongN + " 道 · 点击查看");
  set("g-me-coll-paper-sub", "已收藏 " + loadPaperFav().length + " 份试卷 · 点击查看");
  set("g-me-coll-point-sub", "已收藏 " + pointN + " 个考点 · 点击查看");
}
/* 错题/收藏列表工具条：按科目筛选 + 移出/清空（习题页 exPracticeHTML 内调用） */
function exListSubjects(){
  var seen = {}, out = ["全部"];
  var list = (typeof EX !== "undefined" && EX.practiceList) ? EX.practiceList : [];
  list.forEach(function(q){ if (q.subject && !seen[q.subject]){ seen[q.subject] = 1; out.push(q.subject); } });
  return out;
}
function exListToolbarHTML(){
  if (typeof EX === "undefined" || !EX.listKind) return "";
  var subs = exListSubjects();
  var h = '<div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:0 0 12px">';
  subs.forEach(function(s){
    h += '<button type="button" class="g-chip' + (EX.listFilter === s ? " on" : "") + '" data-ex-list-filter="' + esc(s) + '">' + esc(s) + '</button>';
  });
  h += '<span style="flex:1"></span><button class="g-btn ghost small" type="button" data-ex-clear-list>清空本集</button></div>';
  return h;
}
function exRemoveFromList(id){
  if (typeof EX === "undefined" || !EX.listKind) return;
  var arr = EX.listKind === "fav" ? EX.favorites : EX.wrong;
  var i = arr.indexOf(id); if (i >= 0) arr.splice(i, 1);
  if (typeof exSaveState === "function") exSaveState();
  toast(EX.listKind === "fav" ? "已移出收藏" : "已移出错题本");
  if (typeof exOpenList === "function") exOpenList(EX.listKind);
}
function exClearList(){
  if (typeof EX === "undefined" || !EX.listKind) return;
  if (EX.listKind === "fav") EX.favorites = []; else EX.wrong = [];
  if (typeof exSaveState === "function") exSaveState();
  toast(EX.listKind === "fav" ? "收藏已清空" : "错题本已清空");
  if (typeof exOpenList === "function") exOpenList(EX.listKind);
}
function exToggleWrong(id){
  if (typeof EX === "undefined") return;
  var i = EX.wrong.indexOf(id);
  if (i >= 0){ EX.wrong.splice(i, 1); toast("已移出错题本"); }
  else { EX.wrong.push(id); toast("已加入错题本"); }
  if (typeof exSaveState === "function") exSaveState();
  if (typeof exRender === "function") exRender();
}

/* ---------- §5 公式搜索 ---------- */
var FORMULA_STATE = { list: null, loading: false, query: "", subject: "all", results: [] };
var FORMULA_SUBJECTS = [["math", "数学"], ["physics", "物理"], ["chem", "化学"]];
function formulaSubjectName(k){ var n = "全部"; FORMULA_SUBJECTS.forEach(function(s){ if (s[0] === k) n = s[1]; }); return n; }
function formulaLoad(){
  if (FORMULA_STATE.list) return Promise.resolve(FORMULA_STATE.list);
  if (FORMULA_STATE.loading) return Promise.resolve(null);
  FORMULA_STATE.loading = true;
  return fetch("data/formulas.json").then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(function(d){ FORMULA_STATE.list = (d && Array.isArray(d.formulas)) ? d.formulas : []; FORMULA_STATE.loading = false; return FORMULA_STATE.list; })
    .catch(function(){ FORMULA_STATE.loading = false; FORMULA_STATE.list = []; return []; });
}
function formulaMatches(f, q){
  if (!q) return true;
  var hay = [f.name, f.topic, f.latex, f.cond, f.note].join(" ").toLowerCase().replace(/\s+/g, "");
  var nq = q.toLowerCase().replace(/\s+/g, "");
  return hay.indexOf(nq) >= 0;
}
function formulaFiltered(){
  var list = FORMULA_STATE.list || [];
  return list.filter(function(f){
    if (FORMULA_STATE.subject !== "all" && f.subject !== FORMULA_STATE.subject) return false;
    return formulaMatches(f, FORMULA_STATE.query);
  });
}
function formulaTexHTML(tex){
  try {
    if (window.katex) return window.katex.renderToString(tex, { displayMode: false, throwOnError: false });
  } catch (e) {}
  return esc(tex);
}
function formulaCellHTML(s){
  /* 适用条件/备注含 LaTeX 记号（反斜杠、下标 _、上标 ^）时用 KaTeX 渲染，否则纯文本 */
  if (s && (s.indexOf("\\") >= 0 || s.indexOf("_") >= 0 || s.indexOf("^") >= 0)) return formulaTexHTML(s);
  return esc(s || "");
}
function formulaRender(){
  var host = $("g-formula-results"); if (!host) return;
  var chips = $("g-formula-chips");
  if (chips){
    var h = '<button type="button" class="g-chip' + (FORMULA_STATE.subject === "all" ? " on" : "") + '" data-formula-subject="all">全部</button>';
    FORMULA_SUBJECTS.forEach(function(s){
      h += '<button type="button" class="g-chip' + (FORMULA_STATE.subject === s[0] ? " on" : "") + '" data-formula-subject="' + s[0] + '">' + s[1] + '</button>';
    });
    chips.innerHTML = h;
  }
  if (!FORMULA_STATE.list && !FORMULA_STATE.loading){
    host.innerHTML = '<div class="g-card g-empty"><div class="g-note">正在加载公式库…</div></div>';
    formulaLoad().then(function(){ formulaRender(); });
    return;
  }
  var list = formulaFiltered();
  FORMULA_STATE.results = list;
  var cnt = $("g-formula-count");
  if (cnt) cnt.textContent = "共 " + list.length + " 条公式 · " + (FORMULA_STATE.list ? FORMULA_STATE.list.length : 0) + " 条在库";
  if (!list.length){
    host.innerHTML = '<div class="g-card g-empty"><div class="g-big">🔍</div><div style="font-size:15px;font-weight:600">没有找到相关公式</div><p class="g-note" style="margin:8px 0 0">换个关键词试试，如“等差数列”“三角”“向量”“电磁学”。</p></div>';
    return;
  }
  var t = '<div class="fx-table-wrap"><table class="fx-table"><thead><tr><th style="width:22%">公式名</th><th style="width:34%">公式</th><th style="width:22%">适用条件</th><th>备注</th></tr></thead><tbody>';
  list.forEach(function(f){
    t += '<tr><td><b>' + esc(f.name) + '</b><div class="fx-topic">' + esc(formulaSubjectName(f.subject)) + ' · ' + esc(f.topic) + ' · ' + esc(f.grade) + '</div></td>'
      + '<td class="fx-tex">' + formulaTexHTML(f.latex) + '</td>'
      + '<td>' + formulaCellHTML(f.cond) + '</td><td>' + formulaCellHTML(f.note) + '</td></tr>';
  });
  t += '</tbody></table></div>';
  host.innerHTML = t;
}
function formulaTableHTML(){
  var list = FORMULA_STATE.results || [];
  var t = '<div style="font-family:-apple-system,\'PingFang SC\',sans-serif;padding:24px;color:#111">'
    + '<h2 style="font-size:20px;margin:0 0 4px">公式表 · StudyBot</h2>'
    + '<p style="font-size:13px;color:#666;margin:0 0 16px">共 ' + list.length + ' 条 · ' + (FORMULA_STATE.query ? ('关键词“' + esc(FORMULA_STATE.query) + '”') : '全部公式') + '</p>'
    + '<table style="border-collapse:collapse;width:100%;font-size:14px"><thead><tr>'
    + '<th style="border:1px solid #ccc;padding:8px;text-align:left">公式名</th><th style="border:1px solid #ccc;padding:8px;text-align:left">公式</th>'
    + '<th style="border:1px solid #ccc;padding:8px;text-align:left">适用条件</th><th style="border:1px solid #ccc;padding:8px;text-align:left">备注</th></tr></thead><tbody>';
  list.forEach(function(f){
    t += '<tr><td style="border:1px solid #ccc;padding:8px"><b>' + esc(f.name) + '</b><br/><span style="font-size:12px;color:#666">' + esc(formulaSubjectName(f.subject)) + ' · ' + esc(f.topic) + '</span></td>'
      + '<td style="border:1px solid #ccc;padding:8px">' + formulaTexHTML(f.latex) + '</td>'
      + '<td style="border:1px solid #ccc;padding:8px">' + formulaCellHTML(f.cond) + '</td>'
      + '<td style="border:1px solid #ccc;padding:8px">' + formulaCellHTML(f.note) + '</td></tr>';
  });
  return t + '</tbody></table></div>';
}
function formulaRasterize(cb){
  /* 首选 html2canvas 直接渲染 DOM（不经过 SVG 图片，不会污染画布）；失败再走 SVG foreignObject 兜底 */
  var done = false;
  function finish(b, cv){ if (done) return; done = true; cb(b, cv); }
  if (window.html2canvas){
    try {
      var wrap = document.createElement("div");
      wrap.style.cssText = "position:fixed;left:-10000px;top:0;width:900px;background:#fff;";
      wrap.innerHTML = formulaTableHTML();
      document.body.appendChild(wrap);
      window.html2canvas(wrap, { backgroundColor: "#ffffff", scale: 2 }).then(function(cv){
        try { wrap.parentNode.removeChild(wrap); } catch (e) {}
        try { cv.toBlob(function(b){ finish(b, cv); }, "image/png"); } catch (e) { finish(null, null); }
      }).catch(function(){ try { wrap.parentNode.removeChild(wrap); } catch (e) {} formulaRasterizeSVG(finish); });
      return;
    } catch (e) { /* fall through to SVG */ }
  }
  formulaRasterizeSVG(finish);
}
function formulaRasterizeSVG(cb){
  var html = formulaTableHTML();
  var w = 900, h = Math.min(4000, 120 + (FORMULA_STATE.results || []).length * 72);
  var svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '">'
    + '<foreignObject width="100%" height="100%"><div xmlns="http://www.w3.org/1999/xhtml">' + html + '</div></foreignObject></svg>';
  var url = URL.createObjectURL(new Blob([svg], { type: "image/svg+xml;charset=utf-8" }));
  var img = new Image();
  img.onload = function(){
    try {
      var cv = document.createElement("canvas"); cv.width = w; cv.height = h;
      var ctx = cv.getContext("2d"); if (!ctx){ URL.revokeObjectURL(url); cb(null, null); return; } ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, w, h);
      ctx.drawImage(img, 0, 0);
      URL.revokeObjectURL(url);
      cv.toBlob(function(b){ cb(b, cv); }, "image/png");
    } catch (e) { URL.revokeObjectURL(url); cb(null, null); }
  };
  img.onerror = function(){ URL.revokeObjectURL(url); cb(null, null); };
  img.src = url;
}
function shareBlobFile(fileName, blob, mime){
  var fs = capPlugin("Filesystem"), share = capPlugin("Share");
  if (!fs || !share || !isNative()){
    try {
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob); a.download = fileName; a.click();
      setTimeout(function(){ URL.revokeObjectURL(a.href); }, 5000);
      toast("已开始下载 " + fileName);
    } catch (e) { toast("当前环境不支持分享"); }
    return;
  }
  var reader = new FileReader();
  reader.onload = function(){
    var b64 = String(reader.result || "").split(",")[1] || "";
    fs.writeFile({ path: "export/" + fileName, data: b64, directory: "CACHE", recursive: true }).then(function(){
      return fs.getUri({ path: "export/" + fileName, directory: "CACHE" });
    }).then(function(r){ return share.share({ title: fileName, url: r.uri, dialogTitle: "分享" + fileName }); })
    .catch(function(e){ toast("导出失败：" + (e && e.message ? e.message : "未知错误")); });
  };
  reader.readAsDataURL(blob);
}
function formulaExport(kind){
  var list = FORMULA_STATE.results || [];
  if (!list.length){ toast("没有可导出的公式，先搜索出结果"); return; }
  toast(kind === "pdf" ? "正在生成 PDF…" : "正在生成图片…");
  formulaRasterize(function(blob, cv){
    if (!blob){ toast("生成失败：当前环境不支持离线渲染，请重试"); return; }
    if (kind === "img"){ shareBlobFile("公式表.png", blob, "image/png"); return; }
    try {
      if (!window.jspdf || !window.jspdf.jsPDF){ toast("PDF 组件未加载"); return; }
      var pdf = new window.jspdf.jsPDF({ orientation: "p", unit: "pt", format: "a4" });
      var pw = pdf.internal.pageSize.getWidth(), ph = pdf.internal.pageSize.getHeight();
      var iw = cv.width, ih = cv.height, scale = Math.min(pw / iw, ph / ih);
      var pages = Math.ceil((ih * scale) / ph);
      for (var p = 0; p < pages; p++){
        if (p > 0) pdf.addPage();
        var sy = p * ph / scale;
        var sh = Math.min(ih - sy, ph / scale);
        var tmp = document.createElement("canvas"); tmp.width = iw; tmp.height = Math.max(1, Math.round(sh));
        tmp.getContext("2d").drawImage(cv, 0, sy, iw, sh, 0, 0, iw, Math.round(sh));
        pdf.addImage(tmp.toDataURL("image/png"), "PNG", 0, 0, iw * scale, sh * scale);
      }
      shareBlobFile("公式表.pdf", pdf.output("blob"), "application/pdf");
    } catch (e) { toast("生成 PDF 失败：" + (e && e.message ? e.message : "")); }
  });
}
function openFormulaView(){
  $("g-home-main").style.display = "none";
  $("g-subject-view").classList.remove("active");
  $("g-detail-view").classList.remove("active");
  var d = $("g-demo-view"); if (d) d.classList.remove("active");
  $("g-formula-view").classList.add("active");
  formulaRender();
  window.scrollTo(0, 0);
}
function closeFormulaView(){
  $("g-formula-view").classList.remove("active");
  $("g-home-main").style.display = "";
  if (typeof renderHome === "function") renderHome();
  if (typeof renderHomeQuick === "function") renderHomeQuick();
  window.scrollTo(0, 0);
}

/* ---------- §6 图形演示 ---------- */
var DEMO_STATE = { subject: "math", grade: "全部", tab: "models", query: "", current: null, raf: 0, three: null, sim: null };
var DEMO_MATH = [
  { id: "sin", name: "正弦函数", expr: "a*sin(b*x+c)+d", family: "sin", grade: "高一", kw: "sinx 正弦函数图像 正弦", desc: "y=A sin(Bx+C)+D，可调振幅/周期/相位/上下平移" },
  { id: "cos", name: "余弦函数", expr: "a*cos(b*x+c)+d", family: "cos", grade: "高一", kw: "cosx 余弦函数图像 余弦", desc: "y=A cos(Bx+C)+D，与正弦函数只差一个相位" },
  { id: "tan", name: "正切函数", expr: "a*tan(b*x+c)+d", family: "tan", grade: "高一", kw: "tanx 正切函数图像 正切", desc: "y=A tan(Bx+C)+D，渐近线用虚线标出" },
  { id: "linear", name: "一次函数", expr: "a*x+b", family: "linear", grade: "高一", kw: "一次函数 直线 斜率", desc: "y=kx+b，调斜率与截距" },
  { id: "quadratic", name: "二次函数", expr: "a*x^2+b*x+c", family: "quadratic", grade: "高一", kw: "二次函数 抛物线 顶点 对称轴", desc: "y=ax²+bx+c，顶点与对称轴虚线标出" },
  { id: "exp", name: "指数函数", expr: "a*exp(b*x)+d", family: "exp", grade: "高一", kw: "指数函数 exp 增长", desc: "y=a·e^{bx}+d，水平渐近线虚线标出" },
  { id: "log", name: "对数函数", expr: "a*log(x)+d", family: "log", grade: "高一", kw: "对数函数 ln log", desc: "y=a·ln x+d（log 即自然对数），渐近线 x=0" },
  { id: "custom", name: "自定义函数", expr: "sin(x)+x/5", family: "custom", grade: "高二", kw: "自定义 函数 DIY", desc: "输入任意表达式，如 sin(x)+x/5、x^3-3*x" }
];
var DEMO_PHYS = [
  { id: "projectile", name: "平抛 / 斜抛运动", grade: "高一", kw: "平抛 斜抛 抛体 抛物线", desc: "输入初速度、角度、高度，在线模拟运动轨迹" },
  { id: "accel", name: "匀变速直线运动", grade: "高一", kw: "匀变速 直线运动 加速度", desc: "输入初速度与加速度，看位移与速度随时间变化" },
  { id: "circular", name: "圆周运动", grade: "高一", kw: "圆周运动 向心力 角速度", desc: "输入半径与角速度，模拟匀速圆周运动" },
  { id: "collision", name: "弹性 / 非弹性碰撞", grade: "高二", kw: "碰撞 动量守恒 弹性 非弹性", desc: "输入两球质量与初速度，模拟一维碰撞前后速度" }
];
var DEMO_CHEM = [
  { id: "nacl", name: "NaCl 晶体结构", grade: "高一", kw: "氯化钠 晶体 氯化钠晶体 离子晶体", eq: "NaCl（离子晶体）", note: "Na⁺ 与 Cl⁻ 交替排列的立方晶格；硬而脆，熔融或溶于水能导电。" },
  { id: "ch4", name: "甲烷分子 CH₄", grade: "高二", kw: "甲烷 四面体 分子构型", eq: "CH₄", note: "正四面体构型，键角 109°28′，非极性分子。" },
  { id: "nh3", name: "氨分子 NH₃", grade: "高二", kw: "氨 三角锥 分子构型", eq: "NH₃", note: "三角锥构型，键角 107°，有一对孤电子对，极性分子。" },
  { id: "h2o", name: "水分子 H₂O", grade: "高二", kw: "水 V形 弯曲 分子构型", eq: "H₂O", note: "V 形（折线形）构型，键角约 104.5°，极性分子。" },
  { id: "co2", name: "二氧化碳分子 CO₂", grade: "高二", kw: "二氧化碳 直线形 分子构型", eq: "CO₂", note: "直线形构型，键角 180°，非极性分子。" },
  { id: "diamond", name: "金刚石晶体结构", grade: "高一", kw: "金刚石 共价晶体 碳", eq: "C（共价晶体）", note: "每个碳原子与 4 个碳原子以共价键结合，空间网状结构，硬度大。" },
  { id: "electrolysis", name: "电解水", grade: "高二", kw: "电解水 电解 氢气 氧气", eq: "2H₂O ═通电═ 2H₂↑ + O₂↑", note: "现象：两极均产生气泡，正极（氧气）与负极（氢气）体积比约 1∶2。" },
  { id: "neutralization", name: "酸碱中和反应", grade: "高二", kw: "酸碱中和 盐酸 氢氧化钠 中和反应", eq: "HCl + NaOH ═══ NaCl + H₂O", note: "现象：放热；实质是 H⁺ + OH⁻ ═══ H₂O。" }
];
function demoChemNote(){ return "化学模拟本轮只做策展式预制模型（上表 8 个），未实现通用化学模拟，原因是每种反应需单独建模：任意输入物质与仪器就自动模拟反应本轮不做。"; }
function demoAllModels(){
  var out = [];
  DEMO_MATH.forEach(function(m){ out.push({ kind: "math", subject: "math", id: m.id, name: m.name, grade: m.grade, kw: m.kw, desc: m.desc }); });
  DEMO_PHYS.forEach(function(m){ out.push({ kind: "phys", subject: "physics", id: m.id, name: m.name, grade: m.grade, kw: m.kw, desc: m.desc }); });
  DEMO_CHEM.forEach(function(m){ out.push({ kind: "chem", subject: "chem", id: m.id, name: m.name, grade: m.grade, kw: m.kw, desc: m.note, eq: m.eq, note: m.note }); });
  return out;
}
function demoFiltered(){
  var q = (DEMO_STATE.query || "").toLowerCase().replace(/\s+/g, "");
  return demoAllModels().filter(function(m){
    if (DEMO_STATE.subject === "bio") return false;
    if (DEMO_STATE.subject !== "all" && m.subject !== DEMO_STATE.subject) return false;
    if (DEMO_STATE.grade !== "全部" && m.grade !== DEMO_STATE.grade) return false;
    if (!q) return true;
    return (m.name + " " + m.kw + " " + (m.desc || "")).toLowerCase().replace(/\s+/g, "").indexOf(q) >= 0;
  });
}
function demoRender(){
  var host = $("g-demo-list"); if (!host) return;
  var subjHost = $("g-demo-subjects"), gradeHost = $("g-demo-grades"), tabHost = $("g-demo-tabs");
  if (subjHost){
    var subs = [["math", "数学"], ["physics", "物理"], ["chem", "化学"], ["bio", "生物"]];
    var h = "";
    subs.forEach(function(s){ h += '<button type="button" class="g-chip' + (DEMO_STATE.subject === s[0] ? " on" : "") + '" data-demo-subject="' + s[0] + '">' + s[1] + '</button>'; });
    subjHost.innerHTML = h;
  }
  if (gradeHost){
    var g = "";
    ["全部", "高一", "高二", "高三"].forEach(function(x){ g += '<button type="button" class="g-chip' + (DEMO_STATE.grade === x ? " on" : "") + '" data-demo-grade="' + x + '">' + x + '</button>'; });
    gradeHost.innerHTML = g;
  }
  if (tabHost){
    tabHost.innerHTML = '<button type="button" class="g-chip' + (DEMO_STATE.tab === "models" ? " on" : "") + '" data-demo-tab="models">模型目录</button>'
      + '<button type="button" class="g-chip' + (DEMO_STATE.tab === "papers" ? " on" : "") + '" data-demo-tab="papers">真题</button>';
  }
  var detail = $("g-demo-detail");
  if (DEMO_STATE.tab === "papers"){
    host.innerHTML = '<div class="g-card g-empty"><div style="font-size:15px;font-weight:600">图形演示的配套真题在“搜索”Tab 里找</div>'
      + '<p class="g-note" style="margin:8px 0 12px">本轮图形演示只做模型本身；配套真题请到搜索页按科目与年份检索。</p>'
      + '<button class="g-btn small" type="button" data-demo-goto-search>去搜索真题 ›</button></div>';
    if (detail) detail.innerHTML = "";
    return;
  }
  if (DEMO_STATE.subject === "bio"){
    host.innerHTML = '<div class="g-card g-empty"><div class="g-big">🌱</div><div style="font-size:15px;font-weight:600">生物模型本轮未交付</div><p class="g-note" style="margin:8px 0 0">本轮图形演示只做数学 8 个、物理 4 个、化学 8 个模型；生物模型不在本轮范围内。</p></div>';
    if (detail) detail.innerHTML = "";
    return;
  }
  var list = demoFiltered();
  if (!list.length){
    host.innerHTML = '<div class="g-card g-empty"><div class="g-big">🔍</div><div style="font-size:15px;font-weight:600">没有找到相关模型</div><p class="g-note" style="margin:8px 0 0">换个关键词试试，如“sinx”“正弦”“平抛”“碰撞”“甲烷”。</p></div>';
    return;
  }
  var hh = "";
  list.forEach(function(m){
    hh += '<button type="button" class="g-card g-demo-item" data-demo-open="' + m.kind + ":" + m.id + '">'
      + '<span class="g-t"><b>' + esc(m.name) + '</b><span>' + esc(m.desc || "") + '</span></span>'
      + '<span class="g-chev">›</span></button>';
  });
  host.innerHTML = hh;
}
function openDemoView(){
  $("g-home-main").style.display = "none";
  $("g-subject-view").classList.remove("active");
  $("g-detail-view").classList.remove("active");
  var f = $("g-formula-view"); if (f) f.classList.remove("active");
  $("g-demo-view").classList.add("active");
  demoRender();
  window.scrollTo(0, 0);
}
function closeDemoView(){
  demoStopAll();
  $("g-demo-view").classList.remove("active");
  $("g-home-main").style.display = "";
  if (typeof renderHome === "function") renderHome();
  if (typeof renderHomeQuick === "function") renderHomeQuick();
  window.scrollTo(0, 0);
}
function demoStopAll(){
  if (DEMO_STATE.raf){ try { cancelAnimationFrame(DEMO_STATE.raf); } catch (e) {} DEMO_STATE.raf = 0; }
  if (DEMO_STATE.sim){ DEMO_STATE.sim.running = false; DEMO_STATE.sim = null; }
  if (DEMO_STATE.three){ try { if (DEMO_STATE.three.renderer) DEMO_STATE.three.renderer.dispose(); } catch (e) {} DEMO_STATE.three = null; }
  DEMO_STATE.current = null;
}

/* ----- 表达式解析器（自研，安全：只认数字/x/常量/给定函数） ----- */
function demoParseExpr(src){
  var s = String(src || "").replace(/\s+/g, "").replace(/π/g, "pi");
  var pos = 0;
  function peek(){ return s.charAt(pos); }
  function eat(c){ if (s.charAt(pos) === c){ pos++; return true; } return false; }
  function parseExpr(){
    var v = parseTerm();
    while (pos < s.length){
      if (eat("+")) v = (function(a, b){ return function(x){ return a(x) + b(x); }; })(v, parseTerm());
      else if (eat("-")) v = (function(a, b){ return function(x){ return a(x) - b(x); }; })(v, parseTerm());
      else break;
    }
    return v;
  }
  function parseTerm(){
    var v = parseFactor();
    while (pos < s.length){
      if (eat("*")) v = (function(a, b){ return function(x){ return a(x) * b(x); }; })(v, parseFactor());
      else if (eat("/")) v = (function(a, b){ return function(x){ return a(x) / b(x); }; })(v, parseFactor());
      else break;
    }
    return v;
  }
  function parseFactor(){
    var base = parseUnary();
    if (eat("^")){
      var ex = parseFactor();
      return (function(a, b){ return function(x){ return Math.pow(a(x), b(x)); }; })(base, ex);
    }
    return base;
  }
  function parseUnary(){
    if (eat("-")){ var v = parseUnary(); return function(x){ return -v(x); }; }
    if (eat("+")) return parseUnary();
    return parsePrimary();
  }
  function parsePrimary(){
    if (eat("(")){ var v = parseExpr(); if (!eat(")")) throw new Error("括号不匹配"); return v; }
    var m = /^[0-9]*\.?[0-9]+/.exec(s.slice(pos));
    if (m){ pos += m[0].length; var n = parseFloat(m[0]); return function(){ return n; }; }
    var id = /^[a-zA-Z]+/.exec(s.slice(pos));
    if (id){
      var name = id[0].toLowerCase(); pos += id[0].length;
      if (name === "x") return function(x){ return x; };
      if (name === "pi") return function(){ return Math.PI; };
      if (name === "e") return function(){ return Math.E; };
      var fn = { sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan, ln: Math.log, log: Math.log, log10: function(v){ return Math.log10 ? Math.log10(v) : Math.log(v) / Math.LN10; }, sqrt: Math.sqrt, abs: Math.abs, exp: Math.exp }[name];
      if (!fn) throw new Error("不支持的函数 " + name);
      if (!eat("(")) throw new Error("函数后缺少括号");
      var arg = parseExpr();
      if (!eat(")")) throw new Error("括号不匹配");
      return (function(f, a){ return function(x){ return f(a(x)); }; })(fn, arg);
    }
    throw new Error("无法解析 @" + pos);
  }
  var fn = parseExpr();
  if (pos !== s.length) throw new Error("表达式末尾有多余字符");
  return fn;
}
function demoEvalAt(fn, x){ try { var v = fn(x); return (typeof v === "number" && isFinite(v)) ? v : NaN; } catch (e) { return NaN; } }

/* ----- 函数 DIY：2D 绘图 + 特征标记 ----- */
function demoMathModel(id){
  for (var i = 0; i < DEMO_MATH.length; i++) if (DEMO_MATH[i].id === id) return DEMO_MATH[i];
  return DEMO_MATH[0];
}
function demoOpenMath(id){
  demoStopAll();
  var m = demoMathModel(id);
  DEMO_STATE.current = { kind: "math", id: id, a: 1, b: 1, c: 0, d: 0, view3d: false };
  var host = $("g-demo-detail"); if (!host) return;
  var params = "";
  if (m.family === "sin" || m.family === "cos" || m.family === "tan")
    params = '<label class="fx-pl">振幅 A <input type="range" min="0.5" max="3" step="0.5" value="1" data-demo-param="a"><span data-demo-param-val="a">1</span></label>'
      + '<label class="fx-pl">周期系数 B <input type="range" min="0.5" max="3" step="0.5" value="1" data-demo-param="b"><span data-demo-param-val="b">1</span></label>'
      + '<label class="fx-pl">相位 C <input type="range" min="-3.14" max="3.14" step="0.1" value="0" data-demo-param="c"><span data-demo-param-val="c">0</span></label>'
      + '<label class="fx-pl">平移 D <input type="range" min="-2" max="2" step="0.5" value="0" data-demo-param="d"><span data-demo-param-val="d">0</span></label>';
  else if (m.family === "linear")
    params = '<label class="fx-pl">斜率 k <input type="range" min="-3" max="3" step="0.5" value="1" data-demo-param="a"><span data-demo-param-val="a">1</span></label>'
      + '<label class="fx-pl">截距 b <input type="range" min="-3" max="3" step="0.5" value="0" data-demo-param="b"><span data-demo-param-val="b">0</span></label>';
  else if (m.family === "quadratic")
    params = '<label class="fx-pl">a <input type="range" min="-2" max="2" step="0.5" value="1" data-demo-param="a"><span data-demo-param-val="a">1</span></label>'
      + '<label class="fx-pl">b <input type="range" min="-3" max="3" step="0.5" value="0" data-demo-param="b"><span data-demo-param-val="b">0</span></label>'
      + '<label class="fx-pl">c <input type="range" min="-3" max="3" step="0.5" value="0" data-demo-param="c"><span data-demo-param-val="c">0</span></label>';
  else if (m.family === "exp" || m.family === "log")
    params = '<label class="fx-pl">系数 a <input type="range" min="0.5" max="3" step="0.5" value="1" data-demo-param="a"><span data-demo-param-val="a">1</span></label>'
      + '<label class="fx-pl">指数系数 b <input type="range" min="0.5" max="2" step="0.5" value="1" data-demo-param="b"><span data-demo-param-val="b">1</span></label>'
      + '<label class="fx-pl">平移 d <input type="range" min="-2" max="2" step="0.5" value="0" data-demo-param="d"><span data-demo-param-val="d">0</span></label>';
  host.innerHTML = '<div class="g-card" style="padding:14px 16px">'
    + '<div style="display:flex;align-items:center;gap:10px"><button class="g-btn ghost small" type="button" data-demo-back>‹ 返回目录</button><b style="font-size:16px">' + esc(m.name) + '</b></div>'
    + '<p class="g-note" style="margin:8px 0 0">' + esc(m.desc) + ' · 当前表达式：<span id="g-demo-expr-label">' + esc(m.expr) + '</span></p>'
    + '<div style="display:flex;gap:8px;margin-top:10px"><input class="g-input glass-input" id="g-demo-expr" type="text" value="' + esc(m.expr) + '" style="flex:1;min-width:0" placeholder="输入表达式，如 sin(x)+x/5"><button class="g-btn small" type="button" data-demo-apply-expr>应用</button></div>'
    + '<div class="fx-params">' + params + '</div>'
    + '<div class="fx-canvas-wrap"><canvas id="g-demo-canvas" width="680" height="440"></canvas></div>'
    + '<div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap"><button class="g-btn small" type="button" data-demo-view3d>切换 3D 视角</button><span class="g-note" id="g-demo-view-note" style="align-self:center">2D 视图 · 拖动 3D 视图可旋转</span></div>'
    + '<div id="g-demo-features" style="margin-top:10px"></div>'
    + '</div>';
  demoDrawMath();
}
function demoMathFn(){
  var cur = DEMO_STATE.current, m = demoMathModel(cur.id);
  var expr = cur.customExpr || m.expr;
  var a = cur.a, b = cur.b, c = cur.c, d = cur.d;
  var src = expr.replace(/\ba\b/g, "(" + a + ")").replace(/\bb\b/g, "(" + b + ")").replace(/\bc\b/g, "(" + c + ")").replace(/\bd\b/g, "(" + d + ")");
  try { return { fn: demoParseExpr(src), src: src }; } catch (e) { return { fn: null, src: src, err: e.message }; }
}
function demoMathFeaturesData(fn){
  var x0 = -10, x1 = 10, N = 600, pts = [], zeros = [], extrema = [];
  for (var i = 0; i <= N; i++){ var x = x0 + (x1 - x0) * i / N; pts.push([x, demoEvalAt(fn, x)]); }
  for (var j = 1; j < pts.length; j++){
    var yA = pts[j - 1][1], yB = pts[j][1];
    if (isFinite(yA) && isFinite(yB) && yA !== 0 && yB !== 0 && ((yA < 0 && yB > 0) || (yA > 0 && yB < 0))){
      var lo = pts[j - 1][0], hi = pts[j][0];
      for (var it = 0; it < 30; it++){ var mid = (lo + hi) / 2; var ym = demoEvalAt(fn, mid); if ((yA < 0 && ym < 0) || (yA > 0 && ym > 0)) lo = mid; else hi = mid; }
      zeros.push((lo + hi) / 2);
    }
  }
  for (var k2 = 1; k2 < pts.length - 1; k2++){
    var y0v = pts[k2 - 1][1], y1v = pts[k2][1], y2v = pts[k2 + 1][1];
    if (isFinite(y0v) && isFinite(y1v) && isFinite(y2v)){
      if ((y1v >= y0v && y1v >= y2v && (y1v > y0v || y1v > y2v)) || (y1v <= y0v && y1v <= y2v && (y1v < y0v || y1v < y2v)))
        extrema.push([pts[k2][0], y1v]);
    }
  }
  return { zeros: zeros, extrema: extrema };
}
function demoMathFeaturesHTML(m, cur, zeros, extrema, aux){
  var fh = '<div style="font-size:14px;line-height:1.8">';
  fh += '<div><b>重要特征</b>（虚线为辅助线、实线为主曲线；<span style="color:#E8734A">●</span> 零点、<span style="color:#0E9F6E">●</span> 极值点）</div>';
  fh += '<div>零点：' + (zeros.length ? zeros.slice(0, 8).map(function(z){ return "x=" + z.toFixed(2); }).join("、") + (zeros.length > 8 ? " 等" : "") : "（当前区间内无）") + '</div>';
  fh += '<div>极值点：' + (extrema.length ? extrema.slice(0, 8).map(function(p){ return "(" + p[0].toFixed(2) + ", " + p[1].toFixed(2) + ")"; }).join("、") + (extrema.length > 8 ? " 等" : "") : "（当前区间内无）") + '</div>';
  if (m.family === "sin" || m.family === "cos") fh += '<div>周期 T=' + (2 * Math.PI / Math.abs(cur.b)).toFixed(2) + ' · 对称中心在零点处 · 对称轴在极值点处</div>';
  if (m.family === "quadratic" && cur.a !== 0){ var vx2 = -cur.b / (2 * cur.a), vy2 = cur.a * vx2 * vx2 + cur.b * vx2 + cur.c; fh += '<div>顶点 (' + vx2.toFixed(2) + ", " + vy2.toFixed(2) + ') · 对称轴 x=' + vx2.toFixed(2) + '</div>'; }
  if (aux.length) fh += '<div>辅助线：' + aux.join("、") + '</div>';
  fh += '</div>';
  return fh;
}
function demoDrawMath(){
  var cur = DEMO_STATE.current; if (!cur || cur.kind !== "math") return;
  var cv = $("g-demo-canvas"); if (!cv) return;
  if (cur.view3d){ demoDrawMath3D(); return; }
  var parsed = demoMathFn();
  var feat = $("g-demo-features");
  if (!parsed.fn){ if (feat) feat.innerHTML = '<p class="g-note">表达式解析失败：' + esc(parsed.err || "") + '。只支持数字、x、π、e、+ - * / ^ 与 sin/cos/tan/ln/log/sqrt/abs/exp。</p>'; return; }
  var ctx = cv.getContext("2d"), W = cv.width, H = cv.height;
  if (!ctx){ var m0 = demoMathModel(cur.id); var fd0 = demoMathFeaturesData(parsed.fn); if (feat) feat.innerHTML = demoMathFeaturesHTML(m0, cur, fd0.zeros, fd0.extrema, []) + '<p class="g-note">当前环境不支持 Canvas 2D 绘图，曲线未绘制，特征数据如上。</p>'; return; }
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, W, H);
  var x0 = -10, x1 = 10, y0 = -7, y1 = 7;
  function px(x){ return (x - x0) / (x1 - x0) * W; }
  function py(y){ return H - (y - y0) / (y1 - y0) * H; }
  ctx.strokeStyle = "#e5e7eb"; ctx.lineWidth = 1;
  for (var gx = -10; gx <= 10; gx += 2){ ctx.beginPath(); ctx.moveTo(px(gx), 0); ctx.lineTo(px(gx), H); ctx.stroke(); }
  for (var gy = -6; gy <= 6; gy += 2){ ctx.beginPath(); ctx.moveTo(0, py(gy)); ctx.lineTo(W, py(gy)); ctx.stroke(); }
  ctx.strokeStyle = "#9ca3af"; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(0, py(0)); ctx.lineTo(W, py(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(px(0), 0); ctx.lineTo(px(0), H); ctx.stroke();
  var m = demoMathModel(cur.id);
  /* 辅助线（虚线）：渐近线 / 对称轴 / 水平渐近线 */
  ctx.setLineDash([6, 5]); ctx.strokeStyle = "#9ca3af"; ctx.lineWidth = 1.2;
  var aux = [];
  if (m.family === "tan"){
    for (var k = -3; k <= 3; k++){
      var ax = (Math.PI / 2 + k * Math.PI - cur.c) / cur.b;
      if (ax > x0 && ax < x1){ ctx.beginPath(); ctx.moveTo(px(ax), 0); ctx.lineTo(px(ax), H); ctx.stroke(); aux.push("渐近线 x=" + ax.toFixed(2)); }
    }
  }
  if (m.family === "log"){ ctx.beginPath(); ctx.moveTo(px(0), 0); ctx.lineTo(px(0), H); ctx.stroke(); aux.push("渐近线 x=0"); }
  if (m.family === "exp"){ ctx.beginPath(); ctx.moveTo(0, py(cur.d)); ctx.lineTo(W, py(cur.d)); ctx.stroke(); aux.push("水平渐近线 y=" + cur.d); }
  if (m.family === "quadratic" && cur.a !== 0){
    var vx = -cur.b / (2 * cur.a);
    ctx.beginPath(); ctx.moveTo(px(vx), 0); ctx.lineTo(px(vx), H); ctx.stroke();
    aux.push("对称轴 x=" + vx.toFixed(2));
  }
  ctx.setLineDash([]);
  /* 主曲线（实线） */
  ctx.strokeStyle = "#2F6FED"; ctx.lineWidth = 2.5; ctx.beginPath();
  var started = false, prevY = 0;
  var N = 600, zeros = [], extrema = [], pts = [];
  for (var i = 0; i <= N; i++){
    var x = x0 + (x1 - x0) * i / N;
    var y = demoEvalAt(parsed.fn, x);
    pts.push([x, y]);
    if (!isFinite(y) || y < y0 - 3 || y > y1 + 3){ started = false; continue; }
    if (!started){ ctx.moveTo(px(x), py(y)); started = true; }
    else {
      if (Math.abs(y - prevY) > 4){ ctx.moveTo(px(x), py(y)); }
      else ctx.lineTo(px(x), py(y));
    }
    prevY = y;
  }
  ctx.stroke();
  /* 特征点：零点（采样符号变号 + 二分）与极值点 */
  for (var j = 1; j < pts.length; j++){
    var yA = pts[j - 1][1], yB = pts[j][1];
    if (isFinite(yA) && isFinite(yB) && yA !== 0 && yB !== 0 && ((yA < 0 && yB > 0) || (yA > 0 && yB < 0))){
      var lo = pts[j - 1][0], hi = pts[j][0];
      for (var it = 0; it < 30; it++){ var mid = (lo + hi) / 2; var ym = demoEvalAt(parsed.fn, mid); if ((yA < 0 && ym < 0) || (yA > 0 && ym > 0)) lo = mid; else hi = mid; }
      zeros.push((lo + hi) / 2);
    }
  }
  for (var k2 = 1; k2 < pts.length - 1; k2++){
    var y0v = pts[k2 - 1][1], y1v = pts[k2][1], y2v = pts[k2 + 1][1];
    if (isFinite(y0v) && isFinite(y1v) && isFinite(y2v)){
      if ((y1v >= y0v && y1v >= y2v && (y1v > y0v || y1v > y2v)) || (y1v <= y0v && y1v <= y2v && (y1v < y0v || y1v < y2v)))
        extrema.push([pts[k2][0], y1v]);
    }
  }
  ctx.fillStyle = "#E8734A";
  zeros.slice(0, 12).forEach(function(zx){ ctx.beginPath(); ctx.arc(px(zx), py(0), 4.5, 0, Math.PI * 2); ctx.fill(); });
  ctx.fillStyle = "#0E9F6E";
  extrema.slice(0, 12).forEach(function(p){ ctx.beginPath(); ctx.arc(px(p[0]), py(p[1]), 4.5, 0, Math.PI * 2); ctx.fill(); });
  if (feat) feat.innerHTML = demoMathFeaturesHTML(m, cur, zeros, extrema, aux);
}
function demoMakeOrbit(canvas, camera, render){
  var st = { theta: 0.7, phi: 1.05, r: 16, dragging: false, lx: 0, ly: 0 };
  function apply(){
    camera.position.set(st.r * Math.sin(st.phi) * Math.cos(st.theta), st.r * Math.cos(st.phi), st.r * Math.sin(st.phi) * Math.sin(st.theta));
    camera.lookAt(0, 0, 0); render();
  }
  canvas.style.touchAction = "none";
  canvas.addEventListener("pointerdown", function(ev){ st.dragging = true; st.lx = ev.clientX; st.ly = ev.clientY; try { canvas.setPointerCapture(ev.pointerId); } catch (e) {} });
  canvas.addEventListener("pointermove", function(ev){
    if (!st.dragging) return;
    st.theta -= (ev.clientX - st.lx) * 0.008; st.phi -= (ev.clientY - st.ly) * 0.008;
    st.phi = Math.max(0.15, Math.min(Math.PI - 0.15, st.phi));
    st.lx = ev.clientX; st.ly = ev.clientY; apply();
  });
  function end(){ st.dragging = false; }
  canvas.addEventListener("pointerup", end); canvas.addEventListener("pointercancel", end);
  canvas.addEventListener("wheel", function(ev){ ev.preventDefault(); st.r = Math.max(6, Math.min(40, st.r * (ev.deltaY > 0 ? 1.1 : 0.9))); apply(); }, { passive: false });
  apply();
  return { apply: apply };
}
function demoDrawMath3D(){
  var cur = DEMO_STATE.current; if (!cur) return;
  var cv = $("g-demo-canvas"); if (!cv) return;
  var note = $("g-demo-view-note"); if (note) note.textContent = "3D 视图 · 拖动旋转、滚轮缩放（Three.js 本地库）";
  if (!window.THREE){ if (note) note.textContent = "当前环境未加载 Three.js（本地库），请重试"; return; }
  var parsed = demoMathFn();
  if (!parsed.fn) return;
  var renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true }); }
  catch (e){ var n0 = $("g-demo-view-note"); if (n0) n0.textContent = "当前设备不支持 WebGL 3D，已保留 2D 视图"; cur.view3d = false; demoDrawMath(); return; }
  renderer.setSize(cv.width, cv.height, false);
  renderer.setClearColor(0xffffff, 1);
  var scene = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(50, cv.width / cv.height, 0.1, 200);
  var grid = new THREE.GridHelper(20, 20, 0x9ca3af, 0xe5e7eb);
  scene.add(grid);
  var axesMat = new THREE.LineBasicMaterial({ color: 0x6b7280 });
  [[-10, 0, 0, 10, 0, 0], [0, -7, 0, 0, 7, 0]].forEach(function(a){
    var g = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(a[0], a[1], a[2]), new THREE.Vector3(a[3], a[4], a[5])]);
    scene.add(new THREE.Line(g, axesMat));
  });
  var pts = [];
  for (var i = 0; i <= 400; i++){
    var x = -10 + 20 * i / 400, y = demoEvalAt(parsed.fn, x);
    if (isFinite(y) && y > -7 && y < 7) pts.push(new THREE.Vector3(x, y, 0));
  }
  var curve = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0x2f6fed, linewidth: 2 }));
  scene.add(curve);
  scene.add(new THREE.AmbientLight(0xffffff, 1));
  function render(){ renderer.render(scene, camera); }
  var orbit = demoMakeOrbit(cv, camera, render);
  DEMO_STATE.three = { renderer: renderer, scene: scene, camera: camera, orbit: orbit };
  render();
}

/* ----- 物理模拟（参数化，可暂停/调速/换视角） ----- */
function demoOpenPhys(id){
  demoStopAll();
  DEMO_STATE.current = { kind: "phys", id: id, view3d: false };
  var host = $("g-demo-detail"); if (!host) return;
  var meta = null;
  DEMO_PHYS.forEach(function(m){ if (m.id === id) meta = m; });
  if (!meta) return;
  var ctrl = "";
  if (id === "projectile")
    ctrl = '<label class="fx-pl">初速度 v₀ (m/s) <input type="number" id="g-demo-p-v0" value="10" step="1" min="1" max="30"></label>'
      + '<label class="fx-pl">抛射角 (°) <input type="number" id="g-demo-p-ang" value="45" step="5" min="0" max="90"></label>'
      + '<label class="fx-pl">初始高度 h (m) <input type="number" id="g-demo-p-h" value="0" step="1" min="0" max="20"></label>'
      + '<label class="fx-pl">重力 g <input type="number" id="g-demo-p-g" value="10" step="0.5" min="1" max="20"></label>';
  else if (id === "accel")
    ctrl = '<label class="fx-pl">初速度 v₀ (m/s) <input type="number" id="g-demo-p-v0" value="2" step="1" min="-10" max="20"></label>'
      + '<label class="fx-pl">加速度 a (m/s²) <input type="number" id="g-demo-p-a" value="1" step="0.5" min="-5" max="5"></label>'
      + '<label class="fx-pl">时长 (s) <input type="number" id="g-demo-p-t" value="10" step="1" min="2" max="30"></label>';
  else if (id === "circular")
    ctrl = '<label class="fx-pl">半径 r (m) <input type="number" id="g-demo-p-r" value="3" step="0.5" min="1" max="6"></label>'
      + '<label class="fx-pl">角速度 ω (rad/s) <input type="number" id="g-demo-p-w" value="1" step="0.2" min="0.2" max="3"></label>';
  else if (id === "collision")
    ctrl = '<label class="fx-pl">m₁ (kg) <input type="number" id="g-demo-p-m1" value="2" step="0.5" min="0.5" max="10"></label>'
      + '<label class="fx-pl">m₂ (kg) <input type="number" id="g-demo-p-m2" value="1" step="0.5" min="0.5" max="10"></label>'
      + '<label class="fx-pl">v₁ (m/s) <input type="number" id="g-demo-p-v1" value="3" step="0.5" min="-10" max="10"></label>'
      + '<label class="fx-pl">v₂ (m/s) <input type="number" id="g-demo-p-v2" value="0" step="0.5" min="-10" max="10"></label>'
      + '<label class="fx-pl">恢复系数 e <input type="number" id="g-demo-p-e" value="1" step="0.1" min="0" max="1"></label>'
      + '<p class="g-note" style="margin:4px 0 0">e=1 完全弹性碰撞；e=0 完全非弹性碰撞（碰后共速）。只模拟一维对心碰撞，不宣称通用物理引擎。</p>';
  host.innerHTML = '<div class="g-card" style="padding:14px 16px">'
    + '<div style="display:flex;align-items:center;gap:10px"><button class="g-btn ghost small" type="button" data-demo-back>‹ 返回目录</button><b style="font-size:16px">' + esc(meta.name) + '</b></div>'
    + '<p class="g-note" style="margin:8px 0 0">' + esc(meta.desc) + '</p>'
    + '<div class="fx-params">' + ctrl + '</div>'
    + '<div class="fx-canvas-wrap"><canvas id="g-demo-canvas" width="680" height="440"></canvas></div>'
    + '<div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap;align-items:center">'
    + '<button class="g-btn small" type="button" data-demo-sim-start>开始模拟</button>'
    + '<button class="g-btn ghost small" type="button" data-demo-sim-pause>暂停</button>'
    + '<button class="g-btn ghost small" type="button" data-demo-sim-reset>重置</button>'
    + '<label class="fx-pl" style="margin:0">速度 <input type="range" id="g-demo-sim-speed" min="0.25" max="3" step="0.25" value="1"><span id="g-demo-sim-speed-val">1×</span></label>'
    + ((id === "projectile" || id === "circular") ? '<button class="g-btn ghost small" type="button" data-demo-view3d>切换 3D 视角</button>' : '')
    + '</div>'
    + '<div id="g-demo-sim-readout" style="margin-top:10px;font-size:14px;line-height:1.8"></div>'
    + '</div>';
  DEMO_STATE.sim = { running: false, t: 0, last: 0, speed: 1, data: null };
  demoDrawPhysStatic();
}
function demoPhysParams(){
  function num(id, fb){ var el = $(id); var v = el ? parseFloat(el.value) : NaN; return isFinite(v) ? v : fb; }
  var cur = DEMO_STATE.current;
  if (cur.id === "projectile") return { v0: num("g-demo-p-v0", 10), ang: num("g-demo-p-ang", 45) * Math.PI / 180, h: num("g-demo-p-h", 0), g: num("g-demo-p-g", 10) };
  if (cur.id === "accel") return { v0: num("g-demo-p-v0", 2), a: num("g-demo-p-a", 1), T: num("g-demo-p-t", 10) };
  if (cur.id === "circular") return { r: num("g-demo-p-r", 3), w: num("g-demo-p-w", 1) };
  if (cur.id === "collision") return { m1: num("g-demo-p-m1", 2), m2: num("g-demo-p-m2", 1), v1: num("g-demo-p-v1", 3), v2: num("g-demo-p-v2", 0), e: num("g-demo-p-e", 1) };
  return {};
}
function demoDrawPhysStatic(){
  var cur = DEMO_STATE.current; if (!cur || cur.kind !== "phys") return;
  var cv = $("g-demo-canvas"); if (!cv) return;
  var ctx = cv.getContext("2d");
  if (!ctx) return;
  ctx.clearRect(0, 0, cv.width, cv.height); ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, cv.width, cv.height);
  ctx.fillStyle = "#6b7280"; ctx.font = "16px sans-serif"; ctx.textAlign = "center";
  ctx.fillText("调整参数后点“开始模拟”", cv.width / 2, cv.height / 2);
  var ro = $("g-demo-sim-readout"); if (ro) ro.textContent = "";
}
function demoSimStart(){
  var cur = DEMO_STATE.current; if (!cur || cur.kind !== "phys") return;
  var sim = DEMO_STATE.sim; if (!sim) return;
  sim.params = demoPhysParams(); sim.t = 0; sim.last = performance.now(); sim.running = true;
  if (cur.id === "collision"){
    var p = sim.params;
    var v1p = ((p.m1 - p.e * p.m2) * p.v1 + (1 + p.e) * p.m2 * p.v2) / (p.m1 + p.m2);
    var v2p = ((p.m2 - p.e * p.m1) * p.v2 + (1 + p.e) * p.m1 * p.v1) / (p.m1 + p.m2);
    sim.data = { v1p: v1p, v2p: v2p, x1: 150, x2: 450, collided: false,
      pBefore: p.m1 * p.v1 + p.m2 * p.v2, eBefore: 0.5 * p.m1 * p.v1 * p.v1 + 0.5 * p.m2 * p.v2 * p.v2,
      pAfter: p.m1 * v1p + p.m2 * v2p, eAfter: 0.5 * p.m1 * v1p * v1p + 0.5 * p.m2 * v2p * v2p };
  }
  function tick(now){
    if (!DEMO_STATE.sim || !DEMO_STATE.sim.running) return;
    var dt = Math.min(0.05, (now - sim.last) / 1000) * sim.speed;
    sim.last = now; sim.t += dt;
    demoDrawPhysFrame(sim.t);
    var done = demoSimDone(sim.t);
    if (done){ sim.running = false; demoDrawPhysFrame(sim.t); return; }
    DEMO_STATE.raf = requestAnimationFrame(tick);
  }
  DEMO_STATE.raf = requestAnimationFrame(tick);
}
function demoSimDone(t){
  var cur = DEMO_STATE.current, sim = DEMO_STATE.sim; if (!sim) return true;
  if (cur.id === "projectile"){
    var p = sim.params, y = p.h + p.v0 * Math.sin(p.ang) * t - 0.5 * p.g * t * t;
    return y <= 0 && t > 0.05;
  }
  if (cur.id === "accel") return t >= sim.params.T;
  if (cur.id === "circular") return false;
  if (cur.id === "collision") return t >= 6;
  return true;
}
function demoDrawPhysFrame(t){
  var cur = DEMO_STATE.current, sim = DEMO_STATE.sim; if (!cur || !sim) return;
  var cv = $("g-demo-canvas"); if (!cv) return;
  var ctx = cv.getContext("2d"), W = cv.width, H = cv.height;
  if (!ctx){ var f0 = $("g-demo-features"); if (f0) f0.innerHTML = '<p class="g-note">当前环境不支持 Canvas 2D 绘图，请在真机/浏览器中查看。</p>'; return; }
  ctx.clearRect(0, 0, W, H); ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, W, H);
  var ro = $("g-demo-sim-readout");
  if (cur.id === "projectile"){
    var p = sim.params;
    var x = p.v0 * Math.cos(p.ang) * t, y = p.h + p.v0 * Math.sin(p.ang) * t - 0.5 * p.g * t * t;
    if (y < 0) y = 0;
    var sx = W / 60, sy = H / 34, ox = 40, oy = H - 30;
    ctx.strokeStyle = "#e5e7eb"; ctx.beginPath(); ctx.moveTo(ox, oy); ctx.lineTo(W - 10, oy); ctx.stroke();
    ctx.strokeStyle = "#2F6FED"; ctx.lineWidth = 2; ctx.beginPath();
    var T = (p.v0 * Math.sin(p.ang) + Math.sqrt(Math.pow(p.v0 * Math.sin(p.ang), 2) + 2 * p.g * p.h)) / p.g;
    for (var i = 0; i <= 100; i++){
      var tt = T * i / 100, xx = p.v0 * Math.cos(p.ang) * tt, yy = p.h + p.v0 * Math.sin(p.ang) * tt - 0.5 * p.g * tt * tt;
      if (i === 0) ctx.moveTo(ox + xx * sx, oy - yy * sy); else ctx.lineTo(ox + xx * sx, oy - yy * sy);
    }
    ctx.stroke();
    ctx.fillStyle = "#E8734A"; ctx.beginPath(); ctx.arc(ox + x * sx, oy - y * sy, 8, 0, Math.PI * 2); ctx.fill();
    var vx = p.v0 * Math.cos(p.ang), vy = p.v0 * Math.sin(p.ang) - p.g * t;
    if (ro) ro.innerHTML = "t=" + t.toFixed(2) + " s · x=" + x.toFixed(1) + " m · y=" + y.toFixed(1) + " m · v<sub>x</sub>=" + vx.toFixed(1) + " m/s · v<sub>y</sub>=" + vy.toFixed(1) + " m/s · 飞行时间 " + T.toFixed(2) + " s · 射程 " + (p.v0 * Math.cos(p.ang) * T).toFixed(1) + " m";
  } else if (cur.id === "accel"){
    var p2 = sim.params;
    var s = p2.v0 * t + 0.5 * p2.a * t * t, v = p2.v0 + p2.a * t;
    var maxS = Math.max(1, p2.v0 * p2.T + 0.5 * p2.a * p2.T * p2.T);
    var px = 40 + (W - 100) * Math.max(0, Math.min(1, s / maxS));
    ctx.strokeStyle = "#9ca3af"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(30, H / 2); ctx.lineTo(W - 30, H / 2); ctx.stroke();
    ctx.fillStyle = "#2F6FED"; ctx.beginPath(); ctx.arc(px, H / 2, 12, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#111"; ctx.font = "14px sans-serif"; ctx.textAlign = "left";
    ctx.fillText("v₀=" + p2.v0 + " m/s，a=" + p2.a + " m/s²", 30, 40);
    if (ro) ro.innerHTML = "t=" + t.toFixed(2) + " s · 位移 s=" + s.toFixed(2) + " m · 速度 v=" + v.toFixed(2) + " m/s（v=v₀+at，s=v₀t+½at²）";
  } else if (cur.id === "circular"){
    var p3 = sim.params, cx = W / 2, cy = H / 2, R = Math.min(W, H) / 2 - 50;
    var ang = p3.w * t;
    ctx.strokeStyle = "#9ca3af"; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([5, 5]); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + R * Math.cos(ang), cy - R * Math.sin(ang)); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = "#111"; ctx.beginPath(); ctx.arc(cx, cy, 5, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#E8734A"; ctx.beginPath(); ctx.arc(cx + R * Math.cos(ang), cy - R * Math.sin(ang), 11, 0, Math.PI * 2); ctx.fill();
    var vv = p3.w * p3.r, aa = p3.w * p3.w * p3.r;
    if (ro) ro.innerHTML = "θ=" + (ang % (2 * Math.PI)).toFixed(2) + " rad · 线速度 v=ωr=" + vv.toFixed(2) + " m/s · 向心加速度 a=ω²r=" + aa.toFixed(2) + " m/s² · 周期 T=" + (2 * Math.PI / p3.w).toFixed(2) + " s";
  } else if (cur.id === "collision"){
    var p4 = sim.params, d = sim.data;
    if (!d) return;
    var dt = Math.min(t, 6);
    var v1c = d.collided ? d.v1p : p4.v1, v2c = d.collided ? d.v2p : p4.v2;
    /* 解析位置：碰撞前按初速度走，碰撞时刻 tc=(x2-x1)/(v1-v2)，之后按碰后速度走 */
    var tc = (p4.v1 !== p4.v2 && p4.v1 > p4.v2) ? (300 / Math.max(0.01, (p4.v1 - p4.v2) * 14)) : 1e9;
    var x1, x2;
    if (t < tc){ x1 = 120 + p4.v1 * t * 14; x2 = 420 + p4.v2 * t * 14; }
    else { var x1c = 120 + p4.v1 * tc * 14, x2c = 420 + p4.v2 * tc * 14; x1 = x1c + d.v1p * (t - tc) * 14; x2 = x2c + d.v2p * (t - tc) * 14; d.collided = true; }
    ctx.strokeStyle = "#9ca3af"; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(20, H / 2 + 40); ctx.lineTo(W - 20, H / 2 + 40); ctx.stroke();
    ctx.fillStyle = "#2F6FED"; ctx.beginPath(); ctx.arc(Math.max(20, Math.min(W - 20, x1)), H / 2, 22, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#E8734A"; ctx.beginPath(); ctx.arc(Math.max(20, Math.min(W - 20, x2)), H / 2, 18, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#fff"; ctx.font = "13px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("m₁", Math.max(20, Math.min(W - 20, x1)), H / 2 + 4);
    ctx.fillText("m₂", Math.max(20, Math.min(W - 20, x2)), H / 2 + 4);
    if (ro) ro.innerHTML = (d.collided ? "已碰撞 · " : "碰撞前 · ")
      + "v₁=" + (d.collided ? d.v1p : p4.v1).toFixed(2) + " m/s · v₂=" + (d.collided ? d.v2p : p4.v2).toFixed(2) + " m/s<br>"
      + "动量：碰前 " + d.pBefore.toFixed(2) + " kg·m/s，碰后 " + d.pAfter.toFixed(2) + " kg·m/s（守恒）<br>"
      + "动能：碰前 " + d.eBefore.toFixed(2) + " J，碰后 " + d.eAfter.toFixed(2) + " J" + (p4.e < 1 ? "（非弹性碰撞有机械能损失）" : "（弹性碰撞机械能守恒）");
  }
}

/* ----- 化学 3D 预制模型 ----- */
function demoChemAtom(color, r){
  var mat = new THREE.MeshLambertMaterial({ color: color });
  return new THREE.Mesh(new THREE.SphereGeometry(r, 24, 18), mat);
}
function demoChemBond(a, b){
  var dir = new THREE.Vector3().subVectors(b, a);
  var len = dir.length();
  var geo = new THREE.CylinderGeometry(0.09, 0.09, len, 10);
  var mesh = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ color: 0x9ca3af }));
  mesh.position.copy(a).add(b).multiplyScalar(0.5);
  mesh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.clone().normalize());
  return mesh;
}
function demoChemScene(canvas){
  var renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true }); }
  catch (e){ try { var c2 = canvas.getContext("2d"); if (c2){ c2.fillStyle = "#666"; c2.font = "16px sans-serif"; c2.fillText("当前设备不支持 WebGL 3D，无法显示该模型", 20, 40); } } catch (e2) {} return null; }
  renderer.setSize(canvas.width, canvas.height, false);
  renderer.setClearColor(0xffffff, 1);
  var scene = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(50, canvas.width / canvas.height, 0.1, 200);
  scene.add(new THREE.AmbientLight(0xffffff, 0.9));
  var dl = new THREE.DirectionalLight(0xffffff, 0.9); dl.position.set(5, 8, 6); scene.add(dl);
  function render(){ renderer.render(scene, camera); }
  var orbit = demoMakeOrbit(canvas, camera, render);
  DEMO_STATE.three = { renderer: renderer, scene: scene, camera: camera, orbit: orbit };
  return { scene: scene, render: render };
}
function demoOpenChem(id){
  demoStopAll();
  DEMO_STATE.current = { kind: "chem", id: id };
  var meta = null;
  DEMO_CHEM.forEach(function(m){ if (m.id === id) meta = m; });
  if (!meta) return;
  var host = $("g-demo-detail"); if (!host) return;
  host.innerHTML = '<div class="g-card" style="padding:14px 16px">'
    + '<div style="display:flex;align-items:center;gap:10px"><button class="g-btn ghost small" type="button" data-demo-back>‹ 返回目录</button><b style="font-size:16px">' + esc(meta.name) + '</b></div>'
    + '<p style="margin:10px 0 0;font-size:16px;font-weight:600">' + esc(meta.eq) + '</p>'
    + '<p class="g-note" style="margin:6px 0 0">' + esc(meta.note) + '</p>'
    + '<div class="fx-canvas-wrap"><canvas id="g-demo-canvas" width="680" height="440"></canvas></div>'
    + '<p class="g-note" style="margin-top:8px">3D 视图 · 拖动旋转、滚轮缩放（Three.js 本地库）。' + esc(demoChemNote()) + '</p>'
    + '</div>';
  demoBuildChem(id);
}
function demoBuildChem(id){
  var cv = $("g-demo-canvas"); if (!cv) return;
  if (!window.THREE){ var c0 = cv.getContext("2d"); if (c0) c0.fillText("Three.js 未加载", 20, 40); return; }
  var built = demoChemScene(cv);
  if (!built) return;
  var scene = built.scene;
  var C = { H: 0xf5f5f5, C: 0x333333, O: 0xe53935, N: 0x1e88e5, Na: 0x8e24aa, Cl: 0x43a047 };
  function atom(color, r, x, y, z){ var a = demoChemAtom(color, r); a.position.set(x, y, z); scene.add(a); return a; }
  function bond(a, b){ scene.add(demoChemBond(a.position, b.position)); }
  function water(ox, oy, oz, s){
    var o = atom(C.O, 0.55 * s, ox, oy, oz);
    var h1 = atom(C.H, 0.35 * s, ox - 0.7 * s, oy - 0.45 * s, oz + 0.2 * s);
    var h2 = atom(C.H, 0.35 * s, ox + 0.7 * s, oy - 0.45 * s, oz + 0.2 * s);
    bond(o, h1); bond(o, h2);
  }
  function h2mol(ox, oy, oz, s){
    var a1 = atom(C.H, 0.35 * s, ox - 0.4 * s, oy, oz), a2 = atom(C.H, 0.35 * s, ox + 0.4 * s, oy, oz);
    bond(a1, a2);
  }
  function o2mol(ox, oy, oz, s){
    var a1 = atom(C.O, 0.5 * s, ox - 0.55 * s, oy, oz), a2 = atom(C.O, 0.5 * s, ox + 0.55 * s, oy, oz);
    bond(a1, a2);
  }
  if (id === "nacl"){
    for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) for (var k = 0; k < 3; k++){
      var isNa = (i + j + k) % 2 === 0;
      atom(isNa ? C.Na : C.Cl, isNa ? 0.42 : 0.55, (i - 1) * 1.6, (j - 1) * 1.6, (k - 1) * 1.6);
    }
  } else if (id === "ch4"){
    var c0 = atom(C.C, 0.55, 0, 0, 0);
    var vs = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]];
    vs.forEach(function(v){ var h = atom(C.H, 0.35, v[0] * 0.95, v[1] * 0.95, v[2] * 0.95); bond(c0, h); });
  } else if (id === "nh3"){
    var n0 = atom(C.N, 0.55, 0, 0.4, 0);
    [[1, -0.7, 0.3], [-0.8, -0.7, 0.6], [-0.2, -0.7, -0.9]].forEach(function(v){ var h = atom(C.H, 0.35, v[0], v[1], v[2]); bond(n0, h); });
  } else if (id === "h2o"){
    water(0, 0.2, 0, 1.4);
  } else if (id === "co2"){
    var cc = atom(C.C, 0.5, 0, 0, 0);
    var o1 = atom(C.O, 0.55, -1.3, 0, 0), o2 = atom(C.O, 0.55, 1.3, 0, 0);
    bond(cc, o1); bond(cc, o2);
  } else if (id === "diamond"){
    var center = atom(C.C, 0.5, 0, 0, 0);
    var nb = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]];
    nb.forEach(function(v){
      var n = atom(C.C, 0.45, v[0] * 1.1, v[1] * 1.1, v[2] * 1.1); bond(center, n);
      var out = atom(C.C, 0.4, v[0] * 2.1, v[1] * 2.1, v[2] * 2.1); bond(n, out);
    });
  } else if (id === "electrolysis"){
    water(-2.2, 0.6, 0, 1); water(2.2, 0.6, 0, 1);
    h2mol(-2.6, -1.6, 0, 1); h2mol(0.4, -1.6, 0, 1); o2mol(2.6, -1.6, 0, 1);
  } else if (id === "neutralization"){
    var hclH = atom(C.H, 0.35, -2.9, 0.8, 0), hclCl = atom(C.Cl, 0.55, -2.0, 0.8, 0); bond(hclH, hclCl);
    var na = atom(C.Na, 0.45, 1.6, 0.8, 0), ohO = atom(C.O, 0.5, 2.5, 0.8, 0), ohH = atom(C.H, 0.35, 3.3, 0.8, 0); bond(na, ohO); bond(ohO, ohH);
    var naclNa = atom(C.Na, 0.45, -2.4, -1.5, 0), naclCl = atom(C.Cl, 0.55, -1.5, -1.5, 0); bond(naclNa, naclCl);
    water(2.2, -1.5, 0, 1);
  }
  built.render();
}

/* ----- 演示入口分发与事件接线 ----- */
function demoOpen(kind, id){
  if (kind === "math") demoOpenMath(id);
  else if (kind === "phys") demoOpenPhys(id);
  else if (kind === "chem") demoOpenChem(id);
}
function demoWireEvents(){
  document.addEventListener("input", function(ev){
    var t = ev.target;
    if (t && t.getAttribute && t.getAttribute("data-demo-param")){
      var cur = DEMO_STATE.current; if (!cur || cur.kind !== "math") return;
      cur[t.getAttribute("data-demo-param")] = parseFloat(t.value) || 0;
      var lab = document.querySelector('[data-demo-param-val="' + t.getAttribute("data-demo-param") + '"]');
      if (lab) lab.textContent = t.value;
      demoDrawMath();
    }
    if (t && t.id === "g-demo-sim-speed" && DEMO_STATE.sim){
      DEMO_STATE.sim.speed = parseFloat(t.value) || 1;
      var sv = $("g-demo-sim-speed-val"); if (sv) sv.textContent = t.value + "×";
    }
  });
  document.addEventListener("change", function(ev){
    var t = ev.target;
    if (t && (t.id === "g-demo-p-v0" || t.id === "g-demo-p-ang" || t.id === "g-demo-p-h" || t.id === "g-demo-p-g" || t.id === "g-demo-p-a" || t.id === "g-demo-p-t" || t.id === "g-demo-p-r" || t.id === "g-demo-p-w" || t.id === "g-demo-p-m1" || t.id === "g-demo-p-m2" || t.id === "g-demo-p-v1" || t.id === "g-demo-p-v2" || t.id === "g-demo-p-e")){
      demoDrawPhysStatic();
    }
  });
}
