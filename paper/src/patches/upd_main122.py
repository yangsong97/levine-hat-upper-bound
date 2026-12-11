#!/usr/bin/env python3
# upd_main122.py : stage 11, part 1: finding S10-1 of Verifier 2's check of stage 10.  The words "the author", "the author's" and
# "the authors" without "of" after them (bare uses) are replaced where they mean an AI agent and stand outside a quotation: by
# "the reductions agent" where that agent is meant, by the role of another agent where the passage names it, and otherwise by
# "the author of the program" (of the report, of the audit, ...) or by "its author", "that author".  Every place is found by
# checks/bare_author.py and addressed by its key (a hash of the words around it); the program stops unless every bare place of the
# sources is in one of the three lists below.  No place lies inside a numbered statement or a proof (asserted).
# The places that mean the person named on the title page get "of this paper" (those of the box of the title page and of the
# passage on the present stage in Section 9.1 are rewritten in the next patch).
import sys, os
P = '/home/factory-user/work/hats/paper/'
sys.path.insert(0, P + 'checks'); import bare_author as BA
RA = 'the reductions agent'; SA = 'the solvers agent'; ST = 'the structure agent'; LA = 'the literature agent'
AP = 'the author of the program'; APS = 'the author of the programs'
TABLE = {
 # ---- aB-inputs.tex
 '4097c563e9': ST, 'c99a01ee2e': ST, '562f6e184b': 'The solvers agent', '03d73d9fc5': SA, '55cd307b57': 'the author of the report',
 'c3a461ecd8': 'The author of the program', 'daebeae67a': 'that agent', 'ba20cce1fb': AP,
 'a32ce0d156': APS, 'ffd45620fe': APS, '1b056d8785': APS, '90506fed11': APS, '5c732dc5df': SA, '4e576c27b3': APS, 'dbb797a626': APS,
 'e61e03e64f': APS, 'cb319d87e4': 'The author of the programs', '57ca87aafc': APS,
 '4135be1a41': 'the author of the builder', '096ae247d9': 'the author of the builder', 'a40c6485c4': 'the author of the builder',
 '171a2f1cc9': 'the author of the builder', 'b4951791e5': 'that author',
 'a9c1ce3737': LA, 'a3ef7a1cec': 'The literature agent', '03646d54ff': "the literature agent's", 'd42f03bfa7': LA,
 '4374a822d4': "the literature agent's", '973cd49f16': LA, '664b4c1efa': "the literature agent's",
 # ---- aC-search.tex
 'cbe42fd6c8': RA, '63525eee94': AP, '1d69616721': AP, '735ab69628': APS, 'c39364d5dd': APS, '4a19205439': APS, 'e3a7fe7350': APS,
 'a995e7cc81': APS, 'b09dc08a18': APS, '38f76806dd': APS, 'c5b7bbaaac': APS, '02aee2ee3f': APS, '348ed2afda': 'that author',
 'cdf4225d7e': APS, '6c873365c8': APS, '66fae15b64': 'the author of the engine', 'bca9a8daf7': 'that of the author of the engine',
 '29d746b34f': APS, 'f010bdac54': 'The author of the programs', 'cc1b7716a6': APS, 'a7517c9607': APS, '446d0a1098': APS,
 'a1157564da': SA, '170817877c': AP, '1f1f4372f7': AP,
 # ---- aD-topblind.tex
 'f00f0f8355': AP,
 # ---- aE-twotop.tex (the sources and the programs of this appendix are the reductions agent's)
 '4d5f055882': RA + "'s", 'c0409f9fcc': RA + "'s", '9e9fc38d9f': RA + "'s", '8598b436f7': "The reductions agent's", '470541be78': RA + "'s",
 '931a80a611': RA + "'s", '446b73dbce': RA, '8c9410cd8b': RA + "'s", '3d8ad8367b': "The reductions agent's", '5c32800e27': RA + "'s",
 '43662f39ca': RA + "'s", 'ab88394325': RA + "'s", 'd93ce423dc': RA + "'s", '883e2ad870': RA + "'s", 'fbe7075c47': RA + "'s",
 '8011103370': RA, 'e67f02ce8e': RA + "'s", 'c548c4aad4': RA + "'s", 'c3560766bd': RA + "'s",
 # ---- aF1, aF2, aI
 '3153376086': 'that author', '49d5d89bb4': "its author's", '8a4d862509': 'the author of the source',
 '33f162c0d3': 'the author of the archive', '4f82cee2a9': "the structure agent's", '96002a6380': "the structure agent's",
 'cf2fee40ce': RA + "'s",
 # ---- aG-trees.tex
 '10415e4367': RA, 'e91bec3056': RA, '47e918128f': "that agent's", '8a03b85887': RA, '527de6cea1': 'that agent', '0180d2ea99': 'its author',
 '5b305e757e': "that agent's", '453d6ef4a5': RA, 'a0a38ca6c4': AP, '5061fa31e8': 'That author', '9bd78a275e': 'the author of the audit',
 'fcbe6d2127': AP, '66ac1cab47': AP, 'c55d66d1a4': 'The author of the program', 'a18926bdee': AP, 'e8813f36c3': AP, '5fab401914': AP,
 '72442fb2c5': 'their author', '05746b59a4': APS, '2be9c59e1f': 'its author', 'ac1dec474f': "that agent's", '7a8a1bcf0a': 'its author',
 '1dcc23215b': RA, 'aec0fed2c0': 'their author', '15c94fdeb0': "that agent's",
 'e9f9ee82bf': 'The author of the program',
 # ---- s10-repro.tex, s11-credit.tex
 '49eb5af5b5': 'the author of this paper', 'aaa0da2a1f': 'the authors of that paper',
 # ---- s7-claims.tex
 'bc275f1962': 'their author', 'fb981d8bcb': 'that author', '9a3a95fc98': 'that author', 'abbd802aa4': AP, 'f763fe94b2': 'that author',
 'c3b41d3079': AP, '6fe46ba1d2': AP, 'c88c8eff77': 'that author', 'f2fd69a83d': 'that author', '2e194975be': 'its author',
 '05070fa85b': 'its author', '41f399d9ff': AP, '1de622257f': AP, '78f38584ed': AP, '22131e372c': 'that author',
 'cd25b028b3': 'the author of the engine', '93c8fe0232': 'that author', '8cb22e6e1c': 'their author', 'ebc4310655': APS,
 'eb65975c6b': RA, '27381e377c': 'the author of the checker',
 # ---- s9-status.tex
 '1df11b5aac': 'the author of the sources', '13e809d1a1': 'the author of the sources', '0ffa32806f': 'the author of the sources',
 'b55231b0c9': 'their author', '7b3dc5a803': "the structure agent's", 'bfeb8af378': 'the author of the engine', 'e3a8f88127': 'its author',
 '1451c738ad': 'The author of the builder', '88f874dd72': ST, '5b0cd2af9b': 'The structure agent', 'd2ee110956': "the structure agent's",
 '4b02086242': 'its author', 'e606265e53': 'their authors', '5aa31e1121': 'its author', '9c9c36bda2': 'that author', 'e606058b67': 'that author',
 # ---- checks/aJ-tpl-1.tex
 '1dcc17c465': AP, '0eb27b632a': 'That author', '7502f25654': SA, '880d07809a': SA,
 '1af120040c': APS, 'e9745e42cc': APS, 'c0c597454e': 'The author of the programs', 'd4612025cf': APS, '8aafc61819': SA, '9b5a214aba': SA,
 '6d30da86af': APS, 'b4863a5036': APS, 'b868655cfc': 'That author', '98aa4dc3aa': "the solvers agent's", '0e4c3f9b43': AP,
 '3385756b09': 'The author of the program', '77766497ca': AP, '8be7fbb05c': APS, 'c45edc068c': APS, '19d751788d': SA,
 # ---- checks/aJ-tpl-2.tex, -3, -4
 'e4073c9148': 'the author of the report', '2f4bb936cb': 'the author of the report', '651594d4b8': 'that author', '4422c8cd71': APS,
 'a00c90d251': 'their author', 'a7710bd961': 'their author', '79f2097763': AP, 'd92b922457': RA, 'a3618a5145': RA, '4688f02ba1': 'That author',
 'ebe34069f9': RA, 'ac0dd02253': RA, 'ddd6131772': RA + "'s", '10ff34dbbe': 'the author of the audit', '23129061ae': RA, '7d8f6a91d9': RA,
 '4a53469adb': 'That author',
}
# places inside a quotation of a report or of the status board: the words of the source are kept
KEEP = ['871fa64200', '57f7accb30', '9806c48652', '79567c608a', '61d8094ff3', '6f1a56a51a', '403eaea04f', 'b3baa2090f', '8081567898',
        'af4c3f4bf5', 'c36e777fb6', '6503c8af02', '6175328332', '0d84d7abc2', '71bbee7ccd']
