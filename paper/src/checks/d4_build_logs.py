#!/usr/bin/env python3
# d4_build_logs.py : the first lines of the shard logs of the solvers agent's level-4 list builds, read from the
# published archives.  Counts the logs whose first line has the field "coupled=" (line 276 of the published
# d4search.cpp always prints it), and compares the list of the build at 4750 with the first lines of the build at 4740.
import zipfile, hashlib, re, sys
S = __import__('os').environ['HATS_FOLDER']
def sha(b): return hashlib.sha256(b).hexdigest()
src = zipfile.ZipFile(S + 'solvers/solvers-code.zip').read('solvers-code/src/d4search.cpp')
lines = src.decode().split('\n')
print('solvers/solvers-code.zip :: src/d4search.cpp sha256', sha(src))
print('lines of the source with the text "coupled=":', [i + 1 for i, l in enumerate(lines) if 'coupled=' in l])
print('line 276 is an fprintf of the header with coupled=:', 'fprintf' in lines[275] and 'coupled=%s' in lines[275])
orb = {}
for fl in ('4750', '4740', '4720'):
    p = S + 'solvers/lists/d4_list_f%s.zip' % fl
    z = zipfile.ZipFile(p)
    logs = sorted(n for n in z.namelist() if re.fullmatch(r'shard_\d+\.log', n.split('/')[-1]))
    assert logs
    first = [z.read(n).decode().split('\n')[0] for n in logs]
    idx = sorted(int(re.search(r'shard_(\d+)\.log', n).group(1)) for n in logs)
    withc = sum('coupled=' in l for l in first)
    anyc = sum('coupled=' in z.read(n).decode() for n in logs)
    kinds = sorted(set(first))
    print('floor %s: archive sha256 %s; shard logs %d (indices 0..%d each once: %s); first line with "coupled=": %d; logs with "coupled=" in any line: %d'
          % (fl, sha(open(p, 'rb').read()), len(logs), len(logs) - 1, idx == list(range(len(logs))), withc, anyc))
    for k in kinds: print('   first line (%d logs): %s' % (first.count(k), k))
    o = [n for n in z.namelist() if n.split('/')[-1] == 'orbits.txt'][0]
    orb[fl] = z.read(o)
    print('   orbits.txt: %d lines, %d bytes, sha256 %s' % (orb[fl].count(b'\n'), len(orb[fl]), sha(orb[fl])))
a = b''.join(l + b'\n' for l in orb['4740'].split(b'\n')[:1972])
print('list of the build at 4750 == first 1,972 lines of the list of the build at 4740:', a == orb['4750'])
b = b''.join(l + b'\n' for l in orb['4720'].split(b'\n')[:1972])
print('list of the build at 4750 == first 1,972 lines of the list of the build at 4720:', b == orb['4750'])
c = b''.join(l + b'\n' for l in orb['4720'].split(b'\n')[:4185])
print('list of the build at 4740 == first 4,185 lines of the list of the build at 4720:', c == orb['4740'])
