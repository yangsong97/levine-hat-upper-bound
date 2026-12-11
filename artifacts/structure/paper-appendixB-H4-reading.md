# Second reading of the proof of max H_4 = 57/160 (paper, Appendix B, Sections B.1 to B.3)

Structure agent, 19 November 2026, version 1. A reading report with my own computations; it adds no statement to the chain.

**What was read.** `paper/stage4a-appendixB.zip` (sha256 `ba6267f64d83ebf9ec5a30a67ff2e8b895ec0f926cf15653c622811d490dbbd6`), member `aB-inputs.tex` (sha256 `3482c5e3a967342038a9365b69f73987eb4109056cc4489a8939bdf366ce7562`, 698 lines), **lines 30 to 194**: Section B.1 (notation; Lemmas `lem:B:sorted`, `lem:B:avg`, `lem:B:sym`, `lem:B:placed`), Section B.2 (Computation `comp:B:d3`, the table of level 3), Section B.3 (Computation `comp:H4`; Definition `def:B:A4`, the search A_4(L); Proposition `prop:B:A4` and its proof). The file `aB-inputs.tex` of the present `paper/paper-src.zip` (sha256 `721303b436cf9ec055ea1f682f86a0afdc7997f064844d77f48b4f788c81a1ed`) differs from the file that I read in one line (line 673, a typesetting command); lines 30 to 194 are the same.

**What these lines cite, and which copy I read.** Definitions `def:H`, `def:restriction`, `def:omega`, `def:group`, `def:node` in `s2-definitions.tex` (sha256 `2e083d7c1a34195716753609bec7b5baaf81bd0fb9a05a8933a8aac7bb3120fa`, the same file in the present `paper-src.zip`); Lemmas `lem:A:restr`, `lem:L5`, `lem:O`, `lem:pairfree` in `aA-descent.tex` (my copy of stage 3, sha256 `2827d5a227b0d817c9d486255972a62c86d7586733f02892bfe6ef96f888828f`; the file of the present `paper-src.zip`, sha256 `7d2357c7121e0f50d1ded5d368013a13bf107c5ec04b747dcac48929662b20c7`, differs from it in seven lines, all of them provenance paragraphs: 113, 162, 256, 304, 381, 438, 469; no statement and no proof differs).

**Conditions of the reading.**
- I read separately from Verifier 2. I did not read its report on this proof and exchanged nothing with it. No sub-agent was used.
- I am not the author of the proof of Proposition `prop:B:A4` or of the programs behind it (literature agent: `d3table`, `d3orbits`, `d4bb`; solvers agent: `d4search`). **I opened none of these programs, before or after.** My program was written from the text of the appendix and of Section 2 only.
- I read the numbers of the run of `d4bb` in the appendix before I ran my program. The agreement of counts below is therefore **not a blind one**.
- After my program was finished and had run, I compared my output files with the *data and log files* (not the programs) of `literature/baseline-code-logs.zip` (sha256 `a8ae5957a703e3bbd3dbc45156e672c6f56b4120da3b2a9f6b41c346f77c6a00`).
- I had met the argument before. In `structure/verification-solvers.md` ("proofs only") I checked the proofs of the rules of the solvers agent's list builder, which use the same root normalisation and the same hyperplane average (the appendix says so in line 170). That check and this reading are by the same reader.
- **Two of the statements go back to me, and for them I am not an independent second person.** By the provenance paragraph (line 89) the proof of Lemma `lem:B:sorted` is the one of my report `structure/verification-solvers.md`. Lemma `lem:L5` of Appendix A, of which Lemma `lem:B:avg` is a rescaling, is my statement B3 (`structure/notes-limits-and-solvers.md`). By the provenance paragraph of Appendix A (line 256), L5 was verified by the literature agent and derived again by Verifier 2; I did not open those two reports for this reading.

**Marks.** *[read]*: I read the step and found it correct. *[re-derived]*: I derived it again myself. *[computed]*: exact computation in integers by my own program on the complete set named. *[tested]*: a test on a sample; a sample is not the statement. *[relied on]*: not checked by me.

---

## Result

