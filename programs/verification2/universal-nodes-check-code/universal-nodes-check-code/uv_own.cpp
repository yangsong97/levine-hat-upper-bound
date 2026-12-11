// uv_own.cpp -- Verifier 2.  Own enumeration of the consistent triples (plane, top, identification) of structure/universal-nodes-UV.md,
// written from the definitions of its Section 2 (not from the structure agent's program):
//   reference pattern pi_0 on T_32: for a < 32, alpha = a >> 2, c = b; alpha = 0 free, alpha = 2 mixture M_c, else Y_j by the table.
//   For g = 1..31: T_g = { (a,b) : a.g = 0 }; planes rho = p + <u,v> of F_2^6/<g> (p, u, v run over the 32 vectors with the lowest bit of g
//   cleared; planes are told apart by their set of six classes); class of a label of T_g: (a.u, a.v, a.p + b), class labels: (a.u, a.v) != (0,0);
//   tops: the perfect matchings of the six classes in which no pair has two classes of the same (a.u, a.v)  (8 of them);
//   X_i = union of the two classes of pair i;  sigma: partial injection {0,1,2} -> {0,1,2,3} (73 of them);
//   consistent:  1. a label in Y_j and X_i  ->  sigma(i) = j;   2. a label in M_c and X_i  ->  sigma(i) in {c, c+2}.
// A triple is counted once per (set of six classes, matching, sigma); the same triple with the three top blocks in another order is recognised
// by its key (the set of pairs (label set of X_i, sigma(i))).
// Output (stdout): one line per consistent triple:  g  type-of-g  case  number-of-identified-blocks  sigma  p,u,v  top  node-string.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128;
static inline int par(unsigned v){ return __builtin_parity(v); }
static inline u128 bit(int i){ return (u128)1<<i; }
static int pc(u128 v){ return __builtin_popcountll((unsigned long long)v)+__builtin_popcountll((unsigned long long)(v>>64)); }
int main(){
  static const int TAB[8][2]={{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};   // row alpha, column b; -1 free, -2 mixture
  u128 Y[4]={0,0,0,0}, Mx[2]={0,0};
  for(int a=1;a<32;a++) for(int b=0;b<2;b++){ int al=a>>2, i=2*(a-1)+b; if(TAB[al][b]==-1) continue; if(TAB[al][b]==-2) Mx[b]|=bit(i); else Y[TAB[al][b]]|=bit(i); }
  if(pc(Y[0])+pc(Y[1])+pc(Y[2])+pc(Y[3])!=48 || pc(Mx[0])!=4 || pc(Mx[1])!=4){ fprintf(stderr,"pattern\n"); return 1; }
  vector<array<array<int,2>,3>> TOPS;                      // classes 0..5: index 2*type + gamma, type 0: (1,0), 1: (0,1), 2: (1,1)
  for(int a=1;a<6;a++){ vector<int> rest; for(int x=1;x<6;x++) if(x!=a) rest.push_back(x);
    for(int k=1;k<4;k++){ int b0=rest[0], b1=rest[k]; vector<int> r2; for(int x: rest) if(x!=b0&&x!=b1) r2.push_back(x);
      array<array<int,2>,3> m={{{0,a},{b0,b1},{r2[0],r2[1]}}}; bool ok=true; for(auto& pr: m) if(pr[0]/2==pr[1]/2) ok=false; if(ok) TOPS.push_back(m); } }
  vector<array<int,3>> SG; { array<int,3> s; for(s[0]=-1;s[0]<4;s[0]++) for(s[1]=-1;s[1]<4;s[1]++) for(s[2]=-1;s[2]<4;s[2]++){ bool ok=true; for(int i=0;i<3;i++) for(int j=i+1;j<3;j++) if(s[i]>=0&&s[i]==s[j]) ok=false; if(ok) SG.push_back(s); } }
  fprintf(stderr,"tops %zu, partial injections %zu\n", TOPS.size(), SG.size());
  long long nplanes=0, ntested=0, ntrip=0; map<string,array<long long,3>> stat; map<int,long long> perG; set<string> nodes; map<int,long long> byIdent;
  static const char DG[]="0123456789abcdefghijklmnopqrstuvwxyz";
  for(int g=1;g<32;g++){ int lb=g&-g; vector<int> reps; for(int v=0;v<64;v++) if(!(v&lb)) reps.push_back(v);
    char ty= (g&3)? 'O' : (g==4||g==16||g==20)? 'W' : 'T';   // dir F(pi_0) = multiples of 4 below 32; W = {e1, e3, e1+e3} = {4, 16, 20}
    set<array<u128,6>> seenPl; set<vector<pair<u128,int>>> seenTr; set<array<u128,6>> consPl; set<array<u128,3>> consPT; long long nTrG=0;
    for(int p: reps) for(int u: reps){ if(!u) continue; for(int v: reps){ if(!v||v==u) continue;
      u128 C[6]={0,0,0,0,0,0}; bool wd=true;
      for(int a=1;a<64;a++){ if(par(a&g)) continue; int al=par(a&u), be=par(a&v); if(!al&&!be) continue; int t= (al&&!be)?0 : (!al&&be)?1 : 2;
        for(int b=0;b<2;b++) C[2*t+(par(a&p)^b)]|=bit(2*(a-1)+b); }
      for(int k=0;k<6;k++) if(pc(C[k])!=8) wd=false; if(!wd){ fprintf(stderr,"class size\n"); return 1; }
      array<u128,6> key; for(int k=0;k<6;k++) key[k]=C[k]; sort(key.begin(),key.end()); if(!seenPl.insert(key).second) continue; nplanes++;
      bool in32=false; for(int m=0;m<8;m++){ int w=((m&1)?u:0)^((m&2)?v:0)^((m&4)?g:0); if(w==32) in32=true; } char cs= in32? 'V':'U';
      for(size_t ti=0;ti<TOPS.size();ti++){ u128 X[3]; for(int i=0;i<3;i++) X[i]=C[TOPS[ti][i][0]]|C[TOPS[ti][i][1]];
        int allowed[3];   // bit j (0..3): sigma(i) = j allowed; bit 4: undefined allowed
        for(int i=0;i<3;i++){ allowed[i]=31; for(int j=0;j<4;j++) if(X[i]&Y[j]) allowed[i]&=(1<<j); for(int c=0;c<2;c++) if(X[i]&Mx[c]) allowed[i]&=((1<<c)|(1<<(c+2))); }
        for(auto& s: SG){ ntested++; bool ok=true; for(int i=0;i<3;i++) if(!(allowed[i]>>(s[i]<0?4:s[i])&1)) ok=false; if(!ok) continue;
          vector<pair<u128,int>> tk; for(int i=0;i<3;i++) tk.push_back({X[i],s[i]}); sort(tk.begin(),tk.end()); if(!seenTr.insert(tk).second){ fprintf(stderr,"triple met twice\n"); return 1; }
          ntrip++; nTrG++; consPl.insert(key); array<u128,3> xs={X[0],X[1],X[2]}; sort(xs.begin(),xs.end()); consPT.insert(xs);
          int nid=0; for(int i=0;i<3;i++) if(s[i]>=0) nid++; byIdent[nid]++;
          string nd(126,'.'); int nb=4; int blk[3]; for(int i=0;i<3;i++) blk[i]= s[i]>=0? s[i] : nb++;
          for(int l=0;l<126;l++){ for(int j=0;j<4;j++) if(Y[j]>>l&1) nd[l]=DG[j]; }
          for(int l=0;l<126;l++) for(int i=0;i<3;i++) if(X[i]>>l&1){ if(nd[l]!='.' && nd[l]!=DG[blk[i]]){ fprintf(stderr,"clash\n"); return 1; } nd[l]=DG[blk[i]]; }
          nodes.insert(nd);
          printf("%d %c %c %d %d%d%d %d,%d,%d %zu %s\n", g, ty, cs, nid, s[0]+1,s[1]+1,s[2]+1, p,u,v, ti, nd.c_str()); } } } }
    string k2; k2+=ty; auto& st=stat[k2]; (void)st;
    // per (type, case) statistics need the case of each consistent plane: recompute from the sets (case is constant here per g? counted below)
    perG[g]=nTrG; char buf[8]; snprintf(buf,sizeof buf,"%c",ty); stat[buf][0]+=consPl.size(); stat[buf][1]+=consPT.size(); stat[buf][2]+=nTrG;
    if((long long)seenPl.size()!=1240){ fprintf(stderr,"g=%d: %zu planes\n", g, seenPl.size()); return 1; } }
  fprintf(stderr,"planes %lld (1240 for each of the 31 normals), triples tested %lld, consistent triples %lld, distinct nodes %zu\n", nplanes, ntested, ntrip, nodes.size());
  fprintf(stderr,"by type of g: consistent planes / (plane, top) / triples:"); for(auto& kv: stat) fprintf(stderr,"  %s %lld / %lld / %lld", kv.first.c_str(), kv.second[0], kv.second[1], kv.second[2]);
  fprintf(stderr,"\nby number of identified top blocks:"); for(auto& kv: byIdent) fprintf(stderr," %d:%lld", kv.first, kv.second);
  fprintf(stderr,"\nper g:"); for(auto& kv: perG) if(kv.second) fprintf(stderr," %d:%lld", kv.first, kv.second); fprintf(stderr,"\n");
  return 0; }
