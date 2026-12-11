#!/usr/bin/env python3
"""compare_copies.py DIR1 DIR2

Job-by-job comparison of the second copy of a closure run with the first, for runs whose second copy publishes no orbit
files (reduce_leaves.sh with NOPART=1).  DIR1, DIR2: the flat directories of the two copies as given to
close_accept_parts.py (the unzipped zips of all jobs of the copy; shards run in pieces assembled by assemble_pieces.py,
which copies the files of the piece tags into the directory).

A job is one call of reduce_leaves.sh: one tag, one manifest part_T.manifest.  Its key is (the shards of the manifest,
the piece p/P if the run name of the manifest ends with _pc<p>of<P>).  Tags are free and may differ between the copies.
Demanded (the script stops at the first failure):
 1. Both directories have the same keys, every key once: the two copies were cut into the same jobs (same shards per job,
    same number of pieces of a shard).
 2. For every job: both manifests name the same f, the same number of leaf lines for every shard, the same total, the same
    number of orbits and the same sha256 of the orbit file (line "orbits: N part_sha256 H").  The orbit file of a job is a
    function of the set of its leaves (canonical representatives in sorted order with the recomputed integers and the number
    of leaves of every orbit), so equal hashes say that the two machines derived the same orbit file from their own leaves.
 3. For every job of DIR2 (the copy without orbit files) with n > 0 leaves: leaves_T.tbcheck reads "nodes n, top-complete 0";
    ORBITS_T.txt (the report of d5orbits_stream) ends with D5ORBITS OK, read n leaves with all engine values confirmed, and
    reports N orbits, all above f.  A job without leaves must have "orbits: 0 part_sha256 -".
 4. For every job of DIR1 with leaves: part_T.txt is present, has the sha256 of its manifest and N orbit lines (this repeats
    step 3 of close_accept_parts.py DIR1).  If DIR2 also holds part_T.txt for a job, the same is demanded of it.
 5. Every shard log of DIR1 (shard_i.log) has its shard in exactly one plain job or, for a shard in pieces, in the P pieces of
    its table pieces_i.txt, in DIR1 and in DIR2; the two directories hold logs of the same shards.
 6. In both directories the leaf lines of the manifests are those of the logs: for a plain job the number of every shard equals
    above= of the SUMMARY line of shard_i.log; for a shard in pieces every piece manifest has the leaves of its line in
    pieces_i.txt and the pieces add up to above= of the assembled log.
 7. The two members of a pair are different runs: for a plain job the files shard_i.log of the two directories have different
    sha256; for a shard in pieces the logs of piece p (log_sha256 of the two tables) differ for every p, and so do the assembled
    logs.  (A zip of copy 1 without its orbit file, offered as copy 2, would pass every other test.)
exceptions5.txt of copy 2 is not computed anywhere: it is the merge of the orbit files of the jobs, and by item 2 these are
byte for byte (sha256) the orbit files of copy 1, whose merge close_accept_parts.py DIR1 has made and tested.
Not compared here: the logs and the leaf digests (check_d5_runs_lowmem.py DIR1 DIR2: RERUN IDENTICAL) and the record itself
(close_accept_parts.py DIR1 ...).  The sha256 of the leaf files (above_sha256) differ between two runs, because the order of
the leaf lines inside a root depends on the threads.
Last line: 'COPIES EQUAL BY JOB: ...' or 'COPIES DIFFER: ...' (exit status 1)."""
import sys, os, re, glob, hashlib
def stop(msg): print("COPIES DIFFER: " + msg); sys.exit(1)
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def jobs(d):
    out = {}; mans = sorted(glob.glob(os.path.join(d, "part_*.manifest")))
    if not mans: stop("no part_*.manifest in " + d)
    for mp in mans:
        tag = os.path.basename(mp)[5:-9]; lines = open(mp).read().split("\n")
        m = re.match(r"# part manifest v1: run (\S+) tag (\S+) f = (\d+)/(\d+)$", lines[0])
        if not m or m.group(2) != tag: stop(mp + ": header")
        pm = re.search(r"_pc(\d+)of(\d+)$", m.group(1)); piece = (int(pm.group(1)), int(pm.group(2))) if pm else None
        shards = {}; tot = None; norb = None; psha = None; nextra = 0
        for l in lines[1:]:
            t = l.split()
            if not t: continue
            if t[0] == "shard":
                if len(t) != 6 or t[2] != "leaves" or t[4] != "above_sha256" or int(t[1]) in shards: stop(mp + ": malformed shard line or shard twice")
                shards[int(t[1])] = int(t[3])
            elif t[0] == "total" and len(t) == 3 and t[1] == "leaves" and tot is None: tot = int(t[2])
            elif t[0] == "orbits:" and len(t) == 4 and t[2] == "part_sha256" and norb is None: norb = int(t[1]); psha = t[3]
            elif t[0] in ("digest:", "closed:", "leaves:"): nextra += 1
            else: stop(mp + ": unknown line: " + l[:60])
        if not shards or tot != sum(shards.values()) or norb is None: stop(mp + ": shards, total or orbit line")
        if not (re.fullmatch(r"[0-9a-f]{64}", psha) if tot else (psha == "-" and norb == 0)): stop(mp + ": orbit line (hash, or orbits without leaves)")
        key = (tuple(sorted(shards)), piece)
        if key in out: stop("%s: the job %s is in two manifests (%s, %s)" % (d, name(key), out[key]["tag"], tag))
        out[key] = dict(tag=tag, f=(int(m.group(3)), int(m.group(4))), shards=shards, total=tot, norb=norb, psha=psha, mp=mp)
    return out