1. **No error and no gap found in lines 30 to 194.** Each of the four lemmas and the proposition is **verified** as a proof (Section 1). I have six remarks on wording, each a step that is immediate and that the text does not say (Section 4). None of them is a gap in my judgement; none touches the statement.
2. **The reduction from "all partitions of level 4" to what the search visits is complete as written** (Section 2). Every partition that the search does not visit is excluded by a statement that is proven in Section B.1 or in the proof of the proposition. These proofs use, from outside Appendix B, Lemma `lem:L5` and Lemma `lem:O` of Appendix A and the definitions of Section 2, and nothing else. Lemma `lem:pairfree` is not used: the search treats all partitions.
3. **Own computations** (Section 3), all exact, by a program of my own:
   - the table of level 3, all 190,899,322 entries: every number of Computation `comp:B:d3` (a count on the table) is reproduced, and my table file has the sha256 `374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8`, which is the hash of the literature agent's table;
   - the 93 orbits with N ≥ 81920 (and the 585 with N ≥ 81152, the 3,608 with N ≥ 80576); my 585 orbit representatives, written in the format of the literature agent's root file, give that file byte for byte, so **the root file of the run of the claim is now reproduced by a second agent**; my 3,608 representatives in the same format have the sha256 `cd30135c…30ad` that line 119 names for the root file of the list builder;
   - **the search A_4(72) itself, complete, with my own implementation: 93 roots, 6,791,056,166 nodes below the roots, 16,671,664 leaves, every leaf evaluated from the definition, largest value h = 4788 on 832 leaves, no leaf above 4788.** With Proposition `prop:B:A4` this gives max H_4 = 57/160 a second time. Nodes, leaves, tasks, the 242 different leaf values with the number of leaves of each, and the 832 best leaves are equal to those of the stored run of `d4bb`;
   - the printed partition `010102010323010414140414040414` has H_4 = 57/160 exactly (plain Python, fractions).
   This second run uses the **same method** (the search A_4 and its proof) with other code. It does not test the proposition; Section 3.3 says what I did to test the method without it: a complete enumeration of the 2^29 partitions with at most two blocks, which agrees with the search restricted to two blocks; and an annealing sample of 1.5 · 10^9 evaluations from the definition, which reaches 4788 in 4,795 restarts and never exceeds it. Neither is the claim.
4. **What I did not check** is in Section 5. The main points: whether `d4bb` implements A_4 (I did not open it; my statement is about my own program); my program has been read by nobody else.

---

## 1. The statements, read as proofs

| statement | lines | verdict | how |
|---|---|---|---|
| "Integers and units" | 32–36 | **verified** | re-derived |
| "Hyperplanes", block strings | 38–40 | **verified** | re-derived |
| Lemma `lem:B:sorted` | 44–51 | **verified** | read; tested on 606 subspaces (my own proof in origin, see the head) |
| Lemma `lem:B:avg` | 53–65 | **verified**, given Lemma `lem:L5` | constants re-derived; proof of L5 read again and re-derived; tested |
| Lemma `lem:B:sym` | 67–77 | **verified** | read and re-derived; tested |
| Lemma `lem:B:placed` | 79–86 | **verified** | read |
| Computation `comp:B:d3` and "How the table is used" | 94–105 | numbers **reproduced**; the statements on prefix maxima **verified** | computed; re-derived |
| Definition `def:B:A4` | 133–142 | well defined; the claim inside item (2) **verified** | re-derived; checked by my program for all 14 hyperplanes |
| Proposition `prop:B:A4` | 144–158 | **verified** | read and re-derived, step by step |
| "From the proposition to the computation" | 160–162 | **verified**; numbers **reproduced** | re-derived; computed |

### 1.1 Integers and units (lines 32–36) — verified [re-derived]

- 14 H_3(Q) is the average over the 2^k choices of kept blocks (k ≤ 14 blocks) of an integer, so N(Q) = 2^14 · 14 H_3(Q) is an integer; the same with 30 and k ≤ 30 for N30.
- 13440 H_4 = 13440 N30 / (30 · 2^30) = 448 N30 / 2^30. 13440 H_3 = 13440 N / (14 · 2^14) = 960 N / 16384 = 15 N / 256.
- T_8 = {a ≠ 0 : a·8 = 0} is the set of the directions without the bit of value 8, that is {1,…,7}; its labels have the indices 2(a−1)+b = 0,…,13.
- N_n(P) does not depend on the transport: Lemma `lem:O` (d).

### 1.2 Lemma `lem:B:sorted` (lines 44–51) — verified [read; tested]

Steps of the proof, each read:
1. *A basis b_0,…,b_{r−1} of W with different highest bits p_0 < … < p_{r−1}, b_k having the bit 0 at p_l for l ≠ k.* Used without proof; it is the reduced echelon form (Remark W1 gives the two lines).
2. *The bit of w(I) at p_k is 1 iff k ∈ I.* Only b_k has a 1 at p_k. Correct.
3. *For I ≠ J and k the largest index in exactly one of them (say in I): w(I) > w(J).* Above p_k only the b_l with l > k contribute (b_k and the b_l with l < k have their highest bit at or below p_k), and these are the same for I and J; at p_k the first has 1 and the second 0. Correct.
4. *So w_i = w(I) for the set I of the bits of i.* The order of the integers Σ_{k∈I} 2^k is decided by the same rule (the largest index in which I and J differ), and the 2^r elements w(I) are all of W. Correct. Hence b_k = w_{2^k}, w_i + w_j = w_{i⊕j}, and w_i·x = Σ_{k∈I} b_k·x = i·ψ(x).
5. *ψ is linear and onto.* Its components are the linear forms x ↦ b_k·x with independent b_k. Correct.
6. *Hyperplane.* ψ(x) = 0 iff a·x = 0 for all a ∈ T_n iff x ∈ ⟨n⟩ (the orthogonal space of a subspace of dimension d−1 has dimension 1 and contains n). So ψ induces a linear bijection of F^d/⟨n⟩ onto F^{d−1}, a transport in the sense of Definition `def:restriction`, and the label (w_i, b) is the label (i, b) composed with ψ. Since i ↦ w_i is increasing, the order of the indices 2(w_i−1)+b is the order of the indices 2(i−1)+b. Correct.

