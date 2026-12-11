import re,glob,os
S=__import__('os').environ['HATS_FOLDER']
t=open('/home/factory-user/work/hats/paper/aB-inputs.tex').read()
lines=t.split('\n')
def norm(s):
    s=re.sub(r'\\(file|texttt|emph|sha|textbf|mathcal|mathrm|frac|tfrac|le|ge|tau|Gamma)\b','',s)
    s=s.replace('\\ldots','')
    s=re.sub(r'\\[a-zA-Z]+','',s)
    return re.sub(r'[^a-z0-9]','',s.lower())
src={}
for f in glob.glob(S+'**/*.md',recursive=True):
    try: src[f[len(S):]]=norm(open(f,errors='replace').read())
    except Exception as e: pass
allsrc=' '.join(src.values())
bad=0;tot=0
for i,l in enumerate(lines,1):
    for q in re.findall(r"``(.*?)''",l):
        for piece in re.split(r'\[\\ldots\]|\\ldots',q):
            n=norm(piece)
            if len(n)<12: continue
            tot+=1
            if n not in allsrc:
                bad+=1
                print(i, '|', piece[:160])
print('quotes checked',tot,'not found',bad)