def name(key): return "shard%s %s%s" % ("s" if len(key[0]) > 1 else "", ",".join(str(i) for i in key[0]), " piece %d/%d" % key[1] if key[1] else "")
def reports(d, j, key):
    tag, n, norb = j["tag"], j["total"], j["norb"]
    tb = os.path.join(d, "leaves_%s.tbcheck" % tag)
    if not os.path.exists(tb) or open(tb).read().strip() != "nodes %d, top-complete 0" % n: stop("%s, tag %s of %s: the foreign verdict on its %d leaves is missing or not 'top-complete 0'" % (name(key), tag, d, n))
    if not n: return
    op = os.path.join(d, "ORBITS_%s.txt" % tag)
    if not os.path.exists(op): stop("%s, tag %s of %s: no report of d5orbits_stream" % (name(key), tag, d))
    ol = open(op).read().strip().split("\n")
    if ol[-1] != "D5ORBITS OK" or not any(re.match(r"input: %d leaves \(%d with values from the engine, all equal to the recomputed values[;)]" % (n, n), x) for x in ol): stop("%s, tag %s of %s: report of d5orbits_stream: not D5ORBITS OK on %d leaves with all engine values confirmed" % (name(key), tag, d, n))
    if not any(re.match(r"orbits under G_5: %d, of which %d with K > f = %d/%d and 0 not above f$" % (norb, norb, j["f"][0], j["f"][1]), x) for x in ol): stop("%s, tag %s of %s: the report of d5orbits_stream does not state %d orbits, all above f" % (name(key), tag, d, norb))
def partfile(d, j, key, must):
    pp = os.path.join(d, "part_%s.txt" % j["tag"])
    if not os.path.exists(pp):
        if must and j["total"]: stop("%s, tag %s of %s: no orbit file part_%s.txt" % (name(key), j["tag"], d, j["tag"]))
        return 0
    if not j["total"]: stop("%s, tag %s of %s: orbit file without leaves" % (name(key), j["tag"], d))
    if sha(pp) != j["psha"]: stop("%s, tag %s of %s: sha256 of the orbit file differs from its manifest" % (name(key), j["tag"], d))
    if sum(1 for x in open(pp) if x.strip() and not x.startswith("#")) != j["norb"]: stop("%s, tag %s of %s: number of orbits of the orbit file" % (name(key), j["tag"], d))
    return 1
