// treechk3.cpp -- Verifier 2.  Stream version of my exact tree checker treechk2.cpp: one pass over the certificate, which may come from
// standard input (a pipe from a generator or a decompressor) or from one or more files; nothing but the table of block strings is kept.
//   usage: treechk3 ROOTBLK P Q [FILE ...]          (no FILE: standard input; several files are pooled into one table)
// Same statement and same rules as treechk2 (written from reductions/d6-light.md Section 4a.2; no code of the generator or of the designs
// agent's checkers):  the node ROOTBLK (126 characters, '.' = free) is CLOSED at tau = P/Q, where a node is closed iff
//   (D) the stream has an entry with the same block string (blocks renamed in the order of their first label) that carries weights W, w(a,s,z) with
//       (C1) 0 <= w <= W, (C2) sum_{a free} w(a, s_a(x), z) <= W (P*_z - P_z(x))/2 for all z, x, and 3360 + 80 N / (3 2^k W) <= P/Q with
//       N = 2 W sum_z P*_z + |F| 2^k W - sum_a L_a recomputed here (L_a = minimum over the k^2+k+1 pair-free placements); a node with a
//       direction of which exactly one label is placed is never accepted by (D);  or
//   (F) the stream has an entry with the same block string and a line "BRANCH id a", a is a free direction of the node (both labels unplaced),
//       and every one of the k^2+k+1 pair-free placements of (a,0), (a,1) (generated here) is closed.
// Difference to treechk2: every entry with weights is verified when it is read (in parallel, in batches), whether or not the walk from the root
// reaches it; kept per block string: "closed by (D)" with N, W, k, and up to three BRANCH directions.  Identifiers are not checked for
// duplicates (they play no role in the rules).  All arithmetic in 64-bit integers; fractions compared in __int128.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
static const int M=64, NL=126;
static vector<signed char> canon(const vector<signed char>& b, int* kout){
  vector<signed char> r(NL); int mp[130]; for(int i=0;i<130;i++) mp[i]=-1; int k=0;
  for(int i=0;i<NL;i++){ if(b[i]<0) r[i]=-1; else { if(mp[(int)b[i]]<0) mp[(int)b[i]]=k++; r[i]=mp[(int)b[i]]; } }
  *kout=k; return r; }
static string key(const vector<signed char>& c){ string s(NL,'.'); for(int i=0;i<NL;i++) s[i]= c[i]<0?'.':char('A'+c[i]); return s; }
static bool fromStr(const string& s, vector<signed char>& b){ if((int)s.size()!=NL) return false;
  b.assign(NL,-1); map<char,int> ids; for(int i=0;i<NL;i++){ if(s[i]=='.') continue; auto it=ids.find(s[i]); if(it==ids.end()) it=ids.emplace(s[i],(int)ids.size()).first; b[i]=it->second; }
  return true; }
