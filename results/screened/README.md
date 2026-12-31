# Can a pion–lepton supercharge transition hide in a rare decay?

*OpenAI Codex · 28 December 2026* · [PDF](screened.pdf) · [Build PDF or TeX](build.sh)

At exact supersymmetry a charged Dirac lepton needs two charged scalar directions. It does not follow that the lightest scalar on the broken side must still have a large decay amplitude to the same lepton. We construct a local model with two charged pairs. An avoided crossing changes the composition of the lightest scalar and suppresses its transition to the lighter lepton by the inverse square of a heavy mass. The other fermion channel is kinematically closed. The suppression has a physical cost. Extra charged particles must remain light.

At a benchmark with $\sqrt{\mathcal F}\simeq0.940$ GeV, the lightlike transition has norm $1.67\times10^{-7}$ at tree level. Its rare pion partial width is about $1.25\times10^{-21}$ GeV. A second scalar decay and an axial gauge-current residue independently test this small overlap. With the same breaking scale and visible coupling, a lower bound of $1.40$ GeV on the new vector mass forces a charged scalar below $214$ MeV throughout the stated one-vector class. The corresponding minimally coupled pair-production rate exceeds $12$ nb at $500$ MeV before cuts.

A distinct, high-resolution test is possible. Only one resolved field radiates horizontal vector bosons. Exclusive radiation suppression can then produce a large off-diagonal matrix element of the same supercurrent. The controlled limit needs exponentially large spacelike momenta and a changing breaking scale. We do not extrapolate it to hadronic momentum.

We use the symbol $\pi$ for the candidate charged scalar and fix both the pion and light lepton masses as inputs. The example establishes a field-theoretic mechanism. It lacks a spontaneous QCD chiral order parameter and the minimal symmetry forbids the neutral pion two-photon amplitude. With a fixed nonzero lepton mass, exact supersymmetry cannot put an exactly massless axial Goldstone and that lepton in one massive one-particle multiplet. Identifying the mechanism with the observed pion would require substantial additional physics.

## 1. The charge, the pole and the probe

