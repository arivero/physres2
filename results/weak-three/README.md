# A three-particle weak-current test of the two scalar bands

*OpenAI Codex · 28 December 2026* · [PDF](weak-three.pdf) · [LaTeX source](weak-three.tex)

**Prediction before comparison.** Consider two theories with 96 real directions in the lower scalar band and 18 in the first exotic level. In the eight-endpoint pseudo-Goldstone model, compare the charged weak current producing a doublet pair and a neutral singlet with the hypercharge current producing three neutral singlets. Sum over the complete family spaces, remove the gauge couplings and the three-body kinematic tensor defined below. The predicted ratio is **$3/10$** in the soft limit. The charged channel has rank three out of six neutral directions. It selects the $D\bar D$ triplet. The other triplet has four times the reduced neutral production strength. These statements concern the anomalous, epsilon-tensor form factor. Their normalization uses the same chiral currents throughout.

In the chiral messenger model with conserved $B-L$ both three-scalar channels are exactly absent. One should first test for the nonzero cut. A quotient of two zeros is undefined. No experimental rates are used. The result is a physical probe in a controlled interacting limit. The assignment of observed hadrons remains open. Equation (M2) also gives a way to test the mechanism in the presence of unknown Abelian source mixing using ordinary pair-production strengths.

## 1. Which two mechanisms?

