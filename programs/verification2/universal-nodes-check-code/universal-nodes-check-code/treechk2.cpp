// treechk2.cpp -- Verifier 2.  Own exact checker of a tree certificate "NODE / blk / BRANCH | W, w, sumPstar, N" (designs/tests/universal-node-trees-*.zip).
// Streaming version of my treechk.cpp (same rules, written from reductions/d6-light.md Section 4a.2 and the README of the zip; no code of the
// generator or of the designs agent's checker is used).
//   usage: treechk2 FILE ROOTBLK P Q
// Statement checked:  the node ROOTBLK (126 characters, '.' = free) is CLOSED at tau = P/Q, where a node is closed iff
//   (D) the file has an entry with the same block string (blocks renamed in the order of their first label) that carries weights W, w(a,s,z) with
//       (C1) 0 <= w <= W, (C2) sum_{a free} w(a, s_a(x), z) <= W (P*_z - P_z(x))/2 for all z, x, and 3360 + 80 N / (3 2^k W) <= P/Q with
//       N = 2 W sum_z P*_z + |F| 2^k W - sum_a L_a recomputed here (L_a = minimum over the k^2+k+1 pair-free placements);  or
//   (F) the file has an entry with the same block string and a line "BRANCH id a", a is a free direction of the node, and every one of the
//       k^2+k+1 pair-free placements of (a,0), (a,1) (generated here) is closed.
// Pass 1 stores, for every NODE entry, the block string, the BRANCH direction and the file offset; weights are read on demand.
// All arithmetic in 64-bit integers; fractions compared in __int128.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
static const int M=64, NL=126;
struct Ent { string id; ll off; int branch; };
static vector<Ent> ents; static unordered_map<string, vector<int>> byKey; static FILE* fp;
static vector<signed char> canon(const vector<signed char>& b, int* kout){
  vector<signed char> r(NL); int mp[130]; for(int i=0;i<130;i++) mp[i]=-1; int k=0;
  for(int i=0;i<NL;i++){ if(b[i]<0) r[i]=-1; else { if(mp[(int)b[i]]<0) mp[(int)b[i]]=k++; r[i]=mp[(int)b[i]]; } }
  *kout=k; return r; }
static string key(const vector<signed char>& c){ string s(NL,'.'); for(int i=0;i<NL;i++) s[i]= c[i]<0?'.':char('A'+c[i]); return s; }
static bool fromStr(const string& s, vector<signed char>& b){ if((int)s.size()!=NL) return false;
  b.assign(NL,-1); map<char,int> ids; for(int i=0;i<NL;i++){ if(s[i]=='.') continue; auto it=ids.find(s[i]); if(it==ids.end()) it=ids.emplace(s[i],(int)ids.size()).first; b[i]=it->second; }
  return true; }
static inline int par(int v){ return __builtin_parity(v); }
struct Cert { bool present=false, bad=false; ll W=0, statedN=-1, statedSumP=-1; vector<array<int,4>> w; };
static bool getl(string& line){ line.clear(); int ch; bool any=false; while((ch=fgetc(fp))!=EOF){ any=true; if(ch=='\n') break; line.push_back((char)ch); } return any; }
static Cert loadCert(const Ent& e){ Cert c; if(fseeko(fp,e.off,SEEK_SET)){ c.bad=true; return c; } string line;
  while(getl(line)){ if(line.empty()) continue; if(line.compare(0,5,"NODE ")==0) break; istringstream ss(line); string t; ss>>t;
    if(t=="W"){ if(!(ss>>c.W)) c.bad=true; c.present=true; }
    else if(t=="w"){ int a; string sg; if(!(ss>>a>>sg)){ c.bad=true; continue; } int s= sg=="+"?0:(sg=="-"?1:-1); if(s<0){ c.bad=true; continue; } string it;
      while(ss>>it){ size_t p=it.find(':'); if(p==string::npos||p==0||p+1>=it.size()){ c.bad=true; break; }
        for(size_t q=0;q<it.size();q++) if(q!=p && !isdigit((unsigned char)it[q])){ c.bad=true; break; }
        if(c.bad) break; ll z=atoll(it.substr(0,p).c_str()), v=atoll(it.substr(p+1).c_str()); if(v>2000000000LL||z>70000||it.size()>24){ c.bad=true; break; } c.w.push_back({a,s,(int)z,(int)v}); } }
    else if(t=="sumPstar"){ ss>>c.statedSumP; } else if(t=="N"){ ss>>c.statedN; } else if(t=="BRANCH"){} else c.bad=true; }
  return c; }
