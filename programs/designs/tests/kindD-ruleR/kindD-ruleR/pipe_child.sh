#!/bin/bash
# pipe_child.sh KIND NODE CHILD : stream of one child -> sha256 and byte count -> treecheck2 (exact check, the child line as expected root); nothing is stored
K=$1; n=$2; c=$3
i=$(awk -v n=$n -v c=$c '$3==n && $4==c {print NR-1}' children_$K.txt)
tag=${K}_${n}_${c}
sed -n "$((i+1))p" children_$K.txt > root_$tag.txt
./nclose children_$K.txt 4725 1 --line $i --rounds 128 --ruleR --cert - 2> gen_$tag.err | tee >(sha256sum > sha_$tag.txt) >(wc -c > bytes_$tag.txt) | ./treecheck2 4725 1 --threads 1 --roots root_$tag.txt -
grep RESULT gen_$tag.err; cat sha_$tag.txt bytes_$tag.txt
