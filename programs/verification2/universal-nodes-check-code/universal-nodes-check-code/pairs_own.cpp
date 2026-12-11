// pairs_own.cpp -- Verifier 2.  Own enumeration of the consistent pairs (pattern on T_g, identification of blocks) against the reference
// pattern pi_0 on T_32 (structure/universal-nodes-N2-N3.md, Section 5), written from the definitions:
//   pi_0 = pattern of the level-6 system (0; 4,8,16; 0) cut down to the directions a < 32; classes Y0_i, mixture classes M0_c.
//   For g = 1..31: all level-5 patterns pi on T_g (systems (p; f1,f2,f3; eps) with p, f_i running over the 32 vectors that have the lowest
//   bit of g cleared, f1,f2,f3 independent); for every partial injection sigma of {0,1,2,3} into {0,1,2,3} (209 of them):
//     1. a label of G in Y0_i and Y_j           -> sigma(i) = j
//     2. a label of G in M0_c and Y_j           -> sigma(c) = j or sigma(c+2) = j
//     3. a label of G in Y0_i and M_c'          -> sigma(i) in {c', c'+2}
//     4. a label of G in M0_c and M_c'          -> sigma(c) or sigma(c+2) in {c', c'+2}
// Output: one line per consistent pair: g, types of the flat for pi_0 and for pi, system, sigma, node string (the 48 Q-bar labels of pi_0 in
// blocks 0..3, the 48 Q-bar labels of pi in the identified blocks or in new blocks).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull; typedef unsigned __int128 u128;
static inline int par(unsigned v){ return __builtin_parity(v); }
static const int CLS[4][3][2]={{{1,0},{4,0},{7,0}},{{1,1},{5,0},{6,0}},{{3,0},{4,1},{5,1}},{{3,1},{6,1},{7,1}}};
static int cls2set[8][2];
struct Pat { u128 Y[4], M[2]; ull dirF, W; int p,e1,e2,e3,eps; };
static inline u128 bit(int i){ return (u128)1<<i; }
static Pat mk(int p,int e1,int e2,int e3,int eps){ Pat q; memset(&q,0,sizeof q);
  for(int a=1;a<64;a++) for(int b=0;b<2;b++){ int al=par(a&e1)+2*par(a&e2)+4*par(a&e3), c=par(a&p)^b^eps; int i=2*(a-1)+b;
    if(al==0) continue; if(al==2){ q.M[c]|=bit(i); continue; } q.Y[cls2set[al][c]]|=bit(i); }
  q.p=p; q.e1=e1; q.e2=e2; q.e3=e3; q.eps=eps; q.dirF=0; for(int m=1;m<8;m++) q.dirF|=1ULL<<(((m&1)?e1:0)^((m&2)?e2:0)^((m&4)?e3:0)); q.W=(1ULL<<e1)|(1ULL<<e3)|(1ULL<<(e1^e3)); return q; }