Test [tested]: all hyperplanes and 60 random subspaces of each of the levels 2 to 7 (606 subspaces): the three identities, "onto" and the kernel hold; 0 failures. For 40 random partitions of level 4 and all 15 hyperplanes (600 cases), N of the labels of T_n, read in the order of their indices as a partition of level 3, equals N_n computed from the definition over the 16 points without a transport: 0 differences.

### 1.3 Lemma `lem:B:avg` (lines 53–65) — verified, given Lemma `lem:L5` [re-derived; tested]

- (a) Lemma `lem:L5` with d = 4: H_4(P) ≤ (1/15) Σ_T H_3(P|T) − β_4 ω_4(P), β_4 = 1/(2·15·14) = 1/420. Times 13440: (13440/15) · N_n/(14 · 2^14) = 896 N_n / 229376 = N_n/256, and 13440/420 = 32. ω_4 ≥ 0 because an oscillation is not negative. Correct.
- (b) d = 5: β_5 = 1/(2·31·30) = 1/1860, and 31 · 13440/1860 = 224. Correct. (Part (b) is not used in Sections B.1 to B.3.)
- **Lemma `lem:L5` itself** (`aA-descent.tex`, lines 219–251). I read its proof again and re-derived every line: the identity g_{T_t}(x) = ½(g(x) + g(x+t)); Σ_x g(x) = 0; the sum over t ≠ 0 of g_{T_t}(x_+) − g_{T_t}(x_−) equals (m−2)·osc(U); the summand of t_0 = x_+ + x_− is 0; the case of a constant g; the passage to expectations through the complement symmetry (equation `eq:A:max`) and Lemma `lem:A:restr` (d) (lines 169–199, read again); the division by n_d = 2(m−1). I found no error. As said in the head, the statement is mine in origin, so this is not an independent check.
- Test [tested], plain Python with fractions, ω_4 from Definition `def:omega`: (a) on 180 partitions of level 4 (120 random with at most 6 blocks, 60 at a distance of at most three labels from the printed one): 0 violations; the smallest gap is 0. **The printed partition has equality in (a):** its 15 numbers N_n are twelve times 82944 and three times 79872, the sum divided by 256 is 4824, ω_4 = 9/8, and 4824 − 32 · 9/8 = 4788 = h. (b) on 4 random partitions of level 5: 0 violations. In my search every one of the 16,671,664 leaves at L = 72 satisfies h ≤ (Σ N_n)/256 [computed].

### 1.4 Lemma `lem:B:sym` (lines 67–77) — verified [read and re-derived; tested]

- (a) (La)·w′ = a·(L^T w′) = a·w for w′ = (L^T)^{−1} w, so L(T_w) = T_{w′}. g(l) = (−1)^s l∘φ with φ(x) = L^T x + u (Lemma `lem:O` (a)), and φ(x + w′) = φ(x) + w, so φ induces an affine bijection of F^d/⟨w′⟩ onto F^d/⟨w⟩. With transports λ of T_w and λ′ of T_{w′}, the image of the label l∘λ^{−1} of level d−1 is (−1)^s (l∘λ^{−1})∘(λ φ̄ λ′^{−1}), and λ φ̄ λ′^{−1} is an affine bijection of F^{d−1}; by Lemma `lem:O` (a) ("every affine bijection and every s occur") this is an element of G_{d−1}. The blocks of gP are the sets g(X), and g(X) ∩ Λ(L(T)) = g(X ∩ Λ(T)); so the restriction of gP to L(T) is the image of the restriction of P to T. The equality of the values is Lemma `lem:O` (c). The last clause (the family of the values is the same up to the order) uses that T ↦ L(T) is a bijection of the hyperplanes, which is so because w ↦ (L^T)^{−1} w is one (Remark W3). Correct.
- (b) For w, w′ ≠ 0 there is a linear bijection M with Mw = w′; take L with (L^T)^{−1} = M. Correct.
- (c) T\* = T_e with e = 2^{d−1}, and V = T\* ∪ {0} = {0,…,2^{d−1}−1}, so w_i = i in Lemma `lem:B:sorted` and the standard transport is the identity on the labels. g maps the labels of T\* to labels of T\* iff L(V) = V. Then, for a ∈ V, u·a involves only the first d−1 coordinates of u, and the action on the labels of T\* is (a,b) ↦ (L′a, b + u′·a + s), L′ the restriction of L to V, an element of G_{d−1} (u′ the first d−1 coordinates of u; Remark W2). Conversely, for L_0, u_0, s the map L that is L_0 on V and has Le = e is a linear bijection of F^d = V ⊕ ⟨e⟩ with L(V) = V, and with u = u_0 it induces the given element. **Both inclusions are proven**, so "exactly G_{d−1}" is right. The proposition uses only the second inclusion. Correct.
- Test [tested]: for 25 random partitions and random elements of G_4, H_4(gP) = H_4(P) and N of gP on L(T_n) equals N_n(P) for all 15 n: 0 failures. The two normalisation steps of the proof of the proposition, on 12 random images of best leaves: P′ restricted to T_8 is a root of my list, N(R) = N\*, all N_n(P′) ≤ N(R), h(P′) = h(P): 0 failures. (My test of (c) on 200 random elements only confirms that the extension is a bijection that maps {1,…,7} to itself; it is nearly empty as a test, and the test of the two steps is the one that counts.)

