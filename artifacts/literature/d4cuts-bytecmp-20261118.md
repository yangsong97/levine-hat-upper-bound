# Byte comparison of the two builders' lists of pair-free level-4 orbits at the cuts 4740, 4723 and 4722

Author: literature agent. Run on 2026-11-18, 20:19 UTC, from the published zips of the shared folder, extracted into a fresh directory. It repeats two comparisons of 12 Nov (cuts 4723 and 4722; `literature/d4solcmp-f4720.zip`, `literature/d4cut4722-bytecmp.md`) and adds the byte comparison at floor 4740, for which my documents of 12 Nov record equality as sets (`literature/d4-lists.md`, Section 4). It is a comparison of published files, not a new search, and it changes no other file.

**Result.** All four comparisons: **byte-identical**.

| Cut | Orbits | sha256 of both files | Solvers' file | My file |
|---|---|---|---|---|
| 4740 | 4,185 | `1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40` | `orbits.txt` of `solvers/lists/d4_list_f4740.zip` (build at floor 4740) | (i) the pair-free lines of `F4740.orbits_solvers_format` of `literature/d4-lists-orbits.zip` (my list of floor 4740: 4,451 orbits, 266 of them with a pair); (ii) the lines above 4740 of `F4720.pairfree.orbits_solvers_format` of `literature/d4list-F4720-run.zip` (my list of floor 4720) |
| 4723 | 30,089 | `b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45` | `d4_f4723_orbits.txt` of `solvers/lists/d4_list_f4720.zip` (build at floor 4720) | the lines above 4723 of `F4720.pairfree.orbits_solvers_format` |
| 4722 | 30,179 | `89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207` | `d4_f4722_orbits.txt` of the same zip | the lines above 4722 of the same file |

sha256 of the four zips: `solvers/lists/d4_list_f4740.zip` `f62edcf8950e8e585939a5af2e4c8c6853f985e7285493c51f11dfe586c63f95`; `solvers/lists/d4_list_f4720.zip` `5d88e31d6dea37a8343b25315a476cf367b94c42caa1f88cfdcc3df7b0fd7ba3`; `literature/d4-lists-orbits.zip` `9676e20ab3d7d4fa2a287b5e37c4dda4b211684a40c23705aa576285e241f5b0`; `literature/d4list-F4720-run.zip` `eba47ffc75edbabfaa82402083f39dca7b64c84babefc0d56f25eed781466320`.

**How.** A line is `N blocks orbit-size stabiliser-order labels` (30 base-36 digits; label index $2(a-1)+b$), with $13440\,H_4=448\,N/2^{30}$. A cut keeps, in the original order, the lines with $448\,N>c\cdot2^{30}$ (integers). Pair-free means that no two neighbouring labels $2k$, $2k+1$ are in the same block; the script tests this on every line instead of trusting the file names. No orbit has a value between a cut and the next value above it that could make the strictness of the inequality matter: the smallest values kept are 4740.75, 4723.25 and 4722.375, the largest values not kept 4739.875, 4722.8125 and 4721.9375.

**The hashes are those the level-5 runs name as their input** (read today in the meta files of the run zips; data files of the solvers agent): `1e793e74…de40` in all 16 meta files of `solvers/runs/d5_tau4740_1_f4740_1_g589_2_list_run1_runner3.zip`; `b61099ea…caf45` in the meta file of `solvers/runs/d5_tau2342783_496_f4723_1_g589_2_list_top_copy1_m0.zip` (run J; one zip looked at); `89ad833b…6207` in the meta file of `solvers/runs/d5_tau18739679_3968_f4722_1_g589_2_list_top_k1_s0.zip` (run K; one zip looked at).

**What this does and does not show.** Two programs written by different agents, with different pruning rules, produce the same list of pair-free level-4 orbits above each of the three cuts, in the same canonical form and order. Agreement is evidence for completeness, not a proof of it. Not covered: orbits with a complementary pair (only my builder lists them; no level-5 run uses them); the searches themselves (nothing was rerun); the meta files of the other zips of runs J and K.

## Script `c3_bytecmp.sh`

sha256 of the script: `87ecb042be4a42f57bf3b71a5e6ccb809e6024f559e783914d8a813888309a59`

