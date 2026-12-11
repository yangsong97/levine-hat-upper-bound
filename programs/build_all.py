#!/usr/bin/env python3
"""Compile every C++ program of programs/BUILD.tsv with its stated flags.

Usage: python3 programs/build_all.py [OUTDIR]      (run from the root of the repository)

Each source is compiled in its own directory as  g++ FLAGS -o OUTDIR/<n>_<name> SOURCE ; the sha256 of the source
is compared with the table first. Prints one line per program and a summary; exit status 0 only if all compile.
Flags with -march=native need the processor the program was written for: the level-5 engines (d5glue, hsearch,
typeB) use AVX-512 and do not compile or run without it."""
import csv, hashlib, os, subprocess, sys, time
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '/tmp/levine-build')
os.makedirs(out, exist_ok=True)
rows = list(csv.reader(open(os.path.join(root, 'programs', 'BUILD.tsv')), delimiter='\t'))[1:]
ok = bad = 0; t0 = time.time()
for i, (src, sha, flags, origin) in enumerate(rows):
    p = os.path.join(root, src)
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if h != sha:
        print(f'HASH DIFFERS  {src}'); bad += 1; continue
    exe = os.path.join(out, f'{i:03d}_' + os.path.basename(src).rsplit('.', 1)[0])
    r = subprocess.run(['g++'] + flags.split() + ['-o', exe, os.path.basename(p)], cwd=os.path.dirname(p), capture_output=True, text=True)
    if r.returncode == 0 and os.path.exists(exe):
        ok += 1; print(f'ok            {src}   [{flags}]')
    else:
        bad += 1; print(f'FAILED        {src}   [{flags}]\n' + '\n'.join('      ' + l for l in r.stderr.splitlines()[:6]))
print(f'compiled {ok} of {len(rows)}, failed {bad}, {time.time() - t0:.0f} s, g++ {subprocess.run(["g++", "-dumpfullversion"], capture_output=True, text=True).stdout.strip()}')
sys.exit(1 if bad else 0)
