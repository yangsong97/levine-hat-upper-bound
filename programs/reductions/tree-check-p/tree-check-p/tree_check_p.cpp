// tree_check_p.cpp : tree_check_fast.cpp with one more leaf rule, rule (P) (reductions/rule-P-record.md, version 1); everything else is unchanged.
//   (P) a node whose entry carries a line "RULEP <id> <p> <u> <v> <h> <nL> <nF>" is a leaf closed by rule (P), level 6 only: plane
//       pi = {p, p^u, p^v, p^u^v}; class of a label (a,b) with (a.u, a.v) != (0,0): c = 2((a.u) + 2(a.v) - 1) + (a.p + b mod 2); <h> = six block
//       names, the home block of the classes 0..5: exactly three names, each twice, h0 != h1, h2 != h3, h4 != h5 (a top).  Every class label is
//       free (counted in nF), in its home block, or elsewhere (counted in nL, with k = -8 kappa of step (g) of Theorem P: 1 if its block is none of
//       the three home blocks, otherwise -sum_z (z_j - z_m) s(x*_z) in {2, 4}); the counts must be those of the record; nL + nF <= 8;
//       K = sum of the k.  Verdict for TAU: B (bounded) if (14175 - 20 K)/3 <= TAU; otherwise E (exempt) if nL = 0 and (nF = 0 or 14155/3 <= TAU);
//       otherwise the leaf is not closed.  An entry has at most one of BRANCH, RULER, RULEP, SYM; the weights of a RULEP entry are not used.
//   STATEMENT if the output is OK: with n_E = 0 exempt leaves, 13440 H_6(P) <= TAU for every pair-free completion P of the root (the statement of
//       tree_check_fast); with n_E > 0, every pair-free completion P of the root with 13440 H_6(P) > TAU is 2-blind with a top (Proposition P-leaf
//       and Section 4 of rule-P-record.md).  The second output line says which.
//   build: g++ -O2 -std=c++17 -fopenmp -o tree_check_p tree_check_p.cpp        usage: ./tree_check_p FILE|- TAU_NUM[/TAU_DEN] [ROOT_BLOCK_STRING|-] [sym]
// tree_check_fast.cpp : the exact check of tree_check_stream.py / tree_check.py / pb_check.py, written again in C++ (integers only), for large files.
//   build: g++ -O2 -std=c++17 -fopenmp -o tree_check_fast tree_check_fast.cpp        usage: ./tree_check_fast FILE TAU_NUM[/TAU_DEN] [ROOT_BLOCK_STRING]
//   STREAM MODE: FILE = "-" reads the tree from standard input in ONE pass and stores nothing, for trees that are too large to keep:
//       generator ... | ./tree_check_fast - 4725 ROOT_BLOCK_STRING
//     The stream must be a depth-first listing: the entry of a node, then (if it is branched) its BRANCH line, then the complete subtrees of its
//     children one after the other, in any order of the children.  The checker keeps the stack of the open inner nodes with the children that are
//     still due (generated here); an entry whose block string is not a due child of the innermost open node, a missing child at the end of a
//     subtree or of the stream, or an invalid leaf certificate fails the check.  Rules (F) and (D) are the ones below, with the same code for (D).
//     One exception to the order: the root may be listed twice at the beginning (first as an entry without BRANCH line, then again with it), as
//     pbb writes it; the first of the two entries is then ignored.
// File format: entries "NODE <id> ...", "blk <string>" (one character per label (a,b), index 2(a-1)+b: block 0-9a-z, or '.' = unplaced),
//   "blocks <k> ... free <a> <a> ...", "W <W>", "w <a> <+|-> <z>:<value> ...", "sumPstar <S>", "N <N>"; a line "BRANCH <id> <a>" says that node <id> is
//   branched on the free direction a.  Other lines are ignored.
// Rules (reductions/d6-light.md, Section 4a; d6-shallow-addenda.md, Section 4.11, point (a)(iii)):
//   the tree is walked from the root = the block string of the first NODE entry (if ROOT_BLOCK_STRING is given, it must be equal to it);
//   (F) a node for which the file has a BRANCH line: the direction must be free; the k^2+k+1 pair-free children ((a,1) in block i, (a,0) in block j,
//       i, j old blocks or new, i != j if both old, two different new blocks if both new) are generated HERE, each with its blocks renumbered in order
//       of first appearance, and each must occur in the file and be closed;
//   (D) a node without BRANCH line is a leaf: one of its entries must be a valid certificate: no half-placed direction; block names 0..k-1; W >= 1;
//       weights only for free directions and for patterns z < 2^k; (C1) 0 <= w <= W; (C2) for all z and all points x:
//       sum over the free a of w_a^{sign of chi_a(x)}(z) <= W g_z(x), g_z(x) = (P*_z - P_z(x))/2; N = 2 W sum_z P*_z + |F| 2^k W - sum_a min_o L_a(o)
//       over ALL k(k-1)+2k+1 placements o, recomputed here and equal to the N of the file (sumPstar likewise, and "blocks", "free" if present);
//       and 3360 + 13440 N / (4 n 2^k W) <= TAU, compared in integers.
//   (R) a node whose entry carries a line "RULER <id> <p> <u> <v> <n> <a_1> ... <a_n>" is a leaf closed by Theorem R (reductions/d6-shallow-addenda.md,
//       Section 4.2; record format: reductions/rule-R-record.md), level 6 only: plane pi = {p, p^u, p^v, p^u^v}, D = {a_1 < ... < a_n}; every a in D
//       is a class direction of pi ((a.u, a.v) != (0,0)) with both labels placed; the labels of D lie in exactly three blocks; for the six keep
//       patterns z != 000, 111 of these blocks, P_z(x) = sum over the kept labels (a,b) of D of (-1)^(b+1) chi_a(x), M_z = max over pi:
//       (R2) P_z(x) <= M_z - 16 for the 60 points outside pi; bound (10335 + 20 sum_z M_z + 80 (48 - n)) / 3 <= TAU.  The weights of such an entry
//       are not used, and the node may have half-placed directions (Theorem R is applied to the sub-node formed by the labels of D).
//   (S) a node whose entry carries a line "SYM <id> <L1> <L2> <L4> <L8> <L16> <L32> <u> <s>" (Verifier 2's record) is closed by symmetry, level 6
//       only: g(a,b) = (L a, b + u.a + s) with L the linear map on directions given by the images of 1, 2, 4, 8, 16, 32 (it must be a bijection),
//       u in 0..63, s in 0..1; the image node places g(a,b) in the block of (a,b), blocks renumbered in order of first appearance; the image node
//       must be closed.  FILE mode: the image is looked up among the entries and checked like a child ((F), (D), (R) or (S)); a chain of SYM
//       nodes that returns to itself fails.  STREAM mode: needs the fourth argument "sym"; the checker then keeps the block strings of all nodes
//       closed so far, and the image must be among them, i.e. it must be closed EARLIER in the stream (so no cycle can occur).
//       Sound because H_6 is invariant under G_6 and P completes nu iff g(P) completes g(nu).
// Output: one line in the format of tree_check_stream.py; exit code 0 iff OK.  If OK, 13440 H_d(P) <= TAU for every pair-free completion P of the root.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <omp.h>
typedef long long ll; typedef __int128 i128;
static const char *DIG = "0123456789abcdefghijklmnopqrstuvwxyz";
static inline int dig(char c){ if(c>='0'&&c<='9') return c-'0'; if(c>='a'&&c<='z') return c-'a'+10; return -1; }
static inline int par(int v){ return __builtin_parity((unsigned)v); }
static std::string canon(const std::string&s){ int ren[36]; for(int i=0;i<36;i++) ren[i]=-1; int nx=0; std::string o=s; for(size_t i=0;i<s.size();i++){ if(s[i]=='.') continue; int d=dig(s[i]); if(ren[d]<0) ren[d]=nx++; o[i]=DIG[ren[d]]; } return o; }
static int nblocks(const std::string&s){ bool seen[36]={0}; int k=0; for(char c:s){ if(c=='.') continue; int d=dig(c); if(!seen[d]){ seen[d]=true; k++; } } return k; }
struct Leaf { bool ok; ll num, den; int k; bool byR; int pv=0, pK=0, pF=0; };   // pv: 0 = not a (P) leaf, 1 = verdict B, 2 = verdict E (exempt)
static ll TP=4725, TQ=1;                                                          // the threshold, for the verdict of rule (P)
// rule (S): the image of the node blk under the map of the record [q,le) = "<id> <L1> <L2> <L4> <L8> <L16> <L32> <u> <s>"; false if the record is malformed
static bool symImage(const std::string&blk,const char*q,const char*le,ll entryId,std::string&img){
  if(blk.size()!=126) return false;
  std::vector<ll> t; while(q<le){ while(q<le&&(*q==' '||*q=='\r'||*q=='\n')) q++; if(q>=le) break; char*end; ll v=strtoll(q,&end,10); if(end==q) return false; t.push_back(v); q=end; }
  if(t.size()!=9||t[0]!=entryId) return false; for(int i=1;i<=6;i++) if(t[i]<1||t[i]>63) return false; if(t[7]<0||t[7]>63||t[8]<0||t[8]>1) return false;
  int L[64]; bool hit[64]={0}; L[0]=0; for(int a=1;a<64;a++){ int v=0; for(int i=0;i<6;i++) if(a>>i&1) v^=(int)t[1+i]; if(v==0||hit[v]) return false; hit[v]=true; L[a]=v; }
  int u=(int)t[7], sh=(int)t[8]; img.assign(126,'.');
  for(int a=1;a<64;a++) for(int b=0;b<2;b++){ char c=blk[2*(a-1)+b]; int b2=b^par(u&a)^sh; img[2*(L[a]-1)+b2]=c; }
  img=canon(img); return true;
}
// rule (P): the record [q,le) = "<id> <p> <u> <v> <h> <nL> <nF>" at the node blk; verdict B: bound (14175 - 20 K)/3 as num/den; verdict E: no bound (0/1)
static Leaf analyseP(const std::string&blk,const char*q,const char*le,ll entryId){
  Leaf R{false,0,1,0,false}; if(blk.size()!=126) return R;
  std::vector<std::string> tk; while(q<le){ while(q<le&&(*q==' '||*q=='\r')) q++; if(q>=le) break; const char*r=q; while(r<le&&*r!=' '&&*r!='\r') r++; tk.emplace_back(q,r); q=r; }
  if(tk.size()!=7) return R;
  auto num=[](const std::string&s,ll&v)->bool{ if(s.empty()||s.size()>9) return false; for(char c:s) if(c<'0'||c>'9') return false; v=atoll(s.c_str()); return true; };
  ll id,p,u,v,nL,nF; if(!num(tk[0],id)||!num(tk[1],p)||!num(tk[2],u)||!num(tk[3],v)||!num(tk[5],nL)||!num(tk[6],nF)) return R;
  if(id!=entryId||p>63||u<1||u>63||v<1||v>63||u==v) return R;
  const std::string&h=tk[4]; if(h.size()!=6) return R; for(char c:h) if(dig(c)<0) return R;
  // the top: three names, each twice, the two classes of a type in different blocks
  char X[3]; int nx=0, t[6];
  for(int c=0;c<6;c++){ int j=-1; for(int i=0;i<nx;i++) if(X[i]==h[c]) j=i; if(j<0){ if(nx==3) return R; X[nx]=h[c]; j=nx++; } t[c]=j; }
  if(nx!=3) return R; { int cnt[3]={0,0,0}; for(int c=0;c<6;c++) cnt[t[c]]++; if(cnt[0]!=2||cnt[1]!=2||cnt[2]!=2) return R; }
  if(h[0]==h[1]||h[2]==h[3]||h[4]==h[5]) return R;
  // q_c at the four points of the plane (point i = p ^ (i&1) u ^ (i>>1) v): +1 iff the class c = 2 ty + g covers it, i.e. (au i0) + (av i1) + g = 1
  int qc[6][4]; for(int c=0;c<6;c++){ int ty=c/2, g=c&1, au=(ty+1)&1, av=(ty+1)>>1; for(int i=0;i<4;i++) qc[c][i]=(((au&i)^(av&(i>>1))^g)==1)?1:-1; }
  // the six patterns z of the three home blocks: Q_z on the plane must be 2, 0, 0, -2; xs[z] = the point with Q_z = 2
  int xs[7]; for(int z=1;z<=6;z++){ int Q[4]={0,0,0,0}; for(int c=0;c<6;c++) if(z>>t[c]&1) for(int i=0;i<4;i++) Q[i]+=qc[c][i];
    int n2=0,n0=0,nm=0,at=-1; for(int i=0;i<4;i++){ if(Q[i]==2){ n2++; at=i; } else if(Q[i]==0) n0++; else if(Q[i]==-2) nm++; } if(n2!=1||n0!=2||nm!=1) return R; xs[z]=at; }
  // the 96 class labels
  ll cL=0,cF=0,K=0;
  for(int a=1;a<64;a++){ int au=par(a&(int)u), av=par(a&(int)v); if(!au&&!av) continue;
    for(int b=0;b<2;b++){ int c=2*(au+2*av-1)+(par(a&(int)p)^b); char y=blk[2*(a-1)+b];
      if(y=='.'){ cF++; continue; } if(dig(y)<0) return R; if(y==h[c]) continue;
      int j=-1; for(int i=0;i<3;i++) if(X[i]==y) j=i; int m=t[c], k;
      if(j<0){ int s=2; for(int z=1;z<=6;z++) s+=(1-2*(z>>m&1))*qc[c][xs[z]]; if(s>=0||(s&1)) return R; k=-s/2; }      // 16 kappa = s
      else   { int s=0; for(int z=1;z<=6;z++) s+=((z>>j&1)-(z>>m&1))*qc[c][xs[z]]; if(s>=0) return R; k=-s; }          //  8 kappa = s
      cL++; K+=k; } }
  if(cL!=nL||cF!=nF) return R; if(cL+cF>8) return R;
  ll num0=14175-20*K, den0=3;
  if((i128)num0*TQ<=(i128)3*TP){ if(num0%3==0){ num0/=3; den0=1; } R.ok=true; R.num=num0; R.den=den0; R.k=nblocks(blk); R.pv=1; R.pK=(int)K; R.pF=(int)cF; return R; }
  if(cL==0&&(cF==0||(i128)14155*TQ<=(i128)3*TP)){ R.ok=true; R.num=0; R.den=1; R.k=nblocks(blk); R.pv=2; R.pK=0; R.pF=(int)cF; return R; }
  return R;
}
// rule (R): the hypotheses of Theorem R for the record [q,le) = "<id> <p> <u> <v> <n> <a_1> ... <a_n>" at the node blk; bound as num/den
static Leaf analyseR(const std::string&blk,const char*q,const char*le,ll entryId){
  Leaf R{false,0,1,0,true}; if(blk.size()!=126) return R;
  std::vector<ll> t; while(q<le){ while(q<le&&(*q==' '||*q=='\r')) q++; if(q>=le) break; char*end; ll v=strtoll(q,&end,10); if(end==q) return R; t.push_back(v); q=end; }
  if(t.size()<5||t[0]!=entryId) return R; ll p=t[1],u=t[2],v=t[3],nD=t[4];
  if(p<0||p>63||u<1||u>63||v<1||v>63||u==v||nD<1||nD>48||(ll)t.size()!=5+nD) return R;
  int blkid[3], nb=0; static thread_local int Pz[6][64]; memset(Pz,0,sizeof Pz); ll prev=0;
  for(ll i=0;i<nD;i++){ ll a=t[5+i]; if(a<=prev||a>63) return R; prev=a; if(!(par((int)(a&u))||par((int)(a&v)))) return R;
    char c1=blk[2*(a-1)+1], c0=blk[2*(a-1)]; if(c1=='.'||c0=='.') return R; int d1=dig(c1), d0=dig(c0); if(d1<0||d0<0) return R;
    int i1=-1,i0=-1; for(int j=0;j<nb;j++) if(blkid[j]==d1) i1=j; if(i1<0){ if(nb==3) return R; blkid[nb]=d1; i1=nb++; }
    for(int j=0;j<nb;j++) if(blkid[j]==d0) i0=j; if(i0<0){ if(nb==3) return R; blkid[nb]=d0; i0=nb++; }
    for(int z=1;z<=6;z++){ int c=(z>>i1&1)-(z>>i0&1); if(!c) continue; for(int x=0;x<64;x++) Pz[z-1][x]+=par((int)a&x)?-c:c; } }
  if(nb!=3) return R;
  int P=(int)p, U=(int)u, V=(int)v, Wd=U^V; ll S=0;
  for(int z=0;z<6;z++){ int Mz=std::max(std::max(Pz[z][P],Pz[z][P^U]),std::max(Pz[z][P^V],Pz[z][P^Wd])); S+=Mz;
    for(int x=0;x<64;x++){ if(x==P||x==(P^U)||x==(P^V)||x==(P^Wd)) continue; if(Pz[z][x]>Mz-16) return R; } }
  ll num=10335+20*S+80*(48-nD), den=3; if(num%3==0){ num/=3; den=1; }
  R.ok=true; R.num=num; R.den=den; R.k=nblocks(blk); return R;
}
// exact analysis of one entry (text [p,e)); returns ok and the bound as num/den
static Leaf analyse(const char*p,const char*e,const std::string&want){
  Leaf R{false,0,1,0,false}; std::string blk; const char*rq=nullptr,*re=nullptr; const char*xq=nullptr,*xe=nullptr; ll entryId=-1; if(e-p>5&&!memcmp(p,"NODE ",5)) entryId=atoll(p+5); ll W=-1, Nfile=0, Sfile=0; bool hasN=false, hasS=false; int kfile=-1; std::vector<int> freefile; bool hasFree=false;
  struct WL { int a; int sg; const char*s; const char*t; }; std::vector<WL> wl;
  while(p<e){ const char*le=(const char*)memchr(p,'\n',e-p); if(!le) le=e;
    if(le-p>4&&!memcmp(p,"blk ",4)){ const char*q=p+4; const char*r=q; while(r<le&&*r!=' '&&*r!='\r') r++; blk.assign(q,r); }
    else if(le-p>7&&!memcmp(p,"blocks ",7)){ kfile=atoi(p+7); const char*q=p; while(q+5<le&&memcmp(q," free",5)) q++; if(q+5<=le&&!memcmp(q," free",5)){ hasFree=true; q+=5; while(q<le){ while(q<le&&*q==' ') q++; if(q>=le||*q<'0'||*q>'9') break; freefile.push_back(atoi(q)); while(q<le&&*q!=' ') q++; } } }
    else if(le-p>2&&p[0]=='W'&&p[1]==' '){ W=atoll(p+2); }
    else if(le-p>2&&p[0]=='w'&&p[1]==' '){ const char*q=p+2; int a=atoi(q); while(q<le&&*q!=' ') q++; while(q<le&&*q==' ') q++; int sg=(*q=='+')?1:(*q=='-')?-1:0; if(!sg) return R; q++; wl.push_back({a,sg,q,le}); }
    else if(le-p>9&&!memcmp(p,"sumPstar ",9)){ Sfile=atoll(p+9); hasS=true; }
    else if(le-p>2&&p[0]=='N'&&p[1]==' '){ Nfile=atoll(p+2); hasN=true; }
    else if(le-p>6&&!memcmp(p,"RULER ",6)){ rq=p+6; re=le; }
    else if(le-p>6&&!memcmp(p,"RULEP ",6)){ xq=p+6; xe=le; }
    p=le+1; }
  if(blk!=want) return R;
  if(xq&&rq) return R;                                         // not both
  if(xq) return analyseP(blk,xq,xe,entryId);                 // an entry with a RULEP line is checked by rule (P) only
  if(rq) return analyseR(blk,rq,re,entryId);                 // an entry with a RULER line is checked by rule (R) only
  int n=(int)blk.size(); int M=n/2+1; if(M<2||(M&(M-1))||2*(M-1)!=n) return R;
  std::vector<int> freeA; std::vector<char> isFree(M,0);
  for(int a=1;a<M;a++){ bool f0=blk[2*(a-1)]=='.', f1=blk[2*(a-1)+1]=='.'; if(f0!=f1) return R; if(f0){ freeA.push_back(a); isFree[a]=1; } }
  int k=0; { bool seen[36]={0}; int mx=-1; for(char c:blk){ if(c=='.') continue; int d=dig(c); if(d<0) return R; if(!seen[d]){ seen[d]=true; k++; } mx=std::max(mx,d); } if(mx!=k-1) return R; }
  if(k>20) return R; const ll K=1LL<<k; const int nf=(int)freeA.size();
  if(W<1) return R; if(kfile>=0&&kfile!=k) return R; if(hasFree&&freefile!=freeA) return R;
  // v_i(x)
  std::vector<int> v((size_t)k*M,0);
  for(int a=1;a<M;a++){ if(isFree[a]) continue; int b1=dig(blk[2*(a-1)+1]), b0=dig(blk[2*(a-1)]); for(int x=0;x<M;x++){ int ch=par(a&x)?-1:1; v[(size_t)b1*M+x]+=ch; v[(size_t)b0*M+x]-=ch; } }
  // weights
  std::vector<int> idx(M,-1); for(int j=0;j<nf;j++) idx[freeA[j]]=j;
  std::vector<ll> wp((size_t)nf*K,0), wm((size_t)nf*K,0);
  for(auto&w:wl){ if(w.a<1||w.a>=M||idx[w.a]<0) return R; std::vector<ll>&tgt=(w.sg>0)?wp:wm; const char*q=w.s;
    while(q<w.t){ while(q<w.t&&(*q==' '||*q=='\r')) q++; if(q>=w.t) break; char*end; ll z=strtoll(q,&end,10); if(end==q||*end!=':') return R; q=end+1; ll val=strtoll(q,&end,10); if(end==q) return R; q=end;
      if(z<0||z>=K) return R; if(val<0||val>W) return R; tgt[(size_t)idx[w.a]*K+z]=val; } }
  // (C1) holds by the test above (every stored weight is in [0,W]; the others are 0).  (C2), sum of P*:
  ll sumP=0; std::vector<int> Pz(M); std::vector<ll> lhs(M);
  for(ll z=0;z<K;z++){ for(int x=0;x<M;x++) Pz[x]=0; for(int i=0;i<k;i++) if(z>>i&1) for(int x=0;x<M;x++) Pz[x]+=v[(size_t)i*M+x];
    int ps=Pz[0]; for(int x=1;x<M;x++) ps=std::max(ps,Pz[x]); sumP+=ps;
    for(int x=0;x<M;x++) lhs[x]=0;
    for(int j=0;j<nf;j++){ ll a=wp[(size_t)j*K+z], b=wm[(size_t)j*K+z]; if(!a&&!b) continue; int dir=freeA[j]; for(int x=0;x<M;x++) lhs[x]+=par(dir&x)?b:a; }
    for(int x=0;x<M;x++){ int gap=ps-Pz[x]; if(gap&1) return R; if(lhs[x]>W*(ll)(gap/2)) return R; } }
  // L_a
  ll Lsum=0; std::vector<ll> S1p(k),S0p(k),S1m(k),S0m(k),A((size_t)k*k),Bm((size_t)k*k);
  for(int j=0;j<nf;j++){ std::fill(S1p.begin(),S1p.end(),0); std::fill(S0p.begin(),S0p.end(),0); std::fill(S1m.begin(),S1m.end(),0); std::fill(S0m.begin(),S0m.end(),0); std::fill(A.begin(),A.end(),0); std::fill(Bm.begin(),Bm.end(),0); ll tot=0;
    for(ll z=0;z<K;z++){ ll a=wp[(size_t)j*K+z], b=wm[(size_t)j*K+z]; if(!a&&!b) continue; tot+=a+b;
      for(int i=0;i<k;i++){ if(z>>i&1){ S1p[i]+=a; S1m[i]+=b; if(a) for(int i2=0;i2<k;i2++) if(!(z>>i2&1)) A[(size_t)i*k+i2]+=a; } else { S0p[i]+=a; S0m[i]+=b; if(b) for(int i2=0;i2<k;i2++) if(z>>i2&1) Bm[(size_t)i*k+i2]+=b; } } }
    ll best=tot;                                                             // (*,*)
    for(int i=0;i<k;i++){ best=std::min(best,2*(S1p[i]+S0m[i]));             // (i,*): (a,1) in block i
      best=std::min(best,2*(S1m[i]+S0p[i])); }                               // (*,i): (a,0) in block i
    for(int i=0;i<k;i++) for(int i2=0;i2<k;i2++) if(i!=i2) best=std::min(best,4*(A[(size_t)i*k+i2]+Bm[(size_t)i*k+i2]));   // (i,i2): sum_{z_i=1,z_i2=0} w+ + sum_{z_i=0,z_i2=1} w-
    Lsum+=best; }
  ll N=2*W*sumP+(ll)nf*K*W-Lsum; if(hasN&&Nfile!=N) return R; if(hasS&&Sfile!=sumP) return R;
  // bound = 3360 + 13440 N / (4 n K W) = (3360*4nKW + 13440 N) / (4nKW)
  i128 den=(i128)4*n*K*W, num=(i128)3360*den+(i128)13440*N; if(den<=0) return R;
  // reduce
  i128 a=num<0?-num:num,b=den; while(b){ i128 t=a%b; a=b; b=t; } if(a>1){ num/=a; den/=a; }
  if(num>(i128)9e18||den>(i128)9e18) return R;
  R.ok=true; R.num=(ll)num; R.den=(ll)den; R.k=k; return R;
}

