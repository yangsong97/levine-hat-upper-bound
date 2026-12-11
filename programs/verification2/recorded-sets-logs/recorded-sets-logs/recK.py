#!/usr/bin/env python3
"""recK.py -- Verifier 2.  recJ.py with the fifth name F (structure/theorem-F.md) and the record statements (J1) to (J5) of
reductions/corollary-S9-F.md, Section 3, for the rung whose trees were closed at the thresholds of f' = 585615/124.
usage: recK.py FILE P Q TAG      (FILE: one partition per line, first field 62 characters; f = P/Q the strict floor of the run)
All exact: values by my evaluator ev; kinds by my programs rectest (top-blind, Q-bar test, kind D), kindE ((E60) = kind E of theorem-E.md) and,
for the lines that have none of these, kind F = equivalent under G_5 to F_1 or to F_2 of theorem-F.md (my equiv5: explicit group element, re-applied).
Prints: kinds; the orbits without a kind and f' = the largest K_5 among them (f if none);
  (K)   every line with K_5 > 290536959/61504 has a kind;            (W)   every line with K_5 > 14059025/2976 has omega_5 >= 25/16;
  Theta(f') and tau_rec = max((M + 62 f')/63, Theta(f'), 14058613/2976)                                   (Proposition S8E-R);
  (K_b) every line with K_5 > 290528307/61504 has a kind;            (Q_b) every such line with omega_5 < 29/16 passes the Q-bar test and has omega_5 >= 25/16;
  the threshold of Proposition S8E-b with theta_Q = 3515297/744 for f' and w = the smallest omega_5 above f';
  the record statements (J1) to (J4) of reductions/corollary-S9.md (version 1), Section 5, with the thresholds of the two rungs."""
import sys, os, subprocess, collections
from fractions import Fraction as Fr
W = "/home/factory-user/v2work/"; sys.path.insert(0, W)
import lib, cert_tests as ct
fn, P, Q, TAG = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
F = Fr(P, Q); M = Fr(2351283, 496); k5 = Fr(141, 62); k6 = Fr(103, 186)
OUT = W + "rectest/runs/"; os.makedirs(OUT, exist_ok=True)
PARN = int(os.environ.get("V2_PAR", "1")); PAR = [sys.executable, W + "rectest/par_run.py", str(PARN)] if PARN > 1 else []   # V2_PAR=4: the per-line programs run on 4 chunks at a time (par_run.py)
def _rectest(strfile, strs_, args):
    """rectest on strfile; with V2_RECTEST_REUSE=FILE the stored output FILE of an earlier run of the same program is used instead, if its
    lines are for exactly these strings in this order and it was made with the same arguments (the name of FILE must end with the arguments)."""
    ru = os.environ.get("V2_RECTEST_REUSE")
    if ru and os.path.exists(ru) and ru.endswith("." + "_".join(args)):
        txt = open(ru).read(); body = [l.split()[0] for l in txt.split("\n") if l and not l.startswith("#")]
        if body == list(strs_):
            print(f"   (rectest: the stored output {ru} of the same program on the same {len(body)} strings is used)"); return 0 if "\n# RESULT: EVERY" in txt else 1, txt
    r_ = subprocess.run(PAR + [W + "rectest/rectest", strfile] + list(args), capture_output=True, text=True); return r_.returncode, r_.stdout
