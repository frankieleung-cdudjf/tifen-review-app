#!/usr/bin/env python3
"""PATCH-V8-3 core: long-press fix, 120fps CSS, splash guard, search pagination,
paper local bundling (code side), browser native (Capacitor Browser) + tabs/find/UA/private/share.
Applies to ~/workspace/goals/xinjiang-gaokao-physics-tutoring/app/www/index.html
All replacements assert exactly-once anchors; aborts on mismatch.
"""
import io, sys

P = "/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app/www/index.html"
s = io.open(P, encoding="utf-8").read()
orig_len = len(s)
n = [0]

def rep(old, new, must=1):
    c = s.count(old)
    assert c == must, "anchor count %d != %d for: %r" % (c, must, old[:90])
    globals()["s"] = s.replace(old, new)
    n[0] += 1

# ---------- 1. CSS: long-press / 120fps / simbar / accordion / tabs / pagination ----------
rep('.g-splash-sub{margin-top:8px;font-size:14px;opacity:.75}',
'''.g-splash-sub{margin-top:8px;font-size:14px;opacity:.75}
/* PATCH-V8-3-longpress: 杜绝设置页长按致页面突然缩小（根因：iOS 长按触发文本选择/系统呼出菜单，
 * 加上全宽卡片 :active 缩放 scale(.97) 在长按未抬起时不复位，整块卡片看起来像页面缩小了）。
 * 全 App 禁长按呼出、禁文本选择（输入框除外）、卡片按压只留透明度反馈，缩放只保留在小按钮上。 */
html,body{-webkit-touch-callout:none}
body{-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}
input,textarea,select,[contenteditable]{-webkit-user-select:text;user-select:text;-webkit-touch-callout:default}
/* PATCH-V8-3-120fps: 动画只用 transform/opacity；Tab 胶囊与开屏进 GPU 合成层；长列表分段渲染 */
#g-tabbar{transform:translateZ(0);will-change:transform}
.g-tab-pill{will-change:transform,opacity}
.g-subpage{transform:translateZ(0)}
.paper-row,.g-demo-rowwrap{content-visibility:auto;contain-intrinsic-size:auto 96px}
@media (prefers-reduced-motion:reduce){*{animation-duration:.01ms!important;transition-duration:.01ms!important}}
/* PATCH-V8-3: 模型手风琴内联展开（详情紧贴所点行下方，不再沉底） */
.g-demo-rowwrap{margin-bottom:8px}
.g-demo-inline{margin-top:8px}
.g-demo-inline .g-card{margin:0}
/* PATCH-V8-3: 通用动态演示条（每个模型 >=2 控件 + 动态过程 + 实时读数） */
.g-simbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:12px;padding:10px 12px;border-radius:12px;background:rgba(128,128,128,.12)}
.g-sim-live{margin-top:8px;font-size:14px;line-height:1.8}
.g-sim-phenom{margin-top:6px;font-size:13.5px;line-height:1.7;color:var(--label2,#666)}
/* PATCH-V8-3: 搜索分页按钮 */
.paper-more{display:block;width:100%;margin:12px 0;padding:12px;border-radius:12px}
/* PATCH-V8-3-overlap: 子页底部留白加高，主题段/提示条不再被 Tab 栏遮住 */
.g-subpage .g-wrap{padding-bottom:calc(120px + env(safe-area-inset-bottom))}
/* PATCH-V8-3-browser: 多标签条 + 查找条 */
.br-tabs{display:flex;gap:6px;overflow-x:auto;padding:8px 12px 4px;-webkit-overflow-scrolling:touch;scrollbar-width:none}
.br-tabs::-webkit-scrollbar{display:none}
.br-tab{flex:none;max-width:150px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;padding:7px 10px;border-radius:10px;background:rgba(128,128,128,.14);font-size:13px;color:var(--label)}
.br-tab.on{background:#0a84ff;color:#fff;font-weight:600}
.br-tab span{margin-left:6px;opacity:.7}
.br-tab-new{flex:none;padding:7px 10px;border-radius:10px;background:transparent;font-size:13px;color:var(--blue,#0a84ff);font-weight:600}
.br-findbar{display:flex;gap:6px;align-items:center;padding:6px 12px}
.br-findbar input{flex:1;min-width:0;padding:8px 10px;border-radius:10px;border:.5px solid var(--sep);font-size:14px}
[data-br-private-toggle].on{background:#111;color:#fff}''')

