#!/usr/bin/env python3
"""Reductions agent, 18 Nov 2026.  The stored records of Verifier 2's checker treechk6 for the 1,306 trees of run K:
(1) the 24 archives designs/tests/ladder-results/ladder_part_P_checker2.zip (the build on 24 machines);
(2) verification2/ladder-trees-check-logs.zip (Verifier 2's own complete computation).
For every record: the first line of treechk6 ("stream: ... entries ... with W n (invalid a, valid but above tau b, further valid entries ... c)"),
the line "root closed", the largest number of blocks at a leaf.  An entry with W > 2*10^9 or a weight > 2*10^9 or more than 16 blocks is
counted by treechk6 as invalid (source lines 75 and 171).  Sums and maxima are printed."""
import zipfile,re,glob,io,sys,os
S='/home/factory-user/.factory/spaces/id-e7ad6d36/docs/'
pat=re.compile(r'stream: (\d+) bytes, (\d+) lines, (\d+) NODE entries, (\d+) distinct block strings, entries with BRANCH (\d+), with SYM (\d+), with W (\d+) \(invalid (\d+), valid but above tau (\d+), further valid entries for a block string already closed (\d+)\)')
def scan_text(t):
    m=pat.search(t)
    if not m: return None
    v=[int(x) for x in m.groups()]
    closed='root closed: YES' in t
    mb=re.search(r'largest number of blocks at a leaf (\d+)',t)
    ne=re.search(r'n_E = (\d+)',t)
    inner=re.search(r'inner nodes (\d+), leaves (\d+)',t)
    return v,closed,int(mb.group(1)) if mb else -1,(int(inner.group(1)),int(inner.group(2))) if inner else (0,0)
def report(name,recs):
    n=len(recs)
    tot=[sum(r[0][i] for r in recs) for i in range(10)]
    print(f"{name}: {n} records; root closed in {sum(1 for r in recs if r[1])}")
    print(f"   bytes {tot[0]:,}; NODE entries {tot[2]:,}; entries with BRANCH {tot[4]:,}; with SYM {tot[5]:,}; with W {tot[6]:,}")
    print(f"   invalid W entries {tot[7]:,}; valid but above tau {tot[8]:,}; further valid entries for a closed block string {tot[9]:,}")
    print(f"   largest number of blocks at a leaf: {max(r[2] for r in recs)}; inner nodes {sum(r[3][0] for r in recs):,}; leaves (as printed in that line) {sum(r[3][1] for r in recs):,}")
# (1)
recs=[]
zs=sorted(glob.glob(S+'designs/tests/ladder-results/ladder_part_*_checker2.zip'))
for z in zs:
    with zipfile.ZipFile(z) as Z:
        for nm in Z.namelist():
            if nm.endswith('.chk'):
                r=scan_text(Z.read(nm).decode('utf-8','replace'))
                if r is None: print('NO STREAM LINE',z,nm)
                else: recs.append(r)
print(len(zs),'archives of the build')
report('(1) build on 24 machines',recs)
# (2)
recs2=[]; other=0
with zipfile.ZipFile(S+'verification2/ladder-trees-check-logs.zip') as Z:
    names=Z.namelist()
    for nm in names:
        if nm.endswith('/'): continue
        t=Z.read(nm).decode('utf-8','replace')
        if nm.endswith('.zip'):
            try:
                with zipfile.ZipFile(io.BytesIO(Z.read(nm))) as Z2:
                    for n2 in Z2.namelist():
                        r=scan_text(Z2.read(n2).decode('utf-8','replace'))
                        if r: recs2.append(r)
            except Exception as e: print('nested',nm,e)
            continue
        r=scan_text(t)
        if r: recs2.append(r)
        else: other+=1
print('members of verification2/ladder-trees-check-logs.zip:',len(names),'; without a stream line:',other)
if recs2: report("(2) Verifier 2's own computation",recs2)
