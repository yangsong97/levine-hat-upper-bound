import re,sys
P='/home/factory-user/work/hats/paper/'
def rep(f,old,new,cnt=1):
    s=open(P+f).read()
    assert s.count(old)==cnt,(f,old[:60],s.count(old))
    s=s.replace(old,new)
    open(P+f,'w').write(s)
rep('aB-inputs.tex',r'''\path{literature/credit-and-review.md} (version 3) & 46{,}621 & \texttt{2f03bed4e094e05256e91668088533194970944d5f9eab25196cb4f0f3a52db9}\\''',
r'''\path{literature/credit-and-review.md} (version 4) & 47{,}219 & \texttt{19c0dcef89bb7b645920450c028f11e1baf5dac88727a69d2deb9f39b09a6b1e}\\''')
rep('s11-credit.tex',r'''(\file{literature/credit-and-review.md}, version 3, 18 November 2026, sha256 \sha{2f03bed4\ldots 2db9}), which checked each statement against the sources on that day; the bibliography is the one checked there.''',
r'''(\file{literature/credit-and-review.md}, version 4, 19 November 2026, sha256 \sha{19c0dcef\ldots 6b1e}), which checked each statement against the sources on 18 November 2026; the bibliography is the one checked there. (By its own list of changes, version 4 differs from version 3, of 18 November, in one line under its paragraph for a blog post, which this paper does not use.)''')
rep('checks/gen_aJ_docs.py','when the hash was taken (18 November 2026)','when the hash was taken (19 November 2026)')
print('ok')
