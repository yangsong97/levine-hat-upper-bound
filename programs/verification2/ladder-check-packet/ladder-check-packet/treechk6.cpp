// treechk6.cpp -- Verifier 2.  treechk5.cpp (rules (D), (F), (S), (R)) with the leaf rule (P) of reductions/rule-P-record.md (RULEP records).
// treechk5 was: treechk3.cpp with the symmetry rule (S) and the plane rule (R).  Stream version of my exact tree checker treechk2.cpp: one pass over the certificate, which may come from
// standard input (a pipe from a generator or a decompressor) or from one or more files; nothing but the table of block strings is kept.
//   usage: treechk6 ROOTBLK P Q [FILE ...]          (no FILE: standard input; several files are pooled into one table)
// Same statement and same rules as treechk2 (written from reductions/d6-light.md Section 4a.2; no code of the generator or of the designs
// agent's checkers):  the node ROOTBLK (126 characters, '.' = free) is CLOSED at tau = P/Q, where a node is closed iff
//   (D) the stream has an entry with the same block string (blocks renamed in the order of their first label) that carries weights W, w(a,s,z) with
//       (C1) 0 <= w <= W, (C2) sum_{a free} w(a, s_a(x), z) <= W (P*_z - P_z(x))/2 for all z, x, and 3360 + 80 N / (3 2^k W) <= P/Q with
//       N = 2 W sum_z P*_z + |F| 2^k W - sum_a L_a recomputed here (L_a = minimum over the k^2+k+1 pair-free placements); a node with a
//       direction of which exactly one label is placed is never accepted by (D);  or
//   (F) the stream has an entry with the same block string and a line "BRANCH id a", a is a free direction of the node (both labels unplaced),
//       and every one of the k^2+k+1 pair-free placements of (a,0), (a,1) (generated here) is closed.
//   (S) the stream has an entry with the same block string and a line "SYM id L1 L2 L4 L8 L16 L32 u s", the map g(a,b) = (L a, b + u.a + s)
//       (L linear on the directions with L(1)=L1, ..., L(32)=L32; label (a,b) at index 2(a-1)+b) is a bijection of the labels, i.e. an element
//       of G_6, and the image node g(nu) (label g(a,b) in the block of (a,b)) is closed.  Sound because "every pair-free completion P has
//       13440 H_6(P) <= tau" is a property of the node alone and invariant under G_6 (g maps pair-free completions of nu onto those of g(nu),
//       H_6 is invariant).  No circular justification: closure is evaluated depth-first and a node met again while its own closure is being
//       evaluated counts as not closed on that path (such a failure is not remembered, so the node can still be closed on another path).
//   (R) the stream has an entry with the same block string and a line "RULER id p u v n a_1 ... a_n" (reductions/rule-R-record.md; plane
//       p + <u,v>; D = {a_1,...,a_n}) such that: u, v are non-zero and different; n is the number of directions, 1 <= n <= 48; the a_i
//       are strictly increasing class directions of the plane ((a.u, a.v) != (0,0)); both labels of
//       every a_i are placed in the node; the labels of D lie in exactly three blocks of the node; with P_z = the contribution of the
//       labels of D alone for the six keep patterns z of these three blocks other than 000, 111, and M_z = max of P_z over the four points
//       of the plane: (R2) P_z(x) <= M_z - 16 at the 60 other points; and 3360 + (5/3)(4 sum M_z + 16 (48 - n) + 51) <= P/Q.
//       This is Theorem R of reductions/d6-shallow-addenda.md, Section 4.2, applied to the sub-node formed by the labels of D (every completion
//       of the node is a completion of the sub-node): 13440 H_6 <= 3360 + (160/3)(sum M_z / 8 + (48 - n)/2 + 51/32) for every completion.
//   (P) the stream has an entry with the same block string and a line "RULEP id p u v h nL nF" (reductions/rule-P-record.md, version 1, Sections 2
//       and 3; plane p + <u,v>; h = home string, six block names of the blk line of the entry: h[c] = home block of the class c, where the class of
//       a class label (a,b) ((a.u, a.v) != (0,0)) is c = 2((a.u) + 2(a.v) - 1) + ((a.p + b) mod 2)).  Verified here, integers only:
//       1. id = id of the NODE line; 0 <= p <= 63, 1 <= u, v <= 63, u != v; h has six characters, none of them '.';
//       2. exactly three different characters in h, each twice; h0 != h1, h2 != h3, h4 != h5;
//       3. for each of the six keep patterns z of the three home blocks (other than 000, 111): Q_z(x) = (1/16) sum over the class labels whose
//          home block is kept of (+1 if the label covers x, -1 if not), at the four points of the plane, is 2, 0, 0, -2 in some order (the sum
//          over the 96 labels must be divisible by 16); x*_z = the point with Q_z = 2;
//       4. every class label: unplaced -> counted in n_F; in the block named h[c] -> at home; otherwise counted in n_L with
//          k = -(2 + sum_z (1 - 2 z_m) s(x*_z))/2 if its block is none of the three home blocks, k = -sum_z (z_j - z_m) s(x*_z) if its block is
//          the home block number j (m = number of its own home block, s(x) = +1 if the label itself covers x, -1 if not); k must be an integer
//          >= 1; K = sum of the k;
//       5. n_L = nL and n_F = nF of the record;   6. n_L + n_F <= 8;
//       7. verdict at tau = P/Q: B (bounded leaf, bound (14175 - 20 K)/3) if (14175 - 20 K) Q <= 3 P; else E (exempt leaf) if n_L = 0 and
//          (n_F = 0 or 14155 Q <= 3 P); else the leaf is not closed.
//       By Proposition P-leaf of that note (from Theorem P, structure/plateau-exact.md): at a leaf with verdict B every completion has
//       13440 H_6 <= tau; at a leaf with verdict E every completion with 13440 H_6 > tau is 2-blind with the top h for the plane.
//       An entry has at most one of BRANCH, RULER, RULEP, SYM (otherwise: format error).  An entry with RULEP is used for rule (P) only (no
//       fall-back to weights of the same entry).  A RULEP line that fails one of 1 to 7 is counted, and the TREE IS REJECTED if there is one
//       anywhere in the stream (whether or not the walk from the root reaches it).  If a block string has a bounded closure ((D), (R), or (P)
//       with verdict B) from one entry and an exempt one from another, the bounded one is used.
//   STATEMENT certified when the root is closed and the tree is not rejected, with n_E = number of exempt leaves reached by the walk:
//       n_E = 0: every pair-free completion P of the root has 13440 H_6(P) <= tau;
//       n_E > 0: every pair-free completion P of the root with 13440 H_6(P) > tau is 2-blind with a top for a plane of level 6
//       (rule-P-record.md, Section 4; rule (S) stays sound because both alternatives are invariant under G_6).
//   second usage (test of the rule alone): treechk6 --rulep P Q   reads lines "blk p u v h nL nF" from standard input and prints for each
//       "B K" / "E K" / "N K" (valid, not closed at tau) / "X" (invalid record).
//   If the environment variable TREECHK_EXEMPT names a file, the exempt leaves reached are written to it: block string (blocks A, B, ...), p, u, v,
//       home string in the same block names, n_F.// Difference to treechk2: every entry with weights is verified when it is read (in parallel, in batches), whether or not the walk from the root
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
struct Res { string ks; int k=0; int rflag=0; int pflag=0; unsigned char prec[10]={0,0,0,0,0,0,0,0,0,0}; int branch=0; int nsym=0; unsigned char sym[8]={0,0,0,0,0,0,0,0}; int leaf=0; /* 0 no weights, 1 closed by (D), 2 invalid, 3 valid but above tau; rule (R): 4 closed, 5 invalid, 6 valid but above tau; rule (P): 7 verdict B, 8 verdict E, 9 invalid record, 10 valid record but not closed at tau */ ll N=0, W=0; bool sN=false, sS=false; string err; };
static bool parseLL(const char*& p, const char* end, ll& v){ while(p<end&&*p==' ') p++; if(p>=end||!isdigit((unsigned char)*p)) return false; v=0; int nd=0; while(p<end&&isdigit((unsigned char)*p)){ v=v*10+(*p-'0'); p++; if(++nd>18) return false; } return true; }
struct RRes { bool valid; int S; int c; };
// rule (R): Theorem R on the sub-node formed by the labels of the directions D (see the head of the file)
static RRes checkR(const vector<signed char>& cb, int p, int u, int v, const vector<int>& D){
  RRes R; R.valid=false; R.S=0; R.c=0;
  if(p<0||p>63||u<1||u>63||v<1||v>63||u==v) return R;
  if(D.empty()||D.size()>48) return R;
  unsigned long long seenD=0; int blocks[3]={-1,-1,-1}; int nb=0; int bf[3][M]; memset(bf,0,sizeof bf);
  for(size_t i=1;i<D.size();i++) if(D[i-1]>=D[i]) return R;              // strictly increasing
  for(int a: D){ if(a<1||a>63) return R; if((seenD>>a)&1) return R; seenD|=1ULL<<a;
    if(!par(a&u) && !par(a&v)) return R;                                  // a class direction of the plane
    for(int b=0;b<2;b++){ int k=cb[2*(a-1)+b]; if(k<0) return R;           // both labels placed
      int j=-1; for(int i=0;i<nb;i++) if(blocks[i]==k) j=i; if(j<0){ if(nb==3) return R; j=nb; blocks[nb++]=k; }
      for(int x=0;x<M;x++) bf[j][x]+= (par(a&x)^b)? 1 : -1; } }
  if(nb!=3) return R;                                                      // exactly three blocks
  bool onPl[M]; for(int x=0;x<M;x++) onPl[x]= x==p || x==(p^u) || x==(p^v) || x==(p^u^v);
  int S=0;
  for(int z=1;z<7;z++){ int Pz[M]; for(int x=0;x<M;x++){ int t=0; for(int j=0;j<3;j++) if((z>>j)&1) t+=bf[j][x]; Pz[x]=t; }
    int Mz=INT_MIN; for(int x=0;x<M;x++) if(onPl[x]) Mz=max(Mz,Pz[x]);
    for(int x=0;x<M;x++) if(!onPl[x] && Pz[x]>Mz-16) return R;           // (R2)
    S+=Mz; }
  R.valid=true; R.S=S; R.c=48-(int)D.size(); return R; }