### 1.5 Lemma `lem:B:placed` (lines 79–86) — verified [read]

By Definition `def:node`, two placed labels lie in one block of a completion P iff they lie in one block of N. So every X_k lies in one block of P and different X_k in different blocks; the keep bits of different blocks of P are independent and fair; the placed labels in U are the union of the X_k whose block is kept. The same for a node N′ below N. The sentence after the lemma (line 86: every node reached from N is below N, every complete partition reached is a completion of N) holds because a child changes the block of no label that is already placed. Correct.

### 1.6 Computation `comp:B:d3` and "How the table is used" (lines 94–105)

- The Bell number of 14 is 190,899,322 [computed: the number of block strings that my program enumerates; the recursion D(j,k) = k·D(j−1,k) + D(j−1,k+1) in Python].
- (a) is the program assumption for the table program. (b) and (c): **every number reproduced** [computed], Section 3.1. 82944/(14 · 2^14) = 81/224.
- Prefix maxima [re-derived]: a completion Q of a node Q′ with the first j labels placed puts the label j into the block of a placed label or into a block without placed labels; so the completions of Q′ are the completions of its children, and PM is the maximum over the children. If Q″ is below Q′, every completion of Q″ is a completion of Q′, so PM(Q″) ≤ PM(Q′). Correct.

### 1.7 Definition `def:B:A4` (lines 133–142) — well defined [re-derived; computed]

The claim inside item (2), "T_n meets T_8 in its three smallest directions", is stated without proof. It is right: T_n ∪ {0} and T_8 ∪ {0} are different subspaces of dimension 3 of F^4, so they meet in a subspace of dimension 2, that is in three directions; these are below 8, and the other four directions of T_n are 8 or more (Remark W6). So the first six labels of T_n, in the order of the indices, are root labels and the other eight are outside labels. Since the outside labels are placed in the order of their indices, the placed labels of T_n are, at every node, the first labels of T_n in that order, at least six of them; by Lemma `lem:B:sorted` they are the first labels of level 3 under the standard transport. So B_n is defined at every node, the root node included. My program tests the statement for all 14 hyperplanes at its start [computed].

### 1.8 Proposition `prop:B:A4` (lines 144–158) — verified [read and re-derived]

1. *Case 15(82944 − N\*) ≥ 256 L.* Σ_n N_n(P) ≤ 15 N\* ≤ 15 · 82944 − 256 L, and 15 · 82944 = 1,244,160 = 256 · 4860. Lemma `lem:B:avg` (a) gives h(P) ≤ 4860 − L. Correct. (The number 82944 enters only as a constant here; the proof does not use that it is the largest entry of the table.)
2. *Step 1.* Lemma `lem:B:sym` (b) gives g_1 with L(T) = T_8; by (a), N(P_1|L(T′)) = N(P|T′) for every hyperplane T′, and T′ ↦ L(T′) is a bijection; so the 15 numbers are the same up to the order and N_8(P_1) = N\*. Correct.
3. *Step 2.* P_1|T_8 is a partition of level 3 with N = N\*, and 15(82944 − N\*) < 256 L, so by the condition on the input of Definition `def:B:A4` the list has a member R of its orbit; N(R) = N\* by Lemma `lem:O` (c). There is h ∈ G_3 with h(P_1|T_8) = R, and by the second inclusion of Lemma `lem:B:sym` (c) an element g_2 of G_4 that maps T_8 to itself and induces h. Then P′|T_8 = g_2(P_1|T_8) = R as a partition of the root labels, which is what "P′ is a completion of the root node of R" means. Lemma `lem:B:sym` (a) for g_2: the 15 numbers are again the same up to the order, so N_n(P′) ≤ N\* = N(R) for all n. h(P′) = h(P) by Lemma `lem:O` (c). Correct.
4. *The path.* By induction P′ is a completion of every node of the path; the child that the path takes is among the children that item (2) of the definition makes (every existing block and a new block).
   - Rule (i): at a node of the path at which all labels of T_n are placed, the node and P′ induce the same partition on these labels, so the number N_n of the rule is N_n(P′) ≤ N(R) (Remark W5). Rule (i) does not apply. Correct.
   - Rule (ii): P′|T_n is a completion of the node of level 3 of item (2), so B_n ≥ N_n(P′); also N(R) ≥ N_n(P′) and N(R) = N_8(P′). If rule (ii) discards a node of the path, Σ_n N_n(P′) ≤ N(R) + Σ_{n≠8} min(B_n, N(R)) ≤ 256(4860 − L), and Lemma `lem:B:avg` (a) gives h(P) = h(P′) ≤ 4860 − L. The root node is treated like every other node. Correct.
   - If no node of the path is discarded, its last node is P′ itself, reached and not discarded: a leaf. Correct.
