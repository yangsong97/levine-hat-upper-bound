// enode_forced.cpp : check, on the 80 class node lines of Theorem E (structure/theorem-E-nodes.zip, e_class_nodes_80.nodes.txt with its .idx),
// that every line is the node of a case: the labels placed are EXACTLY the 60 labels of the kind-E pattern in reference position on T_32 together
// with the labels of ONE pattern of the stated second kind (ET: top-blind, ED: kind D, EQ: Q-bar, EE: kind E) on a second hyperplane T_g, each
// pattern with its own blocks different.  dnode_forced.cpp (kind-D nodes) extended by the kind-E pattern; written from the definitions.
//   usage: enode_forced NODES.txt IDX.txt
// For a hyperplane T_w a node "carries" on T_w
//   T: a plane of F_2^6/<w> and a top such that all 48 class labels are placed, each class in one block, three blocks, each with two classes of
//      different types;
//   D: the same with exactly one class label l unplaced (47 placed; the class of l has its 7 other labels in one block = the home block of l);
//   Q: a system of F_2^6/<w> such that the 48 pattern labels are placed, Y_j in one block, the four blocks different;
//   E: a direction d in T_w and a bit c such that the 60 labels (a,b), a in T_w, a != d, are placed, (a,b) and (a+d,b+c) in one block, and the 30
//      classes, read through an identification of the point hyperplane {x mod w : d.x = c} with F_2^4, are an image of Q_4^* under the affine maps
//      of F_2^4 or of Q_4^* with the two labels of every direction exchanged (all 2 * 322,560 maps are tried; six different blocks).
// Reference position of the first member (README of the node package): w = 32, d = 16, c = 0, block of (a,b) = beta(Q4*[2((a&15)-1)+b]).
// Exit code 0 iff every line passes: reference pattern present; at least one (g, second pattern of the stated kind) with
// placed labels = union of the two label sets; the g of the index file is among them; for ED the unplaced label of the half-placed direction is the
// free label of the D pattern, and its home block is the block named in the index file; for the other modes no direction is half-placed.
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
struct Pat { char kind; u128 S; int freeLabel; int homeBlock; int d, c; };
static bool operator<(const Pat&a,const Pat&b){ if(a.kind!=b.kind) return a.kind<b.kind; if(a.S!=b.S) return a.S<b.S; if(a.freeLabel!=b.freeLabel) return a.freeLabel<b.freeLabel; if(a.d!=b.d) return a.d<b.d; return a.c<b.c; }
static const char Q4S[31]="010123020404030515150525454535";
static std::vector<std::vector<int>> GL4;
static void initGL4(){ for(int c1=1;c1<16;c1++) for(int c2=1;c2<16;c2++){ if(c2==c1) continue; for(int c3=1;c3<16;c3++){ if(c3==c1||c3==c2||c3==(c1^c2)) continue;
  for(int c4=1;c4<16;c4++){ int sp[8]={0,c1,c2,c1^c2,c3,c1^c3,c2^c3,c1^c2^c3}; bool in=false; for(int i=0;i<8;i++) if(sp[i]==c4) in=true; if(in) continue;
    std::vector<int> im(16,0); int cols[4]={c1,c2,c3,c4}; for(int a=1;a<16;a++){ int v=0; for(int i=0;i<4;i++) if((a>>i)&1) v^=cols[i]; im[a]=v; } GL4.push_back(im); } } }
  if(GL4.size()!=20160){ fprintf(stderr,"GL(4,2) count\n"); exit(2); } }
