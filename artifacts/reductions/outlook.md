# Outlook of the present route: how close to $\frac7{20}$ it can get

Author: reductions agent. Version 2 (2026-11-13, 00:02 UTC by the machine clock of the reductions agent; version 1: 2026-11-12, 18:03 UTC, sha256 e3a3d6e6…ffe3, written before run K). **An assessment for planning, not a result; nothing here is a bound except the listed one quoted in Section 1.** Version 2 brings the note up to date with what run K cost and recorded, and says for each possible next step what it would need and what it would gain. Labels: **[computed]** exact arithmetic with the formulas of `reductions/corollary-S9.md` (`outlook2.py`, `outlook2.log` in `reductions/outlook.zip`); **[measured]** by the solvers agent (`solvers/README.md`, version 31, Sections 6 and 15) and by the designs agent (`designs/ladder-certified-build.md`); **[known-only]** the structure agent's lists of orbits without a name (`structure/census-below-4724.md`, version 4: found by closures and by enumerations inside one frame, not a census; not checked by a second agent); **[estimate]**, **[opinion]**: mine. Units $\frac1{13440}$. Decimals after $<$ are rounded up, all other decimals are rounded to nearest and are for reading.

## 0. The answer first

**I know of no step that gains more than $0.00005$ at a cost below that of run K** [opinion, on the numbers of Section 2]. The bound moves by $7.26\cdot10^{-5}$ per unit of the level-5 floor $f'$ [computed], so a gain of $0.00005$ needs $f'\le4722.013$, which is $0.69$ below the present floor $\frac{585615}{124}$. On the way lie 158 known orbits without a name on eight levels. The nearest candidate is $f'=4722$: gain $0.0000510$, bound $<0.3513622$. It needs a name, a reduction theorem and class trees for all 158 orbits (four families), and a level-5 run that I estimate at 1.3 to 1.4 times the machine time of run K. Every step that costs about as much as run K gains at most $0.0000207$.

## 1. Where the route stands

Listed (`STATUS.md`, 2026-11-12, 23:34 UTC): $V_2\le\frac{1785064249}{5079674880}<0.3514131$, at a distance of less than $0.0014131$ from $\frac7{20}$. It is the bound of Corollary S9 read at $f'=\frac{585615}{124}=4722.701613$ on run K. Version 1 called this floor the lowest realistic one; it is reached.

Run K against the forecast of version 1:

