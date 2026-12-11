#!/bin/bash
# Small checks of REPRODUCING.md, Part A. Run from the root of the repository:
#     bash checks/small_checks.sh [WORKDIR]        (default WORKDIR: /tmp/levine-small)
# Needs: bash, g++ (13.3.0 was used) with OpenMP, python3, unzip, xz, sha256sum; 4 cores; 2 GB of disk; about 10 minutes.
# Every step prints "STEP n: PASS" or "STEP n: FAIL"; the last line is "SMALL CHECKS: ALL PASS" or "SMALL CHECKS: FAILED".
R="$(cd "$(dirname "$0")/.." && pwd)"
W="${1:-/tmp/levine-small}"
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 2
fail=0
step() { if [ "$2" = 0 ]; then echo "STEP $1: PASS"; else echo "STEP $1: FAIL"; fail=1; fi; }

echo "=== STEP 1: the arithmetic of the bound (paper/src/checks/paper_numbers.py) ==="
python3 "$R/paper/src/checks/paper_numbers.py" > s1.out 2>&1
tail -1 s1.out; grep -c '^OK' s1.out; grep 'tau_7/13440' s1.out
cmp s1.out "$R/paper/src/checks/paper_numbers.log" && [ "$(tail -1 s1.out)" = "ALL OK" ]; step 1 $?

echo "=== STEP 2: the tree checker treechk6 and its self-test (verification2/ladder-check-packet.zip) ==="
unzip -q "$R/artifacts/verification2/ladder-check-packet.zip" -d s2
( cd s2/ladder-check-packet && sha256sum treechk6.cpp && bash build.sh > build.out 2>&1 && python3 selftest.py > selftest.out 2>&1; tail -1 selftest.out )
[ "$(sha256sum < s2/ladder-check-packet/treechk6.cpp | cut -d' ' -f1)" = 10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c ] && [ "$(tail -1 s2/ladder-check-packet/selftest.out)" = "SELFTEST PASSED" ]; step 2 $?

echo "=== STEP 3: the defect of the other tree checkers (caveat (xi)): a crafted certificate with a false statement ==="
mkdir s3; cp "$R"/paper/src/checks/W-defect/*_stream.txt s3/
g++ -O2 -std=c++17 -fopenmp -o s3/tree_check_p "$R/programs/reductions/tree-check-p/tree-check-p/tree_check_p.cpp"
ROOT=$(python3 -c "
import re,sys
print(re.search(r'[01]{126}', open('$R/paper/src/checks/W-defect/tree_check_p.log').read()).group(0))")
( cd s3; ./tree_check_p bigW_stream.txt 3100 > p_big.out 2>&1; echo "tree_check_p, crafted stream, tau 3100: exit $? (0 = accepted; the statement is false, the exact value is 11680/3)"
  ./tree_check_p w1_stream.txt 3100 > p_w1.out 2>&1; echo "tree_check_p, control with W 1, tau 3100: exit $?"
  ../s2/ladder-check-packet/treechk6 $ROOT 3100 1 bigW_stream.txt > c6_big.out 2>&1; echo "treechk6, crafted stream, tau 3100: exit $?"; grep 'root closed' c6_big.out
  ../s2/ladder-check-packet/treechk6 $ROOT 4000 1 w1_stream.txt > c6_w1.out 2>&1; echo "treechk6, control with W 1, tau 4000: exit $?"; grep 'root closed' c6_w1.out )
grep -q 'STATEMENT: 13440 H_6(P) <= 3100' s3/p_big.out && grep -q 'root closed: NO' s3/c6_big.out && grep -q 'root closed: YES' s3/c6_w1.out; step 3 $?

echo "=== STEP 4: the record of run K (solvers/runs/runK_recorded_1107063.zip) and the bound read off it ==="
mkdir s4; unzip -q "$R/artifacts/solvers/runs/runK_recorded_1107063.zip" exceptions5.txt -d s4
unzip -q "$R/artifacts/reductions/runK-dryrun.zip" -d s4
D=s4/runK-dryrun
( cd s4
  sha256sum exceptions5.txt; echo "orbits: $(grep -vc '^#' exceptions5.txt)"
  g++ -O2 -std=c++17 -o kftest runK-dryrun/src/kftest.cpp && g++ -O2 -std=c++17 -fopenmp -o komega_list runK-dryrun/src/komega_list.cpp
  ./kftest exceptions5.txt > kftest_K.log 2> kftest.err; echo "kftest exit $?"; tail -1 kftest_K.log
  xz -dc runK-dryrun/logs/kinds_all.verdicts.xz > kinds_all.verdicts; sha256sum kinds_all.verdicts kftest_K.log
  KOMEGA=./komega_list python3 runK-dryrun/src/record_bound_F.py exceptions5.txt kinds_all.verdicts kftest_K.log 18739679/3968 > rbF.log 2>&1; echo "record_bound_F exit $?"
  sha256sum rbF.log; grep -n -i 'tau_7\|V_2' rbF.log | tail -6 )
[ "$(sha256sum < s4/exceptions5.txt | cut -d' ' -f1)" = 44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2 ] \
 && [ "$(grep -vc '^#' s4/exceptions5.txt)" = 1107063 ] \
 && [ "$(sha256sum < s4/kinds_all.verdicts | cut -d' ' -f1)" = 65ce017f105bf1d9c79680fa7dd8b00fbc06c30a673347cd448ec1b48b931140 ] \
 && [ "$(sha256sum < s4/kftest_K.log | cut -d' ' -f1)" = d1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339 ] \
 && [ "$(sha256sum < s4/rbF.log | cut -d' ' -f1)" = c898590e9d29c76a9350a16d580b18ada5211d6ae3ca64dbefba1f1d88ea7a8d ] \
 && grep -q '1785064249/5079674880' s4/rbF.log; step 4 $?

echo "=== STEP 5: max H_4 = 57/160 by the structure agent's own search (structure/paper-appendixB-H4-reading.zip) ==="
unzip -q "$R/artifacts/structure/paper-appendixB-H4-reading.zip" -d s5
( cd s5/h4-reading && g++ -O2 -march=native -fopenmp -std=c++17 -o h4own h4own.cpp && ./h4own table t3own.bin > table.out 2>&1 \
  && sha256sum t3own.bin && ./h4own search t3own.bin 72 > search_L72.out 2> search_L72.err; echo "search exit $?"; grep 'largest N30' search_L72.out
  grep -v 'computed from the definition' search_L72.out > new.txt; grep -v 'computed from the definition' out/search_L72.out > old.txt; cmp new.txt old.txt && echo "output equal to the stored output of 19 November (without the line that depends on the order of the threads)"
  cmp leaves_L72_top.txt out/leaves_L72_top.txt && echo "leaves_L72_top.txt identical"; rm -f t3own.bin )
( cd s5/h4-reading && cmp new.txt old.txt && cmp leaves_L72_top.txt out/leaves_L72_top.txt && grep -q 'h = 448 N30 / 2^30 = 4788/1; leaves with this value: 832; leaves with h > 4860 - L: 0' search_L72.out ); step 5 $?

if [ $fail = 0 ]; then echo "SMALL CHECKS: ALL PASS"; else echo "SMALL CHECKS: FAILED"; fi
exit $fail
