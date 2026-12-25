# Erdős Problem #544: Sharp Multi-Step $P_4$-Replacement Gadgets and Universal Multi-Interface Barriers for $R(3, k+m) - R(3, k)$

**Status:** Partial progress on [Erdős Problem #544](https://www.erdosproblems.com/544) (Erdős–Sós problem on consecutive Ramsey differences $\Delta_k = R(3, k+1) - R(3, k)$). Neither asymptotic question ($\Delta_k \to \infty$ nor $\Delta_k = o(k)$) is settled here.

## Main Results

Let $\Delta_k := R(3, k+1) - R(3, k)$, so $R(3, k+m) - R(3, k) = \sum_{j=0}^{m-1} \Delta_{k+j}$. Prior lower bounds relied on gluing along independent sets or single-vertex replacement (Burr–Erdős–Faudree–Schelp 1989; Xu–Shao–Radziszowski 2004; Gyárfás–Sebő–Trotignon 2012; Zhu–Xu–Radziszowski 2016) and on the general superadditivity inequality recorded in Radziszowski's Dynamic Survey DS1.18 (April 2026), item 2.3(h) (Xu–Xie; Xu–Xie–Radziszowski):
$$R(3, p + q - 1) \ge R(3, p) + R(3, q) + p - 2 \qquad (2 \le p \le q).$$
Setting $p = m + 1$ and $q = k$ (for $k \ge m + 1$) gives $R(3, k+m) - R(3, k) \ge R(3, m+1) + m - 1$. Using the classical values $R(3, 3) = 6$, $R(3, 4) = 9$, $R(3, 5) = 14$, $R(3, 6) = 18$, $R(3, 7) = 23$, item 2.3(h) already gives general-$k$ gains of $7, 11, 17, 22, 28$ for $m = 2, 3, 4, 5, 6$ once $k \ge m + 1$ (stronger for $m = 4, 5, 6$ than the $15, 20, 25$ from Zhu–Xu–Radziszowski 2016 Construction 4).

We prove three unconditional results:

### 1. Sharp Uniform Block Bounds for All $k \ge 3$ — Three New General-$k$ Bounds ($m = 2, 3, 6$) (Theorem 3)

Replacing an induced $P_4$ (guaranteed to exist in every critical $(3, k)$-graph for all $k \ge 3$ by Seinsche's cograph theorem) with five explicit, dual-verified triangle-free $P_4$-replacement gadgets of orders $12, 16, 21, 26, 34$, we prove unconditionally that **for every integer $k \ge 3$**, $R(3, k+m) - R(3, k) \ge 8, 12, 17, 22, 30$ for $m = 2, 3, 4, 5, 6$. Compared against Radziszowski DS1.18 item 2.3(h), the **new general-$k$ bounds** are **$8$ for $m = 2$** (was $7$), **$12$ for $m = 3$** (was $11$), and **$30$ for $m = 6$** (was $28$ for $k \ge 7$); the bounds **$17$ ($m = 4$)** and **$22$ ($m = 5$)** match DS1.18 item 2.3(h) for large $k$ ($k \ge 5$ and $k \ge 6$, respectively) and are **not new for large $k$**, though our $P_4$-replacement recovers them uniformly from $k \ge 3$:

| Step $m$ | Quantity | Prior General-$k$ Best (DS1.18 item 2.3(h)) | **Our Uniform Bound ($\forall k \ge 3$)** | Exact at $k=3$: $R(3, m+3) - R(3, 3)$ | Status vs. Prior Best |
|---:|---|---:|---:|---:|---|
| $2$ | $R(3,k+2) - R(3,k)$ | $7$ ($k \ge 3$; DS1.18 2.3(h) / XSR 2004 / GST 2012 / ZXR 2016) | **$8$** (12-vertex $P_4$-gadget) | **$8$** ($14 - 6$) | **New general-$k$ bound ($+1$, sharp)** |
| $3$ | $R(3,k+3) - R(3,k)$ | $11$ ($k \ge 4$; DS1.18 2.3(h) / GST 2012 / ZXR 2016) | **$12$** (16-vertex $P_4$-gadget) | **$12$** ($18 - 6$) | **New general-$k$ bound ($+1$, sharp)** |
| $4$ | $R(3,k+4) - R(3,k)$ | $17$ ($k \ge 5$; DS1.18 2.3(h); ZXR Constr. 4 gave $15$) | **$17$** (21-vertex $P_4$-gadget) | **$17$** ($23 - 6$) | **Matches DS1.18 2.3(h)** (not new for $k \ge 5$; recovered uniformly from $k \ge 3$) |
| $5$ | $R(3,k+5) - R(3,k)$ | $22$ ($k \ge 6$; DS1.18 2.3(h); ZXR Constr. 4 gave $20$) | **$22$** (26-vertex $P_4$-gadget) | **$22$** ($28 - 6$) | **Matches DS1.18 2.3(h)** (not new for $k \ge 6$; recovered uniformly from $k \ge 3$) |
| $6$ | $R(3,k+6) - R(3,k)$ | $28$ ($k \ge 7$; DS1.18 2.3(h); ZXR Constr. 4 gave $25$) | **$30$** (34-vertex $K_{35}-\{0\}$ $P_4$-gadget) | **$30$** ($36 - 6$) | **New general-$k$ bound ($+2$ over DS1.18 2.3(h), sharp)** |

In particular, every block of 6 consecutive Ramsey differences for $k \ge 3$ satisfies $\frac{1}{6}\sum_{j=0}^{5} \Delta_{k+j} \ge 5$ (compared to $28/6 \approx 4.67$ for $k \ge 7$ from DS1.18 item 2.3(h), and $25/6 \approx 4.17$ from ZXR Construction 4). All five $P_4$-gadget bounds are **exact** at $k = 3$ (the $k=3$ values $R(3,3)=6$ through $R(3,9)=36$ are classical exact Ramsey numbers).

### 2. Universal Multi-Interface Replacement Barrier for $m = 1$ and $m = 2$ (Theorem 1)

Generalizing the one-interface gain-$3$ barrier in the Erdős Problem a Day working report for #544 to **arbitrary $r \ge 1$ interfaces**:

Let $H$ be any triangle-free graph on $r \ge 1$ vertices. A **generic $m$-step $H$-replacement gadget** is a tuple $(Q; A_1, \dots, A_r)$ such that:
1. $Q$ is a triangle-free graph;
2. $A_1, \dots, A_r \subseteq V(Q)$ are pairwise disjoint independent sets with no edges between $A_i$ and $A_j$ whenever $u_i u_j \notin E(H)$;
3. For every subset $S \subseteq V(H)$, $\alpha\!\left(Q - \bigcup_{i \in S} A_i\right) \le m + \alpha(H - S)$.

Whenever a $(3, k)$-graph $F$ contains an induced copy $U \cong H$, deleting $U$, inserting $Q$, and joining each $A_i$ completely to $N_F(u_i) \setminus U$ yields a triangle-free graph $F'$ of order $|V(F)| - r + |V(Q)|$ with $\alpha(F') \le k + m - 1$.

**Theorem 1 (Elementary Proof).**
- **($m = 1$ Barrier):** For every triangle-free graph $H$ of any order $r \ge 1$ and every generic $1$-step $H$-replacement gadget $(Q; A_1, \dots, A_r)$, we have $|V(Q)| - r \le 3$.
- **($m = 2$ Barrier):** For every triangle-free graph $H$ of any order $r \ge 1$ and every generic $2$-step $H$-replacement gadget $(Q; A_1, \dots, A_r)$, we have $|V(Q)| - r \le 8$ (and $|V(Q)| - r \le 7$ whenever $r \le 3$). Equality $8$ is attained by our 12-vertex $P_4$-gadget.

*Proof sketch of Theorem 1.* Induct on $r = |V(H)|$.
- **Reduction:** If any $i \in V(H)$ has $|A_i| \le 1$ (and $r \ge 2$), deleting $i$ from $H$ and $A_i$ from $Q$ preserves all conditions (for each $S' \subseteq V(H) \setminus \{i\}$, apply (3) to $S = S' \cup \{i\}$) and does not decrease the net gain $|V(Q)| - r$. For $r = 1$ ($H = K_1$), adding a single test vertex $v^*$ adjacent precisely to $A_1$ forms a triangle-free graph $Q^*$ with $\alpha(Q^*) \le m + 1$, giving $|V(Q)| + 1 \le R(3, m+2) - 1$, hence $|V(Q)| - 1 \le R(3, m+2) - 3$ ($3$ for $m=1$, $6$ for $m=2$).
- **Irreducible case ($|A_i| \ge 2$ for all $i$):** Take a maximum independent set $J \subseteq V(H)$ ($|J| = \alpha(H)$). By (2), $A_J := \bigcup_{i \in J} A_i$ is an independent set in $Q$, so
  $$2\alpha(H) \le |A_J| \le \alpha(Q) \le m + \alpha(H) \implies \alpha(H) \le m.$$
  - For $m = 1$: $\alpha(H) \le 1$ and $H$ is triangle-free with $r \ge 2$, forcing $H = K_2$ ($r = 2$) and $\alpha(Q) \le 2$, so $|V(Q)| \le R(3, 3) - 1 = 5 = r + 3$.
  - For $m = 2$: $\alpha(H) \le 2$ and $H$ is triangle-free, so $r \le R(3, 3) - 1 = 5$. Checking the remaining 8 isomorphism classes with $r \ge 2$:
    - $K_2$ ($r=2, \alpha=1$): $|V(Q)| \le R(3,4)-1 = 8 \implies |Q|-2 \le 6$.
    - $2K_1$ ($r=2, \alpha=2$): $|A_0|+|A_1| \le 4$ and $|Q-A_0-A_1| \le R(3,3)-1 = 5 \implies |Q|-2 \le 7$.
    - $P_3$ or $K_2+K_1$ ($r=3, \alpha=2$): an independent pair gives some $i$ with $|A_i|=2$ whose deletion leaves $K_2$ ($\alpha=1$), so $|Q-A_i| \le R(3,4)-1 = 8 \implies |Q|-3 \le 7$.
    - $2K_2, P_4, C_4$ ($r=4, \alpha=2$): two disjoint independent pairs force $|A_i| = 2$ for all $i$, and deleting an edge leaves $K_2$ ($\alpha=1$), so $|Q| \le 4 + (R(3,4)-1) = 12 \implies |Q|-4 \le 8$.
    - $C_5$ ($r=5, \alpha=2$): $\alpha(Q) \le 4 \implies |Q| \le R(3,5)-1 = 13 \implies |Q|-5 \le 8$. $\square$

### 3. Why Every Critical $(3, k)$-Graph Contains an Induced $P_4$ ($k \ge 3$)

By Seinsche's theorem (1974), every $P_4$-free graph is a cograph (built from $K_1$ via disjoint union and join). A join $G_1 + G_2$ is triangle-free if and only if both $G_1$ and $G_2$ are edgeless, so every connected component of a $P_4$-free triangle-free graph is a complete bipartite graph $K_{a_i, b_i}$ (including $K_1$). Thus every $P_4$-free triangle-free graph $F$ satisfies
$$\alpha(F) = \sum_i \max(a_i, b_i) \ge \frac{|V(F)|}{2}.$$
For every $k \ge 3$, since $R(3, 3) = 6$ and $\Delta_j \ge 3$, every critical $(3, k)$-graph $F$ has $|V(F)| = R(3, k) - 1 \ge 3k - 4 > 2(k - 1) = 2\alpha(F)$, and therefore **must contain an induced $P_4$**.

Moreover, applying any generic $m$-step $P_4$-gadget to $C_5$ ($k=3$) produces a $(3, m+3; |V(Q)|+1)$-graph, proving the exact sharpness ceiling $|V(Q)| - 4 \le R(3, m+3) - 6$ for every $m \ge 1$. Our five gadgets attain this exact ceiling for every $m \in \{2, 3, 4, 5, 6\}$.

## Verification and Reproducibility

Two completely independent exact verifiers are included:

1. **Python stdlib-only verifier (`verify.py`):**
   - Reproduces the Erdős Problem a Day working-report baseline (nested critical chain for $k=2..8$ and Kalbfleisch $K_{35}$ for $k=9$).
   - Exhaustively checks triangle-freeness, interface edge rules, and exact $\alpha(Q - A_S) \le m + \alpha(P_4 - S)$ across all 16 subsets $S \subseteq \{0,1,2,3\}$ for all five gadgets in `gadgets.json`.
   - Performs concrete end-to-end replacements on $C_5$ ($m=2..6$) and on all critical $(3, k)$-graphs ($k=4..9$, $m=2$).
   - Includes a negative-control `--self-test` verifying that planted faults (forbidden interface edge, deleted edge causing an independence violation, and perturbed $K_{35}-\{0\}$ partition) are rejected with `VIOLATION:` and exit code `10`.

   ```sh
   python3 verify.py
   python3 verify.py --self-test
   ```

2. **Independent C99 verifier (`verify_c.c`):**
   - Uses exact recursive bitmask search with max-degree branching to independently re-verify all 5 gadgets across all 16 subsets.

   ```sh
   gcc -O3 -std=c99 -Wall -Wextra verify_c.c -o verify_c && ./verify_c
   ```

## Acknowledgments & Prior Work

- P. Erdős (1981, 1993), Erdős–Sós conjecture on $R(3, k+1) - R(3, k)$.
- S. A. Burr, P. Erdős, R. J. Faudree, R. H. Schelp (1989), *On the Difference between Consecutive Ramsey Numbers*, Utilitas Math. 35, 115–118.
- S. P. Radziszowski (April 2026), *Small Ramsey Numbers*, Electronic Journal of Combinatorics, Dynamic Survey DS1.18, item 2.3(h) (recording $R(3, p+q-1) \ge R(3, p) + R(3, q) + p - 2$ for $2 \le p \le q$, due to Xu–Xie and Xu–Xie–Radziszowski).
- X. Xu, Z. Shao, S. P. Radziszowski (2004); A. Gyárfás, A. Sebő, N. Trotignon (2012); R. Zhu, X. Xu, S. P. Radziszowski (2016), *A step forwards on the Erdős–Sós problem concerning the Ramsey numbers $R(3,k)$*, Discrete Appl. Math. 214, 216–221 (`arXiv:1507.01133`).
- J. G. Kalbfleisch (1966) and J. Goedgebeur, S. P. Radziszowski (2013), uniqueness of the $(3,9;35)$-graph.
- Erdős Problem a Day working report for [#544](https://erdosproblemaday.com/report/544) (nested critical chain through $k=8$ and one-interface gain-$3$ barrier).