# ---------- 2. :active 缩放只留小按钮，全宽卡片改透明度 ----------
rep('.glass-card:active{transform:scale(.97) !important;}',
    '.glass-card:active{opacity:.88;} /* PATCH-V8-3-longpress: 卡片不再缩放 */')
rep('''#glass-app .g-chip:active, .ux-book-btn:active, .ux-chap-btn:active{
  transform:scale(.97) !important; transition:transform .45s cubic-bezier(0.34, 1.56, 0.64, 1);
}''',
'''#glass-app .g-chip:active, .ux-book-btn:active, .ux-chap-btn:active{
  opacity:.88; transition:opacity .2s ease;
}''')
rep('.g-card:active{transform:scale(.98); transition:transform .45s cubic-bezier(0.34, 1.56, 0.64, 1);} /* PATCH-ITEM3-v1 */',
    '.g-card:active{opacity:.88; transition:opacity .2s ease;} /* PATCH-V8-3-longpress: 卡片不再缩放 */')
rep('.g-mod:active{transform:scale(.98);}',
    '.g-mod:active{opacity:.88;} /* PATCH-V8-3-longpress */')

# ---------- 3. 开屏只出现一次 + switchTab 容错 + 全局错误记录 ----------
rep('''function hideSplash(){
  var sp = $("g-splash"); if (!sp) return;
  sp.classList.add("g-splash-done");''',
'''function hideSplash(){
  var sp = $("g-splash"); if (!sp || sp.__done) return; sp.__done = true;
  sp.classList.add("g-splash-done");''')
rep('''function switchTab(name){
  currentTab = name;''',
'''function switchTab(name){
  try {
  currentTab = name;''')
rep('''  if (name === "search") paperRender(); /* PATCH-V8-v1 */
  if (name === "ex") exRender();
}''',
'''  if (name === "search") paperRender(); /* PATCH-V8-v1 */
  if (name === "ex") exRender();
  } catch (e) { /* PATCH-V8-3: 切 Tab 抛错不再导致页面重载闪回首页（故障 3 加固）；错误记入本地诊断 */
    try { localStorage.setItem("tifen-js-err-v1", JSON.stringify({ at: Date.now(), where: "switchTab:" + name, msg: String((e && e.message) || e) })); } catch (e2) {}
    toast("切换遇到问题，已记录，可再点一次");
  }
}
window.addEventListener("error", function(ev){ try { localStorage.setItem("tifen-js-err-v1", JSON.stringify({ at: Date.now(), msg: String(ev.message || ev.error || "unknown"), src: ev.filename || "", line: ev.lineno || 0 })); } catch (e) {} });''')

# ---------- 4. 长按防护 JS：禁右键菜单、touchcancel 失焦；查找输入实时查找 ----------
rep('''  document.addEventListener("dblclick", function(ev){ ev.preventDefault(); }, { passive: false }); /* PATCH-V8-1: 禁双击缩放 */''',
'''  document.addEventListener("dblclick", function(ev){ ev.preventDefault(); }, { passive: false }); /* PATCH-V8-1: 禁双击缩放 */
  document.addEventListener("contextmenu", function(ev){ if (!(ev.target && ev.target.closest && ev.target.closest("input,textarea,select,[contenteditable]"))) ev.preventDefault(); }); /* PATCH-V8-3-longpress: 长按不呼出系统菜单 */
  document.addEventListener("touchcancel", function(){ if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); }, { passive: true }); /* PATCH-V8-3-longpress: 手势取消即失焦，防 :active 残留 */''')
rep('''    if (t && t.id === "g-demo-sim-speed" && DEMO_STATE.sim){''',
'''    if (t && t.id === "g-br-find" && t.value){ brFindInPage(t.value, 1, true); return; }
    if (t && t.id === "g-demo-sim-speed" && DEMO_STATE.sim){''')

