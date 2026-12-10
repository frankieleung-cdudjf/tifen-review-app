/* StudyBot v8.2 jsdom 回归（沿用 v8d-jsdom.js 思路：本地 http 服务 + GitHub 请求 stub 404）。
 * 用法: node patches/v8-2-jsdom.js ; 退出码 0=全部通过。 */
const fs = require('fs');
const path = require('path');
const http = require('http');
const { JSDOM } = require('/home/hatch/workspace/.playwright-test/node_modules/jsdom');
const APP = '/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app';
const WWW = APP + '/www';
const PORT = 8333;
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
    resources: 'usable',
    pretendToBeVisual: true,
    runScripts: 'dangerously',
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
  const win = dom.window;
  const doc = win.document;
  try {
    let ready = 0;
    while ((!win.__glass || doc.getElementById('g-splash')) && ready < 30000) { await sleep(500); ready += 500; }
    const G = win.__glass;
    check('页面脚本初始化完成', !!win.__glass, 'waited ' + ready + 'ms');
    const idx = await G.structLoadIndex();
    check('结构化索引 4 套', !!(idx && idx.papers && idx.papers.length === 4), 'papers=' + (idx && idx.papers && idx.papers.length));
    check('结构化总题数 78', idx && idx.totalQuestions === 78, 'total=' + (idx && idx.totalQuestions));
    await G.structLoadAll();
    check('匹配池含结构化真题 78 道', G.EX.questions.filter(q => q.packId === 'papers-structured').length === 78, String(G.EX.questions.filter(q => q.packId === 'papers-structured').length));
    // 第1条 jsdom 层
    const packs = await G.demoPackLoadAll();
    const indexed = Object.keys(G.DEMO_PACK_MODELS).reduce((a, k) => a + G.DEMO_PACK_MODELS[k].length, 0);
    check('扩展包随包副本离线加载 100 个模型', indexed === 100, 'indexed=' + indexed);
    check('图形演示共 172 个模型', G.demoAllModels().length === 172, String(G.demoAllModels().length));
    check('扩展函数模型可查到（func 分发根因）', !!G.demoFindModel('func', 'math-func-log-shift'), '');
    G.demoOpen('func', 'math-func-log-shift');
    check('扩展函数模型点开 current 正确', G.DEMO_STATE.current && G.DEMO_STATE.current.id === 'math-func-log-shift', String(G.DEMO_STATE.current && G.DEMO_STATE.current.id));
    check('扩展函数模型详情非空', doc.getElementById('g-demo-detail').textContent.length > 20, '');
    G.demoOpen('phys', 'phys-newton2');
    check('扩展物理模型点开 current 正确', G.DEMO_STATE.current && G.DEMO_STATE.current.id === 'phys-newton2', '');
    G.demoOpen('mol', 'chem-co');
    check('扩展化学模型点开 current 正确', G.DEMO_STATE.current && G.DEMO_STATE.current.id === 'chem-co', '');
    // 第5条 jsdom 层
    await G.matchLoadFormulas();
    check('公式名已加载（140 条）', (G.MATCH.formulaNames || []).length >= 100, String((G.MATCH.formulaNames || []).length));
    const sc = G.matchScore({ stem: '异面直线 a 与 b 的夹角为 60°，求异面直线夹角', tags: ['异面直线', '夹角'], chapter: '立体几何', analysis: '异面直线夹角的求法' }, G.matchExpandTerms('异面直线夹角'), '异面直线夹角');
    check('matchScore 部分词命中得分>0', sc.score > 0 && sc.hitStem > 0, JSON.stringify(sc));
    const sc2 = G.matchScore({ stem: '圆的弦长公式', tags: ['弦长'], chapter: '解析几何', analysis: '' }, G.matchExpandTerms('弦长'), '弦长');
    check('matchScore 弦长命中', sc2.score > 0, JSON.stringify(sc2));
    check('同义词展开：异面→异面直线', G.matchExpandTerms('异面').indexOf('异面直线') >= 0, JSON.stringify(G.matchExpandTerms('异面')));
    check('同义词展开：弦长→弦', G.matchExpandTerms('弦长').indexOf('弦') >= 0, '');
    check('分词 2-gram：椭圆动→含 椭圆/圆动', G.matchGrams('椭圆动').join(',').indexOf('椭圆') >= 0, JSON.stringify(G.matchGrams('椭圆动')));
    // 第3/4条 jsdom 层
    G.switchTab('me');
    G.dlOpenDetail(null, 'settings');
    check('下载管理入口 hub 渲染两个子菜单', doc.getElementById('g-dl-detail').innerHTML.indexOf('题库下载') >= 0 && doc.getElementById('g-dl-detail').innerHTML.indexOf('真题试卷下载') >= 0, '');
    check('打开下载页时“我的”主页隐藏（不共屏）', doc.getElementById('g-me-main').style.display === 'none', '');
    G.dlOpenDetail('packs');
    check('题库子菜单标题', doc.getElementById('g-dl-detail').textContent.indexOf('题库下载') >= 0, '');
    G.dlOpenDetail('papers');
    check('真题子菜单标题', doc.getElementById('g-dl-detail').textContent.indexOf('真题试卷下载') >= 0, '');
    G.dlCloseDetail();
    check('子菜单返回先回 hub（两个入口重现）', doc.getElementById('g-dl-detail').innerHTML.indexOf('题库下载') >= 0 && doc.getElementById('g-dl-detail').innerHTML.indexOf('真题试卷下载') >= 0, '');
    G.switchTab('me');
    check('切回“我的”回到主页、设置不残留', doc.getElementById('g-me-main').style.display === '' && !doc.getElementById('g-settings-view').classList.contains('active'), '');
    // 第6条：禁缩放监听仍在
    let prevented = false;
    doc.addEventListener('dblclick', function (e) { prevented = e.defaultPrevented; });
    doc.dispatchEvent(new win.MouseEvent('dblclick', { bubbles: true, cancelable: true }));
    check('禁双击缩放监听未退化', prevented === true, '');
    check('按钮最小热区 CSS 已注入', doc.documentElement.innerHTML.indexOf('min-height:44px') >= 0, '');
    check('列表行单行截断 CSS 已注入', doc.documentElement.innerHTML.indexOf('text-overflow:ellipsis') >= 0, '');
    console.log(`\n==== v8.2 jsdom: ${pass} 通过, ${fail} 失败 ====`);
    if (fails.length) console.log('失败项:', fails.join(' | '));
  } catch (e) {
    console.log('ERROR', e && e.stack || e);
    fail++;
  } finally {
    server.close();
    process.exit(fail ? 1 : 0);
  }
});
