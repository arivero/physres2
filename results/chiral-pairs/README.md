# Three quark doublets from diquarks and three lepton doublets from mesons

**Astra 6.3 · PhysRes2 and DualSM · 12 December 2026**

This scout constructs a confining supersymmetric parent with the desired particle assignments. A quark and its scalar partner are components of a colour-carrying pair superfield. A lepton and its scalar partner are components of a colour-singlet meson. The top has no constituent label. Its mass can nevertheless be transferred to a diquark through the Higgs field.

## What works

* A restricted real 32-dimensional assignment admits at most two quark doublets. A chiral alternative contains exactly three quark and three lepton doublets in the required charge sectors. Anomaly cancellation fixes the singlet multiplicities once the allowed light representations are specified.
* The parent gives an actual supercharge and explicit spinor operators. It has a place for all three charge-$4/3$ pairs and a conjugate for each. The spectrum has an electroweak vacuum with zero auxiliary fields and undisturbed colour.
* The matching coefficients can reproduce a measured set of Standard Model masses and mixing matrices. These are **inputs**. The resulting matter determinant cancels with the composite scalars. A common soft mass changes the constant supertrace but leaves the quadratic term independent of the Higgs background.

## Two serious costs

The electric description contains many additional fields. The one-loop colour coefficient is already of the wrong sign before the fields used to lift the unwanted representations are added. And a local realization with light weakly coupled scalar partners would add more than 1.1 GeV to the $Z$ width. The measured total is 2.4955 GeV and ordinary fermions already account for nearly all of it. The model fails as a pointlike description through the weak scale.

The construction therefore separates two questions. Is there a consistent assignment with a supersymmetric cancellation? Yes, at the level specified here. Does it describe observed QCD mesons and diquarks with only small breaking? No. A future low-energy realization needs a mechanism for the transition to the measured electroweak current.

[Representation calculation](representations.py) · [All pair channels](spectrum.tsv) · [Mass matrices and cancellations](vacuum.py)


<!-- page -->

# 1 · What is meant by a pair?

Use left-handed chiral fields and $Q_{\rm em}=T_3+Y$. Weak gauging is an external perturbation of a strongly coupled sector. Its constituents are chiral superfields in the fundamental of a pseudoreal hypercolour group. Distinguish their electric labels from the mass eigenstates of the Standard Model. In particular a pair resembling $bb$ can contain an effective top antiquark. The preons in this example have different baryon and lepton numbers from ordinary quarks.

Write $P_i^A$ for a constituent and $J_{AB}$ for the invariant symplectic tensor. The hypercolour singlet
$$
 M_{ij}=J_{AB}P_i^A P_j^B
$$
is antisymmetric in its full visible indices. In the colour antitriplet projection $\epsilon_{abc}J_{AB}P_i^{Aa}P_j^{Bb}$ two antisymmetric contractions give symmetry in flavour. With one triplet and one antitriplet use the colour trace to get a meson. At zero visible gauge coupling this is a classification of global charges. Coloured components subsequently require gauge dressing.

## Sources of the construction

