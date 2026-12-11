// ucover.cpp -- Verifier 2.  Does a node contain an image of a universal node under G_6?
// G_6 = { (a,b) -> (La, b + u.a + s) : L in GL(6,2), u in F_2^6, s in F_2 } acting on the 126 labels (index 2(a-1)+b, a = 1..63).
// "Target T contains the image g(U)": every placed label of U goes to a placed label of T, and two placed labels of U lie in the same block
// of U if and only if their images lie in the same block of T.
//   ucover UNIV TARGETS [col]     UNIV: lines "name blockstring" (126 characters, '.' = free); TARGETS: lines whose field col (default: last) is a
//                                 block string of 126 characters.  For every target and every universal node: exhaustive search for g
//                                 (backtracking over the images of a basis chosen among the placed directions of U); every g found is
//                                 re-checked by a separate routine that applies it label by label.
// Output: one line per target: the names of the universal nodes found, each with the map (images of the 6 basis vectors 1,2,4,8,16,32; u; s).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
static inline int par(int v){ return __builtin_parity(v); }
struct Node { string name; int blk[126]; };
static bool parse(const string& s, int* blk){ if(s.size()!=126) return false; map<char,int> id; for(int i=0;i<126;i++){ if(s[i]=='.'){ blk[i]=-1; continue; } auto it=id.find(s[i]); if(it==id.end()) it=id.emplace(s[i],(int)id.size()).first; blk[i]=it->second; } return true; }
struct Emb { const int* A; const int* B; int basis[6], dirA[64]; int img[64], uu[64], S; int mAB[64], mBA[64]; vector<int> trail; bool found; long long steps;
  void chooseBasis(){ bool placed[64]; for(int a=1;a<64;a++) placed[a]= A[2*(a-1)]>=0 || A[2*(a-1)+1]>=0; vector<char> span(64,0); span[0]=1; int nb=0;
    while(nb<6){ int best=-1, bs=-1; for(int a=1;a<64;a++){ if(span[a]) continue; int sc= placed[a]? 1000:0; for(int x=1;x<64;x++) if(span[x] && placed[x^a]) sc++; if(sc>bs){ bs=sc; best=a; } }
      basis[nb++]=best; vector<int> add; for(int x=0;x<64;x++) if(span[x]) add.push_back(x^best); for(int x: add) span[x]=1; }
    for(int m=0;m<64;m++){ int a=0; for(int i=0;i<6;i++) if(m>>i&1) a^=basis[i]; dirA[m]=a; } }
  bool place(int m){ int c=dirA[m]; for(int b=0;b<2;b++){ int r=A[2*(c-1)+b]; if(r<0) continue; int l=B[2*(img[m]-1)+(b^uu[m]^S)]; if(l<0) return false;
      if(mAB[r]<0&&mBA[l]<0){ mAB[r]=l; mBA[l]=r; trail.push_back(r); } else if(mAB[r]!=l||mBA[l]!=r) return false; } return true; }
  void undo(size_t k){ while(trail.size()>k){ int r=trail.back(); trail.pop_back(); mBA[mAB[r]]=-1; mAB[r]=-1; } }
  void rec(int i, unsigned long long span){ if(found) return; if(i==6){ found=true; return; } int e=1<<i;
    for(int v=1;v<64&&!found;v++){ if(span>>v&1) continue;
      for(int ui=0;ui<2&&!found;ui++){ size_t mark=trail.size(); bool ok=true; unsigned long long sp2=span; steps++;
        for(int t=0;t<e&&ok;t++){ int m=e|t; img[m]=v^img[t]; uu[m]=ui^uu[t]; sp2|=1ULL<<img[m]; if(!place(m)) ok=false; }
        if(ok){ rec(i+1,sp2); if(found) return; }
        undo(mark); } } }
  bool run(const int* a, const int* b){ A=a; B=b; chooseBasis(); found=false; steps=0;
    for(S=0;S<2&&!found;S++){ for(int j=0;j<64;j++) mAB[j]=mBA[j]=-1; trail.clear(); img[0]=0; uu[0]=0; rec(0,1ULL); if(found) return true; } return false; }
  // the map found, as images of the standard basis: g(a,b) = (La, b + phi(a) + S') ; returned as L[64], fl[64] (flip of (a,0)), on all directions
  void fullMap(int* L, int* fl){ for(int m=1;m<64;m++){ L[dirA[m]]=img[m]; fl[dirA[m]]=uu[m]^S; } L[0]=0; fl[0]=0; }
};
// independent re-check: L linear bijection, flips affine with constant s, placement and block structure
static bool recheck(const int* A, const int* B, const int* L, const int* fl, int& sOut){
  int cnt[64]={0}; for(int a=1;a<64;a++){ if(L[a]<1||L[a]>63) return false; cnt[L[a]]++; } for(int a=1;a<64;a++) if(cnt[a]!=1) return false;
  int s=fl[1]^fl[2]^fl[3]; sOut=s;
  for(int a=1;a<64;a++) for(int b=1;b<64;b++){ if(a==b) continue; if(L[a^b]!=(L[a]^L[b])) return false; if(fl[a^b]!=(fl[a]^fl[b]^s)) return false; }
  map<int,int> f, r; for(int a=1;a<64;a++) for(int b=0;b<2;b++){ int x=A[2*(a-1)+b]; if(x<0) continue; int y=B[2*(L[a]-1)+(b^fl[a])]; if(y<0) return false;
      auto i1=f.find(x); if(i1==f.end()) f[x]=y; else if(i1->second!=y) return false; auto i2=r.find(y); if(i2==r.end()) r[y]=x; else if(i2->second!=x) return false; }
  return true; }
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: ucover UNIV TARGETS [col]\n"); return 2; }
  vector<Node> U; { ifstream in(argv[1]); string nm, s; while(in>>nm>>s){ Node n; n.name=nm; if(!parse(s,n.blk)){ fprintf(stderr,"universal node string\n"); return 2; } U.push_back(n); } }
  int col= argc>3? atoi(argv[3]) : -1;
  vector<string> lines, strs; { ifstream in(argv[2]); string line; while(getline(in,line)){ if(line.empty()||line[0]=='#') continue; istringstream is(line); vector<string> t; string x; while(is>>x) t.push_back(x); if(t.empty()) continue;
      string s= col<0? t.back() : t[col]; if(s.size()!=126) continue; lines.push_back(line); strs.push_back(s); } }
  int n=strs.size(); vector<string> out(n); vector<vector<char>> hit(n, vector<char>(U.size(),0)); long long bad=0, steps=0;
  #pragma omp parallel for schedule(dynamic,16) reduction(+:bad,steps)
  for(int i=0;i<n;i++){ int B[126]; parse(strs[i],B); Emb E; string o;
    for(size_t k=0;k<U.size();k++){ if(E.run(U[k].blk,B)){ int L[64], fl[64], s; E.fullMap(L,fl); if(!recheck(U[k].blk,B,L,fl,s)){ bad++; continue; } hit[i][k]=1;
        char buf[200]; int u=0; for(int j=0;j<6;j++) if(fl[1<<j]^s) u|=1<<j; snprintf(buf,sizeof buf," %s L=%d,%d,%d,%d,%d,%d u=%d s=%d", U[k].name.c_str(), L[1],L[2],L[4],L[8],L[16],L[32], u, s); o+=buf; }
      steps+=E.steps; }
    out[i]=o; }
  map<string,long long> hist; for(int i=0;i<n;i++){ string key; for(size_t k=0;k<U.size();k++) if(hit[i][k]){ key+=U[k].name; key+=' '; } if(key.empty()) key="NONE"; hist[key]++; printf("%d%s\n", i, out[i].empty()? " NONE" : out[i].c_str()); }
  printf("# targets %d; universal nodes %zu; maps found that failed the re-check: %lld; search steps %lld\n", n, U.size(), bad, steps);
  for(auto& kv: hist) printf("# contained universal nodes [%s]: %lld targets\n", kv.first.c_str(), kv.second);
  return 0; }