# places that are rewritten by an explicit replacement below (the words around them change as well), and the places of the
# box of the title page and of the passage on the present stage of Section 9.1, which the next patch rewrites
SPECIAL = ['5feaeb11e4', 'bfbb971e8c', '94ead8c5cc', '9dac89933c', '8c7b19fa3f', 'f3eafc6837', '4cd86a91b2', 'cc5df834e4', '0aecebcb70',
           '389d382efb', '94cb3a3842', '8e96802c90', '6a4c7caa8e', '5fe03a0076', 'adebd3b3e1', 'c9672468da']
NEXT = ['e8ebe783eb', '73c1824fb5', '709057390f', '8cd6eac55b', '4c69a759ef']
occ = BA.occurrences()
keys = [o['key'] for o in occ]
assert len(keys) == len(set(keys)) == 220, (len(keys), len(set(keys)))
assert not any(o['env'] for o in occ), [o for o in occ if o['env']]
lists = list(TABLE) + KEEP + SPECIAL + NEXT
assert len(lists) == len(set(lists)) and set(lists) == set(keys), (sorted(set(keys) - set(lists)), sorted(set(lists) - set(keys)))
buf = {}
def get(f):
    if f not in buf: buf[f] = open(P + f).read()
    return buf[f]
# a kept place lies between the marks `` and '' of a quotation
for o in occ:
    if o['key'] in KEEP:
        t = get(o['file']); a = t.rfind('``', 0, o['start']); b = t.rfind("''", 0, o['start'])
        assert a > b and t.find("''", o['end']) > 0 and '\n' not in t[a:o['start']], o