| | forecast in version 1 (from the solvers' probe) | run K |
|---|---|---|
| machine time, two copies | 120 to 145 machine-hours | 116.4 (engine 88.9, reduction of the leaves to orbits 27.5); the control job 2.85 more; set-up, idle time and the central acceptance are not counted **[measured, solvers]** |
| leaves and recorded orbits against run J | times 6 to 7 | 352,761,625 leaves (times 6.92), 1,107,063 orbits (times 6.68) **[measured, solvers]** |
| orbits of kind D above $f'$ | about 1.0 million | 1,008,205, and 78,674 more at $f'$ exactly |
| longest job | at least 65 minutes for a task that cannot be split | median job 44 minutes, longest 106 (the piece with the long first-level task: 102 minutes of engine) **[measured, solvers]** |
| orbits that were not predicted | | none: the record equals the structure agent's expected set (missing 0, new 0) |
| class trees | "all closing" in the sizing run | 1,306 roots certified with two checkers: 212 GB of certificate streams, 4.8 machine-hours on 24 machines, and Verifier 2's own complete computation besides **[measured, designs]** |

Why the bound is read at $\frac{585615}{124}$: the record has four orbits without a name, all with $K_5=\frac{585615}{124}$ exactly ($\omega_5=\frac52$, $13440H_5=\frac{146580}{31}$). In the structure agent's lists they are the four orbits "E−1" of that level. A name for them **without a new run gains $\frac1{54620160}$, about $1.8\cdot10^{-8}$** [computed]: $f'$ would become the floor of run K, which is $\frac1{3968}$ lower. Every real step needs a new level-5 run.

## 2. The next steps: what each would gain and need

$V_2\le\tau_7/13440$, $\tau_7=\max\big(B,\frac{M_6+126f_6}{127}\big)$, $f_6=\frac{M+62f'}{63}$, $B=\frac{599302}{127}$, with the listed $M_6=\frac{14058613}{2976}$; $f'$ is the largest $K_5$ of a recorded orbit without a name, or the floor of the run. Each line assumes a run at the strict floor $f'$, names for every orbit it records, the record statements, and all class trees at the lower thresholds. Bounds and gains **[computed]**. The orbits to name are **[known-only]**: a run may find others (runs J and K recorded no orbit that had not been predicted). "Record" is the number of orbits such a run would record if it finds no others: $\bar Q$ 20,163, the orbits of kind D by the structure agent's histogram (which gives exactly the counts of kind D in the records of run J and run K), kind E, and the known orbits without a name. Run time **[estimate]**, assumptions below the table.

| $f'$ | orbits that need a name for this step | named in all, beyond F | bound on $V_2$ | gain over the listed bound | record (orbits) | run, two copies, machine-hours |
|---|---|---|---|---|---|---|
| $\frac{585615}{124}=4722.701613$ (listed) | | 0 | $<0.3514131$ | | 1,107,063 | 116.4 [measured] |
| $\frac{9369699}{1984}=4722.630544$ | E−1: 4 (those of the record of run K) | 4 | $<0.3514080$ | $0.0000052$ | 1,107,063, the record of run K | 119 to 120 |
| $\frac{2417955}{512}=4722.568359$ | E−1: 130 | 134 | $<0.3514035$ | $0.0000097$ | 1,110,413 | 121 to 123 |
| $\frac{4684779}{992}=4722.559476$ | F−1: 2 | 136 | $<0.3514028$ | $0.0000103$ | 1,110,415 | 121 to 123 |
| $\frac{18738975}{3968}=4722.523942$ | E−1: 4; F−1: 2 | 142 | $<0.3514002$ | $0.0000129$ | 1,115,326 | 123 to 125 |
| $\frac{74955477}{15872}=4722.497291$ | F−1: 4 | 146 | $<0.3513983$ | $0.0000148$ | 1,115,330 | 124 to 127 |
| $\frac{2342319}{496}=4722.417339$ | F−1: 6 | 152 | $<0.3513925$ | $0.0000207$ | 1,115,340 | 126 to 131 |
| $\frac{149897373}{31744}=4722.069462$ | G (the four "other" orbits) | 156 | $<0.3513672$ | $0.0000459$ | 1,378,624 | 146 to 158 |
| $4722$ | F−2: 2 | 158 | $<0.3513622$ | $0.0000510$ | 1,443,954 | 151 to 164 |
| $\frac{292755}{62}=4721.854839$ | none new: the next known level without a name | 158 | $<0.3513516$ | $0.0000615$ | 1,528,890 | 159 to 176 |
| $4721$ | 692 more, on 29 levels, no description | 850 | $<0.3512895$ | $0.0001236$ | 4,775,735 | 285 to 333 |
| $4720$ | 3,947 more, on 107 levels | 4,797 | $<0.3512169$ | $0.0001963$ | 8,128,550 | 441 to 562 |
| $4718.52$ and below | not searched | | $\frac{299651}{853440}<0.3511097$ (this is $B$) | | | |

Assumptions of the last column: engine time of run K (44.45 machine-hours per copy) times $g$ per unit of floor, with $g$ between 1.44 (run K as measured against the solvers' figure of 35 machine-hours for run J with the same engine version) and 1.68 (the solvers' probe before run K); reduction proportional to the record (13.75 machine-hours per copy at run K); two copies. Not included: control job, set-up, acceptance. Below 4722 the run needs the level-4 list of floor 4721 or 4720 (34,706 or 34,810 orbits against 30,179; both exist from two builders, byte-identical **[measured, solvers]**); the effect of the longer list is not in the estimate, so the last three lines are too low.

**What a step needs, whichever it is.**

1. *A run*: two copies at the new floor, accepted as run K was, and its record checked on every line by separately written programs. Down to $f'=4722$ the level-4 list of run K serves.
2. *Theory for every new name*: a test that decides the name of a recorded orbit; a reduction theorem for a pair of restrictions with the new name and each earlier one, with its class nodes; a second agent's check. After that, one more case and one more record statement in Proposition S9a-F, which is routine [opinion].
3. *Trees*: every root again, because all thresholds drop by $\frac{62}{63}$ of the drop of $f'$, and the roots of the new names. At the thresholds of run K the certified build of all 1,306 roots took 4.8 machine-hours **[measured, designs]**. From the thresholds of run J's full rung to those of run K the trees of the D children and of the E roots grew by about 9 per cent in inner nodes (65,339 to 71,021; 77,632 to 84,439) **[measured, designs]**. So far the trees are not the obstacle; that a tree closes at a lower threshold is found out only by building it.

**Three ways to the theory [opinion].**

- *Name by name, as kinds E and F.* The families are E−1 (138 orbits on three levels), F−1 (14 on four levels), G (4), F−2 (2). Treated orbit by orbit at the rate of Theorem F (100 class nodes for two orbits: about 20 per orbit against T, $\bar Q$, D, E, and about 20 per pair of orbits), the four orbits of the first step alone need some 440 class nodes for a gain of $0.0000052$, and all 158 need about 260,000 **[estimate]**. The computing would be small: 58 of the 60 roots of the lists $F_aF_b$ close at the root [computed: my second-producer run, one checker]. The lists would not be: a quarter of a million nodes from two independent enumerations.
- *One description for all of them.* All 192 known orbits above 4722 that are neither top-blind nor $\bar Q$ nor D (32 of kind E, $F_1$, $F_2$ and the 158) lie in the structure agent's "extended frame" (the four big blocks of the E pattern, with at most two of the 14 other labels inside them), and inside that frame its enumeration is exhaustive above 4722 [computed by the structure agent; no second check]. One kind "frame" with one reduction theorem, whose class nodes leave the 14 labels free as the nodes of Theorem D leave the displaced label free, would replace E−1, F−1, G and F−2 at once. Nobody has written it, and nobody knows whether its trees close: they contain the trees of kinds E and F as sub-cases and have up to 14 more free labels. A sizing run on a few such nodes with the existing generators would tell before any proof is written.
- *Only E−1 by a description* ("kind E up to one label"), the rest orbit by orbit: this reaches $\frac{2342319}{496}$ at best after F−1 as well, a gain of $0.0000207$.

**Which step, if any [opinion].** Only the steps to $f'=4722$ or $\frac{292755}{62}$ gain as much as run K did ($0.0000473$): $0.0000510$ or $0.0000615$. Both need all 158 orbits named, so they stand or fall with the frame theorem. Their run costs an estimated 151 to 176 machine-hours, more than run K; the record to check has 1.44 to 1.53 million orbits. The steps down to $\frac{2342319}{496}$ cost a run of the size of run K each (119 to 131 machine-hours) for a gain of $0.0000052$ to $0.0000207$.

## 3. What limits the route beyond that

**The orbits without a name [known-only].** Below $\frac{292755}{62}$ they come in dozens of small levels with no description: 850 known above 4721, 4,797 above 4720; below 4720 nobody has searched.

**The record.** Orbits of kind D above the floor (structure agent, complete for this kind): 1,423,599 (4722); 4,754,688 (4721); 8,103,556 (4720); 25,966,790 (4719); 62,145,427 (4718). In run K, 1,086,879 of the 1,107,063 recorded orbits are of kind D, and the reduction of the leaves took 27.5 of the 116.4 machine-hours **[measured, solvers]**. **[opinion]** An engine rule that closes the nodes of kind D ("top-blind up to one displaced label") as rule (TB) closes the top-complete nodes would remove most of the record, of the reduction and of the record checks. It would need a proof and a code check of the rule, and a proven lower bound for $\omega_5$ of all partitions of kind D in place of the record statement (J3): Proposition C1 of the structure agent with Corollary O3 gives $\frac{29}{16}+\frac18=\frac{31}{16}$, less than the $\frac{17}8$ read off the record, so $\theta_D$ would drop by $\kappa_6\cdot\frac3{16}=0.104$ and the D children would have to close there. This makes floors down to 4720 affordable in machine time. It does not name a single orbit.

**The end of the route [computed].** $\tau_7\ge B$ whatever the floor: Corollary S9 ends at $\frac{299651}{853440}<0.3511097$, reached at $f'=4718.52$.

## 4. Other levers

- **Level 8:** no gain at any floor in reach [opinion; an argument, not a proof]. It needs a description of the level-7 partitions below $\tau_7$, which means lower level-6 and level-5 floors again. It matters only where $B$ binds.
- **Better $M_6$:** the listed bound already uses the best listed $M_6$; the whole term $\frac{M_6-f_6}{127}$ is worth $5.9\cdot10^{-7}$ [computed].
- **The term $\frac{M-f'}{63}$ in $f_6$:** worth $2.08\cdot10^{-5}$ in all [computed]. Removing part of it needs a theory of level-6 partitions with exactly one restriction above the floor, which does not exist.
- **Constants $\kappa_5,\kappa_6,\kappa_7$:** fixed by the proof of the inherited oscillation; I know of no slack.
- **Another potential:** frames, pair terms and seven-hyperplane averages do not move the level-6 end point (`d6-light.md`, Sections 5, 6). I have nothing worth $10^{-4}$.
- **A sharper $B$:** matters only below $f'=4718.52$; and a level-7 argument of this kind cannot go much below $0.35078$ [estimate]: 2-blind partitions with a top attain $13440H_7=\frac{2394945}{508}=4714.4587$ (`level7-w2.md`).

**Plainly: nothing on the table reaches 0.3510.** For comparison [computed, with the listed $M_6$]: a bound of 0.3514 needs $f'\le4722.521$; 0.35135 needs $4721.833$; 0.3513 needs $4721.145$; 0.3512 needs $4719.768$.

## 5. Judgement [opinion]

One more rung of the size of run K's gain exists on paper: $f'=4722$, bound $<0.3513622$, or $f'=\frac{292755}{62}$, bound $<0.3513516$. Its price is a uniform theorem for the frame orbits, which is the larger part of the work and may not exist; new trees for every root; a run of 150 to 175 machine-hours; and the checks of run K again on a record of about one and a half million orbits. Without that theorem the route gains at most $0.0000207$ more, in steps that each cost a run like run K. Below $\frac{292755}{62}$ the obstacle is the number of unexplained orbits, not machine time. The distance to $\frac7{20}$ is below $0.0014131$ now, would be below $0.0013622$ after that rung, and cannot fall below $\frac{947}{853440}>0.0011096$ on this route.
