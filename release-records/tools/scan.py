#!/usr/bin/env python3
"""Scan files (recursing into zip, tar.xz, xz and gz containers, also nested ones, and the text of PDF files) for secrets and personal data.
Usage: scan.py ROOT [--json OUT] [--exclude PREFIX ...]
Prints, per pattern, the number of hits, the number of files with a hit and the most frequent distinct matches."""
import sys, os, re, io, zipfile, json, collections, multiprocessing

PATTERNS = {
 'email':        rb'[A-Za-z0-9][A-Za-z0-9._%+-]*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}',
 'github_token': rb'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})',
 'api_key':      rb'(?:sk-[A-Za-z0-9_-]{20,}|fk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{30,})',
 'private_key':  rb'-----BEGIN [A-Z ]*PRIVATE KEY-----',
 'bearer':       rb'(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{16,}',
 'secret_assign':rb'(?i)\b(?:api[_-]?key|secret|passwd|password|access[_-]?token|auth[_-]?token)\b\s*[=:]\s*["\']?[A-Za-z0-9._~+/=-]{8,}',
 'env_token':    rb'\b[A-Z][A-Z0-9_]*(?:TOKEN|SECRET|API_KEY|PASSWORD)\b',
 'uuid':         rb'\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b',
 'user_id':      rb'\b(?:user|org|sess|session|computer|machine|env)_[0-9A-Za-z]{16,}\b',
 'url':          rb'https?://[^\s"\'<>)\]}\\`]+',
 'ipv4':         rb'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])',
 'home_path':    rb'/(?:home|Users)/[A-Za-z0-9._-]+',
 'hostname_kw':  rb'(?i)\b(?:hostname|nodename|uname -n|machine[_ -]?id|computer[_ -]?id|session[_ -]?id|sandbox[_ -]?id)\b[^\n]{0,80}',
 'internal_host':rb'(?i)\b[a-z0-9-]+\.(?:internal|local|lan|corp|svc|cluster)\b|\bip-\d+-\d+-\d+-\d+\b',
 'owner_name':   rb'(?i)yang\s*song|yangsong\w*',
 'factory':      rb'(?i)\bfactory\.ai\b|\bdroid space\b|\.factory/',
 'mission_host': rb'mission(?:-agent)?-[0-9a-f]{6,}',
 'placeholder':  rb'\b(?:machine|id)-[0-9a-f]{8}\b',
 'transcript':   rb'(?i)\.jsonl\b',
}
RX = {k: re.compile(v) for k, v in PATTERNS.items()}

def scan_bytes(name, data, out):
    if name.endswith('.tar.xz') and data[:6] == b'\xfd7zXZ\x00':
        import tarfile, lzma
        tf = tarfile.open(fileobj=io.BytesIO(lzma.decompress(data)))
        for ti in tf.getmembers():
            if ti.isfile(): scan_bytes(name + '::' + ti.name, tf.extractfile(ti).read(), out)
            for x in (ti.uname, ti.gname):
                if x and x not in ('root', 'factory-user'): out.append(('home_path', name + '::[tar owner]', x))
        return
    if name.endswith('.xz') and data[:6] == b'\xfd7zXZ\x00':
        import lzma
        scan_bytes(name[:-3] + ' (xz content)', lzma.decompress(data), out); return
    if name.endswith('.gz') and data[:2] == b'\x1f\x8b':
        import gzip
        scan_bytes(name[:-3] + ' (gz content)', gzip.decompress(data), out); return
    if name.endswith('.pdf') and data[:4] == b'%PDF':
        import subprocess, tempfile
        with tempfile.NamedTemporaryFile(suffix='.pdf') as t:
            t.write(data); t.flush()
            r = subprocess.run(['pdftotext', '-layout', t.name, '-'], capture_output=True)
            if r.returncode == 0: scan_bytes(name + ' (pdf text)', r.stdout, out)
    if data[:4] == b'PK\x03\x04':
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
            for m in z.infolist():
                if m.is_dir(): continue
                scan_bytes(name + '::' + m.filename, z.read(m), out)
                for k in ('email','uuid','owner_name','home_path'):
                    for x in RX[k].findall(m.filename.encode()):
                        out.append((k, name + '::[member name]', x.decode('latin1')))
            if z.comment:
                scan_bytes(name + '::[zip comment]', z.comment, out)
            return
        except zipfile.BadZipFile:
            pass
    for k, rx in RX.items():
        for x in rx.findall(data):
            out.append((k, name, x.decode('latin1')[:160]))

def one(arg):
    root, rel = arg
    out = []
    with open(os.path.join(root, rel), 'rb') as f:
        scan_bytes(rel, f.read(), out)
    for k in ('email','uuid','owner_name','home_path'):
        for x in RX[k].findall(rel.encode()):
            out.append((k, rel + ' [path]', x.decode('latin1')))
    c = collections.Counter((k, n, x) for k, n, x in out)
    return [(k, n, x, v) for (k, n, x), v in c.items()]

def main():
    a = sys.argv[1:]
    root = a[0]; js = None; excl = []
    i = 1
    while i < len(a):
        if a[i] == '--json': js = a[i+1]; i += 2
        elif a[i] == '--exclude': excl.append(a[i+1]); i += 2
        else: i += 1
    files = []
    for d, ds, fs in os.walk(root):
        ds[:] = [x for x in ds if x != '.git']
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), root)
            if any(rel.startswith(e) for e in excl): continue
            files.append((root, rel))
    files.sort()
    with multiprocessing.Pool() as p:
        res = p.map(one, files, chunksize=4)
    hits = collections.Counter(); fileset = collections.defaultdict(set); vals = collections.defaultdict(collections.Counter)
    recs = []
    for r in res:
        for k, n, x, v in r:
            hits[k] += v; fileset[k].add(n.split('::')[0].replace(' [path]','')); vals[k][x] += v
            recs.append((k, n, x, v))
    print('files scanned (top level):', len(files))
    for k in PATTERNS:
        print(f'## {k}: hits {hits[k]}, top-level files {len(fileset[k])}, distinct {len(vals[k])}')
        for x, v in vals[k].most_common(int(os.environ.get('TOP', '15'))):
            print(f'   {v:8d}  {x}')
    if js:
        json.dump(recs, open(js, 'w'))

if __name__ == '__main__':
    main()