# ---------- 5. 搜索分页：首屏只渲染 40 行 + 加载更多 ----------
rep('var PAPER_STATE = { index: null, loading: false, error: false, query: "", year: "all", subject: "all", byId: {} };',
    'var PAPER_STATE = { index: null, loading: false, error: false, query: "", year: "all", subject: "all", byId: {}, shown: 40, _filterSig: "" };')
rep('''  var h = "";
  list.forEach(function(p){ h += paperRowHTML(p); });
  host.innerHTML = h;
}''',
'''  var sig = PAPER_STATE.query + "|" + PAPER_STATE.year + "|" + PAPER_STATE.subject;
  if (PAPER_STATE._filterSig !== sig){ PAPER_STATE._filterSig = sig; PAPER_STATE.shown = 40; }
  var shown = Math.min(list.length, PAPER_STATE.shown || 40);
  var h = "";
  for (var i = 0; i < shown; i++) h += paperRowHTML(list[i]);
  if (shown < list.length) h += '<button type="button" class="g-btn paper-more" data-paper-more>加载更多（还剩 ' + (list.length - shown) + ' 套 · 已显示 ' + shown + ' / ' + list.length + '）</button>';
  host.innerHTML = h;
}''')
rep('''    var ppChipY = t.closest ? t.closest("[data-paper-chip-year]") : null; /* PATCH-V8-v1 */''',
'''    var ppMore = t.closest ? t.closest("[data-paper-more]") : null; /* PATCH-V8-3: 搜索分页加载更多（追加渲染，不整页重绘，滚动位置不动） */
    if (ppMore){ PAPER_STATE.shown = (PAPER_STATE.shown || 40) + 40; var list2 = paperFiltered(); var shown2 = Math.min(list2.length, PAPER_STATE.shown); var start2 = PAPER_STATE.shown - 40; var add = ""; for (var i2 = start2; i2 < shown2; i2++) add += paperRowHTML(list2[i2]); ppMore.outerHTML = add + (shown2 < list2.length ? '<button type="button" class="g-btn paper-more" data-paper-more>加载更多（还剩 ' + (list2.length - shown2) + ' 套 · 已显示 ' + shown2 + ' / ' + list2.length + '）</button>' : ""); return; }
    var ppChipY = t.closest ? t.closest("[data-paper-chip-year]") : null; /* PATCH-V8-v1 */''')

# ---------- 6.  stale note ----------
rep('当前索引为占位，仅含 2025 年新高考II卷数学 2 条。',
    '当前索引共 468 条（243 套试卷与答案解析），近五年高频卷随包离线，其余按需下载。')

# ---------- 7. 真题随包离线：状态 / 行按钮 / 下载 / 预览 ----------
rep('''  var part = dlGetPart(p.id);
  if (part) return part.status === "failed" ? "failed" : "paused";''',
'''  var part = dlGetPart(p.id);
  if (part) return part.status === "failed" ? "failed" : "paused";
  if (p.local) return "local"; /* PATCH-V8-3: 随包离线，无需下载 */''')
rep('''    h += '<span class="paper-done">✓ 已下载</span>';
    h += '<button class="g-btn ghost small" type="button" data-paper-preview="' + esc(p.id) + '">预览</button>';
    h += '<button class="g-btn ghost small" type="button" data-paper-share="' + esc(p.id) + '">分享</button>';
    h += '<button class="g-btn ghost small" type="button" data-dl-delete="' + esc(p.id) + '" data-dl-title="' + esc(p.filename) + '">删除</button>';
  } else {''',
'''    h += '<span class="paper-done">✓ 已下载</span>';
    h += '<button class="g-btn ghost small" type="button" data-paper-preview="' + esc(p.id) + '">预览</button>';
    h += '<button class="g-btn ghost small" type="button" data-paper-share="' + esc(p.id) + '">分享</button>';
    h += '<button class="g-btn ghost small" type="button" data-dl-delete="' + esc(p.id) + '" data-dl-title="' + esc(p.filename) + '">删除</button>';
  } else if (st === "local") {
    h += '<span class="paper-done">✓ 随包离线</span>';
    h += '<button class="g-btn ghost small" type="button" data-paper-preview="' + esc(p.id) + '">预览</button>';
  } else {''')
