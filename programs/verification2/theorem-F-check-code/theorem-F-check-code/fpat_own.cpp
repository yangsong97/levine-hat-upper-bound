// fpat_own.cpp -- Verifier 2.  Own enumeration of the cases of Theorem F (structure/theorem-F.md, version 1), written from the definitions;
// a generalisation of my epat_own.cpp (Theorem E): the first member is an argument.
//   fpat_own MODE PREFIX FIRST [SECOND]      MODE = T | D | Q | E | X
// FIRST: 62 characters, the first member on T_32 (label (a,b), a < 32, at index 2(a-1)+b; '.' = not placed).  For Theorem F: F_1 or F_2.
//   With FIRST = the reference pattern of Theorem E the modes T, D, Q, E must reproduce my lists ET, ED, EQ, EE (self-test).
// Labels of level 6: (a,b), a = 1..63, index 2(a-1)+b.  G_6 acts by (a,b) -> (La, b + u.a + s).  Hyperplane T_g = { a : a.g = 0 }.
// Second member on T_g, g = 1..31:
//   T  top-blind: plane (p,u,v) of the point space of T_g, six classes of 8 labels, a top pairs them into three blocks (1,240 planes x 8 tops);
//   D  kind D: the same with a free label l' = one of the 48 class labels, taken out of its home block;
//   Q  member of B*: system (p; f1,f2,f3; eps), table TAB -> blocks Y_0..Y_3 and the mixture labels (208,320 patterns);
//   E  kind E: direction d of T_g and bit c; the 30 classes {(a,b), (a+d, b+c)} carry an image of Q4* under G_4 (62 x 161,280 patterns);
//   X  an image of SECOND (62 characters, all placed; for Theorem F: F_1 or F_2) under G_5, transported to T_g by a fixed linear identification
//      of the directions of level 5 with the directions of T_g (another identification changes the image by an element of G_5, and all
//      elements of G_5 are taken): all 9,999,360 x 32 x 2 elements (B,t,e), (a,b) -> (Ba, b + a.t + e).
// Identification sigma: partial injection of the blocks of the second pattern into the blocks of the first (a block not in the domain is new).
// Consistent: a label placed by both patterns in first block j and second block i forces sigma(i) = j; Q: a mixture label of class c placed by
//   the first pattern in block j needs j = sigma(c) or j = sigma(c+2); D: if the free label l' is placed by the first pattern in block j, then
//   sigma(home) != j (otherwise left out, counted).  All extensions of the forced values to partial injections are taken.
// Node of a case: the labels of the first pattern in their blocks, the labels of the second pattern (without l') in sigma(i) or new blocks.
// Classes: orbits of the cases under the full stabiliser in G_6 of T_32 and the first pattern, computed here by brute force over G_5
//   (all B in GL(5,2), all t, e that map the first pattern to itself as a partition, unplaced labels to unplaced labels), times the 64 maps
//   that fix every label of T_32.  Every element is applied to every case; images with second hyperplane T_h, h >= 32, are skipped; every
//   image with h < 32 must be a listed case.
// Output: PREFIX.cases (g l' node marked), PREFIX.reps (class size g l' node marked), PREFIX.members (class g l' node);
//   mode X also PREFIX.elems (g node c0 c1 c2 c3 c4 t e: one element of G_5 that produces the second member of the case, B by its columns;
//   and the five basis directions of the identification of level 5 with T_g).  Summary on stderr.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned __int128 u128;
static inline int par(unsigned v){ return __builtin_parity(v); }
static inline u128 bit(int i){ return (u128)1<<i; }
static inline bool has(u128 m, int i){ return (m>>i)&1; }
static const char* QSTAR="010123020404030515150525454535";
static const char DG[]="0123456789abcdefghijklmnopqrstuvwxyz";
static string canonStr(const signed char* blk){ string s(126,'.'); int mp[64]; for(int i=0;i<64;i++) mp[i]=-1; int k=0;
  for(int i=0;i<126;i++){ if(blk[i]<0) continue; if(mp[(int)blk[i]]<0) mp[(int)blk[i]]=k++; s[i]=DG[mp[(int)blk[i]]]; } return s; }