struct CertRes { bool valid; ll N, sumP; };
static CertRes checkCert(const vector<signed char>& cb, int k, const Cert& e){
  CertRes R; R.valid=false; R.N=0; R.sumP=0; if(k>16||e.W<1||e.W>2000000000LL||e.bad||!e.present) return R; int K=1<<k;
  int fidx[64]; vector<int> F; for(int a=1;a<M;a++){ bool f0=cb[2*(a-1)]<0, f1=cb[2*(a-1)+1]<0; if(f0!=f1) return R; if(f0){ fidx[a]=F.size(); F.push_back(a);} else fidx[a]=-1; }
  int nF=F.size();
  vector<array<int,M>> bf(k); for(auto& v: bf) v.fill(0);
  for(int a=1;a<M;a++) for(int b=0;b<2;b++){ int blk=cb[2*(a-1)+b]; if(blk<0) continue; for(int x=0;x<M;x++){ bool covers= ((par(a&x)+b)&1)==1; bf[blk][x]+= covers? 1 : -1; } }
  vector<ll> w((size_t)nF*2*K,0); vector<char> seen((size_t)nF*2*K,0);
  for(auto& t: e.w){ int a=t[0], s=t[1], z=t[2]; ll val=t[3];
    if(a<1||a>=M||fidx[a]<0) return R; if(z<0||z>=K) return R;
    size_t ix=((size_t)fidx[a]*2+s)*K+z; if(seen[ix]) return R; seen[ix]=1;
    if(val<0||val>e.W) return R; w[ix]=val; }                                             // (C1)
  vector<int> P((size_t)K*M,0); ll sumP=0;
  static int sgn[64][M]; for(int f=0;f<nF;f++) for(int x=0;x<M;x++) sgn[f][x]= par(F[f]&x)?1:0;
  for(int z=0;z<K;z++){ int* Pz=&P[(size_t)z*M];
    if(z){ int low=__builtin_ctz(z); int* Pp=&P[(size_t)(z&(z-1))*M]; for(int x=0;x<M;x++) Pz[x]=Pp[x]+bf[low][x]; }
    int Ps=Pz[0]; for(int x=1;x<M;x++) Ps=max(Ps,Pz[x]); sumP+=Ps;
    for(int x=0;x<M;x++){ int g2=Ps-Pz[x]; if(g2<0||(g2&1)) return R; ll tot=0;
      for(int f=0;f<nF;f++) tot+= w[((size_t)f*2+sgn[f][x])*K+z];
      if(tot> e.W*(ll)(g2/2)) return R; } }                                               // (C2)
  ll totmin=0;
  for(int f=0;f<nF;f++){ const ll* wp=&w[((size_t)f*2+0)*K]; const ll* wm=&w[((size_t)f*2+1)*K];
    ll tp=0,tm=0; for(int z=0;z<K;z++){ tp+=wp[z]; tm+=wm[z]; }
    ll best=tp+tm; vector<ll> Sp(k,0), Sm(k,0);
    for(int z=0;z<K;z++){ if(!wp[z]&&!wm[z]) continue; for(int i=0;i<k;i++) if((z>>i)&1){ Sp[i]+=wp[z]; Sm[i]+=wm[z]; } }
    for(int i=0;i<k;i++){ best=min(best,2*(Sp[i]+(tm-Sm[i]))); best=min(best,2*(Sm[i]+(tp-Sp[i]))); }
    // blocks i != j:  4 sum_z ( w+ [i in z, j not in z] + w- [i not in z, j in z] )
    vector<ll> A((size_t)k*k,0), B((size_t)k*k,0);     // A[i][j] = sum w+ over z with i in z, j not in z ; B[i][j] = sum w- over z with i not in z, j in z
    for(int z=0;z<K;z++){ ll a=wp[z], b=wm[z]; if(!a&&!b) continue; for(int i=0;i<k;i++) for(int j=0;j<k;j++){ int zi=(z>>i)&1, zj=(z>>j)&1; if(zi&&!zj) A[i*k+j]+=a; else if(!zi&&zj) B[i*k+j]+=b; } }
    for(int i=0;i<k;i++) for(int j=0;j<k;j++){ if(i==j) continue; best=min(best,4*(A[i*k+j]+B[i*k+j])); }
    totmin+=best; }
  R.sumP=sumP; R.N= 2*e.W*sumP + (ll)nF*K*e.W - totmin; R.valid=true; return R; }
