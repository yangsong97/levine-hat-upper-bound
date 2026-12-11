#!/usr/bin/env python3
"""Reductions agent, 18 Nov 2026.  Did the two checkers of the build of the 1,306 trees read the same bytes?
For every root: (a) the line "ROOT ..." of the designs agent's runner (designs/tests/ladder-results/ladder_part_P.txt): byte count and sha256
of the stream, taken at the pipe from which the first checker (treecheck2p) reads, and its verdict; (b) the header of the record of the driver
of the second checker (Verifier 2's ladder_check.py; member NAME.chk of ladder_part_P_checker2.zip): byte count and sha256 of what that driver
read and passed to treechk6, and the verdict of treechk6.  The two are matched by the root string."""
import zipfile,glob,re
S='/home/factory-user/.factory/spaces/id-e7ad6d36/docs/designs/tests/ladder-results/'
A={}
for p in sorted(glob.glob(S+'ladder_part_*.txt')):
    for l in open(p):
        if l.startswith('ROOT '):
            f=[x.strip() for x in l.split('|')]
            d={}
            for x in f[1:]:
                k,_,v=x.partition(' ')
                d[k]=v
            root=d['root']; assert root not in A
            A[root]=dict(theta=d['theta'],bytes=int(d['bytes']),sha=d['sha256'],valid=('checker VALID' in l),line=l)
B={}
for z in sorted(glob.glob(S+'ladder_part_*_checker2.zip')):
    with zipfile.ZipFile(z) as Z:
        for nm in Z.namelist():
            if not nm.endswith('.chk'): continue
            t=Z.read(nm).decode()
            h=dict(l.split(' ',1) for l in t.split('--- output of treechk6 ---')[0].strip().split('\n')[1:] if ' ' in l)
            root=h['root']; assert root not in B
            B[root]=dict(tau=h['tau'],bytes=int(h['stream_bytes']),sha=h['stream_sha256'],exit=h['checker_exit'],closed=('root closed: YES' in t),src=h['checker_source_sha256'],binsha=h['checker_binary_sha256'])
print('roots in the runner files:',len(A),'; records of the second checker:',len(B),'; same set of root strings:',set(A)==set(B))
same_bytes=sum(1 for r in A if r in B and A[r]['bytes']==B[r]['bytes'])
same_sha=sum(1 for r in A if r in B and A[r]['sha']==B[r]['sha'])
same_tau=sum(1 for r in A if r in B and A[r]['theta']==B[r]['tau'])
print('equal byte count:',same_bytes,'; equal sha256 of the stream:',same_sha,'; equal threshold:',same_tau)
print('first checker VALID:',sum(1 for r in A if A[r]['valid']),'; second checker exit 0 and root closed:',sum(1 for r in B if B[r]['exit']=='0' and B[r]['closed']))
print('sum of bytes (runner):',sum(A[r]['bytes'] for r in A),'; (second checker):',sum(B[r]['bytes'] for r in B))
print('distinct checker_source_sha256:',sorted(set(B[r]['src'] for r in B)),'; distinct checker_binary_sha256:',sorted(set(B[r]['binsha'] for r in B)))
