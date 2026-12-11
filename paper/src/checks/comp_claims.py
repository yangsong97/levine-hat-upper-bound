#!/usr/bin/env python3
"""Every numbered Computation of the appendices must occur in Table tab:comp of s7-claims.tex (run from the paper directory)."""
import re,glob,sys
labs=[]
for f in sorted(glob.glob('a*.tex')):
    for m in re.finditer(r'\\begin\{computation\}(?:\[[^\n]*?\])?\\label\{([^}]*)\}',open(f,encoding='utf-8').read()):
        labs.append((f,m.group(1)))
s7=open('s7-claims.tex',encoding='utf-8').read()
i=s7.index(r'\label{tab:comp}'); tab=s7[i:s7.index(r'\end{longtable}',i)]
intab=set(re.findall(r'\\ref\{((?:comp|prop):[^}]*)\}',tab))
missing=[(f,l) for f,l in labs if l not in intab]
extra=sorted(intab-set(l for f,l in labs))
print(len(labs),'computations in the appendices;',len(intab),'labels in the table')
print('not in the table:',missing)
print('in the table but not a computation:',extra)
sys.exit(1 if missing or extra else 0)