static ll TP, TQ;
static unordered_map<string,int> memo;   // 1 closed leaf, 2 closed inner, 3 fail
static ll nLeaf=0, nInner=0, nFail=0, nMissing=0, nStatedN=0, nStatedS=0, nInvalid=0, nAbove=0; static int maxDepth=0, maxKLeaf=0;
static LL bestNum=0, bestDen=1; static string bestId; static map<int,ll> leafByK, innerByK, leafByDepth, innerByDepth; static set<int> used;
static int closeNode(const vector<signed char>& c, int k, int depth){
  string ks=key(c); auto it=memo.find(ks); if(it!=memo.end()) return it->second;
  auto ie=byKey.find(ks);
  if(ie==byKey.end()){ nMissing++; nFail++; memo[ks]=3; if(nMissing<=5) fprintf(stderr,"MISSING node at depth %d: %s\n",depth,ks.c_str()); return 3; }
  for(int idx: ie->second){ const Ent& e=ents[idx]; if(e.branch) continue; Cert ct=loadCert(e); if(!ct.present) continue; CertRes r=checkCert(c,k,ct);
    if(!r.valid){ nInvalid++; if(nInvalid<=5) fprintf(stderr,"INVALID certificate, entry %s\n", e.id.c_str()); continue; }
    int K=1<<k; LL den=(LL)3*K*ct.W, num=(LL)3360*den+(LL)80*r.N;
    if(num*(LL)TQ <= (LL)TP*den){ memo[ks]=1; nLeaf++; leafByK[k]++; leafByDepth[depth]++; maxKLeaf=max(maxKLeaf,k); maxDepth=max(maxDepth,depth); used.insert(idx);
      if(ct.statedN!=r.N) nStatedN++; if(ct.statedSumP!=r.sumP) nStatedS++;
      if(num*bestDen > bestNum*den){ bestNum=num; bestDen=den; bestId=e.id; }
      return 1; }
    else { nAbove++; if(nAbove<=5) fprintf(stderr,"certificate valid but bound above tau, entry %s\n", e.id.c_str()); } }
  for(int idx: ie->second){ const Ent& e=ents[idx]; if(!e.branch) continue; int a=e.branch;
    if(a<1||a>=M||c[2*(a-1)]>=0||c[2*(a-1)+1]>=0) continue;
    bool all=true; int nch=0;
    for(int i=0;i<=k;i++) for(int j=0;j<=k;j++){ if(i<k && j<k && i==j) continue;
      vector<signed char> ch=c; ch[2*(a-1)]= i<k? i : k; ch[2*(a-1)+1]= j<k? j : (i<k? k : k+1);
      int kk; vector<signed char> cc=canon(ch,&kk); nch++;
      int st=closeNode(cc,kk,depth+1); if(st!=1 && st!=2) all=false; }
    if(nch!=k*k+k+1){ fprintf(stderr,"child count\n"); exit(3); }
    if(all){ memo[ks]=2; nInner++; innerByK[k]++; innerByDepth[depth]++; used.insert(idx); return 2; } }
  memo[ks]=3; nFail++; return 3; }
