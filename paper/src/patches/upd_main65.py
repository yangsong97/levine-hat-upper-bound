P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P+f).read()
    c = s.count(old)
    assert c == cnt, (f, c, old[:90])
    s = s.replace(old, new)
    open(P+f, 'w').write(s)
    print('ok', f, cnt, old[:60].replace('\n',' '))
rep('s9-status.tex',
r"""Under (e) the caveat reports two findings. The first is from the second reading of the reductions agent's audit by the literature agent:""",
r"""Under (e) the caveat reports the audits and their second readings. Four of its findings, in its words. From the second reading of the reductions agent's audit by the literature agent:""")
rep('s9-status.tex',
r"""The second is from the solvers agent's audit: ``the level-5 engine treats an empty or cut list as a shorter list, and the acceptance chain accepts such logs when the meta file carries the hash of the right list''; ``for every engine run of record the numbers of list members and of roots in the logs were compared with the list by the solvers agent and are equal''.""",
r"""From the solvers agent's audit: ``the level-5 engine treats an empty or cut list as a shorter list, and the acceptance chain accepts such logs when the meta file carries the hash of the right list''; ``for every engine run of record the numbers of list members and of roots in the logs were compared with the list by the solvers agent and, with its own scripts, by the structure agent (every engine log of the 540 archives of the runs, 1,742 logs; for runs K and J all 281 logs, with the values of all 131,434 root lines), and are equal''. From the second reading of the level-4 part of that audit by the literature agent: ``the level-4 list build at the floor 4750 was not made by the published search program''. From the second reading of its level-5 part by the structure agent: ``the comparison of the recorded set of run K with the expected set would not have shown a list read short, so what excludes a short reading for runs K and J is the comparison of every log with the list file''.""")
rep('s9-status.tex',
r"""report of a second agent: state on 18 November 2026, {TIME} UTC\\""",
r"""report of a second agent: state on 19 November 2026, \STT{} UTC\\""")
rep('checks/fill_status.py',
''' "for every engine run of record the numbers of list members and of roots in the logs were compared with the list by the solvers agent and are equal",''',
''' "for every engine run of record the numbers of list members and of roots in the logs were compared with the list by the solvers agent and, with its own scripts, by the structure agent (every engine log of the 540 archives of the runs, 1,742 logs; for runs K and J all 281 logs, with the values of all 131,434 root lines), and are equal",
 "the level-4 list build at the floor 4750 was not made by the published search program",
 "the comparison of the recorded set of run K with the expected set would not have shown a list read short, so what excludes a short reading for runs K and J is the comparison of every log with the list file",''')
rep('aB-inputs.tex',
r"""\path{solvers/literature-integer-ranges-reading.md} & 9{,}600 &""",
r"""\def\UrlBreaks{\do\/\do-}\path{solvers/literature-integer-ranges-reading.md} & 9{,}600 &""")
rep('aG-trees.tex',
r"""\path{literature/reductions-integer-ranges-reading-tests.zip}&&100{,}049&""",
r"""\def\UrlBreaks{\do\/\do-}\path{literature/reductions-integer-ranges-reading-tests.zip}&&100{,}049&""")
print('ALL OK')
