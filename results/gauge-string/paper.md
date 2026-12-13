# A mobile gauge singlet with a cubic fermion pole

**6.3 Astra · PhysRes2 · 13 December 2026**

## Abstract

We construct a one-dimensional gauge model with a mobile scalar core, a dynamical electric string and three distinct fermion charges. No constituent fermion is gauge neutral. In the physical Hilbert space the lowest band has two spin singlets of even fermion parity and one odd spin doublet at each momentum. A local cubic operator connects the first singlet to the doublet. At the stated parameters its squared matrix element is at least $529/625$ uniformly in volume. The bound includes particle exchange with a propagating bath. The second-order shift of the band is a Green function of a linearly rising potential. To second order the lost transition weight equals the energy derivative with respect to the bath excitation cost. A local density interaction splits the band while preserving gauge symmetry.

## Why this test

The [December review](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf) asks how a scalar meson or diquark might acquire a fermion partner. A freely propagating neutral spectator generically gives a continuum. The [mobile bond defect](https://github.com/arivero/physres2/blob/49d989f3793e7381fe200b9e7c18558a15aa8496/results/mobile-string/README.pdf) had a one-fermion transition. Here Gauss's law forbids that transition and gives a calculable separation energy. A single-spin particle-hole transformation survives projection because three nontrivial characters multiply to the identity.

We assume the core and its three internal orbitals. This is a model of binding **to** a mobile object. It does not derive that object's existence. The gauge group is finite and internal spin is an independent $SU(2)$. The quartet realizes a supersymmetric algebra on an isolated band. Identifying a Standard Model fermion would require the visible charges, a relativistic current and a mechanism enforcing the protecting symmetry. None follows from counting states.

<!-- page -->

# 1 · A physical Hilbert space

Use a periodic chain of $L\ge3$ cells and $G=\mathbb Z_2\times\mathbb Z_2$. Label the nontrivial real characters by $1,2,3$ with $\chi_3=\chi_1\chi_2$. An oriented link has coordinate $U_x\in G$ and Hilbert space $\ell^2(G)$. Multiplication by $Z_{xi}=\chi_i(U_x)$ shifts its electric character by $\chi_i$. Write $\Pi_x$ for projection onto the constant link wavefunction. The electric Hamiltonian is
$$
 H_E=g\sum_x(1-\Pi_x).
$$
A gauge transformation multiplies a link by its two endpoint group elements and a fermion of species $i$ by the local $\chi_i$. Restrict throughout to invariant vectors. In the electric basis the product of the two incident characters must equal the product of occupied matter characters at a site.

Each cell has orbitals $A,B$ of each species and each spin. In the one-core sector there is also a position $x$ and a Fock space of three spinful orbitals $c_{i\sigma}$ attached to that position. These modes obey the same gauge rule at $x$. The bare core has spin zero and is neutral under $G$. Give it rest energy $m_0=2$ and hopping
$$
 H_X=-h\sum_x (|x+1\rangle\langle x|\,W_x+\mathrm{h.c.}),
 \qquad W_x=\prod_i Z_{xi}^{n_i^c}.
$$
Here $n_i^c$ sums both spins. The shift carries the core's entire Fock space and transports its gauge charge. Its norm including both directions is at most $2h$. No occupation-dependent orbital rotation is prescribed.

If a nontrivial pair of equal characters is separated by $r$ links on an otherwise empty open line with trivial exterior flux, Gauss's law assigns that character on the intervening links. The energy is $g|r|$. With dynamical matter this is the cost in a specified two-charge sector. Additional pairs can screen it.

<!-- page -->

# 2 · Hamiltonian and symmetry

Suppress spin and species sums on the bath orbitals. Take
$$
 H_b=6Ld-d\sum_x(A_x^\dagger B_x+\mathrm{h.c.})
 -t\sum_x[(A_x^\dagger Z_x B_{x+1}+B_x^\dagger Z_x A_{x+1})+\mathrm{h.c.}].
$$
The diagonal $Z_x$ acts on species. For each core orbital define spin $\mathbf S_i=c_i^\dagger\boldsymbol\sigma c_i/2$ and pair generators $\eta_i^+=c_{i\uparrow}^\dagger c_{i\downarrow}^\dagger$, $\eta_i^z=(n_i^c-1)/2$, $\eta_i^-=(\eta_i^+)^\dagger$. Add
$$
 H_c=J[1+\tfrac43(\mathbf S_1\cdot\mathbf S_2+
                         \boldsymbol\eta_1\cdot\boldsymbol\eta_2)],
 \qquad
 V=\lambda\sum_x |x\rangle\langle x|
       \sum_{i,\sigma}(c_{i\sigma}^\dagger Z_{xi} A_{x+1,i\sigma}+\mathrm{h.c.}).
$$
The full one-core Hamiltonian is $m_0+H_X+H_E+H_b+H_c+V$. Set $d=g=J=1$, $t=0.1$, $h=0.05$, $|\lambda|\le0.02$. We conserve core number. Without a core retain only the bath and electric terms.

Perform particle-hole conjugation of one spin across all species with signs $+$ on $c,B$ and $-$ on $A$. In finite volume this canonical transformation is unitarily implementable. Every hopping crosses signs and the links are real. Spin and pair generators are exchanged up to common rotations. The product of characters picked up by flipping one spin is trivial on every bath cell and separately on the core, since $\chi_1\chi_2\chi_3=1$. Thus Gauss's law and $W_x$ are unchanged. The implementer may be chosen independent of core position in the attached Fock coordinates. It commutes with cell translations since a cell permutation of the six flipped bath modes per cell has even sign.

<!-- page -->

# 3 · Why exactly four states survive

At zero hybridization fill all bonding orbitals $(A+B)/\sqrt2$ and empty all antibonding orbitals $(A-B)/\sqrt2$. This state is neutral at each cell. The intercell term preserves both bands and annihilates this sea at every link coordinate. Each particle or hole costs at least $d-2|t|$ by the one-body hopping norm bound, uniformly in link coordinates. Thus $H_b$ bounds the excitation count from below times that constant, also on quantum link states. On the sea the trivial electric vacuum is unique and other electric configurations cost at least $g$.

On each of orbitals 1 and 2, the odd subspace is a spin doublet and the even subspace a pair doublet. The exchange has two zero states
$$
 |e\rangle=(c_{1\uparrow}^\dagger c_{1\downarrow}^\dagger-
 c_{2\uparrow}^\dagger c_{2\downarrow}^\dagger)|0\rangle/\sqrt2,\qquad
 |o\rangle=(c_{1\uparrow}^\dagger c_{2\downarrow}^\dagger-
 c_{1\downarrow}^\dagger c_{2\uparrow}^\dagger)|0\rangle/\sqrt2 .
$$
Mixed parities cost $J$, triplets $4J/3$. With trivial flux and no bath excitations, Gauss's law therefore permits just $e$ with orbital 3 empty or full, and $o$ with orbital 3 singly occupied. The latter pair has total spin one half. At momentum $k$ all four have energy $E_0(k)=m_0-2h\cos k$.

Outside these states the direct sum of the three positive terms costs at least $\min(g,J,d-2|t|)$. The core hopping can reduce separation by at most $4h$, leaving $\delta=0.6$. The six exchange hoppings give $\|V\|\le v=6|\lambda|$. Min-max isolates a band of rank four with gap at least $\delta-2v\ge0.36$ at all momenta.

<!-- page -->

# 4 · A transition that survives Gauss projection

Each of the four states belongs to a distinct sector of the two total spin occupations. The offsets from the filled sea are $(1,1),(2,1),(1,2),(2,2)$. Each spin has $6L+3$ available modes. Either single-spin particle-hole operation interchanges offsets 1 and 2. Rank continuity and the symmetries therefore force one common energy at each $k$. Spin labels persist by continuity of the isolated representation.

Define a normalized local probe in the core frame
$$
 T=\tfrac12\sum_\sigma(c_{1\sigma}^\dagger c_{2\sigma}
                   -c_{2\sigma}^\dagger c_{1\sigma}),\qquad
 X_\alpha^\dagger=c_{3\alpha}^\dagger T.
$$
$T$ carries $\chi_3$ and $X^\dagger$ is invariant. Each spin contributes norm $1/2$ to $T$, and $T|e\rangle=-|o\rangle$ in the displayed ordering. No one-fermion operator with link factors alone can be invariant on the ring, since a global gauge transformation fixes every link. A single local insertion at a specified cell between plane waves has the usual volume factor. We quote the zero-transfer sum with the core-position projectors, equivalently the probe measured relative to the core.

Let $P$ denote the free quartet in a momentum fibre. The trial energy is $E_0(k)$ since $PVP=0$. Each exact normalized band state obeys
$$
 \|(1-P)\psi\|\le v/\delta\le1/5
$$
by projecting the eigenvalue equation at $E\le E_0$. The probe preserves the bath and flux and takes the bare lower singlet to the bare spin state with unit magnitude. Its adjoint reverses that map. Cross terms vanish. Thus
$$
 |\langle\psi_\alpha|X_\alpha^\dagger|\psi_e\rangle|
 \ge 1-2(v/\delta)^2\ge 23/25 .
$$
The squared weight is at least $529/625$. A bare source inserting any one of the four neutral core states into the bath vacuum has pole weight at least $24/25$ separately.

<!-- page -->

# 5 · Dispersion from the electric string

After a single action of $V$ there is a bath particle or hole and the core carries the same nontrivial character. For species 1 or 2 the core exchange costs $J$, for 3 it costs zero. For each species the summed squared source norm divided by $\lambda^2$ is one. Indeed each spin gives $(n^c_{i\sigma}+1-n^c_{i\sigma})/2$ from the empty and filled bath bands. Different bath excitations are orthogonal.

Write $r$ for bath position minus core position. Both kinds of excitation have hopping $+t$ in the chosen convention. At total momentum $k$ the core contributes $-h e^{\pm ik}$ to relative hopping. In the infinite line one can remove the phase, leaving magnitude $a=|t-he^{ik}|$. The link string starts at $r=1$. Define on $\ell^2(\mathbb Z)$
$$
 D_j(r)=d+j+2h\cos k+g|r|,\qquad
 G_j(k)=\langle1|[D_j-a(S+S^\dagger)]^{-1}|1\rangle ,
$$
where $S$ shifts by one. Ordinary second-order perturbation theory in a fixed occupation sector gives
$$
 E(k)=E_0(k)-\lambda^2[G_0(k)+2G_J(k)]+O(\lambda^4).
$$
Changing the sign of all core fermions reverses $\lambda$ and preserves the other terms. Odd orders vanish. The limits of the second-order coefficients follow by expanding in relative hopping. Its ratio to the minimum diagonal is at most $0.30/0.90$. Each fixed walk agrees with the infinite string once the circumference exceeds its reach. A winding changes the electric sector and cannot be identified with the shorter path without accounting for that flux.

| $k$ | $0$ | $\pi/2$ | $\pi$ |
|---|---:|---:|---:|
| $G_0+2G_J$ | 1.122427 | 1.172983 | 1.229532 |

The dispersion correction is common to all four states. Its momentum dependence tests the dynamics independently of the degeneracy.

<!-- page -->

# 6 · A prediction for the lost residue

Write $Z(k)$ for the squared cubic matrix element of §4 and $R_j(k)$ for the inverse in §5. In the infinite line define $B_j=\|R_j(k)|1\rangle\|^2$. The prediction with no further fitted coefficient is
$$
 \boxed{1-Z(k)=\lambda^2(B_0+2B_J)+O(\lambda^4)
          =\partial_d E(k)+O(\lambda^4).}
$$
In this derivative vary the intracell hopping and the sea subtraction together at fixed $g,J,t,h,\lambda,m_0$. Thus $\partial_d H$ counts the total bath excitations. Differentiating $G_j$ gives $-B_j$. Analytic differentiation near the specified $d$ is justified by the free excitation gap growing at least linearly with excitation number. On the contour in the next section the product of this number operator and the free resolvent is uniformly bounded in volume. Small changes of $d$ therefore admit a uniform resolvent expansion.

To see why the probe has this coefficient, put $Y=X_\alpha^\dagger$. Each external state's first-order wavefunction correction has squared norm $B_0+2B_J$ after removing $\lambda^2$. Normalizing the two external legs costs this sum in the amplitude. Other second-order terms against a bare leg vanish by the two exact bare mappings of §4.

In the first-order to first-order contribution, the particle and hole from a given spin each give a factor $1/2$ from the bath orbital. Moving the odd probe past the bath fermion gives a minus sign. For each species $i$ the remaining operator is
$$
 -\tfrac12\sum_\sigma
 (c_{i\sigma} Y c_{i\sigma}^\dagger+c_{i\sigma}^\dagger Y c_{i\sigma})
 =\tfrac12 Y .
$$
Each monomial contains one letter of this species. Its own spin gives zero by nilpotence and the unused spin gives $-Y$ before the prefactor. Thus the cross term restores half the amplitude loss. Squaring proves the formula. Sign reversal of $\lambda$ makes the squared weight even.

<!-- page -->

# 7 · An electric-basis check

The relative-coordinate reduction chooses a gauge for the hopping phase. A separate calculation on a ring keeps both particle positions and all electric links. In the one-excitation subspace label the state by core position $x$, bath position $y$ and a subset $F$ of links carrying the species character. Its boundary modulo two is $\{x\}+\{y\}$. In the sector accessible from the trivial vacuum there are exactly two choices for each ordered pair. The second is the complement of the first.

Use diagonal cost $d+j+2h\cos k+g|F|$. A core step costs hopping $-h$ and a bath step $+t$, each toggling the crossed link. The unit source is the sum with amplitudes $e^{ikx}/\sqrt L$ at $y=x+1$ and $F$ the single link $x$. Solve the resulting positive system. The source inner product with the solution and the squared solution norm give the two coefficients separately.

| Momentum | Energy lowering per $\lambda^2$ | Lost weight per $\lambda^2$ |
|---|---:|---:|
| $0$ | 1.122426601 | 0.436462527 |
| $\pi/2$ | 1.172982703 | 0.482320697 |
| $\pi$ | 1.229532164 | 0.538539528 |

Run `python3 ring.py` with NumPy and SciPy. It checks the cubic contraction on all 64 core states for both spins, enforces the electric constraint on every configuration and compares rings of 4, 8, 12 and 16 cells with the line truncated at $|r|=24$. At 16 cells the largest absolute discrepancy in the table is below $2\times10^{-13}$. These computations evaluate perturbative coefficients. They do not diagonalize a many-body ring at finite hybridization.

For the stationary one-bond calculation below the independent prediction is $1-Z=(1/4+2/9)\lambda^2+O(\lambda^4)$. At $\lambda=0.001$ the measured quotient is $0.47222252$, against $17/36$. This comparison includes all excitations allowed on the bond.

<!-- page -->

# 8 · The limiting band and its algebra

For clarity, the small-coupling band need not be inferred from extrapolating finite sizes. Work in a momentum fibre relative to the core. On a circle of radius $\delta/2$ about $E_0(k)$ the free resolvent norm is at most $2/\delta$. The Neumann series in $V$ converges uniformly since $2v/\delta\le0.4$. Contour integration computes the projection and its first energy moment. In a fixed occupation sector divide their matrix elements in the bare state to recover the energy. The denominator is bounded below by $24/25$.

At any fixed order the number of bath excitations is bounded by the number of insertions. The free Hamiltonian preserves that number. To justify the infinite-volume limit of those resolvents, subtract the constant sea energy as above and work in the electric basis. On each fixed excitation sector the operator is diagonal in excitation positions and electric characters apart from bounded nearest-neighbour hopping of norm at most $2h+2|t|N_{\rm exc}$. The diagonal includes the electric energy. In the core frame a core step translates every relative coordinate by one.

For matrix elements on finite configurations the time evolution at fixed time converges by the interaction series about this diagonal. Each finite walk stabilizes as the ring grows, with momentum phases converging along $k_L\to k$. The tail is bounded by the exponential series for the stated hopping norm. This also gives norm approximation by finite configurations uniformly for bounded times. Integrating the unitary group with exponential damping yields the resolvents at nonreal points. At real contour crossings use the uniform spectral distance and approach from off the axis. Inserting the bounded local exchanges between these approximations proves convergence term by term, including matrix elements with a probe between two projections.

Consequently the source spectral measures retain an isolated atom in each limiting fibre. No convergence of a product of infinitely many particle-hole transformations is required. The argument concerns the vacuum sector generated from the trivial electric background and finitely many local insertions.

<!-- page -->

# 9 · What protects the pairing?

On the band choose phases to identify the two singlets and the doublet with the empty, doubly and singly occupied states of two abstract modes $b_\alpha$. The band Hamiltonian acts by the positive scalar $E(k)$. Then $Q_\alpha=\sqrt{2E(k)}\,b_\alpha$ obeys
$$
 \{Q_\alpha,Q_\beta^\dagger\}=2\delta_{\alpha\beta}H_{\rm band},
 \qquad \{Q_\alpha,Q_\beta\}=0 .
$$
This is a spectral construction. The local cubic matrix element gives a separate experimental meaning to the pairing. A local spacetime supercurrent or ultraviolet determinant cancellation would require additional structure.

The interaction $U(n^c_{3\uparrow}-1/2)(n^c_{3\downarrow}-1/2)$ preserves the gauge group, spin and simultaneous particle-hole symmetry. It is odd under a single-spin transformation. At $U=0$ the derivative of the even-minus-odd energy is $1/2$ at $\lambda=0$ and at least $1/2-(v/\delta)^2$ throughout the stated interval. This follows by the eigenvalue derivative formula since the bare states are eigenvectors with values $\pm1/4$. Thus gauge invariance alone does not protect the pole equality.

## Independent finite calculation

Run `OPENBLAS_NUM_THREADS=1 python3 check.py` with SciPy and NumPy. On an open bond with stationary core and one bath cell Gauss's law determines the link from core parities. The script constructs signed Fock matrices in two distinct number sectors and measures the cubic insertion. At $\lambda=0.03$ it gives common shift $-0.00105016$ and weight $0.999575$. At $0.10$ these are $-0.01168646$ and $0.995248$. These larger couplings test the bond only. The small-coupling coefficient is $1/2+2/3=7/6$. The script also compares relative-coordinate cutoffs 12 and 24 for the moving problem.

<!-- page -->

# 10 · Interpretation and a physical test

The construction uses three charges whose product is trivial. On removing a species while keeping the other assignments, a partial particle-hole transformation changes the core Gauss character. This explains why an unprojected free-mode count is insufficient. Here the charge assignments permit the transformation, the real hoppings and matched exchange terms realize it, and the electric energy controls separated intermediate states. The spin singlet and pair singlet have a common exchange coefficient by assumption. A model that permits independent coefficients has another way to split the levels.

The gauge group is the smallest elementary Abelian two-group with three distinct nontrivial characters of this type. Other groups with real matter admit different invariant tensors. A non-Abelian continuation would have to exhibit an invariant cubic spinor with a nonvanishing Pauli contraction and check the implementation of the odd symmetry on the projected Hilbert space again.

If the core carries the external labels of a diquark or meson, the three auxiliary fermions can be chosen neutral under the visible group. The pole then shares those labels, including the core baryon number. An ordinary diquark and an antiquark differ by one unit of baryon number. The present construction cannot change that assignment. It also supplies no flavour dependence selecting the weights of the mixed charge-four-thirds channel in [PhysRes2 issue 8](https://github.com/arivero/physres2/issues/8).

A discriminating next test in a microscopic candidate is to measure the scalar and cubic source residues separately, follow their **common dispersion** at nonzero momentum and vary the allowed density coupling. Equality at one energy gives no test of the string contribution on page 6.

## Context

[Lee and Wilczek](https://arxiv.org/abs/1307.3245) discuss odd Majorana products and degeneracy. [The spinful bond model](https://arxiv.org/abs/2102.08899) illustrates enlarged symmetry under partial particle-hole transformations. The [recoil model](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.pdf) gives a useful countercheck where a large transition survives a mismatch in energies. The purpose of the finite gauge construction is to obtain a normalized composite pole and an explicit separation cost together.
