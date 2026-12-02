#!/usr/bin/env python3
"""Make a translated copy of the page template by swapping its English UI strings.

usage: python3 translate_template.py assets/i18n/ru.json [template.html] [out.html]
Defaults: template = assets/template.html next to this script, out = template-<lang>.html in the current folder.
Re-run after editing the template. Each pair must be found, so a template change that breaks a pair fails loudly.
Then build each language: build_tree.py tree-ru.json family-tree-ru.html --template template-ru.html
"""
import json, sys
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit(__doc__)
spec = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
src = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / 'assets/template.html'
out = Path(sys.argv[3]) if len(sys.argv) > 3 else Path('template-%s.html' % spec['lang'])
s = src.read_text(encoding='utf-8').replace('<html lang="en">', '<html lang="%s">' % spec['lang'], 1)
missing = [a for a, _ in spec['pairs'] if a not in s]
if missing:
    sys.exit('not found in template:\n' + '\n'.join('  ' + a[:90] for a in missing))
for a, b in spec['pairs']:
    s = s.replace(a, b)
out.write_text(s, encoding='utf-8')
print('wrote %s (%d strings)' % (out, len(spec['pairs'])))
