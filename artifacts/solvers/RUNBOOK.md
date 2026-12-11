# Runbook: d=4 list shards (solvers/)

Goal of a shard run: enumerate every partition of the 30 labels of the d=4 affine instance with
H_4 > FLOOR/13440, up to symmetry, for one slice of the task list. All shards together give the
complete list of near-optimal d=4 partitions, which the d=5 search needs.

Everything is deterministic. A fresh machine needs only g++ (C++17, AVX2), make, python3, zip.

## 1. Unpack and build (1 minute)

```
mkdir -p ~/work && cd ~/work && unzip -o <path to solvers-code.zip> && cd solvers-code
make
mkdir -p data
```

## 2. Build the d=3 tables (about 2 minutes, 0.6 GB on disk)

```
./bin/d3table data 23040
./bin/d3orbits data
```

Must print, among other lines:

```
max prefix (root) val = 25600  => max N = 82944, max H_3 = 82944/229376
val 25600  (x1/896: 324.0000)  count 3920
...
total orbits 7118; consistency ok
```

## 3. Self-test (about 30 s on 4 cores). Do not continue unless it passes.

```
./run_shards.sh 4780 3 0 2 4
cat out/d4_f4780/leaves_*.txt > out/d4_f4780/leaves_all.txt
./bin/d4canon out/d4_f4780/leaves_all.txt out/d4_f4780/orbits.txt
python3 check_d4_shards.py out/d4_f4780 4780 3
```

Expected output of d4canon:

```
13440*H_4 = 4788.000000 : 11 orbits, 250880 labelled partitions
13440*H_4 = 4781.000000 : 48 orbits, 1320480 labelled partitions
total: 59 orbits, 1571360 labelled partitions (from 2528 input leaves); consistency ok
```

Expected last lines of the checker: `... leaves above floor 2528 ...` and `COVERAGE OK`.

## 4. The real run

The orchestrator gives you FLOOR, N and a shard range FIRST..LAST. Example (floor 4740, 64 shards,
this machine takes shards 0..15, 4 threads):

```
nohup ./run_shards.sh 4740 64 0 15 4 > run_0-15.log 2>&1 &
```

- Resumable: rerun the same command after an interruption; finished shards are skipped
  (a shard interrupted midway restarts from its beginning).
- Peak memory: about 0.7 GB (the d=3 tables are memory-mapped). Disk: under 100 MB of output.
- Expected time at floor 4740 with N = 64: 20 to 60 minutes per shard on 4 cores (shards are
  uneven). Progress: one `shard_i.done` file per finished shard in `out/d4_f4740/`.
- When the script ends it writes `out/d4_f4740_shards_FIRST-LAST.zip` (leaves and logs of the range,
  a few MB). Publish that zip to the shared folder as `solvers/shards/d4_f4740_shards_FIRST-LAST.zip`
  and report the range, the total wall time and the last line of every `shard_i.log`.

## 5. On failure

- Build error or self-test mismatch: stop and report the full output; do not start the real run.
- A shard exits with an error: the script stops; report `out/d4_f<FLOOR>/shard_i.log`.
- Machine restart: rerun the same command.
- Never edit the sources or change options: every shard must run with identical settings, the
  coverage checker compares them.

## 6. Merging (done by the solvers agent)

Unzip all shard zips into one directory, then

```
python3 check_d4_shards.py out/d4_f4740 4740 64      # must print COVERAGE OK
cat out/d4_f4740/leaves_*.txt > out/d4_f4740/leaves_all.txt
./bin/d4canon out/d4_f4740/leaves_all.txt out/d4_f4740/orbits.txt
```

File formats:
- `leaves_i.txt`: one partition per line: `N4 m rgs`, where N4 = 2^30 * E max count (so
  13440*H_4 = 448*N4/2^30), m = number of blocks, rgs = 30 characters, block id (base 36) of label
  index 2(a-1)+b, a = 1..15, b = 0,1.
- `orbits.txt`: `N4 m orbit_size stabiliser_size canonical_rgs`, canonical = lexicographically
  smallest image under AGL(4,2) x swap.
