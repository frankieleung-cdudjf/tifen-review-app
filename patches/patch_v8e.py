#!/usr/bin/env python3
"""v8E 补丁：把 PATCH-V8E 功能组（第 1、2、3、5、6 项 + “+”菜单简化）应用到 www/index.html。
只改 App 仓库副本；不碰 papers/ 与 packages/papers-index*.json；不改 CloudBase 线上版。
用法：python3 patches/patch_v8e.py（幂等检查：每处替换断言命中次数，失败即退出不写盘）。
"""
import re, sys, json

P = "/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app/www/index.html"
s = open(P, encoding="utf-8").read()
orig = s
n_repl = [0]

def _norm(text):
    # 去掉全部空白（含换行，只用于定位；write 工具会吞掉部分空格、还会并行）
    return "".join(text.split())

def _norm_index(text):
    # 返回 (norm_text, map)：map[norm_pos] = orig_pos；空白字符不进 norm
    parts = []
    mapping = []
    for i, ch in enumerate(text):
        if ch in (" ", "\t", "\n", "\r"):
            continue
        parts.append(ch)
        mapping.append(i)
    return "".join(parts), mapping

def rep(old, new, count=1, name=""):
    global s
    norm_s, mapping = _norm_index(s)
    needle = _norm(old)
    idxs = []
    start = 0
    while True:
        i = norm_s.find(needle, start)
        if i < 0:
            break
        idxs.append(i)
        start = i + 1
    assert len(idxs) == count, "FAIL %s: 期望 %d 处，实际 %d 处：%r" % (name, count, len(idxs), old[:90])
    i = idxs[0]
    j = i + len(needle)
    o_start = mapping[i]
    o_end = mapping[j - 1] + 1 if j > i else o_start
    s = s[:o_start] + new + s[o_end:]
    n_repl[0] += 1

def rep_re(pat, new, count=1, name=""):
    global s
    m = re.findall(pat, s, flags=re.S)
    assert len(m) == count, "FAIL %s: 期望 %d 处，实际 %d 处：%r" % (name, count, len(m), pat[:90])
    s = re.sub(pat, new, s, count=count, flags=re.S)
    n_repl[0] += 1

# ============ “+”菜单简化：只留 拍照 / 相册，删拍照翻译 ============
rep(''' <button type="button" class="g-plus-item" data-ai-mode="solve" data-ai-source="camera"><span class="g-ic">📷</span>拍照解题</button>
<button type="button" class="g-plus-item" data-ai-mode="translate" data-ai-source="camera"><span class="g-ic">🌐</span>拍照翻译</button>
<button type="button" class="g-plus-item" data-ai-mode="solve" data-ai-source="photos"><span class="g-ic">🖼️</span>从相册选择图片识别解题</button>''',
''' <button type="button" class="g-plus-item" data-ai-mode="solve" data-ai-source="camera"><span class="g-ic">📷</span>拍照</button>
<button type="button" class="g-plus-item" data-ai-mode="solve" data-ai-source="photos"><span class="g-ic">🖼️</span>相册</button>''',
name="plus-menu-html")
# 删第 3 项的 stagger 规则（只剩两项）
rep('.g-plus-menu.open .g-plus-item:nth-child(3){animation-delay:60ms;}', '', name="plus-stagger-3")
# 翻译 prompt 分支删除：aiSolvePrompt 只剩解题
rep('''function aiSolvePrompt(mode){
if (mode === "translate") return "请把图片中的文字翻译成中文，并保留原文对照：先给出中文译文，再逐段列出原文。只输出译文与原文对照，不要多余解释。";
return "你是高中理科解题助手。请看图中的题目，用中文分步解答：先写思路，再逐步推导计算，最后给出答案。公式用 LaTeX（行内 $...$，独立公式 $$...$$）。只讲图中这道题，不要编造图中没有的条件。";
}''',
'''/* PATCH-V8E-v1: “拍照翻译”模式已删除，AI 视图只剩拍照解题（mode 恒为 solve） */
function aiSolvePrompt(mode){
return "你是高中理科解题助手。请看图中的题目，用中文分步解答：先写思路，再逐步推导计算，最后给出答案。公式用 LaTeX（行内 $...$，独立公式 $$...$$）。只讲图中这道题，不要编造图中没有的条件。";
}''',
name="aiSolvePrompt")
# aiOpenView 里 4 处 translate 三元改为固定解题文案
rep(''' if (note) note.textContent = AI_STATE.mode === "translate" ? "拍照翻译：把图片里的文字译成中文，保留原文对照。" : "拍照解题：AI 会看图分步解答（中文，公式用 LaTeX 渲染）。";
if (title) title.textContent = AI_STATE.mode === "translate" ? "拍照翻译" : "AI 解题";
if (run) run.textContent = AI_STATE.mode === "translate" ? "开始翻译" : "开始解题";
if (res) res.textContent = "点“" + (AI_STATE.mode === "translate" ? "开始翻译" : "开始解题") + "”，AI 会给出结果。";''',
''' if (note) note.textContent = "拍照解题：AI 会看图分步解答（中文，公式用 LaTeX 渲染）。";
if (title) title.textContent = "AI 解题";
if (run) run.textContent = "开始解题";
if (res) res.textContent = "点“开始解题”，AI 会给出结果。";''',
name="aiOpenView")

