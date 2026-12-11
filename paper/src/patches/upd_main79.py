#!/usr/bin/env python3
# upd_main79.py : the designs agent's reading of stage 4 (designs/paper-stage4-reading.md, 60d27d70...ec5e), items 2 to 10 and
# Section 4 (item 1 was worked in by upd70); the corrected point (a) of row 46 of STATUS.md; the paragraph of Appendix J on its readers.
import re, hashlib, os, zipfile
P = '/home/factory-user/work/hats/paper/'
S = '/home/factory-user/.factory/spaces/[identifier of the folder]/docs/'
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
def rep(f, old, new, cnt=1):
    s = get(f); n = s.count(old)
    assert n == cnt, (f, n, cnt, old[:90])
    buf[f] = s.replace(old, new)
def sha(p): return hashlib.sha256(open(S + p, 'rb').read()).hexdigest()
def size(p): return '{:,}'.format(os.path.getsize(S + p)).replace(',', '{,}')
assert sha('designs/paper-stage4-reading.md') == '60d27d702792f80a185c597f4846187c9dd8c1e0be4d7731df66a630b3cbec5e'
assert sha('designs/tests/paper-stage4-reading.zip') == 'dd85d99074310ab38ecfb159ec6a9afeb3eb164d234477a9441fa20e8c1340e6'
D = re.sub(r'\s+', ' ', open(S + 'designs/paper-stage4-reading.md').read())
for q in ['All 323 rows with a sha256 in the tables of the four claims agree with the shared folder in byte count and sha256',
          'Of 250 quotations in the texts I read, 249 are in the folder word for word', 'so this is not a check by a second agent',
          'Nine items are sentences that are not right as worded, some of them in several places, and one item is a gap in a paragraph',
          'No script read these outputs at the time of the runs; on 18 November their author counted the lines with a program (`runs_fields.py` in `designs/tests/integer-ranges.zip`).',
          '"when it reads no file" in all three places',
          'The designs agent measured the archives under `designs/` and `reductions/class-node-trees-4725.zip`: at most 11 blocks, largest value 230,307,840.',
          '250 streams in 14 zips, largest W 8,256, at most 11 blocks, largest 126·2^k·W 230,307,840',
          'I did not measure `reductions/kindD-closures.zip` or `reductions/kindE-closures.zip`. The value 249,984,000 is the reductions audit\'s value for `kindE-closures.zip`',
          'The 15 files are 13 small ones and the two large files of the pair classes 3 and 4 (459,911,018 and 902,896,933 bytes; all 15 together 1,383,919,253 bytes).',
          'Of the designs agent\'s 38 streams, six are kept as files (5,532,684 bytes); the other 32 and the certificates of Verifier 2\'s passes were streamed and are not stored',
          '| all | 147 | 82 | 65 |', 'The pass wrote all 147 again, the stored ones too.',
          'Seven are of this kind: (D1) to (D6) and (D10).',
          '`./nclose nodes/pair_classes.nodes.txt 4725 1 --line i --rounds 128 --cert OUT`',
          'The exact command lines of these two checker runs are not stored; the README describes them and the logs hold their output',
          'The 15 files are the trees of the 14 pair class nodes and of the node N_3.',
          'In it 4725 is a constant, and the program reads no threshold from its command line.',
          'Called with the two words of the threshold alone it prints its usage line.',
          'For the four stream checkers (`treecheck2` in three versions, `treecheck2p`) the sentence holds when they are called with an option and without a file']:
    assert q in D, q
z = zipfile.ZipFile(S + 'designs/tests/paper-stage4-reading.zip')
t = z.read('paper-stage4-reading/tc_nofile.log').decode()
assert '--- ./treecheck 4725 1\nusage: treecheck TAUNUM TAUDEN [--roots NODEFILE] FILE...\nexit 1' in t
z2 = zipfile.ZipFile(S + 'designs/tests/universal-node-trees-v2.zip')
assert 'roots: 15 nodes expected' in z2.read('universal-node-trees-v2/logs/check15.out').decode()
assert 'roots: 5 nodes expected' in z2.read('universal-node-trees-v2/logs/check_uv.out').decode()
rd = z2.read('universal-node-trees-v2/README.txt').decode().split('\n')
assert './nclose nodes/pair_classes.nodes.txt 4725 1 --line 3 --rounds 128 --cert OUT' in rd[98] and '(input of treecheck --roots)' in rd[21] and 'with --roots: 15 valid' in rd[72]
ST = open(S + 'STATUS.md').read()
assert hashlib.sha256(ST.encode()).hexdigest().startswith('4247dba8')
QA = "the second reading with `treechk6` of 147 streams of Claim C11 and of the 15 files of (T19)"
assert QA in ST and 'wording corrected by the orchestrator on 2026-11-19, 02:56 UTC' in ST

