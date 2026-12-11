// tbomega.cpp -- Verifier 2.  Exact values (13440 H_5, omega_5) of all pair-free top-blind partitions of level 5, by the formula derived in
// verification2/omega-check.md (Section 3):  for a top-blind Q let P be the trace of Q on the 14 sub-labels of its plane (a partition of
// level 3) and S the set of blocks of P that are traces of the three top blocks (|S| <= 3), R_S = P with the blocks of S merged.  Then
//      13440 H_5(Q) = (144480 + 840 E(R_S)) / 31 ,      omega_5(Q) = E(P) - E(R_S)/4 + omega_3(R_S)/4 ,
// E(X) = E max_eta h_U(eta) = E osc(h_U) over the kept sets U of X,  omega_3(X) = E min_theta osc_theta(U).
// This program enumerates ALL pair-free partitions P of the 14 labels of level 3 (restricted growth strings; no symmetry reduction) and all
// S with |S| in {0, 2, 3} (|S| = 1 gives the same values as |S| = 0) and writes the table of distinct pairs with the number of (P, S).
// Integers only:  B = 2^16 E(R_S),  Om = 2^18 omega_5;  13440 H_5 = (144480*65536 + 840 B)/(31*65536);  K_5 = (8 Hn - 141 Om)/(62 * 2^18).
// Second output (independent of the first): the number of orbits of pair-free partitions under G_3 (2688 maps g(a,b) = (La, b+u.a+s)),
// counted as the partitions that are lexicographically smallest among their images, and the number of (P, S) over these.
//   usage: tbomega OUTFILE [nthreads [SAMPLEFILE STEP]]      SAMPLEFILE: one example configuration per value pair and every STEP-th
//          configuration of each thread, for the comparison with a direct evaluation at level 5 (tb_examples.py)
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned long long u64; typedef long long ll;
static unsigned char OT[1<<14], WT[1<<14];     // OT[U] = max h - min h = 2 (max c - min c); WT[U] = min_theta (max - min) of h(eta)+h(eta+theta)
static inline int par(int v){ return __builtin_parity(v); }
static int covers(int lab, int eta){ int beta=lab/2+1, b=lab&1; return (par(beta&eta)+b)&1; }
static vector<array<signed char,14>> GINV;      // GINV[g][m] = label that g maps to m
static void initTables(){
  for(int U=0;U<(1<<14);U++){ int c[8]; for(int e=0;e<8;e++){ c[e]=0; for(int l=0;l<14;l++) if((U>>l)&1) c[e]+=covers(l,e); }
    int mx=*max_element(c,c+8), mn=*min_element(c,c+8); OT[U]=2*(mx-mn);
    int best=1000; for(int th=1;th<8;th++){ int a=-1000,b=1000; for(int e=0;e<8;e++){ int s=c[e]+c[e^th]; a=max(a,s); b=min(b,s);} best=min(best,2*(a-b)); }
    WT[U]=best; }
  // group G_3
  for(int c0=1;c0<8;c0++) for(int c1=1;c1<8;c1++) for(int c2=1;c2<8;c2++){
    int img[8]; img[0]=0; bool ok=true; for(int a=1;a<8;a++){ img[a]=((a&1)?c0:0)^((a&2)?c1:0)^((a&4)?c2:0); if(!img[a]) ok=false; }
    if(!ok) continue; { bool seen[8]={0}; for(int a=1;a<8;a++){ if(seen[img[a]]) ok=false; seen[img[a]]=true; } } if(!ok) continue;
    for(int u=0;u<8;u++) for(int s=0;s<2;s++){ array<signed char,14> inv; inv.fill(-1);
      for(int a=1;a<8;a++) for(int b=0;b<2;b++){ int b2=b^par(u&a)^s; inv[2*(img[a]-1)+b2]=2*(a-1)+b; }
      for(int m=0;m<14;m++) if(inv[m]<0){ fprintf(stderr,"group error\n"); exit(1);} GINV.push_back(inv); } }
  if(GINV.size()!=2688){ fprintf(stderr,"group size %zu\n",GINV.size()); exit(1); }
}
struct Ex { array<signed char,14> a; int mask; u64 key; };
static u64 STEP=0;                                 // every STEP-th (P,S) of a thread is written to the sample file
struct Acc { unordered_map<u64,u64> tab, tabmin; unordered_map<u64,Ex> ex; vector<Ex> samp; u64 nP=0, nCfg=0, nMin=0, nCfgMin=0; u64 byk[15]={0}, minbyk[15]={0}; };
static bool isMin(const int* a){            // is the restricted growth string a the smallest among its 2688 images ?
  for(const auto& inv: GINV){ signed char ren[14]; memset(ren,-1,sizeof ren); int nb=0; int cmp=0;
    for(int m=0;m<14;m++){ int blk=a[(int)inv[m]]; if(ren[blk]<0) ren[blk]=nb++; int v=ren[blk]; if(v<a[m]){ cmp=-1; break;} if(v>a[m]){ cmp=1; break;} }
    if(cmp<0) return false; }
  return true; }