strs = [l.split()[0] for l in open(fn) if l.strip() and not l.startswith("#")]
sf = OUT + TAG + ".recJ.strs"; open(sf, "w").write("\n".join(strs) + "\n")
print(f"{fn}: {len(strs)} lines, {len(set(strs))} distinct strings; floor f = {F} = {float(F):.6f}")
vals = lib.evaluate_parallel(5, [ct.s2p(s) for s in strs], restr=False) if len(strs) > 20000 else lib.evaluate(5, [ct.s2p(s) for s in strs], restr=False)
K = [v.H - k5 * v.om for v in vals]; om = [v.om for v in vals]
pf = [all(s[2 * i] != s[2 * i + 1] for i in range(31)) for s in strs]
print(f"1. values: pair-free {sum(pf)} of {len(strs)}; K_5 > f on {sum(1 for k in K if k > F)}; not above f: {sum(1 for k in K if k <= F)}; K_5 from {min(K)} = {float(min(K)):.6f} to {max(K)} = {float(max(K)):.6f}; distinct K_5 values {len(set(K))}")
o1 = _rectest(sf, strs, ["withD"])[1]; open(OUT + TAG + ".recJ.rectest", "w").write(o1); open(OUT + TAG + ".rectest.withD", "w").write(o1)
kind = [[x for x in l.split() if x.startswith("kind=")][0][5:] for l in o1.split("\n") if l and not l.startswith("#")]
o2 = subprocess.run(PAR + [W + "kindE4/kindE", sf], capture_output=True, text=True).stdout; open(OUT + TAG + ".recJ.kindE", "w").write(o2)
ed = [dict(x.split("=", 1) for x in l.split()[1:]) for l in o2.split("\n") if l and not l.startswith("#")]
assert len(kind) == len(strs) == len(ed)
e60 = [int(d["E60"]) > 0 for d in ed]
both = sum(1 for k, e in zip(kind, e60) if e and k != "NONE")
kind = [("E" if (k == "NONE" and e) else k) for k, e in zip(kind, e60)]
F1 = "01012304141404012526011404041402121303707171701505061671707071"; F2 = "01012304141404012526011404041402070703247474340705060774546474"
_none = [i for i, k in enumerate(kind) if k == "NONE"]
_g1 = ct.run_equiv([(strs[i], F1) for i in _none]); _g2 = ct.run_equiv([(strs[i], F2) for i in _none])
for i, a, b in zip(_none, _g1, _g2):
    assert not (a is not None and b is not None)
    if a is not None: kind[i] = "F1"
    elif b is not None: kind[i] = "F2"
kindF = [k in ("F1", "F2") for k in kind]
print(f"   kind F test (equiv5 against F_1, F_2) on the {len(_none)} lines without one of the kinds TOP, QBAR, D, E: F1 {sum(1 for k in kind if k == 'F1')}, F2 {sum(1 for k in kind if k == 'F2')}, neither {sum(1 for k in kind if k == 'NONE')}")
cnt = collections.Counter(kind)
print(f"2. kinds (first that applies of TOP, QBAR, D; then E): {dict(cnt)}; lines with (E60) that also have another kind: {both}; sub-labels of the E lines: {dict(collections.Counter(d['sub'] for d, k in zip(ed, kind) if k == 'E'))}")
for kk in ("QBAR", "D", "E", "F1", "F2", "NONE", "TOP"):
    idx = [i for i in range(len(strs)) if kind[i] == kk]
    if idx:
        mo = min(om[i] for i in idx)
        print(f"   {kk}: {len(idx)} lines; K_5 from {float(min(K[i] for i in idx)):.6f} to {float(max(K[i] for i in idx)):.6f}; smallest omega_5 {mo} (on {sum(1 for i in idx if om[i] == mo)} lines, at K_5 = {sorted(set(str(K[i]) for i in idx if om[i] == mo))[:3]})")
