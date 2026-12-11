#!/usr/bin/env python3
# Fills the five macros at the head of s9-status.tex from the status board as it is now,
# and checks that every sentence that Section 9 quotes from caveat (xi) stands in that file.
import re,sys,json,subprocess,hashlib
SP=__import__('os').environ['HATS_SPACE']
S='/home/factory-user/.factory/spaces/%s/docs/'%SP
P=sys.argv[1] if len(sys.argv)>1 else 's9-status.tex'
d=json.loads(subprocess.run(['droid','space','doc','get',SP,'--path','STATUS.md'],capture_output=True,text=True).stdout)
d=d.get('document',d)
body=d.get('content') or d.get('body') or open(S+'STATUS.md').read()
loc=open(S+'STATUS.md').read()
h=hashlib.sha256(loc.encode()).hexdigest()
if d.get('content') or d.get('body'):
    assert hashlib.sha256(body.encode()).hexdigest()==h,'local copy differs from the server'
ver=d['version']
T=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
D=subprocess.run(['date','-u','+%-d %B %Y'],capture_output=True,text=True).stdout.strip()
i=loc.index('(xi) (added'); j=loc.index('**Current best** (gap to 7/20',i)
cav=loc[i:j]
ch=round(len(cav),-2)
quotes=[
 "A defect in the tree checkers.** Every tree checker used in the chain except Verifier 2's `treechk2` to `treechk6` does part of its arithmetic in 64-bit integers without a limit on the numbers it reads, and accepts a crafted certificate with a false statement",
 "No run of the chain is shown wrong",
 "computed exactly on all 1,306 streams",
 "CLOSED 2026-11-19, 00:17 UTC",
 "the second reading with `treechk6` of 147 streams of Claim C11 and of the 15 files of (T19)",
 "wording corrected by the orchestrator on 2026-11-19, 02:56 UTC",
 "147 of 147; 6,952,187 certificate entries, invalid 0",
 "the 15 files likewise (15 of 15)",
 "a limit of the record that stays; no task is open for it",
 "for 70 of the runs of Claim C11 no checker output of the time is stored: the word VALID was typed into a table",
 "with the same byte count and sha256 and, since 19 November, the complete checker output of the pass of (a) for all 147 streams, which is a rerun and not the run of record",
 "for 975 lines of (T178) no record names the checker of the first pass",
 "(d) the reading of the checkers rule by rule: DONE by the structure agent on 2026-11-19",
 "STILL OPEN under (d): a second agent's reading of the corollaries for `treechk2` to `treechk5`, and a second reader for Proposition T and Lemma 5",
 "not checked by the orchestrator",
 "three defects of `treecheck2p`",
 "only (a) is new",
 "each by the author's side, with no run found affected",
 "published on 19 November, 03:15 and 03:22 UTC",
 "each saying that no stored run is affected",
 'this row said "not yet published" until then',
 "the stated ranges are right as sufficient conditions, but the audit understated the defect: the reductions agent's C++ checkers accept a false bound already from about twice the stated limit of W",
 "no run is touched (W at most 8,256 in the streams)",
 "the level-5 engine treats an empty or cut list as a shorter list, and the acceptance chain accepts such logs when the meta file carries the hash of the right list",
 "for every engine run of record the numbers of list members and of roots in the logs were compared with the list by the solvers agent and, with its own scripts, by the structure agent (every engine log of the 540 archives of the runs, 1,742 logs; for runs K and J all 281 logs, with the values of all 131,434 root lines), and are equal",
 "the level-4 list build at the floor 4750 was not made by the published search program",
 "the comparison of the recorded set of run K with the expected set would not have shown a list read short, so what excludes a short reading for runs K and J is the comparison of every log with the list file",
 "no audit of integer ranges exists",
 "by its author's account",
 "both programs trust the content of the table file given to them",
 "the addendum has no second reader",
]
bad=[q for q in quotes if q not in cav]
for q in bad: print('QUOTE NOT IN CAVEAT (xi):',q)
t=open(P).read()
sh=r'\allowbreak '.join(h[k:k+8] for k in range(0,64,8))
for name,val in (('STV',str(ver)),('STT',T),('STD',D),('STSHA',r'\sha{%s}'%sh),('STCH',f"{ch:,}".replace(',','{,}'))):
    t,n=re.subn(r'\\newcommand\{\\%s\}\{.*\}'%name, lambda m:r'\newcommand{\%s}{%s}'%(name,val), t, count=1)
    assert n==1,name
open(P,'w').write(t)
print('STATUS.md version',ver,'read',D,T,'sha256',h,'caveat (xi) characters',len(cav),'->',ch,'; quotes checked',len(quotes),'missing',len(bad))
sys.exit(1 if bad else 0)
