/* StudyBot v8.2 Playwright 全量断言（iPhone 17 Pro Max 402x874）。
 * 用法: node patches/v8-2-playwright.js ; 退出码 0=全部通过。截图见 patches/v8-2-shots/ */
const { chromium } = require('/home/hatch/workspace/.playwright-test/node_modules/playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');
const APP = '/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app';
const WWW = APP + '/www';
const SHOTS = APP + '/patches/v8-2-shots';
fs.mkdirSync(SHOTS, { recursive: true });
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml' };
const srv = http.createServer((req, res) => {
  const p = path.join(WWW, decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, '') || 'index.html');
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end('nf'); } else { res.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); res.end(d); } });
});
const sleep = ms => new Promise(r => setTimeout(r, ms));
let pass = 0, fail = 0; const fails = [];
function check(name, cond, detail) {
  if (cond) { pass++; console.log('PASS', name, detail || ''); }
  else { fail++; fails.push(name); console.log('FAIL', name, detail || ''); }
}
(async () => {
  await new Promise(r => srv.listen(8332, '127.0.0.1', r));
  const errors = [];
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await browser.newContext({ viewport: { width: 402, height: 874 }, deviceScaleFactor: 2, locale: 'zh-CN' });
  const pg = await ctx.newPage();
  pg.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
  pg.on('pageerror', e => errors.push('pageerror: ' + e.message));
  await pg.goto('http://127.0.0.1:8332/index.html', { waitUntil: 'load' });
  await sleep(4500);
  check('应用初始化', await pg.evaluate("!!window.__glass"), '');
  check('结构化索引 4 套', await pg.evaluate("window.__glass.STRUCT.index && window.__glass.STRUCT.index.papers.length===4"), await pg.evaluate("String(window.__glass.STRUCT.index && window.__glass.STRUCT.index.papers.length)"));
  check('本地题库已加载', await pg.evaluate("window.__glass.EX.questions.length>=197"), await pg.evaluate("String(window.__glass.EX.questions.length)"));
  check('结构化真题已入匹配池', await pg.evaluate("window.__glass.EX.questions.filter(q=>q.packId==='papers-structured').length>=70"), await pg.evaluate("String(window.__glass.EX.questions.filter(q=>q.packId==='papers-structured').length)"));

  // ============ 第1条：扩展模型 ============
  await pg.evaluate("window.__glass.openDemoView()");
  await sleep(3000);
  check('图形演示共 172 个模型', await pg.evaluate("window.__glass.demoAllModels().length===172"), await pg.evaluate("String(window.__glass.demoAllModels().length)"));
  check('扩展包 100 个模型已索引（随包副本离线加载）', await pg.evaluate("Object.keys(window.__glass.DEMO_PACK_MODELS).reduce((a,k)=>a+window.__glass.DEMO_PACK_MODELS[k].length,0)===100"), await pg.evaluate("JSON.stringify(Object.keys(window.__glass.DEMO_PACK_MODELS).map(k=>k+':'+window.__glass.DEMO_PACK_MODELS[k].length))"));
  // 每科下载 1 个扩展包（点 UI 下载按钮），再点开
  const samples = [
    ['demo-math', 'math', 'func', 'math-func-log-shift', '对数函数平移'],
    ['demo-physics', 'physics', 'phys', 'phys-newton2', '牛顿第二定律'],
    ['demo-chem', 'chem', 'mol', 'chem-co', '一氧化碳分子'],
    ['demo-bio', 'bio', 'diagram', 'bio-dna', 'DNA 双螺旋结构'],
    ['demo-geo', 'geo', 'diagram', 'geo-atmos-circulation', '大气环流三圈环流'],
  ];
  for (const [pack, subj, kind, mid, name] of samples) {
    // 图形演示默认只显示数学学科：先切到对应学科 chip 再操作该科模型
    await pg.click(`[data-demo-subject="${subj}"]`);
    await sleep(800);
    const btn = pg.locator(`[data-demo-pack-dl="${pack}"]`).first();
    if (await btn.count()) { await btn.click({ timeout: 5000 }).catch(() => {}); }
    await sleep(2500);
    check(`扩展包 ${pack} 下载成功`, await pg.evaluate(p => window.__glass.demoPackDownloaded(p), pack), '');
    // UI 点开（已下载行应为 打开 按钮）
    const openBtn = pg.locator(`[data-demo-open="${kind}:${mid}"]`).first();
    check(`扩展模型 ${name} 有“打开”入口`, (await openBtn.count()) > 0, '');
    if (await openBtn.count()) await openBtn.click({ timeout: 5000 });
    await sleep(1200);
    const cur = await pg.evaluate("window.__glass.DEMO_STATE.current && window.__glass.DEMO_STATE.current.id");
    const det = await pg.evaluate("document.getElementById('g-demo-detail').innerText");
    check(`扩展模型 ${name} 点开进详情`, cur === mid && det.includes(name), `current=${cur} detailLen=${det.length}`);
    check(`扩展模型 ${name} 详情有画布/内容`, await pg.evaluate("!!document.querySelector('#g-demo-detail canvas, #g-demo-detail svg, #g-demo-diagram svg')"), '');
    await pg.screenshot({ path: `${SHOTS}/item1-${kind}-${mid}.png` });
    const back = pg.locator('[data-demo-back]').first();
    if (await back.count()) await back.click({ timeout: 5000 });
    await sleep(600);
    check(`扩展模型 ${name} 可返回目录`, await pg.evaluate("document.getElementById('g-demo-detail').innerText.length===0"), '');
  }
  // 未下载点开提示下载：删掉数学包，点整行（先切回数学学科，否则列表按学科过滤看不到数学行）
  await pg.click('[data-demo-subject="math"]');
  await sleep(600);
  await pg.evaluate("window.__glass.demoPackDelete('demo-math')");
  await sleep(800);
  check('删除扩展包后标记为未下载', await pg.evaluate("!window.__glass.demoPackDownloaded('demo-math')"), '');
  const row = pg.locator('[data-demo-pack-dl="demo-math"]').first();
  await row.click({ timeout: 5000 }).catch(() => {});
  await sleep(2500);
  check('未下载行点整行触发下载（不再没反应）', await pg.evaluate("window.__glass.demoPackDownloaded('demo-math')"), '');
  // 全量 172 个模型可点性断言（先确保 5 个包都已下载）
  for (const p of ['demo-math', 'demo-physics', 'demo-chem', 'demo-bio', 'demo-geo']) {
    await pg.evaluate(pp => window.__glass.demoPackDownload(pp), p);
    await sleep(1200);
  }
  const allOk = await pg.evaluate(async () => {
    const bad = [];
    const list = window.__glass.demoAllModels();
    for (const m of list) {
      window.__glass.demoOpen(m.kind, m.id);
      await new Promise(r => setTimeout(r, 30));
      const cur = window.__glass.DEMO_STATE.current;
      const det = document.getElementById('g-demo-detail');
      const txt = det ? det.innerText : '';
      if (!cur || cur.id !== m.id || !txt || txt.length < 10) bad.push(m.kind + ':' + m.id + ' cur=' + (cur && cur.id) + ' len=' + txt.length);
    }
    return { total: list.length, bad };
  });
  check('全量 172 个模型逐个点开进详情', allOk.bad.length === 0, `total=${allOk.total} bad=${JSON.stringify(allOk.bad.slice(0, 5))}`);
  await pg.evaluate("window.__glass.closeDemoView()");
  await sleep(500);

  // ============ 第3条：下载管理分两个子菜单 ============
  // 预置一笔题库下载 + 一笔真题下载（localStorage 登记，与真实下载同一登记）
  await pg.evaluate(() => {
    localStorage.setItem('tifen-packs-v1', JSON.stringify([{ id: 'demo-math', title: '数学扩展包', subject: 'math', count: 29, bytes: 17564 }]));
    localStorage.setItem('tifen-papers-v1', JSON.stringify([{ id: '2025-II-math-paper', title: '2025年新高考II卷数学', subject: '数学', bytes: 974635 }]));
  });
  await pg.reload({ waitUntil: 'load' });
  await sleep(4000);
  await pg.evaluate("window.__glass.switchTab('me')");
  await sleep(800);
  await pg.click('#g-settings-btn');
  await sleep(800);
  await pg.evaluate("window.__glass.dlOpenDetail(null,'settings')");
  await sleep(1000);
  const hubText = await pg.evaluate("document.getElementById('g-dl-detail').innerText");
  check('下载管理先见两个入口', hubText.includes('题库下载') && hubText.includes('真题试卷下载'), hubText.slice(0, 120));
  check('入口 hub 显示分项计数', hubText.includes('已下载 1 项') && hubText.includes('已下载 1 份'), '');
  await pg.screenshot({ path: `${SHOTS}/item3-dl-hub.png` });
  await pg.click('[data-dl-tab="packs"]');
  await sleep(800);
  let packsText = await pg.evaluate("document.getElementById('g-dl-detail').innerText");
  check('题库下载子菜单含题库项', packsText.includes('数学扩展包'), '');
  check('题库下载子菜单不串真题', !packsText.includes('2025年新高考II卷数学'), '');
  check('题库子菜单有独立清空', await pg.evaluate("!!document.querySelector('[data-dl-clear-tab=\"packs\"]')"), '');
  await pg.screenshot({ path: `${SHOTS}/item3-dl-packs.png` });
  await pg.click('[data-dl-hub]');
  await sleep(600);
  await pg.click('[data-dl-tab="papers"]');
  await sleep(800);
  let papersText = await pg.evaluate("document.getElementById('g-dl-detail').innerText");
  check('真题子菜单含真题项', papersText.includes('2025年新高考II卷数学'), '');
  check('真题子菜单不串题库', !papersText.includes('数学扩展包'), '');
  check('真题子菜单有在线预览按钮', await pg.evaluate("!!document.querySelector('[data-paper-preview=\"2025-II-math-paper\"]')"), '');
  check('真题子菜单有导出分享按钮', await pg.evaluate("!!document.querySelector('[data-paper-share=\"2025-II-math-paper\"]')"), '');
  check('真题子菜单有独立清空', await pg.evaluate("!!document.querySelector('[data-dl-clear-tab=\"papers\"]')"), '');
  await pg.screenshot({ path: `${SHOTS}/item3-dl-papers.png` });
  // 搜索页角标直达 hub
  await pg.evaluate("window.__glass.switchTab('search')");
  await sleep(1000);
  await pg.click('#g-paper-dl-badge');
  await sleep(800);
  check('搜索页下载按钮直达两个入口', await pg.evaluate("document.getElementById('g-dl-detail').innerText.includes('题库下载') && document.getElementById('g-dl-view').classList.contains('active')"), '');
  check('搜索页直达下载页时“我的”主页隐藏', await pg.evaluate("document.getElementById('g-me-main').style.display==='none'"), '');

  // ============ 第4条：“我的”与设置绝不共屏 ============
  await pg.evaluate("window.__glass.switchTab('me')");
  await sleep(1000);
  check('切回“我的”Tab 回到主页面', await pg.evaluate("document.getElementById('g-me-main').style.display==='' && !document.getElementById('g-settings-view').classList.contains('active')"), '');
  // 从顶滑到底逐屏截图，无设置泄漏
  let leak = false;
  for (let i = 0; i < 5; i++) {
    await pg.evaluate(y => window.scrollTo(0, y), i * 600);
    await sleep(400);
    const vis = await pg.evaluate("(()=>{const r=document.getElementById('g-settings-view').getBoundingClientRect(); const d=document.getElementById('g-dl-view').getBoundingClientRect(); const s=document.getElementById('g-synth-view').getBoundingClientRect(); return (r.width>0&&r.height>0)||(d.width>0&&d.height>0)||(s.width>0&&s.height>0);})()");
    if (vis) leak = true;
    await pg.screenshot({ path: `${SHOTS}/item4-me-scroll-${i}.png` });
  }
  check('“我的”页从顶滑到底无设置/下载/合成页泄漏', !leak, '');
  for (let i = 0; i < 3; i++) {
    await pg.evaluate("window.scrollTo(0,0)");
    await pg.click('#g-settings-btn');
    await sleep(600);
    const ok1 = await pg.evaluate("document.getElementById('g-me-main').style.display==='none' && document.getElementById('g-settings-view').classList.contains('active')");
    await pg.click('[data-gback="me"]');
    await sleep(600);
    const ok2 = await pg.evaluate("document.getElementById('g-me-main').style.display==='' && !document.getElementById('g-settings-view').classList.contains('active')");
    check(`进设置/返回我的第 ${i + 1} 次正常`, ok1 && ok2, `in=${ok1} back=${ok2}`);
  }
  await pg.screenshot({ path: `${SHOTS}/item4-me.png` });

  // ============ 第5条：考点匹配 ============
  await pg.evaluate("window.__glass.switchTab('search')");
  await sleep(1000);
  const queries = ['异面直线夹角', '异面直线', '异面', '弦长', '椭圆动点', '椭圆动', '空间向量', '正弦函数', '动点'];
  const qres = {};
  for (const q of queries) {
    await pg.fill('#g-match-input', q);
    await pg.click('[data-match-go]');
    await sleep(3000);
    const n = await pg.evaluate("window.__glass.MATCH.results.length");
    const st = await pg.evaluate("({strict: window.__glass.MATCH.strictCount, widened: window.__glass.MATCH.widened, fallback: window.__glass.MATCH.fallback})");
    qres[q] = { n, ...st };
    check(`考点匹配「${q}」出结果`, n > 0, JSON.stringify(qres[q]));
  }
  await pg.screenshot({ path: `${SHOTS}/item5-match.png` });
  check('匹配结果显示相关度', await pg.evaluate("document.getElementById('g-match-results').innerText.includes('相关度')"), '');
  check('匹配结果命中词高亮', await pg.evaluate("!!document.querySelector('#g-match-results mark')"), '');
  // 20 个随机考点关键词
  const kw20 = ['等差数列', '等比数列', '抛物线', '双曲线', '导数', '复数', '集合', '立体几何', '牛顿第二定律', '动量守恒', '电场强度', '磁场', '光合作用', '有氧呼吸', '基因', '大气环流', '水循环', '三角函数', '概率', '直线与平面'];
  let strictZero = 0, finalZero = 0; const zeroWords = [];
  for (const q of kw20) {
    await pg.fill('#g-match-input', q);
    await pg.click('[data-match-go]');
    await sleep(2500);
    const r = await pg.evaluate("({strict: window.__glass.MATCH.strictCount, n: window.__glass.MATCH.results.length})");
    console.log(`KW20 ${q}: strict=${r.strict} final=${r.n}`);
    if (r.strict === 0) strictZero++;
    if (r.n === 0) { finalZero++; zeroWords.push(q); }
  }
  console.log(`20词抽查：严格 0 命中 ${strictZero}/20，最终 0 命中 ${finalZero}/20（${JSON.stringify(zeroWords)}）`);
  // 最终 0 命中的词必须有兜底推荐+放宽按钮（本地池只有物理/数学 197 道，生物/地理无题是池覆盖问题，非匹配算法问题）
  let fbOk = true;
  for (const q of zeroWords) {
    await pg.fill('#g-match-input', q);
    await pg.click('[data-match-go]');
    await sleep(2500);
    const t = await pg.evaluate("document.getElementById('g-match-results').innerText");
    if (!t.includes('试试这些关键词') || !(await pg.evaluate("!!document.querySelector('[data-match-widen]')"))) fbOk = false;
  }
  check('20 词抽查：最终 0 命中词均有兜底推荐+放宽按钮', fbOk, `finalZero=${finalZero} words=${JSON.stringify(zeroWords)}`);
  // 0 命中兜底（无意义词）
  await pg.fill('#g-match-input', '锟斤拷烫烫烫');
  await pg.click('[data-match-go]');
  await sleep(3000);
  const fbText = await pg.evaluate("document.getElementById('g-match-results').innerText");
  check('0 命中给推荐关键词', fbText.includes('试试这些关键词'), fbText.slice(0, 100));
  check('0 命中给放宽按钮', await pg.evaluate("!!document.querySelector('[data-match-widen]')"), '');
  await pg.screenshot({ path: `${SHOTS}/item5-fallback.png` });

  // ============ 第6条：UI 走查 ============
  // 禁双击/捏合缩放未退化
  const dbl = await pg.evaluate("(()=>{let prevented=false; const h=e=>{prevented=e.defaultPrevented;}; document.addEventListener('dblclick', h); document.dispatchEvent(new MouseEvent('dblclick',{bubbles:true,cancelable:true})); document.removeEventListener('dblclick', h); return prevented;})()");
  check('全 App 禁双击缩放未退化', dbl === true, '');
  // 逐页截图 + 按钮热区 + 列表行截断
  const pages = [
    ['home', "window.__glass.switchTab('home')", 'item6-home.png'],
    ['ex', "window.__glass.switchTab('ex')", 'item6-ex.png'],
    ['books', "window.__glass.switchTab('books')", 'item6-books.png'],
    ['search', "window.__glass.switchTab('search')", 'item6-search.png'],
    ['me', "window.__glass.switchTab('me')", 'item6-me.png'],
  ];
  for (const [nm, fn, shot] of pages) {
    await pg.evaluate(fn); await sleep(1200);
    await pg.screenshot({ path: `${SHOTS}/${shot}` });
  }
  await pg.evaluate("window.__glass.openFormulaView()"); await sleep(1200);
  await pg.screenshot({ path: `${SHOTS}/item6-formula.png` });
  await pg.evaluate("window.__glass.closeFormulaView()");
  await pg.evaluate("window.__glass.openDemoView()"); await sleep(1500);
  await pg.screenshot({ path: `${SHOTS}/item6-demo.png` });
  await pg.evaluate("window.__glass.closeDemoView()");
  const hot = await pg.evaluate("(()=>{const bad=[]; document.querySelectorAll('#glass-app .g-btn, #glass-app .g-back, #glass-app .g-chip').forEach(el=>{const r=el.getBoundingClientRect(); if(r.width>0&&r.height>0&&r.height<44) bad.push((el.className||'')+' h='+Math.round(r.height));}); return bad.slice(0,5);})()");
  check('可见按钮热区≥44pt（抽查）', hot.length === 0, JSON.stringify(hot));
  const trunc = await pg.evaluate("(()=>{const bad=[]; document.querySelectorAll('#glass-app .g-row .g-t>b, #glass-app .g-row .g-t>span').forEach(el=>{const cs=getComputedStyle(el); if(cs.textOverflow!=='ellipsis'||cs.overflow!=='hidden'||cs.whiteSpace!=='nowrap') bad.push(el.textContent.slice(0,20));}); return bad.slice(0,5);})()");
  check('列表行标题/副文单行截断样式已应用（抽查）', trunc.length === 0, JSON.stringify(trunc));
  const beyond = await pg.evaluate("(()=>{const bad=[]; document.querySelectorAll('#glass-app .g-card, #glass-app .g-row').forEach(el=>{const r=el.getBoundingClientRect(); if(r.width>0 && (r.right>403 || r.left<-1)) bad.push((el.className||'')+' right='+Math.round(r.right));}); return bad.slice(0,5);})()");
  check('卡片/列表行不超出视口宽度（抽查）', beyond.length === 0, JSON.stringify(beyond));
  const pad = await pg.evaluate("getComputedStyle(document.querySelector('#glass-app .g-page.active')||document.querySelector('.g-page')).paddingBottom");
  check('内容底垫 94px+安全区未退化', parseFloat(pad) >= 94, `paddingBottom=${pad}`);

  const jsErrs = errors.filter(e => !e.includes('ERR_TUNNEL') && !e.includes('404'));
  check('无新增页面错误（排除外部资源 404/隧道失败）', jsErrs.length === 0, JSON.stringify(jsErrs.slice(0, 5)));
  console.log(`\n==== v8.2 Playwright: ${pass} 通过, ${fail} 失败 ====`);
  if (fails.length) console.log('失败项:', fails.join(' | '));
  console.log('MATCH 逐词结果:', JSON.stringify(qres));
  await browser.close(); srv.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error('SCRIPT ERROR', e); srv.close(); process.exit(2); });
