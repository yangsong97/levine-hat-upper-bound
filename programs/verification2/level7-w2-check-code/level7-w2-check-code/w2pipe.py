#!/usr/bin/env python3
"""w2pipe.py -- Verifier 2.  Propositions R3' and R4' of reductions/level7-w2.md (level-6 inputs of Theorem W2_7) with MY checker.
The author's generator pbb (version 17, built from the zip; floating point, decides nothing) is run as a producer of certificates exactly as
in its driver w2_level6.py (pbb raw 128 TAU rec 1 40, PBBDUMP = the stream), and the stream is piped into my stream checker treechk5
with MY node as the root (nodes_d.py: built from the definitions) and the exact threshold:  47171/10 for the representatives of the classes
(ii), (iii), (iv) of type B,  4712 for each of the 128 twisted nodes.  A node counts as closed only if treechk5 says so.
Byte count and sha256 of each stream are compared with the manifest of the zip (data)."""
import sys, os, subprocess, re, time, collections
from multiprocessing import Pool
from fractions import Fraction as Fr
W = "/home/factory-user/v2work/"; sys.path.insert(0, W + "l7")
from nodes_d import *
Z = W + "l7/level7-w2/level6/"; OUT = W + "l7/pipe/"; os.makedirs(OUT, exist_ok=True)
def line2str(line):
    t = line.split(); return canon_str("".join("." if x == "-1" else DIG[int(x)] for x in t[1:]))
def str2line(s): return "6 " + " ".join("-1" if ch == "." else str(DIG.index(ch)) for ch in s) + "\n"
ref6 = {}
for (su, sv) in ((1, 0), (0, 1), (1, 1)):
    for i0 in range(8):
        for i1 in range(8):
            for un in (True, False): ref6[canon(6, node_B(6, 0, 1, 2, 4, su, sv, tops[i0], tops[i1], un))] = (su + 2 * sv, i0, i1, un)
tw6 = {}
for i0 in range(8):
    for i1 in range(8):
        for un in (True, False): tw6[canon(6, node_T(6, 1, 2, 4, 8, 0, tops[i0], tops[i1], un))] = (i0, i1, un, even(tops[i0]) and even(tops[i1]))
man = {}
for l in open(Z + "manifest.txt"):
    f = [x.strip() for x in l.split("|")]; m = re.search(r"(\d+) bytes sha256 (\w+)", l); man[f[0]] = (m.group(1), m.group(2))
jobs = []
B = [l for l in open(Z + "typeB_orbit_reps.txt") if l.strip()]
for i, cl in ((1, "(ii)"), (2, "(iii)"), (3, "(iv)")):
    s = line2str(B[i]); assert s in ref6; jobs.append(("typeB_rep%d" % i, "type B class %s %s" % (cl, ref6[s]), s, "4717.0999999", "47171", "10"))
T = [l for l in open(Z + "twisted_nodes.txt") if l.strip()]; seen = set()
for i, l in enumerate(T):
    s = line2str(l); assert s in tw6 and s not in seen; seen.add(s)
    i0, i1, un, ev = tw6[s]; jobs.append(("twisted_%03d" % i, "twisted t0=%d t1=%d %s%s" % (i0, i1, "united" if un else "split", ", both tops even" if ev else ""), s, "4711.9999999", "4712", "1"))
assert seen == set(tw6)
def run(job):
    name, desc, root, taugen, P, Q = job; base = OUT + name
    open(base + ".node", "w").write(str2line(root))          # MY node, blocks numbered in the order of first occurrence
    cmd = ("PBBDUMP=/dev/fd/3 PBBSRC=%s OMP_NUM_THREADS=1 %spbb raw 128 %s rec 1 40 < %s.node 3>&1 1>%s.sum | tee >(sha256sum > %s.sha) | OMP_NUM_THREADS=2 %strees/treechk5 %s %s %s > %s.out 2> %s.cerr"
           % (name, Z, taugen, base, base, base, W, root, P, Q, base, base))
    t0 = time.time(); rc = subprocess.run(["bash", "-c", cmd]).returncode; dt = time.time() - t0; time.sleep(0.2)
    txt = open(base + ".out").read(); sha = (open(base + ".sha").read().split() or ["?"])[0]
    closed = rc == 0 and "root closed: YES" in txt
    m1 = re.search(r"inner nodes (\d+), leaves (\d+)", txt); m2 = re.search(r"largest leaf bound = (\S+)", txt); m4 = re.search(r"stream: (\d+) bytes", txt)
    same = man.get(name) == (m4.group(1) if m4 else None, sha)
    return "%s | %s | %s at %s/%s | inner %s | leaves %s | largest leaf bound %s | bytes %s | sha256 %s | stream equal to the manifest of the zip: %s | %.0f s" % (
        name, desc, "CLOSED" if closed else "NOT CLOSED (exit %d)" % rc, P, Q, m1.group(1) if m1 else "?", m1.group(2) if m1 else "?", m2.group(1) if m2 else "-", m4.group(1) if m4 else "?", sha, "yes" if same else "NO", dt)
if __name__ == "__main__":
    print("%d nodes" % len(jobs), flush=True)
    with Pool(2) as pool, open(W + "l7/w2pipe_result.txt", "w") as out:
        for line in pool.imap(run, jobs):
            out.write(line + "\n"); out.flush(); print(line, flush=True)
