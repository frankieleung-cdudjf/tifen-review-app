#!/usr/bin/env python3
"""Build unified question-bank JSONs for the review App from all legacy sources.

Sources (see task): math-xuanbi1 (702), distance-5 (5), liti-geometry (26+27),
chem-xb1-ch3 (150+32), english-g7 (282+217), sim-sets (20), vector-bank (119),
chitoh (deduped against vector-bank).
Outputs: app/www/data/questions/*.json + ../questions-manifest.json
Does NOT touch www/index.html.
"""
import json, os, re, sys
from bs4 import BeautifulSoup, NavigableString

WS = os.path.expanduser('~/workspace')
GOAL = WS + '/goals/xinjiang-gaokao-physics-tutoring'
OUTDIR = GOAL + '/app/www/data/questions'
os.makedirs(OUTDIR, exist_ok=True)
LOG = []

def log(msg):
    LOG.append(msg)
    print(msg)

# ---------------- text cleaning ----------------
def clean(node):
    """Extract text; sub/sup inline, frac -> (n)/(d), sqrt -> sqrt(...)."""
    if node is None:
        return ''
    if isinstance(node, NavigableString):
        return str(node)
    cls = node.get('class') or []
    if 'frac' in cls:
        num = node.find(class_='fnum') or node.find(class_='num')
        den = node.find(class_='fden') or node.find(class_='den')
        return '(%s)/(%s)' % (clean(num) if num else '', clean(den) if den else '')
    if 'sqrt' in cls:
        inner = ''.join(clean(c) for c in node.children).strip()
        return '√(%s)' % inner
    if node.name == 'br':
        return '\n'
    if node.name in ('sub', 'sup', 'span', 'b', 'strong', 'i', 'em', 'a', 'u', 'font', 'td', 'th'):
        return ''.join(clean(c) for c in node.children)
    block_tags = {'p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr', 'table',
                  'section', 'article', 'figure', 'figcaption', 'ol', 'ul', 'blockquote'}
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            out.append(str(c))
        elif c.name in block_tags:
            out.append('\n' + clean(c))
        else:
            out.append(clean(c))
    return ''.join(out)

def flat(node_or_text):
    s = node_or_text if isinstance(node_or_text, str) else clean(node_or_text)
    s = s.replace('\u00a0', ' ').replace('\u3000', ' ')
    s = re.sub(r'[ \t\r]+', ' ', s)
    s = re.sub(r'\n\s*\n+', '\n', s)
    s = re.sub(r' *\n *', ' ', s)
    return s.strip()

_SUPER = str.maketrans({'²': '2', '³': '3', '¹': '1', '⁰': '0', '⁴': '4', '⁵': '5',
                            '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-', '⁺': '+',
                            '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5',
                            '₆': '6', '₇': '7', '₈': '8', '₉': '9', '₋': '-', '₊': '+'})

def norm_key(s):
    """Loose key for dedupe/matching: strip spaces, punctuation, labels."""
    s = (s or '').translate(_SUPER)
    s = re.sub(r'\s+', '', s)
    s = re.sub(r'[，。、；：．.()（）\[\]【】「」『』"\'“”‘’？！?!…—\-·/^×÷=]', '', s)
    return s

# ---------------- option splitting ----------------
OPT_MARK = re.compile(r'(?<![A-Za-z0-9\u4e00-\u9fff])([A-D])[.．、）]\s*')

def split_options(text):
    """Split inline 'A. ... B. ... C. ... D. ...' options. Returns (stem, opts)."""
    marks = list(OPT_MARK.finditer(text))
    for i, m in enumerate(marks):
        if m.group(1) != 'A':
            continue
        seq = [m]
        j = i + 1
        expect = 'B'
        while j < len(marks) and marks[j].group(1) == expect:
            seq.append(marks[j])
            expect = chr(ord(expect) + 1)
            j += 1
        if len(seq) >= 3 and seq[-1].group(1) in ('C', 'D'):
            stem = text[:seq[0].start()].strip(' ，,;；')
            opts = []
            for k, mk in enumerate(seq):
                end = seq[k + 1].start() if k + 1 < len(seq) else len(text)
                opts.append(('%s. %s' % (mk.group(1), text[mk.end():end].strip())).strip())
            return stem, opts
    return text, []

def split_numbered(text, pat=r'(\d+)(?:-(\d+))?[.．、]'):
    """Split a block of answer/question text into [(num, body)] by leading numbers."""
    lines = text.split('\n')
    items, cur = [], None
    for ln in lines:
        ln = ln.strip()
        if not ln:
            continue
        m = re.match(r'^' + pat + r'\s*(.*)$', ln)
        if m:
            if cur is not None:
                items.append(cur)
            cur = (m.group(1) + ('-' + m.group(2) if m.group(2) else ''), m.group(3))
        elif cur is not None:
            cur = (cur[0], (cur[1] + ' ' + ln).strip())
    if cur is not None:
        items.append(cur)
    return items

def parse_choice_answer(body):
    """Parse 'B。解析...' / 'B 解析...' / 'A、C...' -> (answer, analysis)."""
    body = body.strip()
    body = re.sub(r'^答案[：:]\s*', '', body)
    m = re.match(r'^([A-D](?:[、，,．.\s]*[A-D])*)\s*[.。．、）]?\s*(.*)$', body, re.S)
    if m:
        ans = re.sub(r'[^A-D]', '', m.group(1))
        return ans, m.group(2).strip()
    return '', body

def mk(qid, subject, chapter, qtype, stem, options, answer, analysis, source):
    return {'id': qid, 'subject': subject, 'chapter': chapter, 'type': qtype,
            'stem': flat(stem), 'options': [flat(o) for o in (options or [])],
            'answer': flat(answer), 'analysis': flat(analysis), 'source': source}

# ================= 1. math-xuanbi1 (702) =================

