# Rule (R) in tree certificates: the record and what a checker verifies

Author: reductions agent. Version 1 (2026-11-12). Status of each statement in brackets.
Purpose: one record format for a leaf closed by Theorem R, to be read by `tree_check_fast` (reductions), `treechk3` (Verifier 2) and written by `pbb` (reductions) and `nclose` (designs).

## 1. The statement behind the rule [proven: Theorem R, `reductions/d6-shallow-addenda.md`, Section 4.2; the use on a sub-node is the rule "(R) as a test in the search" of that section]

Level 6. Points $x\in\{0,\dots,63\}$ (bits $x_0,\dots,x_5$), directions $a\in\{1,\dots,63\}$, $a\cdot x$ = parity of the bitwise AND, $\chi_a(x)=(-1)^{a\cdot x}$. The label $(a,b)$ contributes the function $(-1)^{b+1}\chi_a$.

Let $\nu$ be any node (it may have directions with only one label placed), $\pi=\{p,\,p\oplus u,\,p\oplus v,\,p\oplus u\oplus v\}$ a plane, and $D$ a set of directions such that

- (R-a) every $a\in D$ is a class direction of $\pi$: $(a\cdot u,\ a\cdot v)\ne(0,0)$; and **both** labels $(a,0)$, $(a,1)$ are placed in $\nu$;
- (R-b) the labels of the directions of $D$ lie in exactly three blocks $B_0,B_1,B_2$ of $\nu$.

Let $\mu$ be the node that places the labels of $D$ only, with the blocks of $\nu$, and $c=48-|D|$. For the six keep patterns $z\in\{0,1\}^3\setminus\{000,111\}$ let
$$P_z(x)=\sum_{a\in D}\ \sum_{b\in\{0,1\}}\ [\,z_{\beta(a,b)}=1\,]\,(-1)^{b+1}\chi_a(x),\qquad M_z=\max_{x\in\pi}P_z(x),$$
where $\beta(a,b)\in\{0,1,2\}$ is the block of the label $(a,b)$. If

- (R2) $P_z(x)\le M_z-16$ for each of the six $z$ and each of the 60 points $x\notin\pi$,

then every completion $P$ of $\nu$, pair-free or not, satisfies
$$13440\,H_6(P)\ \le\ B_R:=3360+\frac{160}3\Big(\frac18\sum_zM_z+\frac c2+\frac{51}{32}\Big)=\frac{10335+20\,S+80\,c}{3},\qquad S=\sum_zM_z .$$

*Why $\nu$ may be replaced by $\mu$.* A completion of $\nu$ keeps two placed labels in one block iff they are in one block of $\nu$; this holds in particular for the labels of $D$, so it is a completion of $\mu$. $\mu$ has exactly three blocks and all its placed directions are class directions of $\pi$, with $c$ free class directions: these are the hypotheses of Theorem R. Class directions outside $D$ count as free, whatever $\nu$ does with them. A direction with only one label placed must not be in $D$ (the proof uses $P_{111}=0$).

*Why it applies on the plateau.* If the directions of $D$ are placed as a top says, every direction of $D$ adds exactly 4 to $S$ (as long as the maximiser on $\pi$ is the one of the top), so $S=4|D|$ and $B_R=4725$ exactly; and (R2) holds whenever at most 8 class directions are missing from $D$, because off the plane the full pattern gives $P_z=0$ against $M_z=32$ and each missing direction changes $P_z(x)-M_z$ by at most 2. The checker does not need the notion of a top: it checks (R-a), (R-b), (R2) and the value.

## 2. The record

In a tree file an entry is

```
NODE <id> [anything]
blk <126 characters>
[other lines of the entry: blocks, W, w, sumPstar, N, ... ; not used for an (R) leaf]
RULER <id> <p> <u> <v> <n> <a_1> <a_2> ... <a_n>
```

