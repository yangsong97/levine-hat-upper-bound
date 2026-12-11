#!/usr/bin/env python3
# checks/d4search_states_transcript.py : the states of src/d4search.cpp that the session of the solvers agent wrote on
# 11 November 2026, and the commands and result lines of its runs of d4search on that day, read from the copy of the
# transcript that the project keeps.  Output: checks/d4search_states_transcript.out
import json, re, hashlib, os, sys
FN = os.environ['HATS_TRANSCRIPT']     # the copy of the session transcript of the solvers agent
UU = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')   # identifiers of sessions and of the folder are not printed
h = hashlib.sha256()
with open(FN, 'rb') as f:
    for ch in iter(lambda: f.read(1 << 20), b''): h.update(ch)
out = ['transcript copy: the session transcript of the solvers agent (the name of the file contains the identifier of the session and is not printed), %d bytes, sha256 %s' % (os.path.getsize(FN), h.hexdigest()),
       'records of 11 November 2026, 22:45 to 23:59 UTC (timestamp of the record)', '']
ev = []; uses = {}; nstate = 0
with open(FN) as f:
    for i, l in enumerate(f):
        try: o = json.loads(l)
        except Exception: continue
        if o.get('type') != 'message': continue
        ts = o.get('timestamp', '')
        if not ('2026-11-11T22:45' <= ts <= '2026-11-11T23:59'): continue
        c = o['message'].get('content')
        if isinstance(c, str): continue
        for part in c:
            tp = part.get('type')
            if tp == 'tool_use':
                inp = part.get('input', {}); name = part.get('name')
                uses[part.get('id')] = (name, inp)
                if name == 'Create' and inp.get('file_path', '').endswith('src/d4search.cpp'):
                    b = inp['content'].encode(); nstate += 1
                    ev.append((ts, i, 'STATE %d of src/d4search.cpp written: sha256 %s, %d bytes, %d lines' % (nstate, hashlib.sha256(b).hexdigest(), len(b), inp['content'].count('\n'))))
                elif name == 'Edit' and inp.get('file_path', '').endswith('src/d4search.cpp'):
                    ev.append((ts, i, 'EDIT of src/d4search.cpp'))
                elif name == 'Execute' and re.search(r'd4search', inp.get('command', '')):
                    ev.append((ts, i, 'COMMAND [%s] %s' % (part.get('id')[-6:], inp.get('command', ''))))
            elif tp == 'tool_result':
                cc = part.get('content')
                s = cc if isinstance(cc, str) else ' '.join(x.get('text', '') for x in cc if isinstance(x, dict))
                u = uses.get(part.get('tool_use_id'))
                if u and u[0] == 'Execute' and 'd4search' in u[1].get('command', ''):
                    lines = [x.strip() for x in s.split('\n') if re.search(r'(^floor \d+/\d+|leaves above floor|SAME|differ|error:|orbits, |^shard)', x.strip())]
                    ev.append((ts, i, 'OUTPUT  [%s]\n        ' % part.get('tool_use_id')[-6:] + '\n        '.join(x[:300] for x in lines[:20])))
ev.sort()
for ts, i, s in ev: out.append('%s  record %d  %s' % (ts[11:19], i, UU.sub('[identifier]', s)))
open('checks/d4search_states_transcript.out', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out[:3])); print('states', nstate, 'events', len(ev))