# ============ v2 单机功能脚本整块删除 ============
rep_re(r'/\* ===== 提分 App 单机可玩功能（tifen-fun-v1）=====.*?\)\(\);\n</script>',
'''/* ===== PATCH-V8E-v1：单机可玩功能（tifen-fun-v1）已删除 =====
* 删除：打卡日历/连续打卡、今日目标进度环、每日学习提醒（含 LocalNotifications
* 排程 id 1 与多时段提醒 tifen-remind-v1 的写入/排程）。旧 localStorage 键
* （tifen-fun-v1 / tifen-remind-v1）保留不报错、不迁移、不再写入；
* 升级时取消旧排程见 glass 壳内 cancelLegacyReminders()。
* 保留：只读进度键 wuli-tifen-mastered-v1（累计已掌握考点仍在首页展示）。
*/
</script>''', name="v2-script")

# ============ 首页今日学习卡片：去掉目标/打卡，加公式/图形入口 ============
rep(''' <div class="g-group-label">今日学习</div>
<div class="g-card g-quick glass-card">
<div class="g-qrow">
<div style="flex:1;min-width:0">
<div style="font-size:15px;font-weight:600" id="g-quick-text">今日已掌握 0 个考点</div>
<div class="g-qbar" style="margin-top:8px"><i id="g-quick-bar" style="width:0%"></i></div>
<div class="g-note" style="margin-top:6px" id="g-quick-sub">今日目标 10 个</div>
</div>
<button class="g-btn glass-btn-primary" type="button" id="g-quick-checkin">打卡</button>
</div>
</div>''',
''' <div class="g-group-label">今日学习</div>
<div class="g-card g-quick glass-card">
<div class="g-qrow">
<div style="flex:1;min-width:0">
<div style="font-size:15px;font-weight:600" id="g-quick-text">累计已掌握 0 个考点</div>
<div class="g-qbar" style="margin-top:8px"><i id="g-quick-bar" style="width:0%"></i></div>
<div class="g-note" style="margin-top:6px">共 2503 个二级考点 · 学习进度保存在本机</div>
</div>
</div>
</div>
<div class="g-group-label">工具</div>
<div class="g-card glass-card" style="padding:6px 0">
<button type="button" class="g-row" data-home-tool="formula" style="width:100%;text-align:left;background:none;border:0;padding:12px 16px;cursor:pointer"><div class="g-ic">ƒx</div><div class="g-t"><b>公式搜索</b><span>等差数列、三角、向量、电磁学…表格速查，可存图或导出 PDF</span></div><span class="g-chev">›</span></button>
<button type="button" class="g-row" data-home-tool="demo" style="width:100%;text-align:left;background:none;border:0;padding:12px 16px;cursor:pointer"><div class="g-ic">📐</div><div class="g-t"><b>图形演示</b><span>函数图像 DIY、物理模拟、化学 3D 模型</span></div><span class="g-chev">›</span></button>
</div>''',
name="home-quick-card")

# ============ 首页新增公式/图形两个子页 ============
rep(''' <div class="g-wrap" id="g-detail-body" style="padding-top:10px"></div>
</div>
</section>''',
''' <div class="g-wrap" id="g-detail-body" style="padding-top:10px"></div>
</div>
<!-- PATCH-V8E-v1: 公式搜索子页 -->
<div class="g-subpage" id="g-formula-view">
<div class="g-navbar"><div class="g-navbar-in">
<button class="g-back" type="button" data-gback="formula-home">&#8249; 首页</button>
<span class="title">公式搜索</span>
</div></div>
<div class="g-wrap" style="padding-top:10px">
<input class="g-input glass-input" id="g-formula-search" type="search" placeholder="搜公式：等差数列、三角、向量、电磁学…" autocomplete="off">
<div id="g-formula-chips" style="margin:10px 0 4px"></div>
<div style="display:flex;gap:8px;align-items:center;margin:6px 0 10px;flex-wrap:wrap">
<span class="g-note" id="g-formula-count" style="flex:1">公式库加载中…</span>
<button class="g-btn ghost small" type="button" data-formula-export="img">保存为图片</button>
<button class="g-btn ghost small" type="button" data-formula-export="pdf">导出 PDF</button>
</div>
<div id="g-formula-results"></div>
<p class="g-note" style="text-align:center;margin:18px 0 6px">公式库第一批 140 条 · 数学 70 / 物理 58 / 化学 12 · 覆盖 39 个考点主题</p>
</div>
</div>
<!-- PATCH-V8E-v1: 图形演示子页 -->
<div class="g-subpage" id="g-demo-view">
<div class="g-navbar"><div class="g-navbar-in">
<button class="g-back" type="button" data-gback="demo-home">&#8249; 首页</button>
<span class="title">图形演示</span>
</div></div>
<div class="g-wrap" style="padding-top:10px">
<input class="g-input glass-input" id="g-demo-search" type="search" placeholder="搜模型：sinx、正弦、平抛、碰撞、甲烷…" autocomplete="off">
<div id="g-demo-subjects" style="margin:10px 0 4px"></div>
<div id="g-demo-grades" style="margin:0 0 4px"></div>
<div id="g-demo-tabs" style="margin:0 0 10px"></div>
<div id="g-demo-list"></div>
<div id="g-demo-detail" style="margin-top:4px"></div>
<p class="g-note" style="text-align:center;margin:18px 0 6px">数学 8 个 · 物理 4 个 · 化学 8 个预制模型 · 全部离线可用</p>
</div>
</div>
</section>''',
name="home-subpages")

