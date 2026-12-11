# Byte comparison of the d=4 input list at the cut 4722

Author: literature agent. Run on 2026-11-12, 23:48 UTC. This file is the written record of a comparison that I had reported by message only (19:00 UTC); it replaces nothing and changes no other file (`literature/d4solcmp-f4720.zip` is untouched).

**Statement.** The file `d4_f4722_orbits.txt` of `solvers/lists/d4_list_f4720.zip` (the solvers agent's `d4search` build at floor 4720, cut at 4722) and the cut above 4722 of my own list (`F4720.pairfree.orbits_solvers_format` of `literature/d4list-F4720-run.zip`, built with my kit v2 at floor 4720) are **byte-identical**: 30,179 lines, 1,627,701 bytes, sha256 `89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207` for both. This is the hash that `STATUS.md` quotes for the d=4 input list of run K.

| File | sha256 |
|---|---|
| `solvers/lists/d4_list_f4720.zip` | `5d88e31d6dea37a8343b25315a476cf367b94c42caa1f88cfdcc3df7b0fd7ba3` |
| its member `d4_f4722_orbits.txt` (file A) | `89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207` |
| `literature/d4list-F4720-run.zip` | `eba47ffc75edbabfaa82402083f39dca7b64c84babefc0d56f25eed781466320` |
| its member `F4720.pairfree.orbits_solvers_format` (34,810 lines) | `e7129bac077d0028fa8d22015242281508c54fc699a33236adcd743e5db9e209` |
| the lines of that member with $13440\,H_4>4722$ (file B) | `89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207` |

**How.** Both members are extracted from the published zips into a fresh directory. A line has the form `N blocks orbit-size stabiliser-order labels` (the first column is called N4 in the script; labels are 30 base-36 digits) with $13440\,H_4=448\,N/2^{30}$; file B keeps, in the original order, the lines with $448\,N>4722\cdot2^{30}$ (integer arithmetic). Then `cmp` and `sha256sum`. No orbit has a value between $75551/16=4721.9375$ and $37779/8=4722.375$, so the cut is not sensitive to the strictness of the inequality.

**What this does and does not show.** It shows that two enumerations written by different agents (my builder; the solvers agent's `d4search`, which I ran as given without reading its source) produce the same list of pair-free $d=4$ orbits above 4722, in the same canonical form and the same order. The comparison at the level of sets, with the values recomputed from the definition and my own canonicaliser applied to the 1,097,725 raw leaves of the second build, is in `literature/d4solcmp-f4720.zip` (sha256 `036d25621231c09d16291c316bdf5507958b390ffe0c37f7aab6c59285c2349f`). Not covered: orbits that contain a complementary pair (they are not in these files and no level-5 run uses them); anything about the level-5 run that reads this list.

## Script `bytecmp4722.sh`
sha256 of the script: `38f2744aa0ffa0c79126d51d2eec0aa5dcf9d24962a59db68ea5e21563035d6e`

```bash
#!/bin/bash
# Byte comparison of the d=4 input list at the cut 4722 (pair-free orbits with 13440 H_4 > 4722):
#   A = d4_f4722_orbits.txt of solvers/lists/d4_list_f4720.zip   (solvers agent's d4search build, floor 4720)
#   B = the lines with 448*N4 > 4722*2^30 of F4720.pairfree.orbits_solvers_format
#       of literature/d4list-F4720-run.zip                        (literature agent's builder, kit v2, floor 4720)
# Both inputs are taken from the published zips in the shared folder, extracted to a fresh directory.
set -euo pipefail
S="${1:-/home/factory-user/.factory/spaces/id-e7ad6d36/docs}"
EXPECT=89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207
W=$(mktemp -d /tmp/bytecmp4722.XXXXXX)
echo "bytecmp4722.sh  $(date -u '+%Y-%m-%d %H:%M:%S UTC')  host $(hostname)"
echo "== published zips (sha256)"
( cd "$S" && sha256sum solvers/lists/d4_list_f4720.zip literature/d4list-F4720-run.zip )
mkdir "$W/A" "$W/B"
unzip -q "$S/solvers/lists/d4_list_f4720.zip" d4_f4722_orbits.txt -d "$W/A"
unzip -q "$S/literature/d4list-F4720-run.zip" F4720.pairfree.orbits_solvers_format -d "$W/B"
echo "== extracted members (sha256, lines, bytes)"
for f in "$W/A/d4_f4722_orbits.txt" "$W/B/F4720.pairfree.orbits_solvers_format"; do
  echo "$(sha256sum < "$f" | cut -d' ' -f1)  $(wc -l < "$f") lines  $(stat -c %s "$f") bytes  ${f#$W/}"
done
echo "== cut of B: keep the lines with 448*N4 > 4722*2^30 (exact integers, order unchanged)"
python3 - "$W/B/F4720.pairfree.orbits_solvers_format" "$W/B/cut4722.txt" <<'PY'
import sys
from fractions import Fraction as Fr
src, dst = sys.argv[1], sys.argv[2]
kept = dropped = 0; lo = None; hi = None
with open(src, 'rb') as f, open(dst, 'wb') as g:
    for line in f:
        n4 = int(line.split()[0])
        if 448 * n4 > 4722 * 2**30:
            g.write(line); kept += 1
            lo = n4 if lo is None else min(lo, n4)
        else:
            dropped += 1
            hi = n4 if hi is None else max(hi, n4)
v = lambda n: Fr(448 * n, 2**30)
print(f"kept {kept} lines, dropped {dropped} lines")
print(f"smallest value kept:    13440 H_4 = {v(lo)} = {float(v(lo)):.6f}  (N4 = {lo})")
print(f"largest value dropped:  13440 H_4 = {v(hi)} = {float(v(hi)):.6f}  (N4 = {hi})")
PY
echo "== the two files (sha256, lines, bytes)"
for f in "$W/A/d4_f4722_orbits.txt" "$W/B/cut4722.txt"; do
  echo "$(sha256sum < "$f" | cut -d' ' -f1)  $(wc -l < "$f") lines  $(stat -c %s "$f") bytes  ${f#$W/}"
done
ha=$(sha256sum < "$W/A/d4_f4722_orbits.txt" | cut -d' ' -f1)
hb=$(sha256sum < "$W/B/cut4722.txt" | cut -d' ' -f1)
if cmp "$W/A/d4_f4722_orbits.txt" "$W/B/cut4722.txt"; then echo "cmp: no difference"; else echo "RESULT: FILES DIFFER"; exit 1; fi
[ "$ha" = "$hb" ] || { echo "RESULT: HASHES DIFFER"; exit 1; }
[ "$ha" = "$EXPECT" ] || { echo "RESULT: files identical but sha256 is not the expected $EXPECT"; exit 1; }
echo "RESULT: BYTE-IDENTICAL; sha256 of both = $EXPECT (the hash quoted for the d=4 input list at the cut 4722)"
rm -rf "$W"
```

## Output (verbatim)

sha256 of the log: `25dabc45fde841042dddda9ceb7b1b05d25721a5a68fb8fd44d04b8356a83156`

```text
bytecmp4722.sh  2026-11-12 23:48:30 UTC  host machine-827f6d2b
== published zips (sha256)
5d88e31d6dea37a8343b25315a476cf367b94c42caa1f88cfdcc3df7b0fd7ba3  solvers/lists/d4_list_f4720.zip
eba47ffc75edbabfaa82402083f39dca7b64c84babefc0d56f25eed781466320  literature/d4list-F4720-run.zip
== extracted members (sha256, lines, bytes)
89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207  30179 lines  1627701 bytes  A/d4_f4722_orbits.txt
e7129bac077d0028fa8d22015242281508c54fc699a33236adcd743e5db9e209  34810 lines  1877702 bytes  B/F4720.pairfree.orbits_solvers_format
== cut of B: keep the lines with 448*N4 > 4722*2^30 (exact integers, order unchanged)
kept 30179 lines, dropped 4631 lines
smallest value kept:    13440 H_4 = 37779/8 = 4722.375000  (N4 = 11318329344)
largest value dropped:  13440 H_4 = 75551/16 = 4721.937500  (N4 = 11317280768)
== the two files (sha256, lines, bytes)
89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207  30179 lines  1627701 bytes  A/d4_f4722_orbits.txt
89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207  30179 lines  1627701 bytes  B/cut4722.txt
cmp: no difference
RESULT: BYTE-IDENTICAL; sha256 of both = 89ad833b306bfba4128d81308c64887457b700c5cc12c5c28c339016ca996207 (the hash quoted for the d=4 input list at the cut 4722)
```
