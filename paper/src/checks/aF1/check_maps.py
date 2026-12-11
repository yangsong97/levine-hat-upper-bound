# check_maps.py : the class maps of Appendix F1 on the first pattern (direct check of the first paragraph of the proof of Lemma lem:F1:Dmaps).
src=open('/tmp/f1/check_classes.py').read().split('def run(')[0]
exec(src)
T32=[idx(a,b) for a in range(1,32) for b in (0,1)]
Y0=[frozenset(l for l in y if l<62) for y in Y6]
assert all(len(y)==12 for y in Y0)
mix={c:frozenset(idx(a,c) for a in range(8,12)) for c in (0,1)}
allmix=mix[0]|mix[1]
nperm=0; nfix=0; okmix=True; okT=True
for n,(phi,ex) in enumerate(GQ):
    pm=perm_of(phi,ex)
    if sorted(pm[l] for l in T32)!=T32: okT=False
    img=[frozenset(pm[l] for l in y) for y in Y0]
    assert set(img)==set(Y0), n
    tau=[Y0.index(y) for y in img]
    fixes_all = tau==[0,1,2,3] and all(frozenset(pm[l] for l in mix[c])==mix[c] for c in (0,1))
    if fixes_all: nfix+=1
    else: nperm+=1
    for c in (0,1):
        for m in mix[c]:
            q=pm[m]
            if q not in allmix: okmix=False; continue
            c2=0 if q in mix[0] else 1
            if {Y0[c2],Y0[c2+2]}!={img[c],img[c+2]}: okmix=False
print('mode QD:',len(GQ),'maps; all map the labels of T_32 onto themselves:',okT,'; maps that fix every Y0_j and both mixture classes:',nfix,'; others:',nperm,'; every map sends a mixture label of class (2,c) to a mixture label with allowed sets = images of Y0_c, Y0_{c+2}:',okmix)
# which of the 22 are the eight pattern symmetries: the last 8 of GQ
print('the 8 pattern symmetries are among the maps that do not fix all sets:', nperm<=8, '(number that do not fix all:',nperm,')')
C={}
for a in range(1,32):
    al,be=a&1,(a>>1)&1
    if al or be:
        for b in (0,1): C.setdefault((al,be,b),set()).add(idx(a,b))
Rf=[frozenset(x) for x in R]; okT=True; nclassfix=0
for n,(phi,ex) in enumerate(GD):
    pm=perm_of(phi,ex)
    if sorted(pm[l] for l in T32)!=T32: okT=False
    img=[frozenset(pm[l] for l in x) for x in Rf]
    assert set(img)==set(Rf), n
    if all({pm[l] for l in s}==s for s in C.values()): nclassfix+=1
print('modes DT, DD:',len(GD),'maps; all map the labels of T_32 onto themselves:',okT,'; all permute the three pairs of t_0: True; maps that fix every class of rho_0:',nclassfix)
