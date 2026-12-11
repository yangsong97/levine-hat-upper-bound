import zipfile,os,sys,re,time
S='/home/factory-user/.factory/spaces/id-e7ad6d36/docs'
t0=time.time()
res=[]
def scan(f,name):
    mx=0;cnt=0;mxw=0
    for line in f:
        if line[:2]==b'W ':
            try: w=int(line[2:].split()[0])
            except: continue
            cnt+=1
            if w>mx: mx=w
    return cnt,mx
tot=0;gmx=0
for root,ds,fs in os.walk(S):
    for fn in fs:
        if not fn.endswith('.zip'): continue
        p=os.path.join(root,fn)
        try: z=zipfile.ZipFile(p)
        except Exception as e:
            print('BAD',p,e); continue
        zc=0;zm=0;files=0
        for info in z.infolist():
            if info.is_dir(): continue
            n=info.filename
            if n.endswith(('.cpp','.py','.md','.sh','.log','.bin','.sha256','.json','.png','.pdf','.h','.c')): continue
            try:
                with z.open(info) as f:
                    c,m=scan(f,n)
            except Exception as e:
                # nested zip or compressed
                continue
            if c:
                zc+=c; zm=max(zm,m); files+=1
        if zc:
            rel=os.path.relpath(p,S)
            res.append((rel,files,zc,zm))
            tot+=zc; gmx=max(gmx,zm)
for r in sorted(res): print('%-58s files %5d  W-lines %9d  max W %d'%r)
print('TOTAL W lines',tot,'max W',gmx,'zips with W lines',len(res),'time %.0fs'%(time.time()-t0))