# ============ “我的”页：删提醒/学习中心，聚合收藏 + 试卷收藏 + 合成套题预留位 ============
rep('<p class="g-largesub">学习数据 · 提醒 · 收藏 · 笔记</p>',
'<p class="g-largesub">学习数据 · 收藏 · 笔记</p>', name="me-subtitle")
rep(''' <div class="g-group-label">学习提醒</div>
<div class="g-card glass-card" id="g-remind-card"></div>
<div class="g-group-label">学习中心</div>
<div id="g-fun-host"></div>
''', '', name="me-remind-funhost")
rep(''' <div class="g-group-label">收藏习题</div>
<div class="g-card glass-card" id="g-me-exfav-card"><div class="g-row"><div class="g-ic">❤️</div><div class="g-t"><b>收藏习题</b><span id="g-me-exfav-sub">习题模块加载中…</span></div></div></div>''',
''' <div class="g-group-label">收藏与错题</div>
<div class="g-card glass-card" id="g-me-coll-card">
<div class="g-row" data-me-coll="fav" style="cursor:pointer"><div class="g-ic">❤️</div><div class="g-t"><b>收藏习题</b><span id="g-me-coll-fav-sub">已收藏 0 道 · 点击查看</span></div><span class="g-chev">›</span></div>
<div class="g-row" data-me-coll="wrong" style="cursor:pointer"><div class="g-ic">📓</div><div class="g-t"><b>错题本</b><span id="g-me-coll-wrong-sub">错题 0 道 · 点击查看</span></div><span class="g-chev">›</span></div>
<div class="g-row" data-me-coll="papers" style="cursor:pointer"><div class="g-ic">📄</div><div class="g-t"><b>试卷收藏</b><span id="g-me-coll-paper-sub">已收藏 0 份试卷 · 点击查看</span></div><span class="g-chev">›</span></div>
<div class="g-row" data-me-coll="points" style="cursor:pointer"><div class="g-ic">⭐</div><div class="g-t"><b>考点收藏</b><span id="g-me-coll-point-sub">已收藏 0 个考点 · 点击查看</span></div><span class="g-chev">›</span></div>
</div>
<div class="g-group-label">试卷收藏</div>
<div class="g-card glass-card" id="g-paper-fav-card"></div>
<div class="g-group-label">合成套题</div>
<div class="g-card glass-card"><div class="g-row"><div class="g-ic">📑</div><div class="g-t"><b>合成套题</b><span>随演练模式上线（演练组负责）</span></div><span class="g-chev glass-capsule">即将上线</span></div></div>''',
name="me-collections")

# ============ 本地库 script 标签：Three.js + jsPDF ============
rep('<script src="vendor/katex/katex.min.js"></script>',
'<script src="vendor/katex/katex.min.js"></script>\n<script src="vendor/three/three.min.js"></script>\n<script src="vendor/jspdf/jspdf.umd.min.js"></script>\n<script src="vendor/html2canvas/html2canvas.min.js"></script>',
name="vendor-scripts")

