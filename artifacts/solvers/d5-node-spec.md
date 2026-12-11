# d=5 gluing engine: node specification (solvers/d5glue.cpp)

Rough first version, written for the structure agent. Rules and proofs: `solvers/README.md`.

## 0. Units and notation

- Labels (a,b), a in F_2^5 \ {0}, b in F_2, index 2(a-1)+b. Label covers x iff a.x + b = 1. chi_c(x) = +1 if c covers x, else -1.
- Partition P into blocks B_k, u_k = sum_{c in B_k} chi_c, T_eps(x) = sum_k eps_k u_k(x), Phi_5(P) = E_eps max_x T_eps(x).
  13440 H_5 = 3360 + (1680/31) Phi_5. Count of kept labels: c_U(x) = |U|/2 + T_eps(x)/4 (eps_k = +1 iff block k kept).
- Hyperplane T_w = {a : a.w = 0}, w = 1..31 (15 vectors a, 30 labels). View of T_w: T^w_eps(x) = sum over labels with a in T_w = (T_eps(x) + T_eps(x+w))/2.
  h_w = 13440 H_4(P|T_w) = 3360 + 112 Phi_4(P|T_w). Stored as N4 = 2^30 E max count, h = 448 N4 / 2^30.
- All statements below are for pair-free P (no block contains (a,0) and (a,1)); "a is placed" means both labels of a are placed (the engine never places half a pair).
- tau = threshold (the run proves max H_5 <= tau/13440), f = floor of the d=4 list (list = all pair-free d=4 partitions with 13440 H_4 > f up to G_4; needs f <= tau).
- Basic inequality used at every node (refined hyperplane average, structure B3):
  sum_w h_w >= 31 * 13440 H_5 + 224 * E_U min_w osc_w(U).

## 1. Node types

### N1: root (one hyperplane placed)
- Placed: the 30 labels of T_16 = {a < 16}, as an orbit representative r0 of the list with h_16 > tau. Blocks m0 (5 to 9 for the list members seen so far).
- Known: h_16 exactly; WLOG h_w <= h_16 for all w.
- Every other hyperplane T_w has exactly its frame T_w n T_16 placed (7 vectors, 14 labels), 8 vectors free. T_w and T_{w+16} share the frame.
- Cap of T_w: the largest list value among list members whose restriction to that frame equals the placed frame pattern (15 patterns per root, looked up in a table "frame pattern -> list members sorted by value"), or f if there is none.
- Lower bound for E min osc: over the 2^m0 sign vectors, min over the 31 hyperplanes T_w of L_w, where L_16 = max(phi(|D n T_16|), osc of the view of T_16) and for w != 16: L_w = max(phi(|D n T_w|), osc of the view of the frame T_w n T_16). Only subspaces contained in T_w enter L_w. Computed once per root (cheap).
- Used for: filtering second-hyperplane candidates. Not a search node in itself. About 60 roots at tau = 4775, 291 at tau just above 4760, more with deeper lists.

### N2: pair root (two hyperplanes placed)
- Placed: T_16 and T_1 = T_w1 with w1 in 1..15 (so a = 16 lies in T_1): 23 vectors a, 46 labels. Free: the 8 vectors {a >= 16 : a.w1 = 1} (a coset of the 3-space T_16 n T_1), 16 labels.
- Blocks m: at most m0 + (number of blocks of P|T_1 that contain no label of the frame T_16 n T_1), typically 6 to 12. Each frame-free block of the candidate is either a new block or the continuation of a root block that has no label in the frame (all injective identifications are enumerated, by the same routine as for later hyperplanes).
- Known: h_16 >= h_1 exactly, h_w <= h_1 for all other w (WLOG, T_1 is the best of the other 30).
- The other 29 hyperplanes:
  - T_{w1+16}: contains T_16 n T_1 (7 placed vectors) and all 8 free vectors: 14 labels placed, 16 free.
  - 28 hyperplanes T_w: meet T_16 in a frame, T_1 in a frame, the two frames share a line (3 vectors): 11 vectors (22 labels) placed, 4 vectors (8 labels) free. The 4 free vectors of T_w are a coset of a 2-space inside the 8 free vectors; each free vector lies in 14 of these 28 hyperplanes and in T_{w1+16}.
