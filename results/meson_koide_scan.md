# Thirty masses, one rank per unordered triple

**1 January 2027 · [Issue 32](https://github.com/arivero/physres2/issues/32).**
The [original table](https://github.com/arivero/physres2/blob/83912b404eca204372334e467683e69d8f405ea0/results/meson_koide_scan.md)
mixed signed-row ranks with collapsed counts. Use
$K=\sum m_i/(\sum s_i\sqrt{m_i})^2$ and score $|K/(2/3)-1|$.
A simultaneous sign flip preserves $K$. With one sign fixed there
are four choices per unordered triple. Rank only the smallest error
for each of the 4,060 triples, using the unrounded scores.

## Ranking audit

| Inputs | e, μ, τ | c, b, t | −s, c, b | τ, v, Bc | Below 0.1% | Below 0.5% | Below 1% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original March | 1 | 77 | 213 | 2 | 21 | 96 | 178 |
| Only ηb changed to 9398.7 | 1 | 80 | 214 | 4 | 22 | 95 | 177 |
| 2026 mass comparison | 1 | 76 | 203 | 4 | 21 | 94 | 178 |

The [reproducer](../calculations/koide_30.py) records all thirty
original numerical inputs in MeV. They reproduce the first twenty
March rows below and the historical indices **113 and 324** when
one skips only the all-negative sign pattern, sorts all 28,420
remaining signed rows by error, quotient and label and looks up the
two particular signed labels. Those positions are not ranks out of
4,060. Retaining the best sign per triple gives 77 and 213.
The provisional rank 75 does not reproduce this input list.

The original list assigned 9460.40 MeV to ηb and 9460.30 to Υ.
The second row changes only the former. The third uses the
[2026 summary](https://github.com/arivero/pdghist/blob/74a18eb4108a5e7d4f0450538e1e0e105266d8b3/data/2026/summary.yaml)
and [meson table](https://github.com/arivero/pdghist/blob/74a18eb4108a5e7d4f0450538e1e0e105266d8b3/data/2026/masses.yaml),
retaining the March comparison scales $f_\pi=92$ MeV and
$v=246220$ MeV. Quark reference scales remain mixed. These ranks
describe the declared pool only. A meson can share constituents
with other entries and signed quotients can exceed one. The old
uniform-score argument for a 12% chance probability is withdrawn.

## March top twenty

The signs correspond to the convention with the first root positive.
The last column is a percentage.

| Rank | Triple | K | Error (%) |
|---:|---|---:|---:|
| 1 | +e,+mu,+tau | 0.66665909 | 0.0011 |
| 2 | +tau,+vEW,+Bc | 0.66669171 | 0.0038 |
| 3 | +d,-W,-Bc | 0.66656233 | 0.0157 |
| 4 | +fpi,-D,-etab | 0.66647256 | 0.0291 |
| 5 | +fpi,-D,-Ups | 0.66647196 | 0.0292 |
| 6 | +b,+Z,+pi | 0.66687249 | 0.0309 |
| 7 | +b,+vEW,+Jpsi | 0.66695229 | 0.0428 |
| 8 | +H,+etap,+Jpsi | 0.66636684 | 0.0450 |
| 9 | +u,-eta,-Bc | 0.66704219 | 0.0563 |
| 10 | +e,-s,-phi | 0.66626933 | 0.0596 |
| 11 | +s,+fpi,+Bc | 0.66625000 | 0.0625 |
| 12 | +H,+etac,+phi | 0.66623920 | 0.0641 |
| 13 | +d,+W,+B | 0.66713576 | 0.0704 |
| 14 | +u,-H,-Ups | 0.66613120 | 0.0803 |
| 15 | +u,-H,-etab | 0.66613017 | 0.0805 |
| 16 | +mu,+t,+Ups | 0.66609196 | 0.0862 |
| 17 | +mu,+t,+etab | 0.66609102 | 0.0863 |
| 18 | +e,-K,-Bc | 0.66728152 | 0.0922 |
| 19 | +s,-D,-Ups | 0.66729463 | 0.0942 |
| 20 | +s,-D,-etab | 0.66729523 | 0.0943 |

## Separate pseudoscalar test

Using [the eleven-entry list](../calculations/meson_koide_scan.py)
and the charged pion gives two signs-and-triple assignments below
0.2% among 660. The errors are 0.103863% for $(-\pi,D_s,B)$ and
0.144797% for $(-\pi,D_s,B_s)$. Replacing only the pion mass by
134.9768 MeV gives just $(-\pi^0,D_s,\eta_c)$ at 0.042444%.
The [nine-, eleven- and fifteen-mass tests](r2c_statistics.md)
use separate trial sets.

Run `python3 -B calculations/koide_30.py` from the repository root.
