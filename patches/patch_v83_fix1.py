import io, re, sys
P = '/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app/www/index.html'
s = io.open(P, encoding='utf-8').read()
orig_len = len(s)
def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, 'anchor count %d != %d for: %s' % (c, n, old[:90])
    s = s.replace(old, new)

def brace_fn(src, name):
    i = src.index('function ' + name)
    j = src.index('{', i)
    depth = 0; k = j
    while True:
        c = src[k]
        if c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0: return src[i:k+1]
        k += 1

# ---- 1. brTabUrlFor desktop: m. -> www. (was stripping m. only) ----
rep('if (h.indexOf("m.") === 0) h = h.slice(2); }',
    'if (h.indexOf("m.") === 0) h = "www." + h.slice(2); } /* PATCH-V8-3-FIX1: 桌面版 m. 必须换 www.，此前只去掉 m. 导致 baidu.com 裸域 */')

# ---- 2. tabPillMove: cache button positions, avoid forced layout per switch ----
old_pill = brace_fn(s, 'tabPillMove')
new_pill = '''var _pillCache = {};
function tabPillMove(name){
  try {
    var pill = $("g-tab-pill");
    if (!pill) return;
    var btn = document.querySelector('#g-tabbar button[data-tab="' + name + '"]');
    if (!btn) return;
    /* PATCH-V8-3-FPS: 位置按 Tab+视口宽缓存，切 Tab 不再每切一次就 getBoundingClientRect 强制整页布局 */
    var key = name + "|" + window.innerWidth;
    var pos = _pillCache[key];
    if (!pos){
      var w = btn.offsetWidth;
      if (!w) return;
      var tabs = pill.parentNode;
      var left = 0;
      if (tabs && tabs.getBoundingClientRect) {
        left = btn.getBoundingClientRect().left - tabs.getBoundingClientRect().left;
      } else {
        left = btn.offsetLeft;
      }
      pos = { w: w, left: left }; _pillCache[key] = pos;
    }
    pill.style.width = pos.w + "px";
    pill.style.transform = "translateX(" + pos.left + "px)";
  } catch (e) {}
}
window.addEventListener("resize", function(){ _pillCache = {}; }); /* PATCH-V8-3-FPS: 视口变则失效 */'''
assert s.count(old_pill) == 1
s = s.replace(old_pill, new_pill)

# ---- 3. demoDrawMath: offscreen static-layer cache ----
old = brace_fn(s, 'demoDrawMath')
# preamble: up to end of the !ctx early-return line
m = re.search(r'  if \(!ctx\)\{.*?\n', old, re.S)
assert m, 'math ctx-check not found'
pre_end = m.end()
pre = old[:pre_end]
rest = old[pre_end:]
# static segment: clearRect line .. feat.innerHTML line (inclusive)
si = rest.index('  ctx.clearRect(0, 0, W, H);')
ei = rest.index('  if (feat) feat.innerHTML = demoMathFeaturesHTML(m, cur, zeros, extrema, aux);')
ei = rest.index('\n', ei) + 1
static = rest[si:ei]
dynamic = rest[ei:]
assert dynamic.strip().startswith('if (DEMO_STATE.anim'), 'math dynamic start: ' + dynamic[:80]
# pull declarations out of static
decls = []
for dl in ('  var x0 = -10, x1 = 10, y0 = -7, y1 = 7;\n',
           '  function px(x){ return (x - x0) / (x1 - x0) * W; }\n',
           '  function py(y){ return H - (y - y0) / (y1 - y0) * H; }\n',
           '  var m = (cur.meta || demoMathModel(cur.id));\n'):
    assert dl in static, 'math decl missing: ' + dl[:50]
    static = static.replace(dl, '')
    decls.append(dl)
static_o = static.replace('ctx.', 'octx.')
new_math = (pre + ''.join(decls)
  + '  /* PATCH-V8-3-FPS: 静态层（网格/曲线/特征点/特征文案）离屏缓存；动画帧只贴图+画动点，不再每帧重算 600 点+二分零点+重写 innerHTML */\n'
  + '  var key = (cur.id || "") + "|" + (parsed.src || "") + "|" + W + "x" + H;\n'
  + '  var cache = DEMO_STATE.mathCache || (DEMO_STATE.mathCache = {});\n'
  + '  if (cache.key === key && cache.off){\n'
  + '    ctx.clearRect(0, 0, W, H);\n'
  + '    ctx.drawImage(cache.off, 0, 0);\n'
  + '  } else {\n'
  + '    var off = document.createElement("canvas"); off.width = W; off.height = H;\n'
  + '    var octx = off.getContext("2d");\n'
  + '    if (!octx){ octx = ctx; }\n'
  + static_o
  + '    if (octx !== ctx){ cache.key = key; cache.off = off; ctx.clearRect(0, 0, W, H); ctx.drawImage(off, 0, 0); }\n'
  + '  }\n'
  + dynamic)
assert s.count(old) == 1
s = s.replace(old, new_math)

# ---- 4. demoDrawConic: offscreen static-layer cache ----
old = brace_fn(s, 'demoDrawConic')
ctxline = '  var ctx = g.ctx, W = g.W, H = g.H, cx = W / 2, cy = H / 2, S = 34;\n'
assert ctxline in old
pre = old[:old.index(ctxline) + len(ctxline)]
rest = old[old.index(ctxline) + len(ctxline):]
si = rest.index('  demoAxes(ctx, W, H, cx, cy);')
ei = rest.index('  var f = $("g-demo-features"); if (f) f.innerHTML =')
ei = rest.index('\n', ei) + 1
static = rest[si:ei]
dynamic = rest[ei:]
assert dynamic.strip().startswith('if (DEMO_STATE.anim'), 'conic dynamic start: ' + dynamic[:80]
decls = []
for dl in ('  var feat = "";\n',
           '  var type = (meta.data || {}).type || "ellipse";\n',
           '  function px(x){ return cx + x * S; }\n',
           '  function py(y){ return cy - y * S; }\n'):
    assert dl in static, 'conic decl missing: ' + dl[:50]
    static = static.replace(dl, '')
    decls.append(dl)
static_o = re.sub(r'\bctx\b', 'octx', static)
new_conic = (pre + ''.join(decls)
  + '  /* PATCH-V8-3-FPS: 静态层（坐标轴/曲线/特征点/特征文案）离屏缓存；动画帧只贴图+画动点 */\n'
  + '  var key = (cur.id || "") + "|" + JSON.stringify(P) + "|" + W + "x" + H;\n'
  + '  var cache = DEMO_STATE.conicCache || (DEMO_STATE.conicCache = {});\n'
  + '  if (cache.key === key && cache.off){\n'
  + '    ctx.drawImage(cache.off, 0, 0);\n'
  + '  } else {\n'
  + '    var off = document.createElement("canvas"); off.width = W; off.height = H;\n'
  + '    var octx = off.getContext("2d");\n'
  + '    if (!octx){ octx = ctx; }\n'
  + static_o
  + '    if (octx !== ctx){ cache.key = key; cache.off = off; ctx.drawImage(off, 0, 0); }\n'
  + '  }\n'
  + dynamic)
assert s.count(old) == 1
s = s.replace(old, new_conic)

io.open(P, 'w', encoding='utf-8').write(s)
print('patched: %d -> %d bytes' % (orig_len, len(s)))
