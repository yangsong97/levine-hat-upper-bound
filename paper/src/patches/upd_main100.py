#!/usr/bin/env python3
# upd_main100.py : stage 8, part 4.  Two repairs of checks/mk_report_b.py, the program that writes paper/report-b.md after a publication.
# (1) As upd_main98 left it the program did not parse: the new sentence of its head had an apostrophe inside a string in single quotes
#     ("Verifier 2's").  The sentence is reworded without the apostrophe.
# (2) Its Section 5 still said that the places of the [GAP] marks are lines of the source files of stage 7; they are those of stage 8.
# Both were found by a dry run of the program on the files of the held build, before any publication of the stage.
import ast, glob
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new):
    s = open(P + f).read()
    if old not in s and s.count(new) == 1: return
    assert s.count(old) == 1, (f, old[:80], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
f = 'checks/mk_report_b.py'
rep(f, "which is stage 7 with Verifier 2's short check of that stage worked in;", "which is stage 7 with the short check of that stage by Verifier 2 worked in;")
rep(f, "Places are lines of the source files of stage 7.", "Places are lines of the source files of stage 8.")
bad = []
for g in sorted(glob.glob(P + 'checks/*.py') + glob.glob(P + '*.py')):
    try: ast.parse(open(g).read())
    except SyntaxError as e: bad.append((g, str(e)))
assert not bad, bad
print('upd_main100 applied; all python files of the paper parse')