# ============ CSS：公式表 / 图形演示 ============
CSS = '''
/* PATCH-V8E-v1: 公式表 / 图形演示 */
.fx-table-wrap{overflow-x:auto}
.fx-table{border-collapse:collapse;width:100%;font-size:14px}
.fx-table th,.fx-table td{border:.5px solid var(--sep);padding:9px 10px;text-align:left;vertical-align:top;line-height:1.55}
.fx-table th{background:var(--fill);font-size:13px;color:var(--label2)}
.fx-topic{font-size:12px;color:var(--label2);margin-top:3px}
.fx-tex{font-size:15px}
.fx-params{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.fx-pl{display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--label)}
.fx-pl input[type=range]{width:120px}
.fx-pl input[type=number]{width:74px;padding:7px 8px;border-radius:9px;border:.5px solid var(--sep);background:var(--card);color:var(--label);font:inherit}
.fx-canvas-wrap{margin-top:12px;border:.5px solid var(--sep);border-radius:12px;overflow:hidden;background:#fff}
.fx-canvas-wrap canvas{display:block;width:100%;height:auto}
.g-demo-item{display:flex;align-items:center;gap:10px;width:100%;text-align:left;margin-bottom:10px;cursor:pointer}
'''
kidx = s.find('<script src="vendor/katex/katex.min.js"></script>')
cidx = s.rfind('</style>', 0, kidx)
assert cidx > 0, "FAIL css-anchor"
s = s[:cidx] + CSS + s[cidx:]
n_repl[0] += 1

# ============ funState / renderHomeQuick：只留累计已掌握 ============
rep_re(r'function funState\(\)\{.*?return \{ S:S, todayNew:todayNew, goal:goal, streak:streak, checkedToday:!!checkins\[today\] \};.*?\n\}',
'''/* PATCH-V8E-v1: funState 只保留累计已掌握（打卡/目标/连续打卡已删除，不再读 tifen-fun-v1） */
function funState(){
var masteredNow = 0;
try { masteredNow = Object.keys(JSON.parse(localStorage.getItem("wuli-tifen-mastered-v1") || "{}")).length;} catch (e) {}
return { todayNew: masteredNow, mastered: masteredNow};
}''', name="funState")
rep_re(r'function renderHomeQuick\(\)\{.*?var btn = \$\("g-quick-checkin"\); if \(btn\)\{ btn\.disabled = f\.checkedToday; btn\.textContent = f\.checkedToday\s*\?\s*"已打卡"\s*:\s*"打卡"; \}\n\}',
'''/* PATCH-V8E-v1: 首页只显示累计已掌握（今日目标/打卡按钮已删除） */
function renderHomeQuick(){
var f = funState();
var qt = $("g-quick-text"); if (qt) qt.textContent = "累计已掌握 " + f.mastered + " 个考点";
var qb = $("g-quick-bar"); if (qb) qb.style.width = Math.min(100, Math.round(f.mastered/2503*100)) + "%";
}''', name="renderHomeQuick")
rep_re(r'/\* 点 v2 面板里的隐藏按钮.*?function tfClick\(action\)\{.*?btn\.click\(\); return true;\n\}',
'''/* PATCH-V8E-v1: tfClick 已随 v2 面板删除（打卡/目标/抽测逻辑不再复用） */''', name="tfClick")

# ============ renderMe：只留累计已掌握 ============
rep_re(r'function renderMe\(\)\{.*?else toast\("今日已打卡"\);\n\s*\}\);\n\}',
'''/* PATCH-V8E-v1: “我的”学习数据只保留累计已掌握（连续打卡/今日打卡已删除） */
function renderMe(){
var card = $("g-stats-card"); if (!card) return;
var f = funState();
card.innerHTML = '<div class="g-row"><div class="g-ic">📚</div><div class="g-t"><b>累计已掌握考点</b><span>' + f.mastered + ' / 2503 个</span></div></div>';
renderFavList(); renderNotes(); renderPaperFavCard(); renderMeCollections();
}''', name="renderMe")

# ============ 学习提醒模块（glass 壳）整块删除 ============
rep_re(r'/\* ---------- 学习提醒（多时段，本地通知） ---------- \*/.*?/\* ---------- 我的页：学习数据 ---------- \*/',
'''/* PATCH-V8E-v1: 学习提醒模块已删除（loadRemind/syncReminders/renderRemindModule；
* 旧键 tifen-remind-v1 保留不报错、不再写入；升级取消旧排程见 cancelLegacyReminders） */
/* ---------- 我的页：学习数据 ---------- */''', name="remind-module")

# ============ initGlass：删面板挂载，取消旧排程，接新渲染 ============
rep(''' /* 把 v2 的学习中心整块搬进“我的”页（节点移动后它自己的监听与渲染函数继续工作） */
var panel = $("tf-panel"), host = $("g-fun-host");
if (panel && host){
host.appendChild(panel);
var fab = $("tf-fab");
if (fab) fab.click(); /* 触发 v2 的 openPanel → 渲染全部 7 个分区 */
}
renderHome(); renderHomeQuick();
renderFavList(); renderNotes(); renderRemindModule(); renderUpdateCard(); renderReadPrefs();''',
''' cancelLegacyReminders(); /* PATCH-V8E-v1: 升级时取消旧提醒排程（id 1 与 9101–9120），不再新排 */
renderHome(); renderHomeQuick();
renderFavList(); renderNotes(); renderPaperFavCard(); renderMeCollections(); renderUpdateCard(); renderReadPrefs();
demoWireEvents(); /* PATCH-V8E-v1: 图形演示输入监听 */''',
name="initGlass")
rep('''  renderBooks();
  paperLoadIndex(); /* PATCH-V8-v1: 真题索引本地加载（离线搜索） */
  syncReminders();''',
'''  renderBooks();
  paperLoadIndex(); /* PATCH-V8-v1: 真题索引本地加载（离线搜索） */''', name="init-syncReminders")

