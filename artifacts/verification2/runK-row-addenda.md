# Verifier 2: two additions to the row of run K (kinds against the structure agent's column; `theorem-F.md` version 2)

Author: Verifier 2. Version 1, 2026-11-12, 23:44 UTC by the machine clock. Additions to `verification2/recorded-sets-check.md` (version 6, sha256 796763956bd1cbfe3371dd897e821de52d97a94a55d6340f7f692858ff5994d2, Section 1f) and to `verification2/theorem-F-check.md` (0146ce6c2f0220235f98025fbb117ed4d1e67e6c5fec77200ec492a3f2779a24). No verdict of those reports is changed.
Labels: **computed (exact)** (my own program), **read** (my own reading), **data** (a file of another agent), **not checked**. Logs and scripts: `verification2/runK-row-addenda-logs.zip`.

## 1. My kinds of run K's record against the structure agent's kind column, line by line

**Computed (exact)** (`runK_kindcmp.py`, `runK_kindcmp.log`). Nothing was run again except the kind F test on six lines: my kind of a line is read from the per-line outputs that my programs wrote when I checked the record (`rectest withD` and `kindE` on `exceptions5.txt`, sha256 44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2; these outputs are for the 1,107,063 strings of the record in the record's order). The kind is the rectest kind (top-blind, $\bar Q$, D) if there is one; otherwise E if my test (E60) says so; otherwise $F_1$ or $F_2$ if my `equiv5` finds an element of $G_5$ that maps the line to $F_1$ or to $F_2$ (re-applied); otherwise none.

Data: the column `kind` of `expected_recorded_f18739679_3968.txt` (sha256 f60a06a97e06b4d5be3ea74cad69ec9168c8eca9d6df09cf1ea4ca30472d42f1) of `structure/expected-runK.zip` (e63e43e862032575e10c71bae45a368c840876b191768965feb0642f196c9e78). It has the strings of the record in the same order.

| | lines |
|---|---|
| lines compared | 1,107,063 |
| lines whose kind in that column differs from my kind | **0** |
| my kinds = the column | $\bar Q$ 20,163; D 1,086,879; E 15; $F_1$ 1; $F_2$ 1; none 4 |
| the lines without a kind | the same four strings in both (listed in Section 1f of my report) |
| columns $K_5$, $13440H_5$, $\omega_5$, stabiliser order, orbit size of that file against `exceptions5_exact.txt` of the record (9db85231873b8a9cddcf54c3a7d304ead1c3f2519b78479e2dda9d26d50711e2), which I had compared with my evaluator and my stabiliser count on every line | 0 lines differ |

So the sentence "my kinds are not compared with anyone's here" of Section 1f is replaced by: my kinds equal the structure agent's kind column on every line of the record. I did not compare with the reductions agent's file.

## 2. `structure/theorem-F.md`, version 2 against version 1

**Read**, with my own difference (`thmF_diff.py`, `theorem-F-v1-v2.diff.log`: lines, then words inside the changed lines, then all fractions and all sha256 strings as multisets). Version 1: 48a3af2779b9aa54cc4393bc552e56eb8776e65b61fbc42f36135921cfe0dccc, 32,379 bytes, the file my report checks (my copy from then; byte-identical to `theorem-F.v1.md` of `structure/theorem-F-v1-v2.zip`, cf4a5a049a8db880dfec694495903b1db3bcfd1ceedd4a57d275ae985e2bbfb8, whose difference output I did not use). Version 2: 6be4e807458f239dc96a69378bf20876b18ec33c449292601508c774c663f5e2, 33,801 bytes, the folder copy. Both have 188 lines; the lines 3, 55, 96, 142, 167, 183 differ, none is added or removed.

**Result: version 2 changes no statement, list, node or threshold.** Line by line:

- Line 3 (header and status): version, what was changed, the reference to my check.
- Lines 55 (part (FF)), 96 (Step 7), 142 (files): the class numbers are said to start at 0, and the line numbers are given: the classes 3 and 4 that are not needed are the lines 4 and 5 of the per-list file, class $c$ of $F_1F_1$ is line $21+c$ and class $c$ of $F_2F_2$ line $80+c$ of the 100-node file (so the lines 24, 25, 83, 84), and their partners, the classes 1 and 2, are the lines 2 and 3. This is remark 1 of Section 7 of my report, and it is the reading I verified: Section 3 of my report (the 96-node file is the 100-node file without the lines 24, 25, 83, 84) and Section 4 (in the numbering from 0 the classes 3 and 4 are exchanged with the classes 1 and 2).
- Line 167 (Section 6): $M_6=\frac{878759}{186}$ is named and the decimal of the bound is 0.351414, rounded up, instead of 0.351413. This is remark 2 of Section 7 of my report. $f_6$, $\tau_7$ and the six thresholds are unchanged.
- Line 183 (Section 8): this one is **new content, not wording**. Version 1 said that a frame enumeration was still running; version 2 reports its result as [computed] by the author: 95 orbits above 4722, all among the 192 known ones, and inside that frame nothing else above $\frac{585615}{124}$ than the known orbits of kinds E and F. **Not checked by me.** It is not an input of Proposition S9a-F or of the bound: `corollary-S9-F.md` says that it does not use any statement that no other kind exists above the floor; what is used is the record of run K.

Every fraction of version 1 occurs in version 2 at least as often (the additional occurrences are in the lines 3, 167 and 183); the 16 sha256 strings of version 1 are all in version 2, among them that of `theorem-F-nodes.zip`, 5d1ed0379bb1cc4c685f1f8877a505206fb05fc7b571ba2c8727d4ee1e6adbf9, which is the hash of the folder copy; the one new sha256 string is that of my report.

So my verdicts on version 1 hold for version 2 as they stand, with the same list of what is not verified.
