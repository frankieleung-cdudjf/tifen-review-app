#!/usr/bin/env python3
# PATCH-V8-2-browser-v1: StudyBot 内置浏览器（App 内嵌 iframe 优先 + 系统浏览器兜底）
# 入口：首页工具区第 3 行 + 搜索页顶部卡片；Tab 总数保持 5 个，胶囊不变。
# 键：tifen-browser-hist-v1 / tifen-browser-fav-v1 / tifen-browser-engine-v1 / tifen-browser-dl-v1
# 下载：第 3 类“浏览器下载”，走下载管理 hub；视频：同源 video 可控，跨域只可用页内原生控件（见模块注释）。
import io, re, sys
P = '/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app/www/index.html'
s = io.open(P, encoding='utf-8').read()
def rep(old, new, must=True):
    global s
    assert old in s, 'ANCHOR MISSING: ' + old[:120]
    s = s.replace(old, new, 1)

# ---------- 1. CSS：与 v8.2 美化同一套变量/字号/圆角，毛玻璃，44pt 热区，深色用 var ----------
CSS = '''
/* ============ PATCH-V8-2-browser-v1: 内置浏览器（Safari/Chrome 移动端审美，与全 App 同一套变量） ============ */
#g-browser-view .g-navbar-in{max-width:920px}
.br-chrome{max-width:920px;margin:0 auto;padding:0 14px calc(20px + env(safe-area-inset-bottom))}
.br-progress{height:3px;border-radius:3px;background:var(--fill);overflow:hidden;margin:10px 2px 0}
.br-progress i{display:block;height:100%;width:0%;background:var(--blue,#2F6FED);border-radius:3px;transition:width .25s ease}
.br-addr-row{display:flex;align-items:center;gap:6px;margin-top:10px}
.br-nav-btn{flex:none;width:44px;height:44px;min-width:44px;min-height:44px;border-radius:50%;border:0;background:var(--card);color:var(--label);display:inline-flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 1px 4px rgba(0,0,0,.08)}
.br-nav-btn:disabled{opacity:.35;cursor:default}
.br-nav-btn svg{width:20px;height:20px}
.br-addr-capsule{flex:1;min-width:0;height:44px;border-radius:999px;background:var(--card);border:.5px solid var(--sep);box-shadow:0 1px 4px rgba(0,0,0,.06);display:flex;align-items:center;gap:6px;padding:0 6px 0 12px}
.br-addr-capsule svg{flex:none;width:16px;height:16px;color:var(--label2)}
.br-addr-capsule input{flex:1;min-width:0;border:0;outline:0;background:none;color:var(--label);font-size:15px;padding:0}
.br-addr-capsule input::placeholder{color:var(--label3)}
.br-addr-clear{flex:none;width:32px;height:32px;min-width:32px;min-height:32px;border-radius:50%;border:0;background:var(--fill);color:var(--label2);font-size:14px;cursor:pointer;display:none;align-items:center;justify-content:center}
.br-addr-clear.show{display:inline-flex}
.br-addr-go{flex:none;min-width:44px;min-height:36px;border-radius:999px;border:0;background:var(--blue,#2F6FED);color:#fff;font-size:14px;font-weight:600;padding:0 12px;cursor:pointer}
.br-engine-row{display:flex;align-items:center;gap:8px;margin-top:10px;flex-wrap:wrap}
.br-seg{display:inline-flex;background:var(--fill);border-radius:999px;padding:3px;gap:2px}
.br-seg button{border:0;background:none;color:var(--label2);font-size:13.5px;font-weight:600;padding:8px 14px;min-height:36px;border-radius:999px;cursor:pointer}
.br-seg button.on{background:var(--card);color:var(--label);box-shadow:0 1px 4px rgba(0,0,0,.10)}
.br-engine-note{font-size:12.5px;color:var(--label3);line-height:1.4}
.br-vidbar{margin-top:10px;background:var(--card);border:.5px solid var(--sep);border-radius:16px;padding:10px 12px;box-shadow:0 1px 4px rgba(0,0,0,.06)}
.br-vidbar .br-vid-row{display:flex;align-items:center;gap:8px}
.br-vidbar .br-vid-title{font-size:13px;font-weight:700;color:var(--label);margin-bottom:8px}
.br-vid-btn{flex:none;width:44px;height:44px;min-width:44px;min-height:44px;border-radius:50%;border:0;background:var(--fill);color:var(--label);font-size:16px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}
.br-vid-btn.on{background:var(--blue,#2F6FED);color:#fff}
.br-vid-seek{flex:1;min-width:0;accent-color:var(--blue,#2F6FED)}
.br-vid-time{flex:none;font-size:12.5px;color:var(--label2);font-variant-numeric:tabular-nums;white-space:nowrap}
.br-vid-rates{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}
.br-vid-rates button{border:1px solid var(--sep);background:var(--card);color:var(--label);border-radius:999px;padding:7px 12px;min-height:36px;font-size:13px;cursor:pointer}
.br-vid-rates button.on{background:var(--blue,#2F6FED);border-color:var(--blue,#2F6FED);color:#fff}
.br-vid-note{font-size:12.5px;color:var(--label2);line-height:1.5;margin:8px 0 0}
.br-blocked{margin-top:10px;background:var(--card);border:.5px solid var(--sep);border-radius:16px;padding:14px 16px;box-shadow:0 1px 4px rgba(0,0,0,.06)}
.br-blocked b{font-size:15px;color:var(--label)}
.br-blocked p{font-size:13.5px;color:var(--label2);line-height:1.6;margin:6px 0 10px}
.br-stage{position:relative;margin-top:10px;border-radius:16px;overflow:hidden;border:.5px solid var(--sep);background:var(--fill);box-shadow:0 1px 4px rgba(0,0,0,.06)}
.br-stage iframe{display:block;width:100%;height:min(62vh,560px);min-height:420px;border:0;background:#fff}
.br-skeleton{position:absolute;inset:0;z-index:2;display:none;flex-direction:column;gap:10px;padding:18px;background:var(--card)}
.br-skeleton.show{display:flex}
.br-skel-line{height:14px;border-radius:7px;background:linear-gradient(90deg,var(--fill) 25%,var(--sep) 50%,var(--fill) 75%);background-size:200% 100%;animation:brShimmer 1.2s infinite linear}
@keyframes brShimmer{from{background-position:200% 0}to{background-position:-200% 0}}
.br-skel-note{font-size:13px;color:var(--label2);text-align:center;margin-top:4px}
.br-bottombar{position:sticky;bottom:calc(86px + env(safe-area-inset-bottom));margin-top:12px;display:flex;gap:6px;background:color-mix(in srgb,var(--card) 82%,transparent);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:.5px solid var(--sep);border-radius:999px;padding:6px;box-shadow:0 4px 16px rgba(0,0,0,.10)}
.br-bottombar button{flex:1;min-width:0;min-height:44px;border:0;background:none;color:var(--label);font-size:12.5px;font-weight:600;border-radius:999px;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 2px}
.br-bottombar button.on{background:var(--fill)}
.br-panel{margin-top:12px}
.br-panel-head{display:flex;align-items:center;gap:8px;margin-bottom:8px}
.br-panel-head b{font-size:15px;color:var(--label)}
.br-panel-head span{flex:1}
.br-row{display:flex;align-items:center;gap:10px;padding:12px 14px;border-bottom:.5px solid var(--sep);cursor:pointer;min-height:44px}
.br-row:last-child{border-bottom:0}
.br-row .br-ic{flex:none;width:36px;height:36px;border-radius:10px;background:var(--fill);color:var(--label2);display:flex;align-items:center;justify-content:center;font-size:17px}
.br-row .br-t{flex:1;min-width:0}
.br-row .br-t b{display:block;font-size:14.5px;color:var(--label);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.br-row .br-t span{display:block;font-size:12.5px;color:var(--label2);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;margin-top:2px}
.br-row .br-act{flex:none;display:flex;gap:6px}
.br-empty{text-align:center;padding:28px 16px 24px}
.br-empty .br-big{font-size:40px;line-height:1}
.br-empty b{display:block;font-size:15.5px;color:var(--label);margin-top:10px}
.br-empty p{font-size:13.5px;color:var(--label2);line-height:1.6;margin:8px 0 0}
.br-dl-inputrow{display:flex;gap:8px;margin:0 0 10px}
.br-dl-inputrow input{flex:1;min-width:0}
.br-prog{height:6px;border-radius:3px;background:rgba(128,128,128,.25);overflow:hidden;margin-top:8px}
.br-prog i{display:block;height:100%;background:#0a84ff;border-radius:3px}
@media (prefers-color-scheme:dark){.br-stage iframe{background:#1c1c1e}}
html[data-theme="dark"] .br-stage iframe{background:#1c1c1e}
'''
rep('.g-demo-item{display:flex;align-items:center;gap:10px;width:100%;text-align:left;margin-bottom:10px;cursor:pointer}',
    CSS + '\n.g-demo-item{display:flex;align-items:center;gap:10px;width:100%;text-align:left;margin-bottom:10px;cursor:pointer}')

