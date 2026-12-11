#!/usr/bin/env python3
"""Fill the documents of the release, copy the tools, write checks/QUOTED-HASHES.tsv and MANIFEST.sha256.
Usage: assemble.py AUTHORED TREE TOOLS"""
import sys, os, re, hashlib, shutil, csv, json, subprocess
auth, tree, tools = sys.argv[1:4]
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def walk(d):
    out = []
    for a, ds, fs in os.walk(d):
        ds[:] = sorted(x for x in ds if x not in ('.git', '__pycache__'))
        for f in sorted(fs):
            if not f.endswith('.pyc'): out.append(os.path.join(a, f))
    return out
# copy authored files
for p in walk(auth):
    rel = os.path.relpath(p, auth); q = os.path.join(tree, rel)
    if rel in ('release-config.json', 'licence-section.md'): continue
    os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copyfile(p, q)
os.makedirs(os.path.join(tree, 'release-records/tools'), exist_ok=True)
for f in ('build_release.py', 'verify_release.py', 'scan.py', 'assemble.py'):
    shutil.copyfile(os.path.join(tools, f), os.path.join(tree, 'release-records/tools', f))
os.makedirs(os.path.join(tree, 'checks'), exist_ok=True)
open(os.path.join(tree, 'checks/QUOTED-HASHES.tsv'), 'a').close()  # so that the count of files does not depend on an earlier run
files = list(csv.reader(open(os.path.join(tree, 'release-records/FILES.tsv')), delimiter='\t'))[1:]
build = list(csv.reader(open(os.path.join(tree, 'programs/BUILD.tsv')), delimiter='\t'))[1:]
added = {l.strip() for l in open(os.path.join(tree, 'release-records/ADDED-DOCUMENTS.txt')) if l.strip() and not l.startswith('#')}
cfg = json.load(open(os.path.join(auth, 'release-config.json')))
DEFAULT_LICENCE = """**No licence has been chosen yet, and this tree has no licence file.** Until the owner adds one, the usual default applies: you may read the files, but no permission to copy, change or redistribute them is given. The earlier repository linked above has no licence file either."""
def manifest_files():
    return [os.path.relpath(p, tree) for p in walk(tree) if os.path.relpath(p, tree) != 'MANIFEST.sha256']
def fill(m):
    k, _, a = m.group(1).partition(':')
    if k == 'sha256': return sha(os.path.join(tree, a))
    if k == 'bytes': return f'{os.path.getsize(os.path.join(tree, a)):,}'
    if k == 'count': return f'{len(walk(os.path.join(tree, a))):,}'
    if k == 'bytesum': return f'{sum(os.path.getsize(p) for p in walk(os.path.join(tree, a))):,}'
    if k == 'changedcount': return str(sum(1 for r in files if r[0].startswith('artifacts/') and r[3] not in added and r[7].startswith('changed')))
    if k == 'addedcount': return str(len(added))
    if k == 'addeddiffer': return str(sum(1 for r in files if r[3] in added and 'differs' in r[7]))
    if k == 'manifestcount': return f'{len(manifest_files())}'
    if k == 'foldersha': return next(r[5] for r in files if r[3] == a)
    if k == 'licence_section':
        lp = os.path.join(auth, 'licence-section.md')
        t = open(lp).read() if os.path.exists(lp) else (cfg.get('licence_section') or DEFAULT_LICENCE)
        return re.sub(r'\{\{([^}]+)\}\}', fill, t).strip()
    if k == 'author_line': return ('**' + cfg['author_line'].strip() + '**\n\n') if cfg.get('author_line') else ''
    if k == 'manifestrows': return str(sum(1 for l in open(os.path.join(tree, 'paper/src/artifacts.sha256')) if l.strip()))
    if k == 'releasedcount': return str(sum(1 for r in files if r[0].startswith('artifacts/') and r[3] not in added))
    if k == 'pdfpages': return re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', os.path.join(tree, 'paper/hat-game-bound.pdf')], capture_output=True, text=True).stdout).group(1)
    if k == 'stage': return re.search(r'Stage (\d+)', subprocess.run(['pdftotext', '-l', '1', os.path.join(tree, 'paper/hat-game-bound.pdf'), '-'], capture_output=True, text=True).stdout).group(1)
    if k == 'latexpages': return str(cfg['pdflatex_pages'])
    if k == 'erratacount': return re.search(r'Count: \d+ numbers, (\d+) errata', open(os.path.join(tree, 'paper/source-errata.md')).read()).group(1)
    if k == 'buildcount': return str(len(build))
    if k == 'defaultcount': return str(sum(1 for r in build if r[3].startswith('RELEASE DEFAULT')))
    raise SystemExit('unknown placeholder ' + m.group(0))
