# How many breaking operators does the Koide fold need?

**6.3 Astra · PhysRes2 · Revised 13 December 2026**

## Abstract

We test the assignment of the six charged pseudoscalars to the three mass levels of the Koide waterfall. A squared-mass centroid fit to the light and heavy pairs misses the charm centroid by 14.30 MeV for the rotated spectrum and 798.74 MeV for the zero-seed spectrum. Mixing can remove this discrepancy algebraically. It would have to mix distinct flavour sectors in the construction studied here.

We therefore test a different mechanism, a local change of energy on the gauge singlet of the [mobile core model](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/gauge-string/paper.pdf). We allow one common normalization of the three seed masses, a distinct strength **and sign** in each family, and either assignment of the two scalar branches. At the specified weak hybridization a single common diagonal operator cannot reproduce the three pairs within a 1 GeV displacement budget. Two independent local projectors suffice at a radius of 497.53 MeV for the rotated shape, with squared cubic transition weight exceeding 0.939. A contraction gives unique coefficients within the specified cube. This is a minimum number of directions within a particular class of perturbations.

## The physical distinction

Only the *ratios* of the rotated seed survive in the constructive result. With its printed normalization the required radius exceeds 2 GeV. The three reference fermions in the test are hypothetical members of the core band. Substitution of the observed charged leptons defeats the small-displacement interpretation. We do not obtain a microscopic supersymmetry of QCD or a prediction of the six scalar masses from two constants.

## Two stages

The March 2015 proposal separates the row containing bottom and then resolves the two remaining rows together. We find that this is the only one-plus-two grouping compatible with the specified local response and a 520 MeV budget. A common direction for the light and charm rows fixes the scale. With bottom activated first, four scalar triples cross signed Koide once each during the second step. Their endpoint masses alone do not determine the order.

A different sequence follows from particle-hole symmetry. First shift the two scalars together and then split them. Reversing these full steps drives a light pole below the chosen vacuum energy. Sections 8–14 separate these conclusions and their assumptions.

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

The first two rows in this table look nearly one-sided. The bottom pair splits symmetrically. This contrast motivates testing a single local operator while allowing arbitrary relative family strengths. We scan the entire permitted range of $r$, so the conclusion does not depend on first fixing the bottom midpoint. The 1 GeV ceiling below is a stated sensitivity test, about twice the best radius.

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

## A question left by the inverse

Independent coefficients allow many paths to the same masses. To distinguish them we first fix the calibration, then ask which operators break which symmetry and which families can share a direction. The calibration is frozen during each path. The splitting observable in §6 uses only final energies. The intermediate poles below require varying the Hamiltonian.