# ================= 1. math-xuanbi1 (702) =================
def parse_math_xuanbi1():
    out = []
    base = WS + '/math-xuanbi1/parts/'
    # ---- ch1: ex-q / ex-a matched by qno ----
    s = BeautifulSoup(open(base + 'exercise-ch1.html', encoding='utf-8').read(), 'html.parser')
    cur_kp, cur_sec = '', ''
    qs = []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name == 'h3':
            cur_kp = el.get_text(' ', strip=True)
        elif el.name == 'h4':
            cur_sec = el.get_text(' ', strip=True)
        elif cls == 'ex-q':
            stem_el = el.find(class_='ex-stem')
            qno = el.find(class_='ex-qno')
            qno_t = qno.get_text(strip=True) if qno else ''
            opts = [flat(o) for o in el.find_all(class_='ex-opt')]
            stem = flat(stem_el).replace(qno_t, '', 1).strip() if stem_el else ''
            stem = re.sub(r'^【(基础|中档|较难|高考真题级)】\s*', '', stem)
            qs.append({'qno': qno_t.rstrip('.'), 'kp': cur_kp, 'sec': cur_sec,
                       'stem': stem, 'opts': opts})
    ans_map = {}
    for a in s.find_all(class_='ex-a'):
        t = flat(a)
        m = re.match(r'^(\d+-\d+)[.．、]\s*【(答案|解答)】\s*(.*)$', t, re.S)
        if m:
            if m.group(2) == '解答':
                ans_map[m.group(1)] = (m.group(3), '')
            else:
                m2 = re.match(r'^([A-D]*)[。.．]?\s*(.*)$', m.group(3), re.S)
                ans_map[m.group(1)] = (m2.group(1), m2.group(2)) if m2 else ('', m.group(3))
        else:
            log('  [ch1] unparsed answer: ' + t[:80])
    log('  ch1: questions=%d answers=%d' % (len(qs), len(ans_map)))
    for q in qs:
        ans, ana = ans_map.get(q['qno'], ('', ''))
        typ = {'单项选择题': '单选', '多项选择题': '多选', '解答题': '解答'}.get(q['sec'], '解答')
        out.append(mk('', '数学', '第一章 空间向量与立体几何 · ' + q['kp'], typ,
                      q['stem'], q['opts'], ans, ana, '数学选必一练习·第一章'))
    # ---- ch2 / ch3: walk in order, match ans by (kp, sec, num) ----
    for chfile, pre, chname in [('exercise-ch2.html', 'ex2', '第二章 直线和圆的方程'),
                                ('exercise-ch3.html', 'ex3', '第三章 圆锥曲线的方程')]:
        s = BeautifulSoup(open(base + chfile, encoding='utf-8').read(), 'html.parser')
        cur_kp, cur_sec = '', ''
        kp_ord = {}
        qlist, alist, slist = [], [], []
        for el in s.find_all(True):
            cls = (el.get('class') or [''])[0]
            if el.name == 'h3':
                cur_kp = el.get_text(' ', strip=True)
                if cur_kp.startswith('考点') and cur_kp not in kp_ord:
                    kp_ord[cur_kp] = len(kp_ord)
            elif el.name == 'h4':
                cur_sec = el.get_text(' ', strip=True)
                if cur_sec.startswith('考点') and cur_sec not in kp_ord:
                    kp_ord[cur_sec] = len(kp_ord)
            elif cls == pre + '-q':
                stem_el = el.find(class_=pre + '-stem')
                num = ''
                b = stem_el.find('b') if stem_el else None
                if b:
                    num = b.get_text(strip=True).rstrip('.')
                opts = []
                oe = el.find(class_=pre + '-opts')
                if oe:
                    opts = [flat(d) for d in oe.find_all('div')]
                stem = flat(stem_el)
                stem = re.sub(r'^(基础|中档|较难|高考真题级)\s*\d+[.．、]\s*', '', stem)
                qlist.append({'kp': cur_kp, 'sec': cur_sec, 'num': num,
                              'stem': stem, 'opts': opts,
                              'kpo': kp_ord.get(cur_kp, -1)})
            elif cls == pre + '-ans':
                t = flat(el)
                m = re.match(r'^(单项选择题|多项选择题|解答题)\s*(\d+)[.．、]\s*(?:答案[：:]\s*([A-D]*)?\s*)?(.*)$', t, re.S)
                if m:
                    sec, num = m.group(1), m.group(2)
                    rest = m.group(4) or ''
                    if sec == '解答题':
                        ans, ana = rest, ''
                    else:
                        ans = m.group(3) or ''
                        ana = re.sub(r'^解析[：:]\s*', '', rest)
                    # 考点 ordinal: nearest preceding 考点 heading (h3 in questions, h4 in answers)
                    kpo = kp_ord.get(cur_kp, kp_ord.get(cur_sec, -1))
                    alist.append({'kp': cur_kp, 'sec': sec, 'num': num,
                                  'ans': ans, 'ana': ana, 'kpo': kpo})
                else:
                    log('  [%s] unparsed ans: %s' % (pre, t[:80]))
            elif cls == pre + '-sol':
                slist.append(flat(el))
        amap = {(a['kpo'], a['sec'], a['num']): a for a in alist}
        sols = [q for q in qlist if q['sec'] == '解答题']
        log('  %s: q=%d ans=%d sol=%d 解答题=%d' % (pre, len(qlist), len(alist), len(slist), len(sols)))
        unmatched = 0
        for qi, q in enumerate(qlist):
            a = amap.get((q['kpo'], q['sec'], q['num']))
            if a is None:
                unmatched += 1
                ans, ana = '', ''
            else:
                ans, ana = a['ans'], a['ana']
            typ = {'单项选择题': '单选', '多项选择题': '多选', '解答题': '解答'}.get(q['sec'], '解答')
            if typ == '解答' and slist:
                sidx = sols.index(q)
                sol = slist[sidx] if sidx < len(slist) else ''
                ana = (ana + ' ' + sol).strip() if sol else ana
                if not ans:
                    ans = sol
            out.append(mk('', '数学', chname + ' · ' + q['kp'], typ,
                          q['stem'], q['opts'], ans, ana,
                          '数学选必一练习·' + chname))
        if unmatched:
            log('  [%s] unmatched questions: %d' % (pre, unmatched))
    # renumber
    for i, q in enumerate(out, 1):
        q['id'] = 'MATH-XB1-%04d' % i
    return out

