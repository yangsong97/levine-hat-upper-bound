// lemma0.cpp : all 1,666,560 systems (p; f1,f2,f3; eps) of level 5 (definition of d6-shallow-addenda.md, Section 4.11): the pattern of a system is the
// set {Y_0,..,Y_3} of its four label sets; counted: the number of different patterns, the number of systems per pattern, and whether all systems of a
// pattern have the same mixture rule (for every mixture label: the same unordered pair of allowed label sets, {Y_0,Y_2} for c = 0, {Y_1,Y_3} for c = 1).
#include <cstdio>
#include <map>
#include <array>
#include <algorithm>
typedef unsigned long long u64;
static inline int par(int v){ return __builtin_parity((unsigned)v); }
static int YI[8][2] = {{-1,-1},{0,1},{-2,-2},{2,3},{0,2},{1,2},{1,3},{0,3}};
int main(){
  std::map<std::array<u64,4>,std::pair<int,std::array<u64,6>>> pat;   // pattern -> (count, rule = (mixture label set, sorted pair {Y_0,Y_2} for c=0 labels..))
  long nsys=0,clash=0;
  for(int f1=1;f1<32;f1++) for(int f2=1;f2<32;f2++){ if(f2==f1) continue; for(int f3=1;f3<32;f3++){ if(f3==f1||f3==f2||f3==(f1^f2)) continue;
    int al[32]; for(int a=1;a<32;a++) al[a]=par(a&f1)+2*par(a&f2)+4*par(a&f3);
    for(int p=0;p<32;p++) for(int e=0;e<2;e++){ nsys++; std::array<u64,4> m={0,0,0,0}; u64 mix0=0,mix1=0;
      for(int a=1;a<32;a++){ int cp=par(a&p)^e; for(int b=0;b<2;b++){ int i=2*(a-1)+b; int c=cp^b;
        if(al[a]==2){ if(c==0) mix0|=1ULL<<i; else mix1|=1ULL<<i; } else if(al[a]) m[YI[al[a]][c]]|=1ULL<<i; } }
      // rule as a canonical object: the set of pairs (mixture label, unordered pair of allowed label sets); here: for the labels of mix0 the pair {m0,m2}, for mix1 {m1,m3}.
      // canonical encoding: sort the two groups (labels, min set, max set) lexicographically
      std::array<u64,3> g0={mix0,std::min(m[0],m[2]),std::max(m[0],m[2])}, g1={mix1,std::min(m[1],m[3]),std::max(m[1],m[3])};
      if(g1<g0) std::swap(g0,g1);
      std::array<u64,4> key=m; std::sort(key.begin(),key.end());
      std::array<u64,6> rule={g0[0],g0[1],g0[2],g1[0],g1[1],g1[2]};
      auto it=pat.find(key); if(it==pat.end()) pat[key]={1,rule}; else { it->second.first++; if(it->second.second!=rule) clash++; } } } }
  long n8=0; for(auto&kv:pat) if(kv.second.first==8) n8++;
  printf("systems %ld; patterns %zu; patterns with exactly 8 systems %ld; systems whose mixture rule differs from the first system of their pattern %ld\n",nsys,pat.size(),n8,clash);
  return (nsys==1666560&&pat.size()==208320&&n8==208320&&clash==0)?0:1;
}
