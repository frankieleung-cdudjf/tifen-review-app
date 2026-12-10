/* StudyBot v8.2 内置浏览器 jsdom 回归（不依赖外网；GitHub 请求 stub 404）。
 * 用法: node patches/v8-2-browser-jsdom.js ; 退出码 0=全部通过。 */
const fs = require('fs');
const path = require('path');
const http = require('http');
const { JSDOM } = require('/home/hatch/workspace/.playwright-test/node_modules/jsdom');
const APP = '/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app';
const WWW = APP + '/www';
const PORT = 8335;
const sleep = ms => new Promise(r => setTimeout(r, ms));
let pass = 0, fail = 0; const fails = [];
function check(name, cond, detail) {
  if (cond) { pass++; console.log('PASS', name, detail || ''); }
  else { fail++; fails.push(name); console.log('FAIL', name, detail || ''); }
}
const server = http.createServer(function (req, res) {
  const p = decodeURIComponent(req.url.split('?')[0]);
  const fp = path.join(WWW, p === '/' ? 'index.html' : p);
  fs.readFile(fp, function (err, data) {
    if (err) { res.writeHead(404); res.end(); return; }
    const ext = path.extname(fp);
    const type = ext === '.html' ? 'text/html' : ext === '.json' ? 'application/json' : ext === '.js' ? 'text/javascript' : ext === '.mjs' ? 'text/javascript' : ext === '.css' ? 'text/css' : 'application/octet-stream';
    res.writeHead(200, { 'Content-Type': type });
    res.end(data);
  });
});
server.listen(PORT, '127.0.0.1', async function () {
  const nodeFetch = globalThis.fetch;
  const dom = await JSDOM.fromURL('http://127.0.0.1:' + PORT + '/index.html', {
    resources: 'usable', pretendToBeVisual: true, runScripts: 'dangerously',
    beforeParse: function (window) {
      window.fetch = function (url, opts) {
        const u = String(url);
        if (u.indexOf('raw.githubusercontent.com') >= 0 || u.indexOf('github.com') >= 0) {
          return Promise.resolve({ ok: false, status: 404, json: function () { return Promise.reject(new Error('404')); }, text: function () { return Promise.resolve(''); } });
        }
        const full = u.indexOf('http') === 0 ? u : 'http://127.0.0.1:' + PORT + '/' + u.replace(/^\.\//, '');
        return nodeFetch(full, opts);
      };
    }
  });
  const win = dom.window, doc = win.document;
  try {
    let ready = 0;
    while ((!win.__glass || doc.getElementById('g-splash')) && ready < 30000) { await sleep(500); ready += 500; }
    const G = win.__glass;
    check('页面脚本初始化完成', !!win.__glass, 'waited ' + ready + 'ms');
    check('Tab 总数仍为 5 个', doc.querySelectorAll('#g-tabbar button[data-tab]').length === 5, '');
    check('首页工具区有浏览器入口', !!doc.querySelector('[data-home-tool="browser"]'), '');
    check('搜索页顶部有浏览器入口', !!doc.querySelector('#g-tab-search [data-home-tool="browser"]'), '');
    check('浏览器搜索 URL：Bing 前缀', G.browserSearchUrl('高考真题') === 'https://www.bing.com/search?q=' + encodeURIComponent('高考真题'), G.browserSearchUrl('高考真题'));
    G.browserSetEngine('baidu');
    check('切换百度后搜索 URL 前缀变化', G.browserSearchUrl('高考真题') === 'https://www.baidu.com/s?wd=' + encodeURIComponent('高考真题'), G.browserSearchUrl('高考真题'));
    check('引擎键 tifen-browser-engine-v1 已写', win.localStorage.getItem('tifen-browser-engine-v1') === 'baidu', '');
    G.browserSetEngine('bing');
    G.browserOpenView();
    check('打开浏览器页：子页 active、首页主区隐藏', doc.getElementById('g-browser-view').classList.contains('active') && doc.getElementById('g-home-main').style.display === 'none', '');
    check('地址栏/引擎段/视频条/底部栏齐全', !!doc.getElementById('g-br-addr') && !!doc.querySelector('[data-br-engine="bing"]') && !!doc.getElementById('g-br-vidbar') && !!doc.querySelector('.br-bottombar'), '');
    check('空态历史有插画式文案而非空白', doc.getElementById('g-br-panel').textContent.indexOf('还没有浏览历史') >= 0, '');
    G.browserGo('http://127.0.0.1:' + PORT + '/browser-home.html');
    await sleep(1500);
    check('同源页加载后 loaded', G.BROWSER_STATE.loaded === true, String(G.BROWSER_STATE.loaded));
    check('历史写入 tifen-browser-hist-v1', G.browserHist().some(x => x.url.indexOf('browser-home.html') >= 0), JSON.stringify(G.browserHist().slice(0, 1)));
    check('同源视频被检测到（增强条出现）', doc.getElementById('g-br-vidbar').style.display !== 'none' && G.browserVideoState().found === true, JSON.stringify(G.browserVideoState()));
    doc.querySelector('[data-br-report-blocked]').click();
    check('手动“页面打不开？”出兜底条', doc.getElementById('g-br-blocked').style.display !== 'none', '');
    check('兜底条含系统浏览器打开按钮', !!doc.querySelector('#g-br-blocked [data-br-open-external]'), '');
    doc.querySelector('[data-br-blocked-close]').click();
    check('兜底条可关闭', doc.getElementById('g-br-blocked').style.display === 'none', '');
    G.browserCloseView();
    check('返回后浏览器页关闭、首页恢复', !doc.getElementById('g-browser-view').classList.contains('active') && doc.getElementById('g-home-main').style.display === '', '');
    check('返回后视频停播', G.browserVideoState().paused === true, '');
    // 下载：同源 JSON 走 fetch+blob 分支，登记完成
    G.browserOpenView();
    await G.browserDownload('http://127.0.0.1:' + PORT + '/data/formulas.json', 'formulas.json');
    await sleep(500);
    const dl = G.browserDlList();
    check('浏览器下载登记完成', dl.length >= 1 && dl[0].status === 'done' && dl[0].file === 'formulas.json', JSON.stringify(dl.slice(0, 1)));
    // 下载管理 hub 第三类
    G.switchTab('me');
    G.dlOpenDetail(null, 'settings');
    check('下载管理 hub 有浏览器下载入口', doc.getElementById('g-dl-detail').innerHTML.indexOf('浏览器下载') >= 0, '');
    G.dlOpenDetail('browser');
    check('浏览器下载子菜单含该文件', doc.getElementById('g-dl-detail').textContent.indexOf('formulas.json') >= 0, '');
    check('浏览器下载子菜单有独立清空', !!doc.querySelector('[data-dl-clear-tab="browser"]'), '');
    G.dlCloseDetail();
    check('子菜单返回先回 hub', doc.getElementById('g-dl-detail').innerHTML.indexOf('浏览器下载') >= 0, '');
    // 回归不退化：Tab 切换仍正常
    G.switchTab('home');
    check('切回首页 Tab 正常', doc.getElementById('g-tab-home').classList.contains('active'), '');
    console.log(`\n==== browser jsdom: ${pass} 通过, ${fail} 失败 ====`);
    if (fails.length) console.log('失败项:', fails.join(' | '));
  } catch (e) {
    console.log('ERROR', e && e.stack || e);
    fail++;
  } finally {
    server.close();
    process.exit(fail ? 1 : 0);
  }
});
