# Two breaking sectors for the charged meson and lepton pairs

**Research note · 12 December 2026**

AI-assisted calculation following the December 2026 *Flavor–Color Kähler Cosets* discussion and [the two-sector question](https://github.com/arivero/physres2/issues/6).

Can a negatively charged scalar in the left chiral field of a muon pair decay to a **positive-helicity** muon without a large scalar mixing? Yes, in a rigid effective theory with two supersymmetry-breaking sectors and a discrete exchange symmetry. The symmetry cancels the physical mixing while leaving an interaction with the orthogonal massless fermion. A second decay tests the construction.

## Results at a glance

Let $f_\pm$ be the two exotic pion rates divided by the inclusive pion muonic width, with signs referring to the helicity of $\mu^-$. Assign $\pi^-$ and $D_s^-$ to the two scalar fields of one charged Dirac pair. For pointlike couplings and massless invisible fermions distinct from neutrinos we obtain
$$
 \frac{\Gamma(D_s^-\to\mu^-+\mathrm{invisible})_{\rm exotic}}
 {\Gamma_{D_s}^{\rm tot}}=319.604\,f_-+0.00148101\,f_+ .
$$
The first coefficient is the [one-sector transfer](#one-sector-helicity-test). The second follows from a holomorphic bilinear with exactly zero net scalar mixing. One exchange symmetry fixes which contribution has each helicity.

For a **complete** unit-normalized assignment of six charged mesons to three Dirac leptons, the charged $B$ lifetime alone requires $\sqrt F\ge 3.3467$ TeV for the true Goldstino. No unitary mixing of the six states can evade this bound. A stronger illustrative comparison with measured leptonic modes requires an acceptance assumption.

For the other fermion we test one coupling law inherited from the [Koide-preserving inverse translation](../fixed-meson/README.md), $g_i/g_\mu=(m_i/m_\mu)^2$. When $\pi,D_s$ are kept as the muon pair, the remaining lifetimes allow at most $f_+=0.03770$ over the six discrete assignments. Including the specified leptonic channel budgets reduces the ceiling to $0.000454$. Continuous rotations relax the two ceilings to about $0.04076$ and $0.000717$. These are feasibility limits of a model using central inputs, with no Standard Model subtraction.

The calculation does not identify a new pion decay. It needs a symmetry in the effective sector that ordinary weak transitions would break. The on-shell overlaps, their flavour dependence and the size of that breaking are physical questions.

<!-- page -->

# 1 · An exchange symmetry for the soft terms

Use two neutral chiral fields $X_1,X_2$, a charged pair $L,R$ of charges $-1,+1$ and
$$
 X_\parallel=(X_1+X_2)/\sqrt2,\qquad
 X_\perp=(X_2-X_1)/\sqrt2 .
$$
Take global supersymmetry. Impose a $\mathbb Z_4^R$ transformation with $\theta\mapsto i\theta$, $X_1\mapsto-X_2$, $X_2\mapsto-X_1$, $L\mapsto L$, $R\mapsto-R$. The superpotential changes sign. In particular $X_\parallel$ is odd and $X_\perp$ even. Use a vacuum with zero charged expectation values, $F_1=F_2=F/\sqrt2$ real and positive, and vanishing singlet scalars. At the order needed an explicit local model is
$$
 \begin{aligned}
 W&=-F X_\parallel+(m-gX_\perp)LR,\\
 K&=\sum_{a=1,2}\left(|X_a|^2-\frac{|X_a|^4}{\Lambda_X^2}\right)
   + |L|^2+|R|^2\\
 &\quad-\frac{|X_1|^2+|X_2|^2}{F^2}
              (D_L|L|^2+D_R|R|^2).
 \end{aligned}
$$
$F$ has mass dimension two, $D_L,D_R$ have dimension two and $g$ is dimensionless. The singlet scalar squared masses are $2F^2/\Lambda_X^2$. The charged squared masses are $m^2+D_L$ and $m^2+D_R$. Positive values give a local minimum with canonical metric at the origin. A negative $D$ is allowed if the total remains positive. This example specifies a local expansion only.

## Mass of the invisible fermions

The true Goldstino $G=\psi_\parallel$ is massless in the rigid theory. We take **$m_\zeta=0$** for the orthogonal $\zeta=\psi_\perp$. The displayed quadratic action gives this directly. Their $R$ phases are $i,-i$, respectively. Both Majorana masses are forbidden. A mixed mass respects the discrete symmetry but would gap the true Goldstino. The argument assumes the two neutral modes are the only ones available to pair at low energy, that the symmetry survives and that the breaking direction is stationary. A shift in the even singlet background can be absorbed in $m$.

This construction uses the two-sector rotation of [Cheung, Nomura and Thaler, §§III, VI](https://arxiv.org/pdf/1002.1967#page=7). Their sequestered supergravity calculation gives a mass $2m_{3/2}$ under its assumptions. The rigid construction here has no gravitino. Couplings to other light fields, explicit symmetry breaking or gravity require a new mass calculation.

<!-- page -->

# 2 · Two helicities from one pair

Take real parameters and the charge-minus basis $(L,R^*)$. Set $D_L=M_\pi^2-m^2$, $D_R=M_{D_s}^2-m^2$ with $m=m_\mu$. The two soft matrices are
$$
 \Delta_1=\tfrac12\left[\operatorname{diag}(D_L,D_R)-Fg\,\sigma_1\right],
 \qquad
 \Delta_2=\tfrac12\left[\operatorname{diag}(D_L,D_R)+Fg\,\sigma_1\right].
$$
Their sum enters the scalar Hessian. The difference enters the orthogonal coupling. The two one-fermion vertices, up to external phases, are
$$
 H_G=(\Delta_1+\Delta_2)/F=\operatorname{diag}(D_L,D_R)/F,\qquad
 H_\zeta=(\Delta_2-\Delta_1)/F=g\,\sigma_1 .
$$
No additional mixing angle may be chosen while keeping this scalar Hessian. The exchange symmetry permits the orthogonal bilinear and forbids a net scalar bilinear in the vacuum. It does not fix $g$ or either diagonal mass.

## Four partial rates

At rest the two outgoing helicities of a spin-zero decay are equal relative to their respective momenta. With a massless invisible fermion the two chiral vertices in a column give opposite muon helicities. Define
$$
 J(M,m)=\frac{M}{16\pi}(1-m^2/M^2)^2.
$$
After division by $J$ the rates are
$$
 \begin{array}{c|cc}
     & \mu^-_{-} & \mu^-_{+}\\ \hline
 \pi^- & D_L^2/F^2\ (G) & g^2\ (\zeta)\\
 D_s^- & g^2\ (\zeta) & D_R^2/F^2\ (G).
 \end{array}
$$
The final states are orthogonal. Their inclusive partial rates add. This applies to new invisible species distinct from the ordinary antineutrino. Identifying either with the same neutrino state requires amplitude interference and a consistent weak current.

Normalize the first row to $\Gamma_\pi^\mu=2.52806\times10^{-17}$ GeV. Then $\sqrt F=192.893\, f_-^{-1/4}$ GeV and $|g|=2.23508\times10^{-7}\sqrt{f_+}$. In units of the total $D_s$ width the positive and negative helicity rates respectively are
$$
 A f_-=319.604 f_-,\qquad B f_+=0.00148101 f_+.
$$
The first scales as the fifth power of the parent mass before the threshold factor. The second scales as the first power. Both normalizations follow from $J$. Neither uses a fitted $D_s$ overlap.

<!-- page -->

# 3 · Interference, recoil and the second mass

For the **exotic sample** let $P=(\Gamma_+-\Gamma_-)/(\Gamma_++\Gamma_-)$. Eliminating the two strengths gives
$$
 \boxed{\frac{1+P_\pi}{1-P_\pi}
        \frac{1+P_{D_s}}{1-P_{D_s}}
   =\frac AB=\left(\frac{D_R}{D_L}\right)^2
   =215800.74\ldots .}
$$
In particular $P_{D_s}<0$ requires $P_\pi>0.99999073$ with both channels present. This product is a prediction additional to the pion calibration. The polarization of an inclusive sample containing Standard Model events is different.

## Form factors

For an on-shell scalar of mass $M$ the recoil momentum is $(M^2-m^2)/(2M)$, giving $29.792$ and $981.339$ MeV respectively. Both invisible momenta have invariant square zero. The transitions involve different initial poles. A single function of the emitted invariant square would not distinguish them.

Let $a_H,b_H$ multiply the two vertices for parent $H$, including its residue. Replace $A$ by $A|a_{D_s}/a_\pi|^2$ and $B$ by $B|b_{D_s}/b_\pi|^2$. The same replacements apply to the polarization product. A common parent-dependent multiplier for both vertices cancels in $A/B$. The lifetime test still depends on it. Independent form factors can remove both predictions. A physical calculation would need both on-shell three-point functions at the stated kinematics.

## A small mass for the orthogonal state

Retain a purely chiral local vertex but give $\zeta$ mass $r<M-m$. Write $D=M^2-m^2-r^2$, $\lambda=D^2-4m^2r^2$. The spin sum gives $|g|^2D$ and the helicity difference in magnitude is $|g|^2\sqrt\lambda$. Two-body phase space gives
$$
 \Gamma_\zeta=\frac{|g|^2 D\sqrt\lambda}{16\pi M^3},\qquad
 |P_\zeta|=\frac{\sqrt\lambda}{D}.
$$
Thus the pure orthogonal pion channel needs $r<5.532$ MeV for polarization above $0.99$ and $r<1.759$ MeV for polarization above $0.999$. These numbers describe the chiral amplitude before the negative-helicity true mode is added. A nonzero $r$ also shifts the muon energy, so the experimental selection must be checked anew.

## Where the symmetry must break

The two negative-charge scalar fields have opposite discrete phases. They cannot both decay to the same ordinary $\mu^-\bar\nu_\mu$ state through an exactly invariant interaction with fixed external charges. The exchange symmetry is a selection rule of the isolated sector. Matching weak interactions requires breaking it or changing the state content.

<!-- page -->

# 4 · From the inverse mass to three decay rates

The [fixed-meson construction](../fixed-meson/README.md) produces a common shift of inverse masses. Put this dependence on the **orthogonal** field.
$$
 W_{\rm vis}=\sum_i \frac{m_i}{1+m_i X_\perp/\Omega^2} L_i R_i,\qquad
 \boxed{g_i=m_i^2/\Omega^2.}
$$
It has the required discrete $R$ charge two. The two chiral fields of each pair have opposite conserved family labels in this local model. Use aligned, canonically normalized couplings. These labels require a separate interpretation when comparing with hadronic flavours. Additional contractions or nonuniversal kinetic terms can change the law.

Because $F_\perp=0$, the fourth power of the Koide amplitude $m_i=q_i^2$ appears in the invisible vertex while cancelling from the scalar mixing. The two diagonal soft entries of each pair remain independent. This is a decay test of the inverse-mass mechanism. It does not predict Koide for the six assigned scalar poles. The control $g_i=g_\mu$ uses one different source and identical pion calibration.

## Predict a channel before testing its budget

For each assigned charged pseudoscalar $H$ and lepton $\ell$ let $J_{H\ell}=J(M_H,m_\ell)$ if the meson is heavier. For $K$ paired with $\tau$ use $J_{K\tau}=J(m_\tau,M_K)/2$. The parent is now the tau and the factor $1/2$ averages its spin. Write $\tau_p$ for the lifetime of the parent, $\Delta_{H\ell}=M_H^2-m_\ell^2$. Then the predicted fraction of the parent width is
$$
 \begin{aligned}
 {\cal B}^{\rm exotic}_{H\ell}&=A_{H\ell} f_-+B_{H\ell} f_+,\\
 C_{H\ell}&=\frac{J_{H\ell}}{J_{\pi\mu}}\frac{\Gamma_\pi^\mu\tau_p}{\hbar},\\
 A_{H\ell}&=C_{H\ell}\left(\frac{\Delta_{H\ell}}{\Delta_{\pi\mu}}\right)^2,\quad
 B_{H\ell}=C_{H\ell}\left(\frac{m_\ell}{m_\mu}\right)^4 .
 \end{aligned}
$$
Use $B_{H\ell}=C_{H\ell}$ in the control. The tau factor in the squared-amplitude law is about $8.00\times10^4$. This is why the cutoff from $D\to\tau+\mathrm{invisible}$ can be strong despite its small phase space. For $B\to e+\mathrm{invisible}$ the true Goldstino couples through an exceptionally large mass-squared difference while the orthogonal channel is suppressed.

The [comparison protocol](test.md) fixes the assignments and two budgets. The experimental numbers were available already. This is a transfer to other channels using the same two strengths, with no claim of a blind discovery.

<!-- page -->

# 5 · Width budgets and the measured inputs

Use the [2026 meson tables](https://pdg.lbl.gov/2026/tables/rpp2026-sum-mesons.pdf), [lepton tables](https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf) and [review 71](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-pseudoscalar-meson-decay-cons.pdf). The following rates are the central branching fractions into the indicated lepton and missing energy. The three columns also include four published 90% upper limits marked $<$. For $K,\tau$ the entry is the crossed decay.

| Particle | Mass (MeV) | Lifetime (ps) | $e$ | $\mu$ | $\tau$ |
|:-----------|------------:|----------:|---------:|---------:|---------:|
| $\pi^\pm$ | 139.57039 | 26033 | — | 0.9998770 | — |
| $K^\pm$ | 493.677 | 12380 | $1.582\,10^{-5}$ | 0.6356 | 0.00697 |
| $D^\pm$ | 1869.66 | 1.033 | $<9.7\,10^{-7}$ | $4.02\,10^{-4}$ | $9.9\,10^{-4}$ |
| $D_s^\pm$ | 1968.35 | 0.5012 | $<8.3\,10^{-5}$ | 0.00537 | 0.0539 |
| $B^\pm$ | 5279.41 | 1.637 | $<9.8\,10^{-7}$ | $<8.6\,10^{-7}$ | $1.12\,10^{-4}$ |
| $B_c^\pm$ | 6274.47 | 0.510 | — | — | — |
| $\tau$ | 1776.93 | 0.2903 | — | — | — |

The electron and muon masses are $0.51099895069$ and $105.6583755$ MeV. We use $\hbar=6.582119569\times10^{-25}$ GeV s. In the meson summary the relevant pages are 1, 25, 27, 39, 41, 68, 70, 82, 88 and 148. In the lepton summary use pp. 1–3. The pion normalization includes photons. The model widths here are leading two-body rates.

## Two comparisons

**Lifetime budget.** Require that the new modes of each parent together consume at most its measured total width. Any omitted final state uses additional room. The pion normalization also gives $f_-+f_+\le1$ if the exotic events belong to the inclusive muonic sample.

**Channel budget.** Require in addition that each mode fit inside the whole tabulated channel or limit, without subtracting the Standard Model. Leave the $B_c$ channels at their combined lifetime constraint. These inequalities assume that the states are experimentally counted with the same acceptance. The missing mass, recoil, muon helicity, tau spin analysis and radiative cuts all matter. Measured central values are not upper confidence limits. Combining them with published limits produces no joint confidence level. The exercise deliberately overallocates measured rates to the new channels under its assumptions.

The measured weak rates and the scalar assignments also involve flavour quantum numbers beyond charge. Treating them as one set of particles is a hypothesis tested here, independent of the assignment in the confining construction.

<!-- page -->

# 6 · All 30 discrete assignments

Fix $\pi$ in the left muon field. Choose the other muon state in five ways and the two tau states in six ways. The remaining two are the electron pair. Orientations inside the last two pairs do not affect spin-summed rates. Each row gives the two **axis intercepts** of the allowed polygon. Using both maxima simultaneously is generally impossible. For each channel keep the full inequality $A f_-+ B f_+\le b_{\rm budget}$.

| Other $\mu$ | $\tau$ pair | Lifetime $f_-$ | Lifetime $f_+$ | Channel $f_-$ | Channel $f_+$ |
|:---|:------|------:|------:|------:|------:|
| $K$ | $D,D_s$ | $6.82\,10^{-6}$ | 0.1190 | $6.69\,10^{-12}$ | $4.54\,10^{-4}$ |
| $D_s$ | $K,D$ | $6.82\,10^{-6}$ | 0.03769 | $6.69\,10^{-12}$ | $2.63\,10^{-4}$ |
| $D_s$ | $K,B$ | $9.24\,10^{-6}$ | 0.001218 | $1.24\,10^{-9}$ | $1.36\,10^{-7}$ |
| $D_s$ | $K,B_c$ | $6.82\,10^{-6}$ | 0.003058 | $6.69\,10^{-12}$ | $2.63\,10^{-4}$ |
| $D_s$ | $D,B$ | $9.24\,10^{-6}$ | 0.001218 | $1.24\,10^{-9}$ | $1.36\,10^{-7}$ |
| $D_s$ | $D,B_c$ | $6.82\,10^{-6}$ | 0.003058 | $6.69\,10^{-12}$ | $4.54\,10^{-4}$ |
| $D_s$ | $B,B_c$ | $1.10\,10^{-5}$ | 0.001218 | $1.24\,10^{-9}$ | $1.36\,10^{-7}$ |

The first row is the [historical pairing](../../sources/folding_pattern.tex). Its true rate is limited by $B\to e$ and its orthogonal rate by $K\to\mu$ for lifetimes or $D\to\tau$ for channels. In the six $D_s$ rows it is the **rest** of the spectrum that lowers the positive-helicity ceiling. The $D_s$ lifetime by itself would permit $f_+=1$ for small $f_-$.

## Weakest ceilings and the control coupling

Over all 30 assignments the lifetime axis intercepts reach $1.10353\times10^{-5}$ and $0.245095$ separately. With channel budgets the corresponding maxima are $1.23595\times10^{-9}$ and $0.00305809$. The largest positive-helicity intercept with the channel budgets uses $D_s,B_c$ in the tau pair. There are two tied assignments.

For $g_i=g_\mu$ the coefficient $A$ stays fixed. The $f_+$ ceiling over the 30 assignments is now one for lifetimes and $0.010916$ for channels. Restricting to the six $D_s$ muon assignments gives one and $0.00033263$. Different electron and tau transfers distinguish the laws even if the $\pi,D_s$ data agree. In particular the $D\to\tau$ coefficient of $f_+$ is $2.18295$ for inverse translation and $2.72885\times10^{-5}$ for the control. The comparison assumes the same on-shell normalization across flavours.

<!-- page -->

# 7 · A bound for arbitrary mixing

Suppose the six charge-minus scalars are the complete partner space, with canonical normalization and no dark component in the three Dirac leptons. Rotate to the six scalar poles with a unitary $U$. Put
$$
 w_{Hi}=|U_{H,L_i}|^2+|U_{H,R_i^*}|^2,\qquad
 \sum_i w_{Hi}=1,\qquad \sum_H w_{Hi}=2 .
$$
For the true Goldstino the soft matrix is the difference of the physical scalar matrix and the repeated fermion squared masses. Acting on the eigenvector of $H$ and then projecting on family $i$ gives $(M_H^2-m_i^2)$ times that projection. The two helicities are orthogonal. Thus the channel's true rate is multiplied by exactly $w_{Hi}$. This result allows arbitrary left-right mixing and any number of sectors whose true Goldstino has that coupling.

Let $f_0=(192.8925864\ {\rm GeV}/\sqrt F)^4$, the true mode's reference pion fraction for unit muon weight. It equals $f_-$ in the original assignment. For a general mixing even the total true pion contribution to the muon channel is at most $f_0$. Positivity of the other modes yields
$$
 1\ge f_0\sum_i w_{Bi} A_{Bi}\ge f_0\min_i A_{Bi}
   =90618.2\, f_0 .
$$
Thus **$\sqrt F\ge 3346.72$ GeV** to the indicated precision. A pure tau assignment for $B$ realizes the weakest lifetime condition. With the channel budgets $c_{Bi}$ one can sum the three inequalities $w_{Bi} f_0\le c_{Bi}/A_{Bi}$ to get
$$
 f_0\le \sum_i\frac{c_{Bi}}{A_{Bi}}=1.24852\times10^{-9},\quad
 \sqrt F\gtrsim 32.45\ {\rm TeV}.
$$
The second number carries the channel assumptions of §5. It is also attainable in the stated budget problem with the orthogonal coupling turned off. Choose the three weights proportional to $c_{Bi}/A_{Bi}$ and complete that unit row to an orthogonal matrix as in [mixing.py](mixing.py). The program checks all remaining budgets.

## Why the completeness premise matters

A component outside the partner space can reduce the sum of weights below one. Vertex form factors can multiply the individual terms. Distinct additional final states alone cannot cancel a true positive partial width. The identified $B$ row, its full overlap and the source normalization are decisive assumptions. If a form factor reduces the entire $B$ amplitude by a factor $a$, the bound inferred from this row on $\sqrt F$ scales as $\sqrt{|a|}$.

<!-- page -->

# 8 · Mixing with the discrete symmetry intact

Retain the two unmixed three-dimensional charge sectors of §1, but allow independent rotations between families within each. This relaxes the separate family numbers. Use block-diagonal soft mass matrices in §1 and keep the orthogonal vertex diagonal between opposite sectors in the fermion mass basis. The true and orthogonal contributions to channel $Hi$ then have the same weight $w_{Hi}$. Keep the pion a pure left muon state. In the fixed-$D_s$ comparison also keep $D_s$ pure right muon.

The tau column supplies one unit of squared norm to each block. Let $r_H$ be the tau budget divided by $B_{H\tau}$. For any split of the remaining mesons into rows $\mathcal L,\mathcal R$ of the two blocks after removing the fixed states,
$$
 f_+\le \min\left(\sum_{H\in\mathcal L}r_H,\sum_{H\in\mathcal R}r_H\right).
$$
This follows by summing $w_{H\tau}f_+\le r_H$. Maximize over the possible splits for an upper bound. An arbitrary array of nonnegative weights need not come from two unitaries. The lower values below come from explicit orthogonal matrices with **all** budgets imposed.

| Fixed muon states | Budget | Attainable $f_+$ | Upper bound |
|:---------------------|:----------------|--------------:|--------------:|
| $\pi$ | Lifetime | 0.285838 | 0.285847 |
| $\pi$ | Channel | 0.00377432 | 0.00377433 |
| $\pi,D_s$ | Lifetime | 0.04075168 | 0.04075169 |
| $\pi,D_s$ | Channel | 0.00071623 | 0.00071624 |

These limits are axis intercepts at $f_-=0$, understood as a limiting rate problem. For example, with $D_s$ fixed, assign the left block to $\pi,K,D$ and the right to $D_s,B_c,B$. Put the right tau state entirely in $B_c$. Split the left tau weight between $K,D$ in proportion to $r_K,r_D$ and complete by a two-dimensional rotation for the electron. This approaches the channel ceiling $r_K+r_D$ with the crossed tau channel included.

## An additional two-state check

For a Hermitian soft tensor $H$ let the pion and $D_s$ vectors be $(c,s),(-s,c)$ in real phase conventions with $c,s\ge0$. If $u=H(c,s)^t$ and $v=H(-s,c)^t$, Hermiticity gives $|(-s,c)u|=|(c,s)v|$. Hence
$$
 \|v\|\ge\big|c\,|u_R|-s\,|u_L|\big|.
$$
The same inequality holds for the norms of the amplitudes over several orthogonal massless modes by the reverse triangle inequality. Divide each partial rate by its own $J$ first. At zero mixing the right-handed pion amplitude and left-handed $D_s$ amplitude have equal modulus in every such tensor. A finite recoil-dependent form factor need not respect this equality.

<!-- page -->

# 9 · A solution and the price of breaking the exchange

Choose $\pi,D_s$ for the muon, $K,D$ for the tau and $B,B_c$ for the electron. Take illustrative $f_+=10^{-5}$ and $f_-=10^{-14}$. These are two inputs, with no further overlap or strength fitted. The model requires $\sqrt F=610.0$ TeV and $g_\mu=7.068\times10^{-10}$. The inverse translation scale is $\Omega=3.97$ TeV. It controls a coupling, separately from the supersymmetry-breaking scale.

| Channel | True fraction of parent width | Orthogonal fraction |
|:--------------------------|----------------:|--------------:|
| $\tau\to K$ | $4.07\,10^{-13}$ | $2.65\,10^{-4}$ |
| $D\to\tau$ | $4.51\,10^{-16}$ | $2.18\,10^{-5}$ |
| $D_s\to\mu$ | $3.20\,10^{-12}$ | $1.48\,10^{-8}$ |
| $B\to e$ | $1.47\,10^{-9}$ | $7.14\,10^{-17}$ |
| $B_c\to e$ | $1.08\,10^{-9}$ | $2.64\,10^{-17}$ |

The example predicts $P_\pi=0.999999998$ and $P_{D_s}=-0.9995685$ in the exotic samples. The largest fraction of a channel budget consumed is about $3.81\%$, from the crossed tau decay. This comparison allocates the entire measured rate to the budget. A precision comparison would include the ordinary amplitude prediction and the experimental covariance.

## A stability test on the exchange

Each individual muon-sector mixing term has magnitude $F|g_\mu|/2=131.49$ GeV$^2$. If exchange breaking leaves a net entry $\delta Fg_i$ in a diagonal family block, keeping the same scalar eigenvalues requires
$$
 |\delta|\le\frac{|M_{i,1}^2-M_{i,2}^2|}{2F|g_i|}.
$$
For this example the maximum is $0.0073293$ for the muon pair and $2.1861\times10^{-5}$ for the tau pair. Equivalently a residual measured **relative to one of the opposing terms** must be below $0.014659$ and $4.373\times10^{-5}$ respectively. These are necessary spectral conditions even allowing readjustment of the diagonal entries. The discrete symmetry enforces exact cancellation in the isolated model. Its breaking by the weak embedding and the absence of independent orthogonal couplings are the remaining physical tests.

<!-- page -->

# 10 · A rate lock for any number of sectors

**Added 16 December 2026 for [issue 6](https://github.com/arivero/physres2/issues/6). Unreviewed.**

Let sectors $i=1,\dots,N$ have F-terms $F_i\ne0$, which may be complex. Let their Hermitian soft tensors $\Delta_i$ act in the charge-minus basis $(L,R^{\ast})$. Sector $i$ couples its own fermion $\psi_i$ through $\Delta_i/F_i$, with unit on-shell form factors. Let the invisible mass eigenstates be $\eta_a=\sum_iU_{ai}\psi_i$ with $U$ unitary, all massless and distinct from neutrinos. Keep $\pi^-=L$ and $D_s^-=R^{\ast}$ unmixed. The amplitude for parent $y$ to emit helicity component $j$ with $\eta_a$ is the component $j$ of $H^ay$, where

$$
 H^a=\sum_iU_{ai}\Delta_i/F_i .
$$

Unitarity and the equal moduli of the two off-diagonal entries of each Hermitian $\Delta_i$ give

$$
 \sum_a|H^a_{21}|^2=\sum_i\frac{|(\Delta_i)_{21}|^2}{|F_i|^2}
 =\sum_i\frac{|(\Delta_i)_{12}|^2}{|F_i|^2}=\sum_a|H^a_{12}|^2 .
$$

With $J$ of §2, this means

$$
 \boxed{\frac{\Gamma(\pi^-\to\mu^-_{+}+{\rm inv})}{J(M_\pi,m_\mu)}
 =\frac{\Gamma(D_s^-\to\mu^-_{-}+{\rm inv})}{J(M_{D_s},m_\mu)},\qquad
 \frac{\Gamma(D_s^-\to\mu^-_{-}+{\rm inv})}{\Gamma_{D_s}^{\rm tot}}=0.00148101\thinspace f_+ .}
$$

The coefficient is $B$ of §2. This is the content of the two-state check of §8, now summed over all massless modes. The sum needs neither the exchange symmetry nor real F-terms.

**Answer to the issue.**

- In the exchange-symmetric model of §§1–2, two sectors separate the positive-helicity pion rate from the true-Goldstino $D_s$ rate. The coefficients are $0.00148101$ for $f_+$ and $319.604$ for $f_-$. The $D_s$ lifetime alone therefore allows $f_+$ up to one, against $f\le0.00313$ for a single sector at equal overlaps.
- $P_\pi+P_{D_s}=0$ is replaced by the polarization product of §3, which holds in the exchange-symmetric model.
- No choice of sectors, mixings or phases separates the positive-helicity pion rate from the negative-helicity $D_s$ rate. The rate lock above ties them.

**Status of the evidence.** $f_+$ and $f_-$ are free strengths, so the existence of an allowed region is support for the construction. The parameter-free consequences are the rate lock and the polarization product. Present data cannot fail them: the lock gives at most $0.00148$ of the $D_s$ width, below the whole $D_s\to\mu\nu$ budget $0.00537$.

**Escapes.** The lock fails for each of the following:

- a massive invisible mode, for which the two phase-space factors differ (§3);
- scalar mixing of $\pi$ and $D_s$, where §8 gives only an inequality;
- different on-shell form factors at the recoil momenta $29.792$ and $981.339$ MeV;
- vertices beyond the soft tensors;
- an invisible state identified with the ordinary antineutrino, which interferes with the weak amplitude.

**Frozen inputs.** The 30 May 2026 release of pdghist (`data/decay_inputs/2026.yaml`) agrees with §5 on the pion, kaon, $B^\pm$ and lepton masses and lifetimes. We take $D$, $D_s$ and $B_c$ inputs from the 2026 summary tables in §5. These inputs reproduce $\Gamma_\pi^\mu=2.52806\times10^{-17}$ GeV, $B=0.00148101$, $A=319.604$ and $(D_R/D_L)^2=215800.74$. The $B$ lifetime gives $\sqrt F\ge3346.72$ GeV with $A_{B\tau}=90618.2$. The $\tau\to K$ ceiling is $f_+\le0.0376936$.

**Open.** A measurement of the helicity-resolved rates of $\pi\to\mu$ and $D_s\to\mu$ with missing energy would test the lock. Each $D_s$ limit on a negative-helicity exotic fraction transfers to the pion through $f_+=\mathcal B/0.00148101$. Exchange breaking by the weak embedding (§3) and the on-shell form factors remain open.

<!-- page -->

## One-sector helicity test

In the one-sector limit let $f$ denote the exotic pion width divided by the inclusive muonic width and $a_M$ the overlap in the on-shell coupling. The [metastable SQCD example](https://github.com/arivero/physres2/issues/1) leaves these overlaps open. Allowing the exotic decay to exhaust the entire $D_s$ width gives
$$
 f\,|a_{D_s}/a_\pi|^2\le 0.00313,\qquad
 \sqrt{|F|}/\sqrt{|a_\pi|}=192.89\, f^{-1/4}\ {\rm GeV}.
$$
The overlap bound $0.056$ assumes pion saturation ($f=1$). The scales 610 and 1085 GeV illustrate fractions of 1% and 0.1%. A confidence limit would require measured polarization or missing energy, acceptance and radiative corrections. Form factors at the two recoil momenta enter the overlap ratio.

For a two-body spin-zero decay at rest the outgoing helicities, each referred to its own momentum, are equal. The left-chiral diagonal scalar partner of the muon creates a negative-helicity Goldstino and a negative-helicity $\mu^-$. The SM $\pi^-\to\mu^-\bar\nu_\mu$ produces a positive-helicity muon in the massless-neutrino limit. A holomorphic soft bilinear can produce the other helicity. It also mixes the scalars.

To see the constraint, take canonical chiral fields $\Phi_-,\Phi_+$, one supersymmetric Dirac mass $m$, one breaking sector and zero additional momentum-dependent vertices. In the charge-minus scalar basis $(\phi_-,\phi_+^*)$, write the mass-squared matrix as $H=m^2 I+\Delta$. The soft spurion inserts the matrix $\Delta/F$ into the one-Goldstino couplings, up to conjugations and field phases. For a normalized eigenvector $u_i$ of $H$, its two coupling magnitudes are $(M_i^2-m^2)|u_{ij}|/|F|$. The diagonal and off-diagonal soft terms must both be rotated. Orthogonality of the massless Goldstino helicities gives
$$
 \frac{\Gamma_{i,+}}{\Gamma_{i,+}+\Gamma_{i,-}}=|u_{i2}|^2,\qquad
 P_i=|u_{i2}|^2-|u_{i1}|^2 .
$$
Here $+$ refers to the positive helicity of the negative muon. The two eigenstates have $P_1+P_2=0$ and the same reduced total Goldstino width $\Gamma_i/[M_i^5(1-m^2/M_i^2)^4]$. This is an observable second consequence of a complete two-field assignment. Extra fermions, a second breaking sector, or nonuniversal matrix elements change it.

In $W=(B_{\rm soft}/F) X\Phi_-\Phi_+$ the physical soft mixing $B_{\rm soft}$ has units GeV$^2$, and the vertex $g=B_{\rm soft}/F$ is dimensionless. A standalone Yukawa width is $|g|^2M(1-m^2/M^2)^2/(16\pi)$. Saturating the pion rate would give $|g|=2.2351\times10^{-7}$. Multiplying by the separately inferred unit-overlap saturation scale $|F|=(192.89\ {\rm GeV})^2$ necessarily reproduces $M_\pi^2-m_\mu^2=0.0083162$ GeV$^2$ by the two rate formulas. This is one shared calibration. If used as the off-diagonal entry between pion and $D_s$ eigenmasses, $|\sin2\theta|=2|B_{\rm soft}|/(M_{D_s}^2-M_\pi^2)$ gives a small angle $0.00216$. For a mostly $\phi_-$ light eigenstate the positive-helicity fraction is then only $\sin^2\theta$. A bound from a particular strong $D_s$ decay would additionally need its matrix element and phase.

The proposed helicity and width comparison comes from §6 of the December 2026 *Flavor–Color Kähler Cosets* manuscript by the Carbon–Neon–Fable–Astra Collaboration. The two-eigenstate calculation keeps the soft mixing, both helicity amplitudes and the total-rate normalization in the same model.

[Goldstino decay formula, §9.5](https://arxiv.org/abs/hep-ph/9709356) · [PDG leptonic rates](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-pseudoscalar-meson-decay-cons.pdf) · [2026 $D_s$ listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-Ds-plus-minus.pdf) · [Reproduce the numbers](../../calculations/goldstino_width_transfer.py)

**Reproduction.** Run [widths.py](widths.py) with Python 3 and the optional flag `--all` to print all assignments for both flavour laws. Run [mixing.py](mixing.py) with NumPy for the rotated vertices, helicities, finite-mass tests and orthogonal witnesses. [build.sh](build.sh) uses Pandoc and XeLaTeX to rebuild the [PDF](goldstino-pairs.pdf).
