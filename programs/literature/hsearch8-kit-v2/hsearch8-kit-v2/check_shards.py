#!/usr/bin/env python3
"""Checks that the given hsearch8 logs (one run, or root-range parts of one run) together cover every root exactly once,
that every part ended normally and with identical parameters, and prints the merged totals and the verdict.
A root may be split into task shards (option -shard M r of the engine, "bash run.sh MODE LO HI M R"): it is covered if the
logs contain every r = 0..M-1 exactly once for one M and the tasks run add up to the tasks of the root.
Usage: python3 check_shards.py [--list] [--range LO HI] logs/hsearch8_5_<run>_r*.log
--list        list run: reported partitions are expected (the verdict is about completeness of the list, not about emptiness)
--range LO HI only the roots LO <= index < HI must be covered (for a run that uses two member lists, checked in two parts)"""
import re, sys
from fractions import Fraction as Fr
argv = sys.argv[1:]; LIST = False; RANGE = None; files = []
while argv:
    a = argv.pop(0)
    if a == '--list': LIST = True
    elif a == '--range': RANGE = (int(argv.pop(0)), int(argv.pop(0)))
    else: files.append(a)
seen = {}; hdr = None; tot = {}; ok = True; cpu = 0.0; wall = 0.0; ubest = None; perroot_found = 0; closed = set()
def add(k, v): tot[k] = tot.get(k, 0) + v
for fn in files:
    s = open(fn).read()
    h = (re.search(r"list: (\d+) members, (\d+) levels, floor N = (\d+)", s).groups(), re.search(r"tau = (\d+)/(\d+) \(units 1/13440\), Gamma = (\d+)/(\d+)", s).groups(),
         re.search(r"penalty bound: (\w+), rounds (\d+), K <= (\d+)", s).groups(), re.search(r"shard (\d+) of (\d+)", s).groups(),
         (re.search(r"^(hsearch\d+) ", s, re.M).group(1), (re.search(r"revision (\d+)\)", s) or re.search("()", "")).group(1) or '1', re.search(r"PHI = ([\d ]+);", s).group(1),
          (re.search(r"^split bound: (\w+), K <= (\d+).*?parent: (\w+)", s, re.M) or re.search("()", "")).groups()),
         (re.search(r"upper bound \(exact h minus kappa times the size bound of omega\) is above tau - (\d+)/(\d+)", s) or re.search("()", "")).groups())
    SR, SM = int(h[3][0]), int(h[3][1]); h = h[:3] + h[4:]
    if hdr is None: hdr = h
    if h != hdr: print("DIFFERENT PARAMETERS in", fn); ok = False
    end = re.search(r"^FOUND \(partitions with value above the threshold\): (\d+)\nelapsed ([\d.]+) s", s, re.M)
    if not end or 'UNHANDLED' in s or 'SAMPLED' in s or 'ALL BOUNDS ARE SWITCHED OFF' in s or 'REPLAY' in s or 'proves nothing' in s:
        print("NOT A COMPLETE RUN:", fn); ok = False; continue
    r = re.search(r"roots with value > tau: (\d+); in range: (\d+); closed at the root: (\d+); first-level members before kernel reduction: (\d+); first-level tasks: (\d+) \(run: (\d+)\)", s)
    nroots = int(r.group(1))
    if tot.setdefault('roots', nroots) != nroots: print("number of roots differs:", fn); ok = False
    lines = re.findall(r"^root (\d+): N=(\d+) K=\d+ omega=[\d.]+ (.*?)tasks (\d+) \(run (\d+)\) .*?scored exactly (\d+), found (\d+)", s, re.M)
    if len(lines) != int(r.group(2)): print("root lines missing:", fn); ok = False
    if sum(int(x[4]) for x in lines) != int(r.group(6)): print("tasks run do not add up:", fn); ok = False
    for i, N, cl, T, R, sc, fo in lines:
        i = int(i); perroot_found += int(fo)
        d = seen.setdefault(i, {'M': SM, 'parts': {}, 'tasks': int(T), 'run': 0})
        if d['M'] != SM or d['tasks'] != int(T): print("root", i, "has logs with different shard counts or task counts:", fn); ok = False; continue
        if SR in d['parts']: print("root", i, "shard", SR, "of", SM, "is in two logs:", d['parts'][SR], fn); ok = False; continue
        d['parts'][SR] = fn; d['run'] += int(R)
        if 'CLOSED' in cl: closed.add(i)
    n = [int(x) for x in re.search(r"nodes by number of placed hyperplanes beyond the root \(1\.\.7\+\): ([\d ]+)", s).group(1).split()]
    for d, v in enumerate(n): add('nodes%d' % (d + 1), v)
    add('leaves', int(re.search(r"partitions scored exactly (\d+)", s).group(1))); add('exact omega', int(re.search(r"leaves with exact omega (\d+)", s).group(1)))
    add('found', int(end.group(1))); add('unhandled', int(re.search(r"unhandled terminals \(must be 0\) (\d+)", s).group(1)))
    add('penalty check failures', int(re.search(r"failures \(must be 0\) (\d+)", s).group(1))); add('penalty checks', int(re.search(r"re-verified from scratch (\d+)", s).group(1)))
    add('mismatches', int(re.search(r"mismatches \(must be 0\) (\d+)", s).group(1))); add('bound violations', int(re.search(r"bound violations at scored partitions \(must be 0\) (\d+)", s).group(1)))
    add('penalty skipped', int(re.search(r"penalty bound skipped \(K too large\) (\d+)", s).group(1)))
    m = re.search(r"split bound re-verified from the definition (\d+), split failures \(must be 0\) (\d+)", s)
    if m: add('split checks', int(m.group(1))); add('split failures', int(m.group(2)))
    m = re.search(r"children discarded before evaluation by the penalty system of the parent: (\d+)", s)
    if m: add('children discarded early', int(m.group(1)))
    m = re.search(r"^largest upper bound .*?scored: (-?\d+)/\((\d+)\*2\^(\d+)\) = [-\d.]+; complete partitions written: (\d+)", s, re.M)
    if m:
        u = Fr(int(m.group(1)), int(m.group(2)) << int(m.group(3))); add('written', int(m.group(4)))
        if ubest is None or u > ubest: ubest = u
    wall += float(end.group(2)); u = re.search(r"^user\s+(\d+)m([\d.]+)s", s, re.M)
    if u: cpu += int(u.group(1)) * 60 + float(u.group(2))