rep('''function paperStartDownload(p){
  if (!p || !p.url){ toast("该真题没有下载地址"); return; }''',
'''function paperStartDownload(p){
  if (!p || !p.url){ toast("该真题没有下载地址"); return; }
  if (p.local){ toast("已随包离线，直接预览即可"); paperOpenPreview(p.id); return; } /* PATCH-V8-3 */''')
rep('''    return pdfjs.getDocument({ url: encodeURI(p.url) }).promise;''',
'''    var src = p.local ? ("./" + p.local) : p.url; /* PATCH-V8-3: 随包离线优先读本地文件 */
    return pdfjs.getDocument({ url: encodeURI(src) }).promise;''')

# ---------- 8. 浏览器：多标签条 + 查找条 HTML ----------
rep('<div class="br-chrome">',
'''<div class="br-chrome">
<div class="br-tabs" id="g-br-tabs"></div>
<div class="br-findbar" id="g-br-findbar" style="display:none"><input id="g-br-find" type="search" placeholder="在页面内查找…" autocomplete="off"><span id="g-br-find-count" style="font-size:13px;color:var(--label2)"></span><button class="g-btn ghost small" type="button" data-br-find-prev>↑</button><button class="g-btn ghost small" type="button" data-br-find-next>↓</button><button class="g-btn ghost small" type="button" data-br-find-close>✕</button></div>''')
rep('''<span style="flex:1"></span><button class="br-nav-btn" type="button" data-br-nav="home"''',
'''<span style="flex:1"></span><button class="g-btn ghost small" type="button" data-br-find-toggle>查找</button><button class="g-btn ghost small" type="button" data-br-ua-toggle>桌面版</button><button class="g-btn ghost small" type="button" data-br-private-toggle>无痕</button><button class="g-btn ghost small" type="button" data-br-share>分享</button><button class="br-nav-btn" type="button" data-br-nav="home"''')

