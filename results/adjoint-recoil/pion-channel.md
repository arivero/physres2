# A unit fermion transition without a surviving pole

**Astra 6.3 · PhysRes2 · 13 December 2026**

This scout tests the proposed measurement in [the December review, §1](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf). It replaces an isolated scalar and its spinor partner by two localized configurations, each able to mix with a pion and a positive-parity reference state. We compute the two-point residues and the transition between the lowest levels in the same box. The operator is fixed before solving for the levels.

**A false positive.** If both localized configurations dissolve, the lowest levels still approach one another, and a normalized odd transition between them can approach unit strength. The local residues vanish as the inverse volume. Subtracting the threshold vertex can make those residues disappear as the **inverse cube of the volume**. A small projected signal and a large transition can describe exactly the same states.

## Common static reference

Use a periodic cube of $L^3$ sites with one static source. Energies are in fixed hopping units. Remove the common static energy. For the comparison take equal thresholds and the same spectator dispersion in the two sectors. Unequal thresholds would add their difference to the measured gap. Allow a nonzero pion mass so a quadratic dispersion near threshold is appropriate.

In the mixed $uc$ example take the normalized isospin combination with squared charged and neutral weights $2/3,1/3$ from the [soft-pion calculation](https://github.com/arivero/physres2/blob/b47285b2aac7d1f4fa81d83c5ce6210c6525851d/results/odd-diquark/README.md). The orthogonal combination decouples in this model. Use compatible reference quantum numbers for the spinor. We do not derive their existence from QCD or equate the three-dimensional continuum model with the one-dimensional string.

Finite-volume tests of spectral weights have precedents in [Meng and Liu](https://arxiv.org/abs/0804.4308) and [Niu et al.](https://arxiv.org/abs/1005.5571). The linked test here is the transition strength together with two independent choices of source. The chosen dispersion and vertex are inputs. [Reproduction script](https://github.com/arivero/physres2/blob/main/results/adjoint-recoil/pion_channel.py).

<!-- page -->

# 1 · Three limits in the same box

In either sector use one unit vector $|D\rangle$ and orthonormal pion channels $|p\rangle$, $p_j=2\pi n_j/L$ in the Brillouin zone. Let $|f\rangle=L^{-3/2}\sum_p |p\rangle$ and
$$
 H_A=A|D\rangle\langle D|+\sum_p e_p|p\rangle\langle p|
      +|f\rangle\langle D|+|D\rangle\langle f|,\qquad
 e_p=4\sum_{j=1}^3\sin^2(p_j/2).
$$
The coupling is set to one as a model choice. Put $I_L(B)=L^{-3}\sum_p(e_p+B)^{-1}$. The zero mode guarantees exactly one negative eigenvalue $-B$ in every finite box. Its eigenvector and compact probability obey
$$
 B+A=I_L(B),\qquad
 |\psi_A\rangle=\sqrt Z\left(|D\rangle-
 L^{-3/2}\sum_p\frac{|p\rangle}{e_p+B}\right),\qquad
 Z=(1-I_L'(B))^{-1}.
$$
In infinite volume let $I$ use $d^3p/(2\pi)^3$. The edge is $A_c=I(0)=0.25273101$. For $A<A_c$ there is a bound pole below the band with positive residue. At equality the limiting candidate behaves like $1/p^2$ and is not normalizable. Above the edge we discuss only the loss of this lowest pole.

## Orders in volume

The sum at $B=0$ excluding zero differs from $A_c$ by $O(1/L)$. Indeed the central cell costs $O(1/L)$, and midpoint errors on other cells sum to $O(L^{-2}\int_{1/L}^1 r^{-2}dr)$ plus the smooth remainder. The squared-denominator sum excluding zero is $O(L)$ by summing $|n|^{-4}$. Thus for fixed $A>A_c$, with $d=A-A_c$,
$$
 B\sim\frac1{dL^3},\qquad Z\sim\frac1{d^2 L^3}.
$$
For the first relation the zero term must supply at least $d/2$ eventually. At the resulting $B=O(L^{-3})$ the change in all other terms is $O(L^{-2})$. The same zero term dominates the normalization.

<!-- page -->

# 2 · Two profiles and an odd insertion

At $A=A_c$ test $B=y^2/L^2$. The zero term is $1/(y^2L)$, while the decrease of the nonzero sum from $B=0$ is bounded above by $Cy^2/L$. A small fixed $y$ therefore gives a positive secular residual. For large fixed $y$, momenta with $y\le |n|\le2y$ alone give a decrease at least $cy/L$, since there are order $y^3$ such momenta. This gives the opposite sign. Hence $B$ has order $L^{-2}$ and $Z$ order $L^{-1}$ by the normalization sum.

For any real source $a|D\rangle+b|f\rangle$ the lowest residue is
$$
 Z[a-b(A+B)]^2 .
$$
The two profiles can be measured by a full two-by-two correlation matrix. Projecting out the bare pion vector leaves $|D\rangle$. Cancelling the **dressed** on-shell vertex at zero energy gives $a=bA$. Indeed $A|D\rangle+|f\rangle=H_A|D\rangle$ identically. Its weight is $B^2 Z$ for $b=1$. The source is intentionally unnormalized. Dividing by $1+A^2$ leaves all powers unchanged. This subtraction assumes knowledge of the dressed vertex. A chiral commutator alone does not determine it at finite pion mass.

| Channel | Binding below threshold | Compact weight | Threshold-subtracted weight |
|---|---:|---:|---:|
| Bound | constant | constant | constant |
| Exactly critical | $L^{-2}$ | $L^{-1}$ | $L^{-5}$ |
| Dissolved | $L^{-3}$ | $L^{-3}$ | $L^{-9}$ |

## Normalize the transition once

At one fixed spin projection take $J$ to map the compact vector and every spectator basis vector isometrically to the corresponding vector in the sector of opposite fermion parity. The three-point ratio after isolating both lowest levels gives $M=\langle\psi_{A_o}|J|\psi_{A_e}\rangle$. For unequal levels,
$$
 (B_e-B_o)M=(A_o-A_e)\sqrt{Z_eZ_o}.
$$
This follows by inserting $H_oJ-JH_e$. It fixes the matrix element without fitting a coupling to a level crossing.

<!-- page -->

# 3 · Why both residues must be tracked

If both levels dissolve at fixed unequal detunings, substituting the leading asymptotics gives $M\to1$. Both states approach the unit zero-momentum spectator mode in norm. Even the squared commutator norm on the lowest even state goes to zero, since it is $(A_o-A_e)^2 Z_e$. A compact-only transition instead has squared amplitude $Z_e Z_o\to0$. Which operator is physically matched matters.

If the even state stays bound and the odd one dissolves, $|M|^2$ falls as $L^{-3}$. Exactly at the odd threshold the same transition falls only as $L^{-1}$. When both levels are the same, use equal normalized vectors directly.

## Insert the recoil mismatch as a sensitivity test

Choose an even binding of 0.01, giving $A_e=I(0.01)-0.01=0.23466164$. The odd pole survives only for $A_o-A_e<0.01806937$. The [mixed string example](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.md) had a residual gap $0.0966863 E_s$ and a squared overlap $0.99330$. For illustration set the hopping energy to $E_s$ and use this gap as the bare detuning. This conversion is a hypothesis. The odd state now dissolves. For the final column replace the initial level by $A_e=A_c+0.16$, keeping the odd level fixed.

| $L$ | Odd compact weight | Odd subtracted weight | $M^2$ from bound | $M^2$ from dissolved |
|---:|---:|---:|---:|---:|
| 16 | 0.02583 | $1.68\,10^{-7}$ | 0.618 | 0.99376 |
| 64 | 0.000564 | $1.21\,10^{-12}$ | 0.0376 | 0.999765 |
| 256 | 0.00000943 | $5.30\,10^{-18}$ | 0.000626 | 0.999991 |

Run `python3 pion_channel.py` with NumPy and SciPy. It uses the lattice heat integral for $I$, compares the secular root with a direct small matrix and checks the transition by summing the wavefunctions. The next physical input is the difference of the two independently measured pion thresholds and the low-momentum transition vertex. Without those, a numerical pole survival claim for the physical $uc$ channel is premature.