struct PRes { bool valid; int K, nL, nF; unsigned char hc[6]; };
static bool strictInt(const string& s, int& v){ if(s.empty()||s.size()>3) return false; v=0; for(char ch: s){ if(ch<'0'||ch>'9') return false; v=v*10+(ch-'0'); } return true; }
// rule (P): steps 1 to 6 of rule-P-record.md, Section 3 (see the head of the file).  raw = the 126 characters of the blk line of the entry.
static PRes checkP(const string& raw, const vector<signed char>& cb, int p, int u, int v, const string& h, int nLs, int nFs){
  PRes R; R.valid=false; R.K=0; R.nL=0; R.nF=0; for(int i=0;i<6;i++) R.hc[i]=255;
  if((int)raw.size()!=NL) return R;
  if(p<0||p>63||u<1||u>63||v<1||v>63||u==v) return R;                               // 1
  if(h.size()!=6) return R; for(char ch: h) if(ch=='.') return R;
  char names[3]; int nn=0, cntn[3]={0,0,0}, hb[6];
  for(int c=0;c<6;c++){ int j=-1; for(int i=0;i<nn;i++) if(names[i]==h[c]) j=i; if(j<0){ if(nn==3) return R; j=nn; names[nn++]=h[c]; } cntn[j]++; hb[c]=j; }
  if(nn!=3||cntn[0]!=2||cntn[1]!=2||cntn[2]!=2) return R;                             // 2
  if(h[0]==h[1]||h[2]==h[3]||h[4]==h[5]) return R;
  int pts[4]={p,p^u,p^v,p^u^v};
  int xs[8]; for(int z=0;z<8;z++) xs[z]=-1;
  for(int z=1;z<7;z++){ int Q[4]={0,0,0,0};                                           // 3
    for(int a=1;a<M;a++){ int au=par(a&u), av=par(a&v); if(!au&&!av) continue;
      for(int b=0;b<2;b++){ int c=2*(au+2*av-1)+(par(a&p)^b); if(!((z>>hb[c])&1)) continue;
        for(int i=0;i<4;i++) Q[i]+= (par(a&pts[i])^b)? 1 : -1; } }
    int n2=0,n0=0,nm=0, where=-1;
    for(int i=0;i<4;i++){ if(Q[i]%16) return R; int q=Q[i]/16; if(q==2){ n2++; where=i; } else if(q==0) n0++; else if(q==-2) nm++; else return R; }
    if(n2!=1||n0!=2||nm!=1) return R; xs[z]=pts[where]; }
  int K=0, cL=0, cF=0;
  for(int a=1;a<M;a++){ int au=par(a&u), av=par(a&v); if(!au&&!av) continue;          // 4
    for(int b=0;b<2;b++){ int c=2*(au+2*av-1)+(par(a&p)^b); char y=raw[2*(a-1)+b]; int m=hb[c];
      if(y=='.'){ cF++; continue; }
      if(y==h[c]) continue;
      cL++; int j=-1; for(int i=0;i<3;i++) if(names[i]==y) j=i;
      int k;
      if(j>=0){ int sum=0; for(int z=1;z<7;z++){ int s=(par(a&xs[z])^b)? 1 : -1; sum+= (((z>>j)&1)-((z>>m)&1))*s; } k=-sum; }
      else { int sum=2; for(int z=1;z<7;z++){ int s=(par(a&xs[z])^b)? 1 : -1; sum+= (1-2*((z>>m)&1))*s; } if(sum%2) return R; k=-sum/2; }
      if(k<1) return R; K+=k; } }
  if(cL!=nLs||cF!=nFs) return R;                                                      // 5
  if(cL+cF>8) return R;                                                               // 6
  for(int c=0;c<6;c++){ for(int i=0;i<NL;i++) if(raw[i]==h[c]){ R.hc[c]=(unsigned char)cb[i]; break; } }
  R.valid=true; R.K=K; R.nL=cL; R.nF=cF; return R; }static Res process(const string& text){ Res R; string id; bool haveBlk=false; Cert c; vector<signed char> cb; size_t pos=0, n=text.size(); int rp=-1, ru=-1, rv=-1, rn=-1; vector<int> rD; string rawblk, ph; int pp=-1, pu=-1, pv=-1, pnL=-1, pnF=-1; bool pbad=false;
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
    else if(t=="blk"){ if(id.empty()||haveBlk){ R.err="blk line out of place"; return R; } string s; ss>>s; vector<signed char> b; if(!fromStr(s,b)){ R.err="bad blk"; return R; } cb=canon(b,&R.k); R.ks=key(cb); rawblk=s; haveBlk=true; }
    else if(t=="BRANCH"){ string bid; int a; if(!(ss>>bid>>a)||bid!=id||R.branch||R.nsym||R.rflag||R.pflag||!haveBlk){ R.err="BRANCH line out of place"; return R; } if(a<1||a>=M){ R.err="BRANCH direction out of range"; return R; } R.branch=a; }
    else if(t=="RULER"){ string rid; if(!(ss>>rid)||rid!=id||R.branch||R.nsym||R.rflag||R.pflag||!haveBlk){ R.err="RULER line out of place"; return R; }
      if(!(ss>>rp>>ru>>rv>>rn)){ R.err="RULER line: p u v n expected"; return R; } int a; while(ss>>a) rD.push_back(a); if(!ss.eof()){ R.err="RULER line: not a number"; return R; } R.rflag=1; }
    else if(t=="blocks"||t=="bound_approx"){ }                              // lines of the reductions agent's generator; not used
    else if(t=="SYM"){ string sid; if(!(ss>>sid)||sid!=id||R.branch||R.nsym||R.rflag||R.pflag||!haveBlk){ R.err="SYM line out of place"; return R; } int v[8]; for(int i=0;i<8;i++) if(!(ss>>v[i])){ R.err="SYM line: eight numbers expected"; return R; }
      string rest; if(ss>>rest){ R.err="SYM line: more than eight numbers"; return R; }
      for(int i=0;i<6;i++) if(v[i]<1||v[i]>63){ R.err="SYM line: direction out of range"; return R; } if(v[6]<0||v[6]>63||v[7]<0||v[7]>1){ R.err="SYM line: u or s out of range"; return R; }
      for(int i=0;i<8;i++) R.sym[i]=(unsigned char)v[i]; R.nsym=1; }
    else if(t=="RULEP"){ if(R.branch||R.nsym||R.rflag||R.pflag||!haveBlk){ R.err="RULEP line out of place"; return R; }      // at most one of BRANCH, RULER, RULEP, SYM
      string pid, sp, su, sv, sl, sf, rest; R.pflag=1;
      if(!(ss>>pid>>sp>>su>>sv>>ph>>sl>>sf) || (ss>>rest)) pbad=true;                    // a malformed record or a wrong id: invalid record (step 1)
      else if(pid!=id || !strictInt(sp,pp)||!strictInt(su,pu)||!strictInt(sv,pv)||!strictInt(sl,pnL)||!strictInt(sf,pnF)) pbad=true; }
    else if(t=="W"){ if(!(ss>>c.W)) c.bad=true; c.present=true; }
    else if(t=="sumPstar"){ ss>>c.statedSumP; } else if(t=="N"){ ss>>c.statedN; }
    else { R.err="unknown line type '"+t+"'"; return R; } }
  if(!haveBlk){ R.err="entry without blk"; return R; }
  if(R.branch||R.nsym) return R;                 // an entry with BRANCH or SYM is used for rule (F) or (S) only
  if(R.pflag){                                   // an entry with RULEP is used for rule (P) only; weights in the same entry are not used
    if(pbad){ R.leaf=9; return R; }
    PRes pr=checkP(rawblk,cb,pp,pu,pv,ph,pnL,pnF); if(!pr.valid){ R.leaf=9; return R; }
    ll num=14175-20LL*pr.K;                                                             // every completion: 13440 H_6 <= num/3
    R.prec[0]=(unsigned char)pp; R.prec[1]=(unsigned char)pu; R.prec[2]=(unsigned char)pv; for(int i=0;i<6;i++) R.prec[3+i]=pr.hc[i]; R.prec[9]=(unsigned char)pr.nF;
    if((LL)num*(LL)TQ <= (LL)TP*3){ R.leaf=7; R.N=num; R.W=0; }
    else if(pr.nL==0 && (pr.nF==0 || (LL)14155*(LL)TQ <= (LL)TP*3)) R.leaf=8;
    else R.leaf=10;
    return R; }
  if(R.rflag){                                   // an entry with RULER is used for rule (R) only; weights in the same entry are not used
    if(rn<1||rn>48||(int)rD.size()!=rn){ R.leaf=5; return R; }
    RRes rr=checkR(cb,rp,ru,rv,rD); if(!rr.valid){ R.leaf=5; return R; }
    ll num=(ll)10335+20LL*rr.S+80LL*rr.c;                                            // 13440 H_6 <= num/3
    if((LL)num*(LL)TQ <= (LL)TP*3){ R.leaf=4; R.N=num; R.W=0; } else R.leaf=6;
    return R; }
  if(!c.present) return R;
  CertRes r=checkCert(cb,R.k,c); if(!r.valid){ R.leaf=2; return R; }
  int K=1<<R.k; LL den=(LL)3*K*c.W, num=(LL)3360*den+(LL)80*r.N;
  if(num*(LL)TQ <= (LL)TP*den){ R.leaf=1; R.N=r.N; R.W=c.W; R.sN= c.statedN!=r.N; R.sS= c.statedSumP!=r.sumP; } else R.leaf=3;
  return R; }