5. A list with more members than the definition asks for does no harm: every leaf is a partition of level 4 and its value is its true value.

### 1.9 "What was computed", "From the proposition to the computation" (lines 160–162) — verified [re-derived; computed]

- For L = 72: 15(82944 − N) < 256 · 72 = 18432 iff N > 81715.2. In the table there is no entry between 81664 and 81920 [computed], so the condition is N ≥ 81920: 181,104 partitions in 93 orbits [computed].
- 4860 − 72 = 4788, and 4788/13440 = 57/160 (both divided by 84). 448 · 11,475,615,744 / 2^30 = 4788.
- Proposition with L = 72 and a run that ends with the largest leaf value 4788 give h(P) ≤ 4788 for every partition P of level 4, and the leaves with h = 4788 show that the bound is attained. Correct.
- The search places every label into every block and into a new block; nothing restricts it to pair-free partitions. So Lemma `lem:pairfree` is not needed. Correct. (In my run the leaves have up to 13 blocks, and the best leaves are pair-free: this is a result, not a restriction.)

---

## 2. Is the reduction complete as written?

**Yes.** Let P be any partition of the 30 labels of level 4, pair-free or not. The search A_4(L) visits only completions of its root nodes that no rule discards. Every other partition is covered as follows.

| the partition P | why it need not be visited | proven where |
|---|---|---|
| its best hyperplane has 15(82944 − N\*) ≥ 256 L, so no root belongs to it | h(P) ≤ 4860 − L | Lemma `lem:B:avg` (a) (Lemma `lem:L5`); first lines of the proof |
| a best hyperplane is not T_8 | replaced by P_1 = g_1 P with the same h and the same 15 numbers | Lemma `lem:B:sym` (a), (b); Lemma `lem:O` (c) |
| the restriction to T_8 is not the representative R of its orbit | replaced by P′ = g_2 P_1; the restriction of P′ to T_8 is R; the same h and the same 15 numbers | Lemma `lem:B:sym` (a), (c); Lemma `lem:O` (c); the condition on the list in Definition `def:B:A4` |
| P′ lies below a node discarded by rule (i) | does not occur for P′: all N_n(P′) ≤ N(R) | Step 2 of the proof |
| P′ lies below a node discarded by rule (ii), the root node included | h(P′) ≤ 4860 − L | Lemma `lem:B:avg` (a); B_n ≥ N_n(P′) by Lemmas `lem:B:sorted`, `lem:B:placed` and the monotony of the prefix maxima |
| otherwise | P′ is a leaf and is evaluated from the definition | item (4) of the definition |

There is no further case: the children of a node are all the ways to place the next label, so every completion of a node is a completion of exactly one child. The order in which the outside labels are placed plays no part in the proof beyond the definition of B_n.

What the table does *not* say: that a program visits what the definition says. That is the program assumption of the appendix (line 166), and it is outside the proof.

---

## 3. Own computations

Program `h4own.cpp` (292 lines, C++, integers only; modes `table`, `orbits`, `search`, `two`, `orbits4`), written by me from the text of Sections B.1 to B.3 and Section 2. Machine: 4 CPUs, g++ 13.3, `-O2 -march=native -fopenmp`. All outputs are in the archive.

### 3.1 The table of level 3 (Computation `comp:B:d3`) [computed]

All block strings of the 14 labels are enumerated; N(Q) is the sum, over all sets of kept blocks, of the largest number of kept labels that cover one of the 8 points, times 2^(14−k). 11 seconds.

| quantity | appendix | mine |
|---|---|---|
| entries | 190,899,322 | 190,899,322 |
| different values | 77 | 77 |
| largest entry, on how many partitions | 82944 on 3,920 | 82944 on 3,920 |
| smallest entry | 57344 | 57344 (on 877 partitions) |
| N ≥ 81920 | 181,104 | 181,104 |
| largest entry below 81920 | 81664 | 81664 |
| N ≥ 80576 | 8,499,884 | 8,499,884 |
| largest entry below 80576 | 80512 | 80512 |
| the four highest levels | 82944, 82432, 82176, 81920 with 3,920 + 16,128 + 1,344 + 159,712 | the same |
| orbits under G_3 with N ≥ 81920 | 93 = 5 + 8 + 1 + 79 | 93 = 5 + 8 + 1 + 79 |
| orbits with N ≥ 81152 | 585, with 1,380,304 partitions | 585, with 1,380,304 partitions |
| orbits with N ≥ 80576 | 3,608 | 3,608 |

