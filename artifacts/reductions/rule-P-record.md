# Rule (P) in tree certificates: the record and what a checker verifies

Author: reductions agent. Version 1 (2026-11-12, 14:40 UTC by the machine clock of the reductions agent). Status of each statement in brackets: **[proven]**, **[computed]** (exact, integers or fractions), **[verified]** (checked by a second agent).
Purpose: one leaf rule and one record format for the trees below 4725 (stage A of level 7: class nodes at thresholds $\theta<4725$), so that generators (`nclose` of the designs agent, `pbb` of the reductions agent) and checkers (`tree_check_fast`, Verifier 2's checkers) can be compared before anyone builds one. Model: `reductions/rule-R-record.md`. Programs and log: `reductions/rule-P-record.zip` (`rule_p.py`, `rule_p_test.py`, `test_log.txt`).
No tree with this rule exists yet and no bound depends on this page.

## 1. The statement behind the rule

**Notation (level 6).** Points $x\in\{0,\dots,63\}$, directions $a\in\{1,\dots,63\}$, $a\cdot x$ = parity of the bitwise AND; the label $(a,b)$ covers $x$ iff $a\cdot x+b=1$ (mod 2). A plane is $\pi=\{p,\ p\oplus u,\ p\oplus v,\ p\oplus u\oplus v\}$ with $u\ne v$, both non-zero. The 48 directions with $(a\cdot u,a\cdot v)\ne(0,0)$ are the class directions of $\pi$; their 96 labels are the class labels. For a triple $(p,u,v)$ the class of a class label is numbered

$$c(a,b)=2\,\big((a\cdot u)+2\,(a\cdot v)-1\big)+\big((a\cdot p+b)\bmod 2\big)\in\{0,\dots,5\}:$$

six classes of 16 labels; the classes $2\tau$ and $2\tau+1$ have the same type $\tau\in\{0,1,2\}$ (they are complementary on $\pi$). Class $c=2\tau+\gamma$ covers the point $p\oplus iu\oplus jv$ iff $i\,(a\cdot u)+j\,(a\cdot v)+\gamma=1$, with $(a\cdot u,a\cdot v)=(1,0),(0,1),(1,1)$ for $\tau=0,1,2$.

A **home string** is a word $h=h_0\dots h_5$ of block names such that exactly three different names occur, each exactly twice, and $h_0\ne h_1$, $h_2\ne h_3$, $h_4\ne h_5$. This is a top together with its three blocks: the block $h_c$ is the home block of the class $c$, and each of the three blocks is the home of two classes of different types. (8 tops, 6 ways to give them three block names: 48 home strings over three names. [computed])

A partition $P$ of the 126 labels is **2-blind with the top $h$ for $\pi$** if it has three different blocks $X_0,X_1,X_2$ and a home string $h$ over them such that every class label of $\pi$ lies in the home block of its class. (This is the definition of the addenda, Section 4.9, one level up: each class in one block, two classes in the same block iff they form a pair of the top.) $P$ is *2-blind with a top* if this holds for some plane.

**Theorem P [proven: `structure/plateau-exact.md`, version 2, Sections 1 and 2; verified: Verifier 2, `verification2/theorem-P-C1-check.md`, given $\max H_4=\frac{57}{160}$].** In the form used here: let $P$ be a partition of the 126 labels (pair-free or not), $\pi$ a plane, $h$ a home string over three different blocks $X_0,X_1,X_2$ of $P$, and $L(P)$ the set of class labels of $\pi$ that are not in their home block. If $|L(P)|\le8$, then

$$13440\,H_6(P)\ \le\ 4725-\frac{20}{3}\sum_{l\in L(P)}k_l ,\qquad k_l=-8\kappa_l\in\{1,2,4\},$$

where $k_l=1$ if the block of $l$ is none of $X_0,X_1,X_2$, and $k_l\in\{2,4\}$ if it is one of the two other home blocks. The constant is the one of step (g) of the proof. With $z\in\{0,1\}^3\setminus\{000,111\}$ a keep pattern of $(X_0,X_1,X_2)$, $Q_z(x)=\sum_{c:\,z_{h(c)}=1}q_c(x)$ on the four points of $\pi$ ($q_c(x)=+1$ if the class $c$ covers $x$, $-1$ if not; $h(c)\in\{0,1,2\}$ the number of the home block of $c$), $x^*_z$ the point of $\pi$ with $Q_z=2$ (the values of $Q_z$ on $\pi$ are $2,0,0,-2$), and $s_l(x)=\pm1$ the value of the label, for a label $l$ of class $c$ with home block number $m=h(c)$:

$$k_l=-\tfrac12\Big(2+\sum_z(1-2z_m)\,s_l(x^*_z)\Big)\ \text{(block of $l$ outside the three)},\qquad k_l=-\sum_z(z_j-z_m)\,s_l(x^*_z)\ \text{(block of $l$ = home block number $j\ne m$)}.$$

$s_l(x^*_z)=q_c(x^*_z)$ depends on the class only. [computed here, `rule_p_test.py` part (1): for 201 planes and all 48 home strings, $k=1$ outside, and $k\in\{2,4\}$ inside, each value for half of the (class, block) pairs.] For $L(P)=\varnothing$ the theorem says $13440H_6(P)=4440+800H_4(P')\le4725$ with the residual $P'$ of level 4.

**Nodes.** A node $\nu$ is a set of placed labels with a partition into blocks; a completion of $\nu$ is a partition $P$ of all 126 labels in which two placed labels lie in one block iff they lie in one block of $\nu$. For a node $\nu$, a plane and a home string $h$ over three block names of $\nu$ let

- $L_\nu$ = the class labels of $\pi$ that are placed in $\nu$ in a block other than their home block, each with its $k_l$ ($k_l=1$ if its block is none of the three home blocks, otherwise by the formula);
- $F$ = the class labels of $\pi$ that are not placed in $\nu$;
- $K=\sum_{l\in L_\nu}k_l$ and $\beta_0=4725-\frac{20}{3}K=\frac{14175-20K}{3}$.

**Proposition P-leaf [proven here from Theorem P; 12 lines, to be checked].** If $|L_\nu|+|F|\le8$, then for every completion $P$ of $\nu$, pair-free or not:

- (i) $13440H_6(P)\le\beta_0$;
- (ii) if some label of $F$ is not in its home block in $P$: $13440H_6(P)\le\beta_0-\frac{20}{3}$;
- (iii) if $L_\nu=\varnothing$ and every label of $F$ is in its home block in $P$: $P$ is 2-blind with the top $h$ for $\pi$.

*Proof.* Each of the three names of $h$ is the home of 32 class labels, and at most 8 class labels are not placed in their home block; so each of the three home blocks of $\nu$ contains at least 24 placed class labels. In particular they are three different non-empty blocks of $\nu$, and a completion $P$ has three different blocks $X_0,X_1,X_2$ containing them. Let $l$ be a class label placed in $\nu$ and $m$ a placed label of the home block number $j$ of $\nu$. Then $l\in X_j$ iff $l$ and $m$ lie in one block of $P$ iff they lie in one block of $\nu$. So a placed class label is in its home block in $P$ iff it is in $\nu$, and for $l\in L_\nu$ the block of $l$ in $P$ is $X_j$ iff its block in $\nu$ is the home block number $j$: the number $k_l$ computed at the node is the one of Theorem P for $P$. Hence $L(P)=L_\nu\cup\{l\in F:\ l\text{ not in its home block in }P\}$, $|L(P)|\le|L_\nu|+|F|\le8$, and Theorem P gives $13440H_6(P)\le4725-\frac{20}3\big(K+\sum_{l\in L(P)\setminus L_\nu}k_l\big)$ with every $k_l\ge1$. This is (i), and (ii) if $L(P)\ne L_\nu$. In case (iii), $L(P)=\varnothing$, which is the definition. $\square$

Nothing is assumed about the sub-labels (the 30 labels of the directions with $a\cdot u=a\cdot v=0$), about half-placed directions, or about pair-freeness of the node.

**The rule.** For a threshold $\theta$ the leaf is

- **bounded (verdict B)** if $\beta_0\le\theta$: every completion has $13440H_6\le\theta$;
- **exempt (verdict E)** if it is not bounded, $L_\nu=\varnothing$, and either $F=\varnothing$ or $\frac{14155}{3}\le\theta$: every completion $P$ with $13440H_6(P)>\theta$ is 2-blind with the top $h$ for $\pi$ (by (ii) and (iii); for $F=\varnothing$ every completion is);
- **not closed** otherwise.

| case | exact bound | accepted iff |
|---|---|---|
| $L_\nu=\varnothing$, $F=\varnothing$ (the node is top-complete) | none needed: every completion is 2-blind with the top (and has $13440H_6\le4725$) | always (E); as B iff $\theta\ge4725$ |
| $L_\nu=\varnothing$, $1\le\lvert F\rvert\le8$ | completions with all labels of $F$ at home: 2-blind with the top; all others: $\frac{14155}{3}=4718.3333$ | $\theta\ge\frac{14155}{3}$ (E); as B iff $\theta\ge4725$ |
| $L_\nu\ne\varnothing$, $\lvert L_\nu\rvert+\lvert F\rvert\le8$ | all completions: $\beta_0=4725-\frac{20}{3}K\ \le\ 4725-\frac{20}{3}\lvert L_\nu\rvert$ | $\beta_0\le\theta$ (B) |
| $\lvert L_\nu\rvert+\lvert F\rvert\ge9$ | the rule says nothing | never |

One defect: $\frac{14155}{3}=4718.3333$ ($k=1$), $\frac{14135}{3}=4711.6667$ ($k=2$), $\frac{14095}{3}=4698.3333$ ($k=4$). These bounds, and 4725 without defect, are attained [computed here, `rule_p_test.py` part (4); also confirmed by Verifier 2 for all 8 tops and 96 labels], so for $|L_\nu|\le1$ the rule cannot be improved. Both thresholds of stage A, $\frac{14061085}{2976}=4724.8269$ and $\frac{393693857}{83328}=4724.6287$, lie between $\frac{14155}{3}$ and 4725: there every node with $|L_\nu|+|F|\le8$ is closed, as B if $L_\nu\ne\varnothing$ and as E if $L_\nu=\varnothing$, and the constants $k_l$ decide nothing. They matter only for thresholds below $\frac{14155}{3}$.

## 2. The record

In a tree file an entry is

```
NODE <id> [anything]
blk <126 characters>
[other lines of the entry; not used for a (P) leaf]
RULEP <id> <p> <u> <v> <h> <nL> <nF>
```

- `blk`: character $2(a-1)+b$ is the block of the label $(a,b)$ (`0-9a-z`, numbered in order of first appearance) or `.` if the label is unplaced.
- `<id>` = the `<id>` of the NODE line of the same entry.
- `<p>` in 0..63; `<u>`, `<v>` in 1..63, different: the plane. Any point of the plane and any two of its three non-zero differences may be given; the numbering of the classes belongs to the triple.
- `<h>`: six characters, the home string: character $c$ is the block name (a character of `blk`) of the home block of the class $c$, $c=0,\dots,5$, in the numbering of Section 1 for the triple `<p> <u> <v>`. This carries the top and the three blocks.
- `<nL>`, `<nF>`: $|L_\nu|$ and $|F|$, decimal. The sets themselves are not in the record: they are determined by `blk`, the plane and `<h>`, and the checker recomputes them; the counts are there as a cross-check and for statistics.
- All fields separated by single spaces. The line stands where a `BRANCH <id> <a>` line would stand. An entry has at most one of BRANCH, RULER, RULEP, SYM.

Meaning: the node of the entry is a **leaf closed by rule (P)**; it has no children in the file. Whether it is bounded or exempt is not written; the checker decides it from $\theta$. A record is about 30 bytes; the entry needs no weights (a generator may write an entry with `NODE`, `blk` and `RULEP` only).

## 3. What the checker verifies for a RULEP line (integers only)

1. The format of Section 2: ids equal; ranges; $u\ne v$; `<h>` has six characters, none of them `.`.
2. The top: exactly three different characters in `<h>`, each exactly twice; $h_0\ne h_1$, $h_2\ne h_3$, $h_4\ne h_5$. Number the three characters $0,1,2$ in any fixed order; $h(c)$ = the number of $h_c$.
3. For each of the six patterns $z$: $Q_z$ at the four points of the plane; the values must be $2,0,0,-2$ in some order (always true for a top; a checker should still test it); $x^*_z$ = the point with $Q_z=2$.
4. For each of the 96 class labels $(a,b)$ (i.e. $(a\cdot u,a\cdot v)\ne(0,0)$), with $c=c(a,b)$ and the character $y$ of `blk` at $2(a-1)+b$:
   - $y$ = `.`: the label is free; count it in $n_F$;
   - $y=h_c$: at home;
   - otherwise the label is in $L_\nu$: count it in $n_L$; $k$ by the formula of Section 1 (inside if $y$ is one of the three characters of `<h>`, outside if not); $k$ must be an integer $\ge1$; add it to $K$.
5. $n_L$ = `<nL>` and $n_F$ = `<nF>`.
6. $n_L+n_F\le8$.
7. Verdict for $\theta=t_p/t_q$:
   - B if $(14175-20K)\,t_q\le3\,t_p$; leaf bound $\frac{14175-20K}{3}$;
   - else E if $n_L=0$ and ($n_F=0$ or $14155\,t_q\le3\,t_p$);
   - else the leaf is not closed.

Nothing else of the entry is used; the sub-labels are not looked at. If any of 1 to 7 fails, the leaf is not closed, and the checker rejects the tree (it does not fall back to weights of the same entry).

The checker **counts the exempt leaves** and prints the count $n_E$ with its result.

## 4. What a tree with (P) leaves certifies

Rules (F), (D), (R), (S) as in the present checkers, with the rational threshold $\theta$ in the place of 4725. If the checker accepts the tree with root $N$ and reports $n_E$ exempt leaves:

- $n_E=0$: $13440H_6(P)\le\theta$ for every pair-free completion $P$ of $N$ (the present statement);
- $n_E>0$: **every pair-free completion $P$ of $N$ with $13440H_6(P)>\theta$ is 2-blind with a top for a plane of level 6.** This is the statement (G$_N$, $\theta$) of `reductions/level7-plan.md`, Section 2. More precisely, such a $P$ is a completion of an exempt leaf that has all 96 class labels of the plane of that leaf in the home blocks of its record, or (below a SYM record) the image of such a completion under a map of $G_6$.

*Proof of the second form.* Induction over the tree, as for the present statement: a pair-free completion of an inner node is a completion of one of the children the checker generates; at a leaf closed by (D), (R) or by (P) with verdict B the completion has value $\le\theta$; at an exempt leaf Proposition P-leaf applies. Rule (S) stays sound because both alternatives are invariant under $G_6$: $H_6$ is, and a map of $G_6$ maps planes to planes, the six classes of a plane to the six classes of the image plane, and pairs of classes of different types to such pairs. $\square$

## 5. Reference implementation

Python, integers and exact fractions only (`rule_p.py` in the zip; the function `rule_p` returns the verdict, the bound and a remark):

```python
from fractions import Fraction

def par(x): return bin(x).count('1') & 1

def top_data(p, u, v, h):
    """checks plane and top; returns (X, t, xstar) or None.  X: the three home blocks (characters, sorted), t[c]: index in X of the home block of
    class c, xstar[z]: index i (point p ^ (i&1)*u ^ (i>>1)*v) of the point of the plane where the pattern function Q_z equals 2 (z = 1..6, bit j of z =
    keep bit of block X[j])."""
    if not (0 <= p <= 63 and 1 <= u <= 63 and 1 <= v <= 63 and u != v): return None
    if len(h) != 6 or '.' in h: return None
    X = sorted(set(h))
    if len(X) != 3 or any(h.count(c) != 2 for c in X): return None          # three blocks, two classes each
    if h[0] == h[1] or h[2] == h[3] or h[4] == h[5]: return None           # the two classes of a block have different types
    t = [X.index(c) for c in h]
    xstar = {}
    for z in range(1, 7):
        Q = [sum((1 if covers(c, i) else -1) for c in range(6) if z >> t[c] & 1) for i in range(4)]
        if sorted(Q) != [-2, 0, 0, 2]: return None                         # cannot happen for a top (Theorem P, step (b))
        xstar[z] = Q.index(2)
    return X, t, xstar

def covers(c, i):
    """class c = 2*ty + g, type ty = (a.u) + 2 (a.v) - 1, g = a.p + b; point i: p ^ (i&1)*u ^ (i>>1)*v.  +1 iff a.x + b = 1 there."""
    ty, g = divmod(c, 2); au, av = (ty + 1) & 1, (ty + 1) >> 1
    return ((au & i) ^ (av & (i >> 1)) ^ g) == 1

def k_value(c, t, xstar, j):
    """k = -8 kappa for a label of class c that lies in the home block number j of another class pair (j = 0, 1, 2, j != t[c]) or in none of the
    three home blocks (j = None).  Step (g) of Theorem P.  Returns an integer >= 1 or None."""
    hh = t[c]; s = {z: (1 if covers(c, xstar[z]) else -1) for z in range(1, 7)}
    if j is None:
        num = sum((1 - 2 * (z >> hh & 1)) * s[z] for z in range(1, 7)) + 2  # 16 kappa
        if num % 2 or num >= 0: return None
        return -num // 2
    if j == hh: return None
    num = sum(((z >> j & 1) - (z >> hh & 1)) * s[z] for z in range(1, 7))   # 8 kappa
    return -num if num < 0 else None

def rule_p(blk, rec_id, node_id, p, u, v, h, nL, nF, theta):
    if len(blk) != 126 or rec_id != node_id: return None, None, 'format'
    td = top_data(p, u, v, h)
    if td is None: return None, None, 'plane or top'
    X, t, xstar = td
    cL = cF = 0; K = 0
    for a in range(1, 64):
        au, av = par(a & u), par(a & v)
        if not (au or av): continue                                        # sub-direction: not looked at
        for b in (0, 1):
            c = 2 * (au + 2 * av - 1) + (par(a & p) ^ b); ch = blk[2 * (a - 1) + b]
            if ch == '.': cF += 1
            elif ch == h[c]: pass
            else:
                k = k_value(c, t, xstar, X.index(ch) if ch in X else None)
                if k is None: return None, None, 'kappa'                   # cannot happen (kappa table of Theorem P)
                cL += 1; K += k
    if cL != nL or cF != nF: return None, None, 'counts: the node has |L| = %d, |F| = %d' % (cL, cF)
    if cL + cF > 8: return None, None, 'more than 8 class labels away from home or free'
    beta0 = Fraction(14175 - 20 * K, 3)                                    # 4725 + (160/3) sum of kappa over L
    if beta0 <= theta: return 'B', beta0, 'K = %d' % K
    if cL == 0 and cF == 0: return 'E', None, 'top-complete'
    if cL == 0 and Fraction(14155, 3) <= theta: return 'E', Fraction(14155, 3), 'free class labels %d' % cF
    return None, beta0, 'bound %s > theta' % beta0
```

## 6. Test vectors [computed with the function above; `test_log.txt`]

Plane $\{0,1,2,3\}$ ($p=0$, $u=1$, $v=2$) and home string `010212` unless said otherwise: the classes 0 and 2 have the home block `0`, 1 and 4 the block `1`, 3 and 5 the block `2`. This is the reference top of the vectors of `rule-R-record.md` (direction 1: labels in blocks `0`,`1`; direction 2: `0`,`2`; direction 3: `1`,`2`).

**V1 (top-complete).**
```
blk 010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212
RULEP 1 0 1 2 010212 0 0
```
$K=0$. $\theta=4725$: B, bound 4725. $\theta=4724$ and $\theta=4700$: E.

**V2 (8 free class labels: the directions 59, 61, 62, 63).**
```
blk 010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..0102..........
RULEP 1 0 1 2 010212 0 8
```
$\theta=4725$: B (4725). $\theta=\frac{14061085}{2976}$ and $\theta=\frac{14155}{3}$: E (the completions that are not 2-blind with the top are bounded by $\frac{14155}{3}$). $\theta=\frac{14154}{3}$: not closed.

**V3 (one label in a block outside the top: $(5,0)$ in block `3`).**
```
blk 010212..310212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212
RULEP 1 0 1 2 010212 1 0
```
$K=1$, bound $\frac{14155}{3}$. $\theta=\frac{14155}{3}$: B. $\theta=\frac{14154}{3}$: not closed.

**V4 (one label in another home block).** V3 with the label $(5,0)$ (class 0, home `0`) in block `1`: `blk 010212..110212..` and so on, same record: $K=4$, bound $\frac{14095}{3}$; B at $\theta=\frac{14095}{3}$, not closed at $\frac{14094}{3}$. With $(5,0)$ in block `2`: `blk 010212..210212..`: $K=2$, bound $\frac{14135}{3}$; B at $\frac{14135}{3}$, not closed at $\frac{14134}{3}$.

**V5 (two defects and four free labels).** $(5,0)$ in block `3`, $(6,1)$ (class 3, home `2`) in block `0`, directions 61 and 62 free:
```
blk 010212..310012..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212......12
RULEP 1 0 1 2 010212 2 4
```
$K=1+4=5$, bound $\frac{14075}{3}=4691.6667$; B at $\theta=\frac{14075}{3}$, not closed at $\frac{14074}{3}$.

**V6 (invalid: nine labels).** V2 with $(5,0)$ in block `3` and the record `RULEP 1 0 1 2 010212 1 8`: $|L_\nu|+|F|=9$.

**V7 (invalid: not a top).** V1 with `<h>` = `010122`: the classes 4 and 5 (same type) would share a block.

**V8 (invalid: counts).** The node of V3 with the record of V1 (`... 0 0`): the node has $|L_\nu|=1$.

**V9 (invalid: wrong plane).** V1 with `<v>` = 4: for the plane $\{0,1,4,5\}$ the node has $|L_\nu|=32$, $|F|=16$.

**V10 (invalid: id).** V1 with `RULEP 2 ...` in the entry of node 1.

**V11 (a general plane, block names other than `0`,`1`,`2`).** $p=37$, $u=11$, $v=52$; the label $(1,1)$ in a block of its own (it is block `1` in order of first appearance), direction 2 free:
```
blk 01....0223322030....033220022320322302..3003..2302203203....3002233220..0330..3220022330....03..3003..2032230203....3023022032
RULEP 1 37 11 52 302023 1 2
```
$K=1$: B with bound $\frac{14155}{3}$ at $\theta=\frac{14155}{3}$; not closed at $\frac{14154}{3}$.

## 7. The test of the designs agent's generator, and the other plane rules, as special cases

The designs agent's exploratory test (`nclose --ruleP`, as described by the orchestrator): per candidate plane, (1) all 48 class directions placed; (2) home block of a class = the block holding most of its labels, and the six home blocks are three blocks, each the home of two classes of different type; (3) $L$ = the class labels not in their home block; accept iff $|L|\le8$ and $4725-\frac{20}{3}|L|\le\tau$.

- **(a) No free class labels.** This is the case $F=\varnothing$ (`<nF>` = 0) of the rule above. A special case.
- **(b) No exemption; with $L$ empty the value 4725.** This is verdict B with $K=0$: accepted iff $\theta\ge4725$. A special case. Below 4725 the same node is an exempt leaf here, and a run that must certify "$\le\tau$ for all completions" has to reject trees with $n_E>0$; the count is in the checker's output.
- **(c) $\frac{20}{3}$ per defect, whatever the block.** Its bound $4725-\frac{20}{3}|L|$ is $\ge\beta_0$, because $K\ge|L_\nu|$. So every leaf its test accepts is accepted here as B, with a leaf bound that is equal (all defects outside the three blocks) or smaller. A special case in this sense: the same hypothesis, a weaker bound. The converse fails only for thresholds below $\frac{14155}{3}$ (e.g. V4 at $\theta=4700$).
- **(d) Plane and top found by majority, not given.** That is a way to find the record, as in Section 8; the checker does not care how $(p,u,v,h)$ was found. Whatever its test accepts is a valid record: its condition (2) is the top test of step 2, and its condition (3) is steps 4 to 6 with $n_F=0$. (The majority choice can miss a valid $h$ only in a tie: 8 labels of a class at home and the 8 others together in one other block.)

So the designs agent's form is the rule of this page restricted to $F=\varnothing$ and verdict B, with $k_l$ replaced by 1; a record for each of its leaves is `RULEP <id> <p> <u> <v> <h> <|L|> 0`.

Rule (X) of my unpublished `pbb` version 18 and `tree_check_x` (record `EXEMPT <id> <p> <u> <v>`, the top-complete node) is the case $L_\nu=F=\varnothing$; it will be written as a RULEP record, and no published tree contains an EXEMPT line. Rule (R) (`rule-R-record.md`) is independent of (P) and stays valid: it bounds all completions by 4725 at nodes with as few as 40 conforming class directions, and is of no use for $\theta<4725$.

## 8. For generators (not part of the certificate)

- The rule can fire only when at least 88 of the 96 class labels of a plane are placed in their home blocks. At the plateau nodes of stage A ($N_A$: 36 class directions placed, 12 free; $N_B$: 40 and 8) the tree must first branch on class directions; on the path where all labels go home the rule fires as E as soon as at most 4 class directions are free; a node off that path with $d$ defects needs at most $8-d$ free class labels, so (D) has to close what has more than 8 defects.
- Finding $(p,u,v,h)$: any method. The majority rule of the designs agent is one; my unpublished `pbb` version 18 (top-complete case only) keeps the planes that are possible at the root (every class has its placed labels in one block) and tests them at each node.
- Order of the tests: (D) first, then (P), is what both generators do. For a certificate it makes no difference which rule closes a leaf.
- For stage A sizing: leaves by kind (D) / (P) verdict B / (P) verdict E, and the bytes of the stream with records as in Section 2.

## 9. Checks [computed, `rule_p_test.py`, log `test_log.txt`; exact fractions, all kept sets, all 64 points]

1. Constants: 201 planes (the reference plane and 200 random triples), all 48 home strings: $k=1$ for a block outside the three; $k\in\{2,4\}$ for another home block, 57,888 cases each.
2. The vectors of Section 6.
3. 400 random nodes (random plane, random home string, $|L_\nu|\in\{0,1,2,3,5,8\}$, free class labels up to the limit, up to 3 further blocks, sub-labels placed at random or free; thresholds 4725, $\frac{14061085}{2976}$, $\frac{393693857}{83328}$, $\frac{14155}{3}$, 4715, 4700, 4690) with 3 random completions each (up to 11 blocks): verdicts B 235, E 59, not closed 106, equal to the verdict computed separately in the test; in all 1,200 completions $13440H_6(P)\le\beta_0$, $\le\beta_0-\frac{20}{3}$ when a free label left its home, and $\le4640+\frac{40}{3}\mathbb E\max\hat f_{P'}-\frac{20}{3}\sum_{L(P)}k_l$ (Theorem P with the residual), with equality whenever $|L(P)|\le1$ (718 equalities, 482 strict inequalities, **0 violations**); 120 of the completions were 2-blind with the top.
4. Sharpness: with the residual $P'$ a level-4 partition of value $\frac{57}{160}$ (`132031103001030301301031421343`, found by a local search; its value is recomputed in the test: 4788), its first block spread at random over the three home blocks: four planes, all 48 home strings: 192 partitions without defect, each with $13440H_6=4725$ exactly; 25,344 partitions with one defect (every class label of the reference plane, 12 random ones for the other planes; destinations: the two other home blocks, a block of sub-labels, a new block): $13440H_6$ equal to the bound of the rule in every one ($\frac{14155}{3}$: 12,672; $\frac{14135}{3}$: 6,336; $\frac{14095}{3}$: 6,336), verdict B at the bound and not closed $10^{-6}$ below it. **0 failures.**

## 10. Status

- Theorem P: proven by the structure agent, verified by Verifier 2. This page uses Sections 1 and 2 of `structure/plateau-exact.md` only; nothing from its Sections 3 and 4.
- Proposition P-leaf and the statement of Section 4: proven here, not yet checked by a second agent.
- The reference function is tested as in Section 9. There is **no C++ checker and no generator** with this record yet on my side (`tree_check_x` knows only the top-complete case); I add them when stage B is decided.