# ================================================================== Appendix J, template 3 (Claims C8 to C10)
F = 'checks/aJ-tpl-3.tex'
rep(F, r"""called without a file it prints ``files 0'' and ``RESULT: ALL FILES VALID'' with the exit status 0, it skips a file that it cannot open without a message,""",
r"""when it reads no file it prints ``files 0'' and ``RESULT: ALL FILES VALID'' with the exit status 0 (this is the case when no file that is named can be opened, or when no file is named and its list of expected roots is empty or cannot be read; called with the two words of the threshold alone it prints its usage line and ends with the exit status 1: tests of its author of 19 November, \path{designs/paper-stage4-reading.md}, item 3, with the log \texttt{tc\_nofile.log} of Table~\ref{tab:J:C10}), it skips a file that it cannot open without a message,""")
rep(F, r"""No script read these outputs; their author counted the lines on 18 November.""",
r"""No script read these outputs at the time of the runs; on 18 November their author counted the lines with a program (\texttt{runs\_fields.py}, with its log \texttt{runs\_fields.log}, in \path{designs/tests/integer-ranges.zip}).""")
rep(F, r"""the threshold, before a constant 4725, became two optional words that are printed in a new first line;""",
r"""the threshold, before a constant 4725, became two optional words that are printed in a new first line (so that the state that wrote the stored file could read no threshold from its command line);""")
rep(F, r"""M designs/tests/claim-C10-evidence.zip :: certs34.log | \texttt{treecheck} on the two certificates of the classes (iii) and (iv)
""",
r"""M designs/tests/claim-C10-evidence.zip :: certs34.log | \texttt{treecheck} on the two certificates of the classes (iii) and (iv)
F designs/paper-stage4-reading.md | designs agent: its reading of the fourth stage of this paper (Sections~\ref{sec:J:C9} to~\ref{sec:J:C12}) against its files, 19 November
F designs/tests/paper-stage4-reading.zip | scripts and logs of that reading
M designs/tests/paper-stage4-reading.zip :: paper-stage4-reading/tc_nofile.log | \texttt{treecheck} in six calls in which it reads no file
M designs/tests/paper-stage4-reading.zip :: paper-stage4-reading/stored147.log | which of the 147 streams of its generator for Claim~\ref{C:trees4725} are stored as files
M designs/tests/paper-stage4-reading.zip :: paper-stage4-reading/cmds.log | the lines of its documents with the commands of statement (T19)
""")

