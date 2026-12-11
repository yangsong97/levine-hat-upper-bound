#!/bin/bash
# reduce_leaves.sh NAME TAG F_NUM F_DEN SHARD [SHARD ...]
# For closure runs (listmode topclose closednodes) with millions of recorded leaves: run on the machine that holds the shards
# SHARD... of out5/NAME (all finished) and reduces their leaf files to what the central acceptance (close_accept_parts.py)
# needs; the files .above and .closed stay on the machine.  f = F_NUM/F_DEN must be the tau of the run; TAG names the machine
# within the copy (for instance copy1_m3).
#  1. check_d5_runs_lowmem.py --digest : leaf lines of every shard against the above= counts of its log -> shard_i.leafdig
#  2. verify_closed.py                 : foreign test of every closed node -> shard_i.closedcheck
#  3. foreign test of every recorded leaf of the shards: tb_node_check must answer "nodes L, top-complete 0" -> leaves_TAG.tbcheck
#  4. d5orbits_stream on the leaf files of the shards: exact K_5 of every orbit recomputed (integer code independent of the
#     engine) and compared with the engine's values of every leaf; orbits under G_5 by canonical representative
#     -> part_TAG.txt (orbit file), ORBITS_TAG.txt (report), orbits_TAG.err
#  5. part_TAG.manifest: per shard the number of leaf lines and the sha256 of its .above file; the verdict lines of 1 to 4
#  6. out5/NAME_TAG.zip: shard_i.log, .meta, .out, .leafdig, .closedcheck of the shards and the files of 3 to 5
# Exit status 0 iff every step passed; the last line is then "REDUCTION OK ...".
# Environment (run below run J): ZIPMETHOD (default bzip2; "deflate" for a zip program without bzip2 support): compression of the
# entries of the zip, which stays an ordinary .zip.  NOPART=1 (second copy): part_TAG.txt is NOT put into the zip; it stays on the
# machine, and the manifest carries its sha256 and number of orbits as always (compare_copies.py compares them with the first copy).
set -u
cd "$(dirname "$0")"
[ $# -ge 5 ] || { sed -n 2,16p "$0"; exit 2; }
NAME=$1; TAG=$2; FN=$3; FD=$4; shift 4
D=out5/$NAME
stop() { echo "REDUCTION FAILED: $*"; exit 1; }
[ -d "$D" ] || stop "no directory $D"
case "${NOPART:-}" in ""|1) ;; *) stop "NOPART must be 1 or unset";; esac
case "${ZIPMETHOD:-bzip2}" in bzip2|deflate) ;; *) stop "ZIPMETHOD must be bzip2 or deflate";; esac
rm -f $D/ziptest_$TAG.zip; zip -q -Z ${ZIPMETHOD:-bzip2} -9 -j $D/ziptest_$TAG.zip "$0" > /dev/null 2>&1 && rm -f $D/ziptest_$TAG.zip || stop "the zip program of this machine cannot write the method ${ZIPMETHOD:-bzip2} (set ZIPMETHOD=deflate)"
for i in "$@"; do
  [ -f $D/shard_$i.done ] || stop "shard $i is not finished (no $D/shard_$i.done)"
  [ -f $D/shard_$i.above ] || stop "no leaf file $D/shard_$i.above"
  head -n 1 $D/shard_$i.log | grep -q "^d5glue tau=$FN/$FD "  || stop "shard $i is not a run at tau = $FN/$FD"
done
python3 check_d5_runs_lowmem.py --digest $D > $D/reduce_$TAG.digest.txt 2>&1 || { tail -n 2 $D/reduce_$TAG.digest.txt; stop "step 1 (leaf digests)"; }
L1=$(tail -n 1 $D/reduce_$TAG.digest.txt); echo "$L1"
case "$L1" in "LEAF DIGESTS WRITTEN"*) ;; *) stop "step 1 (leaf digests)";; esac
python3 verify_closed.py $D > $D/reduce_$TAG.closed.txt 2>&1 || { tail -n 2 $D/reduce_$TAG.closed.txt; stop "step 2 (foreign test of the closed nodes)"; }
L2=$(tail -n 1 $D/reduce_$TAG.closed.txt); echo "$L2"
FILES=$(for i in "$@"; do echo $D/shard_$i.above; done)
L=$(cat $FILES | wc -l)
cat $FILES | awk '{print $3}' | ./bin/tb_node_check > /dev/null 2> $D/leaves_$TAG.tbcheck || stop "step 3 (the foreign program failed)"
L3=$(cat $D/leaves_$TAG.tbcheck); echo "recorded leaves, foreign program: $L3"
[ "$L3" = "nodes $L, top-complete 0" ] || stop "step 3: expected 'nodes $L, top-complete 0'"
rm -f $D/part_$TAG.txt $D/ORBITS_$TAG.txt $D/orbits_$TAG.err
if [ "$L" -gt 0 ]; then
  ./bin/d5orbits_stream $FN $FD $D/part_$TAG.txt selftest=3 chunk=2000000 $FILES > $D/ORBITS_$TAG.txt 2> $D/orbits_$TAG.err || { tail -n 3 $D/orbits_$TAG.err; stop "step 4 (orbit reduction)"; }
  [ "$(tail -n 1 $D/ORBITS_$TAG.txt)" = "D5ORBITS OK" ] || stop "step 4: no D5ORBITS OK"
  grep -q "^input: $L leaves " $D/ORBITS_$TAG.txt || stop "step 4: the orbit reduction did not read $L leaves"
  grep -E '^(input|orbits under|total above)' $D/ORBITS_$TAG.txt
  PSHA=$(sha256sum $D/part_$TAG.txt | cut -d' ' -f1); L4="orbits: $(grep -c -v '^#' $D/part_$TAG.txt) part_sha256 $PSHA"
else
  echo "no recorded leaves in these shards: no orbit file"; L4="orbits: 0 part_sha256 -"
fi
{ echo "# part manifest v1: run $NAME tag $TAG f = $FN/$FD"
  for i in "$@"; do echo "shard $i leaves $(wc -l < $D/shard_$i.above) above_sha256 $(sha256sum $D/shard_$i.above | cut -d' ' -f1)"; done
  echo "total leaves $L"; echo "digest: $L1"; echo "closed: $L2"; echo "leaves: $L3"; echo "$L4"; } > $D/part_$TAG.manifest
Z=out5/${NAME}_$TAG.zip; rm -f $Z
zip -q -Z ${ZIPMETHOD:-bzip2} -9 -j $Z $(for i in "$@"; do echo $D/shard_$i.log $D/shard_$i.meta $D/shard_$i.out $D/shard_$i.leafdig; [ -f $D/shard_$i.closedcheck ] && echo $D/shard_$i.closedcheck; done) \
  $D/part_$TAG.manifest $D/leaves_$TAG.tbcheck $( [ -f $D/part_$TAG.txt ] && echo $( [ -z "${NOPART:-}" ] && echo $D/part_$TAG.txt ) $D/ORBITS_$TAG.txt $D/orbits_$TAG.err ) || stop "zip"
echo "REDUCTION OK: $# shards, $L leaves, $L4; $Z ($(stat -c %s $Z) bytes, sha256 $(sha256sum $Z | cut -d' ' -f1))${NOPART:+; NOPART: the orbit file is not in the zip and stays in $D}"