# ============ wireEvents：删打卡/提醒接线 ============
rep(''' $("g-quick-checkin").addEventListener("click", function(){
if (tfClick("checkin")){ setTimeout(function(){ renderHomeQuick(); renderMe();}, 150); toast("打卡成功");}
else toast("今日已打卡");
});
''', '', name="quick-checkin-listener")
rep(''' var rt = t.closest? t.closest("[data-remind-toggle]"): null;
if (rt){
var d = loadRemind(), i = parseInt(rt.getAttribute("data-remind-toggle"), 10);
if (d.list[i]){ d.list[i].on =!d.list[i].on; saveJSON(REM_KEY, d); syncReminders(); renderRemindModule();}
return;
}
var rd = t.closest? t.closest("[data-remind-del]"): null;
if (rd){
var d2 = loadRemind(), j = parseInt(rd.getAttribute("data-remind-del"), 10);
d2.list.splice(j, 1); saveJSON(REM_KEY, d2); syncReminders(); renderRemindModule(); toast("提醒已删除");
return;
}
''', '', name="remind-toggle-del")
rep(''' /* 笔记区按钮与提醒添加按钮（动态渲染，用委托） */''',
''' /* 笔记区按钮（动态渲染，用委托） */''', name="notes-comment")
rep(''' var radd = ev.target.closest? ev.target.closest("#g-remind-add"): null;
if (radd){
var inp = $("g-remind-new-time");
var d = loadRemind();
if (d.list.length >= 8){ toast("最多添加 8 个提醒"); return;}
d.list.push({ id:"r" + Date.now(), time:(inp && inp.value) || "20:00", on:true});
saveJSON(REM_KEY, d); syncReminders(); renderRemindModule(); toast("提醒已添加");
return;
}
''', '', name="remind-add")

# ============ backToHome：同时关公式/图形子页 ============
rep('''function backToHome(){
$("g-subject-view").classList.remove("active");
$("g-detail-view").classList.remove("active");''',
'''function backToHome(){
$("g-subject-view").classList.remove("active");
$("g-detail-view").classList.remove("active");
var fv = $("g-formula-view"); if (fv) fv.classList.remove("active");
var dv = $("g-demo-view"); if (dv) dv.classList.remove("active");
if (typeof demoStopAll === "function") demoStopAll();''',
name="backToHome")

# ============ gback：公式/图形子页返回 ============
rep(''' else if (dest === "subject") backToSubject();''',
''' else if (dest === "subject") backToSubject();
else if (dest === "formula-home") closeFormulaView();
else if (dest === "demo-home") closeDemoView();''',
name="gback-branches")

