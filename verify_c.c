/*
 * Independent C99 verifier for Erdős Problem #544 P4-replacement gadgets (m = 2, 3, 4, 5, 6).
 * Uses exact Bron-Kerbosch / recursive bitmask search with max-degree pivot pruning,
 * completely independent of verify.py.
 *
 * Build & run:
 *   gcc -O3 -std=c99 -Wall -Wextra verify_c.c -o verify_c && ./verify_c
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int popcnt64(uint64_t x) {
    return __builtin_popcountll(x);
}

static int ctz64(uint64_t x) {
    return __builtin_ctzll(x);
}

static int best_alpha;
static uint64_t g_adj[64];

static void dfs_alpha(uint64_t cand, int sz) {
    if (sz + popcnt64(cand) <= best_alpha) return;
    if (cand == 0) {
        best_alpha = sz;
        return;
    }
    /* Pick vertex in cand with maximum degree inside cand */
    uint64_t m = cand;
    int best_v = -1, best_d = -1;
    while (m) {
        int v = ctz64(m);
        m &= m - 1;
        int d = popcnt64(g_adj[v] & cand);
        if (d > best_d) {
            best_d = d;
            best_v = v;
        }
    }
    uint64_t bit = 1ULL << best_v;
    /* Branch 1: include best_v */
    dfs_alpha(cand & ~bit & ~g_adj[best_v], sz + 1);
    /* Branch 2: exclude best_v */
    dfs_alpha(cand & ~bit, sz);
}

static int exact_alpha(int n, const uint64_t *adj, uint64_t allowed) {
    for (int i = 0; i < n; i++) g_adj[i] = adj[i];
    best_alpha = 0;
    dfs_alpha(allowed, 0);
    return best_alpha;
}

static int p4_alpha_table[16] = {
    2, 2, 2, 1, 2, 2, 2, 1,
    2, 1, 2, 1, 1, 1, 1, 0
};

static int check_gadget(const char *label, int m, int n, const uint64_t *adj, const int *part) {
    /* 1. Triangle-free */
    for (int u = 0; u < n; u++) {
        for (int v = u + 1; v < n; v++) {
            if (((adj[u] >> v) & 1ULL) && (adj[u] & adj[v])) {
                fprintf(stderr, "FAIL %s: triangle involving (%d,%d)\n", label, u, v);
                return 0;
            }
        }
    }
    /* 2. Interface edge restrictions for P4: edges only between (0,1), (1,2), (2,3) */
    for (int u = 0; u < n; u++) {
        for (int v = u + 1; v < n; v++) {
            if ((adj[u] >> v) & 1ULL) {
                int pu = part[u], pv = part[v];
                if (pu < 4 && pv < 4) {
                    int diff = pu > pv ? pu - pv : pv - pu;
                    if (diff != 1) {
                        fprintf(stderr, "FAIL %s: forbidden edge (%d,%d) between A_%d and A_%d\n",
                                label, u, v, pu, pv);
                        return 0;
                    }
                }
            }
        }
    }
    /* 3. Exact alpha(Q - A_S) <= m + alpha(P4 - S) for all 16 subsets S */
    for (int S = 0; S < 16; S++) {
        int req = m + p4_alpha_table[S];
        uint64_t allowed = 0;
        for (int u = 0; u < n; u++) {
            if (part[u] == 4 || !((S >> part[u]) & 1)) {
                allowed |= (1ULL << u);
            }
        }
        int a = exact_alpha(n, adj, allowed);
        if (a > req) {
            fprintf(stderr, "FAIL %s: S=%d alpha=%d > req=%d\n", label, S, a, req);
            return 0;
        }
    }
    printf("C99 VERIFIED %s: m=%d n=%2d gain=%2d (all 16/16 subsets PASS)\n", label, m, n, n - 4);
    return 1;
}