static void leaf(const int* a, int k, Acc& A, vector<u64>& val){
  int bm[14]; for(int i=0;i<k;i++) bm[i]=0; for(int l=0;l<14;l++) bm[a[l]]|=1<<l;
  int K=1<<k; static thread_local vector<int> Uy; if((int)Uy.size()<K) Uy.resize(1<<14);
  Uy[0]=0; val[0]=(u64)OT[0]|((u64)WT[0]<<32);
  for(int y=1;y<K;y++){ int U=Uy[y&(y-1)]|bm[__builtin_ctz(y)]; Uy[y]=U; val[y]=(u64)OT[U]|((u64)WT[U]<<32); }
  for(int i=0;i<k;i++){ int bit=1<<i; for(int y=0;y<K;y++) if(!(y&bit)) val[y]+=val[y|bit]; }        // val[S] = sum over y containing S
  u64 SO0=val[0]&0xffffffffULL, SW0=val[0]>>32;
  u64 Aq=SO0<<(15-k);                                       // 2^16 E(P)
  bool mn=isMin(a); A.nP++; A.byk[k]++; if(mn){ A.nMin++; A.minbyk[k]++; }
  auto put=[&](u64 SO, u64 SW, int j, int Smask){ u64 B=SO<<(15-k+j), C=SW<<(14-k+j); ll Om=(ll)(4*Aq)-(ll)B+(ll)C; if(Om<0||Om>=(1LL<<32)){ fprintf(stderr,"range\n"); exit(1);} 
    u64 key=(B<<32)|(u64)Om; u64& cnt=A.tab[key]; bool first=(cnt==0); cnt++; A.nCfg++; if(mn){ A.tabmin[key]++; A.nCfgMin++; }
    if(first||(STEP&&A.nCfg%STEP==0)){ Ex e; for(int i=0;i<14;i++) e.a[i]=a[i]; e.mask=Smask; e.key=key; if(first) A.ex[key]=e; if(STEP&&A.nCfg%STEP==0) A.samp.push_back(e); } };
  put(SO0,SW0,0,0);
  for(int i=0;i<k;i++) for(int j=i+1;j<k;j++){ int S=(1<<i)|(1<<j); put(val[S]&0xffffffffULL, val[S]>>32, 2, S);
    for(int l=j+1;l<k;l++){ int S3=S|(1<<l); put(val[S3]&0xffffffffULL, val[S3]>>32, 3, S3); } }
}
static void rec(int* a, int pos, int k, Acc& A, vector<u64>& val){
  if(pos==14){ leaf(a,k,A,val); return; }
  for(int v=0;v<=k;v++){ if((pos&1)&&a[pos-1]==v) continue; a[pos]=v; rec(a,pos+1,max(k,v+1),A,val); }
}
int main(int argc,char**argv){
  if(argc<2){ fprintf(stderr,"usage: tbomega OUTFILE [nthreads]\n"); return 1; }
  int nt= argc>2? atoi(argv[2]) : 4; if(argc>4) STEP=strtoull(argv[4],0,10); initTables();
  // prefixes of 6 labels
  vector<array<int,7>> pre; { int a[14]; function<void(int,int)> g=[&](int pos,int k){ if(pos==6){ array<int,7> t; for(int i=0;i<6;i++) t[i]=a[i]; t[6]=k; pre.push_back(t); return; }
      for(int v=0;v<=k;v++){ if((pos&1)&&a[pos-1]==v) continue; a[pos]=v; g(pos+1,max(k,v+1)); } }; g(0,0); }
  vector<Acc> acc(nt);
  #pragma omp parallel for schedule(dynamic,1) num_threads(nt)
  for(size_t i=0;i<pre.size();i++){ int t=omp_get_thread_num(); int a[14]; for(int j=0;j<6;j++) a[j]=pre[i][j]; vector<u64> val(1<<14); rec(a,6,pre[i][6],acc[t],val); }
  Acc T; for(auto& A: acc){ T.nP+=A.nP; T.nCfg+=A.nCfg; T.nMin+=A.nMin; T.nCfgMin+=A.nCfgMin; for(int k=0;k<15;k++){ T.byk[k]+=A.byk[k]; T.minbyk[k]+=A.minbyk[k]; }
    for(auto& kv: A.tab) T.tab[kv.first]+=kv.second; for(auto& kv: A.tabmin) T.tabmin[kv.first]+=kv.second; }
  FILE* f=fopen(argv[1],"w");
  fprintf(f,"# tbomega: pair-free partitions of the 14 labels of level 3: %llu; pairs (P,S) with |S| in {0,2,3}: %llu; distinct (B, Om): %zu\n",T.nP,T.nCfg,T.tab.size());
  fprintf(f,"# partitions smallest in their orbit under G_3 (orbits): %llu; pairs (P,S) over these: %llu; distinct (B, Om) over these: %zu\n",T.nMin,T.nCfgMin,T.tabmin.size());
  fprintf(f,"# by number of blocks k: partitions"); for(int k=2;k<15;k++) fprintf(f," %d:%llu",k,T.byk[k]); fprintf(f,"\n# by k: orbits"); for(int k=2;k<15;k++) fprintf(f," %d:%llu",k,T.minbyk[k]); fprintf(f,"\n");
  fprintf(f,"# columns: B = 2^16 E(R_S);  Om = 2^18 omega_5;  Kn = 8*(144480*65536 + 840 B) - 141 Om  (K_5 = Kn / 16252928);  number of (P,S);  number of (P,S) with P smallest in its orbit\n");
  vector<pair<u64,u64>> v(T.tab.begin(),T.tab.end()); sort(v.begin(),v.end());
  for(auto& kv: v){ u64 B=kv.first>>32, Om=kv.first&0xffffffffULL; ll Kn=8*(144480LL*65536+840LL*(ll)B)-141LL*(ll)Om; auto it=T.tabmin.find(kv.first);
    fprintf(f,"%llu %llu %lld %llu %llu\n",B,Om,Kn,kv.second,it==T.tabmin.end()?0ULL:it->second); }
  fclose(f);
  if(argc>3){ FILE* g=fopen(argv[3],"w"); fprintf(g,"# kind (E = first configuration met by a thread for a value pair, S = every %llu-th configuration of a thread);  B  Om  mask of S  P (block ids of the 14 labels)\n",STEP);
    auto wr=[&](const char* tag,const Ex& e){ fprintf(g,"%s %llu %llu %d ",tag,e.key>>32,e.key&0xffffffffULL,e.mask); for(int i=0;i<14;i++) fprintf(g,"%d%s",(int)e.a[i],i<13?",":"\n"); };
    unordered_set<u64> done; for(auto& A: acc) for(auto& kv: A.ex) if(done.insert(kv.first).second) wr("E",kv.second);
    for(auto& A: acc) for(auto& e: A.samp) wr("S",e); fclose(g); }
  printf("partitions %llu, (P,S) %llu, distinct pairs %zu; orbits %llu, (P,S) over orbit minima %llu, distinct pairs over these %zu\n",T.nP,T.nCfg,T.tab.size(),T.nMin,T.nCfgMin,T.tabmin.size());
  return 0; }
