// treechk.cpp -- Verifier 2.  Own exact checker of a free-direction tree (reductions/d6-shallow-addenda.md v2, Section 4.3, orbit (ii)).
// Written from d6-light.md Section 4a.2 (certificate, Theorem 5) and the format description of the tree file; shares no code with tree_check.py / pb_check.py.
// usage: treechk FILE ROOTBLK P Q [dumpleaves N]
//   closes the node ROOTBLK at tau = P/Q iff: the node has a valid certificate with bound <= tau, or the file gives a BRANCH direction a (free in the node)
//   and every one of the k^2+k+1 pair-free placements of (a,0),(a,1) is closed (recursively).  Children are generated here; the file is only searched by block string.
// All arithmetic in 64-bit integers (magnitudes checked) and __int128 for the comparison of fractions.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
static const int D=6, M=64, NL=126;
struct Entry { string id; vector<signed char> c; int k=0; ll W=0; ll statedN=-1; ll statedSumP=-1; int branch=0;
  vector<array<int,4>> w; /* a, sign(0:+,1:-), z, val */ bool bad=false; };
static vector<signed char> canon(const vector<signed char>& b, int* kout=nullptr){
  vector<signed char> r(NL); int mp[64]; for(int i=0;i<64;i++) mp[i]=-1; int k=0;
  for(int i=0;i<NL;i++){ if(b[i]<0) r[i]=-1; else { if(mp[(int)b[i]]<0) mp[(int)b[i]]=k++; r[i]=mp[(int)b[i]]; } }
  if(kout) *kout=k; return r; }
static string key(const vector<signed char>& c){ string s(NL,'.'); for(int i=0;i<NL;i++) s[i]= c[i]<0?'.':char('A'+c[i]); return s; }
static vector<signed char> fromStr(const string& s){ if((int)s.size()!=NL){fprintf(stderr,"bad blk length\n"); exit(2);} 
  vector<signed char> b(NL); map<char,int> ids; for(int i=0;i<NL;i++){ if(s[i]=='.') b[i]=-1; else { auto it=ids.find(s[i]); if(it==ids.end()) it=ids.emplace(s[i],(int)ids.size()).first; b[i]=it->second; } }
  return b; }