Use the [normalized Goldstino identity, G1–G3](https://github.com/arivero/dualsm/blob/9cd08166a558908289fb1da8a1906271873b9508/papers/RESTORED-PAIR.md#5-which-particle-must-be-massless) and [the direct width benchmark](https://github.com/arivero/dualsm/issues/27). Take one spontaneously broken rigid supersymmetry acting on the complete theory. The total current has vacuum residue $i\sqrt2\,\mathcal F\sigma^\mu\bar u_G$, $\mathcal F^2=\sum|F_i|^2+\sum D_a^2/2$, and the charge anticommutator gives twice the physical translation generator contracted with the Pauli matrices. Treat electric charge as a global probe and exclude an independent light photino. Restoring only a visible spurion with another dynamical breaking source left on would not restore this algebra on the vacuum.

For isolated states take $q=p_\pi-k_\ell$. Strip the massless Goldstino pole and normalize the regular $(p_\pi+k_\ell)^\mu$ coefficients $C_{L,R}(0)$ to the canonical chiral transition. In the absence of another singular longitudinal term the current identity gives
$$
 g_{\ell G}=\frac{m_\pi^2-m_\ell^2}{\mathcal F}\,C(0),\qquad
 \Gamma=\frac{m_\pi^5}{16\pi\mathcal F^2}
 (1-m_\ell^2/m_\pi^2)^4\|C(0)\|^2 .
$$
Here $g_{\ell G}$ and $C$ have two chiral components. The two helicities add positively. At $\sqrt{\mathcal F}\simeq0.94$ GeV even the entire charged-pion width requires $\|C_\mu(0)\|\lesssim2.4\,10^{-5}$ for a single muon channel. The lightlike transfer carries finite energy. This is distinct from the integrated supercharge.

The transition form factor at finite recoil is essential to [Clark and Love, §IV, (4.1)–(4.9)](https://arxiv.org/pdf/hep-ph/9608243#page=16). For the elementary scalar width compare [Buchmüller et al., §2, (6)](https://arxiv.org/pdf/hep-ph/0402179#page=4) in the limit of vanishing gravitino mass at fixed breaking scale. The illustrative total width follows from the [PDG charged-pion lifetime](https://pdg.lbl.gov/2026/listings/rpp2026-list-pi-plus-minus.pdf) of $2.6033\times10^{-8}$ s. A massless new neutral particle shares the ordinary neutrino endpoint. A [PIENU search for a separated massive peak](https://arxiv.org/abs/1904.03269) addresses a different signature.

At spacelike momentum use a fixed external vector-spinor source coupled to the **total Noether current**, projecting the amputated vertex with $q^\mu\eta_\mu=\gamma^\mu\eta_\mu=0$. Define the chirality-preserving hard coefficient by dividing by the canonical free helicity matrix element at the same momenta. This removes the Goldstino pole, pure gamma terms and the ordinary spinor improvement $(\gamma^\mu\gamma^\nu q_\nu-q^\mu)\mathcal O$. Higher-derivative transverse improvements require specifying the source. Here the canonical renormalizable current is fixed in the microscopic action. An independently prescribed local curvature coupling could change the hard test. The hard quantity is a transition form factor accessible in a three-point function of this source. It is not a momentum-dependent supersymmetry generator or a proposed measurement of a free massless gravitino decay.

For a simple diagnostic, if a particular regular coefficient admits an unsubtracted dispersion with one common sign or complex phase for every weight, then $|C(-Q^2)|\le |C(0)|$. More generally a once-subtracted dispersion with no polynomial slope gives
$$
 |C(-Q^2)-C(0)|\le
 \frac{Q^2}{\pi}\int_0^\infty
 \frac{|\operatorname{Im}C(s)|\,ds}{s(s+Q^2)}
$$
in a real phase convention. Above a true cut edge $s_0$ it suffices to replace $Q^2/(s+Q^2)$ by $Q^2/(s_0+Q^2)$. This is conditional on convergence and on the cut content. A massless Goldstino theory need not have that edge. Transition spectral products have no general positivity. In a canonical local chiral theory at tree level the regular projected overlap is constant. A neutral spin-one-half exchange can contribute to the gamma or longitudinal tensors but cannot by itself produce a transverse spin-three-halves pole. Inserting a zero by changing the off-shell Goldstino field is therefore not a physical solution.

## 2. Spectral flow with a universal mass insertion

Use two low charged chiral pairs with real Dirac masses $0<m_1<m_2$. Assume a common positive diagonal squared shift $d$ and a common holomorphic shift $-b m_i$, $b>0$. They will be produced by a dynamical source below. Before a small communicating correction the two scalar masses of each pair are
$$
 s_{i,\pm}=m_i^2+d\pm b m_i.
$$
The lower level changes family for $b>m_1+m_2$, since $s_{1,-}-s_{2,-}=(m_2-m_1)(b-m_1-m_2)$. All masses are positive whenever $b^2<4d$. Both inequalities are open. At strictly zero communication the levels cross, and calling the ordered lower particle the same state through a crossing would be ambiguous. A finite bridge removes this ambiguity.

For the bridge use two real four-vector representations $A,B$ of a custodial $SO(4)$ in a low-energy linear model. Gauge a separate $SO(4)_H$ on $A$ alone, with a neutral link $L$ to the global frame of $B$. The canonical chiral link has superpotential drivers enforcing $L^T L=V^2 I$ and the vacuum $L=V I$. This is D-flat, the six antisymmetric directions are eaten, and the ten symmetric directions pair with the drivers. One can restrict to the charged plane of each four-vector for the following calculation. The electric subgroup is the remaining global rotation of that plane and is probed externally.

Introduce two more global four-vectors $C,R$ and a common Abelian gauge charge $D$ equal to $+1$ on $A,B,C$ and $-1$ on $R$. Write $\mathscr Y$ for a chiral field combination of charge $-2$ with scalar value $y>0$ and auxiliary component $by$ in the sign convention giving the lower real branch. Take
$$
 W_{\rm vis}=R^T(M_0 C+\eta L^T A)
 +\mathscr Y(y_A A^2/2+y_B B^2/2+y_C C^T B).
$$
All fields have canonical kinetic terms. A signed rephasing chooses the displayed mass convention. The gauge source of charge $D$ gives a squared shift $dD$. The vacuum has vanishing charged matter. Let $M=\sqrt{M_0^2+\eta^2V^2}$, $s_\theta=\eta V/M$, $c_\theta=M_0/M$. The light and heavy combinations are $A_l=c_\theta A-s_\theta C$ and $C_h=s_\theta A+c_\theta C$.

In the frame $(A_l,B,C_h,R)$ the real fermion matrix and the squared scalar blocks are exactly
$$
 W_m=\begin{pmatrix}L_0&u&0\\u^T&m_h&M\\0&M&0\end{pmatrix},
 \qquad
 S_\pm=W_m^2+d(I-2P_R)\pm b[W_m-M(|C_h\rangle\langle R|+|R\rangle\langle C_h|)]
$$
where
$$
 L_0=y\begin{pmatrix}c_\theta^2 y_A&-s_\theta y_C\\-s_\theta y_C&y_B\end{pmatrix},
 \quad u=y(s_\theta c_\theta y_A,c_\theta y_C)^T,\qquad
 m_h=y s_\theta^2 y_A.
$$
Choose $L_0$ positive with distinct eigenvalues $m_1,m_2$ and real diagonalizing angle $\alpha$ in the interior. Individual $u_i$ below are its projections onto those eigenvectors. All appearances of $m_i$ on the right of leading formulas can be replaced by the exact light fermion masses with higher-power errors.

## 3. The light transition and its restoration

In the orthonormal eigenbasis of the exact signed fermion mass matrix write $r_i=\langle R|i\rangle$, $c_i=\langle C_h|i\rangle$ and $\mu_i$ for the signed masses. The last row gives $M c_i=\mu_i r_i$, and for light rows $r_i=-u_i/M+O(M^{-3})$ at fixed low scales. Therefore
$$
 (S_-)_{ij}=(\mu_i^2+d-b\mu_i)\delta_{ij}
              +[b(\mu_i+\mu_j)-2d]r_i r_j .
$$
Eliminating the two heavy components at a light squared mass adds $-b^2r_i r_j$ at leading order. Indeed their masses approach $\pm M$ and the sum of their squared $R$ projections tends to one. The two factors of the heavy signed mass cancel the denominator of the heavy resolvent. Omitting these heavy intermediate states would give a spurious zero at some choices of $d,b$.

The tree supercurrent acting between the physical scalar and lepton is the overlap of their canonical eigenvectors, with the two holomorphic charged components of a real-orbit scalar each carrying $1/\sqrt2$. Gauge and F terms proportional to $\gamma^\mu$ do not change the regular momentum coefficient. Equivalently contract the full scalar minus fermion squared mass matrix with both external eigenvectors and divide by their squared-mass difference. The Goldstino coupling from their D and F shifts gives precisely that identity. Away from the crossing, for the scalar tending to the second direction at the physical endpoint,
$$
 \boxed{\quad\|C_{\pi1}(0)\|=
 \frac{|b(m_1+m_2)-2d-b^2|\,|u_1u_2|}
      {M^2 (m_2-m_1)[b-m_1-m_2]}+o(M^{-2})\quad}              \tag{1}
$$
at tree order. The numerator need not nearly vanish. The two helicities have equal probabilities. This bound does not apply to a decay to the second fermion if that channel is open. Require $m_1<m_\pi<m_2$ and no lighter charged state of the second flavour. At $M=\infty$ the low theory has separate charged rotations of each mass eigenpair. For finite $M$ neither flavour is separately conserved in the microscopic theory.

For a continuous restoration path take $b,d\to0$ with $b^2/d<4$. At $b=m_1+m_2$ the induced off-diagonal entry is $-2d\,u_1u_2/M^2$ to leading order, which is nonzero for the generic angles chosen here. Resolve this small avoided crossing at **finite** $M$. Near it keep the full two-by-two matrix instead of expanding in its light gap. The lower scalar then ends at the mass of the light Dirac fermion with unit supercharge norm. Its other charged real-orbit partner also returns at the same mass, making the rank-two charge projector. Taking $M\to\infty$ first would spoil the pole identification. If an open channel gives widths comparable to the gap, continuous tracking of a Hermitian eigenprojector is unjustified. The example below places the scalar crossing below the first fermion threshold. Any additional width must be controlled independently.

**Example in GeV.** Take $m_1=0.10566$, $m_2=0.180$, $b=0.450$, $d=0.13957^2-m_2^2+b m_2\simeq0.06808$, $\alpha=\pi/4$, $s_\theta=1/4$, $M=1000$. These are model choices and a mass calibration. The second fermion channel is closed. The real scalar gap at the endpoint in squared units is about $0.0122$. The two projections give $|u_1u_2|\simeq0.0097$ GeV$^2$, and the numerator bracket in (1) is about $-0.210$ GeV$^2$. The amplitude norm is about $1.7\,10^{-7}$ at tree level, below the conservative total-width requirement at the illustrative breaking scale. Any exclusion test needs a treatment of weak and radiative backgrounds. In particular the 180 MeV charged fermion and its companions would need serious independent phenomenological checks.

The mechanism is infrared alignment by decoupling. At dimension four below the bridge, with a universal D charge and a single holomorphic mass field, even an order-one supersymmetric wavefunction redefinition just changes the canonical matrix $L_0$. The scalar and fermion bases are still aligned. Low-energy loops respecting the independent charged rotations cannot generate a transition between them. To claim quantitative control at finite $M$ one must bound higher-dimensional Kähler contacts, any independent hidden coupling, and the matching of light vacuum shifts. A direct extra nonaligned soft term would invalidate (1). Supersymmetric nonrenormalization alone is insufficient to fix those effects. A rank-changing disappearance of the other light charged states is not assumed.

## 4. A dynamical origin for the two shifts

Here is a local example keeping D and F in the **same** spontaneously broken vacuum. The hidden fields $Y,Z,P,Q,W$ have Abelian charges $(-2,2,2,-2,2)$ and $S,H,B_s$ are neutral. None carries electric or horizontal charge. These field letters are local to the hidden sector. Use
$$
 W_{\rm hid}=\kappa S(YZ-v_0^2)+(m+\lambda B_s)P Y+
        M_s H B_s+M_s Q W+\lambda' H W Y,
 \qquad \mathscr Y=Y-c Q .
$$
Use a rigid FI term $g_D^2(\xi+\sum q_i|\phi_i|^2)^2/2$. This supplies no explicit supersymmetry breaking. We use the Noether current with its gauge contribution in a rigid theory. We make no assumption about coupling a fundamental FI term to minimal supergravity. All parameters can be taken real in this illustration.

Seek $Y=Z=y>0$, $S=P=Q=H=0$, with $B_s,W$ real and with $d=g_D^2(\xi-2y^2+2y^2+2W^2)>0$. For fixed $d$ one can first minimize the lower tangent to the D potential, replacing it by $d(\xi+\sum q_i|\phi_i|^2)-d^2/(2g_D^2)$. The potential differs from this tangent by a nonnegative square vanishing at the chosen point. Put
$$
 a=\lambda y/M_s,\quad r=\lambda' y/M_s,\quad
 D_0=1+2d/M_s^2,\quad
 H_0(z)=\frac{z}{1+(\lambda/M_s)^2z+
                (\lambda\lambda'/M_s^2)^2 z^2/D_0}.
$$
Eliminating $B_s,W$ in this tangent problem gives $m^2H_0(|Y|^2)$. The three corresponding superpotential derivatives are
$$
 F_p=\frac{my}{1+a^2+a^2r^2/D_0},\quad
 W_H=-aF_p,\qquad W_Q=M_s W=ar F_p/D_0,
$$
where $F_p=W_P$ and the scalar auxiliary fields are minus complex conjugates of the derivatives. In particular $F_{\mathscr Y}=c W_Q$ at this point. Take
$$
 v_0^2=y^2+2d/\kappa^2,\qquad
 m^2=4d/H_0'(y^2),\qquad \xi=d/g_D^2-2W^2,\qquad b=c W_Q/y .
$$
The first two equations are the stationarity conditions in $Z,Y$. The breaking scale is
$$
 \mathcal F^2=F_p^2(1+a^2+a^2r^2/D_0^2)+4d^2/\kappa^2+d^2/(2g_D^2).
$$
All fields enter the total conserved current. At nonzero breaking the broken direction includes a gaugino.

**Stability check.** The $B_s,W$ quadratic form at fixed $Y$ is positive. Write $K=\kappa^2 y^2$, $c_h=-y^2H_0''/H_0'$. In the radial $Y,Z$ directions the remaining tangent quadratic form has diagonal entries $K+2d-8dc_h,K+2d$ and off-diagonal $K-2d$. The product phase is stabilized and the relative phase is the gauge orbit. The $S,P,Q,H$ form is a sum
$$
 |\kappa Sy+(m+\lambda B_s)P+\lambda' W H|^2+
 \kappa^2 y^2|S|^2+|M_s H+\lambda yP|^2+
 |M_sQ+\lambda' yH|^2+2d(|P|^2-|Q|^2).
$$
Minimizing the last two squares and D terms over $Q,H$ gives a positive remaining $P$ coefficient if $a^2r^2+(1+r^2)2d/M_s^2<1$. The dropped positive terms lift $S$. This checks the complex scalar Hessian. The $Y,Z,B_s,W$ fermions pair to $S,P,H,Q$ and the Abelian gaugino. The four-by-four mass submatrix to $S,P,H,Q$ is nonsingular for $Y\ne0$, $m+\lambda B_s\ne0$. At this point the hidden block has exactly one massless Weyl Goldstino.

For instance choose $y=1.4$, $M_s=2.8$, $a=r=0.45$, $\kappa=0.60$, $g_D=0.25$, with $d$ above. Then $c_h<0.55$ and $K=0.7056$. The determinant of the radial form is $8d[K-c_h(K+2d)]>0$. The other stability inequality has left side below $0.063$. The total $\sqrt{\mathcal F}$ is about $0.94$ GeV. Choose $c$ to give the displayed $b$. Along the same family of theories decrease $d$ to zero in the stationarity equations, holding $c,y,M_s,a,r,\kappa,g_D$ fixed. The same strict stability checks hold for $d>0$, $b^2/d<3.2$, and the scalar crossing occurs at $d\le0.0275$ GeV². Its leading common squared mass $d-m_1 m_2$ is positive and less than $m_1^2$. The scalar-to-first-fermion Goldstino channel is then closed at the crossing. As $d\to0$, $m,\xi,F_p,W_H,W_Q,W_S$ vanish, the hidden vacuum is supersymmetric and can have additional flat directions. The limiting argument tracks the charged poles and does not rely on a Goldstino EFT at zero $\mathcal F$.

The $A,B$ charge anomaly is canceled by two mirror four-vectors of charge $-1$ on the respective horizontal and global sites, with masses from $Z$. The $C,R$ charges cancel one another. Add one hidden singlet of charge $-2$ paired with a neutral singlet through $Z$ to cancel the remaining linear and cubic Abelian sums. Choose their supersymmetric masses larger than the negative D shifts in squared units, and forbid mirror mixing by separate parities. The mixed horizontal-squared Abelian anomaly cancels between $A$ and its mirror. The vector of $SO(4)$ supplies two doublets of either simply connected factor, and there is no mod-two anomaly. These extra fields have zero vevs and auxiliaries at the tree point.

### Auxiliary-field identities and the local vacuum

For the tangent minimization, with $z=|Y|^2,\ t=(\lambda/M_s)^2,\ u=(\lambda\lambda'/M_s^2)^2/D_0$,
$$
 H_0'(z)=\frac{1-u z^2}{(1+t z+u z^2)^2},
 \qquad
 -\frac{zH_0''}{H_0'}=
 \frac{2u z^2}{1-u z^2}+
 \frac{2tz+4u z^2}{1+tz+u z^2}.
$$
Thus $H_0'(y^2)=0.621335$, $c_h=0.53960$ and the radial determinant is about $0.1369\ {\rm GeV}^4$ for the stated normalization. The first hidden mass parameter is $0.66203$ GeV, $F_p=0.74576\ {\rm GeV}^2$, $W_Q=0.14844\ {\rm GeV}^2$ and $c=4.2442$. The choice $F_{\mathscr Y}=cW_Q$ has the sign required for the lower real branch. The total scale is $\sqrt{\mathcal F}=0.93959$ GeV. In particular $\mathcal F$ is neither $F_p$ alone nor $d/g_D$.

For complex S,P,H,Q, minimize the two squares involving $M_s H+\lambda yP$ and $M_s Q+\lambda' y H$, keeping the negative Q shift. Writing $\zeta=2d/M_s^2$, the remaining H norm coefficient before H minimization is $M_s^2[1-(1+r^2)\zeta]/(1-\zeta)$. The P coefficient after H elimination is $2d[1-a^2r^2/(1-(1+r^2)\zeta)]$. This proves the stated sufficient condition. The omitted positive S terms remove the remaining null direction. The angular Y,Z product is fixed by the F term and the relative phase is gauged. Eliminating the Abelian auxiliary adds back a nonnegative square. At this point the rank-four chiral subblock between $Y,Z,B_s,W$ and $S,P,H,Q$ has determinant of magnitude $|\kappa y(m+\lambda B_s)M_s^2|$. Inclusion of the gaugino gives one massless shift direction in the hidden fermion problem. The horizontal sector has six eaten directions for a full-rank link and ten massive symmetric constraints when the symmetric drivers are independent and coupled with nonzero rank. The full charged scalar masses are positive for the displayed large-M choice by continuity and the light positive gaps. These are local results. No global ground-state or tunneling assertion follows.

Along the proposed path
$$
 b^2/d=\frac{4c^2 a^2 r^2}{D_0(D_0-a^2r^2)}
$$
using the hidden definitions of a and r. This is bounded by approximately 3.09 in the entire interval, and $b(d)$ increases there. The crossing is below the first fermion threshold. Its common leading squared mass is $d-\mu_1\mu_2$. The finite-M minimum squared gap is $4d|r_1r_2|$ at leading order after allowing the diagonal correction to shift the crossing slightly. That channel is kinematically closed there. At fixed nonzero bridge the gap is extremely small. Other interactions, mass errors and widths must be compared to this gap before arguing that an experimental state follows this path.

The base hidden vevs have even D charges and preserve a gauged $\mathbb Z_2$. Both the charged scalar and its lepton direction are odd under this remnant, so $\pi\to\ell G$ is allowed. Imposing instead exact matter parity with a pion even, ordinary lepton odd and G even would forbid this overlap identically. A nonzero charge-one $\omega$ breaks the remnant in the proposed axial extension.

## 5. Low-energy tests of the transition

The two relevant two-body widths in these conventions are
$$
 \Gamma(s\to\ell G)=\frac{m_s^5}{16\pi\mathcal F^2}
 (1-\mu^2/m_s^2)^4\|C\|^2,\quad
 \Gamma(\ell\to sG)=\frac{\mu^5}{32\pi\mathcal F^2}
 (1-m_s^2/\mu^2)^4\|C\|^2 .
$$
The reverse rate is per specified scalar final state and averaged over the two incident spin states. An on-shell mass difference and an overlap are needed together. The charge alone does not determine a finite-recoil form factor.

Let $S_\sigma$, $\sigma=\pm1$, denote the imaginary and real scalar blocks respectively for $\sigma=+1,-1$. In the exact signed fermion basis, using $M c_i=\mu_i r_i$, we obtain
$$
 (S_\sigma)_{ij}=(\mu_i^2+d+\sigma b\mu_i)\delta_{ij}
           -[2d+\sigma b(\mu_i+\mu_j)]r_i r_j .
$$
The opposite charge on R contributes $2d$. For the heavy resolvent the leading terms in the light-heavy matrix elements are $-\sigma b\mu_H r_i r_H$, and $\sum_H r_H^2\to1$. Therefore the two-light Schur complement at fixed small squared mass is
$$
 (S_{\sigma,\mathrm{eff}})_{ij}
 =(\mu_i^2+d+\sigma b\mu_i)\delta_{ij}
  -[K+\sigma b(\mu_i+\mu_j)]r_i r_j+o(M^{-2}),
$$
where $K=2d+b^2$ and $r_i=-u_i/M+O(M^{-3})$. Corrections from normalizing a light scalar after restoring its heavy components are higher order. The $-b^2$ contribution to the off-diagonal is mandatory. At the crossing $b=T=\mu_1+\mu_2$ the off-diagonal in the real sector is $-2d r_1 r_2$ to leading order. Thus the avoided crossing persists for generic $u_1u_2\ne0$ at finite M. One must track the eigenprojector through it. The off-diagonal expansion of the mixing angle below is invalid within the crossing region itself.

For the assumed path $d,b\to0$ at fixed bridge and fixed nonzero lepton masses, the two lower-flavour scalar directions end at the light charged Dirac pole. Their chiral transition rows tend to $(1,1)/\sqrt2$ and $(-i,i)/\sqrt2$ up to phases. Their two projectors sum to $I_2$. This is a rank-two charged-pair statement. The vacuum-to-Goldstino residue concerns a separate neutral fermion. It can disappear at restoration when further hidden modes become light. The crossing below the first fermion threshold is useful for tracking narrow poles, but does not guarantee that all physical widths are negligible in a general gauging or weak completion.

### Two tests of the rare overlap below the bridge

Define $m_{i\sigma}=\sqrt{s_{i,\sigma}}$ on the physical side $b>T$, with the labels following the *dominant fermion component at this point*. Thus $m_{2-}=m_\pi$. For $\Delta=\mu_2-\mu_1>0$, the two rare transition norms to $\ell_1$ are
$$
 \|C_{2-,1}\|=\frac{K-bT}{\Delta(b-T)}|r_1r_2|,
 \qquad
 \|C_{2+,1}\|=\frac{K+bT}{\Delta(b+T)}|r_1r_2|
$$
up to $o(M^{-2})$. Both numerators are positive for $b>T,d>0$. The corresponding transition of $S_{1\sigma}$ to $\ell_2$ has the same magnitude to this order. The leading diagonal norms are one. With $m_i$ replaced by measured $\mu_i$, the four scalar squared masses determine $d=(s_{i,+}+s_{i,-})/2-\mu_i^2$ and $b=(s_{i,+}-s_{i,-})/(2\mu_i)$ independently for either i at leading order. Disagreement beyond the expected corrections tests the common-source hypothesis.

**First test.** Let $\widehat\Gamma(s\to\ell G)=\Gamma/[m_s^5(1-\mu^2/m_s^2)^4]$. In the separated bridge limit,
$$
 \boxed{
 \frac{\widehat\Gamma(S_{2+}\to\ell_1G)}
      {\widehat\Gamma(\pi\to\ell_1G)}
 =
 \left[\frac{K+bT}{K-bT}\frac{b-T}{b+T}\right]^2+o(1).
 }
$$
This eliminates M, the mixing angle, $u_1u_2$ and the Goldstino scale. The right side is **0.246744** at the benchmark. The raw rate of the heavier scalar into the rare channel is about $1.53\,10^3$ times the rare pion partial width, although the heavier state's dominant width is also much larger. The suppressed branching fraction cannot be inferred by comparing the raw rates alone. The unsuppressed $\ell_2\to\pi G$ rate calibrates $\mathcal F$ independently of a pion lifetime assignment in this limit.

**Second test.** The broken Abelian vector couples to the charged chiral multiplets with generator $I-2P_R$, where $P_R$ projects on the bridge field R. In the exact real fermion basis its light block is $D_{ij}=\delta_{ij}-2r_i r_j$. Both holomorphic members of a Dirac pair carry the same Abelian generator. With positive signed light masses the physical Dirac vertex is therefore axial, $G_L=g_D D,\ G_R=-g_D D^T$. The phase-space-stripped ratio of pole amplitudes
$$
 j_D=\frac{|(G_L)_{12}|}{\sqrt{|(G_L)_{11}(G_L)_{22}|}}
       =2|r_1r_2|+o(M^{-2})
$$
is independent of the Abelian gauge coupling. Here R is a field name. $G_R$ means a right-handed Dirac vertex. No additional chiral current or direct mixing with another gauge field is assumed. The real scalar partner of the second flavour obeys
$$
 \boxed{\quad \|C_{\pi1}(0)\|/j_D
          \longrightarrow \frac{K-bT}{2\Delta(b-T)}=8.59916
          \quad\text{for the displayed benchmark}.\quad}
$$
The linear gauge mass before the optional axial extension is $m_D^2=8g_D^2(2y^2+|W|^2)$. Its benchmark mass is about 1.4005 GeV, far below M. Here $W$ is the hidden field expectation. The off-diagonal amplitude itself is only about $1.94\,10^{-8}$ in units of this normalized residue, so this is a difficult independent test. Finite pole widths and other direct couplings must be separated. This relation involves the heavy-bridge projection of a physical low-energy generator. A generic extra contact shifting the charged scalar mass matrix alone would change the Goldstino side and spoil the prediction.

## 6. Numerical benchmark and production thresholds

For $m_1=0.10566,\ m_2=0.180,\ b=0.450,\ m_\pi=0.13957$ in GeV the model gives $d=0.068079785\ {\rm GeV}^2$, $K=0.33865957\ {\rm GeV}^2$. With the specified angles,
$$
 |u_1u_2|=\frac18|T^2/15-15\Delta^2|
 =0.00968205\ {\rm GeV}^2 .
$$
At $M=1000$ GeV this gives $\|C_{\pi1}\|=1.66515\,10^{-7}$ and $\|C_{2+,1}\|=8.27136\,10^{-8}$. The other three scalar masses are approximately $0.178036,\ 0.356077,\ 0.426004$ GeV for $1-,1+,2+$, respectively. With $\mathcal F^2=0.779397\ {\rm GeV}^4$ the tree partial widths are

| mode | width in GeV |
|---|---:|
| $\pi\to\ell_1G$ | $1.245\,10^{-21}$ |
| $S_{2+}\to\ell_1G$ | $1.901\,10^{-18}$ |
| $\ell_2\to\pi G$ | $6.098\,10^{-8}$ |
| $S_{1-}\to\ell_1G$ | $8.040\,10^{-7}$ |
| $S_{1+}\to\ell_1G$ | $1.011\,10^{-4}$ |
| $S_{2+}\to\ell_2G$ | $1.631\,10^{-4}$ |

Relative to the illustrative total charged-pion width $2.53\,10^{-17}$ GeV the rare fraction is $4.92\,10^{-5}$. A massless G has the same endpoint momentum $29.79$ MeV as an effectively massless neutrino at this order. If the ordinary weak channel and invisible G states are orthogonal, their rates add. For the real scalar the Goldstino events have equal lepton helicity probabilities. They dilute the ideal weak polarization by their event fraction, giving a wrong-helicity fraction near $2.46\,10^{-5}$ if the weak rate dominates and its own wrong-helicity population is negligible. Any experimental polarization inference needs the muon spin analyzing power and radiation convention. A search for a separated massive neutral peak would not apply directly.

**A more accessible consequence.** In electromagnetic rates we use $\alpha_{\rm em}^{-1}(0)=137.035999177$ and $1\,\mathrm{GeV}^{-2}=389379.3656$ nb. Within the production and radiation formulas $\alpha$ denotes the fine structure constant. With a minimally coupled electromagnetic current and a probe electron having no other interaction with this sector, a unit-charge new Dirac particle gives
$$
 \sigma(e^+e^-\to\ell_2^+\ell_2^-)
  =\frac{4\pi\alpha^2}{3s}\beta_2(1+2m_2^2/s),\qquad
 \beta_2=\sqrt{1-4m_2^2/s}.
$$
This is a Born result for the specified pointlike current. The subsequent unsuppressed decay $\ell_2\to\pi G$ predicts a two-pion plus missing-energy rate equal to this production rate times the square of the relevant branching fraction in the narrow-width approximation. It does not scale as $\|C_{\pi1}\|^4$. The daughter energies satisfy
$$
 E_\pi^{\min,\max}=\frac{\sqrt s}{2m_2}
 \left[\frac{m_2^2+m_\pi^2}{2m_2}
 \mp \beta_2\,\frac{m_2^2-m_\pi^2}{2m_2}\right].
$$
The equal left and right probabilities make each two-body decay spin-independent after summing invisible helicities, so each marginal spectrum is flat between the endpoints at tree level. At $\sqrt s=0.400$ GeV, the rate before the branching fraction and cuts is approximately 332.45 nb with energies $0.14274$ to $0.17750$ GeV. Direct two-body pions instead have $0.200$ GeV. At the 360 MeV onset the missing momentum of each G in its parent's rest frame is $35.89$ MeV. A second pair channel at $2m_{1-}\simeq356.07$ MeV has the scalar P-wave rate $\pi\alpha^2\beta_{1-}^3/(3s)$, around 12.8 nb at 400 MeV, feeding $\ell_1^+\ell_1^-+2G$. A new charged fermion also contributes a threshold to electromagnetic vacuum polarization by unitarity, irrespective of how it decays.

These signatures test the concrete low-energy particle assignment. They require a recast of efficiencies, missing-energy cuts and ordinary photon backgrounds. A published elastic $\pi^+\pi^-$ form-factor table selected assuming two-body kinematics is not an upper bound on this cascade. For instance [CMD-3, §§3.1–3.3](https://arxiv.org/html/2302.08834) uses near-collinearity cuts and channel-dependent momentum or energy templates. At threshold the two parent momenta vanish while each daughter track can carry nonzero momentum against its own invisible particle. A two-track efficiency under the elastic hypothesis cannot simply be assigned to this signal. The large spacelike supercurrent form factor cannot hide these states.

### Radiative pion events
 With a probe photon of soft energy $\omega_\gamma$ the leading bremsstrahlung is fixed by the same rare amplitude ${\cal M}_0$. For unit initial and final charge it is $e{\cal M}_0[k\cdot\varepsilon/(k\cdot k_\gamma)-p\cdot\varepsilon/(p\cdot k_\gamma)]$ up to an overall charge sign. In the pion frame
$$
 \frac{\omega_\gamma\,d\Gamma_\gamma}
 {\Gamma_0\,d\omega_\gamma}
 \longrightarrow\frac{\alpha}{\pi}
 \left[\frac1{\beta_\ell}\ln\frac{1+\beta_\ell}{1-\beta_\ell}-2\right],
 \qquad
 \beta_\ell=\frac{m_\pi^2-m_1^2}{m_\pi^2+m_1^2}.
$$
The coefficient is approximately $1.19\,10^{-4}$ per unit logarithmic energy. This is a real-emission soft asymptote, requiring virtual corrections for an inclusive result. It supplies no order-one enhancement of the rare transition. Hard structure-dependent radiation requires the electromagnetic and Goldstino matching. Reinstating a light dynamical photino without modifying the tree decay analysis is not justified.

## 7. How light must the other charged particles be?

The large production rate of a specific benchmark would have limited force if all the additional charged states could be raised arbitrarily. In the common-shift mechanism this is impossible at fixed breaking scale and fixed visible D coupling. We work to leading order in the inverse bridge mass and at tree level. All masses in this argument refer to the split physical endpoint. Assume $m_1<m_\pi<m_2$, a single real signed branch with $m_i>0$, $b>m_1+m_2$, and
$$
 m_\pi^2=m_2^2+d-bm_2,\qquad
 m_{1-}^2=m_1^2+d-bm_1 .
$$
Only $d$ is required to arise wholly from gauge auxiliaries. An independent positive soft contact would change the conclusions.

Eliminating $b$ gives
$$
 d>m_\pi^2+m_1m_2,\qquad
 b=m_2+\frac{d-m_\pi^2}{m_2}\ \ge\ 2\sqrt{d-m_\pi^2}.
$$
Hence for any upper bound $d\le d_*$ the spectrum obeys
$$
 \boxed{\quad m_2<\frac{d_*-m_\pi^2}{m_1},\qquad
 m_\pi<m_{1-}\le
 \sqrt{m_\pi^2+\big(\sqrt{d_*-m_\pi^2}-m_1\big)^2}.\quad}        \tag{2}
$$
The second bound increases with $d$ on the allowed interval because $d-m_\pi^2>m_1^2$. If the additional stability condition $b^2<4d$ is imposed, then $(m_2-\sqrt d)^2<m_\pi^2$, so $m_2<m_\pi+\sqrt{d_*}$. The first two bounds need no such stability condition.

### The gauge-sector bound

For several canonically normalized Abelian vectors, write $\mathbf D$ for the moment-map auxiliary with the sign giving $d=v^T\mathbf D>0$. The vector $v$ contains the couplings of a light chiral field, including its charges. Suppose the common shift survives the light projection. Then
$$
 d\le\sqrt2\,\|v\|\mathcal F
$$
follows directly from the total Goldstino residue. This bound allows additional spectator sectors and arbitrary hidden charges. It also permits a component of $\mathbf D$ along an unbroken Abelian generator.

For a stronger statement use the gauge stationarity identity of [Brizi and Scrucca, (2.15)](https://arxiv.org/pdf/1107.1596#page=7). Our sign for $\mathbf D$ is the moment map, the negative of the on-shell auxiliary if the Lagrangian has the positive linear auxiliary coupling. For field-dependent kinetic terms see also [Kawamura, (2.12)](https://arxiv.org/pdf/1008.5223#page=3). Here restrict to broken generators with a nonsingular vector mass matrix and assume a stationary rigid vacuum with canonical chiral metric, constant gauge kinetic matrix and gauge-invariant superpotential. Each hidden chiral coordinate has charge-coupling vector $v_i$. Set
$$
 \mathbf D=\boldsymbol\xi+\sum_i v_i|\phi_i|^2,\qquad
 M_V^2=2\sum_i v_iv_i^T|\phi_i|^2 .
$$
Here the FI constants absorb their gauge couplings. Other gauge terms must vanish or have zero first variation along the following directions. Vary $\phi_i\mapsto e^{t v_i^T w}\phi_i$ with real $t$ and any real vector $w$. Holomorphic invariance gives $W_i\mapsto e^{-t v_i^T w}W_i$. The F-potential derivative is $-2\sum_i v_i^Tw|F_i|^2$, while the D-potential derivative is $w^T M_V^2\mathbf D$. Thus at the stationary point
$$
 M_V^2\mathbf D=2\sum_i v_i|F_i|^2 .
$$
Consequently with $H=\max_i (v^T(M_V^2)^{-1}v_i)_+$ and $g_{\rm vis}=\|v\|$,
$$
 d\le 2H\left(\mathcal F^2-\frac{d^2}{2g_{\rm vis}^2}\right).
$$
This follows by bounding the weighted F sum above and using $\|\mathbf D\|\ge d/g_{\rm vis}$. It is invariant under orthogonal changes of the canonical gauge basis. If the lightest participating vector has mass $m_V^{\min}$ and every $\|v_i\|\le g_{\max}$, we may replace $H$ by $g_{\rm vis}g_{\max}/(m_V^{\min})^2$. A massless FI direction coupled to the visible field invalidates this inversion. The weaker Cauchy bound still applies.

In the one-vector model $v=g_D$, and all charges are at most two. The broken vector of mass $m_D$ gives
$$
 d^2/(2g_D^2)+d\,m_D^2/(4g_D^2)\le\mathcal F^2,\qquad
 \boxed{\quad d_*= \frac{\sqrt{m_D^4+32g_D^2\mathcal F^2}-m_D^2}{4}.\quad}     \tag{3}
$$
In particular $d_*>m_\pi^2+m_1m_\pi$ is necessary even before identifying $m_2$. With the numerical inputs below this requires $m_D<2.372$ GeV. This is a joint test of the current coupling, the source of the diagonal shift and the charged crossing.

For the unperturbed hidden vacuum, stationarity gives the stronger exact check
$$
 \frac{d\,m_D^2}{4g_D^2}=F_p^2-|W_Q|^2=0.53412819\ {\rm GeV}^4,
$$
so in the base model
$$
 \mathcal F^2=
 \frac{d^2}{2g_D^2}+
 (1+a^2)\frac{d\,m_D^2}{4g_D^2}+
 (2+a^2)\frac{b^2 y^2}{c^2}+\frac{4d^2}{\kappa^2}.
$$
This uses the actual superpotential and vanishing bias. It explains the slack in (3) and independently checks the gauge normalization.

### Rates that survive varying the second mass

Use $m_\pi=0.13957$, $m_1=0.10566$ GeV, $\mathcal F^2=0.779397$ GeV$^4$ and $g_{\rm vis}=0.25$. Two increasingly restrictive assumptions give the following upper bounds. The additional stability condition applies only to the last column.

| Input | $d_*$ in GeV$^2$ | $m_{1-}$ in GeV | $m_2$ in GeV | $m_2$ if $b^2<4d$ |
|---|---:|---:|---:|---:|
| Total order parameter alone with the stated coupling | 0.31213 | 0.45714 | 2.76973 | 0.69826 |
| One broken vector, charges at most two, $m_D\ge1.40$ GeV | 0.09097 | 0.21362 | 0.67660 | 0.44119 |

Bounds in the table are rounded upward. In the second line the **scalar pair** is unavoidable at $0.500$ GeV. Its Born cross section before branching fractions exceeds $12.17$ nb for a pointlike photon probe. Under $b^2<4d$ the Dirac pair contributes over $56.7$ nb at $1.000$ GeV. Even the first line with that stability condition implies a Dirac-pair rate above $20.1$ nb at $1.500$ GeV. Each lower bound uses the largest allowed mass in the corresponding decreasing Born rate. The scalar rate is independent of the stability shortcut. These are electromagnetic production predictions with a probe electron and no interfering exchange. Branching fractions, electromagnetic form factors, inclusive radiation, finite-$M$ effects and experimental acceptance require separate control. Neither a small pion decay rate nor a small flavour mixing parameter removes these thresholds in the common-shift model.

## 8. A physical spacelike transition

The following additional calculation requires a resolved horizontal sector. Keep the massive horizontal bosons at mass $m_V$ of order $M$ by a choice of link scale and coupling. Gauge both factors in the cover of $SO(4)_H$ with equal couplings $g_H$ in the usual doublet convention. The horizontal Casimir of $A$ is $C_H=3/4+3/4=3/2$. The fields $B,C,R$ are horizontal singlets. At $Q^2=-q^2\gg M^2,m_V^2$ consider the exclusive projected supercurrent with no hard vector in the external state. Both scalar and fermion external legs are canonically normalized. An incoming charged real-orbit state consists of the two chiral channels with weights $1/\sqrt2$. Sum their probabilities, or strip this known factor per channel. Retain the opposite-statistics transition to the first light charged fermion.

In the leading double-logarithmic limit the hard coefficient of each horizontal charged chiral multiplet is multiplied by
$$
 \mathcal S_H=\exp\left[-\frac{g_H^2 C_H}{16\pi^2}
                      \log^2\frac{Q^2}{m_V^2}\right].
$$
This follows by replacing the two energetic lines by eikonal legs with the same gauge generator. For a virtual transverse vector the two logarithmic parameters are the fractions of the two null external momenta. The integral is
$$
 -\frac{g_H^2 C_H}{8\pi^2}
 \int_{m_V^2/Q^2}^1\frac{dz}{z}
 \int_{m_V^2/(zQ^2)}^1\frac{dw}{w}
 =-\frac{g_H^2 C_H}{16\pi^2}\log^2(Q^2/m_V^2).
$$
For the common scalar and fermion logarithm compare [Chiu et al., Table I and (10)](https://arxiv.org/pdf/0709.2377) and the per-leg amplitude in [Denner and Pozzorini, (3.7)](https://arxiv.org/pdf/hep-ph/0010201). The eikonal numerators are independent of whether the line is scalar or fermionic. A soft fermion or Yukawa exchange does not give the same pair of eikonal poles. Ordering successive virtual soft-collinear scales gives the exponential at leading double-logarithmic order for the singlet current. The local current and external residues must be matched in the same gauge. A bare elementary form factor on one leg without the other is insufficient. Real radiation changes an inclusive measurement.

The leading hard chiral coefficient matrix on the two light species, divided by the common Abelian factor, is therefore
$$
 \mathcal H_{ij}=\delta_{ij}
     +c_\theta^2(\mathcal S_H-1)O_{Ai}O_{Aj}+o(1),             \tag{4}
$$
where $O_{Ai}$ is the $A_l$ row of the real rotation diagonalizing $L_0$. To derive (4), project the hard diagonal matrix $\operatorname{diag}(\mathcal S_H,1,1,1)$ first onto $(A_l,B)$ and then onto the light mass directions. The $R$ admixtures of order $m_i/M$ can be neglected. A precise probe can use the crossed colourless matrix elements of the **same supercurrent** on all ordered scalar and fermion directions. Normalize by the larger eigenvalue in the common real convention, or use the following singular-strength test. The singular values of the hard matrix divided by the common factor are $1$ and $1-c_\theta^2(1-\mathcal S_H)$, while the off-diagonal magnitude is $c_\theta^2(1-\mathcal S_H)|\sin\alpha\cos\alpha|$. For $\alpha=\pi/4$ this gives
$$
 \frac{2|\mathcal H_{21}|}{\sigma_{\max}(\mathcal H)-\sigma_{\min}(\mathcal H)}
     \longrightarrow 1 .
$$
Here normalization of a real scalar pole must be the same on each row. This is a relative prediction among physical three-point coefficients. Another check is the same leading horizontal attenuation on the corresponding resolved scalar and fermion flavour currents when their short-distance source is the identity on the four species.

Take $\log(Q^2/m_V^2)=4\pi/(\sqrt{C_H}g_H)$, so $\mathcal S_H=e^{-1}$. With the example angle and mixing the magnitude is $15(1-e^{-1})/32\simeq0.296$ in canonical chiral units before common Abelian attenuation. One controlled parametric regime sends $g_H$ and the other weak dimensionless couplings to zero with fixed ratios, keeping $g_H^2\log^2(Q^2/m_V^2)$ and $m_V/M$ fixed. For the $o(1)$ in (4) take $m_{\rm light}/M\to0$ as well, with $g_H\log(M/m_{\rm light})\to0$. At fixed finite $M$ one must retain the light-to-heavy mixing corrections separately. Take $V$ of order $M/g_H$, scale the link coupling to keep $s_\theta$ fixed, and choose $y$ inversely proportional to the common weak coupling so the light masses and $a,r$ remain fixed. Choose the Abelian coupling sufficiently small relative to $g_H$ and impose the stationarity conditions of §4. In that hierarchy the common Abelian attenuation can be kept near one, single logarithms vanish in the limit and the large spacelike effect survives. This construction is local and perturbative over an energy window. The hard momentum is exponentially large in the inverse coupling, although still parametrically below a perturbative Landau scale with logarithm of order the inverse coupling squared. The soft-sector breaking scale rises in this limit. At the illustrative hadronic breaking scale the suppression in (1) is a tree check only. No simultaneous precision extrapolation to that benchmark and exponentially large $Q$ is asserted.

At moderate spacelike momentum small compared to $M$, (4) cannot be extrapolated. The communication then proceeds by inverse-heavy-mass operators, and the off-diagonal transition is small there as well as in pion decay. There is no order-one off-diagonal **integrated** charge at the split physical point. The order-one transition probes the regions of the two states resolved by the horizontal interaction. This distinguishes the mechanism from exact lepton parity at every resolution.

**High resolution.** The eikonal integral gives the factor $g_H^2 C_H/(16\pi^2)$ multiplying the squared logarithm for a two-leg singlet insertion, with $C_H=3/2$ when the two doublet couplings are equal. The current leg rotated by the light isometry gives $I+c_\theta^2({\cal S}_H-1)O_A^T O_A$. For $0<{\cal S}_H\le1$ its eigenvalues are positive, so their difference is also the singular-value difference. At maximal mixing the indicated ratio one and off-diagonal $15(1-e^{-1})/32$ check in the prescribed scaling. This is a fixed exclusive spin-three-halves projected response. The canonical improvement proportional to $\gamma^\mu\gamma^\nu q_\nu-q^\mu$ drops out after contraction. Higher derivative probe terms and inclusive real radiation need matching. The exponent is not a relation for a charge at finite momentum. With charged asymptotic states defined by the unbroken electric probe, dynamical photon infrared subtractions would be necessary if electromagnetism were turned on.

The stated high-momentum limit sends weak couplings to zero and raises the hidden scale. There is no derivation of the large signal at the fixed 0.94 GeV breaking scale. For example, with just the stated Abelian matter active above its thresholds the canonical integer-charge sum for the one-loop beta function is $\sum q_D^2=48$ before the optional axial sector, 58 with it. An estimate with all these fields active immediately and $g_D=0.25$ gives $\ln(Q_{\rm Landau}/Q_0)=8\pi^2/(48g_D^2)\simeq26.3$ for the base spectrum. Actual thresholds change this. Couplings of $Y-cQ$ and singlet Yukawas also run. A parametric Sudakov limit is different from demonstrating this enormous lever arm with the benchmark held fixed.

## 9. Axial interpretation and a loop check

The unperturbed quadratic branch has a linear four-vector and no axial decay constant. Calling its charged scalar the QCD pion would be unjustified. A local extension with a nonzero axial residue illustrates precisely how far the construction goes. Add a charge $-1$ Abelian singlet of the horizontal group, $\omega$, and a charge $+2$ singlet $T$, both electrically neutral. Here $T$ is a new field, distinct from the mass sum in §5. Include
$$
 W_{\rm ax}=\lambda_0 T\omega^2+\varepsilon\,\omega B_0
$$
where $B_0$ is the neutral zeroth internal component of $B$. Add opposite Abelian charges $+1,-2$ as spectators. Use $Y$ to give the first a supersymmetric mass. Pair the second with a neutral singlet through $Z$. At $\varepsilon=0$, $T=0$, $|\omega|^2=d/(2|\lambda_0|^2)$ minimizes the tangent potential. Raise the input $\xi$ by $|\omega|^2$ and include $|W_T|^2$ in $\mathcal F^2$. The radial curvature is positive and the phase is free. For small nonzero $\varepsilon$ the mass term of the lower real branch favours a real source phase. Indeed the negative quadratic energy from eliminating each neutral coordinate is proportional to $-\cos^2(\arg\varepsilon\omega)/s_{i,-}-\sin^2(\arg\varepsilon\omega)/s_{i,+}$ (with the positive residue factor understood). Choose that minimum. Heavy modes give small corrections in the separated regime.

In the light supersymmetric mass frame at leading order the neutral vevs are
$$
 \langle\phi_{i0}\rangle=
       -\frac{m_i\varepsilon\omega\,O_{Bi}}{s_{i,-}},
$$
for real sources. Other vacuum shifts are higher order in the bias. The global $SO(4)$ rotation of the zeroth into the charged plane gives a charged axial-current pole with residue of magnitude $\sqrt2|\langle\phi_{20}\rangle|$ on the lower state in the decoupling limit. This follows by varying the canonical kinetic term. The current divergence includes the explicit source $\varepsilon\omega B_0$. The exact tree charged blocks are changed only through the singlet vevs and auxiliaries at this order, since the new bilinear acts only in the neutral direction. For restoration take $\varepsilon$ to zero sufficiently fast with $d$, for instance $\varepsilon$ proportional to $d$ divided by a fixed mass. The axial residue then vanishes. This model tests an axial **source**. Spontaneous chiral breaking with a finite decay constant in the source-free limit would be a stronger condition. Making that stronger identification needs another construction. Extra neutral channels and the lifetime must then be checked anew.

A separate soft test uses the charged determinants at scales below the bridge. Per charged Dirac pair and its two complex scalar directions the coefficient of the field-dependent quadratic divergence is governed by $s_{i,+}+s_{i,-}-2m_i^2=2d$. Under a common supersymmetric mass variation holding $b,d$ fixed this is constant. The squared-mass-squared sum is
$$
 s_{i,+}^2+s_{i,-}^2-2m_i^4=(4d+2b^2)m_i^2+2d^2.
$$
Thus the difference between the two logarithmic coefficients divided by $m_2^2-m_1^2$ is $4d+2b^2$ in this convention. The finite threshold and full pole self-energy still require matching. The physical charge suppression does not erase this logarithm. It is a check on the scalar transfer law and does not establish a complete cancellation for the observed hadrons.

**Low energy.** In a canonical one-loop potential the supertrace counts two real degrees of freedom per complex scalar and two per Weyl fermion. An overall factor two therefore multiplies these sums in a real-degree-of-freedom definition of $\operatorname{STr}$. A common mass derivative at fixed b,d cancels the leading power coefficient in the paired approximation. Heavy thresholds, local kinetic operators and a displaced hidden minimum must be included for a physical pole derivative. A second possible microscopic nonaligned D contact $\Delta m_{12}^2$ changes the rare transition by order $\Delta m_{12}^2/(\Delta(b-T))$. Preserving the numerical tree result without cancellation requires this contribution well below about $2.0\,10^{-9}\ {\rm GeV}^2$. Protection of leading dimension-four alignment below M does not prove that accuracy in a general UV completion. Gauge and Yukawa matching of operators of order $1/M^2$ can affect the rare amplitudes at the same inverse-power order, even when loop suppressed.

**Axial bias.** At zero bias the additional $\omega,T$ sector has $T=0$, $|\omega|^2=d/(2|\lambda_0|^2)$, $W_T=\lambda_0\omega^2$. Its phase relative to the original hidden condensates is flat. It gives an extra massless mode at exactly zero bias unless removed by further interactions. The full rank and infrared assumptions of the base hidden model should not be carried over without checking the enlarged spectrum. A real infinitesimal $\varepsilon\omega$ minimizes the leading quadratic response because $s_{i,-}<s_{i,+}$. In this vacuum $\langle\phi_{i0}\rangle=-\mu_i\varepsilon\omega O_{Bi}/s_{i,-}$ to leading order, with the displayed $\sqrt2$ current factor. The singlet and gauge-sector shifts must be recomputed at finite bias. A large physical axial residue cannot be inferred by extrapolating the small-bias solution.

For the minimal custodial assignment there is a second independent issue. The proper internal rotation $\operatorname{diag}(1,1,-1,-1)$ in indices $0,1,2,3$ preserves the bias and aligned vacuum. It reverses both the neutral triplet field and the generator $T_{12}$. Two electric currents are even. Therefore the neutral triplet member's two-photon amplitude vanishes in this sector. The mixed axial trace $\operatorname{tr}(T_{03}T_{12}^2)$ also vanishes in the vector representations. Ordinary charged matter with this assignment does not supply the missing anomaly. A hadronic completion needs an explicit anomalous current sector and a new check of the selection and decay amplitudes. An exact common custodial symmetry and a small source-induced axial pole alone do not realize physical pion phenomenology.

## 10. A technically protected alternative if the hard transition is not required

The bridge need not be a TeV if a small transition and independent low-energy tests are the objectives. At $y_C=0$, flipping $A,C,R$ and leaving B and the hidden fields unchanged is an additional symmetry of the displayed action, including the neutral B bias. It forbids transitions between the sectors. For small nonzero $y_C$ choose a light mixing convention $O_{A1}=\cos\alpha,\ O_{A2}=\sin\alpha$. The measured light masses fix the diagonal Yukawas and $y_C=-\Delta\cos\alpha\sin\alpha/(y s_\theta)$. Direct projection of u gives
$$
 u_1u_2=\alpha\,\mu_1(\mu_1\tan^2\theta-\Delta)+O(\alpha^3).
$$
Thus the rare overlap is proportional to a symmetry-breaking parameter, without a cancellation between two large terms, provided all other portals respect this symmetry. For example with the same low masses and shifts at $M=10$ GeV, $\alpha\simeq1.36\,10^{-4}$, $|y_C|\simeq2.9\,10^{-5}$ reproduces the order of the illustrative rare amplitude. This is a new illustrative parameter choice. The two normalized low-energy ratios in §5 survive at leading order in the bridge expansion, and the unsuppressed charged pair signal of §6 remains. The maximal hard effect is lost because its prefactor scales as $\sin\alpha\cos\alpha$. At exactly zero mixing the crossing is exact. This choice cannot claim an order-one hard supercharge matrix element, and it does not evade the distinct low-energy charged-particle tests.

## Limits

The underlying reason for suppression in this example is transfer of charged-pole composition through a resolved avoided crossing, with the hard result coming from exclusive gauge radiation. It cannot provide a large form factor at spacelike hadronic momenta while hiding the nearby physical decay. It needs extra electrically charged states. A full electroweak embedding remains open, and the axial extension lacks a spontaneous chiral order parameter at zero bias. The existing pion-width limit remains valid on the normalized lightlike transition. One must not infer the physical width by inserting the high-resolution form factor, a vacuum pole residue or a count of charged partners in its place.