// leaf: 0 none, 1 closed by (D), 2 closed by (R), 3 closed by (P) verdict B, 4 exempt by (P) verdict E
struct Info { unsigned char leaf=0, k=0, nbr=0, st=0, sN=0, sS=0, nsym=0, seen=0; unsigned char br[3]={0,0,0}; unsigned char sym[2][8]; unsigned char prec[10]; ll N=0, W=0; };
static unordered_map<string,Info> table;
static ll nEntries=0, nBranchE=0, nWE=0, nInvalid=0, nAbove=0, nDupLeaf=0, nBrDropped=0, nSymE=0, nSymDropped=0, nRE=0, nRInvalid=0, nRAbove=0, nPE=0, nPB=0, nPEx=0, nPInvalid=0, nPOpen=0; static string firstKey;
static void flush(vector<string>& batch){ size_t n=batch.size(); if(!n) return; vector<Res> res(n);
  #pragma omp parallel for schedule(dynamic,8)
  for(size_t i=0;i<n;i++) res[i]=process(batch[i]);
  for(size_t i=0;i<n;i++){ Res& r=res[i]; if(!r.err.empty()){ fprintf(stderr,"format error in entry %lld: %s\n", nEntries+(ll)i+1, r.err.c_str()); exit(2); }
    if(firstKey.empty()) firstKey=r.ks;
    Info& I=table[r.ks];
    if(r.branch){ nBranchE++; bool have=false; for(int j=0;j<I.nbr;j++) if(I.br[j]==r.branch) have=true; if(!have){ if(I.nbr<3) I.br[I.nbr++]=(unsigned char)r.branch; else nBrDropped++; } }
    else if(r.nsym){ nSymE++; if(I.nsym<2){ memcpy(I.sym[I.nsym],r.sym,8); I.nsym++; } else nSymDropped++; }
    else if(r.pflag){ nPE++; if(r.leaf==9) nPInvalid++; else if(r.leaf==10) nPOpen++;
      else if(r.leaf==7){ nPB++; if(!I.leaf||I.leaf==4){ I.leaf=3; I.k=(unsigned char)r.k; I.N=r.N; I.W=0; memcpy(I.prec,r.prec,10); } }
      else { nPEx++; if(!I.leaf){ I.leaf=4; I.k=(unsigned char)r.k; I.N=0; I.W=0; memcpy(I.prec,r.prec,10); } } }
    else if(r.rflag){ nRE++; if(r.leaf==5) nRInvalid++; else if(r.leaf==6) nRAbove++; else if(!I.leaf||I.leaf==4){ I.leaf=2; I.k=(unsigned char)r.k; I.N=r.N; I.W=0; } }
    else if(r.leaf){ nWE++; if(r.leaf==2) nInvalid++; else if(r.leaf==3) nAbove++; else { if(I.leaf&&I.leaf!=4) nDupLeaf++; else { I.leaf=1; I.k=(unsigned char)r.k; I.N=r.N; I.W=r.W; I.sN=r.sN; I.sS=r.sS; } } } }
  nEntries+=n; batch.clear(); }
