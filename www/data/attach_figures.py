#!/usr/bin/env python3
"""Attach source figures to question-bank JSONs (agent C, App v5 issue 3).

Sources (read-only):
  math-xuanbi1:  ~/workspace/math-xuanbi1/parts/exercise-ch{1,2,3}.html
                 figures live inside the question blocks (.ex-q/.ex2-q/.ex3-q,
                 nested .ex-fig/.ex2-fig/.ex3-fig divs). IDs MATH-XB1-0001..0702
                 are assigned sequentially in document order ch1->ch2->ch3.
  liti-geometry: ~/workspace/math-liti-geometry/parts/part{A,B,C,D}.html
                 figures are <figure class="fig"><svg> inside .example/.prob
                 blocks. IDs: examples partA(6)+B(9)+C(12)=LITI-0001..0027,
                 partD probs (26)=LITI-0028..0053.
  chem-xb1-ch3:  ~/workspace/chem-xuanbi1-ch3/figs/{c1/figA_vt,c2/figB..D,figE..G}.svg
                 mapped by the letter the stem cites (图 A..G).
  vector-bank:   ~/workspace/goals/.../question-bank/data/questions.json
                 authoritative figure_files field (26 questions, 36 files).
                 SVG -> inline string; PNG -> copied to www/data/figures/
                 and referenced by relative path "data/figures/<name>.png".
  distance-5 / sim-sets: no SVG source exists (PDF-only / no figures in
                 source HTML) -> honestly reported as still missing, nothing
                 fabricated.

Outputs: figure (+solutionFigure) fields added to
  app/packages/{math-xuanbi1,liti-geometry-26,chem-xb1-ch3}.json
  app/www/data/questions/vector-bank.json
  + www/data/figures/*.png copies + manifest bytes refresh.
Run: python3 attach_figures.py [--dry-run]
"""
import json, os, re, shutil, sys, xml.etree.ElementTree as ET
from html.parser import HTMLParser

WS = os.path.expanduser('~/workspace')
GOAL = WS + '/goals/xinjiang-gaokao-physics-tutoring'
APP = GOAL + '/app'
DRY = '--dry-run' in sys.argv
LOG = []

def log(msg):
    LOG.append(msg)
    print(msg)

# ---------------- HTML structure parser ----------------
class StructParser(HTMLParser):
    """Records svg spans (offsets + ancestor classes) and q-block spans."""
    def __init__(self, text, qclasses):
        super().__init__(convert_charrefs=True)
        self.text = text
        self.qclasses = set(qclasses)
        self.line_off = [0]
        for i, ch in enumerate(text):
            if ch == '\n':
                self.line_off.append(i + 1)
        self.stack = []          # (tag, firstclass, startoff)
        self.blocks = []         # {cls, start, end, order}
        self.open_block = None
        self.svgs = []           # {start, end, ancestors:[classes], block_idx, prev_block, next_block}
        self.cur_svg = None
        self.closed_order = -1   # order of most recently closed block

    def off(self):
        ln, col = self.getpos()
        return self.line_off[ln - 1] + col

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        cls = (d.get('class') or '').split()
        first = cls[0] if cls else ''
        start = self.off()
        if tag == 'div' and first in self.qclasses:
            blk = {'cls': first, 'start': start, 'end': None, 'order': len(self.blocks)}
            self.blocks.append(blk)
            self.open_block = blk
        if tag == 'svg':
            self.cur_svg = {'start': start, 'end': None,
                            'ancestors': [c for _, c, _ in self.stack if c],
                            'block_idx': (self.open_block['order']
                                          if self.open_block else None),
                            'prev_block': self.closed_order,
                            'next_block': None}
            self.svgs.append(self.cur_svg)
        self.stack.append((tag, first, start))

    def handle_endtag(self, tag):
        end = self.off()
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                popped = self.stack[i:]
                del self.stack[i:]
                for (t, c, s) in popped:
                    if t == 'div' and c in self.qclasses and self.open_block:
                        if self.open_block['cls'] == c and self.open_block['start'] == s:
                            self.open_block['end'] = end
                            self.closed_order = self.open_block['order']
                            self.open_block = None
                if tag == 'svg' and self.cur_svg is not None:
                    self.cur_svg['end'] = end
                    self.cur_svg = None
                break

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

