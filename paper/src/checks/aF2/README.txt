Check programs for aF2-pairs-EF.tex (Appendix F, second half). See aF2-notes.md, list (e).
They expect the archives structure/theorem-E-nodes.zip, structure/theorem-E-logs.zip, structure/theorem-F-nodes.zip,
reductions/corollary-S8E.zip of the shared folder unpacked to /tmp/aF2/theorem-E-nodes, /tmp/aF2/theorem-E-logs,
/tmp/aF2/theorem-F-nodes, /tmp/aF2/corollary-S8E.
  chk1.py        values of Q4*, F1, F2 (H, omega, K), the 43 placements, numbers of unbroken twin pairs      (python3, 5 s)
  chk2.py        stabiliser of Q4* in G_4; checks of the node files of Theorems E and F                         (python3, 10 s)
  chk3.py        the two forms Q4*, chi Q4* on the 11 partitions of kindE_orbits5.txt (6 and 5, each for one
                 affine hyperplane) and on the 13 placements of the reference pattern (all Q4*, for Xi_0 only)   (python3, 12 s)
  chk4.py        half placed directions of the 80 + 100 + 18 class nodes (one in each node with a free label,
                 that of the free label; none in the other nodes; no direction with both labels in one block)   (python3, 1 s)
  stabF.cpp      run through G_5: stabilisers of F1, F2; F2 is not an image of F1    (g++ -O2 stabF.cpp; 23 s)
  verify_tex.py  strings, tables, sha256 and byte counts of the tex file against the data                         (python3)
