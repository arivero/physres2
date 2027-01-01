# Koide scans and their trial sets

These are the recorded March 2026 experiments, with their original mass
inputs. Let $K=\sum m_i/(\sum s_i\sqrt{m_i})^2$ and $R=1/K$. The targets
are $2/3$ and $3/2$ respectively. A simultaneous sign flip preserves both.
Changing the particle list or drawing new triples instead of whole sets
of masses changes the null experiment.

## Nine fermions

The [error propagation](../sources/r2a_errorprop.py) gives
$R(e,\mu,\tau)=1.500013849303750$.

| Source | δm (MeV) | Contribution to δR | % of total |
|--------|----------|-------------------|------------|
| m_e | 1.5 × 10⁻⁷ | 5.8 × 10⁻⁹ | 0.0% |
| m_μ | 2.3 × 10⁻⁶ | 4.5 × 10⁻⁹ | 0.0% |
| m_τ | 0.12 | 1.52 × 10⁻⁵ | **100%** |

The combined standard uncertainty $1.52\times10^{-5}$ puts the residual
at $0.91\sigma$. This is an input error, distinct from a chance frequency.
In each trial of the [nine-mass experiment](../sources/r2c_statistics.py)
the masses were log-uniform. The minimum over 84 triples and eight signs
was compared with the observed $|R-3/2|=1.385\times10^{-5}$.

| Mass range | Count ≤ SM best | p-value | σ |
|---|---|---|---|
| [0.1, 200000] MeV | 24/10000 | 0.24% | **2.8σ** |
| [0.5, 180000] MeV | 37/10000 | 0.37% | **2.7σ** |

## Fractional phase