static inline int par(int v){ return __builtin_parity(v); }
struct Cert { bool present=false, bad=false; ll W=0, statedN=-1, statedSumP=-1; vector<array<int,4>> w; };
struct CertRes { bool valid; ll N, sumP; };
static CertRes checkCert(const vector<signed char>& cb, int k, const Cert& e){
  CertRes R; R.valid=false; R.N=0; R.sumP=0; if(k>16||e.W<1||e.W>2000000000LL||e.bad||!e.present) return R; int K=1<<k;
  int fidx[64]; vector<int> F; for(int a=1;a<M;a++){ bool f0=cb[2*(a-1)]<0, f1=cb[2*(a-1)+1]<0; if(f0!=f1) return R; if(f0){ fidx[a]=F.size(); F.push_back(a);} else fidx[a]=-1; }
  int nF=F.size();
  vector<array<int,M>> bf(k); for(auto& v: bf) v.fill(0);
  for(int a=1;a<M;a++) for(int b=0;b<2;b++){ int blk=cb[2*(a-1)+b]; if(blk<0) continue; for(int x=0;x<M;x++){ bool covers= ((par(a&x)+b)&1)==1; bf[blk][x]+= covers? 1 : -1; } }
  vector<ll> w((size_t)nF*2*K,0); vector<char> seen((size_t)nF*2*K,0);
  for(auto& t: e.w){ int a=t[0], s=t[1], z=t[2]; ll val=t[3];
    if(a<1||a>=M||fidx[a]<0) return R; if(z<0||z>=K) return R;
    size_t ix=((size_t)fidx[a]*2+s)*K+z; if(seen[ix]) return R; seen[ix]=1;
    if(val<0||val>e.W) return R; w[ix]=val; }                                             // (C1)
  vector<int> P((size_t)K*M,0); ll sumP=0;
  vector<array<char,M>> sgn(nF); for(int f=0;f<nF;f++) for(int x=0;x<M;x++) sgn[f][x]= par(F[f]&x)?1:0;
  for(int z=0;z<K;z++){ int* Pz=&P[(size_t)z*M];
    if(z){ int low=__builtin_ctz(z); int* Pp=&P[(size_t)(z&(z-1))*M]; for(int x=0;x<M;x++) Pz[x]=Pp[x]+bf[low][x]; }
    int Ps=Pz[0]; for(int x=1;x<M;x++) Ps=max(Ps,Pz[x]); sumP+=Ps;
    for(int x=0;x<M;x++){ int g2=Ps-Pz[x]; if(g2<0||(g2&1)) return R; ll tot=0;
      for(int f=0;f<nF;f++) tot+= w[((size_t)f*2+sgn[f][x])*K+z];
      if(tot> e.W*(ll)(g2/2)) return R; } }                                               // (C2)
  ll totmin=0;
  for(int f=0;f<nF;f++){ const ll* wp=&w[((size_t)f*2+0)*K]; const ll* wm=&w[((size_t)f*2+1)*K];
    ll tp=0,tm=0; for(int z=0;z<K;z++){ tp+=wp[z]; tm+=wm[z]; }
    ll best=tp+tm; vector<ll> Sp(k,0), Sm(k,0);
    for(int z=0;z<K;z++){ if(!wp[z]&&!wm[z]) continue; for(int i=0;i<k;i++) if((z>>i)&1){ Sp[i]+=wp[z]; Sm[i]+=wm[z]; } }
    for(int i=0;i<k;i++){ best=min(best,2*(Sp[i]+(tm-Sm[i]))); best=min(best,2*(Sm[i]+(tp-Sp[i]))); }
    vector<ll> A((size_t)k*k,0), B((size_t)k*k,0);     // A[i][j] = sum w+ over z with i in z, j not in z ; B[i][j] = sum w- over z with i not in z, j in z
    for(int z=0;z<K;z++){ ll a=wp[z], b=wm[z]; if(!a&&!b) continue; for(int i=0;i<k;i++) for(int j=0;j<k;j++){ int zi=(z>>i)&1, zj=(z>>j)&1; if(zi&&!zj) A[i*k+j]+=a; else if(!zi&&zj) B[i*k+j]+=b; } }
    for(int i=0;i<k;i++) for(int j=0;j<k;j++){ if(i==j) continue; best=min(best,4*(A[i*k+j]+B[i*k+j])); }
    totmin+=best; }
  R.sumP=sumP; R.N= 2*e.W*sumP + (ll)nF*K*e.W - totmin; R.valid=true; return R; }