typedef array<u128,4> Key;
static u128 LT6(int n){ u128 m=0; for(int a=1;a<64;a++) if(!par(a&n)) m|=(u128)3<<(2*(a-1)); return m; }
int main(){
  memset(cls2set,-1,sizeof cls2set); for(int j=0;j<4;j++) for(int t=0;t<3;t++) cls2set[CLS[j][t][0]][CLS[j][t][1]]=j;
  u128 L32=LT6(32); Pat P0=mk(0,4,8,16,0); for(int j=0;j<4;j++) P0.Y[j]&=L32; P0.M[0]&=L32; P0.M[1]&=L32;
  // the 209 partial injections
  vector<array<int,4>> SG; { array<int,4> s; for(s[0]=-1;s[0]<4;s[0]++) for(s[1]=-1;s[1]<4;s[1]++) for(s[2]=-1;s[2]<4;s[2]++) for(s[3]=-1;s[3]<4;s[3]++){ bool ok=true; for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) if(s[i]>=0&&s[i]==s[j]) ok=false; if(ok) SG.push_back(s); } }
  fprintf(stderr,"partial injections %zu\n", SG.size());
  long long npat=0, ncons=0; map<string,long long> byType; long long typeDiff=0; map<int,long long> perG;
  static const char DG[]="0123456789abcdefghijklmnopqrstuvwxyz";
  for(int g=1;g<32;g++){ u128 Lg=LT6(g), LG=Lg&L32; int lb=g&-g; vector<int> reps; for(int v=0;v<64;v++) if(!(v&lb)) reps.push_back(v);
    set<Key> seen; char t0= !(P0.dirF>>g&1)? 'O' : (P0.W>>g&1)? 'W':'T';
    for(int p: reps) for(int f1: reps){ if(!f1) continue; for(int f2: reps){ if(!f2||f2==f1) continue; for(int f3: reps){ if(!f3||f3==f1||f3==f2||f3==(f1^f2)) continue;
      for(int eps=0;eps<2;eps++){ Pat q=mk(p,f1,f2,f3,eps); for(int j=0;j<4;j++) q.Y[j]&=Lg; q.M[0]&=Lg; q.M[1]&=Lg;
        Key k={q.Y[0],q.Y[1],q.Y[2],q.Y[3]}; sort(k.begin(),k.end()); if(!seen.insert(k).second) continue; npat++;
        // type of the flat G inside T_g for pi: normal 32 modulo g against dir F(pi) + <g> and W(pi) + <g>
        auto inSpan=[&](ull S,int v){ return (S>>v&1) || (S>>(v^g)&1); };
        char t1= !inSpan(q.dirF,32)? 'O' : inSpan(q.W,32)? 'W':'T';
        // constraints from the 30 labels of G
        bool c1[4][4]={{0}}, c2[2][4]={{0}}, c3[4][2]={{0}}, c4[2][2]={{0}};
        for(int l=0;l<126;l++){ if(!(LG>>l&1)) continue; int i0=-1, m0=-1, j1=-1, m1=-1;
          for(int j=0;j<4;j++){ if(P0.Y[j]>>l&1) i0=j; if(q.Y[j]>>l&1) j1=j; } for(int c=0;c<2;c++){ if(P0.M[c]>>l&1) m0=c; if(q.M[c]>>l&1) m1=c; }
          if(i0>=0&&j1>=0) c1[i0][j1]=true; if(m0>=0&&j1>=0) c2[m0][j1]=true; if(i0>=0&&m1>=0) c3[i0][m1]=true; if(m0>=0&&m1>=0) c4[m0][m1]=true; }
        for(auto& s: SG){ bool ok=true;
          for(int i=0;i<4&&ok;i++) for(int j=0;j<4;j++) if(c1[i][j] && s[i]!=j){ ok=false; break; }
          for(int c=0;c<2&&ok;c++) for(int j=0;j<4;j++) if(c2[c][j] && s[c]!=j && s[c+2]!=j){ ok=false; break; }
          for(int i=0;i<4&&ok;i++) for(int c=0;c<2;c++) if(c3[i][c] && s[i]!=c && s[i]!=c+2){ ok=false; break; }
          for(int c=0;c<2&&ok;c++) for(int d=0;d<2;d++) if(c4[c][d] && !(s[c]==d||s[c]==d+2||s[c+2]==d||s[c+2]==d+2)){ ok=false; break; }
          if(!ok) continue; ncons++; perG[g]++; string ty; ty+=t0; ty+=t1; byType[ty]++; if(t0!=t1) typeDiff++;
          // node
          string nd(126,'.'); int inv[4]={-1,-1,-1,-1}; for(int i=0;i<4;i++) if(s[i]>=0) inv[s[i]]=i; int nb=4; int blk2[4]; for(int j=0;j<4;j++) blk2[j]= inv[j]>=0? inv[j] : nb++;
          bool clash=false;
          for(int l=0;l<126;l++){ for(int i=0;i<4;i++) if(P0.Y[i]>>l&1) nd[l]=DG[i]; for(int j=0;j<4;j++) if(q.Y[j]>>l&1){ if(nd[l]!='.' && nd[l]!=DG[blk2[j]]) clash=true; nd[l]=DG[blk2[j]]; } }
          if(clash){ fprintf(stderr,"clash\n"); return 1; }
          printf("%d %c%c %d,%d,%d,%d,%d %d%d%d%d %s\n", g, t0, t1, p,f1,f2,f3,eps, s[0]+1,s[1]+1,s[2]+1,s[3]+1, nd.c_str()); } } } } }
  }
  fprintf(stderr,"patterns tested %lld (per flat %lld); consistent pairs %lld; by types (flat for pi_0, flat for pi):", npat, npat/31, ncons); for(auto& kv: byType) fprintf(stderr," %s %lld", kv.first.c_str(), kv.second);
  fprintf(stderr,"; pairs with different types %lld\nper g:", typeDiff); for(auto& kv: perG) fprintf(stderr," %d:%lld", kv.first, kv.second); fprintf(stderr,"\n");
  return 0; }
