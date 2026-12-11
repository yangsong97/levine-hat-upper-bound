#!/usr/bin/env python3
# upd_main101.py : stage 8, part 5.  The day of the close of the stage is no longer a constant of the sources.  Until now the sources
# of each stage named 19 November 2026 as that day; stage 8 was not published on that day.  checks/fill_status.py writes the day into a
# new macro \STD at the head of s9-status.tex, next to the time \STT; the two places of Section 9 that named the day use the macro; the
# programs of the record take the day from the clock (UTC) or from the macro.  No numbered statement and no proof is touched.
import re, ast, glob, shutil
P = '/home/factory-user/work/hats/paper/'
def rep(f, old, new, cnt=1):
    s = open(P + f).read()
    assert s.count(old) == cnt, (f, old[:90], s.count(old))
    open(P + f, 'w').write(s.replace(old, new))
DAY = "import datetime; _d = datetime.datetime.now(datetime.timezone.utc); D = '%d %s %d' % (_d.day, _d.strftime('%B'), _d.year)"

# ---------------------------------------------------------------- s9-status.tex: the macro and the two places
f = 's9-status.tex'
s = open(P + f).read()
m = re.search(r'\\newcommand\{\\STT\}\{[^}]*\}\n', s)
assert m and '\\newcommand{\\STD}' not in s
s = s[:m.end()] + '\\newcommand{\\STD}{19 November 2026}\n' + s[m.end():]
open(P + f, 'w').write(s)
rep(f, r"version \STV, read on 19 November 2026 at \STT{} UTC", r"version \STV, read on \STD{} at \STT{} UTC")
rep(f, r"report of a second agent: state on 19 November 2026, \STT{} UTC", r"report of a second agent: state on \STD, \STT{} UTC")

# ---------------------------------------------------------------- checks/fill_status.py
f = 'checks/fill_status.py'
rep(f, "# Fills the four macros at the head of s9-status.tex", "# Fills the five macros at the head of s9-status.tex")
rep(f, "T=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()\n",
       "T=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()\nD=subprocess.run(['date','-u','+%-d %B %Y'],capture_output=True,text=True).stdout.strip()\n")
rep(f, "(('STV',str(ver)),('STT',T),", "(('STV',str(ver)),('STT',T),('STD',D),")
rep(f, "print('STATUS.md version',ver,'read',T,'sha256',h,", "print('STATUS.md version',ver,'read',D,T,'sha256',h,")

# ---------------------------------------------------------------- checks/mk_changes8.py
f = 'checks/mk_changes8.py'
rep(f, "T = sys.argv[1]\n", "T = sys.argv[1]\n" + DAY + "\n")
rep(f, "Generated %s UTC, 19 November 2026, by `checks/mk_changes8.py`", "Generated %s UTC, %s, by `checks/mk_changes8.py`")
rep(f, "(`checks/stmt_diff.py`).' % T, '']", "(`checks/stmt_diff.py`).' % (T, D), '']")
rep(f, "('{STV}', mac('STV')), ('{STT}', mac('STT')), ('{STSHA}', sha),", "('{STV}', mac('STV')), ('{STT}', mac('STT')), ('{STD}', mac('STD')), ('{DATE}', D), ('{STSHA}', sha),")

# ---------------------------------------------------------------- checks/changes-stage8-base.md
f = 'checks/changes-stage8-base.md'
rep(f, "Stage 8 ({TIME} UTC, 19 November 2026, by the clock of the author's machine)", "Stage 8 ({TIME} UTC, {DATE}, by the clock of the author's machine)")
rep(f, "The changes were made between 06:36 and {TIME} UTC.", "The changes of items 1 to 6 were made on 19 November 2026 between 06:36 and 06:50 UTC; what was changed after that time is in the last but two paragraph of item 7.")
rep(f, "`STATUS.md` was read again (version {STV}, at {STT} UTC, sha256 {STSHA}).", "`STATUS.md` was read again (version {STV}, on {STD} at {STT} UTC, sha256 {STSHA}).")
rep(f, "    Not taken up in Appendix G:",
"""    Changed after 06:50 UTC of 19 November 2026, before any publication of the stage. First, `checks/mk_report_b.py` did not parse as it had been adapted to the stage (an apostrophe inside a string in single quotes), and its Section 5 still named stage 7; both are repaired (19 November, 22:45 UTC; found by a run of the program on a copy of the files of the stage, which the close of a stage does not make). Second, the day of the close of the stage is no longer a constant of the sources (20 November): `checks/fill_status.py` writes it into a new macro at the head of the source of Section 9, and the two places of that section that named 19 November 2026 as the day on which the status board was read (the sentence on that reading in Section 9.3, and the head of the table of Section 9.6) now use the macro; they are two of the changed paragraphs of `s9-status.tex` in the table above. `checks/mk_changes8.py`, `checks/mk_report_b.py`, `checks/mk_report_b_parts.py` and `checks/gen_aJ_docs.py` take the day from the clock or from the macro.

    Not taken up in Appendix G:""")

# ---------------------------------------------------------------- checks/mk_report_b.py, checks/mk_report_b_parts.py
f = 'checks/mk_report_b.py'
rep(f, "T = sys.argv[1]\n", "T = sys.argv[1]\n" + DAY + "\n")
rep(f, "State: %s UTC, 19 November 2026, by the machine clock of the reductions agent.", "State: %s UTC, %s, by the machine clock of the reductions agent.")
rep(f, "and this report does not repeat it.' % T)", "and this report does not repeat it.' % (T, D))")
rep(f, "stv = re.search(r'\\\\newcommand\\{\\\\STT\\}\\{([^}]+)\\}', '\\n'.join(t)).group(1)\n",
       "stv = re.search(r'\\\\newcommand\\{\\\\STT\\}\\{([^}]+)\\}', '\\n'.join(t)).group(1)\nstd = re.search(r'\\\\newcommand\\{\\\\STD\\}\\{([^}]+)\\}', '\\n'.join(t)).group(1)\n")
rep(f, "rows (state of %s UTC).", "rows (state of %s, %s UTC).")
rep(f, "Counted by the first words of the third column:' % (len(rows), stv))", "Counted by the first words of the third column:' % (len(rows), std, stv))")
f = 'checks/mk_report_b_parts.py'
rep(f, "version %s (read at %s UTC, sha256 %s);", "version %s (read on %s at %s UTC, sha256 %s);")
rep(f, "mac('STV'), mac('STT'), sha)", "mac('STV'), mac('STD'), mac('STT'), sha)")

# ---------------------------------------------------------------- checks/gen_aJ_docs.py
f = 'checks/gen_aJ_docs.py'
rep(f, "out=[]\n", "_d=datetime.datetime.now(datetime.timezone.utc); D='%d %s %d'%(_d.day,_d.strftime('%B'),_d.year)\nout=[]\n")
rep(f, "when the hash was taken (19 November 2026). The provenance", "when the hash was taken (' + D + '). The provenance")

bad = []
for g in sorted(glob.glob(P + 'checks/*.py') + glob.glob(P + '*.py')):
    try: ast.parse(open(g).read())
    except SyntaxError as e: bad.append((g, str(e)))
assert not bad, bad
print('upd_main101 applied; all python files of the paper parse')
