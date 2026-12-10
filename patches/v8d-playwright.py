"""v8D Playwright 真实渲染验证：搜索页演练/匹配入口、演练页、匹配详情页、合成 PDF（html2canvas+jsPDF 中文实测）。"""
import time, json, os, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

APP = '/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app'
SHOTS = APP + '/patches/v8d-shots'
os.makedirs(SHOTS, exist_ok=True)
PORT = 8326
URL = f'http://127.0.0.1:{PORT}/index.html'
log = []
def note(s):
    log.append(s)
    print(s)

os.chdir(APP + '/www')
srv = ThreadingHTTPServer(('127.0.0.1', PORT), SimpleHTTPRequestHandler)
threading.Thread(target=srv.serve_forever, daemon=True).start()

errors = []
with sync_playwright() as p:
    b = p.chromium.launch(headless=True, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    ctx = b.new_context(viewport={'width': 402, 'height': 874}, device_scale_factor=2, locale='zh-CN')
    pg = ctx.new_page()
    pg.on('console', lambda m: errors.append(m.type + ': ' + m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
    pg.goto(URL, wait_until='load')
    pg.wait_for_timeout(4000)
    note('APP_BUILD=' + str(pg.evaluate("window.__glass ? 'glass-ok' : 'no-glass'")))
    # 搜索页
    pg.evaluate("window.__glass.switchTab('search')")
    pg.wait_for_timeout(1500)
    pg.screenshot(path=SHOTS + '/01-search.png')
    note('搜索页演练入口=' + str(pg.evaluate("!!document.querySelector('[data-exam-open]')")))
    note('搜索页匹配入口=' + str(pg.evaluate("!!document.getElementById('g-match-input')")))
    # 演练选卷
    pg.click('[data-exam-open]')
    pg.wait_for_timeout(1200)
    pg.screenshot(path=SHOTS + '/02-exam-picker.png')
    note('演练选卷 4 套=' + str(pg.evaluate("(document.getElementById('g-exam-body').textContent.match(/开始演练/g)||[]).length")))
    # 开始 2025 II 卷数学演练
    pg.click('[data-exam-start="2025-newgaokao2-math"]')
    pg.wait_for_timeout(4000)
    pg.screenshot(path=SHOTS + '/03-exam.png')
    note('演练标题=' + pg.evaluate("document.getElementById('g-exam-title').textContent"))
    note('演练计时=' + pg.evaluate("document.getElementById('g-exam-timer').textContent"))
    note('演练题卡数=' + str(pg.evaluate("document.querySelectorAll('#g-exam-body .g-card').length")))
    # 作答第 1 题选 C
    pg.click('#g-exam-body .g-card >> nth=0 >> [data-exam-opt] >> nth=2')
    pg.wait_for_timeout(1500)
    # 交卷
    pg.click('#g-exam-submit')
    pg.wait_for_timeout(4000)
    pg.screenshot(path=SHOTS + '/04-exam-score.png')
    note('成绩单=' + str(pg.evaluate("document.getElementById('g-exam-body').textContent.indexOf('成绩单')>=0")))
    note('成绩单得分=' + str(pg.evaluate("window.__glass.EXAM.results && window.__glass.EXAM.results.got + '/' + window.__glass.EXAM.results.total")))
    # 折叠答案默认收起
    note('答案默认折叠=' + str(pg.evaluate("document.getElementById('g-exam-ans-0').style.display==='none'")))
    pg.click('[data-exam-ans-toggle="0"]')
    pg.wait_for_timeout(500)
    note('点查看答案展开=' + str(pg.evaluate("document.getElementById('g-exam-ans-0').style.display!=='none'")))
    pg.click('[data-exam-close]')
    pg.wait_for_timeout(800)
    # 考点匹配
    pg.fill('#g-match-input', '弦长')
    pg.click('[data-match-go]')
    pg.wait_for_timeout(4000)
    pg.screenshot(path=SHOTS + '/05-match.png')
    note('匹配弦长结果数=' + str(pg.evaluate("window.__glass.MATCH.results.length")))
    note('匹配结果含本地题=' + str(pg.evaluate("document.getElementById('g-match-results').textContent.indexOf('本地题')>=0")))
    # 点开第一条详情
    pg.click('#g-match-results [data-match-open] >> nth=0')
    pg.wait_for_timeout(1200)
    pg.screenshot(path=SHOTS + '/06-match-detail.png')
    note('详情页白底=' + str(pg.evaluate("getComputedStyle(document.querySelector('#g-match-body > div')).backgroundColor")))
    pg.click('[data-match-ans]')
    pg.wait_for_timeout(800)
    note('详情页解析展开=' + str(pg.evaluate("document.getElementById('g-match-body').textContent.indexOf('答案')>=0")))
    pg.click('[data-match-close]')
    pg.wait_for_timeout(800)
    # 批量选择 + 合成 PDF（真实 html2canvas + jsPDF，中文渲染）
    pg.evaluate("window.__glass.MATCH.selectMode = true; window.__glass.matchRender();")
    pg.wait_for_timeout(500)
    first_id = pg.evaluate("window.__glass.MATCH.results[0].id")
    pg.evaluate(f"window.__glass.MATCH.selected['{first_id}'] = true; window.__glass.matchRender();")
    pg.wait_for_timeout(500)
    item = pg.evaluate("window.__glass.synthCreate('Playwright 测试套题')")
    note('合成套题=' + json.dumps(item and {'name': item['name'], 'count': item['count']}, ensure_ascii=False))
    # 直接在页内跑 synthSharePdf 的核心渲染链：html2canvas 截取打印容器 -> jsPDF 生成 blob，返回页数与 canvas 是否非空
    pdf_probe = pg.evaluate("""async () => {
      const s = window.__glass.synthList()[0];
      const host = document.createElement('div');
      host.style.cssText = 'position:fixed;left:-99999px;top:0;width:760px;background:#fff;color:#111';
      host.innerHTML = '<div style="padding:24px"><h1>' + s.name + '</h1><p>' + s.questions[0].stem.slice(0,60) + '</p></div>';
      document.body.appendChild(host);
      try {
        const cv = await window.html2canvas(host, {backgroundColor:'#ffffff', scale: 2});
        const ctx2 = cv.getContext('2d');
        const data = ctx2.getImageData(0, 0, cv.width, cv.height).data;
        let nonWhite = 0;
        for (let i = 0; i < data.length; i += 400) { if (data[i] < 250 || data[i+1] < 250 || data[i+2] < 250) nonWhite++; }
        const pdf = new window.jspdf.jsPDF({orientation:'p', unit:'pt', format:'a4'});
        pdf.addImage(cv.toDataURL('image/png'), 'PNG', 0, 0, 200, 100);
        const blob = pdf.output('blob');
        host.remove();
        return {canvas: cv.width + 'x' + cv.height, nonWhitePixels: nonWhite, pdfBytes: blob.size, pdfPages: pdf.internal.getNumberOfPages()};
      } catch (e) { host.remove(); return {error: String(e)}; }
    }""")
    note('合成 PDF 实测=' + json.dumps(pdf_probe, ensure_ascii=False))
    # 真实下载一次合成 PDF（浏览器下载路径）
    try:
        with pg.expect_download(timeout=20000) as dl:
            pg.evaluate("window.__glass.synthSharePdf(window.__glass.synthList()[0].id)")
        d = dl.value
        d.save_as(SHOTS + '/07-synth.pdf')
        note('合成 PDF 下载成功=' + d.suggested_filename + ' 大小=' + str(os.path.getsize(SHOTS + '/07-synth.pdf')))
    except Exception as e:
        note('合成 PDF 下载未触发（' + str(e)[:160] + '）')
    pg.screenshot(path=SHOTS + '/08-synth-view.png')
    note('控制台 error 数=' + str(len(errors)))
    for e in errors[:10]:
        note('console-error: ' + e[:200])

srv.shutdown()
print('----')
print('\n'.join(log))
