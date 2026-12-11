#!/bin/bash
# pipe_root.sh LINE : regenerate the certificate stream of the root on line LINE (from 0) of children_E.txt with rules (D), (F) only, print its byte
# count and sha256 (compare with tableE.tsv) and check it with treecheck2 without storing it.  Replace ./treecheck2 by any checker that reads a tree from stdin.
i=$1
sed -n "$((i+1))p" children_E.txt > /tmp/root_E_$i.txt
./nclose children_E.txt 4725 1 --line $i --rounds 128 --cert - 2> /tmp/gen_E_$i.err | tee >(sha256sum | cut -c1-64 > /tmp/sha_E_$i.txt) >(wc -c > /tmp/bytes_E_$i.txt) | ./treecheck2 4725 1 --threads 1 --roots /tmp/root_E_$i.txt - | tail -3
sleep 1; echo "line $i bytes $(cat /tmp/bytes_E_$i.txt) sha256 $(cat /tmp/sha_E_$i.txt)"; grep RESULT /tmp/gen_E_$i.err