# ---------- 9. 浏览器：标签管理器 + 查找/桌面版/无痕/分享 ----------
rep('var BR_DL = { active: {} };',
'''var BR_DL = { active: {} };
/* ================= PATCH-V8-3-browser-tabs: 多标签 / 查找 / 桌面版 / 无痕 / 分享 =================
 * 渲染器：真机走 @capacitor/browser（SFSafariViewController，App 内 overlay，见 brGo 原生分支），
 * Bing/百度结果页在系统浏览器页内真实渲染、可点链接、可前进后退、点「完成」回 App；
 * iframe 只保留给本地起始页 browser-home.html（同源，可查找/可拦截文件链接）。
 * 多标签：标签栏是真实的标签管理器（新建/切换/关闭，localStorage 持久化，见 BR_TABS_KEY），
 * 点标签即用原生页打开该标签的网址；SFSafariViewController 单次只呈现一页，标签切换即重开对应网址，
 * 这是该插件的固有限制（见报告），标签本身的管理、历史/收藏/下载入口全部真实可用。
 * 桌面版/移动版：切换 m./www. 主机（Bing/百度/维基等主流站均支持，见 brTabUrlFor）。
 * 无痕：新建不记录历史、不持久化的标签；诚实说明：原生页与 Safari 共用 Cookie  jar，不是完全隔离
 * 的隐私浏览（真隔离需原生 WKWebView 非持久数据存储，www 层做不到），因此只承诺“不记录”。
 * 查找：同源/本地页用 window.find 实时查找；跨域页/原生页用系统浏览器页自带查找（分享菜单「查找」）。 */
var BR_TABS_KEY = "tifen-browser-tabs-v1";
var BR_TABS = { list: [], active: null };
function brTabsLoad(){ try { var v = JSON.parse(localStorage.getItem(BR_TABS_KEY) || "[]"); if (Array.isArray(v) && v.length){ BR_TABS.list = v; BR_TABS.active = v[0].id; return; } } catch (e) {} BR_TABS.list = [{ id: "tab-" + Date.now().toString(36), url: BROWSER_HOME_URL, title: "起始页", ua: "mobile", priv: false }]; BR_TABS.active = BR_TABS.list[0].id; }
function brTabsSave(){ try { localStorage.setItem(BR_TABS_KEY, JSON.stringify(BR_TABS.list.filter(function(t){ return !t.priv; }))); } catch (e) {} }
function brActiveTab(){ var t = null; BR_TABS.list.forEach(function(x){ if (x.id === BR_TABS.active) t = x; }); return t || BR_TABS.list[0] || null; }
function brTabUrlFor(u, ua){
  try { var a = new URL(u, "https://example.com"); if (!/^https?:$/.test(a.protocol)) return u; var h = a.hostname;
    if (ua === "desktop"){ if (h.indexOf("m.") === 0) h = h.slice(2); }
    else if (h.indexOf("www.") === 0 && (h.indexOf("bing.com") >= 0 || h.indexOf("baidu.com") >= 0 || h.indexOf("wikipedia.org") >= 0)) h = "m." + h.slice(4);
    a.hostname = h; return a.href; } catch (e) { return u; }
}
function brRenderTabs(){ var host = $("g-br-tabs"); if (!host) return; var h = "";
  BR_TABS.list.forEach(function(t){ h += '<button type="button" class="br-tab' + (t.id === BR_TABS.active ? " on" : "") + '" data-br-tab="' + esc(t.id) + '">' + (t.priv ? "\\u{1F576} " : "") + esc(t.title || brHost(t.url)) + '<span data-br-tab-close="' + esc(t.id) + '" aria-label="关闭标签">\\u2715</span></button>'; });
  h += '<button type="button" class="br-tab-new" data-br-tab-new>\\uFF0B 新标签</button>';
  host.innerHTML = h;
  var uaBtn = document.querySelector("[data-br-ua-toggle]"); if (uaBtn){ var at = brActiveTab(); uaBtn.textContent = (at && at.ua === "desktop") ? "移动版" : "桌面版"; }
  var pvBtn = document.querySelector("[data-br-private-toggle]"); if (pvBtn){ var at2 = brActiveTab(); pvBtn.classList.toggle("on", !!(at2 && at2.priv)); pvBtn.textContent = (at2 && at2.priv) ? "无痕·开" : "无痕"; }
}
function brOpenTab(id){ var t = null; BR_TABS.list.forEach(function(x){ if (x.id === id) t = x; }); if (!t) return; BR_TABS.active = id; brTabsSave(); brRenderTabs(); if (t.url && t.url !== BROWSER_HOME_URL) brGo(t.url); else { BROWSER_STATE.currentUrl = BROWSER_HOME_URL; var f = brFrame(); if (f) f.setAttribute("src", BROWSER_HOME_URL); var addr = $("g-br-addr"); if (addr) addr.value = ""; } }
function brNewTab(priv){ var t = { id: "tab-" + Date.now().toString(36) + Math.floor(Math.random() * 1000), url: BROWSER_HOME_URL, title: priv ? "无痕起始页" : "起始页", ua: "mobile", priv: !!priv }; BR_TABS.list.push(t); BR_TABS.active = t.id; brTabsSave(); brRenderTabs(); BROWSER_STATE.currentUrl = BROWSER_HOME_URL; var f = brFrame(); if (f) f.setAttribute("src", BROWSER_HOME_URL); var addr = $("g-br-addr"); if (addr) addr.value = ""; }
function brCloseTab(id){ if (BR_TABS.list.length <= 1){ toast("至少保留一个标签"); return; } var idx = -1; BR_TABS.list.forEach(function(x, i){ if (x.id === id) idx = i; }); if (idx < 0) return; var wasActive = (BR_TABS.active === id); BR_TABS.list.splice(idx, 1); if (wasActive) BR_TABS.active = BR_TABS.list[Math.max(0, idx - 1)].id; brTabsSave(); brRenderTabs(); if (wasActive) brOpenTab(BR_TABS.active); }
function brSetTabUrl(url, title){ var t = brActiveTab(); if (!t) return; t.url = url; if (title) t.title = title; brTabsSave(); brRenderTabs(); }
function brFindInPage(q, dir, quiet){ var f = brFrame(); try { if (f && f.contentWindow && f.contentWindow.find){ var ok = f.contentWindow.find(q, false, dir < 0, true); var c = $("g-br-find-count"); if (c) c.textContent = ok ? "已找到" : "未找到"; return ok; } } catch (e) {} if (!quiet) toast("当前页在系统浏览器页内：点右上角 ↗ 分享菜单里的「查找」可在页内搜索"); return false; }
function brShareCurrent(){ var t = brActiveTab(); var url = (t && t.url && t.url !== BROWSER_HOME_URL) ? t.url : BROWSER_STATE.currentUrl; if (!url || url === BROWSER_HOME_URL){ toast("当前是起始页，没有可分享的网址"); return; } var sh = capPlugin("Share"); if (sh && isNative()){ sh.share({ title: (t && t.title) || url, url: url, dialogTitle: "分享网址" }).catch(function(){}); } else if (navigator.share){ navigator.share({ title: (t && t.title) || url, url: url }).catch(function(){}); } else { try { if (navigator.clipboard) navigator.clipboard.writeText(url); toast("链接已复制"); } catch (e) { toast(url); } } }''')

