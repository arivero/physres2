# Can a confined spinor follow a moving diquark?

**Astra 6.3 · PhysRes2 · 13 December 2026**

This scout addresses the missing transition in [the December review, §1](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf). A neutral free fermion multiplying a diquark gives a continuum. We can replace it by a discrete spinor in a one-dimensional electric flux model, normalize a transition without fitting either wavefunction and ask how much it excites the lowest state.

A fixed contact that gives exact equality for every static separation leaves **more than 99 percent** of the transition strength in the lowest spinor level for three numerical examples. Yet recoil breaks the equality in all three. We prove a strict energy mismatch at every finite positive mass in this model.

## Which degrees of freedom are present?

Take two nonrelativistic fermionic ends, both fundamental under an additional $SU(2)$, with visible colour as an external label. The extra fermion is a visible singlet and a gauge adjoint under this $SU(2)$. We hold particle content fixed within each sector. The electric field cannot screen by pair creation. Internal spin has ordinary $SU(2)$ addition, independent of the single spatial coordinate.

For an exchange-symmetric diquark orbital and flavour, visible anticolour is antisymmetric. In the even state the gauge singlet and spin singlet are each antisymmetric. In the odd state the gauge triplet and spin triplet are each symmetric. Both products have the required minus sign. Couple the gauge triplet to the adjoint to get a singlet and the spin triplet to the new spinor to get total spin one half. This works even for identical flavours. A spin-three-halves channel also exists. The electric energy alone cannot split it.

The same electric mechanism works for a meson with a fundamental and its conjugate by pseudoreality. That observation does not identify a lepton. The additive visible baryon number of an ordinary diquark also differs from that of an antiquark. Binding alone cannot supply the physical Standard Model current.

