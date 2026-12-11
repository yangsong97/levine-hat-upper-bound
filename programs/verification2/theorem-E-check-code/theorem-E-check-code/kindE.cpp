// kindE.cpp -- Verifier 2.  Own test for the fourth kind (kind E) of structure/new-kind-4724.md, written from the definition in its Section 2:
//   a level-5 partition Q is 4-blind for an affine hyperplane Pi = {x : n.x = c} of the point space if any two labels with the same
//   non-constant restriction to Pi lie in one block, i.e. (a,b) and (a+n, b+c) share a block for every a not in {0, n};
//   then the 60 labels that are not constant on Pi form a level-4 partition Q_4 (label (a,b) -> (a', b + a.x0), a'_i = a.e_i for a basis
//   e_1..e_4 of the direction space n^perp of Pi and a point x0 of Pi), and the two labels (n,0), (n,1) are the sub-labels of Pi.
//   (E60)  for some Pi, Q is 4-blind and Q_4 is equivalent under G_4 (the 645,120 maps (a',b') -> (L a', b' + u.a' + s)) to
//          Q_4^* = 010123020404030515150525454535  (block ids in the order 2(a'-1)+b').
//   kind E = (E60) and at least one of the two sub-labels of Pi is a block by itself (the 13 lifts that give the 11 orbits of the note).
// The choice of the basis and of x0 changes Q_4 by an affine map of F_2^4 only, so the test does not depend on it.
//   usage: kindE FILE        (first field of each line: 62 characters, block ids in the label order 2(a-1)+b, a = 1..31)
//   output: one line per input line:  string  E60=<number of hyperplanes>  kindE=<0|1>  sub=<both_alone|one_alone|none_alone|->  plane=<n>,<c>
//           aff=<number of hyperplanes for which Q_4 is an image of Q_4^* under the affine maps alone, without the exchange b -> b+1>
#include <bits/stdc++.h>
using namespace std;
static inline int par(int v){ return __builtin_parity(v); }
static const char* QSTAR = "010123020404030515150525454535";
static string rgs(const int* blk, int n){ int mp[64]; for(int i=0;i<64;i++) mp[i]=-1; int k=0; string s(n,'?'); for(int i=0;i<n;i++){ if(mp[blk[i]]<0) mp[blk[i]]=k++; s[i]=char('0'+mp[blk[i]]); } return s; }
int main(int argc,char**argv){
  if(argc<2){ fprintf(stderr,"usage: kindE FILE\n"); return 1; }
  // orbit of Q_4^* under G_4
  int q[30]; for(int i=0;i<30;i++) q[i]=QSTAR[i]-'0';
  unordered_set<string> orbit; long ng=0; bool agl_eps=false; string eps_img;
  { int e[30]; for(int a=1;a<16;a++) for(int b=0;b<2;b++) e[2*(a-1)+(b^1)]=q[2*(a-1)+b]; eps_img=rgs(e,30); }
  unordered_set<string> orbitAGL;
  for(int c0=1;c0<16;c0++) for(int c1=1;c1<16;c1++) for(int c2=1;c2<16;c2++) for(int c3=1;c3<16;c3++){
    int img[16]; bool ok=true; img[0]=0; for(int a=1;a<16;a++){ img[a]=((a&1)?c0:0)^((a&2)?c1:0)^((a&4)?c2:0)^((a&8)?c3:0); if(!img[a]) { ok=false; break; } }
    if(!ok) continue; { int seen=0; for(int a=1;a<16;a++){ if(seen>>img[a]&1){ ok=false; break; } seen|=1<<img[a]; } } if(!ok) continue;
    for(int u=0;u<16;u++) for(int s=0;s<2;s++){ int im[30]; for(int a=1;a<16;a++) for(int b=0;b<2;b++) im[2*(img[a]-1)+(b^par(u&a)^s)]=q[2*(a-1)+b];
      string r=rgs(im,30); orbit.insert(r); if(!s) orbitAGL.insert(r); ng++; } }
  if(ng!=645120){ fprintf(stderr,"group size %ld\n",ng); return 1; }
  agl_eps = orbitAGL.count(eps_img)>0;
  printf("# kindE: Q_4^* = %s; G_4 has %ld maps; orbit of Q_4^* under G_4: %zu partitions (stabiliser order %ld); under the affine maps alone: %zu; the exchange b -> b+1 of Q_4^* is an affine image of Q_4^*: %s\n",
         QSTAR, ng, orbit.size(), ng/(long)orbit.size(), orbitAGL.size(), agl_eps?"yes":"no");
  FILE* f=fopen(argv[1],"r"); if(!f){ fprintf(stderr,"cannot open\n"); return 1; }
  char buf[4096]; long nl=0, nE60=0, nE=0, bad=0, nmulti=0, nblind=0; map<string,long> subc;
  while(fgets(buf,sizeof buf,f)){ if(buf[0]=='#'||buf[0]=='\n') continue; char s[4096]; if(sscanf(buf,"%4000s",s)!=1) continue; if(strlen(s)!=62){ bad++; continue; }
    int blk[62]; int mp[128]; for(int i=0;i<128;i++) mp[i]=-1; int k=0; for(int i=0;i<62;i++){ int ch=(unsigned char)s[i]; if(mp[ch]<0) mp[ch]=k++; blk[i]=mp[ch]; }
    int size[62]; for(int i=0;i<62;i++) size[i]=0; for(int i=0;i<62;i++) size[blk[i]]++;
    nl++; int e60=0, eaff=0; bool kE=false; const char* sub="-"; int pn=0, pc=0; bool anyblind=false;
    for(int n=1;n<32;n++) for(int c=0;c<2;c++){
      int e[4]; int ne=0; { vector<int> sp={0}; for(int x=1;x<32&&ne<4;x++){ if(par(n&x)) continue; if(find(sp.begin(),sp.end(),x)!=sp.end()) continue; e[ne++]=x; size_t m=sp.size(); for(size_t i=0;i<m;i++) sp.push_back(sp[i]^x); } }
      int x0=0; if(c){ for(int x=1;x<32;x++) if(par(n&x)){ x0=x; break; } }
      int b4[30]; for(int i=0;i<30;i++) b4[i]=-1; bool ok=true;
      for(int a=1;a<32&&ok;a++){ if(a==n) continue; int ap=0; for(int i=0;i<4;i++) if(par(a&e[i])) ap|=1<<i; if(!ap){ ok=false; break; }
        for(int b=0;b<2;b++){ int idx=2*(ap-1)+(b^par(a&x0)); int B=blk[2*(a-1)+b]; if(b4[idx]<0) b4[idx]=B; else if(b4[idx]!=B){ ok=false; break; } } }
      if(!ok) continue; anyblind=true;
      string r=rgs(b4,30); if(!orbit.count(r)) continue; if(orbitAGL.count(r)) eaff++;
      e60++; int s0=blk[2*(n-1)], s1=blk[2*(n-1)+1]; bool a0=size[s0]==1, a1=size[s1]==1; const char* sb= (a0&&a1)?"both_alone":(a0||a1)?"one_alone":"none_alone";
      if(e60==1||((a0||a1)&&!kE)){ sub=sb; pn=n; pc=c; } if(a0||a1) kE=true; }
    if(anyblind) nblind++; if(e60) nE60++; if(e60>1) nmulti++; if(kE) nE++; if(e60) subc[sub]++;
    printf("%s E60=%d kindE=%d sub=%s plane=%d,%d aff=%d\n", s, e60, kE?1:0, sub, pn, pc, eaff); }
  printf("# lines %ld (malformed %ld); 4-blind for some hyperplane: %ld; (E60): %ld (for more than one hyperplane: %ld); kind E: %ld; sub-labels of the (E60) lines:", nl, bad, nblind, nE60, nmulti, nE);
  for(auto& kv: subc) printf(" %s %ld", kv.first.c_str(), kv.second); printf("\n");
  return 0; }