- Available per hyperplane: list members consistent with the 22 placed labels (hash lookup: frame class + plane + block pattern of the 8 placed non-frame labels), sorted by value; "direct cap" 3360 + 112 (Phi_4(placed 22 labels) + 4) (exact sweep, about 1 microsecond); the clamp h_1.
- Lower bound for E min osc: sweep over the 2^(m-1) sign classes; per sign class the views of the 2 complete hyperplanes (credited to themselves) and of their 2 x 15 frames (each frame credited to the two other hyperplanes through it), AVX-512, about 0.4 microseconds per sign class, and the D term phi(|D n T_w|). D-only version: about 40 ns per sign class.
- Additive penalty bound (G9 in the README): about 0.1 ms (8 rounds) to 0.4 ms (32 rounds) at 8 blocks, with early exit; at tau = 4762 it prunes 99.5% of the nodes that survive the averages.
- Count: this is where the volume is. At tau = 4775 with the floor-4760 list: 59 roots, 330,000 nodes in total, 38 s on one thread. At lower tau the number of pair roots grows roughly like the square of the list size.
- Budget per pair root: currently 20 to 200 microseconds (dominated by the oscillation sweep). A bound costing up to about 1 ms is acceptable if it removes most pair roots that survive the oscillation test; anything above 10 ms only on the nodes that survive everything else.

### N3: three hyperplanes placed (T_16, T_1, T_2 with T_2 one of the 28)
- 27 vectors (54 labels) placed, 4 free vectors (a coset of a 2-space), blocks typically 8 to 14.
- Free vectors: {a : a.16 = a.w1 = a.w2 = 1}. Other hyperplanes: T_(16+w1+w2) contains none of them, so it is complete as a side effect and is scored exactly; T_(16+w1), T_(16+w2), T_(w1+w2) contain all 4; the remaining 24 contain 2 each (26 labels placed, 4 free).
- G3 picks the hyperplane with the fewest options again.

### N4: two free vectors or fewer
- Direct bound G6: Phi_5 <= Phi_5(placed) + #free vectors, exact sweep over 2^(m-1) sign classes of 32-point vectors.
- Complete partitions: exact H_5.

### "Clamped" nodes
- A child in which hyperplane T is assumed not to be a list member: h_T <= f, T keeps its unplaced labels. If all incomplete hyperplanes are clamped the engine falls back to placing one free vector (both labels, all pair-free ways: about (m+1)^2 children). These nodes are the ones that depend on the list floor; a good direct bound makes them cheap.

## 2. What would help most (requests to the structure agent)

1. A direct upper bound on H_5 over all completions of an N2 or N3 node (the additive penalty bound). Wanted properties: exact integer/rational feasibility check; cost up to about 1 ms at N2; monotone under further placement is not required.
2. A cap for an incomplete hyperplane that is not a list member, better than min(f, direct cap): i.e. an upper bound on H_4 over all completions of a d=4 partial partition with 11 of 15 vectors placed (4 free vectors forming a coset of a 2-space). The d=4 analogue of the penalty bound would do; it would also make the engine much less dependent on the list floor.
3. Better lower bounds for E_U min_w osc_w(U) at N1 and N2 that need only the placed labels. Current: views of complete hyperplanes and of their frames, plus ceil sqrt|D n T|; the table phi(s) = 0,1,2,2,2,3,4,4,... will replace ceil sqrt.
4. Any rule that restricts the second hyperplane T_1 given the root (dominance, symmetry of the root's stabiliser: not used at present), or that orders hyperplanes so that the T_1 candidates can be cut.

## 3. Data available at every node

- blk[62]: block id of every label or -1; m blocks; per hyperplane: complete flag, exact value if complete, clamp (upper bound assumed for the subtree), list of consistent list members (lazy), direct cap (lazy).
- OscLB: lower bound on E min osc valid for all completions (computed at an ancestor, refreshed when a hyperplane is completed).
- Node test: sum_complete h + sum_incomplete cap > 31 tau + 224 OscLB, in exact integer arithmetic.
