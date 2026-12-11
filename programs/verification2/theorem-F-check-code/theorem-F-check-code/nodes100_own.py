#!/usr/bin/env python3
"""nodes100_own.py -- Verifier 2. Composition of the published node files of Theorem F (data): 100 = the per-list files in the stated order; 96 = 100 without
the lines 24, 25, 83, 84; hashes as stated in the note; each node: 126 entries, first 62 = F_a, block numbers in order of first occurrence or not; placed labels and blocks as in the idx."""
import hashlib, collections
T = "/home/factory-user/v2work/thmF/"
want = {"f_class_nodes_100.nodes.txt": "ef4a0822045389fb3a555aaffa3cac5b4be3d61eefac59e521491be9be727538", "f_class_nodes_96.nodes.txt": "62039191aab6b7a60baeaba25b532035459fc15b72500212236aac9954bc7b45",
 "f1_t_classes.nodes.txt": "d7561c14ad617689ade4e8a851148fc10ae8fd40d1871382586caf1c3f7dd967", "f1_d_classes.nodes.txt": "812faceeb769631c4992b38ae19499a0bd3d787ab503676f0a8342d4240ee300",
 "f1_q_classes.nodes.txt": "4b0bfc1a302866267358af21d710be17c8e2afe6d94ee3e0678fe5c5785540de", "f1_e_classes.nodes.txt": "75e48506ba9fb92485aa85d17608fa361910287e0d7c3cd503be2810942d6f27",
 "f1_f1_classes.nodes.txt": "9e5b4b677c37b3eb0c6211788cd322f80d67e557a39cb17ab44f302b66296331", "f1_f2_classes.nodes.txt": "1d63563939b5dc69f8ca7b7a447dedc150259d6a9e690e57f2c75b48518b7f1b",
 "f2_t_classes.nodes.txt": "a7106b99c48d0da998c4d54cf93e7554d353ebd0ce150292eb409be876d06527", "f2_d_classes.nodes.txt": "5ad87b904bdf0444191f2a12768af6f658370e94f38dd55a226c66932cff297a",
 "f2_q_classes.nodes.txt": "dd0d11bd2f668521149c86c6fb83f4da5888d44e80f31ca423480bdad35ceb72", "f2_e_classes.nodes.txt": "a6a169021dd5e05ae610f8ab97847f3630f54dafad9702f7429a27e9665274ca",
 "f2_f2_classes.nodes.txt": "7667a7646a96062e22a0813142f3c909578a45a9e80b664177d85541da35b15f", "f2_f1_classes.nodes.txt": "7a8ddf9b1002b0ed03cd9c5ed931376f751145ed3ee1b8cc0a10df314342997b"}
ok = True
for f, h in want.items():
    g = hashlib.sha256(open(T + f, "rb").read()).hexdigest(); ok &= g == h
    print("%-28s sha256 as stated: %s" % (f, g == h))
order = ["f1_t", "f1_d", "f1_q", "f1_e", "f1_f1", "f1_f2", "f2_t", "f2_d", "f2_q", "f2_e", "f2_f2"]
cat = []; start = {}
for b in order:
    L = open(T + b + "_classes.nodes.txt").read().splitlines(); start[b] = len(cat) + 1; cat += L
all100 = open(T + "f_class_nodes_100.nodes.txt").read().splitlines(); all96 = open(T + "f_class_nodes_96.nodes.txt").read().splitlines()
print("100-file = the eleven per-list files in the stated order: %s (%d lines); first lines of the lists: %s" % (cat == all100, len(all100), start)); ok &= cat == all100 and len(all100) == 100
drop = [24, 25, 83, 84]
print("96-file = 100-file without the lines %s: %s (%d lines)" % (drop, [l for i, l in enumerate(all100, 1) if i not in drop] == all96, len(all96))); ok &= [l for i, l in enumerate(all100, 1) if i not in drop] == all96
# the dropped lines are the classes 3 and 4 (numbered from 0) of F1F1 and F2F2, marked needed=no in the idx
for b in ("f1_f1", "f2_f2"):
    idx = open(T + b + "_classes.idx").read().splitlines(); nn = [i for i, l in enumerate(idx) if "needed=no" in l]
    print("%s: classes marked needed=no (numbered from 0): %s -> lines %s of the 100-file" % (b, nn, [start[b] + i for i in nn])); ok &= [start[b] + i for i in nn] in ([24, 25], [83, 84])
F = {"1": open(T + "F1.txt").read().split()[0], "2": open(T + "F2.txt").read().split()[0]}
DG = "0123456789abcdefghijklmnopqrstuvwxyz"; st = collections.Counter(); bad = 0
idx100 = open(T + "f_class_nodes_100.idx").read().splitlines()
for i, l in enumerate(all100, 1):
    t = l.split(); assert t[0] == "6" and len(t) == 127
    s = "".join("." if x == "-1" else DG[int(x)] for x in t[1:]); a = "1" if i <= 59 else "2"
    if s[:62] != F[a]: bad += 1
    fd = dict(x.split("=", 1) for x in idx100[i - 1].split() if "=" in x)
    pl = sum(c != "." for c in s); nb = len(set(s) - {"."})
    if int(fd["placed_labels"]) != pl or int(fd["blocks"]) != nb: bad += 1
    # pair-free as far as placed
    if any(s[2 * k] != "." and s[2 * k] == s[2 * k + 1] for k in range(63)): bad += 1
    st[(pl, nb)] += 1
print("nodes whose first 62 labels are not F_a, or whose idx counts differ, or with a pair in one block: %d; (placed labels, blocks): %s" % (bad, sorted(st.items()))); ok &= bad == 0
print("RESULT:", "AS STATED" if ok else "DEVIATIONS")
