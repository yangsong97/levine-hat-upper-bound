# estruct2.py : ED = ET x (class labels of the second plane outside T_32); home children
import collections
def par(x): return bin(x).count('1') & 1
TOPS = []
for x in range(2, 6):
    for y in range(2, 6):
        if y == x or (y >> 1) == (x >> 1): continue
        t = [2] * 6; t[0] = 0; t[x] = 0; t[1] = 1; t[y] = 1; TOPS.append(t)
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else '0123456789abcdefghijklmnopqrstuvwxyz'[ren.setdefault(ch, len(ren))] for ch in s)
et = {}
for l in open('dpat_ET.txt'):
    t = l.split(); et[(int(t[0]), t[5], t[4])] = t[6]
etnodes = {(g, norm(n)) for (g, prm, sg), n in et.items()}
cnt = collections.Counter(); bad = 0; inT32 = 0; notclass = 0
for l in open('dpat_ED.txt'):
    t = l.split(); g = int(t[0]); l2 = int(t[2]); prm = t[5]; sg = t[4]; node = t[6]
    p, u, v, ti = (int(x) for x in prm.split(','))
    a, b = l2 // 2 + 1, l2 & 1
    if a < 32: inT32 += 1
    ty = par(a & u) + 2 * par(a & v)
    if ty == 0 or par(a & g): notclass += 1; continue
    key = (g, prm, sg)
    if key not in et: bad += 1; continue
    n0 = et[key]
    # the ED node is the ET node of the same (g, pattern, sigma) with the label l2 removed
    if node[l2] != '.' or n0[l2] == '.' or norm(node) != norm(n0[:l2] + '.' + n0[l2 + 1:]): bad += 1; continue
    cnt[key] += 1
print('ED cases: %d; free label inside T_32: %d; not a class label of the second plane: %d; not "ET case minus the free label": %d' % (sum(cnt.values()) + bad + notclass, inT32, notclass, bad))
print('ET cases: %d; ED cases per ET case: %s' % (len(et), sorted(collections.Counter(cnt.values()).items())))
# for each ET case: the class labels of the second plane outside T_32
ok = True
for (g, prm, sg), n0 in et.items():
    p, u, v, ti = (int(x) for x in prm.split(','))
    out = [2 * (a - 1) + b for a in range(32, 64) if not par(a & g) and (par(a & u) + 2 * par(a & v)) for b in (0, 1)]
    if len(out) != 24 or cnt[(g, prm, sg)] != 24: ok = False
print('every ET case has exactly 24 class labels of the second plane outside T_32, and each gives one ED case:', ok)