# ---------- 2. 首页工具区：浏览器第 3 行 ----------
rep('<button type="button" class="g-row" data-home-tool="demo" style="width:100%;text-align:left;background:none;border:0;padding:12px 16px;cursor:pointer"><div class="g-ic">📐</div><div class="g-t"><b>图形演示</b><span>函数图像 DIY、物理模拟、化学 3D 模型</span></div><span class="g-chev">›</span></button>',
    '<button type="button" class="g-row" data-home-tool="demo" style="width:100%;text-align:left;background:none;border:0;padding:12px 16px;cursor:pointer"><div class="g-ic">📐</div><div class="g-t"><b>图形演示</b><span>函数图像 DIY、物理模拟、化学 3D 模型</span></div><span class="g-chev">›</span></button>\n'
    '<button type="button" class="g-row" data-home-tool="browser" style="width:100%;text-align:left;background:none;border:0;padding:12px 16px;cursor:pointer"><div class="g-ic">🌐</div><div class="g-t"><b>浏览器</b><span>内置搜索与浏览 · 默认必应 / 百度，大陆直连</span></div><span class="g-chev">›</span></button>')

# ---------- 3. 搜索页顶部入口 ----------
rep('      <!-- PATCH-V8D-v1: 真题演练入口（搜索页顶部） -->',
    '      <!-- PATCH-V8-2-browser-v1: 浏览器入口（搜索页顶部；Tab 总数保持 5 个，不新增 Tab） -->\n'
    '      <div class="g-wrap" style="padding-top:0"><div class="g-card glass-card" style="margin-bottom:10px"><div class="g-row" data-home-tool="browser" style="cursor:pointer"><div class="g-ic">🌐</div><div class="g-t"><b>浏览器</b><span>内置搜索与浏览 · 默认必应 / 百度，大陆直连</span></div><span class="g-chev">›</span></div></div></div>\n'
    '      <!-- PATCH-V8D-v1: 真题演练入口（搜索页顶部） -->')

# ---------- 4. 浏览器子页（首页 section 内，仿公式/演示子页模式） ----------
BROWSER_HTML = '''
<!-- PATCH-V8-2-browser-v1: 内置浏览器子页（挂在首页 section 下，与公式/演示子页同模式；Tab 保持 5 个） -->
<div class="g-subpage" id="g-browser-view">
<div class="g-navbar"><div class="g-navbar-in">
<button class="g-back" type="button" data-gback="browser-home">&#8249; 首页</button>
<span class="title">浏览器</span>
<button class="g-back" type="button" data-br-open-external style="font-size:15px" aria-label="用系统浏览器打开">↗ 系统打开</button>
</div></div>
<div class="br-chrome">
<div class="br-progress" aria-hidden="true"><i id="g-br-progress"></i></div>
<div class="br-addr-row">
<button class="br-nav-btn" type="button" data-br-nav="back" aria-label="后退" title="后退"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>
<button class="br-nav-btn" type="button" data-br-nav="forward" aria-label="前进" title="前进"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>
<button class="br-nav-btn" type="button" data-br-nav="reload" aria-label="刷新" title="刷新"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 3v5h-5"/></svg></button>
<div class="br-addr-capsule"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg><input id="g-br-addr" type="text" inputmode="url" placeholder="搜索或输入网址" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="地址栏"><button class="br-addr-clear" type="button" data-br-clear aria-label="清除">✕</button><button class="br-addr-go" type="button" data-br-go>搜索</button></div>
</div>
<div class="br-engine-row"><div class="br-seg" role="group" aria-label="默认搜索引擎"><button type="button" data-br-engine="bing">必应 Bing</button><button type="button" data-br-engine="baidu">百度</button></div><span class="br-engine-note" style="flex:1 1 100%">大陆直连 · 无需代理 · 默认搜索引擎可切换，不用 Google 作默认</span><span style="flex:1"></span><button class="br-nav-btn" type="button" data-br-nav="home" aria-label="浏览器首页" title="浏览器首页" ><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/></svg></button><button class="g-btn ghost small" type="button" data-br-fav-toggle aria-label="收藏当前页">☆ 收藏</button></div>
<div class="br-vidbar" id="g-br-vidbar" style="display:none">
<div class="br-vid-title">🎬 视频增强条 <span id="g-br-vid-name" style="font-weight:400;color:var(--label2)"></span></div>
<div class="br-vid-row"><button class="br-vid-btn" type="button" data-br-vid-play aria-label="播放或暂停">▶</button><input class="br-vid-seek" id="g-br-seek" type="range" min="0" max="100" step="0.1" value="0" aria-label="进度"><span class="br-vid-time" id="g-br-vid-time">0:00 / 0:00</span><button class="br-vid-btn" type="button" data-br-vid-fs aria-label="全屏">⛶</button><button class="br-vid-btn" type="button" data-br-vid-pip aria-label="画中画">▣</button></div>
<div class="br-vid-row" style="margin-top:8px"><span style="font-size:13px;color:var(--label2)">音量</span><input class="br-vid-seek" id="g-br-vol" type="range" min="0" max="1" step="0.05" value="1" aria-label="音量"></div>
<div class="br-vid-row" style="margin-top:8px"><span style="font-size:13px;color:var(--label2)">倍速</span><div class="br-vid-rates" id="g-br-rates" style="margin-top:0"><button type="button" data-br-rate="0.5">0.5x</button><button type="button" data-br-rate="1" class="on">1x</button><button type="button" data-br-rate="1.25">1.25x</button><button type="button" data-br-rate="1.5">1.5x</button><button type="button" data-br-rate="2">2x</button></div></div>
<p class="br-vid-note" id="g-br-vid-note">同源页面视频由本增强条控制；跨域页面视频无法由父页直接控制，请用页面自带播放器播放，本条仅作提示。DRM 加密 / 付费平台受保护视频不承诺可下载、可离线，只保证普通网页视频能在线播放。</p>
</div>
<div class="br-blocked" id="g-br-blocked" style="display:none">
<b>该站点禁止在 App 内嵌显示</b>
<p id="g-br-blocked-text">此网站设置了 X-Frame-Options / CSP frame-ancestors，拒绝被 iframe 内嵌，这是网站自身的安全策略，不是 App 故障。你可以在系统浏览器里继续打开它。</p>
<div style="display:flex;gap:8px;flex-wrap:wrap"><button class="g-btn small" type="button" data-br-open-external>用系统浏览器打开</button><button class="g-btn ghost small" type="button" data-br-blocked-close>知道了</button></div>
</div>
<div class="br-stage">
<div class="br-skeleton" id="g-br-skeleton"><div class="br-skel-line" style="width:62%"></div><div class="br-skel-line" style="width:88%"></div><div class="br-skel-line" style="width:74%"></div><div class="br-skel-line" style="width:45%"></div><p class="br-skel-note">正在加载页面…</p></div>
<iframe id="g-br-frame" src="browser-home.html" title="内置浏览器" sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-popups-to-escape-sandbox allow-downloads" allow="fullscreen; picture-in-picture; autoplay; clipboard-write" allowfullscreen></iframe>
</div>
<div style="text-align:center;margin-top:10px"><button class="g-btn ghost small" type="button" data-br-report-blocked>页面打不开？用系统浏览器打开</button></div>
<div class="br-bottombar" role="toolbar" aria-label="浏览器工具栏">
<button type="button" data-br-panel="hist" class="on">🕘 历史</button>
<button type="button" data-br-panel="fav">⭐ 收藏</button>
<button type="button" data-br-panel="dl">⬇ 下载</button>
<button type="button" data-br-vid-toggle>🎬 视频</button>
<button type="button" data-br-open-external>系统打开</button>
</div>
<div class="br-panel" id="g-br-panel"></div>
<p class="g-note" style="text-align:center;margin:16px 0 6px">浏览历史与收藏只保存在本机 · 浏览器内不自动登录任何账号 · 不引入外部 CDN</p>
</div>
</div>
'''
idx = s.index('<div class="g-subpage" id="g-demo-view">')
end = s.index('\n</section>', idx)
s = s[:end] + '\n' + BROWSER_HTML + s[end:]

