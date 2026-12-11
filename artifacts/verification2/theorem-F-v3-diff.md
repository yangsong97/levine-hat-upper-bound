# Verifier 2: `structure/theorem-F.md` version 3 against version 2 (word difference; the bracket of Step 4)

Author: Verifier 2. Version 1, 2026-11-13, 02:21 UTC by the machine clock. A note for the current-best row; it adds nothing to `verification2/theorem-F-check.md` (version 2 with its erratum, sha256 `e4648fb4a55b744d9339dd38443d7c8c04b08d49b52ee9cf736b8da82bc4c724`) except what is said here.

Files compared:

- version 2: sha256 `6be4e807458f239dc96a69378bf20876b18ec33c449292601508c774c663f5e2` (33,801 bytes, 187 lines), the copy I hold and had read;
- version 3: sha256 `565f737d399067ef994a299e5fc829d3a1097e7dda376d1f63bf14d8cc683acf` (34,316 bytes, 187 lines), from the shared folder at 02:19 UTC.

## 1. The difference (computed: `diff` by lines and my own word-level difference)

**Exactly two lines differ: line 3 and line 80.** All other 185 lines are byte-identical.

- Line 3 (the version line): "Version 2 (2026-11-12, …" has become "Version 3 (2026-11-13, 02:20 UTC: only the bracket at the end of Step 4 is changed against version 2, after a finding of Verifier 2; version 2: 2026-11-12, …". Nothing else in the line is changed.
- Line 80 (Step 4): the two sentences before the bracket are unchanged ("The programs leave out the cases in which the free label $l'$ is placed by the first pattern in a block $F_j$ with $\sigma(\text{home of }l')=j$. There $l'$ would lie in its home block, against (D2)."). The bracket was

  > (**[computed]** $l'$ never lies in $T_{32}$ in a consistent case, Section 5; so nothing is left out.)

  and is now

  > (**[computed]** For each of $F_1$, $F_2$, 768 pairs (D pattern, $\sigma$) satisfy condition 1. In 384 of them $l'$ lies in $T_{32}$ and the first pattern places it in the block identified with its home block; these are the pairs left out. In the 384 listed cases $l'$ never lies in $T_{32}$, Section 5. Version 2 said here that nothing is left out; Verifier 2 found the error (`verification2/theorem-R-check.md`, Section 6). Log: `logs_step4.txt` in `structure/theorem-R-nodes.zip`.)

So the statement of the theorem, every step of the proof outside this bracket, every list, every count and every other number of the page are those of version 2.

## 2. Is the new bracket right as worded? Yes

**Computed (exact), from the logs of my own enumeration** (`fpat_own.cpp`, written for `theorem-F-check.md`; no program of the author; the logs are `own/F1D.log` and `own/F2D.log` in `verification2/theorem-F-check-code.zip`, sha256 `cd8831f4f027fea16929cc1b0fae1e024b46140d809a1eaadd7fbb397f8cc760`, published on 2026-11-12). For $F_1$ and for $F_2$ alike my program reports:

> second patterns tested 14,760,960; with consistent forced identifications 768; consistent (pattern, sigma) 384; left out (free label placed by the first pattern in the block identified with its home block): 384; free label placed by the first pattern in another block: 0

Read against the three sentences of the bracket:

1. *"768 pairs (D pattern, $\sigma$) satisfy condition 1."* In my program a D pattern is a plane, a top and a free label $l'$; condition 1 is tested on the labels that the D pattern places, that is, on its class labels without $l'$. 768 patterns pass, and every extension of the forced values of $\sigma$ to a partial injection is taken; the pairs (pattern, $\sigma$) number $384+384=768$, so each of the 768 patterns has exactly one $\sigma$. Equal.
2. *"In 384 of them $l'$ lies in $T_{32}$ and the first pattern places it in the block identified with its home block; these are the pairs left out."* My count of pairs left out for exactly this reason is 384. The first pattern places labels of $T_{32}$ only, so in these pairs $l'$ lies in $T_{32}$. Equal.
3. *"In the 384 listed cases $l'$ never lies in $T_{32}$."* In my 384 listed pairs the free label is never placed by the first pattern (the last number of the log line is 0), and the first pattern places all 62 labels of $T_{32}$; so $l'$ is not in $T_{32}$. Equal. (The 384 listed pairs are 384 distinct cases in 6 classes, as in `theorem-F-check.md`.)

The reference to my report is right: Section 6 of `verification2/theorem-R-check.md` is the correction of my own check of Theorem F, and Section 1 there has the wording point. The log `logs_step4.txt` named in the bracket is in `structure/theorem-R-nodes.zip` (sha256 `0307e2cece8172f2d99e1369d1f164d5db09b12ba148d50e7b8de846bb16cbe1`); I read it as data only: its lines for $F_1$ and $F_2$ say 768, 384 left out, 384 listed, as mine.

## 3. What this note covers and what it does not

- Covered: that version 3 differs from version 2 in lines 3 and 80 only, and that the three numerical sentences of the new bracket agree with my own enumeration.
- My verdicts on Theorem F are unchanged: they were given for version 1 (`theorem-F-check.md`), carried to version 2 by a word difference, and are carried to version 3 by this one. The erratum of `theorem-F-check.md` version 2 says the same thing as the new bracket.
- Not checked again: anything else in `theorem-F.md`; the program behind `logs_step4.txt`.

Files: the two difference files are short and are reproduced in substance above (`diff` reports `3c3` and `80c80` and nothing else; the word difference has 7 changes, 2 in line 3 and 5 in line 80).
