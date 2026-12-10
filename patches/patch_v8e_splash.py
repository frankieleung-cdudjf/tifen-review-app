#!/usr/bin/env python3
"""v8E 启动开屏 + 闪屏修复（并入 patch_v8e.py 的改动之后跑）。
根因（实测定位）：旧版复习系统封面 #screen-cover（蓝渐变整屏）在 legacy 引擎
启动脚本（文档约 3.36MB 处）里被加 .active 显示，而玻璃壳隐藏它的 CSS
（.screen{display:none!important}）在文档约 3.83MB 处才解析，两者之间
WebView 已绘制出蓝色旧页面 → 安卓冷启动闪现蓝屏。
修复（加载时序，不是延时）：
 1. <head> 首屏样式：页面底色与开屏同色 #16386B；旧屏 .screen/#screen-cover
    在首帧就 display:none，直到玻璃壳就绪也不再显示（与玻璃壳最终态一致）。
 2. <body> 首元素 #g-splash 开屏遮罩（与原生开屏同底色），Logo 缩放+淡入
    （弹簧曲线 cubic-bezier(.34,1.56,.64,1)，与 v7 液态玻璃动画一致）；
    只在 initGlass 首页渲染完成后、双 rAF 确认首帧已绘制才淡出（0.45s）。
 3. 故障兜底：8 秒未完成初始化才强制淡出开屏（仅防 JS 异常卡死，正常路径不用它）。
 4. capacitor.config.json 加 backgroundColor #16386B（WebView 底色）。
 5. PWA manifest background_color #FFFFFF → #16386B。
原生侧（另改）：android styles.xml 开屏主题 + 新 splash.png/icon；
iOS LaunchScreen.storyboard 背景色 + 新 Splash.imageset。
"""
import base64, json, re

APP = "/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app"
P = APP + "/www/index.html"
s = open(P, encoding="utf-8").read()

HEAD_CSS = """<style>/* PATCH-V8E-v1 启动闪屏修复：首帧只许是开屏（见 patches/patch_v8e_splash.py 注释） */
html,body{background:#16386B}
.screen{display:none!important}
#screen-cover{display:none!important}
#g-splash{position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;background:linear-gradient(168deg,#1E4A8A 0%,#16386B 46%,#0C2547 100%)}
.g-splash-in{text-align:center;color:#fff;animation:gSplashIn .55s cubic-bezier(.34,1.56,.64,1) both}
.g-splash-mark{width:84px;height:84px;margin:0 auto 18px;border-radius:22px;background:linear-gradient(160deg,#2F6FED,#7C5CFF);display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:800;color:#fff;box-shadow:0 12px 32px rgba(0,0,0,.35)}
.g-splash-name{font-size:30px;font-weight:800;letter-spacing:.5px}
.g-splash-sub{margin-top:8px;font-size:14px;opacity:.75}
#g-splash.g-splash-done{opacity:0;transition:opacity .45s ease;pointer-events:none}
@keyframes gSplashIn{from{opacity:0;transform:scale(.82)}to{opacity:1;transform:scale(1)}}
</style>
"""

SPLASH_DIV = """<div id="g-splash" aria-hidden="true"><div class="g-splash-in"><div class="g-splash-mark">S</div><div class="g-splash-name">StudyBot</div><div class="g-splash-sub">高中理科核心提分复习系统</div></div></div><script>/* PATCH-V8E-v1 开屏故障兜底：仅当 JS 初始化 8 秒未完成时强制淡出，正常路径由 hideSplash 在首页渲染后触发 */
setTimeout(function(){var sp=document.getElementById('g-splash');if(sp&&!sp.classList.contains('g-splash-done')){sp.classList.add('g-splash-done');setTimeout(function(){if(sp.parentNode)sp.parentNode.removeChild(sp);},600);}},8000);</script>"""

def rep(old, new, count=1, name=""):
    global s
    c = s.count(old)
    assert c == count, "FAIL %s: 期望 %d 处，实际 %d 处" % (name, count, c)
    s = s.replace(old, new)

rep('<meta charset="UTF-8">\n', '<meta charset="UTF-8">\n' + HEAD_CSS, name="head-css")
rep('<body>\n\n<!-- 封面 -->', '<body>\n' + SPLASH_DIV + '\n<!-- 封面 -->', name="splash-div")
rep('''function initGlass(){''',
'''/* PATCH-V8E-v1: 开屏遮罩淡出——只在首页渲染完成后触发（非延时） */
function hideSplash(){
  var sp = $("g-splash"); if (!sp) return;
  sp.classList.add("g-splash-done");
  setTimeout(function(){ try { if (sp.parentNode) sp.parentNode.removeChild(sp); } catch (e) {} }, 600);
}
function initGlass(){''', name="hideSplash")
rep('''  tabPillInit(); /* PATCH-ITEM3-v1: 首次定位 pill + 监听 resize/横竖屏 */''',
'''  tabPillInit(); /* PATCH-ITEM3-v1: 首次定位 pill + 监听 resize/横竖屏 */
  /* PATCH-V8E-v1: 首页已渲染完成，双 rAF 确认首帧已绘制后再淡出开屏（总时长约 1.0 秒：Logo 入场 0.55s + 遮罩淡出 0.45s） */
  if (typeof requestAnimationFrame === "function"){
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ hideSplash(); }); });
  } else hideSplash();''', name="initGlass-splash")
open(P, "w", encoding="utf-8").write(s)

# capacitor.config.json: WebView 底色与开屏同色
cfg_path = APP + "/capacitor.config.json"
cfg = json.load(open(cfg_path, encoding="utf-8"))
cfg["backgroundColor"] = "#16386B"
json.dump(cfg, open(cfg_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(cfg_path, "a", encoding="utf-8").write("\n")

# PWA manifest background_color #FFFFFF -> #16386B
s = open(P, encoding="utf-8").read()
m = re.search(r'<link rel="manifest" href="data:application/octet-stream;base64,([^"]+)">', s)
assert m, "manifest link not found"
raw = base64.b64decode(m.group(1)).decode("utf-8")
assert '"background_color":"#FFFFFF"' in raw, "manifest bg not found: %r" % raw[:200]
raw2 = raw.replace('"background_color":"#FFFFFF"', '"background_color":"#16386B"')
enc = base64.b64encode(raw2.encode("utf-8")).decode("ascii")
s = s[:m.start(1)] + enc + s[m.end(1):]
open(P, "w", encoding="utf-8").write(s)
print("splash patch OK")
