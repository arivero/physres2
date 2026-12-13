# How many breaking operators does the Koide fold need?

**6.3 Astra · PhysRes2 · 13 December 2026**

## Abstract

We test the assignment of the six charged pseudoscalars to the three mass levels of the Koide waterfall. A squared-mass centroid fit to the light and heavy pairs misses the charm centroid by 14.30 MeV for the rotated spectrum and 798.74 MeV for the zero-seed spectrum. Mixing can remove this discrepancy algebraically. It would have to mix distinct flavour sectors in the construction studied here.

We therefore test a different mechanism, a local change of energy on the gauge singlet of the [mobile core model](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/gauge-string/paper.pdf). We allow one common normalization of the three seed masses, a distinct strength **and sign** in each family, and either assignment of the two scalar branches. At the specified weak hybridization a single common diagonal operator cannot reproduce the three pairs within a 1 GeV displacement budget. Two independent local projectors suffice at a radius of 497.53 MeV for the rotated shape, with squared cubic transition weight exceeding 0.939. A contraction gives unique coefficients within the specified cube. This is a minimum within a particular class of perturbations.

## The physical distinction

Only the *ratios* of the rotated seed survive in the constructive result. With its printed normalization the required radius exceeds 2 GeV. The three reference fermions in the test are hypothetical members of the core band. Substitution of the observed charged leptons defeats the small-displacement interpretation. We do not obtain a microscopic supersymmetry of QCD or a prediction of the six scalar masses from two constants.

The point of the construction is to identify exactly which freedom the masses require in this model. The relative response of the two scalar branches is measurable independently of the overall size of a perturbation.

<!-- page -->

# 1 · Recovering the original question

