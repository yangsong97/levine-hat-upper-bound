#!/usr/bin/env python3
# record_bound_F.py FILE KIND_LOG FTEST_LOG [FLOOR] : the record statements (J1) to (J5) of reductions/corollary-S9-F.md (version 2), Section 3, read off a
#   recorded set; the thresholds that follow from it; whether trees certified at the thresholds of the floor 585615/124 serve; tau_7 and the bound.
#   FILE       as for record_bound.py: one orbit per line, format (A) representative K_5 13440*H_5 omega_5 [kind ...] (exact fractions) or
#              (B) representative S5 m Wt ... (integers, exceptions5.txt of a run).  A kind column of the file is NOT used.
#   KIND_LOG   output of ketest on FILE (verdict= fields: TB, QB, D, E and combinations with '+'; NONE)
#   FTEST_LOG  output of kftest on FILE (lines "rep verdict=F1|F2|NOTF ..."; partitions without a line are not of kind F)
#   FLOOR      the strict floor of the run (a fraction)
#   Environment KOMEGA=/path/to/komega_list: the values of the file are compared with the exact values of komega_list on every line.
# Names, in this order: T (top-blind), Q (passes the Q-bar test), D (kind D), E (kind E), F (kind F_1 or F_2); otherwise the orbit has no name.
import sys, os, collections, subprocess, math
from fractions import Fraction as F
M = F(2351283, 496); k5 = F(141, 62); k6 = F(103, 186); B7 = F(599302, 127)
W = collections.OrderedDict((('T', F(29, 16)), ('Q', F(25, 16)), ('D', F(17, 8)), ('E', F(39, 16)), ('F', F(331, 128))))
BUILT = collections.OrderedDict((('T', (F(98410111, 20832), 'N_A, N_B and the 5 UV classes')), ('Q', (F(32802409, 6944), 'the 14 pair classes')), ('D', (F(264553, 56), 'the 1,013 D children')),
                                 ('E', (F(98417321, 20832), 'the 104 E roots')), ('F', (F(787352267, 166656), 'the 168 F roots'))))
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def up(q, nd=7):
    t = 10 ** nd; c = math.ceil(q * t); return '%s %d.%0*d' % ('=' if F(c, t) == q else '<', c // t, nd, c % t)
rows = []; fmt = collections.Counter()
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    t = l.split()
    if len(t[0]) != 62: raise SystemExit('line without a representative of 62 characters: ' + l[:80])
    if '/' in t[1] or '/' in t[2] or '/' in t[3] or (len(t) > 4 and not t[4].lstrip('-').isdigit()):
        rows.append([t[0], F(t[1]), F(t[2]), F(t[3]), None]); fmt['A'] += 1
    else:
        S5, m, Wt = int(t[1]), int(t[2]), int(t[3]); H = 3360 + F(1680, 31) * F(S5, 2 ** m); om = F(Wt, 4 * 2 ** m)
        rows.append([t[0], H - k5 * om, H, om, None]); fmt['B'] += 1
print('%s: %d orbits (format A: %d lines, format B: %d lines); representatives all distinct: %s' % (sys.argv[1].split('/')[-1], len(rows), fmt['A'], fmt['B'], len(set(r[0] for r in rows)) == len(rows)))
if os.environ.get('KOMEGA'):
    tmp = '/tmp/record_bound_F_in_%d.txt' % os.getpid()
    open(tmp, 'w').write(''.join('0 ' + ' '.join(str(DIG.index(c)) for c in r[0]) + '\n' for r in rows))
    out = subprocess.run([os.environ['KOMEGA'], tmp], capture_output=True, text=True).stdout; os.remove(tmp); vals = []
    for l in out.split('\n'):
        t = l.split()
        if len(t) == 5: k = int(t[2]); C = 2 ** (k - 1); H = 3360 + F(1680, 31) * F(int(t[3]), 2 * C); om = F(int(t[4]), 8 * C); vals.append((H - k5 * om, H, om))
    if len(vals) != len(rows): raise SystemExit('komega_list returned %d values for %d orbits' % (len(vals), len(rows)))
    diff = sum(1 for r, v in zip(rows, vals) if (r[1], r[2], r[3]) != v)
    print('exact values of komega_list against the file: K_5, 13440 H_5 or omega_5 differ on %d of %d lines' % (diff, len(rows)))
    if diff: raise SystemExit('STOP: the values of the file are not the exact values')
kv = {}
for l in open(sys.argv[2]):
    if l.startswith('#') or 'verdict=' not in l: continue
    t = l.split(); kv[t[0]] = [x for x in t if x.startswith('verdict=')][0][8:]
fv = {}
for l in open(sys.argv[3]):
    if l.startswith('#') or 'verdict=' not in l: continue
    t = l.split(); fv[t[0]] = [x for x in t if x.startswith('verdict=')][0][8:]
untested = 0
for r in rows:
    v = kv.get(r[0]); p = v.split('+') if v else []
    if v is None: untested += 1; nm = None
    elif 'TB' in p: nm = 'T'
    elif 'QB' in p: nm = 'Q'
    elif 'D' in p: nm = 'D'
    elif 'E' in p: nm = 'E'
    elif fv.get(r[0]) in ('F1', 'F2'): nm = 'F'
    else: nm = None
    r[4] = nm; r.append(p); r.append(fv.get(r[0]))
print('names from ketest (%s) and kftest (%s): %s; orbits of the file not in the ketest log (counted as without a name): %d' % (sys.argv[2].split('/')[-1], sys.argv[3].split('/')[-1], dict(collections.Counter(str(r[4]) for r in rows)), untested))
print('kind F by kftest: %s' % dict(collections.Counter(v for v in fv.values())))
both = [r for r in rows if r[6] in ('F1', 'F2') and r[4] != 'F']
if both: print('NOTE: %d orbits of kind F have an earlier name: %s' % (len(both), collections.Counter(r[4] for r in both)))
print('K_5 from %s = %.6f to %s = %.6f' % (min(r[1] for r in rows), float(min(r[1] for r in rows)), max(r[1] for r in rows), float(max(r[1] for r in rows))))
floor = F(sys.argv[4]) if len(sys.argv) > 4 else None
nk = [r for r in rows if r[4] is None]; fp = max((r[1] for r in nk), default=None)
print('orbits without a name: %d%s' % (len(nk), '' if fp is None else '; the largest K_5 among them is %s = %.6f (on %d orbits)' % (fp, float(fp), sum(r[1] == fp for r in nk))))
for r in sorted(nk, key=lambda r: (-r[1], r[0]))[:12]: print('   without a name: %s K_5 %s = %.6f omega_5 %s (ketest: %s)' % (r[0], r[1], float(r[1]), r[3], '+'.join(r[5]) if r[5] else 'not tested'))
if floor is not None:
    below = sum(1 for r in rows if r[1] <= floor); print('floor of the run (argument): %s = %.6f; recorded orbits with K_5 <= floor: %d%s' % (floor, float(floor), below, ' (must be 0 for a strict record)' if below else ''))
    if fp is None or fp < floor: fp = floor; print("  no orbit without a name above the floor: f' = the floor of the run")
if fp is None: raise SystemExit('no orbit without a name and no floor given')
print("f' = %s = %.6f; f <= f': %s" % (fp, float(fp), floor is None or floor <= fp))
A = [r for r in rows if r[1] > fp]; at = [r for r in rows if r[1] == fp]
print("orbits with K_5 > f': %d, names %s; with K_5 = f' exactly: %d, names %s; with K_5 < f': %d" % (len(A), dict(collections.Counter(str(r[4]) for r in A)), len(at), dict(collections.Counter(str(r[4]) for r in at)), sum(r[1] < fp for r in rows)))
mins = {}
for r in A:
    k = str(r[4])
    if k not in mins or r[3] < mins[k][0]: mins[k] = [r[3], 1]
    elif r[3] == mins[k][0]: mins[k][1] += 1
print("smallest omega_5 above f' by name: %s" % {k: '%s (on %d orbits)' % (mins[k][0], mins[k][1]) for k in sorted(mins)})
print("--- record statements of reductions/corollary-S9-F.md, Section 3, with f' = %s" % fp)
def stmt(tag, text, S, w):
    mn = min((r[3] for r in S), default=None); ok = all(r[3] >= w for r in S)
    print("  (%s) every recorded orbit with K_5 > f'%s has omega_5 >= %s: %s (%d orbits%s)" % (tag, text, w, ok, len(S), '' if mn is None else '; smallest omega_5 %s on %d orbits, names %s' % (mn, sum(r[3] == mn for r in S), dict(collections.Counter(str(r[4]) for r in S if r[3] == mn)))))
    return ok
named = all(r[4] is not None for r in A)
J1 = named and fp < M and fp >= F(4673313, 992)
print("  (J1) every recorded orbit with K_5 > f' has a name: %s (%d orbits); f' < M: %s; f' >= 4673313/992: %s" % (named, len(A), fp < M, fp >= F(4673313, 992)))
isq = lambda r: 'QB' in r[5]; isd = lambda r: 'D' in r[5]; ise = lambda r: 'E' in r[5]
J2 = stmt('J2', '', A, W['Q'])
J3 = stmt('J3', ' that does not pass the Q-bar test', [r for r in A if not isq(r)], W['D'])
J4 = stmt('J4', ' that neither passes the Q-bar test nor is of kind D', [r for r in A if not isq(r) and not isd(r)], W['E'])
J5 = stmt('J5', ' that neither passes the Q-bar test, nor is of kind D, nor of kind E', [r for r in A if not isq(r) and not isd(r) and not ise(r)], W['F'])
allJ = J1 and J2 and J3 and J4 and J5
print('  record statements (J1) to (J5): %s' % ('ALL HOLD' if allJ else 'NOT ALL HOLD'))
f6 = (M + 62 * fp) / 63
print("--- thresholds: f_6 = (M + 62 f')/63 = %s %s; B < f_6: %s" % (f6, up(f6, 6), B7 < f6))
serve = True
for X in W:
    th = f6 + k6 * W[X]; built, what = BUILT[X]; s = th >= built; serve = serve and s
    print('  theta_%s = f_6 + kappa_6 * %s = %s %s; ladder of the floor 585615/124 (%s): %s; equal: %s; trees certified there serve: %s' % (X, W[X], th, up(th, 6), what, built, th == built, s))
thT = f6 + k6 * W['T']
print('  47171/10 <= theta_T: %s (type-B classes (ii) to (iv), twisted nodes); 14155/3 <= theta_T: %s (exempt verdict of rule (P))' % (F(47171, 10) <= thT, F(14155, 3) <= thT))
print('  the trees at the five thresholds of the ladder serve this record: %s' % serve)
if allJ and serve:
    print('--- the bound (Corollary S9 with Proposition S9a-F), given all other inputs')
    for nm, m6 in (('878759/186 (run I, listed)', F(878759, 186)), ('14059025/2976 (L6-a)', F(14059025, 2976)), ('14058613/2976 (L6-b)', F(14058613, 2976))):
        t7 = max(B7, (m6 + 126 * f6) / 127); print('  with M_6 = %s: tau_7 = %s %s, V_2 <= %s %s' % (nm, t7, up(t7, 6), t7 / 13440, up(t7 / 13440)))
else: print('--- NO BOUND: a record statement fails or the trees of the ladder do not serve')
print('This holds only together with the other inputs of reductions/corollary-S9-F.md (certificate of the run, the trees, Theorem F, Theorem W2_7, (MAX_6), ...).')
