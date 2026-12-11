// qbar_own.cpp -- Verifier 2.  Own implementation of the definitions of structure/bstar-orbits.zip (README Sections 1-3):
// coordinate systems kappa = (p; e1,e2,e3; eps), classes (alpha, c), the pattern Qbar = {Y_0..Y_3}, Qbar-blindness, family B*,
// and the level-4 patterns induced on a hyperplane T_n = {a : a.n = 0} of directions (systems with n outside dir F).
//   qbar_own FILE          for every partition of FILE (first field, 62 characters 0-9a-z):
//        number of level-5 patterns for which it is Qbar-blind, for how many of these it belongs to B*; if exactly one:
//        p e1 e2 e3 eps of the first system of that pattern; then for the 31 normals n: kind (O: n outside dir F, T: n in dir F minus W,
//        W: n in W) and the number of level-4 patterns on T_n for which the restriction is Qbar-blind.
// Nothing here uses code of another agent.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
static inline int par(unsigned v){ return __builtin_parity(v); }
struct Pat { ull Y[4]; ull M0, M1; int p,e1,e2,e3,eps; unsigned dirF, W; int nsys; };   // dirF, W: bit masks of vectors
static const int CLS[4][3][2]={{{1,0},{4,0},{7,0}},{{1,1},{5,0},{6,0}},{{3,0},{4,1},{5,1}},{{3,1},{6,1},{7,1}}};
int main(int argc,char**argv){
  if(argc<2){ fprintf(stderr,"usage: qbar_own FILE\n"); return 2; }
  int cls2set[8][2]; memset(cls2set,-1,sizeof cls2set); for(int j=0;j<4;j++) for(int t=0;t<3;t++) cls2set[CLS[j][t][0]][CLS[j][t][1]]=j;
  map<array<ull,4>,int> idx; vector<Pat> pats; long long nsys=0, ruleClash=0;
  vector<map<array<ull,4>,int>> idx4(32); vector<vector<array<ull,4>>> pats4(32);
  ull LT[32]; for(int n=1;n<32;n++){ LT[n]=0; for(int a=1;a<32;a++) if(!par(a&n)) LT[n]|=3ULL<<(2*(a-1)); }
  for(int p=0;p<32;p++) for(int e1=1;e1<32;e1++) for(int e2=1;e2<32;e2++){ if(e2==e1) continue; for(int e3=1;e3<32;e3++){ if(e3==e1||e3==e2||e3==(e1^e2)) continue;
    for(int eps=0;eps<2;eps++){ nsys++; Pat q; memset(&q,0,sizeof q);
      for(int a=1;a<32;a++) for(int b=0;b<2;b++){ int al=par(a&e1)+2*par(a&e2)+4*par(a&e3), c=par(a&p)^b^eps; ull bit=1ULL<<(2*(a-1)+b);
        if(al==0) continue; if(al==2){ if(c==0) q.M0|=bit; else q.M1|=bit; continue; } q.Y[cls2set[al][c]]|=bit; }
      for(int j=0;j<4;j++) if(__builtin_popcountll(q.Y[j])!=12){ fprintf(stderr,"class size\n"); return 1; }
      if(__builtin_popcountll(q.M0)!=4||__builtin_popcountll(q.M1)!=4){ fprintf(stderr,"mixture size\n"); return 1; }
      q.p=p; q.e1=e1; q.e2=e2; q.e3=e3; q.eps=eps; q.dirF=0; for(int m=1;m<8;m++) q.dirF|=1u<<(((m&1)?e1:0)^((m&2)?e2:0)^((m&4)?e3:0)); q.W=(1u<<e1)|(1u<<e3)|(1u<<(e1^e3)); q.nsys=1;
      array<ull,4> key={q.Y[0],q.Y[1],q.Y[2],q.Y[3]}; sort(key.begin(),key.end());
      auto it=idx.find(key);
      if(it==idx.end()){ idx[key]=pats.size(); pats.push_back(q); }
      else { Pat& o=pats[it->second]; o.nsys++;
        // same mixture rule: {(M0,{Y0,Y2}),(M1,{Y1,Y3})} as an unordered pair of (set, unordered pair of sets); same F and W
        auto rule=[](const Pat& x){ array<ull,3> r0={x.M0,min(x.Y[0],x.Y[2]),max(x.Y[0],x.Y[2])}, r1={x.M1,min(x.Y[1],x.Y[3]),max(x.Y[1],x.Y[3])}; if(r1<r0) swap(r0,r1); return make_pair(r0,r1); };
        if(rule(o)!=rule(q) || o.dirF!=q.dirF || o.W!=q.W) ruleClash++; }
      for(int n=1;n<32;n++){ if(q.dirF>>n&1) continue; array<ull,4> k4={q.Y[0]&LT[n],q.Y[1]&LT[n],q.Y[2]&LT[n],q.Y[3]&LT[n]}; sort(k4.begin(),k4.end());
        if(!idx4[n].count(k4)){ idx4[n][k4]=1; pats4[n].push_back(k4); } } } } }
  map<int,int> hs; for(auto& q: pats) hs[q.nsys]++;
  set<pair<unsigned,unsigned>> FW; map<pair<unsigned,unsigned>,int> perFW;   // (F as point set is p+dirF; here keyed by (min point of the coset..) ) use (coset id, W)
  for(auto& q: pats){ unsigned Fset=0; for(int v=0;v<32;v++) if(v==0 || (q.dirF>>v&1)) Fset|=1u<<(q.p^v); perFW[{Fset,q.W}]++; }
  map<int,int> hfw; for(auto& kv: perFW) hfw[kv.second]++;
  printf("# coordinate systems %lld; distinct level-5 patterns %zu; systems per pattern:", nsys, pats.size()); for(auto& kv: hs) printf(" %d (%d patterns)", kv.first, kv.second);
  printf("; systems of one pattern with a different mixture rule, F or W: %lld\n", ruleClash);
  printf("# pairs (F, W): %zu; patterns per pair:", perFW.size()); for(auto& kv: hfw) printf(" %d (%d pairs)", kv.first, kv.second); printf("\n");
  { map<size_t,int> h4; for(int n=1;n<32;n++) h4[pats4[n].size()]++; printf("# level-4 patterns induced on T_n:"); for(auto& kv: h4) printf(" %zu (%d normals)", kv.first, kv.second);
    // lifts: number of level-5 patterns inducing a given level-4 pattern on T_n
    map<int,int> hl; for(int n=1;n<32;n++){ map<array<ull,4>,int> cnt; for(auto& q: pats){ if(q.dirF>>n&1) continue; array<ull,4> k4={q.Y[0]&LT[n],q.Y[1]&LT[n],q.Y[2]&LT[n],q.Y[3]&LT[n]}; sort(k4.begin(),k4.end()); cnt[k4]++; } for(auto& kv: cnt) hl[kv.second]++; }
    printf("; level-5 patterns per (n, level-4 pattern):"); for(auto& kv: hl) printf(" %d (%d cases)", kv.first, kv.second); printf("\n"); }
  FILE* f=fopen(argv[1],"r"); if(!f){ fprintf(stderr,"open\n"); return 2; } char line[4096]; long long np=0; map<int,long long> hcount; map<string,long long> hkind; long long nb=0, notpf=0;
  while(fgets(line,sizeof line,f)){ if(line[0]=='#'||strlen(line)<62) continue; char s[80]; if(sscanf(line,"%79s",s)!=1||strlen(s)!=62) continue; np++;
    int blk[62]; ull bm[64]; memset(bm,0,sizeof bm); for(int i=0;i<62;i++){ blk[i]= s[i]<='9'? s[i]-'0' : s[i]-'a'+10; bm[blk[i]]|=1ULL<<i; }
    bool pf=true; for(int a=0;a<31;a++) if(blk[2*a]==blk[2*a+1]) pf=false; if(!pf) notpf++;
    auto blind=[&](const ull* Y, int* B){ for(int j=0;j<4;j++){ if(!Y[j]) return false; int b=blk[__builtin_ctzll(Y[j])]; if(Y[j]&~bm[b]) return false; B[j]=b; }
      return B[0]!=B[1]&&B[0]!=B[2]&&B[0]!=B[3]&&B[1]!=B[2]&&B[1]!=B[3]&&B[2]!=B[3]; };
    int cnt=0, cntB=0, first=-1;
    for(size_t i=0;i<pats.size();i++){ int B[4]; if(!blind(pats[i].Y,B)) continue; cnt++; if(first<0) first=i;
      if(!(pats[i].M0&~(bm[B[0]]|bm[B[2]])) && !(pats[i].M1&~(bm[B[1]]|bm[B[3]]))) cntB++; }
    hcount[cnt]++; if(cntB) nb++;
    printf("%s qbar_patterns %d bstar %d", s, cnt, cntB);
    if(cnt==1){ const Pat& q=pats[first]; printf(" system %d %d %d %d %d kinds", q.p,q.e1,q.e2,q.e3,q.eps); string ks;
      for(int n=1;n<32;n++){ char kind= !(q.dirF>>n&1)? 'O' : (q.W>>n&1)? 'W':'T'; int c4=0;
        // level-4 patterns on T_n: all induced patterns (from any level-5 system with n outside its dir F)
        for(auto& k4: pats4[n]){ int B[4]; if(blind(k4.data(),B)) c4++; }
        printf(" %c%d", kind, c4); ks+=kind; ks+=to_string(c4); ks+=' '; hkind[string(1,kind)+to_string(c4)]++; } }
    printf("\n"); }
  printf("# partitions %lld (not pair-free %lld); histogram of the number of level-5 patterns for which Qbar-blind:", np, notpf); for(auto& kv: hcount) printf(" %d: %lld", kv.first, kv.second);
  printf("; in B* for some pattern: %lld\n", nb);
  printf("# restrictions of the partitions with exactly one pattern, (kind of n, number of level-4 patterns for which Qbar-blind): count:"); for(auto& kv: hkind) printf(" %s: %lld", kv.first.c_str(), kv.second); printf("\n");
  return 0; }
