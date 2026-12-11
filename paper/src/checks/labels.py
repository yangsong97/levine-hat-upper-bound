#!/usr/bin/env python3
# labels.py : labels defined, duplicates, undefined references over all .tex files of main.tex
import re,glob,collections
files=[f for f in sorted(glob.glob('*.tex')) if not f.startswith('standalone') and f!='preamble.tex']
defs=collections.defaultdict(list); refs=collections.defaultdict(list)
for f in files:
    s=open(f).read()
    s=re.sub(r'(?m)(?<!\\)%.*$','',s)
    for m in re.finditer(r'\\label\{([^}]*)\}',s): defs[m.group(1)].append(f)
    for m in re.finditer(r'\\(?:ref|eqref|pageref|autoref)\{([^}]*)\}',s): refs[m.group(1)].append(f)
dup={k:v for k,v in defs.items() if len(v)>1}
und={k:sorted(set(v)) for k,v in refs.items() if k not in defs}
print('files',len(files),'labels',len(defs),'refs',sum(len(v) for v in refs.values()))
print('DUPLICATE',len(dup))
for k,v in sorted(dup.items()): print('  ',k,v)
print('UNDEFINED',len(und))
for k,v in sorted(und.items()): print('  ',k,v)
cites=set()
for f in files:
    for m in re.finditer(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}',open(f).read()):
        for c in m.group(1).split(','): cites.add(c.strip())
bib=set(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]*)\}',open('main.tex').read()))
print('cites not in bibliography',sorted(cites-bib),'; unused bib',sorted(bib-cites))