def tables(d):   # shard -> (P, tags, leaves, sha256 of the piece logs) for the shards in pieces (pieces_i.txt of assemble_pieces.py)
    out = {}
    for pp in sorted(glob.glob(os.path.join(d, "pieces_*.txt"))):
        pl = open(pp).read().split("\n"); m = re.match(r"# pieces v1: shard (\d+)/(\d+) in (\d+) pieces ", pl[0])
        if not m or os.path.basename(pp) != "pieces_%s.txt" % m.group(1): stop(pp + ": header")
        P = int(m.group(3)); tags = []; lv = []; lg = []
        for l in pl[1:]:
            t = l.split()
            if not t or t[0] != "piece": continue
            kv = dict(zip(t[6::2], t[7::2]))
            if len(t) < 6 or t[1] != "%d/%d" % (len(tags), P) or t[2] != "tag" or t[4] != "leaves" or not re.fullmatch(r"[0-9a-f]{64}", kv.get("log_sha256", "")): stop(pp + ": malformed line")
            tags.append(t[3]); lv.append(int(t[5])); lg.append(kv["log_sha256"])
        if len(tags) != P or len(set(tags)) != P: stop(pp + ": number of pieces")
        out[int(m.group(1))] = (P, tags, lv, lg)
    return out
def logshards(d):   # shard -> (above= of its SUMMARY line, sha256 of the log file)
    out = {}
    for p in sorted(glob.glob(os.path.join(d, "shard_*.log"))):
        m = re.fullmatch(r"shard_(\d+)\.log", os.path.basename(p))
        if not m or not open(p).readline().startswith("d5glue "): continue
        s = [l for l in open(p) if l.startswith("SUMMARY ")]; a = re.search(r" shard=(\d+)/\d+ .* above=(\d+) ", s[0]) if len(s) == 1 else None
        if not a or int(a.group(1)) != int(m.group(1)): stop(p + ": no SUMMARY line of this shard (shard not finished)")
        out[int(m.group(1))] = (int(a.group(2)), sha(p))
    return out
def cover(d, J, T):
    L = logshards(d)
    if not L: stop("no shard logs in " + d)
    plain = {}; pieces = {}
    for key, j in J.items():
        for i in key[0]:
            if key[1]:
                if len(key[0]) != 1: stop("%s: a piece job with several shards (tag %s)" % (d, j["tag"]))
                pieces.setdefault(i, {})[key[1]] = j["tag"]
            else:
                if i in plain: stop("%s: shard %d is in two plain jobs (%s, %s)" % (d, i, plain[i], j["tag"]))
                plain[i] = j["tag"]
    for i in sorted(L):
        if i in T:
            P, tags, lv, lg = T[i]
            if i in plain: stop("%s: shard %d is in pieces (pieces_%d.txt) and in the plain job %s" % (d, i, i, plain[i]))
            if sorted(pieces.get(i, {})) != [(p, P) for p in range(P)] or [pieces[i][(p, P)] for p in range(P)] != tags: stop("%s: shard %d: the piece manifests are not those of the %d pieces of pieces_%d.txt" % (d, i, P, i))
            for p in range(P):
                if J[((i,), (p, P))]["shards"][i] != lv[p]: stop("%s: shard %d piece %d/%d: %d leaf lines in the manifest of %s, %d in pieces_%d.txt" % (d, i, p, P, J[((i,), (p, P))]["shards"][i], tags[p], lv[p], i))
            if sum(lv) != L[i][0]: stop("%s: shard %d: the pieces have %d leaf lines, the assembled log says above=%d" % (d, i, sum(lv), L[i][0]))
        else:
            if i in pieces: stop("%s: shard %d has piece manifests but no table pieces_%d.txt (not assembled)" % (d, i, i))
            if i not in plain: stop("%s: shard %d has a log but no manifest" % (d, i))
            k = [j for key, j in J.items() if not key[1] and i in key[0]][0]
            if k["shards"][i] != L[i][0]: stop("%s: shard %d: %d leaf lines in the manifest of %s, above=%d in the log" % (d, i, k["shards"][i], k["tag"], L[i][0]))
    extra = sorted((set(plain) | set(pieces)) - set(L))
    if extra: stop("%s: manifests for shards without a log: %s" % (d, " ".join(str(i) for i in extra[:10])))
    return L