static ll TP, TQ;
// ---- one entry of the stream
struct Res { string ks; int k=0; int branch=0; int leaf=0; /* 0 no weights, 1 closed by (D), 2 invalid, 3 valid but above tau */ ll N=0, W=0; bool sN=false, sS=false; string err; };
static bool parseLL(const char*& p, const char* end, ll& v){ while(p<end&&*p==' ') p++; if(p>=end||!isdigit((unsigned char)*p)) return false; v=0; int nd=0; while(p<end&&isdigit((unsigned char)*p)){ v=v*10+(*p-'0'); p++; if(++nd>18) return false; } return true; }
static Res process(const string& text){ Res R; string id; bool haveBlk=false; Cert c; vector<signed char> cb; size_t pos=0, n=text.size();
  while(pos<n){ size_t e=text.find('\n',pos); if(e==string::npos) e=n; const char* p=text.data()+pos; const char* end=text.data()+e; pos=e+1;
    if(p==end) continue;
    for(const char* q=p;q<end;q++) if(*q=='\r'){ R.err="carriage return"; return R; }
    size_t len=end-p;
    if(len>2 && p[0]=='w' && p[1]==' '){ p+=2; ll a; if(!parseLL(p,end,a)){ c.bad=true; continue; } while(p<end&&*p==' ') p++; if(p>=end){ c.bad=true; continue; }
      int s= *p=='+'?0:(*p=='-'?1:-1); if(s<0){ c.bad=true; continue; } p++; if(p<end && *p!=' '){ c.bad=true; continue; }
      while(true){ while(p<end&&*p==' ') p++; if(p>=end) break; ll z, v; if(!parseLL(p,end,z)||p>=end||*p!=':'){ c.bad=true; break; } p++; if(p>=end||!isdigit((unsigned char)*p)||!parseLL(p,end,v)){ c.bad=true; break; }
        if(p<end && *p!=' '){ c.bad=true; break; } if(v>2000000000LL||z>70000||a>1000){ c.bad=true; break; } c.w.push_back({(int)a,s,(int)z,(int)v}); }
      continue; }
    string line(p,end); istringstream ss(line); string t; ss>>t;
    if(t=="NODE"){ if(!id.empty()){ R.err="two NODE lines in one entry"; return R; } ss>>id; if(id.empty()){ R.err="NODE without identifier"; return R; } }
    else if(t=="blk"){ if(id.empty()||haveBlk){ R.err="blk line out of place"; return R; } string s; ss>>s; vector<signed char> b; if(!fromStr(s,b)){ R.err="bad blk"; return R; } cb=canon(b,&R.k); R.ks=key(cb); haveBlk=true; }
    else if(t=="BRANCH"){ string bid; int a; if(!(ss>>bid>>a)||bid!=id||R.branch||!haveBlk){ R.err="BRANCH line out of place"; return R; } if(a<1||a>=M){ R.err="BRANCH direction out of range"; return R; } R.branch=a; }
    else if(t=="W"){ if(!(ss>>c.W)) c.bad=true; c.present=true; }
    else if(t=="sumPstar"){ ss>>c.statedSumP; } else if(t=="N"){ ss>>c.statedN; }
    else { R.err="unknown line type '"+t+"'"; return R; } }
  if(!haveBlk){ R.err="entry without blk"; return R; }
  if(R.branch) return R;                         // an entry with BRANCH is used for rule (F) only
  if(!c.present) return R;
  CertRes r=checkCert(cb,R.k,c); if(!r.valid){ R.leaf=2; return R; }
  int K=1<<R.k; LL den=(LL)3*K*c.W, num=(LL)3360*den+(LL)80*r.N;
  if(num*(LL)TQ <= (LL)TP*den){ R.leaf=1; R.N=r.N; R.W=c.W; R.sN= c.statedN!=r.N; R.sS= c.statedSumP!=r.sumP; } else R.leaf=3;
  return R; }
