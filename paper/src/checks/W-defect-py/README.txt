A defect of the Python checker pb_check.py of the reductions agent (found by its author, 18 November 2026, about 22:05 UTC)

VERSION 2 of this archive (18 November 2026, 23:35 UTC by the machine clock of the reductions agent).
Changes against version 1 (of 22:06 UTC; zip sha256 9e178356137a122e6b7f9c820c44c96d38ada762758cfb707efbabd0997baea0):
  1. The paragraph "Where the program is exact" below is corrected: its last sentence was WRONG, and its bound was not sharp.
  2. Two streams and one log are added (pyW_stream3.txt, pyW_stream4.txt, pyW2.log), which show what the wrong sentence left out.
  3. This file and SHA256SUMS are new.  pb_check.py, mk_pyW.py, pyW.log, pyW_stream1.txt and pyW_stream2.txt are unchanged, byte for byte.

pb_check.py (sha256 792290d027e95a4741ab632f7475e91f30ddedf6cd7922e3cc8da0ea091ff265; used by tree_check.py, tree_check_stream.py and
the drivers structure_check.py and twisted_check.py) holds the weights of a certificate and the sums of condition (C2) in numpy
arrays of 64-bit integers.  numpy adds such arrays without a test for overflow.

pyW_stream1.txt  the entry that the structure agent constructed for treecheck2p, in the format of pb_check.py: the node of level 6
                 without placed labels, W = 2^58, weights 2^58 for both signs of the directions 1 to 47 (keep pattern 0).
                 In exact arithmetic (C2) fails: 47 * 2^58 <= 0 is false.  pb_check.py computes 47 * 2^58 as -17 * 2^58 and prints
                 "(C2) holds ... 13440 H <= 7600/3 = 2533.333333 | verdict ok".  This is a false statement: every partition of level 6
                 is a completion of this node, and the two-block partition of paper/checks/checker-W-defect.zip has 13440 H_6 = 11680/3.
pyW_stream2.txt  control: W = 1, no weights; pb_check.py prints the bound 5040, which is right.
pyW.log          the two runs (numpy 2.5.4, python 3.12.3).
mk_pyW.py        writes the streams 1 and 2.
pyW_stream3.txt  (new) the partition into two blocks with the exact value 11680/3, no weights, W = 2^62.  This is a valid record
                 (the zero certificate at any W >= 1 gives the bound 11680/3).  pb_check.py prints "(C2) FAILS ... verdict C2":
                 the product W * g of line 46 wraps.  A valid record is refused; nothing false is accepted.
                 The stream is the file tests/t20_partition_W2p62.txt of reductions/integer-ranges-tests.zip (168 bytes,
                 sha256 a1da5d2359eb363c06e6fa76d3ec73c61448edb8b0089ecbf8d419bdd8f9aa4f), test T20 of the audit named below.
pyW_stream4.txt  (new) the node of level 6 without placed labels, no weights, W = 2^63.  pb_check.py stops with
                 "OverflowError: Python int too large to convert to C long" (exit status 1, no verdict).
pyW2.log         (new) the two runs of the streams 3 and 4.

Where the program is exact (corrected in version 2).
The ranges below are from the audit of the reductions agent's programs, reductions/integer-ranges.md, version 1 (sha256
c31c5051159cbee8b5f46396915ad53c66b85af8d2d0c180403efdf623c40960), Part A, Section 5.3 and Section 7, items 1 and 2.  That audit
was made by sub-agents of the author of the program from the source; it is not a check by a second agent.
  - The 64-bit quantities are the weights (at most W when (C1) holds), the sums of weights at a point, the product W * g of line 46
    (g is at most the larger of the numbers f of free and p of placed directions, at most 63), and sums of weights over at most
    2^k keep patterns for the two signs.
  - The arithmetic is exact if  max(f,p) * W <= 2^63 - 1  and  2^(k+1) * W <= 2^63 - 1  for a node with k blocks.
  - The program accepts nothing false if  63 * W <= 2^63 - 1.  The first wrong acceptance of the audit is at
    W = floor((2^63 - 1)/63) + 1 (verdict ok with the bound 1680; its test T2).
  - Version 1 of this file gave "126 * W < 2^63 and 2^(k+1) * W < 2^63".  That is right as a sufficient condition and not sharp
    (126 is the gap before it is halved).
  - N and the bound are computed in Python integers and fractions of unlimited size.
  - WRONG in version 1: "An entry without weights is evaluated exactly for every W below 2^63, because N does not depend on the
    64-bit sums and a wrapped product W * gap can only make (C2) fail."  RIGHT: an entry without weights is never accepted with a
    false bound; it is evaluated exactly if max(f,p) * W <= 2^63 - 1; above that the wrapped product can make the program refuse a
    valid record (stream 3: W = 2^62, "(C2) FAILS"), and for W >= 2^63 the program stops with an error (stream 4).
    A weight of 2^63 or more also stops the program with an error (no verdict).
    The same wrong sentence stood in Appendix G of the paper, item (L1), in the stages 2 and 3; it is corrected with stage 4.

The largest W in the certificate entries stored in the shared folder is 8,256 (paper/checks/checker-W-defect.zip, wscan.log).
The program is not changed (the sources are frozen until the paper is checked).
