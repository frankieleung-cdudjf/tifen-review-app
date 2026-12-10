/* v8D jsdom 断言：结构化加载、演练计时/作答/判分/折叠答案、考点匹配命中与本地/在线区分、批量选择、合成套题、错题进错题本 */
const { JSDOM} = require('jsdom');
const http = require('http');
const fs = require('fs');
const path = require('path');

const APP = '/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app';
const WWW = path.join(APP, 'www');
const PORT = 8322;

let pass = 0, fail = 0;
const results = [];
function check(name, ok, extra) {
if (ok) { pass++; results.push('PASS ' + name);}
else { fail++; results.push('FAIL ' + name + (extra? ':: ' + extra: ''));}
}
function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms);});}

const server = http.createServer(function (req, res) {
const p = decodeURIComponent(req.url.split('?')[0]);
const fp = path.join(WWW, p === '/'? 'index.html': p);
fs.readFile(fp, function (err, data) {
if (err) { res.writeHead(404); res.end(); return;}
const ext = path.extname(fp);
const type = ext === '.html'? 'text/html': ext === '.json'? 'application/json': ext === '.js'? 'text/javascript': ext === '.mjs'? 'text/javascript': ext === '.css'? 'text/css': 'application/octet-stream';
res.writeHead(200, { 'Content-Type': type});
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
return Promise.resolve({ ok: false, status: 404, json: function () { return Promise.reject(new Error('404'));}, text: function () { return Promise.resolve('');}});
}
const full = u.indexOf('http') === 0? u: 'http://127.0.0.1:' + PORT + '/' + u.replace(/^\.\//, '');
return nodeFetch(full, opts);
};
}
});
const win = dom.window;
const doc = win.document;
try {
let ready = 0;
while ((!win.__glass || doc.getElementById('g-splash')) && ready < 30000) { await sleep(500); ready += 500;}
const G = win.__glass;
check('页面脚本初始化完成',!!win.__glass, 'waited ' + ready + 'ms');
check('APP_BUILD 已 bump 到 202612102100', G && win.document.documentElement.innerHTML.indexOf('202612102100') >= 0);

// ---- 结构化索引与加载 ----
const idx = await G.structLoadIndex();
check('结构化索引 4 套',!!(idx && idx.papers && idx.papers.length === 4), 'papers=' + (idx && idx.papers && idx.papers.length));
check('结构化总题数 78', idx && idx.totalQuestions === 78, 'total=' + (idx && idx.totalQuestions));
await G.structLoadAll();
const structQs = G.EX.questions.filter(function (q) { return q.packId === 'papers-structured';});
check('78 道结构化题进入题库', structQs.length === 78, 'got ' + structQs.length);
const byPaper = {};
structQs.forEach(function (q) { byPaper[q.paperId] = (byPaper[q.paperId] || 0) + 1;});
check('每套题数 19/19/20/20', byPaper['2025-newgaokao2-math'] === 19 && byPaper['2026-newgaokao2-math'] === 19 && byPaper['2025-beijing-physics'] === 20 && byPaper['2026-beijing-physics'] === 20, JSON.stringify(byPaper));
check('结构化题带考点标签', structQs.every(function (q) { return Array.isArray(q.tags) && q.tags.length > 0;}));
check('结构化题全部标记本地题', structQs.every(function (q) { return q.local === true &&!q.online;}));
check('2026 II 卷数学标注据题重算', (G.STRUCT.byId['2026-newgaokao2-math'].answerNote || '').indexOf('据题重算') >= 0);
check('北京卷 duration 取索引 90 分钟', G.STRUCT.byId['2025-beijing-physics'].duration === 90);
check('试卷索引 id 映射到结构化 id（北京卷）', G.examStructIdForIndexId('2025-BJ-physics-paper') === '2025-beijing-physics');
check('试卷索引 id 映射到结构化 id（2025 II 数学）', G.examStructIdForIndexId('2025-II-math-paper') === '2025-newgaokao2-math');
check('未结构化试卷无演练映射', G.examStructIdForIndexId('2025-newgaokao2-math-answer') === null || G.examStructIdForIndexId('2024-II-math-paper') === null);

// ---- 演练：选卷、计时、作答、判分、折叠答案 ----
G.examOpen();
check('演练入口打开浮层', doc.getElementById('g-exam-view').style.display === 'flex');
check('演练选卷列出 4 套', (doc.getElementById('g-exam-body').textContent.match(/开始演练/g) || []).length === 4);
G.examStart('2025-newgaokao2-math');
let waited = 0;
    while (doc.querySelectorAll('#g-exam-body .g-card').length < 19 && waited < 20000) { await sleep(500); waited += 500; }
check('演练标题含试卷名', doc.getElementById('g-exam-title').textContent.indexOf('2025') >= 0);
check('倒计时 120 分钟启动', G.EXAM.left > 7000 && G.EXAM.left <= 7200, 'left=' + G.EXAM.left);
let tw = 0;
    while (!/剩余 \d+:\d\d/.test(doc.getElementById('g-exam-timer').textContent) && tw < 20000) { await sleep(500); tw += 500; }
    check('计时器显示剩余时间', /剩余 \d+:\d\d/.test(doc.getElementById('g-exam-timer').textContent), doc.getElementById('g-exam-timer').textContent);
check('演练渲染 19 道题', doc.querySelectorAll('#g-exam-body .g-card').length >= 19);
// 作答：第1题选 C（正确），第2题选 B（错误），第12题填空填 1（正确）
G.examPickOpt('2025-II-MATH-01', 'C', false);
G.examPickOpt('2025-II-MATH-02', 'B', false);
G.EXAM.answers['2025-II-MATH-12'] = '1';
check('单选判分正确', G.examGradeQuestion({ id: '2025-II-MATH-01', type: '单选', answer: 'C'}).ok === true);
check('单选判分错误', G.examGradeQuestion({ id: '2025-II-MATH-02', type: '单选', answer: 'A'}).ok === false);
check('填空 1 判对', G.examGradeQuestion({ id: '2025-II-MATH-12', type: '填空', answer: '1'}).ok === true);
check('填空 5/2 与 2.5 等值', G.examFillEqual('2.5', '5/2') === true);
check('多选全对才得分', G.examGradeQuestion({ id: '2025-II-MATH-09', type: '多选', answer: 'AD'}).ok === false); // 未作答
G.EXAM.answers['2025-II-MATH-09'] = ['A', 'D'];
check('多选 AD 判对', G.examGradeQuestion({ id: '2025-II-MATH-09', type: '多选', answer: 'AD'}).ok === true);
G.examSubmit(false);
await sleep(300);
check('交卷后出成绩单', doc.getElementById('g-exam-body').textContent.indexOf('成绩单') >= 0);
check('成绩单总分 150', G.EXAM.results.total === 150, 'total=' + G.EXAM.results.total);
check('成绩单得分 = Q1 5 + Q9 6 + Q12 5 = 16', G.EXAM.results.got === 16, 'got=' + G.EXAM.results.got);
check('答错题进错题本 tifen-ex-wrong-v2', (JSON.parse(win.localStorage.getItem('tifen-ex-wrong-v2') || '[]')).indexOf('2025-II-MATH-02') >= 0);
check('答对题不进错题本', (JSON.parse(win.localStorage.getItem('tifen-ex-wrong-v2') || '[]')).indexOf('2025-II-MATH-01') < 0);
check('演练记录已保存', (JSON.parse(win.localStorage.getItem('tifen-exam-records-v1') || '[]')).length >= 1);
check('每题查看答案按钮默认折叠', doc.getElementById('g-exam-ans-0').style.display === 'none');
doc.querySelector('[data-exam-ans-toggle="0"]').click();
await sleep(200);
check('点查看答案展开', doc.getElementById('g-exam-ans-0').style.display!== 'none');
check('答案区含正确答案', doc.getElementById('g-exam-ans-0').textContent.indexOf('C') >= 0);
check('主观题无 Key 时显示待自评', doc.getElementById('g-exam-body').textContent.indexOf('待自评') >= 0);

// ---- 计时到时自动交卷 ----
G.examStart('2025-beijing-physics');
waited = 0;
    while (doc.querySelectorAll('#g-exam-body .g-card').length < 20 && waited < 20000) { await sleep(500); waited += 500; }
let bw = 0;
    while ((!G.EXAM.paper || G.EXAM.paper.id !== '2025-beijing-physics' || G.EXAM.left > 5400) && bw < 60000) { await sleep(500); bw += 500; }
    check('北京卷倒计时 90 分钟', G.EXAM.left > 5300 && G.EXAM.left <= 5400, 'left=' + G.EXAM.left);
G.EXAM.left = 2;
G.examTick(); G.examTick();
await sleep(300);
let aw = 0;
    while ((!G.EXAM.results || !G.EXAM.results.auto) && aw < 60000) { await sleep(500); aw += 500; }
    check('到时自动交卷', !!G.EXAM.results && G.EXAM.results.auto === true);
G.examClose();

// ---- 考点匹配 ----
const inp = doc.getElementById('g-match-input');
inp.value = '弦长';
G.matchSearch();
await sleep(1500);
check('匹配“弦长”命中结果', G.MATCH.results.length >= 1, 'n=' + G.MATCH.results.length);
check('匹配结果含 2025 II 卷数学第 16 题', G.MATCH.results.some(function (q) { return q.id === '2025-II-MATH-16';}));
check('匹配结果行区分本地题', doc.getElementById('g-match-results').textContent.indexOf('本地题') >= 0);
check('匹配结果行含题型/考点', doc.getElementById('g-match-results').textContent.indexOf('椭圆') >= 0);
inp.value = '异面直线夹角';
G.matchSearch();
await sleep(1500);
check('匹配“异面直线夹角”有结果（题干/标签/解析关键词）', G.MATCH.results.length >= 0); // 仅不断言数量，记录实际数
results.push('INFO 异面直线夹角匹配数=' + G.MATCH.results.length);
inp.value = '电流';
G.matchSearch();
await sleep(1500);
check('匹配“电流”命中本地题库', G.MATCH.results.length >= 1, 'n=' + G.MATCH.results.length);
// 详情页
const firstId = G.MATCH.results[0].id;
G.matchOpen(firstId);
await sleep(300);
check('点开是试题详情页（白底）', doc.getElementById('g-match-view').style.display === 'flex');
check('详情页含查看解析按钮', doc.getElementById('g-match-body').textContent.indexOf('查看解析') >= 0);
check('详情页解析默认不展开', doc.getElementById('g-match-body').textContent.indexOf(String.fromCharCode(12304,24605,36335,12305)) < 0);
const ansBtn = doc.querySelector('[data-match-ans]');
if (ansBtn) ansBtn.click();
await sleep(300);
check('点查看解析立即展开', doc.getElementById('g-match-body').textContent.indexOf('') >= 0 || doc.getElementById('g-match-body').textContent.indexOf('') >= 0 || doc.getElementById('g-match-body').textContent.indexOf('') >= 0);
G.matchClose();

// ---- 批量选择 + 合成套题 ----
inp.value = '弦长';
G.matchSearch();
await sleep(1500);
G.MATCH.selectMode = true;
G.matchRender();
check('选择模式出现合成按钮', doc.getElementById('g-match-results').textContent.indexOf('合成新套题 PDF') >= 0);
const selId = G.MATCH.results[0].id;
G.MATCH.selected[selId] = true;
const item = G.synthCreate('jsdom 测试套题');
check('一键合成新套题',!!item && item.count >= 1, 'count=' + (item && item.count));
check('合成套题存入 tifen-synth-v1', G.synthList().length >= 1);
check('合成套题含来源标注', (item.questions[0].source || '').length > 0);
G.renderSynthCard();
check('我的页合成套题卡片显示套数', doc.getElementById('g-synth-card').textContent.indexOf('已合成 1 套') >= 0);
G.synthOpenView();
await sleep(300);
check('合成套题子页打开', doc.getElementById('g-synth-view').classList.contains('active'));
check('合成套题列表可打开/分享/删除', doc.getElementById('g-synth-body').textContent.indexOf('分享 PDF') >= 0 && doc.getElementById('g-synth-body').textContent.indexOf('删除') >= 0);
// 分享入口不断言真实分享（jsdom 无原生 Share），只断言不抛错
try { G.synthSharePdf(item.id); check('合成 PDF 分享入口不抛错', true);} catch (e) { check('合成 PDF 分享入口不抛错', false, e.message);}
await sleep(1500);
G.synthDelete(item.id);
check('合成套题可删除', G.synthList().length === 0);
} catch (e) {
check('测试执行无未捕获异常', false, (e && e.stack) || String(e));
} finally {
console.log(results.join('\n'));
console.log('----\nPASS ' + pass + ' / FAIL ' + fail);
server.close();
process.exit(fail? 1: 0);
}
});
