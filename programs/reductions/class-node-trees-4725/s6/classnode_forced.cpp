// classnode_forced.cpp : check, on the class node lines themselves, that a class node places ONLY labels whose block is forced by the two hypotheses
// (written from the definitions of d6-shallow-addenda.md, Sections 4.9 and 4.11; no code of another agent).
//   usage: classnode_forced pair|uv NODES.txt        (lines "6 x_0 ... x_125": x = block of the label (a,b), a = 1..63, at index 2(a-1)+b, or -1 = free)
// For every line:
//  (1) first member in standard position on T_32 (a < 32): alpha = floor(a/4), c = b; the 48 labels with alpha not in {0,2} must be placed, the 12 labels
//      of Y_j in one block b0[j], and b0[0..3] pairwise different;
//  (2) search over ALL g = 1..31 and ALL second patterns on T_g = {a : a.g = 0}:
//      pair: all systems (p; f1,f2,f3; eps) of F_2^6/<g> (representatives with the leading bit of g equal to 0: 32 x 26,040 x 2 systems), alpha' and c' as
//            in the definition; the 48 pattern labels must be placed, Y'_j in one block b1[j], b1[0..3] pairwise different;
//      uv:   all 1,240 planes of F_2^6/<g>; the 48 class labels must be placed, each of the six classes in one block, exactly three blocks, each holding
//            two classes of different types (a top);
//      and in both cases: the set of placed labels of the line is EXACTLY (pattern labels of the first member) u (pattern resp. class labels of the second).
//  Output per line: the number of solutions (g, label sets of the second pattern), the values of g, and for the first solution the identification of blocks.
//  Exit code 0 iff every line has at least one solution.
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <vector>
#include <array>
#include <set>
#include <string>
#include <algorithm>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static inline int par(int v){ return __builtin_parity((unsigned)v); }
static int YI[8][2] = {{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};
int main(int argc,char**argv){
  if(argc<3) return 2; bool uv=!strcmp(argv[1],"uv"); FILE*f=fopen(argv[2],"r"); if(!f) return 2;
  static char line[1<<16]; int ln=0; bool all=true;
  while(fgets(line,sizeof line,f)){
    if(strncmp(line,"6 ",2)) continue;
    int x[126]; char*s=line+2; for(int i=0;i<126;i++) x[i]=(int)strtol(s,&s,10);
    u128 placed=0; for(int i=0;i<126;i++) if(x[i]>=0) placed|=(u128)1<<i;
    // (1)
    int b0[4]={-1,-1,-1,-1}; bool ok1=true; u128 y0=0;
    for(int a=1;a<32;a++){ int al=a>>2; if(al==0||al==2) continue; for(int b=0;b<2;b++){ int j=YI[al][b]; int i=2*(a-1)+b; y0|=(u128)1<<i;
      if(x[i]<0){ ok1=false; continue; } if(b0[j]<0) b0[j]=x[i]; else if(b0[j]!=x[i]) ok1=false; } }
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) if(b0[i]==b0[j]) ok1=false;
    // (2)
    long nsol=0; std::set<int> gs; std::set<std::pair<int,std::vector<u128>>> sols; std::string first;
    for(int g=1;g<32&&ok1;g++){
      int h=31-__builtin_clz((unsigned)g); std::vector<int> reps; for(int v=0;v<64;v++) if(!((v>>h)&1)) reps.push_back(v);   // 32 representatives mod g (a subspace)
      std::vector<int> Tg; for(int a=1;a<64;a++) if(!par(a&g)) Tg.push_back(a);                                             // 31 directions
      if(!uv){
        for(int f1:reps){ if(!f1) continue; for(int f2:reps){ if(!f2||f2==f1) continue; for(int f3:reps){ if(!f3||f3==f1||f3==f2||f3==(f1^f2)) continue;
          int al[64]; for(int a:Tg) al[a]=par(a&f1)+2*par(a&f2)+4*par(a&f3);
          // quick reject: every pattern direction must be placed
          bool q=true; for(int a:Tg){ if(al[a]==0||al[a]==2) continue; if(x[2*(a-1)]<0||x[2*(a-1)+1]<0){ q=false; break; } } if(!q) continue;
          for(int p:reps) for(int e=0;e<2;e++){ int b1[4]={-1,-1,-1,-1}; bool ok=true; std::vector<u128> m(4,0);
            for(int a:Tg){ if(al[a]==0||al[a]==2) continue; int cp=par(a&p)^e; for(int b=0;b<2;b++){ int j=YI[al[a]][cp^b]; int i=2*(a-1)+b; m[j]|=(u128)1<<i;
              if(b1[j]<0) b1[j]=x[i]; else if(b1[j]!=x[i]){ ok=false; break; } } if(!ok) break; }
            if(!ok) continue; if(b1[0]==b1[1]||b1[0]==b1[2]||b1[0]==b1[3]||b1[1]==b1[2]||b1[1]==b1[3]||b1[2]==b1[3]) continue;
            if((y0|m[0]|m[1]|m[2]|m[3])!=placed) continue;
            std::vector<u128> key=m; std::sort(key.begin(),key.end());
            if(sols.insert({g,key}).second){ nsol++; gs.insert(g);
              if(first.empty()){ char buf[400]; snprintf(buf,sizeof buf,"g=%d system (p=%d; f=%d,%d,%d; eps=%d); blocks of the first pattern %d,%d,%d,%d; of the second %d,%d,%d,%d",g,p,f1,f2,f3,e,b0[0],b0[1],b0[2],b0[3],b1[0],b1[1],b1[2],b1[3]); first=buf; } } } } } }
      } else {
        for(int u:reps){ if(!u) continue; for(int v:reps){ if(v<=u) continue; int w=u^v; if(w<v) continue;
          for(int p:reps){ if((p^u)<p||(p^v)<p||(p^w)<p) continue;
            int cb[2][2][2]; memset(cb,-1,sizeof cb); bool ok=true; u128 m=0;
            for(int a:Tg){ int al=par(a&u),be=par(a&v); if(!al&&!be) continue; for(int b=0;b<2;b++){ int gm=par(a&p)^b; int i=2*(a-1)+b; m|=(u128)1<<i;
              if(x[i]<0){ ok=false; break; } if(cb[al][be][gm]<0) cb[al][be][gm]=x[i]; else if(cb[al][be][gm]!=x[i]){ ok=false; break; } } if(!ok) break; }
            if(!ok) continue;
            int cls[6],ty[6],k=0; for(int al=0;al<2;al++) for(int be=0;be<2;be++){ if(!al&&!be) continue; for(int gm=0;gm<2;gm++){ cls[k]=cb[al][be][gm]; ty[k]=al*2+be; k++; } }
            bool top=true; int used[6]={0},nb=0; int tb[3];
            for(int i=0;i<6&&top;i++){ if(used[i]) continue; int cnt=0,partner=-1; for(int j=i+1;j<6;j++) if(cls[j]==cls[i]){ cnt++; partner=j; }
              if(cnt!=1||ty[partner]==ty[i]) top=false; else { used[i]=used[partner]=1; tb[nb++]=cls[i]; } }
            if(!top||nb!=3) continue;
            if((y0|m)!=placed) continue;
            std::vector<u128> key(1,m);
            if(sols.insert({g,key}).second){ nsol++; gs.insert(g);
              if(first.empty()){ char buf[400]; snprintf(buf,sizeof buf,"g=%d plane (p=%d; u=%d, v=%d); blocks of the first pattern %d,%d,%d,%d; top blocks %d,%d,%d",g,p,u,v,b0[0],b0[1],b0[2],b0[3],tb[0],tb[1],tb[2]); first=buf; } } } } }
      }
    }
    int np=__builtin_popcountll((u64)placed)+__builtin_popcountll((u64)(placed>>64)); int nb=0; { std::set<int> bs; for(int i=0;i<126;i++) if(x[i]>=0) bs.insert(x[i]); nb=bs.size(); }
    printf("line %d: placed labels %d, blocks %d; first member in standard position: %s; solutions (g, second pattern) with placed = forced labels exactly: %ld; g in {",ln,np,nb,ok1?"yes":"NO",nsol);
    bool c=false; for(int g:gs){ printf(c?",%d":"%d",g); c=true; } printf("}; first: %s\n",first.c_str());
    if(!ok1||nsol==0) all=false; ln++;
  }
  printf("# %s: %d lines, %s\n",argv[2],ln,all?"every line is the node of a pair/triple: only forced labels are placed":"SOME LINE FAILS");
  return all?0:1;
}
