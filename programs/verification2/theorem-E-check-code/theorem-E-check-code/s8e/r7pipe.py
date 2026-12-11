#!/usr/bin/env python3
"""r7pipe.py -- Verifier 2.  Proposition R7 of reductions/corollary-S8E.md (version 2): the 14 pair class nodes of Theorem PP at
theta = 3515297/744 = 4725 - 103/744, with MY checker.  The author's generator pbb (version 17; floating point, decides nothing) is run as a
producer of certificates with the call of its driver l6b_close.py (pbb raw 128 4724.8615 rec 1 40), and the stream is piped into my stream
checker treechk5 with MY root (the 14 class nodes as I verified them for Theorem PP: eec/univ14n3.txt, names C00..C13) and the exact threshold
3515297/744.  A node counts as closed only if treechk5 says so.  Byte count and sha256 of each stream are compared with the author's manifest (data)."""
import sys, os, subprocess, re, time
from multiprocessing import Pool
from fractions import Fraction as Fr
W = "/home/factory-user/v2work/"
Z = W + "l7/level7-w2/level6/"; OUT = W + "s8e/r7pipe/"; os.makedirs(OUT, exist_ok=True)
DIG = "0123456789abcdefghijklmnopqrstuvwxyz"
P, Q, TAUGEN = "3515297", "744", "4724.8615"
assert Fr(int(P), int(Q)) == 4725 - Fr(103, 744) and Fr(TAUGEN) < Fr(int(P), int(Q))
def canon_str(s):
    mp = {}; out = []
    for ch in s:
        if ch == '.': out.append('.'); continue
        if ch not in mp: mp[ch] = DIG[len(mp)]
        out.append(mp[ch])
    return ''.join(out)
def str2line(s): return "6 " + " ".join("-1" if ch == "." else str(DIG.index(ch)) for ch in s) + "\n"
md = {}
for l in open(W + "eec/univ14n3.txt"):
    nm, s = l.split(); md[nm] = s
roots = [canon_str(md[k]) for k in sorted(md) if k.startswith("C")]; assert len(roots) == 14
# the author's node file (data): same 14 nodes in the same order?
auth = [canon_str("".join("." if x == "-1" else DIG[int(x)] for x in l.split()[1:])) for l in open(W + "s8e/v2/corollary-S8E/l6b/pair_classes.nodes.txt") if l.strip()]
man = {}
for l in open(W + "s8e/v2/corollary-S8E/l6b/manifest.txt"):
    m = re.search(r"pair class (\d+) .*inner nodes (\d+) \| leaves (\d+) \| largest leaf bound (\S+) .*\| (\d+) bytes \| sha256 (\w+)", l); man[int(m.group(1))] = m.groups()[1:]
def run(i):
    name = "pair%02d" % i; base = OUT + name; root = roots[i]
    open(base + ".node", "w").write(str2line(root))
    cmd = ("PBBDUMP=/dev/fd/3 PBBSRC=%s OMP_NUM_THREADS=1 %spbb raw 128 %s rec 1 40 < %s.node 3>&1 1>%s.sum | tee >(sha256sum > %s.sha) | OMP_NUM_THREADS=2 %strees/treechk5 %s %s %s > %s.out 2> %s.cerr"
           % (name, Z, TAUGEN, base, base, base, W, root, P, Q, base, base))
    t0 = time.time(); rc = subprocess.run(["bash", "-c", cmd]).returncode; dt = time.time() - t0; time.sleep(0.2)
    txt = open(base + ".out").read(); sha = (open(base + ".sha").read().split() or ["?"])[0]
    closed = rc == 0 and "root closed: YES" in txt
    m1 = re.search(r"inner nodes (\d+), leaves (\d+)", txt); m2 = re.search(r"largest leaf bound = (\S+)", txt); m4 = re.search(r"stream: (\d+) bytes", txt)
    mm = man[i]; same = (m4 and m4.group(1) == mm[3] and sha == mm[4]); samecnt = (m1 and m1.group(1) == mm[0] and m1.group(2) == mm[1])
    return "pair class %d | my root = author's node line: %s | %s at %s/%s | inner %s | leaves %s | largest leaf bound %s (author: %s) | bytes %s | sha256 %s | stream equal to the author's manifest: %s; counts equal: %s | %.0f s" % (
        i, "yes" if roots[i] == auth[i] else "NO", "CLOSED" if closed else "NOT CLOSED (exit %d)" % rc, P, Q, m1.group(1) if m1 else "?", m1.group(2) if m1 else "?", m2.group(1) if m2 else "-", mm[2], m4.group(1) if m4 else "?", sha, "yes" if same else "NO", "yes" if samecnt else "NO", dt)
if __name__ == "__main__":
    order = [4, 3, 0, 12, 1, 9, 5, 2, 6, 7, 8, 10, 11, 13]
    with Pool(2) as pool, open(W + "s8e/r7pipe_result.txt", "w") as out:
        for line in pool.imap(run, order):
            out.write(line + "\n"); out.flush(); print(line, flush=True)
