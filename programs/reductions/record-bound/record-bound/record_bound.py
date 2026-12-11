#!/usr/bin/env python3
# record_bound.py FILE [KIND_LOG] [FLOOR] : the bound of Propositions S8E-R (L6-a) and S8E-b (L6-b) of reductions/corollary-S8E.md read off a recorded set.
#   FILE      one orbit per line, '#' lines skipped, in one of two formats (detected per line):
#             (A) representative  K_5  13440*H_5  omega_5  [kind ...]        exact fractions (format of structure/expected-run*.zip)
#             (B) representative  S5  m  Wt  ...                             integers (format of d5orbits / exceptions5.txt of the runs):
#                 Phi_5 = S5/2^m, 13440 H_5 = 3360 + (1680/31) Phi_5, omega_5 = Wt/(4*2^m), K_5 = 13440 H_5 - (141/62) omega_5
#   KIND_LOG  (optional) output of ketest on FILE (./ketest FILE > KIND_LOG); the kinds are then taken from its "verdict=" fields (TB, QB, D, E and
#             combinations with '+'; NONE = no kind).  Without it the kinds are column 5 of format (A); format (B) has no kind column, so every orbit
#             counts as without a kind.
#   Environment KOMEGA=/path/to/komega_list (optional): the values of the file are compared with the exact values of komega_list on every line and the
#             program stops if a line differs.
#   FLOOR     (optional) the strict floor of the run as a fraction; it is f' when no recorded orbit is without a kind (and a lower limit for f').
# Output: f' = the largest K_5 of an orbit without a kind; Theta(f'); the bounds of L6-a and L6-b; the record statements (K), (W), (K_b), (Q_b).
#   Version 2: also level 7 (reductions/corollary-S9.md, Section 5): the record statements (J1) to (J4), the thresholds of both rungs as functions of f',
#   whether the trees built for f' = 37484529/7936 serve, and tau_7.  Decimals of bounds are now rounded UP and written with '<' (version 1 printed
#   them rounded to nearest with '='; the fractions were and are exact).
# Constants: M = 2351283/496, kappa_6 = 103/186, theta_T = 4725 - kappa_6 * 29/16 = 14058613/2976, pair-class trees at 3515297/744.
import sys, os, collections, subprocess, math
from fractions import Fraction as F
M = F(2351283, 496); k5 = F(141, 62); k6 = F(103, 186); thT = 4725 - k6 * F(29, 16); thQ = F(3515297, 744)
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def up(q, nd=7):                      # a decimal that is >= q: '= x' if exact at nd digits, else '< x' with x rounded up
    t = 10 ** nd; c = math.ceil(q * t); return '%s %d.%0*d' % ('=' if F(c, t) == q else '<', c // t, nd, c % t)
rows = []; fmt = collections.Counter()
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    t = l.split()
    if len(t[0]) != 62: raise SystemExit('line without a representative of 62 characters: ' + l[:80])
    if '/' in t[1] or '/' in t[2] or '/' in t[3] or (len(t) > 4 and not t[4].lstrip('-').isdigit()):
        rows.append([t[0], F(t[1]), F(t[2]), F(t[3]), t[4] if len(t) > 4 else '?']); fmt['A'] += 1
    else:
        S5, m, Wt = int(t[1]), int(t[2]), int(t[3]); H = 3360 + F(1680, 31) * F(S5, 2 ** m); om = F(Wt, 4 * 2 ** m)
        rows.append([t[0], H - k5 * om, H, om, '?']); fmt['B'] += 1
print('%s: %d orbits (format A: %d lines, format B: %d lines)' % (sys.argv[1].split('/')[-1], len(rows), fmt['A'], fmt['B']))
if len(set(r[0] for r in rows)) != len(rows): print('WARNING: %d representatives occur more than once' % (len(rows) - len(set(r[0] for r in rows))))
if os.environ.get('KOMEGA'):
    tmp = '/tmp/record_bound_in_%d.txt' % os.getpid()
    open(tmp, 'w').write(''.join('0 ' + ' '.join(str(DIG.index(c)) for c in r[0]) + '\n' for r in rows))
    out = subprocess.run([os.environ['KOMEGA'], tmp], capture_output=True, text=True).stdout; os.remove(tmp); vals = []
    for l in out.split('\n'):
        t = l.split()
        if len(t) == 5: k = int(t[2]); C = 2 ** (k - 1); H = 3360 + F(1680, 31) * F(int(t[3]), 2 * C); om = F(int(t[4]), 8 * C); vals.append((H - k5 * om, H, om))
    if len(vals) != len(rows): raise SystemExit('komega_list returned %d values for %d orbits' % (len(vals), len(rows)))
    diff = sum(1 for r, v in zip(rows, vals) if (r[1], r[2], r[3]) != v)
    print('exact values of komega_list against the file: K_5, 13440 H_5 or omega_5 differ on %d of %d lines' % (diff, len(rows)))
    if diff: raise SystemExit('STOP: the values of the file are not the exact values')
src = 'column 5 of the file'
if len(sys.argv) > 2:
    v = {}
    for l in open(sys.argv[2]):
        if l.startswith('#') or 'verdict=' not in l: continue
        t = l.split(); v[t[0]] = [x for x in t if x.startswith('verdict=')][0][8:]
    miss = 0
    for r in rows:
        if r[0] in v: r[4] = v[r[0]]
        else: miss += 1; r[4] = 'UNTESTED'
    src = 'the verdicts of %s (%d orbits of the file not in the log)' % (sys.argv[2].split('/')[-1], miss)
def kindless(k): return k in ('NONE', 'UNTESTED', '?')
def isq(k): return k == 'QBAR' or 'QB' in k.split('+')
print('kinds from %s: %s' % (src, dict(collections.Counter(r[4] for r in rows))))
print('K_5 from %s = %.6f to %s = %.6f' % (min(r[1] for r in rows), float(min(r[1] for r in rows)), max(r[1] for r in rows), float(max(r[1] for r in rows))))
nk = [r for r in rows if kindless(r[4])]
fp = max((r[1] for r in nk), default=None)
print('orbits without a kind: %d%s' % (len(nk), '' if fp is None else '; the largest K_5 among them is f\' = %s = %.6f' % (fp, float(fp))))
for r in sorted(nk, key=lambda r: -r[1])[:10]: print('   without a kind: %s K_5 %s = %.6f omega_5 %s' % (r[0], r[1], float(r[1]), r[3]))
floor = F(sys.argv[3]) if len(sys.argv) > 3 else None
if floor is not None:
    below = sum(1 for r in rows if r[1] <= floor); print('floor of the run (argument): %s = %.6f; recorded orbits with K_5 <= floor: %d%s' % (floor, float(floor), below, ' (must be 0 for a strict record)' if below else ''))
    if fp is None or fp < floor: fp = floor; print('  f\' = the floor of the run')
if fp is None:
    fp = min(r[1] for r in rows) - F(1, 10 ** 6)
    print('  no orbit without a kind: f\' may be the floor of the run; this program uses a value just below the smallest recorded K_5, %.6f.' % float(fp))
    print('  If the floor of the run is lower than that, the first term (M + 62 f\')/63 below is smaller than printed and the bounds are the same or better.')
ab = [r for r in rows if r[1] > fp]
print('orbits with K_5 > f\': %d; kinds %s; smallest omega_5 per kind: %s' % (len(ab), dict(collections.Counter(r[4] for r in ab)), {k: str(min(r[3] for r in ab if r[4] == k)) for k in sorted(set(r[4] for r in ab))}))
first = (M + 62 * fp) / 63
Th = max(min(r[1], 4725 - k6 * r[3]) for r in ab); arg = [r for r in ab if min(r[1], 4725 - k6 * r[3]) == Th]
print('(M + 62 f\')/63 = %s = %.6f; theta_T = %s = %.6f; Theta(f\') = %s = %.6f, attained by %d orbits, e.g. %s K_5 %s omega_5 %s kind %s' % (first, float(first), thT, float(thT), Th, float(Th), len(arg), arg[0][0], arg[0][1], arg[0][3], arg[0][4]))
ta = max(first, Th, thT)
print('L6-a (Proposition S8E-R): K_6 <= %s %s, V_2 <= %s %s' % (ta, up(ta, 6), ta / 13440, up(ta / 13440)))
tgt = F(14059025, 2976); f0 = F(290536959, 61504)
K = all(not kindless(r[4]) for r in rows if r[1] > f0); W = all(r[3] >= F(25, 16) for r in rows if r[1] > tgt)
print('  (K) every orbit with K_5 > 290536959/61504 has a kind: %s (%d orbits); (W) every orbit with K_5 > 14059025/2976 has omega_5 >= 25/16: %s (%d orbits); target 14059025/2976 reached: %s' % (K, sum(r[1] > f0 for r in rows), W, sum(r[1] > tgt for r in rows), ta == tgt))
low = [r for r in ab if r[3] < F(29, 16)]; allq = all(isq(r[4]) for r in low); w = min((r[3] for r in low), default=F(29, 16))
print('orbits with K_5 > f\' and omega_5 < 29/16: %d; all pass the Q-bar test: %s; smallest omega_5 among them: %s' % (len(low), allq, w))
if allq:
    tb = max(first, thT, thQ - k6 * w)
    print('L6-b (Proposition S8E-b with the 14 pair classes at 3515297/744): K_6 <= %s %s, V_2 <= %s %s; target 14058613/2976 reached: %s' % (tb, up(tb, 6), tb / 13440, up(tb / 13440), tb == thT))
else: tb = None; print('L6-b: (Q_b) fails, Proposition S8E-b does not apply')
fb = F(290528307, 61504)
print('  (K_b) every orbit with K_5 > 290528307/61504 has a kind: %s (%d orbits)' % (all(not kindless(r[4]) for r in rows if r[1] > fb), sum(r[1] > fb for r in rows)))
print('These bounds hold only together with the other inputs of reductions/corollary-S8E.md (certificate of the run, Theorem E, the trees, ...).')
# ---- level 7: reductions/corollary-S9.md, Section 5.  Names: T = top-blind, Q = passes the Q-bar test, D, E; an orbit without a kind has no name.
print('--- level 7 (reductions/corollary-S9.md, Section 5), with f\' = %s = %.6f' % (fp, float(fp)))
B7 = F(599302, 127); wT, wQ, wD, wE = F(29, 16), F(25, 16), F(17, 8), F(41, 16)
def isd(k): return 'D' in k.split('+')
def stmt(tag, text, S, w):
    mn = min((r[3] for r in S), default=None); ok = all(r[3] >= w for r in S)
    print('  (%s) every recorded orbit with K_5 > f\'%s has omega_5 >= %s: %s (%d orbits%s)' % (tag, text, w, ok, len(S), '' if mn is None else '; smallest omega_5 %s on %d orbits, kinds %s' % (mn, sum(r[3] == mn for r in S), dict(collections.Counter(r[4] for r in S if r[3] == mn)))))
    return ok
def statements(fs):
    A = [r for r in rows if r[1] > fs]
    named = all(not kindless(r[4]) for r in A)
    print('  (J1) every recorded orbit with K_5 > f\' has a name: %s (%d orbits); f\' < M: %s; f\' >= 4673313/992: %s; first rung, f\' <= 2342883/496: %s' % (named, len(A), fs < M, fs >= F(4673313, 992), fs <= F(2342883, 496)))
    J2 = stmt('J2', '', A, wQ); J3 = stmt('J3', ' that does not pass the Q-bar test', [r for r in A if not isq(r[4])], wD)
    J4 = stmt('J4', ' that neither passes the Q-bar test nor is of kind D', [r for r in A if not isq(r[4]) and not isd(r[4])], wE)
    return named and fs < M and fs >= F(4673313, 992), J2, J3, J4
def taus(f6):
    cand = [('878759/186 (run I)', F(878759, 186)), ('14059025/2976 (L6-a)', F(14059025, 2976)), ('14058613/2976 (L6-b)', F(14058613, 2976)), ('L6-a of this record', ta)] + ([('L6-b of this record', tb)] if tb is not None else [])
    seen = set()
    for nm, m6 in cand:
        if m6 in seen: continue
        seen.add(m6); t7 = max(B7, (m6 + 126 * f6) / 127)
        print('     with M_6 = %s: tau_7 = %s %s, V_2 <= %s %s' % (nm, t7, up(t7, 6), t7 / 13440, up(t7 / 13440)))
J1, J2, J3, J4 = statements(fp)
f6a = 4725 - k6 * wD; ok1 = J1 and J2 and J3 and fp <= (63 * f6a - M) / 62
print('  FIRST RUNG: f_6 = %s; needs f\' <= %s; thresholds theta_T = %s (N_A, N_B, UV classes), theta_Q = %s (pair classes), theta_D = theta_E = 4725 (existing trees)' % (f6a, (63 * f6a - M) / 62, f6a + k6 * wT, f6a + k6 * wQ))
print('     record statements of the first rung ((J1) with the limit, (J2), (J3)): %s; B < f_6: %s' % ('ALL HOLD' if ok1 else 'NOT ALL HOLD', B7 < f6a))
if ok1: taus(f6a)
BUILT = (('T', wT, F(393693857, 83328)), ('Q', wQ, F(393682321, 83328)), ('D', wD, F(12700267, 2688)), ('E', wE, F(4725)))
def full(fs, J):
    f6 = (M + 62 * fs) / 63; serve = True; parts = []
    for X, w, built in BUILT:
        th = f6 + k6 * w; s = th >= built; serve = serve and s; parts.append('theta_%s = %s %s (trees at %s: %s)' % (X, th, up(th, 6), built, 'serve' if s else 'DO NOT SERVE'))
    print('     f_6 = (M + 62 f\')/63 = %s %s; %s' % (f6, up(f6, 6), '; '.join(parts)))
    ok = all(J) and serve
    print('     record statements (J1) to (J4): %s; the trees built for f\' = 37484529/7936 serve: %s; B < f_6: %s' % ('ALL HOLD' if all(J) else 'NOT ALL HOLD', serve, B7 < f6))
    if ok: taus(f6)
    return serve
print('  FULL RUNG with f\' = %s:' % fp)
if not full(fp, (J1, J2, J3, J4)) and fp < F(37484529, 7936):
    fs = F(37484529, 7936)
    print('  FULL RUNG with the larger number f\' = 37484529/7936 (allowed: f\' need not be attained; the statements are tested again above it):')
    full(fs, statements(fs))
print('These level-7 bounds hold only together with the other inputs of reductions/corollary-S9.md (certificate of the run, the trees, Theorem W2_7, (MAX_6), ...).')
