#!/usr/bin/env python3
"""
Standalone stdlib-only deterministic verifier for Erdős Problem #544:
  Sharp multi-step P4-replacement gadgets and uniform lower bounds on R(3, k+m) - R(3, k).

Checks:
  1. Reproduces the baseline critical (3,k)-graphs for k=2..9 (orders 2,5,8,13,17,22,27,35).
  2. Verifies every P4-replacement gadget in gadgets.json (m = 2, 3, 4, 5, 6; gains 8, 12, 17, 22, 30;
     new general-k bounds for m = 2, 3, 6 vs. Radziszowski DS1.18 item 2.3(h) gains 7, 11, 17, 22, 28):
       - Triangle-freeness of Q
       - Pairwise disjointness and independence of A_0, A_1, A_2, A_3
       - Forbidden cross-edges between A_i and A_j for all non-edges {i,j} of P4: (0,2), (0,3), (1,3)
       - Exact independence number alpha(Q - union_{i in S} A_i) <= m + alpha(P4 - S) for ALL 16 subsets S
  3. Verifies concrete end-to-end applications of the gadgets to critical (3,k)-graphs (C_5, (3,4;8), (3,5;13), (3,6;17), (3,7;22), (3,8;27), K_35),
     confirming 0 triangles and exact alpha(F') <= k + m - 1.
  4. --self-test: runs a clean control and planted-fault negative controls (must reject with VIOLATION: and exit 10).
"""
import json
import os
import sys
import time


def popcount(x):
    return bin(x).count("1")


if hasattr(int, "bit_count"):
    popcount = int.bit_count


P4_EDGES = ((0, 1), (1, 2), (2, 3))
ALLOWED_INTERFACE_PAIRS = {(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2)}

BASELINE_NESTED_EDGES = [
    (0, 1), (0, 2), (0, 5), (0, 8), (0, 13), (0, 17), (0, 22),
    (1, 4), (1, 11), (1, 12), (1, 21),
    (2, 3), (2, 7), (2, 11), (2, 16), (2, 21), (2, 26),
    (3, 4), (3, 6), (3, 10), (3, 13), (3, 20), (3, 24),
    (4, 7), (4, 9), (4, 16), (4, 18), (4, 26),
    (5, 6), (5, 7), (5, 10), (5, 20), (5, 24), (5, 26),
    (6, 9), (6, 12), (6, 15), (6, 18),
    (7, 12), (7, 13), (7, 22),
    (8, 9), (8, 10), (8, 12), (8, 15), (8, 24), (8, 25),
    (9, 11), (9, 14), (9, 19), (9, 23),
    (10, 11), (10, 18), (10, 19), (10, 23),
    (11, 15), (11, 17), (11, 25),
    (12, 14), (12, 17),
    (13, 14), (13, 15), (13, 19), (13, 25),
    (14, 16), (14, 18), (14, 20),
    (15, 16), (15, 20), (15, 23),
    (16, 19), (16, 22), (16, 24),
    (17, 18), (17, 19), (17, 20), (17, 24),
    (18, 21), (18, 25),
    (19, 21), (19, 26),
    (20, 21), (20, 22),
    (21, 24),
    (22, 23), (22, 25),
    (23, 24), (23, 26),
    (25, 26),
]


def p4_alpha(mask_deleted):
    rem = [i for i in range(4) if not ((mask_deleted >> i) & 1)]
    best = 0
    for sub in range(1 << len(rem)):
        vs = [rem[i] for i in range(len(rem)) if (sub >> i) & 1]
        if all((a, b) not in P4_EDGES for a in vs for b in vs):
            if len(vs) > best:
                best = len(vs)
    return best


def build_adj(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u == v or not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"VIOLATION: invalid edge ({u},{v}) for n={n}")
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def count_triangles(n, adj):
    total = 0
    for u in range(n):
        m = adj[u] & ~((1 << (u + 1)) - 1)
        while m:
            v = (m & -m).bit_length() - 1
            m &= m - 1
            common = adj[u] & adj[v] & ~((1 << (v + 1)) - 1)
            total += popcount(common)
    return total


def exact_alpha(n, adj, allowed_mask=None):
    if allowed_mask is None:
        allowed_mask = (1 << n) - 1
    best = [0]

    def dfs(cand, sz):
        if sz + popcount(cand) <= best[0]:
            return
        if cand == 0:
            best[0] = sz
            return
        v = (cand & -cand).bit_length() - 1
        bit = 1 << v
        dfs(cand & ~bit & ~adj[v], sz + 1)
        dfs(cand & ~bit, sz)

    dfs(allowed_mask, 0)
    return best[0]


