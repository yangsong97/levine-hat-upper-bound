#!/usr/bin/env python3
"""Check and merge the shards of a d4list run (kit version 2; logs of d4list revision 2 only).
Usage: python3 check_shards.py M merged_leaves_out dir [dir ...]
Every shard r = 0..M-1 must be present exactly once (file shard_<M>_<r>.log in one of the directories).  Per shard:
  log:    revision 2; finished (last line "elapsed"); shard header r of M; kernel symmetry on; refined rule on; 0 leaves
          violating the refined inequality; a thread count T >= 1; the dump line with the strict threshold F = 4860 - L;
          the same L, floor, number of roots, number of tasks, task-generation nodes and root-file coverage as the others;
  dump:   exactly the files shard_<M>_<r>.0 ... .(T-1); every line has 33 integer fields (N30, K, frame sum, 30 block
          numbers forming a restricted-growth string with K blocks); as many lines as "leaves written"; every value above
          the floor (448*N30 > F*2^30);
  table:  the log lists every exact value that occurs among the complete partitions reached and is above the floor, with
          the number of partitions reached at that value; the dump must have exactly these values with exactly these
          numbers of lines (so every partition above the floor that the search reached was written, and nothing else);
          the file shard_<M>_<r>.values (all values of all complete partitions reached) must add up to the number of
          complete partitions reached and agree with the dump above the floor;
  stderr: nothing except the progress lines "task i / n".
Across shards: no partition written twice.  Writes the sorted union (lines: N30 K frameSum b0..b29), prints totals and
the sha256 of the union.  Exit status 0 only if everything holds.
Orbits afterwards: ./d4canon2 4 orbits_solvers_format < merged_leaves > orbits   (finish.sh does all of this)."""
import sys, re, os, glob, collections, hashlib
M = int(sys.argv[1]); outp = sys.argv[2]; dirs = sys.argv[3:]
bad = 0; settings = set(); nodes = 0; leaves = 0; written = 0; lines = []; gen = None; secs = 0.0; allcnt = collections.Counter()
def fail(msg):
    global bad; bad += 1; print("PROBLEM:", msg)