# ---------- 5. switchTab 离开首页时停播 ----------
rep('  if (name === "home") renderHomeQuick();',
    '  if (name !== "home") brPauseAllVideos(); /* PATCH-V8-2-browser-v1: 切 Tab 即停播，iOS 后台不继续播 */\n  if (name === "home") renderHomeQuick();')

# ---------- 6. 首页工具分发：browser 不许落到 openDemoView ----------
rep('if (homeTool){ if (homeTool.getAttribute("data-home-tool") === "formula") openFormulaView(); else openDemoView(); return;}',
    'if (homeTool){ var ht = homeTool.getAttribute("data-home-tool"); if (ht === "formula") openFormulaView(); else if (ht === "browser") openBrowserView(); else openDemoView(); return;}')

# ---------- 7. 返回分发 ----------
rep('else if (dest === "demo-home") closeDemoView();',
    'else if (dest === "demo-home") closeDemoView();\nelse if (dest === "browser-home") closeBrowserView();')

# ---------- 8. 下载管理：入口行计数含浏览器下载 ----------
rep('  var sum = "题库 " + done + " 项 · 真题 " + paperIndex().length + " 份 · 共 " + fmtSize(bytes); /* PATCH-V8-2-v1: 入口行分项计数 */',
    '  var sum = "题库 " + done + " 项 · 真题 " + paperIndex().length + " 份 · 浏览器 " + brDlList().length + " 项 · 共 " + fmtSize(bytes); /* PATCH-V8-2-browser-v1: 入口行加浏览器下载计数 */')

# ---------- 9. 下载管理 hub：第三个入口 ----------
rep("    h += '<div class=\"g-row\" data-dl-tab=\"papers\" style=\"cursor:pointer\"><div class=\"g-ic\">📄</div><div class=\"g-t\"><b>真题试卷下载</b><span>高考真题试卷与答案解析 · 已下载 ' + pidx.length + ' 份' + (paperParts ? ' · 进行中/已暂停 ' + paperParts + ' 项' : '') + '</span></div><span class=\"g-chev\">›</span></div>';",
    "    h += '<div class=\"g-row\" data-dl-tab=\"papers\" style=\"cursor:pointer\"><div class=\"g-ic\">📄</div><div class=\"g-t\"><b>真题试卷下载</b><span>高考真题试卷与答案解析 · 已下载 ' + pidx.length + ' 份' + (paperParts ? ' · 进行中/已暂停 ' + paperParts + ' 项' : '') + '</span></div><span class=\"g-chev\">›</span></div>';\n"
    "    var brList = brDlList(); var brActive = 0; brList.forEach(function(x){ if (x.status === 'downloading' || x.status === 'paused') brActive++; });\n"
    "    h += '<div class=\"g-row\" data-dl-tab=\"browser\" style=\"cursor:pointer\"><div class=\"g-ic\">🌐</div><div class=\"g-t\"><b>浏览器下载</b><span>内置浏览器里下载的文件 · 已下载 ' + brList.length + ' 项' + (brActive ? ' · 进行中/已暂停 ' + brActive + ' 项' : '') + '</span></div><span class=\"g-chev\">›</span></div>';\n"
    "    h += '<p class=\"g-note\" style=\"padding:10px 16px 0\">三类下载各自独立：题库 / 真题试卷 / 浏览器下载，互不混淆。</p>';")

# ---------- 10. 下载管理详情：标题 + browser 分支 ----------
rep("h += '<div style=\"display:flex;gap:8px;align-items:center;padding:2px 16px 10px\"><button class=\"g-btn ghost small\" type=\"button\" data-dl-hub>‹ 下载管理</button><b style=\"font-size:16px\">' + (DL_STATE.dlTab === \"packs\" ? \"题库下载\" : \"真题试卷下载\") + '</b>",
    "h += '<div style=\"display:flex;gap:8px;align-items:center;padding:2px 16px 10px\"><button class=\"g-btn ghost small\" type=\"button\" data-dl-hub>‹ 下载管理</button><b style=\"font-size:16px\">' + (DL_STATE.dlTab === \"packs\" ? \"题库下载\" : DL_STATE.dlTab === \"browser\" ? \"浏览器下载\" : \"真题试卷下载\") + '</b>")
rep("  } else {\n    /* 真题试卷下载：已下载 + 进行中/已暂停，另加在线预览、导出分享 */",
    "  } else if (DL_STATE.dlTab === \"browser\"){\n"
    "    /* PATCH-V8-2-browser-v1: 浏览器下载（第 3 类）：文件名/大小/进度/暂停续传/删除/打开/分享，独立于题库与真题 */\n"
    "    h += '<p class=\"g-note\" style=\"padding:2px 16px 10px\">内置浏览器里下载的文件（PDF、Word、图片、压缩包等）。下载完可打开、分享到其他 App；DRM 加密 / 付费平台受保护视频不承诺可下载离线。</p>';\n"
    "    h += '<div class=\"br-dl-inputrow\" style=\"padding:0 16px\"><input class=\"g-input glass-input\" id=\"g-br-dl-url\" type=\"url\" placeholder=\"粘贴文件链接，如 https://…/xxx.pdf\" autocomplete=\"off\"><button class=\"g-btn small\" type=\"button\" data-br-dl-paste>下载</button></div>';\n"
    "    var brItems = brDlList();\n"
    "    if (!brItems.length) h += '<p class=\"g-note\" style=\"padding:8px 16px 12px\">还没有浏览器下载。在浏览器地址栏打开文件链接，或在上方粘贴文件链接下载。</p>';\n"
    "    brItems.forEach(function(it){ h += brDlRow(it); });\n"
    "  } else {\n    /* 真题试卷下载：已下载 + 进行中/已暂停，另加在线预览、导出分享 */")

# ---------- 11. dlClearTab：browser 独立清空 ----------
rep('function dlClearTab(tab){ /* PATCH-V8-2-v1: 按分类独立清空（只清该分类，不动另一类） */\n  var isPaper = tab === "papers";',
    'function dlClearTab(tab){ /* PATCH-V8-2-v1: 按分类独立清空（只清该分类，不动另一类） */\n'
    '  if (tab === "browser"){ /* PATCH-V8-2-browser-v1: 只清浏览器下载 */\n'
    '    nativeConfirm("清空浏览器下载", "确定删除浏览器下载的全部文件吗？题库与真题下载不受影响。").then(function(ok){\n'
    '      if (!ok) return;\n'
    '      var fsb = capPlugin("Filesystem");\n'
    '      brDlList().forEach(function(it){ if (fsb && isNative() && fsb.deleteFile) fsb.deleteFile({ path: BROWSER_DIR + "/" + it.file, directory: "DOCUMENTS" }).catch(function(){}); });\n'
    '      brSaveDlList([]); renderDownloadManager(); renderDlDetail(); toast("已清空浏览器下载");\n'
    '    });\n'
    '    return;\n'
    '  }\n'
    '  var isPaper = tab === "papers";')