# ================= 2. distance-5 (PDF text) =================
def parse_distance5():
    import subprocess
    pdf = WS + '/your_files/math-distance-5-cases-practice/空间距离五种情形-配套练习5道.pdf'
    txt = '/tmp/dist5.txt'
    subprocess.run(['pdftotext', '-layout', pdf, txt], check=True)
    t = open(txt, encoding='utf-8').read()
    out = []
    m = re.search(r'练习题\s*(.*?)\s*做题顺序建议', t, re.S)
    stem_block = m.group(1) if m else ''
    stems = {}
    for mm in re.finditer(r'(?m)^(\d+)[.．、]\s*(.*?)(?=^\d+[.．、]|\Z)', stem_block, re.S):
        body = re.sub(r'\s+', ' ', mm.group(2)).strip()
        hint = ''
        hm = re.search(r'提示[：:]\s*(.*)$', body)
        if hm:
            hint = hm.group(1)
            body = body[:hm.start()].strip()
        stems[mm.group(1)] = (body, hint)
    m2 = re.search(r'答案与详解.*$', t, re.S)
    ablock = m2.group(0) if m2 else ''
    anss = {}
    for mm in re.finditer(r'第(\d+)题\s*(.*?)(?=第\d+题|\s*核验[：:]|\Z)', ablock, re.S):
        body = re.sub(r'\s+', ' ', mm.group(2)).strip()
        am = re.search(r'答案[：:]\s*(.*?)\s*$', body)
        if am:
            anss[mm.group(1)] = (am.group(1).strip(), body[:am.start()].strip())
        else:
            anss[mm.group(1)] = ('', body)
    titles = {1: '点到直线', 2: '点到平面', 3: '异面直线', 4: '直线到直线', 5: '平面到平面'}
    for n in range(1, 6):
        k = str(n)
        stem, hint = stems.get(k, ('', ''))
        ans, ana = anss.get(k, ('', ''))
        if hint:
            stem = stem + '（提示：' + hint + '）'
        out.append(mk('DIST-%04d' % n, '数学', '空间距离五种情形 · ' + titles[n],
                      '解答', stem, [], ans, ana, '空间距离五种情形·配套练习5道'))
    log('  distance5: stems=%d answers=%d' % (len(stems), len(anss)))
    return out

# ================= 3. liti-geometry (26 模拟题 + 27 例题) =================
def parse_liti():
    out = []
    base = WS + '/math-liti-geometry/parts/'
    # --- parts A-C: 例题 ---
    for pf, secname in [('partA.html', '第1节 认识棱柱棱锥'), ('partB.html', '表面积与体积'),
                        ('partC.html', '外接球与内切球')]:
        s = BeautifulSoup(open(base + pf, encoding='utf-8').read(), 'html.parser')
        for e in s.find_all(class_='example'):
            title = flat(e.find(class_='ex-title')) if e.find(class_='ex-title') else ''
            q = e.find(class_='q')
            sol = e.find(class_='sol')
            com = e.find(class_='comment')
            stem = flat(q) if q else ''
            sol_t = flat(sol) if sol else ''
            com_t = flat(com) if com else ''
            stem_full = (title + ' ' + stem).strip() if title else stem
            out.append(mk('', '数学', '立体几何初步 · ' + secname, '解答',
                          stem_full, [], sol_t, com_t, '高一数学立体几何初步讲义·例题'))
    n_ex = len(out)
    # --- partD: 26 模拟题 ---
    s = BeautifulSoup(open(base + 'partD.html', encoding='utf-8').read(), 'html.parser')
    probs = s.find_all(class_='prob')
    sols = s.find_all(class_='sol')
    coms = s.find_all(class_='comment')
    log('  liti partD: probs=%d sols=%d comments=%d' % (len(probs), len(sols), len(coms)))
    txt = s.get_text('\n')
    idxs = [m.start() for m in re.finditer(r'参考答案', txt)]
    ans_items = []
    if len(idxs) >= 1:
        asec = txt[idxs[-1]:]
        ans_items = split_numbered(asec)
        log('  liti partD answer entries parsed: %d' % len(ans_items))
    sol_iter = iter(sols)
    com_iter = iter(coms)
    for i, p in enumerate(probs, 1):
        ptext = flat(p)
        m = re.match(r'^(\d+)[.．、]\s*(?:（模拟题）\s*)?(.*)$', ptext, re.S)
        body = m.group(2) if m else ptext
        opts = [flat(o) for o in p.find_all(class_='opt')]
        stem, o2 = (body, opts) if opts else split_options(body)
        if o2:
            opts = o2
        if i <= 8:
            typ, ans, ana = '单选', '', ''
        elif i <= 14:
            typ, ans, ana = '填空', '', ''
        else:
            typ = '解答'
            sol = next(sol_iter, None)
            com = next(com_iter, None)
            ans = flat(sol) if sol else ''
            ana = flat(com) if com else ''
        if i <= 14:
            for num, ab in ans_items:
                if num == str(i):
                    ab = re.sub(r'^答案[：:]\s*', '', ab)
                    if i <= 8:
                        a, an = parse_choice_answer(ab)
                        ans, ana = a, an
                    else:
                        mm = re.match(r'^(.*?)[。.]\s*(.*)$', ab, re.S)
                        ans = mm.group(1).strip() if mm else ab
                        ana = mm.group(2).strip() if mm else ''
                    break
        out.append(mk('', '数学', '立体几何初步 · 配套模拟题', typ, stem, opts, ans, ana,
                      '高一数学立体几何初步·配套模拟题26道'))
    for i, q in enumerate(out, 1):
        q['id'] = 'LITI-%04d' % i
    log('  liti: 例题=%d 模拟题=%d total=%d' % (n_ex, len(probs), len(out)))
    return out

# ================= 4. chem-xb1-ch3 (150 练习 + 32 例题) =================
def _chem_answers_from_container(cont):
    """Return answer entries as an ORDERED list [(num, body)].
    Numbers restart per 考点, so a dict would silently drop earlier groups."""
    if cont is None:
        return []
    t = clean(cont)
    return split_numbered(t)

def _chem_qnum(text):
    m = re.match(r'^(?:基础|中档|较难|高考真题级)?\s*(\d+(?:-\d+)?)[.．、]', text)
    return m.group(1) if m else None

def _chem_fill(body, opts):
    """Parse a chem answer body into (answer, analysis)."""
    if opts:
        return parse_choice_answer(body)
    mm = re.match(r'^(.*?)[。.]\s*(.*)$', body, re.S)
    if mm:
        return mm.group(1).strip(), mm.group(2).strip()
    return body, ''