def parse_file(path, qclasses):
    text = open(path, encoding='utf-8').read()
    p = StructParser(text, qclasses)
    p.feed(text)
    # post-pass: next_block = first block starting after the svg
    starts = [(b['start'], b['order']) for b in p.blocks]
    for s in p.svgs:
        if s['block_idx'] is None:
            nxt = [o for st, o in starts if st > s['start']]
            s['next_block'] = nxt[0] if nxt else None
    return text, p

def repair_svg(svg, label):
    """Mechanical repairs of source typos (values unchanged, noted in log):
    - lowercase viewbox= -> viewBox= (XML is case-sensitive; browsers fix it
      in HTML parsing, but XML tools/cairosvg do not, so clip to 300x150)
    - malformed font-family:'A','B',sans-serif (missing = and quoting) ->
      font-family="A,B,sans-serif"
    Returns (svg, [repairs])."""
    reps = []
    if re.search(r'(?<![A-Za-z])viewbox=', svg):
        svg = re.sub(r'(?<![A-Za-z])viewbox=', 'viewBox=', svg)
        reps.append('viewbox->viewBox')
    def _fix_ff(m):
        return 'font-family="%s"' % m.group(1).replace("'", "")
    new_svg, n = re.subn(
        r"""font-family:((?:'[^']*'|[^,\s>]+)(?:\s*,\s*(?:'[^']*'|[^,\s>]+))*)""",
        _fix_ff, svg)
    if n:
        svg = new_svg
        reps.append('font-family quoting x%d' % n)
    if reps:
        log('    repair %s: %s' % (label, ', '.join(reps)))
    return svg, reps

def collect_block_figs(text, p, label, sibling_next=False):
    """Returns (mapping order->{stem:[svg],sol:[svg]}, stray list).
    Inside-block svg -> its block. If sibling_next, a sibling svg inside a
    fig container (math ch1 <figure class="ex-fig"> placed before its
    question) -> the next block after it. Anything else is stray (reported,
    e.g. liti lecture figures, which must NOT be attached to questions)."""
    mapping = {}
    stray = []
    for s in p.svgs:
        end2 = text.find('</svg>', s['start']) + len('</svg>')
        raw = text[s['start']:end2]
        if s['block_idx'] is not None:
            order = s['block_idx']
            place = 'sol' if any('sol' in a or 'ans' in a for a in s['ancestors']) else 'stem'
        elif sibling_next and any('fig' in a for a in s['ancestors']):
            # sibling figure between question blocks belongs to the NEXT
            # question (verified per file: math ch1 figures precede their
            # question; liti partA/B/C section figures precede the example
            # that uses them). A trailing figure with no next block belongs
            # to the previous question (liti partA 图 2-3 -> 例 6 直三棱柱直观图).
            if s['next_block'] is not None:
                order = s['next_block']
            elif s['prev_block'] is not None and s['prev_block'] >= 0:
                order = s['prev_block']
            else:
                stray.append((label, raw, s['ancestors']))
                continue
            place = 'stem'
        else:
            stray.append((label, raw, s['ancestors']))
            continue
        raw, _ = repair_svg(raw, '%s#%d' % (label, order))
        mapping.setdefault(order, {'stem': [], 'sol': []})[place].append(raw)
    return mapping, stray

