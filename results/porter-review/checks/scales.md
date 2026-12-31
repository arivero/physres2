# Tests of mass scales, phases and sources

[Review](../README.md) · [Shape calculations](shapes.py) · [Additional checks](controls.py)

## Running and matching

For K13, K28–32, K39, K45, K72, K88, K103, K130, K165, K170, K179, K184, K217, K246 and the normalization questions in P58, P65, P107, P109, P151, P188, P195, P211, P288, P304 and P343, first fix a common definition of each input. A sum rule in pole masses requires a conversion to any stated running scheme. Squared hadronic energies, running Yukawas, mass roots and model constituent parameters have different dimensions and matching factors.

For $x_i=\sigma_i\sqrt{m_i}$, $S=\sum x_i$, and $\delta\log m_i=\ell_i$, holding signs fixed,

$$
 \delta K=\frac1{S^2}\sum_i(x_i^2-KSx_i)\ell_i .
$$

Universal $\ell_i$ drops out even for a signed triple. Mixed charges generally leave a nonzero projection. A universal anomalous dimension preserves **every** shape. To establish infrared attraction, vary a boundary perturbation transverse to the cone, compare its size at two scales and include finite matching. An apparent fixed point on one trajectory is insufficient.

* [Sumino, Eq. 26](https://arxiv.org/abs/0812.2103) uses $\alpha=\alpha_F/4$ at the cancellation scale. In §4, Eq. 36 must be read with the preceding constraint. The first roots of Eqs. 44 and 45 differ fractionally by about 7.8% despite the small relative difference of the heaviest roots. [Koide and Yamashita](https://arxiv.org/abs/1203.2028) instead consider inverted gauge masses and wavefunction effects. The two calculations do not establish protection of the mixed quark chains.
* [Królikowski, Eq. 19](https://arxiv.org/abs/1201.1251) adds two relations to the otherwise invertible parametrizations of the two quark sectors. There are four independent inputs for the six quarks under those assumptions. [Feruglio, Table 6 and Eq. 62](https://arxiv.org/abs/1503.04071) compares running inputs and separately discusses the pole relation. At $(0.511,105.658,1776.86)$ MeV the Fourier modulus in Eq. 62 is 0.91670335 versus $11/12=0.91666667$. The ordinary Koide ratio is 0.66666082. Compare like observables with propagated errors and account for the parameter search.
* The scale of the squared mean lepton root is about 314 MeV. Factoring a two into the formula changes the named scale. It cannot explain the weak scale. For a common running convention $v/A=\sqrt2\,m_t/(y_t A)$ at tree level, so a specified top Yukawa is essential. For a chiral condensate alone the weak vector mass contribution scales as $g F/2$, using the properly normalized axial decay constant. It falls well below the observed weak scale. [Quigg and Shrock](https://arxiv.org/abs/0901.3958) analyze the Higgsless comparison.
* At leading one-loop matching, with five active flavours just below the top, $b_5-b_6=2/3$ and $b_3=9$ for $b_n=11-2n/3$. Continuity through fixed lower thresholds then gives $\partial\log\Lambda_3/\partial\log m_t=2/27$ at fixed high-scale coupling. This accounts for the exponent mentioned at K96. No circulant angle enters.
* For a shallow two-body state with scattering length $a$ and reduced mass $\mu$, the leading binding is $1/(2\mu a^2)$ in natural units. Its response is $-\partial\log\mu-2\partial\log |a|$. A small binding energy alone gives no response to the up-quark mass. Likewise a MOND transition radius proportional to $\sqrt{GM/a_0}$ supplies a length with no flavour angle.

## The coloured portal

**Matching check, 1 January 2027.** The pion test of
[ConnesKK, theorem 30.4](https://github.com/arivero/conneskk/blob/13a635eeaeaf8aaffc5c10bd1d05df90e883e3c9/results/issues/30.md#L88-L94)
applies to the light up-quark version of the local portal with the
flavour assumptions below. Strong or nonlocal transfer needs its own matching.

P44, P47, P126, P145, P158, P161, P185, P323 and K134–136, K143, K148 and K315 raise charge and scale questions. A nonzero coloured elementary VEV generically breaks the colour group. Instead introduce several scalar doublets $R_r\sim(3,2,7/6)$, one fixed up-type quark and the gauge-invariant couplings

$$
 A_{r\alpha}\bar u_R R_r^T i\sigma_2 L_\alpha
 +B_{r\beta}\bar Q_L R_r e_{R\beta}+\mathrm{h.c.}
$$

The hypercharges add to zero in each term. Assign baryon number $1/3$ and lepton number $-1$ to the scalars. With diagonal positive mediator masses, the charged component connects $\bar\ell_L u_R$ to $\bar u_L e_R$. In a Lorentz- and colour-invariant vacuum the local scalar insertion gives, up to a common sign,

$$
 M_\ell^{\rm cond}=\frac{|\langle\bar u u\rangle|}{4}
         A^\dagger \operatorname{diag}(M_r^{-2}) B .
$$

For a first-generation quark doublet, define $H=A^\dagger \operatorname{diag}(M_r^{-2})B$. Tree exchange produces $(\bar L^a u_R)\epsilon_{ab}(\bar Q_L^b e_R)$ up to an overall sign. A Fierz transformation gives scalar coefficient $H/2$ in magnitude and a tensor coefficient one quarter as large at the matching scale ([operator conventions and matching](https://arxiv.org/pdf/1806.05689#page=3)). The neutral chiral scalar insertion contributes another half. The charged scalar partner contains $(\bar\nu_L e_R)(\bar d_L u_R)$. Its pseudoscalar part couples to the pion, whereas the tensor has zero vacuum-to-pion matrix element.

In the aligned case, neglecting running and taking the doublet partner as $d_L$, a diagonal mass fraction $x_\ell$ gives an extra amplitude of magnitude $|x_\ell|v^2/(|V_{ud}| f_\pi^2)$ relative to the weak amplitude at leading chiral order, with $v=246$ GeV and $f_\pi\simeq92$ MeV. A one-percent **amplitude** cut thus corresponds to $|x_\ell|\lesssim1.4\times10^{-9}$. This estimate presumes no cancellation. The pion directly tests open channels. Transferring a muon bound to the tau requires universality or a separate decay measurement. A heavy up-type quark or a different flavour rotation also changes the test. See [the scope check](https://github.com/arivero/physres2/issues/33#issuecomment-8268312254).

Here the condensate includes the colour and Dirac traces, with the factor four coming from the spinor identity. This is the tree coefficient times a leading condensate insertion in one scheme. Scale evolution, short-distance mass contributions, competing operators and the ordinary Yukawa counterterm must be specified. $A=B$ and equal mediator masses give a positive square. Rank three already requires at least three independent rows in the one-quark example.

For a **scale check** take $|\langle\bar u u\rangle|^{1/3}=272$ MeV as in [the earlier low-energy transfer comparison](https://github.com/arivero/conneskk/blob/6e803ee903d58313269270814c5c51436adc9da9/results/issues/30.md) and a single 1 TeV propagator. Without running, a unit coefficient gives about 5 eV. This illustrates the cost of the simplest transfer. It is not a bound on a strong UV completion. A proposed simultaneous diquark vertex must preserve the gauge representations and address baryon violation independently. For a new unbroken Abelian charge and a neutral Higgs, a nonzero Yukawa entry requires equal left and right charges. A nonuniversal assignment restricts mixing.

[Schumacher, Eq. 5](https://arxiv.org/abs/1403.7804) uses $g_{\sigma qq} f_\pi^{\rm cl}$. Inserting 90 MeV and $2\pi/\sqrt3$ gives 326.5 MeV. The rho–pion vector current contains $\pi\times\partial_\mu\pi$, which vanishes for a constant background. A factor from counting two contractions does not replace a scalar self-energy calculation. Combining the two separate estimates $m_b=12M$ and $m_\rho=\sqrt6 M$ would instead give $m_b=2\sqrt6 m_\rho$ at their common model scale. Compare the [hadronic scale tests](strings.md#top-and-hadronic-scales).

For K109 and K115 the [nonlinear model of Kruglov](https://arxiv.org/abs/1312.4204) leaves the first two excited eigenvalues unevaluated in §IV. In that model a parameter fixed in the ground state must be held fixed in both higher solutions. An elastic form factor $F(-Q^2)=1-\langle r^2\rangle Q^2/6+\cdots$ and an off-diagonal transition provide tests independent of the three mass labels.

## Phases and the third invariant

For K74, K76, K78, K173, K175, K212, K313, K327, K332, K335, K341, K347, K354, K358, P183 and P195 use $x_j=1+\sqrt2\cos(\delta+2\pi j/3)$. The product-to-sum identity gives

$$
 \kappa=\frac{x_1x_2x_3}{(\sum x_i)^3}
        =\frac{\sqrt2\cos 3\delta-1}{54}.
$$

Thus [Koide Eq. 19](https://arxiv.org/abs/1711.03221) corresponds to $\delta=\arccos(10/(9\sqrt2))/3=0.22233705$ radians. It differs from $2/9$ by 0.00011482. At zero determinant the positive endpoint is $\pi/12$, with one zero and the ratio of the two nonzero masses $(2+\sqrt3)^2$. This is a separate use of $\pi/12$ from an offset in a signed neutrino ansatz.

A single odd Grassmann generator has cube zero as well as square zero. For any nilpotent perturbation of an ordinary real number the body of an analytic function remains its original value. Neither trick retains just the first two ordinary nonzero terms of the series for $\arctan(1)$ as a real prediction.

For [the modular hierarchy H2](https://arxiv.org/abs/2606.25027), set $t=2\epsilon^2=m_\mu/m_\tau$ at leading order. Then $m_e/m_\tau=t^3/\sqrt2$. On this curve the root ratio $K$ equals $2/3$ at $t\simeq0.06215187$. With the old pole ratio $t=105.658/1776.86$ the hierarchy instead gives $K\simeq0.67164$ and 0.264 MeV for the electron. This compares leading shapes only. The modular calculation has its own normalization, higher terms and scale.

Adding a fourth positive root $z$ to an existing tuple with total mass $A$ and root sum $S$ gives $K(z)=(A+z^2)/(S+z)^2$. The derivative is $2(zS-A)/(S+z)^3$. The [Hübner minimum](https://arxiv.org/abs/2605.09651) thus occurs at added mass $(A/S)^2$, about 1255 MeV for the same illustrative pole inputs. An association with charm needs a declared running convention. The [compact-cycle and two conformal proposals](../../porter-inverse/README.md#what-would-turn-the-label-into-a-yukawa-angle) are independent questions. The [earlier BdG abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6708478) separates positive and signed gaps. The [independent two-band calculation](../../porter-gaps/README.md) tests how a squared gap can enter an excitation energy. Access to the full earlier paper was unavailable.

## Chiral zero

For K118, K222, K224, K270, K272 and K348 a constant shift of a fermion by a Grassmann parameter times a vector $v$ requires $Mv=0$ on the shifted side. For a Dirac mass a simultaneous left shift similarly imposes a left null vector. These conditions alone give no nonzero singular-value ratio. No single position belongs to all four windows of six labels. At least two positions must vanish if one insists on an exact zero in every window.

The leading three-flavour determinant with the other legs saturated by mass insertions gives a contribution proportional to $m_dm_s$ in the up channel and cyclic permutations for the others. Distinguish such induced coefficients from a fundamental mass in a specified renormalization prescription. With an exactly massless quark and an available anomalous axial rotation the full vacuum energy is independent of the theta angle. The full topological susceptibility then vanishes even though the singlet axial current is anomalous. A susceptibility of pure Yang–Mills theory is different. [Córdova, Hong and Koren](https://arxiv.org/abs/2402.12453) explore UV matching in a larger gauge theory.

A local test of feedback is possible. Hold all roots but $u$ fixed. The derivative of $F(d,u,s)$ at $u=0$ is $-4(d+s)$ and the derivative of $F(u,c,s)$ is $-4(c+s)$. Both are nonzero for positive neighbours. The other windows are unchanged. Consequently an induced up mass alone displaces both incident equations at order $\sqrt{m_u}$. Restoring the four windows requires a correlated light and possibly heavy response, or a change of channel rule. The [tangent crossing](https://github.com/arivero/piongap/blob/788fd51fc42e3b179553777aac4a3f6b1f8d1c21/lattice/staggered-hadrons/tangent-crossing.md) illustrates how to test the response in a controlled model.

## Weibull comparison

For K203, K206 and K208 the [first edition, Eq. 3.6](https://arxiv.org/abs/1902.06608v1) and [version 5, Eq. 3.7](https://arxiv.org/abs/1902.06608v5) differ in what is stated about the common shape. Version 5 explicitly retains a nonoptimal lepton value. To make the comparison reproducible, fit positive masses by ordinary unbinned maximum likelihood with two parameters. This is our diagnostic, not a reconstruction of the paper's binning. Profile out the scale by $\lambda^k=\sum m_i^k/n$ and solve

$$
 0=1/k+\overline{\log m}-\frac{\sum m_i^k\log m_i}{\sum m_i^k}.
$$

The derivative is $-1/k^2$ minus a weighted variance. The root is unique for each nonconstant sample. [The calculation](shapes.py) using the nine numbers of Table 1 gives

| Sample | Shape | Scale in MeV |
|---|---:|---:|
| Six quarks | 0.268616 | 2288.48 |
| Three charged leptons | 0.373666 | 229.49 |
| Common shape with separate scales | 0.292177 | 2657.90 and 177.79 |

Twice the likelihood difference is only 0.318. Nine masses, mixed conventions and a selected distribution do not justify a precise population inference. A common rescaling cancels in the score equation. In contrast, the three exact Koide masses at angles $2/9$ and $2/3$ give fitted shapes 0.37359 and 0.81884. If an ensemble samples a smooth phase density nonzero at a simple zero of a root, $m$ is locally proportional to $(\delta-\delta_0)^2$. Its density behaves as $m^{-1/2}$ at fixed nonzero scale, corresponding to Weibull $k=1/2$ **only for that tail**. Correlated scales, singular sampling or restricted support change this result.
