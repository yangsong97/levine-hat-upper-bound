P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))
rep('s9-status.tex',
r"""for the designs agent's programs; its finding 1, an error in a sentence of item (L5), was not yet worked into the text.""",
r"""for the designs agent's programs; its finding 1, an error in a sentence of item (L5), is worked into the text (the two false acceptances per program with an entry inside the range and a threshold outside the hypothesis are named there).""")
