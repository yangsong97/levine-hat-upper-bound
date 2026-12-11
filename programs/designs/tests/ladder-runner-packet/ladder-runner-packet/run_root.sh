#!/bin/bash
# run_root.sh OUTBASE LIST LINE NUM DEN ROOTSTRING OUT2 [generator options ...]
# One root of the ladder.  The certificate stream of the generator goes through pipebuf.py (a memory buffer that changes nothing) and then
# through ONE tee to four readers:  sha256sum,  wc -c,  the second checker (Verifier 2's driver ladder_check.py, which runs its treechk6),
# and the first checker treecheck2p.  Nothing of the stream is stored.  The second checker reads its branch of the tee through a second
# pipebuf.py, so that the two checkers do not wait for each other; its driver hashes what it reads, and run_part.py accepts its verdict
# only if its byte count and sha256 are those of the sha256sum / wc branch.
#   first checker:   treecheck2p NUM DEN --threads 1 --roots OUTBASE.root -        (OUTBASE.root = the line of the list)
#   second checker:  pipebuf.py < fifo | python3 ladder-check-packet/ladder_check.py ROOTSTRING OUT2    (root and threshold are looked up by the driver in its own file)
# Files written: OUTBASE.root, .sha, .bytes, .chk (output of treecheck2p), .generr (messages of the generator), .chk2 (the line of the second
# checker), .chk2err, .exit (exit codes: generator pipebuf tee treecheck2p sha256sum wc, and the pipe pipebuf | ladder_check.py with pipefail); the second checker writes OUT2/NAME.chk.
H=$(cd "$(dirname "$0")" && pwd)
B=$1; LIST=$2; LINE=$3; NUM=$4; DEN=$5; ROOT=$6; OUT2=$7; shift 7
sed -n "$((LINE+1))p" "$H/$LIST" > "$B.root"
rm -f "$B.f1" "$B.f2" "$B.f3"; mkfifo "$B.f1" "$B.f2" "$B.f3" || exit 90
sha256sum < "$B.f1" > "$B.sha" & p1=$!
wc -c < "$B.f2" > "$B.bytes" & p2=$!
( set -o pipefail; python3 "$H/pipebuf.py" < "$B.f3" | LADDER_PRODUCER="designs nclose (ladder-runner-packet): $LIST line $LINE, $NUM/$DEN --rounds 128 $* --cert -" python3 "$H/ladder-check-packet/ladder_check.py" "$ROOT" "$OUT2" > "$B.chk2" 2> "$B.chk2err" ) & p3=$!
OMP_NUM_THREADS=1 "$H/nclose" "$H/$LIST" "$NUM" "$DEN" --line "$LINE" --rounds 128 "$@" --cert - 2> "$B.generr" | python3 "$H/pipebuf.py" | tee -p "$B.f1" "$B.f2" "$B.f3" | "$H/treecheck2p" "$NUM" "$DEN" --threads 1 --roots "$B.root" - > "$B.chk" 2>&1
st=("${PIPESTATUS[@]}"); wait $p1; s1=$?; wait $p2; s2=$?; wait $p3; s3=$?
rm -f "$B.f1" "$B.f2" "$B.f3"
echo "${st[0]} ${st[1]} ${st[2]} ${st[3]} $s1 $s2 $s3" > "$B.exit"