static string canonMarked(const signed char* blk, const bool* mk){ string s(126,'.'); int mp[64]; for(int i=0;i<64;i++) mp[i]=-1; int k=0;
  for(int i=0;i<126;i++){ if(blk[i]<0) continue; if(mp[(int)blk[i]]<0) mp[(int)blk[i]]=k++; s[i]= mk[i]? (char)('A'+mp[(int)blk[i]]) : DG[mp[(int)blk[i]]]; } return s; }
static string rgs30(const int* blk){ int mp[64]; for(int i=0;i<64;i++) mp[i]=-1; int k=0; string s(30,'?'); for(int i=0;i<30;i++){ if(mp[blk[i]]<0) mp[blk[i]]=k++; s[i]=char('0'+mp[blk[i]]); } return s; }
struct Rec { int g; int lp; int freeByFirst; string node, marked; array<signed char,7> h; };
struct GEl { int perm[126]; int gmap[64]; };
struct Cnt { long long nPat=0, nSurv=0, nOmit=0, nFreeByFirst=0, nTriples=0; };
struct Hit { int g; array<signed char,62> S; array<signed char,7> h; };
int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage: fpat_own T|D|Q|E|X PREFIX FIRST [SECOND]\n"); return 2; }
  string mode=argv[1], prefix=argv[2], first=argv[3], second= argc>4? argv[4] : "";
  if(mode!="T"&&mode!="D"&&mode!="Q"&&mode!="E"&&mode!="X") return 2;
  if(first.size()!=62 || (mode=="X" && second.size()!=62)){ fprintf(stderr,"patterns must have 62 characters\n"); return 2; }
  // ---- first pattern
  signed char blkF[126]; memset(blkF,-1,sizeof blkF); u128 A[8]={0,0,0,0,0,0,0,0}; int NF=0;
  { int mp[256]; for(int i=0;i<256;i++) mp[i]=-1;
    for(int i=0;i<62;i++){ unsigned char ch=first[i]; if(ch=='.') continue; if(mp[ch]<0){ if(NF==8){ fprintf(stderr,"more than 8 blocks\n"); return 2; } mp[ch]=NF++; } blkF[i]=(signed char)mp[ch]; A[mp[ch]]|=bit(i); } }
  int sec[62]; int NS=0;
  if(mode=="X"){ int mp[256]; for(int i=0;i<256;i++) mp[i]=-1;
    for(int i=0;i<62;i++){ unsigned char ch=second[i]; if(ch=='.'){ fprintf(stderr,"SECOND must be completely placed\n"); return 2; } if(mp[ch]<0){ if(NS==8) return 2; mp[ch]=NS++; } sec[i]=mp[ch]; } }
  // ---- orbit of Q4* under G_4
  vector<array<unsigned char,30>> IMG;
  if(mode=="E"){ int q[30]; for(int i=0;i<30;i++) q[i]=QSTAR[i]-'0'; set<string> orbit; long ng=0;
    for(int c0=1;c0<16;c0++) for(int c1=1;c1<16;c1++) for(int c2=1;c2<16;c2++) for(int c3=1;c3<16;c3++){
      int img[16]; bool ok=true; img[0]=0; for(int a=1;a<16;a++){ img[a]=((a&1)?c0:0)^((a&2)?c1:0)^((a&4)?c2:0)^((a&8)?c3:0); if(!img[a]){ ok=false; break; } }
      if(!ok) continue; { int seen=0; for(int a=1;a<16;a++){ if(seen>>img[a]&1){ ok=false; break; } seen|=1<<img[a]; } } if(!ok) continue;
      for(int u=0;u<16;u++) for(int s=0;s<2;s++){ int im[30]; for(int a=1;a<16;a++) for(int b=0;b<2;b++) im[2*(img[a]-1)+(b^par(u&a)^s)]=q[2*(a-1)+b]; orbit.insert(rgs30(im)); ng++; } }
    if(ng!=645120||orbit.size()!=161280){ fprintf(stderr,"orbit of Q4*: %ld maps, %zu images\n", ng, orbit.size()); return 1; }
    for(auto& s: orbit){ array<unsigned char,30> x; for(int i=0;i<30;i++) x[i]=(unsigned char)(s[i]-'0'); IMG.push_back(x); } }
  // ---- stabiliser of (T_32, first pattern) in G_6
  vector<GEl> H; size_t nS5=0; long long nGL=0;
  { vector<array<int,34>> S5;   // img5[0..31], u, e
    #pragma omp parallel for schedule(dynamic,1) reduction(+:nGL)
    for(int c0=1;c0<32;c0++){ vector<array<int,34>> loc;
      for(int c1=1;c1<32;c1++) for(int c2=1;c2<32;c2++) for(int c3=1;c3<32;c3++) for(int c4=1;c4<32;c4++){
      int img[32]; unsigned seen=1; bool ok=true; img[0]=0;
      for(int a=1;a<32&&ok;a++){ img[a]=((a&1)?c0:0)^((a&2)?c1:0)^((a&4)?c2:0)^((a&8)?c3:0)^((a&16)?c4:0); if(seen>>img[a]&1) ok=false; seen|=1u<<img[a]; }
      if(!ok) continue; nGL++;
      for(int u=0;u<32;u++) for(int e=0;e<2;e++){ int mp[8], rv[8]; for(int j=0;j<8;j++) mp[j]=rv[j]=-1; bool good=true;
        for(int a=1;a<32&&good;a++){ for(int b=0;b<2;b++){ int j=blkF[2*(a-1)+b]; int j2=blkF[2*(img[a]-1)+(b^par(u&a)^e)];
            if(j<0){ if(j2>=0){ good=false; break; } continue; } if(j2<0){ good=false; break; }
            if(mp[j]<0&&rv[j2]<0){ mp[j]=j2; rv[j2]=j; } else if(mp[j]!=j2||rv[j2]!=j){ good=false; break; } } }
        if(good){ array<int,34> r; for(int a=0;a<32;a++) r[a]=img[a]; r[32]=u; r[33]=e; loc.push_back(r); } } }
      #pragma omp critical(s5)
      for(auto& r: loc) S5.push_back(r); }
    if(nGL!=9999360){ fprintf(stderr,"GL(5,2): %lld\n", nGL); return 1; }
    sort(S5.begin(),S5.end()); nS5=S5.size();
    for(auto& r: S5) for(int w=0;w<32;w++) for(int s=0;s<2;s++){ GEl E; int L6[64];
      for(int a=0;a<64;a++) L6[a]=r[a&31]^((a&32)?(32^w):0);
      for(int a=1;a<64;a++) for(int b=0;b<2;b++) E.perm[2*(a-1)+b]=2*(L6[a]-1)+(b^par(r[32]&(a&31))^((a&32)?s:0)^r[33]);
      { bool seen[126]; memset(seen,0,sizeof seen); for(int i=0;i<126;i++){ if(seen[E.perm[i]]){ fprintf(stderr,"not a permutation\n"); return 1; } seen[E.perm[i]]=true; } }
      E.gmap[0]=0; for(int g=1;g<64;g++){ int h=-1; for(int g2=1;g2<64;g2++){ bool ok=true; for(int a=1;a<64&&ok;a++) if(!par(a&g) && par(L6[a]&g2)) ok=false; if(ok){ if(h>=0){ fprintf(stderr,"gmap\n"); return 1; } h=g2; } } if(h<0){ fprintf(stderr,"gmap none\n"); return 1; } E.gmap[g]=h; }
      if(E.gmap[32]!=32){ fprintf(stderr,"T_32 moved\n"); return 1; }
      H.push_back(E); } }
  fprintf(stderr,"mode %s: first pattern with %d blocks, %d placed labels; stabiliser of the first pattern in G_5: %zu; in G_6 (with T_32): %zu\n", mode.c_str(), NF, (int)count_if(blkF,blkF+62,[](signed char x){return x>=0;}), nS5, H.size());
  // ---- tops
  vector<array<array<int,2>,3>> TOPS;
  for(int a=1;a<6;a++){ vector<int> rest; for(int x=1;x<6;x++) if(x!=a) rest.push_back(x);
    for(int k=1;k<4;k++){ int b0=rest[0], b1=rest[k]; vector<int> r2; for(int x: rest) if(x!=b0&&x!=b1) r2.push_back(x);
      array<array<int,2>,3> m={{{0,a},{b0,b1},{r2[0],r2[1]}}}; bool ok=true; for(auto& pr: m) if(pr[0]/2==pr[1]/2) ok=false; if(ok) TOPS.push_back(m); } }
  if(TOPS.size()!=8){ fprintf(stderr,"tops %zu\n", TOPS.size()); return 1; }
  static const int TAB[8][2]={{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};
  // ---- the cases of one second pattern
  vector<vector<Rec>> recs(32); vector<Cnt> cnt(32);
  auto emitFor=[&](int g, vector<Rec>& out, Cnt& cn, int nb, const u128* Bin, int lp, int homeLp, const u128* Mx, const signed char* hh){
    u128 B[8]; for(int i=0;i<nb;i++) B[i]=Bin[i]; if(lp>=0) B[homeLp]&=~bit(lp);
    int forced[8]; unsigned used=0;
    for(int i=0;i<nb;i++){ forced[i]=-1; for(int j=0;j<NF;j++) if(A[j]&B[i]){ if(forced[i]>=0) return; forced[i]=j; }
      if(forced[i]>=0){ if(used>>forced[i]&1) return; used|=1u<<forced[i]; } }
    cn.nSurv++;
    int lpIn=-1; if(lp>=0) for(int j=0;j<NF;j++) if(has(A[j],lp)) lpIn=j;
    unsigned mixJ[2]={0,0}; if(Mx) for(int c=0;c<2;c++) for(int j=0;j<NF;j++) if(Mx[c]&A[j]) mixJ[c]|=1u<<j;
    int s[8];
    auto rec=[&](auto&& self, int i, unsigned usedm)->void{
      if(i==nb){
        if(Mx) for(int c=0;c<2;c++) for(int j=0;j<NF;j++) if(mixJ[c]>>j&1){ if(s[c]!=j && s[c+2]!=j) return; }
        int fbf=0; if(lpIn>=0){ if(s[homeLp]==lpIn){ cn.nOmit++; return; } cn.nFreeByFirst++; fbf=1; }
        signed char blk[126]; memcpy(blk,blkF,126); int nbk=NF; int bn[8]; for(int k=0;k<nb;k++) bn[k]= s[k]>=0? s[k] : nbk++;
        for(int k=0;k<nb;k++) for(int i2=0;i2<126;i2++) if(has(B[k],i2)){ if(blk[i2]>=0 && blk[i2]!=bn[k]){ fprintf(stderr,"clash\n"); exit(1); } blk[i2]=(signed char)bn[k]; }
        Rec r; r.g=g; r.lp=lp; r.freeByFirst=fbf; r.node=canonStr(blk); for(int k=0;k<7;k++) r.h[k]= hh? hh[k] : (signed char)-1;
        if(lp>=0 && !fbf){ signed char pb[126]; memcpy(pb,blk,126); bool mk[126]; memset(mk,0,sizeof mk); pb[lp]=(signed char)bn[homeLp]; mk[lp]=true; r.marked=canonMarked(pb,mk); } else r.marked=r.node;
        out.push_back(r); cn.nTriples++; return; }
      if(forced[i]>=0){ s[i]=forced[i]; self(self,i+1,usedm); return; }
      s[i]=-1; self(self,i+1,usedm);
      for(int j=0;j<NF;j++) if(!(usedm>>j&1)){ s[i]=j; self(self,i+1,usedm|(1u<<j)); } };
    rec(rec,0,used); };
  int PHI[32][32]; int PHIB[32][5];
  for(int g=1;g<32;g++){ vector<char> span(64,0); span[0]=1; int nb=0;
    for(int a=1;a<64&&nb<5;a++){ if(par(a&g)||span[a]) continue; PHIB[g][nb++]=a; vector<int> add; for(int x=0;x<64;x++) if(span[x]) add.push_back(x^a); for(int x: add) span[x]=1; }
    if(nb!=5){ fprintf(stderr,"basis\n"); return 1; }
    for(int a5=0;a5<32;a5++){ int y=0; for(int i=0;i<5;i++) if(a5>>i&1) y^=PHIB[g][i]; PHI[g][a5]=y; } }
  if(mode!="X"){
  #pragma omp parallel for schedule(dynamic,1)
  for(int g=1;g<32;g++){ int lb=g&-g; vector<int> reps; for(int v=0;v<64;v++) if(!(v&lb)) reps.push_back(v);
    vector<Rec>& out=recs[g]; Cnt& cn=cnt[g];
    auto emit=[&](int nb, const u128* Bin, int lp, int homeLp, const u128* Mx){ emitFor(g,out,cn,nb,Bin,lp,homeLp,Mx,nullptr); };
    if(mode=="T"||mode=="D"){
      set<array<u128,6>> seenPl;
      for(int p: reps) for(int u: reps){ if(!u) continue; for(int v: reps){ if(!v||v==u) continue;
        u128 C[6]={0,0,0,0,0,0};
        for(int a=1;a<64;a++){ if(par(a&g)) continue; int al=par(a&u), be=par(a&v); if(!al&&!be) continue; int t= (al&&!be)?0 : (!al&&be)?1 : 2; for(int b=0;b<2;b++) C[2*t+(par(a&p)^b)]|=bit(2*(a-1)+b); }
        array<u128,6> key; for(int k=0;k<6;k++) key[k]=C[k]; sort(key.begin(),key.end()); if(!seenPl.insert(key).second) continue;
        vector<int> secLabels; u128 allSec=0; for(int k=0;k<6;k++) allSec|=C[k]; for(int i=0;i<126;i++) if(has(allSec,i)) secLabels.push_back(i);
        if(secLabels.size()!=48){ fprintf(stderr,"class labels\n"); exit(1); }
        for(size_t ti=0;ti<TOPS.size();ti++){ u128 X[3]; for(int i=0;i<3;i++) X[i]=C[TOPS[ti][i][0]]|C[TOPS[ti][i][1]];
          if(mode=="T"){ cn.nPat++; emit(3,X,-1,-1,nullptr); }
          else for(int lp: secLabels){ int home=-1; for(int i=0;i<3;i++) if(has(X[i],lp)) home=i; cn.nPat++; emit(3,X,lp,home,nullptr); } } } }
      if(seenPl.size()!=1240){ fprintf(stderr,"planes %zu for g=%d\n", seenPl.size(), g); exit(1); } }
    else if(mode=="Q"){
      struct Pat { u128 Y[4], M[2]; }; map<array<u128,4>,int> idx; vector<Pat> pats; long long nsys=0, clash=0;
      auto rule=[](const Pat& x){ array<u128,3> r0={x.M[0],min(x.Y[0],x.Y[2]),max(x.Y[0],x.Y[2])}, r1={x.M[1],min(x.Y[1],x.Y[3]),max(x.Y[1],x.Y[3])}; if(r1<r0) swap(r0,r1); return make_pair(r0,r1); };
      for(int p: reps) for(int f1: reps){ if(!f1) continue; for(int f2: reps){ if(!f2||f2==f1) continue; for(int f3: reps){ if(!f3||f3==f1||f3==f2||f3==(f1^f2)) continue;
        for(int eps=0;eps<2;eps++){ nsys++; Pat q; memset(&q,0,sizeof q);
          for(int a=1;a<64;a++){ if(par(a&g)) continue; for(int b=0;b<2;b++){ int al=par(a&f1)+2*par(a&f2)+4*par(a&f3), c=par(a&p)^b^eps; int t=TAB[al][c]; if(t==-1) continue; if(t==-2) q.M[c]|=bit(2*(a-1)+b); else q.Y[t]|=bit(2*(a-1)+b); } }
          array<u128,4> key={q.Y[0],q.Y[1],q.Y[2],q.Y[3]}; sort(key.begin(),key.end()); auto it=idx.find(key);
          if(it==idx.end()){ idx[key]=pats.size(); pats.push_back(q); } else if(rule(pats[it->second])!=rule(q)) clash++; } } } }
      if(nsys!=1666560||pats.size()!=208320||clash){ fprintf(stderr,"g=%d: systems %lld, patterns %zu, clashes %lld\n", g, nsys, pats.size(), clash); exit(1); }
      for(auto& q: pats){ cn.nPat++; emit(4,q.Y,-1,-1,q.M); } }
    else {
      for(int d=1;d<64;d++){ if(par(d&g)) continue; for(int c=0;c<2;c++){
        int sc[4]; int ns=0; vector<char> span(64,0); span[0]=span[d]=1;
        for(int a=1;a<64&&ns<4;a++){ if(par(a&g)||span[a]) continue; sc[ns++]=a; vector<int> add; for(int x=0;x<64;x++) if(span[x]) add.push_back(x^a); for(int x: add) span[x]=1; }
        if(ns!=4){ fprintf(stderr,"section\n"); exit(1); }
        u128 CM[30]; unsigned fj[30]; u128 cover=0;
        for(int a4=1;a4<16;a4++){ int a=0; for(int i=0;i<4;i++) if(a4>>i&1) a^=sc[i]; for(int b4=0;b4<2;b4++){ int k=2*(a4-1)+b4; int l1=2*(a-1)+b4, l2=2*((a^d)-1)+(b4^c);
            CM[k]=bit(l1)|bit(l2); cover|=CM[k]; fj[k]= (blkF[l1]>=0? 1u<<blkF[l1] : 0) | (blkF[l2]>=0? 1u<<blkF[l2] : 0); } }
        { int c2=0; for(int i=0;i<126;i++) if(has(cover,i)){ c2++; int a=i/2+1; if(par(a&g)||a==d){ fprintf(stderr,"cover\n"); exit(1); } } if(c2!=60){ fprintf(stderr,"cover count\n"); exit(1); } }
        for(const auto& q: IMG){ cn.nPat++; unsigned m[6]={0,0,0,0,0,0}; for(int k=0;k<30;k++) m[q[k]]|=fj[k];
          unsigned all=0; int pc=0; bool ok=true; for(int i=0;i<6;i++){ int c1=__builtin_popcount(m[i]); if(c1>1){ ok=false; break; } pc+=c1; all|=m[i]; }
          if(!ok || __builtin_popcount(all)!=pc) continue;
          u128 B[6]={0,0,0,0,0,0}; for(int k=0;k<30;k++) B[q[k]]|=CM[k]; emit(6,B,-1,-1,nullptr); } } } }
  } }
  else {
    // ---- mode X: all images of SECOND under G_5
    int nCom[32]; static unsigned char comI[32][62]; static signed char comF[32][62]; static unsigned char all6[32][62];
    for(int g=1;g<32;g++){ nCom[g]=0; for(int a5=1;a5<32;a5++) for(int b=0;b<2;b++){ int i5=2*(a5-1)+b, i6=2*(PHI[g][a5]-1)+b; all6[g][i5]=(unsigned char)i6;
        if(blkF[i6]>=0){ comI[g][nCom[g]]=(unsigned char)i5; comF[g][nCom[g]]=blkF[i6]; nCom[g]++; } } }
    vector<Hit> hits; long long nEl=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:nEl)
    for(int c0=1;c0<32;c0++){ vector<Hit> loc;
      for(int c1=1;c1<32;c1++) for(int c2=1;c2<32;c2++) for(int c3=1;c3<32;c3++) for(int c4=1;c4<32;c4++){
        int img[32]; unsigned seen=1; bool ok=true; img[0]=0;
        for(int a=1;a<32&&ok;a++){ img[a]=((a&1)?c0:0)^((a&2)?c1:0)^((a&4)?c2:0)^((a&8)?c3:0)^((a&16)?c4:0); if(seen>>img[a]&1) ok=false; seen|=1u<<img[a]; }
        if(!ok) continue;
        for(int t=0;t<32;t++) for(int e=0;e<2;e++){ nEl++;
          signed char S[62]; for(int a=1;a<32;a++){ int fl=par(a&t)^e; int base=2*(img[a]-1); S[base+fl]=(signed char)sec[2*(a-1)]; S[base+(fl^1)]=(signed char)sec[2*(a-1)+1]; }
          for(int g=1;g<32;g++){ signed char m1[8], m2[8]; memset(m1,-1,8); memset(m2,-1,8); bool good=true; const unsigned char* ci=comI[g]; const signed char* cf=comF[g];
            for(int k=0;k<nCom[g];k++){ int s=S[ci[k]], f=cf[k]; if(m1[s]<0&&m2[f]<0){ m1[s]=(signed char)f; m2[f]=(signed char)s; } else if(m1[s]!=f||m2[f]!=s){ good=false; break; } }
            if(good){ Hit h; h.g=g; for(int i=0;i<62;i++) h.S[i]=S[i]; h.h={ (signed char)c0,(signed char)c1,(signed char)c2,(signed char)c3,(signed char)c4,(signed char)t,(signed char)e }; loc.push_back(h); } } } }
      #pragma omp critical(hits)
      for(auto& h: loc) hits.push_back(h); }
    if(nEl!=639959040LL){ fprintf(stderr,"elements of G_5: %lld\n", nEl); return 1; }
    // distinct (g, image as a partition)
    map<pair<int,string>,Hit> dh; 
    for(auto& h: hits){ int mp[8]; for(int i=0;i<8;i++) mp[i]=-1; int k=0; string s(62,'?'); for(int i=0;i<62;i++){ if(mp[(int)h.S[i]]<0) mp[(int)h.S[i]]=k++; s[i]=char('0'+mp[(int)h.S[i]]); }
      auto key=make_pair(h.g,s); auto it=dh.find(key); if(it==dh.end()) dh[key]=h; else if(h.h<it->second.h) it->second=h; }
    map<long long,long long> mult; { map<pair<int,string>,long long> c; for(auto& h: hits){ int mp[8]; for(int i=0;i<8;i++) mp[i]=-1; int k=0; string s(62,'?'); for(int i=0;i<62;i++){ if(mp[(int)h.S[i]]<0) mp[(int)h.S[i]]=k++; s[i]=char('0'+mp[(int)h.S[i]]); } c[make_pair(h.g,s)]++; } for(auto& kv: c) mult[kv.second]++; }
    fprintf(stderr,"mode X: elements of G_5 %lld, times 31 hyperplanes; (element, g) that agree with the first member on the common labels: %zu; distinct (g, image): %zu; multiplicities (hits per image: images):", nEl, hits.size(), dh.size());
    for(auto& kv: mult) fprintf(stderr," %lld: %lld", kv.first, kv.second); fprintf(stderr,"\n");
    for(int g=1;g<32;g++) cnt[g].nPat=nEl;
    for(auto& kv: dh){ const Hit& h=kv.second; int g=h.g; u128 B[8]={0,0,0,0,0,0,0,0}; for(int i=0;i<62;i++) B[(int)h.S[i]]|=bit(all6[g][i]); emitFor(g,recs[g],cnt[g],NS,B,-1,-1,nullptr,h.h.data()); }
  }
  long long nPat=0, nOmit=0, nFreeByFirst=0, nSurv=0, nTriples=0; for(int g=1;g<32;g++){ nPat+=cnt[g].nPat; nOmit+=cnt[g].nOmit; nFreeByFirst+=cnt[g].nFreeByFirst; nSurv+=cnt[g].nSurv; nTriples+=cnt[g].nTriples; }
  vector<Rec> cases; for(int g=1;g<32;g++){ for(auto& r: recs[g]) cases.push_back(std::move(r)); }
  sort(cases.begin(),cases.end(),[](const Rec& x,const Rec& y){ return tie(x.g,x.node,x.lp)<tie(y.g,y.node,y.lp); });
  size_t NT=cases.size();
  vector<Rec> dc; long long dupTriples=0; for(size_t k=0;k<NT;k++){ if(!dc.empty() && dc.back().g==cases[k].g && dc.back().node==cases[k].node && dc.back().lp==cases[k].lp){ dupTriples++; continue; } dc.push_back(cases[k]); }
  size_t NC=dc.size(); long long sameGNode=0; for(size_t k=1;k<NC;k++) if(dc[k].g==dc[k-1].g && dc[k].node==dc[k-1].node) sameGNode++;
  fprintf(stderr,"second patterns tested %lld; with consistent forced identifications %lld; consistent (pattern, sigma) %lld; left out (free label placed by the first pattern in the block identified with its home block): %lld; free label placed by the first pattern in another block: %lld\n", nPat, nSurv, nTriples, nOmit, nFreeByFirst);
  fprintf(stderr,"cases = distinct (g, l', node): %zu ((pattern, sigma) that repeat a case: %lld; cases with the same (g, node) and different l': %lld)\n", NC, dupTriples, sameGNode);
  fprintf(stderr,"per g:"); { map<int,long long> pg; for(auto& r: dc) pg[r.g]++; for(auto& kv: pg) fprintf(stderr," %d:%lld", kv.first, kv.second); } fprintf(stderr,"\n");
  { map<pair<int,int>,long long> hs; long long lpPlaced=0, lpIn32=0;
    for(auto& r: dc){ int np=0; set<char> bl; for(char ch: r.node) if(ch!='.'){ np++; bl.insert(ch); } hs[{np,(int)bl.size()}]++; if(r.lp>=0 && r.node[r.lp]!='.') lpPlaced++; if(r.lp>=0 && r.lp<62) lpIn32++; }
    fprintf(stderr,"by (placed labels, blocks):"); for(auto& kv: hs) fprintf(stderr," (%d,%d): %lld", kv.first.first, kv.first.second, kv.second);
    fprintf(stderr,"\ncases in which the node places the free label: %lld; cases in which the free label lies in T_32: %lld\n", lpPlaced, lpIn32); }
  { FILE* f=fopen((prefix+".cases").c_str(),"w"); for(auto& r: dc) fprintf(f,"%d %d %s %s\n", r.g, r.lp, r.node.c_str(), r.marked.c_str()); fclose(f); }
  if(mode=="X"){ FILE* f=fopen((prefix+".elems").c_str(),"w"); for(auto& r: dc) fprintf(f,"%d %s %d %d %d %d %d %d %d %d %d %d %d %d\n", r.g, r.node.c_str(), r.h[0],r.h[1],r.h[2],r.h[3],r.h[4],r.h[5],r.h[6], PHIB[r.g][0],PHIB[r.g][1],PHIB[r.g][2],PHIB[r.g][3],PHIB[r.g][4]); fclose(f); }
  // ---- classes
  map<tuple<int,int,string>,int> idx; for(size_t k=0;k<NC;k++) idx[make_tuple(dc[k].g,dc[k].lp,dc[k].node)]=(int)k;
  vector<int> par_(NC); iota(par_.begin(),par_.end(),0); function<int(int)> find=[&](int x){ while(par_[x]!=x){ par_[x]=par_[par_[x]]; x=par_[x]; } return x; };
  long long notFound=0, images=0, skipped=0; vector<long long> stab(NC,0);
  #pragma omp parallel for schedule(dynamic,16) reduction(+:notFound,images,skipped)
  for(size_t k=0;k<NC;k++){ signed char blk[126], im[126]; for(int i=0;i<126;i++){ char ch=dc[k].node[i]; blk[i]= ch=='.'? -1 : (ch<='9'? ch-'0' : ch-'a'+10); }
    for(auto& E: H){ int h=E.gmap[dc[k].g]; if(h>=32){ skipped++; continue; } for(int i=0;i<126;i++) im[E.perm[i]]=blk[i]; string s=canonStr(im); int lp2= dc[k].lp>=0? E.perm[dc[k].lp] : -1; images++;
      auto it=idx.find(make_tuple(h,lp2,s)); if(it==idx.end()){ notFound++; continue; } if(it->second==(int)k) stab[k]++;
      #pragma omp critical(uf)
      { int a=find((int)k), b=find(it->second); if(a!=b) par_[a]=b; } } }
  map<int,vector<int>> cls; for(size_t k=0;k<NC;k++) cls[find((int)k)].push_back((int)k);
  fprintf(stderr,"stabiliser elements applied: images with second hyperplane below 32: %lld (skipped, hyperplane 32 or above: %lld); images that are not a listed case: %lld; classes: %zu\n", images, skipped, notFound, cls.size());
  { vector<pair<int,vector<int>>> ordered; for(auto& kv: cls) ordered.push_back({kv.second[0],kv.second}); sort(ordered.begin(),ordered.end());
    FILE* f=fopen((prefix+".reps").c_str(),"w"); FILE* fm=fopen((prefix+".members").c_str(),"w"); map<long long,int> hs; int ci=0;
    for(auto& kv: ordered){ int k=kv.first; long long sz=kv.second.size(); hs[sz]++;
      fprintf(f,"%d %lld %d %d %s %s\n", ci, sz, dc[k].g, dc[k].lp, dc[k].node.c_str(), dc[k].marked.c_str()); for(int x: kv.second) fprintf(fm,"%d %d %d %s\n", ci, dc[x].g, dc[x].lp, dc[x].node.c_str()); ci++; }
    fclose(f); fclose(fm);
    fprintf(stderr,"class sizes (size: number of classes):"); for(auto& kv: hs) fprintf(stderr," %lld: %d", kv.first, kv.second); fprintf(stderr,"\n"); }
  return 0; }
