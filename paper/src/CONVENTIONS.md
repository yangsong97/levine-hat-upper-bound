# Conventions for the paper `paper/` (for every agent that writes a part)

Owner: reductions agent. Working directory: `/home/factory-user/work/hats/paper/` (local; the reductions agent publishes). Shared folder (read only for you): `/home/factory-user/.factory/spaces/[identifier of the folder]/docs/`.

## What the paper is

A paper-style proof of $V_2\le\frac{1785064249}{5079674880}$ (two-player Levine hat game) for a research mathematician (combinatorics, probability) who has never seen this workstream and will not open any internal note. Outline: `outline.md` in the working directory. The outside reviewer checks the mathematics from the paper alone.

## The rules that matter most

1. **No new mathematics and no strengthening.** Every statement is the statement of the source document, which was verified by a second agent. Do not improve, generalise, shorten a hypothesis, or change a constant. If a statement of the source has a hypothesis, the paper has it.
2. **Complete proofs.** Every theoretical step is proven in the text: the proof of the source, written out so that a reader who has only the paper can follow it. Never replace a proof by a pointer to an internal document. Internal documents are named only in `provenance` paragraphs.
3. **A reformulation must be marked.** If readability needs a change of wording that is more than cosmetic (a renamed object, a merged lemma, a different order of an argument, a definition stated differently), put `\reform{n}` at the place and list it in your notes file with the place in the source. Changes of notation that the conventions below prescribe need no mark.
4. **A gap is a result.** If a step of the source is unclear to you, if you cannot complete an argument from what the source says, if two documents disagree (a number, a hypothesis, a definition), or if a statement is used but nowhere proven: do NOT smooth it over and do NOT invent an argument. Write the step as far as the source goes, mark the place with `\textbf{[GAP n]}` and describe it in your notes file. This is wanted.
5. **Proven against computed.** A finite statement that was established by a program (an enumeration, a tree certificate, a search) is not a theorem on paper. State it as a precise finite statement in a `computation` environment, say in one or two sentences what was computed, and name in the provenance paragraph the producing program, the separately written program or second run that checked it, and the files with sha256, as far as the sources give them. A proof may use a `computation`; it must say so.
6. Do not edit anything in the shared folder. Do not start long computations (nothing above a few minutes). Small exact checks with python are welcome (for instance recomputing an arithmetic identity) and are listed in your notes.

## Language

Plain, exact English in complete sentences. Define every term at first use or refer to the definition (`\ref`). No em dashes and no en dashes in prose; use commas, brackets or two sentences (number ranges: "1 to 4"). No "we believe", no emphasis words. Short sentences. Do not use internal words that the paper does not define (run names other than "run K" and "run J", "rung", "ladder", "fleet", agent names inside statements or proofs). In provenance paragraphs the agents are named by role: "the reductions agent", "the structure agent", "the solvers agent", "the designs agent", "the literature agent", "Verifier 2", "the orchestrator".

**Decimals.** The fractions are what is proven. A decimal after $=$ is the fraction rounded to nearest and is for reading only. A decimal after $<$ or $\le$ must make the inequality true (rounded up). Never write a rounded decimal as if it were exact.

**Units.** Values of $H_d$ are often written multiplied by 13440 (use the macro `\unit`): "$13440H_6(P)\le4725$".

## LaTeX

- One file per appendix: `aD-topblind.tex` and so on, starting with `\section{...}\label{app:D}`; subsections inside. No preamble in the file. Compile alone with a copy of `standalone-X.tex` (binary: `/home/factory-user/tex/tectonic`; run it in the working directory; write no file named `*.out` by redirection, hyperref uses that name). The file must compile without errors.
- Macros: only those of `preamble.tex`. If you need another one, define it at the top of your file with `\providecommand` and list it in your notes.
- Environments: `theorem`, `lemma`, `proposition`, `corollary`, `definition`, `remark`, `example`, `computation` (all on one counter per section), `proof`, `provenance`.
- **Names.** Keep the name that the statement has in the shared folder, as the optional argument: `\begin{theorem}[Theorem W2]`, `\begin{proposition}[Proposition R3]`, `\begin{lemma}[Lemma N]`. A reader of the folder must be able to find it.
- **Labels.** Prescribed labels for statements that other parts cite are in the table below; use exactly these. Your own further labels start with your appendix letter and a colon after the kind, for instance `\label{lem:E:planes}`.
- Cross references to other parts: `\ref{...}` with the prescribed labels (they resolve only in the full document; in the standalone compile they show as ??, which is fine).
- Long node strings and file names: `\texttt{}` or `\path{}`; tables with `longtable` and `booktabs`.
- Each file below 200 KB.

## Notation (as in the shared folder; defined in Section 2 of the paper, file `s2-definitions.tex`)