- **The table file** (u32, little endian, lexicographic order of the block strings; 763,597,288 bytes) has the sha256 `374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8`. This is the hash that the file `sha256.txt` of `literature/d4list-F4720-run.zip` gives for `d3_scores.bin`, and of which line 119 of the appendix prints the first eight and the last four digits. I do not have the literature agent's file; the statement is the equality of the hashes. I chose 4 bytes for an entry because line 119 gives the size 764 MB, and the lexicographic order of the block strings as the natural order; that the hash is the same shows that the conventions agree.
- The histogram of all 77 values is equal to `data/d3_hist.txt` of the literature agent's archive.
- Orbits: G_3 is generated from Definition `def:group` (2,688 maps; the order is tested). A partition is a representative if its block string is the smallest of its 2,688 images; the orbit size is 2,688 divided by the number of maps that fix it; the program stops unless the orbit sizes add up to the number of partitions (181,104; 1,380,304; 8,499,884: equal each time).
- **My 585 representatives with N ≥ 81152 are the 585 lines of `data/d3_orbits_317plus.txt`** of the literature agent's archive: the same strings, values and orbit sizes. Written in the format of that file (value, orbit size, the 14 block numbers; sorted by value from the largest, then by block string; I took the format from the file), my list is that file **byte for byte** (22,786 bytes, sha256 `00225140b6ac51f5e071176e0dc4655a8280b3de4632eca9f1a2e7078bebb4a1`). Its first 93 lines are the lines with N ≥ 81920; line 94 has the value 81664. The appendix names this root file among the things "not covered" (line 180: made and checked by the literature agent's programs only). It is now reproduced by a program of a second agent.
- **My 3,608 representatives with N ≥ 80576**, written in the same format, have the sha256 `cd30135cb80578f3e79d112af5e2fe9ffb5ea2a0df51f42626fa763c0dd530ad` (140,534 bytes). This is the hash that line 119 of the appendix and `sha256.txt` of `literature/d4list-F4720-run.zip` give for `roots_80576.txt`, the root file of the list builder of Section B.4. I do not have that file; the statement is the equality of the hashes.
- A direct test of statement (a) on a sample [tested]: for 3,095 partitions (3,000 random with 1 to 14 blocks, the partition with one block, the one with 14 blocks, my 93 representatives) the entry of my table equals N(Q) computed in plain Python from Definition `def:H`: 0 differences; 71 of the 77 values occur in the sample.

### 3.2 The search A_4(L) (Definition `def:B:A4`) [computed]

My implementation: the roots as in 3.1; for each of the 14 hyperplanes T_n, n ≠ 8, the rank of its node of level 3 (labels in the order of the indices) and the prefix maximum B_n, updated when a label is placed; rules (i) and (ii) exactly as in the definition, in integers; **every leaf is evaluated from the definition** (sum over the sets of kept blocks of the largest number of kept labels that cover one of the 16 points). On every leaf the program also tests the inequality of Lemma `lem:B:avg` (a) with the 15 numbers N_n; on every 64th leaf and on every best leaf it computes the 15 numbers N_n again from the definition over the 16 points, without a transport, and compares them with the values taken from the table.

| | L = 40 | L = 56 | **L = 72** |
|---|---|---|---|
| 4860 − L | 4820 | 4804 | **4788** |
| roots (partitions of level 3 in their orbits) | 13 (20,048) | 14 (21,392) | **93 (181,104)** |
| tasks (nodes kept after three outside labels) | 2,699 | 3,285 | **19,953** |
| nodes generated, root nodes included | 17,984,644 | 343,525,641 | **6,791,056,259** |
| the same without the root nodes | 17,984,631 | 343,525,627 | **6,791,056,166** |
| discarded by rule (i) | 1,011 | 95,288 | 9,057,802 |
| discarded by rule (ii) | 15,505,822 | 298,167,151 | 5,926,748,016 |
| leaves | 6,728 | 530,680 | **16,671,664** |
| different values among the leaves | 8 | 76 | **242** |
| largest N30 among the leaves | 11,475,615,744 | 11,475,615,744 | **11,475,615,744, h = 4788** |
| leaves with this value | 320 | 832 | **832** |
| leaves with h > 4860 − L | 0 | 0 | **0** |
| most blocks of a leaf | 8 | 11 | 13 |
| leaves that violate Lemma `lem:B:avg` (a) | 0 | 0 | 0 |
| leaves with the 15 N_n recomputed without transport; differences | 422; 0 | 9,178; 0 | 261,629; 0 (second run: 261,634; 0) |
| time (4 threads) | 3 s | 7 s | 97 s (second run 94 s) |