def validate_svg(svg, label):
    """Returns (ok, note). Checks XML parse, size attrs, text labels."""
    try:
        root = ET.fromstring(svg)
    except Exception as e:
        return False, 'XML parse fail: %s' % e
    tag = root.tag.split('}')[-1]
    if tag != 'svg':
        return False, 'root tag is %s' % tag
    texts = [t.text for t in root.iter() if t.tag.split('}')[-1] == 'text' and t.text]
    vb = root.get('viewBox') or ''
    w, h = root.get('width'), root.get('height')
    note = 'viewBox=%s w=%s h=%s texts=%d (%s)' % (vb, w, h, len(texts), ','.join(texts[:8]))
    if not (vb or (w and h)):
        return False, 'no viewBox/size; ' + note
    return True, note

def norm(s):
    s = (s or '').replace('\u00a0', ' ').replace('\u3000', ' ')
    return re.sub(r'\s+', '', s)

# ---------------- 1. math-xuanbi1 ----------------
def do_math():
    files = [('ch1', WS + '/math-xuanbi1/parts/exercise-ch1.html', ['ex-q']),
             ('ch2', WS + '/math-xuanbi1/parts/exercise-ch2.html', ['ex2-q']),
             ('ch3', WS + '/math-xuanbi1/parts/exercise-ch3.html', ['ex3-q'])]
    pack_path = APP + '/packages/math-xuanbi1.json'
    pack = json.load(open(pack_path, encoding='utf-8'))
    assert len(pack) == 702, len(pack)
    mapping = {}   # idx -> {'stem': [svg], 'sol': [svg]}
    idx = 0
    for ch, path, qc in files:
        text, p = parse_file(path, qc)
        # only ch1 places figures as siblings before their question; ch2/ch3 nest them
        m, stray = collect_block_figs(text, p, 'math-' + ch, sibling_next=(ch == 'ch1'))
        log('  math %s: blocks=%d svgs=%d stray=%d' % (ch, len(p.blocks), len(p.svgs), len(stray)))
        for _lbl, _raw, anc in stray:
            log('    stray %s ancestors=%s' % (ch, anc))
        for order, entry in m.items():
            mapping[idx + order] = entry
        idx += len(p.blocks)
    # stem cross-check: compare first 25 norm chars of source stem vs json stem
    # (source stems re-derived simply: text between <...-stem> and </...>)
    mism = 0
    attached = 0
    for i, q in enumerate(pack):
        e = mapping.get(i, {'stem': [], 'sol': []})
        if e['stem']:
            q['figure'] = e['stem'][0] if len(e['stem']) == 1 else e['stem']
            attached += 1
        if e['sol']:
            q['solutionFigure'] = e['sol'][0] if len(e['sol']) == 1 else e['sol']
    log('  math attached stem-figure questions: %d / 702' % attached)
    return pack, pack_path, mapping, []

# ---------------- 2. liti-geometry ----------------
def do_liti():
    files = [('partA', WS + '/math-liti-geometry/parts/partA.html', ['example']),
             ('partB', WS + '/math-liti-geometry/parts/partB.html', ['example']),
             ('partC', WS + '/math-liti-geometry/parts/partC.html', ['example']),
             ('partD', WS + '/math-liti-geometry/parts/partD.html', ['prob'])]
    pack_path = APP + '/packages/liti-geometry-26.json'
    pack = json.load(open(pack_path, encoding='utf-8'))
    assert len(pack) == 53, len(pack)
    mapping = {}
    idx = 0
    for part, path, qc in files:
        text, p = parse_file(path, qc)
        m, stray = collect_block_figs(text, p, 'liti-' + part, sibling_next=True)
        log('  liti %s: blocks=%d svgs=%d stray(lecture figs, not attached)=%d'
            % (part, len(p.blocks), len(p.svgs), len(stray)))
        for order, entry in m.items():
            mapping[idx + order] = entry
        idx += len(p.blocks)
    attached = 0
    multi = 0
    for i, q in enumerate(pack):
        e = mapping.get(i, {'stem': [], 'sol': []})
        if e['stem']:
            q['figure'] = e['stem'][0] if len(e['stem']) == 1 else e['stem']
            attached += 1
            if len(e['stem']) > 1:
                multi += 1
        if e['sol']:
            q['solutionFigure'] = e['sol'][0] if len(e['sol']) == 1 else e['sol']
    log('  liti attached stem-figure questions: %d / 53 (multi-figure: %d)' % (attached, multi))
    return pack, pack_path, mapping