# ---------- 12. 浏览器模块（插在 window.__glass 导出之前） ----------
MODULE = r'''
/* ================= PATCH-V8-2-browser-v1: 内置浏览器 =================
 * 入口：首页工具区第 3 行（data-home-tool="browser"）+ 搜索页顶部卡片；Tab 总数保持 5 个，
 * 液态玻璃胶囊自适应不变，浏览器是首页 section 下的 .g-subpage（与公式/演示子页同模式）。
 * 引擎：默认必应 Bing，可切百度；均大陆直连、无需代理；不许用 Google 作默认。
 *   Bing: https://www.bing.com/search?q= ；百度: https://www.baidu.com/s?wd=（关键词 URL 编码）。
 * 实现：App 内嵌 iframe 优先（allowfullscreen / picture-in-picture）；禁 iframe 兜底：
 *   实测结论（Playwright 探针，Bing/Google/example/百度四站）：页面 JS 无法区分“被 X-Frame-Options
 *   禁止内嵌”和“正常跨域加载”——两种情况 contentDocument 同为 null、resource timing 同为
 *   不透明、控制台无页面级信号；按“跨域访问抛错即被禁”判定会在必应/百度搜索结果页上误报。
 *   因此不自动误报：跨域加载只当正常浏览；兜底有三条真实路径——①顶部/底部常驻“系统打开”
 *   （@capacitor/browser）；②页面下方的“页面打不开？”手动打开兜底条；③12 秒仍未加载完成时
 *   自动出现“加载慢/可能被禁”提示条。不引入需代理的 CDN 或境外搜索接口。
 * 隔离与安全：浏览器页与题库/试卷页隔离；历史/收藏只存本地，不自动登录任何账号，不引入外部 CDN。
 *   键：tifen-browser-hist-v1（历史，最多 100 条）/ tifen-browser-fav-v1（收藏）
 *       / tifen-browser-engine-v1（引擎 bing|baidu）/ tifen-browser-dl-v1（浏览器下载登记）。
 * 下载：第三类“浏览器下载”，与题库/真题分开。限制（诚实写清）：跨域 iframe 内的点击父页
 *   无法拦截（同源策略），所以浏览器内文件下载有三条真实入口——①地址栏直接打开文件 URL；
 *   ②浏览器工具栏“下载”面板粘贴文件链接；③同源页面内的文件链接由 iframe 点击监听拦截下载。
 *   原生环境：fetch 流式读 + Capacitor Filesystem 写 DOCUMENTS/browser-downloads/（安卓
 *   Documents/Downloads 语义、iOS Documents），Range 断点续传，.part 写回；Web 环境：
 *   fetch + Blob + <a download> 兜底（落盘位置由浏览器决定）。失败必有明确提示 + 重试，不静默失败。
 * 视频：iframe 内原生 video 控件优先；“视频增强条”只在同源页面检测到 <video>、或用户点
 *   工具栏“视频”时出现。限制（诚实写清）：跨域 iframe 内视频无法由父页直接控制（同源策略），
 *   此时增强条只作提示，播放请用页面自带控件；增强条的播放/暂停/seek/音量/倍速/全屏/画中画
 *   只对同源 video 生效。全屏：video.requestFullscreen()，iOS 用 webkitEnterFullscreen 兜底，
 *   并尝试 screen.orientation.lock("landscape")；allowsInlineMediaPlayback=false 时的系统全屏
 *   属于原生层（Capacitor/WKWebView 配置），www 层只能保证属性与兜底调用已就位，真机以实测为准。
 *   退出页面/切 Tab/页面隐藏时一律 pause 所有 video，iOS 后台不继续播。
 * 边界：DRM 加密 / 付费平台受保护视频不承诺可下载、可离线，只保证普通网页视频能在线播放。
 */
var BROWSER_HIST_KEY = "tifen-browser-hist-v1";
var BROWSER_FAV_KEY = "tifen-browser-fav-v1";
var BROWSER_ENGINE_KEY = "tifen-browser-engine-v1";
var BROWSER_DL_KEY = "tifen-browser-dl-v1";
var BROWSER_DIR = "browser-downloads";
var BROWSER_HOME_URL = "browser-home.html";
var BROWSER_FILE_EXT = /\.(pdf|docx?|xlsx?|pptx?|png|jpe?g|gif|webp|zip|rar|7z|txt|mp3|mp4|mov)$/i;
var BROWSER_STATE = { engine: "bing", panel: "hist", currentUrl: "", loaded: false, blocked: false, videoFound: false, rate: 1 };
try { var _be = localStorage.getItem(BROWSER_ENGINE_KEY); if (_be === "bing" || _be === "baidu") BROWSER_STATE.engine = _be; } catch (e) {}
var BR_DL = { active: {} };
function brHist(){ var v = loadJSON(BROWSER_HIST_KEY, []); return Array.isArray(v) ? v : []; }
function brSaveHist(v){ saveJSON(BROWSER_HIST_KEY, v); }
function brFav(){ var v = loadJSON(BROWSER_FAV_KEY, []); return Array.isArray(v) ? v : []; }
function brSaveFav(v){ saveJSON(BROWSER_FAV_KEY, v); }
function brDlList(){ var v = loadJSON(BROWSER_DL_KEY, []); return Array.isArray(v) ? v : []; }
function brSaveDlList(v){ saveJSON(BROWSER_DL_KEY, v); }
function brSearchUrl(q){ var p = BROWSER_STATE.engine === "baidu" ? "https://www.baidu.com/s?wd=" : "https://www.bing.com/search?q="; return p + encodeURIComponent(String(q == null ? "" : q)); }
function brSetEngine(e){ if (e !== "bing" && e !== "baidu") return; BROWSER_STATE.engine = e; try { localStorage.setItem(BROWSER_ENGINE_KEY, e); } catch (err) {} brRenderEngine(); toast(e === "baidu" ? "默认搜索引擎已切换为百度" : "默认搜索引擎已切换为必应"); }
function brRenderEngine(){ Array.prototype.forEach.call(document.querySelectorAll("[data-br-engine]"), function(b){ b.classList.toggle("on", b.getAttribute("data-br-engine") === BROWSER_STATE.engine); }); }
function brIsUrl(v){ v = String(v || "").trim(); if (!v) return false; if (/^https?:\/\//i.test(v)) return true; if (/^[\w-]+(\.[\w-]+)+(:\d+)?(\/\S*)?$/.test(v) && v.indexOf(" ") < 0) return true; return false; }
function brResolveInput(v){ v = String(v || "").trim(); if (!v) return ""; if (brIsUrl(v)) return /^https?:\/\//i.test(v) ? v : "https://" + v; return brSearchUrl(v); }
function brFileName(u){ try { var p = String(u).split("?")[0].split("#")[0]; var n = decodeURIComponent(p.substring(p.lastIndexOf("/") + 1) || ""); return n || ("download-" + Date.now()); } catch (e) { return "download-" + Date.now(); } }
function brHost(u){ try { return new URL(u).hostname; } catch (e) { return String(u || ""); } }
function brDisplayUrl(u){ /* 地址栏优雅截断：搜索 URL 显示解码后的关键词，普通 URL 去掉协议头；完整 URL 只存 BROWSER_STATE.currentUrl */
  u = String(u || ""); var m = u.match(/[?&](?:q|wd)=([^&]*)/); if (m){ try { return decodeURIComponent(m[1].replace(/\+/g, " ")); } catch (e) { return m[1]; } }
  return u.replace(/^https?:\/\//i, ""); }
function brAddHist(url, title){ if (!url || url === BROWSER_HOME_URL) return; var list = brHist().filter(function(x){ return x.url !== url; }); list.unshift({ url: url, title: title || brHost(url), at: Date.now() }); brSaveHist(list.slice(0, 100)); }
function brToggleFav(){ var u = BROWSER_STATE.currentUrl; if (!u){ toast("还没有打开网页"); return; } var list = brFav(); var i = -1; list.forEach(function(x, k){ if (x.url === u) i = k; }); if (i >= 0){ list.splice(i, 1); toast("已取消收藏"); } else { list.unshift({ url: u, title: brHost(u), at: Date.now() }); toast("已收藏"); } brSaveFav(list); brRenderPanel(BROWSER_STATE.panel); }
function brOpenExternal(url){ var u = url || BROWSER_STATE.currentUrl; if (!u){ toast("还没有打开网页"); return; } var b = capPlugin("Browser"); if (b && isNative() && b.open){ b.open({ url: u }).catch(function(){ window.open(u, "_blank"); }); } else { window.open(u, "_blank"); } }
function brSetProgress(pct){ var bar = $("g-br-progress"); if (bar) bar.style.width = Math.max(0, Math.min(100, pct)) + "%"; }
function brShowSkeleton(show){ var sk = $("g-br-skeleton"); if (sk) sk.classList.toggle("show", !!show); }
function brShowBlocked(show, slow){ var b = $("g-br-blocked"); if (!b) return; b.style.display = show ? "" : "none"; if (show){ var t = $("g-br-blocked-text"); if (t) t.textContent = slow ? "这个页面加载超过 12 秒仍未完成，可能是该站点禁止内嵌、或网络较慢。你可以在系统浏览器里继续打开它。" : "此网站设置了 X-Frame-Options / CSP frame-ancestors，拒绝被 iframe 内嵌，这是网站自身的安全策略，不是 App 故障。你可以在系统浏览器里继续打开它。"; } }
function brFrame(){ return $("g-br-frame"); }
function brSameOrigin(){ var f = brFrame(); if (!f) return false; var src = f.getAttribute("src") || ""; return src.indexOf("http") !== 0; }
function brDetectVideo(){ /* 只对同源 iframe 尝试；跨域抛错即静默跳过（增强条不出现，见模块注释） */
  var f = brFrame(); if (!f) return null;
  try { var doc = f.contentDocument; if (!doc) return null; var v = doc.querySelector("video"); if (v){ BROWSER_STATE.videoFound = true; return v; } } catch (e) { return null; }
  return null;
}
function brCurrentVideo(){ var v = brDetectVideo(); return v || null; }
function brShowVideoBar(show, name){ var bar = $("g-br-vidbar"); if (!bar) return; bar.style.display = show ? "" : "none"; if (show && name){ var n = $("g-br-vid-name"); if (n) n.textContent = "· " + name; } }
function brFmtTime(sec){ sec = Math.max(0, Math.floor(sec || 0)); return Math.floor(sec / 60) + ":" + (sec % 60 < 10 ? "0" : "") + (sec % 60); }
function brVideoState(){ var v = brCurrentVideo(); if (!v) return { found: false, paused: true, rate: BROWSER_STATE.rate }; return { found: true, paused: !!v.paused, currentTime: v.currentTime || 0, duration: v.duration || 0, rate: v.playbackRate || 1, volume: v.volume == null ? 1 : v.volume }; }
function brVideoCtl(action, val){ var v = brCurrentVideo(); if (!v){ if (action === "toggle-bar"){ brShowVideoBar(true, "跨域页面"); var nt = $("g-br-vid-note"); if (nt) nt.textContent = "当前页面是跨域页面，父页无法直接控制其中的视频（同源策略），请用页面自带播放器播放；全屏/画中画按钮也只对同源视频生效。"; toast("跨域页面视频请用页面自带播放器"); return false; } toast("当前页面未检测到可由 App 控制的视频（跨域页面请用页面自带播放器）"); return false; }
  if (action === "play"){ if (v.paused) v.play().catch(function(){}); else v.pause(); }
  else if (action === "seek"){ try { v.currentTime = (v.duration || 0) * (parseFloat(val) / 100); } catch (e) {} }
  else if (action === "volume"){ try { v.volume = parseFloat(val); } catch (e) {} }
  else if (action === "rate"){ try { v.playbackRate = parseFloat(val); BROWSER_STATE.rate = parseFloat(val); } catch (e) {} Array.prototype.forEach.call(document.querySelectorAll("#g-br-rates [data-br-rate]"), function(b){ b.classList.toggle("on", parseFloat(b.getAttribute("data-br-rate")) === BROWSER_STATE.rate); }); }
  else if (action === "fullscreen"){ brVideoFullscreen(v); }
  else if (action === "pip"){ if (v.requestPictureInPicture) v.requestPictureInPicture().catch(function(){ toast("当前设备不支持画中画"); }); else if (v.webkitSetPresentationMode) { try { v.webkitSetPresentationMode("picture-in-picture"); } catch (e) { toast("当前设备不支持画中画"); } } else toast("当前设备不支持画中画"); }
  brSyncVideoBar(); return true;
}
function brVideoFullscreen(v){ v = v || brCurrentVideo(); if (!v){ toast("当前页面未检测到可全屏的视频"); return; } try { if (v.webkitEnterFullscreen){ v.webkitEnterFullscreen(); } else if (v.requestFullscreen){ v.requestFullscreen(); } } catch (e) {} try { if (screen.orientation && screen.orientation.lock) screen.orientation.lock("landscape").catch(function(){}); } catch (e) {} }
function brSyncVideoBar(){ var v = brCurrentVideo(); if (!v) return; var sk = $("g-br-seek"); if (sk && v.duration) sk.value = String(Math.min(100, (v.currentTime / v.duration) * 100)); var tm = $("g-br-vid-time"); if (tm) tm.textContent = brFmtTime(v.currentTime) + " / " + brFmtTime(v.duration); var pb = document.querySelector("[data-br-vid-play]"); if (pb) pb.textContent = v.paused ? "▶" : "⏸"; }
function brPauseAllVideos(){ var v = brCurrentVideo(); if (v){ try { v.pause(); } catch (e) {} } var f = brFrame(); if (f){ try { var doc = f.contentDocument; if (doc){ Array.prototype.forEach.call(doc.querySelectorAll("video"), function(x){ try { x.pause(); } catch (e2) {} }); } } catch (e) {} } }
function brWireFrame(){ var f = brFrame(); if (!f || f.__brWired) return; f.__brWired = true;
  f.addEventListener("load", function(){ BROWSER_STATE.loaded = true; brShowSkeleton(false); brSetProgress(100); setTimeout(function(){ brSetProgress(0); }, 400);
    var src = f.getAttribute("src") || "";
    if (src && (src.indexOf("browser-home.html") < 0 || BROWSER_STATE._explicitNav)){ BROWSER_STATE._explicitNav = false; var t = ""; try { t = f.contentDocument ? (f.contentDocument.title || "") : ""; } catch (e) { t = ""; } brAddHist(src, t || brHost(src)); }
    var addr = $("g-br-addr"); if (addr) addr.value = src.indexOf("browser-home.html") >= 0 ? "" : brDisplayUrl(src);
    var clr = document.querySelector("[data-br-clear]"); if (clr) clr.classList.toggle("show", !!(addr && addr.value));
    /* 不自动判定被禁：跨域页 contentDocument 恒为 null，与真被禁不可区分（见模块注释），误报会毁掉必应/百度搜索；只在 12 秒超时或用户手动点“页面打不开？”时出兜底条 */
    BROWSER_STATE.blocked = false; brShowBlocked(false);
    /* 同源文件链接拦截下载 + 视频检测 */
    try { var doc = f.contentDocument; if (doc){ var v = doc.querySelector("video"); if (v){ BROWSER_STATE.videoFound = true; brShowVideoBar(true, v.currentSrc ? brFileName(v.currentSrc) : "页面视频"); v.addEventListener("timeupdate", brSyncVideoBar); v.addEventListener("play", brSyncVideoBar); v.addEventListener("pause", brSyncVideoBar); brSyncVideoBar(); }
      Array.prototype.forEach.call(doc.querySelectorAll("a[href]"), function(a){ a.addEventListener("click", function(ev){ var href = a.getAttribute("href") || ""; var abs = href; try { abs = new URL(href, src).href; } catch (e2) {} if (BROWSER_FILE_EXT.test(abs)){ ev.preventDefault(); brDownload(abs); } }); }); } } catch (e) {}
    if (BROWSER_STATE.panel) brRenderPanel(BROWSER_STATE.panel);
  });
  f.addEventListener("error", function(){ brShowSkeleton(false); brShowBlocked(true, true); });
  setTimeout(function(){ if (!BROWSER_STATE.loaded && BROWSER_STATE.currentUrl && BROWSER_STATE.currentUrl.indexOf("http") === 0) brShowBlocked(true, true); }, 12000);
}
function brGo(input){ var url = typeof input === "string" ? brResolveInput(input) : (BROWSER_STATE.currentUrl || BROWSER_HOME_URL); if (!url) return; BROWSER_STATE.currentUrl = url; BROWSER_STATE._explicitNav = true; BROWSER_STATE.loaded = false; BROWSER_STATE.blocked = false; brShowBlocked(false); brShowSkeleton(true); brSetProgress(30); var f = brFrame(); if (!f) return; brWireFrame(); if (f.getAttribute("src") === url){ try { f.contentWindow.location.reload(); } catch (e) { f.setAttribute("src", url); } } else f.setAttribute("src", url); var addr = $("g-br-addr"); if (addr) addr.value = url; var clr = document.querySelector("[data-br-clear]"); if (clr) clr.classList.add("show"); brRenderPanel(BROWSER_STATE.panel); }
function brNav(cmd){ var f = brFrame(); if (!f) return; if (cmd === "back"){ try { f.contentWindow.history.back(); } catch (e) { toast("无法后退（跨域页面历史由页面自身管理）"); } }
  else if (cmd === "forward"){ try { f.contentWindow.history.forward(); } catch (e) { toast("无法前进（跨域页面历史由页面自身管理）"); } }
  else if (cmd === "reload"){ BROWSER_STATE.loaded = false; brShowSkeleton(true); brSetProgress(30); try { f.contentWindow.location.reload(); } catch (e) { var s2 = f.getAttribute("src"); f.setAttribute("src", s2); } }
  else if (cmd === "home"){ brGo(BROWSER_HOME_URL); var addr = $("g-br-addr"); if (addr) addr.value = ""; } }
function brRenderPanel(kind){ BROWSER_STATE.panel = kind || BROWSER_STATE.panel || "hist"; var host = $("g-br-panel"); if (!host) return;
  Array.prototype.forEach.call(document.querySelectorAll("[data-br-panel]"), function(b){ b.classList.toggle("on", b.getAttribute("data-br-panel") === BROWSER_STATE.panel); });
  var h = "";
  if (BROWSER_STATE.panel === "hist"){ var hist = brHist(); h += '<div class="br-panel-head"><b>🕘 浏览历史</b><span></span><button class="g-btn ghost small" type="button" data-br-hist-clear>清空历史</button></div>';
    if (!hist.length) h += '<div class="g-card glass-card br-empty"><div class="br-big">🧭</div><b>还没有浏览历史</b><p>在上方地址栏搜一搜、逛一逛，<br>去过的地方都会留在这里，随时回来。</p></div>';
    else hist.forEach(function(x){ h += '<div class="g-card glass-card" style="margin-bottom:8px"><div class="br-row" data-br-open="' + esc(x.url) + '"><div class="br-ic">🌐</div><div class="br-t"><b>' + esc(x.title || brHost(x.url)) + '</b><span>' + esc(x.url) + '</span></div><div class="br-act"><button class="g-btn ghost small" type="button" data-br-hist-del="' + esc(x.url) + '">删除</button></div></div></div>'; });
  } else if (BROWSER_STATE.panel === "fav"){ var fav = brFav(); h += '<div class="br-panel-head"><b>⭐ 我的收藏</b></div>';
    if (!fav.length) h += '<div class="g-card glass-card br-empty"><div class="br-big">⭐</div><b>还没有收藏网址</b><p>看到好页面，点地址栏旁的「☆ 收藏」，<br>下次一点就能直达。</p></div>';
    else fav.forEach(function(x){ h += '<div class="g-card glass-card" style="margin-bottom:8px"><div class="br-row" data-br-open="' + esc(x.url) + '"><div class="br-ic">⭐</div><div class="br-t"><b>' + esc(x.title || brHost(x.url)) + '</b><span>' + esc(x.url) + '</span></div><div class="br-act"><button class="g-btn ghost small" type="button" data-br-fav-del="' + esc(x.url) + '">取消收藏</button></div></div></div>'; });
  } else { var items = brDlList(); h += '<div class="br-panel-head"><b>⬇ 浏览器下载</b><span></span><button class="g-btn ghost small" type="button" data-br-goto-dl>去下载管理 ›</button></div>';
    h += '<div class="br-dl-inputrow"><input class="g-input glass-input" id="g-br-dl-url2" type="url" placeholder="粘贴文件链接，如 https://…/xxx.pdf" autocomplete="off"><button class="g-btn small" type="button" data-br-dl-paste2>下载</button></div>';
    if (!items.length) h += '<div class="g-card glass-card br-empty"><div class="br-big">📥</div><b>还没有下载过文件</b><p>在浏览器里打开 PDF、Word、图片或压缩包链接，<br>或在上方粘贴文件链接，就能下载到本机。</p></div>';
    else items.forEach(function(it){ h += brDlRow(it); });
  }
  host.innerHTML = h;
}
function brDlRow(it){ var st = BR_DL.active[it.id]; var total = it.bytes || 0, received = it.downloaded || 0, status = it.status || "done"; if (st){ received = st.received; total = st.total || total; status = st.status; } var pct = total > 0 ? Math.min(100, Math.round(received * 100 / total)) : (status === "done" ? 100 : 0);
  var h = '<div class="g-card glass-card" style="margin-bottom:8px;padding:12px 16px">';
  h += '<div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><div style="flex:1;min-width:0"><b style="font-size:14.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;display:block">' + esc(it.file || it.title || it.id) + '</b><div class="g-note" style="margin:2px 0 0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">' + esc(it.url || "") + '</div></div><span id="br-status-' + esc(it.id) + '" style="font-size:13px;color:var(--label2);flex:none">' + (status === "downloading" ? "下载中" : status === "paused" ? "已暂停" : status === "failed" ? "失败" : "已完成") + '</span></div>';
  if (status !== "done"){ h += '<div class="br-prog"><i id="br-bar-' + esc(it.id) + '" style="width:' + pct + '%"></i></div><div style="display:flex;justify-content:space-between;gap:10px;margin-top:6px;font-size:13px;color:var(--label2)"><span id="br-size-' + esc(it.id) + '">' + fmtSize(received) + ' / ' + fmtSize(total) + ' · ' + pct + '%</span><span id="br-speed-' + esc(it.id) + '">' + (st ? dlFmtSpeed(st.speed || 0) : "") + '</span></div>'; }
  else h += '<div style="font-size:13px;color:var(--label2);margin-top:6px">' + fmtSize(total) + ' · 已完成</div>';
  if (status === "failed") h += '<p class="g-note" style="margin:8px 0 0">下载失败：' + esc(it.error || "网络错误") + '，可以重试。</p>';
  h += '<div style="margin-top:10px;display:flex;gap:8px;flex-wrap:wrap">';
  if (status === "downloading") h += '<button class="g-btn ghost small" type="button" data-br-dl-pause="' + esc(it.id) + '">暂停</button>';
  else if (status === "paused" || status === "failed") h += '<button class="g-btn ghost small" type="button" data-br-dl-resume="' + esc(it.id) + '">' + (status === "failed" ? "重试" : "继续") + '</button>';
  if (status === "done") h += '<button class="g-btn ghost small" type="button" data-br-dl-open="' + esc(it.id) + '">打开</button><button class="g-btn ghost small" type="button" data-br-dl-share="' + esc(it.id) + '">分享</button>';
  h += '<button class="g-btn ghost small" type="button" data-br-dl-del="' + esc(it.id) + '">删除</button></div></div>';
  return h;
}
function brDlSaveRec(rec){ var list = brDlList().filter(function(x){ return x.id !== rec.id; }); list.unshift(rec); brSaveDlList(list); }
function brDlUpdate(id, patch){ var list = brDlList(); list.forEach(function(x){ if (x.id === id){ var k; for (k in patch) x[k] = patch[k]; } }); brSaveDlList(list); }
function brDlTick(id){ var st = BR_DL.active[id]; if (!st) return; var bar = $("br-bar-" + id), sz = $("br-size-" + id), sp = $("br-speed-" + id); var pct = st.total > 0 ? Math.min(100, Math.round(st.received * 100 / st.total)) : 0; if (bar) bar.style.width = pct + "%"; if (sz) sz.textContent = fmtSize(st.received) + " / " + fmtSize(st.total) + " · " + pct + "%"; if (sp) sp.textContent = dlFmtSpeed(st.speed || 0); }
function brDownload(url, fileName){ url = String(url || "").trim(); if (!url){ toast("请先输入文件链接"); return Promise.resolve(false); }
  var file = fileName || brFileName(url); var id = "br-" + Date.now().toString(36) + "-" + Math.floor(Math.random() * 1000);
  var rec = { id: id, url: url, file: file, title: file, bytes: 0, downloaded: 0, status: "downloading", at: Date.now() };
  brDlSaveRec(rec); if (BROWSER_STATE.panel === "dl") brRenderPanel("dl"); renderDownloadManager(); renderDlDetail();
  toast("正在下载 " + file + "…");
  var st = { id: id, url: url, file: file, ctrl: null, chunks: [], received: 0, flushedBytes: 0, total: 0, winBytes: 0, winStart: Date.now(), speed: 0, status: "downloading", sigRetried: false };
  try { if (typeof AbortController !== "undefined") st.ctrl = new AbortController(); } catch (e) {}
  BR_DL.active[id] = st;
  var run = function(useSignal){
    var headers = {};
    var doFetch = function(from){ var opts = { headers: {} }; if (from > 0) opts.headers["Range"] = "bytes=" + from + "-"; if (useSignal && st.ctrl) opts.signal = st.ctrl.signal; try { return fetch(url, opts); } catch (e) { if (useSignal) return fetch(url, { headers: opts.headers }); throw e; } };
    return doFetch(0).then(function(r){ if (!r.ok) throw new Error("HTTP " + r.status); var len = 0; try { len = parseInt((r.headers && r.headers.get) ? (r.headers.get("Content-Length") || "0") : "0", 10) || 0; } catch (e) {} if (len > 0) st.total = len; rec.bytes = st.total; brDlUpdate(id, { bytes: st.total });
      if (r.body && r.body.getReader){ var reader = r.body.getReader(); var pump = function(){ return reader.read().then(function(res){ if (st.status !== "downloading") throw new Error("aborted"); if (res.done) return true; if (res.value && res.value.length){ st.chunks.push(res.value); st.received += res.value.length; st.winBytes += res.value.length; var now = Date.now(); if (now - st.winStart >= 500){ st.speed = st.winBytes * 1000 / Math.max(1, now - st.winStart); st.winBytes = 0; st.winStart = now; } brDlTick(id); } return pump(); }); }; return pump(); }
      return r.arrayBuffer().then(function(buf){ var u8 = new Uint8Array(buf); st.chunks.push(u8); st.received += u8.length; brDlTick(id); });
    }).then(function(){ delete BR_DL.active[id]; var all = dlConcatBytes(st.chunks); var fs = capPlugin("Filesystem");
      if (fs && isNative() && fs.writeFile){ var b64 = dlB64FromBytes(all); return fs.writeFile({ path: BROWSER_DIR + "/" + file, data: b64, directory: "DOCUMENTS", recursive: true }).then(function(){ brDlUpdate(id, { status: "done", bytes: all.length, downloaded: all.length, path: BROWSER_DIR + "/" + file }); toast("已下载 " + file + "，可在下载管理-浏览器下载里打开或分享"); }).catch(function(e){ brDlUpdate(id, { status: "failed", error: (e && e.message) || "写入失败（请检查存储权限后重试）" }); toast("下载失败：写入失败，请检查存储权限后重试"); }); }
      /* Web 环境兜底：fetch + Blob 落盘（落盘位置由浏览器决定） */
      try { var blob = new Blob([all], { type: "application/octet-stream" }); var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = file; document.body.appendChild(a); a.click(); setTimeout(function(){ try { URL.revokeObjectURL(a.href); } catch (e2) {} a.remove(); }, 2000); } catch (e) {}
      brDlUpdate(id, { status: "done", bytes: all.length, downloaded: all.length });
      toast("已下载 " + file);
    });
  };
  return run(true).catch(function(e){
    /* 信号不兼容兜底（如 jsdom 的 node fetch 不认 jsdom AbortSignal）：去掉 signal 重试一次；暂停功能在该环境下不可用，真实浏览器不受影响 */
    if (/AbortSignal/i.test(String(e && e.message || "")) && !st.sigRetried){ st.sigRetried = true; st.ctrl = null; st.chunks = []; st.received = 0; BR_DL.active[id] = st; return run(false); }
    throw e;
  }).catch(function(e){ var wasPaused = (st.status === "paused"); delete BR_DL.active[id]; if (wasPaused){ brDlUpdate(id, { status: "paused", downloaded: st.received, bytes: st.total || rec.bytes }); if (BROWSER_STATE.panel === "dl") brRenderPanel("dl"); renderDownloadManager(); renderDlDetail(); return false; } brDlUpdate(id, { status: "failed", error: (e && e.message) || "网络错误", downloaded: st.received }); toast("下载失败：" + ((e && e.message) || "网络错误") + "，可在浏览器下载里重试"); if (BROWSER_STATE.panel === "dl") brRenderPanel("dl"); renderDownloadManager(); renderDlDetail(); return false;
  }).then(function(){ if (BROWSER_STATE.panel === "dl") brRenderPanel("dl"); renderDownloadManager(); renderDlDetail(); return true; });
}
function brDlPause(id){ var st = BR_DL.active[id]; if (!st) return; st.status = "paused"; if (st.ctrl && st.ctrl.abort){ try { st.ctrl.abort(); } catch (e) {} } }
function brDlResume(id){ var list = brDlList(); var rec = null; list.forEach(function(x){ if (x.id === id) rec = x; }); if (!rec || !rec.url){ toast("找不到该下载任务"); return; } brSaveDlList(list.filter(function(x){ return x.id !== id; })); toast("已重新开始下载（服务器不支持断点续传时从头下载）"); brDownload(rec.url, rec.file); }
function brDlDelete(id){ nativeConfirm("删除下载", "确定删除这个浏览器下载文件吗？").then(function(ok){ if (!ok) return; var st = BR_DL.active[id]; if (st){ st.status = "deleted"; if (st.ctrl && st.ctrl.abort){ try { st.ctrl.abort(); } catch (e) {} } } var rec = null; brDlList().forEach(function(x){ if (x.id === id) rec = x; }); var done = function(){ brSaveDlList(brDlList().filter(function(x){ return x.id !== id; })); if (BROWSER_STATE.panel === "dl") brRenderPanel("dl"); renderDownloadManager(); renderDlDetail(); toast("已删除"); }; var fs = capPlugin("Filesystem"); if (fs && isNative() && rec && rec.path) fs.deleteFile({ path: rec.path, directory: "DOCUMENTS" }).catch(function(){}).then(done); else done(); }); }
function brDlOpen(id){ var rec = null; brDlList().forEach(function(x){ if (x.id === id) rec = x; }); if (!rec){ toast("找不到该文件"); return; } var fs = capPlugin("Filesystem"); if (fs && isNative() && rec.path && fs.getUri){ fs.getUri({ path: rec.path, directory: "DOCUMENTS" }).then(function(r){ window.open(r.uri, "_blank"); }).catch(function(){ toast("打开失败，请检查文件是否还在"); }); return; } if (rec.url) window.open(rec.url, "_blank"); else toast("当前环境无法直接打开，请重新下载"); }
function brDlShare(id){ var rec = null; brDlList().forEach(function(x){ if (x.id === id) rec = x; }); if (!rec){ toast("找不到该文件"); return; } var fs = capPlugin("Filesystem"), share = capPlugin("Share"); if (!fs || !share || !isNative() || !rec.path){ toast("当前环境不支持分享（请在 App 内下载后分享）"); return; } fs.getUri({ path: rec.path, directory: "DOCUMENTS" }).then(function(r){ return share.share({ title: rec.file, url: r.uri, dialogTitle: "分享" }); }).catch(function(e){ if (e && /cancel/i.test(String(e.message || ""))) return; toast("分享失败：" + (e && e.message ? e.message : "未知错误")); }); }
function openBrowserView(){ if (typeof switchTab === "function" && currentTab !== "home") switchTab("home"); var hm = $("g-home-main"); if (hm) hm.style.display = "none"; ["g-subject-view", "g-detail-view", "g-formula-view", "g-demo-view"].forEach(function(id){ var v = $(id); if (v) v.classList.remove("active"); }); var v = $("g-browser-view"); if (v) v.classList.add("active"); brRenderEngine(); brWireFrame();
  if (!window.__brInputWired){ window.__brInputWired = true; var addr = $("g-br-addr"); if (addr){ addr.addEventListener("keydown", function(ev){ if (ev.key === "Enter"){ ev.preventDefault(); brGo(addr.value); } }); addr.addEventListener("input", function(){ var c = document.querySelector("[data-br-clear]"); if (c) c.classList.toggle("show", !!addr.value); }); }
    var sk = $("g-br-seek"); if (sk) sk.addEventListener("input", function(){ brVideoCtl("seek", sk.value); });
    var vo = $("g-br-vol"); if (vo) vo.addEventListener("input", function(){ brVideoCtl("volume", vo.value); }); } if (!BROWSER_STATE.currentUrl){ BROWSER_STATE.currentUrl = BROWSER_HOME_URL; } brRenderPanel(BROWSER_STATE.panel || "hist"); window.scrollTo(0, 0); }
function closeBrowserView(){ brPauseAllVideos(); var v = $("g-browser-view"); if (v) v.classList.remove("active"); var hm = $("g-home-main"); if (hm) hm.style.display = ""; if (typeof renderHome === "function") renderHome(); if (typeof renderHomeQuick === "function") renderHomeQuick(); window.scrollTo(0, 0); }
document.addEventListener("visibilitychange", function(){ if (document.hidden) brPauseAllVideos(); }); /* PATCH-V8-2-browser-v1: 页面隐藏即停播 */
document.addEventListener("fullscreenchange", function(){ if (!document.fullscreenElement){ try { if (screen.orientation && screen.orientation.unlock) screen.orientation.unlock(); } catch (e) {} } });
'''
rep('window.__glass = { switchTab:switchTab,', MODULE + '\nwindow.__glass = { switchTab:switchTab,')