n = 0
for o in sorted(occ, key=lambda o: (o['file'], -o['start'])):
    if o['key'] not in TABLE: continue
    t = get(o['file']); old = t[o['start']:o['end']]; new = TABLE[o['key']]
    assert ' '.join(old.split()) == o['word'] and old[0].isupper() == new[0].isupper() and (old.endswith("'s") == new.endswith("'s") or o['key'] == 'bca9a8daf7'), (o, new)
    buf[o['file']] = t[:o['start']] + new + t[o['end']:]; n += 1
assert n == len(TABLE)
def rep(f, old, new, cnt=1):
    s = get(f); assert s.count(old) == cnt, (f, s.count(old), old[:90])
    buf[f] = s.replace(old, new)
# ---------------------------------------------------------------- explicit replacements
# the authors of the earlier repository [Y], in the words of the paper: the passive
rep('s7-claims.tex', "for the 37 ranges that the authors ran with the same version of the program the logs are identical line by line apart from the wall-clock lines, and for the other 20, which the authors ran with the older version, the comparable fields agree.",
    "for the 37 ranges that were run in the repository with the same version of the program the logs are identical line by line apart from the wall-clock lines, and for the other 20, which were run there with the older version, the comparable fields agree.")
rep('aB-inputs.tex', "(apart from the lines with the times; for the other 20 ranges, which the authors ran with the older version, ``the comparable fields agree'').",
    "(apart from the lines with the times; for the other 20 ranges, which were run in the repository with the older version, ``the comparable fields agree'').")