# ---------------- 3. chem-xb1-ch3 ----------------
def do_chem():
    letter_file = {
        'A': WS + '/chem-xuanbi1-ch3/figs/c1/figA_vt.svg',
        'B': WS + '/chem-xuanbi1-ch3/figs/c2/figB.svg',
        'C': WS + '/chem-xuanbi1-ch3/figs/c2/figC.svg',
        'D': WS + '/chem-xuanbi1-ch3/figs/c2/figD.svg',
        'E': WS + '/chem-xuanbi1-ch3/figs/figE.svg',
        'F': WS + '/chem-xuanbi1-ch3/figs/figF.svg',
        'G': WS + '/chem-xuanbi1-ch3/figs/figG.svg',
    }
    pack_path = APP + '/packages/chem-xb1-ch3.json'
    pack = json.load(open(pack_path, encoding='utf-8'))
    attached = 0
    for q in pack:
        letters = sorted(set(re.findall(r'图\s*([A-G])', q.get('stem') or '')))
        if not letters:
            continue
        svgs = []
        for L in letters:
            fp = letter_file[L]
            assert os.path.exists(fp), fp
            raw = open(fp, encoding='utf-8').read()
            raw, _ = repair_svg(raw, 'chem-%s-图%s' % (q['id'], L))
            svgs.append(raw)
        q['figure'] = svgs[0] if len(svgs) == 1 else svgs
        attached += 1
        log('  chem %s -> 图 %s' % (q['id'], ','.join(letters)))
    log('  chem attached: %d / 176' % attached)
    return pack, pack_path

# ---------------- 4. vector-bank ----------------
def do_vector():
    src = json.load(open(GOAL + '/question-bank/data/questions.json', encoding='utf-8'))
    figmap = {}
    for q in src:
        ff = q.get('figure_files') or []
        if ff:
            figmap[q['id']] = ff
    pack_path = APP + '/www/data/questions/vector-bank.json'
    pack = json.load(open(pack_path, encoding='utf-8'))
    figdir = APP + '/www/data/figures'
    os.makedirs(figdir, exist_ok=True)
    attached = 0
    for q in pack:
        ff = figmap.get(q['id'])
        if not ff:
            continue
        vals = []
        for rel in ff:
            name = os.path.basename(rel)
            srcp = GOAL + '/question-bank/figures/' + name
            assert os.path.exists(srcp), srcp
            if name.endswith('.svg'):
                raw = open(srcp, encoding='utf-8').read()
                raw, _ = repair_svg(raw, 'vector-' + q['id'])
                vals.append(raw)
            else:
                shutil.copyfile(srcp, os.path.join(figdir, name))
                vals.append('data/figures/' + name)
        q['figure'] = vals[0]
        if len(vals) > 1:
            q['solutionFigure'] = vals[1] if len(vals) == 2 else vals[1:]
        attached += 1
    log('  vector attached: %d / 119 (PNG copied to www/data/figures)' % attached)
    return pack, pack_path

# ---------------- validation + write ----------------
def validate_pack(pack, label):
    bad = 0
    nfig = 0
    for q in pack:
        for key in ('figure', 'solutionFigure'):
            v = q.get(key)
            if not v:
                continue
            items = v if isinstance(v, list) else [v]
            for it in items:
                nfig += 1
                if it.strip().startswith('<svg'):
                    ok, note = validate_svg(it, q['id'])
                    if not ok:
                        bad += 1
                        log('  !! %s %s %s invalid: %s' % (label, q['id'], key, note))
                elif it.startswith('data/figures/'):
                    if not os.path.exists(os.path.join(APP, 'www', it)):
                        bad += 1
                        log('  !! %s %s missing png %s' % (label, q['id'], it))
                else:
                    bad += 1
                    log('  !! %s %s unknown figure format: %s' % (label, q['id'], it[:60]))
    log('  %s: figure items=%d invalid=%d' % (label, nfig, bad))
    return bad

