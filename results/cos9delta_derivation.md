# Harmonics of a determinant cube on a mass-angle slice

## Key Formula
f(δ) = ∏_k [1 + √2 cos(δ + 2πk/3)] = −1/2 + cos(3δ)/√2

This is EXACT (verified by SymPy).

## Fourier Decomposition of [f(δ)]⁶
det M = z₀⁶ [f(δ)]², so (det M)³ = z₀¹⁸ [f(δ)]⁶

| Harmonic | Coefficient | Relative amplitude |
|----------|------------|-------------------|
| const | 41/64 = 0.641 | — |
| cos 3δ | −51√2/64 = −1.127 | 1.00 |
| cos 6δ | 195/256 = 0.762 | 0.68 |
| cos 9δ | −35√2/128 = −0.387 | 0.34 |
| cos 12δ | 9/64 = 0.141 | 0.12 |
| cos 15δ | −3√2/128 = −0.033 | 0.03 |
| cos 18δ | 1/256 = 0.004 | 0.003 |

## Result: cos(9δ) is NOT dominant
- cos(3δ) is 3× larger than cos(9δ)
- The positive function [f(δ)]⁶ has six zero minima per turn
- For pure Z₉ structure, lower harmonics must cancel

## Implication
The statement "(det M)³ generates a cos(9δ) potential" is misleading.
It generates a potential with ALL harmonics cos(3nδ), n=0,...,6.
Both $\cos9\delta$ and $\cos18\delta$ have period $2\pi/9$.
With $w=e^{3i\delta}$, raise $-1/2+\sqrt2(w+w^{-1})/4$ to
the sixth or twelfth power. The [exact coefficient calculation](../calculations/bloom_equilibrium.py)
gives $a_9/a_3=35/102$ in the first case and $17831/30771$ in the
second. The latter includes harmonics through $36\delta$.
The [full-square trial](bloom_dynamics.md#angular-stability-with-all-determinant-harmonics)
uses both. A nonzero phase potential needs a varying determinant or
a separate order parameter. At zero baryons on the quantum-modified
constraint a pure function of the determinant is constant.

## Phase of a field and angle of a mass triple

The March symmetry argument assumed an anomaly coefficient
$6N_c=18$ at $N_f=N_c=3$ and a field of charge four under the
residual $\mathbb Z_{18}$. Its argument $\alpha$ shifts by $4\pi/9$.
Then $\cos(n\alpha+\varphi)$ is invariant if $2n=9m$ for some integer
$m$. The lowest positive frequency is nine. Applying this selection
rule to $\delta$ needs a map from the field phase to the angle that
parametrizes **three real signed roots**. The expansion above illustrates
the problem.

The [trial potential](../calculations/z9_analysis.py)
$-V_0\cos(9(\delta-\delta_0))$ with $V_0>0$ has minima
$\delta_0+2\pi k/9$. Cyclic permutation shifts $k$ by three.
Setting $\delta_0=2/9$ by hand gives these recorded classes.

| Class | Members $k$ | $\delta \bmod 2\pi/3$ | Mass spectrum $m/M_0$ |
|-------|-------------|----------------------|----------------------|
| **A** | 0, 3, 6 | 0.2222 | {0.00163, 0.3366, 5.662} |
| **B** | 1, 4, 7 | 0.9204 | {0.1623, 2.392, 3.446} |
| **C** | 2, 5, 8 | 1.6185 | {0.0360, 0.8697, 5.094} |

With **no offset**, $9\delta\bmod 2\pi$ for the leptons is near
2.000 radians. The distance in $\delta$ is about 26,000 times the
historical phase error of $8.35\times10^{-6}$ rad. The proximity to
$2/9$ radians has no bearing on the condition $\delta=2\pi k/9$.
The [full-precision fit](numerical_audit.md) gives a relative difference
of 33.3 ppm with the March inputs. Increasing the heavy mass with the
two unequal light masses fixed approaches the $2\pi/3$ direction only
asymptotically. The [rounded comparison](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/z9_numerical_test.md#L25-L36)
reported $9\delta\bmod 2\pi$ of 0.992 and 0.639 rad for $(d,s,b)$
and $(c,b,t)$ respectively.

For $z_k=v_0+r\cos(\delta+2\pi k/3)$ the [historical fit](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/z9_potential.md#L185-L194)
gave the following scales in square-root MeV. The seed angle and
$Q=2/3$ are idealized. For the fitted radius one must instead use
$Q=(1+r^2/(2v_0^2))/3$.

| Triple | $v_0$ | $r$ | $r/v_0$ | $\delta/\pi$ | $\delta \bmod 2\pi/3$ | $Q$ |
|--------|-------|-----|---------|-------------|---------------------|-----|
| $(e, \mu, \tau)$ | 17.72 | 25.05 | 1.4142 | 0.7374 | **0.2222** | 0.66666 |
| seed $(0, s, c)$ | 15.10 | 21.28 | 1.4093 | 0.7500 | 0.2618 | ideal seed only |
| $(-\sqrt{s}, \sqrt{c}, \sqrt{b})$ | 30.21 | 43.25 | 1.4317 | 0.8734 | 0.6494 | 0.6750 |
| $(\sqrt{c}, \sqrt{b}, \sqrt{t})$ | 171.98 | 244.24 | 1.4202 | 0.6885 | 0.0686 | 0.6695 |

## Scale estimates in the single-harmonic model

Use $\Lambda=300$ MeV, $f_\pi=92$ MeV and the reference
$\chi=(180\ {\rm MeV})^4$. The three trial heights are
$\Lambda^4/(16\pi^2)^3$, $\chi(\chi/\Lambda^4)^2$ and
$\Lambda^4/(4\pi)^2$. The [original estimates](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/z9_potential.md#L133-L179)
are dimensional comparisons.

| Method | $V_0\ (\text{MeV}^4)$ | $V_0^{1/4}\ (\text{MeV})$ | $V_0/f_\pi^4$ |
|--------|----------------------|---------------------------|----------------|
| 3-instanton semiclassical | $2.1 \times 10^3$ | 6.7 | $2.9 \times 10^{-5}$ |
| Z_9 harmonic of $\chi_{\text{top}}$ | $1.8 \times 10^7$ | 65 | 0.25 |
| Instanton liquid | $5.1 \times 10^7$ | 85 | 0.72 |
| Tree-level $f_\pi^4$ (reference) | $7.2 \times 10^7$ | 92 | 1.00 |

For comparison $m_{\eta'}^2\simeq2N_f\chi/f_\pi^2$ gives about
863 MeV against the 958 MeV reference. That check does not fix a
ninth harmonic or its phase. See the [angular tests](bloom_dynamics.md)
and [issue 29](https://github.com/arivero/physres2/issues/29) for the
separate question about the radial slope.
