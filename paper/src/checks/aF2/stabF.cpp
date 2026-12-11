// stabF.cpp : brute force over G_5: elements g(a,b) = (L a, b + u.a + s). Counts g with g(F_i) = F_j as partitions, i,j in {1,2}.
#include <bits/stdc++.h>
using namespace std;
static inline int par(int x){return __builtin_parity((unsigned)x);}
const char* FS[2]={"01012304141404012526011404041402121303707171701505061671707071","01012304141404012526011404041402070703247474340705060774546474"};
int main(){
  long cnt[2][2]={{0,0},{0,0}}; long ngl=0;
  int blk[2][62]; for(int i=0;i<2;i++)for(int k=0;k<62;k++)blk[i][k]=FS[i][k]-'0';
  // order labels so that a test fails early: use natural order
  int L[32];
  for(int c0=1;c0<32;c0++)for(int c1=1;c1<32;c1++){ if(c1==c0)continue;
   for(int c2=1;c2<32;c2++){ if(c2==c0||c2==c1||c2==(c0^c1))continue;
    for(int c3=1;c3<32;c3++){ int sp3[8]={0,c0,c1,c0^c1,c2,c2^c0,c2^c1,c2^c0^c1}; bool dep=false; for(int z=0;z<8;z++) if(sp3[z]==c3) dep=true; if(dep)continue;
     for(int c4=1;c4<32;c4++){ bool dep4=false; for(int z=0;z<8;z++) if(sp3[z]==c4||(sp3[z]^c3)==c4) dep4=true; if(dep4)continue;
      ngl++;
      int cols[5]={c0,c1,c2,c3,c4};
      for(int a=0;a<32;a++){int r=0; for(int k=0;k<5;k++) if(a>>k&1) r^=cols[k]; L[a]=r;}
      for(int u=0;u<32;u++)for(int s=0;s<2;s++){
        for(int i=0;i<2;i++)for(int j=0;j<2;j++){
          int m[8],inv[8]; for(int q=0;q<8;q++){m[q]=-1;inv[q]=-1;}
          bool ok=true;
          for(int a=1;a<32&&ok;a++)for(int b=0;b<2;b++){
            int src=blk[i][2*(a-1)+b]; int dst=blk[j][2*(L[a]-1)+(b^par(u&a)^s)];
            if(m[src]<0){ if(inv[dst]>=0){ok=false;break;} m[src]=dst; inv[dst]=src; }
            else if(m[src]!=dst){ok=false;break;}
          }
          if(ok)cnt[i][j]++;
        }
      }
     }}}}
  printf("GL(5,2) %ld ; |G_5| %ld\n",ngl,ngl*64);
  printf("g(F1)=F1: %ld ; g(F2)=F2: %ld ; g(F1)=F2: %ld ; g(F2)=F1: %ld\n",cnt[0][0],cnt[1][1],cnt[0][1],cnt[1][0]);
}