none = [i for i in range(len(strs)) if kind[i] == "NONE"]
fp = max([K[i] for i in none], default=F); fp = max(fp, F)
print(f"3. lines without a kind: {len(none)}" + ("" if not none else f"; their K_5: {dict(collections.Counter(str(K[i]) for i in none))}; omega_5: {sorted(set(str(om[i]) for i in none))}") + f";  f' = {fp} = {float(fp):.6f}")
tau = Fr(14059025, 2976); f0 = Fr(290536959, 61504); thT = Fr(14058613, 2976); f0b = Fr(290528307, 61504); thQ = Fr(3515297, 744)
assert tau == 4725 - k6 * Fr(25, 16) and (M + 62 * f0) / 63 == tau and thT == 4725 - k6 * Fr(29, 16) and (M + 62 * f0b) / 63 == thT and thQ - k6 * Fr(25, 16) == thT
a0 = [i for i in range(len(strs)) if K[i] > f0]
print(f"4. (K): lines with K_5 > 290536959/61504 = {float(f0):.6f}: {len(a0)}: {dict(collections.Counter(kind[i] for i in a0))}; without a kind: {sum(1 for i in a0 if kind[i] == 'NONE')}  -> (K) {'HOLDS' if all(kind[i] != 'NONE' for i in a0) else 'FAILS'}")
at = [i for i in range(len(strs)) if K[i] > tau]
mw = min((om[i] for i in at), default=None)
print(f"   (W): lines with K_5 > 14059025/2976 = {float(tau):.6f}: {len(at)}; smallest omega_5 among them: {mw}" + ("" if mw is None else f" on {sum(1 for i in at if om[i] == mw)} lines, K_5 = {sorted(set(str(K[i]) for i in at if om[i] == mw))}") + f"  -> (W) {'HOLDS' if all(om[i] >= Fr(25, 16) for i in at) else 'FAILS'}")
ab = [i for i in range(len(strs)) if K[i] > fp]
Th = max((min(K[i], 4725 - k6 * om[i]) for i in ab), default=None)
terms = [(M + 62 * fp) / 63, thT] + ([Th] if Th is not None else [])
trec = max(terms)
print(f"   Proposition S8E-R: lines above f': {len(ab)}; Theta(f') = {Th}" + ("" if Th is None else f" = {float(Th):.6f}") + f"; (M + 62 f')/63 = {(M + 62 * fp) / 63} = {float((M + 62 * fp) / 63):.6f}; theta_T = {thT} = {float(thT):.6f};  tau_rec = {trec} = {float(trec):.6f}; tau_rec/13440 = {trec / 13440} = {float(trec / 13440):.6f}; equal to 14059025/2976: {trec == tau}")
ab0 = [i for i in range(len(strs)) if K[i] > f0b]
low = [i for i in ab0 if om[i] < Fr(29, 16)]
print(f"5. (K_b): lines with K_5 > 290528307/61504 = {float(f0b):.6f}: {len(ab0)}: {dict(collections.Counter(kind[i] for i in ab0))}  -> (K_b) {'HOLDS' if all(kind[i] != 'NONE' for i in ab0) else 'FAILS'}")
print(f"   (Q_b): of these, omega_5 < 29/16 on {len(low)} lines: kinds {dict(collections.Counter(kind[i] for i in low))}; omega_5 values {dict(collections.Counter(str(om[i]) for i in low))}  -> (Q_b) {'HOLDS' if all(kind[i] == 'QBAR' and om[i] >= Fr(25, 16) for i in low) else 'FAILS'}")
lowp = [i for i in ab if om[i] < Fr(29, 16)]
if all(kind[i] == "QBAR" for i in lowp):
    w = min((om[i] for i in ab), default=Fr(29, 16)); t2 = max((M + 62 * fp) / 63, thT, thQ - k6 * min(w, Fr(29, 16)))
    print(f"   Proposition S8E-b with f' and w = the smallest omega_5 above f' = {w}: threshold max((M+62f')/63, theta_T, 3515297/744 - (103/186) min(w, 29/16)) = {t2} = {float(t2):.6f}; /13440 = {t2 / 13440} = {float(t2 / 13440):.6f}; equal to 14058613/2976: {t2 == thT}")