- **Agreement with the appendix and with the stored logs of `d4bb`** (`logs/d4_L40.log`, `d4_L56.log`, `d4_L72.log` in `literature/baseline-code-logs.zip`, read by me after my run): roots, partitions of level 3, tasks, leaves and the number of best leaves are equal at the three values of L. The numbers of nodes are equal when my count is taken without the root nodes (the log counts "placements tried"). At L = 72 the **242 values with the number of leaves of each** are equal to the file `data/d4_L72_env.txt.values`, and **my 832 best leaves are the 832 lines of `data/d4_L72_top.0` to `.3`** (sha256 of the sorted strings, one per line: `d806ceefd1a3cfd97812ad5fd2ce91c1cc8589f1c6c61ac404c4b25bac7df833` for both). The values with counts that the logs print for L = 40 (8 values) and L = 56 (25 values) are in my files with the same counts. As said in the head, I knew the numbers of the appendix before my run.
- The run at L = 72 was made twice. The two files of best leaves and the two files of all leaf values with their counts are identical, and so is every number of the output except one: the number of leaves on which the 15 numbers N_n were recomputed (261,629 and 261,634; 0 differences both times). That number depends on the order in which the threads take the tasks, because each thread tests every 64th of its own leaves. No number of the claim depends on the threads.
- The 832 best leaves lie in 11 orbits under G_4 (645,120 maps, generated from the definition) with 250,880 partitions in all: nine orbits of partitions with 5 blocks (three of 40,320 and six of 20,160 partitions) and two with 6 blocks (6,720 and 2,240). All are pair-free. The first representative is the printed string. This reproduces the numbers "11 orbits, 250,880" of line 164 for the orbits of the best leaves. It does **not** show that there are no other partitions with h = 4788: at L = 72 rule (ii) may discard a partition with h = 4788, and the appendix does not claim otherwise at this place.
- A test of the root normalisation as a count [computed]: each of the 250,880 partitions has 12 best hyperplanes (N = 82944), so the sum over them of the number of best hyperplanes is 3,010,560. This is 15 times 200,704, and 200,704 is the sum over the roots of (orbit size of the root) × (number of its best leaves). By the transitivity of G_4 on the hyperplanes, 200,704 is the number of partitions of the 11 orbits that have T_8 among their best hyperplanes. So the identity says that every partition of these 11 orbits that has T_8 among its best hyperplanes and a root as its restriction to T_8 is a leaf of the search: none of them was discarded.

### 3.3 Tests of the method that do not use the proposition

These are tests on parts. **They are not the claim.**

- **All partitions with at most two blocks, complete** [computed]. Mode `two` evaluates all 2^29 = 536,870,912 partitions of the 30 labels into at most two blocks from the definition, with no symmetry and no bound. The largest value is h = 4256, on 1,901,056 partitions. My search, restricted to at most two blocks (the option removes the roots with more than two blocks and the children that would open a third block, and changes nothing else), gives at L = 660 (floor 4200): 16,640 leaves above the floor, and the sum over the roots of (orbit size) × (leaves above the floor), times 15, is 26,887,680; the complete enumeration gives 26,887,680 for the sum, over the partitions above 4200, of the number of their best hyperplanes. At the floors 4300 and 4400 both give 0. So for this family the search with its roots, its transports and its two rules loses nothing and counts nothing twice.
- **An annealing sample** [tested]. Program `h4ls.cpp`: simulated annealing on the partitions of the 30 labels into at most 8 (and at most 10) blocks, the value computed from the definition; it uses no lemma of the appendix. (Floating point decides only whether a step is accepted; the values are integers.) With at most 8 blocks: 8,000 restarts of 200,000 steps, 1,323,239,018 values computed; the best value of a restart is 4788 in 4,303 restarts, 4781 in 52 and 4774 in 3,645. With at most 10 blocks: 1,200 restarts, 204,735,087 values computed; 4788 in 492 restarts, 4781 in 16, 4774 in 692. **No value above 4788 was found** in 1.5 · 10^9 evaluations; a value above 4788 would have refuted the statement. The 4,741 different partitions with h = 4788 that the annealing found all lie in the 11 orbits of 3.2 (the same 11 representatives; every one of the 11 orbits was met). A sample proves nothing about the maximum.
- **The printed partition** [computed], plain Python with fractions from Definition `def:H`: 5 blocks of the sizes 10, 8, 2, 2, 8, pair-free, H_4 = 57/160 exactly.

### 3.4 What the computations show and what they do not

- They show that the search A_4(72), as I understand Definition `def:B:A4`, ends with the largest leaf value 4788; with Proposition `prop:B:A4` this is max H_4 = 57/160.
- My program and `d4bb` share the method and no code. A wrong step in the proposition would affect both in the same way; for this the reading of Section 1 stands, and the tests of 3.3 are partial.
- My machine has 4 CPUs like the machine of the stored run (its log shows 4 threads). I count my run and the stored run as runs on one type of hardware.

---

## 4. Remarks on wording (no gap, no error)

Each is a step that the text does not say and that takes one or two lines. I list them so that the author can decide; none changes a statement.