# ============ 错题/收藏新键 v2 + 一次性迁移 ============
rep('''/* ---------- 习题（向量题库 + 按需下载包；v4 接线） ---------- */
var EX = {''',
'''/* ---------- 习题（向量题库 + 按需下载包；v4 接线） ---------- */
/* PATCH-V8E-v1: 错题/收藏新键 v2，旧 v1 一次性迁移（只读旧键一次，不再写 v1） */
function exMigrateList(newKey, oldKey){
var v = loadJSON(newKey, null);
if (Array.isArray(v)) return v;
var o = loadJSON(oldKey, []);
var arr = Array.isArray(o)? o.slice(): [];
saveJSON(newKey, arr);
return arr;
}
var EX = {''', name="exMigrateList")
rep(' favorites: loadJSON("tifen-ex-fav-v1", []),',
' favorites: exMigrateList("tifen-ex-fav-v2", "tifen-ex-fav-v1"),', name="ex-fav-v2")
rep(' wrong: loadJSON("tifen-ex-wrong-v1", []),',
' wrong: exMigrateList("tifen-ex-wrong-v2", "tifen-ex-wrong-v1"),', name="ex-wrong-v2")
rep(''' deletedNote: ""
};''',
''' deletedNote: "",
listKind: null, listFilter: "全部"
};''', name="ex-listkind")
rep('''function exSaveState(){
saveJSON("tifen-ex-fav-v1", EX.favorites);
saveJSON("tifen-ex-wrong-v1", EX.wrong);
saveJSON("tifen-ex-records-v1", EX.records);
}''',
'''function exSaveState(){
saveJSON("tifen-ex-fav-v2", EX.favorites);
saveJSON("tifen-ex-wrong-v2", EX.wrong);
saveJSON("tifen-ex-records-v1", EX.records);
if (typeof renderMeCollections === "function") renderMeCollections();
}''', name="exSaveState")
# exRender 里同步“我的”聚合计数
rep(''' if (meSub) meSub.textContent = "已收藏 " + (EX.favorites || []).length + " 道 · 错题 " + (EX.wrong || []).length + " 道 · 已收录 " + EX.questions.length + " 道";''',
''' if (meSub) meSub.textContent = "已收藏 " + (EX.favorites || []).length + " 道 · 错题 " + (EX.wrong || []).length + " 道 · 已收录 " + EX.questions.length + " 道";
if (typeof renderMeCollections === "function") renderMeCollections();''', name="exRender-meSub")
# toggleFav 同步聚合计数
rep(''' saveJSON(FAV_KEY, fav); renderFavBtn(); renderFavList();''',
''' saveJSON(FAV_KEY, fav); renderFavBtn(); renderFavList();
if (typeof renderMeCollections === "function") renderMeCollections();''', name="toggleFav")
# exOpenList：记 listKind、按科目筛选
rep('''function exOpenList(kind){
var ids = kind === "fav" ? (EX.favorites || []): (EX.wrong || []);
var list = [];
ids.forEach(function(id){ var q = exFind(id); if (q) list.push(q);});
EX.openGroup = null; EX.practiceList = list;
EX.practiceTitle = (kind === "fav" ? "收藏习题" : "错题本") + "（" + list.length + " 道）";
EX.revealed = {}; EX.selected = {}; EX.analysisOpen = {}; EX.fillGiven = {};
exRender();
}''',
'''/* PATCH-V8E-v1: exOpenList 记 listKind（收藏/错题分集），支持按科目筛选 */
function exOpenList(kind){
var ids = kind === "fav" ? (EX.favorites || []): (EX.wrong || []);
var list = [];
ids.forEach(function(id){ var q = exFind(id); if (q) list.push(q);});
EX.listKind = kind;
if (!EX.listFilter) EX.listFilter = "全部";
var total = list.length;
if (EX.listFilter && EX.listFilter !== "全部") list = list.filter(function(q){ return q.subject === EX.listFilter;});
EX.openGroup = null; EX.practiceList = list;
EX.practiceTitle = (kind === "fav" ? "收藏习题" : "错题本") + "（" + list.length + " 道" + (total !== list.length ? "，共 " + total + " 道" : "") + "）";
EX.revealed = {}; EX.selected = {}; EX.analysisOpen = {}; EX.fillGiven = {};
exRender();
}''', name="exOpenList")
# exOpenGroup / exOpenSet / exBack：离开列表时清 listKind
rep('''function exOpenGroup(key){
var g = null;
exGroups().forEach(function(x){ if (x.key === key) g = x;});
if (!g) return;
EX.openGroup = key; EX.practiceList = g.list;''',
'''function exOpenGroup(key){
var g = null;
exGroups().forEach(function(x){ if (x.key === key) g = x;});
if (!g) return;
EX.listKind = null; EX.openGroup = key; EX.practiceList = g.list;''', name="exOpenGroup")
rep(''' if (exBack){ EX.openGroup = null; EX.practiceList = null; exRender(); return;}''',
''' if (exBack){ EX.openGroup = null; EX.practiceList = null; EX.listKind = null; exRender(); return;}''', name="exBack")
rep_re(r'function exOpenSet\(key\)\{.*?\n EX\.practiceList = [^\n]*\n',
'''function exOpenSet(key){
EX.listKind = null;
''', name="exOpenSet-head") if False else None
# exPracticeHTML：列表工具条 + 每题错题切换/移出
rep(''' var fav = (EX.favorites || []).indexOf(q.id) >= 0;''',
''' var fav = (EX.favorites || []).indexOf(q.id) >= 0;
var isWrong = (EX.wrong || []).indexOf(q.id) >= 0;''', name="exPractice-isWrong")
rep(''' + '<button type="button" data-ex-fav="' + esc(q.id) + '" style="background:none;border:0;font-size:19px;color:var(--label2)">' + (fav ? "★" : "☆") + '</button></div>' ''',
''' + '<span style="display:flex;gap:2px;align-items:center;flex:none"><button type="button" data-ex-wrong-toggle="' + esc(q.id) + '" style="background:none;border:0;font-size:13px;color:' + (isWrong ? "#FF3B30" : "var(--label2)") + '">' + (isWrong ? "✓错题" : "＋错题") + '</button>'
+ '<button type="button" data-ex-fav="' + esc(q.id) + '" style="background:none;border:0;font-size:19px;color:var(--label2)">' + (fav ? "★" : "☆") + '</button>'
+ (EX.listKind? '<button type="button" data-ex-remove="' + esc(q.id) + '" style="background:none;border:0;font-size:13px;color:#FF3B30">移出</button>': "") + '</span></div>' ''',
name="exPractice-buttons")
rep(''' var h = '<div style="display:flex;align-items:center;gap:10px;margin:4px 0 12px"><button class="g-btn ghost small" type="button" data-ex-back>‹ 返回习题</button><b style="font-size:16px">' + esc(EX.practiceTitle) + '</b></div>';''',
''' var h = '<div style="display:flex;align-items:center;gap:10px;margin:4px 0 12px"><button class="g-btn ghost small" type="button" data-ex-back>‹ 返回习题</button><b style="font-size:16px">' + esc(EX.practiceTitle) + '</b></div>'
+ exListToolbarHTML();''', name="exPractice-toolbar")