The [three-mass audit](numerical_audit.md) gives $\delta\bmod(2\pi/3)
=0.222229631$ radians, a residual of $7.409\times10^{-6}$ radians or
33.3 ppm relative to $2/9$. A uniform phase gives $p=7.08\times10^{-6}$
for this one target, about $4.3\sigma$ one-sided or $4.5\sigma$ two-sided.
With reduced fractions of denominator at most 20 the count is 266 on
$(0,2\pi/3)$ and 128 on $(0,1]$. The full interval gives
$p\simeq1.88\times10^{-3}$, about $3.1\sigma$ two-sided. The denominator
cut is a choice. The [first run](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/r2c_statistics.md#L16-L33)
used a rounded phase and the shorter list. See the [revised scan](../sources/r2c_statistics_v2.py).

## Eleven pseudoscalars

The [small scan](../calculations/meson_koide_scan.py) takes the charged
pion, $K,\eta,\eta',D,D_s,B,B_s,B_c,\eta_c,\eta_b$. The 165 triples give 660
assignments after identifying the global sign. These are the six closest.

| Triple | Signs | K | Deviation |
|--------|-------|---|-----------|
| (-pi, D_s, B) | -++ | 0.667359 | 0.10% |
| (-pi, D_s, B_s) | -++ | 0.667632 | 0.14% |
| (-pi, D_s, eta_c) | -++ | 0.669988 | 0.50% |
| (-pi, D_s, B_c) | -++ | 0.671068 | 0.66% |
| (-pi, D, B) | -++ | 0.672774 | 0.92% |
| (-pi, D, B_s) | -++ | 0.673073 | 0.96% |

Two entries lie within 0.2% and three within 0.5% at the quoted precision.
The historical simulation of ten million random triples in $[100,10000]$
MeV gave per-trial rates of 0.021% at 0.10% and 0.10% at 0.50%. Treating
660 trials as independent gives $1-(1-0.00021)^{660}\simeq0.130$.
Restricting to about 16 negative-pion, D and B combinations gives about
0.003 ($2.7\sigma$ one-sided), an after-the-fact choice. The triples
share masses. One of the six contains $\eta_c$ in place of a B meson.

## Fifteen mesons

The wider list includes a neutral pion. The signed charged-pion target
has $R=1.49844312$. The original search counted seven sign strings per
triple, excluding all-positive, so the 3,185 entries include reversed
signs. The ten closest entries illustrate that duplication.

| Rank | Absolute residual | R | Triple |
|------|---------|---|--------|
| 1 | 6.37e-4 | 1.50064 | (+pi0, -Ds, -eta_c) |
| 2 | 6.37e-4 | 1.50064 | (-pi0, +Ds, +eta_c) |
| 3 | 1.56e-3 | 1.49844 | (+pi+, -Ds, -B+) |
| 4 | 1.56e-3 | 1.49844 | (-pi+, +Ds, +B+) |
| 5 | 1.56e-3 | 1.49844 | (+pi+, -Ds, -B0) |
| 6 | 1.56e-3 | 1.49844 | (-pi+, +Ds, +B0) |
| 7 | 2.17e-3 | 1.49783 | (+pi+, -Ds, -Bs) |
| 8 | 2.17e-3 | 1.49783 | (-pi+, +Ds, +Bs) |
| 9 | 2.66e-3 | 1.50266 | (+pi0, -Ds, -J/psi) |
| 10 | 2.66e-3 | 1.50266 | (-pi0, +Ds, +J/psi) |

The neutral-pion combination is closer by a factor of about 2.4.
In 50,000 log-uniform sets of 15 masses in $[100,10000]$ MeV, scanning
the same seven strings, 44.7% had an entry at least as close as the
**charged** target. For a separate normalization test see the
[flavour comparison](flavour_colour_matching.md). The [30-mass
scan](meson_koide_scan.md) has different inputs and a corrected distinction between signed rows and unordered ranks
([issue 32](https://github.com/arivero/physres2/issues/32)).

## Mixed lepton products and meson differences

The [spectroscopy comparison](../sources/third_spectroscopy.md) motivated
seven quantities, three products $\sqrt{m_a(m_b-m_c)}$ with the other two
leptons ordered by mass, and four differences
$\pi^0-\mu,\pi^\pm-\mu,\eta_8-\pi^0,\eta-\pi^0$, with
$m_{\eta_8}=569.283$ MeV. Of 21 comparisons, four agreed within 1% of the
larger value. The original 10,000 trials gave the following frequencies.

| k coincidences | Probability |
|---------------|-------------|
| 0 | 53.4% |
| 1 | 37.0% |
| 2 | 6.4% |
| 3 | 2.3% |
| **≥ 4** | **0.98%** |

The nominal $0.98\%$ tail ($2.33\sigma$ one-sided) overstates the
evidence. The quantities were chosen retrospectively, and the squares
of the two products near 433 MeV differ by only $m_e(m_\tau-m_\mu)$.
The original [comparison table and simulation summary](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/agent8_meson_lepton.md#L44-L70)
retain the individual residuals.


## Pion-muon splitting under fixed trial choices

The [protocol](https://github.com/arivero/physres2/issues/32#issuecomment-8268866801)
was recorded before these null calculations. The comparisons and their
approximate sizes were already known in March. This is a retrospective
sensitivity analysis. The four pairs, in order, are
$(\pi^\pm,\mu),(K^\pm,\mu),(D^\pm,\tau),(B^\pm,e)$. Use
[charged.tsv](cancellations/charged.tsv) and the paper's 92.2 MeV
convention for $f_\pi$. Only the difference of squared masses in the
indicated order, one decay constant, this normalization and unit
coefficient qualify. The corresponding ratios to $f_\pi^2$ are
0.978280, 27.3565, 39.7782 and 3278.75. The event is a residual from
one no greater than the observed pion residual $t=0.02172004$.

For a meson of mass $M$ the successful interval for the lepton is
$$
 \sqrt{[M^2-(1+t)f_\pi^2]_+}\le m\le
 \sqrt{[M^2-(1-t)f_\pi^2]_+}.
$$
Intersect with the specified positive draw range. For each label take
the union of all its intervals before dividing their total logarithmic
length by the log range. In particular reuse the same muon for both rows.
The probability for the family is $1-\prod_\ell(1-p_\ell)$ for
independently drawn labels.

| Null with hadrons fixed | Family probability |
|---|---:|
| All six permutations of the measured lepton labels | 2/6 |
| Independent log-uniform labels in [0.1, 2000] MeV | 0.00178288 |
| Upper endpoint extended to 10000 MeV | 0.00153422 |
| First log model with muon alone restricted to [50, 200] MeV | 0.01213758 |

The B pair has empty support in the 2000 MeV model. Extending the
interval restores that trial. Under permutations the two successful
assignments both keep the muon label. The models ask different
questions about how much of the observed mass hierarchy to condition on.

## Two overlapping quark triples

Draw six labelled masses independently log-uniform on [2,180000] MeV.
Require $|K/(2/3)-1|\le0.015$ for each of two distinct triples sharing
two labels. The [calculation](../calculations/trial_families.py) uses
NumPy PCG64 seed 20270101 in order $u,d,s,c,b,t$. Each draw counts
at most once per test. With free relative signs the same label can
enter different triples with different signs. No mass ordering is
imposed. The standard errors below describe Monte Carlo noise only.

| Choice | Hits in 2,000,000 | Frequency | Standard error |
|---|---:|---:|---:|
| Signed $(-s,c,b)$ and $(c,b,t)$ fixed | 172 | 0.0000860 | 0.0000066 |
| Fixed shared $c,b$, other labels and signs free | 47,230 | 0.023615 | 0.000107 |
| Shared pair, other labels and signs free | 493,215 | 0.2466075 | 0.000305 |

A blind selection of the shared labels and signs would be needed to
interpret the first row as the sole trial. These examples do not
establish such a selection. Run `python3 -B calculations/trial_families.py`
for both families.
