import re,sys,os,zipfile,hashlib
P='/home/factory-user/work/hats/paper/'
S='/home/factory-user/.factory/spaces/[identifier of the folder]/docs/'
def rep(f,old,new,cnt=1):
    s=open(P+f).read()
    assert s.count(old)==cnt,(f,old[:70],s.count(old))
    s=s.replace(old,new)
    open(P+f,'w').write(s)
zp=S+'designs/tests/treecheck2p-W-range-pass2.zip'
names=zipfile.ZipFile(zp).namelist()
def mem(n):
    c=[x for x in names if x.split('/')[-1]==n]; assert len(c)==1,(n,c); return c[0]
zsize=os.path.getsize(zp); zsha=hashlib.sha256(open(zp,'rb').read()).hexdigest()
assert zsize==171869 and zsha=='ce86b39ed1e14ca2eb4cad450c33705a081a1efba47dd051e649b677b82fb9ab'
psize=os.path.getsize(S+'designs/treecheck2p-W-range-pass2.md'); assert psize==13292
dsize=os.path.getsize(S+'designs/integer-ranges.md'); assert dsize==48124
dz=S+'designs/tests/integer-ranges.zip'; dzsize=os.path.getsize(dz); dzsha=hashlib.sha256(open(dz,'rb').read()).hexdigest()
print('integer-ranges.zip',dzsize,dzsha)
def tt(h): return h[:32]+r'\allowbreak '+h[32:]
def num(n): return '{:,}'.format(n).replace(',','{,}')

