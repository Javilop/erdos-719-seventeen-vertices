// Enumerate all 2^20 labelled six-point hypergraphs directly.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
struct T {
    int a, b, c, m;
};
int main() {
    int K[6][6][6] = {};
    vector<T> ts;
    // Index the twenty triples of the six points.
    for (int a = 0; a < 6; a++)
        for (int b = a + 1; b < 6; b++)
            for (int c = b + 1; c < 6; c++) {
                int m = 1 << ts.size();
                ts.push_back(T{a, b, c, m});
                K[a][b][c] = K[a][c][b] = K[b][a][c] = K[b][c][a] = K[c][a][b] = K[c][b][a] =
                    m;
            }
    using I = int64_t;
    I W[2][4][4][4][2] = {};
    for (int h = 0; h < 2; h++)
        for (int i = 0; i < 4; i++)
            for (int j = 0; j < 4; j++)
                for (int k = 0; k < 4; k++)
                    if (!(cin >> W[h][i][j][k][0] >> W[h][i][j][k][1]))
                        return 2;
    I low[2] = {INT64_MAX, INT64_MAX};
    int witness[2] = {0, 0};
    // One bit per triple, in lexicographic order. A set bit marks a hole.
    for (int H = 0; H < (1 << 20); H++) {
        I s[2] = {0, 0};
        for (auto [a, b, c, m] : ts) {
            int r[3] = {}, t = 0;
            for (int d = 0; d < 6; d++)
                if (d != a && d != b && d != c) {
                    int mask = K[a][b][d] | K[a][c][d] | K[b][c][d];
                    r[t++] = popcount((unsigned)(mask & H));
                }
            auto v = W[!!(H & m)][r[0]][r[1]][r[2]];
            s[0] += v[0];
            s[1] += v[1];
        }
        for (int a = 0; a < 2; a++)
            if (s[a] < low[a]) {
                low[a] = s[a];
                witness[a] = H;
            }
    }
    for (int a = 0; a < 2; a++)
        cout << low[a] << " " << witness[a] << "\n";
    return 0;
}