// second output line: the (P) leaves by verdict and the statement that the accepted tree proves
static void report_p(const char*tauStr,ll pB,const ll*histK,ll pE0,ll pEf){
  printf("   rule (P): verdict B %lld",pB); const char*sep=" ("; for(int K=0;K<40;K++) if(histK[K]){ ll n=14175-20*K; if(n%3==0) printf("%sbound %lld: %lld",sep,n/3,histK[K]); else printf("%sbound %lld/3: %lld",sep,n,histK[K]); sep="; "; } if(pB) printf(")");
  printf("; exempt leaves n_E = %lld (top-complete %lld, with free class labels %lld)\n",pE0+pEf,pE0,pEf);
  if(pE0+pEf==0) printf("   STATEMENT: 13440 H_6(P) <= %s for every pair-free completion P of the root\n",tauStr);
  else printf("   STATEMENT: every pair-free completion P of the root with 13440 H_6(P) > %s is 2-blind with a top (n_E = %lld; NOT a bound for all completions)\n",tauStr,pE0+pEf);
}
struct Frame { std::unordered_set<std::string> due; int depth; std::string blk; };
static int stream_mode(const char*tauStr,ll tp,ll tq,const char*rootArg,bool keep){
  std::vector<Frame> st; bool haveRoot=false; ll inner=0,leaves=0,entries=0,rleaves=0,sleaves=0,pB=0,pE0=0,pEf=0; ll histK[40]={0}; bool curHasX=false; int depthMax=0,maxk=0; ll bn=0,bd=1; bool curHasR=false; std::string curSym; std::unordered_set<std::string> closedSet;
  std::vector<std::string> batchText, batchBlk; const size_t BATCH=4096;
  auto flush=[&]()->bool{ size_t nb=batchText.size(); std::vector<Leaf> res(nb);
    #pragma omp parallel for schedule(dynamic,16)
    for(size_t t=0;t<nb;t++){ Leaf r=analyse(batchText[t].data(),batchText[t].data()+batchText[t].size(),batchBlk[t]); if(r.ok&&!((i128)r.num*tq<=(i128)tp*r.den)) r.ok=false; res[t]=r; }
    for(size_t t=0;t<nb;t++){ if(!res[t].ok){ printf("-: FAIL: leaf without a valid certificate with bound <= tau (block string %s); tau = %s\n",batchBlk[t].c_str(),tauStr); return false; }
      if((i128)res[t].num*bd>(i128)bn*res[t].den){ bn=res[t].num; bd=res[t].den; } maxk=std::max(maxk,res[t].k); if(res[t].byR) rleaves++; if(res[t].pv==1){ pB++; histK[res[t].pK]++; } if(res[t].pv==2){ if(res[t].pF) pEf++; else pE0++; } }
    batchText.clear(); batchBlk.clear(); return true; };
  std::string cur, curBlk; ll curId=-1; int curDir=-1; bool inEntry=false; bool rootIsPendingLeaf=false; std::string rootBlk, rootText;
  auto finish=[&]()->int{   // the entry in cur is complete: 0 = ok, 1 = fail
    entries++;
    if(curBlk.empty()||canon(curBlk)!=curBlk){ printf("-: FAIL: entry %lld: no block string, or blocks not numbered in order of first appearance; tau = %s\n",curId,tauStr); return 1; }
    if((curDir>=0)+(curHasR?1:0)+(curHasX?1:0)+(curSym.empty()?0:1)>1){ printf("-: FAIL: entry %lld has more than one of BRANCH, RULER, RULEP, SYM; tau = %s\n",curId,tauStr); return 1; }
    int depth=0;
    if(!haveRoot){ if(rootArg&&curBlk!=rootArg){ printf("-: FAIL: the root of the stream is not the given node; tau = %s\n",tauStr); return 1; } haveRoot=true; rootBlk=curBlk;
      if(curDir<0){ rootIsPendingLeaf=true; rootText=cur; return 0; } }       // a root without BRANCH line: a leaf, unless the next entry repeats the root
    else if(rootIsPendingLeaf){ rootIsPendingLeaf=false;
      if(curBlk!=rootBlk){ printf("-: FAIL: entry %lld after the tree was complete; tau = %s\n",curId,tauStr); return 1; }
      entries--; rootText.clear();                                                // the root listed twice: the first entry is ignored
      if(curDir<0){ rootIsPendingLeaf=true; rootText=cur; return 0; } }
    else { if(st.empty()){ printf("-: FAIL: entry %lld after the tree was complete; tau = %s\n",curId,tauStr); return 1; }
      auto it=st.back().due.find(curBlk); if(it==st.back().due.end()){ printf("-: FAIL: entry %lld is not a due child of the innermost open node (block string %s); tau = %s\n",curId,curBlk.c_str(),tauStr); return 1; }
      st.back().due.erase(it); depth=st.back().depth+1; }
    if(curDir>=0){ int n=(int)curBlk.size(), M=n/2+1; if(curDir<1||curDir>=M||curBlk[2*(curDir-1)]!='.'||curBlk[2*(curDir-1)+1]!='.'){ printf("-: FAIL: branching direction %d is not free (block string %s); tau = %s\n",curDir,curBlk.c_str(),tauStr); return 1; }
      inner++; depthMax=std::max(depthMax,depth+1); int k=nblocks(curBlk); if(k+2>36){ printf("-: FAIL: too many blocks\n"); return 1; } int l0=2*(curDir-1), l1=l0+1; Frame f; f.depth=depth; if(keep) f.blk=curBlk;
      for(int i=0;i<=k;i++) for(int j=0;j<=k;j++){ if(i==j&&i<k) continue; std::string c=curBlk; c[l1]=DIG[i]; c[l0]=(i==k&&j==k)?DIG[k+1]:DIG[j]; f.due.insert(canon(c)); }
      if((int)f.due.size()!=k*k+k+1){ printf("-: FAIL: internal (children not distinct)\n"); return 1; }
      st.push_back(std::move(f)); }
    else { leaves++;
      if(!curSym.empty()){ std::string img; if(!keep){ printf("-: FAIL: entry %lld has a SYM line; stream mode needs the fourth argument sym; tau = %s\n",curId,tauStr); return 1; }
        if(!symImage(curBlk,curSym.data(),curSym.data()+curSym.size(),curId,img)){ printf("-: FAIL: entry %lld: malformed SYM record; tau = %s\n",curId,tauStr); return 1; }
        if(!closedSet.count(img)){ printf("-: FAIL: entry %lld: the image under the SYM map is not a node closed earlier in the stream (image %s); tau = %s\n",curId,img.c_str(),tauStr); return 1; }
        sleaves++; }
      else { batchText.push_back(cur); batchBlk.push_back(curBlk); if(batchText.size()>=BATCH&&!flush()) return 1; }
      if(keep) closedSet.insert(curBlk);
      while(!st.empty()&&st.back().due.empty()){ if(keep) closedSet.insert(st.back().blk); st.pop_back(); } }
    return 0; };
  char*line=nullptr; size_t cap=0; ssize_t len;
  while((len=getline(&line,&cap,stdin))>0){
    if(len>=5&&!memcmp(line,"NODE ",5)){ if(inEntry){ if(finish()) return 1; } inEntry=true; cur.assign(line,len); curBlk.clear(); curId=atoll(line+5); curDir=-1; curHasR=false; curHasX=false; curSym.clear(); continue; }
    if(!inEntry) continue;
    if(len>7&&!memcmp(line,"BRANCH ",7)){ char*end; ll id=strtoll(line+7,&end,10); if(id!=curId){ printf("-: FAIL: BRANCH line for node %lld inside the entry of node %lld; tau = %s\n",id,curId,tauStr); return 1; } curDir=(int)strtol(end,nullptr,10); continue; }
    if(len>6&&!memcmp(line,"RULER ",6)) curHasR=true;
    if(len>6&&!memcmp(line,"RULEP ",6)) curHasX=true;
    if(len>4&&!memcmp(line,"SYM ",4)){ curSym.assign(line+4,len-4); continue; }
    if(len>4&&!memcmp(line,"blk ",4)&&curBlk.empty()){ const char*q=line+4; const char*r=q; while(r<line+len&&*r!=' '&&*r!='\r'&&*r!='\n') r++; curBlk.assign(q,r); }
    cur.append(line,len); }
  if(inEntry){ if(finish()) return 1; }
  if(rootIsPendingLeaf){ leaves++; batchText.push_back(rootText); batchBlk.push_back(rootBlk); }      // a root that is a leaf ((D) or (R); a SYM root is not possible in a stream)
  if(!flush()) return 1;
  if(!haveRoot){ printf("-: FAIL: no entry; tau = %s\n",tauStr); return 1; }
  if(!st.empty()){ printf("-: FAIL: the stream ended with %zu open inner nodes (children missing, e.g. block string %s); tau = %s\n",st.size(),st.back().due.empty()?"-":st.back().due.begin()->c_str(),tauStr); return 1; }
  char frac[64]; if(bd==1) snprintf(frac,sizeof frac,"%lld",bn); else snprintf(frac,sizeof frac,"%lld/%lld",bn,bd);
  printf("-: OK; tau = %s; entries in the file %lld; inner nodes %lld, leaves %lld (each with an exactly checked certificate), depth %d, largest number of blocks at a leaf %d, largest leaf bound %s = %.6f; leaves closed by rule (R): %lld; by rule (S): %lld; by rule (P): %lld\n",
    tauStr,entries,inner,leaves,depthMax,maxk,frac,(double)bn/(double)bd,rleaves,sleaves,pB+pE0+pEf);
  report_p(tauStr,pB,histK,pE0,pEf);
  return 0;
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: tree_check_p FILE|- TAU_NUM[/TAU_DEN] [ROOT|-] [sym]\n"); return 2; }
  ll tp=atoll(argv[2]), tq=1; if(const char*sl=strchr(argv[2],'/')) tq=atoll(sl+1); if(tq<=0) return 2; TP=tp; TQ=tq;
  const char*rootArg=(argc>3&&strcmp(argv[3],"-"))?argv[3]:nullptr; bool keep=argc>4&&!strcmp(argv[4],"sym");
  if(!strcmp(argv[1],"-")) return stream_mode(argv[2],tp,tq,rootArg,keep);
  int fd=open(argv[1],O_RDONLY); if(fd<0){ perror("open"); return 2; } struct stat st; fstat(fd,&st); size_t sz=st.st_size;
  const char*buf=(const char*)mmap(nullptr,sz,PROT_READ,MAP_PRIVATE,fd,0); if(buf==MAP_FAILED){ perror("mmap"); return 2; }
  std::vector<ll> ids; std::vector<size_t> starts; std::vector<std::string> blks; std::unordered_map<ll,int> branch; std::unordered_map<ll,std::string> symrec; std::unordered_map<ll,int> nrec;   // nrec: number of BRANCH/RULER/RULEP/SYM lines per entry id
  { const char*p=buf,*e=buf+sz; int cur=-1; while(p<e){ const char*le=(const char*)memchr(p,'\n',e-p); if(!le) le=e;
      if(le-p>=5&&!memcmp(p,"NODE ",5)){ ids.push_back(atoll(p+5)); starts.push_back(p-buf); blks.emplace_back(); cur=(int)ids.size()-1; }
      else if(le-p>4&&!memcmp(p,"blk ",4)&&cur>=0&&blks[cur].empty()){ const char*q=p+4; const char*r=q; while(r<le&&*r!=' '&&*r!='\r') r++; blks[cur].assign(q,r); }
      else if(le-p>7&&!memcmp(p,"BRANCH ",7)){ char*end; ll id=strtoll(p+7,&end,10); int dir=(int)strtol(end,nullptr,10); branch[id]=dir; nrec[id]++; }
      else if(le-p>4&&!memcmp(p,"SYM ",4)){ symrec[atoll(p+4)].assign(p+4,le-(p+4)); nrec[atoll(p+4)]++; }
      else if(le-p>6&&(!memcmp(p,"RULER ",6)||!memcmp(p,"RULEP ",6))){ nrec[atoll(p+6)]++; }
      p=le+1; } }
  size_t ne=ids.size(); if(!ne){ printf("%s: FAIL: no entry; tau = %s\n",argv[1],argv[2]); return 1; }
  for(auto&kv:nrec) if(kv.second>1){ printf("%s: FAIL: entry %lld has more than one of BRANCH, RULER, RULEP, SYM; tau = %s\n",argv[1],kv.first,argv[2]); return 1; }
  std::vector<size_t> ends(ne); for(size_t i=0;i+1<ne;i++) ends[i]=starts[i+1]; ends[ne-1]=sz;
  std::unordered_map<std::string,std::vector<int>> by; by.reserve(ne*2);
  for(size_t i=0;i<ne;i++){ if(blks[i].empty()||canon(blks[i])!=blks[i]){ printf("%s: FAIL: entry %lld: blocks not numbered in order of first appearance; tau = %s\n",argv[1],ids[i],argv[2]); return 1; } by[blks[i]].push_back((int)i); }
  std::string root=blks[0]; if(rootArg&&root!=rootArg){ printf("%s: FAIL: the root of the file is not the given node; tau = %s\n",argv[1],argv[2]); return 1; }
  ll inner=0; int depthMax=0; std::unordered_set<std::string> seen; seen.reserve(ne*2); std::vector<std::pair<std::string,int>> stack; stack.push_back({root,0}); std::vector<std::string> leaves; std::unordered_map<std::string,std::string> symEdge;
  while(!stack.empty()){ auto [blk,depth]=stack.back(); stack.pop_back(); if(!seen.insert(blk).second) continue;
    auto it=by.find(blk); if(it==by.end()){ printf("%s: FAIL: a child is missing from the file (block string %s); tau = %s\n",argv[1],blk.c_str(),argv[2]); return 1; }
    int dir=-1; for(int i:it->second){ auto b=branch.find(ids[i]); if(b!=branch.end()){ dir=b->second; break; } }
    if(dir>=0){ int n=(int)blk.size(), M=n/2+1; if(dir<1||dir>=M||blk[2*(dir-1)]!='.'||blk[2*(dir-1)+1]!='.'){ printf("%s: FAIL: branching direction %d is not free (block string %s); tau = %s\n",argv[1],dir,blk.c_str(),argv[2]); return 1; }
      inner++; depthMax=std::max(depthMax,depth+1); int k=nblocks(blk); if(k+2>36){ printf("%s: FAIL: too many blocks\n",argv[1]); return 1; } int l0=2*(dir-1), l1=l0+1; int cnt=0;
      for(int i=0;i<=k;i++) for(int j=0;j<=k;j++){ if(i==j&&i<k) continue; std::string c=blk; c[l1]=DIG[i]; c[l0]=(i==k&&j==k)?DIG[k+1]:DIG[j]; stack.push_back({canon(c),depth+1}); cnt++; }
      if(cnt!=k*k+k+1){ printf("internal\n"); return 2; } }
    else { bool isSym=false; for(int i:it->second){ auto sr=symrec.find(ids[i]); if(sr==symrec.end()) continue; std::string img;
        if(!symImage(blk,sr->second.data(),sr->second.data()+sr->second.size(),ids[i],img)){ printf("%s: FAIL: entry %lld: malformed SYM record; tau = %s\n",argv[1],ids[i],argv[2]); return 1; }
        symEdge[blk]=img; stack.push_back({img,depth}); isSym=true; break; }
      if(!isSym) leaves.push_back(blk); } }
  for(auto&kv:symEdge){ const std::string*c=&kv.second; size_t steps=0; while(true){ auto nx=symEdge.find(*c); if(nx==symEdge.end()) break; c=&nx->second; if(++steps>symEdge.size()){ printf("%s: FAIL: SYM records refer to each other in a cycle (block string %s); tau = %s\n",argv[1],kv.first.c_str(),argv[2]); return 1; } } }
  ll nl=(ll)leaves.size(); std::vector<Leaf> res(nl);
  #pragma omp parallel for schedule(dynamic,64)
  for(ll t=0;t<nl;t++){ const std::vector<int>&es=by[leaves[t]]; Leaf best{false,0,1,0,false};
    for(int i:es){ Leaf r=analyse(buf+starts[i],buf+ends[i],leaves[t]); if(!r.ok) continue; if((i128)r.num*tq<=(i128)tp*r.den){ best=r; break; } }
    res[t]=best; }
  ll bn=0,bd=1; int maxk=0; ll rleaves=0, pB=0, pE0=0, pEf=0; ll histK[40]={0};
  for(ll t=0;t<nl;t++){ if(res[t].ok&&res[t].byR) rleaves++; if(res[t].ok&&res[t].pv==1){ pB++; histK[res[t].pK]++; } if(res[t].ok&&res[t].pv==2){ if(res[t].pF) pEf++; else pE0++; } if(!res[t].ok){ printf("%s: FAIL: leaf without a valid certificate with bound <= tau (block string %s); tau = %s\n",argv[1],leaves[t].c_str(),argv[2]); return 1; }
    if((i128)res[t].num*bd>(i128)bn*res[t].den){ bn=res[t].num; bd=res[t].den; } maxk=std::max(maxk,res[t].k); }
  char frac[64]; if(bd==1) snprintf(frac,sizeof frac,"%lld",bn); else snprintf(frac,sizeof frac,"%lld/%lld",bn,bd);
  printf("%s: OK; tau = %s; entries in the file %zu; inner nodes %lld, leaves %lld (each with an exactly checked certificate), depth %d, largest number of blocks at a leaf %d, largest leaf bound %s = %.6f; leaves closed by rule (R): %lld; by rule (S): %zu; by rule (P): %lld\n",
    argv[1],argv[2],ne,inner,nl+(ll)symEdge.size(),depthMax,maxk,frac,(double)bn/(double)bd,rleaves,symEdge.size(),pB+pE0+pEf);
  report_p(argv[2],pB,histK,pE0,pEf);
  return 0;
}