# ---------- 10. brGo 原生分支：http(s) 走 Capacitor Browser；本地起始页仍走 iframe ----------
rep('''function brGo(input){ var url = typeof input === "string" ? brResolveInput(input) : (BROWSER_STATE.currentUrl || BROWSER_HOME_URL); if (!url) return; ''',
'''function brGo(input){ var url = typeof input === "string" ? brResolveInput(input) : (BROWSER_STATE.currentUrl || BROWSER_HOME_URL); if (!url) return;
  /* PATCH-V8-3-browser-native: 故障 2 根因——Bing/百度禁 iframe（X-Frame-Options/CSP），WKWebView 里根本嵌不进去。
   * 真机改走 @capacitor/browser（SFSafariViewController，App 内 overlay，可返回、可前进后退、点「完成」回 App）。
   * 本地起始页 browser-home.html 仍走 iframe（同源，可查找/可拦截文件链接）。 */
  if (url !== BROWSER_HOME_URL && /^https?:\\/\\//i.test(url) && isNative() && capPlugin("Browser")){
    var _tab = (typeof brActiveTab === "function") ? brActiveTab() : null;
    var _final = _tab ? brTabUrlFor(url, _tab.ua) : url;
    if (_tab){ _tab.url = _final; brTabsSave(); brRenderTabs(); }
    if (!_tab || !_tab.priv){ try { brAddHist(_final, brHost(_final)); } catch (e) {} }
    BROWSER_STATE.currentUrl = _final;
    var addr0 = $("g-br-addr"); if (addr0) addr0.value = brDisplayUrl(_final);
    var clr0 = document.querySelector("[data-br-clear]"); if (clr0) clr0.classList.add("show");
    brSetProgress(100); setTimeout(function(){ brSetProgress(0); }, 400);
    if (BROWSER_STATE.panel) brRenderPanel(BROWSER_STATE.panel);
    capPlugin("Browser").open({ url: _final }).catch(function(e){ toast("打开失败：" + (e && e.message ? e.message : "未知错误")); });
    return;
  }''')

# ---------- 11. brNav 原生分支 ----------
rep('''function brNav(cmd){ var f = brFrame(); if (!f) return; if (cmd === "back"){''',
'''function brNav(cmd){ var f = brFrame(); if (!f) return;
  if (isNative() && capPlugin("Browser")){ /* PATCH-V8-3: 原生页内前进/后退/刷新由系统浏览器页自身管理 */
    if (cmd === "back" || cmd === "forward"){ toast("已在系统浏览器页内：用页内自带的前进/后退按钮，点右上角「完成」返回 App"); return; }
    if (cmd === "reload"){ var _u = BROWSER_STATE.currentUrl; if (_u && _u !== BROWSER_HOME_URL) brGo(_u); return; }
  }
  if (cmd === "back"){''')