static inline int par(int v){ return __builtin_parity(v); }
struct CertRes { bool valid; ll N; ll sumP; int k; int nF; ll W; };
// exact certificate check: returns valid (C1 and C2 and well-formed) and my N
static CertRes checkCert(const Entry& e){
  CertRes R; R.valid=false; R.N=0; R.sumP=0; R.k=e.k; R.W=e.W; R.nF=0;
  int k=e.k; if(k>16||e.W<1||e.bad) return R; int K=1<<k;
  // free directions
  int fidx[64]; vector<int> F; for(int a=1;a<M;a++){ bool f0=e.c[2*(a-1)]<0, f1=e.c[2*(a-1)+1]<0; if(f0!=f1) return R; if(f0){ fidx[a]=F.size(); F.push_back(a);} else fidx[a]=-1; }
  int nF=F.size(); R.nF=nF;
  // block functions
  vector<array<int,M>> bf(k); for(auto& v: bf) v.fill(0);
  for(int a=1;a<M;a++) for(int b=0;b<2;b++){ int blk=e.c[2*(a-1)+b]; if(blk<0) continue; int sg= b==1?1:-1; for(int x=0;x<M;x++) bf[blk][x]+= sg*(par(a&x)?-1:1); }
  // weights dense: w[f][sign][z]
  vector<ll> w((size_t)nF*2*K,0); vector<char> seen((size_t)nF*2*K,0);
  bool c1=true;
  for(auto& t: e.w){ int a=t[0], s=t[1], z=t[2]; ll val=t[3];
    if(a<1||a>=M||fidx[a]<0) return R;        // weight for a placed direction: malformed
    if(z<0||z>=K) return R;
    size_t ix=((size_t)fidx[a]*2+s)*K+z; if(seen[ix]) return R; seen[ix]=1;
    if(val<0||val>e.W) c1=false; w[ix]=val; }
  if(!c1) return R;
  // (C2) at all K*64 pairs
  vector<int> P((size_t)K*M,0); ll sumP=0; bool c2=true;
  int sgn[64][M]; for(int f=0;f<nF;f++) for(int x=0;x<M;x++) sgn[f][x]= par(F[f]&x)?1:0;  // 0:+ 1:-
  for(int z=0;z<K;z++){
    int* Pz=&P[(size_t)z*M];
    if(z){ int low=__builtin_ctz(z); int* Pp=&P[(size_t)(z&(z-1))*M]; for(int x=0;x<M;x++) Pz[x]=Pp[x]+bf[low][x]; }
    int Ps=Pz[0]; for(int x=1;x<M;x++) Ps=max(Ps,Pz[x]); sumP+=Ps;
    for(int x=0;x<M;x++){ int g2=Ps-Pz[x]; if(g2<0||(g2&1)) return R; ll tot=0;
      for(int f=0;f<nF;f++) tot+= w[((size_t)f*2+sgn[f][x])*K+z];
      if(tot> e.W*(ll)(g2/2)) c2=false; }
  }
  if(!c2) return R;
  // min over all k(k-1)+2k+1 placements
  ll totmin=0;
  for(int f=0;f<nF;f++){
    const ll* wp=&w[((size_t)f*2+0)*K]; const ll* wm=&w[((size_t)f*2+1)*K];
    ll tp=0,tm=0; for(int z=0;z<K;z++){ tp+=wp[z]; tm+=wm[z]; }
    ll best=tp+tm;                                   // (*,*)
    vector<ll> Sp(k,0), Sm(k,0);
    for(int z=0;z<K;z++) for(int i=0;i<k;i++) if((z>>i)&1){ Sp[i]+=wp[z]; Sm[i]+=wm[z]; }
    for(int i=0;i<k;i++){
      ll Lis=2*(Sp[i]+(tm-Sm[i])); best=min(best,Lis);     // (i,*): (a,1) in C_i, (a,0) new
      ll Lsj=2*(Sm[i]+(tp-Sp[i])); best=min(best,Lsj);     // (*,i): (a,1) new, (a,0) in C_i
    }
    for(int i=0;i<k;i++) for(int j=0;j<k;j++){ if(i==j) continue; ll s=0;
      for(int z=0;z<K;z++){ int zi=(z>>i)&1, zj=(z>>j)&1; if(zi&&!zj) s+=wp[z]; else if(!zi&&zj) s+=wm[z]; }
      best=min(best,4*s); }
    totmin+=best;
  }
  R.sumP=sumP; R.N= 2*e.W*sumP + (ll)nF*K*e.W - totmin; R.valid=true; return R;
}
static unordered_map<string, vector<int>> byKey; static vector<Entry> ents;
static ll TP, TQ;
// state: 0 unknown, 1 closed-leaf, 2 closed-inner, 3 fail
static unordered_map<string,int> memo; static unordered_map<string,int> depthOf;
static ll nLeaf=0, nInner=0, nFail=0, nMissing=0, nStatedNMismatch=0, nStatedSumPMismatch=0; static int maxDepth=0, maxKLeaf=0; 
static LL bestNum=0, bestDen=1; static string bestId; // largest leaf bound as fraction num/den
static map<int,ll> leafByK, innerByK; static vector<string> usedLeafIds; static set<int> usedEntries;
static FILE* dumpF=nullptr;
static int closeNode(const vector<signed char>& c, int k, int depth){
  string ks=key(c); auto it=memo.find(ks); if(it!=memo.end()) return it->second;
  auto ie=byKey.find(ks);
  if(ie==byKey.end()){ nMissing++; nFail++; memo[ks]=3; if(nMissing<=5) fprintf(stderr,"MISSING node at depth %d\n",depth); return 3; }
  // 1. certificate
  for(int idx: ie->second){ const Entry& e=ents[idx]; CertRes r=checkCert(e); if(!r.valid) continue;
    int K=1<<r.k; // bound = 3360 + 80 N / (3 K W) <= TP/TQ  <=>  (3360*3KW + 80N) * TQ <= TP * 3KW
    LL den=(LL)3*K*r.W, num=(LL)3360*den+(LL)80*r.N;
    if(num*(LL)TQ <= (LL)TP*den){
      memo[ks]=1; nLeaf++; leafByK[r.k]++; maxKLeaf=max(maxKLeaf,r.k); maxDepth=max(maxDepth,depth); usedEntries.insert(idx);
      if(e.statedN!=r.N) nStatedNMismatch++; if(e.statedSumP>=0 && e.statedSumP!=r.sumP) nStatedSumPMismatch++;
      if(num*bestDen > bestNum*den){ bestNum=num; bestDen=den; bestId=e.id; }
      if(dumpF) fprintf(dumpF,"%s %d %lld %lld %lld\n", e.id.c_str(), r.k, (ll)r.W, (ll)r.N, (ll)r.sumP);
      return 1; } }
  // 2. branch
  for(int idx: ie->second){ const Entry& e=ents[idx]; if(!e.branch) continue; int a=e.branch;
    if(a<1||a>=M||c[2*(a-1)]>=0||c[2*(a-1)+1]>=0) continue;   // not a free direction of this node
    bool all=true; int nch=0;
    for(int i=0;i<=k;i++) for(int j=0;j<=k;j++){          // i: block of (a,0) (k = new), j: block of (a,1) (k = new)
      if(i<k && j<k && i==j) continue;                    // pair: excluded (Lemma S0)
      vector<signed char> ch=c; ch[2*(a-1)]= i<k? i : k; ch[2*(a-1)+1]= j<k? j : (i<k? k : k+1);
      int kk; vector<signed char> cc=canon(ch,&kk); nch++;
      if(closeNode(cc,kk,depth+1)!=1 && memo[key(cc)]!=2) all=false; }
    if(nch!=k*k+k+1){ fprintf(stderr,"child count\n"); exit(3); }
    if(all){ memo[ks]=2; nInner++; innerByK[k]++; usedEntries.insert(idx); return 2; } }
  memo[ks]=3; nFail++; return 3;
}
static void pr128(LL v){ if(v==0){printf("0");return;} string s; bool neg=v<0; if(neg) v=-v; while(v>0){ s.push_back('0'+(int)(v%10)); v/=10;} if(neg) s.push_back('-'); reverse(s.begin(),s.end()); printf("%s",s.c_str()); }
static LL g128(LL a, LL b){ while(b){ LL t=a%b; a=b; b=t;} return a<0?-a:a; }
int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: treechk FILE ROOTBLK P Q [dumpfile]\n"); return 2; }
  TP=atoll(argv[3]); TQ=atoll(argv[4]); if(argc>5) dumpF=fopen(argv[5],"w");
  ifstream in(argv[1]); string line; unordered_map<string,int> byId; int cur=-1; ll nlines=0;
  while(getline(in,line)){ nlines++; if(line.empty()||line[0]=='#') continue; istringstream ss(line); string t; ss>>t;
    if(t=="NODE"){ Entry e; ss>>e.id; string lv; bool l6=false; while(ss>>lv) if(lv=="level=6") l6=true; if(!l6){ fprintf(stderr,"entry %s not level 6\n",e.id.c_str()); return 2; }
      if(byId.count(e.id)){ fprintf(stderr,"duplicate id %s\n",e.id.c_str()); return 2; } byId[e.id]=ents.size(); ents.push_back(e); cur=ents.size()-1; }
    else if(t=="BRANCH"){ string id; int a; ss>>id>>a; auto it=byId.find(id); if(it==byId.end()){ fprintf(stderr,"BRANCH for unknown id\n"); return 2; } if(ents[it->second].branch){ fprintf(stderr,"two BRANCH lines for id %s\n",id.c_str()); return 2; } ents[it->second].branch=a; }
    else if(cur<0) continue;
    else if(t=="blk"){ string s; ss>>s; vector<signed char> b=fromStr(s); int k; ents[cur].c=canon(b,&k); ents[cur].k=k; }
    else if(t=="W"){ ss>>ents[cur].W; }
    else if(t=="w"){ int a; string sg; ss>>a>>sg; int s= sg=="+"?0:(sg=="-"?1:-1); if(s<0){ ents[cur].bad=true; continue; } string it;
      while(ss>>it){ size_t p=it.find(':'); if(p==string::npos){ ents[cur].bad=true; break; } ll z=atoll(it.substr(0,p).c_str()), v=atoll(it.substr(p+1).c_str()); if(v>2000000000LL||v<-2000000000LL||z<0||z>100000){ ents[cur].bad=true; break; } ents[cur].w.push_back({a,s,(int)z,(int)v}); } }
    else if(t=="sumPstar"){ ss>>ents[cur].statedSumP; }
    else if(t=="N"){ ss>>ents[cur].statedN; }
    else if(t=="blocks"||t=="bound_approx"||t=="bound_exact"||t=="EXPECT") {}
    else { fprintf(stderr,"unknown line type '%s' at line %lld\n",t.c_str(),nlines); return 2; }
  }
  for(size_t i=0;i<ents.size();i++){ if(ents[i].c.empty()){ fprintf(stderr,"entry without blk\n"); return 2; } byKey[key(ents[i].c)].push_back(i); }
  printf("file: %lld lines, %zu NODE entries, %zu distinct block strings, entries with BRANCH: %d\n", nlines, ents.size(), byKey.size(), (int)count_if(ents.begin(),ents.end(),[](const Entry& e){return e.branch!=0;}));
  if(string(argv[2])=="CERTS"){ for(auto& e: ents){ CertRes r=checkCert(e); printf("CERT %s %s %lld %lld %d\n", e.id.c_str(), r.valid?"valid":"invalid", r.N, r.sumP, r.k); } return 0; }
  vector<signed char> rb=fromStr(argv[2]); int rk; vector<signed char> rc=canon(rb,&rk);
  printf("root given on the command line: %d blocks; equal to the first NODE of the file: %s\n", rk, key(rc)==key(ents[0].c)?"yes":"no");
  int st=closeNode(rc,rk,0);
  printf("tau = %lld/%lld\n",TP,TQ);
  printf("root closed: %s\n", (st==1||st==2)?"YES":"NO");
  printf("inner nodes %lld, leaves %lld (distinct block strings reached), failed nodes %lld, children not found in the file %lld\n", nInner,nLeaf,nFail,nMissing);
  printf("depth of the deepest leaf %d, largest number of blocks at a leaf %d\n", maxDepth, maxKLeaf);
  printf("leaves by number of blocks:"); for(auto& p: leafByK) printf(" %d:%lld",p.first,p.second); printf("\ninner nodes by number of blocks:"); for(auto& p: innerByK) printf(" %d:%lld",p.first,p.second); printf("\n");
  LL g=g128(bestNum,bestDen); printf("largest leaf bound = "); pr128(bestNum/g); printf("/"); pr128(bestDen/g); printf(" (entry %s) ~ %.6f\n", bestId.c_str(), (double)(bestNum/g)/(double)(bestDen/g));
  printf("leaves whose stated N differs from mine: %lld; whose stated sumPstar differs: %lld\n", nStatedNMismatch, nStatedSumPMismatch);
  printf("entries of the file used: %zu of %zu\n", usedEntries.size(), ents.size());
  if(dumpF) fclose(dumpF);
  return (st==1||st==2)?0:1;
}
