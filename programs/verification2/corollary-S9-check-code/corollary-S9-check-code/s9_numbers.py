#!/usr/bin/env python3
"""s9_numbers.py -- Verifier 2.  Every number of reductions/corollary-S9.md (version 1), Sections 0, 4 and 5, recomputed in exact fractions."""
from fractions import Fraction as Fr
M = Fr(2351283, 496); k5 = Fr(141, 62); k6 = Fr(103, 186); k7 = Fr(3161, 23622); B = Fr(599302, 127)
def beta(j): return Fr(6720, (2 ** j - 1) * (2 ** j - 2))          # 13440 beta_j
ok = True
def chk(name, got, want):
    global ok
    good = got == want; ok &= good
    print("   %-58s %s %s" % (name, got, "= text" if good else "DIFFERENT from the text: %s" % want))
print("Lemma L7:")
chk("13440 beta_7", beta(7), Fr(160, 381)); chk("13440 beta_8", beta(8), Fr(224, 2159)); chk("13440 beta_9", beta(9), Fr(32, 1241)); chk("13440 beta_10", beta(10), Fr(160, 24893))
chk("kappa_7 + 13440 beta_7 (must be kappa_6)", k7 + beta(7), k6); chk("kappa_5 - 13440 beta_6 (must be kappa_6)", k5 - beta(6), k6)
s = beta(8) + beta(9) + beta(10); chk("13440 (beta_8 + beta_9 + beta_10)", s, Fr(7307296, 53743987))
print("   kappa_7 <= that sum: %s (3161 * 53743987 = %d <= 7307296 * 23622 = %d); kappa_7 > 0: %s" % (k7 <= s, 3161 * 53743987, 7307296 * 23622, k7 > 0)); ok &= k7 <= s and 3161 * 53743987 == 169884742907 and 7307296 * 23622 == 172612946112
# kappa_5 <= 13440 (beta_6 + ... + beta_10) is the same condition one level down
print("   the same condition at level 5: kappa_5 <= 13440 (beta_6 + ... + beta_10) = %s: %s" % (sum(beta(j) for j in range(6, 11)), k5 <= sum(beta(j) for j in range(6, 11))))
wT, wQ, wD, wE = Fr(29, 16), Fr(25, 16), Fr(17, 8), Fr(41, 16)
print("First rung:")
f6 = 4725 - k6 * wD; chk("f_6 = 4725 - kappa_6 17/8", f6, Fr(7029049, 1488))
chk("largest f' allowed: (63 f_6 - M)/62", (63 * f6 - M) / 62, Fr(2342883, 496))
chk("theta_T = f_6 + kappa_6 29/16", f6 + k6 * wT, Fr(14061085, 2976)); chk("theta_Q = f_6 + kappa_6 25/16", f6 + k6 * wQ, Fr(4686891, 992)); chk("theta_D = theta_E = f_6 + kappa_6 17/8", f6 + k6 * wD, Fr(4725))
print("   theta_T >= 47171/10: %s; theta_TQ = max(theta_T, theta_Q) = theta_T: %s; B < f_6: %s" % (f6 + k6 * wT >= Fr(47171, 10), f6 + k6 * wT >= f6 + k6 * wQ, B < f6))
def tau7(M6, f6): return max(B, (M6 + 126 * f6) / 127)
rows1 = [(Fr(878759, 186), Fr(446345123, 94488), Fr(63763589, 181416960)), (Fr(14059025, 2976), Fr(57592883, 12192), Fr(57592883, 163860480)), (Fr(14058613, 2976), Fr(1785378961, 377952), Fr(1785378961, 5079674880))]
for M6, t, v in rows1:
    chk("tau_7 for M_6 = %s" % M6, tau7(M6, f6), t); chk("   V_2 bound tau_7/13440", tau7(M6, f6) / 13440, v); print("      = %.10f" % float(tau7(M6, f6) / 13440))
print("Full rung, f' = 37484529/7936:")
fp = Fr(37484529, 7936); f6b = (M + 62 * fp) / 63; chk("f_6 = (M + 62 f')/63", f6b, Fr(131203407, 27776))
chk("theta_T", f6b + k6 * wT, Fr(393693857, 83328)); chk("theta_Q", f6b + k6 * wQ, Fr(393682321, 83328)); chk("theta_D", f6b + k6 * wD, Fr(12700267, 2688)); chk("theta_E", f6b + k6 * wE, Fr(393728465, 83328))
print("   theta_E >= 4725: %s; theta_T >= 47171/10: %s; B < f_6: %s; f' < M: %s; f' >= 4673313/992: %s; f' <= 2342883/496 (first rung): %s" % (f6b + k6 * wE >= 4725, f6b + k6 * wT >= Fr(47171, 10), B < f6b, fp < M, fp >= Fr(4673313, 992), fp <= Fr(2342883, 496)))
rows2 = [(Fr(878759, 186), Fr(3570612277, 755904), Fr(3570612277, 10159349760)), (Fr(14059025, 2976), Fr(115180969, 24384), Fr(115180969, 327720960)), (Fr(14058613, 2976), Fr(3570609215, 755904), Fr(714121843, 2031869952))]
for M6, t, v in rows2:
    chk("tau_7 for M_6 = %s" % M6, tau7(M6, f6b), t); chk("   V_2 bound tau_7/13440", tau7(M6, f6b) / 13440, v); print("      = %.10f" % float(tau7(M6, f6b) / 13440))
print("Other values: B = %s = %.6f; 47171/10; run J floor 2342783/496 <= f': %s; expected f' - floor = %s" % (B, float(B), Fr(2342783, 496) <= fp, fp - Fr(2342783, 496)))
print("with a listed level-6 bound of the board as M_6 (0.351947 * 13440 is not exact; shown for run B's exact value if known): first rung tau_7 = (M_6 + 126 f_6)/127")
print("RESULT:", "ALL NUMBERS AS IN THE TEXT" if ok else "DIFFERENCES")
