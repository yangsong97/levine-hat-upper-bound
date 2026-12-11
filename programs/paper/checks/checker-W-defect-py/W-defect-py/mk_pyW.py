#!/usr/bin/env python3
# Reductions agent, 18 Nov 2026.  Does the Python checker pb_check.py (numpy int64 arrays) accept a constructed entry with a false bound?
# Stream 1: the entry of the structure agent for treecheck2p, in the format of pb_check.py: node of level 6 without placed labels,
#           W = 2^58, weights 2^58 for both signs of the directions 1..47 (keep pattern 0).
# Stream 2: control, W = 1, no weights (true bound of the zero certificate: 5040).
# Stream 3: W = 2^57, no weights, two-block partition of the review of Appendix G (exact value 11680/3) -- the entry that tree_check_p accepts.
import sys
W=1<<58
with open('pyW_stream1.txt','w') as f:
    f.write('NODE 1 d=6\nblk '+'.'*126+'\nW %d\n'%W)
    for a in range(1,48):
        f.write('w %d + 0:%d\nw %d - 0:%d\n'%(a,W,a,W))
with open('pyW_stream2.txt','w') as f:
    f.write('NODE 1 d=6\nblk '+'.'*126+'\nW 1\n')