rep('aB-inputs.tex', "a replay of the paths of 190 known partitions (the authors' test, run by the auditor with both versions of the program:",
    "a replay of the paths of 190 known partitions (a test of the repository, run by the auditor with both versions of the program:")
# the quotations of the status board and of the audit that say "the authors" of [Y]: one sentence after the first
rep('aB-inputs.tex', "neither sharing code with the authors' program''. The reports give the following details.",
    "neither sharing code with the authors' program''. (In this row, and in the words of the audit that are quoted below, ``the authors'' are the authors of the repository \\cite{Y}, in the plural of these two sources; on its author see Section~\\ref{sec:credit}.) The reports give the following details.")
rep('aC-search.tex', "That the author's list of the values of fixed width is complete rests on the author;", "That the list of the values of fixed width in that audit is complete rests on its author;")
rep('aG-trees.tex', "and Lemma W of the author's report.", "and Lemma W of the report of the author of the program.")
rep('aG-trees.tex', "Their author describes them as tests of a program by its author, on streams altered by the author, on the machine of the author.", "The designs agent describes them as tests of a program by its author, on streams that it altered itself, on its own machine.")
rep('s7-claims.tex', "as a second reader of the author's audit of this program,", "as a second reader of the audit of this program by its author,")
rep('s9-status.tex', "These reports are readings on the author's side, not readings by a second agent.", "These reports are readings on the side of the authors of the programs, not readings by a second agent.")
rep('s9-status.tex', "is a reading on the author's side, and each has been read by a second agent", "is a reading on the side of the author of the programs, and each has been read by a second agent")
rep('checks/aJ-tpl-1.tex', "are those that the author's new program \\texttt{rootcheck3.py} computes from the definition", "are those that the new program \\texttt{rootcheck3.py} of the author of the programs computes from the definition")
# the person named on the title page: always "the author of this paper"
rep('main.tex', "The author named above started and directed the project and has not verified the proofs.", "The author of this paper, who is named above, started and directed the project and has not verified the proofs.")
rep('s11-credit.tex', "This is the author's own statement; the agents of the project have not verified it in another way", "This is a statement of the author of this paper; the agents of the project have not verified it in another way")
rep('s9-status.tex', "who started and directed this project (the author's own statement; Section~\\ref{sec:credit}).", "who started and directed this project (a statement of the author of this paper; Section~\\ref{sec:credit}).")
# ---------------------------------------------------------------- the convention
CONV_NOTE = " In this paper the author of a program, of a report or of a document of the project is always an AI agent, also where a passage about such an item says ``the author'' alone or quotes a report; the person named above is called only the author of this paper."
rep('main.tex', "Where the text says \\emph{we} or \\emph{the writer of the paper} of a reading, a computation or a look-up, an AI agent did it.",
    "Where the text says \\emph{we} or \\emph{the writer of the paper} of a reading, a computation or a look-up, an AI agent did it." + CONV_NOTE)
rep('s9-status.tex', "The author of this paper started and directed the project and has not verified the proofs; the agent that wrote the text, the reductions agent, is called the writer of the paper.",
    "The author of this paper started and directed the project and has not verified the proofs; the agent that wrote the text, the reductions agent, is called the writer of the paper. A convention on one word: in this paper the author of a program, of a report or of a document of the project, and ``the author'' in a passage about such an item, is always an AI agent; the person named on the title page is called only ``the author of this paper''. Quotations from the reports of the project keep their words and fall under the same convention. (Two sources that are quoted in Appendix~\\ref{app:B}, Section~\\ref{sec:B:H5}, speak of ``the authors'' of the earlier repository \\cite{Y}; the place says so. The authors of the publications of the bibliography are persons, as usual.)")
for f_, s_ in buf.items():
    open(P + f_, 'w').write(s_)
print('upd_main122 applied:', n, 'places by the table,', len(KEEP), 'kept in quotations,', len(SPECIAL), 'rewritten by explicit replacements,', len(NEXT), 'left for the next patch; files:', sorted(buf))