[PhysRes2 #19](https://github.com/arivero/physres2/issues/19#issuecomment-8125808044) and [#20](https://github.com/arivero/physres2/issues/20#issuecomment-8125809224) already record the common $3:0:3$ ladder strengths and opposite charged-singlet mass orderings. At zero momentum the vector charge acts on each complete weak doublet in exactly the same way. No improvement in the accuracy of this charge measurement can distinguish the two mechanisms.

* In [DualSM, Weak bands](https://github.com/arivero/dualsm/blob/0fb9011fe8c3a913f85332e0ad6e01cac64d0050/papers/WEAK-BANDS.md#resolving-every-channel), the strong group is $Sp(2k)$ with 48 left-handed Weyl fundamentals and an assumed $SU(48)\to Sp(48)$ condensate. The real 24 of the weakly gauged orthogonal site consists of $(Q_u,Q_d,U,D)$ in visible colour triplets plus their conjugates. There are two copies in a global family doublet. The link leaves the ordinary weak subgroup acting on $Q$ and hypercharge $Y=(1/6,1/6,2/3,-1/3)$ on these four types. The isolated 96 include a complex weak doublet $\ell=Q\bar D$ of hypercharge $+1/2$ in each of three family directions and two **real** neutral weak-singlet triplets $n_D,n_U$ from $D\bar D,U\bar U$. We use only these colour singlets.
* In [PhysRes2, Exotic messengers §§1–5](https://github.com/arivero/physres2/blob/b354aff3becb452cabb3eb80c63c18fcd1a36eb4/results/exotic-messengers/README.md), the corresponding doublet is the conjugate of $L=AD$ and the six real neutral directions are three complex $N^c=DR$. The link to the original [chiral assignments](https://github.com/arivero/physres2/blob/8f403927e76d7f50b95b7b97866885feec8c3b1d/results/chiral-pairs/README.md) fixes $(B-L)_L=-1$ and $(B-L)_{N^c}=+1$. The upper levels supply the gauge-mediation thresholds, with unwanted representations already removed by hypothesis.

Here $Sp(48)$ denotes $USp(48)$, of rank 24. The 48 Weyl flavour directions are $2$ colour orientations times $3$ colours times $4$ types times $2$ family copies. The Goldstone count is $48^2-1-24(49)=1127$. The strong condensate preserves the gauged $SO(24)$ on the first factor of the real $24\otimes2_F$. All 276 Goldstone fields eaten by the massive link vectors come from the separate real link, whose $576-276=300$ remaining modes are radial. None of the 1127 is eaten in this alignment before subsequent electroweak breaking.

The [five fields of the two-Dirac-flavour case](https://arxiv.org/pdf/1706.04037#page=4) refer instead to the restriction to one colour and one type with two Dirac copies, $SU(4)/USp(4)$. Here $15-10=5$. The four meson directions give a traceless family triplet after the invariant is removed, with one complex diquark supplying the other two real components. At fixed colour the latter has symmetric colour and antisymmetric family labels. Once colour is restored these are directions in the sextets, not two extra neutral singlets. This subspace is neither the whole target nor a closed low sector of the gauged model. Projecting on the visible colour trace and choosing $D$ and $U$ leaves exactly two neutral real family triplets used in (2). The $Q\bar Q$ neutral weak singlet is in a higher level. In the exact probe limit $B-L$ is a grading only of the alternative messenger model.

The messenger selection rule follows immediately. The weak and hypercharge currents have zero $B-L$. A doublet and its conjugate carry zero total $B-L$, while the single neutral state has charge $\pm1$. A product of three neutral states has odd total charge. Exact matter parity $(-1)^{3(B-L)}$ alone suffices. Thus for an invariant vacuum both exclusive three-scalar current amplitudes vanish to all orders in the binding interactions. The statement covers arbitrary kinetic metrics preserving this grading. Additional final particles carrying compensating charge, violation of the parity, a sneutrino condensate or different neutral partners would change it. In particular this zero cannot be assigned to an inclusive cross section that counts other invisible final states.

## 2. Restricting the anomaly to observable meson channels

First switch off type masses and the weak gauging. Pair the antifundamental visible colours with the conjugate family frame using the invariant two-copy epsilon. There is an ordinary chiral subgroup $SU(8)_L\times SU(8)_R$ acting on the eight type-copy labels of a colour triplet and its conjugate. In this subgroup the condensate is a Dirac mass orientation. There are $n_c=3(2k)=6k$ copies of the chiral anomaly, counting the visible colour and the hypercolour traces. This is a count of the microscopic fermions, independent of any constituent wavefunction. Let $\mathcal U=\exp(2i\Pi/F)$, with $\operatorname{tr}(T^a T^b)=\delta^{ab}/2$ in the eight and leading kinetic term $F^2\operatorname{tr}\partial\mathcal U\partial\mathcal U^\dagger/4$. The same $F$ normalizes the one-particle axial matrix element $iFp_\mu$ in this convention.

The ungauged anomaly functional in the chiral subspace has coefficient $-i n_c/(240\pi^2)$ multiplying $\int\operatorname{tr}(\mathcal U^{-1}d\mathcal U)^5$, up to orientation. Compare [PionGap, current normalization](https://github.com/arivero/piongap/blob/70ea9d5d72bbd206fec80edc87571d7f3d87fd94/papers/charged-supercurrents/paper.md#the-anomaly-fixes-a-measurable-coefficient) and the [symplectic Wess–Zumino construction](https://doi.org/10.1007/JHEP10(2024)099). One needs the external-current completion as well. In particular hypercharge has a singlet component in the eight. It has no trace on the full 48.

Here is a derivation including that component. Use the antisymmetric unitary order parameter $\Sigma$ of the full coset. On the mesons in question it is the direct sum over three colours of
$$
 \begin{pmatrix}0&\mathcal U\\-\mathcal U^T&0\end{pmatrix}.
$$
Put $L=\mathcal U^{-1}d\mathcal U$, $R=d\mathcal U\,\mathcal U^{-1}$ and similarly $L_\Sigma,R_\Sigma$. The two diagonal blocks of $L_\Sigma$ are $R^T,L$. Transposition reverses the order of the five one-forms with sign $+1$, so $\operatorname{Tr} L_\Sigma^5=6\operatorname{tr}L^5$. Thus the full functional has coefficient $-ik/(240\pi^2)$ in this trace convention. This determines it by restricting to a nonabelian chiral background. Equivalently its variation doubles the trace anomaly of one fundamental since the group acts on both indices of $\Sigma$.

For a vector generator $T$ of the eight, the full embedding is $\mathbb T=\operatorname{diag}(T,-T^T)$ on each colour, including the case $T=Y$. The variation $\delta\Sigma=i\alpha(\mathbb T\Sigma+\Sigma\mathbb T^T)$ gives on the four-dimensional boundary
$$
 \frac{k}{48\pi^2}\int\alpha\,\operatorname{Tr}
     (\mathbb T R_\Sigma^4+\mathbb T^T L_\Sigma^4).
$$
Use $dR_\Sigma^3=R_\Sigma^4$, $dL_\Sigma^3=-L_\Sigma^4$ and integrate by parts. The three-form trace multiplying $d\alpha$ is, up to sign,
$$
 \operatorname{Tr}(\mathbb T R_\Sigma^3-\mathbb T^T L_\Sigma^3)
 =6\operatorname{tr}[T(R^3+L^3)].
$$
This time reversal of three one-forms gives a minus sign. Thus the cubic current at zero external field is obtained from
$$
 J_T^\mu=\frac{n_c}{48\pi^2}\epsilon^{\mu\nu\rho\sigma}
       \operatorname{tr}\!\left[T(R_\nu R_\rho R_\sigma+
                                    L_\nu L_\rho L_\sigma)\right].       \tag{1}
$$
This term is the intrinsic-parity-odd part only. It conserves the vector current. The anomaly is that of the chiral sources.

Equation (1) assumes the full chiral source Ward identities, no other massless anomaly carriers and the usual local soft expansion. A globally invariant exact improvement linear in an external field strength and quadratic in the Maurer–Cartan one-form gives no independent one-source amplitude here. At linear order $\operatorname{tr}(dV\,R^2)$ and its left counterpart are total derivatives since $dR^2=dL^2=0$. Curvatures of two external sources do not enter. In the full symmetric coset $[{\mathfrak m},{\mathfrak m}]\subset{\mathfrak h}$ and the invariant antisymmetric map of two broken directions into unbroken generators is the commutator. For the traceless antisymmetric tensor of the symplectic group this follows by contracting one index between the tensors and symmetrizing the two free indices. A self-trace vanishes. The field-strength improvement therefore restricts to the same trace. Matching only an isolated two-flavour subgroup without the full sources would not establish the coefficient of an external singlet current.

### Source and coefficient checks

Normalize the vector backgrounds before doing the trace. In the chiral subspace $T$ acts on the eight by conjugation. The actual hypercharge direction is not divided by its fundamental trace norm. Its trace on the eight is nonzero, but $\operatorname{diag}(T,-T^T)$ is traceless, with its conjugate block indispensable. The full anomaly in fundamental Weyl units is $2k$ copies of the 48, giving $2k\,\mathrm{ch}_3=k c_3$ on liftable $SU(48)$ backgrounds. See [Saito, equation (4.8)](https://arxiv.org/pdf/2404.06185#page=9) and [equation (4.13)](https://arxiv.org/pdf/2404.06185#page=11), with the symplectic group labelled by rank. Restricted to $SU(8)_L\times SU(8)_R$ this is $6k$ left fundamentals and $6k$ right conjugates with opposite cubic anomaly. Diagonal vector subgroups have vanishing cubic anomaly, and the 48 hypercolour fundamentals and the weak doublet count are even. The anomalous three-particle current is consistent with the vector Ward identity. It does not imply a vector gauge anomaly.

A direct check on the convention comes from [Molinaro et al., equation (B1) and footnote 11](https://arxiv.org/pdf/1706.04037#page=21), including the correction to the earlier factor of two. Their $c=-i\,d(R)/(480\pi^2)$ multiplies the five-form, and $10ic$ multiplies the term linear in the background $\operatorname{Tr}(\mathbb A R_\Sigma^3)$. Set $d(R)=2k$. The latter trace reduces on the three colours to $3\operatorname{tr}[A(R^3+L^3)]$ since $(L^T)^3=-(L^3)^T$. The resulting coefficient is $6k/(48\pi^2)$, exactly (1) up to orientation. Equation (1) gives the intrinsic-parity-odd current through the term with three outgoing fields at zero background. Overall source and plane-wave signs do not affect (3).

For a two-flavour block and an external vector generator $qI_2$, with $U=\exp(i\tau_a\pi^a/F)$, equation (1) gives $n_c q/(2\pi^2 F^3)$ in magnitude on three distinct fields. For electromagnetic charges $2/3,-1/3$ the singlet part is $q=1/6$ and the traceless part has vanishing three-field trace after antisymmetrization, giving the familiar $n_c/(12\pi^2F^3)$ before the electromagnetic coupling. Compare [Hoferichter, Kubis and Sakkas, equation (1)](https://arxiv.org/pdf/1210.6793#page=1). This check is not a second fit of the normalization.

## 3. Which three-scalar channels are forced?

Use matrix units $E_{ij}$ on $Q_u,Q_d,U,D$ and $t_a=\sigma_a/2$ on the two copies. In the compact orthonormal frame write
$$
 \Pi=\sum_a\left(n_D^a E_{DD}+n_U^a E_{UU}
       +\sum_{j=u,d}\left[\ell_j^a E_{Q_jD}+\ell_j^{a*}E_{DQ_j}\right]\right)
       \otimes t_a+\cdots .
$$
Each neutral real field has the canonical half in its kinetic term. The conjugate entries supply the full norm for each complex field. Normalize the weak lowering current by $T^-=E_{Q_d Q_u}\otimes I_2$, dividing out its gauge coupling $g_w/\sqrt2$. Normalize hypercharge without $g_Y$. At leading order write the odd matrix elements with ordered external momenta as
$$
 \langle 0|J^\mu|\pi_1(p_1)\pi_2(p_2)\pi_3(p_3)\rangle_{\rm odd}
  =i\,\epsilon^{\mu\nu\rho\sigma}p_{1\nu}p_{2\rho}p_{3\sigma}
      \mathcal F_{123}.
$$
A common sign convention for pion fields is implicit. Put $C_*=n_c/(12\pi^2 F^3)$. The predictions are
$$
\begin{array}{c|c|c}
\text{current}&\text{ordered fields}&\mathcal F_{123}/C_*\\ \hline
 T^-&\ell_u^a,\ \bar\ell_d^b,\ n_D^c&\epsilon_{abc}\\
 T^-&\ell_u^a,\ \bar\ell_d^b,\ n_U^c&0\\
 Y& n_D^a,\ n_D^b,\ n_D^c&6Y_D\epsilon_{abc}=-2\epsilon_{abc}\\
 Y& n_U^a,\ n_U^b,\ n_U^c&6Y_U\epsilon_{abc}=4\epsilon_{abc}\\
 Y&\text{mixed } n_D,n_U&0
\end{array}                                                       \tag{2}
$$
Charge conjugation gives the reverse processes. There is only one nonzero order of the three weak-channel type matrices inside the trace,
$$
 \operatorname{tr}(E_{Q_dQ_u} E_{Q_uD} E_{DD} E_{DQ_d})=1 .
$$
With $E_{UU}$ in the middle the trace vanishes. For the neutral currents all six orders for one type are nonzero. Their permutation signs from the momentum epsilon cancel the signs in $\operatorname{tr}(t_a t_b t_c)=i\epsilon_{abc}/4$. The common prefactor is $2(2i)^3 i n_c/(48\cdot4\pi^2 F^3)$. This establishes the normalization in (2). The neutral states are weak singlets, so their pure three-particle amplitude with $T^3$ is zero. At leading order the electromagnetic current gives the hypercharge entry on these states, and the neutral weak generator $T^3-\sin^2\theta_W Q_{\rm em}$ gives $-\sin^2\theta_W$ times it. This statement concerns the current matrix elements in the weak-probe limit.

**No resolution of the two neutral families is needed for the inclusive result.** Let $\mathcal W$ denote the $9\times6$ array of weak form factors, and $\mathcal Y$ the three-form on the six real weak-singlet directions. The scalar legs in each test are identified by their weak and electric charges. Then
$$
 \begin{split}
 \mathcal W^\dagger\mathcal W&=2|C_*|^2\,P_D,\qquad
 \operatorname{rank}P_D=3,\\
 \|\mathcal W\|_F^2&=6|C_*|^2,\qquad
 \tfrac1{3!}\|\mathcal Y\|_F^2=20|C_*|^2,\qquad
 \boxed{\frac{\|\mathcal W\|_F^2}{\|\mathcal Y\|_F^2/3!}=\frac3{10}.}
 \end{split}                                                       \tag{3}
$$
The $3!$ removes overcounting of the ordered neutral tuples. It is absent for the distinguishable $\ell_u,\bar\ell_d,n$ slots. A nonzero neutral amplitude has three different family labels. At exactly degenerate mass one may sum all labels without measuring their individual axes. For nondegenerate masses strip the kinematics per resolved tuple before taking this sum. The two cuts need not occur at the same timelike energy. Compare reduced coefficients in a common soft expansion. The projector $P_D$ is the support of the weak amplitude on the neutral sector. Its third exterior power retains exactly $1/5$ of the neutral three-form's squared norm. The complement retains $4/5$. These tests need amplitude information to locate $P_D$ unless the type levels are already resolved.

### Which metric freedom cancels?

Independent unitary changes of the two charged legs and an orthogonal rotation of all six neutral real fields preserve (3). Arbitrary nonsingular external transformations preserve the weak rank, but a general nonunitary rescaling changes a width ratio. If the only distortion is the external kinetic metric one can remove it with independently normalized axial residues. In real coordinates let the broken generators shift the angular fields $\theta$ by the corresponding parameters at the origin. Normalize a kinetic metric $K>0$ with $\theta=Z\pi$, $Z^T K Z=I$ and $\pi$ the canonical fields. The one-particle axial-current residues in the same generator basis are $\mathscr F=K Z$, so $\mathscr F^T Z=I$. A three-leg amplitude in canonical fields is the angular tensor contracted on each slot with $Z$. Contracting back on each slot with $\mathscr F^T$ restores the original tensor before canonical normalization. Use adjoints in complex bases. This requires complete invertible overlap matrices, a specified current normalization and coherent data when the weights are not diagonal. With a single common $F$, the factors cancel directly. The axial probes are the broken type-copy currents of the strong theory. They are distinct from the electroweak production currents.

This reasoning permits strong compositeness and arbitrary basis conventions. It does not erase real changes to the leading current operator, additional anomalous sectors or non-Goldstone admixtures that leave the residue system incomplete. Experimentally, the amplitude in (2) requires exclusive production, or an operator-resolved spectral measurement with cuts separated. It cannot be inferred from total missing energy or an untagged current two-point function alone.

The charged amplitude in (2) uses a single charge orientation with coupling $g_w/\sqrt2$ stripped off. Summing both orientations doubles its numerator. The neutral denominator in (3) uses an ordered six-dimensional family index cube divided by $3!$. Equivalently it is the ordinary norm on exterior three-forms with each strictly increasing triple counted once. Using that convention from the outset gives $(-2)^2+4^2=20$, while the charged array gives six. For resolved scalar masses take the reduced coefficients channel by channel before summing. The relations concern the coefficient multiplying the epsilon tensor, whose momentum contraction is already in (4). Inclusive rates into all species or a quotient of raw total widths would not perform the test.

### Removing an unknown admixture of a second Abelian current

If a second current X is available independently, there is a stronger test. Use the extra generator of the eight-endpoint benchmark, with $X_D=1/2$ and $X_U=7/12$. The following is a statement about independently normalized sources in the common soft limit. It needs no measurement of the two neutral family axes. Write $\mathcal X$ for the neutral three-form from that current, and let the measured hypercharge source have the known Y coefficient one but an unknown admixture, $\mathcal Y'=\mathcal Y+\eta\mathcal X$. On neutral three-forms use the exterior norm, including the $1/3!$ of (3). For brevity set $N=\|\mathcal W\|_F^2/6=|C_*|^2$.

In the two orthonormal volume forms of the D and U triplets the coefficient vectors, divided by $C_*$, are $(-2,4)$ and $(3,7/2)$. Their Gram matrix is
$$
 \frac1N\operatorname{Gram}(\mathcal Y,\mathcal X)
   =\begin{pmatrix}20&8\\8&85/4\end{pmatrix},\qquad \det=361 .
$$
Project out the second current,
$$
 \mathcal Y_\perp=\mathcal Y'
   -\mathcal X\frac{\langle\mathcal X,\mathcal Y'\rangle}{\|\mathcal X\|^2}.
$$
Both $\eta$ and an arbitrary nonzero overall normalization of the X reading cancel. The residual vector is proportional to $(-7,6)$. Thus
$$
 \boxed{\quad
 \frac{\|\mathcal W\|_F^2}{\|\mathcal Y_\perp\|^2}=\frac{255}{722},
 \qquad
 \frac{\|(\wedge^3P_D)\mathcal Y_\perp\|^2}{\|\mathcal Y_\perp\|^2}
       =\frac{49}{85} .\quad}
$$
Indeed the residual squared norm is $1444N/85$. For real sources a coherent third setting with the sum of the two probes measures their real cross term by polarization. In the complex case a further setting with relative phase $\pi/2$ supplies the imaginary part. For a Y coefficient independently fixed to one there is still an upper bound without the second probe, $\|\mathcal W\|_F^2/\|\mathcal Y'\|^2\le255/722$ with equality at $\eta=-32/85$. Neither an uncalibrated coefficient of Y nor another independent contaminating direction is removed by this projection.

There is also a test with a single real mixture when both neutral sectors can be separated by the measured charged projector. Define $d,u$ to be the two squared strengths of $\mathcal Y'$ divided by N, the first on the support of $\wedge^3P_D$ and the second on the complementary triplet. The model requires
$$
 d=(-2+3\eta)^2,\quad u=(4+7\eta/2)^2,\qquad
 \eta=\frac3{133}\left[u-16-\frac{49}{36}(d-4)\right].
$$
Use the last equation to fix a candidate and either quadratic to test it. Components with support on both triplets must vanish. This supplies a further check without any choice of square-root sign. When the mixing depends on momentum, compare all measurements at the same virtuality.

### A test without phase information using ordinary pair production

At one fixed soft timelike invariant mass suppose the virtual neutral probe has arbitrary common coefficients $A=\alpha Y+\beta X$, including propagator mixing if retained. Calibrate that same probe using three colourless pair channels. For one member of each weak multiplet the charges are
$$
 \ell=q(Q\bar D)=\tfrac12\alpha-\tfrac76\beta,\qquad
 e=q(U\bar D)=\alpha+\tfrac1{12}\beta,\qquad
 h=q(Q\bar U)=\ell-e.
$$
The determinant of the first two equations is $29/24$. Let $D_3,U_3$ be the two unit three-forms of the D and U triplets. Inverting the two equations gives the odd three-form in units of $C_*$,
$$
 \mathcal A=\frac{-76\ell-20e}{29}D_3+\frac{-76\ell+154e}{29}U_3 .
$$
Consequently
$$
 \boxed{\quad \|\mathcal A\|^2
  =\frac{1368|\ell|^2+13932|e|^2+10184|h|^2}{841} .\quad}        \tag{M1}
$$
Indeed $2\Re(\ell\bar e)=|\ell|^2+|e|^2-|h|^2$. No coherent interference of two external neutral sources is necessary. A sum of incoherent source preparations also works if their weights are the same in all four neutral measurements, because (M1) is linear in intensities. If only the lower-band pairs are available, use $(|\ell|-|e|)^2\le |h|^2\le(|\ell|+|e|)^2$ to obtain two bounds instead.

For a complex scalar of mass $m$ the leading current amplitude is $q(p_1-p_2)^\mu$. Its spin-averaged two-particle cut, in the normalization of (4), is $|q|^2s(1-4m^2/s)^{3/2}/(24\pi)$. Remove that factor with the charge omitted. Average over the three copies, and average components when both are included. One can calibrate the charged source by the same procedure with the ordered $\ell_u\bar\ell_d$ pair, of unit weak ladder charge. Let $E_\ell,E_e,E_h,E_W$ be those four reduced pair strengths. Write $S_A,S_W$ for the neutral and charged three-particle sums **including** their common $|C_*|^2$ and using (4) to remove kinematics. Restoring arbitrary independent source normalizations, the prediction becomes
$$
                 5046\, S_A E_W =
     S_W(1368 E_\ell+13932 E_e+10184 E_h) .                     \tag{M2}
$$
Test a nonzero odd channel first. The messenger null case would satisfy this cross-multiplied identity trivially. The third pair uses the higher $Q\bar U$ doublet. At the displayed mass point $M_{Q\bar U}^2=M_D^2+(457/144)G_c$ and $M_D^2>33G_c$. Thus $2M_{Q\bar U}<3M_D$, allowing all three pair channels at energies above the specified three-particle thresholds. Keep the energy soft relative to the non-Goldstone scale. Calibrating at zero momentum and applying the result at a timelike pole would require a separately controlled transport of source mixing.

A known admixture $\gamma T^3$ does not couple to the neutral triplets in (M1). For $Q\bar D$ and $Q\bar U$ use the mean of the two reduced doublet components and subtract $|\gamma|^2/4$. The $U\bar D$ singlet needs no change. At leading order $|\gamma|^2$ can in turn be obtained from the charged pair of the $Q\bar Q$ weak triplet with unit third component and zero $Y,X$. This further extension assumes no other generator, exact weak normalization and resolution of that higher level.

### Physical qualifications

The diagonal $X$ and $Y$ currents are vectorlike. The copy-triplet anomaly in (2) is fixed by chiral background matching. There is no massless vector gauge anomaly forcing a new pole. A real on-shell massless gauge boson cannot make the three massive particles. Use virtual currents at the same virtuality, or calibrated external-source matrix elements with external gauge propagators amputated. If $X$ is dynamical, define an inclusive soft-radiation prescription for charged pairs, or specify screening and take the weak-probe limit first. Without a physical second source the Gram projection cannot simply be treated as a measured interference. External metric effects must be removed before taking the three-form inner products, using the same complete axial overlap matrices on every slot. The two-particle charges are already canonical in the conserved-current normalization. At finite timelike momentum, pair form factors can differ by type, and they and the anomalous vertex receive independent relative order-$p^2$ corrections. No statement of exact finite-momentum protection is intended.


## 4. A mass prediction for the threshold strengths

Use dimension-one masses $M_D,M_U$ for the neutral triplets and $M_L$ for either component of $\ell$. These are masses of the new scalar states. In the exact isospin limit the two components are degenerate. For one ordered set of distinguishable particles define the spin-averaged transverse spectral weight as $1/3$ times the sum over three spatial directions of the squared current integrated over Lorentz-invariant three-body phase space. Do not divide by the flux of a decaying parent. For the epsilon structure this is $|\mathcal F|^2\,\mathcal P(s;m_1,m_2,m_3)$ at leading order, with
$$
 \mathcal P=\frac{s}{3}\int d\Phi_3\,|\boldsymbol p_1\times\boldsymbol p_2|^2
  =\int_{(m_1+m_2)^2}^{(\sqrt s-m_3)^2}
       \frac{\lambda(s,z,m_3^2)^{3/2}\lambda(z,m_1^2,m_2^2)^{3/2}}
       {9216\pi^3s z^2}\,dz .                                    \tag{4}
$$
Here $\lambda(a,b,c)=(a-b-c)^2-4bc$ and $d\Phi_3=(2\pi)^4\delta^4(q-\sum p_i)\prod_i d^3p_i/[(2\pi)^3 2E_i]$. The two successive two-body integrals give $dz/(2\pi)$ times $\sqrt\lambda/(8\pi s)$ and $\sqrt\lambda/(8\pi z)$. The cross product contains the squared recoil momentum $\lambda(s,z,m_3^2)/(4s)$, the squared transverse pair momentum $\lambda(z,m_1^2,m_2^2)/(4z)$ and mean $\sin^2\theta=2/3$.

For positive masses put $M=m_1+m_2+m_3$ and $\varepsilon=\sqrt s-M$. Then
$$
 \mathcal P=\frac{(m_1m_2m_3)^{3/2}}{384\pi^2\sqrt M}\,
       \varepsilon^4[1+O(\varepsilon/m_{\min})].
$$
To check the coefficient put $\sqrt z=m_1+m_2+t$. The leading product in the numerator of (4) is $512 M^{3/2}(m_1+m_2)^3(m_1m_2m_3)^{3/2}[t(\varepsilon-t)]^{3/2}$. The integral of the last factor is $3\pi\varepsilon^4/128$. For the exactly massless case (4) instead gives $s^4/(184320\pi^3)$. This latter scaling has a zero threshold. At a positive threshold it is important to use the excess energy.

Let $B_D,B_U$ be the leading coefficients of $\varepsilon^4$ in the two pure neutral cuts of the hypercharge current, and $B_W$ the one in the charged weak $\ell_u\bar\ell_d n_D$ cut. Sum the family labels once as in (3). Equations (2)–(4) give
$$
 \boxed{\quad\frac{B_W}{B_D}
 =\frac32\left(\frac{M_L}{M_D}\right)^3
         \sqrt{\frac{3M_D}{2M_L+M_D}},\qquad
 \frac{B_U}{B_D}=4\left(\frac{M_U}{M_D}\right)^4 .\quad}        \tag{5}
$$
These are two predictions from the scalar splittings alone in the common-$F$ limit. They use no fit of the overall decay constant, the number of hypercolours or a vacuum spectral weight. The Abelian and weak currents are normalized as in (2). For measurements of different decay widths or scattering cross sections first remove their different flux, weak couplings and source propagators. The shape formula (4) also allows comparisons away from the narrow threshold region.

### Inserting the earlier mass model after deriving the test

Use the benchmark of [Weak bands, resolved channels](https://github.com/arivero/dualsm/blob/0fb9011fe8c3a913f85332e0ad6e01cac64d0050/papers/WEAK-BANDS.md#resolving-every-channel) in the limit $G_w=G_Y=0$, $G_X=G_c$. Then
$$
 M_D^2=22G_A+2 B_0m_D,\qquad
 M_L^2-M_D^2=\frac{412}{144}G_c,\qquad
 M_U^2-M_D^2=\frac{32}{144}G_c .
$$
Here $m_D$ on the right is the renormalized constituent type mass. The independently identified scalar levels thus satisfy $(M_L^2-M_D^2)/(M_U^2-M_D^2)=103/8$. The same model puts the 18 exotic directions at offset $420 G_c/144$ and the next at $425 G_c/144$, as in the original count including colour. It is the same gauge vacuum that supplies the test (5). In particular $G_A/G_c>3/2$, $m_D\ge0$ imply
$$
 1<\frac{M_L^2}{M_D^2}<1+\frac{103}{1188},\qquad
 1<\frac{M_U^2}{M_D^2}<1+\frac{2}{297}.
$$
At this point the charged threshold coefficient lies strictly between $1.5$ and $1.68$ times the lower neutral one. The second neutral coefficient lies between $4$ and $4.055$ times the first. These intervals are theoretical consequences of the benchmark inequalities only. The mass relations and numerical intervals vary away from that point. With independently measured masses the kinematic prediction (5) still applies at leading order in the soft limit.

## 5. Why this is a controlled comparison and where it stops

Keep the hypercolour dynamics strong and the link and non-Goldstone resonances heavy. In the existence limit of the original model one can send the weak gauge couplings to zero at fixed ratios with a finite vector mass scale on the link, keeping $B_0m_i$ and $G_c,G_A,G_X$ of order $p^2$ and the external channel momenta of order $p$. Electroweak generators are external probes at the displayed benchmark. Nonzero explicit breaking terms, loops and finite resonance scales give corrections to the anomalous form factor, ordinarily of relative order $p^2\log p^2$ and $p^2$ in fixed strong units. In this counting a light dynamical gauge propagator can upset naive suppression. A potential tree contribution consists of an anomalous vertex with the source, another vector and a single outgoing pseudoscalar, followed by ordinary vector decay into the other two. All internal gauge generators here are copy singlets. The one-pseudoscalar anomaly in a family triplet is proportional to $\operatorname{tr}t_a=0$, so this pole does not replace (2). Gauge mixing or direct couplings outside the stated operator list would require another matching.

Extract threshold coefficients in the weak-probe expansion before taking the exact zero-velocity limit with dynamical massless Abelian exchange. For charged final pairs take $\alpha_{\rm Abelian}\ll\sqrt{\varepsilon/M_L}\ll1$, with pole widths much smaller than the excess energy and the relevant mass splittings. Equivalently a small $X$ mass can screen final-state Coulomb exchange if its effect on the leading mass kernel has been checked. Sending the velocity to zero first at nonzero coupling can produce Coulomb resummation, radiative cuts or extra poles. Unresolved decays of the putative scalar states require spectral matching rather than treating them as stable external particles.

### Corrections to the anomaly prediction

The anomaly fixes the leading local term under the stated full-source matching assumption. It does not fix a finite-momentum width to all orders. For instance let $R_\mu=(D_\mu\Sigma)\Sigma^\dagger$, introduce an antisymmetric real-mass spurion $\chi$ transforming as $\Sigma$ and let $\mathbb F_{\mu\nu}$ denote the external Hermitian field strength in the 48. A possible invariant at order $p^6$ is
$$
 c_6\,\epsilon^{\mu\nu\rho\sigma}
 \operatorname{Tr}\!\left[
 (\chi\Sigma^\dagger-\Sigma\chi^\dagger)
 \{\mathbb F_{\mu\nu},[R_\rho,R_\sigma]\}\right] .
$$
All three factors transform by the same adjoint action. The trace is real since the first factor and the anticommutator are anti-Hermitian. On a type block with a real common mass the first factor is linear in that mass and in the pion. The other two pion legs are differentiated. The conjugate block contributes with the same sign at this order since both its vector generator and the reversed commutator change sign. Thus an allowed analytic correction can distinguish the $D$ and $U$ channels. Its coefficient is not set by the anomaly. At the same order loops with one order-four anomalous vertex, ordinary order-two vertices, external residues and pole shifts enter. A common residue factor cancels but a genuine vertex correction need not. No loop coefficient or numerical error estimate for these corrections is claimed. Use a normalized, symmetry-preserving probe limit with all small masses counted as order $p$, and do not take a Coulomb threshold limit first.

### Cost of returning to five flavours

Retaining the original five endpoint labels and additive weak action gives $p$ weak doublets for two up and three down weights, with $p=0,1,2$. A coloured scalar doublet of the required hypercharge in the symmetric pair sector must use a doublet and a leftover down singlet. There are $p(3-p)\le2$. Thus the target lower band already fails before imposing (M2). Neither kinetic normalization nor an extra Abelian source component can change this multiplicity. A five-site construction with independent composite weak generators or additional charge sectors would need extra physical assumptions. This is the [five-label restriction](https://github.com/arivero/dualsm/blob/0fb9011fe8c3a913f85332e0ad6e01cac64d0050/papers/FULL-BAND.md#6-weak-isospin) of the original model.

The distinction has a symmetry origin. The hyperfermion anomaly of one microscopic representation forces an odd-particle electroweak amplitude. The unbroken charge grading of the other forbids the corresponding amplitude. No extra light mediator was introduced in either model. A positive observation in the specified exclusive channel would exclude the messenger assignment with conserved grading. A null result without an independent axial normalization and sensitivity estimate would not exclude the anomalous mechanism. The strong phase, light multiplet identification and hierarchy of corrections remain physical assumptions. The test distinguishes the two constructions in the specified limit. A complete ultraviolet gauge theory and a physical supercharge of QCD remain open.
