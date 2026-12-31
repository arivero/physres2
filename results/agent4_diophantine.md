# Agent 4: Diophantine System — Results

## System A: rs = 2N, r(r+1)/2 = 2N, r² + s² - 1 = 4N

### Algebraic Elimination

From (1) and (2), eliminating N: s = (r+1)/2 (requires r odd).

Substituting into (3): r² - 2r - 3 = 0 → (r-3)(r+1) = 0

**Unique positive solution: (N, r, s) = (3, 3, 2)**

Verification:
- Eq (1): 3 × 2 = 6 = 2 × 3 ✓
- Eq (2): 3 × 4 / 2 = 6 = 2 × 3 ✓
- Eq (3): 9 + 4 - 1 = 12 = 4 × 3 ✓

### Brute-Force Confirmation

All (r, s) with 1 ≤ r, s ≤ 100 tested. Only (3, 3, 2) satisfies all three equations. **Methods agree.**

### Uniqueness Proof

The quadratic (r-3)(r+1) = 0 has r = 3 as its only positive root. Since r uniquely determines s and N, the solution is **unique over all positive integers** (not just N ≤ 1000).

---

## System B: rs = 2N, r(r+1)/2 = 2N (drop equation 3)

Parametric family: r = 4k-1, s = 2k, N = k(4k-1) for k = 1, 2, 3, ...

| N | r | s | n_f = r+s | 2n_f | 2n_f < 33? | r²+s²-1 | 4N | eq3? |
|---|---|---|-----------|------|------------|---------|----|----- |
| 3 | 3 | 2 | 5 | 10 | YES | 12 | 12 | YES |
| 14 | 7 | 4 | 11 | 22 | YES | 64 | 56 | no |
| 33 | 11 | 6 | 17 | 34 | no | 156 | 132 | no |
| 60 | 15 | 8 | 23 | 46 | no | 288 | 240 | no |
| 95 | 19 | 10 | 29 | 58 | no | 460 | 380 | no |
| 138 | 23 | 12 | 35 | 70 | no | 672 | 552 | no |
| 189 | 27 | 14 | 41 | 82 | no | 924 | 756 | no |

Only k = 1 satisfies equation (3). Proof: 4k² - 4k = 0 → k(k-1) = 0 → k = 1.

---

## System C: rs = 2N, r(r+1)/2 = 2N, r² + s² - 1 = 2N

Forces r = 1, s = 1, N = 1/2. **No positive integer solutions exist.**

---

## Bonus: Asymptotic Freedom Bound

Solutions with 2n_f < 33: (N=3, n_f=5) and (N=14, n_f=11).

---

## Self-Check

Algebraic and brute-force methods **agree** on all systems. No discrepancies found.

## Which states are counted?

The [constituent table](../sources/bootstrap_charges.md) uses three
down and two up flavours. In that order the generator is

$$
Q_f=\tfrac1{15}I+\tfrac15\operatorname{diag}(-2,-2,-2,3,3).
$$

The trace is $1/3$. The central term drops out of $q_i-q_j$ on the
traceless mesons and contributes $2/15$ to $q_i+q_j$ on the symmetric
diquarks. Per colour, $rs$ counts mixed pairs at $+1/3$ and
$r(r+1)/2$ counts down pairs at $-2/3$. The remaining $s(s+1)/2$
up pairs have $+4/3$. Subtracting the meson trace leaves $r^2+s^2-1$
neutral labels. The charged mesons give another $rs$ per sign at unit
charge. Conjugate diquarks carry the other signs.

The [comparison in issue 27](https://github.com/arivero/physres2/issues/27)
uses $(-1/3,-1/3,-1/3,1,0)$ for the unification fundamental. The same
sum rule then adds three labels per sign at $|Q|=2/3$ and gives a pair
of charge magnitude two. Only the flavour assignment counts the endpoints
in System A. An early trial with 16 neutral labels used a third convention
($Y+T_3/3$).