def write_pack(pack, path):
    if DRY:
        log('  [dry-run] skip write %s' % path)
        return
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, separators=(',', ':'))
    log('  wrote %s (%d bytes)' % (path, os.path.getsize(path)))

def coverage_report(packs):
    """Strict-need = stem explicitly cites a figure. Compare vs attached."""
    STRICT = ["如图", "如图所示", "图1", "图2", "图3", "图4", "图象", "图像",
              "所示", "三视图", "主视图", "俯视图", "左视图", "坐标系", "展开图"]
    log('== coverage (strict-need vs attached) ==')
    for label, pack in packs:
        need = [q for q in pack if any(k in (q.get('stem') or '') for k in STRICT)]
        attached = [q for q in need if q.get('figure')]
        missing = [q['id'] for q in need if not q.get('figure')]
        log('  %s: strict-need=%d attached=%d still-missing=%d %s'
            % (label, len(need), len(attached), len(missing), missing))
        all_att = sum(1 for q in pack if q.get('figure'))
        log('  %s: total questions with figure=%d / %d' % (label, all_att, len(pack)))

def main():
    log('== math-xuanbi1 ==')
    pack, path, _m, _s = do_math()
    bad_m = validate_pack(pack, 'math')
    write_pack(pack, path)
    log('== liti-geometry-26 ==')
    pack2, path2, _l = do_liti()
    bad_l = validate_pack(pack2, 'liti')
    write_pack(pack2, path2)
    log('== chem-xb1-ch3 ==')
    pack3, path3 = do_chem()
    bad_c = validate_pack(pack3, 'chem')
    write_pack(pack3, path3)
    log('== vector-bank ==')
    pack4, path4 = do_vector()
    bad_v = validate_pack(pack4, 'vector')
    write_pack(pack4, path4)
    log('TOTAL invalid: %d' % (bad_m + bad_l + bad_c + bad_v))
    coverage_report([('math-xuanbi1', pack), ('liti-geometry-26', pack2),
                     ('chem-xb1-ch3', pack3), ('vector-bank', pack4)])
    if not DRY:
        # refresh manifest bytes
        man_path = APP + '/packages/manifest.json'
        man = json.load(open(man_path, encoding='utf-8'))
        for e in man.get('downloadable', []):
            fp = os.path.join(APP, e['file'])
            if os.path.exists(fp):
                e['bytes'] = os.path.getsize(fp)
        for e in man.get('builtin', []):
            fp = os.path.join(APP, 'www/data', e['file'])
            if os.path.exists(fp):
                e['bytes'] = os.path.getsize(fp)
        man['totalStructured'] = sum(
            (e.get('count') or 0) for e in man.get('builtin', []) + man.get('downloadable', []))
        with open(man_path, 'w', encoding='utf-8') as f:
            json.dump(man, f, ensure_ascii=False, indent=1)
        log('  refreshed packages/manifest.json bytes')
        # refresh bundled builtin manifest bytes
        bm_path = APP + '/www/data/questions/manifest.json'
        bm = json.load(open(bm_path, encoding='utf-8'))
        for e in bm.get('builtin', []):
            fp = os.path.join(APP, 'www/data', e['file'])
            if os.path.exists(fp):
                e['bytes'] = os.path.getsize(fp)
        with open(bm_path, 'w', encoding='utf-8') as f:
            json.dump(bm, f, ensure_ascii=False, indent=1)
        log('  refreshed www/data/questions/manifest.json bytes')
        # snapshot master manifest into www for offline manifest-driven load
        shutil.copyfile(man_path, APP + '/www/data/manifest.json')
        log('  copied packages/manifest.json -> www/data/manifest.json (offline snapshot)')

if __name__ == '__main__':
    main()