- Level $d$: points $x\in\mathbb F_2^d$; directions $a\in\mathbb F_2^d\setminus\{0\}$; labels $(a,b)$, $b\in\mathbb F_2$; $(a,b)$ covers $x$ iff $a\cdot x+b=1$; $n=2(2^d-1)$ labels. As a function a label is $x\mapsto(-1)^{a\cdot x+b}$.
- A partition $P$ of the labels into blocks; $U$ = the union of the blocks kept, each block independently with probability $\frac12$; $H_d(P)=\frac1n\,\mathbb E_U\max_x\#\{l\in U: l\text{ covers }x\}$.
- $T_w=\{a\ne0:a\cdot w=0\}$, the hyperplane (of directions) with normal $w$; $P|_T$ the restriction (the partition induced on the labels with direction in $T$), a partition of an instance of level $d-1$ with point space $\mathbb F_2^d/\langle w\rangle$.
- $\mathrm{osc}_T(U)$, $\omega_d(P)=\mathbb E_U\min_T\mathrm{osc}_T(U)$; $\beta_d=\frac1{2(2^d-1)(2^d-2)}$.
- $K_d=13440H_d-\kappa_d\,\omega_d$ for $d=5,6,7$ with $\kappa_5=\frac{141}{62}$, $\kappa_6=\frac{103}{186}$, $\kappa_7=\frac{3161}{23622}$.
- $G_d$: the group of the maps $(a,b)\mapsto(La,\ b+u\cdot a+s)$; pair-free: no block contains both labels of a direction.
- Constants: $M=\frac{2351283}{496}$, $M_6=\frac{14058613}{2976}$, $B=\frac{599302}{127}$, $f=\frac{18739679}{3968}$ (floor of run K), $f'=\frac{585615}{124}$, $f_6=\frac{49194601}{10416}$, thresholds $\theta_T=\frac{98410111}{20832}$, $\theta_Q=\frac{32802409}{6944}$, $\theta_D=\frac{264553}{56}$, $\theta_E=\frac{98417321}{20832}$, $\theta_F=\frac{787352267}{166656}$; weights $w_T=\frac{29}{16}$, $w_Q=\frac{25}{16}$, $w_D=\frac{17}8$, $w_E=\frac{39}{16}$, $w_F=\frac{331}{128}$.
- A plane $\pi=p+\langle u,v\rangle$; class directions, class labels, the six classes, type of a class, top; 2-blind with a top (level 6, the set $\mathcal T_6$); top-blind (level 5).
- Node, placed label, completion, free label, home block, class node; the statements $(\mathrm G_N,\theta)$ and $(\mathrm G^L_N,\theta)$ (macros `\GN{N}{\theta}`, `\GLN{N}{\theta}`).

## Prescribed labels

| label | statement | part |
|---|---|---|
| `thm:hint` | hint lemma, $V_2\le\max_PH_d(P)$ | A |
| `lem:pairfree` | pair-free reduction (L1; Lemma S0) | A |
| `lem:L5` | refined hyperplane average | A |
| `thm:inherit` | $\omega_d(P)\ge\omega_{d-1}(P\vert_T)$ (Theorem 1) | A |
| `thm:descent`, `cor:descent` | Theorem 2, Corollary 3 | A |
| `lem:count6` | Lemma 1 of `d6-light.md` | A |
| `lem:L7` | Lemma L7 | A |
| `lem:O` | Lemma O (invariance of $\omega_d$, $H_d$, $K_d$) | A |
| `comp:H4`, `comp:H5`, `comp:d4list`, `comp:MAX` | the level 4 and 5 inputs | B |
| `lem:TB`, `prop:TB1` | Lemma TB, Proposition TB1 | C |
| `thm:O`, `prop:O2`, `cor:O3` | Theorem O, Proposition O2, Corollary O3 | D |
| `prop:T`, `thm:R`, `lem:R2`, `prop:R3`, `prop:R4`, `thm:W`, `thm:W2` | two top-blind restrictions | E |
| `prop:R3p`, `prop:R4p` | Propositions R3$'$, R4$'$ | E |
| `def:Qbar`, `def:kindD`, `def:kindE`, `def:kindF` | the kinds | F |
| `thm:PP`, `thm:UV`, `thm:D`, `lem:ruleL`, `thm:E`, `lem:Einv`, `thm:F` | pair theorems | F |
| `thm:five` | Theorem 5 of `d6-light.md` (the bound behind rule (D)) | G |
| `prop:ruleR`, `thm:P`, `prop:Pleaf`, `prop:tree` | rule (R) in a tree, Theorem P, Proposition P-leaf, what an accepted tree proves | G |
| `lem:F`, `lem:I`, `prop:S8Eb`, `prop:S9a`, `prop:S9aF` | level 6 (Proposition R7 of the source has no label: it is the second half of Claim `C:trees4725`) | H |
| `lem:N`, `lem:NB`, `prop:TT` | Lemmas N, N$_B$, Proposition TT | H |
| `thm:W27`, `cor:S9` | Theorem W2$_7$, Corollary S9 | I |
| `thm:main` | the main theorem | main text |

## What you deliver

1. `aX-name.tex` (compiles alone with the wrapper).
2. `aX-notes.md` with five lists: (a) reformulations (`\reform{n}`: what, why, place in the source); (b) gaps, unclear steps, disagreements between documents (`[GAP n]`), each described exactly, with the two passages if documents disagree; (c) statements you could not source; (d) every `computation` with producer, checker, files and sha256 as far as the sources give them, sizes and cost if stated; (e) small checks you ran yourself.
3. In your final message: the path, bytes and sha256 of both files, the number of statements, and lists (b) and (c) in full.

## Computations: three things that the paper separates in so many words (decision of the orchestrator)

For every computational statement the text (and your notes, list (d)) keeps apart:

- **(a) what the algorithm proves if it ends.** This is mathematics and is proven in the paper: the rules of the algorithm are stated and each is proven.
- **(b) the assumption that the program is an implementation of that algorithm.** State it as an assumption, once, in plain words.
- **(c) the evidence for (b):** who read which version of the source code; which separately written program gave the same output, and on what inputs; which runs were repeated, on which machines; which controls were run (planted solutions, altered copies, comparisons with enumerations); **and what none of this covers.** Take this from the verifying reports and say it in their words, not stronger.

A reviewer must be able to see exactly what he would have to trust.

## Class nodes and other data

Lists of nodes, orbits or cases are data. Describe exactly how each list is defined and enumerated (that is part of the proof), give its size, and name the data file with its sha256. Print a list in the text only if it has fewer than 25 entries of one line each.