- **W1** (line 50, first sentence). The existence of the basis with different highest bits and with the bit 0 at the highest bits of the other basis vectors is used without a word. Two lines: the highest bits of the non-zero elements of W take exactly r different positions p_0 < … < p_{r−1} (elements with different highest bits are independent; the elements whose highest bit is below a given position form a subspace); choose b_k with the highest bit p_k and add to it, for l = k−1 down to 0, the vector b_l if b_k has the bit 1 at p_l (this changes only bits at or below p_l).
- **W2** (line 76). The symbol `u|_V` is not defined. Meant is the vector of V with the first d−1 coordinates of u; for a ∈ V, u·a is its product with a.
- **W3** (line 69, last clause; used in line 153). "The family of the values is the same up to the order" needs that T ↦ L(T) is a bijection of the hyperplanes. It follows from w′ = (L^T)^{−1} w in the first line of the proof. Also not said: the restriction of gP to L(T) is the image of the restriction of P to T, because g(X) ∩ Λ(L(T)) = g(X ∩ Λ(T)).
- **W4** (line 147). If the search has no leaf (for instance L = 0, where the list is empty), "the largest value h of a leaf" is not defined. The proof then gives h(P) ≤ 4860 − L. At L = 72 there are 16,671,664 leaves.
- **W5** (line 157). "Rule (i) does not discard a node of this path, because no hyperplane of P′ has N_n > N(R)" uses that, at a node of the path at which all labels of T_n are placed, the number N_n of the rule is N_n(P′).
- **W6** (line 137). "T_n meets T_8 in its three smallest directions" is stated without proof (two subspaces of dimension 3 of F^4 meet in dimension 2; the common directions are below 8, the others are 8 or more).

---

## 5. What I relied on and did not check

- **The definitions of Section 2** as they stand, and **Lemma `lem:O`** (a), (c), (d) and **Lemma `lem:A:restr`** (a) to (d) of Appendix A: I read their proofs again for this report (lines 169–199 and 263–299 of `aA-descent.tex`) and re-derived the invariance of H_d; I did not write a separate report on them. The rest of Appendix A (the hint lemma, which is what makes max H_4 a bound for V_2; the descent) is not used in lines 30 to 194 and was not read for this report.
- **Lemma `lem:L5`**: re-derived, but the statement is mine in origin (see the head).
- **The programs of the project** `d3table`, `d3orbits`, `d4bb`, `check_exact.py`, `d4search`: not opened. Whether `d4bb` is an implementation of A_4(L), the program assumption of line 166, is not checked by me. What I can say is that its stored logs and data files show the numbers of my run.
- **The paragraphs on evidence, "Not covered" and provenance** (lines 107–120 and 164–193): read, and not checked against the reports that they cite. Exceptions, looked up by me: the fields of the three logs named in 3.2; the files `data/d3_hist.txt`, `data/d3_orbits_317plus.txt`, `data/d4_L72_top.*`, `data/d4_L72_env.txt.values`; the hash of the table in `sha256.txt`.
- **The second computation** (`d4search`, lines 164 and 173), the run with the kernel rule, and the lists of Section B.4: not part of this reading.
- **My own programs** `h4own.cpp`, `h4ls.cpp` and the Python scripts have been read by nobody else. Their integer ranges: a cover count is one byte and at most 15; N30 ≤ 15 · 2^30 < 2^34 and the sums of rule (ii) are below 2^21, in 64 bits; the comparison of Lemma `lem:B:avg` uses 128 bits. No floating point is used in `h4own.cpp`; in `h4ls.cpp` it is used only to accept or refuse a step of the annealing. The search at L = 72 ran twice with the same result (Section 3.2); the table was computed once and has the hash of the literature agent's table.
- **Verifier 2's report** on this proof: not read, as ordered.

---

## 6. Files

`structure/paper-appendixB-H4-reading.zip`:

| file | content |
|---|---|
| `README.txt` | the commands, in order |
| `h4own.cpp` | my program (table, orbits, search, two blocks, orbits under G_4) |
| `h4ls.cpp` | the annealing sample |
| `h4_checks.py`, `t3_sample.py` | plain Python: the printed partition, the lemmas on samples, table entries on a sample |
| `cmp_lit.py`, `cmp_roots_fmt.py` | comparison of my outputs with the data and log files of `literature/baseline-code-logs.zip`; my representatives in the format of the literature agent's root file |
| `run_big.sh`, `run_ls.sh`, `run_again.sh` | the scripts of the longer runs |
| `out/table.out` | the table: counts and the histogram of the 77 values |
| `out/orb_81920.out`, `orb_81152.out`, `orb_80576.out`, `roots_*.txt` | orbits under G_3 and their representatives (string, N, orbit size) |
| `out/search_L40.out`, `search_L56.out`, `search_L72.out`, `search_L72_run2.out`, `values_L*.txt`, `leaves_L*_top.txt` | the three searches: counts, all leaf values with their numbers, the best leaves |
| `out/orbits4_L72.out` | the 11 orbits of the 832 best leaves |
| `out/two_4200.out`, `two_4300.out`, `two_4400.out`, `search_L660_b2.out`, `search_L560_b2.out`, `search_L460_b2.out` | the complete enumeration with two blocks and the restricted searches |
| `out/checks.out`, `t3_sample.out`, `cmp_lit.out`, `cmp_roots_fmt.out` | outputs of the Python scripts |
| `out/ls8.out`, `ls10.out`, `ls_orbits4.out`, `ls_hits_all.txt` | the annealing sample: counts, the orbits of the 4,741 partitions found with h = 4788, these partitions |
| `out/*.err`, `big.log`, `ls.log`, `again.log` | times and exit states; `again.log` has the comparison of the two runs at L = 72 |
| `SHA256SUMS` | hashes of all files |

The table file (764 MB) is not in the archive; `h4own table FILE` makes it in 11 seconds.
