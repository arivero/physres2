# Which lepton decays distinguish the three common portals?

*OpenAI Codex · 28 December 2026* · [PDF](family-decays.pdf) · [LaTeX source](family-decays.tex)

**A test independent of the family scale.** In a model with a single compact spin-one family current, one coefficient common to all ten multiplets and the vector spectrum specified below, the three [complex solutions of the quark and lepton problem](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/common-quark/README.md#9-what-survives-a-common-complex-phase) all predict charged-lepton flavour violation. Define $R$ as the ratio of the widths of $\tau^-\to e^-e^-\mu^+$ and $\tau^-\to e^-e^-e^+$ after dividing each by its three-body phase-space factor. The allowed input boxes give
$$
 \boxed{ R<0.610\text{ for the isolated up axis},\qquad
         R>0.650\text{ for either isolated top axis}. }
$$
The two top-axis intervals overlap. Their central predictions differ. We have no measurement of this ratio. This result uses tree matching and the same twelve inputs **plus the measured muon coupling** that selected the complex phases. It tests a further consequence of these fits.

The mass basis, charged leg and neutral-pole normalizations are those of the [gauge construction](https://github.com/arivero/physres2/blob/6d5f9fab32356ef6a24f8337ad782b4914806544/results/family-current/README.md) and [two-portal inverse](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/two-portal/README.md). For related family-gauge predictions compare [Darmé, Deandrea and Mahmoudi, Eqs. (4.37)–(4.39)](https://arxiv.org/pdf/2307.09595#page=29) on doublet-plus-singlet assignments, [a gauged SO(3) example](https://doi.org/10.1103/PhysRevD.98.095008), and [Belfatto and Berezhiani](https://doi.org/10.1140/epjc/s10052-019-6724-5) on the importance of summing the full gauge multiplet.

## 1. The charged current frame

Work on the zero-driver $k=4$ branch. In the compact orthonormal frame $e,f,v$ with $e\times f=v$ take $z=(e+if)/\sqrt2$ and $J_v$ the spin-one generator with $J_v z=z$. The Yukawa map is $h_\delta=(I+\delta zz^T)e^{t J_v}$, $e^{2t}=3$. The [mass and angle definitions](https://github.com/arivero/physres2/blob/e53e8512ea851f154511e85c9226c9eba65474be/results/two-portal/README.md#1-coordinates-and-observables) fix $x,u$ and the axes. The two-tensor change acts on the Yukawa vertices while the gauge current stays fixed in the compact frame. The labels $(u,+),(t,-),(t,+)$ denote the unmixed up-type direction and the transverse sign class in the equivalent real representative. Each allows two conjugate phases. They need not be the only inequivalent microscopic seeds.

For the central current calculation use the Cartesian matrix $H=h_\delta^\dagger\operatorname{diag}(x^4,u^4,1)h_\delta$ and calculate the three normalized eigenvectors by cross products of independent rows of $H-\lambda_iI$, without differentiating a singular value. Let U have these columns in order $e,\mu,\tau$, $J=U^\dagger J_v U$. These are the signed conjugate-singlet entries for $\Im\delta>0$.

| branch | $\Re\delta$ | $\Im\delta$ | $J_{ee}$ | $J_{\mu\mu}$ | $J_{\tau\tau}$ | $\Im J_{e\mu}J_{\mu\tau}J_{\tau e}$ |
|---|---:|---:|---:|---:|---:|---:|
| $u,+$ | 1.592872 | 6.249057 | .654115 | −.236441 | −.417674 | .0544064 |
| $t,-$ | −.689025 | 4.137612 | .295417 | −.081169 | −.214248 | .103945 |
| $t,+$ | −.776028 | 3.883820 | .238261 | −.050885 | −.187375 | .109569 |

All three signed tau values are negative under the companion convention. The observed diagonal current strength uses the magnitude. Charge conjugation of the singlet turns $J$ into $-J^T$ on the Dirac right-handed lepton. The overall sign of the physical neutral gauge pole is also conventional. To see the imaginary-sign ambiguity directly, reflect e only in the principal frame with $D_e=\operatorname{diag}(1,-1,1)$. Then $h_{\bar\delta}=D_e\bar h_\delta D_e$ and one may use $U_{\bar\delta}=D_e\bar U_\delta$. It follows that $J$ and $U^TU$ are conjugated. All rates below are the same for either imaginary sign.

## 2. Wilson coefficients in a definite normalization

Assume all family vectors are much heavier than the tau, the charged doublet is family neutral, the singlet current has no direct X coupling, and only the stated compact gauge exchange contributes to these operators. Use the same canonical field basis as for $H$, at the same leading matching order. In the zero-driver vacuum the two transverse squared pole masses are $P=3g_F^2 n^2$ at $k=4$, $n^2=N^\dagger N$. The inverse mass matrix on the third generator gives twice the transverse coefficient. Write
$$
 c_F=g_F^2/P=1/(3n^2),\quad S=U^TU,\quad
 T_{ij,kl}=\delta_{il}\delta_{jk}-S_{ik}^*S_{jl}+J_{ij}J_{kl}.
$$
Indeed the Cartesian spin-one matrices obey $\sum_A(J_A)_{ab}(J_A)_{cd}=\delta_{ad}\delta_{bc}-\delta_{ac}\delta_{bd}$. The last term in T is the excess of the neutral weight over one. A direct sum over all three Cartesian generators plus this one extra term agrees with the completeness evaluation. Neither the absolute neutral masses nor their mixing angle remain in $c_F T$. Do not use the single pole $J$ alone.

In a four-component Dirac convention put $j^\mu_{ij}=\bar\ell_i\gamma^\mu P_R\ell_j,\ P_R=(1+\gamma_5)/2$. Integration of the real vectors yields
$$
 \boxed{\mathcal L_{\rm eff}=-\frac{c_F}{2}
    \sum_{i,j,k,l} T_{ij,kl}^*\, j^\mu_{ij}j_{kl,\mu}.}
$$
The complex conjugation on $T$ converts the Weyl basis to the Dirac right-handed convention. All ordered indices are summed, including the Hermitian conjugate. There is no extra h.c. term in this form. A restricted list of flavour-changing operators with one ordering needs its conjugate. The factor one half is from integrating each real vector. It cancels the two current orderings in an amplitude. The spin-one generators have fixed normalization, since $\operatorname{tr}J_AJ_B=2\delta_{AB}$ for the stated spin one.

Consider the ordered decay $j^-\to i^- k^- l^+$ with parent j distinct from every daughter and $i\le k$, allowing identical daughters among the other labels. Let
$$
 {\cal A}_{ik;l|j}=T_{ij,kl}+T_{kj,il}
 =-2S_{ik}^*S_{jl}+J_{ij}J_{kl}+J_{kj}J_{il},\qquad
 W_{ik;l|j}=\frac{|{\cal A}_{ik;l|j}|^2}{1+\delta_{ik}} .
$$
The Kronecker terms vanish for these decays. For the labelled final momenta the amplitude is $-c_F{\cal A}^*\,(\bar u_i\gamma^\mu P_R u_j)(\bar u_k\gamma_\mu P_R v_l)$, up to a common phase. Interchanging the two negative external legs introduces a Wick minus and a second minus from Fierz exchange of the commuting external spinors. The coefficients therefore add, including when $i=k$. For identical negative daughters ${\cal A}=2T_{ij,il}$ and there is a separate phase-space factor $1/2!$. The net weight in this case is $2|T_{ij,il}|^2$.

After averaging the parent spin, the squared spinor factor is $8(p_j\cdot p_l)(p_i\cdot p_k)$. All linear mass terms drop from the traces at equal chirality. Define $z_a=m_a^2/m_j^2$ using physical kinematic masses, and $\lambda(x,y,z)=(x-y-z)^2-4yz$. Then
$$
 \Phi_{ikl}^{(j)}=12\!\int_{(\sqrt{z_i}+\sqrt{z_k})^2}^{(1-\sqrt{z_l})^2}
 \frac{\sqrt{\lambda(1,s,z_l)\lambda(s,z_i,z_k)}}{s}
 (1+z_l-s)(s-z_i-z_k)\,ds,
$$
$$
 \boxed{\quad \Gamma_{ik;l|j}
 =\frac{c_F^2 m_j^5}{1536\pi^3}\,W_{ik;l|j}\,\Phi_{ikl}^{(j)}
 =\frac{m_j^5}{192\pi^3}\frac{W_{ik;l|j}}{72 n^4}\,\Phi_{ikl}^{(j)} .\quad}
$$
Here s is the invariant of the two negative legs divided by $m_j^2$. The angular integrations are complete. At zero daughter masses $12\int_0^1 s(1-s)^2 ds=1$. With one nonzero squared ratio z the factor is $1-8z+8z^3-z^4-12z^2\ln z$. A check on the convention is that a distinguishable single operator with coefficient $4G_F/\sqrt2$ yields $G_F^2m_j^5/(192\pi^3)$ at zero masses. For $\mu\to3e$ the ratio to that reference is $W_{ee;e|\mu}\Phi/(72G_F^2 n^4)$. No electromagnetic running, photon cuts or dipole amplitudes are included.

The phase integral is symmetric in the daughter masses even for nonzero masses. To exchange l and i, the difference of the two spin products is the contraction of $p_j^\alpha p_k^\beta$ with the antisymmetric tensor $p_{l\alpha}p_{i\beta}-p_{i\alpha}p_{l\beta}$. Integrating the relative direction of the $l,i$ pair at fixed total pair momentum annihilates this tensor. Thus ratios between two assignments of the positive charge to the same three masses cancel $\Phi$ exactly for the fully integrated pure chiral contact.

## 3. Central coefficients and scale-free comparisons

The first two daughters in each row are negative and the third is positive. These are W, with the symmetry factor already included.

| mode | $u,+$ | $t,-$ | $t,+$ |
|---|---:|---:|---:|
| $\mu\to ee\bar e$ | .45139535 | .08298705 | .04077124 |
| $\tau\to ee\bar e$ | 1.43143849 | .65497021 | .52737448 |
| $\tau\to ee\bar\mu$ | .59809811 | .94224279 | .97050285 |
| $\tau\to e\mu\bar e$ | .16174247 | .20000488 | .24466173 |
| $\tau\to e\mu\bar\mu$ | .25739602 | .08598886 | .08488109 |
| $\tau\to\mu\mu\bar e$ | .63969155 | .43760140 | .38811251 |
| $\tau\to\mu\mu\bar\mu$ | .47467382 | .33175793 | .31106567 |

Write $\widehat\Gamma_f=\Gamma_f/(m_j^5\Phi_f)$. For unequal parents a branching fraction must be divided by the parent's lifetime before forming $\widehat\Gamma$ in natural units. The following ratios use the same coefficient normalization.

| observable | $u,+$ | $t,-$ | $t,+$ |
|---|---:|---:|---:|
| $\widehat\Gamma_{\tau\to3e}/\widehat\Gamma_{\mu\to3e}$ | 3.17114 | 7.89244 | 12.93496 |
| $\widehat\Gamma_{\tau\to3\mu}/\widehat\Gamma_{\mu\to3e}$ | 1.05157 | 3.99771 | 7.62954 |
| $\widehat\Gamma_{\tau\to3\mu}/\widehat\Gamma_{\tau\to3e}$ | .33161 | .50652 | .58984 |
| $R=\widehat\Gamma_{\tau\to ee\bar\mu}/\widehat\Gamma_{\tau\to3e}$ | .41783 | 1.43860 | 1.84025 |
| $\Gamma_{\tau\to ee\bar\mu}/\Gamma_{\tau\to e\mu\bar e}$ | 3.69784 | 4.71110 | 3.96671 |
| $\Gamma_{\tau\to\mu\mu\bar e}/\Gamma_{\tau\to e\mu\bar\mu}$ | 2.48524 | 5.08905 | 4.57243 |

The last two ratios cancel the kinematic factor itself. The R test offers more robust axis separation. It requires only a known kinematic correction and no comparison of parent lifetimes. With a bound on $\mu\to3e$, any single row gives a bound on the other channels by multiplying the W ratio, the fifth power of the parent mass ratio, the phase-space ratio and the lifetime ratio. An upper limit on one channel alone cannot rule out a branch when n can be arbitrarily large.

## 4. Outward bounds for the cleanest discriminator

Using the lepton ratio rectangle and the quark enclosures in [the common quark study, §7](../common-quark/README.md#7-after-calibration-do-the-input-ranges-overlap), the following deliberately loose bounds hold. Each row encloses the calculated parameter range. Neither a confidence level nor saturation of an endpoint is implied.

| admitted magnitude | R | $W_{ee;e\mid\mu}$ |
|---|---:|---:|
| $u,+$, [6.170, 6.730] | (0.280, 0.610) | (0.335, 0.650) |
| $t,\pm$, [3.466, 4.831] | (0.650, 5.000) | (0.009, 0.305) |

For a common upper bound $b_\mu$ on the branching fraction, the latter column alone entails
$$
 n>\left[\frac{\tau_\mu m_\mu^5\Phi_{\mu\to3e}\,W_{\rm min}}
 {13824\pi^3 b_\mu}\right]^{1/4}
$$
in natural units, at tree level, absent additional amplitudes. Inputs for a numerical experimental scale are separate.

**How the enclosures were obtained.** For the common allowed component put $a=x^4,\ b=u^4,\ e=q^2,\ h=(y_\mu/y_\tau)^2$ as in two-portal. Use $[0.01630,0.04386]$ for x, $[0.00026729,0.00026835]$ for q and $[0.05631,0.05654]$ for $y_\mu/y_\tau$. These cover every joint solution from the two given branch certificates. Use (3) there to compute the real portal coordinates, reject disjoint magnitude intervals and negative imaginary squares, and retain the positive imaginary root. The other sign gives identical W. Write $U_*=(ab/(eh))^{1/3}$, $G=H/U_*$, $K=eU_* H^{-1}$. The projectors on the tau and electron directions are
$$
 P_\tau=\frac{G+hK-(e+h)I}{(1-e)(1-h)},\qquad
 P_e=\frac{(e/h)G+K-e(1+h)I/h}{(1-e)(1-e/h)} .
$$
This follows by evaluating the right sides on the three eigenvalues $e,h,1$ of G. No unstable inversion is required. In helicity coordinates put $d=(a,b,1)$, $d'=(1,a/b,a)$ and write
$$
 \begin{gathered}
 H=\sum_i d_i r_i r_i^\dagger,\quad a H^{-1}=\sum_i d_i' l_i l_i^\dagger,\\
 r_i=(\sqrt3\bar z_i,(\bar\delta\bar z_i+z_i)/\sqrt3,v_i)^T,\quad
 l_i=((\bar z_i-\delta z_i)/\sqrt3,\sqrt3 z_i,v_i)^T .
 \end{gathered}
$$
For $P_\tau,P_e$ take the columns t and b' with largest diagonal lower bounds, then $\mu'=\overline{t\times b'}$. Their squared norms are respectively their selected projector diagonals $N_t,N_e$ and $N_tN_e$. In the helicity frame J has entries $1,-1,0$ and the symmetric contraction in S swaps the two helicity components. For the unnormalized columns define $T(b',y;b',z)=-S(b',b')^*S(y,z)+J(b',y)J(b',z)$. Then
$$
 R=\frac{|T(b',t;b',\mu')|^2}{N_t |T(b',t;b',b')|^2},\qquad
 W_{ee;e|\mu}=\frac{2|T(b',\mu';b',b')|^2}{N_e^4N_t}.
$$
Recursive subdivision with outward binary64 intervals checks the displayed bounds. Cube roots are rounded outward by verifying the cubes of both endpoints using outward products. The t hull required 90,939 nodes with 45,242 accepted nonempty-or-possible leaves. The u hull required 76,691 nodes with 37,941 such leaves. All other leaves were discarded by feasibility. Each accepted denominator is bounded away from zero. The allowance for uncertainty here is only the quoted input rectangle.

## 5. Experimental scale of the test

The [2026 PDG muon listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-muon.pdf#page=7) reports the [SINDRUM bound](https://doi.org/10.1016/0550-3213(88)90462-2) on $\mu^+\to e^+e^+e^-$ of $10^{-12}$ at 90% confidence. The conjugate coefficients give the same total rate at tree level. For an illustration use the massless Fermi width convention of [Kuno and Okada, Eqs. (61), (116)–(117)](https://arxiv.org/pdf/hep-ph/9909265) and $G_F=1.1663785\times10^{-5}$ GeV$^{-2}$ from the [PDG constants table](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-phys-constants.pdf). Setting the electron mass to zero in this estimate gives
$$
 n_{\rm scale}=\left(\frac{W_{ee;e|\mu}}{72G_F^2\,10^{-12}}\right)^{1/4} .
$$
For the central $u,+$, $t,-$, $t,+$ coefficients this gives **82.4, 54.0 and 45.2 TeV** respectively. With only the lower bounds in §4 the corresponding scales are 76.5 TeV for the up class and 31.0 TeV for either top class. These numbers refer to the symmetry-breaking parameter $n$. An individual vector mass also depends on the gauge couplings and mixing.

The experimental listing flags a constant matrix element. The chiral contact term has a definite differential distribution. Without the appropriate detector response these numbers illustrate sensitivity and cannot be assigned a model-specific confidence level. Radiative corrections, the measured muon lifetime or its corrected theoretical width, and any extra amplitudes must be treated consistently. In particular a Fermi-width correction must not be added twice.

The [tau listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-tau.pdf#page=74) reports individual observed limits of $2.5\times10^{-8}$ for three electrons and $1.5\times10^{-8}$ for two negative electrons and a positive muon at 90% confidence. See the [Belle II electron-mode search](https://arxiv.org/pdf/2507.18236#page=16) and [earlier Belle measurement](https://arxiv.org/abs/1001.3221). Dividing two upper limits gives no bound on $R$. At central values an upper limit on the muon rate instead propagates to a given tau channel $f$ in the same model through
$$
 \frac{\mathrm{Br}(\tau\to f)}{\mathrm{Br}(\mu\to3e)}
 =\frac{\tau_\tau}{\tau_\mu}\left(\frac{m_\tau}{m_\mu}\right)^5
   \frac{\Phi_f}{\Phi_{\mu\to3e}}
   \frac{W_f}{W_{ee;e|\mu}} .
$$
Such a relation is conditional on the same operator dominating the two decays. It offers an independent test if one rate is measured and another is bounded.

## 6. Reproduction and limits

The [central calculation](currents.cc) constructs normalized Cartesian eigenvectors. The [interval calculation](enclosures.cc) uses helicity projectors and the arithmetic from [the common quark bound](../common-quark/bounds.cpp). Build both from this directory in a checkout containing those sources.

~~~sh
out=$(mktemp -d)
g++ -std=c++17 -O3 currents.cc -o "$out/currents"
g++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off enclosures.cc -o "$out/enclosures"
"$out/currents"
"$out/enclosures"
~~~

The [central values](currents.txt) and [enclosures](enclosures.txt) use a shared normalization. The short-distance map was inferred from a high-scale benchmark. An experimental application must evolve the charged-lepton rotations and four-fermion coefficients, account for nonuniversal matching, possible additional interactions and experimental definitions of radiation. The interval gap separating the two axis assignments is a tree-level prediction with the specified currents. Unrestricted new operators can close that gap.
