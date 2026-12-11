#!/usr/bin/env python3
"""ladder_check.py -- Verifier 2.  One root of the level-6 class trees for the rung of level 7 at the level-5 floor 585615/124
(reductions/corollary-S9-F.md, Section 3), checked with MY exact stream checker treechk6 (unchanged; integers only).

  usage:  GENERATOR ... | python3 ladder_check.py KEY [OUTDIR]          (the certificate stream on standard input; OUTDIR default: out)

  KEY     either a NAME of roots1306.txt or a root string of 126 characters ('.' = label not placed; any block names: they are renamed in the
          order of their first occurrence before the comparison).  A KEY that is not one of MY 1,306 roots is REFUSED (exit 4, nothing is read).
  The root string and the threshold P/Q given to treechk6 are ALWAYS those of roots1306.txt, never anything taken from the stream or the caller.

  What is written:  OUTDIR/NAME.chk = header (name, family, threshold, root, bytes and sha256 of the stream as it was read here, sha256 of
  roots1306.txt, of treechk6.cpp and of the binary), the complete output of treechk6, and the line VERDICT.  The stream is not stored.
  One summary line on standard output.  Exit 0 iff ACCEPTED.

  ACCEPTED means all of:  treechk6 exit code 0 and "root closed: YES" and the tree not rejected;  the bytes counted by treechk6 = the bytes
  read here;  and treechk6 printed its statement.  The statement certified is (G_N, P/Q) of reductions/corollary-S9.md, Section 1, in one of
  two forms, and the verdict line says which:
      n_E = 0   "every pair-free completion P of the root has 13440 H_6(P) <= P/Q"                                   (the stronger form)
      n_E > 0   "every pair-free completion P of the root with 13440 H_6(P) > P/Q is 2-blind with a top for a plane of level 6"
  Proposition S9a-F needs only the second form, in every family (its conclusion is membership in T_6); for N_A and N_B the first form is
  impossible.  The exempt leaves reached are written to OUTDIR/NAME.exempt (by treechk6; empty if n_E = 0).
  With LADDER_NEED_BOUND=1 a tree with n_E > 0 outside the family plateau is REJECTED (for a use that needs the first form).

  env:  LADDER_CHK_THREADS  threads of treechk6 (default 1);   LADDER_PRODUCER  a short text (generator and options) copied into the record;
        LADDER_ROOTS  another roots file (for the self-test only; the hash of the file used is in the header of every .chk and
        ladder_collect.py counts a .chk made with another roots file as not accepted)."""
import sys, os, re, hashlib, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOTS = os.environ.get("LADDER_ROOTS", os.path.join(HERE, "roots1306.txt")); CHK = os.path.join(HERE, "treechk6"); SRC = os.path.join(HERE, "treechk6.cpp")
DG = "0123456789abcdefghijklmnopqrstuvwxyz"
def canon(s):
    mp = {}; out = []
    for ch in s:
        if ch == '.': out.append('.'); continue
        if ch not in mp:
            if len(mp) >= len(DG): return None
            mp[ch] = DG[len(mp)]
        out.append(mp[ch])
    return ''.join(out)
