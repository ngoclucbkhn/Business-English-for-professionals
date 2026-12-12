#!/usr/bin/env python3
"""Build index.html from template.html + data files.

Data:
  data/sentences.txt  "@cat|Tên chủ đề" lines, then "en|vi|chunk"
  data/patterns.txt   "#frame|nghĩa|ghi chú" lines, then "en|vi"
  data/dialogues.json list of dialogues
Card ids are a hash of the English sentence, so reordering or adding
sentences keeps learners' progress.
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


def sentences():
    cats, rows, seen = [], [], set()
    cur = None
    for ln in open(os.path.join(ROOT, 'data/sentences.txt'), encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip():
            continue
        if ln.startswith('@'):
            cid, name = ln[1:].split('|', 1)
            cats.append({'id': cid, 'name': name})
            cur = cid
            continue
        parts = ln.split('|')
        en, vi = parts[0].strip(), parts[1].strip()
        k = parts[2].strip() if len(parts) > 2 else ''
        i = h(en)
        if i in seen:
            sys.exit('duplicate sentence: ' + en)
        seen.add(i)
        r = {'id': i, 'c': cur, 'en': en, 'vi': vi}
        if k:
            r['k'] = k
        rows.append(r)
    return cats, rows


def patterns():
    out = []
    for ln in open(os.path.join(ROOT, 'data/patterns.txt'), encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip():
            continue
        if ln.startswith('#'):
            f, vi, note = ln[1:].split('|')
            out.append({'f': f, 'vi': vi, 'note': note, 'items': []})
        else:
            en, vi = ln.split('|')
            out[-1]['items'].append({'en': en, 'vi': vi})
    return out


def main():
    cats, rows = sentences()
    dl = json.load(open(os.path.join(ROOT, 'data/dialogues.json'), encoding='utf-8'))
    data = {'cats': cats, 's': rows, 'p': patterns(), 'd': dl}
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    tpl = open(os.path.join(ROOT, 'template.html'), encoding='utf-8').read()
    html = tpl.replace('/*DATA*/', js).replace('__COUNT__', str(len(rows)))
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(html)
    print(len(cats), 'categories,', len(rows), 'sentences,', len(data['p']), 'patterns,', len(dl), 'dialogues,', len(html), 'bytes')


main()
