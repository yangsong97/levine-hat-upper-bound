# numbers.py : exact recomputation of the numbers printed in the main text and in Appendix H of the paper (python fractions)
from fractions import Fraction as F
M=F(2351283,496); k5=F(141,62); k6=F(103,186); k7=F(3161,23622); B=F(599302,127)
beta=lambda d: F(1,2*(2**d-1)*(2**d-2))
ok=True
def chk(name,cond):
    global ok; ok&=bool(cond); print(('OK   ' if cond else 'FAIL ')+name)
chk('13440 beta_6 = 160/93', 13440*beta(6)==F(160,93))
chk('13440 beta_7 = 160/381', 13440*beta(7)==F(160,381))
chk('kappa_5 - 13440 beta_6 = kappa_6', k5-13440*beta(6)==k6)
chk('kappa_6 - 13440 beta_7 = kappa_7', k6-13440*beta(7)==k7)
chk('kappa_7 <= 13440(beta_8+beta_9+beta_10)', k7<=13440*(beta(8)+beta(9)+beta(10)))
print('     13440(beta_8+beta_9+beta_10) =', 13440*(beta(8)+beta(9)+beta(10)))
# level 6, (MAX_6)
thT6=4725-k6*F(29,16); chk('4725 - kappa_6*29/16 = 14058613/2976', thT6==F(14058613,2976))
thQ=F(3515297,744); chk('3515297/744 = 4725 - 103/744', thQ==4725-F(103,744))
chk('theta_Q - kappa_6*25/16 = 14058613/2976', thQ-k6*F(25,16)==thT6)
fb=F(290528307,61504); chk('(M+62 f_b)/63 = 14058613/2976 for f_b = 290528307/61504', (M+62*fb)/63==thT6)
fJ=F(2342783,496); chk('f_J < f_b < M, f_b > 4673313/992', fJ<fb<M and fb>F(4673313,992))
print('     decimals: f_J %.4f f_b %.4f M %.4f 4673313/992 %.4f'%(float(fJ),float(fb),float(M),float(F(4673313,992))))
# level 6, (GAP_6) on run K
f=F(18739679,3968); fp=F(585615,124); chk("f < f' < M, f' >= 4673313/992", f<fp<M and fp>=F(4673313,992)); chk("f' - f = 1/3968", fp-f==F(1,3968))
print('     decimals: f %.4f f\' %.4f'%(float(f),float(fp)))
f6=(M+62*fp)/63; chk('f_6 = 49194601/10416', f6==F(49194601,10416))
w={'T':F(29,16),'Q':F(25,16),'D':F(17,8),'E':F(39,16),'F':F(331,128)}
th={x:f6+k6*w[x] for x in w}
exp={'T':F(98410111,20832),'Q':F(32802409,6944),'D':F(264553,56),'E':F(98417321,20832),'F':F(787352267,166656)}
for x in 'TQDEF': chk('theta_%s = %s'%(x,exp[x]), th[x]==exp[x])
chk('theta_T >= 47171/10 and theta_T >= 14155/3', th['T']>=F(47171,10) and th['T']>=F(14155,3))
chk('all five thresholds below 4725', all(v<4725 for v in th.values()))
chk('B < f_6', B<f6)
M6=F(14058613,2976); tau7=(M6+126*f6)/127
chk('tau_7 = (M_6+126 f_6)/127 = 1785064249/377952', tau7==F(1785064249,377952))
chk('max(B, tau_7) = tau_7', max(B,tau7)==tau7)
chk('tau_7/13440 = 1785064249/5079674880', tau7/13440==F(1785064249,5079674880))
chk('1785064249/5079674880 < 0.3514131', tau7/13440<F(3514131,10**7))
chk('1785064249/5079674880 > 0.3514130', tau7/13440>F(3514130,10**7))
chk('B/13440 = 299651/853440 < 0.3511097', B/13440==F(299651,853440) and B/13440<F(3511097,10**7))
chk('7/20 < bound; bound - 7/20 < 0.0014131', F(7,20)<tau7/13440 and tau7/13440-F(7,20)<F(14131,10**7))
print('     decimals: f_6 %.6f tau_7 %.6f thetas %s'%(float(f6),float(tau7),' '.join('%s=%.6f'%(x,float(th[x])) for x in 'TQDEF')))
print('ALL OK' if ok else 'SOME FAILED')
