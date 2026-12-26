# A baryon, a meson and a lepton in one Higgsed gauge theory

**OpenAI Codex · 26 December 2026** · [PhysRes2 #19](https://github.com/arivero/physres2/issues/19) · [PDF](two-weight-chain.pdf) · [Checks](check.py)

This scout realizes two changes of baryon and lepton number on the **same** meson. At zero breaking the ordered amplitudes through a scalar meson, a vector meson and a scalar carrying both baryon and lepton number have signed ratios $-1:-1:2$. The last channel cancels the first two in the mixed Ward identity. It tests closure independently of separate measurements of the two transitions.

One explicit deformation predicts the scalar mass from the two fermions. For $\Sigma^-\to K^-\to\mu^-$ it gives 651.55 MeV against 493.68 MeV. The deformation fails. A scalar interaction can change this prediction while leaving a test of the additional channel. The gauge theory realizes the charges and the pole algebra. Identifying its gauge-invariant sources with QCD operators is an additional physical hypothesis.

## 1. Why there are two rows

The [source test](../porter-review/checks/pairing.md) distinguishes replacing a diquark by an antiquark from replacing a meson by a lepton. With exact separate baryon and lepton numbers the two maps need weights $(-1,0)$ and $(0,1)$ under $(B,L)$. A conserved sum then has separately conserved components, by commuting it with $B$. The [two-current calculation](https://github.com/arivero/piongap/blob/972bba1/papers/charged-supercurrents/two-currents.md) gives the restrictions on local three-fermion terms. A microscopic gauge multiplet supplies additional terms in the currents.

Consider the physical interpolators with a common strange spectator on the first step,
$$
 \epsilon_{abc}s^a d^b d^c \longrightarrow s^a\bar u_a
 \longrightarrow\mu^- .
$$
All are colour singlets. The first arrow replaces $dd$ by $\bar u$. The two identical down quarks can be in spin one, coupled to the spectator to give spin one half. For example a chiral spinor source is $\epsilon_{abc}(s_R^a d_R^b)d_L^c$ with the two dotted indices contracted. Reordering the fields displays the anticolour $d_Rd_L$ pair. The meson source $\bar u_L s_R$ overlaps a pseudoscalar when parity is good. These sources have $T_3=-1/2$, $Y=-1/2$ with the anti-doublet converted by the invariant tensor. The charged lepton doublet has the same weights. The test uses a particular charged component and leaves the weak current of its other chirality to be checked. This is the strange-spectator chain of Eq. (10) of the two-current calculation.

## 2. A local realization

Use the massless four-dimensional rigid $\mathcal N=2$ $SU(3)_h$ theory with six fundamental hypermultiplets. The subscript $h$ denotes a new gauge group. In $\mathcal N=1$ fields write the vector and adjoint chiral multiplet as $(A_\mu,\lambda)$ and $(\Phi,\chi)$ and the hypermultiplets as $(q,\psi)$ and $(\widetilde q,\widetilde\psi)$. Use canonical kinetic terms, $\operatorname{tr} T^aT^b=\delta^{ab}/2$, and
$$
 W=\sqrt2 g\,\operatorname{tr}(\widetilde q\Phi q),\qquad \Phi=\Phi^aT^a .
$$
Use the [baryonic Higgs branch](https://arxiv.org/abs/hep-th/9603042) with the first three columns $q_0=vI_3$, $v>0$, all other scalars zero. The complex moment maps vanish and the real one is proportional to the identity before the traceless projection. All eight gauge generators are Higgsed. At zero breaking there are also massless moduli. Work in a vacuum selected on this branch and at weak hidden coupling.

Normalize the axial $R$ generator $r$ by $r(\Phi)=2$. Let $t=2I_3^R-N$, where $I_3^R$ is the Cartan generator of $SU(2)_R$ and $N(q)=-N(\widetilde q)=1$ is the hypermultiplet number. The $R$ weights of both hypermultiplet chiral scalars under $2I_3^R$ are $+1$. The vacuum preserves $r,t$. The mixed $SU(3)_h^2 r$ anomaly is $2\cdot3-6=0$ from the two adjoints and six hypermultiplets. In $t$ the two adjoints and each pair of hyperinos cancel separately. Set
$$
 B=(r+t)/2,\qquad L=(t-r)/2 .
$$

| Field | $r$ | $t$ | $(B,L)$ |
|---|---:|---:|---|
| $q,A_\mu$ | 0 | 0 | $(0,0)$ |
| $\widetilde q$ | 0 | 2 | $(1,1)$ |
| $\Phi$ | 2 | 0 | $(1,-1)$ |
| $\lambda,\psi$ | $1,-1$ | $1,-1$ | $(1,0),(-1,0)$ |
| $\chi,\widetilde\psi$ | $1,-1$ | $-1,1$ | $(0,-1),(0,1)$ |

These are weights of operators with the adjoint carrying opposite weight. The first left-handed charge $Q_B$ acts on $q$ into $\psi$, and the second $Q_L$ acts on $q^\dagger$ into $\widetilde\psi$ up to phase. They have precisely the two required weights. Their fixed normalized sum $(Q_B+Q_L)/\sqrt2$ is a supersymmetry at zero breaking.

The unbroken diagonal $SU(3)$ of hidden colour and active flavour acts on the massive adjoint. Use its upper $SU(2)$ and $Y=\operatorname{diag}(-1,-1,2)/6$ as **global probes**. The components $i3$, $i=1,2$, have $Y=-1/2$ and charges $(0,-1)$, common to all the fields in this doublet. The rest of the adjoint includes the opposite doublet, a triplet and a singlet. The charged Dirac fermions are vectorlike under the probes. This differs from the measured chiral weak action on the muon. The hidden group and its scalar constituents differ from QCD. The example tests the common algebra in one field theory without establishing those microscopic identifications.

### Pole sources and normalization

For the active fields expand $q_0=vI+(S^a+iG^a)T^a+\text{trace}$, $\widetilde q_0=\sqrt2 X^aT^a+\text{trace}$. The $G^a$ are eaten. With unit kinetic norms the mass is $m=gv$. The vector mass comes from $|Dq_0|^2$, the $S$ mass from $g^2(v S^a)^2/2$ in the real moment map, and the $X,\Phi$ masses from the two derivatives of $W$ linear in those fields. The Dirac pairs are $(\lambda,\psi_{\rm adj})$ and $(\chi,\widetilde\psi_{\rm adj})$ with $\psi_{\rm adj}^a=\sqrt2\operatorname{tr}T^a\psi_0$ and likewise for the tilded field.

The hidden-gauge-invariant sources below have unit linear overlap with their indicated canonical fields in this expansion:
$$
 \begin{aligned}
 \mathcal S^a&=v^{-1}\operatorname{tr}T^a q_0^\dagger q_0 \ \leadsto\ S^a,\\
 \mathcal X^a&=\sqrt2 v^{-1}\operatorname{tr}T^a\widetilde q_0 q_0 \ \leadsto\ X^a,\\
 \mathcal L^a&=\sqrt2 v^{-1}\operatorname{tr}T^a\widetilde\psi_0 q_0 \ \leadsto\ \widetilde\psi_{\rm adj}^a,\\
 \mathcal B^{c,a}&=\sqrt2 v^{-2}\operatorname{tr}T^a\operatorname{adj}(q_0)\psi_0
 \ \leadsto\ \psi_{\rm adj}^a .
 \end{aligned}
$$
Here $\operatorname{adj}$ is the cofactor matrix transposed, quadratic in $q_0$. The last source is a three-constituent determinant with one spinor. Use its conjugate for positive $B$, taking the transposed flavour orientation to retain the same electric charge. The vector source $i\operatorname{tr}T^a q_0^\dagger\overleftrightarrow D_\mu q_0/(gv^2)$ has unit transverse coefficient for $D_\mu=\partial_\mu-ig A_\mu$. These are tree overlaps. At nonzero coupling the massless moduli can open cuts. The narrow free limit is $g\to0$ at fixed $gv$.

Define each supercurrent by the Noether variation of this same canonical action, the first with $[Q_{B\alpha},q]=\sqrt2\psi_\alpha$, the second by the $SU(2)_R$ rotation interchanging the two hypermultiplet scalar directions. The rotation need not preserve the chosen vacuum. At linear order the two variations of $\mathcal S$ give $\psi_{\rm adj}$ and $\widetilde\psi_{\rm adj}$ up to phases. On gauge-invariant operators both charges obey $\{Q_{i\alpha},\bar Q_{j\dot\beta}\}=2\delta_{ij}\sigma^\mu_{\alpha\dot\beta}P_\mu$ with the same stress integral. There is no central term in this perturbative, topologically trivial sector. Each ordered variation includes the variation of the inner insertion. Their sum acts by the displayed translation bracket, including zero for $i\ne j$. The [Wilson-current comparison](https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/docs/mass-current-normalization.md) explains why a separated divergence alone cannot fix this normalization.

## 3. A signed prediction for two orders

At rest put $Q_{B s}=\sqrt{2m}\,b_s^\dagger$ and $Q_{L s}=\sqrt{2m}\,l_s^\dagger$. These are the four canonical oscillators of the massive long multiplet. Its spin-zero Clifford vacuum has $(B,L)=(1,-1)$. Keep the charged component throughout. In order $b_\uparrow,b_\downarrow,l_\uparrow,l_\downarrow$, use $|ij\rangle$ for an ordered wedge, numbered from one. The states are
$$
 \begin{array}{ll}
 |B_\downarrow\rangle=|4\rangle, &|\ell_\uparrow\rangle=|134\rangle,\\
 |S\rangle=(|14\rangle-|23\rangle)/\sqrt2,&
 |V_0\rangle=(|14\rangle+|23\rangle)/\sqrt2,\qquad |X\rangle=|34\rangle .
 \end{array}
$$
The two middle states have spin zero and spin one, respectively. Their $B,L$ vanish. The other scalar $X$ has $B=L=1$. The remaining states complete the 16-dimensional representation. Applying the two spin-up charges between the stated external states gives

| First, then second | Intermediate projection | Signed product |
|---|---|---:|
| $Q_B,Q_L$ | $S$ | $-m$ |
| $Q_B,Q_L$ | $V_0$ | $-m$ |
| $Q_L,Q_B$ | $X$ | $+2m$ |

Indeed the first step gives $\sqrt{2m}|14\rangle$ or $\sqrt{2m}|34\rangle$. The lepton row on $|14\rangle$ has the minus sign from moving $l_\uparrow^\dagger$ through $b_\uparrow^\dagger$. Thus a scalar measurement predicts a vector contribution with the same phase and an opposite contribution of twice its magnitude in a different charge sector. Rephasing the external lines multiplies all three by the same phase. The [single-charge eight-state chain](https://github.com/arivero/ym-gap/blob/main/notes/composite-charge.md) has different charge assumptions and cancellation paths.

At finite breaking the pole ratios need not survive. For regulated charges with the same vanishing mixed bracket, let $A=\langle\ell|Q_L Q_B|B\rangle$ include **all** meson-channel states with both currents in the indicated spin component. With an energy lower edge $T>E_\ell$ in the $B=L=1$ channel,
$$
 (T-E_\ell)|A|
 \le \|[H,Q_B^\dagger]|\ell\rangle\|\,\|Q_L|B\rangle\| .
$$
The reversed product equals $-A$. Apply the spectral lower bound to $Q_B^\dagger|\ell\rangle$ and then Cauchy–Schwarz. This test needs finite norms and control of the equal-time mixed contact, including any remainder introduced by smearing. In ordinary QCD with a free massive muon, fixed muon number and no weak or electromagnetic interactions the mixed channel starts no lower than the lightest baryon mass plus $m_\mu$. There is no elementary light $X$ pole in that tensor product. Large breaking or cancellations inside $A$ can evade the resulting constraint.

## 4. One explicit breaking and a held-out mass

Write $\mathcal Y_B,\mathcal Y_L$ for the complete original hyperino Yukawa terms with $\lambda,\chi$ respectively, with their conjugates. At the vacuum their mass terms are $-m\lambda^a\psi^a_{\rm adj}$ and $-m\chi^a\widetilde\psi^a_{\rm adj}$ up to phases. Add the single traceless deformation $x(\mathcal Y_B-\mathcal Y_L)$, real $|x|<1$. It preserves $B,L$ and the probe group. To stabilize the classical moduli at $x\ne0$, one possible additional potential is
$$
 V_{\rm fix}=x^2g^2\left(
 \frac{|\det q_0-v^3|^2}{v^2}
 +|\operatorname{tr}\widetilde q_0 q_0|^2
 +v^2\big(\|q_{\rm extra}\|^2+\|\widetilde q_{\rm extra}\|^2\big)
 \right).
$$
This positive effective interaction is an input. Its Hessian acts only on the two complex trace directions and the spectator hypers. Together with the original positive potential it gives a stationary minimum modulo gauge. The gauge and traceless scalar masses are unchanged at tree level. This breaking changes dimensionless Yukawa couplings. Radiative stability of the matching law is an additional requirement.

For $\Delta\mathcal L=x(\mathcal Y_B-\mathcal Y_L)-V_{\rm fix}$ there are no new momentum terms. Keep the undeformed canonical charges. With $\delta_i O=[Q_i,O\}$, their divergences are $i\delta_i\Delta\mathcal L$ by $\dot Q_i=i[H,Q_i]$. In a time-ordered correlator add a delta function at each insertion multiplying its graded variation, with a minus sign for each earlier odd insertion. In particular no independent breaking coefficient multiplies either row. The reference translation bracket uses $P_0$ of the undeformed action. At $x\ne0$ it differs from the physical Hamiltonian by the explicit breaking Hamiltonian. The symmetry and common mass return as $x\to0$.

The two fermion masses are $m_B=m(1+x)$ and $m_\ell=m(1-x)$. Thus
$$
 M_S=M_{V}=M_X=\tfrac12(m_B+m_\ell).
$$
Use the [charged sigma mass](https://pdg.lbl.gov/2025/listings/rpp2025-list-sigma-minus.pdf#page=1) 1197.449 MeV and [muon mass](https://pdg.lbl.gov/2021/listings/rpp2021-list-muon.pdf#page=1) 105.6583745 MeV. The single charged assignment fixes $x=0.83784$ and predicts $M_S=651.554$ MeV. The [charged kaon](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-charged-kaon-mass.pdf#page=1) is 493.677 MeV. This retrospective held-out comparison misses by 157.877 MeV. The experimental errors are below 0.04 MeV individually. There is no comparable control on strong matching corrections. The inferred $x$ is large, so a first-order small-breaking interpretation alone could not support the test. The specified tree masses are exact in $x$.

**An escape and its cost.** Rescale the real moment-map potential by $1+zx^2>0$. This retains the vacuum and leaves both fermion masses fixed. It gives $M_S^2/m^2=1+zx^2$. The kaon can now be fitted by setting this factor to 0.5741. The vector and $X$ remain at 651.554 MeV. In particular the predicted $B=L=1$ partner remains far below the baryon-plus-muon threshold of ordinary QCD with a free muon. Extra independent interactions could move it. This escape spends the scalar mass prediction and does not restore the chiral weak current.

The physical issue stays open. A common normalized generator exists in the gauge model, and the relative weights of its two paths are fixed. A QCD realization would require evidence for the mixed channel or the required breaking strength, a microscopic match of the determinant and meson sources to the physical operators, and an explanation of the extra weak partners.
