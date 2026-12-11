// rectest.cpp -- Verifier 2.  The test "top-blind or Q-bar" for a recorded set of level-5 partitions (input (2) of statement (G),
// verification2/universal-nodes-check.md, Section 6).  Own code, written from the definitions:
//   top-blind:  reductions/d6-shallow-addenda.md, Section 4.9 (plane (p,u,v); alpha = a.u, beta = a.v, gamma = a.p + b; six classes of 8 labels;
//               (i) every class in one block, (ii) two classes share a block iff they form a pair of a top = three pairs of classes of
//               different types (alpha,beta));
//   Q-bar test: structure/lift-lemma.md, Section 1 (system (p; f1,f2,f3; eps); alpha = a.f1 + 2 a.f2 + 4 a.f3, c = a.p + b + eps;
//               (i) the 12 labels of each Y_j in one block B_j, (ii) B_0..B_3 different, (iii) mixture labels (alpha = 2) of class c in B_c or B_{c+2}).
// Labels of level 5: (a,b), a = 1..31, b = 0,1, index 2(a-1)+b.
//   usage: rectest FILE [> OUT]
// FILE: one partition per line, first field = 62 characters (block names, any of 0-9 a-z A-Z); lines starting with '#' are skipped.
// Output, one line per partition:   <string> PASS|FAIL pairfree=0|1 qbar=<number of patterns passed> [system=p,f1,f2,f3,eps of the first system
// of the first pattern] qbarblind=<number of patterns with (i),(ii)> topblind=<number of (plane, top) for which top-blind> [plane=p,u,v]
// PASS iff qbar > 0 or topblind > 0.  A line whose first field is not a 62-character block string is reported as MALFORMED and counted as FAIL.
// Third test (version 2; structure/kind-test.zip, README, kind D = "top-blind up to one free class label"): for a plane, exactly one of the 48
// class labels (the label l) lies outside the block that holds the other 7 labels of its class, every other class lies in one block, and
// the blocks of the six classes (for the class of l: the block of its other 7 labels) pair the classes as a top.  Output fields
// kindD=<number of planes> [dplane=p,u,v dlabel=a,b dto=in|out] and kind=TOP|QBAR|D|NONE (first that applies).  PASS/FAIL is unchanged
// (top-blind or Q-bar) unless the second argument is "withD": then PASS iff kind != NONE.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
static inline int par(unsigned v){ return __builtin_parity(v); }
struct Pat { ull Y[4], M0, M1; int p,f1,f2,f3,eps; };
struct Plane { ull C[6]; int p,u,v; };
int main(int argc,char**argv){
  if(argc<2){ fprintf(stderr,"usage: rectest FILE [tbonly]\n"); return 2; }
  const bool tbonly= argc>2 && string(argv[2])=="tbonly"; const bool withD= argc>2 && string(argv[2])=="withD";      // tbonly: only the top-blind test is made (qbar = qbarblind = -1 in the output)
  static const int TAB[8][2]={{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};
  vector<Pat> pats; { map<array<ull,4>,int> idx; long long nsys=0, clash=0;
    for(int p=0;p<32;p++) for(int f1=1;f1<32;f1++) for(int f2=1;f2<32;f2++){ if(f2==f1) continue; for(int f3=1;f3<32;f3++){ if(f3==f1||f3==f2||f3==(f1^f2)) continue;
      for(int eps=0;eps<2;eps++){ nsys++; Pat q; memset(&q,0,sizeof q); q.p=p; q.f1=f1; q.f2=f2; q.f3=f3; q.eps=eps;
        for(int a=1;a<32;a++) for(int b=0;b<2;b++){ int al=par(a&f1)+2*par(a&f2)+4*par(a&f3), c=par(a&p)^b^eps; ull bit=1ULL<<(2*(a-1)+b);
          int t=TAB[al][c]; if(t==-1) continue; if(t==-2){ if(c==0) q.M0|=bit; else q.M1|=bit; } else q.Y[t]|=bit; }
        array<ull,4> key={q.Y[0],q.Y[1],q.Y[2],q.Y[3]}; sort(key.begin(),key.end()); auto it=idx.find(key);
        if(it==idx.end()){ idx[key]=pats.size(); pats.push_back(q); }
        else { const Pat& o=pats[it->second];     // the mixture rule must not depend on the system (Lemma 0): checked here for every pattern
          auto rule=[](const Pat& x){ array<ull,3> r0={x.M0,min(x.Y[0],x.Y[2]),max(x.Y[0],x.Y[2])}, r1={x.M1,min(x.Y[1],x.Y[3]),max(x.Y[1],x.Y[3])}; if(r1<r0) swap(r0,r1); return make_pair(r0,r1); };
          if(rule(o)!=rule(q)) clash++; } } } }
    if(nsys!=1666560||pats.size()!=208320||clash){ fprintf(stderr,"pattern table: systems %lld, patterns %zu, clashes %lld\n", nsys, pats.size(), clash); return 1; } }
  vector<Plane> planes; { set<array<ull,6>> seen;
    for(int p=0;p<32;p++) for(int u=1;u<32;u++) for(int v=1;v<32;v++){ if(u==v) continue; Plane q; memset(&q,0,sizeof q); q.p=p; q.u=u; q.v=v;
      for(int a=1;a<32;a++){ int al=par(a&u), be=par(a&v); if(!al&&!be) continue; int ty= (al&&!be)?0 : (!al&&be)?1 : 2; for(int b=0;b<2;b++) q.C[2*ty+(par(a&p)^b)]|=1ULL<<(2*(a-1)+b); }
      for(int k=0;k<6;k++) if(__builtin_popcountll(q.C[k])!=8){ fprintf(stderr,"class size\n"); return 1; }
      array<ull,6> key; for(int k=0;k<6;k++) key[k]=q.C[k]; sort(key.begin(),key.end()); if(seen.insert(key).second) planes.push_back(q); }
    if(planes.size()!=1240){ fprintf(stderr,"planes %zu\n", planes.size()); return 1; } }
  FILE* f=fopen(argv[1],"r"); if(!f){ fprintf(stderr,"cannot open %s\n", argv[1]); return 2; }
  char* line=nullptr; size_t cap=0; long long nl=0, nmal=0, npass=0, nfail=0, nq=0, nt=0, nboth=0, npf=0, nqmulti=0, nqblindonly=0, kTOP=0, kQBAR=0, kD=0, kNONE=0, nDany=0, nDin=0, nDmulti=0; set<string> distinct; long long ndup=0;
  while(getline(&line,&cap,f)>0){ if(line[0]=='#') continue; char s[4096]; if(sscanf(line,"%4095s",s)!=1) continue; nl++;
    bool mal= strlen(s)!=62; for(int i=0;!mal&&i<62;i++) if(!isalnum((unsigned char)s[i])) mal=true;
    if(mal){ nmal++; nfail++; printf("%s FAIL MALFORMED\n", s); continue; }
    if(!distinct.insert(s).second) ndup++;
    int id[128]; for(int i=0;i<128;i++) id[i]=-1; int nb=0; int blk[62]; ull bm[62]; memset(bm,0,sizeof bm);
    for(int i=0;i<62;i++){ int c=(unsigned char)s[i]; if(id[c]<0) id[c]=nb++; blk[i]=id[c]; bm[blk[i]]|=1ULL<<i; }
    bool pf=true; for(int a=0;a<31;a++) if(blk[2*a]==blk[2*a+1]) pf=false; if(pf) npf++;
    // Q-bar test
    int cq=0, cblind=0; const Pat* first=nullptr;
    if(tbonly){ cq=0; cblind=0; }
    else for(const Pat& q: pats){ int B[4]; bool ok=true; for(int j=0;j<4&&ok;j++){ int b=blk[__builtin_ctzll(q.Y[j])]; if(q.Y[j]&~bm[b]) ok=false; B[j]=b; }
      if(!ok) continue; if(B[0]==B[1]||B[0]==B[2]||B[0]==B[3]||B[1]==B[2]||B[1]==B[3]||B[2]==B[3]) continue; cblind++;
      if((q.M0&~(bm[B[0]]|bm[B[2]])) || (q.M1&~(bm[B[1]]|bm[B[3]]))) continue; if(!cq) first=&q; cq++; }
    // top-blind test
    int ct=0; const Plane* fp=nullptr;
    for(const Plane& q: planes){ int B[6]; bool ok=true; for(int k=0;k<6&&ok;k++){ int b=blk[__builtin_ctzll(q.C[k])]; if(q.C[k]&~bm[b]) ok=false; B[k]=b; }
      if(!ok) continue;
      // (ii): the relation "same block" on the six classes is a perfect matching with different types in every pair
      bool top=true; for(int k=0;k<6&&top;k++){ int partner=-1, cnt=0; for(int m=0;m<6;m++) if(m!=k&&B[m]==B[k]){ partner=m; cnt++; } if(cnt!=1 || partner/2==k/2) top=false; }
      if(top){ if(!ct) fp=&q; ct++; } }
    // kind D
    int cd=0; const Plane* dp=nullptr; int dlab=-1; bool dIn=false;
    for(const Plane& q: planes){ int B[6]; int off=-1; bool ok=true;
      for(int k=0;k<6&&ok;k++){ // block of the majority of the class: the class must have 8 labels in one block, or 7 in one block and 1 elsewhere
        ull C=q.C[k]; int b0=blk[__builtin_ctzll(C)]; ull in0=C&bm[b0]; int n0=__builtin_popcountll(in0);
        if(n0==8){ B[k]=b0; continue; }
        if(n0==7){ if(off>=0){ ok=false; break; } off=__builtin_ctzll(C&~in0); B[k]=b0; continue; }
        if(n0==1){ ull rest=C&~in0; int b1=blk[__builtin_ctzll(rest)]; if((rest&~bm[b1])||off>=0){ ok=false; break; } off=__builtin_ctzll(in0); B[k]=b1; continue; }
        ok=false; }
      if(!ok||off<0) continue;
      bool top=true; for(int k=0;k<6&&top;k++){ int partner=-1, cnt=0; for(int m2=0;m2<6;m2++) if(m2!=k&&B[m2]==B[k]){ partner=m2; cnt++; } if(cnt!=1 || partner/2==k/2) top=false; }
      if(!top) continue;
      if(!cd){ dp=&q; dlab=off; dIn=false; for(int k=0;k<6;k++) if(blk[off]==B[k]) dIn=true; }
      cd++; }
    const char* kind= ct>0? "TOP" : cq>0? "QBAR" : cd>0? "D" : "NONE";
    if(ct>0) kTOP++; else if(cq>0) kQBAR++; else if(cd>0) kD++; else kNONE++; if(cd>0){ nDany++; if(dIn) nDin++; if(cd>1) nDmulti++; }
    bool pass= cq>0||ct>0||(withD&&cd>0); if(pass) npass++; else nfail++; if(cq) nq++; if(ct) nt++; if(cq&&ct) nboth++; if(cq>1) nqmulti++; if(!cq&&cblind) nqblindonly++;
    printf("%s %s pairfree=%d qbar=%d", s, pass?"PASS":"FAIL", pf?1:0, tbonly? -1 : cq); if(first) printf(" system=%d,%d,%d,%d,%d", first->p,first->f1,first->f2,first->f3,first->eps);
    printf(" qbarblind=%d topblind=%d", tbonly? -1 : cblind, ct); if(fp) printf(" plane=%d,%d,%d", fp->p,fp->u,fp->v);
    printf(" kindD=%d", cd); if(dp) printf(" dplane=%d,%d,%d dlabel=%d,%d dto=%s", dp->p,dp->u,dp->v, dlab/2+1, dlab&1, dIn?"in":"out"); printf(" kind=%s\n", tbonly? "-" : kind); }
  printf("# lines %lld (malformed %lld; repeated strings %lld); pair-free %lld\n", nl, nmal, ndup, npf);
  printf("# PASS %lld; FAIL %lld\n", npass, nfail);
  printf("# pass the Q-bar test %lld (for more than one pattern: %lld); top-blind %lld; both %lld; Q-bar-blind for a pattern but mixture rule violated for every such pattern: %lld\n", nq, nqmulti, nt, nboth, nqblindonly);
  if(!tbonly) printf("# kinds (first that applies): TOP %lld; QBAR %lld; D %lld; NONE %lld.  Kind D for some plane: %lld (for more than one plane: %lld; free label in another block of the top: %lld)\n", kTOP, kQBAR, kD, kNONE, nDany, nDmulti, nDin);
  printf("# RESULT: %s\n", nfail==0&&nl>0? (withD? "EVERY PARTITION IS TOP-BLIND, PASSES THE Q-BAR TEST OR IS OF KIND D" : "EVERY PARTITION IS TOP-BLIND OR PASSES THE Q-BAR TEST") : (nl==0? "NO INPUT" : "FAILURES"));
  return nfail==0&&nl>0? 0:1; }