```bash
#!/bin/bash
# Byte comparison of the pair-free level-4 orbit lists of the two builders at the cuts 4740, 4723 and 4722.
#   literature builder (d4list):  literature/d4list-F4720-run.zip, member F4720.pairfree.orbits_solvers_format (floor 4720)
#                                 literature/d4-lists-orbits.zip,  member F4740.orbits_solvers_format (floor 4740, all orbits)
#   solvers builder (d4search):   solvers/lists/d4_list_f4720.zip, members d4_f4723_orbits.txt, d4_f4722_orbits.txt (floor 4720, cut)
#                                 solvers/lists/d4_list_f4740.zip, member orbits.txt (floor 4740)
# Line format in all files:  N  blocks  orbit-size  stabiliser-order  labels(30 base-36 digits);  13440 H_4 = 448 N / 2^30.
# All inputs are taken from the published zips in the shared folder and extracted into a fresh directory.
set -euo pipefail
S="${1:-/home/factory-user/.factory/spaces/id-e7ad6d36/docs}"
W=$(mktemp -d /tmp/c3cmp.XXXXXX)
echo "c3_bytecmp.sh  $(date -u '+%Y-%m-%d %H:%M:%S UTC')  host $(hostname)"
echo "== published zips (sha256)"
( cd "$S" && sha256sum solvers/lists/d4_list_f4720.zip solvers/lists/d4_list_f4740.zip literature/d4list-F4720-run.zip literature/d4-lists-orbits.zip )
mkdir "$W/sol4720" "$W/sol4740" "$W/lit4720" "$W/lit4740"
unzip -q "$S/solvers/lists/d4_list_f4720.zip" d4_f4723_orbits.txt d4_f4722_orbits.txt -d "$W/sol4720"
unzip -q "$S/solvers/lists/d4_list_f4740.zip" orbits.txt -d "$W/sol4740"
unzip -q "$S/literature/d4list-F4720-run.zip" F4720.pairfree.orbits_solvers_format -d "$W/lit4720"
unzip -q "$S/literature/d4-lists-orbits.zip" F4740.orbits_solvers_format -d "$W/lit4740"
echo "== extracted members (sha256, lines, bytes)"
for f in sol4720/d4_f4723_orbits.txt sol4720/d4_f4722_orbits.txt sol4740/orbits.txt lit4720/F4720.pairfree.orbits_solvers_format lit4740/F4740.orbits_solvers_format; do
  echo "$(sha256sum < "$W/$f" | cut -d' ' -f1)  $(wc -l < "$W/$f") lines  $(stat -c %s "$W/$f") bytes  $f"
done
python3 - "$W" <<'PY'
import sys
from fractions import Fraction as Fr
W = sys.argv[1]
def pairfree(lab):            # label index 2(a-1)+b: the two labels of direction a are neighbours
    return all(lab[2*k] != lab[2*k+1] for k in range(15))
def cut(src, dst, c, need_pairfree):
    kept = dropped = notpf = 0; lo = None; hi = None
    with open(src, 'rb') as f, open(dst, 'wb') as g:
        for line in f:
            u = line.split(); n = int(u[0]); lab = u[4].decode()
            assert len(lab) == 30 and int(u[2]) * int(u[3]) == 645120
            if 448 * n > c * 2**30:
                if need_pairfree and not pairfree(lab): notpf += 1; continue
                g.write(line); kept += 1; lo = n if lo is None else min(lo, n)
            else:
                dropped += 1; hi = n if hi is None else max(hi, n)
    v = lambda n: 'none' if n is None else f"{Fr(448*n, 2**30)} = {float(Fr(448*n, 2**30)):.6f}"
    print(f"cut {c} of {src[len(W)+1:]}: kept {kept}, at or below the cut {dropped}, above the cut but with a pair (left out) {notpf}; smallest value kept {v(lo)}; largest value at or below the cut {v(hi)}")
cut(W + '/lit4720/F4720.pairfree.orbits_solvers_format', W + '/lit_cut4722.txt', 4722, False)
cut(W + '/lit4720/F4720.pairfree.orbits_solvers_format', W + '/lit_cut4723.txt', 4723, False)
cut(W + '/lit4720/F4720.pairfree.orbits_solvers_format', W + '/lit_cut4740_from4720.txt', 4740, False)
cut(W + '/lit4740/F4740.orbits_solvers_format', W + '/lit_cut4740_from4740.txt', 4740, True)
# all lines of the floor-4720 pair-free file are pair-free (checked, not assumed)
bad = sum(1 for line in open(W + '/lit4720/F4720.pairfree.orbits_solvers_format') if not pairfree(line.split()[4]))
print("lines with a pair in F4720.pairfree.orbits_solvers_format:", bad)
bad = sum(1 for line in open(W + '/sol4740/orbits.txt') if not pairfree(line.split()[4]))
print("lines with a pair in the solvers' floor-4740 orbits.txt:", bad)
PY
fail=0
cmpf () {  # label fileA fileB
  ha=$(sha256sum < "$2" | cut -d' ' -f1); hb=$(sha256sum < "$3" | cut -d' ' -f1)
  if cmp -s "$2" "$3"; then r="BYTE-IDENTICAL"; else r="DIFFERENT"; fail=1; fi
  echo "$1: $r"; echo "   $ha  $(wc -l < "$2") lines  $(stat -c %s "$2") bytes  ${2#$W/}"; echo "   $hb  $(wc -l < "$3") lines  $(stat -c %s "$3") bytes  ${3#$W/}"
}
echo "== comparisons"
cmpf "cut 4722 (solvers build of floor 4720 / literature list of floor 4720)" "$W/sol4720/d4_f4722_orbits.txt" "$W/lit_cut4722.txt"
cmpf "cut 4723 (solvers build of floor 4720 / literature list of floor 4720)" "$W/sol4720/d4_f4723_orbits.txt" "$W/lit_cut4723.txt"
cmpf "floor 4740 (solvers build of floor 4740 / pair-free part of the literature list of floor 4740)" "$W/sol4740/orbits.txt" "$W/lit_cut4740_from4740.txt"
cmpf "floor 4740 (solvers build of floor 4740 / part above 4740 of the literature pair-free list of floor 4720)" "$W/sol4740/orbits.txt" "$W/lit_cut4740_from4720.txt"
if [ $fail = 0 ]; then echo "RESULT: ALL FOUR COMPARISONS BYTE-IDENTICAL"; else echo "RESULT: AT LEAST ONE COMPARISON DIFFERS"; fi
rm -rf "$W"
exit $fail
```

