#!/usr/bin/env python3
# extract_states.py: every state of the level-3 and level-4 sources that the solvers agent wrote on 11 November 2026, taken from
# the Create records of its session transcript (the content of the file at each writing). The tool that wrote the files adds a
# final newline where the content has none (checked below against the files that still exist).
import json, re, hashlib, os, sys
T = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/.factory/sessions/-home-factory-user/id-f681af83.jsonl')
O = '/tmp/C1S/states'; os.makedirs(O, exist_ok=True)
pub = '/tmp/K/fresh/solvers-code-v7/src/'
def sha(b): return hashlib.sha256(b).hexdigest()
k = {}
print('transcript: %s (%d bytes)' % (T, os.path.getsize(T)))
with open(T) as f:
    for n, line in enumerate(f):
        if n > 400: break
        try: o = json.loads(line)
        except Exception: continue
        ts = o.get('timestamp') or ''
        c = (o.get('message') or {}).get('content')
        if not isinstance(c, list): continue
        for b in c:
            if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('name') == 'Create':
                i = b.get('input') or {}; fp = i.get('file_path', '')
                m = re.search(r'/home/factory-user/work/solvers/src/(d3table|d3orbits|d4canon|d4orbits|d4search|d4x)\.cpp$', fp)
                if not m: continue
                name = m.group(1); ct = i.get('content', '')
                if not ct.endswith('\n'): ct += '\n'
                data = ct.encode(); k[name] = k.get(name, 0) + 1
                fn = '%s_state%d_%s.cpp' % (name, k[name], ts[11:19].replace(':', ''))
                open(os.path.join(O, fn), 'wb').write(data)
                note = ''
                p = pub + name + '.cpp'
                if os.path.exists(p) and sha(open(p, 'rb').read()) == sha(data): note = ' = THE PUBLISHED SOURCE'
                print('record %d  %s  %s  %6d bytes  %4d lines  sha256 %s  -> %s%s' % (n, ts[:19], name + '.cpp', len(data), data.count(b'\n'), sha(data), fn, note))
for a, b in (('d4search_state4_230613.cpp', '/home/factory-user/work/solvers/src/d4search_v2.cpp'), ('d4search_state7_233115.cpp', '/tmp/pkgtest/solvers-code/src/d4search.cpp')):
    pa = os.path.join(O, a)
    if os.path.exists(pa) and os.path.exists(b): print('%s against the file %s: %s' % (a, b, 'identical' if open(pa, 'rb').read() == open(b, 'rb').read() else 'DIFFERENT'))