for r in range(M):
    found = [os.path.join(d, f"shard_{M}_{r}.log") for d in dirs if os.path.exists(os.path.join(d, f"shard_{M}_{r}.log"))]
    if len(found) != 1: fail(f"shard {r}: {len(found)} logs found"); continue
    p = found[0]; s = open(p).read(); pre = p[:-4]
    def g(pat):
        m = re.search(pat, s, re.M); return m.group(1) if m else None
    if not g(r"^elapsed ([\d.]+)"): fail(f"shard {r}: unfinished"); continue
    if not re.search(r"^d4list revision 2 ", s, re.M): fail(f"shard {r}: not a log of d4list revision 2"); continue
    if g(r"^SHARD (\d+) of") != str(r) or g(r"^SHARD \d+ of (\d+)") != str(M): fail(f"shard {r}: wrong shard header")
    if "refined frame bound: on" not in s: fail(f"shard {r}: refined rule off")
    if g(r"must be 0\): (\d+)") != "0": fail(f"shard {r}: violations of the refined inequality")
    L = g(r"^L = (\d+):"); F = g(r"target \(4860-L\)/13440 = (\d+)/13440"); T = g(r"^tasks: \d+ \(depth \d+\), threads (\d+), kernel symmetry on")
    if L is None or F is None or int(F) != 4860 - int(L): fail(f"shard {r}: L / floor line"); continue
    if T is None or int(T) < 1: fail(f"shard {r}: thread count or kernel symmetry line"); continue
    L, F, T = int(L), int(F), int(T)
    d = re.search(r"^dump: complete partitions with 13440\*H_4 (>=?) (\d+) are written to \S+, threads (\d+)$", s, re.M)
    if not d or d.group(1) != ">" or int(d.group(2)) != F or int(d.group(3)) != T: fail(f"shard {r}: dump line missing or its threshold is not the floor {F} (strict)")
    settings.add((L, F, g(r"roots used: (\d+)"), g(r"^tasks: (\d+)"), g(r"^task-generation nodes: (\d+)"), g(r"in table, (\d+) in orbit file")))
    gen = int(g(r"^task-generation nodes: (\d+)"))
    nodes += int(g(r"^nodes \(placements tried\): (\d+)")); leaves += int(g(r"^leaves \(complete.*\): (\d+)")); w = int(g(r"leaves written: (\d+)")); written += w
    secs += float(g(r"^elapsed ([\d.]+)"))
    files = [q for q in sorted(glob.glob(pre + ".[0-9]*")) if re.fullmatch(r"\d+", q[len(pre) + 1:])]
    if sorted(files) != sorted(f"{pre}.{i}" for i in range(T)): fail(f"shard {r}: dump files {[os.path.basename(q) for q in files]}, expected one per thread 0..{T - 1}")
    cnt = collections.Counter(); got = 0; low = 0
    for q in files:
        for line in open(q):
            t = line.split()
            if not line.endswith("\n") or len(t) != 33 or not all(x.isdigit() for x in t): fail(f"shard {r}: malformed line in {q}"); continue
            n30, K = int(t[0]), int(t[1]); mx = -1; ok = True
            for b in t[3:]:
                b = int(b)
                if b > mx + 1: ok = False
                mx = max(mx, b)
            if not ok or mx + 1 != K: fail(f"shard {r}: block numbers in {q}")
            if not 448 * n30 > F << 30: low += 1
            cnt[n30] += 1; got += 1; lines.append(line)
    if low: fail(f"shard {r}: {low} written values not above the floor")
    if got != w: fail(f"shard {r}: {got} lines in dump files, log says {w}")
    table = {int(a): int(c) for a, c in re.findall(r"^  (\d+)  [\d.]+  (\d+)$", s, re.M)}
    above = {a: c for a, c in table.items() if 448 * a > F << 30}
    if above != dict(cnt): fail(f"shard {r}: the dump differs from the log's table of values above the floor ({len(above)} values, {sum(above.values())} partitions reached; dump {len(cnt)} values, {got} lines)")
    if sum(above.values()) != w: fail(f"shard {r}: partitions reached above the floor {sum(above.values())}, leaves written {w}")
    if not os.path.exists(pre + ".values"): fail(f"shard {r}: no values file")
    else:
        full = {int(t.split()[0]): int(t.split()[2]) for t in open(pre + ".values") if t.strip()}
        if sum(full.values()) != int(g(r"^leaves \(complete.*\): (\d+)")): fail(f"shard {r}: the values file does not add up to the complete partitions reached")
        if {a: c for a, c in full.items() if 448 * a > F << 30} != dict(cnt): fail(f"shard {r}: the dump differs from the values file above the floor")
    best = g(r"^best leaf: N30 = (\d+)")
    if cnt and int(best) != max(cnt): fail(f"shard {r}: best leaf differs from the largest written value")
    err = [l for l in open(pre + ".err").read().splitlines() if l.strip() and not re.fullmatch(r"task \d+ / \d+", l.strip())] if os.path.exists(pre + ".err") else ["(no .err file)"]
    if err: fail(f"shard {r}: stderr has other lines: {err[:2]}")
    allcnt.update(cnt)
if len(settings) != 1: fail(f"settings differ between shards: {settings}")
if len(set(lines)) != len(lines): fail("duplicate partitions between shards")
lines.sort(); open(outp, "w").writelines(lines)
if not bad:
    L, F, roots, tasks, genn, parts = next(iter(settings))
    print(f"L = {L}, floor {F}, tasks {tasks}, roots {roots}, d=3 partitions covered by the root file {parts}, {M} shards")
    print(f"nodes {nodes - (M - 1) * gen} (sum over shards {nodes}, minus {M - 1} x {gen} task-generation nodes counted in every shard)")
    print(f"complete partitions reached {leaves}, violations of the refined inequality 0, partitions written {written}, total shard time {secs:.0f} s")
    print(f"written values: {len(allcnt)} levels from {448 * max(allcnt) / 2**30} down to {448 * min(allcnt) / 2**30}; per shard the dump equals the table of values above the floor in the log")
    print(f"merged file {outp}: {len(lines)} lines, sha256 {hashlib.sha256(''.join(lines).encode()).hexdigest()}")
print("RESULT:", "ALL SHARDS PRESENT AND CONSISTENT" if not bad else f"{bad} PROBLEM(S)")
sys.exit(1 if bad else 0)