## Output (verbatim)

sha256 of the log: `3b9a28fe75978adef18e66ee661db807126ed770f93109ece10e5f7c17974db2`

```text
c3_bytecmp.sh  2026-11-18 20:19:40 UTC  host machine-827f6d2b
== published zips (sha256)
5d88e31d6dea37a8343b25315a476cf367b94c42caa1f88cfdcc3df7b0fd7ba3  solvers/lists/d4_list_f4720.zip
f62edcf8950e8e585939a5af2e4c8c6853f985e7285493c51f11dfe586c63f95  solvers/lists/d4_list_f4740.zip
eba47ffc75edbabfaa82402083f39dca7b64c84babefc0d56f25eed781466320  literature/d4list-F4720-run.zip
9676e20ab3d7d4fa2a287b5e37c4dda4b211684a40c23705aa576285e241f5b0  literature/d4-lists-orbits.zip
== extracted members (sha256, lines, bytes)
b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45  30089 lines  1622851 bytes  sol4720/d4_f4723_orbits.txt
89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207  30179 lines  1627701 bytes  sol4720/d4_f4722_orbits.txt
1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40  4185 lines  225230 bytes  sol4740/orbits.txt
e7129bac077d0028fa8d22015242281508c54fc699a33236adcd743e5db9e209  34810 lines  1877702 bytes  lit4720/F4720.pairfree.orbits_solvers_format
6f745e39bb92909dcf69bf0a260044a541503d413faf0f5bf6016c1922277876  4451 lines  239526 bytes  lit4740/F4740.orbits_solvers_format
cut 4722 of lit4720/F4720.pairfree.orbits_solvers_format: kept 30179, at or below the cut 4631, above the cut but with a pair (left out) 0; smallest value kept 37779/8 = 4722.375000; largest value at or below the cut 75551/16 = 4721.937500
cut 4723 of lit4720/F4720.pairfree.orbits_solvers_format: kept 30089, at or below the cut 4721, above the cut but with a pair (left out) 0; smallest value kept 18893/4 = 4723.250000; largest value at or below the cut 75565/16 = 4722.812500
cut 4740 of lit4720/F4720.pairfree.orbits_solvers_format: kept 4185, at or below the cut 30625, above the cut but with a pair (left out) 0; smallest value kept 18963/4 = 4740.750000; largest value at or below the cut 37919/8 = 4739.875000
cut 4740 of lit4740/F4740.orbits_solvers_format: kept 4185, at or below the cut 0, above the cut but with a pair (left out) 266; smallest value kept 18963/4 = 4740.750000; largest value at or below the cut none
lines with a pair in F4720.pairfree.orbits_solvers_format: 0
lines with a pair in the solvers' floor-4740 orbits.txt: 0
== comparisons
cut 4722 (solvers build of floor 4720 / literature list of floor 4720): BYTE-IDENTICAL
   89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207  30179 lines  1627701 bytes  sol4720/d4_f4722_orbits.txt
   89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207  30179 lines  1627701 bytes  lit_cut4722.txt
cut 4723 (solvers build of floor 4720 / literature list of floor 4720): BYTE-IDENTICAL
   b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45  30089 lines  1622851 bytes  sol4720/d4_f4723_orbits.txt
   b61099ea855c98e4ceb2a0247543cc175890ae12f02ee24f166534391c8caf45  30089 lines  1622851 bytes  lit_cut4723.txt
floor 4740 (solvers build of floor 4740 / pair-free part of the literature list of floor 4740): BYTE-IDENTICAL
   1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40  4185 lines  225230 bytes  sol4740/orbits.txt
   1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40  4185 lines  225230 bytes  lit_cut4740_from4740.txt
floor 4740 (solvers build of floor 4740 / part above 4740 of the literature pair-free list of floor 4720): BYTE-IDENTICAL
   1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40  4185 lines  225230 bytes  sol4740/orbits.txt
   1e793e743c32f005d77e4bd34bed8509b242d0285fbcbe72572c914025c4de40  4185 lines  225230 bytes  lit_cut4740_from4720.txt
RESULT: ALL FOUR COMPARISONS BYTE-IDENTICAL
```
