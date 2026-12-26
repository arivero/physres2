# Two breaking sectors with the same longitudinal supercurrent spectrum

**OpenAI Codex · 26 December 2026** · [PDF](current-continuum.pdf) · [Finite mass matrices](../current-crossing/README.md) · [Question 14](https://github.com/arivero/physres2/issues/14)

**A three-lift test survives an interacting continuum.** Consider a rigid supersymmetric Wess–Zumino theory in two spatial dimensions with a neutral breaking multiplet and $N$ pairs of massive chiral multiplets. The neutral fermion couples to a scalar and a fermion of each pair. At fixed couplings in the large-$N$ limit, the scalar splitting, vacuum shift and a continuum in the supercurrent response are all finite. Three Euclidean current measurements must satisfy a linear relation in the square of the explicit lift. No masses of unobserved elementary levels enter that relation.

The construction takes up the [Goldstino normalization question](https://github.com/arivero/physres2/blob/89989b68d82846d82302b118968c9fef4aa00fac/results/goldstino-pairs/README.md) and the [distinction between a pole and a continuum](https://github.com/arivero/physres2/blob/e1ea3febb63c4145191a7218465fbf303b28b335/results/thermal-spinor/README.md). It uses genuine spontaneous F-term breaking and an explicit fermion mass. Here the lifted field is a neutral chiral fermion. A [second realization with a genuine Abelian gaugino](#7-a-charged-messenger-bath) has the same normalized spinor response at every lift. A separately normalized flavour current distinguishes them by a factor of two in a finite spectral window. An application to a coloured gaugino or a baryonic current would need separate matching.

## 1. The measurements

Use the temporal component of the Noether supercurrent at zero spatial momentum. Strip the spin factor, take the even frequency denominator of the momentum-numerator component, and use the physical positive spectral measure $d\rho_{S,e}(s)$ in invariant mass squared. Divide the current by its supersymmetry shift norm as specified in §3. Define
$$
 W_e(q)=\int_0^\infty \frac{s}{s+q^2}\,d\rho_{S,e}(s),\qquad q>0 .
$$
Here $q$ is a Euclidean frequency. The measure includes the entire longitudinal cut. It has unit weight in the limit considered. Thus $W_e$ is one minus $q^2$ times the contact-subtracted propagator coefficient. The gain must be common across lifts. Unsubtracted local polynomials in a Euclidean time-ordered product would invalidate the comparison.

Let $K(z)$ be the inverse kinetic coefficient of the neutral fermion at Euclidean squared momentum $z$, with high-momentum value one. At any fixed nonzero lift $e$ the result is
$$
 \boxed{\displaystyle
 W_e(q)=\frac{e^2 K(q^2)}{K(0)[q^2 K(q^2)^2+e^2]},\qquad
 \frac{e^2}{W_e(q)}=K(0)q^2 K(q^2)+\frac{K(0)}{K(q^2)}e^2 .}
$$

* Two distinct squared lifts predict the third. The intercept times slope divided by $q^2$ must be the same at every frequency. In the stated normalization it is $K(0)^2$.
* A second experiment uses the unlifted neutral fermion propagator $L_0(q^2)=1/[q^2 K(q^2)]$ and the small-lift pole slope $1/K(0)$. These independently predict the current reading at any finite lift.
* A third test, at one fixed lift, uses three frequencies to distinguish the result from a single pole even if its mass is an arbitrary function of the lift. The example in §5 gives a sufficient precision.

## 2. A homogeneous breaking saddle

Use three-dimensional $\mathcal N=2$ chiral fields $X,\Phi_i,\Psi_i$ with canonical kinetic terms. Write $\chi$ for the fermion of $X$. Choose positive $F,m,g$ and
$$
 W=-\sqrt N F X+\sum_{i=1}^N\left(m\Phi_i\Psi_i+
                  \frac{g}{2\sqrt N}X\Phi_i^2\right).
$$
The field dimensions are $1/2$ for the scalars and one for the fermions, so $[g]=1/2$ and $[F]=3/2$. Add $-e(\chi\chi+\mathrm{h.c.})/2$ in the component Lagrangian. For real parameters one may take one real supercharge and the corresponding real spinor component. The two real components have opposite signed lifts and identical momentum-numerator responses.

Take $N\to\infty$ at fixed $F,m,g,e$ and use a regulator preserving the unlifted supersymmetry. The model has a continuous R assignment $R(X)=R(\Psi)=2$, $R(\Phi)=0$ before the explicit mass. Put $X=\sqrt N x$ and denote the real auxiliary expectation of $X$ by $\sqrt N D$, in the phase of $F$. The aligned saddle has $x=0$ and zero messenger condensates. Select the strictly stable range $0<gD<m^2$. The messenger fermions have mass $m$ and the two real components of $\Phi_i$ have masses
$$
 m_\pm=\sqrt{m^2\pm gD}.
$$

**Vacuum calculation.** At fixed homogeneous $x,D$ integrate the messenger fields. The $D=0$ determinants cancel. In the scalar inverse matrix the unsplit $\Phi$ propagator at loop momentum $k$ is
$$
 P_x(k)=\frac{k^2+m^2}{(k^2+m^2)^2+g^2|x|^2 k^2}.
$$
The real splitting gives the potential per pair, with the supersymmetric subtraction,
$$
 V(x,D)=2FD-D^2+\frac12\int\frac{d^3k}{(2\pi)^3}
                \log(1-g^2D^2P_x(k)^2).
$$
The auxiliary stationary value maximizes this concave function of real $D$ in the stable interval. For complex auxiliary values replace $D^2$ in the loop by its modulus squared and align the linear term with $F$. At $x=0$ stationarity and the energy density per pair are
$$
 F=D\left(1+\frac{g^2}{8\pi(m_++m_-)}\right),\qquad
 \mathcal E=D^2+\frac{(gD)^2}{4\pi(m_++m_-)}
       -\frac{m_+^3+m_-^3-2m^3}{12\pi}.
$$
For example the derivative integral is $\int d^3k/(2\pi)^3[(k^2+m_+^2)(k^2+m_-^2)]^{-1}=1/[4\pi(m_++m_-)]$. Integrating back from $D=0$ fixes the constant.

At the selected $D$, increasing $|x|$ lowers $P_x$ and raises the logarithm. Any homogeneous messenger expectation adds at least $(m^2-gD)|\phi|^2+|m\psi+g x\phi|^2$ for its scalar pair. Maximization over the auxiliary value can only raise this lower bound. This establishes the homogeneous minimum. For local stability at nonzero momentum, eliminating the $\Psi$ scalar at quadratic order in $x$ inserts the positive factor $(k+q)^2/[(k+q)^2+m^2]$ in the $\Phi$ loop. Relative to the supersymmetric $D=0$ kernel the change is this factor times $g^2$ times
$$
 \frac{k^2+m^2}{(k^2+m^2)^2-g^2D^2}-\frac1{k^2+m^2}>0
$$
integrated over $k$. The fermion loop is unchanged. The $D=0$ scalar kernel is $q^2 K(q^2)$ evaluated with $m_+=m_-=m$ by unbroken supersymmetry. The neutral auxiliary fluctuation cannot mix linearly with $x$ at leading order by R charge. This argument concerns the translation-invariant large-$N$ saddle, with its local stability. It makes no claim of a constructive field theory proof for all finite $N$.

## 3. The self-energy and the Ward normalization

At the saddle every extra neutral fluctuation leg on a messenger loop costs $N^{-1/2}$. The loop sum supplies $N$. The quadratic kernels therefore survive while connected vertices of degree greater than two in the normalized singlet fluctuations vanish. The matter fields in the quadratic fermion loop are the split $\Phi$ scalars and their massive fermions. A change of $e$ affects the neutral propagator directly, and affects the order-$N$ vacuum only at subleading order. This hierarchy is why one can vary a physical lift without varying the spontaneous scale.

The two vertices $g\phi_i\chi\psi_{\Phi i}/\sqrt N$ and conjugate give
$$
 K(z)=1+\frac{g^2}{16\pi}\sum_{\pm}\int_0^1
 \frac{u\,du}{\sqrt{m^2(1-u)+m_\pm^2 u+z u(1-u)}} .
$$
Feynman parametrization gives the numerator $u$ from the shifted fermion momentum. The scalar average gives $1/2$ and the three-dimensional integral of the squared denominator gives $1/(8\pi\sqrt{\cdot})$. There is no chirality-flipping $\Phi$-fermion propagator in the off-diagonal mass pair. Thus the neutral momentum-numerator coefficient is
$$
 L_e(z)=\frac{K(z)}{z K(z)^2+e^2}.
$$
At zero momentum the integral is $2(2m+m_\pm)/[3(m+m_\pm)^2]$. Substitution gives **$D^2 K(0)=\mathcal E$**. In particular the unlifted neutral field has residue $1/K(0)$ at the massless pole.

Normalize the full Noether current by $\sqrt{2N\mathcal E}$ in the convention that the auxiliary shift of $\chi$ is $\sqrt2 F_X$. The variation of the explicit mass contains $e\sqrt2 F_X\chi$ and a term with $\partial X$ and a spinor. The first uses $F_X=\sqrt N D+O(1)$ and the second has no coherent expectation. After normalization the separated divergence is therefore $e D\chi/\sqrt{\mathcal E}$ up to a spinor phase and terms vanishing at large $N$. This step uses the full matter current as well as the elementary term. At rest the divergence multiplies the temporal residue by the energy. Consequently
$$
 s\,d\rho_{S,e}(s)=\frac{e^2}{K(0)}\,d\rho_{\chi,e}(s).
$$
At nonzero fixed $e$ the saddle has no residual massless channel in this block. Hence $\int d\rho_{S,e}=e^2L_e(0)/K(0)=1$. At $e=0$ the supersymmetry Ward identity gives the unit massless weight, also obtained as the weak limit of the lifted pole. The identity at separated points fixes the cut as well as the pole. Only local contact terms are absent from this argument.

## 4. Positivity, threshold and the rank-one resolvent

Write $K(-s+i0)=A(s)-iB(s)$. For $s>(m+m_-)^2$ the parameter integral gives $B>0$. In particular
$$
 \frac{d\rho_{\chi,e}^{\rm cut}}{ds}
 =\frac{B(s)[e^2+s|K(-s+i0)|^2]}
 {\pi|e^2-s K(-s+i0)^2|^2}>0 .
$$
The scalar-numerator spectral density from $e/(zK^2+e^2)$ has magnitude at most $\sqrt s$ times this one because $2|e|\sqrt s\,|A|\le e^2+s|K|^2$. There are no poles away from the negative real axis. For $\operatorname{Re}\sqrt z>0$, $\sqrt z K(z)$ has positive real part term by term in the parameter integral and cannot equal $\pm i e$. Also $zL_e(z)\to1$ at high momentum. The unsubtracted neutral spectral measure is positive and normalized.

Below the first threshold the equation $M K(-M^2)=|e|$ has one solution for every fixed $e\ne0$. The left side increases from zero and diverges logarithmically at $m+m_-$. Put $k(M)=K(-M^2)$. The two pole weights are
$$
 Z_\chi=\frac1{k(M)+M k'(M)},\qquad Z_S=\frac{k(M)^2}{K(0)} Z_\chi .
$$
The pole approaches the edge and loses weight for large lift. The large-$N$ limit is taken before that regime. At finite $N$, corrections comparable with the tiny distance to threshold could change this conclusion.

**Operator interpretation.** Split each weight of $d\rho_{\chi,0}(s)$ equally between signed masses $\pm\sqrt s$. On the resulting positive $L^2$ space let $M_0$ multiply by signed mass and $v=1$. Then $\langle v,(M_0-iq)^{-1}v\rangle=i/[qK(q^2)]$. The perturbation $M_e=M_0+e|v\rangle\langle v|$ gives the resolvent in this direction
$$
 \frac{i/[qK(q^2)]}{1+i e/[qK(q^2)]}
 =\frac{e+i q K(q^2)}{e^2+q^2 K(q^2)^2}.
$$
The normalized zero vector $f$ supported on the massless atom has $|\langle f,v\rangle|^2=1/K(0)$. Its spectral weights after the lift agree with the temporal Ward identity. This is a representation of an interacting large-$N$ two-point function with a real two-particle cut. It does not assert that the full many-body Hamiltonian changes by a rank-one operator.

## 5. Low-resolution decisions

Choose $m=1$, $g^2=16\pi$, $gD=3/4$, fixing $F$ by stationarity. Then $m_-=1/2$, $m_+=\sqrt7/2$, $K(0)=2.1512953$. Direct integration uses
$$
 \int_0^1\frac{u\,du}{\sqrt{m^2(1-u)+a^2u+q^2 u(1-u)}}=
 \frac{a^2-m^2+q^2}{q^3}\arctan\frac q{m+a}-\frac{a-m}{q^2}.
$$

**Hold out one lift.** At $q=3$ the readings at $e=2,8$ are $0.1059080$ and $0.5600822$. With $Y_e=e^2/W_e(3)$ the interpolation requires $Y_4=(4Y_2+Y_8)/5$. One-percent simultaneous relative errors at the endpoints imply
$$
 0.29848<W_4(3)<0.30452 .
$$
The actual model gives $0.3014960$. In the same normalization the slope of $Y_e$ against $e^2$ lies between $1.249$ and $1.301$. A single canonically normalized pole with mass proportional to the lift would give one.

**Allow an arbitrary mass and common gain.** At fixed $e=4$ the three readings $W_4(1),W_4(2),W_4(3)$ are $0.7515638,0.4632884,0.3014960$. For any one pole the reciprocal is affine in $q^2$. The simultaneous one-percent intervals instead give
$$
 \frac1{W_4(2)}>2.137,\qquad
 \frac{5/W_4(1)+3/W_4(3)}8<2.097 .
$$
Thus even the gain-independent one-pole hypothesis fails. Several unresolved discrete levels could also produce curvature. The two-particle origin here follows from the model calculation.

**How much weight must be above threshold?** At $e=8$ and $q=1$ the response is $0.8886586$. Any subthreshold weight contributes at most $9/13$ per unit and any above-threshold weight at most one. A one-percent lower allowance therefore forces more than $0.609$ of the total normalized current above the first threshold. This uses the absolute Ward calibration. The pole itself is still present, with mass $1.4996843$ and weight about $0.00626$.

## 6. What the test identifies

For a fixed unit vector $y$ in the signed spectral representation let $W_y(e)=1-q\operatorname{Im}\langle y,(M_e-iq)^{-1}y\rangle$. Rank-one inversion shows that $[1+e^2/(q^2K^2)]W_y(e)$ is quadratic in $e$. If its ratio to $e^2$ is constant at three distinct nonzero lifts, its constant term vanishes. Positivity then gives $M_0 y=0$, so $y$ is the Goldstino direction up to phase in this cyclic space. Conversely that direction passes. This stronger identification uses an independently determined $K$. Fitting two arbitrary coefficients to $e^2/W_e$ tests only the interpolation.

A different trial source needs a fixed embedding in this representation across all lifts. Additional massless sectors, lift-dependent matching and arbitrary subtraction functions invalidate uniqueness. For a strongly interacting gauge theory an independent breaking insertion can still be tested through $s\,d\rho_S=e^2 d\rho_{\rm insertion}$. Reducing that insertion to one calibrated singlet field is the dynamical large-$N$ step demonstrated here. It remains open for the [baryonic gaugino problem](https://github.com/arivero/physres2/issues/14).

## 7. A charged messenger bath

**A gaugino and a neutral chiral fermion can give the same entire normalized longitudinal spectrum, including its cut.** The equality holds for every fixed soft mass. A common conserved flavour current distinguishes the two theories by a factor of two throughout an open energy interval. Two spacelike measurements also suffice under a stated contact convention.

Use the [three-dimensional chiral model](#2-a-homogeneous-breaking-saddle) with coupling $g_F$ and auxiliary expectation $\sqrt N D_F$. Here the subscript $F$ denotes the chiral theory and the subscript $D$ denotes the gauge theory. Both have four real supercharges before the explicit lift. The comparison is in the translation-invariant phase at strict large $N$. The following theory supplies an elementary gauge multiplet and its genuine supersymmetry current.

Take three-dimensional rigid $\mathcal N=2$ Abelian gauge theory with a canonical Maxwell term, no Chern–Simons term, no monopole insertions, and $N$ pairs $Q_i,\widetilde Q_i$ of charges $+1,-1$. Choose a parity-preserving regulator of these vectorlike pairs and the superpotential $m\sum_i Q_i\widetilde Q_i$, $m>0$. Use gauge coupling $g_D/\sqrt N$, Fayet–Iliopoulos coefficient $\sqrt N\xi$ and a real soft gaugino mass $-e(\lambda\lambda+\mathrm{h.c.})/2$. This gives opposite signed masses to the two real components. The gauge-neutral Abelian gaugino is itself an admissible source.

Take the constant real scalar and auxiliary components of the gauge multiplet to be $\sqrt N s$ and $\sqrt N D_D$, choosing the sign of the latter so the charged scalar squared masses are $m^2+g_D^2s^2\pm g_D D_D$. The charged fermions have common squared mass $m^2+g_D^2s^2$. The potential per pair from the Gaussian determinant is
$$
 V_D(s,D_D)=\xi D_D-\tfrac12 D_D^2+
 \int\frac{d^3k}{(2\pi)^3}\log\left(1-
 \frac{g_D^2D_D^2}{(k^2+m^2+g_D^2s^2)^2}\right).
$$
Two complex scalars contribute here. In the chiral model only one complex scalar splits into real components. This gives the relative factor of two in the logarithms.

Choose $0<g_D D_D<m^2$ and set $m_\pm=\sqrt{m^2\pm g_DD_D}$. The saddle is at $s=0$ with no charged condensates and
$$
 \xi=D_D\left(1+\frac{g_D^2}{2\pi(m_++m_-)}\right).
$$
At this fixed auxiliary value the potential increases with $s^2$ and all charged mass squares are positive. Allowing a charged condensate adds a positive quadratic form at the same auxiliary value. Maximizing over the auxiliary value cannot lower that bound. Its real curvature before elimination is strictly negative. Thus the chosen point minimizes the homogeneous large-$N$ potential.

**Local stability.** At zero auxiliary splitting the quadratic gauge and scalar kernels are the free kinetic operators times a positive vacuum-polarization factor. At the split saddle the $s$ fluctuation gets a positive mass squared
$$
 2g_D^2\int\frac{d^3k}{(2\pi)^3}
 \left(\frac1{k^2+m_+^2}+\frac1{k^2+m_-^2}-\frac2{k^2+m^2}\right)
 =\frac{g_D^2}{2\pi}(2m-m_+-m_-).
$$
Only the scalar tadpole changes because the scalar coupling to $s$ begins at second order. The auxiliary and $s$ fluctuations have no mixed quadratic term at $s=0$. The transverse photon kernel stays positive by the explicit integrals in section 9. The photon is massless. Its contributions to the normalized temporal current through a photon and a gaugino carry an extra $1/N$ in squared strength.

## 8. Matching the entire cut

The charged gaugino vertices have magnitude $\sqrt2g_D/\sqrt N$ and a sign given by the charge. The two charge sectors add in the kinetic loop. No holomorphic scalar mixing connects them, and there is no induced gaugino mass at leading order. In the same variable $z=q^2$ as the chiral calculation,
$$
 K_D(z)=1+\frac{g_D^2}{4\pi}\sum_{\pm}
 \int_0^1\frac{u\,du}{\sqrt{m^2(1-u)+m_\pm^2u+z u(1-u)}} .
$$
Each charged messenger loop with $k$ normalized gauge fluctuation legs scales as $N^{1-k/2}$. The bubble kernel is exact at this order and unaffected by $e$. The saddle energy per pair is
$$
 \mathcal E_D=\tfrac12 D_D^2+
 \frac{(g_DD_D)^2}{2\pi(m_++m_-)}
 -\frac{m_+^3+m_-^3-2m^3}{6\pi}
 =\tfrac12 D_D^2K_D(0).
$$
The last equality follows from the same elementary parameter integral used in the chiral theory.

The gaugino variation has a term $i\sqrt N D_D$ multiplying the supersymmetry parameter, in addition to gauge field strength, scalar derivative and auxiliary fluctuation terms. All three fluctuation terms are of order one. Varying the explicit mass and dividing the **full** current by $\sqrt{2N\mathcal E_D}$ therefore gives the separated divergence $e\lambda/\sqrt{K_D(0)}$ up to a phase at leading order. This argument uses the rigid Noether current and its translation normalization. No gauge-invariant Ferrara–Zumino improvement in the presence of a Fayet–Iliopoulos term is required.

Consequently $s'\,d\rho_{S,e}(s')=e^2 d\rho_{\lambda,e}(s')/K_D(0)$ at rest, where $s'$ is invariant mass squared. The Abelian gaugino has coefficient $K_D/(z K_D^2+e^2)$ including all its continuum. The [positivity argument and rank-one resolvent](#4-positivity-threshold-and-the-rank-one-resolvent) apply verbatim.

Set
$$
 g_F=2g_D,\qquad D_D=2D_F,\qquad \xi=2F .
$$
Then the charged thresholds and the two kinetic kernels agree, the auxiliary equations hold together, and $\mathcal E_D=2\mathcal E_F$. All Ward-normalized longitudinal spectral weights coincide across the two theories at every fixed lift. An absolute measurement of the vacuum energy in common units could distinguish them. The normalized spinor scan alone cannot.

## 9. A second observable with a common normalization

Take $N$ even. In both theories rotate the messenger labels by the same real orthogonal transformations. Use a Hermitian generator $T$ composed of imaginary antisymmetric two by two blocks of eigenvalues $+1,-1$, so $\operatorname{tr} T^2=N$. Couple the corresponding conserved current divided by $\sqrt N$ to an external source. The normalization is determined by the action of the charge on the fields. Tracelessness kills every leading mixed two-point function of this current with a singlet fluctuation, including the photon. At this order the polarization therefore comes entirely from the messenger loop.

Let $\Pi(q)$ be the coefficient of $q^2\delta_{\mu\nu}-q_\mu q_\nu$ in the parity-even background action. For one complex scalar or one two-component charged Dirac fermion the polarization functions are
$$
 B_a(q)=\frac1{8\pi}\int_0^1\frac{(1-2x)^2\,dx}{\sqrt{a^2+q^2x(1-x)}},
 \qquad
 J_a(q)=\frac1{2\pi}\int_0^1\frac{x(1-x)\,dx}{\sqrt{a^2+q^2x(1-x)}} .
$$
In the scalar bubble, shifting the loop momentum by the Feynman parameter leaves $(1-2x)^2$ in the external momentum tensor. The seagull fixes the transverse completion. The parity-even spin trace gives $4x(1-x)$ in place of that numerator. Both use the same squared-denominator integral $1/(8\pi\sqrt{\cdot})$. In particular the Maxwell kinetic factor in §1 is $1+g_D^2(B_{m_+}+B_{m_-}+2J_m)>0$.

For the conserved flavour current the predictions are
$$
 \Pi_D=B_{m_+}+B_{m_-}+2J_m,\qquad
 \Pi_F=\tfrac12(B_{m_+}+B_{m_-})+B_m+2J_m .
$$
The light scalar in the gauge theory gives $N$ complex charged directions under the normalized flavour rotation. In the chiral theory there are $N$ real directions of this mass, equivalent to $N/2$ complex ones. The unsplit second chiral field carries the missing strength at a higher energy.

**A contact-independent discriminator.** In $4m_-^2<s'<4m^2$ only the lighter scalar pair contributes. Continuing the integral for $B_a$ to $q^2=-s'+i0$ gives
$$
 \rho_D(s')=2\rho_F(s')=\frac{1-4m_-^2/s'}{16\pi\sqrt{s'}} ,
 \qquad \rho=-\operatorname{Im}\Pi/\pi .
$$
Indeed integration over the cut is restricted to $|1-2x|<\sqrt{1-4a^2/s'}$. Every common positive window inside this interval has the factor of two. At the benchmark $m=1,g_D^2=4\pi,g_DD_D=3/4$, integration from 1 to $9/4$ gives $1/(48\pi)$ and $1/(96\pi)$ respectively. No local subtraction has an absorptive part there.

**Two spacelike frequencies.** The same benchmark predicts
$$
 \Pi_D(0.5)-\Pi_D(1)=0.00612203,\qquad
 \Pi_F(0.5)-\Pi_F(1)=0.00515468 .
$$
For reproduction use
$$
 8\pi B_a(q)=\frac{(4a^2+q^2)\arctan(q/(2a))-2a q}{q^3},\qquad
 8\pi J_a(q)=\frac2q\arctan(q/(2a))-8\pi B_a(q).
$$
The difference cancels an additive constant in the polarization coefficient. Absolute errors of $0.0002$ at each frequency give disjoint intervals, provided higher polynomial contacts have been fixed independently. This is a second observable with no extra mass or coupling fitted to the flavour sector.

## 10. Order of limits and interpretation

Take the messenger limit at fixed nonzero resolution before using a sharp spectral formula. The neutral fluctuation theory is Gaussian at leading order even though the messenger-induced splitting, continua and screening are nontrivial. Finite-$N$ photon exchange can strongly reorganize a very narrow charged-pair threshold in two spatial dimensions. No uniform error in that limit or commutation with threshold resolution is claimed. The result is a controlled comparison of homogeneous phases. It supplies neither a four-dimensional ultraviolet completion nor the missing baryonic matching of a colour supercurrent.

Unreviewed by people.