static ll nLeaf=0, nInner=0, nFail=0, nMissing=0, nStatedN=0, nStatedS=0, nReached=0, nSym=0, nCycle=0, nBadMap=0, nSelf=0, nTransient=0; static int maxDepth=0, maxKLeaf=0;
static LL bestNum=0, bestDen=1; static map<int,ll> leafByK, innerByK, leafByDepth, innerByDepth;
static inline bool closed(int st){ return st==1||st==2||st==4||st==6||st==7||st==8; }
static map<ll,ll> pbByNum; static ll nLeafPB=0, nLeafPE=0, nLeafPE0=0; static LL bestPNum=0, bestPDen=1; static map<int,ll> leafPBByDepth, leafPEByDepth; static FILE* exemptOut=nullptr;
static ll nLeafR=0; static LL bestRNum=0, bestRDen=1; static map<int,ll> leafRByDepth;
// the image of a node under g(a,b) = (L a, b + u.a + s); false if L is not a bijection of the directions
static bool applyMap(const vector<signed char>& c, const unsigned char* m, vector<signed char>& out){
  int Limg[64]; Limg[0]=0; for(int a=1;a<M;a++){ int y=0; for(int i=0;i<6;i++) if((a>>i)&1) y^=m[i]; Limg[a]=y; }
  unsigned long long seen=0; for(int a=1;a<M;a++){ if(Limg[a]<1||Limg[a]>63) return false; if((seen>>Limg[a])&1) return false; seen|=1ULL<<Limg[a]; }
  int u=m[6], s=m[7]; if(u>63||s>1) return false;
  out.assign(NL,-1);
  for(int a=1;a<M;a++) for(int b=0;b<2;b++){ int blk=c[2*(a-1)+b]; if(blk<0) continue; int b2=b^par(u&a)^s; out[2*(Limg[a]-1)+b2]=(signed char)blk; }
  return true; }