static long e4count(const int*s4,int sw){ long cnt=0;
  for(auto&im:GL4) for(int q=0;q<16;q++){ int m[256],back[256]; for(int i=0;i<256;i++){ m[i]=-1; back[i]=-1; } bool ok=true;
    for(int a=1;a<16&&ok;a++) for(int b=0;b<2;b++){ int x=s4[2*(a-1)+b]; int y=Q4S[2*(im[a]-1)+(b^par(a&q)^sw)];
      if(m[x]<0){ if(back[y]>=0){ ok=false; break; } m[x]=y; back[y]=x; } else if(m[x]!=y){ ok=false; break; } }
    if(ok) cnt++; }
  return cnt; }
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
      out.insert(Pat{nfree?'D':'T',S,freeL,nfree?cb[freeClass]:-1,0,0}); } } }
  // systems
  for(int f1:reps){ if(!f1) continue; for(int f2:reps){ if(!f2||f2==f1) continue; for(int f3:reps){ if(!f3||f3==f1||f3==f2||f3==(f1^f2)) continue;
    int al[64]; bool q=true; for(int a:T){ al[a]=par(a&f1)+2*par(a&f2)+4*par(a&f3); if(al[a]!=0&&al[a]!=2&&(x[2*(a-1)]<0||x[2*(a-1)+1]<0)){ q=false; break; } } if(!q) continue;
    for(int p:reps) for(int e=0;e<2;e++){ int b1[4]={-1,-1,-1,-1}; bool ok=true; u128 S=0;
      for(int a:T){ if(al[a]==0||al[a]==2) continue; int cp=par(a&p)^e; for(int b=0;b<2;b++){ int j=YI[al[a]][cp^b]; int i=2*(a-1)+b; S|=(u128)1<<i;
        if(b1[j]<0) b1[j]=x[i]; else if(b1[j]!=x[i]){ ok=false; break; } } if(!ok) break; }
      if(!ok) continue; if(b1[0]==b1[1]||b1[0]==b1[2]||b1[0]==b1[3]||b1[1]==b1[2]||b1[1]==b1[3]||b1[2]==b1[3]) continue;
      out.insert(Pat{'Q',S,-1,-1,0,0}); } } } }
  // kind E
  for(int d:T) for(int c=0;c<2;c++){ bool ok=true; u128 S=0;
    for(int a:T){ if(a==d) continue; for(int b=0;b<2;b++){ int i=2*(a-1)+b, j=2*((a^d)-1)+(b^c); if(x[i]<0||x[i]!=x[j]){ ok=false; break; } S|=(u128)1<<i; } if(!ok) break; }
    if(!ok) continue;
    int x0=0; if(c){ for(int j=0;j<6;j++) if((d>>j)&1){ x0=1<<j; break; } }
    int xs[4],nx=0; std::vector<int> span={0,w};
    for(int v=1;v<64&&nx<4;v++){ if(par(v&d)) continue; if(std::find(span.begin(),span.end(),v)!=span.end()) continue; xs[nx++]=v; size_t n0=span.size(); for(size_t i=0;i<n0;i++) span.push_back(span[i]^v); }
    if(nx!=4){ fprintf(stderr,"internal: basis\n"); exit(2); }
    int s4[30]; for(int i=0;i<30;i++) s4[i]=-1; bool wd=true;
    for(int a:T){ if(a==d) continue; int ap=0; for(int i=0;i<4;i++) if(par(a&xs[i])) ap|=1<<i; if(!ap){ fprintf(stderr,"internal: constant label\n"); exit(2); }
      for(int b=0;b<2;b++){ int bp=b^par(a&x0); int i4=2*(ap-1)+bp; int v=x[2*(a-1)+b]; if(s4[i4]<0) s4[i4]=v; else if(s4[i4]!=v) wd=false; } }
    if(!wd){ fprintf(stderr,"internal: class not well defined\n"); exit(2); }
    for(int i=0;i<30;i++) if(s4[i]<0){ fprintf(stderr,"internal: level-4 label missing\n"); exit(2); }
    if(e4count(s4,0)+e4count(s4,1)>0) out.insert(Pat{'E',S,-1,-1,d,c}); }
  return out;
}
int main(int argc,char**argv){
  if(argc<3) return 2; FILE*f=fopen(argv[1],"r"); FILE*fi=fopen(argv[2],"r"); if(!f||!fi) return 2; initGL4();
  static char line[1<<16], iline[1<<12]; int ln=0; bool all=true; long caseSum[4]={0,0,0,0}; int nmode[4]={0,0,0,0};
  while(fgets(line,sizeof line,f)){ if(strncmp(line,"6 ",2)) continue;
    if(!fgets(iline,sizeof iline,fi)){ printf("index file too short\n"); return 1; }
    char mode[8]; int cl,num,cases=0,gidx=0; sscanf(iline,"%d %d %7s cases=%d g=%d",&num,&cl,mode,&cases,&gidx);
    char k2=mode[1]; int mi=k2=='T'?0:k2=='D'?1:k2=='Q'?2:3; caseSum[mi]+=cases; nmode[mi]++;
    int sfA=-1,sfB=-1,sfHome=-1; { const char*p=strstr(iline,"second_free=("); if(p) sscanf(p,"second_free=(%d,%d)",&sfA,&sfB); const char*q=strstr(iline,"second_free_home=block"); if(q) sscanf(q,"second_free_home=block%d",&sfHome); }
    int idxPlaced=-1,idxBlocks=-1; { const char*p=strstr(iline,"placed_labels="); if(p) sscanf(p,"placed_labels=%d",&idxPlaced); const char*q=strstr(iline," blocks="); if(q) sscanf(q," blocks=%d",&idxBlocks); }
    int x[126]; char*s=line+2; for(int i=0;i<126;i++) x[i]=(int)strtol(s,&s,10);
    u128 placed=0; int np=0; std::set<int> blocks; for(int i=0;i<126;i++) if(x[i]>=0){ placed|=(u128)1<<i; np++; blocks.insert(x[i]); }
    bool pairfree=true; for(int a=1;a<64;a++) if(x[2*(a-1)]>=0&&x[2*(a-1)]==x[2*(a-1)+1]) pairfree=false;
    // reference pattern on T_32: d = 16, c = 0, block of (a,b) <-> Q4*[2((a&15)-1)+b]
    bool ref=true; { int m[256],back[256]; for(int i=0;i<256;i++){ m[i]=-1; back[i]=-1; }
      for(int a=1;a<32&&ref;a++){ if(a==16) continue; for(int b=0;b<2;b++){ int v=x[2*(a-1)+b]; if(v<0){ ref=false; break; } int y=Q4S[2*((a&15)-1)+b];
        if(m[v]<0){ if(back[y]>=0){ ref=false; break; } m[v]=y; back[y]=v; } else if(m[v]!=y){ ref=false; break; } } } }
    std::set<Pat> P1=patterns(x,32); const Pat*first=nullptr; for(const Pat&a:P1) if(a.kind=='E'&&a.d==16&&a.c==0) first=&a;
    long nsol=0; std::set<int> gs; std::set<int> frees; std::set<int> homes; std::string desc;
    if(first) for(int g=1;g<64;g++){ if(g==32) continue; std::set<Pat> P2=patterns(x,g);
      for(const Pat&b:P2){ if(b.kind!=k2) continue; if((first->S|b.S)!=placed) continue; nsol++; gs.insert(g); frees.insert(b.freeLabel); homes.insert(b.homeBlock);
        if(desc.empty()){ char buf[200]; if(k2=='E') snprintf(buf,sizeof buf,"g=%d second E d=%d c=%d",g,b.d,b.c); else if(k2=='D') snprintf(buf,sizeof buf,"g=%d second D free (%d,%d) home block %d",g,b.freeLabel/2+1,b.freeLabel%2,b.homeBlock); else snprintf(buf,sizeof buf,"g=%d second %c",g,k2); desc=buf; } } }
    std::set<int> half; for(int a=1;a<64;a++){ int i0=2*(a-1),i1=i0+1; if((x[i0]<0)!=(x[i1]<0)) half.insert(x[i0]<0?i0:i1); }
    bool freesOk; if(k2=='D'){ freesOk=(half.size()==1&&frees.size()==1&&*frees.begin()==*half.begin()&&homes.size()==1&&*homes.begin()==sfHome&&*half.begin()==2*(sfA-1)+sfB); } else freesOk=half.empty();
    bool ok=ref&&first&&nsol>0&&gs.count(gidx)&&freesOk&&pairfree&&np==idxPlaced&&(int)blocks.size()==idxBlocks;
    printf("line %d (%s class %d): placed %d (index %d), blocks %zu (index %d), no placed pair: %s; reference E pattern on T_32: %s; (g, second pattern of kind %c) with placed = union exactly: %ld, g in {",ln+1,mode,cl,np,idxPlaced,blocks.size(),idxBlocks,pairfree?"yes":"NO",(ref&&first)?"yes":"NO",k2,nsol);
    bool c=false; for(int g:gs){ printf(c?",%d":"%d",g); c=true; } printf("}, index g=%d %s; half-placed directions / free label: %s; first: %s; %s\n",gidx,gs.count(gidx)?"among them":"NOT AMONG THEM",freesOk?"as stated":"NOT AS STATED",desc.c_str(),ok?"PASS":"FAIL");
    if(!ok) all=false; ln++; }
  printf("# %d lines: ET %d, ED %d, EQ %d, EE %d; sums of the fields cases=: ET %ld, ED %ld, EQ %ld, EE %ld\n",ln,nmode[0],nmode[1],nmode[2],nmode[3],caseSum[0],caseSum[1],caseSum[2],caseSum[3]);
  printf("# %s\n",all?"every line is the node of a case: reference E pattern on T_32, one second pattern of the stated kind, only forced labels placed":"SOME LINE FAILS");
  return all?0:1;
}