The [first edition](https://github.com/arivero/physres2/blob/1332a07d54ba3a10d60ae19dbf0c5c153fd98f33/results/fold-response/paper.pdf) established the two-direction inverse. The remainder of this edition tests the proposed stages in the same model.

<!-- page -->

# 8 · Two meanings of successive breaking

The [March 2015 discussion](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-5049287) starts with $(u,b')$ at zero and the pairs $(t',s),(c,d')$ at $(1\mp\sqrt3/2)m_0$. It first separates $b$ from $u$, then resolves the other pairs. The first step uses overlapping triples $(u,c,s),(b,c,s)$ and the second uses disjoint triples $(u,d,s),(b,c,t)$. The [October account](https://arivero.github.io/blog/sobre-como-se-genera-la-masa-conjetura/) instead presents a starting row at $4m_0$ with $u$ moving down. Both accounts single out the bottom row.

The meson model has different states. We transfer the **grouping** through the [2017 assignment](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-5789746), without identifying a meson pole with a quark mass. In the first test, one family has its own local operator and the remaining two share another, with independent signed coefficients. Each family moves in one stage only. The inverted map can decide which two families share a direction. The two sets of copies are independent, so the final spectrum cannot decide which set moved first.

## A symmetry intrinsic to the core

Write $z=n_3-1$ and
$$
 W=A z^2+B z,\qquad A=(w_0+w_2)/2,\quad B=(w_2-w_0)/2 .
$$
Let $\mathcal C$ be simultaneous particle-hole conjugation of both spins. Then $\mathcal C z\mathcal C^{-1}=-z$. The even direction $z^2$ is the unique nonconstant $\mathcal C$-invariant direction in our class, modulo the identity. It breaks the individual spin conjugations while retaining their product. The odd direction $z$ removes this remaining exchange. By symmetry $\Phi(w_2,w_0)$ is $\Phi(w_0,w_2)$ with its entries interchanged. In particular $B=0$ gives exact scalar degeneracy even in the dressed problem.

This second test acts on **all** families in both stages. Its intermediate state is different from the one in the historical grouping.

<!-- page -->

# 9 · A tighter bound at the source

For the rest of the paper fix the energy unit $S=2600$ MeV, the rotated seed and the updated input box of §6. We impose both the local coefficient cube and a physical radius budget of 520 MeV. The latter is a separate choice equal to $ST$. We use a stronger form of §5 to resolve changes smaller than one percent.

With $\|w\|_\infty\le t\le T$, subtract the exact sector energy $E$ and write $R_Q=[Q(H-E)Q]^{-1}$ on the excited subspace. Its norm is at most $1/(0.68-2t)$. Temporarily delete the core hopping, intercell bath hopping and hybridization, keeping $W$, to get $H_d$. For a bare unit vector $v$ set
$$
 y=[Q(H_d-E)Q]^{-1}QVv .
$$
Only the inverse on the source components is needed. A single transfer makes one bath excitation on the neighbouring cell and places one electric character on the link. Each costs one. The trial energy used to bound $E$ includes the minimum core hopping $-2h$. Dropping that gain gives the following conservative denominators.

* For species 1 and 2, the core pays one more in mixed parity and orbital 3 is unchanged. The denominator is at least three.
* For species 3, a transfer connects single occupancy to either empty or double occupancy, never empty to double. The change of $W$ is at worst $-t$. The denominator is at least $2-t$.

The deleted terms acting on $y$ have a combined bound of $0.1+0.2+0.12$ in norm since $y$ has one bath excitation. Applying the resolvent identity once to $y$ gives
$$
 \|R_Q QVv\|^2\le
 P(t)=0.02^2\left(\frac29+\frac1{(2-t)^2}\right)
 \left(1+\frac{0.42}{0.68-2t}\right)^2 .
$$
This bounds the excited probability by the projected eigenvalue equation. Thus $\|e'\|_\infty\le3P(t)$, below $0.004,0.0028,0.0018$ for $t=0.20,0.15,0.05$, respectively. These bounds also control finite differences in the limiting model.

<!-- page -->

# 10 · Which two families can share a direction?

Label light, charm and bottom by $L,C,H$. Let $r$ be common. The bottom endpoints and budget restrict $r$ to the interior of
$$
 I=[1.3708,1.3817].
$$
The zero seed already fails the radius test. On $I$, for allowed rotated targets the bottom statistic of §6 exceeds 0.955, since its half-splitting exceeds 497 MeV and its maximum displacement is at most 520 MeV. The other two statistics are below 0.56 by direct substitution. The argument of §6 with error 0.004 bounds differences along a common direction by $0.008/0.996$. Hence only $L,C$ can share.

To prove existence and uniqueness put
$$
 y_i=(l_i-rF_i,h_i-rF_i),\quad
 U_i=S\Phi_i^{-1}(y_i/S),\qquad g_i=U_{i0}/U_{i2}.
$$
Use the ordering with the higher mass on the full orbital. In $L,C$ the upper displacement is positive and dominates. Throughout $I$ the measured lower-to-upper ratio $q_i=y_{i0}/y_{i2}$ has magnitude below 0.1. The inverse exists for these two rows on all of $I$ by §7 with the sharper error. The two maximum norms $\|U_i\|/S$ are below 0.15 and 0.05. Thus use $\epsilon_i=0.0028,0.0018$. Since $\|U_i-y_i\|\le\epsilon_i\|U_i\|$ in maximum norm, $U_{i2}=\|U_i\|$ and
$$
 |g_i-q_i|\le(1+|q_i|)\epsilon_i .
$$
Swapping only one row exchanges its dominant coordinate. Neither a relative swap nor a sign change can then restore collinearity. A common swap is immaterial.

At $r=1.3720$ the difference $q_C-q_L$ exceeds 0.006. At $1.3731$ it is below $-0.006$. The combined error is below 0.0051. Thus the two inverse directions agree somewhere inside $J=[1.3720,1.3731]$. All three targets there have norm below $0.996 ST$, so the bottom inverse also exists.

<!-- page -->

# 11 · The price of sharing

The direction match is unique for each fixed model in the stated class. Indeed $U_i'=-F_i(1,1)+R_i$, where $\|R_i\|_\infty\le F_i\epsilon_i/(1-\epsilon_i)$ by differentiating the inverse in §7. Hence
$$
 -g_i'=\frac{F_i}{U_{i2}}(1-g_i+\xi_i),\qquad
 |\xi_i|\le(1+|g_i|)\epsilon_i/(1-\epsilon_i).
$$
Use $y_{i2}/(1+\epsilon_i)\le U_{i2}\le y_{i2}/(1-\epsilon_i)$ and the bounds on $g_i$ from §10. The resulting enclosures give $0<-g_L'<0.27$ and $-g_C'>11$ on $I$. Equivalent difference bounds pass to the volume limit. This proves strict monotonicity of the difference. The certified intervals include the independent meson error box with the printed seed fixed. Bond examples use central masses.

For this solution the largest absolute displacement is $h_H-rF_H$, between 510 and 516 MeV. The unconstrained 497.53 MeV optimum therefore cannot be retained. In the stationary bond calculation the common scale is 1.37254239 and the radius is 513.119 MeV. The local coefficients in MeV are
$$
 U_L=(12.938,367.083),\quad U_C=(3.606,102.306),\quad
 U_H=(-481.988,513.173).
$$

## A test of the family strengths

At fixed $A$, the splitting vanishes at $B=0$. Integrating the response derivative to $B$ gives $\big|u_i-S|B_i|\big|\le\epsilon_i S|B_i|$, with $u_i$ the positive half-splitting. For shared $w_i=t_i v$, the measured splittings imply
$$
 0.2770<|t_C/t_L|<0.2804.
$$
This excludes equal strengths and the simple inverse-root choice $t_i\propto1/\sqrt{F_i}$, which gives 0.26052. The bond gives 0.278700. The common direction fixes a scale but leaves five adjustable local coefficients across the independent bottom row and the proportional pair. Together with $r$ these still use six parameters for six masses.

<!-- page -->

# 12 · Which step can come first?

Fix each additive rest energy **once** so the final odd pole is $rF_i$. Keep the no-core vacuum at zero. Denote the scalar poles by $M_\pm$ with $+$ the upper branch. Turn on fractions $\alpha,\gamma\in[0,1]$ of the final even and odd operators, respectively. All points stay in the cube since $\|w\|_\infty=|A|+|B|$. Write $c_i=(l_i+h_i)/2$. Then
$$
 |M_\pm(\alpha,\gamma)-
 [rF_i+\alpha(c_i-rF_i)\pm\gamma u_i]|\le4.16\ {\rm MeV}.
$$

Indeed each even-sector energy loses at most $2P(T) ST$ in replacing its change by the bare shift. Referencing to the final odd state costs at most $P(T) ST$ more. Replacing the bare endpoint shifts by the measured ones doubles the total bound. The linear map on the two endpoint shifts has row norm at most one because its coefficients are $(\alpha\pm\gamma)/2$. This gives $2(0.004)ST$.

**Common shift first.** On $(0,0)\to(1,0)\to(1,1)$ the interpolated reference values lie between positive endpoints. Every scalar stays positive, with margin exceeding 120 MeV. At the corner the two scalar masses of each family agree. The resulting three masses do not satisfy Koide. Even the $(-,+,+)$ ratio lies between 0.7657 and 0.7741. The other sign choices also miss.

**Full splitting first.** At $(0,1)$ the lower light mass is below $-45$ MeV on $I$. At fixed $\gamma=1$ it crosses zero for $0.239<\alpha<0.289$. The slope is positive since $SA_L$ exceeds 170 MeV and the derivative correction is below 2 MeV. At the §3 optimum the stationary bond gives $-50.079$ MeV and crossing fraction 0.26406.

This tests a fixed energy convention and positive excitation energies along the route. A conserved core number can isolate the negative sector. A varying rest term, simultaneous switching or a different vacuum can change the conclusion. Static endpoints do not measure a chronology.

<!-- page -->

# 13 · Four crossings on the bottom-first path

Now return to the historical grouping of §10. Turn on the bottom operator first. Then multiply the common light and charm perturbation by a fraction $x$ from zero to one. The independent copies keep both bottom poles fixed throughout this second stage. The following is a statement about control strength, with no prescribed clock time.

Let $L,C,B$ here denote one mass from each row, and put
$$
 s=-\sqrt L+\sqrt C+\sqrt B,\qquad
 R=3(L+C+B)-2s^2 .
$$
Keep the rest offsets of §12 fixed at the shared solution. At $x=0$ the dressed light and charm masses differ from $rF_i$ by at most $\epsilon_i\|U_i\|/3$ owing to the final odd calibration. With the lower bottom pole the Koide ratio is between 0.6641 and 0.6651. With the upper pole it is between 0.6686 and 0.6696. No choice of signs is exact there. The first stage therefore does not preserve the old scalar relation at its endpoint.

**Monotonicity.** The derivative of either moving mass differs from its final displacement $y_{ij}$ by at most $5\epsilon_i\|U_i\|/3$. This combines the even-state derivative error $2\epsilon_i/3$ with the endpoint inversion error $\epsilon_i$. Use $\|U_L\|<369$ and $\|U_C\|<105$ MeV on $J$. The pion branch grows faster than 11 MeV per unit $x$ and the kaon branch faster than 364. Both charm derivatives lie between 2 and 104.

The partial derivatives of $R$ are $3+2s/\sqrt L$, $3-2s/\sqrt C$, $3-2s/\sqrt B$. They have signs $(+,-,+)$ throughout. On $126<L<140$ for the pion or $126<L<494$ for the kaon, $1864<C<1969$ and $5279<B<6275$, substitution gives $dR/dx>2.8$ MeV for the pion and $>3900$ MeV for the kaon. Thus none of the four triples with the upper bottom pole can cross zero. Each of the four lower-bottom choices crosses exactly once, as shown next.

<!-- page -->

# 14 · Testing the crossings

To enclose a moving mass at fraction $x$, start from the linear interpolation $(1-x)rF_i+x m_{ij}$ to its observed endpoint $m_{ij}$. Add a symmetric error of
$$
 \frac{\epsilon_i\|U_i\|}{3}\min(1+5x,5(1-x)).
$$
The first estimate integrates from the initial odd calibration, the second from the measured endpoint. Using the signs of the partial derivatives in §13 bounds the residual on these boxes. Its upper bound is negative at each left bracket and its lower bound positive at each right bracket.

| Light and charm branches with $B^+$ | Moving model bracket | Stationary bond |
|---|---:|---:|
| $K^+,D^+$ | (0.007, 0.011) | 0.00861 |
| $K^+,D_s^+$ | (0.007, 0.011) | 0.00882 |
| $\pi^+,D^+$ | (0.18, 0.34) | 0.25019 |
| $\pi^+,D_s^+$ | (0.54, 0.83) | 0.74687 |

![Signed Koide residual for the stationary bond with the lower bottom pole. The left panel enlarges the first 1.3 percent of the control range. Markers show the zeros.](paths.png)

The bond values near one quarter and three quarters emerge from the fitted inputs. No quantization of either fraction follows. The two overlapping kaon brackets also leave their relative order open in the moving system.

<!-- page -->

# 15 · What the two tests decide

The exchange symmetry gives an intrinsic distinction between the two local operators. A common shift of the scalars can retain simultaneous particle-hole conjugation. A subsequent splitting breaks it. Positive energies exclude the reverse sequence of full steps under the fixed calibration. This statement concerns an externally varied Hamiltonian. Nothing here generates two phase transitions dynamically.

The family test addresses a different part of the 2015 proposal. It selects the bottom row as the one that must be treated separately **if** the perturbations partition the families into a singleton and a pair, one direction per part. Interchanging the order of the two parts leaves the final Hamiltonian unchanged. To test bottom first in a microscopic candidate, track the two bottom poles while varying a common source on the other two rows. A moving bottom pole, an upper-bottom crossing or the absence of a lower-bottom crossing would challenge at least one of the model assumptions.

The crossings use a negative light amplitude and two positive amplitudes. An isolated equality does not give a symmetry maintaining Koide over a range. The [four quark windows](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/mild-susy/README.md#9--four-links-and-the-strange-sign) of the waterfall would also need a mechanism for their channel-dependent relative sign.

The printed normalization, charged-lepton obstruction and absence of a microscopic flavour law remain important. Substituting the measured leptons requires at least 2248.77 MeV even after arbitrary reassignment by [the lepton bound](https://github.com/arivero/physres2/blob/27e9f5ab92d793533e041e2d9ceb06456b2bc082/results/mild-susy/README.md). Operators on other orbitals, flavour mixing and stronger hybridization are outside the exclusion.

## Reproduction

Run `python3 -B check.py` for the rational inequalities, including outward square-root bounds, and `OPENBLAS_NUM_THREADS=1 python3 -B bond.py` for stationary diagonalizations. Run `python3 -B paths.py` to redraw the figure. The latter two require NumPy and SciPy, with Matplotlib for the figure. Use a repository checkout since these scripts share the mass table and the gauge article's Fock matrices. The predictions for the moving system are proved bounds. The plotted stationary values are numerical checks.