else: print("   Proposition S8E-b: a line above f' with omega_5 < 29/16 does not pass the Q-bar test: not applicable with this f'")
# ---- 6. the record statements (J1) to (J5) of reductions/corollary-S9-F.md, Section 3
flags = [dict(x.split("=", 1) for x in l.split()[2:] if "=" in x) for l in o1.split("\n") if l and not l.startswith("#")]
assert len(flags) == len(strs)
qb = [f["qbar"] == "1" for f in flags]; tb = [f["topblind"] == "1" for f in flags]; kd = [f["kindD"] == "1" for f in flags]
name = ["T" if tb[i] else "Q" if qb[i] else "D" if kd[i] else "E" if e60[i] else "F" if kindF[i] else "-" for i in range(len(strs))]
assert all((name[i] == "-") == (kind[i] == "NONE") for i in range(len(strs)))
B7 = Fr(599302, 127); FL = Fr(585615, 124)
print(f"6. corollary-S9-F.md, record statements.  Names (first that applies of T, Q, D, E, F) of all lines: {dict(collections.Counter(name))}")
print(f"   lines with K_5 > 585615/124: {sum(1 for k in K if k > FL)} (names {dict(collections.Counter(name[i] for i in range(len(strs)) if K[i] > FL))}); with K_5 = 585615/124 exactly: {sum(1 for k in K if k == FL)} (names {dict(collections.Counter(name[i] for i in range(len(strs)) if K[i] == FL))}); with f < K_5 < 585615/124: {sum(1 for k in K if F < k < FL)}")
j1 = fp < M and fp >= Fr(4673313, 992)
print(f"   (J1) f' = {fp} = {float(fp):.6f} (the largest K_5 of a line without a name; f if there is none); f' < M: {fp < M}; f' >= 4673313/992: {fp >= Fr(4673313, 992)}  -> (J1) {'HOLDS' if j1 else 'FAILS'};  f' <= 585615/124: {'yes' if fp <= FL else 'NO'}; f' = 585615/124: {'yes' if fp == FL else 'NO'}")
def stmt(tag, idx, bound, what):
    mo = min((om[i] for i in idx), default=None); good = all(om[i] >= bound for i in idx)
    print(f"   ({tag}) lines with K_5 > f' {what}: {len(idx)}; smallest omega_5: {mo}" + ("" if mo is None else f" on {sum(1 for i in idx if om[i] == mo)} lines (names {dict(collections.Counter(name[i] for i in idx if om[i] == mo))}; K_5 = {sorted(set(str(K[i]) for i in idx if om[i] == mo))[:4]})") + f"; needed >= {bound}  -> ({tag}) {'HOLDS' if good else 'FAILS'}")
    return good
j2 = stmt("J2", ab, Fr(25, 16), "(all)")
j3 = stmt("J3", [i for i in ab if not qb[i]], Fr(17, 8), "that do not pass the Q-bar test")
j4 = stmt("J4", [i for i in ab if not qb[i] and not kd[i]], Fr(39, 16), "that neither pass the Q-bar test nor are of kind D")
j5 = stmt("J5", [i for i in ab if not qb[i] and not kd[i] and not e60[i]], Fr(331, 128), "that neither pass the Q-bar test, nor are of kind D, nor of kind E")
for nm in "TQDEF":
    idx = [i for i in ab if name[i] == nm]
    if idx: print(f"      name {nm} above f': {len(idx)} lines, smallest omega_5 {min(om[i] for i in idx)}")
f6 = (M + 62 * fp) / 63; W = (("T", Fr(29, 16)), ("Q", Fr(25, 16)), ("D", Fr(17, 8)), ("E", Fr(39, 16)), ("F", Fr(331, 128)))
th = {x: f6 + k6 * w for x, w in W}
built = {"T": Fr(98410111, 20832), "Q": Fr(32802409, 6944), "D": Fr(264553, 56), "E": Fr(98417321, 20832), "F": Fr(787352267, 166656)}
print(f"   rung with this f': f_6 = (M + 62 f')/63 = {f6} = {float(f6):.6f}; " + "; ".join(f"theta_{x} = {th[x]} = {float(th[x]):.6f}" for x, _ in W))
serve = all(th[x] >= built[x] for x in built)
print(f"      thresholds at which the trees were closed (ladder): " + ", ".join(f"{x} {built[x]}" for x in built) + f"; each theta_X >= the threshold of its trees: {serve} (equal: {all(th[x] == built[x] for x in built)}); theta_T >= 47171/10: {th['T'] >= Fr(47171, 10)}; theta_T >= 14155/3: {th['T'] >= Fr(14155, 3)}; B < f_6: {B7 < f6}")
allj = j1 and j2 and j3 and j4 and j5
print(f"      record statements (J1) to (J5): {'ALL HOLD' if allj else 'NOT ALL HOLD'}; trees serve: {serve}")
if allj and serve:
    for nmM, M6 in (("14058613/2976 (L6-b, run J)", Fr(14058613, 2976)), ("14059025/2976 (L6-a, run J)", Fr(14059025, 2976)), ("878759/186 (run I)", Fr(878759, 186))):
        t7 = max(B7, (M6 + 126 * f6) / 127); print(f"      with M_6 = {nmM}: tau_7 = {t7} = {float(t7):.6f}; V_2 <= tau_7/13440 = {t7 / 13440} = {float(t7 / 13440):.9f}")
    print(f"      level-6 form: (M + 62 f')/63 = {f6}; /13440 = {f6 / 13440} = {float(f6 / 13440):.9f}")
