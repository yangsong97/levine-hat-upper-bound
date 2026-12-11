// dpat_own.cpp -- Verifier 2.  Own enumeration of the consistent cases of Theorem D (structure/universal-nodes-D.md), written from its
// Sections 1 to 3 (definitions (D1), (D2); Steps 2 to 5), not from the structure agent's program.
//   dpat_own MODE PREFIX [cases]   MODE = DT | QD | DD   (DD writes PREFIX.cases only with the third argument: 330 MB)
// First member on T_32 (labels a < 32):
//   kind D (DT, DD): reference plane {0,1,2,3}: alpha = a.1, beta = a.2, gamma = b; classes C_{alpha beta gamma}; reference top
//       {C100,C010} -> X_0, {C101,C110} -> X_1, {C011,C111} -> X_2; free label l = any of the 48 class labels;
//   member of B* (QD): pattern pi_0 (alpha = a >> 2, c = b; table of the lift lemma), blocks B_0..B_3, mixture labels M_c.
// Second member on T_g, g = 1..31, read in F_2^6/<g>: all planes (p,u,v) (representatives with the lowest bit of g cleared; planes told
//   apart by their six classes), the 8 tops, blocks X'_0..X'_2; kind D (QD, DD): free label l' = any of its 48 class labels.
// Identification sigma: partial injection {X'_0,X'_1,X'_2} -> blocks of the first member (34 or 73).
// Consistent: (1) a label placed by both patterns (a free label is placed by neither pattern for its own member) in F_j and X'_i forces
//   sigma(i) = j; (2) QD: a mixture label of class (2,c) placed by the second pattern in X'_i forces sigma(i) in {c, c+2}.
// Left out (Step 4): the free label of a D member is placed by the other pattern in a block that sigma identifies with its home block.
// Node of a case: labels of the first pattern without l -> 0..n-1; labels of the second pattern without l' -> sigma(i), or a new block.
// Classes (DT, DD): union-find under maps of G_6 that fix T_32 and the reference plane and top (my own list, generated here; each map is
//   applied to every node as a permutation of the 126 labels computed from the point sets, and the image must be a listed node).
// Modes TT (top-blind, top-blind) and QT (B*, top-blind): the same enumeration without free labels (for the parents).
// Output: PREFIX.cases (one line per case: g l l' sigma node parent), PREFIX.reps (one line per class: number size g l l' node parent), summary
//   on stderr.  parent = the node with every free label put into its home block; the free labels are written as capital letters
//   (A = block 0, B = block 1, ...).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned __int128 u128; typedef unsigned long long ull;
static inline int par(unsigned v){ return __builtin_parity(v); }
static inline u128 bit(int i){ return (u128)1<<i; }
static inline bool has(u128 m, int i){ return (m>>i)&1; }
static string canonStr(const signed char* blk){ string s(126,'.'); int mp[64]; for(int i=0;i<64;i++) mp[i]=-1; int k=0; static const char DG[]="0123456789abcdefghijklmnopqrstuvwxyz";
  for(int i=0;i<126;i++){ if(blk[i]<0) continue; if(mp[(int)blk[i]]<0) mp[(int)blk[i]]=k++; s[i]=DG[mp[(int)blk[i]]]; } return s; }
static string canonMarked(const signed char* blk, const bool* mk){ string s(126,'.'); int mp[64]; for(int i=0;i<64;i++) mp[i]=-1; int k=0; static const char DG[]="0123456789abcdefghijklmnopqrstuvwxyz";
  for(int i=0;i<126;i++){ if(blk[i]<0) continue; if(mp[(int)blk[i]]<0) mp[(int)blk[i]]=k++; s[i]= mk[i]? (char)('A'+mp[(int)blk[i]]) : DG[mp[(int)blk[i]]]; } return s; }
