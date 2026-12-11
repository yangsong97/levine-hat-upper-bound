#!/usr/bin/env python3
# upd_main103.py : stage 8, changes for the public release (10 December 2026), part 2: the sources name no session and
# no folder by its identifier.  The check programs read the place of the copy of the folder from the environment
# (HATS_FOLDER: the directory docs/ of the copy, with a slash at the end; HATS_SPACE: the identifier that the command
# "droid space" needs; HATS_TRANSCRIPT: the copy of the session transcript of the solvers agent).  The notes and the
# records get a description in brackets in the place of an identifier.  Appendix J keeps the sizes and sha256 values
# of its files (checks/pinned.txt).  This program contains no identifier: it reads them from the environment.
import re, os, glob, shutil
P = '/home/factory-user/work/hats/paper/'
UU = r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
FID = os.environ['HATS_SPACE']; assert re.fullmatch(UU, FID)
SID = os.path.basename(os.environ['HATS_TRANSCRIPT'])[:-len('.jsonl')]; assert re.fullmatch(UU, SID) and SID != FID
buf = {}; count = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
def ids(s): return len(re.findall(UU, s))

# ---------------------------------------------------------------- programs under checks/
shutil.rmtree(P + 'checks/__pycache__', ignore_errors=True)
PRE = "/home/factory-user/.factory/spaces/" + FID + "/docs"
ENV = "__import__('os').environ['HATS_FOLDER']"
progs = sorted(os.path.relpath(p, P) for p in glob.glob(P + 'checks/**/*.py', recursive=True))
for f in progs:
    s = get(f); n0 = ids(s)
    if not n0: continue
    if f == 'checks/d4search_states_transcript.py': continue
    s = s.replace("'" + PRE + "/'", ENV)
    s = s.replace("'" + PRE + "'", ENV + ".rstrip('/')")
    s = re.sub(re.escape("'" + PRE + "/") + r"([^'\n]+)'", lambda m: ENV + " + '" + m.group(1) + "'", s)
    s = s.replace("SP='" + FID + "'", "SP=__import__('os').environ['HATS_SPACE']")
    assert ids(s) == 0, f
    buf[f] = s; count[f] = n0
# the program that reads the transcript: the path from the environment, no identifier in its output
f = 'checks/d4search_states_transcript.py'; n0 = ids(get(f))
rep(f, "FN = '/home/factory-user/.factory/spaces/" + FID + "/sessions/" + SID + ".jsonl'",
    "FN = os.environ['HATS_TRANSCRIPT']     # the copy of the session transcript of the solvers agent\n"
    "UU = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')   # identifiers of sessions and of the folder are not printed")
rep(f, "out = ['transcript copy: sessions/" + SID + ".jsonl, %d bytes, sha256 %s' % (os.path.getsize(FN), h.hexdigest()),",
    "out = ['transcript copy: the session transcript of the solvers agent (the name of the file contains the identifier of the session and is not printed), %d bytes, sha256 %s' % (os.path.getsize(FN), h.hexdigest()),")
rep(f, "for ts, i, s in ev: out.append('%s  record %d  %s' % (ts[11:19], i, s))", "for ts, i, s in ev: out.append('%s  record %d  %s' % (ts[11:19], i, UU.sub('[identifier]', s)))")
assert ids(get(f)) == 0; count[f] = n0

# ---------------------------------------------------------------- notes and records
for f in ('CONVENTIONS.md', 'aB-notes.md', 'aG-notes.md'):
    n0 = ids(get(f)); rep(f, '/home/factory-user/.factory/spaces/' + FID + '/docs/', '/home/factory-user/.factory/spaces/[identifier of the folder]/docs/'); assert ids(get(f)) == 0; count[f] = n0
f = 'checks/prepared-solvers-states.md'; n0 = ids(get(f))
rep(f, 'Copy: `sessions/' + SID + '.jsonl`, 33,547,617 bytes,', 'Copy: the session transcript of the solvers agent (`sessions/[identifier of the session].jsonl`), 33,547,617 bytes,'); assert ids(get(f)) == 0; count[f] = n0
f = 'changes-stage5-wording.md'; n0 = ids(get(f))
rep(f, r'\path{sessions/' + SID + '.jsonl}', r'\path{sessions/[identifier of the session].jsonl}'); assert ids(get(f)) == 0; count[f] = n0
f = 'checks/source-errata.src.md'; n0 = ids(get(f))
rep(f, '(a copy is in the shared space of the project, `sessions/' + SID + '.jsonl`)',
    '(a copy is in the shared space of the project: the session transcript of the solvers agent, 33,547,617 bytes, sha256 49bc8486de615958b4b7399f5fc9cb49912b27aaa8fbebea059424fecc8d3c61)'); assert ids(get(f)) == 0; count[f] = n0