def parse_chem():
    out = []
    base = WS + '/chem-xuanbi1-ch3/parts/'
    # ---- part1: 36 即时练 + 7 例题 ----
    s = BeautifulSoup(open(base + 'part1.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs = []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if '考点' in t:
                cur_kp = t
        elif cls == 'c1-q':
            qs.append({'kp': cur_kp, 'text': flat(el)})
    ans_list = _chem_answers_from_container(s.find(class_='c1-ans'))
    log('  chem p1: q=%d ans_entries=%d' % (len(qs), len(ans_list)))
    for i, q in enumerate(qs):
        stem, opts = split_options(re.sub(r'^\d+[.．、]\s*', '', q['text']))
        typ = '单选' if opts else ('填空' if '______' in stem or '填' in stem else '解答')
        ans, ana = '', ''
        if i < len(ans_list):
            ans, ana = _chem_fill(ans_list[i][1], opts)
        out.append(mk('', '化学', '第一节 电离平衡 · ' + q['kp'], typ, stem, opts, ans, ana,
                      '化学选必一第三章·第一节即时练'))
    for e, sol in zip(s.find_all(class_='c1-ex'), s.find_all(class_='c1-sol')):
        t = flat(e)
        stem = re.sub(r'^例\s*\d+\s*', '', t)
        out.append(mk('', '化学', '第一节 电离平衡 · 例题', '解答', stem, [], flat(sol), '',
                      '化学选必一第三章·第一节例题'))
    # ---- part2: 34 即时练 + 7 例题 ----
    s = BeautifulSoup(open(base + 'part2.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs = []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if '考点' in t:
                cur_kp = t
        elif cls == 'c2-q':
            qs.append({'kp': cur_kp, 'text': flat(el)})
    ans_divs = s.find_all(class_='c2-ans')
    seen = {}
    ans_order = []
    for a in ans_divs:
        t = flat(a)
        m = re.match(r'^(\d+)[.．、]\s*(.*)$', t, re.S)
        if not m:
            continue
        key = (m.group(1), m.group(2)[:60])
        if key in seen:
            continue
        seen[key] = True
        ans_order.append((m.group(1), m.group(2)))
    log('  chem p2: q=%d ans_divs=%d deduped=%d' % (len(qs), len(ans_divs), len(ans_order)))
    groups = []
    for num, body in ans_order:
        if num == '1':
            groups.append([])
        if groups:
            groups[-1].append((num, body))
    from collections import Counter as _C
    kp_counts = list(_C(q['kp'] for q in qs).items())
    log('  chem p2 answer groups: %s (kp question groups: %s)' % ([len(g) for g in groups], [c for _, c in kp_counts]))
    gidx = {}
    qg = []
    for q in qs:
        if q['kp'] not in gidx:
            gidx[q['kp']] = len(gidx)
        qg.append((gidx[q['kp']], _chem_qnum(q['text'])))
    for (gi, num), q in zip(qg, qs):
        body = ''
        if gi < len(groups):
            for n2, b2 in groups[gi]:
                if n2 == num:
                    body = b2
                    break
        stem, opts = split_options(re.sub(r'^(?:基础|中档|较难|高考真题级)?\s*\d+[.．、]\s*', '', q['text']))
        typ = '单选' if opts else ('填空' if '______' in stem else '解答')
        ans, ana = _chem_fill(body, opts) if body else ('', '')
        out.append(mk('', '化学', '第二节 水的电离和溶液的pH · ' + q['kp'], typ, stem, opts, ans, ana,
                      '化学选必一第三章·第二节即时练'))
    for e in s.find_all(class_='c2-eg'):
        t = flat(e)
        stem = re.sub(r'^例\s*\d+\s*', '', t)
        parts = re.split(r'解[：:]\s*', stem, maxsplit=1)
        st, so = (parts[0], parts[1]) if len(parts) == 2 else (stem, '')
        out.append(mk('', '化学', '第二节 水的电离和溶液的pH · 例题', '解答', st, [], so, '',
                      '化学选必一第三章·第二节例题'))
    # ---- part3: 33 即时练 (c3-prac x3) + 6 例题 ----
    s = BeautifulSoup(open(base + 'part3.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    pqs = []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if '考点' in t:
                cur_kp = t
        elif cls == 'c3-prac':
            for num, body in split_numbered(clean(el)):
                pqs.append({'kp': cur_kp, 'num': num, 'text': body})
    ans_list3 = _chem_answers_from_container(s.find(class_='c3-answers'))
    log('  chem p3: q=%d ans_entries=%d' % (len(pqs), len(ans_list3)))
    for i, q in enumerate(pqs):
        stem, opts = split_options(q['text'])
        typ = '单选' if opts else ('填空' if '______' in stem else '解答')
        ans, ana = _chem_fill(ans_list3[i][1], opts) if i < len(ans_list3) else ('', '')
        out.append(mk('', '化学', '第三节 盐类的水解 · ' + q['kp'], typ, stem, opts, ans, ana,
                      '化学选必一第三章·第三节即时练'))
    for e in s.find_all(class_='c3-ex'):
        t = flat(e)
        parts = re.split(r'解[：:]\s*', t, maxsplit=1)
        st = re.sub(r'^例题\s*\d+（[^）]*）\s*', '', parts[0])
        so = parts[1] if len(parts) == 2 else ''
        com = e.find(class_='c3-comment')
        ana = flat(com) if com else ''
        out.append(mk('', '化学', '第三节 盐类的水解 · 例题', '解答', st, [], so, ana,
                      '化学选必一第三章·第三节例题'))
    # ---- part4: 24 针对性练习 + 6 例题 ----
    s = BeautifulSoup(open(base + 'part4.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs = []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if '考点' in t:
                cur_kp = t
        elif cls == 'c4-prac':
            qs.append({'kp': cur_kp, 'text': flat(el)})
    ans4 = []
    for a in s.find_all(class_='c4-ans'):
        t = flat(a)
        if t.startswith('考点'):
            continue
        m = re.match(r'^(\d+)[.．、]\s*(.*)$', t, re.S)
        if m:
            ans4.append((m.group(1), m.group(2)))
    log('  chem p4: q=%d ans=%d' % (len(qs), len(ans4)))
    groups4 = []
    for num, body in ans4:
        if num == '1':
            groups4.append([])
        if groups4:
            groups4[-1].append((num, body))
    # part4 has no 考点 headings: group by number restart (1..12, 1..12)
    qg = []
    gi = -1
    for q in qs:
        n = _chem_qnum(q['text'])
        if n == '1':
            gi += 1
        qg.append((gi, n))
    for (gi, num), q in zip(qg, qs):
        body = ''
        if 0 <= gi < len(groups4):
            for n2, b2 in groups4[gi]:
                if n2 == num:
                    body = b2
                    break
        stem, opts = split_options(re.sub(r'^(?:基础|中档|较难|高考真题级)?\s*\d+[.．、]\s*', '', q['text']))
        typ = '单选' if opts else ('填空' if '______' in stem else '解答')
        ans, ana = _chem_fill(body, opts) if body else ('', '')
        out.append(mk('', '化学', '第四节 沉淀溶解平衡 · ' + q['kp'], typ, stem, opts, ans, ana,
                      '化学选必一第三章·第四节针对性练习'))
    for e, sol in zip(s.find_all(class_='c4-ex'), s.find_all(class_='c4-sol')):
        t = flat(e)
        stem = re.sub(r'^例\s*\d+\s*', '', t)
        out.append(mk('', '化学', '第四节 沉淀溶解平衡 · 例题', '解答', stem, [], flat(sol), '',
                      '化学选必一第三章·第四节例题'))
    # ---- part5: 23 针对性练习 + 6 实验专题例题 ----
    s = BeautifulSoup(open(base + 'part5.html', encoding='utf-8').read(), 'html.parser')
    cur_exp = ''
    qs = []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3', 'h4', 'h5'):
            t = el.get_text(' ', strip=True)
            if '实验' in t:
                cur_exp = t
        elif cls == 'c5-q':
            qs.append({'exp': cur_exp, 'text': flat(el)})
    ans_list5 = _chem_answers_from_container(s.find(class_='c5-ans'))
    log('  chem p5: q=%d ans_entries=%d' % (len(qs), len(ans_list5)))
    for i, q in enumerate(qs):
        stem, opts = split_options(re.sub(r'^\d+-\d+[.．、]\s*', '', q['text']))
        typ = '单选' if opts else ('填空' if '______' in stem else '解答')
        ans, ana = _chem_fill(ans_list5[i][1], opts) if i < len(ans_list5) else ('', '')
        out.append(mk('', '化学', '章末实验专题 · ' + q['exp'], typ, stem, opts, ans, ana,
                      '化学选必一第三章·章末实验专题练习'))
    # c5-exp blocks are 实验步骤说明 (目的/器材/步骤), not questions -> excluded
    log('  chem p5: skipped %d c5-exp procedure blocks (not questions)'
        % len(s.find_all(class_='c5-exp')))
    for i, q in enumerate(out, 1):
        q['id'] = 'CHEM-XB1CH3-%04d' % i
    return out

# ================= 5. english-g7 (282 练习 + 217 例句) =================
def _eng_type(stem, opts):
    if opts:
        return '单选'
    if '改错' in stem or '错处' in stem:
        return '改错'
    if '改写' in stem or '改为' in stem or '改成' in stem:
        return '句型转换'
    if '翻译' in stem or '完成句子' in stem:
        return '完成句子'
    return '填空'

def _eng_fill(body, opts):
    if opts:
        return parse_choice_answer(body)
    mm = re.match(r'^(.*?)[。.]\s*(.*)$', body, re.S)
    if mm:
        return mm.group(1).strip(), mm.group(2).strip()
    return body, ''

def parse_english():
    out = []
    base = WS + '/english-g7-grammar/parts/'
    # ---- part1: 68 prac li + 68 answers; 52 例句 ----
    s = BeautifulSoup(open(base + 'part1.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    prac, exs = [], []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3', 'h4'):
            t = el.get_text(' ', strip=True)
            if '知识点' in t:
                cur_kp = t
        elif cls == 'p1-prac-list':
            for li in el.find_all('li'):
                prac.append({'kp': cur_kp, 'text': flat(li)})
        elif cls == 'p1-ex':
            exs.append({'kp': cur_kp, 'el': el})
    ans1 = []
    for ol in s.find_all(class_='p1-ans-list'):
        for li in ol.find_all('li'):
            ans1.append(flat(li))
    log('  eng p1: prac=%d ans=%d ex=%d' % (len(prac), len(ans1), len(exs)))
    for i, q in enumerate(prac):
        stem, opts = split_options(q['text'])
        ans, ana = _eng_fill(ans1[i], opts) if i < len(ans1) else ('', '')
        out.append(mk('', '英语', '第一篇 词类基础 · ' + q['kp'], _eng_type(stem, opts),
                      stem, opts, ans, ana, '初一英语纯语法·第一篇即时练'))
    for e in exs:
        en = flat(e['el'].find(class_='p1-ex-en'))
        zh = flat(e['el'].find(class_='p1-ex-zh'))
        an = flat(e['el'].find(class_='p1-ex-an'))
        out.append(mk('', '英语', '第一篇 词类基础 · ' + e['kp'], '例句', en, [], zh, an,
                      '初一英语纯语法·第一篇例句精析'))
    # ---- part2: 48 q + 48 a; 37 例句 ----
    s = BeautifulSoup(open(base + 'part2.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs, egs = [], []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if '知识点' in t:
                cur_kp = t
        elif cls == 'p2-q':
            qs.append({'kp': cur_kp, 'el': el})
        elif cls == 'p2-eg':
            egs.append({'kp': cur_kp, 'el': el})
    ans2 = _chem_answers_from_container(None)
    for cont in s.find_all(class_='p2-ans'):
        ans2.extend(_chem_answers_from_container(cont))
    # cross-check: inline p2-a letters must match the container answers' letters
    letters = [flat(a) for a in s.find_all(class_='p2-a')]
    mismatch = 0
    for i, (num, body) in enumerate(ans2):
        if i < len(letters) and len(letters[i]) == 1 and letters[i] in 'ABCD':
            m = re.match(r'^([A-D])', body)
            if not m or m.group(1) != letters[i]:
                mismatch += 1
    if mismatch:
        log('  eng p2: WARNING letter mismatch vs p2-a: %d' % mismatch)
    log('  eng p2: q=%d ans=%d eg=%d' % (len(qs), len(ans2), len(egs)))
    for i, q in enumerate(qs):
        el = q['el']
        tag = el.find(class_='p2-tag')
        tag_t = flat(tag) if tag else ''
        text = flat(el)
        if tag_t:
            text = text.replace(tag_t, '', 1).strip()
        text = re.sub(r'^\d+[.．、]\s*', '', text)
        opts_el = el.find(class_='p2-opts')
        opts = [flat(d) for d in opts_el.find_all('div')] if opts_el else []
        stem, o2 = (text, opts) if opts else split_options(text)
        if o2:
            opts = o2
        ans, ana = _eng_fill(ans2[i][1], opts) if i < len(ans2) else ('', '')
        out.append(mk('', '英语', '第二篇 be动词与基本句型 · ' + q['kp'], _eng_type(stem, opts),
                      stem, opts, ans, ana, '初一英语纯语法·第二篇即时练'))
    for e in egs:
        en = flat(e['el'].find(class_='p2-en'))
        zh = flat(e['el'].find(class_='p2-cn'))
        an = flat(e['el'].find(class_='p2-an'))
        out.append(mk('', '英语', '第二篇 be动词与基本句型 · ' + e['kp'], '例句', en, [], zh, an,
                      '初一英语纯语法·第二篇例句精析'))
    # ---- part3: 27 ex-q + 27 answers; 24 例句 ----
    s = BeautifulSoup(open(base + 'part3.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs, exs = [], []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if '知识点' in t or re.match(r'^\d+[.．、]', t):
                cur_kp = t
        elif cls == 'p3-ex-q':
            qs.append({'kp': cur_kp, 'text': flat(el)})
        elif cls == 'p3-ex-item':
            exs.append({'kp': cur_kp, 'el': el})
    ans3 = []
    for ol in s.find_all(class_='p3-ans-list'):
        for li in ol.find_all('li'):
            ans3.append(flat(li))
    log('  eng p3: q=%d ans=%d ex=%d' % (len(qs), len(ans3), len(exs)))
    for i, q in enumerate(qs):
        stem, opts = split_options(q['text'])
        ans, ana = _eng_fill(ans3[i], opts) if i < len(ans3) else ('', '')
        out.append(mk('', '英语', '第三篇 一般现在时 · ' + q['kp'], _eng_type(stem, opts),
                      stem, opts, ans, ana, '初一英语纯语法·第三篇即时练'))
    for e in exs:
        en = flat(e['el'].find(class_='p3-en'))
        zh = flat(e['el'].find(class_='p3-cn'))
        an = flat(e['el'].find(class_='p3-an'))
        out.append(mk('', '英语', '第三篇 一般现在时 · ' + e['kp'], '例句', en, [], zh, an,
                      '初一英语纯语法·第三篇例句精析'))
    # ---- part4: 22 q; 18 例句 ----
    s = BeautifulSoup(open(base + 'part4.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs, egs = [], []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3', 'h4'):
            t = el.get_text(' ', strip=True)
            if '知识点' in t or '现在进行时' in t:
                cur_kp = t
        elif cls == 'p4-q':
            qs.append({'kp': cur_kp, 'el': el})
        elif cls == 'p4-eg':
            egs.append({'kp': cur_kp, 'el': el})
    ans4 = []
    for a in s.find_all(class_='p4-ans'):
        t = flat(a)
        if re.match(r'^[一二三四五六]、', t):
            continue
        t = re.sub(r'^\d+[.．、]\s*', '', t)
        ans4.append(t)
    log('  eng p4: q=%d ans=%d eg=%d' % (len(qs), len(ans4), len(egs)))
    for i, q in enumerate(qs):
        el = q['el']
        text = flat(el)
        text = re.sub(r'^(基础|进阶)\s*\d+[.．、]\s*', '', text)
        opts_el = el.find(class_='p4-opts')
        opts = [flat(d) for d in opts_el.find_all('div')] if opts_el else []
        stem, o2 = (text, opts) if opts else split_options(text)
        if o2:
            opts = o2
        ans, ana = _eng_fill(ans4[i], opts) if i < len(ans4) else ('', '')
        out.append(mk('', '英语', '第四篇 现在进行时 · ' + q['kp'], _eng_type(stem, opts),
                      stem, opts, ans, ana, '初一英语纯语法·第四篇即时练'))
    for e in egs:
        en = flat(e['el'].find(class_='p4-en'))
        zh = flat(e['el'].find(class_='p4-cn'))
        an = flat(e['el'].find(class_='p4-an'))
        out.append(mk('', '英语', '第四篇 现在进行时 · ' + e['kp'], '例句', en, [], zh, an,
                      '初一英语纯语法·第四篇例句精析'))
    # ---- part5: 24 q; 18 例句 ----
    s = BeautifulSoup(open(base + 'part5.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs, exs = [], []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if t.strip():
                cur_kp = t
        elif cls == 'p5-q':
            qs.append({'kp': cur_kp, 'text': flat(el)})
        elif cls == 'p5-ex':
            exs.append({'kp': cur_kp, 'el': el})
    ans_list5 = _chem_answers_from_container(s.find(class_='p5-ans'))
    log('  eng p5: q=%d ans=%d ex=%d' % (len(qs), len(ans_list5), len(exs)))
    for i, q in enumerate(qs):
        stem, opts = split_options(re.sub(r'^\d+[.．、]\s*', '', q['text']))
        ans, ana = _eng_fill(ans_list5[i][1], opts) if i < len(ans_list5) else ('', '')
        out.append(mk('', '英语', '第五篇 一般过去时 · ' + q['kp'], _eng_type(stem, opts),
                      stem, opts, ans, ana, '初一英语纯语法·第五篇即时练'))
    for e in exs:
        en = flat(e['el'].find(class_='p5-en'))
        zh = flat(e['el'].find(class_='p5-zh'))
        an = flat(e['el'].find(class_='p5-an'))
        out.append(mk('', '英语', '第五篇 一般过去时 · ' + e['kp'], '例句', en, [], zh, an,
                      '初一英语纯语法·第五篇例句精析'))
    # ---- part6: 93 qs (28 ol) + answers; 68 例句 ----
    s = BeautifulSoup(open(base + 'part6.html', encoding='utf-8').read(), 'html.parser')
    cur_kp = ''
    qs, exs = [], []
    for el in s.find_all(True):
        cls = (el.get('class') or [''])[0]
        if el.name in ('h2', 'h3'):
            t = el.get_text(' ', strip=True)
            if '知识点' in t:
                cur_kp = t
        elif cls == 'p6-qs':
            for li in el.find_all('li'):
                qs.append({'kp': cur_kp, 'text': flat(li)})
        elif cls == 'p6-ex':
            exs.append({'kp': cur_kp, 'el': el})
    ans6 = []
    for ol in s.find_all(class_='p6-ans-list'):
        for li in ol.find_all('li'):
            ans6.append(flat(li))
    log('  eng p6: q=%d ans=%d ex=%d' % (len(qs), len(ans6), len(exs)))
    for i, q in enumerate(qs):
        stem, opts = split_options(q['text'])
        ans, ana = _eng_fill(ans6[i], opts) if i < len(ans6) else ('', '')
        out.append(mk('', '英语', '第六篇 情态动词与高频句型 · ' + q['kp'], _eng_type(stem, opts),
                      stem, opts, ans, ana, '初一英语纯语法·第六篇即时练'))
    for e in exs:
        en = flat(e['el'].find(class_='p6-en'))
        zh = flat(e['el'].find(class_='p6-cn'))
        an = flat(e['el'].find(class_='p6-an'))
        out.append(mk('', '英语', '第六篇 情态动词与高频句型 · ' + e['kp'], '例句', en, [], zh, an,
                      '初一英语纯语法·第六篇例句精析'))
    for i, q in enumerate(out, 1):
        q['id'] = 'ENG-G7-%04d' % i
    return out

# ================= 6. sim-sets (20) =================
def parse_sim():
    s = BeautifulSoup(open(GOAL + '/files/sim-sets-weekend/仿制新题-第一套第二套-周末练习.html',
                           encoding='utf-8').read(), 'html.parser')
    out = []
    ans_map = {}
    for p in s.find_all('p'):
        key = p.find(class_='key')
        if key:
            t = flat(p)
            m = re.match(r'^(SIM-\d+)\s*答案[：:]\s*(.*)$', t, re.S)
            if m:
                ans_map[m.group(1)] = m.group(2)
    anss = [flat(a) for a in s.find_all(class_='ans')]
    log('  sim: key-answers=%d ans-blocks=%d' % (len(ans_map), len(anss)))
    for q in s.find_all('div', class_='q'):
        h = q.find('h3')
        if not h:
            continue
        ht = flat(h)
        m = re.match(r'^(SIM-\d+)', ht)
        if not m:
            continue
        sid = m.group(1)
        tag = q.find(class_='tag')
        tag_t = flat(tag) if tag else ''
        paras = [flat(p) for p in q.find_all('p')]
        stem = ' '.join(paras).strip()
        stem, opts = split_options(stem)
        idx = int(sid.split('-')[1]) - 1
        ana = anss[idx] if idx < len(anss) else ''
        ana = re.sub(r'^解析[：:]\s*', '', ana)
        n = int(sid.split('-')[1])
        suite = '第一套' if n <= 10 else '第二套'
        out.append(mk(sid, '物理', '电流与电阻 · 仿制新题' + suite, '解答',
                      stem, opts, ans_map.get(sid, ''), ana,
                      '仿制新题·周末练习' + suite + '（原型 ' + tag_t + '）'))
    return out

# ================= 7. vector-bank (119) =================
def parse_vector():
    data = json.load(open(GOAL + '/question-bank/data/questions.json', encoding='utf-8'))
    out = []
    for q in data:
        out.append(mk(q['id'], '物理', q.get('point_l1', '') or q.get('book', ''),
                      q.get('type', '单选'), q.get('stem', ''), q.get('options', []),
                      q.get('answer', ''), q.get('analysis', ''),
                      '向量题库·《吃透：%s》%s' % (q.get('book', ''), q.get('source_label', ''))))
    log('  vector: %d' % len(out))
    return out

# ================= 8. chitoh (dedupe against vector-bank) =================
def parse_chitoh(vb_items):
    vb_keys = set()
    for q in vb_items:
        vb_keys.add(norm_key(q['stem'])[:60])
        vb_keys.add(norm_key(q['stem'])[:40])

    def is_dup(stem):
        n = norm_key(stem)
        if not n:
            return True
        for L in (60, 40, 30):
            if n[:L] in vb_keys:
                return True
        for k in vb_keys:
            if len(k) >= 25 and (k[:25] in n or n[:25] in k):
                return True
        return False

    out = []
    pdf_packs = []
    for fname, book, srcname in [
            ('chitoh-current-and-steady-current', '电流与恒定电流', '《吃透：电流与恒定电流》'),
            ('chitoh-resistance-and-law', '电阻与电阻定律', '《吃透：电阻与电阻定律》')]:
        s = BeautifulSoup(open(GOAL + '/files/%s/.src/index.html' % fname, encoding='utf-8').read(),
                          'html.parser')
        cands = []  # (stem, opts, ans, ana, kind, origin)
        for e in s.find_all(class_='ex'):
            t = flat(e)
            parts = re.split(r'解[：:]\s*', t, maxsplit=1)
            stem = re.sub(r'^例\s*\d+[.、．]?\s*', '', parts[0])
            stem = re.sub(r'^例题\s*\d+（[^）]*）\s*', '', stem)
            stem = re.sub(r'^实验题\s*\d+（[^）]*）\s*', '', stem)
            stem = re.sub(r'^（[^）]{2,20}）\s*', '', stem)
            sol = parts[1] if len(parts) == 2 else ''
            pm = re.split(r'【点评】|点评[：:]', sol, maxsplit=1)
            sol_main, comment = (pm[0], pm[1]) if len(pm) == 2 else (sol, '')
            stem2, opts = split_options(stem)
            cands.append((stem2, opts, sol_main, comment, '例题', 'ex'))
        for cls in ('train', 'tr'):
            for e in s.find_all(class_=cls):
                t = flat(e)
                pieces = re.split(r'训练\s*\d+-\d+\s*(?:【[^】]*】)?\s*[：:]?\s*', t)
                for piece in pieces[1:]:
                    piece = piece.strip()
                    if len(piece) < 8:
                        continue
                    stem2, opts = split_options(piece)
                    cands.append((stem2, opts, '', '', '场景训练', 'train'))
        txt = s.get_text('\n')
        mi = txt.find('概念自测')
        if mi >= 0:
            sec = txt[mi:mi + 3000]
            for mm in re.finditer(r'(?:^|\n)\s*(\d+)[.．、]\s*([^\n]{10,200})', sec):
                cands.append((mm.group(2).strip(), [], '', '', '概念自测', 'zice'))
        import difflib
        n_dup = 0
        n_frag = 0
        new_items = []
        for stem, opts, ans, ana, kind, origin in cands:
            if ('参考解答' in stem or '（续）' in stem[:25] or stem.startswith('设问：') or
                    (origin == 'ex' and re.match(r'^[（(]\d+[）)]', stem))):
                n_frag += 1
                log('  chitoh %s: skip fragment: %s' % (book, stem[:50]))
                continue
            if is_dup(stem):
                n_dup += 1
                continue
            # second pass: longest common block after stripping the shared
            # 自测 boilerplate (tables are condensed in the vector bank, so
            # plain ratios fail; distinct questions share at most ~7 chars)
            n2 = norm_key(stem)
            boiler = '判断正误并说明理由错的须说出正确的说法'
            if n2.startswith(boiler):
                n2 = n2[len(boiler):]
            best = 0
            best_id = ''
            for q in vb_items:
                qn = norm_key(q['stem'])
                if qn.startswith(boiler):
                    qn = qn[len(boiler):]
                m = difflib.SequenceMatcher(None, n2, qn).find_longest_match(0, len(n2), 0, len(qn))
                if m.size > best:
                    best, best_id = m.size, q['id']
            if best >= 25:
                n_dup += 1
                log('  chitoh %s: longest-match dup %d chars -> %s: %s' % (book, best, best_id, stem[:40]))
                continue
            # third pass: full-stem similarity (distinct questions in the
            # vector bank reach at most 0.72, so 0.85 is a safe threshold)
            best_r = 0.0
            best_rid = ''
            for q in vb_items:
                r = difflib.SequenceMatcher(None, n2, norm_key(q['stem'])).ratio()
                if r > best_r:
                    best_r, best_rid = r, q['id']
            if best_r >= 0.85:
                n_dup += 1
                log('  chitoh %s: ratio dup %.2f -> %s: %s' % (book, best_r, best_rid, stem[:40]))
                continue
            new_items.append((stem, opts, ans, ana, kind))
        for stem, opts, ans, ana, kind in new_items:
            out.append(mk('', '物理', book + ' · ' + kind, '单选' if opts else '解答',
                          stem, opts, ans, ana, srcname + '·' + kind))
        log('  chitoh %s: candidates=%d dup_in_vector=%d fragments=%d new=%d' %
            (book, len(cands), n_dup, n_frag, len(new_items)))
        pdf_packs.append({'kind': 'pdf-pack', 'subject': '物理', 'chapter': book,
                          'title': srcname + '（讲义 PDF，例题与训练已入向量题库）',
                          'file': 'your_files/%s/%s.pdf' % (fname, fname),
                          'count': 0})
    for i, q in enumerate(out, 1):
        q['id'] = 'CHITOH-%04d' % i
    return out, pdf_packs

# ================= main =================
# Delivery layout (per 2026-12-08 direction):
# - builtin: vector-bank.json stays in www/data/questions/ (bundled with the App)
# - downloadable: the other 6 packages go to app/packages/ (repo, outside www/),
#   fetched at runtime from raw.githubusercontent.com
# - pending: english-g7.json is built into app/packages/ but NOT listed in any
#   manifest until the user approves it
# - manifests: full download list at app/packages/manifest.json;
#   slim builtin-only list at www/data/questions/manifest.json (read at startup)
PKGDIR = GOAL + '/app/packages'
RAW_BASE = 'https://raw.githubusercontent.com/frankieleung-cdudjf/tifen-review-app/main/packages/'
os.makedirs(PKGDIR, exist_ok=True)

def dump(name, items, destdir):
    p = os.path.join(destdir, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
    return p, os.path.getsize(p)

def pkg_entry(fname, title, subj, chap, count, nbytes, pdfpacks, downloadable):
    return {'id': fname[:-5], 'title': title, 'subject': subj, 'chapter': chap,
            'count': count, 'structured': count, 'pdfPacks': pdfpacks,
            'file': ('packages/' + fname) if downloadable else ('questions/' + fname),
            'bytes': nbytes,
            'downloadUrl': (RAW_BASE + fname) if downloadable else None}

def main():
    results = {}
    specs = [
        # fname, parser, title, subject, chapter, downloadable?
        ('math-xuanbi1.json', parse_math_xuanbi1, '数学选必一三章配套练习', '数学', '第一章~第三章', True),
        ('distance-5.json', parse_distance5, '空间距离五种情形配套练习', '数学', '空间距离五种情形', True),
        ('liti-geometry-26.json', parse_liti, '高一立体几何初步模拟题+例题', '数学', '立体几何初步', True),
        ('chem-xb1-ch3.json', parse_chem, '化学选必一第三章练习', '化学', '第三章 水溶液中的离子反应与平衡', True),
        ('english-g7.json', parse_english, '初一英语纯语法练习', '英语', '第一篇~第六篇', 'pending'),
        ('sim-sets.json', parse_sim, '仿制新题两套', '物理', '电流与电阻', True),
        ('vector-bank.json', parse_vector, '向量题库', '物理', '电流与恒定电流 / 电阻与电阻定律', False),
    ]
    vb_items = None
    for fname, fn, title, subj, chap, dl in specs:
        log('== %s' % title)
        items = fn()
        if fname == 'vector-bank.json':
            vb_items = items
        destdir = OUTDIR if dl is False else PKGDIR
        p, nbytes = dump(fname, items, destdir)
        results[fname] = {'title': title, 'subject': subj, 'chapter': chap,
                          'count': len(items), 'bytes': nbytes, 'dl': dl}
        log('  -> %s : %d items, %d bytes' % (p, len(items), nbytes))
    log('== chitoh（与向量题库去重）')
    ch_items, packs = parse_chitoh(vb_items)
    p, nbytes = dump('chitoh.json', ch_items, PKGDIR)
    results['chitoh.json'] = {'title': '两份《吃透》讲义例题与训练（已并入向量题库）', 'subject': '物理',
                              'chapter': '电流与恒定电流 / 电阻与电阻定律',
                              'count': len(ch_items), 'bytes': nbytes, 'dl': True}
    log('  -> %s : %d items, %d bytes' % (p, len(ch_items), nbytes))
    for pk in packs:
        pk['note'] = '套卷PDF，需走阅读器打开（PDF 尚未拷入 App 包内，当前仅记来源路径）'
    builtin = [pkg_entry(f, r['title'], r['subject'], r['chapter'], r['count'], r['bytes'],
                         2 if f == 'chitoh.json' else 0, False)
               for f, r in results.items() if r['dl'] is False]
    downloadable = [pkg_entry(f, r['title'], r['subject'], r['chapter'], r['count'], r['bytes'],
                              2 if f == 'chitoh.json' else 0, True)
                    for f, r in results.items() if r['dl'] is True]
    built_at = __import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    total_struct = sum(r['count'] for r in results.values() if r['dl'] != 'pending')
    manifest = {'builtin': builtin, 'downloadable': downloadable,
                'pdfPacks': packs,
                'totalStructured': total_struct,
                'totalPdfPacks': len(packs),
                'builtAt': built_at}
    mp_full = os.path.join(PKGDIR, 'manifest.json')
    with open(mp_full, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    log('full manifest -> %s (%d bytes)' % (mp_full, os.path.getsize(mp_full)))
    slim = {'builtin': builtin, 'downloadable': [], 'pdfPacks': [],
            'totalStructured': sum(r['count'] for r in results.values() if r['dl'] is False),
            'totalPdfPacks': 0, 'builtAt': built_at,
            'downloadManifestUrl': RAW_BASE + 'manifest.json'}
    mp_slim = os.path.join(OUTDIR, 'manifest.json')
    with open(mp_slim, 'w', encoding='utf-8') as f:
        json.dump(slim, f, ensure_ascii=False, indent=1)
    log('slim manifest -> %s (%d bytes)' % (mp_slim, os.path.getsize(mp_slim)))
    # validate everything written
    for fname, r in results.items():
        d = OUTDIR if r['dl'] is False else PKGDIR
        json.load(open(os.path.join(d, fname), encoding='utf-8'))
    json.load(open(mp_full, encoding='utf-8'))
    json.load(open(mp_slim, encoding='utf-8'))
    log('all JSON files validate OK')
    for fname, r in results.items():
        d = OUTDIR if r['dl'] is False else PKGDIR
        items = json.load(open(os.path.join(d, fname), encoding='utf-8'))
        no_ans = sum(1 for q in items if not q['answer'])
        no_stem = sum(1 for q in items if not q['stem'])
        no_ana = sum(1 for q in items if not q['analysis'])
        log('  QC %s: n=%d empty_answer=%d empty_stem=%d empty_analysis=%d'
            % (fname, len(items), no_ans, no_stem, no_ana))

if __name__ == '__main__':
    main()