struct CaseRec { int g; short l, lp; signed char sg[3]; };
// ---- maps of G_6 as permutations of the 126 labels, from the point sets
static ull LMASK[126]; static unordered_map<ull,int> LIDX;
static void initLabels(){ for(int a=1;a<64;a++) for(int b=0;b<2;b++){ ull m=0; for(int x=0;x<64;x++) if(par(a&x)^b) m|=1ULL<<x; LMASK[2*(a-1)+b]=m; LIDX[m]=2*(a-1)+b; } }
struct Map { int A[6]; int t; int e; int perm[126]; int img(int x) const { int y=t; for(int i=0;i<6;i++) if(x>>i&1) y^=A[i]; return y; } int lin(int x) const { int y=0; for(int i=0;i<6;i++) if(x>>i&1) y^=A[i]; return y; } };
static bool finish(Map& M){ int im[64]; ull seen=0; for(int x=0;x<64;x++){ im[x]=M.img(x); seen|=1ULL<<im[x]; } if(seen!=~0ULL) return false;
  for(int i=0;i<126;i++){ ull m=0; for(int x=0;x<64;x++) if(LMASK[i]>>x&1) m|=1ULL<<im[x]; if(M.e) m=~m; auto it=LIDX.find(m); if(it==LIDX.end()) return false; M.perm[i]=it->second; } return true; }
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: dpat_own DT|QD|DD PREFIX\n"); return 2; }
  string mode=argv[1], prefix=argv[2]; const bool firstD= mode=="DT"||mode=="DD"||mode=="TT", firstFree= mode=="DT"||mode=="DD", secondD= mode=="QD"||mode=="DD"; if(mode!="DT"&&mode!="QD"&&mode!="DD"&&mode!="TT"&&mode!="QT") return 2;
  initLabels();
  // ---- first member
  int n; u128 F[4]={0,0,0,0}, Mx[2]={0,0}; vector<int> firstLabels;      // F_j: all pattern/class labels of the first member in block j
  if(firstD){ n=3; for(int a=1;a<32;a++){ int al=a&1, be=(a>>1)&1; if(!al&&!be) continue; for(int b=0;b<2;b++){ int ga=b; int j;
        if(al&&!be) j= ga==0? 0:1;            // C100 -> X0, C101 -> X1
        else if(!al&&be) j= ga==0? 0:2;       // C010 -> X0, C011 -> X2
        else j= ga==0? 1:2;                   // C110 -> X1, C111 -> X2
        F[j]|=bit(2*(a-1)+b); firstLabels.push_back(2*(a-1)+b); } } }
  else { n=4; static const int TAB[8][2]={{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};
    for(int a=1;a<32;a++) for(int b=0;b<2;b++){ int al=a>>2, i=2*(a-1)+b; if(TAB[al][b]==-1) continue; if(TAB[al][b]==-2) Mx[b]|=bit(i); else F[TAB[al][b]]|=bit(i); } }
  if(firstLabels.size()!= (firstD? 48u:0u)){ fprintf(stderr,"first member\n"); return 1; }
  // ---- tops and identifications
  vector<array<array<int,2>,3>> TOPS;
  for(int a=1;a<6;a++){ vector<int> rest; for(int x=1;x<6;x++) if(x!=a) rest.push_back(x);
    for(int k=1;k<4;k++){ int b0=rest[0], b1=rest[k]; vector<int> r2; for(int x: rest) if(x!=b0&&x!=b1) r2.push_back(x);
      array<array<int,2>,3> m={{{0,a},{b0,b1},{r2[0],r2[1]}}}; bool ok=true; for(auto& pr: m) if(pr[0]/2==pr[1]/2) ok=false; if(ok) TOPS.push_back(m); } }
  vector<array<int,3>> SG; { array<int,3> s; for(s[0]=-1;s[0]<n;s[0]++) for(s[1]=-1;s[1]<n;s[1]++) for(s[2]=-1;s[2]<n;s[2]++){ bool ok=true; for(int i=0;i<3;i++) for(int j=i+1;j<3;j++) if(s[i]>=0&&s[i]==s[j]) ok=false; if(ok) SG.push_back(s); } }
  fprintf(stderr,"mode %s: first member %s (%d blocks); tops %zu; partial injections %zu\n", mode.c_str(), firstD?"kind D":"B*", n, TOPS.size(), SG.size());
  // ---- enumeration
  vector<vector<CaseRec>> recs(32); vector<vector<string>> nodeStr(32), parStr(32); long long nPlanes=0, nPairs=0, nFreePlacedByOther=0, nOmitted=0, nHomeClash=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:nPlanes,nPairs,nFreePlacedByOther,nOmitted,nHomeClash)
  for(int g=1;g<32;g++){ int lb=g&-g; vector<int> reps; for(int v=0;v<64;v++) if(!(v&lb)) reps.push_back(v);
    set<array<u128,6>> seenPl;
    for(int p: reps) for(int u: reps){ if(!u) continue; for(int v: reps){ if(!v||v==u) continue;
      u128 C[6]={0,0,0,0,0,0};
      for(int a=1;a<64;a++){ if(par(a&g)) continue; int al=par(a&u), be=par(a&v); if(!al&&!be) continue; int t= (al&&!be)?0 : (!al&&be)?1 : 2; for(int b=0;b<2;b++) C[2*t+(par(a&p)^b)]|=bit(2*(a-1)+b); }
      array<u128,6> key; for(int k=0;k<6;k++) key[k]=C[k]; sort(key.begin(),key.end()); if(!seenPl.insert(key).second) continue; nPlanes++;
      vector<int> secLabels; u128 allSec=0; for(int k=0;k<6;k++) allSec|=C[k]; for(int i=0;i<126;i++) if(has(allSec,i)) secLabels.push_back(i);
      for(size_t ti=0;ti<TOPS.size();ti++){ u128 X[3]; for(int i=0;i<3;i++) X[i]=C[TOPS[ti][i][0]]|C[TOPS[ti][i][1]];
        int nl= firstFree? 48:1, nlp= secondD? 48:1;
        for(int il=0;il<nl;il++){ int l= firstFree? firstLabels[il] : -1; int homeL=-1; if(l>=0) for(int j=0;j<n;j++) if(has(F[j],l)) homeL=j;
          for(int ilp=0;ilp<nlp;ilp++){ int lp= secondD? secLabels[ilp] : -1; int homeLp=-1; if(lp>=0) for(int i=0;i<3;i++) if(has(X[i],lp)) homeLp=i;
            nPairs++;
            u128 A[4], B[3]; for(int j=0;j<n;j++){ A[j]=F[j]; if(l>=0) A[j]&=~bit(l); } for(int i=0;i<3;i++){ B[i]=X[i]; if(lp>=0) B[i]&=~bit(lp); }
            // forced identifications
            int forced[3]; bool feas=true; for(int i=0;i<3&&feas;i++){ forced[i]=-1; for(int j=0;j<n;j++) if(A[j]&B[i]){ if(forced[i]>=0){ feas=false; break; } forced[i]=j; } }
            if(!feas) continue;
            int mixAllowed[3]; for(int i=0;i<3;i++){ mixAllowed[i]=-1; if(!firstD) for(int c=0;c<2;c++) if(B[i]&Mx[c]){ if(mixAllowed[i]>=0 && mixAllowed[i]!=c){ feas=false; } mixAllowed[i]=c; } }
            if(!feas) continue;
            // where the free labels are placed by the other pattern
            int lIn=-1; if(l>=0 && l!=lp) for(int i=0;i<3;i++) if(has(X[i],l)) lIn=i;                 // l placed by the second pattern in X'_lIn
            int lpIn=-1; if(lp>=0 && lp!=l) for(int j=0;j<n;j++) if(has(F[j],lp)) lpIn=j;              // l' placed by the first pattern in F_lpIn
            for(auto& s: SG){ bool ok=true;
              for(int i=0;i<3&&ok;i++){ if(forced[i]>=0 && s[i]!=forced[i]) ok=false; if(mixAllowed[i]>=0 && s[i]!=mixAllowed[i] && s[i]!=mixAllowed[i]+2) ok=false; }
              if(!ok) continue;
              if(lIn>=0 && s[lIn]==homeL){ nOmitted++; continue; }
              if(lpIn>=0 && s[homeLp]==lpIn){ nOmitted++; continue; }
              if(lIn>=0||lpIn>=0) nFreePlacedByOther++;
              signed char blk[126]; memset(blk,-1,sizeof blk); int nb=n; int bn[3]; for(int i=0;i<3;i++) bn[i]= s[i]>=0? s[i] : nb++;
              for(int j=0;j<n;j++) for(int i2=0;i2<126;i2++) if(has(A[j],i2)) blk[i2]=(signed char)j;
              bool clash=false; for(int i=0;i<3;i++) for(int i2=0;i2<126;i2++) if(has(B[i],i2)){ if(blk[i2]>=0 && blk[i2]!=bn[i]) clash=true; blk[i2]=(signed char)bn[i]; }
              if(clash){ fprintf(stderr,"clash\n"); exit(1); }
              CaseRec r; r.g=g; r.l=(short)l; r.lp=(short)lp; for(int i=0;i<3;i++) r.sg[i]=(signed char)s[i]; recs[g].push_back(r); nodeStr[g].push_back(canonStr(blk));
              // parent: the node with every free label put into its home block; free labels marked (capital letter)
              signed char pb[126]; memcpy(pb,blk,126); bool mk[126]; memset(mk,0,sizeof mk);
              if(l>=0){ if(pb[l]>=0) nHomeClash++; pb[l]=(signed char)homeL; mk[l]=true; }
              if(lp>=0){ int hb=bn[homeLp]; if(pb[lp]>=0 && pb[lp]!=hb) nHomeClash++; pb[lp]=(signed char)hb; mk[lp]=true; }
              parStr[g].push_back(canonMarked(pb,mk)); } } } } } }
    if(seenPl.size()!=1240){ fprintf(stderr,"planes %zu for g=%d\n", seenPl.size(), g); exit(1); } }
  vector<CaseRec> cases; vector<string> nodes, parents; map<int,long long> perG; for(int g=1;g<32;g++){ perG[g]=recs[g].size(); for(size_t k=0;k<recs[g].size();k++){ cases.push_back(recs[g][k]); nodes.push_back(std::move(nodeStr[g][k])); parents.push_back(std::move(parStr[g][k])); } }
  fprintf(stderr,"cases in which a free label is placed in the node, or the two home blocks of a common free label differ: %lld\n", nHomeClash);
  size_t NC=cases.size();
  fprintf(stderr,"planes %lld (1240 per g); (plane, top, free label(s)) tested %lld; consistent cases %zu; left out by Step 4 (free label in its home block): %lld; consistent cases in which a free label is placed by the other member: %lld\n", nPlanes, nPairs, NC, nOmitted, nFreePlacedByOther);
  fprintf(stderr,"per g:"); for(auto& kv: perG) if(kv.second) fprintf(stderr," %d:%lld", kv.first, kv.second); fprintf(stderr,"\n");
  unordered_map<string,int> idx; idx.reserve(NC*2); long long dupNode=0; for(size_t k=0;k<NC;k++){ auto it=idx.find(nodes[k]); if(it!=idx.end()){ dupNode++; continue; } idx.emplace(nodes[k],(int)k); }
  { map<pair<int,int>,long long> hs; for(size_t k=0;k<NC;k++){ int np=0; set<char> bl; for(char ch: nodes[k]) if(ch!='.'){ np++; bl.insert(ch); } hs[{np,(int)bl.size()}]++; }
    fprintf(stderr,"distinct node strings %zu (cases with a node string already seen: %lld); by (placed labels, blocks):", idx.size(), dupNode); for(auto& kv: hs) fprintf(stderr," (%d,%d): %lld", kv.first.first, kv.first.second, kv.second); fprintf(stderr,"\n"); }
  if(mode!="DD" || argc>3){ FILE* f=fopen((prefix+".cases").c_str(),"w"); for(size_t k=0;k<NC;k++) fprintf(f,"%d %d %d %d%d%d %s %s\n", cases[k].g, cases[k].l, cases[k].lp, cases[k].sg[0]+1, cases[k].sg[1]+1, cases[k].sg[2]+1, nodes[k].c_str(), parents[k].c_str()); fclose(f); }
  if(!firstD){ fprintf(stderr,"no classes computed in mode QD (all nodes go to the exhaustive containment search)\n"); return 0; }
  // ---- maps fixing T_32, the reference plane and the reference top
  vector<Map> GEN; auto idm=[](){ Map M; for(int i=0;i<6;i++) M.A[i]=1<<i; M.t=0; M.e=0; return M; };
  vector<Map> KAP(6);   // kappa_c: x -> x + (c.x) 32, c = 1,2,4,8,16 (index 0..4); index 5: x -> x + 32
  for(int ci=0;ci<5;ci++){ Map M=idm(); M.A[ci]^=32; if(!finish(M)) return 1; KAP[ci]=M; GEN.push_back(M); } { Map M=idm(); M.t=32; if(!finish(M)) return 1; KAP[5]=M; GEN.push_back(M); }
  for(int li=2;li<5;li++) for(int wi=0;wi<5;wi++){ if(wi==li) continue; Map M=idm(); M.A[li]^=1<<wi; if(!finish(M)) return 1; GEN.push_back(M); }   // shears x -> x + (lambda.x) w
  { int nsym=0; // the 48 maps of the plane: (x0,x1) -> B(x0,x1) + t, bits 2..5 fixed, with or without the exchange; keep those that preserve the three top blocks as a set partition
    for(int c0=1;c0<4;c0++) for(int c1=1;c1<4;c1++){ if(c1==c0) continue; for(int t=0;t<4;t++) for(int e=0;e<2;e++){ Map M=idm(); M.A[0]=c0; M.A[1]=c1; M.t=t; M.e=e; if(!finish(M)) return 1;
        bool ok=true; for(int j=0;j<3&&ok;j++){ int tgt=-1; for(int i=0;i<126&&ok;i++) if(has(F[j],i)){ int q=M.perm[i]; int jj=-1; for(int k=0;k<3;k++) if(has(F[k],q)) jj=k; if(jj<0) ok=false; else if(tgt<0) tgt=jj; else if(tgt!=jj) ok=false; } }
        if(ok){ nsym++; if(!(c0==1&&c1==2&&t==0&&e==0)) GEN.push_back(M); } } }
    fprintf(stderr,"maps of the reference plane (48) that preserve the reference top: %d; generators in all: %zu\n", nsym, GEN.size()); }
  // every generator must fix T_32 as a set and map the first pattern (three blocks) to itself
  for(auto& M: GEN){ for(int j=0;j<3;j++) for(int i=0;i<126;i++) if(has(F[j],i)){ int q=M.perm[i]; if(q>=62){ fprintf(stderr,"generator moves T_32\n"); return 1; } } }
  // ---- union-find
  vector<int> par_(NC); iota(par_.begin(),par_.end(),0); function<int(int)> find=[&](int x){ while(par_[x]!=x){ par_[x]=par_[par_[x]]; x=par_[x]; } return x; };
  long long notFound=0, images=0, freeMismatch=0; vector<int> keyOf(NC); for(size_t k=0;k<NC;k++) keyOf[k]=idx[nodes[k]];
  #pragma omp parallel for schedule(dynamic,4096) reduction(+:notFound,images,freeMismatch)
  for(size_t k=0;k<NC;k++){ if(keyOf[k]!=(int)k) continue; signed char blk[126], im[126], im2[126]; map<char,int> id; for(int i=0;i<126;i++){ char ch=nodes[k][i]; blk[i]= ch=='.'? -1 : (ch<='9'? ch-'0' : ch-'a'+10); }
    for(auto& M: GEN){ for(int i=0;i<126;i++) im[M.perm[i]]=blk[i]; int w=M.lin(cases[k].g); const signed char* res=im;
      if(w&32){ int low=(w&31)&-(w&31); int ci=__builtin_ctz(low); for(int i=0;i<126;i++) im2[KAP[ci].perm[i]]=im[i]; res=im2; }
      string s=canonStr(res); images++; auto it=idx.find(s); if(it==idx.end()){ notFound++; continue; }
      { // the case found must be the image case: same hyperplane, free labels = images of the free labels
        int l2=cases[k].l, lp2=cases[k].lp, g2=w; if(l2>=0) l2=M.perm[l2]; if(lp2>=0) lp2=M.perm[lp2];
        if(w&32){ int low=(w&31)&-(w&31); int ci=__builtin_ctz(low); if(l2>=0) l2=KAP[ci].perm[l2]; if(lp2>=0) lp2=KAP[ci].perm[lp2]; g2=w^32; }
        const CaseRec& c2=cases[it->second]; if(c2.g!=g2 || c2.l!=l2 || c2.lp!=lp2) freeMismatch++; }
      #pragma omp critical(uf)
      { int a=find((int)k), b=find(it->second); if(a!=b) par_[a]=b; } } }
  map<int,vector<int>> cls; for(size_t k=0;k<NC;k++) if(keyOf[k]==(int)k) cls[find((int)k)].push_back((int)k);
  fprintf(stderr,"images computed %lld; images that are not a listed node: %lld; images whose case has another hyperplane or other free labels than the images of the free labels: %lld; classes under my maps: %zu\n", images, notFound, freeMismatch, cls.size());
  { FILE* f=fopen((prefix+".reps").c_str(),"w"); map<long long,int> hs; int ci=0; for(auto& kv: cls){ int k=kv.second[0]; long long sz=0; for(int x: kv.second) sz++; hs[sz]++;
      fprintf(f,"%d %lld %d %d %d %s %s\n", ci++, sz, cases[k].g, cases[k].l, cases[k].lp, nodes[k].c_str(), parents[k].c_str()); } fclose(f);
    fprintf(stderr,"class sizes (size: number of classes):"); for(auto& kv: hs) fprintf(stderr," %lld: %d", kv.first, kv.second); fprintf(stderr,"\n"); }
  return 0; }
