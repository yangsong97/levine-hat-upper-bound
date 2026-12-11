checker-W-defect.zip -- reductions agent, 18 November 2026.

WHAT THIS IS
  The tree checkers tree_check_p.cpp and tree_check_fast.cpp of the reductions agent read the scale W of a certificate
  (line "W <W>" of an entry) without an upper limit and compute
        N = 2 W sum_z P*_z + |F| 2^k W - sum_a min_o L_a(o)
  in 64-bit integers (tree_check_p.cpp, source line 184; the comparison of (C2) in line 173 has the same property).
  For a very large W the product overflows and the program can accept a leaf at a threshold below the exact value
  of the node.  Found by the reader of Appendix G of the paper (a sub-agent of the reductions agent) on 18 Nov 2026;
  confirmed by the reductions agent by reading the source and by the runs below.

THE TEST STREAM
  bigW_stream.txt   one entry: a complete partition of the 126 labels of level 6 into two blocks (pair-free),
                    no weights, "W 144115188075855872" (= 2^57).  Written by mk_bigW_stream.py (the reader's script).
  w1_stream.txt     the same entry with "W 1" (control).
  Exact value of the partition, from the definition (exact_value.py, exact_value.log): 13440 H_6 = 11680/3 = 3893.33.

WHAT THE CHECKERS SAY (each built with g++ -O2 -std=c++17 -fopenmp from the published source; sha256 in SHA256SUMS.sources)
  tree_check_p.log      tree_check_p (reductions/tree-check-p.zip): ACCEPTS bigW_stream.txt at tau = 3100, in file mode and
                        in stream mode ("largest leaf bound 3040"; "STATEMENT: 13440 H_6(P) <= 3100 for every pair-free
                        completion P of the root").  FALSE: the root is a pair-free partition with value 11680/3.
                        Control with W 1: rejected at 3100, accepted at 4000 with the leaf bound 11680/3.
  tree_check_fast.log   tree_check_fast (the copy in reductions/kindD-closures.zip): the same.
  treechk6.log          treechk6 of Verifier 2 (verification2/ladder-check-packet.zip): REJECTS bigW_stream.txt
                        ("with W 1 (invalid 1 ...)", "root closed: NO"); it refuses W > 2000000000 (source line 75).
                        Control with W 1: not closed at 3100, closed at 4000 with the leaf bound 11680/3.
  treechk5.log          treechk5 of Verifier 2 (verification2/level7-w2-check-code.zip): rejects it as well.
  NOT tested here: treechk.cpp, the first checker of Verifier 2 (it reads another input format; its line 26 has no upper
  limit on W); treecheck2p of the designs agent.

THE RANGE IN WHICH tree_check_p / tree_check_fast ARE EXACT (bound of their author, from the source; not checked by a second agent)
  The programs refuse more than 20 blocks.  With k <= 20 blocks, n = 126 labels, at most 63 free directions and weights in [0, W]:
  lhs <= 63 W, W*(gap/2) <= 126 W, tot <= 2^21 W, 4(A+B) <= 2^23 W, sum of L <= 63 * 2^21 W < 2^27 W, 2 W sumP <= 2 * 126 * 2^20 W < 2^28 W,
  |F| 2^k W <= 63 * 2^20 W < 2^26 W; so every intermediate value is below 2^29 W in absolute value, and nothing overflows for W < 2^33.
  The final comparison with the threshold is made in 128-bit integers.

WHAT WAS MEASURED ON THE PUBLISHED CERTIFICATES
  wscan.py, wscan.log   all lines "W <W>" in all zip archives of the shared folder (state of 18 Nov 2026, 21:21 UTC by the clock of
                        the reductions agent): 1,003,959 lines in 24 archives; largest W = 8256.
  Not measured: streams that were checked on the fly and never stored.
  In the generator pbbr.cpp of the reductions agent (lines 55 to 60) W is 1 + 2 + ... + r over at most R rounds, R a command-line
  argument (8256 = R 128; 528 = R 32).  This is the author's reading of his own program.

TO TEST ANOTHER CHECKER
  Give it bigW_stream.txt with the root string of the "blk" line and a threshold between 3040 and 3893, for instance 3100.
  A sound checker must not close the root.  With w1_stream.txt it must close the root at 4000 and not at 3100.
