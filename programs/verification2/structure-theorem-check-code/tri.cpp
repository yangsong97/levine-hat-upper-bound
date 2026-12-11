// tri.cpp -- Verifier 2.  Own exhaustive check of Proposition T (trichotomy) of reductions/d6-shallow-addenda.md version 3, Section 4.7.
// w0 = 32, w1 = 16.  All pairs (pi_0, pi_1) of planes of F_2^6/<w0> and F_2^6/<w1> (1,240 each) and all 64 pairs of tops.
// A pair of tops is consistent if identifying a block of side 0 with a block of side 1 whenever they share a label never identifies two blocks of one side.
// Geometric type from the definitions: A_i = preimage of pi_i, D_i = dir(A_i):
//   (A) w1 not in D_0, w0 not in D_1, A_0 + <w1> = A_1 + <w0>;   (B) A_0 = A_1;   (T) w1 in D_0, w0 in D_1, D_0 != D_1, A_0 n A_1 nonempty.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
static inline int par(int v){ return __builtin_parity(v); }
struct Plane { int p,u,v; u64 A; u64 D; };   // A: bitmask of the 8 points of the preimage, D: bitmask of its 8 directions (incl. 0)
static vector<Plane> planes(int w){
  // point space F_2^6/<w>: representatives = the 32 points x with (x & w) == 0 (w is a single bit here)
  vector<int> pts; for(int x=0;x<64;x++) if(!(x&w)) pts.push_back(x);
  vector<Plane> out; set<u64> seen;
  for(int u: pts) for(int v: pts){ if(!u||!v||u==v) continue;
    for(int p: pts){ u64 A=0; int q[4]={p,p^u,p^v,p^u^v}; for(int i=0;i<4;i++){ A|=1ULL<<q[i]; A|=1ULL<<(q[i]^w); }
      if(seen.count(A)) continue; seen.insert(A); u64 D=0; int d[4]={0,u,v,u^v}; for(int i=0;i<4;i++){ D|=1ULL<<d[i]; D|=1ULL<<(d[i]^w); }
      out.push_back({p,u,v,A,D}); } }
  return out;
}
int main(){
  const int w0=32, w1=16;
  vector<Plane> P0=planes(w0), P1=planes(w1);
  printf("planes: %zu and %zu\n", P0.size(), P1.size());
  // tops: the 8 perfect matchings of the six classes (type 0..2, gamma 0..1; class index 2*type+gamma) without a complementary pair, as block index per class
  vector<array<int,6>> tops;
  { int perm[6]={0,1,2,3,4,5};
    set<array<int,6>> s;
    do { // pairs (perm[0],perm[1]), (perm[2],perm[3]), (perm[4],perm[5])
      bool ok=true; for(int i=0;i<3;i++) if(perm[2*i]/2==perm[2*i+1]/2) ok=false; if(!ok) continue;
      array<int,6> blk; // canonical block numbering by smallest class
      int b[6]; for(int i=0;i<3;i++){ b[perm[2*i]]=i; b[perm[2*i+1]]=i; }
      int mp[3]={-1,-1,-1}, k=0; for(int c=0;c<6;c++){ if(mp[b[c]]<0) mp[b[c]]=k++; blk[c]=mp[b[c]]; }
      s.insert(blk);
    } while(next_permutation(perm,perm+6));
    for(auto& x: s) tops.push_back(x); }
  printf("tops: %zu\n", tops.size());
  long cnt[4]={0,0,0,0}; map<pair<int,int>,long> hist; long multi=0;
  for(auto& a: P0) for(auto& b: P1){
    // geometric type
    bool w1inD0 = a.D>>w1&1, w0inD1 = b.D>>w0&1; int type=3;   // 0 = A, 1 = B, 2 = T, 3 = none
    int nt=0;
    if(!w1inD0 && !w0inD1){ u64 X=0,Y=0; for(int x=0;x<64;x++){ if(a.A>>x&1){ X|=1ULL<<x; X|=1ULL<<(x^w1); } if(b.A>>x&1){ Y|=1ULL<<x; Y|=1ULL<<(x^w0); } } if(X==Y){ type=0; nt++; } }
    if(a.A==b.A){ type=1; nt++; }
    if(w1inD0 && w0inD1 && a.D!=b.D && (a.A&b.A)){ type=2; nt++; }
    if(nt>1) multi++;
    // share matrix: classes of side 0 and side 1 with a common label (a in G: a.w0 = a.w1 = 0)
    bool sh[6][6]; memset(sh,0,sizeof sh);
    for(int d=1;d<64;d++){ if(par(d&w0)||par(d&w1)) continue;
      int al0=par(d&a.u), be0=par(d&a.v), al1=par(d&b.u), be1=par(d&b.v); if((!al0&&!be0)||(!al1&&!be1)) continue;
      for(int bb=0;bb<2;bb++){ int c0=(al0*2+be0-1)*2+(par(d&a.p)^bb), c1=(al1*2+be1-1)*2+(par(d&b.p)^bb); sh[c0][c1]=true; } }
    int ncons=0;
    for(auto& t0: tops) for(auto& t1: tops){
      int f[6]; for(int i=0;i<6;i++) f[i]=i; function<int(int)> fd=[&](int x){ return f[x]==x?x:f[x]=fd(f[x]); };
      for(int c0=0;c0<6;c0++) for(int c1=0;c1<6;c1++) if(sh[c0][c1]){ int x=fd(t0[c0]), y=fd(3+t1[c1]); if(x!=y) f[x]=y; }
      bool ok = fd(0)!=fd(1) && fd(0)!=fd(2) && fd(1)!=fd(2) && fd(3)!=fd(4) && fd(3)!=fd(5) && fd(4)!=fd(5);
      if(ok) ncons++; }
    cnt[type]++; hist[{type,ncons}]++;
  }
  printf("pairs of planes: %ld; by geometric type: A %ld, B %ld, T %ld, none %ld; pairs with more than one type %ld\n", (long)P0.size()*(long)P1.size(), cnt[0],cnt[1],cnt[2],cnt[3], multi);
  const char* nm[4]={"A","B","T","none"};
  for(auto& h: hist) printf("  type %s: number of consistent pairs of tops %d: %ld configurations\n", nm[h.first.first], h.first.second, h.second);
  return 0;
}
