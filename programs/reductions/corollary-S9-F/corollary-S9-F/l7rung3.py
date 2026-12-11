# l7rung3.py : numbers of a third rung of level 7 at the level-5 floor f' = 585615/124 (structure/theorem-F.md, Section 6), by the formulas of corollary-S9.md
import math
from fractions import Fraction as F
def up(q, nd):
    t = 10 ** nd; c = math.ceil(q * t); return '%s %d.%0*d' % ('=' if F(c, t) == q else '<', c // t, nd, c % t)
M = F(2351283, 496); k6 = F(103, 186); B = F(599302, 127)
fp = F(585615, 124); f6 = (M + 62 * fp) / 63
print("f' = %s = %.6f; f_6 = (M + 62 f')/63 = %s %s; B < f_6: %s" % (fp, float(fp), f6, up(f6, 6), B < f6))
W = (('T', F(29, 16)), ('Q', F(25, 16)), ('D', F(17, 8)), ('E', F(39, 16)), ('F', F(331, 128)))
struct = {'T': F(98410111, 20832), 'Q': F(32802409, 6944), 'D': F(264553, 56), 'E': F(98417321, 20832), 'F': F(787352267, 166656)}
for X, w in W:
    th = f6 + k6 * w; print('   theta_%s = f_6 + kappa_6 * %s = %s = %.6f ; equal to the table of theorem-F.md: %s ; below 4725: %s' % (X, w, th, float(th), th == struct[X], th < 4725))
print('   47171/10 <= theta_T: %s; 14155/3 <= theta_T: %s' % (F(47171, 10) <= f6 + k6 * F(29, 16), F(14155, 3) <= f6 + k6 * F(29, 16)))
for nm, m6 in (('878759/186 (run I)', F(878759, 186)), ('14059025/2976 (L6-a)', F(14059025, 2976)), ('14058613/2976 (L6-b)', F(14058613, 2976))):
    t7 = max(B, (m6 + 126 * f6) / 127); print('   tau_7 with M_6 = %s: %s %s; V_2 <= %s %s' % (nm, t7, up(t7, 6), t7 / 13440, up(t7 / 13440, 7)))
full = (F(878759, 186) + 126 * F(131203407, 27776)) / 127 / 13440; third = (F(878759, 186) + 126 * f6) / 127 / 13440
print('gain over the full rung (M_6 of run I): %s = %.9f' % (full - third, float(full - third)))