# ================================================================== Appendix J, template 4 (Claims C11 to C13)
F = 'checks/aJ-tpl-4.tex'
rep(F, r"""The audit of the reductions agent's programs and the designs agent measured the same archives again, with the number of blocks: at most 11 blocks at a leaf, and the largest value of $126\cdot2^k\cdot W$ over the leaves is 249{,}984{,}000 (Part A, Section 4, first table; \path{designs/treecheck2p-W-range.md}, Sections 3.5 and 8.3).""",
r"""The audit of the reductions agent's programs measured the same archives again, with the number of blocks: at most 11 blocks at a leaf, and the largest value of $126\cdot2^k\cdot W$ over the leaves is 249{,}984{,}000 (Part A, Section 4, first table; by the designs agent this is the value of that audit for \path{reductions/kindE-closures.zip}). The designs agent measured the archives under \path{designs/} (250 streams in 14 archives) and \path{reductions/class-node-trees-4725.zip}: largest $W$ 8{,}256, at most 11 blocks, largest value of $126\cdot2^k\cdot W$ 230{,}307{,}840 (\path{designs/treecheck2p-W-range.md}, Sections 3.5 and 8.3; \path{designs/paper-stage4-reading.md}, item 4, by which it did not measure \path{reductions/kindD-closures.zip} and \path{reductions/kindE-closures.zip}).""")
rep(F, r"""\texttt{treecheck} took 1 minute 51 seconds for the 15 small files.""",
r"""\texttt{treecheck} took 1 minute 51 seconds for the 15 files of the pair class nodes and of $N_3$ (13 small files and the two files of the pair classes 3 and 4, with 459{,}911{,}018 and 902{,}896{,}933 bytes; 1{,}383{,}919{,}253 bytes in all).""")
rep(F, r"""The designs agent's 38 streams and the certificates of Verifier 2's passes were streamed and are not stored; \texttt{table38.tsv} keeps the byte count and the sha256 of each of the 38.""",
r"""Of the designs agent's 38 streams, six are kept as files (5{,}532{,}684 bytes; directory \texttt{trees/} of \path{designs/tests/kindD-ruleR.zip}); the other 32 and the certificates of Verifier 2's passes were streamed and are not stored; \texttt{table38.tsv} keeps the byte count and the sha256 of each of the 38.""")
rep(F, r"""prints its result line with the exit status 0 when it is called without a file, and drops the test of the root without a message when its list of roots is empty or cannot be read (\path{designs/appendixG-reading.md}, finding 3; tests of their author).""",
r"""prints its result line with the exit status 0 when it reads no file, and drops the test of the root without a message when its list of roots is empty or cannot be read (\path{designs/appendixG-reading.md}, finding 3; tests of their author; the cases in which a checker reads no file are in Section~\ref{sec:J:C10}, paragraph ``Checkers'', and in Appendix~\ref{app:G}, item (L5)).""")
rep(F, r"""\paragraph{Commands} (\path{designs/paper-trees.md}, Sections 4.1, 4.3 and 4.4; the files \texttt{README.txt} of \path{reductions/class-node-trees-4725.zip} and \path{reductions/kindE-closures.zip}; \path{reductions/corollary-S8E.md}, Section 6).""",
r"""\paragraph{Commands} (\path{designs/paper-trees.md}, Sections 4.1, 4.3 and 4.4; for the first line, the file \texttt{README.txt} of \path{designs/tests/universal-node-trees-v2.zip}; the files \texttt{README.txt} of \path{reductions/class-node-trees-4725.zip} and \path{reductions/kindE-closures.zip}; \path{reductions/corollary-S8E.md}, Section 6).""")
rep(F, r"""designs agent, (T19):   ./nclose nodes/uv_classes.nodes.txt 4725 1 --line i --rounds 128 --cert PREFIX
                        treecheck2 4725 1 FILE...
""",
r"""designs agent, (T19):   ./nclose nodes/pair_classes.nodes.txt 4725 1 --line i --rounds 128 --cert OUT
                        ./nclose nodes/uv_classes.nodes.txt 4725 1 --line i --rounds 128 --cert PREFIX
                        treecheck2 4725 1 FILE...
""")
rep(F, r"""in certificate mode with rule (R) the generator runs with \texttt{PBBRULER=1}.""",
r"""in certificate mode with rule (R) the generator runs with \texttt{PBBRULER=1}.

\noindent\emph{The commands of statement (T19)} (\path{designs/paper-stage4-reading.md}, item 9, with its log \texttt{cmds.log}, Table~\ref{tab:J:C10}; the members named here were read for this appendix). The first line of the block is the generator line of the 14 pair class nodes; the fourth stage of this paper did not have it. It is from lines 99, 100 and 110 of the file \texttt{README.txt} of \path{designs/tests/universal-node-trees-v2.zip}; the node $N_3$ has a node file of its own. The exact command lines of the two checker runs of record of (T19) are not stored: the README describes the runs, and the logs hold their output. The run on the 15 files was made with \texttt{treecheck} and the option \texttt{--roots} with the list \texttt{nodes/roots15.txt} (lines 22 and 73 of the README); its stored output \texttt{logs/check15.out} has the line ``roots: 15 nodes expected''. The run of \texttt{treecheck2} on the 5 files of the UV class nodes had that option as well: its stored output \texttt{logs/check\_uv.out} has ``roots: 5 nodes expected''. The third line of the block, which is that of \path{designs/paper-trees.md}, Section 4.1, lacks the option.""")

