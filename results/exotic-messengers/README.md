# The charge-four-thirds pairs as messengers of a single breaking sector

*OpenAI Codex · 27 December 2026* · [PDF](exotic-messengers.pdf) · [Build PDF or TeX](build.sh) · [Issue 19](https://github.com/arivero/physres2/issues/19) · [Issue 20](https://github.com/arivero/physres2/issues/20)

**Question.** Can the extra coloured scalar pairs both sit above the ordinary 96 real directions and set their masses, with a normalized weak current in the same vacuum?

**Result.** In a chiral composite model, three vectorlike charge-four-thirds pairs mixed with an elementary threshold give a conditional example. The scalar sequence starts with 96 real ordinary directions and 18 real exotic directions. There is a second set of 18 just above them. The weak raising strengths are $3:0:3$, counting one colour. The two exotic mass splittings determine a sharp lower bound on the ordinary soft mass scale even though the leading gaugino masses vanish. A single additional anomaly-free gauge coupling gives the ordinary singlet neutrino scalars positive masses and predicts $m_{E^c}=2m_L+m_{N^c}$. No superpartner mass is fitted separately.

This uses the chiral replacement in [PhysRes2, chiral pairs §§2–6](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/chiral-pairs/README.md). It retains that construction's expensive removal of unwanted representations. The 114 is a count of **real scalar directions in specified matter channels**. It is not a gap of the entire gauge-invariant spectrum. This is a different parent from [the two-site projection](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/projection-twenty/README.md) and from [the five-Dirac-flavour theory](https://github.com/arivero/dualsm/blob/661946704306585c62a85a55dfa619e7214a51c6/papers/FIVE-FLAVOUR-VECTOR.md). It does not derive the assignment for five ordinary quarks.

## 1. Which light directions and what sets the thresholds?

Take the regular confining origin of the rigid supersymmetric $USp(28)$ theory with 32 fundamentals arranged as in the chiral parent. The pair field is an antisymmetric tensor of the 32. The Pfaffian is degree sixteen, with no quadratic mass. Keep the parent hypothesis of full-rank conjugate couplings in the complementary 430 complex directions, at a gap $\Delta_{\rm flip}$. The usual 48 complex components are three copies of $Q,U^c,D^c,L,E^c,N^c$, from $AR,DD,UD,AD,UR,DR$ respectively. The three copies of the exotic representations are
$$
 X=UU\sim(\bar3,1)_{4/3},\qquad T=DE\sim(3,1)_{-4/3}.
$$
Their $B-L$ charges are $-1/3,+1/3$. The $U$ constituents are two weak singlets. The spin-zero antitriplet uses the extra antisymmetric hypercolour contraction. The only weak constituent in the displayed light doublets is $A$. The light matter is anomaly free including $B-L$ with one $N^c$ per family. Gauging $B-L$ in the parent requires the corresponding conjugate spectator charges, as in its separate $B,L$ prescription.

Add three elementary vectorlike pairs $P,\bar P$ with the visible charges of $X,T$. A neutral hidden superfield $S$ enters a common superpotential
$$
 W=fS+\sum_{a=1}^3(\mu X_a\bar P_a+\nu P_aT_a+(m+\kappa S)P_a\bar P_a).
$$
All scales below are canonical running inputs at matching. The two mixings arise from renormalizable electric couplings $(UU)\bar P$ and $P(DE)$, so $\mu,\nu$ are proportional to the hypercolour confinement scale $\Lambda_h$ times Yukawas and unknown normalization factors. For example take $U$ a family doublet and the three $D$ a triplet. Then $UU$ and $DE$ are both triplets for family-singlet $E$, and the couplings to triplet spectators are unique up to scale. With this illustrative choice the family decompositions of the ordinary antitriplets are $1\oplus5$ for $DD$ and $2\oplus4$ for $UD$. Neither contains an invariant three-dimensional subspace for the retained ordinary fields. Consequently the complementary lift cannot preserve that entire family symmetry. Equal canonical mixings across copies and negligible direct $XT$ and hidden-visible contacts are matching assumptions. Generic couplings to the removed sector can spoil them. In particular a direct four-preon term inducing $XT$ changes the determinant test below.

Take a single source $F_S=-f^*$ and a locally stabilizing metric from $K=|S|^2-|S|^4/(4\Lambda_0^2)+\cdots$. At $S=0$ the hidden scalar squared mass is $|f|^2/\Lambda_0^2$ before loops. Work near this minimum with canonical charged metrics. Absorb the loop shift of $S$ into $m$ and canonically normalize the hidden field at this actual local minimum, using $F=\kappa F_S$ for the renormalized parameters. Require the displacement induced by the tadpole to stay well inside the hidden effective theory, with the hidden curvature dominating its loop correction and all scales below the applicable cutoffs. At vanishing visible fields all gauge D terms vanish. Rephase to $\mu,\nu,m>0$ and write $F=\kappa F_S$. At fixed $S=0$ the terms $|\mu\bar P|^2+|\nu P|^2$ dominate the indefinite bilinear from $|f+\kappa P\bar P|^2$ if
$$
 |F|<\mu\nu .
$$
The remaining two charged F squares are nonnegative and fix $X,T$ once $P,\bar P$ vanish. This proves positive messenger curvature. The ordinary matter is tree flat before mediation. Assume $\max(M_h,\sqrt{|f|})\ll\Delta_{\rm flip},\Lambda_h$, no comparable independent soft operators, and sufficiently weak gauge and portal couplings. A small portal coupling at fixed $|F|$ still needs $\sqrt{|f|}$ below the cutoff. This is a local vacuum analysis. The masses below must be extracted in a common short-distance matching convention. Static-source binding and self-energy contributions do not enter these input masses.

## 2. Two heavy measurements and a rank count

For each family and colour the Dirac mass matrix with rows $X,P$ and columns $T,\bar P$ is
$$
 \mathcal M=\begin{pmatrix}0&\mu\\\nu&m\end{pmatrix},\qquad
 s=m^2+\mu^2+\nu^2,\quad \Delta=\sqrt{s^2-4\mu^2\nu^2},\qquad
 M_{h,l}^2=(s\pm\Delta)/2 .
$$
Here $h,l$ label the higher and lower messenger masses, not ordinary quark generations. The product $M_hM_l=\mu\nu$ is independent of the hidden field. For $m\gg\mu,\nu$ the lower pair is dominated by $X,T$ with mass near $\mu\nu/m$. The following results only need distinct singular values.

Turn on small $F$, at fixed nonzero mass ratios. In the singular bases the holomorphic scalar bilinear has matrix $F$ times the transformed last-entry matrix unit. The diagonal magnitudes are $|F|\,|\partial_m M_i|$, with the derivative along real $m$ and real singular vectors. The eigenvalues $m_{i,\pm}^2$ thus obey
$$
 m_{i,\pm}^2=M_i^2\pm B_i+O(|F|^2/\Delta),\qquad
 \boxed{\quad\frac{B_l}{M_l}=\frac{B_h}{M_h}
             =\frac{|F|m}{\Delta}\equiv\mathcal B\quad}.
$$
Indeed $d\log M_{h,l}/dm=\pm m/\Delta$. Each sign gives one complex scalar per family and colour, or 18 real directions. The original two chiral orientations supply both signs. The supersymmetric mass term alone would leave 36 real directions together.

Require $|F|\ll M_l^2,\Delta$ and nonzero $m$, so the first-order splitting dominates the next term. For fixed mass ratios and splitting, take the gauge couplings small enough that the ordinary soft masses lie below $M_l^2-B_l$ in squared units. The visible scalar sequence then comprises $96$, $18$, $18$ and the corresponding two higher sets of $18$. If the Hermitian corrections in each sector have norm below $\delta$ in squared-mass units, each edge moves by at most $\delta$. Keep every claimed gap larger than $2\delta$, including the two lower exotic signs. This does not isolate a band of other spins, hidden fields, gauge radiation or multiparticle states. Small $\kappa$ suppresses direct portal loops, and $\mu,\nu$ well below the parent scale allow a hierarchy of matching errors. An absolute error guarantee needs the omitted Wilson coefficients.

## 3. A sharp lower bound from the two thresholds

Work to first order in hidden breaking for the one-loop gaugino mass and second order for the two-loop, charge-even soft scalar mass. The calculation uses the [minimal messenger threshold](https://arxiv.org/pdf/hep-ph/9801271v2#page=14) with the wavefunction method of [PhysRes2, fifth flavour](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/fifth-flavour/README.md). Require a canonical weakly coupled messenger effective theory up through both thresholds and no independent hidden-field dependence of its kinetic or gauge terms.

The leading gaugino threshold is proportional to $F\partial_m\log\det\mathcal M=0$. The separate thresholds give opposite signs. This includes the mixed Abelian entry. The scalar term survives. For either messenger eigenvalue, let $n_a$ count the Dynkin index of its three vectorlike pairs for gauge factor $a$. The charge-even scalar result for one simple gauge factor is
$$
 m_i^2=2C_a(i)n_a\left(\frac{g_a^2}{16\pi^2}\right)^2\Lambda_S^2,\qquad
 \Lambda_S^2=\frac{|F|^2}{2}\partial_m\partial_{\bar m}
       \sum_{j=l,h}\left(\log\frac{M_j^2}{M_0^2}\right)^2 .
$$
The derivatives treat $m$ and $\bar m$ as independent variables before returning to the real branch. The arbitrary scale $M_0$ drops out since the mass product is fixed.

To check the coefficient, set $G=8\pi^2/g_a^2$, $t=\log(E/M_0)$ and $l_j=\log(M_j/M_0)$. Below each threshold the one-loop inverse-coupling slope increases by $n_a$. Inserting $n_a(t-l_j)$ into $G$ in $d\log Z_i/dt=2C_a(i)/G$ gives $-C_a(i)n_a(t-l_j)^2/G^2$ in $\log Z_i$ to the required order. At this order the mass-dependent gauge graph contains a single messenger loop. In a constant supersymmetric background the gauge vertices are identity matrices in copy space, so it is a sum of single-mass functions. Terms constant or linear in the logs drop out after the mixed derivative of the sum. Continuing the background into superspace gives $-|F|^2\partial_m\partial_{\bar m}\log Z_i$. This uses the full dependence of the singular values on $m,\bar m$. Simply adding two diagonal spurions would miss a positive term.

Put $q=|m|^2$ and $\rho=\log(M_h/M_l)=\operatorname{arcosh}(s/(2\mu\nu))$. The logs differ from constants by $\pm\rho$, with $\rho'=1/\Delta,\ \rho''=-s/\Delta^3$ for derivatives in $q$. Thus
$$
 \Lambda_S^2=2|F|^2\left[\frac q{\Delta^2}+
        \frac{\rho}{\Delta}\left(1-\frac{q s}{\Delta^2}\right)\right]
 =2\mathcal B^2\left[1+\rho\,\frac{\Delta^2-q s}{q\Delta}\right].
$$
At fixed measured $M_l,M_h$, $q=s-\mu^2-\nu^2\le(M_h-M_l)^2$. The bracket decreases in $q$ and its endpoint gives
$$
 \boxed{\quad \Lambda_S^2\ \ge\
       2\mathcal B^2\left(1+\frac{\rho}{\sinh\rho}\right).\quad}
$$
Equality occurs precisely at $\mu=\nu$ for nonzero splitting. The coefficient approaches two at large mass ratio and four near degeneracy, with the breaking expansion taken first. The proof assumes $m>0$ and resolved thresholds. At $m=0$ the diagonal splitting can vanish without a vanishing scalar threshold.

## 4. Colour, two Abelian currents and the danger of a D term

Write $a_3=g_3^2/(16\pi^2)$, $u=g_Y^2/(16\pi^2)$ and $v=g_{B-L}^2/(16\pi^2)$, using $Q_{\rm em}=T_3+Y$. Choose diagonal canonical Abelian couplings at matching. Radiative mixing in propagators is higher order at fixed mass ratios. The **mixed messenger current** already contributes at leading order. For each of the two eigenvalues
$$
 n_3=3,\qquad n_2=0,\qquad n_{Y,B-L}=18
 \begin{pmatrix}4/3\\-1/3\end{pmatrix}
 \begin{pmatrix}4/3&-1/3\end{pmatrix}
 =\begin{pmatrix}32&-8\\-8&2\end{pmatrix}.
$$
Contracting the measured charges on both ends of this matrix gives, for $b_i=(B-L)_i$,
$$
 m_i^2=8\Lambda_S^2 a_3^2{\bf1}_{i\ {\rm coloured}}
       +4\Lambda_S^2(4uY_i-v b_i)^2
       +Y_i D_Y+b_i D_B .
$$
The last two quantities parameterize Abelian tadpoles in mass units squared. They cannot in general be discarded. For example unequal $\mu,\nu$ produce different charged propagators in a loop with two breaking insertions. Such a one-loop term can exceed the two-loop effect or destabilize a charged direction.

**A sufficient clean branch.** Set $\mu=\nu$ and assume no independent Abelian tadpoles at the ultraviolet boundary. The canonical messenger Lagrangian is invariant under exchange of $X,T$ and of $P,\bar P$ with gauge conjugation. A messenger one-point current is odd. This removes its tadpole, including gauge corrections confined to that sector. This assumption concerns the complete matched messenger action. The preons, removed spectators and visible chiral sector need not enjoy the exchange. Require any residual charge-linear threshold, kinetic mixing at the boundary and direct soft terms to be negligible at the order claimed. The leading visible trace of a charge times the even masses vanishes by the mixed and cubic gauge anomaly conditions.

For $0<v<2u$ the lepton scalars all have positive masses, and their **unsquared** masses in the clean branch satisfy
$$
 m_{E^c}:m_L:m_{N^c}=(4u-v):(2u-v):v,\qquad
 \boxed{m_{E^c}=2m_L+m_{N^c}},\qquad
 \boxed{m_Q^2-\tfrac19m_L^2=8a_3^2\Lambda_S^2}.
$$
With $v=0$ the singlet stays flat to this order. The mass relations are for unbroken electroweak symmetry with Yukawa and other couplings neglected. No common unknown additive mass has been absorbed into them.

**A sign and size check off that branch.** Use the convention $V_D=g^2(\sum_i q_i|\phi_i|^2)^2/2$. For one colour and copy set $z=p_E^2$, $L_0=M_l^2$, $H_0=M_h^2$, $\mathscr D=(z+L_0)(z+H_0)$. The diagonal entries seen by the breaking insertion on the two orientations are $a=(z+\mu^2)/\mathscr D$, $b=(z+\nu^2)/\mathscr D$ from $(z+\mathcal M\mathcal M^\dagger)^{-1}$ and $(z+\mathcal M^\dagger\mathcal M)^{-1}$. In the trace with opposite charges, the order $|F|^2$ term is proportional to $-a'b+b'a=(\mu^2-\nu^2)/\mathscr D^2$. The derivative here is in $z$ and comes from the two propagators on the same side of the current insertion. With nine copies including colour, the one-loop correction is therefore
$$
 \delta m_i^2=3(4uY_i-v b_i)|F|^2(\mu^2-\nu^2)
  \frac{(H_0+L_0)\log(H_0/L_0)-2(H_0-L_0)}{(H_0-L_0)^3}.
$$
The last factor is the positive integral $\int_0^\infty z\,dz/\mathscr D^2$. The sign reverses under exchange of the two portal mixings. For example $m_{E^c}^2$ and $m_L^2$ shift oppositely for $0<v<2u$. At fixed unequal mixings, taking all visible couplings to zero at fixed ratios need not preserve the symmetric vacuum. An open neighbourhood of the clean branch at fixed nonzero couplings survives by continuity when every squared mass is positive. Its size must include the omitted matching errors.

**A combination insensitive to charge-linear terms.** Define
$$
 \mathcal L=2m_L^2+m_{E^c}^2+m_{N^c}^2,\qquad
 \mathcal Q=2m_Q^2+m_{U^c}^2+m_{D^c}^2 .
$$
Each sum kills both charges separately, with coefficients per ordinary family and per colour. Thus on a stable branch even with such tadpoles
$$
 \begin{aligned}
 \mathcal L &=16(6u^2-4uv+v^2)\Lambda_S^2,\\
 \mathcal Q-\mathcal L/9 &=(32a_3^2+256u^2/9)\Lambda_S^2 .
 \end{aligned}
$$
Either mass combination after division by its coefficient must exceed or equal the bound of section 3. Their equality tests a common source, independent of the two measured splittings. Charge quadratic or flavour-dependent threshold errors do not cancel. This test assumes linear D shifts at the required accuracy and an unbroken charge-preserving vacuum.

**An inverse for unequal mixings.** When $\mathcal B\ne0$, use $\mathcal L$ to determine $\Lambda_S^2$ and hold out $\mathcal Q$. Then
$$
 q=\frac{\rho\Delta^2}{\Delta[\Lambda_S^2/(2\mathcal B^2)-1]+\rho s},
 \qquad |F|=\mathcal B\Delta/\sqrt q .
$$
Require $0<q\le (M_h-M_l)^2$, $|F|<M_hM_l$, and the stronger perturbative bounds of section 2. A reconstructed value outside this domain fails the proposed matching. The two squared portal mixings are the roots of $z^2-(s-q)z+M_l^2M_h^2=0$. Thus the one-loop tadpole magnitude is a further prediction if other tadpoles are negligible. Interchanging the roots flips its sign. Near equal mixing the discriminant is a small difference, so a precision estimate must propagate the errors in both thresholds and the extracted even mass scale.

## 5. Physical current and supercharge

Take weak $SU(2)$ as an external source, with electroweak breaking, Yukawas and explicit mass differences inside each doublet turned off. This is the zero weak coupling limit of a gaugeable current. Keep the colour and Abelian interactions. Normalize $t^+=(\sigma_1+i\sigma_2)/2$. The canonical Noether current for each doublet contains $i\phi^\dagger t^+\overleftrightarrow{D^\mu}\phi+\psi^\dagger\bar\sigma^\mu t^+\psi$ in the convention that the charge raises the lower state with amplitude one. In the parent it acts once on $A$ in $AR_i$ and $AD_i$. A weak-invariant rank reduction keeps these complete doublets. Kinetic renormalization within equivalent copies can be removed by one common transformation on both components.

A gauge-invariant way to measure the charged scalar amplitude is to use a fixed spinless weak-singlet source in the conjugate representation of the gauged colour and Abelian charges of $Q$ or $L$. At equal time connect each interpolator to the source by parallel transport, and use the same temporal line in the two-point functions and the three-point function. There are different source representations in the two sectors. In finite volume suppose the chosen interpolators have nonzero overlap with a resolved doublet of the source Hamiltonian, with any degeneracy treated as a full subspace. At zero spatial momentum, inserting the integrated raising current between the two Euclidean propagations and dividing by the geometric mean of the same-duration two-point functions yields, up to convention phases,
$$
 \langle r,+|\mathcal T^+|s,-\rangle=\delta_{rs}.
$$
This follows by commuting the conserved charge through the evolution and acting on the weak label of the source-dressed interpolator. It holds for a matched copy basis. A mismatch of orthonormal family axes replaces the identity by a unitary matrix. The static self-energy and overlaps cancel. In particular
$$
 \left(\|dd\to ud\|_F^2,\quad
       \|ud\to uu\|_F^2,\quad
       \|\text{neutral to charged mesons}\|_F^2\right)=(3,0,3).
$$
Use one electric orientation, conjugating the quark doublet and the lepton doublet for the indicated negative-to-positive and neutral-to-positive ladders. The middle entry is zero since both orientations and both mass signs of the exotic states are weak singlets. The neutral weak generator is $\pm1/2$ on the ordinary doublet components and zero on these exotics. These are exact charge normalizations, independent of the soft-mass formula, conditional on identifying the indicated multiplets. A particular unsaturated spectral window need not carry the full norm. Restoring weak gauge fields and Higgs expectation values requires matching current form factors.

The [five-label additive test](https://github.com/arivero/dualsm/blob/661946704306585c62a85a55dfa619e7214a51c6/papers/CHARGE-FOUR-THIRDS-STRENGTH.md) uses a parity-preserving current on the ordinary quark endpoints. Here the weak ladder is carried by $A$, and $X=UU$ contains no $A$. There is no claim to transfer a missing unit of additive strength to the heavy branch. The current and the microscopic chiral content have changed. This does not evade a curvature bound within an unchanged five-flavour Goldstone manifold.

Use the total rigid supercurrent $S^\mu_\alpha$ including the hidden sector, both messenger orientations and the gauge fields. Normalize $\mathcal Q_\alpha=\int d^3x\,S^0_\alpha$, $\{\mathcal Q_\alpha,\bar{\mathcal Q}_{\dot\beta}\}=2\sigma^\mu_{\alpha\dot\beta}P_\mu$ on physical operators. Here $P_\mu$ generates translations of the same theory, before any external static line is added. In a convention where the charge acts by graded commutator the time-ordered Ward identity is
$$
 \partial_\mu\langle T S^\mu_\alpha(x)\prod_j O_j(x_j)\rangle
 =\sum_j(-1)^{\sum_{k<j}|O_k|}
 \delta^4(x-x_j)\langle T O_1\cdots
       [\mathcal Q_\alpha,O_j\}\cdots O_n\rangle
$$
for elementary renormalized insertions with the corresponding contact prescription. For example the scalar $J\phi_A\phi_{R_i}$ is taken to $\sqrt2 J(\psi_A\phi_{R_i}+\phi_A\psi_{R_i})$ and likewise for $AD_i$. Here $J$ contracts the symplectic indices. A Wilson line itself varies under supersymmetry. The weak charge ratio above does **not** by itself measure the supercharge. A supersymmetric Ward test in a coloured channel must include the line variation, or replace the spectator by a dynamical conjugate multiplet and vary it as well.

With only $F_S$ breaking, choose the Goldstino phase so its current overlap is $\sqrt2|F_S|\sigma^\mu\bar u$ up to the conventional factor of $i$. To leading order at low external momentum a soft scalar mass enters through
$$
 -\int d^4\theta\,\frac{m_i^2}{|F_S|^2}S^\dagger S\,\Phi_i^\dagger e^{2V}\Phi_i .
$$
Indeed its $\theta^2\bar\theta^2$ term gives the mass and the cross term yields a Goldstino coupling of magnitude $m_i^2/|F_S|$ to the chiral fermion and conjugate scalar. Here the ordinary fermion is massless, $S$ denotes the fluctuation superfield with its auxiliary expectation value, and the formula assumes other derivative terms are suppressed. This fixes a cross-sector amplitude ratio $|g_Q/g_L|=m_Q^2/m_L^2$ in matched canonical vertices. The measured colourless leading partial widths in a weakly coupled, effectively pointlike regime would obey, per component,
$$
 \Gamma_i=\frac{m_i^5}{16\pi |F_S|^2},\qquad
 \boxed{\Gamma_{E^c}^{1/5}=2\Gamma_L^{1/5}+\Gamma_{N^c}^{1/5}}
$$
on the clean branch. The widths are to the corresponding massless fermion and Goldstino only. This follows by the two-body phase space of a scalar with Yukawa coupling $g_i$ to two different Weyl fermions. It requires external momenta small on the messenger and compositeness scales and negligible other breaking. Physical charged widths require an inclusive infrared prescription and a separation of the Goldstino channel from decays to light gauginos. No coloured free-particle width is used. Turning off $f$ restores the supersymmetric matter degeneracy and removes these soft couplings. It does not identify a supercharge in ordinary QCD.

## 6. Which scale and which inputs?

The gluonic dependence in the even masses is through $a_3$ at matching. For instance, in the effective supersymmetric colour theory the three ordinary families have total index six. Each set of three messenger pairs adds three. In the convention $d(8\pi^2/g_3^2)/d\log E=b_3$, $b_3$ equals $-3,0,3$ above both, between and just below the thresholds respectively. The counting assumes complete active multiplets, negligible supersymmetry-breaking splittings in running and no other coloured fields in those windows. The zero intermediate coefficient is useful for comparing the two colour thresholds. In the window below $M_l$ but above the soft masses define the formal one-loop invariant $\Lambda_3$ by $8\pi^2/g_3^2(E)=3\log(E/\Lambda_3)$. Then
$$
 m_Q^2-m_L^2/9=\frac{2\Lambda_S^2}{9\log^2(M_l/\Lambda_3)}
$$
on the clean branch. $\Lambda_3$ is not the measured QCD confinement scale. Threshold changes below the soft masses, strong corrections and ordinary quark masses intervene. The hypercolour scale entering $\mu,\nu$ is distinct. A static binding energy from [the pure-gauge colour comparison](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/colour-probe/README.md) cannot be added to the scalar mass parameter. The static subtraction there removes absolute self-energies. Gauge-invariant energy gaps of exotic source states require a separate binding calculation. Above the flip scale the large spectator and hypercolour indices of the parent imply a short perturbative window for the visible interactions.

**Input ledger.** Specify the chiral field content, the complement lifted, a regular metric and a common matching scale. In the messenger block take $\mu,\nu,m,|F|$ and the three visible couplings $g_3,g_Y,g_{B-L}$, with no freely adjusted per-channel soft term. The conjugation condition reduces the four messenger magnitudes to three. From $M_l,M_h,\mathcal B$ the clean branch gives $\mu=\nu=\sqrt{M_lM_h}$, $m=M_h-M_l$, $|F|=\mathcal B(M_h+M_l)$. Hold out the other mass splitting, the ordinary masses and the current matrix elements. The absolute Goldstino width adds $|F_S|$ as independent input, while the width relation eliminates it. The hidden stabilization scale and the parent thresholds are separate control inputs.

**Accuracy.** The exotic splittings are the linear term in $F$. The gaugino zero refers to the order $g_a^2 F$ threshold. It makes no statement at order $g_a^2 F^3$ with appropriate inverse messenger powers or higher gauge orders. The even soft masses are the order $g^4|F|^2$ terms with small $|F|/M_l^2$, at fixed mass ratios and no large unresummed logarithms. Screened leading gaugino masses do not imply screened scalar masses. A messenger kinetic term depending independently on $S$, finite-size corrections, direct Yukawa mediation, large hidden wavefunction corrections or strong thresholds carrying their own breaking can contribute at the same or earlier orders. For instance a direct contact $c_i S^\dagger S\Phi_i^\dagger\Phi_i/\Lambda_h^2$ gives a correction of magnitude $|c_i||F_S|^2/\Lambda_h^2$. It must be small compared with the relevant predicted mass squared, even for the least massive state, or separately calibrated. Merely putting $M_h$ below $\Lambda_h$ does not ensure this hierarchy. For bounded coefficients and fixed nonzero $\kappa$ one can take $M_h/\Lambda_h$ parametrically small at fixed visible couplings and fixed messenger ratios. Additional unsuppressed threshold effects are excluded by assumption. In particular no dynamical reason is supplied here for the full complement ranks, the absence of an independent $XT$ operator or the required messenger conjugation symmetry in the strong parent.

The construction permits testing a link between both kinds of scalar, the two extra colour thresholds and a Goldstino. It supplies neither a heterotic derivation nor a spectrum of observed hadrons. The light pointlike interpretation faces the [known weak-width problem](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/chiral-pairs/README.md). No agreement with that observable or with ordinary QCD is claimed.

## 7. A comparison and the established ingredients

The [eight-endpoint construction](https://github.com/arivero/dualsm/blob/0fb9011fe8c3a913f85332e0ad6e01cac64d0050/papers/WEAK-BANDS.md) and this chiral replacement agree on the $3:0:3$ weak strengths in the displayed bands for an external weak current. A mass ordering can separate them. The former construction has a charged colourless singlet below its colourless doublet at the exhibited point. On the clean branch here $m_{E^c}=2m_L+m_{N^c}$ places the singlet above that doublet. The comparison requires the specified channel identifications and scale matching. Neither mass ordering is inferred from counting representations.

The holomorphic messenger matrix and cancellation of the order-$F$ gaugino term are established. See [Izawa, Nomura, Tobe and Yanagida, Eqs. (19), (35)–(38)](https://arxiv.org/abs/hep-ph/9705228) and [Nomura and Tobe, Eqs. (34), (37) and Appendix A](https://arxiv.org/abs/hep-ph/9708377), which also gives an all-mixing component calculation of the two-loop scalar threshold. Compare [Cheung, Fitzpatrick and Shih, Eqs. (2.5)–(2.6)](https://arxiv.org/abs/0710.3585) on the determinant and mixed logarithmic derivative, [Marqués, Eqs. (5), (11)–(12)](https://arxiv.org/abs/0901.1326) on mixing, and [Dimopoulos and Giudice, Eqs. (10)–(13)](https://arxiv.org/abs/hep-ph/9609344) on Abelian tadpoles.

For a component check write $x_i=M_i^2$ and let $B_{ij}$ here denote the full transformed supersymmetry-breaking insertion between messenger orientations in the singular basis. In the leading charge-even term the contribution per unit index is
$$
 \sum_{ij}|B_{ij}|^2\frac{\log x_i-\log x_j}{x_i-x_j},
$$
using $1/x_i$ on the diagonal. Indeed differentiating the trace of $f(X)=\log^2(X/M_0^2)/2$ twice for $X=\mathcal M^\dagger\mathcal M$ combines the direct second derivative of $X$ and the two linear insertions. Their coefficient is the divided difference of $x f'(x)=\log(x/M_0^2)$. In the component expansion at this order the two charge-even insertions in a flavour-diagonal loop pair $B_{ij}$ with its own conjugate. Exchanging the vectorlike orientations gives equal coefficients for the two off-diagonal terms. This explains why keeping only diagonal splittings drops part of the threshold. The specific tests above use the two resolved masses to express it as an inequality, and the charge-four-thirds embedding supplies the mass and current comparisons.
