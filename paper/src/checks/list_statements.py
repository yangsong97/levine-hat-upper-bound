import re,sys
envs='theorem|lemma|proposition|corollary|definition|remark|example|computation|claim|assumption'
for fn in sys.argv[1:]:
    s=open(fn).read()
    print('=====',fn)
    n=0
    for m in re.finditer(r'\\begin\{('+envs+r')\}(\[[^\]]*\])?\s*(\\label\{[^}]*\})?',s):
        n+=1
        print(' %2d %-12s %-34s %s'%(n,m.group(1),(m.group(3) or '')[7:-1],(m.group(2) or '')[:90]))
