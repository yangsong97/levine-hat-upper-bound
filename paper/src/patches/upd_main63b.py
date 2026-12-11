P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))
rep('checks/aJ-tpl-1.tex',
r"""The log says: ``16 .above files, 119610 leaf lines, 97244 distinct partitions; engine values (S5, m, oscW, oscM) against my exact H\_5, omega\_5, blocks: 0 mismatches; leaves with K\_5 <= f: 0; not pair-free: 0'', and ``log files 16 ; root lines 4185 ; with F1=ok 4185 ; without 0''. No acceptance script of the project reads this log.""",
r"""The log says: ``16 .above files, 119610 leaf lines, 97244 distinct partitions; engine values (S5, m, oscW, oscM) against my exact H\_5, omega\_5, blocks: 0 mismatches'', then 0 leaves at or below the floor and 0 that are not pair-free, and ``log files 16 ; root lines 4185 ; with F1=ok 4185 ; without 0''. No acceptance script of the project reads this log.""")