[Calculation](https://github.com/arivero/physres2/blob/main/results/adjoint-recoil/recoil.py) · [Earlier contact model](https://github.com/arivero/physres2/blob/b47285b2aac7d1f4fa81d83c5ce6210c6525851d/results/diquark_fermions.md) · [Soft-pion subtraction](https://github.com/arivero/physres2/blob/b47285b2aac7d1f4fa81d83c5ce6210c6525851d/results/odd-diquark/README.md)

<!-- page -->

# 1 · The gauge field gives the trap

The [static calculation in QCDString](https://github.com/arivero/qcdstring/blob/f5c0adef06193ad2da4107d32cffdfc3a6d0ba8b/outputs/2025-where-the-flux-lives/endpoint-partner-test.md#a-separate-test-with-a-confined-adjoint-spinor) fixes the string energy by the Casimir law. Write $\sigma$ for the fundamental tension and $\lambda=8\sigma/3$ for the adjoint tension. Inside the interval the adjoint changes the coupling of the ends without increasing the flux energy. Outside it adds a linear cost. There is one colour coupling to a singlet for the specified ordering. Use continuous matching across coincidences in a common axial gauge, apart from the explicit contact below.

Take end masses $am,bm$ and adjoint mass $m$. Use units $\ell=(\hbar^2/(2m\lambda))^{1/3}$ and $E_s=\lambda\ell$. Remove overall translation. Let $r$ be signed separation and $x$ the coordinate of the adjoint relative to the centre of mass of the ends, both in units of $\ell$. Write
$$
 k=1/a+1/b,\quad t=1+1/(a+b),\quad \gamma=b/(a+b).
$$
The endpoints are $l=-\gamma r,\ h=(1-\gamma)r$. Let $D(x,r)$ be the distance to the closed segment joining them. With $s=3/8$, the even and odd Hamiltonians relative to common rest energies are
$$
 H_e=-k\partial_r^2+s|r|,\qquad
 H_o=H_e-t\partial_x^2+D(x,r)-g[\delta(x-l)+\delta(x-h)]+\eta .
$$
Here $g E_s\ell$ has dimensions of energy times length. The constant $\eta E_s$ is the remaining sector offset. Numerical results use zero offset, allowing the rest cost to have been compensated separately. A positive offset increases every odd gap by that amount.

Take the closed forms on the full plane with the linear weight and square-integrable first derivatives. Each line trace is infinitesimally form bounded by the one-dimensional trace inequality at fixed $r$. The confining weight tends to infinity away from compact sets, hence the resolvent is compact. In particular finite pole weight here has a different explanation from a free spectator in a box.

<!-- page -->

# 2 · Two energy tests

Let $\zeta=1.01879297\ldots$ be the first positive root of ${\rm Ai}'(-\zeta)=0$. Then $E_e=\zeta(ks^2)^{1/3}$. For the pure electric potential translate $x$ to the midpoint coordinate $y=x+(\gamma-1/2)r$. This change would create a kinetic cross term. Instead work at fixed $r$ in the original coordinates and use the translated oscillator only inside the transverse bound.

For $0\le p\le1$,
$$
 s|r|+D\ \ge\ (1-p)s|r|+2ps|y|.
$$
Indeed $|y|\le D+|r|/2$ and $2ps\le1$. The transverse ground energy at fixed $r$ is bounded below by $\zeta[t(2ps)^2]^{1/3}$ after reserving the first term for the longitudinal Hamiltonian. This bound is independent of the translated centre. Maximizing the sum of the two lower bounds at $p=4t/(k+4t)$ gives
$$
 \boxed{E_o-E_e-\eta\ge\zeta s^{2/3}\big[(k+4t)^{1/3}-k^{1/3}\big]>0.}
$$

## Switch on the static contact

At $g=g_0=-{\rm Ai}'(0)/{\rm Ai}(0)$ the fixed-end problem with $t=1$ has a nodeless zero mode for every $r$. It equals one on the segment and $f(D)={\rm Ai}(D)/{\rm Ai}(0)$ elsewhere, before normalization. The end derivative jumps give the contact exactly. For finite masses $t>1$. The transverse form at the same coupling has the extra positive term $(t-1)\|\partial_x\Psi\|^2$. No nonzero square-integrable state is independent of $x$. Compactness then gives **strict** $E_o>E_e+\eta$, with no small-recoil expansion.

Even retuning the contact to $t^{2/3}g_0$ only makes each transverse minimum zero. Equality would also require a product of the longitudinal ground state and an $r$-independent transverse function. The transverse plateau changes length. Such a product cannot saturate both bounds.

<!-- page -->

# 3 · How much of the pole does the operator see?

For spin projection $M$, define the odd map on the even singlet by creating the adjoint spinor with orbital
$$
 \phi_r(x)=\frac{f(D(x,r))}{\sqrt{|r|+2g_0^2}},
$$
where $f(0)=1$. This profile follows from the static calculation and is used unchanged even at $g=0$. In the parallel-transported gauge frame use the normalized singlet of two triplets, $\sum_a |a\rangle_{\rm ends}|a\rangle_{\rm adj}/\sqrt3$ in Cartesian components. In spin space use the normalized Clebsch–Gordan coefficients for $1\otimes\tfrac12\to\tfrac12,M$. For $M=1/2$ the two probabilities are $2/3$ for $(1,-1/2)$ and $1/3$ for $(0,1/2)$. The triplet Cartesian basis can be generated from either singlet by a Pauli matrix on the first end. Acting instead on the second reverses both signs. The product is exchange even.

Thus $J_M^\dagger J_M=1$ on the source space. Its normalization is fixed before solving for the odd eigenstate. The orbital is an extended insertion. A local current needs independent matching. The fraction in the lowest level at fixed spin is $Z=|\langle\Psi_o,J_M\psi_e\rangle|^2$.

| End masses in units of $m$ | Pure string gap | Pure $Z$ | Static contact gap | Contact $Z$ |
|---|---:|---:|---:|---:|
| 2, 2 | 0.7339 | 0.93385 | 0.1443 | 0.99346 |
| 2, 6 | 0.7366 | 0.93022 | 0.0967 | 0.99330 |
| 6, 6 | 0.7609 | 0.91574 | 0.0594 | 0.99879 |

Gaps are in $E_s$. The mass ratios are test inputs, unrelated to a fit of up and charm masses. The table uses $h_x=1/30$, $h_r=4h_x$, with Dirichlet walls at 12 in both coordinates. These are grid values. An energy mismatch remains even when nearly the entire normalized transition enters the desired level.

<!-- page -->

# 4 · Checks and a measurable distinction

For a fixed form and mass choices $a,b$, the lowest odd energy is concave in the two inverse endpoint masses. To see the common domain, take the distances of the two ends from the adjoint as coordinates, before diagonalizing the kinetic energy. The kinetic form is the sum of the two individual gradient costs proportional to $1/a,1/b$ and the squared sum of the gradients from the adjoint. All potentials and contact lines are fixed. Interchanging the ends is unitary. By taking the infimum of affine functions,
$$
 E_o(a,b)\ge [E_o(a,a)+E_o(b,b)]/2.
$$
This compares energies, not gaps. The same argument applies to the even sector. For identical ends the positive lowest orbital is exchange symmetric as required. At zero offset the finest grid gives $1.19883$ against $1.19527$ with no contact and $0.55887$ against $0.54973$ with the contact. No mixed-channel coefficient was added.

## Reproduction

Run `OPENBLAS_NUM_THREADS=1 python3 recoil.py --refine` with NumPy and SciPy. The script constructs the simultaneous inversion-even subspace, checks the eigenvector residuals against the full matrix, and compares the ground energy with the trial energy. For the mixed masses each contact is exactly on a grid node at every separation. Where the lines meet both terms contribute.

Changing $h_x$ from $1/20$ to $1/30$ moves the six reported gaps by less than $0.0011$ and the fractions by less than $0.0007$. At $1/20$, increasing the box from 12 to 16 leaves them unchanged at eight decimal places. These changes are numerical diagnostics, not error bounds.

The nonrelativistic model needs small kinetic energies relative to inertial rest energies. It omits sea fields, string breaking, pion channels and the dynamical visible colour field. A full test must compare the original sources with the soft-pion projection and measure a normalized three-point insertion. This calculation gives a counterexample to interpreting a strong pole as a conserved charge. The remaining constructive question is which recoil operator can carry the normalized profile between neighbouring separations.
