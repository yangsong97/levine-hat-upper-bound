"""Compare rerun chunk logs of the d=5 search (tau = 4760/13440) with the repository's logs.

Usage: python3 compare_rerun.py <repository root> <rerun dir> [<rerun dir> ...]

For each of the repository's chunk logs (results/d5/Z5_4760/c*.log) the rerun log with the same task
range must be finished and must agree with it in: node count, number of surviving leaves, zero violations,
zero consistency failures, tau, number of roots, task total, lex-leader depth, total number of symmetry
elements, size of the d=4 lists, all self-test counters, the bound settings and (if a leaf survived) the
surviving partition. When both logs come from the engine bb5V the complete logs must be identical after
removing wall-clock lines. Exit status 0 only if all chunks of [0, total) are covered and agree.
"""
import glob, re, sys, os

def norm(s):
    out = []
    for l in s.splitlines():
        if re.match(r"^\[\d+s\]", l) or l.startswith("time split"): continue
        l = re.sub(r"done in [\d.]+s", "done in Xs", l)
        l = re.sub(r"^envelope from [^,]*,", "envelope from F,", l)
        out.append(l)
    return out

def parse(p):
    s = open(p).read()
    c = re.search(r"CHUNK tasks \[(\d+),(\d+)\)", s)
    d = re.search(r"^done in ([\d.]+)s: nodes=(\d+) hyperplane-exacts=(\d+) leaves=(\d+) violations\(H5>tau\)=(\d+) consistencyFail=(\d+)", s, re.M)
    if not c or not d: return None
    def g(pat):
        m = re.search(pat, s, re.M)
        return m.group(1) if m else None
    return dict(lo=int(c.group(1)), hi=int(c.group(2)), secs=float(d.group(1)), nodes=int(d.group(2)), hx=int(d.group(3)),
                leaves=int(d.group(4)), viol=int(d.group(5)), cf=int(d.group(6)),
                engine="V" if "pair-table selftest" in s else "Z",
                tau=g(r"^tau = (\S+) ="), roots=g(r"; roots = (\d+)"), total=g(r"^total tasks generated: (\d+)"),
                lex=g(r"^lex-leader depth (\d+)"), symtotal=g(r"symmetry elements per root \(total (\d+)\)"),
                lists=g(r"^level lists: (\d+) labelled"), evself=g(r"evaluator selftest \(AVX-512 vs SSE\) mismatches: (\d+)"),
                hmself=g(r"hyperplane-map selftest mismatches: (\d+)"), ptself=g(r"pair-table selftest mismatches: (\d+)"),
                pecap=g(r"mismatches against peCap (\d+)"), lexprunes=g(r"lex-leader prunes: (\d+)"),
                bounds=g(r"^bounds: (.*)$"), best=g(r"^best leaf H5 = \S+ asg: (.*)$"), text=norm(s), path=p)

repo_root, dirs = sys.argv[1], sys.argv[2:]
repo = {}
for p in glob.glob(os.path.join(repo_root, "results/d5/Z5_4760/c*.log")):
    r = parse(p); repo[(r["lo"], r["hi"])] = r
rer = {}
for d in dirs:
    for p in glob.glob(os.path.join(d, "c*.log")):
        r = parse(p)
        if r is None: print("unfinished (ignored):", p); continue
        rer.setdefault((r["lo"], r["hi"]), []).append(r)

bad = 0; covered = 0; nodes = 0; secs = 0.0; ident = 0; dup = 0; leaves = 0
print("lo hi repoEngine nodes leaves | rerun: secs status")
for key in sorted(repo):
    a = repo[key]; rs = rer.get(key, [])
    if not rs: print(key[0], key[1], a["engine"], a["nodes"], a["leaves"], "| MISSING"); continue
    dup += len(rs) - 1
    for b in rs:
        errs = []
        for f in ("nodes", "leaves", "tau", "roots", "total", "lex", "symtotal", "lists", "lexprunes", "best"):
            if a[f] != b[f]: errs.append(f"{f}: repo {a[f]} rerun {b[f]}")
        if b["viol"] or b["cf"]: errs.append(f"violations {b['viol']} consistencyFail {b['cf']}")
        for f in ("evself", "hmself", "ptself", "pecap"):
            if b[f] != "0": errs.append(f"{f} = {b[f]}")
        if b["tau"] != "4760/13440" or b["roots"] != "291" or b["total"] != "43500" or b["lex"] != "12" or b["lists"] != "23848160":
            errs.append("unexpected run parameters")
        if not b["bounds"].startswith(a["bounds"]): errs.append("bound settings differ")
        same = ""
        if a["engine"] == "V" and b["engine"] == "V":
            if a["text"] == b["text"]: same = " full log identical"; ident += 1
            else: errs.append("bb5V logs differ beyond wall-clock lines")
        print(key[0], key[1], a["engine"], a["nodes"], a["leaves"], "|", b["secs"], ("OK" + same) if not errs else "DIFF " + "; ".join(errs), os.path.dirname(b["path"]))
        if errs: bad += 1
    covered += 1; nodes += rs[0]["nodes"]; secs += rs[0]["secs"]; leaves += rs[0]["leaves"]
extra = sorted(set(rer) - set(repo))
if extra: print("rerun ranges that are not repository chunks (ignored):", extra)
pos = 0; contiguous = True
for lo, hi in sorted(k for k in repo if k in rer):
    if lo != pos: contiguous = False; break
    pos = hi
total = int(next(iter(repo.values()))["total"])
complete = contiguous and pos == total and covered == len(repo)
print(f"repository chunks: {len(repo)}; rerun and compared: {covered}; with differences: {bad}; duplicates: {dup}; "
      f"bb5V-vs-bb5V logs fully identical: {ident}")
print(f"rerun nodes {nodes} (repository total {sum(r['nodes'] for r in repo.values())}), rerun leaves {leaves}, rerun chunk time {secs/60:.1f} min")
print("RESULT:", "COMPLETE AND IDENTICAL" if complete and not bad else ("INCOMPLETE, no differences so far" if not bad else "DIFFERENCES FOUND"))
sys.exit(0 if complete and not bad else 1)