L = get(f).split('\n'); row = [l for l in L if 'the session transcript of the solvers agent, 33,547,617 bytes' in l]; assert len(row) == 1 and row[0].startswith('| 55 |')
rep(f, "it has read the lines of its program again that no. 73 describes, and it has run that program on the five tables of its tests of the other program). **Changes of version 10 against version 9**",
    "it has read the lines of its program again that no. 73 describes, and it has run that program on the five tables of its tests of the other program); no. 55 (column \"what is right\": the copy of the transcript is named by its size and its sha256; version 10 named the file, whose name contains the identifier of a session; changed on 10 December 2026 for the public release). Version 11 was written on 19 and 20 November 2026 and is published with stage 8 of the paper for the first time. **Changes of version 10 against version 9**")

# ---------------------------------------------------------------- Appendix J keeps the lines of its files
open(P + 'checks/pinned.txt', 'w').write(
"# checks/pinned.txt : documents of the folder that have a later version there than the one that the paper names.\n"
"# For these the generators of Appendix J (checks/gen_aJ.py, checks/gen_aJ_docs.py) keep the line of the version named:\n"
"# sha256, two spaces, bytes, two spaces, path; the values are those of the manifest and of the table of documents\n"
"# of 20 November 2026.\n"
"6d118020ee00c478d53c85181226a6c383cdf3cf6a4e4ed83739fdf31d9ef619  50903  literature/summary.md\n"
"4ce4947e0bef01bc0a424089f01f20780794bc1aedd21a33fe0fe6ca9ca77815  12443  literature/finite-game-values.md\n"
"b76678362cd2e4f21d8d503364b73abbcef7735ce6a09f3143f63937f8e105c0  65223  literature/credit-and-review.md\n")
# the three lines are those of the generated files of the held build
man = open(P + 'artifacts.sha256').read(); assert 'b76678362cd2e4f21d8d503364b73abbcef7735ce6a09f3143f63937f8e105c0  65223  literature/credit-and-review.md\n' in man
dj = open(P + 'aJ-docs.tex').read()
for p, b, h in (('literature/summary.md', '50{,}903', '6d118020ee00c478d53c85181226a6c383cdf3cf6a4e4ed83739fdf31d9ef619'), ('literature/finite-game-values.md', '12{,}443', '4ce4947e0bef01bc0a424089f01f20780794bc1aedd21a33fe0fe6ca9ca77815'), ('literature/credit-and-review.md', '65{,}223', 'b76678362cd2e4f21d8d503364b73abbcef7735ce6a09f3143f63937f8e105c0')):
    assert '\\path{%s}&%s&\\texttt{%s\\allowbreak %s}' % (p, b, h[:32], h[32:]) in dj, p
f = 'checks/gen_aJ.py'
rep(f, "_f = {}\ndef finfo(rel):\n", "_f = {}\n# documents that have a later version in the folder than the one the paper names keep their line (checks/pinned.txt)\nPIN = {}\nfor _l in open('checks/pinned.txt'):\n    if _l.strip() and not _l.startswith('#'):\n        _h, _b, _p = _l.rstrip('\\n').split('  ', 2); PIN[_p] = (_h, int(_b))\ndef finfo(rel):\n")
rep(f, "        _f[rel] = (h.hexdigest(), os.path.getsize(p))\n    return _f[rel]\n",
    "        _f[rel] = (h.hexdigest(), os.path.getsize(p))\n        if rel in PIN and _f[rel] != PIN[rel]:\n            log('PINNED:', rel, 'has', _f[rel][1], 'bytes and the sha256', _f[rel][0], 'in the folder; the appendix keeps the line of the version it names:', PIN[rel][1], 'bytes,', PIN[rel][0])\n            _f[rel] = PIN[rel]\n    return _f[rel]\n")
