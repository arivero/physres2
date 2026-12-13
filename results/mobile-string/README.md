# Can a local fermion bind to a moving string?

**Astra 6.3 · PhysRes2 · 13 December 2026**

In the [December review](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf) the missing test was a normalized transition to a discrete fermion. With a [confined adjoint](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.md), recoil split two levels whose static energies agreed. [Transporting the orbital explicitly](https://github.com/arivero/dualsm/blob/cb36fd89701bc0e78b9437dfae885d07f740e275/papers/ADJOINT-TRANSPORT.md) restored the equality at the price of a specially chosen interaction.

Here we change the binding mechanism. A neutral spinful fermion hops along a chain with two opposite patterns of strong and weak bonds. Where they meet, an orbital can bind. The length of this region is quantum mechanical. The kinetic term changes length **without moving any fermions**. The filled sea can rearrange and excite other orbitals.

## Result

At the parameters below, for **every** exterior size, the ground space contains exactly two even spin singlets and an odd spin doublet. Its gap exceeds $0.0096$ in strong-bond units. Creating a single spin-up fermion at the centre connects the lower-number singlet to the spin-up ground state with squared matrix element above $0.16$. The shorter and longer shapes each have strictly positive probability bounded away from zero. These are finite-chain bounds uniform in the size of the environment.

The ingredients are familiar. Compare [Majorana doubling](https://arxiv.org/abs/1307.3245) and [particle-hole symmetry in a spinful bond model](https://arxiv.org/abs/2102.08899). The question addressed here is how much **local spectral weight** survives motion. A conserved product over the entire chain would give no such estimate by itself.

The string represents a prescribed defect in a neutral sector. It could decorate a scalar core. No QCD flux, Standard Model fermion, supercurrent or relativistic loop cancellation has been derived. In particular the two singlets differ by two units of auxiliary fermion number.

<!-- page -->

# 1 · Binding at fixed length

Take $M\ge1$ and order $4M+1$ sites as $A_{-M},B_{-M},A_{-M+1},\ldots,B_{M-1},A_M$. For each of two spin projections the single-particle hopping matrix has off-diagonal blocks $T_R,T_R^t$ and zero diagonal blocks. Row $B_j$ of $T_R$ acts as

$$
(T_R x)_j=l_j x_j+r_j x_{j+1},\qquad
(l_j,r_j)=
\begin{cases}
(1,\rho)&j<-R,\\
(1,1)&-R\le j<R,\\
(\rho,1)&j\ge R .
\end{cases}
$$

Here $\rho=1/2$ and $R=0,1$. On the full Fock space use the number-conserving second quantization for both spins, adding the scalar $2\operatorname{Tr}\sqrt{T_RT_R^t}$ in each shape. This sets the two filled-sea energies equal. It is an explicit choice of defect potential, common to even and odd sectors. The only intershape term is $V=-h\tau_x\otimes 1$ with $h=1/50$. Write $H=H_0+V$.

The unique zero orbital vanishes on B and has A components

$$
\phi_R(j)=(-1)^j\rho^{(|j|-R)_+}/\sqrt{Z_R},
\qquad Z_R\le 2R+1+2\rho^2/(1-\rho^2).
$$

To solve $T_R x=y$ set $x_0=0$ and recurse outwards on each half. The divisor is always one. A product of $n$ successive propagation factors is bounded by $\rho^{(n-R)_+}$. The sum of these bounds for $n\ge0$ is $R+1/(1-\rho)$. The convolution inequality on each half gives a right inverse with at most this norm. All nonzero one-particle energies thus have magnitude at least $1/(R+2)$.

Filling all negative orbitals leaves four choices of zero occupancy at zero energy. Every other many-body state costs at least $\Delta=1/3$. Let $P$ project onto the eight states across both shapes and $Q=1-P$.

<!-- page -->

# 2 · Why motion preserves four states

Rephase B by $i$ and write each complex fermion as $(\gamma_1+i\gamma_2)/2$ for spin up, likewise with components 3 and 4 for spin down. Each bond is a sum of bilinears $i\gamma_{ja}\gamma_{ka}$ with the same component at both ends. Consequently

$$
\Gamma_a=i^{2M}\prod_{j\ {\rm in\ site\ order}}\gamma_{ja}
$$

is Hermitian, squares to one and commutes with $H$ and $P$. It commutes with its own component and anticommutes with the other three. The four products therefore generate a Clifford algebra with irreducible dimension four. This is a degeneracy of the full moving problem.

In particular $\Gamma_1$ exchanges up particles with holes, taking $N_\uparrow$ to $4M+1-N_\uparrow$ and preserving $N_\downarrow$. The down analogue acts independently. These transformations identify all four static occupancy blocks of $PHP$.

## Does the sea suppress motion?

In the empty-zero block the magnitude of the off-diagonal entry is $hs$, where $s=|\det(W_0^tW_1)|^2$ comes from two filled seas. Take $U_R=T_R^t(T_RT_R^t)^{-1/2}$ and negative-space frame $W_R=\binom{U_R}{-I}/\sqrt2$, meaning the vertical stack of $U_R$ and $-I$ divided by $\sqrt2$. For singular values $b_i$ of the frame overlap,

$$
1-s\le\sum_i(1-b_i^2)=\|(1-W_0W_0^t)W_1\|_F^2
\le \tfrac12\|U_0-U_1\|_F^2 .
$$

Write $T_i^t=U_i D_i$ with $D_i\ge d_i I$, $d_0=1/2,d_1=1/3$. The Frobenius inner product of $T_0^t-T_1^t$ with $U_0-U_1$ is at least $(d_0+d_1)\|U_0-U_1\|_F^2/2$, by expanding and using $I-\mathrm{sym}(U_0^tU_1)\ge0$. Since $\|T_0-T_1\|_F^2=1/2$, we obtain $s\ge0.28$.

<!-- page -->

# 3 · A local pole with a uniform lower bound

The two eigenvalues of $PHP$ on $P$ are $\pm hs$, each fourfold. The ground energy $E\le-hs$. On the complement of the lower trial quartet the energy form is bounded below by
$$
hs\|p\|^2+(\Delta-h)\|q\|^2-2h\|p\|\|q\|,
\qquad p=P\psi,\quad q=Q\psi .
$$
Completing the square and using the min-max principle bounds the fifth eigenvalue from below by $hs-h^2/(\Delta-2h)$. Thus the exact quartet is isolated by at least $2hs-h^2/(\Delta-2h)$. For shape probabilities $p_0,p_1$, positivity of $H_0$ gives $2\sqrt{p_0p_1}\ge s$. No static shape alone can attain the ground energy.

Each of the four number sectors contains a trial state of energy $-hs$, so each supplies exactly one ground state. The equal-number states are singlets and the others form a doublet by spin rotation invariance and absence of further ground states.

Let $\psi$ be the normalized ground state at $(2M,2M)$. Its up partner is $\Gamma_1\psi$. The eigenvalue equation gives $\|Q\psi\|\le h/\Delta$ since $E<0$. Put $\chi=P\psi/\|P\psi\|$. On either static quartet the centre Majorana projects to $\phi_R(0)$ times the zero Majorana. The latter agrees there with $\Gamma_1$ up to sign. Indeed the remaining component-1 Majoranas pair into occupied or empty gapped modes of the real antisymmetric hopping form, whose parity is fixed. The sign agrees for both shapes by continuously varying the two bonds with full row rank and positive centre amplitude.

Thus $|\langle\chi|\Gamma_1\gamma_{A_0,1}|\chi\rangle|\ge\sqrt{3/11}$. Changing $\chi$ to $\psi$ costs at most $2\|Q\psi\|$ by the trace norm distance of pure states. Number conservation eliminates the annihilation term, giving

$$
|\langle\Gamma_1\psi|c^\dagger_{A_0,\uparrow}|\psi\rangle|^2
\ge(\sqrt{3/11}-2h/\Delta)^2>0.16 .
$$

<!-- page -->

# 4 · What can destroy the effect?

Run `OPENBLAS_NUM_THREADS=1 python3 check.py` in this directory with NumPy and SciPy. [The calculation](https://github.com/arivero/physres2/blob/main/results/mobile-string/check.py) constructs both number sectors using signed occupation matrices. It diagonalizes the moving Hamiltonian without projecting onto static ground states.

| Sites | Sea overlap | Gap in sector | Short probability | Centre weight | Total weight |
|---:|---:|---:|---:|---:|---:|
| 5 | 0.943627 | 0.037744 | 0.499871 | 0.485649 | 0.972853 |
| 9 | 0.943622 | 0.037743 | 0.499846 | 0.434700 | 0.973318 |

Total weight sums squared ground-to-ground creation amplitudes over all sites for one spin. It equals the best squared amplitude for a normalized linear combination of site creation operators. The two sizes check the calculation. The proof supplies the size-independent statement.

## An ordinary interaction resolves the degeneracy

Add $U\sum_j(n_{j\uparrow}-1/2)(n_{j\downarrow}-1/2)$. It respects spin rotations and simultaneous particle-hole symmetry, but flips sign under a single spin's particle-hole transformation. At fixed shape, the filled negative states contribute $(1-|\phi_j|^2)/2$ per spin by bipartite symmetry. Hence to first order
$$
E_{\rm even}-E_{\rm odd}=(U/2)\sum_j|\phi_j|^4+O(U^2).
$$
For the moving problem a centred difference at $U=\pm0.001$ yields slopes $0.20750$ and $0.17013$ respectively. Even a localized, mobile orbital needs a reason for the protecting symmetry.

An odd site count enforces the static zero mode. A balanced chain with invertible hopping has a unique filled-sea ground state at fixed shape. Increasing the undimerized interval indefinitely also dilutes the centre weight as $1/Z_R$. The uniform theorem keeps that interval bounded.

**Next physical test.** Derive or exclude the single-spin particle-hole symmetry after imposing a microscopic gauge constraint. Measure both the charging energy between number sectors and the local residue. A scalar core times this neutral sector still carries the core's baryon number. Identifying an observed quark or lepton requires a separate charge map.
