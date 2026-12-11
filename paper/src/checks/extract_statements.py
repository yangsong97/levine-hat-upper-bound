#!/usr/bin/env python3
# extract_statements.py FILE.tex : print every statement environment (without its proof) with labels
import re,sys
envs='theorem|lemma|proposition|corollary|definition|remark|example|computation|claim'
for fn in sys.argv[1:]:
    s=open(fn).read()
    print('=====',fn,len(s),'bytes')
    for m in re.finditer(r'\\(section|subsection|subsubsection)\*?\{([^}]*)\}(\\label\{[^}]*\})?|\\begin\{('+envs+r')\}(.*?)\\end\{\4\}',s,re.S):
        if m.group(1):
            print('\n##',m.group(1),m.group(2),m.group(3) or '')
        else:
            print('\n['+m.group(4)+'] '+m.group(5).strip())