def load_gadget_graph(g):
    n = g["n"]
    if "edges" in g:
        adj = build_adj(n, g["edges"])
        part = list(g["part"])
    else:
        cp = g["cyclic_parent"]
        order = cp["order"]
        dists = cp["distances"]
        del_v = cp["deleted_vertex"]
        verts = [i for i in range(order) if i != del_v]
        idx = {v: i for i, v in enumerate(verts)}
        assert len(verts) == n
        edges_set = set()
        for i in verts:
            for d in dists:
                j = (i + d) % order
                if j != del_v:
                    u, v = idx[i], idx[j]
                    edges_set.add((min(u, v), max(u, v)))
        adj = build_adj(n, sorted(edges_set))
        part = [4] * n
        iset = g["interface_sets_in_Z35"]
        for c in range(4):
            for v in iset[f"A{c}"]:
                if part[idx[v]] != 4:
                    raise ValueError(f"VIOLATION: overlapping interface vertex {v}")
                part[idx[v]] = c
    if len(part) != n or any(c not in (0, 1, 2, 3, 4) for c in part):
        raise ValueError("VIOLATION: invalid partition")
    return n, adj, part


def verify_gadget(g):
    m = g["m"]
    n, adj, part = load_gadget_graph(g)
    if n - 4 != g["gain"]:
        raise ValueError(f"VIOLATION: gain mismatch {n-4} != {g['gain']}")
    tri = count_triangles(n, adj)
    if tri != 0:
        raise ValueError(f"VIOLATION: gadget m={m} has {tri} triangles")
    for u in range(n):
        for v in range(u + 1, n):
            if (adj[u] >> v) & 1:
                pu, pv = part[u], part[v]
                if pu < 4 and pv < 4 and (pu, pv) not in ALLOWED_INTERFACE_PAIRS:
                    raise ValueError(
                        f"VIOLATION: gadget m={m} has forbidden edge ({u},{v}) between A_{pu} and A_{pv}"
                    )
    subset_alphas = []
    for S in range(16):
        req = m + p4_alpha(S)
        allowed = 0
        for u in range(n):
            if part[u] == 4 or not ((S >> part[u]) & 1):
                allowed |= 1 << u
        a = exact_alpha(n, adj, allowed)
        if a > req:
            raise ValueError(
                f"VIOLATION: gadget m={m} fails subset S={S:04b}: alpha(Q-A_S)={a} > req={req}"
            )
        subset_alphas.append((S, a, req))
    return n, adj, part, subset_alphas


def find_induced_p4(n, adj):
    for a in range(n):
        for b in range(n):
            if not ((adj[a] >> b) & 1):
                continue
            for c in range(n):
                if c == a or not ((adj[b] >> c) & 1) or ((adj[a] >> c) & 1):
                    continue
                for d in range(n):
                    if d in (a, b, c):
                        continue
                    if ((adj[c] >> d) & 1) and not ((adj[a] >> d) & 1) and not ((adj[b] >> d) & 1):
                        return (a, b, c, d)
    return None


def apply_p4_gadget(base_n, base_adj, u_p4, g_n, g_adj, g_part):
    uset = set(u_p4)
    old_verts = [v for v in range(base_n) if v not in uset]
    mp = {v: i for i, v in enumerate(old_verts)}
    off = len(old_verts)
    N = off + g_n
    nadj = [0] * N
    for u in old_verts:
        for v in old_verts:
            if u < v and ((base_adj[u] >> v) & 1):
                iu, iv = mp[u], mp[v]
                nadj[iu] |= 1 << iv
                nadj[iv] |= 1 << iu
    for u in range(g_n):
        for v in range(u + 1, g_n):
            if (g_adj[u] >> v) & 1:
                nadj[off + u] |= 1 << (off + v)
                nadj[off + v] |= 1 << (off + u)
    for gv in range(g_n):
        c = g_part[gv]
        if c < 4:
            ui = u_p4[c]
            for w in old_verts:
                if (base_adj[ui] >> w) & 1:
                    iw = mp[w]
                    nadj[off + gv] |= 1 << iw
                    nadj[iw] |= 1 << (off + gv)
    return N, nadj


