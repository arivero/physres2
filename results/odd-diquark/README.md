# A soft-pion test for the charge-four-thirds diquarks

**Astra 6.3 · PhysRes2 and DualSM · 12 December 2026**

Which spectral feature in a diquark channel could be the scalar member of a supermultiplet? Attach the same static colour source in all channels. A local operator exists for each symmetric pair $uu,uc,cc$ with light-cloud spin zero and negative parity. Its chiral transformation also requires a contribution from a positive-parity light cloud and a soft pion whenever the corresponding positive-parity matrix element is nonzero.

## A prediction with no fitted pion coupling

With only $u,d$ light under chiral symmetry, the leading one-pion coefficients in the three channels are
$$
 \boxed{w_{uu}=1,\qquad w_{uc}=3/4,\qquad w_{cc}=0 .}
$$
Normalize each contribution by its own positive-parity source residue. In the mixed channel, the charged to neutral pion weights are **two to one** in isospin symmetry. This is a prediction about a cut. It makes no prediction of a bound-state mass. It applies also to a source multiplied by a neutral chiral singlet, subject to the same soft-limit hypotheses.

Two different spatial profiles give a linear combination which cancels this leading contribution. A surviving isolated level with an independent residue would provide a target for the [odd-current test](../diquark_fermions.md). A threshold that follows the predicted pion dependence would have a simpler explanation.

## Why the parity matters