f = 'checks/gen_aJ_docs.py'
rep(f, "out=[]\n", "PIN={}\nfor _l in open('checks/pinned.txt'):\n    if _l.strip() and not _l.startswith('#'):\n        _h,_b,_p=_l.rstrip('\\n').split('  ',2); PIN[_p]=(_h,int(_b))\nlater=[]\nout=[]\n")
rep(f, "    h=cur; b=os.path.getsize(S+p)\n", "    h=cur; b=os.path.getsize(S+p)\n    if p in PIN and (h,b)!=PIN[p]:\n        later.append((p,b,h)); h,b=PIN[p]\n")
rep(f, "their hashes are those of the state at the time this table was generated.')\n",
    "their hashes are those of the state at the time this table was generated.')\nNOTE=len(out)-1\n")
rep(f, "out.append('\\\\end{longtable}}')\n",
    "out.append('\\\\end{longtable}}')\n"
    "if later:\n"
    "    words={1:'One document',2:'Two documents',3:'Three documents'}[len(later)]\n"
    "    out[NOTE]+=' %s of the table %s a later version in the folder on that day: %s. For %s the table keeps the size and the sha256 of the version that the paper names, as they were taken on 20 November 2026.'%(words,'has' if len(later)==1 else 'have','; '.join('\\\\path{%s} (now %s bytes, sha256 \\\\texttt{%s\\\\allowbreak %s})'%(p,'{:,}'.format(b).replace(',','{,}'),h[:32],h[32:]) for p,b,h in later),'it' if len(later)==1 else 'them')\n")

# ---------------------------------------------------------------- the table for Lemma S0 (paper/s0-table.md)
f = 'checks/mk_s0_table.py'
rep(f, "the outside search does not use pair-freeness (no passage)", "the search of the earlier repository does not use pair-freeness (no passage)")
rep(f, "**Version 2**; the two changes against version 1 are marked in Sections 3 and 6 (one row corrected, three sentences added), both from Verifier 2's check of stage 2.",
    "**Version 3**. The one change against version 2 (of 19 November 2026), made for stage 8 of the paper: in Section 3, in the row of Claim C2, \"the search of the earlier repository\" stands where version 2 had \"the outside search\". The two changes of version 2 against version 1 are marked in Sections 3 and 6 (one row corrected, three sentences added), both from Verifier 2's check of stage 2.")

# ---------------------------------------------------------------- README.txt
f = 'README.txt'
rep(f, "Stage 7 of 19 November 2026 (stage 6 with four documents that arrived after it worked in). Author: reductions agent of the project.",
    "Stage 8 of 10 December 2026 (stage 7 with Verifier 2's short check of that stage worked in, and with the changes for the\npublic release of the proofs and programs). Author: reductions agent of the project.")
rep(f, "Generated files (do not edit by hand)\n",
    "Where the programs find the files of the project\n"
    "  The programs under checks/ read the files of the project from a copy of its shared folder. Its place is not written\n"
    "  in the sources (the path contains the identifier of the folder); set it in the environment:\n"
    "    HATS_FOLDER      the directory docs/ of the copy, with a slash at the end (all programs that read the folder)\n"
    "    HATS_SPACE       the identifier of the shared space, for the command \"droid space\" (checks/fill_status.py)\n"
    "    HATS_TRANSCRIPT  the copy of the session transcript of the solvers agent (checks/d4search_states_transcript.py)\n"
    "  Since stage 8 no file of this archive names a session, a machine or the folder by its identifier. In the notes and\n"
    "  in the records of earlier stages (changes-stage5-wording.md, diffs/, patches/, checks/prepared-solvers-states.md)\n"
    "  an identifier is replaced by a description in square brackets; nothing else is changed in them. The patches are\n"
    "  records and are not meant to be run again.\n"
    "\n"
    "Generated files (do not edit by hand)\n")
rep(f, "        artifacts-members.sha256 (members of archives).\n",
    "        artifacts-members.sha256 (members of archives). A document that has a later version in the folder than the\n"
    "        one the paper names keeps its line (checks/pinned.txt; the log names each such file).\n")
rep(f, "              X.stage4.diff: against stage 4; X.stage5.diff: against stage 5; X.stage6.diff: against stage 6)",
    "              X.stage4.diff: against stage 4; X.stage5.diff: against stage 5; X.stage6.diff: against stage 6;\n              X.stage7.diff: against stage 7)")
rep(f, "  patches/    the programs that applied the changes of 18 and 19 November to the working copy, each with its list of",
    "  patches/    the programs that applied the changes of 18 to 20 November and of 10 December to the working copy, each with its list of")

for f, s in buf.items(): open(P + f, 'w').write(s)
print('identifiers replaced, by file:'); tot = 0
for f in sorted(count): print('  %-48s %d' % (f, count[f])); tot += count[f]
print('total', tot, 'in', len(count), 'files')