# ---------- 12. iframe 加载完成时同步当前标签 ----------
rep(''' brAddHist(src, t || brHost(src)); }''',
''' brAddHist(src, t || brHost(src)); try { if (typeof brSetTabUrl === "function") brSetTabUrl(src, t || brHost(src)); } catch (e) {} }''')

# ---------- 13. openBrowserView 初始化标签 ----------
rep('''brRenderEngine(); brWireFrame();''',
'''brRenderEngine(); brWireFrame(); if (typeof brTabsLoad === "function"){ brTabsLoad(); brRenderTabs(); }''')

# ---------- 14. 浏览器标签/查找/桌面版/无痕/分享 点击分发 ----------
rep('''    var brNavEl = t.closest ? t.closest("[data-br-nav]") : null; /* PATCH-V8-2-browser-v1: 浏览器导航（局部变量不许叫 brNav，会遮住同名函数） */
    if (brNavEl){ brNav(brNavEl.getAttribute("data-br-nav")); return; }''',
'''    var brNavEl = t.closest ? t.closest("[data-br-nav]") : null; /* PATCH-V8-2-browser-v1: 浏览器导航（局部变量不许叫 brNav，会遮住同名函数） */
    if (brNavEl){ brNav(brNavEl.getAttribute("data-br-nav")); return; }
    var brTabClose = t.closest ? t.closest("[data-br-tab-close]") : null; /* PATCH-V8-3-browser-tabs: 关闭在前（× 在标签按钮内部） */
    if (brTabClose){ brCloseTab(brTabClose.getAttribute("data-br-tab-close")); return; }
    var brTabNew = t.closest ? t.closest("[data-br-tab-new]") : null;
    if (brTabNew){ brNewTab(false); return; }
    var brTabEl = t.closest ? t.closest("[data-br-tab]") : null;
    if (brTabEl){ brOpenTab(brTabEl.getAttribute("data-br-tab")); return; }
    var brFindT = t.closest ? t.closest("[data-br-find-toggle]") : null;
    if (brFindT){ var fb = $("g-br-findbar"); if (fb){ fb.style.display = fb.style.display === "none" ? "" : "none"; var fi = $("g-br-find"); if (fi && fb.style.display !== "none") fi.focus(); } return; }
    var brFindClose = t.closest ? t.closest("[data-br-find-close]") : null;
    if (brFindClose){ var fb2 = $("g-br-findbar"); if (fb2) fb2.style.display = "none"; return; }
    var brFindNext = t.closest ? t.closest("[data-br-find-next]") : null;
    if (brFindNext){ var fq = $("g-br-find"); if (fq && fq.value) brFindInPage(fq.value, 1); return; }
    var brFindPrev = t.closest ? t.closest("[data-br-find-prev]") : null;
    if (brFindPrev){ var fq2 = $("g-br-find"); if (fq2 && fq2.value) brFindInPage(fq2.value, -1); return; }
    var brUaT = t.closest ? t.closest("[data-br-ua-toggle]") : null;
    if (brUaT){ var at3 = brActiveTab(); if (at3){ at3.ua = at3.ua === "desktop" ? "mobile" : "desktop"; brTabsSave(); brRenderTabs(); toast(at3.ua === "desktop" ? "已切桌面版：打开时用 www. 主机" : "已切移动版"); if (at3.url && at3.url !== BROWSER_HOME_URL) brGo(at3.url); } return; }
    var brPrivT = t.closest ? t.closest("[data-br-private-toggle]") : null;
    if (brPrivT){ var at4 = brActiveTab(); if (at4 && !at4.priv){ brNewTab(true); toast("已新建无痕标签：不记录历史与收藏"); } else if (at4){ toast("当前已是无痕标签（不记录历史；系统浏览器页仍共用 Safari Cookie，非完全隔离）"); } return; }
    var brShareBtn = t.closest ? t.closest("[data-br-share]") : null;
    if (brShareBtn){ brShareCurrent(); return; }''')

io.open(P, "w", encoding="utf-8").write(s)
print("OK core patch: %d replacements, %d -> %d bytes" % (n[0], orig_len, len(s)))