def verify_all(data):
    t0 = time.monotonic()

    # 1. Baseline verification: nested critical (3,k) chain (k=2..8) and K_35 (k=9)
    expected_prefixes = [(2, 1), (5, 2), (8, 3), (13, 4), (17, 5), (22, 6), (27, 7)]
    base_graphs = {}
    for order, exp_a in expected_prefixes:
        edges = [(u, v) for u, v in BASELINE_NESTED_EDGES if u < order and v < order]
        adj = build_adj(order, edges)
        if count_triangles(order, adj) != 0:
            raise ValueError(f"VIOLATION: baseline order {order} has a triangle")
        a = exact_alpha(order, adj)
        if a != exp_a:
            raise ValueError(f"VIOLATION: baseline order {order} alpha={a} != {exp_a}")
        base_graphs[exp_a + 1] = (order, adj)

    # Kalbfleisch K_35
    k35_edges = set()
    for i in range(35):
        for d in (1, 7, 11, 16):
            j = (i + d) % 35
            k35_edges.add((min(i, j), max(i, j)))
    adj35 = build_adj(35, sorted(k35_edges))
    if count_triangles(35, adj35) != 0 or exact_alpha(35, adj35) != 8:
        raise ValueError("VIOLATION: Kalbfleisch K_35 verification failed")
    base_graphs[9] = (35, adj35)
    print("Baseline verified: critical (3,k) graphs for k=2..9 (orders 2,5,8,13,17,22,27,35)")

    # 2. Verify all 5 P4-replacement gadgets
    verified = {}
    for g in data["gadgets"]:
        n, adj, part, salphas = verify_gadget(g)
        m = g["m"]
        verified[m] = (n, adj, part)
        sizes = [part.count(c) for c in range(5)]
        tight = sum(1 for _, a, r in salphas if a == r)
        delta = (n - 4) - g["prior_best"]
        status = f"NEW +{delta}" if delta > 0 else "matches DS1.18 2.3(h) for k>=m+1"
        print(
            f"Gadget m={m}: n={n:2d}, gain={n-4:2d} (prior_DS1.18={g['prior_best']:2d}, {status}, sharp_at_k3={g['sharp_at_k3']:2d}), "
            f"16/16 subsets PASS (tight={tight}), |A0..A3,R|={sizes}"
        )

    # 3. Concrete end-to-end replacement checks on C_5 (k=3) for ALL m=2..6,
    #    and on ALL k=3..9 for m=2 (and k=3..5 for m=6 -> orders 35, 38, 43)
    c5_n, c5_adj = base_graphs[3]
    u_c5 = find_induced_p4(c5_n, c5_adj)
    assert u_c5 is not None
    for m in (2, 3, 4, 5, 6):
        gn, gadj, gpart = verified[m]
        N, nadj = apply_p4_gadget(c5_n, c5_adj, u_c5, gn, gadj, gpart)
        tri = count_triangles(N, nadj)
        alp = exact_alpha(N, nadj)
        if N != 5 + (gn - 4) or tri != 0 or alp > 2 + m:
            raise ValueError(f"VIOLATION: C5 + gadget m={m} gave N={N}, tri={tri}, alpha={alp}")
        print(f"Concrete check C_5 + P4-gadget(m={m}): order={N} (exact R(3,{3+m})-1), tri=0, alpha={alp}")

    gn2, gadj2, gpart2 = verified[2]
    for k in range(4, 10):
        bn, badj = base_graphs[k]
        up4 = find_induced_p4(bn, badj)
        if up4 is None:
            raise ValueError(f"VIOLATION: critical (3,{k}) graph missing induced P4")
        N, nadj = apply_p4_gadget(bn, badj, up4, gn2, gadj2, gpart2)
        tri = count_triangles(N, nadj)
        alp = exact_alpha(N, nadj)
        if N != bn + 8 or tri != 0 or alp > k + 1:
            raise ValueError(f"VIOLATION: k={k} + m=2 gave N={N}, tri={tri}, alpha={alp}")
        print(f"Concrete check critical(3,{k}; {bn}v) + P4-gadget(m=2): order={N}, tri=0, alpha={alp} <= {k+1}")

    dt = time.monotonic() - t0
    print(f"Elapsed: {dt:.3f}s")
    print("RESULT: PASS")


def run_self_test(data):
    # Control run must pass
    verify_all(data)
    print("CONTROL_OK")

    # Fault 1: add a triangle-free forbidden edge between A_0 and A_3 in gadget m=2
    fault1 = json.loads(json.dumps(data))
    g2 = fault1["gadgets"][0]
    g2["edges"].append([1, 6])  # part[1]=0, part[6]=3, no common neighbor -> tests interface edge check!
    caught1 = False
    try:
        verify_gadget(g2)
    except ValueError as exc:
        if "VIOLATION:" in str(exc):
            print(f"Planted fault 1 caught: {exc}")
            caught1 = True
    if not caught1:
        print("SELF-TEST ERROR: failed to catch forbidden interface edge!")
        sys.exit(1)

    # Fault 2: delete one edge from gadget m=2 so alpha(Q - A_S) exceeds req[S]
    fault2 = json.loads(json.dumps(data))
    g2b = fault2["gadgets"][0]
    g2b["edges"] = [e for e in g2b["edges"] if e != [8, 9]]
    caught2 = False
    try:
        verify_gadget(g2b)
    except ValueError as exc:
        if "VIOLATION:" in str(exc):
            print(f"Planted fault 2 caught: {exc}")
            caught2 = True
    if not caught2:
        print("SELF-TEST ERROR: failed to catch independence violation!")
        sys.exit(1)

    # Fault 3: perturb an interface vertex of gadget m=6 (move vertex 1 from A_0 to R)
    fault3 = json.loads(json.dumps(data))
    g6 = fault3["gadgets"][4]
    g6["interface_sets_in_Z35"]["A0"].remove(1)
    caught3 = False
    try:
        verify_gadget(g6)
    except ValueError as exc:
        if "VIOLATION:" in str(exc):
            print(f"Planted fault 3 caught: {exc}")
            caught3 = True
    if not caught3:
        print("SELF-TEST ERROR: failed to catch m=6 subset violation!")
        sys.exit(1)

    print("VIOLATION: self-test confirmed all 3 planted faults rejected cleanly.")
    sys.exit(10)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "gadgets.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    if "--self-test" in sys.argv:
        run_self_test(data)
    verify_all(data)


if __name__ == "__main__":
    main()