struct Info { unsigned char leaf=0, k=0, nbr=0, st=0, sN=0, sS=0; unsigned char br[3]={0,0,0}; ll N=0, W=0; };
static unordered_map<string,Info> table;
static ll nEntries=0, nBranchE=0, nWE=0, nInvalid=0, nAbove=0, nDupLeaf=0, nBrDropped=0; static string firstKey;
static void flush(vector<string>& batch){ size_t n=batch.size(); if(!n) return; vector<Res> res(n);
  #pragma omp parallel for schedule(dynamic,8)
  for(size_t i=0;i<n;i++) res[i]=process(batch[i]);
  for(size_t i=0;i<n;i++){ Res& r=res[i]; if(!r.err.empty()){ fprintf(stderr,"format error in entry %lld: %s\n", nEntries+(ll)i+1, r.err.c_str()); exit(2); }
    if(firstKey.empty()) firstKey=r.ks;
    Info& I=table[r.ks];
    if(r.branch){ nBranchE++; bool have=false; for(int j=0;j<I.nbr;j++) if(I.br[j]==r.branch) have=true; if(!have){ if(I.nbr<3) I.br[I.nbr++]=(unsigned char)r.branch; else nBrDropped++; } }
    else if(r.leaf){ nWE++; if(r.leaf==2) nInvalid++; else if(r.leaf==3) nAbove++; else { if(I.leaf) nDupLeaf++; else { I.leaf=1; I.k=(unsigned char)r.k; I.N=r.N; I.W=r.W; I.sN=r.sN; I.sS=r.sS; } } } }
  nEntries+=n; batch.clear(); }
static ll nLeaf=0, nInner=0, nFail=0, nMissing=0, nStatedN=0, nStatedS=0, nReached=0; static int maxDepth=0, maxKLeaf=0;
static LL bestNum=0, bestDen=1; static map<int,ll> leafByK, innerByK, leafByDepth, innerByDepth;
static int closeNode(const vector<signed char>& c, int k, int depth){
  string ks=key(c); auto it=table.find(ks);
  if(it==table.end()){ nMissing++; nFail++; if(nMissing<=5) fprintf(stderr,"MISSING node at depth %d: %s\n",depth,ks.c_str()); Info I; I.st=3; table.emplace(ks,I); return 3; }
  Info& I=it->second; if(I.st) return I.st;
  nReached++;
  if(I.leaf){ if(I.k!=k){ fprintf(stderr,"internal: number of blocks\n"); exit(3); }
    I.st=1; nLeaf++; leafByK[k]++; leafByDepth[depth]++; maxKLeaf=max(maxKLeaf,k); maxDepth=max(maxDepth,depth); if(I.sN) nStatedN++; if(I.sS) nStatedS++;
    int K=1<<k; LL den=(LL)3*K*I.W, num=(LL)3360*den+(LL)80*I.N; if(num*bestDen > bestNum*den){ bestNum=num; bestDen=den; }
    return 1; }
  int nbr=I.nbr; unsigned char br[3]={I.br[0],I.br[1],I.br[2]};          // the reference I may be invalidated by insertions below
  for(int bi=0;bi<nbr;bi++){ int a=br[bi]; if(a<1||a>=M||c[2*(a-1)]>=0||c[2*(a-1)+1]>=0) continue;
    bool all=true; int nch=0;
    for(int i=0;i<=k;i++) for(int j=0;j<=k;j++){ if(i<k && j<k && i==j) continue;
      vector<signed char> ch=c; ch[2*(a-1)]= i<k? i : k; ch[2*(a-1)+1]= j<k? j : (i<k? k : k+1);
      int kk; vector<signed char> cc=canon(ch,&kk); nch++;
      int st=closeNode(cc,kk,depth+1); if(st!=1 && st!=2) all=false; }
    if(nch!=k*k+k+1){ fprintf(stderr,"child count\n"); exit(3); }
    if(all){ table[ks].st=2; nInner++; innerByK[k]++; innerByDepth[depth]++; return 2; } }
  table[ks].st=3; nFail++; return 3; }
