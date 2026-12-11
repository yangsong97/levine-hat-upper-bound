# l7nums.py : the exact numbers of reductions/corollary-S9.md and reductions/level7-inputs.md
# version 2: the decimals of the bounds tau_7 and V_2 are rounded UP and printed after '<' (version 1: rounded to nearest after '=')
import math
from fractions import Fraction as F
def up(q, nd):
    t = 10 ** nd; c = math.ceil(q * t); return '%s %d.%0*d' % ('=' if F(c, t) == q else '<', c // t, nd, c % t)
M = F(2351283, 496); k5 = F(141, 62); k6 = F(103, 186); k7 = F(3161, 23622); B = F(599302, 127)
def beta(j): return F(6720, (2 ** j - 1) * (2 ** j - 2))          # 13440 beta_j
print('13440 beta_6 = %s, beta_7 = %s, beta_8 = %s, beta_9 = %s, beta_10 = %s' % tuple(beta(j) for j in (6, 7, 8, 9, 10)))
print('kappa_5 - 13440 beta_6 = %s (kappa_6 = %s): %s' % (k5 - beta(6), k6, k5 - beta(6) == k6))
print('kappa_6 - 13440 beta_7 = %s (kappa_7 = %s): %s' % (k6 - beta(7), k7, k6 - beta(7) == k7))
s = beta(8) + beta(9) + beta(10); print('13440 (beta_8 + beta_9 + beta_10) = %s = %.9f >= kappa_7 = %.9f: %s' % (s, float(s), float(k7), s >= k7))
wT, wQ, wD, wE = F(29, 16), F(25, 16), F(17, 8), F(41, 16)
f5 = F(37484529, 7936)
M6s = [('L6-b', F(14058613, 2976)), ('L6-a', F(14059025, 2976)), ('run I', F(878759, 186))]
def rung(name, f6):
    print('%s: f_6 = %s = %.6f; B < f_6: %s' % (name, f6, float(f6), B < f6))
    for nm, w in (('T', wT), ('Q', wQ), ('D', wD), ('E', wE)):
        th = f6 + k6 * w; print('   theta_%s = %s = %.6f%s' % (nm, th, float(th), '   (>= 4725)' if th >= 4725 else ''))
    print('   47171/10 <= theta_T: %s; 4712 <= theta_T: %s; 14155/3 <= theta_T: %s' % (F(47171, 10) <= f6 + k6 * wT, 4712 <= f6 + k6 * wT, F(14155, 3) <= f6 + k6 * wT))
    for nm, M6 in M6s:
        t7 = max(B, (M6 + 126 * f6) / 127); print('   tau_7 with M_6 = %s (%s): %s %s; V_2 <= %s %s' % (M6, nm, t7, up(t7, 6), t7 / 13440, up(t7 / 13440, 7)))
f6a = 4725 - k6 * wD
rung('first rung', f6a)
print('   first rung needs (M + 62 f\')/63 <= f_6, i.e. f\' <= %s = %.6f; expected f\' = %s = %.6f' % ((63 * f6a - M) / 62, float((63 * f6a - M) / 62), f5, float(f5)))
rung("full rung, f' = %s" % f5, (M + 62 * f5) / 63)
print('4673313/992 = %.6f <= f\': %s' % (float(F(4673313, 992)), F(4673313, 992) <= f5))