docs = ['README.md', 'REPRODUCING.md', 'AI-USE.md', 'release-records/README.md']
for d in docs:
    p = os.path.join(tree, d); t = open(p).read()
    t = re.sub(r'\{\{([^}]+)\}\}', fill, t); open(p, 'w').write(t)
# quoted hashes: every 64-digit hex string of the three top documents must be explained
OTHER = {
 '10f72917409d85c053cd266da128fd1f017432635dd2a02cfdee3dddb72d3a9c': ('member', 'artifacts/verification2/ladder-check-packet.zip::ladder-check-packet/treechk6.cpp'),
 '44abee9af643d203dc3aca2d004d54f69f2d65e9cffd9936d8f4249c0512a9f2': ('member', 'artifacts/solvers/runs/runK_recorded_1107063.zip::exceptions5.txt'),
 '65ce017f105bf1d9c79680fa7dd8b00fbc06c30a673347cd448ec1b48b931140': ('xzmember', 'artifacts/reductions/runK-dryrun.zip::runK-dryrun/logs/kinds_all.verdicts.xz'),
 'd1a7110efbd447d4e4692b1427445aa7f6e875d3d8533e471db51d73c11d7339': ('stated', 'artifacts/reductions/runK-record-check.zip::runK-record-check/final_checks.log'),
 'c898590e9d29c76a9350a16d580b18ada5211d6ae3ca64dbefba1f1d88ea7a8d': ('stated', 'artifacts/reductions/runK-record-check.zip::runK-record-check/final_checks.log'),
 '374f617f3049467e2fd76075a1f79c9fe1eb76b4921000877e161139348ed4f8': ('stated', 'artifacts/structure/paper-appendixB-H4-reading.zip::h4-reading/README.txt'),
}
byhash = {}
for rel in manifest_files(): byhash.setdefault(sha(os.path.join(tree, rel)), rel)
rows = []
for d in ['README.md', 'REPRODUCING.md', 'AI-USE.md']:
    for h in sorted(set(re.findall(r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])', open(os.path.join(tree, d)).read()))):
        if h in OTHER: rows.append((d, h) + OTHER[h])
        elif h in byhash: rows.append((d, h, 'file', byhash[h]))
        elif h == next(r[5] for r in files if r[3] == 'STATUS.md'): rows.append((d, h, 'infile', 'status/STATUS.md'))
        else: raise SystemExit(f'{d}: quoted hash {h} is not explained')
os.makedirs(os.path.join(tree, 'checks'), exist_ok=True)
with open(os.path.join(tree, 'checks/QUOTED-HASHES.tsv'), 'w') as f:
    f.write('document\tsha256 quoted there\tkind\twhat it is the sha256 of (file: a file of the tree; member: a member of an archive; xzmember: the uncompressed content of an .xz member; stated: an output of a program, the value is stated in the named member and produced again by checks/small_checks.sh; infile: the sha256 of a file that is not in the tree, stated in the named file of the tree)\n')
    for r in rows: f.write('\t'.join(r) + '\n')
with open(os.path.join(tree, 'MANIFEST.sha256'), 'w') as f:
    for rel in sorted(manifest_files()): f.write(f'{sha(os.path.join(tree, rel))}  {rel}\n')
print('files in MANIFEST.sha256:', len(manifest_files()), ' quoted hashes:', len(rows), ' MANIFEST sha256:', sha(os.path.join(tree, 'MANIFEST.sha256')))
