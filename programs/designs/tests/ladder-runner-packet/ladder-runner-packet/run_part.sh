#!/bin/bash
# run_part.sh P N : part P (1 .. N) of the N = 24 parts of the ladder.  Result: ladder_part_P.txt (and the same lines on standard output).
cd "$(dirname "$0")" || exit 1
exec python3 run_part.py "$@"
