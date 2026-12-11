// tri_d.cpp -- Verifier 2.  Own exhaustive check of the trichotomy (Proposition T of reductions/d6-shallow-addenda.md, Section 4.7, and
// Proposition T_7 of reductions/level7-w2.md) at level LEVEL = 6 or 7 (compile with -DLEVEL=7).  Generalisation of my tri.cpp.
// w0 = 2^(LEVEL-1), w1 = 2^(LEVEL-2).  All pairs (pi_0, pi_1) of planes of F_2^LEVEL/<w0> and F_2^LEVEL/<w1> and all 64 pairs of tops.
// A label of G = T_w0 n T_w1 that is a class label on both sides identifies the block of its class on side 0 with the block of its class on
// side 1.  A pair of tops is consistent if these identifications never identify two of the three blocks of one side.
// Geometric type from the definitions: A_i = preimage of pi_i, D_i = dir(A_i):
//   (A) w1 not in D_0, w0 not in D_1, A_0 + <w1> = A_1 + <w0>;   (B) A_0 = A_1;   (T) w1 in D_0, w0 in D_1, D_0 != D_1, A_0 n A_1 nonempty.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
#ifndef LEVEL
#define LEVEL 7
#endif
typedef unsigned __int128 u128;
static const int NP = 1 << LEVEL;
static inline int par(int v){ return __builtin_parity(v); }
static inline u128 bit(int x){ return (u128)1 << x; }
struct Plane { int p,u,v; u128 A, D, X; signed char cls[64]; };   // A: points of the preimage, D: its directions (incl. 0), X = A + <other normal>; cls[j]: class (b = 0) of the j-th direction of G, -1 = sub-direction
static vector<int> GD;                                             // the directions of G
static vector<Plane> planes(int w, int wother){
  vector<int> pts; for(int x=0;x<NP;x++) if(!(x&w)) pts.push_back(x);
  vector<Plane> out; set<pair<unsigned long long,unsigned long long>> seen;
  for(int u: pts) for(int v: pts){ if(!u||!v||u==v) continue;
    for(int p: pts){ u128 A=0; int q[4]={p,p^u,p^v,p^u^v}; for(int i=0;i<4;i++){ A|=bit(q[i]); A|=bit(q[i]^w); }
      pair<unsigned long long,unsigned long long> key((unsigned long long)A,(unsigned long long)(A>>64));
      if(seen.count(key)) continue; seen.insert(key); u128 D=0; int d[4]={0,u,v,u^v}; for(int i=0;i<4;i++){ D|=bit(d[i]); D|=bit(d[i]^w); }
      Plane P; P.p=p; P.u=u; P.v=v; P.A=A; P.D=D; P.X=0; for(int x=0;x<NP;x++) if(A>>x&1){ P.X|=bit(x); P.X|=bit(x^wother); }
      for(size_t j=0;j<GD.size();j++){ int a=GD[j]; int al=par(a&u), be=par(a&v); P.cls[j]= (!al&&!be)? -1 : (al*2+be-1)*2+par(a&p); }
      out.push_back(P); } }
  return out;
}
int main(){
  const int w0=1<<(LEVEL-1), w1=1<<(LEVEL-2);
  for(int a=1;a<NP;a++) if(!par(a&w0)&&!par(a&w1)) GD.push_back(a);
  vector<Plane> P0=planes(w0,w1), P1=planes(w1,w0);
  printf("level %d: normals %d and %d; directions of G: %zu; planes: %zu and %zu\n", LEVEL, w0, w1, GD.size(), P0.size(), P1.size());
  vector<array<int,6>> tops;
  { int perm[6]={0,1,2,3,4,5}; set<array<int,6>> s;
    do { bool ok=true; for(int i=0;i<3;i++) if(perm[2*i]/2==perm[2*i+1]/2) ok=false; if(!ok) continue;
      array<int,6> blk; int b[6]; for(int i=0;i<3;i++){ b[perm[2*i]]=i; b[perm[2*i+1]]=i; }
      int mp[3]={-1,-1,-1}, k=0; for(int c=0;c<6;c++){ if(mp[b[c]]<0) mp[b[c]]=k++; blk[c]=mp[b[c]]; }
      s.insert(blk);
    } while(next_permutation(perm,perm+6));
    for(auto& x: s) tops.push_back(x); }
  printf("tops: %zu\n", tops.size());
  int nG=GD.size(); int nt=omp_get_max_threads();
  vector<map<pair<int,int>,long>> hist(nt); vector<array<long,4>> cnt(nt); vector<long> multi(nt,0); for(auto& c: cnt) c.fill(0);
  vector<unordered_map<unsigned long long,int>> memo(nt);
  #pragma omp parallel for schedule(dynamic,16)
  for(size_t ia=0;ia<P0.size();ia++){ int th=omp_get_thread_num(); const Plane& a=P0[ia];
    for(size_t ib=0;ib<P1.size();ib++){ const Plane& b=P1[ib];
      bool w1inD0 = (a.D>>w1)&1, w0inD1 = (b.D>>w0)&1; int type=3, ntp=0;
      if(!w1inD0 && !w0inD1 && a.X==b.X){ type=0; ntp++; }
      if(a.A==b.A){ type=1; ntp++; }
      if(w1inD0 && w0inD1 && a.D!=b.D && (a.A&b.A)){ type=2; ntp++; }
      if(ntp>1) multi[th]++;
      unsigned long long sh=0;                                         // bit 6*c0+c1: class c0 of side 0 and class c1 of side 1 share a label
      for(int j=0;j<nG;j++){ int c0=a.cls[j], c1=b.cls[j]; if(c0<0||c1<0) continue; sh|=1ULL<<(6*c0+c1); sh|=1ULL<<(6*(c0^1)+(c1^1)); }
      int ncons; auto it=memo[th].find(sh);
      if(it!=memo[th].end()) ncons=it->second; else { ncons=0;
        for(auto& t0: tops) for(auto& t1: tops){ int f[6]; for(int i=0;i<6;i++) f[i]=i;
          auto fd=[&](int x){ while(f[x]!=x) x=f[x]; return x; };
          for(int c0=0;c0<6;c0++) for(int c1=0;c1<6;c1++) if(sh>>(6*c0+c1)&1){ int x=fd(t0[c0]), y=fd(3+t1[c1]); if(x!=y) f[x]=y; }
          bool ok = fd(0)!=fd(1) && fd(0)!=fd(2) && fd(1)!=fd(2) && fd(3)!=fd(4) && fd(3)!=fd(5) && fd(4)!=fd(5);
          if(ok) ncons++; }
        memo[th][sh]=ncons; }
      cnt[th][type]++; hist[th][{type,ncons}]++; } }
  array<long,4> C; C.fill(0); long M=0; map<pair<int,int>,long> H; size_t nsh=0; set<unsigned long long> allsh;
  for(int t=0;t<nt;t++){ for(int i=0;i<4;i++) C[i]+=cnt[t][i]; M+=multi[t]; for(auto& h: hist[t]) H[h.first]+=h.second; for(auto& m: memo[t]) allsh.insert(m.first); } nsh=allsh.size();
  printf("pairs of planes: %ld; by geometric type: A %ld, B %ld, T %ld, none %ld; pairs with more than one type %ld; distinct share matrices %zu\n", (long)P0.size()*(long)P1.size(), C[0],C[1],C[2],C[3], M, nsh);
  const char* nm[4]={"A","B","T","none"};
  for(auto& h: H) printf("  type %s: number of consistent pairs of tops %d: %ld configurations\n", nm[h.first.first], h.first.second, h.second);
  return 0;
}
