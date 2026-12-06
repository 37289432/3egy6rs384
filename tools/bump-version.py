#!/usr/bin/env python3
"""Run before every deploy:  python3 tools/bump-version.py

Gives the site a version id made from everything it serves, and writes it to the three places that must agree:
  - index.html  var BUILD = '...'      (the version an open tab is running)
  - version.txt                         (the version that is deployed)
  - sw.js       const CACHE = 'atlas-...' (so the offline copy is refreshed too)
A tab that comes back after 30+ minutes away compares BUILD with version.txt and reloads if they differ.
Running it twice without changes gives the same id, so nothing reloads for nothing.
"""
import hashlib, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
idx, sw, ver = root / 'index.html', root / 'sw.js', root / 'version.txt'
BUILD_RE = r"var BUILD = '[0-9a-f]*';"
CACHE_RE = r"const CACHE = 'atlas-[0-9a-f]+';"

html = idx.read_text(encoding='utf-8')
swt = sw.read_text(encoding='utf-8')
assert len(re.findall(BUILD_RE, html)) == 1, 'BUILD line not found once in index.html'
assert len(re.findall(CACHE_RE, swt)) == 1, 'CACHE line not found once in sw.js'

h = hashlib.sha1()
h.update(re.sub(BUILD_RE, "var BUILD = '';", html).encode())
h.update(re.sub(CACHE_RE, "const CACHE = '';", swt).encode())
for f in sorted(root.iterdir()):   # model, poses, icons, manifest ... (not the notes or this folder)
    if f.is_file() and f.name not in ('index.html', 'sw.js', 'version.txt', 'README.md') and not f.name.startswith('.'):
        h.update(f.name.encode() + b'\0' + f.read_bytes())
v = h.hexdigest()[:10]

idx.write_text(re.sub(BUILD_RE, f"var BUILD = '{v}';", html), encoding='utf-8')
sw.write_text(re.sub(CACHE_RE, f"const CACHE = 'atlas-{v}';", swt), encoding='utf-8')
ver.write_text(v + '\n', encoding='utf-8')
print(v)
