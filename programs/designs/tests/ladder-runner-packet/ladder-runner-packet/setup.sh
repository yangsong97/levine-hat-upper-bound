#!/bin/bash
# setup.sh : checks both packets, builds the generator and the two checkers, prints the hashes, runs both self-tests.  Run once in the directory of the packet,
# after  unzip ladder-check-packet.zip  (Verifier 2's checker packet, unchanged) in this directory.
cd "$(dirname "$0")" || exit 1
fail() { echo "FAILED SETUP: $*"; exit 1; }
V2SUMS=757b4ba03ec584acf99cc3011e882cf4ad63dff4990fb9729f60deabe8f85c14
echo "ladder-runner-packet version 2, setup, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "machine: $(nproc) CPUs, $(awk '/MemTotal/{printf "%.1f GB memory", $2/1048576}' /proc/meminfo), $(g++ --version | head -1), $(python3 --version 2>&1)"
grep -q avx512bw /proc/cpuinfo || fail "this CPU has no AVX-512 (avx512bw); the generator needs it"
sha256sum -c SHA256SUMS --quiet || fail "a file of the packet does not have the sha256 of SHA256SUMS"
echo "packet files: all equal to SHA256SUMS ($(wc -l < SHA256SUMS) files)"
[ -f ladder-check-packet/ladder_check.py ] || fail "the directory ladder-check-packet is missing: unzip verification2/ladder-check-packet.zip into this directory"
[ "$(sha256sum < ladder-check-packet/SHA256SUMS | cut -c1-64)" = "$V2SUMS" ] || fail "ladder-check-packet is not the version this packet was tested with (sha256 of its SHA256SUMS differs)"
( cd ladder-check-packet && sha256sum -c SHA256SUMS --quiet ) || fail "a file of ladder-check-packet does not have the sha256 of its SHA256SUMS"
echo "ladder-check-packet: all files equal to its SHA256SUMS (sha256 of that file $V2SUMS)"
g++ -O2 -march=native -fopenmp -o nclose src/nclose.cpp || fail "the generator does not compile"
g++ -O2 -fopenmp -o treecheck2p src/treecheck2p.cpp || fail "the checker treecheck2p does not compile"
echo "sha256 of the binaries built here:"; sha256sum nclose treecheck2p
echo "second checker: bash ladder-check-packet/build.sh"
bash ladder-check-packet/build.sh || fail "ladder-check-packet/build.sh"
echo "second checker: python3 selftest.py (in ladder-check-packet)"
( cd ladder-check-packet && python3 selftest.py ) > checker2_selftest.log 2>&1; rc=$?
tail -n 1 checker2_selftest.log
{ [ $rc = 0 ] && [ "$(tail -n 1 checker2_selftest.log)" = "SELFTEST PASSED" ]; } || { cat checker2_selftest.log; fail "the self-test of the second checker did not end with SELFTEST PASSED (exit code $rc)"; }
python3 run_part.py --checkroots || fail "root strings"
python3 run_part.py --selftest || fail "self-test"
echo "SETUP OK"