- `blk`: character $2(a-1)+b$ is the block of the label $(a,b)$ (`0-9a-z`, numbered in order of first appearance) or `.` if the label is unplaced.
- `<id>` of the RULER line = `<id>` of the NODE line of the same entry.
- `<p>` in 0..63; `<u>`, `<v>` in 1..63, different. The plane is $\{p,p\oplus u,p\oplus v,p\oplus u\oplus v\}$ (bitwise XOR). Any $p$ of the plane and any two of the three non-zero differences may be given.
- `<n>` = $|D|$, $1\le n\le48$; then the $n$ directions of $D$ in strictly increasing order, each in 1..63.
- All numbers decimal, separated by single spaces. The line stands where a `BRANCH <id> <a>` line would stand: after the lines of the entry (an empty line in between is allowed), before the next `NODE` line. An entry has at most one of BRANCH, RULER (and SYM).

Meaning: the node of the entry is a **leaf closed by rule (R)**. It has no children in the file.

## 3. What the checker verifies for a RULER line (integers only)

1. the format of Section 2 (ids equal; ranges; $u\ne v$; $D$ strictly increasing; exactly $n$ directions);
2. (R-a): for each $a\in D$: $(a\cdot u,a\cdot v)\ne(0,0)$, and the characters $2(a-1)$ and $2(a-1)+1$ of `blk` are not `.`;
3. (R-b): the set of these $2n$ characters has exactly three elements;
4. $P_z(x)$ for the six patterns and all 64 points, from the labels of $D$ alone; $M_z$ = maximum over the four points of the plane;
5. (R2) at the 60 other points;
6. $B_R\le\tau$, i.e. for $\tau=t_p/t_q$: $\ (10335+20S+80(48-n))\,t_q\le3\,t_p$. (The same number as $3360+\frac53(4S+16(48-n)+51)$.)

Nothing else of the entry is used. If any of 1 to 6 fails, the leaf is not closed (my checkers then reject the tree; they do not fall back to the weights of the same entry). The node may have half-placed directions and need not be pair-free. The bound holds for all completions, so rule (R) may be used at any node of a tree for a kind-D class node: at a child, below it, or at the class node itself.

Reference implementation (Python, the function used by `rule_r_check.py`; `tree_check_fast.cpp` has the same test in C++, function `analyseR`):

```python
def par(v): return bin(v).count('1') & 1
def rule_r(blk, rec_id, node_id, p, u, v, D, tau):          # tau: a Fraction
    if len(blk) != 126 or rec_id != node_id: return False
    if not (0 <= p <= 63 and 1 <= u <= 63 and 1 <= v <= 63 and u != v): return False
    if not D or any(not (1 <= a <= 63) for a in D) or any(D[i] >= D[i + 1] for i in range(len(D) - 1)): return False
    blocks = []
    for a in D:
        if par(a & u) == 0 and par(a & v) == 0: return False
        for b in (0, 1):
            c = blk[2 * (a - 1) + b]
            if c == '.': return False
            if c not in blocks: blocks.append(c)
    if len(blocks) != 3: return False
    plane = {p, p ^ u, p ^ v, p ^ u ^ v}; S = 0
    for z in ((1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1)):
        P = [0] * 64
        for a in D:
            for b in (0, 1):
                if z[blocks.index(blk[2 * (a - 1) + b])]:
                    for x in range(64): P[x] += (1 if b == 1 else -1) * (-1 if par(a & x) else 1)
        M = max(P[x] for x in plane)
        if max(P[x] for x in range(64) if x not in plane) > M - 16: return False
        S += M
    return Fraction(10335 + 20 * S + 80 * (48 - len(D)), 3) <= tau
```

## 4. Test vectors [computed with the function above and with `tree_check_fast`]

**V1 (valid; a record of the tree of DT node 0, child 1).**