# ---------- 13. 导出 ----------
rep('openDemoView:openDemoView, closeDemoView:closeDemoView, demoOpen:',
    'openDemoView:openDemoView, closeDemoView:closeDemoView, browserOpenView:openBrowserView, browserCloseView:closeBrowserView, browserGo:brGo, browserSearchUrl:brSearchUrl, browserSetEngine:brSetEngine, browserDownload:brDownload, browserHist:brHist, browserFav:brFav, browserDlList:brDlList, browserVideoState:brVideoState, BROWSER_STATE:BROWSER_STATE, demoOpen:')

# ---------- 14. 全局点击委托：浏览器按钮（插在 ppBadge 之前，避免落到 Tab/返回分发） ----------
DELEG = r'''    var brNavEl = t.closest ? t.closest("[data-br-nav]") : null; /* PATCH-V8-2-browser-v1: 浏览器导航（局部变量不许叫 brNav，会遮住同名函数） */
    if (brNavEl){ brNav(brNavEl.getAttribute("data-br-nav")); return; }
    var brGoBtn = t.closest ? t.closest("[data-br-go]") : null;
    if (brGoBtn){ var av = $("g-br-addr"); brGo(av ? av.value : ""); return; }
    var brClr = t.closest ? t.closest("[data-br-clear]") : null;
    if (brClr){ var av2 = $("g-br-addr"); if (av2){ av2.value = ""; av2.focus(); } brClr.classList.remove("show"); return; }
    var brEng = t.closest ? t.closest("[data-br-engine]") : null;
    if (brEng){ brSetEngine(brEng.getAttribute("data-br-engine")); return; }
    var brFavT = t.closest ? t.closest("[data-br-fav-toggle]") : null;
    if (brFavT){ brToggleFav(); return; }
    var brExt = t.closest ? t.closest("[data-br-open-external]") : null;
    if (brExt){ brOpenExternal(); return; }
    var brReportBlocked = t.closest ? t.closest("[data-br-report-blocked]") : null; /* PATCH-V8-2-browser-v1: 手动兜底（自动检测不可靠，见模块注释） */
    if (brReportBlocked){ brShowBlocked(true, false); var bb = $("g-br-blocked"); if (bb) bb.scrollIntoView({ block: "start" }); return; }
    var brBlockedClose = t.closest ? t.closest("[data-br-blocked-close]") : null;
    if (brBlockedClose){ brShowBlocked(false); return; }
    var brPanel = t.closest ? t.closest("[data-br-panel]") : null;
    if (brPanel){ brRenderPanel(brPanel.getAttribute("data-br-panel")); return; }
    var brOpen = t.closest ? t.closest("[data-br-open]") : null;
    if (brOpen && !t.closest("[data-br-hist-del]") && !t.closest("[data-br-fav-del]")){ brGo(brOpen.getAttribute("data-br-open")); return; }
    var brHistDel = t.closest ? t.closest("[data-br-hist-del]") : null;
    if (brHistDel){ var hu = brHistDel.getAttribute("data-br-hist-del"); brSaveHist(brHist().filter(function(x){ return x.url !== hu; })); brRenderPanel("hist"); return; }
    var brFavDel = t.closest ? t.closest("[data-br-fav-del]") : null;
    if (brFavDel){ var fu = brFavDel.getAttribute("data-br-fav-del"); brSaveFav(brFav().filter(function(x){ return x.url !== fu; })); brRenderPanel("fav"); return; }
    var brHistClr = t.closest ? t.closest("[data-br-hist-clear]") : null;
    if (brHistClr){ brSaveHist([]); brRenderPanel("hist"); toast("历史已清空"); return; }
    var brGotoDl = t.closest ? t.closest("[data-br-goto-dl]") : null;
    if (brGotoDl){ switchTab("me"); dlOpenDetail("browser", "search"); return; }
    var brDlPaste = t.closest ? t.closest("[data-br-dl-paste]") : null;
    if (brDlPaste){ var u1 = $("g-br-dl-url"); if (u1 && u1.value.trim()){ brDownload(u1.value.trim()); u1.value = ""; } else toast("请先粘贴文件链接"); return; }
    var brDlPaste2 = t.closest ? t.closest("[data-br-dl-paste2]") : null;
    if (brDlPaste2){ var u2 = $("g-br-dl-url2"); if (u2 && u2.value.trim()){ brDownload(u2.value.trim()); u2.value = ""; } else toast("请先粘贴文件链接"); return; }
    var brDlPause = t.closest ? t.closest("[data-br-dl-pause]") : null;
    if (brDlPause){ brDlPause(brDlPause.getAttribute("data-br-dl-pause")); return; }
    var brDlResume = t.closest ? t.closest("[data-br-dl-resume]") : null;
    if (brDlResume){ brDlResume(brDlResume.getAttribute("data-br-dl-resume")); return; }
    var brDlDel = t.closest ? t.closest("[data-br-dl-del]") : null;
    if (brDlDel){ brDlDelete(brDlDel.getAttribute("data-br-dl-del")); return; }
    var brDlOpen = t.closest ? t.closest("[data-br-dl-open]") : null;
    if (brDlOpen){ brDlOpen(brDlOpen.getAttribute("data-br-dl-open")); return; }
    var brDlShare = t.closest ? t.closest("[data-br-dl-share]") : null;
    if (brDlShare){ brDlShare(brDlShare.getAttribute("data-br-dl-share")); return; }
    var brVidToggle = t.closest ? t.closest("[data-br-vid-toggle]") : null;
    if (brVidToggle){ var bar = $("g-br-vidbar"); if (bar && bar.style.display === "none"){ brVideoCtl("toggle-bar"); } else brShowVideoBar(false); return; }
    var brVidPlay = t.closest ? t.closest("[data-br-vid-play]") : null;
    if (brVidPlay){ brVideoCtl("play"); return; }
    var brVidFs = t.closest ? t.closest("[data-br-vid-fs]") : null;
    if (brVidFs){ brVideoCtl("fullscreen"); return; }
    var brVidPip = t.closest ? t.closest("[data-br-vid-pip]") : null;
    if (brVidPip){ brVideoCtl("pip"); return; }
    var brRate = t.closest ? t.closest("[data-br-rate]") : null;
    if (brRate){ brVideoCtl("rate", brRate.getAttribute("data-br-rate")); return; }
'''
rep('    var ppBadge = t.closest ? t.closest("#g-paper-dl-badge") : null;', DELEG + '    var ppBadge = t.closest ? t.closest("#g-paper-dl-badge") : null;')

io.open(P, 'w', encoding='utf-8').write(s)
print('patched ok, lines:', s.count('\n')+1)
