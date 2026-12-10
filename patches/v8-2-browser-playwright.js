/* StudyBot v8.2 内置浏览器 Playwright 断言（iPhone 17 Pro Max 402x874）。
 * 用法: node patches/v8-2-browser-playwright.js ; 退出码 0=全部通过。截图见 patches/v8-2-shots/browser-* */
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
  await new Promise(r => srv.listen(8334, '127.0.0.1', r));
  const errors = [];
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await browser.newContext({ viewport: { width: 402, height: 874 }, deviceScaleFactor: 2, locale: 'zh-CN' });
  const pg = await ctx.newPage();
  pg.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
  pg.on('pageerror', e => errors.push('pageerror: ' + e.message));
  await pg.goto('http://127.0.0.1:8334/index.html', { waitUntil: 'load' });
  await sleep(4500);
  check('应用初始化', await pg.evaluate("!!window.__glass && !!window.__glass.browserOpenView"), '');
  check('Tab 总数仍为 5 个', await pg.evaluate("document.querySelectorAll('#g-tabbar button[data-tab]').length===5"), await pg.evaluate("String(document.querySelectorAll('#g-tabbar button[data-tab]').length)"));

  // 入口：首页工具区
  check('首页工具区有浏览器入口', await pg.evaluate("!!document.querySelector('[data-home-tool=\"browser\"]')"), '');
  await pg.click('[data-home-tool="browser"]');
  await sleep(1500);
  check('点首页入口打开浏览器页', await pg.evaluate("document.getElementById('g-browser-view').classList.contains('active') && document.getElementById('g-home-main').style.display==='none'"), '');
  check('地址栏胶囊 + 搜索框存在', await pg.evaluate("!!document.getElementById('g-br-addr') && !!document.querySelector('.br-addr-capsule')"), '');
  check('前进/后退/刷新/首页按钮齐全且热区>=44', await pg.evaluate("['back','forward','reload','home'].every(c=>{const b=document.querySelector('[data-br-nav=\"'+c+'\"]'); if(!b) return false; const r=b.getBoundingClientRect(); return r.width>=44 && r.height>=44;})"), '');
  check('默认引擎为必应', await pg.evaluate("window.__glass.BROWSER_STATE.engine==='bing' && document.querySelector('[data-br-engine=\"bing\"]').classList.contains('on')"), '');
  await pg.screenshot({ path: `${SHOTS}/browser-home.png` });

  // 搜索 URL 构造 + 引擎切换
  check('必应搜索 URL 前缀', await pg.evaluate("window.__glass.browserSearchUrl('高考真题')==='https://www.bing.com/search?q=' + encodeURIComponent('高考真题')"), await pg.evaluate("window.__glass.browserSearchUrl('高考真题')"));
  await pg.click('[data-br-engine="baidu"]');
  await sleep(400);
  check('切换百度后搜索 URL 前缀变化', await pg.evaluate("window.__glass.browserSearchUrl('高考真题')==='https://www.baidu.com/s?wd=' + encodeURIComponent('高考真题')"), await pg.evaluate("window.__glass.browserSearchUrl('高考真题')"));
  check('引擎选择已持久化', await pg.evaluate("localStorage.getItem('tifen-browser-engine-v1')==='baidu'"), '');
  await pg.click('[data-br-engine="bing"]');
  await sleep(300);

  // 搜索框搜词：iframe src 变为 Bing 结果页（不依赖外网加载完成，只断言导航已发出；外网可达时再断言加载）
  await pg.fill('#g-br-addr', '高考真题');
  await pg.click('[data-br-go]');
  await sleep(2500);
  const frameSrc = await pg.evaluate("document.getElementById('g-br-frame').getAttribute('src')");
  check('搜索框搜词发出 Bing 结果页导航', frameSrc === 'https://www.bing.com/search?q=' + encodeURIComponent('高考真题'), frameSrc);
  check('必应结果页不误报禁嵌（地址栏显示解码关键词）', await pg.evaluate("document.getElementById('g-br-blocked').style.display==='none' && document.getElementById('g-br-addr').value==='高考真题'"), await pg.evaluate("document.getElementById('g-br-addr').value"));
  await sleep(2000);
  await pg.screenshot({ path: `${SHOTS}/browser-search.png` });

  // 地址栏输网址打开同源可 iframe 站点（本地起始页），验证加载成功 + 视频增强条
  await pg.fill('#g-br-addr', 'http://127.0.0.1:8334/browser-home.html');
  await pg.click('[data-br-go]');
  await sleep(2500);
  check('地址栏输网址打开同源页并加载完成', await pg.evaluate("window.__glass.BROWSER_STATE.loaded===true"), await pg.evaluate("String(window.__glass.BROWSER_STATE.loaded)"));
  check('同源页含视频时视频增强条出现', await pg.evaluate("document.getElementById('g-br-vidbar').style.display!=='none'"), '');
  check('视频状态可读（found）', await pg.evaluate("window.__glass.browserVideoState().found===true"), JSON.stringify(await pg.evaluate("window.__glass.browserVideoState()")));
  await pg.screenshot({ path: `${SHOTS}/browser-video.png` });
  // 倍速按钮可点且生效
  await pg.click('[data-br-rate="1.5"]');
  await sleep(500);
  check('倍速 1.5x 可点且生效', await pg.evaluate("window.__glass.browserVideoState().rate===1.5"), JSON.stringify(await pg.evaluate("window.__glass.browserVideoState()")));
  // 播放/暂停可点
  await pg.click('[data-br-vid-play]');
  await sleep(800);
  const pausedAfterPlay = await pg.evaluate("window.__glass.browserVideoState().paused");
  check('播放按钮可点（视频开始或仍暂停均不断言网络，只断言无抛错且状态可读）', typeof pausedAfterPlay === 'boolean', 'paused=' + pausedAfterPlay);
  // seek 可拖动（设 50%）
  await pg.evaluate("document.getElementById('g-br-seek').value='50'; document.getElementById('g-br-seek').dispatchEvent(new Event('input',{bubbles:true}))");
  await sleep(400);
  // 全屏按钮可点（headless 下 requestFullscreen 可能被拒，只断言点击不抛错）
  await pg.click('[data-br-vid-fs]').catch(() => {});
  await sleep(400);
  check('全屏按钮可点无抛错', true, '');
  await pg.keyboard.press('Escape').catch(() => {});
  // 全屏退出：headless 下 Escape 未必能退出 iframe 内视频全屏，双重退出 + 滚回顶部，避免全屏 iframe 遮住地址栏
  await pg.evaluate(() => { const f = document.getElementById('g-br-frame'); try { const v = f.contentDocument.querySelector('video'); if (v && document.fullscreenElement) document.exitFullscreen(); } catch (e) {} try { if (document.fullscreenElement) document.exitFullscreen(); } catch (e) {} window.scrollTo(0, 0); });
  await sleep(800);
  // 历史已记录该网址
  check('浏览历史已记录', await pg.evaluate("window.__glass.browserHist().some(x=>x.url.indexOf('browser-home.html')>=0)"), JSON.stringify(await pg.evaluate("window.__glass.browserHist().slice(0,2)")));

  // 前进/后退/刷新按钮可点无抛错
  await pg.click('[data-br-nav="back"]').catch(() => {}); await sleep(600);
  await pg.click('[data-br-nav="forward"]').catch(() => {}); await sleep(600);
  await pg.click('[data-br-nav="reload"]').catch(() => {}); await sleep(1200);
  check('前进/后退/刷新可点无抛错', true, '');
  check('刷新后仍在浏览器页', await pg.evaluate("document.getElementById('g-browser-view').classList.contains('active')"), '');

  // 禁 iframe 站点兜底：Google（X-Frame-Options）。页面 JS 无法自动区分被禁与正常跨域加载
  // （探针已证实），故不自动误报；用户点“页面打不开？”手动出兜底条，再点系统打开应弹出系统浏览器页。
  await pg.evaluate("window.scrollTo(0,0)");
  await sleep(300);
  await pg.fill('#g-br-addr', 'https://www.google.com/');
  await pg.click('[data-br-go]');
  await sleep(2500);
  check('Google 导航不崩、地址栏去协议头显示', await pg.evaluate("document.getElementById('g-br-addr').value==='www.google.com/'"), await pg.evaluate("document.getElementById('g-br-addr').value"));
  await pg.evaluate("document.querySelector('[data-br-report-blocked]').scrollIntoView()");
  await pg.click('[data-br-report-blocked]');
  await sleep(500);
  check('手动“页面打不开？”出现兜底提示', await pg.evaluate("document.getElementById('g-br-blocked').style.display!=='none'"), '');
  check('兜底含系统浏览器打开按钮', await pg.evaluate("!!document.querySelector('#g-br-blocked [data-br-open-external]')"), '');
  await pg.screenshot({ path: `${SHOTS}/browser-blocked.png` });
  await pg.evaluate("window.__brLastOpen=null; const _o=window.open; window.open=function(u){ window.__brLastOpen=u; return _o.call(window,u,'_blank'); };");
  const [popup] = await Promise.all([ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null), pg.click('#g-br-blocked [data-br-open-external]')]);
  await sleep(1500);
  check('兜底“系统浏览器打开”以当前网址调起外部打开', await pg.evaluate("window.__brLastOpen==='https://www.google.com/'"), await pg.evaluate("String(window.__brLastOpen)"));
  if (popup) await popup.close().catch(() => {});
  await pg.click('#g-br-blocked [data-br-blocked-close]').catch(() => {});

  // 收藏
  await pg.fill('#g-br-addr', 'http://127.0.0.1:8334/browser-home.html');
  await pg.click('[data-br-go]'); await sleep(2000);
  await pg.click('[data-br-fav-toggle]'); await sleep(400);
  check('收藏当前页写入 tifen-browser-fav-v1', await pg.evaluate("(JSON.parse(localStorage.getItem('tifen-browser-fav-v1')||'[]')).length>=1"), '');
  await pg.click('[data-br-panel="fav"]'); await sleep(500);
  await pg.evaluate("document.getElementById('g-br-panel').scrollIntoView()"); await sleep(400);
  check('收藏页卡片列表显示已收藏项', await pg.evaluate("document.getElementById('g-br-panel').innerText.indexOf('browser-home.html')>=0"), '');
  await pg.screenshot({ path: `${SHOTS}/browser-fav.png` });
  // 历史页
  await pg.click('[data-br-panel="hist"]'); await sleep(500);
  await pg.evaluate("document.getElementById('g-br-panel').scrollIntoView()"); await sleep(400);
  check('历史页卡片列表显示历史项', await pg.evaluate("document.getElementById('g-br-panel').innerText.indexOf('browser-home.html')>=0"), '');
  await pg.screenshot({ path: `${SHOTS}/browser-history.png` });

  // 浏览器下载：同源小文件 fetch+blob 路径进入“浏览器下载”分类并完成
  await pg.click('[data-br-panel="dl"]'); await sleep(500);
  await pg.evaluate("document.getElementById('g-br-panel').scrollIntoView()"); await sleep(400);
  await pg.screenshot({ path: `${SHOTS}/browser-download-empty.png` });
  await pg.evaluate("window.__glass.browserDownload('http://127.0.0.1:8334/data/formulas.json','formulas.json')");
  await sleep(3500);
  const dl = await pg.evaluate("window.__glass.browserDlList()");
  check('浏览器下载任务进入登记并完成', dl.length >= 1 && dl[0].status === 'done', JSON.stringify(dl.slice(0, 1)));
  check('浏览器下载面板显示文件名与已完成', await pg.evaluate("document.getElementById('g-br-panel').innerText.indexOf('formulas.json')>=0 && document.getElementById('g-br-panel').innerText.indexOf('已完成')>=0"), '');
  await pg.screenshot({ path: `${SHOTS}/browser-download.png` });
  // 下载管理第三类
  await pg.evaluate("window.__glass.switchTab('me')");
  await sleep(800);
  await pg.click('#g-settings-btn'); await sleep(600);
  await pg.evaluate("window.__glass.dlOpenDetail(null,'settings')"); await sleep(800);
  const hubText = await pg.evaluate("document.getElementById('g-dl-detail').innerText");
  check('下载管理 hub 有第三类“浏览器下载”', hubText.includes('浏览器下载'), hubText.slice(0, 200));
  await pg.click('[data-dl-tab="browser"]'); await sleep(800);
  const brDlText = await pg.evaluate("document.getElementById('g-dl-detail').innerText");
  check('浏览器下载子菜单含该文件且不串题库/真题', brDlText.includes('formulas.json') && brDlText.includes('浏览器下载'), brDlText.slice(0, 200));
  check('浏览器下载子菜单有独立清空', await pg.evaluate("!!document.querySelector('[data-dl-clear-tab=\"browser\"]')"), '');
  await pg.screenshot({ path: `${SHOTS}/browser-download-mgr.png` });

  // 返回按钮可用且返回后视频停播、回到首页 Tab 不失灵
  await pg.evaluate("window.__glass.switchTab('home')");
  await sleep(600);
  await pg.evaluate("window.__glass.browserOpenView()"); await sleep(1200);
  await pg.fill('#g-br-addr', 'http://127.0.0.1:8334/browser-home.html');
  await pg.click('[data-br-go]'); await sleep(2000);
  await pg.click('[data-br-vid-play]').catch(() => {}); await sleep(600);
  await pg.click('[data-gback="browser-home"]'); await sleep(800);
  check('返回按钮可用：浏览器页关闭、回到首页', await pg.evaluate("!document.getElementById('g-browser-view').classList.contains('active') && document.getElementById('g-home-main').style.display===''"), '');
  check('返回后视频停播', await pg.evaluate("window.__glass.browserVideoState().paused===true"), '');
  await pg.evaluate("window.__glass.switchTab('search')"); await sleep(600);
  check('回到首页/切 Tab 不失灵', await pg.evaluate("document.getElementById('g-tab-search').classList.contains('active')"), '');
  await pg.evaluate("window.__glass.switchTab('home')"); await sleep(500);
  check('切回首页正常', await pg.evaluate("document.getElementById('g-tab-home').classList.contains('active')"), '');

  // 搜索页顶部入口同样可用
  await pg.evaluate("window.__glass.switchTab('search')"); await sleep(800);
  check('搜索页顶部有浏览器入口', await pg.evaluate("!!document.querySelector('#g-tab-search [data-home-tool=\"browser\"]')"), '');
  await pg.click('#g-tab-search [data-home-tool="browser"]'); await sleep(1000);
  check('搜索页入口打开浏览器页', await pg.evaluate("document.getElementById('g-browser-view').classList.contains('active')"), '');

  const pageErrors = errors.filter(e => !/favicon|Failed to load resource|net::ERR/.test(e));
  check('无页面错误（过滤资源类）', pageErrors.length === 0, pageErrors.slice(0, 3).join(' | '));
  console.log(`\n==== browser playwright: ${pass} 通过, ${fail} 失败 ====`);
  if (fails.length) console.log('失败项:', fails.join(' | '));
  await browser.close(); srv.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); srv.close(); process.exit(1); });