```
blk 010212..310212..010212..010212..010212..010212..010212..010212..010212......10..010212..01......010212..........010212........
RULER 29 0 1 2 36 1 2 3 6 7 9 10 11 13 14 15 17 18 19 21 22 23 25 26 27 29 30 31 33 34 35 41 42 43 45 49 50 51 57 58 59
```
Plane $\{0,1,2,3\}$; the labels of $D$ lie in the blocks `0`, `1`, `2` (direction 5, whose label $(5,0)$ is in block `3`, is not in $D$); for the patterns 100, 010, 001, 110, 101, 011 of (block 0, block 1, block 2): $M_z=24,24,24,24,24,24$; largest $P_z$ outside the plane $8,8,8,8,8,8$ (so (R2) holds with equality); $S=144$, $c=12$, $B_R=\frac{10335+2880+960}{3}=4725$.

**V2 (valid; the full plateau node: 47 class directions as the reference top says, $(5,0)$ in a fourth block, the 15 directions 4, 8, ..., 60 free).**

```
blk 010212..310212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212..010212
RULER 1 0 1 2 47 1 2 3 6 7 9 10 11 13 14 15 17 18 19 21 22 23 25 26 27 29 30 31 33 34 35 37 38 39 41 42 43 45 46 47 49 50 51 53 54 55 57 58 59 61 62 63
```
$M_z=31,31,32,32,31,31$; largest $P_z$ outside the plane $1,1,0,0,1,1$; $S=188$, $c=1$, $B_R=\frac{10335+3760+80}{3}=4725$.

**V3 (invalid: (R2) fails).** The child DT node 0, child 1 itself with all its 35 fully placed class directions other than 5:

```
blk 010212..310212..010212..010212..010212..010212..010212..010212..010212..........010212..........010212..........010212........
RULER 1 0 1 2 35 1 2 3 6 7 9 10 11 13 14 15 17 18 19 21 22 23 25 26 27 29 30 31 33 34 35 41 42 43 49 50 51 57 58 59
```
Pattern 100: $M_z=23$ and $P_z=9$ at a point outside the plane; $9>23-16$. (This is why the tree branches a little before the rule applies.)

**V4 (invalid: four blocks).** V1 with direction 5 added to $D$ (`... 36` replaced by `37`, list `1 2 3 5 6 ...`): the labels lie in the blocks 0, 1, 2, 3.

**V5 (invalid: wrong plane).** V1 with `<v>` = 4 instead of 2: direction 2 is not a class direction of $\{0,1,4,5\}$. V1 with `<p>` = 4: (R2) fails ($M_z=8$, 24 outside the plane).

**V6 (invalid: value).** V1 with $\tau=\frac{14174}{3}$: $B_R=4725>\tau$.

## 5. How a generator finds a record (not part of the certificate)

`pbb` with `PBBRULER=1` tests the rule only at nodes that (D)/(F) does not close, before branching: for each of the 10,416 planes it takes, for each of the six classes, the block that holds most of the placed labels of the class; if these six blocks are three blocks, each for two non-complementary classes (a top), $D$ = the directions both of whose labels lie in the block of their class; then the test of Section 3 with $\tau=4725$. Any other way of choosing $(\pi,D)$ is as good: the checker verifies the hypotheses.

## 6. First results [computed; exact check by `tree_check_fast` with rule (R), file mode and stream mode]

| child | without rule (R) | with rule (R) |
|---|---|---|
| DT node 0, child 1 (free label to a new block) | designs: not closed after 8,200,652 leaves; estimate $10^9$ to $10^{11}$ | **closed**: 810 inner nodes, 26,361 leaves, of which 27 closed by rule (R) ($\lvert D\rvert$ = 36: 18, 37: 8, 38: 1); tree 173 MB; generation 60 s on one core; exact check OK, largest leaf bound 4725 |
| DT node 0, child 0 | designs: 5,720,319 leaves | closed after 3,450 bound evaluations, 5 nodes by rule (R) (generator; exact check with the next package) |

The 27 records were also verified by the Python reference function (27 of 27 valid).
