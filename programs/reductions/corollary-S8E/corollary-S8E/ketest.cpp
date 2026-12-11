// ketest.cpp : kdtest.cpp extended by the test "kind E" (structure/new-kind-4724.md, Section 2), written from the definition only:
//   a partition Q of level 5 is of KIND E if there are an affine hyperplane Pi = {x : n.x = c} of the point space F_2^5 and an affine bijection
//   iota : F_2^4 -> Pi such that the 60 labels that are not constant on Pi lie in six different blocks of Q as Q_4^* says: the label l = (a,b),
//   a != n, restricted to Pi and read through iota, is a label l' = (a',b') of level 4 (the function y -> (-1)^(a'.y+b')), and there is a bijection
//   beta from the six blocks of Q_4^* = 010123020404030515150525454535 (label (a',b') at index 2(a'-1)+b') to six different blocks of Q with
//   block_Q(l) = beta(block_{Q_4^*}(l')) for all 60 labels.  The two labels of n are not tested.  (Two labels with the same restriction to Pi,
//   (a,b) and (a+n,b+c), get the same l', so Q is 4-blind for Pi.)  Per hyperplane (62 of them) the program fixes one identification iota_0 and
//   runs over all 322,560 = 20160 * 16 affine maps of F_2^4 (linear part A in GL(4,2), translation q): l' -> (A a', b' + q.a'); it counts the
//   hyperplanes with at least one map.  The same search with the sign of every label changed (b' + 1; the global swap, which is an element of G_5
//   but not an affine map of the points) is reported separately as kindE_swapped; at start the program tests whether Q_4^* with all signs changed
//   is an affine image of Q_4^* (then the two counts agree for every partition and kind E is invariant under G_5 as defined).
//   The property tested for the file is (QBDE): every partition is top-blind, or passes the Q-bar test, or is of kind D, or is of kind E
//   (kind E counted in either form; a partition that is E only in the swapped form is flagged in the totals).
//   Everything else is as in kdtest.cpp (below: its header, with "kdtest" read as "ketest").
// kdtest.cpp : qbtest.cpp extended by the test "kind D" (structure/universal-nodes-D.md, Section 1), written from the definitions only:
//   a partition of level 5 is of KIND D for (plane, top, l), l a class label of the plane, if (D1) for each pair of the top its labels other than l
//   lie in one block, and the three blocks are different (47 class labels placed as the top says), and (D2) l does not lie in its home block (the
//   block of the 15 other labels of its pair).  Per plane this means: five classes lie in one block each, the sixth has 7 labels in one block and
//   one label l elsewhere, and the six blocks (for the sixth class: the block of its 7 labels) form a top.
//   The property tested for the file is (QBD): every partition is top-blind, or passes the Q-bar test, or is of kind D.
//   Everything else is as in qbtest.cpp (below: its header, with "qbtest" read as "kdtest" and (QB) as (QBD)).
// qbtest.cpp : the test (QB) of Corollary S6 (d6-shallow-addenda.md, Section 4.11), written from the definitions of that file only.
//   build: g++ -O2 -std=c++17 -o qbtest qbtest.cpp          usage: ./qbtest FILE > LOG ; echo $?
//   Input: one partition per line; lines that are empty or begin with '#' are skipped; on every other line the FIRST token that consists of exactly
//   62 characters over 0-9a-z is the partition of the 62 labels of level 5 (label (a,b), a = 1..31, b = 0,1, at index 2(a-1)+b; the character is the
//   name of the block), so a line may begin with the partition or with an identifier followed by it.  A line without such a token is MALFORMED and
//   makes the test fail.
//   For every partition: (TB) the number of pairs (plane, top) for which it is top-blind (Section 4.9: 1,240 planes; the six classes
//   C_{alpha beta gamma}, alpha = a.u, beta = a.v, gamma = a.p + b, each in one block; two classes in one block iff they are a pair of a top, i.e.
//   exactly three blocks, each holding two classes of different types (alpha,beta));  (QB) the number of systems kappa = (p; f1,f2,f3; eps)
//   (1,666,560 systems) for which (i) the 12 labels of Y_j lie in one block B_j, (ii) B_0..B_3 are different, (iii) every mixture label (alpha = 2)
//   with c = 0 lies in B_0 or B_2 and with c = 1 in B_1 or B_3; alpha = (a.f1) + 2(a.f2) + 4(a.f3), c = a.p + b + eps; and the number of different
//   patterns {Y_0,..,Y_3} (as label sets) among these systems.  Also counted: systems with (i),(ii) but not (iii).
//   Output: one line per partition; totals.  Exit code 0 iff no line is malformed and every partition is top-blind or passes the Q-bar test
//   (the property (QB) for the file); 1 otherwise; 2 on a usage or internal error.  A partition that is not pair-free is reported (pairfree=0) and counted.
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <set>
#include <array>
#include <vector>
#include <string>
#include <algorithm>
static inline int par(int v){ return __builtin_parity((unsigned)v); }
// Y index of the class (alpha,c); -1 for alpha = 0 (sub-label), -2 for alpha = 2 (mixture)
static int YI[8][2] = {{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};
int main(int argc,char**argv){
  if(argc<2){ fprintf(stderr,"usage: ketest FILE\n"); return 2; }
  FILE*f=fopen(argv[1],"r"); if(!f){ perror("open"); return 2; }
  // self-check of the table against the definition of Y_0..Y_3
  { int Y[4][3][2]={{{1,0},{4,0},{7,0}},{{1,1},{5,0},{6,0}},{{3,0},{4,1},{5,1}},{{3,1},{6,1},{7,1}}}; int seen=0;
    for(int j=0;j<4;j++) for(int i=0;i<3;i++){ if(YI[Y[j][i][0]][Y[j][i][1]]!=j){ fprintf(stderr,"table error\n"); return 2; } seen++; }
    if(seen!=12) return 2; }
  // planes: (p,u,v) with u<v, u^v>v? canonical: basis of the 2-space = two smallest of {u,v,u^v}; p = smallest of the coset
  std::vector<std::array<int,3>> planes;
  for(int u=1;u<32;u++) for(int v=u+1;v<32;v++){ int w=u^v; if(w<v) continue; // u<v<w : each 2-space once
    for(int p=0;p<32;p++){ if((p^u)<p||(p^v)<p||(p^w)<p) continue; planes.push_back({p,u,v}); } }
  if(planes.size()!=1240){ fprintf(stderr,"plane count %zu\n",planes.size()); return 2; }
  // ordered independent triples
  std::vector<std::array<int,3>> trip;
  for(int a=1;a<32;a++) for(int b=1;b<32;b++){ if(b==a) continue; for(int c=1;c<32;c++){ if(c==a||c==b||c==(a^b)) continue; trip.push_back({a,b,c}); } }
  if(trip.size()!=26040){ fprintf(stderr,"triple count %zu\n",trip.size()); return 2; }
  // ---- kind E: tables ----
  static const char Q4S[31]="010123020404030515150525454535";
  std::vector<std::array<int,16>> GL4;   // images of the 15 non-zero vectors under the elements of GL(4,2)
  for(int c1=1;c1<16;c1++) for(int c2=1;c2<16;c2++){ if(c2==c1) continue; for(int c3=1;c3<16;c3++){ if(c3==c1||c3==c2||c3==(c1^c2)) continue;
    for(int c4=1;c4<16;c4++){ int sp[8]={0,c1,c2,c1^c2,c3,c1^c3,c2^c3,c1^c2^c3}; bool in=false; for(int i=0;i<8;i++) if(sp[i]==c4) in=true; if(in) continue;
      std::array<int,16> im; im[0]=0; int cols[4]={c1,c2,c3,c4}; for(int a=1;a<16;a++){ int v=0; for(int i=0;i<4;i++) if((a>>i)&1) v^=cols[i]; im[a]=v; } GL4.push_back(im); } } }
  if(GL4.size()!=20160){ fprintf(stderr,"GL(4,2) count %zu\n",GL4.size()); return 2; }
  // number of affine maps (A,q) that carry the level-4 partition s4 (30 block ids) to Q_4^* with a bijection of the blocks; sw = 1: all signs changed
  auto e4count=[&](const int*s4,int sw)->long{ long cnt=0;
    for(auto&im:GL4) for(int q=0;q<16;q++){ int m[128]; int back[128]; for(int i=0;i<128;i++){ m[i]=-1; back[i]=-1; } bool ok=true;
      for(int a=1;a<16&&ok;a++) for(int b=0;b<2;b++){ int x=s4[2*(a-1)+b]; int y=Q4S[2*(im[a]-1)+(b^par(a&q)^sw)];
        if(m[x]<0){ if(back[y]>=0){ ok=false; break; } m[x]=y; back[y]=x; } else if(m[x]!=y){ ok=false; break; } }
      if(ok) cnt++; }
    return cnt; };
  int q4self[30], q4swap[30]; for(int i=0;i<30;i++){ q4self[i]=Q4S[i]; q4swap[i]=Q4S[i^1]; }
  long autQ4=e4count(q4self,0), swQ4=e4count(q4swap,0);
  printf("# kind E tables: |GL(4,2)| = %zu; affine maps of Q_4^* onto itself: %ld; affine maps of Q_4^* with all signs changed onto Q_4^*: %ld (%s)\n",GL4.size(),autQ4,swQ4,swQ4>0?"the swapped form is the same kind":"the swapped form is a different test");
  if(autQ4<1){ fprintf(stderr,"internal: Q_4^* not equivalent to itself\n"); return 2; }
  long nE=0,nEonly=0,nEswapOnly=0,nEpf=0;
  char line[1<<16]; long n=0,nTB=0,nQB=0,nBoth=0,nNone=0,nWeakOnly=0,nBad=0,nNotPF=0,lineno=0; long histPat[8]={0}; long nD=0,nDonly=0,nDout=0,nDtop=0,histD[4]={0};
  while(fgets(line,sizeof line,f)){
    lineno++; if(line[0]=='#') continue;
    char*tok=strtok(line," \t\r\n"); std::string first, blk; if(!tok) continue;
    while(tok){ size_t L=strlen(tok); bool ok=(L==62); for(size_t i=0;ok&&i<L;i++) ok=(tok[i]>='0'&&tok[i]<='9')||(tok[i]>='a'&&tok[i]<='z');
      if(first.empty()) first=tok; if(ok){ blk=tok; break; } tok=strtok(NULL," \t\r\n"); }
    if(blk.empty()){ nBad++; printf("line %ld MALFORMED (no token of 62 characters over 0-9a-z)\n",lineno); continue; }
    n++; const char*B=blk.c_str();
    // pair-free?
    bool pairfree=true; for(int a=1;a<32;a++) if(B[2*(a-1)]==B[2*(a-1)+1]) pairfree=false;
    if(!pairfree) nNotPF++;
    // (TB)
    int tb=0, kd=0; int dA=-1,dB=-1,dWhere=-1;   // kd: planes for which the partition is of kind D; first free label (dA,dB); dWhere: 1 = it lies in another block of the top, 0 = in another block
    for(auto&P:planes){ int p=P[0],u=P[1],v=P[2];
      // the 8 labels of each class
      int lab[6][8],cnt[6]={0,0,0,0,0,0},ty[6];
      for(int a=1;a<32;a++){ int al=par(a&u),be=par(a&v); if(!al&&!be) continue; int t=al*2+be-1;   // type index 0..2
        for(int b=0;b<2;b++){ int g=par(a&p)^b; int c=2*t+g; ty[c]=t; lab[c][cnt[c]++]=2*(a-1)+b; } }
      int cls[6]; int odd=-1, oddClass=-1; bool ok=true;
      for(int c=0;c<6&&ok;c++){ if(cnt[c]!=8){ fprintf(stderr,"internal: class size\n"); return 2; }
        // majority block: a block that holds at least 7 of the 8 labels
        int b0=B[lab[c][0]], n0=0; for(int i=0;i<8;i++) if(B[lab[c][i]]==b0) n0++;
        int maj=-1,nm=0; if(n0>=7){ maj=b0; nm=n0; } else { int b1=B[lab[c][1]], n1=0; for(int i=0;i<8;i++) if(B[lab[c][i]]==b1) n1++; if(n1>=7){ maj=b1; nm=n1; } }
        if(maj<0){ ok=false; break; }
        cls[c]=maj;
        if(nm==7){ if(odd>=0){ ok=false; break; } for(int i=0;i<8;i++) if(B[lab[c][i]]!=maj) odd=lab[c][i]; oddClass=c; } }
      if(!ok) continue;
      // exactly three blocks, each with exactly two classes of different types
      bool top=true; int used[6]={0}; int nb=0;
      for(int i=0;i<6&&top;i++){ if(used[i]) continue; int c2=0,partner=-1; for(int j=i+1;j<6;j++) if(cls[j]==cls[i]){ c2++; partner=j; }
        if(c2!=1||ty[partner]==ty[i]) top=false; else { used[i]=used[partner]=1; nb++; } }
      if(!top||nb!=3) continue;
      if(odd<0) tb++;
      else { kd++; (void)oddClass; if(dA<0){ dA=odd/2+1; dB=odd%2; dWhere=0; for(int c=0;c<6;c++) if(cls[c]==B[odd]) dWhere=1; } } }
    // (QB)
    long qsys=0,weak=0; std::set<std::array<unsigned long long,4>> pats;
    for(auto&T:trip){ int al[32]; for(int a=1;a<32;a++) al[a]=par(a&T[0])+2*par(a&T[1])+4*par(a&T[2]);
      for(int p=0;p<32;p++) for(int e=0;e<2;e++){ int bj[4]={-1,-1,-1,-1}; bool ok=true;
        for(int a=1;a<32&&ok;a++){ if(al[a]==0||al[a]==2) continue; int cp=par(a&p)^e;
          for(int b=0;b<2;b++){ int j=YI[al[a]][cp^b]; int x=B[2*(a-1)+b]; if(bj[j]<0) bj[j]=x; else if(bj[j]!=x){ ok=false; break; } } }
        if(!ok) continue;
        if(bj[0]==bj[1]||bj[0]==bj[2]||bj[0]==bj[3]||bj[1]==bj[2]||bj[1]==bj[3]||bj[2]==bj[3]) continue;
        bool mix=true;
        for(int a=1;a<32&&mix;a++){ if(al[a]!=2) continue; int cp=par(a&p)^e;
          for(int b=0;b<2;b++){ int c=cp^b; int x=B[2*(a-1)+b]; if(c==0){ if(x!=bj[0]&&x!=bj[2]) mix=false; } else { if(x!=bj[1]&&x!=bj[3]) mix=false; } } }
        if(!mix){ weak++; continue; }
        qsys++; std::array<unsigned long long,4> m={0,0,0,0};
        for(int a=1;a<32;a++){ if(al[a]==0||al[a]==2) continue; int cp=par(a&p)^e; for(int b=0;b<2;b++) m[YI[al[a]][cp^b]]|=1ULL<<(2*(a-1)+b); }
        std::sort(m.begin(),m.end()); pats.insert(m); } }
    // (E)
    int ke=0, keSw=0, eN=-1, eC=-1;
    for(int nn=1;nn<32;nn++) for(int cc=0;cc<2;cc++){
      bool bl=true; for(int a=1;a<32&&bl;a++){ if(a==nn) continue; for(int b=0;b<2;b++) if(B[2*(a-1)+b]!=B[2*((a^nn)-1)+(b^cc)]){ bl=false; break; } }
      if(!bl) continue;
      // iota_0: base point x0 in Pi, basis d[0..3] of the direction space {d : nn.d = 0}
      int x0=0; if(cc){ for(int j=0;j<5;j++) if((nn>>j)&1){ x0=1<<j; break; } }
      int d[4], nd=0; int span[16]; int ns=1; span[0]=0;
      for(int v=1;v<32&&nd<4;v++){ if(par(v&nn)) continue; bool in=false; for(int i=0;i<ns;i++) if(span[i]==v) in=true; if(in) continue; d[nd++]=v; for(int i=0;i<ns;i++) span[ns+i]=span[i]^v; ns*=2; }
      if(nd!=4){ fprintf(stderr,"internal: basis\n"); return 2; }
      int s4[30]; for(int i=0;i<30;i++) s4[i]=-1; bool wd=true;
      for(int a=1;a<32&&wd;a++){ if(a==nn) continue; int ap=0; for(int i=0;i<4;i++) if(par(a&d[i])) ap|=1<<i; if(ap==0){ fprintf(stderr,"internal: constant label\n"); return 2; }
        for(int b=0;b<2;b++){ int bp=b^par(a&x0); int i4=2*(ap-1)+bp; int x=B[2*(a-1)+b]; if(s4[i4]<0) s4[i4]=x; else if(s4[i4]!=x){ wd=false; break; } } }
      if(!wd) continue;                       // cannot happen for a 4-blind partition; kept as a guard
      for(int i=0;i<30;i++) if(s4[i]<0){ fprintf(stderr,"internal: level-4 label missing\n"); return 2; }
      long c0=e4count(s4,0), c1=e4count(s4,1);
      if(c0>0){ ke++; if(eN<0){ eN=nn; eC=cc; } }
      if(c1>0) keSw++; }
    bool isTB=tb>0,isQB=qsys>0,isD=kd>0,isE=(ke>0||keSw>0); if(isE){ nE++; if(pairfree) nEpf++; if(ke==0) nEswapOnly++; }
    ; if(isD){ nD++; histD[kd<3?kd:3]++; if(dWhere) nDtop++; else nDout++; }
    if(isTB&&isQB) nBoth++; else if(isTB) nTB++; else if(isQB) nQB++; else if(isD) nDonly++; else if(isE) nEonly++; else { nNone++; if(weak) nWeakOnly++; }
    if(isQB) histPat[std::min<size_t>(pats.size(),7)]++;
    std::string vd; if(isTB) vd+="TB"; if(isQB) vd+=(vd.empty()?"QB":"+QB"); if(isD) vd+=(vd.empty()?"D":"+D"); if(isE) vd+=(vd.empty()?"E":"+E"); if(vd.empty()) vd="NONE";
    printf("%s pairfree=%d topblind=%d qbar_systems=%ld qbar_patterns=%zu qbar_without_mixture_rule=%ld kindD_planes=%d",first.c_str(),(int)pairfree,tb,qsys,pats.size(),weak,kd);
    if(isD) printf(" free_label=(%d,%d) free_label_in=%s",dA,dB,dWhere?"another_block_of_the_top":"a_fourth_block");
    printf(" kindE_hyperplanes=%d kindE_swapped=%d",ke,keSw); if(ke>0) printf(" E_hyperplane=(%d,%d)",eN,eC);
    printf(" verdict=%s\n",vd.c_str());
  }
  printf("# partitions %ld: top-blind and not Q-bar %ld, Q-bar and not top-blind %ld, both %ld, kind D only %ld, kind E only %ld, none of the four %ld (of these with (i),(ii) but not (iii) for some system: %ld)\n",n,nTB,nQB,nBoth,nDonly,nEonly,nNone,nWeakOnly);
  printf("# kind E (with or without another property) %ld, of these pair-free %ld, of these E in the swapped form only %ld\n",nE,nEpf,nEswapOnly);
  printf("# kind D (with or without another property) %ld: for 1 plane %ld, 2 planes %ld, more %ld; free label of the first plane in a fourth block %ld, in another block of the top %ld\n",nD,histD[1],histD[2],histD[3],nDout,nDtop);
  printf("# number of patterns per Q-bar partition:"); for(int i=1;i<8;i++) if(histPat[i]) printf(" %d pattern(s): %ld;",i,histPat[i]); printf("\n");
  printf("# malformed lines %ld; partitions that are not pair-free %ld\n",nBad,nNotPF);
  printf("# (QBDE) %s\n",(nNone==0&&nBad==0)?"HOLDS for this file":"FAILS for this file");
  return (nNone==0&&nBad==0)?0:1;
}
