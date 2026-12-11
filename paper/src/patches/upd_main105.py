#!/usr/bin/env python3
# upd_main105.py : stage 8, part 4: numbers of sections in the record of the stage and in report (b) corrected after the
# first build (Section 9.4 is the section on the two inputs; Sections J.2, J.15 and J.16 of Appendix J), and one clause
# of the new paragraph of Appendix J on the manifest.
P = '/home/factory-user/work/hats/paper/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
f = 'checks/changes-stage8-base.md'
s = get(f); i = s.index('### Part B.'); a, b = s[:i], s[i:]
assert b.count('Section 9.3') == 3 and b.count('9.3 and 11') == 1, (b.count('Section 9.3'), b.count('9.3 and 11'))
b = b.replace('Section 9.3', 'Section 9.4').replace('in Sections 1.2, 9.3 and 11', 'in Sections 1.2, 9.4 and 11')
buf[f] = a + b
rep(f, 'Appendix J, Section J.14: a new paragraph "The manifest and the release".', 'Appendix J, Section J.15: a new paragraph "The manifest and the release".')
rep(f, '(Appendix J, Section J.1; page 371 of the PDF of stage 7)', '(Appendix J, Section J.2; page 371 of the PDF of stage 7)')
rep(f, 'the head of the table of documents (Section J.15) names the three', 'the head of the table of documents (Section J.16) names the three')
rep('checks/mk_report_b.py', '(Section 9.3 of the paper)', '(Section 9.4 of the paper)')
rep('checks/mk_report_b_parts.py', 'the paper says in Section 9.3 and in Section 11', 'the paper says in Section 9.4 and in Section 11')
rep('checks/aJ-tpl-5.tex', 'the version that was in the folder when the manifest was first made, and of which', 'the version that was in the folder on 20 November 2026, and of which')
for f, s in buf.items(): open(P + f, 'w').write(s)
print('written', sorted(buf))
