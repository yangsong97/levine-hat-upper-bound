import re,hashlib,sys
S=__import__('os').environ['HATS_FOLDER']
t=open('/tmp/errata_src.md').read()
def sha(m):
    return hashlib.sha256(open(S+m.group(1),'rb').read()).hexdigest()
t=re.sub(r'\{sha:([^}]*)\}',sha,t)
t=t.replace('{TIME}',sys.argv[1])
import datetime
t=t.replace('{DATE}',datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'))
open('/home/factory-user/work/hats/paper/source-errata.md','w').write(t)
print(len(t.encode()),'bytes')
