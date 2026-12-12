# SO(32) Embedding: Flavor × Color → String Group

## The Embedding Chain
SU(5)_f × SU(3)_c → SU(15) → SO(30) → SO(32)

- 15 = (5,3) quark states → fundamental of SU(15)
- adj(SU(15)) = 224 = (24,8) + (24,1) + (1,8) under SU(5)×SU(3)
- adj(SO(30)) = 435 = adj(SU(15)) + Λ²(15) + Λ²(15̄) + 1
- adj(SO(32)) = 496 = 435 + 30 + 30̄ + 1

## Full SU(5)×SU(3) Content of 496

| Rep | Dim | Physical meaning |
|-----|-----|-----------------|
| (24, 1) | 24 | Mesons (sBootstrap ✓) |
| (15, 3̄) | 45 | Diquarks (sBootstrap ✓) |
| (15̄, 3) | 45 | Anti-diquarks (sBootstrap ✓) |
| (1, 8) | 8 | Gluons (sBootstrap ✓) |
| (24, 8) | 192 | Colored mesons |
| (10, 6) + (10̄, 6̄) | 120 | Antisym flavor × sym color |
| (5,3) + (5̄,3̄) | 60 | Quarks with B=±1 |
| 2×(1,1) | 2 | Singlets |
| **Total** | **496** | |

sBootstrap core: 24 + 45 + 45̄ + 8 = 122 states ⊂ 496

## The Bootstrap Self-Reference ("Turtles")
5 quarks × 3 colors = 15 states
→ 15 + 1 = 16 Chan-Paton factors
→ SO(2×16) = SO(32)
→ adj(SO(32)) contains exactly (24,1) + (15,3̄) + (15̄,3) + (1,8)
= mesons + diquarks + anti-diquarks + gluons
= composites of the 5 quarks

The coloured labels suffice for SO(30). The extra singlet has to be justified separately. One possibility uses the [rank-sixteen heterotic lattice condition](exceptional_lift.md).

## A single exceptional factor

The (24,8) and the two 45-dimensional sectors together need 282 dimensions, exceeding 248. This is a restriction on that combination of states. A commuting flavour and colour subgroup does exist, for example through SU(9). [The corrected test](exceptional_lift.md) locates the target in higher representations.

## E₈×E₈ (still investigating)
2×248 = 496 = dim(adj(SO(32)))
The E₈×E₈ heterotic has visible E₈ breaking:
E₈ → E₆ → SO(10) → SU(5) → SM
Three generations from |χ(CY)|/2 = 3

## Type I vs Heterotic
Type I is more natural for sBootstrap:
- Quarks ARE the Chan-Paton factors (direct identification)
- The 16 = 15+1 numerology is clean
- Chirality from D-brane intersections

## Anomaly Properties
24⊕15⊕15̄ of SU(5):
- Anomaly-free: A(24) + A(15) + A(15̄) = 0 + 9 - 9 = 0
- Asymptotically free: b₀ = 31/3 > 0
- Inherited from anomaly-free SO(32)
