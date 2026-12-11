#!/usr/bin/env python3
"""close_accept_parts.py [--partial] DIR F_NUM F_DEN [EXPECTED]

Central acceptance of one complete copy of a run with rule "top" (topclose) whose leaf files stayed on the machines:
close_accept.py for runs with millions of recorded leaves.  Every machine has reduced its shards with reduce_leaves.sh.

DIR (flat; the unzipped zips of all machines of ONE copy): shard_i.log, shard_i.meta, shard_i.leafdig, shard_i.closedcheck of
ALL shards; for every machine tag T: part_T.manifest, leaves_T.tbcheck and, if the machine has leaves, part_T.txt (orbit file
written by d5orbits_stream) and ORBITS_T.txt.  f = F_NUM/F_DEN must be the tau of the run.
EXPECTED (optional): non-comment lines "representative exact_K_5 ..." (d5orbits canonical representative, K_5 as a fraction);
the lines with K_5 > f (strict) are the orbits the run is expected to record.

Steps (each prints its result; the script stops at the first failure):
 1. check_d5_runs_lowmem.py DIR : coverage of all roots, counts, per-root leaf digests (.leafdig), CLOSELIST lines, verdicts of
    the foreign test of the closed nodes of every shard.
 2. check_floor.py DIR : the d=4 list is registered with a floor <= the floor argument of the run.
 3. manifests: every shard of the run is in exactly one manifest with the number of leaf lines of its log (above=) (v7.2: a
    shard that was run in pieces has the file pieces_i.txt of assemble_pieces.py instead, and the manifests of exactly the
    piece tags listed there, each with the leaves of the table, which add up to above= of the assembled log); per tag
    the foreign program answered "nodes n, top-complete 0" on the n leaves of the tag (no recorded leaf is top-blind),
    d5orbits_stream read n leaves and ended with D5ORBITS OK (exact K_5 recomputed and compared with the engine's value of
    every leaf), and the part file has the sha256 of the manifest.
 4. merge_d5_orbits.py: orbit file of the union of the parts -> DIR/exceptions5.txt; its input leaves = leaves of the run.
 5. the representatives of DIR/exceptions5.txt: pair-free and not top-blind by check_top_nodes.py (own, all 1,240 planes) and
    by tb_node_check (foreign).  (Top-blindness is invariant under G_5: an element of G_5 maps the planes onto the planes and
    the six classes of a plane onto the six classes of its image, keeping "same type"; the 8 tops are all perfect matchings
    of the classes without a pair of equal type.  So this repeats step 3 on one member of every orbit, with both programs.)
 6. comparison with EXPECTED by canonical representative: missing (expected, not recorded: an ERROR of the run or of the
    expectation) and new (recorded, not expected: to be reported) orbits.
Last line: 'CLOSURE ACCEPTED ...', 'CLOSURE ACCEPTED WITH NEW ORBITS ...' or 'CLOSURE ACCEPTANCE FAILED ...'.

--partial: for a look at the orbits recorded so far (some machines only).  Step 1 is replaced by reading the logs present,
step 3 demands the manifests to cover exactly the shards present; the last line starts with 'PARTIAL, NOT AN ACCEPTANCE'.
Two copies: check_d5_runs_lowmem.py DIR1 DIR2 (RERUN IDENTICAL: all per-root counts and leaf digests) and
cmp DIR1/exceptions5.txt DIR2/exceptions5.txt (the merged orbit file is a function of the set of recorded leaves)."""
import sys, os, glob, re, subprocess, hashlib, tempfile
from fractions import Fraction as Fr
def main():
    a = sys.argv[1:]; partial = "--partial" in a
    if partial: a.remove("--partial")
    if len(a) < 3: print(__doc__); sys.exit(2)
    here = os.path.dirname(os.path.abspath(__file__)); d = a[0].rstrip("/"); fn, fd = int(a[1]), int(a[2]); f = Fr(fn, fd)
    exp = a[3] if len(a) > 3 else None
    def run(cmd, out):
        r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT); open(os.path.join(d, out), "wb").write(r.stdout)
        return r.returncode, r.stdout.decode().strip().split("\n")
    def stop(msg): print("CLOSURE ACCEPTANCE FAILED: " + msg); sys.exit(1)
    # leaves of every shard, from the SUMMARY lines of the logs
    shard_leaves = {}; nsh = None
    for p in sorted(glob.glob(os.path.join(d, "*.log"))):
        head = open(p).readline()
        if not head.startswith("d5glue "): continue
        if " piece=" in head: stop("%s is the log of a piece, not of a shard; assemble the pieces of the shard first (assemble_pieces.py)" % p)   # v7.2
        if (" tau=%d/%d " % (fn, fd)) not in head: stop("%s is not a run at tau = %d/%d" % (p, fn, fd))
        s = [l for l in open(p) if l.startswith("SUMMARY ")]
        if len(s) != 1: stop(p + ": no SUMMARY line (shard not finished)")
        m = re.search(r" shard=(\d+)/(\d+) .* above=(\d+) ", s[0])
        if not m: stop(p + ": malformed SUMMARY line")
        i, n, ab = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if nsh is None: nsh = n
        if n != nsh or i in shard_leaves: stop("shard %d/%d twice or with another number of shards" % (i, n))
        shard_leaves[i] = ab
    if not shard_leaves: stop("no logs in " + d)
    total = sum(shard_leaves.values())
    if partial:
        print("PARTIAL: %d of %d shards present, %d leaves; step 1 (coverage) skipped" % (len(shard_leaves), nsh, total))
    else:
        rc, o = run(["python3", os.path.join(here, "check_d5_runs_lowmem.py"), d], "CHECK.txt"); print(o[-1])
        if rc or not o[-1].startswith("D5 CLOSURE COVERAGE OK"): stop("coverage (step 1)")
        if ("tau=%d/%d " % (fn, fd)) not in o[-1]: stop("the run is not at tau = %d/%d" % (fn, fd))
        if sorted(shard_leaves) != list(range(nsh)): stop("shards missing among the logs")
        rc, o = run(["python3", os.path.join(here, "check_floor.py"), d], "FLOOR.txt"); print(o[-1])
        if rc: stop("floor of the d=4 list (step 2)")
    # v7.2, shards in pieces: pieces_i.txt (written by assemble_pieces.py with the files of shard i) lists the tags of the pieces of shard i
    # and their leaves; the manifests of exactly these tags stand for the one manifest of the shard
    ptag = {}; pshard = {}; pman = {}
    for pp in sorted(glob.glob(os.path.join(d, "pieces_*.txt"))):
        pl = open(pp).read().split("\n"); m = re.match(r"# pieces v1: shard (\d+)/(\d+) in (\d+) pieces ", pl[0])
        if not m: stop(pp + ": header")
        i, P = int(m.group(1)), int(m.group(3)); ent = []; lv = 0
        if os.path.basename(pp) != "pieces_%d.txt" % i or int(m.group(2)) != nsh or i in pshard or i not in shard_leaves: stop(pp + ": shard of the table")
        for l in pl[1:]:
            t = l.split()
            if t and t[0] == "piece":
                if len(t) < 6 or t[2] != "tag" or t[4] != "leaves" or t[3] in ptag: stop(pp + ": malformed line or tag twice")
                kv = dict(zip(t[6::2], t[7::2]))
                if not re.fullmatch(r"[0-9a-f]{64}", kv.get("manifest_sha256", "")): stop(pp + ": no manifest_sha256 for the tag " + t[3])
                pman[t[3]] = kv["manifest_sha256"]
                ptag[t[3]] = (i, int(t[5])); ent.append(t[1]); lv += int(t[5])
        if ent != ["%d/%d" % (q, P) for q in range(P)]: stop(pp + ": the table does not list the pieces 0 .. %d in order" % (P - 1))
        if lv != shard_leaves[i]: stop("%s: the leaves of the pieces (%d) do not add up to above=%d of the log of shard %d" % (pp, lv, shard_leaves[i], i))
        pshard[i] = (P, set())
    # step 3: manifests
    seen = {}; parts = []; mans = sorted(glob.glob(os.path.join(d, "part_*.manifest")))
    if not mans: stop("no part_*.manifest in " + d)
    for mp in mans:
        tag = os.path.basename(mp)[5:-9]; lines = open(mp).read().split("\n"); n = 0; psha = None; tot = None
        if not lines[0].startswith("# part manifest v1: ") or not lines[0].endswith(" f = %d/%d" % (fn, fd)): stop(mp + ": header (floor)")
        # v7.3: the manifest of a piece must be the file that assemble_pieces.py read (its sha256 is in the table of the shard)
        if tag in ptag and hashlib.sha256(open(mp, "rb").read()).hexdigest() != pman[tag]: stop("manifest of the piece tag %s: its sha256 differs from manifest_sha256 of pieces_%d.txt (not the manifest that was assembled)" % (tag, ptag[tag][0]))
        for l in lines[1:]:
            t = l.split()
            if not t: continue
            if t[0] == "shard":
                if len(t) != 6 or t[2] != "leaves" or t[4] != "above_sha256": stop(mp + ": malformed line")
                i, k = int(t[1]), int(t[3])
                if tag in ptag:   # manifest of a piece: its shard with the leaves of the table, nothing else
                    if ptag[tag] != (i, k) or tag in pshard[i][1]: stop("manifest of the piece tag %s: shard %d with %d leaves; pieces_%d.txt has shard %d with %d leaves (or the line is there twice)" % (tag, i, k, ptag[tag][0], ptag[tag][0], ptag[tag][1]))
                    pshard[i][1].add(tag); n += k; continue
                if i in pshard: stop("shard %d is in pieces, but the manifest of %s is not one of its piece tags" % (i, tag))
                if i in seen: stop("shard %d is in two manifests (%s, %s)" % (i, seen[i], tag))
                if i not in shard_leaves: stop("shard %d of manifest %s has no log" % (i, tag))
                if shard_leaves[i] != k: stop("shard %d: %d leaf lines in the manifest of %s, above=%d in the log" % (i, k, tag, shard_leaves[i]))
                seen[i] = tag; n += k
            elif t[0] == "total": tot = int(t[2])
            elif t[0] == "orbits:": norb = int(t[1]); psha = t[3]
        if tot != n or psha is None: stop(mp + ": totals")
        tb = os.path.join(d, "leaves_%s.tbcheck" % tag)
        if not os.path.exists(tb) or open(tb).read().strip() != "nodes %d, top-complete 0" % n: stop("tag %s: the foreign verdict on its %d leaves is missing or not 'top-complete 0'" % (tag, n))
        if n:
            pp = os.path.join(d, "part_%s.txt" % tag); op = os.path.join(d, "ORBITS_%s.txt" % tag)
            if not os.path.exists(pp) or not os.path.exists(op): stop("tag %s: part file or report missing" % tag)
            if hashlib.sha256(open(pp, "rb").read()).hexdigest() != psha: stop("tag %s: sha256 of the part file differs from the manifest" % tag)
            ol = open(op).read().strip().split("\n")
            if ol[-1] != "D5ORBITS OK" or not any(re.match(r"input: %d leaves \(%d with values from the engine, all equal to the recomputed values[;)]" % (n, n), x) for x in ol): stop("tag %s: report of d5orbits_stream: not D5ORBITS OK on %d leaves with all engine values confirmed" % (tag, n))
            if sum(1 for x in open(pp) if x.strip() and not x.startswith("#")) != norb: stop("tag %s: number of orbits of the part file" % tag)
            parts.append(pp)
        elif psha != "-": stop(mp + ": part file without leaves")
    for i in sorted(pshard):
        if len(pshard[i][1]) != pshard[i][0]: stop("shard %d: manifests of %d of its %d pieces" % (i, len(pshard[i][1]), pshard[i][0]))
        seen[i] = "%d pieces" % pshard[i][0]
    if sorted(seen) != sorted(shard_leaves): stop("shards without manifest: %s" % " ".join(str(i) for i in sorted(set(shard_leaves) - set(seen))))
    print("manifests: %d tags cover the %d shards; %d leaves, each tested by the foreign program on its machine (top-complete 0) and reduced by d5orbits_stream with the engine's exact values confirmed" % (len(mans), len(seen), total))
    recorded = {}; recline = {}; ex = os.path.join(d, "exceptions5.txt")
    if os.path.exists(ex): os.remove(ex)
    if parts:
        rc, o = run(["python3", os.path.join(here, "merge_d5_orbits.py"), str(fn), str(fd), ex] + parts, "MERGE.txt"); print(o[-1])
        m = re.search(r"D5 ORBITS MERGED: .* (\d+) orbits \((\d+) with K > f = %d/%d, (\d+) not above f\), (\d+) input leaves" % (fn, fd), o[-1])
        if rc or not m: stop("merge of the orbit files (step 4)")
        if int(m.group(4)) != total: stop("the parts hold %s leaves, the logs %d (step 4)" % (m.group(4), total))
        if int(m.group(3)) != 0: stop("an orbit of the parts is not above f (step 4)")
        for l in open(ex):
            t = l.split()
            if t and not l.startswith("#") and len(t[0]) == 62: recorded[t[0]] = t[-1]; recline[t[0]] = l
        if len(recorded) != int(m.group(1)): stop("orbit file (step 4)")
        reps = sorted(recorded)
        with tempfile.NamedTemporaryFile("w", suffix=".above", delete=False) as tf:
            for x in reps: tf.write("A 0 %s 0 0 0 0\n" % x)
        rc, o = run(["python3", os.path.join(here, "check_top_nodes.py"), tf.name], "REPS.txt"); os.remove(tf.name)
        print("representatives, own check: " + o[-2])
        if rc or o[-1] != "TOP NODES OK" or ("recorded leaves checked: %d; failures: 0" % len(reps)) not in o[-2]: stop("a representative is top-blind or not pair-free (step 5)")
        r = subprocess.run([os.path.join(here, "bin", "tb_node_check")], input=("\n".join(reps) + "\n").encode(), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        msg = r.stderr.decode().strip(); print("representatives, foreign program: " + msg)
        if r.returncode or msg != "nodes %d, top-complete 0" % len(reps): stop("the foreign program finds a top-blind representative (step 5)")
    else:
        if total: stop("leaves without orbit files")
        print("recorded leaves: none")
    want = {}
    if exp:
        for l in open(exp):
            t = l.split()
            if t and not l.startswith("#") and len(t[0]) == 62 and Fr(t[1]) > f: want[t[0]] = t[1]
    missing = sorted(set(want) - set(recorded)); new = sorted(set(recorded) - set(want))
    # run below run J: both differences are written out in full (the first lines are also printed, as before)
    if exp:
        with open(os.path.join(d, "missing_orbits5.txt"), "w") as fo:
            for x in missing: fo.write("%s %s\n" % (x, want[x]))
        with open(os.path.join(d, "new_orbits5.txt"), "w") as fo:
            for x in new: fo.write(recline[x])
        print("comparison with the expected file: expected and not recorded (missing): %d, listed in %s; recorded and not expected (new): %d, written in full (lines of exceptions5.txt) to %s" % (len(missing), os.path.join(d, "missing_orbits5.txt"), len(new), os.path.join(d, "new_orbits5.txt")))
    for x in missing[:20]: print("MISSING (expected, not recorded): %s K_5 = %s" % (x, want[x]))
    for x in new[:50]: print("NEW (recorded, not expected): %s K_5 = %s" % (x, recorded[x]))
    summary = "f = %d/%d: %d leaves recorded in %d orbits; expected orbits with K_5 > f: %d; missing %d, new %d" % (fn, fd, total, len(recorded), len(want), len(missing), len(new))
    if partial: print("PARTIAL, NOT AN ACCEPTANCE (%d of %d shards): %s" % (len(shard_leaves), nsh, summary)); sys.exit(0)
    if missing: stop(summary + " (an expected orbit was not recorded: step 6)")
    if new: print("CLOSURE ACCEPTED WITH NEW ORBITS: " + summary + "; the certified statement holds with the recorded set (DIR/exceptions5.txt); the new orbits are not in the expected set: report them (all of them are in DIR/new_orbits5.txt)")
    else: print("CLOSURE ACCEPTED: " + summary + (": the recorded set equals the expected set" if want else ": nothing recorded, every pair-free partition with K_5 > f is top-blind"))
main()