PASS=r'''\file{designs/treecheck2p-W-range-pass2.md}'''
# ---------- Section 7, Claim C12
rep('s7-claims.tex',
r'''\textbf{Open when this draft was closed:} a second pass of the designs agent with a stricter scanner, and the second part of the structure agent's reading of the two checkers (against the written rules, rule by rule).''',
r'''The designs agent then made a second pass over all 1{,}306 streams with a stricter scanner of its own, which compares every line and every entry with the five kinds of entries that the generator writes (19 November 2026): 1{,}306 of 1{,}306 streams have the byte count and the sha256 of the build; they have 426{,}822{,}588 lines and 11{,}658{,}304 entries (217{,}660 inner nodes, 11{,}439{,}961 leaves with a certificate, 683 leaves of rule (P), none of rule (R)); and all 31 counters of deviations are 0 in every stream, among them an entry with a scale line beside another rule line, an entry with two scale lines, and a weight given twice. So the statement that no entry has a scale line together with another rule line is counted directly on the bytes by two programs, Verifier 2's and this one. The scanner of the second pass is a program of its author that nobody else has read; the orchestrator computed its totals again from its table. \textbf{Open when this stage was closed:} the second part of the structure agent's reading of the two checkers (against the written rules, rule by rule).''')
# ---------- Section 9
rep('s9-status.tex',
r'''its author excludes it by a count of lines together with a record of Verifier 2's checker, and announces a second pass that counts it directly.''',
r'''its author excluded it by a count of lines together with a record of Verifier 2's checker, and then counted it directly in a second pass over all 1{,}306 streams with a stricter scanner (19 November 2026): 0, as are all 31 counters of deviations of that pass, among them entries with two scale lines and weights given twice (1{,}306 of 1{,}306 streams with the byte count and the sha256 of the build; 11{,}658{,}304 entries; the scanner is its author's program and was read by nobody else; the orchestrator computed the totals again from the table of the pass).''')
rep('s9-status.tex',
r'''\textbf{Open when this stage was closed:} the second pass of the designs agent over the 1{,}306 streams with its strict scanner; the second part of the structure agent's reading''',
r'''\textbf{Open when this stage was closed:} the second part of the structure agent's reading''')
rep('s9-status.tex',
r'''25 such cases for the reductions agent's programs and nine findings of this kind for the designs agent's.''',
r'''25 such cases for the reductions agent's programs and ten findings of this kind for the designs agent's (the tenth was found by the second reader of its audit, the solvers agent: with one of several malformed thresholds on its command line, the program that closes the nodes of type B and the twisted nodes reports every node closed at once, with its line of success; the commands of the two runs of record give no threshold).''')
# ---------- Appendix G
rep('aG-trees.tex',
r'''its report does not say whether its strict scanner refuses leading zeros.''',
r'''its report on these streams does not say whether its strict scanner refuses leading zeros. By its page on the second pass over the 1{,}306 streams (19 November 2026) that scanner counts a number with a sign, with a leading zero or of $2^{63}$ or more as a line off its form; that pass found no such line in the 1{,}306 streams, and it does not cover the 147 streams and the 15 files.''')
rep('aG-trees.tex',
r'''Repeated weights were not counted by the scan of the designs agent; its second pass is to count them.''',
r'''Repeated weights were not counted by the first scan of the designs agent. Its second pass (19 November 2026, '''+PASS+r''') counts them: in the 1{,}306 streams no direction and sign has two weight lines in an entry, and no pattern stands twice in a weight line. By the same page \file{treecheck2p} keeps the weights of an entry in the order read and uses the value read last if one is given twice; the table that results is then tested as a certificate, so that a repeated weight cannot make it accept a table that is not a certificate (its author, from the source).''')
rep('aG-trees.tex',
r'''Outstanding when this draft was closed: a second pass of the designs agent with a strict scanner that counts entries with two rule lines directly (announced as \file{designs/treecheck2p-W-range-pass2.md}).''',
r'''The second pass of the designs agent, with a strict scanner that counts entries with two rule lines directly, ended on 19 November 2026 ('''+PASS+r'''): 1{,}306 of 1{,}306 streams, written again by the generator of the build, have the byte count and the sha256 of the record of the build; they have 426{,}822{,}588 lines and 11{,}658{,}304 entries, each of exactly one kind (217{,}660 inner nodes, 11{,}439{,}961 leaves of rule (D), 683 leaves of rule (P), no leaf of rule (R) and no complete partition); all 31 counters of deviations are 0 in every stream; and the first pass is confirmed root by root. So the statement that no entry of the 1{,}306 streams has a scale line together with another rule line is counted directly on the bytes by a second program, beside the scan of Verifier 2. That program is its author's and has been read by nobody else; the orchestrator computed the totals and the sum of the counters again from its table. The pass checks no rule.''')
# typeB paragraph
rep('aG-trees.tex',
r'''Its line of success is also printed for a range that selects no node, so that the evidence of its runs is the lines of the 384 and of the 128 nodes in its stored outputs (Appendix~\ref{app:J}). By the statement of its author, nobody else has read this program.''',
r'''Its line of success is also printed for a range that selects no node, so that the evidence of its runs is the lines of the 384 and of the 128 nodes in its stored outputs (Appendix~\ref{app:J}). It does not test the threshold of its command line: with a denominator of 0 or below it reports every node closed at once, with its line of success (found by the second reader, confirmed and widened by the author in version 3 of the audit, 19 November 2026); the commands of the two runs of record give no threshold, so that the program used 4725. When the audit was written its author stated that nobody else had read this program; on 19 November 2026 the solvers agent read it and its bound routine completely as a second reader of the audit and repeated both runs (Appendix~\ref{app:J}; it did not check the mathematics of the bound).''')
rep('aG-trees.tex',
r'''\file{designs/integer-ranges.md}, version 1 of 18 November 2026 (38{,}847 bytes, sha256 \sha{cc0c7264}), with \file{designs/tests/integer-ranges.zip} (\sha{fb3237ca}).''',
r'''\file{designs/integer-ranges.md}, read in version 1 of 18 November 2026 (38{,}847 bytes, sha256 \sha{cc0c7264}), with \file{designs/tests/integer-ranges.zip}; the file in the folder is version 3 of 19 November 2026 ('''+num(dsize)+r''' bytes, sha256 \sha{247fa7aa}), which by its head adds to version 1 the results of the passes over the streams of Claim~\ref{C:trees4725}, a section with the answers to the five remarks of its second reader, and one finding on the threshold of the program for the nodes of type B (Table~\ref{tab:G:sources} has the present sizes and hashes). The second pass over the 1{,}306 streams: '''+PASS+r''', version 1 of 19 November 2026, with \file{designs/tests/treecheck2p-W-range-pass2.zip}.''')
rep('aG-trees.tex',
r'''\path{designs/integer-ranges.md}&2&40{,}357&\texttt{6797e5d036d397b37ae24fa2bec87fa8\allowbreak ee117adb87a30932c9afc574b68df1bf}\\
\path{designs/tests/integer-ranges.zip}&&14{,}783&\texttt{fb3237ca9516840f6341f25f838f8194\allowbreak 008e4d4fcac244c0b688816ffe406921}\\''',
r'''\path{designs/integer-ranges.md}&3&'''+num(dsize)+r'''&\texttt{'''+tt('247fa7aa2ca9e4cd5981842d2354bb1df813bf510c6dc38994b71b590bb786fb')+r'''}\\
\path{designs/tests/integer-ranges.zip}&&'''+num(dzsize)+r'''&\texttt{'''+tt(dzsha)+r'''}\\
\path{designs/treecheck2p-W-range-pass2.md}&1&'''+num(psize)+r'''&\texttt{'''+tt('5f2548cc74dbcdb568e874067ff2099cecc2b6e18f576e9accc9fdceb123966a')+r'''}\\
\path{designs/tests/treecheck2p-W-range-pass2.zip}&&'''+num(zsize)+r'''&\texttt{'''+tt(zsha)+r'''}\\''')
# ---------- Section 7, Claim C10
rep('s7-claims.tex',
r'''repeated both runs on 19 November 2026 with the same lines and confirmed that the one table of 32-bit integers of the program cannot wrap with the 32 rounds of the runs; it did not check the mathematics of the bound that the program uses).''',
r'''repeated both runs on 19 November 2026 with the same lines and confirmed that the one table of 32-bit integers of the program cannot wrap with the 32 rounds of the runs; it did not check the mathematics of the bound that the program uses. The same reader found that the program does not test the threshold of its command line and reports every node closed, with its line of success, for a threshold with the denominator 0; the commands of the two runs of record give no threshold, the stored output of the 128 twisted nodes begins with the line ``threshold 4725/1'', and the stored output of the 384 nodes, which by its author was written by an earlier state of the source, has no such line, so that for the 384 nodes the threshold is shown by the command of record and by the two repetitions with the published source).''')
# ---------- Appendix J, Claim C10 (template 3)
rep('checks/aJ-tpl-3.tex',
r'''The commands of record give no threshold, and the stored output of the twisted nodes prints ``threshold 4725/1''.''',
r'''The commands of record give no threshold, and the stored output of the twisted nodes prints ``threshold 4725/1''. \emph{Version 3 of the audit} (19 November; its Section 8 and its finding (D10)): its author checked the five remarks and finds all five right, none touching a run of record. The second is widened: \texttt{typeB} reads the two words of the threshold without a test; with the words \texttt{4725 0}, \texttt{4725 -1}, \texttt{-1 -1} or \texttt{0 0} every node is closed at round 0, with the line of success and the exit status 0, and a numerator without a denominator is ignored without a message. For the runs of record, by that audit: the commands give no threshold, so that the default 4725/1 was used; the stored output of the twisted family begins with ``threshold 4725/1; rounds 32; branching rule 1''; the stored \texttt{typeB\_r32.out} ``was written by the earlier state of the source, which printed no such line'', and the run of 18 November with the published source begins with that line and has the same 384 lines \texttt{NODE}. Read for this appendix in the members of Table~\ref{tab:J:C10}: the two commands of \texttt{BUILD.txt} are \texttt{./typeB 32 4 0 384 400000 1 1} and \texttt{FAMILY=T ./typeB 32 4 0 128 400000 1 1}, without words for a threshold; the first line of \texttt{twisted\_r32.out} is the line quoted; \texttt{typeB\_r32.out} has no line that begins with the word \texttt{threshold}. So the stored output of the 384 nodes is not an output of the published source; what stands for it is the command of record, the repetition by the author and the repetition by the second reader, each with the published source and each with the same 384 lines \texttt{NODE}.''')
# ---------- Appendix J, Claim C12 (template 4)
rep('checks/aJ-tpl-4.tex',
r'''A second pass with a stricter scanner is announced as the page \path{designs/treecheck2p-W-range-pass2.md}.''',
r'''The second pass with the stricter scanner \texttt{wscan2} ended on 19 November (\path{designs/treecheck2p-W-range-pass2.md}; from 00:10 to 01:22 UTC, 4{,}345 s of wall-clock time with four pipes at a time on the machine of the designs agent; the times of the 1{,}306 pipes add up to 17{,}370 s). All 1{,}306 streams were written again by the generator of the build (the binary of the build) and read by \texttt{wscan2}, which compares every line and every entry with the five kinds of entries that the generator writes and checks no rule. Fields of its logs and of its table (\texttt{wscan2\_all.log}, \texttt{pass2\_summary.log}, \texttt{pass2\_table.tsv}): 1{,}306 of 1{,}306 streams with the byte count and the sha256 of \texttt{ladder.tsv} (212{,}122{,}343{,}009 bytes); exit status 0 of generator and scanner for all; 426{,}822{,}588 lines; 11{,}658{,}304 entries, namely 217{,}660 inner nodes, 11{,}439{,}961 leaves of rule (D) and 683 leaves of rule (P), with 0 complete partitions and 0 leaves of rule (R), and the sum holds stream by stream; 368{,}967{,}754 weight lines with 32{,}957{,}966{,}743 weights; the 31 counters of deviations all 0 in all streams (among them: an entry with a line \texttt{W} and another rule line; two lines \texttt{W}; a line off its form, which includes a number with a leading zero or of $2^{63}$ or more; an identifier out of order; a block string in two entries; a weight given twice); largest $W$ 8{,}256, largest weight 8{,}256, at most 13 blocks at an entry with a scale, largest $126\cdot2^kW$ 2{,}064{,}642{,}048; and the values of the first pass confirmed for 1{,}306 of 1{,}306 roots. The scanner is a program of its author that nobody else has read; its test, by its author, is that it reports a deviation in 29 of 29 changed streams and none in the base stream. The orchestrator parsed the table of the pass and found these totals and 0 for the sum of the counters (status log, 19 November, 01:28 UTC).''')
rep('checks/aJ-tpl-4.tex',
r'''Not in the folder: the page \path{designs/treecheck2p-W-range-pass2.md} on the second pass of the designs agent; version 2 of \path{designs/treecheck2p-W-range.md}, with the pass over the streams of Claim~\ref{C:trees4725}. The generator of this appendix stops with a message if the first of these two is in the folder.''',
r'''In the folder since 19 November: version 2 of \path{designs/treecheck2p-W-range.md}, with the pass over the streams of Claim~\ref{C:trees4725} (Section~\ref{sec:J:C11}), and the page \path{designs/treecheck2p-W-range-pass2.md} on the second pass of the designs agent over the 1{,}306 streams (the item before the last).''')
rep('checks/aJ-tpl-4.tex',
r'''M designs/tests/treecheck2p-W-range.zip :: records.log | the records of the build against the table of the packet, root by root''',
r'''M designs/tests/treecheck2p-W-range.zip :: records.log | the records of the build against the table of the packet, root by root
F designs/treecheck2p-W-range-pass2.md | designs agent, 19 November: the second pass over the 1{,}306 streams with the strict scanner
F designs/tests/treecheck2p-W-range-pass2.zip | scanner, driver, logs and tables of that pass
M designs/tests/treecheck2p-W-range-pass2.zip :: '''+mem('wscan2_all.log')+r''' | the log of the pass
M designs/tests/treecheck2p-W-range-pass2.zip :: '''+mem('pass2_summary.log')+r''' | the totals by family and the 31 counters
M designs/tests/treecheck2p-W-range-pass2.zip :: '''+mem('pass2_table.tsv')+r''' | one line for each root''')
# ---------- generator: the guard on the absent report
rep('checks/gen_aJ.py',"    rep = ['designs/treecheck2p-W-range-pass2.md']","    rep = []")
# ---------- sources list
s=open(P+'checks/paper_sources.txt').read()
for p in ('designs/treecheck2p-W-range-pass2.md',):
    assert p not in s
    s+='0'*64+' 0 '+p+'\n'
open(P+'checks/paper_sources.txt','w').write(s)
print('ok')