int main(void) {
    int ok = 1;

    /* Gadget m=2 (12v) */
    {
        int n = 12;
        uint64_t adj[12] = {0};
        int edges[][2] = {
            {0,2},{0,3},{0,8},{1,2},{1,9},{1,11},{2,4},{2,5},{3,5},{3,9},{3,10},
            {4,7},{4,9},{4,10},{5,6},{5,7},{6,8},{6,10},{7,11},{8,9},{8,11},{10,11}
        };
        int ne = (int)(sizeof(edges) / sizeof(edges[0]));
        for (int i = 0; i < ne; i++) {
            adj[edges[i][0]] |= 1ULL << edges[i][1];
            adj[edges[i][1]] |= 1ULL << edges[i][0];
        }
        int part[12] = {0,0,1,1,2,2,3,3,4,4,4,4};
        ok &= check_gadget("m=2 (12v)", 2, n, adj, part);
    }

    /* EPAD nested 27-vertex graph edges (for m=3,4,5 via G_order - {0}) */
    int epad[][2] = {
        {0,1},{0,2},{0,5},{0,8},{0,13},{0,17},{0,22},{1,4},{1,11},{1,12},{1,21},
        {2,3},{2,7},{2,11},{2,16},{2,21},{2,26},{3,4},{3,6},{3,10},{3,13},{3,20},{3,24},
        {4,7},{4,9},{4,16},{4,18},{4,26},{5,6},{5,7},{5,10},{5,20},{5,24},{5,26},
        {6,9},{6,12},{6,15},{6,18},{7,12},{7,13},{7,22},{8,9},{8,10},{8,12},{8,15},{8,24},{8,25},
        {9,11},{9,14},{9,19},{9,23},{10,11},{10,18},{10,19},{10,23},{11,15},{11,17},{11,25},
        {12,14},{12,17},{13,14},{13,15},{13,19},{13,25},{14,16},{14,18},{14,20},
        {15,16},{15,20},{15,23},{16,19},{16,22},{16,24},{17,18},{17,19},{17,20},{17,24},
        {18,21},{18,25},{19,21},{19,26},{20,21},{20,22},{21,24},{22,23},{22,25},
        {23,24},{23,26},{25,26}
    };
    int ne_epad = (int)(sizeof(epad) / sizeof(epad[0]));

    /* Gadget m=3 (16v) */
    {
        int n = 16;
        uint64_t adj[16] = {0};
        for (int i = 0; i < ne_epad; i++) {
            int u = epad[i][0], v = epad[i][1];
            if (u >= 1 && u < 17 && v >= 1 && v < 17) {
                adj[u - 1] |= 1ULL << (v - 1);
                adj[v - 1] |= 1ULL << (u - 1);
            }
        }
        int part[16] = {0,3,4,1,3,2,2,0,4,4,4,1,3,4,4,4};
        ok &= check_gadget("m=3 (16v)", 3, n, adj, part);
    }

    /* Gadget m=4 (21v) */
    {
        int n = 21;
        uint64_t adj[21] = {0};
        for (int i = 0; i < ne_epad; i++) {
            int u = epad[i][0], v = epad[i][1];
            if (u >= 1 && u < 22 && v >= 1 && v < 22) {
                adj[u - 1] |= 1ULL << (v - 1);
                adj[v - 1] |= 1ULL << (u - 1);
            }
        }
        int part[21] = {0,3,4,1,3,2,2,0,4,4,4,1,3,2,4,4,0,4,4,4,4};
        ok &= check_gadget("m=4 (21v)", 4, n, adj, part);
    }

    /* Gadget m=5 (26v) */
    {
        int n = 26;
        uint64_t adj[26] = {0};
        for (int i = 0; i < ne_epad; i++) {
            int u = epad[i][0], v = epad[i][1];
            if (u >= 1 && u < 27 && v >= 1 && v < 27) {
                adj[u - 1] |= 1ULL << (v - 1);
                adj[v - 1] |= 1ULL << (u - 1);
            }
        }
        int part[26] = {0,3,4,1,3,2,2,0,4,4,4,1,3,2,4,4,0,4,4,4,4,3,4,4,4,2};
        ok &= check_gadget("m=5 (26v)", 5, n, adj, part);
    }

    /* Gadget m=6 (34v = K_35 - {0}) */
    {
        int n = 34;
        uint64_t adj[34] = {0};
        int dists[4] = {1, 7, 11, 16};
        for (int i = 1; i < 35; i++) {
            for (int k = 0; k < 4; k++) {
                int j1 = (i + dists[k]) % 35;
                int j2 = (i - dists[k] + 35) % 35;
                if (j1 != 0) adj[i - 1] |= 1ULL << (j1 - 1);
                if (j2 != 0) adj[i - 1] |= 1ULL << (j2 - 1);
            }
        }
        int part[34];
        for (int i = 0; i < 34; i++) part[i] = 4;
        int a0[4] = {1, 16, 24, 28};
        int a1[4] = {2, 17, 25, 29};
        int a2[4] = {6, 10, 18, 33};
        int a3[4] = {7, 11, 19, 34};
        for (int k = 0; k < 4; k++) {
            part[a0[k] - 1] = 0;
            part[a1[k] - 1] = 1;
            part[a2[k] - 1] = 2;
            part[a3[k] - 1] = 3;
        }
        ok &= check_gadget("m=6 (34v)", 6, n, adj, part);
    }

    if (!ok) {
        fprintf(stderr, "RESULT: FAIL\n");
        return 1;
    }
    printf("RESULT: PASS\n");
    return 0;
}