// status of a block string: 0 not evaluated, 1 closed by (D), 2 closed by (F), 3 not closed, 4 closed by (S), 5 being evaluated, 6 closed by (R), 7 closed by (P) verdict B, 8 exempt by (P) verdict E
static int closeNode(const vector<signed char>& c, int k, int depth){
  string ks=key(c); auto it=table.find(ks);
  if(it==table.end()){ nMissing++; nFail++; if(nMissing<=5) fprintf(stderr,"MISSING node at depth %d: %s\n",depth,ks.c_str()); Info I; I.st=3; table.emplace(ks,I); return 3; }
  int nbr, nsym; unsigned char br[3], sym[2][8];
  { Info& I=it->second; if(I.st==5){ nCycle++; return 3; } if(I.st) return I.st;
    if(!I.seen){ I.seen=1; nReached++; }
    if(I.leaf==2){ if(I.k!=k){ fprintf(stderr,"internal: number of blocks\n"); exit(3); }
      I.st=6; nLeafR++; leafRByDepth[depth]++; maxDepth=max(maxDepth,depth); if((LL)I.N*bestRDen > bestRNum*3){ bestRNum=I.N; bestRDen=3; }
      return 6; }
    if(I.leaf==3){ if(I.k!=k){ fprintf(stderr,"internal: number of blocks\n"); exit(3); }
      I.st=7; nLeafPB++; pbByNum[I.N]++; leafPBByDepth[depth]++; maxDepth=max(maxDepth,depth); if((LL)I.N*bestPDen > bestPNum*3 || nLeafPB==1){ bestPNum=I.N; bestPDen=3; }
      return 7; }
    if(I.leaf==4){ if(I.k!=k){ fprintf(stderr,"internal: number of blocks\n"); exit(3); }
      I.st=8; nLeafPE++; if(I.prec[9]==0) nLeafPE0++; leafPEByDepth[depth]++; maxDepth=max(maxDepth,depth);
      if(exemptOut){ char hh[7]; for(int i=0;i<6;i++) hh[i]= I.prec[3+i]==255? '?' : char('A'+I.prec[3+i]); hh[6]=0; fprintf(exemptOut,"%s %d %d %d %s %d\n",ks.c_str(),(int)I.prec[0],(int)I.prec[1],(int)I.prec[2],hh,(int)I.prec[9]); }
      return 8; }
    if(I.leaf){ if(I.k!=k){ fprintf(stderr,"internal: number of blocks\n"); exit(3); }
      I.st=1; nLeaf++; leafByK[k]++; leafByDepth[depth]++; maxKLeaf=max(maxKLeaf,k); maxDepth=max(maxDepth,depth); if(I.sN) nStatedN++; if(I.sS) nStatedS++;
      int K=1<<k; LL den=(LL)3*K*I.W, num=(LL)3360*den+(LL)80*I.N; if(num*bestDen > bestNum*den){ bestNum=num; bestDen=den; }
      return 1; }
    nbr=I.nbr; nsym=I.nsym; memcpy(br,I.br,3); memcpy(sym,I.sym,16); I.st=5; }      // copies: the table may grow below
  ll cyc0=nCycle;
  for(int si=0;si<nsym;si++){ vector<signed char> im; if(!applyMap(c,sym[si],im)){ nBadMap++; continue; }
    int kk; vector<signed char> cc=canon(im,&kk); if(kk!=k){ fprintf(stderr,"internal: image blocks\n"); exit(3); }
    if(key(cc)==ks){ nSelf++; continue; }
    int st=closeNode(cc,kk,depth); if(closed(st)){ table[ks].st=4; nSym++; return 4; } }
  for(int bi=0;bi<nbr;bi++){ int a=br[bi]; if(a<1||a>=M||c[2*(a-1)]>=0||c[2*(a-1)+1]>=0) continue;
    bool all=true; int nch=0;
    for(int i=0;i<=k;i++) for(int j=0;j<=k;j++){ if(i<k && j<k && i==j) continue;
      vector<signed char> ch=c; ch[2*(a-1)]= i<k? i : k; ch[2*(a-1)+1]= j<k? j : (i<k? k : k+1);
      int kk; vector<signed char> cc=canon(ch,&kk); nch++;
      int st=closeNode(cc,kk,depth+1); if(!closed(st)) all=false; }
    if(nch!=k*k+k+1){ fprintf(stderr,"child count\n"); exit(3); }
    if(all){ table[ks].st=2; nInner++; innerByK[k]++; innerByDepth[depth]++; return 2; } }
  if(nCycle!=cyc0){ table[ks].st=0; nTransient++; return 3; }     // a failure that may be due to a cycle is not remembered
  table[ks].st=3; nFail++; return 3; }static void pr128(LL v){ if(v==0){printf("0");return;} string s; while(v>0){ s.push_back('0'+(int)(v%10)); v/=10;} reverse(s.begin(),s.end()); printf("%s",s.c_str()); }
