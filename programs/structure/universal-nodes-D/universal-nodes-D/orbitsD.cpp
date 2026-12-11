// orbitsD.cpp : the class computation of orbitsD.py in C++ (for the large list DD).  usage: orbitsD GENS LIST CLASSES_OUT [MEMBERS_OUT [QUERY]]
// QUERY: lines "g node"; for each the number of the class that contains this case is printed (-1: not a listed case).
// GENS: file of dump_gens.py.  Classes = connected components of the listed cases (g, normalised node) under the generator maps;
// after a map, a second hyperplane T_w with w >= 32 is moved to T_(w-32) by x -> x + (c0.x) 32, c0 = lowest bit of w mod 32.
// Every image of a listed case must be listed (count printed; must be 0).  Same output format as orbitsD.py.
#include <bits/stdc++.h>
using namespace std;
static const char *DIG = "0123456789abcdefghijklmnopqrstuvwxyz";
static string norm(const string &s) { int ren[128]; memset(ren, -1, sizeof ren); int n = 0; string o(s.size(), '.'); for (size_t i = 0; i < s.size(); i++) if (s[i] != '.') { int &r = ren[(int)s[i]]; if (r < 0) r = n++; o[i] = DIG[r]; } return o; }
static vector<int> parent;
static int find(int i) { while (parent[i] != i) { parent[i] = parent[parent[i]]; i = parent[i]; } return i; }
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: orbitsD GENS LIST CLASSES_OUT [MEMBERS_OUT]\n"); return 1; }
    int ng; vector<array<int, 126>> PM; vector<array<int, 6>> LL; array<int, 126> FX[5];
    { ifstream f(argv[1]); f >> ng; PM.resize(ng); LL.resize(ng); for (int i = 0; i < ng; i++) { for (int k = 0; k < 126; k++) f >> PM[i][k]; for (int k = 0; k < 6; k++) f >> LL[i][k]; } for (int j = 0; j < 5; j++) for (int k = 0; k < 126; k++) f >> FX[j][k]; if (!f) { fprintf(stderr, "bad generator file\n"); return 2; } }
    vector<string> nodes; vector<array<string, 6>> info; vector<int> gs;
    { ifstream f(argv[2]); string l; while (getline(f, l)) { if (l.empty()) continue; istringstream ss(l); array<string, 6> t; string nd; for (int k = 0; k < 6; k++) ss >> t[k]; ss >> nd; if (nd.size() != 126) { fprintf(stderr, "bad line\n"); return 2; } nodes.push_back(norm(nd)); info.push_back(t); gs.push_back(atoi(t[0].c_str())); } }
    size_t N = nodes.size(); unordered_map<string, int> index; index.reserve(N * 2); long dup = 0; parent.resize(N); for (size_t i = 0; i < N; i++) parent[i] = (int)i;
    vector<int> first(N);
    for (size_t i = 0; i < N; i++) { string key = string(1, (char)gs[i]) + nodes[i]; auto it = index.find(key); if (it == index.end()) { index.emplace(key, (int)i); first[i] = (int)i; } else { dup++; first[i] = it->second; parent[find((int)i)] = find(it->second); } }
    printf("cases: %zu ; cases with the same (g, node) as an earlier case: %ld\n", N, dup);
    long miss = 0; string img(126, '.'), img2(126, '.');
    for (size_t i = 0; i < N; i++) { if (first[i] != (int)i) continue; const string &s = nodes[i]; int g = gs[i];
        for (int q = 0; q < ng; q++) { fill(img.begin(), img.end(), '.'); for (int k = 0; k < 126; k++) if (s[k] != '.') img[PM[q][k]] = s[k];
            int w = 0; for (int k = 0; k < 6; k++) if (g >> k & 1) w ^= LL[q][k];
            if (w >= 32) { int c0 = __builtin_ctz(w & 31); fill(img2.begin(), img2.end(), '.'); for (int k = 0; k < 126; k++) if (img[k] != '.') img2[FX[c0][k]] = img[k]; img = img2; w ^= 32; }
            if (w < 1 || w > 31) { fprintf(stderr, "FATAL: image hyperplane\n"); return 3; }
            auto it = index.find(string(1, (char)w) + norm(img)); if (it == index.end()) { miss++; continue; }
            int a = find((int)i), b = find(it->second); if (a != b) parent[a] = b; } }
    printf("distinct (g, node): %zu ; images that are not in the list (must be 0): %ld\n", index.size(), miss);
    map<int, vector<int>> cls; for (size_t i = 0; i < N; i++) cls[find((int)i)].push_back((int)i);
    printf("classes: %zu\n", cls.size());
    struct Row { long size; string node; int i0; int nl, nb; }; vector<Row> rows;
    for (auto &kv : cls) { int i0 = kv.second[0]; const string &s = nodes[i0]; int nl = 0; set<char> bl; for (char ch : s) if (ch != '.') { nl++; bl.insert(ch); } rows.push_back({(long)kv.second.size(), s, i0, nl, (int)bl.size()}); }
    sort(rows.begin(), rows.end(), [](const Row &a, const Row &b) { if (a.size != b.size) return a.size > b.size; return a.node < b.node; });
    map<pair<int, int>, int> hist; map<long, int> sizes; FILE *fo = fopen(argv[3], "w"); map<int, int> classOfRoot;
    for (size_t n = 0; n < rows.size(); n++) { const Row &r = rows[n]; hist[{r.nl, r.nb}]++; sizes[r.size]++; classOfRoot[find(r.i0)] = (int)n; const auto &t = info[r.i0];
        fprintf(fo, "%zu cases=%ld g=%s l1=%s l2=%s sigma=%s sys=%s placed_labels=%d blocks=%d %s\n", n, r.size, t[0].c_str(), t[1].c_str(), t[2].c_str(), t[4].c_str(), t[5].c_str(), r.nl, r.nb, r.node.c_str()); }
    fclose(fo);
    printf("classes by (placed labels, blocks):"); for (auto &h : hist) printf(" (%d,%d):%d", h.first.first, h.first.second, h.second); printf("\n");
    printf("class sizes:"); for (auto &h : sizes) printf(" %ld x%d", h.first, h.second); printf("\n");
    if (argc > 4) { FILE *fm = fopen(argv[4], "w"); for (size_t i = 0; i < N; i++) fprintf(fm, "%d\n", classOfRoot[find((int)i)]); fclose(fm); }
    if (argc > 5) { ifstream f(argv[5]); string l; int qi = 0; while (getline(f, l)) { if (l.empty()) continue; istringstream ss(l); int w; string nd; ss >> w >> nd; auto it = index.find(string(1, (char)w) + norm(nd)); printf("QUERY %d %d\n", qi++, it == index.end() ? -1 : classOfRoot[find(it->second)]); } }
    return miss ? 4 : 0;
}
