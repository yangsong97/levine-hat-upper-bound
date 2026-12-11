// dnode_forced.cpp : check, on the kind-D class node lines themselves, that a node places ONLY labels whose block is forced by the two hypotheses
// (written from the definitions: addenda Section 4.9 (top-blind), 4.11 (Q-bar pattern), structure/universal-nodes-D.md Section 1 (kind D)).
//   usage: dnode_forced dt|qd|dd NODES.txt       (lines "6 x_0 ... x_125": block of the label (a,b), a = 1..63, at index 2(a-1)+b, or -1 = unplaced)
// For a hyperplane T_w (w = 32, or w = g in 1..31) a node "carries" on T_w
//   T: a plane of F_2^6/<w> and a top such that all 48 class labels are placed, each class in one block, three blocks, each with two classes of
//      different types;
//   D: the same with exactly one class label l unplaced (47 placed; the class of l has its 7 other labels in one block);
//   Q: a system of F_2^6/<w> such that the 48 pattern labels are placed, Y_j in one block, the four blocks different.
// For every line: all (first pattern on T_32, g, second pattern on T_g) of the kinds required by the file (dt: D,T; qd: Q,D; dd: D,D) such that the set
// of placed labels of the line is EXACTLY the union of the two label sets (47 or 48 each).  Exit code 0 iff every line has at least one such pair.
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <vector>
#include <set>
#include <string>
#include <algorithm>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static inline int par(int v){ return __builtin_parity((unsigned)v); }
static int YI[8][2] = {{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};
struct Pat { char kind; u128 S; int freeLabel; int homeBlock; };
static bool operator<(const Pat&a,const Pat&b){ if(a.kind!=b.kind) return a.kind<b.kind; if(a.S!=b.S) return a.S<b.S; return a.freeLabel<b.freeLabel; }
static std::set<Pat> patterns(const int*x,int w){
  std::set<Pat> out; int h=31-__builtin_clz((unsigned)w); std::vector<int> reps; for(int v=0;v<64;v++) if(!((v>>h)&1)) reps.push_back(v);
  std::vector<int> T; for(int a=1;a<64;a++) if(!par(a&w)) T.push_back(a);
  // planes
  for(int u:reps){ if(!u) continue; for(int v:reps){ if(v<=u) continue; int uv=u^v; if(uv<v) continue;
    for(int p:reps){ if((p^u)<p||(p^v)<p||(p^uv)<p) continue;
      int cb[6]; for(int c=0;c<6;c++) cb[c]=-1; int ty[6]; int freeL=-1,nfree=0,freeClass=-1; bool ok=true; u128 S=0;
      for(int a:T){ int al=par(a&u),be=par(a&v); if(!al&&!be) continue; int t=al*2+be-1;
        for(int b=0;b<2;b++){ int g=par(a&p)^b; int c=2*t+g; ty[c]=t; int i=2*(a-1)+b;
          if(x[i]<0){ nfree++; freeL=i; freeClass=c; if(nfree>1){ ok=false; break; } continue; }
          S|=(u128)1<<i; if(cb[c]<0) cb[c]=x[i]; else if(cb[c]!=x[i]){ ok=false; break; } } if(!ok) break; }
      if(!ok) continue; bool top=true; int used[6]={0},nb=0;
      for(int i=0;i<6&&top;i++){ if(used[i]) continue; int cnt=0,partner=-1; for(int j=i+1;j<6;j++) if(cb[j]==cb[i]){ cnt++; partner=j; }
        if(cnt!=1||ty[partner]==ty[i]) top=false; else { used[i]=used[partner]=1; nb++; } }
      if(!top||nb!=3) continue;
      out.insert(Pat{nfree?'D':'T',S,freeL,nfree?cb[freeClass]:-1}); } } }
  // systems
  for(int f1:reps){ if(!f1) continue; for(int f2:reps){ if(!f2||f2==f1) continue; for(int f3:reps){ if(!f3||f3==f1||f3==f2||f3==(f1^f2)) continue;
    int al[64]; bool q=true; for(int a:T){ al[a]=par(a&f1)+2*par(a&f2)+4*par(a&f3); if(al[a]!=0&&al[a]!=2&&(x[2*(a-1)]<0||x[2*(a-1)+1]<0)){ q=false; break; } } if(!q) continue;
    for(int p:reps) for(int e=0;e<2;e++){ int b1[4]={-1,-1,-1,-1}; bool ok=true; u128 S=0;
      for(int a:T){ if(al[a]==0||al[a]==2) continue; int cp=par(a&p)^e; for(int b=0;b<2;b++){ int j=YI[al[a]][cp^b]; int i=2*(a-1)+b; S|=(u128)1<<i;
        if(b1[j]<0) b1[j]=x[i]; else if(b1[j]!=x[i]){ ok=false; break; } } if(!ok) break; }
      if(!ok) continue; if(b1[0]==b1[1]||b1[0]==b1[2]||b1[0]==b1[3]||b1[1]==b1[2]||b1[1]==b1[3]||b1[2]==b1[3]) continue;
      out.insert(Pat{'Q',S,-1,-1}); } } } }
  return out;
}
int main(int argc,char**argv){
  if(argc<3) return 2; std::string tag=argv[1]; char k1=tag=="qd"?'Q':'D', k2=tag=="dt"?'T':'D'; FILE*f=fopen(argv[2],"r"); if(!f) return 2;
  static char line[1<<16]; int ln=0; bool all=true;
  while(fgets(line,sizeof line,f)){ if(strncmp(line,"6 ",2)) continue;
    int x[126]; char*s=line+2; for(int i=0;i<126;i++) x[i]=(int)strtol(s,&s,10);
    u128 placed=0; int np=0; for(int i=0;i<126;i++) if(x[i]>=0){ placed|=(u128)1<<i; np++; }
    std::set<Pat> P1=patterns(x,32); long nsol=0; std::set<int> gs; std::string first; std::set<std::pair<int,int>> frees;
    for(int g=1;g<32;g++){ std::set<Pat> P2=patterns(x,g);
      for(const Pat&a:P1){ if(a.kind!=k1) continue; for(const Pat&b:P2){ if(b.kind!=k2) continue; if((a.S|b.S)!=placed) continue;
        // a free label of one member must not be placed by the other (it is unplaced in the node), checked by construction: it is unplaced
        nsol++; gs.insert(g); frees.insert({a.freeLabel,b.freeLabel});
        if(first.empty()){ char buf[300]; snprintf(buf,sizeof buf,"g=%d; first %c%s; second %c%s",g,a.kind,a.freeLabel>=0?(" free ("+std::to_string(a.freeLabel/2+1)+","+std::to_string(a.freeLabel%2)+") home block "+std::to_string(a.homeBlock)).c_str():"",
            b.kind,b.freeLabel>=0?(" free ("+std::to_string(b.freeLabel/2+1)+","+std::to_string(b.freeLabel%2)+") home block "+std::to_string(b.homeBlock)).c_str():""); first=buf; } } } }
    // unplaced labels on half-placed directions = the free labels found
    std::set<int> half; for(int a=1;a<64;a++){ int i0=2*(a-1),i1=i0+1; if((x[i0]<0)!=(x[i1]<0)) half.insert(x[i0]<0?i0:i1); }
    bool freesOk=!frees.empty(); for(auto&pr:frees){ std::set<int> fs; if(pr.first>=0) fs.insert(pr.first); if(pr.second>=0) fs.insert(pr.second); if(fs!=half) freesOk=false; }
    printf("line %d: placed labels %d; pairs (first pattern, g, second pattern) of kinds %c,%c with placed = forced labels exactly: %ld; g in {",ln,np,k1,k2,nsol);
    bool c=false; for(int g:gs){ printf(c?",%d":"%d",g); c=true; } printf("}; unplaced labels of half-placed directions = the free labels: %s; first: %s\n",freesOk?"yes":"NO",first.c_str());
    if(nsol==0||!freesOk) all=false; ln++; }
  printf("# %s: %d lines, %s\n",argv[2],ln,all?"every line is the node of a case: only forced labels are placed, the free labels are unplaced":"SOME LINE FAILS");
  return all?0:1;
}