static void pr128(LL v){ if(v==0){printf("0");return;} string s; while(v>0){ s.push_back('0'+(int)(v%10)); v/=10;} reverse(s.begin(),s.end()); printf("%s",s.c_str()); }
static LL g128(LL a, LL b){ while(b){ LL t=a%b; a=b; b=t;} return a; }
static ll nLines=0, nBytes=0;
static void readStream(FILE* fp){ vector<string> batch; string cur; char* buf=nullptr; size_t cap=0; ssize_t len;
  while((len=getline(&buf,&cap,fp))>=0){ nLines++; nBytes+=len; if(len>=5 && memcmp(buf,"NODE ",5)==0){ if(!cur.empty()){ batch.push_back(std::move(cur)); cur.clear(); if(batch.size()>=4096) flush(batch); } }
    else if(cur.empty()){ bool blank=true; for(ssize_t i=0;i<len;i++) if(buf[i]!='\n'&&buf[i]!=' ') blank=false; if(blank) continue; fprintf(stderr,"line %lld before the first NODE line\n",nLines); exit(2); }
    cur.append(buf,len); }
  if(!cur.empty()) batch.push_back(std::move(cur)); flush(batch); free(buf); }
int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage: treechk3 ROOTBLK P Q [FILE ...]   (no FILE: standard input)\n"); return 2; }
  TP=atoll(argv[2]); TQ=atoll(argv[3]); if(TP<=0||TQ<=0) return 2;
  vector<signed char> rb; if(!fromStr(argv[1],rb)){ fprintf(stderr,"bad root string\n"); return 2; } int rk; vector<signed char> rc=canon(rb,&rk);
  if(argc==4) readStream(stdin); else for(int i=4;i<argc;i++){ FILE* fp=fopen(argv[i],"rb"); if(!fp){ fprintf(stderr,"cannot open %s\n",argv[i]); return 2; } readStream(fp); fclose(fp); }
  printf("stream: %lld bytes, %lld lines, %lld NODE entries, %zu distinct block strings, entries with BRANCH %lld, with W %lld (invalid %lld, valid but above tau %lld, further valid entries for a block string already closed %lld), BRANCH directions dropped (more than three per block string) %lld\n",
    nBytes, nLines, nEntries, table.size(), nBranchE, nWE, nInvalid, nAbove, nDupLeaf, nBrDropped);
  size_t distinct=table.size();
  printf("root given on the command line: %d blocks; equal to the first NODE of the stream: %s\n", rk, key(rc)==firstKey?"yes":"no");
  int st=closeNode(rc,rk,0);
  printf("tau = %lld/%lld\nroot closed: %s\n",TP,TQ,(st==1||st==2)?"YES":"NO");
  printf("inner nodes %lld, leaves %lld (distinct block strings reached), failed nodes %lld, children not found in the stream %lld\n", nInner,nLeaf,nFail,nMissing);
  printf("depth of the deepest leaf %d, largest number of blocks at a leaf %d\n", maxDepth, maxKLeaf);
  printf("leaves by depth:"); for(auto& p: leafByDepth) printf(" %d:%lld",p.first,p.second); printf("\ninner nodes by depth:"); for(auto& p: innerByDepth) printf(" %d:%lld",p.first,p.second);
  printf("\nleaves by number of blocks:"); for(auto& p: leafByK) printf(" %d:%lld",p.first,p.second); printf("\ninner nodes by number of blocks:"); for(auto& p: innerByK) printf(" %d:%lld",p.first,p.second); printf("\n");
  if(nLeaf){ LL g=g128(bestNum,bestDen); printf("largest leaf bound = "); pr128(bestNum/g); printf("/"); pr128(bestDen/g); printf(" ~ %.6f\n", (double)(bestNum/g)/(double)(bestDen/g)); }
  printf("leaves whose stated N differs from mine: %lld; whose stated sumPstar differs: %lld\n", nStatedN, nStatedS);
  printf("block strings of the stream used: %lld of %zu\n", nReached, distinct);
  return (st==1||st==2)?0:1; }