if hdr is None: sys.exit("no logs")
nroots = tot.get('roots', 0); lo, hi = (RANGE[0], min(RANGE[1], nroots)) if RANGE else (0, nroots)
part = [i for i, d in sorted(seen.items()) if len(d['parts']) != d['M'] or d['run'] != d['tasks']]
if part: print("ROOTS WITH TASK SHARDS MISSING: %d (first %s)" % (len(part), [(i, "%d of %d shards" % (len(seen[i]['parts']), seen[i]['M'])) for i in part[:10]])); ok = False
tot['closed at the root'] = len(closed); tot['first-level tasks'] = sum(d['tasks'] for d in seen.values()); nsh = sum(1 for d in seen.values() if d['M'] > 1)
missing = [i for i in range(lo, hi) if i not in seen]
if missing: print("ROOTS NOT COVERED: %d (first %s)" % (len(missing), missing[:10])); ok = False
if any(i >= nroots or i < lo or i >= hi for i in seen): print("root index out of range"); ok = False
for k in ('unhandled', 'penalty check failures', 'mismatches', 'bound violations', 'split failures') + (() if LIST else ('found',)):
    if tot.get(k, 0) != 0: print("NONZERO:", k, tot[k]); ok = False
if perroot_found != tot.get('found', 0): print("sum of the per-root found counts differs from the totals"); ok = False
T = Fr(int(hdr[1][0]), int(hdr[1][1])); G = Fr(int(hdr[1][2]), int(hdr[1][3]))
print("tau = %s = %.6f, Gamma = %s, member list: %s members, floor N = %s; logs: %d" % (T, float(T), G, hdr[0][0], hdr[0][2], len(files)))
print("engine %s revision %s, PHI = %s, split bound / K limit / child pre-test: %s" % (hdr[3][0], hdr[3][1], hdr[3][2], " ".join(hdr[3][3]) if hdr[3][3] and hdr[3][3][0] else "-"))
print("roots %d, required range %d-%d, covered %d (%d of them in task shards), closed at the root %d, first-level tasks %d" % (nroots, lo, hi, len(seen) - len(part), nsh, tot.get('closed at the root', 0), tot.get('first-level tasks', 0)))
print("nodes by number of placed hyperplanes beyond the root: " + " ".join(str(tot.get('nodes%d' % d, 0)) for d in range(1, 8)))
print("complete partitions scored exactly %d, of which with exact omega %d; found %d; penalty re-verifications %d (failures %d); penalty bound skipped %d" % (
    tot.get('leaves', 0), tot.get('exact omega', 0), tot.get('found', 0), tot.get('penalty checks', 0), tot.get('penalty check failures', 0), tot.get('penalty skipped', 0)))
if 'split checks' in tot: print("split bound re-verifications %d (failures %d); children discarded by the penalty system of the parent %d" % (tot['split checks'], tot.get('split failures', 0), tot.get('children discarded early', 0)))
if ubest is not None:
    print("largest upper bound (exact h minus kappa times the size bound of omega) over all complete partitions scored: %s = %.6f; complete partitions written to the leaf files: %d%s" % (
        ubest, float(ubest), tot.get('written', 0), (" (those with upper bound > tau - %s/%s, and a sample of the others)" % hdr[4]) if hdr[4] and hdr[4][0] else " (all)"))
print("CPU %.0f s, sum of wall times %.0f s" % (cpu, wall))
if not ok: print("VERDICT: NOT COMPLETE OR NOT CLEAN")
elif RANGE and (lo, hi) != (0, nroots): print("VERDICT: PART %d-%d COMPLETE AND CLEAN (found %d); not a statement about the whole run" % (lo, hi, tot.get('found', 0)))
elif LIST: print("VERDICT: COMPLETE LIST RUN: %d reports; every pair-free partition with 13440*H_5 - ((Gamma-224)/31)*omega_5 > %s is equivalent under the symmetry group to a reported one (given the inputs)" % (tot.get('found', 0), T))
else: print("VERDICT: COMPLETE, NOTHING FOUND: no pair-free partition with 13440*H_5 - ((Gamma-224)/31)*omega_5 > %s (given the inputs)" % T)
sys.exit(0 if ok else 1)