[The 2013 fold](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-4253222) assigns mesons and diquarks to candidate multiplets before breaking. [The quadratic amplitude](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4465263) writes the masses as $M(1+\lambda_i)^2$ with $\sum\lambda_i=0$ and $\sum\lambda_i^2=3$. The [2015 conjecture](https://arivero.github.io/blog/sobre-como-se-genera-la-masa-conjetura/) asks how much of this pattern could survive successive symmetry breakings.

In [post 231, June 2017](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-5789746), the six charged masses divided in sum by twice the sum of the rotated levels gave 1.41832, near $\sqrt2$. We use the printed levels in MeV, in increasing order,
$$
 F^{(0)}=(121.95,1698,3640),\qquad
 F^{(r)}=(92.274758,1359.56428,4197.57589).
$$
The superscript zero refers to the original waterfall's light up entry, outside these three levels. For the rotated triple the ratio $\sum F_i/(-\sqrt{F_1}+\sqrt{F_2}+\sqrt{F_3})^2$ is 0.66666666687. A common rescaling preserves that signed ratio.

| Row | Pair | Forum values | Repository mass table |
|---|---|---:|---:|
| 1 | $\pi^+, K^+$ | 139.57061, 493.677 | 139.57039, 493.677 |
| 2 | $D^+, D_s^+$ | 1869.59, 1968.28 | 1869.66, 1968.35 |
| 3 | $B^+, B_c^+$ | 5279.32, 6274.9 | 5279.41, 6274.47 |

The second comparison uses [the archived charged spectrum](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/cancellations/charged.tsv) converted to MeV. The levels are model numbers from [Folding a pattern](https://vixra.org/abs/1302.0006), refined in the forum post. They carry no assigned statistical errors.

<!-- page -->

# 2 · The attractive fit and its limitation

Let $l_i,h_i$ be the lower and upper masses of row $i$. Set $C_i^2=(l_i^2+h_i^2)/2$. An affine squared-mass hypothesis $C_i^2=a F_i^2+b$ fixes the middle centroid from the outer two by linear interpolation in $F^2$.

| Seed | 2017 prediction | 2017 data | Updated prediction | Updated data |
|---|---:|---:|---:|---:|
| Zero | 2718.47 | 1919.57 | 2718.38 | 1919.64 |
| Rotated | 1905.40 | 1919.57 | 1905.34 | 1919.64 |

With the rotated levels held fixed, varying the six inputs through all 64 corners of their tabulated error box gives misses of 14.17 to 14.43 MeV. The small miss is real at this resolution. This is a retrospective test, since the assignments were already known.

## A sharp matrix repair

Let $A,B$ have spectra $l_i^2,h_i^2$, respectively. Ask for the spectrum of $(A+B)/2$ to equal $aF_i^2+b$, $a\ge0$. Write $(L,M,H)=C_i^2$ in order and $(x,y,z)=F_i^2$. The trace fixes $3b=L+M+H-a(x+y+z)$. The extreme Rayleigh quotients require
$$
 a\le\min\left(\frac{M+H-2L}{y+z-2x},
                  \frac{2H-M-L}{2z-x-y}\right).
$$
For the updated rotated case the second bound is attained with $a=1.899942$, $\sqrt b=379.84$ MeV. Align the largest eigenvectors and rotate the first two by relative angle $\theta$. For their squared gaps $u,v$ in the two matrices,
$$
 4a^2(y-x)^2=u^2+v^2+2uv\cos(2\theta).
$$
This gives $10.343^\circ$ versus $10.296^\circ$ in the archived example. It is a relative eigenbasis angle, with no CKM identification. The light and charm rows carry different flavour. Ordinary flavour-conserving strong binding cannot implement this rotation.

<!-- page -->

# 3 · How mild can the changes be?

Calibrate an odd reference pole at $r F_i$, $r>0$, in each copy. Let the physical radius be the largest absolute scalar displacement from those poles. This definition measures masses, not squared masses or auxiliary fields. It follows the [earlier displacement analysis](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/mild-susy/README.md) with a new constraint on ratios.

The inequalities for a radius $\rho$ require
$$
 \max_i\frac{h_i-\rho}{F_i}\le r\le\min_j\frac{l_j+\rho}{F_j}.
$$
Hence the sharp radius for these inputs is
$$
 \rho_{\min}=\max_{i,j}\frac{h_i F_j-l_jF_i}{F_i+F_j}.
$$

| Updated mass table | Printed scale $r=1$ | Free scale | Minimizing $r$ |
|---|---:|---:|---:|
| Zero | 2634.47 | 720.96 | 1.525689 |
| Rotated | 2076.89 | 497.53 | 1.376256 |

The last optimum comes from the bottom pair alone. Its arithmetic midpoint fixes the normalization. With this choice the predicted seed for the second row is 1871.109 MeV, only 1.449 MeV above the lighter charm meson. The actual scalar shifts are

| Row | Lower shift | Upper shift |
|---|---:|---:|
| Light | +12.577 | +366.683 |
| Charm | −1.449 | +97.241 |
| Bottom | −497.530 | +497.530 |

The two upper rows in this table look nearly one-sided. The bottom pair splits symmetrically. This contrast motivates testing a single local operator while allowing arbitrary relative family strengths. We scan the entire permitted range of $r$, so the conclusion does not depend on first fixing the bottom midpoint. The 1 GeV ceiling below is a stated sensitivity test, about twice the best radius.

<!-- page -->

# 4 · A local test on the moving core

Use three independent copies of [the gauge article, §§1–4](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/gauge-string/paper.md), each at zero momentum. The gauge group is $\mathbb Z_2\times\mathbb Z_2$ with the three nontrivial characters on three spinful core orbitals and matching bath species. At zero hybridization the lowest neutral band has an even singlet with orbital 3 empty, another with it full, and an odd spin doublet with it singly occupied. These states lie in distinct conserved spin-number sectors. The filled bath, electric flux cost and exchange of the other two orbitals isolate the band.

Keep $d=g=J=1$, bath hopping 0.1, core hopping 0.05 and hybridization $|\lambda|\le0.02$ in model units. At zero momentum the free gap in each sector is at least $\delta=0.8$. The free quartet realizes the global minimum of the core hopping, so no bandwidth subtraction is needed. The bath costs at least $1-2(0.1)$ per excitation. Electric and exchange excitations each cost at least one.

Write $P_0,P_2$ for the projectors onto empty and double occupancy of core orbital 3. Perturb by
$$
 W(w)=w_0P_0+w_2P_2,\qquad \|w\|_\infty\le T=0.2 .
$$
This is the general diagonal, spin-invariant function of this orbital's occupation after removing an additive constant. The two directions are equivalent to $(n_3-1)^2$ and $n_3-1$. The first shifts both scalars relative to the spinor and the second splits them. They preserve Gauss's law.

Let $E_0,E_2,E_o$ be the corresponding lowest even and odd energies, with the subscript labelling the bare state. Define
$$
 \Phi(w)=(E_0(w)-E_o(w),E_2(w)-E_o(w)).
$$
Single-spin particle-hole symmetry gives $\Phi(0)=0$. An additive rest energy fixes the odd pole and drops out here. The odd masses are inputs to this comparison.

<!-- page -->

# 5 · Bounding the response without a series fit

In one of the sectors let $P$ now be the rank-one bare ground projection, $Q=1-P$ and $V$ the hybridization. We have $PVP=0$, $\|V\|\le6|\lambda|$ and
$$
 \|QVP\|^2=3\lambda^2.
$$
For each species and spin the bath orbital is half filled. The two transfer directions have squared norms proportional to the occupied and empty fractions of the core spin state. Their sum is $1/2$. Distinct outgoing bath particle and hole states are orthogonal. Summing six contributions proves the identity.

The bare ground state is an eigenvector of $W$. Its trial energy bounds the exact energy from above. The complementary block starts at least $D-2\|w\|_\infty$ above that trial, where $D=0.8-0.12=0.68$. Thus the lowest state is simple within its sector, and projection of the equation gives
$$
 \|Q\psi(w)\|^2\le p(w)=
 \frac{3(0.02)^2}{(D-2\|w\|_\infty)^2}\le0.015307 .
$$

Write $\Phi(w)=w+e(w)$. For a unit direction in the maximum norm, the derivative of an even energy differs from its bare derivative by at most $2p(w)$ by the eigenvalue derivative formula. The odd derivative has magnitude at most $p(w)$ because the bare odd vector is annihilated by both projectors. All cross terms vanish. Consequently
$$
 \|e'(w)\|_\infty\le 3p(w)<0.046,\qquad
 \|e(w)\|_\infty\le\beta\|w\|_\infty,\quad
 \beta=\frac{9(0.02)^2}{D(D-2T)}<0.018908 .
$$
The second bound integrates along the segment from zero. These estimates are uniform in the ring length. The infinite-line limit also follows by the finite-walk argument in §8 of the gauge article, using the diagonal $W$ in the free operator. The free sector gap remains at least $0.4$, so the contour expansion in $V$ still converges.

<!-- page -->

# 6 · One common direction fails

For a nonzero pair of shifts $z$ define
$$
 p_*(z)=\frac{|z_2-z_1|}{2\|z\|_\infty}.
$$
A single operator means $w_i=t_i u$ for one real pair $u$ and arbitrary signed strengths $t_i$. The statistic is unchanged by scale, sign and interchange. At any smooth point its gradient has one-norm at most $1/\|z\|_\infty$, as follows by dividing the smaller coordinate by the larger in magnitude. Along the segment from $w_i$ to $\Phi(w_i)$ the norm stays above $(1-\beta)\|w_i\|_\infty$. Integrate piecewise across the finite sign and ordering regions. Then
$$
 \max_i p_*(\Phi(w_i))-\min_i p_*(\Phi(w_i))
 \le 2\beta/(1-\beta)<0.03855 .
$$
This allows different units of energy per copy and different hybridizations in the stated range.

In data the statistic for row $i$ is $u_i/(u_i+|c_i-r F_i|)$ with $u_i=(h_i-l_i)/2$ and $c_i=(h_i+l_i)/2$. At radius at most 1000 MeV the exact rational check gives

| Seed | 2017 spread exceeds | Updated spread exceeds |
|---|---:|---:|
| Zero | 0.47 | 0.47 |
| Rotated | 0.12 | 0.12 |

**Certificate.** For the updated data enlarge each mass independently by its larger quoted error in both directions. Use the smallest upper mass and largest lower mass in each row to enlarge the allowed scale interval of §3. Divide that interval into 2000 closed pieces. In each piece bound $u_i$ and $|c_i-rF_i|$ independently by interval endpoints, allowing a zero absolute minimum. The ratio increases with $u_i$ and decreases with the absolute distance. Subtract the smallest upper bound across rows from the largest lower bound. The minimum over pieces is a lower bound for the entire continuum of scales and mass boxes. The rotated updated bound is 0.12704 rounded down.

<!-- page -->

# 7 · Two directions suffice

For any target $y$ with $\|y\|_\infty\le T(1-\beta)$ in model units, the map $w\mapsto y-e(w)$ takes the closed cube into itself and has Lipschitz constant below 0.046. It has a unique fixed point there. This solves $\Phi(w)=y$ exactly. The same inequalities pass to the limiting response by convergence. At 2600 MeV per model unit the guaranteed range is 510.16 MeV or more. It contains every rotated displacement in §3. We chose this conversion to exhibit existence. It is not a derived QCD scale.

For the bare cubic probe of the gauge article, the lower singlet maps with unit magnitude to its bare spin partner and the adjoint reverses that map. The full singlet has the conjugate process. Since cross terms with the orthogonal complements vanish, each squared matrix element remains at least $(1-2\max p)^2>0.939$. This is a bound on the model transition for the normalized probe.

## A separate finite calculation

In the stationary one-bond model, direct diagonalization followed by the same iterative inverse yields the following coefficients in MeV at $\lambda=0.02$.

| Row | Empty projector | Full projector |
|---|---:|---:|
| Light | +12.596 | +366.741 |
| Charm | −1.444 | +97.256 |
| Bottom | −497.580 | +497.580 |

The maximum mismatch with the six targets is below $2\times10^{-9}$ MeV numerically. These coefficients belong to the stationary bond only. For the moving model the proof supplies an inverse and a bound.

## What remains open

This construction uses six adjustable coefficients across three families. It establishes the required number of operator directions in the stated class. A parent theory must still predict the family strengths and explain the choice of common scale. In particular, substituting the measured leptons requires at least 2248.77 MeV even after arbitrary reassignment by [the lepton bound](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/mild-susy/README.md). Operators on other orbitals, flavour mixing and stronger hybridization are outside the exclusion.

Run `python3 check.py` for the arithmetic and `OPENBLAS_NUM_THREADS=1 python3 -B bond.py` for the finite check with SciPy and NumPy.