# ================================================================== Appendix J, template 0: who has read the appendix
F = 'checks/aJ-tpl-0.tex'
s = get(F)
if not s.endswith('\n'): s += '\n'
s += r"""
\paragraph{Who has read this appendix} (the appendix as it stood in the fourth stage of this paper; reports of 19 November). Three reports compare the appendix with the folder and with the files of their authors. None of them is a check of a program. Verifier 2, in its check of the fourth stage (\path{verification2/paper-stage4-check.md}, Section 7), computed the tables again: of the file tables ``164 rows of files or groups and 416 rows of archive members'', of which ``All 580 are right'', and of the table of the internal documents ``127 rows; 126 equal the folder'', the other being the row of \path{solvers/integer-ranges.md}, which a later version had replaced in the folder. It held the sentences that name its own reports against those reports, and it did not check the commands, the machines and the times of other agents. The solvers agent read Sections~\ref{sec:J:C1} to~\ref{sec:J:C7} against its files (\path{solvers/paper-stage4-reading.md}): all 233 rows of the file tables of these sections equal the folder; in its words ``No number of a run, no count and no hash in the parts I read is wrong''; and it has six points on sentences, among them an error of its own audit, which this appendix had quoted, on the runs of 11 November behind Claim~\ref{C:H4} (Section~\ref{sec:J:C1}) and the times of its list builds (Section~\ref{sec:J:C3}). The designs agent read Sections~\ref{sec:J:C9} to~\ref{sec:J:C12} against its files (\path{designs/paper-stage4-reading.md}): ``All 323 rows with a sha256 in the tables of the four claims agree with the shared folder in byte count and sha256''; of 250 quotations 249 are in the folder word for word, and the other is from a file that was replaced, as the text says; and it has ten items, nine sentences that were not right as worded and one gap in the commands of statement (T19). The present state of the appendix answers the six points and the ten items. The last two reports are readings by the authors of the programs; of its own the designs agent says ``this is not a check by a second agent''. What each report did not read is stated in it.
"""
buf[F] = s

# ================================================================== Section 7, Claim C11
F = 's7-claims.tex'
rep(F, r"""Of the streams that were checked as they were produced and are not stored, two sets have been written again and measured: the 14 streams of (T14) (largest scale 8{,}256, at most 11 blocks) and the 147 streams of the designs agent's generator for this claim (largest scale 8{,}256, at most 13 blocks at a certificate entry).""",
r"""Two sets of streams that were checked as they were produced have been written again and measured: the 14 streams of (T14) (largest scale 8{,}256, at most 11 blocks) and the 147 streams of the designs agent's generator for this claim, of which 65 are not stored (largest scale 8{,}256, at most 13 blocks at a certificate entry).""")

# ================================================================== Section 9
F = 's9-status.tex'
rep(F, r"""and ten findings of this kind for the designs agent's (the tenth was found by the second reader of its audit,""",
r"""and ten findings on degenerate options and inputs for the designs agent's, seven of them of this kind (the tenth, which is one of the seven, was found by the second reader of its audit,""")
rep(F, r"""prints its line of success, with the exit status 0, when it is called without a file, and drops the test of the root""",
r"""prints its line of success, with the exit status 0, when it reads no file, and drops the test of the root""")
rep(F, r"""Of the certificates that were checked as they were produced and are not stored, four sets have been produced again and measured, each stream with the byte count and the sha256 that were recorded at the time:""",
r"""Four sets of certificates that were checked as they were produced have been produced again and measured, each stream with the byte count and the sha256 that were recorded at the time:""")
rep(F, r"""and the 147 streams of the designs agent's generator for the same claim. The largest scale is 8{,}256 in each set.""",
r"""and the 147 streams of the designs agent's generator for the same claim (of these 147, 82 are also stored as files and 65 are not). The largest scale is 8{,}256 in each set.""")
rep(F, r"""The 147 streams of the designs agent's generator for Claim~\ref{C:trees4725} that are not stored were written again on the designs agent's machine,""",
r"""The 147 streams of the designs agent's generator for Claim~\ref{C:trees4725} (65 of them are not stored) were written again on the designs agent's machine,""")
rep(F, r"""it also closed the 15 files of the pair class nodes of statement (T19) (report of the designs agent of 19 November 2026;""",
r"""it also closed the 15 files of statement (T19) with the trees of the 14 pair class nodes and of the node $N_3$ (report of the designs agent of 19 November 2026;""")
rep(F, r"""the designs agent's pass over the 147 streams of its generator for Claim~\ref{C:trees4725} that are not stored, with the measurement""",
r"""the designs agent's pass over the 147 streams of its generator for Claim~\ref{C:trees4725} (65 of them are not stored), with the measurement""")
rep(F, r"""it is ``the second reading with \texttt{treechk6} of the 147 streams of Claim C11 that are not stored and of the 15 files of the pair class nodes of (T19)'', with the result""",
r"""it is ``the second reading with \texttt{treechk6} of 147 streams of Claim C11 and of the 15 files of (T19)'' (the orchestrator corrected these words on 19 November 2026 at 02:56 UTC, after the designs agent's reading of the fourth stage of this paper; the fourth stage quoted the earlier words, ``the 147 streams of Claim C11 that are not stored'' and ``the 15 files of the pair class nodes of (T19)''; by that reading 82 of the 147 streams are stored as files and 65 are not, and the 15 files are the trees of the 14 pair class nodes and of the node $N_3$), with the result""")
rep(F, r"""in its words ``It is not a check by a second agent'', and it did not check the mathematics of the theorems of the appendix); the solvers agent's reading""",
r"""in its words ``It is not a check by a second agent'', and it did not check the mathematics of the theorems of the appendix), and, since 19 November 2026, its reading of the fourth stage of this paper, \file{designs/paper-stage4-reading.md} (\sha{60d27d70\ldots ec5e}; Sections~\ref{sec:J:C9} to~\ref{sec:J:C12}, the same claims in Section~\ref{sec:claims}, and the sentences of Appendix~\ref{app:E} and of this section that name its programs; ``this is not a check by a second agent''; all 323 rows of the file tables agree with the folder, and its ten items on sentences are answered in the present stage); the solvers agent's reading""")