static void pr128(LL v){ if(v==0){printf("0");return;} string s; while(v>0){ s.push_back('0'+(int)(v%10)); v/=10;} reverse(s.begin(),s.end()); printf("%s",s.c_str()); }
static LL g128(LL a, LL b){ while(b){ LL t=a%b; a=b; b=t;} return a; }
int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: treechk2 FILE ROOTBLK P Q\n"); return 2; }
  TP=atoll(argv[3]); TQ=atoll(argv[4]); fp=fopen(argv[1],"rb"); if(!fp){ fprintf(stderr,"cannot open\n"); return 2; }
  string line; ll off=0, nlines=0, nbr=0, nW=0; unordered_map<string,int> byId; int cur=-1; vector<string> keys;
  while(getl(line)){ ll start=off; off+= (ll)line.size()+1; nlines++; (void)start; if(line.empty()) continue;
    if(line[0]=='w'&&line.size()>1&&line[1]==' ') continue;
    if(line.find('\r')!=string::npos){ fprintf(stderr,"carriage return in line %lld\n",nlines); return 2; }
    istringstream ss(line); string t; ss>>t;
    if(t=="NODE"){ Ent e; ss>>e.id; e.off=-1; e.branch=0; if(byId.count(e.id)){ fprintf(stderr,"duplicate id %s\n",e.id.c_str()); return 2; } byId[e.id]=ents.size(); ents.push_back(e); keys.push_back(""); cur=ents.size()-1; }
    else if(t=="blk"){ if(cur<0||!keys[cur].empty()){ fprintf(stderr,"blk line out of place, line %lld\n",nlines); return 2; } string s; ss>>s; vector<signed char> b; if(!fromStr(s,b)){ fprintf(stderr,"bad blk, line %lld\n",nlines); return 2; }
      int k; vector<signed char> cb=canon(b,&k); keys[cur]=key(cb); ents[cur].off=off; }
    else if(t=="BRANCH"){ string id; int a; if(!(ss>>id>>a)||cur<0||id!=ents[cur].id||ents[cur].branch){ fprintf(stderr,"BRANCH line out of place, line %lld\n",nlines); return 2; } ents[cur].branch=a; nbr++; }
    else if(t=="W"){ nW++; } else if(t=="sumPstar"||t=="N"){} else { fprintf(stderr,"unknown line type '%s' at line %lld\n",t.c_str(),nlines); return 2; } }
  { fseeko(fp,0,SEEK_END); ll sz=ftello(fp); if(sz!=off && sz+1!=off){ fprintf(stderr,"size %lld, counted %lld\n",sz,off); return 2; } }
  clearerr(fp);
  for(size_t i=0;i<ents.size();i++){ if(keys[i].empty()){ fprintf(stderr,"entry without blk\n"); return 2; } byKey[keys[i]].push_back(i); }
  printf("file: %lld lines, %zu NODE entries, %zu distinct block strings, entries with BRANCH %lld, with W %lld\n", nlines, ents.size(), byKey.size(), nbr, nW);
  vector<signed char> rb; if(!fromStr(argv[2],rb)){ fprintf(stderr,"bad root string\n"); return 2; } int rk; vector<signed char> rc=canon(rb,&rk);
  printf("root given on the command line: %d blocks; equal to the first NODE of the file: %s\n", rk, key(rc)==keys[0]?"yes":"no");
  int st=closeNode(rc,rk,0);
  printf("tau = %lld/%lld\nroot closed: %s\n",TP,TQ,(st==1||st==2)?"YES":"NO");
  printf("inner nodes %lld, leaves %lld (distinct block strings reached), failed nodes %lld, children not found in the file %lld, invalid certificates met %lld, valid certificates above tau met %lld\n", nInner,nLeaf,nFail,nMissing,nInvalid,nAbove);
  printf("depth of the deepest leaf %d, largest number of blocks at a leaf %d\n", maxDepth, maxKLeaf);
  printf("leaves by depth:"); for(auto& p: leafByDepth) printf(" %d:%lld",p.first,p.second); printf("\ninner nodes by depth:"); for(auto& p: innerByDepth) printf(" %d:%lld",p.first,p.second);
  printf("\nleaves by number of blocks:"); for(auto& p: leafByK) printf(" %d:%lld",p.first,p.second); printf("\ninner nodes by number of blocks:"); for(auto& p: innerByK) printf(" %d:%lld",p.first,p.second); printf("\n");
  if(nLeaf){ LL g=g128(bestNum,bestDen); printf("largest leaf bound = "); pr128(bestNum/g); printf("/"); pr128(bestDen/g); printf(" (entry %s) ~ %.6f\n", bestId.c_str(), (double)(bestNum/g)/(double)(bestDen/g)); }
  printf("leaves whose stated N differs from mine: %lld; whose stated sumPstar differs: %lld\n", nStatedN, nStatedS);
  printf("entries of the file used: %zu of %zu\n", used.size(), ents.size());
  return (st==1||st==2)?0:1; }
