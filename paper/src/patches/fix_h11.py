f='/home/factory-user/work/hats/paper/s9-status.tex'; s=open(f).read()
old=r"""which does not name the two paragraphs and lists the claims as relied on and not checked. The claims: ordered, not there (stage 4).\\"""
new=r"""which does not name the two paragraphs and lists the claims as relied on and not checked. For the claims: Verifier 2's check of stage 4 (\file{verification2/paper-stage4-check.md}, Section 0), by which ``part (a) of every claim names a statement that is verified''; the evidence about programs of other agents was not checked by it.\\"""
assert s.count(old)==1, s.count(old); open(f,'w').write(s.replace(old,new))
print('H11 row fixed')