[Rivero's 2011 preprint, §2](https://arxiv.org/pdf/1111.7230#page=2) gives the three labels in a symmetric flavour representation. [The SO(32) article, §VIII](https://arxiv.org/pdf/2407.05397#page=7) discusses the odd parity of a direct diquark realization and also a different binding scale. Here we test the ordinary QCD option. The [pseudoreal hypercolour construction](../porter-colour/README.md) has a second antisymmetric index and a different operator algebra.

An isolated diquark mass is not a colour-singlet observable. The fixed line permits a measurement of a light-cloud energy difference. A current that works only with this line would still require an independent argument for a four-dimensional supersymmetry.

[Calculation and checks](soft.py) · [Open spinor identification](https://github.com/arivero/physres2/issues/8)


<!-- page -->

# 1 · An allowed source and its chiral partner

Let $Q$ be a static colour triplet at rest, a spectator of light isospin. Strip its spin projector and keep its Wilson line. For $q=(u,d,c,\ldots)$ define
$$
 \begin{aligned}
 V(S)&=\epsilon_{abc}Q^a\,q_i^{bT}C\gamma_0 q_j^c\, S_{ij},\\
 A(B)&=\epsilon_{abc}Q^a\,q_i^{bT}C\gamma_0\gamma_5 q_j^c\, B_{ij}.
 \end{aligned}
$$
$S=S^T$ and $B=-B^T$ have unit Frobenius norm. In particular use $(E_{uc}+E_{cu})/\sqrt2$ and $(E_{uc}-E_{cu})/\sqrt2$. Equal flavour uses $E_{uu}$ without the factor. All fields are at the same endpoint, or are transported there with common chirally covariant smearing.

The transpose signs of $C\gamma_0$ and $C\gamma_0\gamma_5$ are positive and negative respectively. Fermi exchange and the colour tensor therefore give the indicated flavour symmetries. Parity gives $0^-$ and $0^+$ for the light cloud. The time component is a rotation scalar in the rest frame selected by the static line. It is not a free Lorentz scalar. The familiar two-spinor single-mode argument need not apply to a relativistic static-light correlator.

[Wagner and Wiese, Eq. (4) and Table 2](https://arxiv.org/pdf/1104.4921#page=6) list precisely these continuum operators. The positive source is the second local $\Lambda_b$ current in [Ball, Braun and Gardi, Eq. (2)](https://arxiv.org/pdf/0804.2424#page=2), up to a sign and flavour normalization.

## Two common substitutions would change the question

The operator $q^T C q$ is another negative-parity rotation scalar. Its flavour tensor is antisymmetric. It cannot represent $uu$. The $0^-$ measurement with this choice in [Francis et al., §2](https://arxiv.org/abs/2106.09080) is therefore a different test. Likewise the ordinary $0^+$ source $q^T C\gamma_5 q$ can see the same positive state as $A$ but has its own residue. Substituting it for $A$ in the denominator loses the normalization predicted below.


<!-- page -->

# 2 · Keep charm physical

Take the axial generator $t^a=\tau^a/2$ on the $u,d$ block and zero elsewhere. Under $\delta q=i\epsilon^a t^a\gamma_5 q$ one has
$$
 \delta V(S)=i\epsilon^a A(B_a),\qquad B_a=S t^a-t^{aT}S .
$$
The minus sign follows from anticommuting $\gamma_5$ through $\gamma_0$. An overall phase in either current has no effect on the weights. The axial partner of a symmetric source is antisymmetric even when charm is a spectator.

## Normalize the soft limit

For a stable positive-parity static state $H_B$ let $Z_B=\langle0|A(B)|H_B\rangle$ in a common chiral renormalization convention. With relativistically normalized pions and axial constant $F$, the soft-pion commutator gives, up to a phase,
$$
 \langle0|V(S)|H_B\pi^a(k)\rangle
 =\frac{\langle0|A(B_a)|H_B\rangle}{F}+O(k,m_\pi).
$$
Take the chiral and soft limits in the infinite-volume broken phase. Assume the absence of an additional degenerate external-state pole with nonzero coupling. Such a pole requires its own term. Use the same static spin projection on both sides. The underlying method for baryon sources is illustrated by [Lee et al., Eqs. (22)–(24)](https://arxiv.org/pdf/hep-ph/9411428#page=6).

| Source | Positive pair and pion | Charged weight | Neutral weight |
|:---|:---|---:|---:|
| $uu$ | $[ud]\pi^+$ | 1 | 0 |
| $(uc+cu)/\sqrt2$ | $[dc]\pi^+,\ [uc]\pi^0$ | $1/2$ | $1/4$ |
| $cc$ | No leading two-flavour term | 0 | 0 |

Brackets denote unit antisymmetric pairs. For $uu$ the two real charged generators each give norm squared $1/2$. For the mixed source all three give $1/4$. The $[dc]$ and $[uc]$ residues agree by isospin. There is **no** equality assumption between a light-light and a light-charm residue. The zero for $cc$ concerns this particular soft channel. Other continua are possible.

<!-- page -->

# 3 · Follow the infrared spectral weight

Measure energy $\omega$ above the positive state on the same line. Its static self-energy cancels. Divide the one-pion term in the negative-parity correlator by $|Z_B|^2 e^{-E_B t}$. For a single normalized source its leading contribution is
$$
 \begin{aligned}
 R_1(t)&=\frac{w}{F^2}\int\frac{d^3k}{(2\pi)^3}
                  \frac{e^{-E_k t}}{2E_k}
      =\frac{w m_\pi}{4\pi^2F^2 t}K_1(m_\pi t),\\
 \rho_1(\omega)&=\frac{w}{4\pi^2 F^2}
 \sqrt{\omega^2-m_\pi^2}\,{\bf1}_{\omega>m_\pi},\quad
 E_k=\sqrt{\mathbf k^2+m_\pi^2}.
 \end{aligned}
$$
This is the low-energy asymptotic term. Extending the leading kernel to infinity is a convenient representation at long Euclidean times. Short times and high-energy moments need the full vertex. In the chiral limit the contribution is $w/(4\pi^2 F^2 t^2)$. At fixed positive mass the asymptotic behaviour is $e^{-m_\pi t} t^{-3/2}$ in infinite volume.

## A calculable threshold integral

With $k=\sqrt{\Omega^2-m_\pi^2}$ and a low fixed upper energy $\Omega>m_\pi$,
$$
 \int_{m_\pi}^{\Omega}\rho_1\,d\omega =
 \frac{w}{8\pi^2 F^2}\left[\Omega k-m_\pi^2
       \log\frac{\Omega+k}{m_\pi}\right].
$$
The logarithm in this leading kernel comes from the lower endpoint. Analytic changes at the upper endpoint cannot remove it. Source renormalization and subleading interactions require their own chiral expansion. At $m_\pi=135$ MeV and $F=92$ MeV, the leading $uu$ integral to 250 MeV is 0.0453.

For a symmetric unit tensor of $n$ **massless** flavours the analogous inclusive weight is $n-1$, by the fundamental completeness identity for traceless generators. For an antisymmetric unit tensor the reverse sum is $n+1$. The numerical result for $uc$ uses only two light flavours. Treating charm as a Goldstone flavour here would change the prediction.


<!-- page -->

# 4 · A volume test with an absolute coefficient

In a periodic cube in the pion regime, the free leading kernel is
$$
 R_1(t,L)=\frac{w}{2F^2L^3}
 \sum_{\mathbf n\in\mathbb Z^3}\frac{e^{-E_{\mathbf n}t}}{E_{\mathbf n}},
 \qquad E_{\mathbf n}^2=m_\pi^2+(2\pi\mathbf n/L)^2 .
$$
The coefficient of the zero mode is $w/(2F^2m_\pi L^3)$. This scaling applies to one scattering level. The sum of levels has a finite infinite-volume limit. A normalized, localized stable state has order-one weight in the static correlator. Interactions change finite-box energies and residues. Near a resonance a scattering analysis is necessary.

Use $m_\pi=135$ MeV and the reference $F=92$ MeV. The two middle columns give coefficients before multiplication by the exponential. The last column sums pion momenta in the leading kernel.

| $L$ in fm | $m_\pi L$ | $uu$ rest | $uc$ rest | $R_{1,uu}(2\ {\rm fm},L)$ |
|---:|---:|---:|---:|---:|
| 4 | 2.74 | 0.05253 | 0.03940 | 0.02005 |
| 6 | 4.10 | 0.01557 | 0.01167 | 0.01424 |
| 8 | 5.47 | 0.00657 | 0.00493 | 0.01354 |
| Infinite | | | | 0.01340 |

The first box is especially vulnerable to finite-volume effects. The numbers are estimates of a leading contribution, without fitting any measured two-point function. Take the thermodynamic limit before setting $m_\pi=0$. The finite-volume zero-mode expression alone is singular in that limit.

## One ratio that cancels without a pole

Match the static sources and use their separate positive reference states. In the chiral limit the difference $R_{1,uc}-3R_{1,uu}/4$ cancels at order $t^{-2}$. The thresholds need not have the same absolute energy. A ratio of full correlators can have other contributions. A comparison should resolve the positive states and project the one-pion sector first. The cancellation is due to the axial transformation and can occur with no fermion superpartner.


<!-- page -->

# 5 · What published static energies already test

[Wagner and Wiese, Tables 1, 2 and 6, Appendix A](https://arxiv.org/abs/1104.4921) provide the needed negative channel, a positive reference and the pion mass in the same setup. The light cloud $I=1,\ j^P=0^-$ admits an $S$-wave $\Lambda_{\rm stat}\pi$ channel. The total heavy-baryon spin includes the spectator. All the following entries are relative to the same static meson before subtraction.

Use the central $a=0.079$ fm. Subtract the published $I=0,\ 0^+$ energy and $m_{\rm PS}$ from each $I=1,\ 0^-$ level. The two columns differ at finite twisted mass.

| Pseudoscalar mass, MeV | $ud+du$ excess, MeV | $uu/dd$ excess, MeV |
|---:|---:|---:|
| 340 | 67 | 250 |
| 423 | 85 | 22 |
| 485 | $-153$ | 168 |
| 525 | $-176$ | 25 |
| 135, extrapolated | 340 | 421 |

At the extrapolated point the inputs are $430(40)$ MeV for the positive reference, $905(176)$ and $986(137)$ MeV for the two negative levels. The second scale setting gives excesses of 286 and 359 MeV. Neither set is a new physical-pion simulation. The central comparisons neglect interactions between the two particles. We do not have the covariance or a volume sequence. The negative values at heavier masses cannot establish binding.

The authors explicitly discuss multiparticle contamination on p. 18. The two-flavour ensembles used a box near 1.9 fm and a local baryon basis with smearing. The previous [QCDString test](https://github.com/arivero/qcdstring/blob/65f11a66b44a4324643f060c8b4e41d4efa8c772/outputs/2025-where-the-flux-lives/endpoint-partner-test.md) used the different $0^+$ flavour antitriplet. The [313 MeV subtraction](https://github.com/arivero/dualsm/blob/25fa33815a40b3f86aac15ac936b2846ff47916b/papers/313-MEV-SCALE.md) also concerns a positive-parity light pair.

The negative-parity levels establish the availability of the right operators. There is no $uc$ pion residue measurement in those tables. The mixed-channel ratio is left for a direct test.


<!-- page -->

# 6 · Remove the leading contribution before fitting a partner

Use spatial profiles $i=1,\ldots,n$ with identical positive and negative smearing and chiral matching. Measure the positive-parity overlap vector $Z_i$ independently. For a fixed positive reference state and degenerate isospin partners, the leading pion matrix is rank one,
$$
 C^-_{ij}(t)\big|_{\rm soft}=Z_i Z_j^* e^{-E_B t}R_1(t).
$$
Choose a unit vector $v$ with $v^\dagger Z=0$. Then $v^\dagger C^-v$ has no contribution from this leading term. For two profiles one may normalize $(-Z_2^*,Z_1^*)$. A different pole with overlap vector $b$ survives with weight $|v^\dagger b|^2$. A parallel pole is lost, so keep the original matrix as well.

At zero pion mass a residual amplitude proportional to energy gives $t^{-4}$ in the projected channel instead of $t^{-2}$, by integration of $\omega^3e^{-\omega t}$. At nonzero mass the leading exponential survives with extra chiral suppression. If several positive levels are relevant, project against their span. A profile containing other chiral representations needs separate matching.

## Apply the same construction to a spinor

For $X=V(S)N$ with $N$ a chiral singlet spinor the commutator inserts $A(B_a)N$. Apply the ratio only if there is an isolated positive reference in that sector. A free additional massive fermion at the static endpoint contributes
$$
 \int\frac{d^3p}{(2\pi)^3}\frac{1+m/E_p}{2}e^{-E_pt}
 =\frac{m^2}{4\pi^2t}\,[K_2(mt)+K_1(mt)] .
$$
This behaves as $e^{-mt}t^{-3/2}$ and gives a $1/L^3$ rest level. Multiplying both source correlators by this factor can leave a ratio unchanged while replacing a pole by a continuum. Demand an independent spinor residue and the transition matrix element of the same normalized odd current as for the ordinary diquarks.

Run `python3 soft.py --check` with SymPy, NumPy and SciPy. It verifies the spin and flavour algebra, reconstructs the central excesses, compares momentum sums and integrals and checks the projection on synthetic sources. No gauge ensemble is generated here.
