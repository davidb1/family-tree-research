#!/usr/bin/env python3
"""Check that a translated tree.json still matches the original in everything except wording.

usage: python3 check_translation.py tree.json tree-ru.json
Compares people, parents, grades, the numbers in years, photos, sibling counts, source URLs, and the record keys
each text cites. Run it after every edit: change both files together, then check.
"""
import json, re, sys

KEYS = re.compile(r'\]\(([^)\s]+)\)|<<([A-Za-z0-9_,]+)>>')
SAME = ('father', 'mother', 'status', 'link', 'living', 'photo')
NUM = re.compile(r'\d+|\?')  # years may be worded differently (c.1890 / ок. 1890), but not numbered differently


def cites(s):
    out = set()
    for a, b in KEYS.findall(s or ''):
        out.update([a] if a else b.split(','))
    return out


def texts(p):
    return ' '.join([p.get('text', ''), p.get('when', ''), p.get('photo_caption', ''), p.get('siblings_note', '')]
                    + [s.get('text', '') for s in p.get('siblings', [])])


def check(a, b):
    errs = []
    pa, pb = a['people'], b['people']
    if set(pa) != set(pb):
        errs.append('people differ: only in first %s, only in second %s' % (sorted(set(pa) - set(pb)), sorted(set(pb) - set(pa))))
    for pid in sorted(set(pa) & set(pb)):
        x, y = pa[pid], pb[pid]
        errs += ['%s.%s: %r vs %r' % (pid, k, x.get(k), y.get(k)) for k in SAME if x.get(k) != y.get(k)]
        if NUM.findall(x.get('years', '')) != NUM.findall(y.get('years', '')):
            errs.append('%s.years: %r vs %r' % (pid, x.get('years'), y.get('years')))
        if len(x.get('siblings', [])) != len(y.get('siblings', [])):
            errs.append('%s: %d siblings vs %d' % (pid, len(x.get('siblings', [])), len(y.get('siblings', []))))
        ca, cb = cites(texts(x)), cites(texts(y))
        if ca != cb:
            errs.append('%s cites differently: only in first %s, only in second %s' % (pid, sorted(ca - cb), sorted(cb - ca)))
    sa, sb = a.get('sources', {}), b.get('sources', {})
    if set(sa) != set(sb):
        errs.append('source keys differ: %s' % sorted(set(sa) ^ set(sb)))
    errs += ['source %s url differs' % k for k in set(sa) & set(sb) if sa[k].get('url') != sb[k].get('url')]
    for k in ('root', 'start', 'highlight'):
        if a.get(k) != b.get(k):
            errs.append('%s: %r vs %r' % (k, a.get(k), b.get(k)))
    return errs


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    e = check(*(json.load(open(f, encoding='utf-8')) for f in sys.argv[1:]))
    print('\n'.join(e) if e else 'OK: same people, links, grades and citations')
    sys.exit(1 if e else 0)