def main():
    if len(sys.argv) != 3: print(__doc__); sys.exit(2)
    d1, d2 = sys.argv[1].rstrip("/"), sys.argv[2].rstrip("/")
    if os.path.realpath(d1) == os.path.realpath(d2): stop("DIR1 and DIR2 are the same directory")
    J1, J2 = jobs(d1), jobs(d2); T1, T2 = tables(d1), tables(d2)
    only1 = sorted(set(J1) - set(J2)); only2 = sorted(set(J2) - set(J1))
    if only1 or only2: stop("the copies are not cut into the same jobs: %d jobs only in %s (first: %s), %d only in %s (first: %s)" % (len(only1), d1, name(only1[0]) if only1 else "-", len(only2), d2, name(only2[0]) if only2 else "-"))
    L1, L2 = cover(d1, J1, T1), cover(d2, J2, T2)
    if set(L1) != set(L2): stop("the two directories hold logs of different shards")
    if {i: v[0] for i, v in T1.items()} != {i: v[0] for i, v in T2.items()}: stop("the two copies have different shards in pieces or different numbers of pieces")
    for i in sorted(L1):   # item 7: two runs, not one run twice
        if L1[i][1] == L2[i][1]: stop("shard %d: shard_%d.log is the same file in both directories (sha256 %s): one run, not two" % (i, i, L1[i][1]))
        if i in T1:
            same = [p for p in range(T1[i][0]) if T1[i][3][p] == T2[i][3][p]]
            if same: stop("shard %d piece %d/%d: the log of the piece is the same in both copies (sha256 %s): one run, not two" % (i, same[0], T1[i][0], T1[i][3][same[0]]))
    leaves = 0; n1 = n2 = 0; withleaves = 0
    for key in sorted(J1, key=lambda k: (k[0], k[1] or (-1, -1))):
        a, b = J1[key], J2[key]
        if a["f"] != b["f"]: stop("%s: the manifests name different f" % name(key))
        if a["shards"] != b["shards"] or a["total"] != b["total"]: stop("%s: leaf lines %s in %s (tag %s), %s in %s (tag %s)" % (name(key), a["shards"], d1, a["tag"], b["shards"], d2, b["tag"]))
        if a["norb"] != b["norb"] or a["psha"] != b["psha"]: stop("%s: orbit files differ: %d orbits, sha256 %s in %s (tag %s); %d orbits, sha256 %s in %s (tag %s)" % (name(key), a["norb"], a["psha"], d1, a["tag"], b["norb"], b["psha"], d2, b["tag"]))
        reports(d2, b, key); n1 += partfile(d1, a, key, True); n2 += partfile(d2, b, key, False)
        leaves += a["total"]; withleaves += 1 if a["total"] else 0
    np = sum(1 for k in J1 if k[1]); f = sorted(set(j["f"] for j in J1.values()))
    if len(f) != 1: stop("manifests with different f in " + d1)
    print("COPIES EQUAL BY JOB: f = %d/%d: %d jobs (%d plain, %d pieces of %d shards) cover the %d shards in both copies; %d leaves, in both copies the numbers of the logs; every job has the same number of leaf lines per shard, the same number of orbits and the same sha256 of the orbit file in both copies; the two members of every pair are different runs (logs differ); copy 2: foreign verdict 'top-complete 0' and report D5ORBITS OK with all engine values confirmed at each of the %d jobs with leaves; orbit files present and equal to their manifests: %d in %s, %d in %s; exceptions5.txt of copy 2 is not computed: it is the merge of orbit files that are byte-identical to those of copy 1" % (f[0][0], f[0][1], len(J1), len(J1) - np, np, len(T1), len(L1), leaves, withleaves, n1, d1, n2, d2))
main()