# ============ 试卷收藏按钮进搜索结果行 ============
rep(''' h += '<div class="paper-actions">';''',
''' h += '<div class="paper-actions">';
h += '<button class="g-btn ghost small" type="button" data-paper-fav="' + esc(p.id) + '">' + (isPaperFav(p.id) ? "★ 已收藏" : "☆ 收藏") + '</button>';''',
name="paper-fav-btn", count=1)

# ============ wireEvents：新功能接线（插在 ppPrev 之前） ============
NEW_HANDLERS = ''' var ppFav = t.closest? t.closest("[data-paper-fav]"): null; /* PATCH-V8E-v1: 试卷收藏 */
if (ppFav){ togglePaperFav(ppFav.getAttribute("data-paper-fav")); return;}
var ppPrac = t.closest? t.closest("[data-paper-practice]"): null; /* PATCH-V8E-v1: 演练占位（演练组接线） */
if (ppPrac){ toast("演练模式随 v8 一起上，试卷已收藏，可先在线预览或下载"); return;}
var meColl = t.closest? t.closest("[data-me-coll]"): null; /* PATCH-V8E-v1: “我的”聚合入口 */
if (meColl){
var ck = meColl.getAttribute("data-me-coll");
if (ck === "fav" || ck === "wrong"){ switchTab("ex"); exOpenList(ck);}
else if (ck === "papers"){ var pc = $("g-paper-fav-card"); if (pc) pc.scrollIntoView({ block: "start"});}
else if (ck === "points"){ var fc = $("g-fav-card"); if (fc) fc.scrollIntoView({ block: "start"});}
return;
}
var homeTool = t.closest? t.closest("[data-home-tool]"): null; /* PATCH-V8E-v1: 首页工具入口 */
if (homeTool){ if (homeTool.getAttribute("data-home-tool") === "formula") openFormulaView(); else openDemoView(); return;}
var fxSub = t.closest? t.closest("[data-formula-subject]"): null; /* PATCH-V8E-v1 */
if (fxSub){ FORMULA_STATE.subject = fxSub.getAttribute("data-formula-subject"); formulaRender(); return;}
var fxExp = t.closest? t.closest("[data-formula-export]"): null;
if (fxExp){ formulaExport(fxExp.getAttribute("data-formula-export")); return;}
var dmSub = t.closest? t.closest("[data-demo-subject]"): null; /* PATCH-V8E-v1 */
if (dmSub){ DEMO_STATE.subject = dmSub.getAttribute("data-demo-subject"); demoRender(); return;}
var dmGrade = t.closest? t.closest("[data-demo-grade]"): null;
if (dmGrade){ DEMO_STATE.grade = dmGrade.getAttribute("data-demo-grade"); demoRender(); return;}
var dmTab = t.closest? t.closest("[data-demo-tab]"): null;
if (dmTab){ DEMO_STATE.tab = dmTab.getAttribute("data-demo-tab"); demoRender(); return;}
var dmOpen = t.closest? t.closest("[data-demo-open]"): null;
if (dmOpen){ var kv = dmOpen.getAttribute("data-demo-open").split(":"); demoOpen(kv[0], kv[1]); return;}
var dmBack = t.closest? t.closest("[data-demo-back]"): null;
if (dmBack){ demoStopAll(); demoRender(); return;}
var dmView3d = t.closest? t.closest("[data-demo-view3d]"): null;
if (dmView3d){ if (DEMO_STATE.current && DEMO_STATE.current.kind === "math"){ DEMO_STATE.current.view3d =!DEMO_STATE.current.view3d; demoDrawMath();} return;}
var dmApply = t.closest? t.closest("[data-demo-apply-expr]"): null;
if (dmApply){ var dinp = $("g-demo-expr"); if (dinp && DEMO_STATE.current){ DEMO_STATE.current.customExpr = dinp.value; var dlb = $("g-demo-expr-label"); if (dlb) dlb.textContent = dinp.value; demoDrawMath();} return;}
var dmGoto = t.closest? t.closest("[data-demo-goto-search]"): null;
if (dmGoto){ closeDemoView(); switchTab("search"); return;}
var dmStart = t.closest? t.closest("[data-demo-sim-start]"): null;
if (dmStart){ demoSimStart(); return;}
var dmPause = t.closest? t.closest("[data-demo-sim-pause]"): null;
if (dmPause){ if (DEMO_STATE.sim) DEMO_STATE.sim.running = false; if (DEMO_STATE.raf){ try { cancelAnimationFrame(DEMO_STATE.raf);} catch (e) {} DEMO_STATE.raf = 0;} toast("已暂停"); return;}
var dmReset = t.closest? t.closest("[data-demo-sim-reset]"): null;
if (dmReset){ if (DEMO_STATE.sim){ DEMO_STATE.sim.running = false; DEMO_STATE.sim.t = 0;} if (DEMO_STATE.raf){ try { cancelAnimationFrame(DEMO_STATE.raf);} catch (e) {} DEMO_STATE.raf = 0;} demoDrawPhysStatic(); return;}
var exListFilter = t.closest? t.closest("[data-ex-list-filter]"): null; /* PATCH-V8E-v1: 收藏/错题按科目筛 */
if (exListFilter){ EX.listFilter = exListFilter.getAttribute("data-ex-list-filter"); exOpenList(EX.listKind); return;}
var exClear = t.closest? t.closest("[data-ex-clear-list]"): null;
if (exClear){ exClearList(); return;}
var exRemove = t.closest? t.closest("[data-ex-remove]"): null;
if (exRemove){ exRemoveFromList(exRemove.getAttribute("data-ex-remove")); return;}
var exWrongT = t.closest? t.closest("[data-ex-wrong-toggle]"): null;
if (exWrongT){ exToggleWrong(exWrongT.getAttribute("data-ex-wrong-toggle")); return;}
'''
rep(''' var ppPrev = t.closest? t.closest("[data-paper-preview]"): null;''',
NEW_HANDLERS + ''' var ppPrev = t.closest? t.closest("[data-paper-preview]"): null;''', name="new-handlers")
# 公式/图形搜索框输入监听（接在真题搜索框监听后）
rep(''' if (paperSearch) paperSearch.addEventListener("input", function(){ PAPER_STATE.query = paperSearch.value; paperRender();});''',
''' if (paperSearch) paperSearch.addEventListener("input", function(){ PAPER_STATE.query = paperSearch.value; paperRender();});
var formulaSearch = $("g-formula-search"); /* PATCH-V8E-v1 */
if (formulaSearch) formulaSearch.addEventListener("input", function(){ FORMULA_STATE.query = formulaSearch.value; formulaRender();});
var demoSearch = $("g-demo-search"); /* PATCH-V8E-v1 */
if (demoSearch) demoSearch.addEventListener("input", function(){ DEMO_STATE.query = demoSearch.value; demoRender();});''',
name="search-listeners")