static LL g128(LL a, LL b){ while(b){ LL t=a%b; a=b; b=t;} return a; }
static ll nLines=0, nBytes=0;
static void readStream(FILE* fp){ vector<string> batch; string cur; char* buf=nullptr; size_t cap=0; ssize_t len;
  while((len=getline(&buf,&cap,fp))>=0){ nLines++; nBytes+=len; if(len>=5 && memcmp(buf,"NODE ",5)==0){ if(!cur.empty()){ batch.push_back(std::move(cur)); cur.clear(); if(batch.size()>=4096) flush(batch); } }
    else if(cur.empty()){ bool blank=true; for(ssize_t i=0;i<len;i++) if(buf[i]!='\n'&&buf[i]!=' ') blank=false; if(blank) continue; fprintf(stderr,"line %lld before the first NODE line\n",nLines); exit(2); }
    cur.append(buf,len); }
  if(!cur.empty()) batch.push_back(std::move(cur)); flush(batch); free(buf); }
int main(int argc,char**argv){
  if(argc==4 && string(argv[1])=="--rulep"){                    // test of the rule alone
    TP=atoll(argv[2]); TQ=atoll(argv[3]); if(TP<=0||TQ<=0) return 2; string line;
    while(getline(cin,line)){ istringstream ss(line); string s,h,sp,su,sv,sl,sf; if(!(ss>>s>>sp>>su>>sv>>h>>sl>>sf)){ printf("X\n"); continue; }
      int p,u,v,nl,nf; vector<signed char> b; if(!strictInt(sp,p)||!strictInt(su,u)||!strictInt(sv,v)||!strictInt(sl,nl)||!strictInt(sf,nf)||!fromStr(s,b)){ printf("X\n"); continue; }
      int k; vector<signed char> cb=canon(b,&k); PRes pr=checkP(s,cb,p,u,v,h,nl,nf); if(!pr.valid){ printf("X\n"); continue; }
      ll num=14175-20LL*pr.K;
      if((LL)num*(LL)TQ <= (LL)TP*3) printf("B %d\n",pr.K); else if(pr.nL==0 && (pr.nF==0 || (LL)14155*(LL)TQ <= (LL)TP*3)) printf("E %d\n",pr.K); else printf("N %d\n",pr.K); }
    return 0; }
  if(argc<4){ fprintf(stderr,"usage: treechk6 ROOTBLK P Q [FILE ...]   (no FILE: standard input)\n       treechk6 --rulep P Q < lines\n"); return 2; }
  TP=atoll(argv[2]); TQ=atoll(argv[3]); if(TP<=0||TQ<=0) return 2;
  vector<signed char> rb; if(!fromStr(argv[1],rb)){ fprintf(stderr,"bad root string\n"); return 2; } int rk; vector<signed char> rc=canon(rb,&rk);
  const char* ef=getenv("TREECHK_EXEMPT"); if(ef&&*ef){ exemptOut=fopen(ef,"w"); if(!exemptOut){ fprintf(stderr,"cannot write %s\n",ef); return 2; } }
  if(argc==4) readStream(stdin); else for(int i=4;i<argc;i++){ FILE* fp=fopen(argv[i],"rb"); if(!fp){ fprintf(stderr,"cannot open %s\n",argv[i]); return 2; } readStream(fp); fclose(fp); }
  printf("stream: %lld bytes, %lld lines, %lld NODE entries, %zu distinct block strings, entries with BRANCH %lld, with SYM %lld, with W %lld (invalid %lld, valid but above tau %lld, further valid entries for a block string already closed %lld), BRANCH directions dropped (more than three per block string) %lld, SYM maps dropped (more than two per block string) %lld\n",
    nBytes, nLines, nEntries, table.size(), nBranchE, nSymE, nWE, nInvalid, nAbove, nDupLeaf, nBrDropped, nSymDropped);
  size_t distinct=table.size();
  printf("root given on the command line: %d blocks; equal to the first NODE of the stream: %s\n", rk, key(rc)==firstKey?"yes":"no");
  int st=closeNode(rc,rk,0);
  if(exemptOut) fclose(exemptOut);
  bool rejected = (nPInvalid+nPOpen)>0;
  printf("tau = %lld/%lld\nroot closed: %s\n",TP,TQ,closed(st)?"YES":"NO");
  printf("inner nodes %lld, leaves %lld (distinct block strings reached), failed nodes %lld, children not found in the stream %lld\n", nInner,nLeaf,nFail,nMissing);
  printf("nodes closed by (R) %lld", nLeafR); if(nLeafR){ LL g=g128(bestRNum,bestRDen); printf("; largest (R) bound = "); pr128(bestRNum/g); printf("/"); pr128(bestRDen/g); printf("; by depth:"); for(auto& p: leafRByDepth) printf(" %d:%lld",p.first,p.second); } printf("\n");
  printf("entries with R %lld (invalid %lld, valid but above tau %lld)\n", nRE, nRInvalid, nRAbove);
  printf("nodes closed by (P) with verdict B (bounded) %lld", nLeafPB); if(nLeafPB){ LL g=g128(bestPNum,bestPDen); printf("; largest (P) bound = "); pr128(bestPNum/g); printf("/"); pr128(bestPDen/g); printf("; by bound:"); { bool first=true; for(auto it=pbByNum.rbegin(); it!=pbByNum.rend(); ++it){ ll nn=it->first, dd=3; if(nn%3==0){ nn/=3; dd=1; } if(dd==1) printf("%s %lld: %lld", first?"":",", nn, it->second); else printf("%s %lld/%lld: %lld", first?"":",", nn, dd, it->second); first=false; } } printf("; by depth:"); for(auto& p: leafPBByDepth) printf(" %d:%lld",p.first,p.second); } printf("\n");
  printf("nodes closed by (P) with verdict E (exempt leaves reached): n_E = %lld (top-complete, no free class label: %lld; with free class labels: %lld)", nLeafPE, nLeafPE0, nLeafPE-nLeafPE0); if(nLeafPE){ printf("; by depth:"); for(auto& p: leafPEByDepth) printf(" %d:%lld",p.first,p.second); } printf("\n");
  printf("entries with RULEP %lld (verdict B %lld, verdict E %lld, invalid record %lld, valid record but leaf not closed at tau %lld)\n", nPE, nPB, nPEx, nPInvalid, nPOpen);
  printf("nodes closed by (S) %lld; SYM maps that are not bijections %lld; SYM maps that fix their node %lld; references to a node whose closure was being evaluated (cycles) %lld; failures not remembered because of a cycle %lld\n", nSym, nBadMap, nSelf, nCycle, nTransient);
  printf("depth of the deepest leaf %d, largest number of blocks at a leaf %d\n", maxDepth, maxKLeaf);
  printf("leaves by depth:"); for(auto& p: leafByDepth) printf(" %d:%lld",p.first,p.second); printf("\ninner nodes by depth:"); for(auto& p: innerByDepth) printf(" %d:%lld",p.first,p.second);
  printf("\nleaves by number of blocks:"); for(auto& p: leafByK) printf(" %d:%lld",p.first,p.second); printf("\ninner nodes by number of blocks:"); for(auto& p: innerByK) printf(" %d:%lld",p.first,p.second); printf("\n");
  if(nLeaf){ LL g=g128(bestNum,bestDen); printf("largest leaf bound = "); pr128(bestNum/g); printf("/"); pr128(bestDen/g); printf(" ~ %.6f\n", (double)(bestNum/g)/(double)(bestDen/g)); }
  printf("leaves whose stated N differs from mine: %lld; whose stated sumPstar differs: %lld\n", nStatedN, nStatedS);
  printf("block strings of the stream used: %lld of %zu\n", nReached, distinct);
  printf("tree rejected because of a RULEP line that is invalid or does not close its leaf: %s\n", rejected?"YES":"NO");
  if(closed(st) && !rejected){
    if(nLeafPE==0) printf("STATEMENT (n_E = 0): every pair-free completion P of the root has 13440 H_6(P) <= %lld/%lld\n",TP,TQ);
    else printf("STATEMENT (n_E = %lld > 0): every pair-free completion P of the root with 13440 H_6(P) > %lld/%lld is 2-blind with a top for a plane of level 6\n",nLeafPE,TP,TQ); }
  else printf("STATEMENT: none (root not closed or tree rejected)\n");
  if(!closed(st)) return 1; return rejected?3:0; }
