#!/usr/bin/env python3
# stmt_diff.py OLD_DIR NEW_DIR file... : which numbered statements and proofs of a TeX file differ between two states of the paper.
# An environment is one of ENVS; it is identified by its \label (or, without one, by its number in the file and its first words).
# Prints, per file: environments only in OLD, only in NEW, and those whose text differs, each with a short unified diff (words).
import sys,re,difflib
ENVS=['theorem','lemma','proposition','corollary','definition','remark','example','computation','assumption','claim','proof','conjecture','fact','convention','notation']
def envs(t):
    out={}; order=[]
    pat=re.compile(r'\\begin\{(%s)\*?\}'%'|'.join(ENVS))
    pos=0; n=0; last_label=None
    for m in pat.finditer(t):
        if m.start()<pos: continue
        name=m.group(1)
        e=re.search(r'\\end\{%s\*?\}'%name,t[m.end():])
        if not e: continue
        body=t[m.end():m.end()+e.start()]
        pos=m.end()+e.end(); n+=1
        lab=re.search(r'\\label\{([^}]*)\}',body)
        if name=='proof':
            key='proof after '+(last_label or '?')+' #%d'%n if False else 'proof after '+(last_label or '?')
            k=key; c=2
            while k in out: k=key+' (%d)'%c; c+=1
            key=k
        else:
            key=name+':'+(lab.group(1) if lab else 'no label #%d: %s'%(n,' '.join(body.split())[:40]))
            last_label=lab.group(1) if lab else key
        out[key]=' '.join(body.split()); order.append(key)
    return out,order
def main():
    old,new=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
    tot=0
    for f in sys.argv[3:]:
        try: a,oa=envs(open(old+f).read())
        except FileNotFoundError: print('##',f,': not in OLD'); continue
        b,ob=envs(open(new+f).read())
        onlya=[k for k in oa if k not in b]; onlyb=[k for k in ob if k not in a]
        diff=[k for k in oa if k in b and a[k]!=b[k]]
        print('## %s: environments %d -> %d; only in old %d, only in new %d, text differs %d'%(f,len(oa),len(ob),len(onlya),len(onlyb),len(diff)))
        for k in onlya: print('   ONLY OLD:',k)
        for k in onlyb: print('   ONLY NEW:',k)
        for k in diff:
            tot+=1
            wa=a[k].split(); wb=b[k].split()
            sm=difflib.SequenceMatcher(None,wa,wb,autojunk=False)
            print('   DIFFERS:',k)
            for tag,i1,i2,j1,j2 in sm.get_opcodes():
                if tag=='equal': continue
                print('      [%s] OLD: %s'%(tag,' '.join(wa[max(0,i1-4):i2+4])[:600]))
                print('      %s NEW: %s'%(' '*len(tag),' '.join(wb[max(0,j1-4):j2+4])[:900]))
    print('total environments with a changed text:',tot)
main()