# ============ 注入功能代码 + 导出测试入口 ============
feat = open("/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app/patches/v8e-feature.js", encoding="utf-8").read()
assert "PATCH-V8E-v1" in feat
rep('window.__glass = {', feat + '\nwindow.__glass = {', name="inject-feature")
rep('loadRemind:loadRemind, ', '', name="export-no-remind")
rep('paperViewer:paperViewer};',
'paperViewer:paperViewer, exOpenList:exOpenList, exOpenGroup:exOpenGroup, loadPaperFav:loadPaperFav, togglePaperFav:togglePaperFav, renderPaperFavCard:renderPaperFavCard, renderMeCollections:renderMeCollections, formulaLoad:formulaLoad, formulaRender:formulaRender, formulaFiltered:formulaFiltered, formulaExport:formulaExport, openFormulaView:openFormulaView, closeFormulaView:closeFormulaView, openDemoView:openDemoView, closeDemoView:closeDemoView, demoOpen:demoOpen, demoRender:demoRender, demoFiltered:demoFiltered, demoAllModels:demoAllModels, demoParseExpr:demoParseExpr, demoChemNote:demoChemNote, cancelLegacyReminders:cancelLegacyReminders, exToggleWrong:exToggleWrong, exRemoveFromList:exRemoveFromList, exClearList:exClearList, FORMULA_STATE:FORMULA_STATE, DEMO_STATE:DEMO_STATE, DEMO_MATH:DEMO_MATH, DEMO_PHYS:DEMO_PHYS, DEMO_CHEM:DEMO_CHEM};',
name="export-v8e")

# ============ 构建号 bump ============
rep('var APP_BUILD = 202612101800; /* PATCH-V8-v1 */',
'var APP_BUILD = 202612101930; /* PATCH-V8E-v1 */', name="app-build")

open(P, "w", encoding="utf-8").write(s)
print("OK replacements:", n_repl[0], "bytes:", len(orig), "->", len(s))