# ================================================================== Appendix G
F = 'aG-trees.tex'
rep(F, r"""the streams of the designs agent's generator for Claim~\ref{C:trees4725} that are not stored. Its author wrote all 147 streams""",
r"""the streams of the designs agent's generator for Claim~\ref{C:trees4725}, of which 82 are stored as files and 65 are not. Its author wrote all 147 streams""")
rep(F, r"""\emph{A line of success without work.} Each of the five programs, called without a file, prints \texttt{files 0} and its result line \texttt{RESULT: ALL FILES VALID} with the exit status 0. \file{treecheck} also skips a file that it cannot open, without a message; the other four count such a file and fail.""",
r"""\emph{A line of success without work.} Each of the five programs prints \texttt{files 0} and its result line \texttt{RESULT: ALL FILES VALID} with the exit status 0 when it reads no file: the four stream checkers when they are called with an option and without a file, and \file{treecheck} when no file that is named can be opened, or when no file is named and its list of expected roots is empty or cannot be read. (Called with the two words of the threshold alone, \file{treecheck} prints its usage line and ends with the exit status 1; the fourth stage of this paper said of all five ``called without a file''. The cases are from tests of the author of 19 November 2026, \file{designs/paper-stage4-reading.md}, item 3.) \file{treecheck} skips a file that it cannot open, without a message; the other four count such a file and fail.""")
old = r"""\path{designs/appendixG-reading.md}&1&36{,}598&\texttt{39e5682b613ad19e27cb4f4e66f1070a\allowbreak f100a1adfcdcf0b85e1c5b6580d80904}\\
"""
h = sha('designs/paper-stage4-reading.md'); h2 = sha('designs/tests/paper-stage4-reading.zip')
rep(F, old, old + r'\path{designs/paper-stage4-reading.md}&1&%s&\texttt{%s\allowbreak %s}\\' % (size('designs/paper-stage4-reading.md'), h[:32], h[32:]) + '\n'
    + r'\path{designs/tests/paper-stage4-reading.zip}&&%s&\texttt{%s\allowbreak %s}\\' % (size('designs/tests/paper-stage4-reading.zip'), h2[:32], h2[32:]) + '\n')

# ================================================================== fill_status.py: the quotation of point (a)
F = 'checks/fill_status.py'
rep(F, ''' "the second reading with `treechk6` of the 147 streams of Claim C11 that are not stored and of the 15 files of the pair class nodes of (T19)",''',
       ''' "the second reading with `treechk6` of 147 streams of Claim C11 and of the 15 files of (T19)",
 "wording corrected by the orchestrator on 2026-11-19, 02:56 UTC",''')

# ================================================================== lists of sources
F = 'checks/paper_sources.txt'
s = get(F)
for p in ['designs/paper-stage4-reading.md', 'designs/tests/paper-stage4-reading.zip']:
    assert p not in s and os.path.exists(S + p)
    s += '0' * 64 + ' 0 ' + p + '\n'
buf[F] = s
for f, s in buf.items(): open(P + f, 'w').write(s)
print('upd79 written:', ', '.join(sorted(buf)))