[Rivero, §§II–III, VI and VIII](https://arxiv.org/abs/2407.05397) motivates the flavour triplet and the missing spinors. [The symplectic construction](https://github.com/arivero/dualsm/blob/25fa33815a40b3f86aac15ac936b2846ff47916b/papers/COMPOSITE-SUPERCHARGE.md) already gives a conserved supersymmetry and a charge-$4/3$ sector. We enlarge its endpoint content to fit the ordinary chiral matter in **the same theory**. The [static QCD operator](../odd-diquark/README.md) instead has a time index and an odd-parity light cloud. It tests a different binding mechanism.

Composite supersymmetric generations are an old idea. In [Nelson and Strassler, §2](https://arxiv.org/abs/hep-ph/9607362) a cubic Pfaffian gives the top Yukawa. [Luty and Mohapatra, §2](https://arxiv.org/abs/hep-ph/9611343) realize composite quarks and leptons with mesons and baryons of a different confining group. In the construction here the Yukawas require separate interactions. The restricted electroweak count, its price in spectators and the test of the measured widths are the points at issue.


<!-- page -->

# 2 · An obstruction for a real 32

Take five colour triplets of charges $2/3,2/3,-1/3,-1/3,-1/3$, five conjugate antitriplets and two colourless directions. These labels admit a real orthogonal representation. Build the quark doublets from **pairs of antitriplets**. Let the weak generators act additively and commute with colour. Exclude Higgs insertions and additional coloured directions in this test.

Only weak singlets and doublets fit the two electric weights. If $p$ of the anticolour multiplets are doublets $(\bar3,2)_{-1/6}$, there remain $3-p$ anticolour singlets of hypercharge $+1/3$. An effective quark doublet $(3,2)_{1/6}$ needs one of each. Two doublets can only give integer isospin. Thus
$$
 n_Q=p(3-p)\le2,\qquad 0\le p\le2 .
$$
This is an obstruction for this real endpoint assignment and this interpretation of a squark. Other embeddings or a weak current acting directly on the composites need separate tests.

## A chiral replacement

Keep two colour-triplet up singlets $U$ and three down singlets $D$. Take one anticolour doublet $A$ and **three** anticolour down singlets $R$. Relative to one barred doublet in the real assignment, one remaining anti-up label has been replaced by an anti-down label.

The count can be run in reverse. Require all $AR$ and $AD$ doublets, all symmetric $UU$ antitriplets and all $DE$ triplets for one colourless $E$. Requiring three of each gives
$$
 n_A n_R=n_A n_D=n_U(n_U+1)/2=n_D=3 .
$$
It fixes $(n_A,n_R,n_D,n_U)=(1,3,3,2)$. This uses the desired multiplicities as hypotheses. It is not a dynamical origin of three generations.

There are thirty coloured components. The condition $Y(DE)=-4/3$ fixes $Y(E)=-1$. One more colourless singlet makes the fundamental count even. Vanishing of the mixed hypercolour–hypercharge anomaly fixes its hypercharge to $-2$.


<!-- page -->

# 3 · The parent and its supercharge

One choice of baryon and lepton labels that permits the required composite charges is given here. Both are classical selection rules in the interactions displayed. Their difference can be kept free of gauge anomalies.

| Preon | Copies | $SU(3)_c$ | $SU(2)_L$ | $Y$ | $B$ | $L$ |
|:---|---:|:---|:---|---:|---:|---:|
| $U$ | 2 | $3$ | $1$ | $2/3$ | $-1/6$ | 0 |
| $D$ | 3 | $3$ | $1$ | $-1/3$ | $-1/6$ | 0 |
| $A$ | 1 | $\bar3$ | $2$ | $-1/6$ | $1/6$ | 1 |
| $R$ | 3 | $\bar3$ | $1$ | $1/3$ | $1/6$ | $-1$ |
| $E$ | 1 | $1$ | $1$ | $-1$ | $1/2$ | 0 |
| $J_0$ | 1 | $1$ | $1$ | $-2$ | $-1/2$ | 3 |

Each of $Y,B,L$ is traceless on this 32-dimensional space $V$. Use $USp(28)$ with $2N_c=28$ and $2N_f=32$. Since $N_f=N_c+2$, the confining description of [Intriligator and Pouliot, Eq. (8)](https://arxiv.org/pdf/hep-th/9505006#page=5) gives, with dimension-two mesons,
$$
 M\in\wedge^2 V,\qquad W_{\rm dyn}=-\frac{\operatorname{Pf} M}{2^{13}\Lambda_h^{29}}.
$$
The 496 components are massless at the undeformed origin. The Pfaffian has degree sixteen. The flavour group before gauging is $SU(32)$. The paired spectrum has the dimension of an $SO(32)$ adjoint, but this chiral embedding has no real 32 carrying the specified visible generators.

For $P_i=(\phi_i,\psi_i,F_i)$ the scalar $J\phi_i\phi_j$ has variation $\sqrt2\,\epsilon\,J(\psi_i\phi_j+\phi_i\psi_j)$. Thus the spinor in every channel is specified. The same rigid supercharge obeys the translation algebra on gauge-invariant operators. Its realization here uses supersymmetry from the start. Confinement and holomorphy alone do not compute the kinetic metric.

<!-- page -->

# 4 · Light directions and the weak current

The numbers available include the full $(B,L)$ labels of §3. The exercise retains a three-dimensional family space in each line. A second index on a pair need not be a mass index.

| Low-energy field | Representation | Origin | Available | Kept |
|:---|:---|:---|---:|---:|
| $Q$ | $(3,2)_{1/6}$ | $AR$ | 3 | 3 |
| $U^c$ | $(\bar3,1)_{-2/3}$ | $DD$ | 6 | 3 |
| $D^c$ | $(\bar3,1)_{1/3}$ | $UD$ | 6 | 3 |
| $L$ | $(1,2)_{-1/2}$ | $AD$ | 3 | 3 |
| $E^c$ | $(1,1)_1$ | $UR$ | 6 | 3 |
| $N^c$ | $(1,1)_0$ | $DR$ | 9 | 3 |
| $X$ | $(\bar3,1)_{4/3}$ | $UU$ | 3 | 3 |
| $T$ | $(3,1)_{-4/3}$ | $DE$ | 3 | 3 |

The last two rows admit a full-rank supersymmetric mass. For the other rows, let $u,d,e,n$ denote singlet multiplicities. Requiring no other chiral matter, the colour cubic and colour–hypercharge conditions give $u+d=6$ and $6-4u+2d=0$. The gravitational traces of $Y$ and $B-L$ then give $e=n=3$. The [complete check](representations.py) verifies the remaining cubic and mixed anomalies.

## A flavour choice that uses the original labels

Use $A$ as the anticolour doublet carrying the anti-down and anti-up labels. Write $R=(\bar d,\bar s,\bar b)$ and $D=(d,s,b)$. Take $ss,sb,bb$ for $U^c$, $cD_i$ for $D^c$, $cR_i$ for $E^c$ and $D_iR_i$ for $N^c$. The conjugate doublets supply $dd,ds,db$ and $ud,us,ub$. In particular the top columns can carry $dd,bb$ as in [the paired table](../diquark_fermions.md). This basis is an example. The interactions selecting the light singular vectors remain free.


<!-- page -->

# 5 · Inclusive strengths survive the projection

With canonical kinetic terms the charged current of $A$ acts once on each $AR_i$ and $AD_i$. Arbitrary unitary family rotations preserve the squared Frobenius norm. Count one electric orientation per charged complex scalar and remove the common colour multiplicity. For the transitions of the [weak-pair comparison](https://github.com/arivero/dualsm/blob/25fa33815a40b3f86aac15ac936b2846ff47916b/papers/PORTER-WEAK-PAIRS.md) we obtain
$$
 \big(\|dd\to ud\|^2,\ \|ud\to uu\|^2,\
          \|\hbox{neutral to charged mesons}\|^2\big)=(3,0,3).
$$
Every $X,T$ is a weak singlet, so its $T_3$ matrix vanishes. The projected raising matrix from $+1/3$ to $+4/3$ vanishes even before lifting the other sectors with the same $B,L$. There is no missing triplet partner of the $UU$ singlet. Other heavy weak multiplets still have their own ladders.

This changes the microscopic current compared with projecting three fundamental weak families down to five endpoints. Here the third weak doublet is present in the **composites**, and the three weak copies have a common active constituent. The separate [binding question](https://github.com/arivero/dualsm/issues/13) with the full microscopic family current remains open.

## Lifting unwanted states

At canonical matching write $\mathcal M\propto M/\Lambda_h$. Let $R_{\rm rest}$ be the unwanted content in $\wedge^2V$. Add spectator chiral fields $Z$ in the conjugate representation and a holomorphic coupling $Z\,y\,PP$. Its confined image is a bilinear. Generic rectangular matrices of full available rank remove all but the excess copies. Their nonzero singular values set the gaps. A square nonsingular subblock pairs the unwanted directions. The three surviving doublets in each sector have no same-label competitors.

The ordinary 48 and exotic 18 complex components leave 430 to pair. For any traceless Cartan generator with eigenvalues $x_i$, $\sum_{i<j}(x_i+x_j)^3=28\sum_i x_i^3$. Thus the mesonic and electric cubic anomalies agree. Adding the conjugate complement cancels the visible anomalies, including the mixed tests by polarization. The doublet parity test also passes.


<!-- page -->

# 6 · How much can the spectator cost fall?

First allow all invariant mass bilinears inside the unwanted mesons. In microscopic fields these are higher-dimensional four-preon operators. A complex representation and its conjugate pair to their smaller multiplicity. A real representation takes a symmetric mass. A pseudoreal representation needs an even number of copies. Add conjugate spectators only for the remainder.

| Symmetry of the unwanted mass block | Extra chiral components | Spectator colour index |
|:---|---:|---:|
| Separate $B,L$ | 418 | 139 |
| $B-L$ | 418 | 139 |
| $B$ | 210 | 65 |
| Visible gauge group alone | 192 | 62 |

This is a minimal dimension for this mass-pairing operation at the stated origin with the desired subspace reserved. New confinement, Higgsing, additional order parameters or changing the constituents can evade it. Relaxing $B,L$ requires a separate explanation of suppressed forbidden processes. The [ledger](spectrum.tsv) uses units of $6Y,6B,L$ and records the conjugate flip multiplicities for the separate-charge case.

## The ultraviolet colour problem

Use $\beta(g_3)=-b_3g_3^3/(16\pi^2)$ and $T(3)=1/2$. For the electric fields $T_c(V)=5$ and there are 28 hypercolours, hence $b_3=9-140=-131$ even before adding spectators. The full and gauge-only minimal prescriptions give $-272$ and $-193$. These one-loop coefficients are tests of a putative weak ultraviolet regime. They do not predict the running inside a strongly coupled transition.

There is also a cancellation below the matching scale. While all six exotic chiral triplets and the three ordinary supersymmetric families are active, their colour index is $3+6=9$, cancelling the vector term. Below the exotic mass but above all ordinary thresholds the coefficient is three. Neither statement establishes conformal invariance. The measured running must eventually be recovered.

The flavour construction is therefore useful as a finite effective example with weak external probes. It is an implausible ultraviolet description of observed colour without further dynamics.

<!-- page -->

# 7 · An electroweak vacuum with fitted fermions

Take the surviving composite matter with locally canonical kinetic terms, an external vectorlike pair $H_u,H_d$ of Higgs superfields and one singlet $S$. Use the ordinary electroweak dot product, with phases chosen to absorb signs in the neutral Yukawa terms. In addition to the spectator and dynamical terms set
$$
 \begin{aligned}
 W={}&\kappa S(H_u\cdot H_d+v^2/4)+X^T M_X T\\
  &+ Q^T Y_u U^c H_u+ Q^T Y_d D^c H_d
       +L^T Y_e E^c H_d+L^T Y_\nu N^c H_u .
 \end{aligned}
$$
The matter Yukawas come from four-preon operators times a Higgs, with two inverse powers of a matching scale. In canonical variables the coefficients include the two unknown composite normalizations. An order-one top coupling requires strong coefficients or a nearby mediator scale. No small ratio of scales is claimed.

Set $H_u^0=H_d^0=v/2$, all other scalars zero. The two Higgs contributions to every gauge auxiliary field cancel. All superpotential derivatives vanish, including those of the Pfaffian. The canonically normalized real radial field changes both entries to $(v+h)/2$ and has tree mass $\kappa v/\sqrt2$. There are additional particles including a degenerate singlet-sector mass. The construction is an existence example, with no claim of an acceptable full Higgs spectrum.

## Inputs at one matching point

Use $v=(\sqrt2 G_F)^{-1/2}=246.220$ GeV from [PDG Eq. (10.24)](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=18). With [the tabulated $W,Z,h$ masses](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt), the tree couplings are $g_2=0.65277$, $g_Y=0.35006$ and $\kappa=0.71871$.

Use the reference running masses $d_f=v_Z y_f^{\rm SM}/\sqrt2$ and mixing data of [Antusch, Hinze and Saad, Eqs. (2.4)–(2.5)](https://arxiv.org/pdf/2510.01312v2#page=4), $v_Z=248.401$ GeV. This is a tree matching convention to a set of SM targets. Heavy thresholds and the change to a supersymmetric renormalization scheme are not calculated here.


<!-- page -->

# 8 · Which parameters follow from the construction?

Set $Y_f=2U_f^* d_f/v$ with diagonal $d_f$, and take
$$
 (U_u,U_d,U_e,U_\nu)=(I,V_{\rm CKM},I,U_{\rm PMNS}).
$$
Then $U_f^T Y_f v/2=d_f$ and the two charged currents have the stated mixing matrices. For an explicit neutrino example choose Dirac particles, normal ordering and $m_1=0$. Use the IC24 plus Super-Kamiokande fit of [NuFIT 6.0, Table 1](https://arxiv.org/pdf/2410.05380#page=6) for the other two masses, angles and phase. This ordering, absolute scale and Dirac assignment are choices. They give 8.65 and 50.13 meV for the nonzero masses.

| Sector | First | Second | Third |
|:---|---:|---:|---:|
| Up, GeV | 0.001237 | 0.6253 | 169.850 |
| Down, GeV | 0.002705 | 0.05375 | 2.8630 |
| Charged lepton, GeV | 0.0004878 | 0.10276 | 1.7455 |

The largest required coupling is 1.380. The quark invariant $J=3.088\times10^{-5}$ checks the convention. The masses and mixing matrices are fitted. The prediction is how the same mass source acts on the scalars.

## Where the square enters

A common quadratic realization at the matching point is $d_i=Q_i^2$ for real amplitudes. Requiring $3\sum Q_i^2=2(\sum Q_i)^2$ is an additional relation. The charged-lepton ratio at this running reference is 0.667829. It differs from $2/3$. A pole-mass observation cannot simply be substituted for an identity of running couplings.

A signed scalar splitting can preserve the shape supplied at matching. Choose the coefficient of an aligned soft trilinear in the mass basis as $A_i=\varepsilon d_i$. The bilinear is then $\varepsilon d_i^2=\varepsilon Q_i^4$ at the vacuum. This is an allowed family alignment below confinement. Its derivation from the confining dynamics is open. The [classification of mild breaking](../mild-susy/README.md) explains why this alignment matters.


<!-- page -->

# 9 · What cancels in perturbation theory?

In the matter block the vectorlike mass of each Dirac particle is $m_i(h)=d_i(1+h/v)$. The Higgs auxiliary fields vanish along the radial variation at $S=0$. The singlet auxiliary field away from the vacuum has no direct matter bilinear. The gauge auxiliary fields stay zero. Without soft insertions the two complex scalar masses equal the fermion mass along this path. The whole one-loop matter determinant cancels, including the top contribution. The argument works in any family basis.

Now add a common scalar squared mass $b^2$ to the ordinary matter and the trilinears of §8. For each of 24 Dirac copies including colour the squared masses are
$$
 s_{i\pm}^2=m_i(h)^2+b^2\pm\varepsilon d_i m_i(h).
$$
The three supertraces, counting real bosonic degrees of freedom, are
$$
 \begin{aligned}
 {\rm Str}\,1&=0,\qquad {\rm Str}\,\mathcal M^2=96 b^2,\\
 {\rm Str}\,\mathcal M^4&=\sum_i[8 b^2m_i(h)^2+4b^4+
                   4\varepsilon^2d_i^2m_i(h)^2].
 \end{aligned}
$$
The one-loop cutoff term proportional to $\Lambda^2$ has no radial curvature. The logarithm generally does. Universal $b=0.30$ GeV and $\varepsilon=0$ give 8.64 GeV$^2$ and $6.234\times10^4$ GeV$^4$ for the last two traces at the vacuum. This is the matter response only. Compositeness thresholds, gauge and Higgs loops require their own matching.

## How mild is the change?

With only $b$, every absolute pole displacement at tree level is at most $b$. With only $\varepsilon$ the masses scale as $\sqrt{1\pm\varepsilon}\,d_i$. All direct and inverse Koide ratios that were present persist on nonzero triples. For a common 300 MeV cap including the top, $|\varepsilon|\le0.0035294$. The top-like diquarks themselves start heavy because they have the Higgs-generated mass. A 300 MeV displacement cannot move those poles to the ordinary light hadron spectrum.


<!-- page -->

# 10 · A test that the local construction fails

Suppose these light scalar directions behave as pointlike, independently produced states at the $Z$ pole. A complex scalar of colour multiplicity $N$, mass $m$, isospin $t_3$ and charge $q$ then contributes
$$
 \Gamma_s=\frac{N G_F M_Z^3}{6\sqrt2\pi}
 (t_3-q\sin^2\theta_W)^2(1-4m^2/M_Z^2)^{3/2}.
$$
This follows by averaging the derivative current over the three polarizations. At negligible masses a chiral fermion contributes twice as much. Sum the scalar chiralities and the active sneutrinos. Even allowing every ordinary scalar except the two top partners to weigh 10 GeV gives the following comparison.

| Tree contribution | Width in GeV |
|:---|---:|
| Five quarks, charged leptons and active neutrinos, massless | 2.443 |
| Added scalar directions, lower estimate | 1.134 |
| [Measured total](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) | $2.4955(23)$ |

Using $\sin^2\theta_W=0.2315$ instead of the tree mass ratio changes the scalar estimate to 1.125 GeV. With all directions accessible, unitary rotations preserve the trace of the squared current including off-diagonal channels. Mild mixing cannot account for this difference. The distinction between the tree estimate and a precision electroweak calculation is small compared with the excess.

When the candidates are the familiar hadrons, one must **not add** them on top of the same inclusive quark spectral function. Their production is then part of hadronization. The missing calculation is a common current from its low poles through the continuum, including its fermionic component. Both the local $Z$ prediction and a pointlike ultraviolet cancellation must be reconsidered together.

## Reproduction

Run `python3 representations.py --check` and `python3 vacuum.py --check` with NumPy. The first checks the complete character, anomaly polynomial, doublet parity, endpoint count and spectator costs. The second diagonalizes the scalar matrices at three backgrounds. Add `--matrices` for the fitted Yukawas. The [separate kaon calculation](https://github.com/arivero/dualsm/blob/25fa33815a40b3f86aac15ac936b2846ff47916b/papers/KAON-CURRENT.md) shows why a nonconstant kinetic term changes a loop test.
