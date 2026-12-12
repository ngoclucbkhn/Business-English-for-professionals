#!/usr/bin/env python3
"""Build index.html from template.html + data files.

Data:
  data/sentences.txt  "@cat|Tên chủ đề" lines, then
                      "en|vi|cụm|câu thay thế 1;câu thay thế 2|nghĩa của cụm"
  data/patterns.txt   "#khung|nghĩa|ghi chú" lines, then "en|vi|[phần thay thế]"
  data/dialogues.json list of dialogues (s='b' is the learner)
  data/renames.txt    "câu cũ|câu mới": progress of an edited sentence moves
                      to the new sentence when the app loads

Card ids are a hash of the English sentence, so reordering or adding
sentences keeps learners' progress. When you change a sentence's English,
add a line to renames.txt.
"""
import json, sys, os

ROOT = os.path.dirname(os.path.abspath(__file__))


def h(s):
    x = 2166136261
    for ch in s.encode('utf-8'):
        x ^= ch
        x = (x * 16777619) & 0xFFFFFFFF
    out = ''
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    while x:
        out = digits[x % 36] + out
        x //= 36
    return 's' + out


def fail(msg):
    sys.exit('LỖI ' + msg)


SEEN = {}


def add_id(i, where):
    if i in SEEN:
        fail(f'{where}: trùng với {SEEN[i]}')
    SEEN[i] = where


def lines(name):
    for n, ln in enumerate(open(os.path.join(ROOT, 'data', name), encoding='utf-8'), 1):
        ln = ln.rstrip('\n')
        if ln.strip():
            yield n, ln


def sentences():
    cats, rows = [], []
    cur = None
    for n, ln in lines('sentences.txt'):
        where = f'sentences.txt dòng {n}'
        if ln.startswith('@'):
            if '|' not in ln:
                fail(f'{where}: dòng chủ đề thiếu dấu |')
            cid, name = ln[1:].split('|', 1)
            cats.append({'id': cid.strip(), 'name': name.strip()})
            cur = cid.strip()
            continue
        if cur is None:
            fail(f'{where}: câu nằm trước dòng @ chủ đề đầu tiên')
        parts = [p.strip() for p in ln.split('|')]
        if len(parts) < 2 or not parts[0] or not parts[1]:
            fail(f'{where}: thiếu dấu | hoặc thiếu câu/nghĩa')
        en, vi = parts[0], parts[1]
        k = parts[2] if len(parts) > 2 else ''
        alt = [x.strip() for x in parts[3].split(';') if x.strip()] if len(parts) > 3 else []
        kvi = parts[4] if len(parts) > 4 else ''
        i = h(en)
        add_id(i, where)
        r = {'id': i, 'c': cur, 'en': en, 'vi': vi}
        if k:
            r['k'] = k
        if kvi:
            r['kv'] = kvi
        if alt:
            r['alt'] = alt
        rows.append(r)
    return cats, rows


def patterns():
    out = []
    for n, ln in lines('patterns.txt'):
        where = f'patterns.txt dòng {n}'
        if ln.startswith('#'):
            p = ln[1:].split('|')
            if len(p) != 3:
                fail(f'{where}: dòng khung cần 3 phần')
            out.append({'f': p[0], 'vi': p[1], 'note': p[2], 'items': []})
            continue
        if not out:
            fail(f'{where}: câu nằm trước dòng # đầu tiên')
        p = [x.strip() for x in ln.split('|')]
        if len(p) < 2:
            fail(f'{where}: thiếu dấu |')
        it = {'en': p[0], 'vi': p[1], 'id': h('pat:' + p[0])}
        if len(p) > 2 and p[2]:
            it['slot'] = p[2]
        add_id(it['id'], where)
        out[-1]['items'].append(it)
    return out


def dialogues():
    dl = json.load(open(os.path.join(ROOT, 'data/dialogues.json'), encoding='utf-8'))
    for d in dl:
        for k, l in enumerate(d['lines']):
            if l['s'] == 'b':
                l['id'] = h('dlg:' + d['id'] + ':' + l['en'])
                add_id(l['id'], f"dialogues.json {d['id']} câu {k + 1}")
    return dl


def renames():
    out = {}
    p = os.path.join(ROOT, 'data/renames.txt')
    if os.path.exists(p):
        for n, ln in lines('renames.txt'):
            if '|' not in ln:
                fail(f'renames.txt dòng {n}: thiếu dấu |')
            old, new = [x.strip() for x in ln.split('|', 1)]
            out[h(old)] = h(new)
    return out


def main():
    cats, rows = sentences()
    pats = patterns()
    dl = dialogues()
    ren = renames()
    for o, nw in ren.items():
        if nw not in SEEN:
            fail(f'renames.txt: câu mới {nw} không có trong dữ liệu')
    data = {'cats': cats, 's': rows, 'p': pats, 'd': dl, 'ren': ren}
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    tpl = open(os.path.join(ROOT, 'template.html'), encoding='utf-8').read()
    html = tpl.replace('/*DATA*/', js).replace('__COUNT__', str(len(rows)))
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(html)
    nb = sum(1 for d in dl for l in d['lines'] if l['s'] == 'b')
    npi = sum(len(p['items']) for p in pats)
    print(len(cats), 'chủ đề,', len(rows), 'câu,', len(pats), 'mẫu câu (', npi, 'câu ),', len(dl), 'hội thoại (', nb, 'lượt của bạn ),', len(ren), 'câu đổi tên,', len(html), 'bytes')


main()