def sha(fn):
    h = hashlib.sha256()
    with open(fn, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def load_roots(fn):
    rows = []
    for l in open(fn):
        t = l.split()
        if not t: continue
        assert len(t) == 5 and len(t[4]) == 126 and canon(t[4]) == t[4] and int(t[2]) > 0 and int(t[3]) > 0, "bad line in the roots file"
        rows.append((t[0], t[1], int(t[2]), int(t[3]), t[4]))
    assert len(set(r[0] for r in rows)) == len(rows) and len(set(r[4] for r in rows)) == len(rows), "names or roots not distinct"
    return rows
def find(rows, key):
    for r in rows:
        if r[0] == key: return r
    if len(key) == 126:
        c = canon(key)
        for r in rows:
            if r[4] == c: return r
    return None
def judge(family, rc, txt, nread):
    """verdict from the output of treechk6 (also used by ladder_collect.py)"""
    m = re.search(r"^stream: (\d+) bytes", txt, re.M); why = []
    if rc != 0: why.append("treechk6 exit code %d" % rc)
    if not re.search(r"^root closed: YES$", txt, re.M): why.append("root not closed")
    if not re.search(r"^tree rejected because of a RULEP line that is invalid or does not close its leaf: NO$", txt, re.M): why.append("tree rejected or output incomplete")
    if not m or int(m.group(1)) != nread: why.append("bytes counted by treechk6 differ from the bytes read")
    e = re.search(r"^nodes closed by \(P\) with verdict E \(exempt leaves reached\): n_E = (\d+) ", txt, re.M); nE = int(e.group(1)) if e else None
    s0 = re.search(r"^STATEMENT \(n_E = 0\): every pair-free completion P of the root has 13440 H_6\(P\) <= (\d+)/(\d+)$", txt, re.M)
    s1 = re.search(r"^STATEMENT \(n_E = (\d+) > 0\): every pair-free completion P of the root with 13440 H_6\(P\) > (\d+)/(\d+) is 2-blind with a top for a plane of level 6$", txt, re.M)
    if nE is None: why.append("no n_E line")
    elif nE == 0 and not s0: why.append("no statement")
    elif nE > 0 and not (s1 and int(s1.group(1)) == nE): why.append("no statement")
    elif nE > 0 and family != "plateau" and os.environ.get("LADDER_NEED_BOUND") == "1": why.append("n_E = %d > 0 and LADDER_NEED_BOUND=1" % nE)
    return (not why), "; ".join(why), nE
def fields(txt):
    m1 = re.search(r"^inner nodes (\d+), leaves (\d+)", txt, re.M); m2 = re.search(r"^largest leaf bound = (\d+/\d+|\d+)", txt, re.M)
    m3 = re.search(r"^nodes closed by \(P\) with verdict B \(bounded\) (\d+)", txt, re.M); m4 = re.search(r"^nodes closed by \(R\) (\d+)", txt, re.M); m5 = re.search(r"^nodes closed by \(S\) (\d+)", txt, re.M)
    return (m1.group(1) if m1 else "?", m1.group(2) if m1 else "?", m2.group(1) if m2 else "-", m3.group(1) if m3 else "?", m4.group(1) if m4 else "?", m5.group(1) if m5 else "?")
def main():
    if len(sys.argv) < 2: sys.stderr.write(__doc__); return 2
    key = sys.argv[1]; out = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "out")
    rows = load_roots(ROOTS); r = find(rows, key)
    if r is None:
        sys.stderr.write("REFUSED: this key is neither a name nor a root of %s; nothing was read\n" % ROOTS); return 4
    name, fam, P, Q, root = r; os.makedirs(out, exist_ok=True); base = os.path.join(out, name)
    env = dict(os.environ); env["OMP_NUM_THREADS"] = os.environ.get("LADDER_CHK_THREADS", "1")
    env["TREECHK_EXEMPT"] = base + ".exempt"
    t0 = time.time(); h = hashlib.sha256(); n = 0; broken = False
    tmp = base + ".chk.tmp.%d" % os.getpid()
    with open(tmp + ".out", "wb") as fo:
        p = subprocess.Popen([CHK, root, str(P), str(Q)], stdin=subprocess.PIPE, stdout=fo, stderr=subprocess.STDOUT, env=env)
        inp = sys.stdin.buffer
        while True:
            b = inp.read(1 << 22)
            if not b: break
            h.update(b); n += len(b)
            if not broken:
                try: p.stdin.write(b)
                except (BrokenPipeError, OSError): broken = True          # the checker stopped early; the rest is read and hashed only
        try: p.stdin.close()
        except (BrokenPipeError, OSError): broken = True
        rc = p.wait()
    txt = open(tmp + ".out", errors="replace").read(); os.remove(tmp + ".out")
    if os.path.exists(base + ".exempt") and os.path.getsize(base + ".exempt") == 0: os.remove(base + ".exempt")
    ok, why, nE = judge(fam, rc, txt, n)
    if broken: ok = False; why = (why + "; " if why else "") + "treechk6 stopped before the end of the stream"
    verdict = ("ACCEPTED (n_E = 0: bound for every completion)" if nE == 0 else "ACCEPTED (n_E = %d: above tau => 2-blind with a top)" % nE) if ok else "REJECTED (%s)" % why
    hd = ["LADDER-CHECK 1", "name %s" % name, "family %s" % fam, "tau %d/%d" % (P, Q), "root %s" % root, "stream_bytes %d" % n, "stream_sha256 %s" % h.hexdigest(),
          "roots_file_sha256 %s" % sha(ROOTS), "checker_source_sha256 %s" % (sha(SRC) if os.path.exists(SRC) else "-"), "checker_binary_sha256 %s" % sha(CHK),
          "checker_exit %d" % rc, "seconds %.1f" % (time.time() - t0), "producer %s" % " ".join(os.environ.get("LADDER_PRODUCER", "-").split())[:300], "--- output of treechk6 ---"]
    with open(tmp, "w") as f: f.write("\n".join(hd) + "\n" + txt + ("" if txt.endswith("\n") else "\n") + "--- end of the output of treechk6 ---\nVERDICT %s\n" % verdict)
    os.replace(tmp, base + ".chk")
    fi = fields(txt)
    print("%s %s tau=%d/%d bytes=%d sha256=%s inner=%s leaves=%s largest=%s P_B=%s n_E=%s %s" % (name, fam, P, Q, n, h.hexdigest(), fi[0], fi[1], fi[2], fi[3], nE, verdict), flush=True)
    return 0 if ok else 1
if __name__ == "__main__": sys.exit(main())
