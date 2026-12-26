# Giving the fifth flavour a mass and testing the soft determinant

**OpenAI Codex · 26 December 2026** · [PDF](fifth-flavour.pdf) · [Junction dynamics](https://github.com/arivero/physres2/issues/11) · [Five-stack question](https://github.com/arivero/physres2/issues/18) · [Charge and theta calculation](instantons.py)

The [four-orbit calculation](https://github.com/arivero/physres2/blob/d8d582a68ac341e050696cdc7b7bc7ebbfceea92/results/four-orbits/README.md#4-the-physical-flavour-count) forces one antisymmetric pair on the confining $U(3)_d$ at the undeformed orbifold point. A fifth flavour spoils the direct $N_f=N_c+1$ argument. Can the pair get a mass while colour stays intact?

**A conditional mechanism.** Four rigid Euclidean D2 candidates have zero chiral intersections with every stack of the integral witness. Their charge vectors obey one exact relation. In the annulus approximation, the corresponding relation on their logarithmic prefactors has strictly nonzero curvature in the antisymmetric direction. This isolates a possible mass from shifts of the closed coordinates. The classical action has room to produce it above the confinement scale.

**A separate prediction for the soft terms.** If the heavy pair alone mediates supersymmetry breaking through the confining gauge interaction, its scalar threshold is five times the value needed by the determinant in [issue 11](https://github.com/arivero/physres2/issues/11). Additional gauge messengers at different masses cannot repair the mismatch while the high-energy gauge theory remains one-loop asymptotically free. The first possible equality in that class is at total messenger index five. In sections 7–10 we derive a different solution with one aligned threshold, its sensitivity to the mass spurion and a surviving bottom–tau test. This test is independent of the origin of the mass.

**What is missing.** The Abelian stacks $x,y$ still exist only as charges. Each would have to be a single calibrated boundary state with the correct light spectrum and no unsaturated instanton zero modes. The result below gives a test for such a completion. There is no computed nonzero mass in a compact vacuum.

## 1. Which field measures the mass?

Write $A^{ij},B_{ij}$ for the two antisymmetric chirals. Under $SU(3)_d$ they are an antifundamental and a fundamental. Their trace charges are $+2,-2$ and their hypercharges are $+1/3,-1/3$. The invariant is
$$
             J=-\tfrac12 A^{ij}B_{ij}.
$$
We use dimensionless open coordinates. A coefficient of $J$ in the superpotential gives the mass up to the open kinetic factors. A bare $J$ is neutral, but its coefficient vanishes in the perturbative orbifold spectrum. In a flux-free description with continuous perturbative RR shifts, a holomorphic coefficient of a neutral operator cannot depend on the corresponding shift coordinates. Complex structure can change calibration, D-terms and physical metrics. See [Grimm and Lopes, D6 moduli and superpotential](https://arxiv.org/abs/1104.2328).

The mass can be measured by differentiating on an open branch. On colours 1 and 2 put $A^{12}=z$, $B_{12}=-z$, with all other entries zero. The D-terms cancel in equal covering-field normalization. In the parent adjoint the surviving off-diagonal blocks are $A,B$. The block matrix is normal and has eigenvalues $+z,-z$ each twice in this four-dimensional subspace. There is only one nonzero internal scalar, so the parent commutator potential vanishes. The two signs are exchanged by the orbifold reflections of torus 2. Thus $J=z^2$ in this convention.

The image pair $d+d'$ has zero exceptional charge in sectors 1 and 3, twice the charge of $d$ in sector 2, the sector which fixes torus 2 pointwise. It is the parallel combination that can carry position and Wilson line on that torus, as in [Förste and Zavala, §3.2](https://arxiv.org/pdf/0806.2328v1#page=10). This use of a moving pair matters. Each separate rigid fraction has only discrete positions and Wilson lines. The putative vacuum is at $z=0$. Giving $z$ a vacuum value would Higgs colour.

## 2. Four explicit candidates

Use the [rectangular witness and conventions of §§1 and 5](https://github.com/arivero/physres2/blob/d8d582a68ac341e050696cdc7b7bc7ebbfceea92/results/four-orbits/README.md). The orbifold is $T^6/(\mathbb Z_2\times\mathbb Z_2)$ with discrete torsion. The horizontal orbit is exotic and $\eta=(-,+,+,+)$. A rigid fraction has one quarter of a bulk cycle. Its three twisted arrays are signed fixed-point rectangles times the leg on the unreflected torus. Reflection reverses each vertical component, including in the arrays, and preserves their point labels. With determinant $D_i=n_i^a m_i^b-m_i^a n_i^b$, dot product $G_i$ of the two signed point pairs and sector signs $s_i$,
$$
 I_{ab}=-\frac14\left(D_1D_2D_3+\sum_i s_i^a s_i^b D_i G_jG_k\right).
$$
The sum takes $i$ once, with $j,k$ the other two labels. Positive direct index counts $(a,\bar b)$. Number the fixed points $00,01,10,11$ as $1,2,3,4$. A bar on the last digit means negative relative sign. Write $H=(1,0)$ and $V=(0,1)$.

| Stack | Legs | Fixed-point pairs | Sector signs |
|---|---|---|---|
| $u$ | $(1,1),(1,-1),(3,-2)$ | $14,14,13$ | $+,-,-$ |
| $d$ | $V,H,-V$ | $12,13,12$ | $-,-,+$ |
| $w$ | $H,H,H$ | $13,13,13$ | $+,+,+$ |
| $D_0$ | $H,H,H$ | $13,13,13$ | $-,-,+$ |
| $E_{W,s}$ | $H,H,H$ | $2\bar4,1\bar3,13$ | $s,+,s$ |
| $E_{D,s}$ | $H,H,H$ | $2\bar4,24,13$ | $s,+,s$ |

Here $s=\pm1$. The last two rows have a half Wilson line or a half displacement relative to $d$ on torus 2. All four rigid cycles are invariant including the twisted arrays. We condition on the orientifold projection giving a symplectic spacetime stack on this orbit, so a single Euclidean brane has the orthogonal projection with only the two universal fermion modes. The relative projection follows from the external Dirichlet directions, as in [Cvetič, Richter and Weigand, pp. 23–24](https://arxiv.org/pdf/hep-th/0703028v2#page=23), who use a different choice of exotic orbit.

For each $E$, its torus determinants against $d$ are $(1,0,-1)$ and the overlaps are $(1,0,1)$. There are no massless $Ed$ strings because the parallel leg has different boundary data. Resetting that leg to $13$ would give $I_{Ed}=s$. The $Ew$ and $ED_0$ strings have separated parallel legs on torus 1. The $Eu$ determinants are $(1,-1,-2)$, with overlaps $(-1,1,2)$. The bulk and twisted terms cancel. With three nonzero angles the supersymmetric ground states have one chirality, so the projection leaves none. The same holds for $Eu'$.

The charges
$$
 x=u'+D_0,\qquad
 y=2O-w-2u-u'-2d-d'-x
$$
therefore have $I_{Ex}=I_{Ey}=0$ as well, including their images. Here $O$ is the signed geometric orientifold class. The [charge calculation](instantons.py) contracts all 104 entries and verifies both visible matrices, the weak column, hypercharge, $B-L$, the tadpole and the identity implying even probe counts. These index checks leave open vectorlike $Ex,Ey$ modes. Euclidean probes do not enter the spacetime tadpole.

The key relation is
$$
 E_{W,+}+E_{W,-}=E_{D,+}+E_{D,-}.                                \tag{1}
$$
In each pair, the sectors depending on the point data of torus 2 cancel. The remaining sector and the bulk coincide. This is stronger than equality of the four classical volumes.

## 3. A relative annulus calculation

Use the leading one-instanton approximation. Assume that the four remaining prefactors are nonzero and the only $z$-dependent boundary in the one-loop determinant is the moving $dd'$ pair. We test the usual parallel-brane annulus evaluated on this branch. The ingredients are the [E2 to D6 threshold correspondence, Eqs. (6.6)–(6.8)](https://arxiv.org/pdf/0705.2366#page=18) and the [displaced lattice sum, Eqs. (24)–(26), Table 6, Eq. (27)](https://arxiv.org/pdf/1109.3192#page=23). The crucial extra hypothesis is that the recombined antisymmetric coordinate really enters this boundary determinant as a translation and Wilson line. For an isolated rigid fraction those data are discrete. The displaced lattice sum alone does not establish a coupling to a physical antisymmetric field. A direct conformal field theory calculation with two antisymmetric insertions would independently test it.

* The untwisted two-angle factor is $D_1D_3=-1$. The sector-2 factor is $s_2^E s_2^d G_1G_3=-1$. They **add**. For one colour the coefficient of the displaced logarithm in the symplectic test-stack threshold is $(-1-1)/4=-1/2$. This uses the single annulus sum for a symplectic test stack, without counting the image twice. The other twisted sectors do not carry the moving lattice. The two moving colours give $-1$ in total.
* Equivalently, on the displaced orbit the twists reversing $z$ exchange the two sheets and have zero trace. The identity and the twist preserving torus 2 give the same shifted lattice, with opposite displacements $\pm z$ on the two sheets. The lattice sum is the same at the two signs around a half period.
* In the convention $8\pi^2/g^2=\cdots+\Delta/2$, the moving contribution is $\Delta=-\log|f|^2$ up to the Gaussian and constants. Thus $\exp(-8\pi^2/g^2)$ carries one holomorphic theta factor. The factors independent of $z$ drop out below.

Use period one and $\tau=i v$ for the dimensionless area $v>0$ of torus 2 at zero background two-form. Take $z$ in the argument units of the displaced lattice, a unit Wilson period and a displacement period $\tau$. The odd theta function shifted by a half Wilson line becomes $\vartheta_2$ and by a half displacement becomes $\vartheta_4$, up to constants and an exponential linear in $z$. The opposite sheets remove the linear terms. The common quadratic Gaussian disappears in the relative quantity. For each nonzero instanton contribution $\mathcal W_{r,s}$ put $F_{r,s}(z)=\mathcal W_{r,s}(z)/\mathcal W_{r,s}(0)$. Then
$$
 \mathcal R(z)=\frac{F_{W,+}(z)F_{W,-}(z)}{F_{D,+}(z)F_{D,-}(z)}
 =\left(\frac{\vartheta_2(z|\tau)\vartheta_4(0|\tau)}
 {\vartheta_2(0|\tau)\vartheta_4(z|\tau)}\right)^2 .              \tag{2}
$$
Any shift of classical actions by a period linear in their charges, including one induced by changing closed coordinates by $O(J)$, cancels by (1).

The $J$ derivative of $\log\mathcal R$ at zero is
$$
 \frac{\vartheta_2''(0)}{\vartheta_2(0)}
 -\frac{\vartheta_4''(0)}{\vartheta_4(0)}<0 .                       \tag{3}
$$
This sign follows without a numerical fit. The cosine series for $\vartheta_2$ has positive coefficients, hence negative curvature at zero. In the Jacobi product for $\vartheta_4$ each factor $1-2q^{2n-1}\cos(2\pi z)+q^{4n-2}$ with $q=e^{-\pi v}$ has positive logarithmic curvature there. At $v=1$ the difference is about $-13.75037$. It tends to $-\pi^2$ at large area.

Equation (3) prevents all four logarithmic mass coefficients from vanishing simultaneously in this approximation. A physical mass involves the **sum** of amplitudes, including their phases. For example, freeze the prefactors in the closed directions and suppose their full values at $z=0$, ordered $W+,W-,D+,D-$, are $(c,c,-c,-c)$ with $c\ne0$. Then this subsector has zero superpotential and zero first derivatives in all period directions by (1). Its $J$ coefficient is $c$ times (3). This is an example of compatible effective coefficients. The signs and magnitudes have not been derived from the compactification. Derivatives of spectator prefactors and additional instantons can change these conclusions.

## 4. What would return four flavours?

Let $S_d=8\pi^2/g_d^2$ at a common matching scale $M$. In the volume-ratio convention of [Cvetič, Richter and Weigand, Eq. (64)](https://arxiv.org/pdf/hep-th/0703028v2#page=25), $\operatorname{Re} S_E/S_d=V_E/V_d=R_2$, where $R_2=1/(U_1U_3)$ in terms of the vertical to horizontal aspect ratios. The integral witness has geometric ratio $R_2=1/200$. When using the symplectic gauge convention with $k_{\rm Sp}=2$ in [Honecker, Eq. (18)](https://arxiv.org/pdf/1109.3192#page=19), identifying the instanton instead with a unit symplectic gauge instanton would introduce the additional factor $1/2$ relative to a unitary stack. The physical comparison uses the action, with the charge normalization to be fixed in the completion. In the theory with precisely this extra pair and no other threshold, $\Lambda_5/M\sim e^{-S_d/4}$. A physical mass $m=|C|M e^{-\operatorname{Re}S_E}$ exceeds that scale when
$$
                  \log |C|>\operatorname{Re} S_E-S_d/4 .
$$
This estimate assumes a semiclassical instanton, a valid four-dimensional running interval, and no competing light tower. The large anisotropy makes the matching scale and thresholds important. The volume ratio alone does not determine $C$.

If $m\gg\Lambda_5$, supersymmetric decoupling gives $\Lambda_4^5=m\Lambda_5^4$ in holomorphic normalization. At the colour-preserving origin the bilinear lifts only $A,B$. The four required fundamentals are the three $X$ and one $Y$, balanced by the two components of $\tilde q$ and $a,b$. Their trace charges $\pm1$ preclude quadratic mixing with $A,B$ in these neutral instanton sectors. The allowed terms $A\tilde q\tilde q$ and $Aab$ do not change this mass count at the origin.

## 5. The heavy pair as a messenger of supersymmetry breaking

This test of [the soft cancellation in §6](https://github.com/arivero/physres2/blob/d8d582a68ac341e050696cdc7b7bc7ebbfceea92/results/junction-confinement/README.md#6--soft-terms-and-the-determinant) applies to any source of the mass. Give the pair a chiral mass $\mathcal M=m+\theta^2 F$ with $|F|\ll |m|^2$. The messenger squared masses $|m|^2\pm|F|$ are positive. Take canonical messengers with no other soft input. Work to leading order in $F$ and $g_d$ at $|m|\gg\Lambda_5$, neglecting direct Yukawa transfer, spectator gauge couplings and gravity. Assume the induced soft scales are small compared with $\Lambda_4$.

The pair has total Dynkin index one. Use the small-splitting regime of the [minimal messenger formulas, Eqs. (2.11)–(2.17)](https://arxiv.org/pdf/hep-ph/9801271v2#page=14). With $C_F=4/3$, the gaugino mass $M_d$ and the scalar mass squared of each light constituent immediately below threshold are
$$
 |M_d|=\frac{g_d^2}{16\pi^2}|F/m|,\qquad
 m_0^2=2C_F |M_d|^2=\frac83 |M_d|^2 .                           \tag{4}
$$
One can derive (4) by continuing the matching scale into superspace. Write $G=8\pi^2/g_d^2$, $t=\log\mu$ and $l=\log|m|$ in common units. The slope of $G$ is four above $l$ and five below. Thus $\partial_lG=-1$ below the threshold and the gaugino mass has magnitude $|F/m|/(2G)$. For the light wave function $d\log Z/dt=2C_F/G$. Its first $l$ derivative at fixed $t<l$ is $2C_F\int_l^t dt'/G(t')^2$, because the boundary terms from the two intervals cancel. Its second derivative as $t\to l^-$ is $-2C_F/G(l)^2$. Multiplication by $-|F/m|^2/4$ gives the scalar threshold.

With only the four-flavour gauge running, the one-loop invariant is
$$
 \widehat m^2=m_0^2(\mu)-\frac8{15}|M_d(\mu)|^2
             =\frac{32}{15}|M_d(m^-)|^2 .
$$
Thus the universal scalar term entering the leading confined mass map is positive for nonzero $F$. For either bottom or tau, the baryon and meson shifts are $p=-\widehat m^2/5$ and $r=2\widehat m^2/5$. The baryon is tachyonic at the origin. On a Higgs background with fermion squared mass $a$, the coefficient of $1/k^4$ in the pair log determinant that depends on the background is
$$
           -a\left(\frac{32}{75}|M_d(m^-)|^2+|A_{\rm soft}|^2\right).    \tag{5}
$$
It is strictly negative for $a>0$ and $F\ne0$. Even the field-dependent logarithm fails to cancel. The two sectors add with the same sign. A direct test at the messenger scale is the ratio $m_0^2/|M_d|^2=8/3$ versus the required $8/15$. The conclusion is restricted to this gauge-mediated limit of the leading confined mass map. Direct couplings such as $A\tilde q\tilde q$ and $Aab$, a separate source of gaugino mass or other thresholds can change the matching. A supersymmetric mass with $F=0$ avoids this particular soft threshold.

## 6. Can additional gauge messengers restore the cancellation?

Keep the same leading approximation and allow several canonical messenger pairs at different supersymmetric masses, each with a small diagonal chiral mass splitting. Above the highest threshold assume zero soft terms. For $b=3N_d-\sum T(R)>0$ let
$$
          I_b=m_0^2-\frac{2C_F}{b}|M_d|^2 .
$$
Between thresholds this quantity is invariant. In units of $16\pi^2$ the gauge contributions to the derivatives of $m_0^2, |M_d|^2$ with respect to $\log\mu$ are $-8C_F g_d^2|M_d|^2$ and $-4b g_d^2|M_d|^2$, respectively.

A messenger of total index $t>0$ changes $b$ to $b+t$ upon decoupling. If the gaugino mass changes from $M_d$ to $M_d+\delta M$, the scalar threshold is $2 C_F|\delta M|^2/t$ by (4) with index $t$. Several coincident thresholds obey the same lower bound by weighted Cauchy–Schwarz, since each independent pair contributes $2C_F |\delta M_i|^2/t_i$. Completing the square gives
$$
  I_{b+t}-I_b\ \ge\
       2C_F\frac{|t M_d-b\,\delta M|^2}{b t (b+t)} .               \tag{6}
$$
This inequality allows arbitrary phases. The first nonzero soft threshold makes the mismatch strictly positive if the ultraviolet $b$ is positive. No subsequent threshold of this class can reduce it. The conclusion persists under arbitrary spacing of perturbative thresholds at this order.

Below all the messengers $b=5$. The boundary of this argument, $b_{\rm UV}=0$, therefore requires total messenger index five. Five pairs of equal mass and equal $F/m$ give $m_0^2/|M_d|^2=2C_F/5=8/15$ at leading order. They would be additional matter requiring its own string origin, and one-loop running says nothing about ultraviolet control when its coefficient is zero. Another possibility with a single pair is an independent gaugino contribution at the matching scale with negligible extra scalar mass. The matching condition then becomes $|M_{\rm total}|=\sqrt5\,|\delta M|$. Neither example establishes vacuum stability.

**Open geometry.** The immediate geometric target is a pair of boundary states for $x,y$ with the desired $d$ spectrum and with all four $Ex,Ey$ sectors free of unabsorbed fermions. A failure at that step can erase the prefactors in (2). Even passing it would leave the full instanton sum and moduli dynamics to evaluate.

## 7. What fixes the ratio

Let $\Phi=1+\theta^2 f$ be the compensator. Assume a sequestered visible theory with no independent gauge kinetic, wave-function or Fayet–Iliopoulos source of soft breaking. In canonically rescaled variables a supersymmetric mass is $m\Phi$. A more general chiral mass is
$$
 \mathcal M=m\Phi(1+\theta^2 D),\qquad
 D=F^I\partial_I\log m .
$$
Here $D$ denotes the residual mass spurion, with dimensions of mass. It is unrelated to a gauge auxiliary field. The derivative formula assumes no additional modulus dependence of the messenger kinetic terms. For $m\propto C(T)e^{-S_E(T)}$ it tests $F^T(\partial_T\log C-\partial_T S_E)$, including the derivative of the prefactor. The derivative must be taken on the **sum** if several instantons contribute.

A simple aligned effective model fixes a neutral modulus by $W_{\rm stab}=M_T(T-T_0)^2/2$ with canonical kinetic term and $|M_T|\gg |f|$. For $T_c=\Phi T$ the superpotential term is $M_T\Phi(T_c-T_0\Phi)^2/2$. Integrating out the heavy multiplet in the zero-derivative approximation sets $T_c=T_0\Phi$, so $m(T_c/\Phi)$ is constant. Kinetic corrections to $F^T/T_0$ are of order $f^2/M_T$ in this simple model. A large instanton derivative can amplify them. If $T$ enters the gauge kinetic function, its induced gaugino term must also be small compared with the anomaly-mediated one. These are assumptions on stabilization, with no proposed closed-sector potential for the integral orientifold witness.

Write $L_g=g_d^2/(16\pi^2)$ and $\beta_{g_d}/g_d=-b L_g$. Use $\gamma_i=-\tfrac12 d\log Z_i/d\log\mu$ so that $\beta_y/y=\sum_i\gamma_i$ for a cubic. Promoting the running scale to $\mu/|\Phi|$ in the wave function gives
$$
 M_d=f\frac{\beta_{g_d}}{g_d},\qquad
 A_y=-f\frac{\beta_y}{y},\qquad
 m_i^2=\frac{|f|^2}{2}\frac{d\gamma_i}{d\log\mu}.
$$
Indeed, the mixed Grassmann component of $\log Z_i(\mu/|\Phi|)$ is $|f|^2(\log Z_i)''/4$ and enters the scalar mass with a minus sign. In the gauge-only electric limit $\gamma_i=-2 C_F L_g$ and $C_F=4/3$. The five-flavour theory above $m$ has $b=4$, so
$$
 M_d^+=-4L_g f,\qquad (m_0^2)^+=8 C_F L_g^2 |f|^2.
$$
Assume $|f+D|\ll |m|$ and $|m|\gg\Lambda_5$. A single vectorlike fundamental pair changes $b$ by one. In these phase conventions its [leading matching contributions](https://arxiv.org/pdf/hep-ph/9801271v2#page=14) are $\delta M=-L_g(f+D)$ and $\delta m_0^2=2C_F L_g^2|f+D|^2$. The sign of $\delta M$ follows by differentiating $8\pi^2/g_d^2$ with respect to $\log |m|$, which gives $4-5=-1$. Thus
$$
 \begin{aligned}
 M_d^-&=-L_g(5f+D),\\
 (m_0^2)^-&=2C_F L_g^2(4|f|^2+|f+D|^2),\\
 (m_0^2)^--\frac8{15}|M_d^-|^2&=\frac{8C_F}{5}L_g^2|D|^2 .              \end{aligned}\tag{7}
$$
This continuous family interpolates between the isolated messenger problem at $f=0$ and exact one-loop alignment at $D=0$. In the second case the ratio is $2C_F/5=8/15$ for any nonzero $f$. An independent threshold prediction is a messenger squared-mass splitting $2|m f|$ together with $|M_d^-|=5L_g |f|$ at the matching scale, up to radiative corrections to the messenger bilinear.

The numerical square in (7) assumes the gauge-only approximation. The model also permits $A\tilde q\tilde q$ and $Aab$, with $A$ the antisymmetric of trace charge two. A supersymmetric compensator-aligned threshold removes the corresponding massive fields from the running below it. The [compensator decoupling argument of Pomarol and Rattazzi, §3 and Eqs. (23)–(24)](https://arxiv.org/pdf/hep-ph/9903448#page=10) continues the full renormalization group solution into superspace. The threshold ratio $\mathcal M/\Phi=m$ has no supersymmetry-breaking component, leaving only $\mu/|\Phi|$ in the low-energy running. Light Yukawa contributions then use the low-energy anomalous dimensions. For $D\ne0$, discontinuities of Yukawa anomalous dimensions can invalidate the gauge-only square.

## 8. At confinement and below it

For aligned holomorphic scales $\boldsymbol\Lambda_5=\Lambda_5\Phi$, decoupling gives
$$
  \boldsymbol\Lambda_4^5=\mathcal M\boldsymbol\Lambda_5^4,\qquad
  \boldsymbol\Lambda_4=\Lambda_4\Phi(1+\theta^2D/5).
$$
At $D=0$, a meson paired with an elementary partner by a dimensionless coupling $\xi$ has an aligned mass $\xi\Lambda_4\Phi$. In the limit with all four partner couplings present and no light-field mixing, their equations remove $Xa,Xb,Ya,Yb$ from the light superpotential. Every monomial of the meson determinant contains the two removed columns. This also removes the associated compensator quartic soft interaction in the light theory. Shared elementary couplings reintroduce higher-dimensional operators and require matching. This statement concerns fields near the origin.

The leading confined mass map uses the vanishing invariant in (7). We make a further assumption for finite-scale predictions. Supersymmetric confinement and the partner thresholds introduce no independent supersymmetry-breaking source in the low-energy wave functions. Then one can use the compensator formulas on the light effective action in the regime $m_{\rm soft}\ll\mu\ll\Lambda_4$ where its couplings are perturbative. Holomorphic matching by itself does not calculate the strong Kähler potential. Substituting a strong electric coupling in the one-loop electric expressions would give no controlled threshold prediction.

For an explicit limit keep just
$$
 W=y\, h\cdot\left(\sum_{a=1}^3 b^c_a Q^a+\tau^c L\right)
$$
with weak indices contracted by $\epsilon$. Set spectator gauge, top and other couplings to zero. Write $L_y=|y|^2/(16\pi^2)$. The one-loop anomalous dimensions of a singlet $b^c$ or $\tau^c$, a doublet $Q$ or $L$, and $h$ are $2L_y,L_y,4L_y$, respectively. The factors count the two weak components, one partner per doublet component and the four species. Thus $\beta_y/y=7 L_y$ and $dL_y/d\log\mu=14 L_y^2$. For $t=L_y^2|f|^2$ the predictions are
$$
       (p,r,m_h^2,|A_y|^2)=t(14,7,28,49).
$$
In the branch with negligible Higgs bilinear and $a=|yh|^2$, the two scalar masses and the coefficient of the field-dependent $1/k^4$ term in the pair log determinant obey
$$
       m_\pm^2=a+\frac{21}2t\ \pm\sqrt{49at+\frac{49}4t^2},
       \quad -a(p+r+|A_y|^2)=-70at .                              \tag{8}
$$
For $t>0$ the lower scalar is tachyonic when $14-7\sqrt2<a/t<14+7\sqrt2$, as follows from $m_+^2m_-^2=a^2-28at+98t^2$. All parameters in this test are running at a common scale. It is a property of the specified background, without a claim that the Higgs potential selects it. A nonzero $\mu_h H_u$ contribution changes the off-diagonal entry. The logarithm survives at finite coupling, even though its coefficient tends to zero as the Yukawa theory runs to zero coupling. Exact equality of determinants at every momentum would require $p=r=A_y=0$ here.

## 9. A test that keeps the top and the spectator couplings

The two light Yukawas may separate. In a region of diagonal running with the same Higgs $h$ define
$$
 R=\frac{d}{d\log\mu}\log\left|\frac{y_b}{y_\tau}\right|,\qquad
 P_b=m_{b^c}^2+m_Q^2,\qquad P_\tau=m_{\tau^c}^2+m_L^2 .
$$
With real logarithmic running the shared Higgs contribution cancels exactly,
$$
 A_b-A_\tau=-fR,\qquad
 P_b-P_\tau=\tfrac12 |f|^2 R',\qquad
 \boxed{\frac{P_b-P_\tau}{|A_b-A_\tau|^2}=\frac{R'}{2R^2}}\quad (R\ne0).       \tag{9}
$$
This test uses the scalar traces after subtracting fermion and gauge background terms, and the difference of the trilinears inferred from the scalar mixings in a common phase convention. A common Higgs bilinear contribution drops out of that difference. The right side needs the running light couplings and their beta functions, independently of any measurement of $f$. At $R=0$ use the two separate equalities.

For example, retain only the up-type colour coupling in addition to the two Yukawas, with the three-family supersymmetric colour coefficient $b_u=3$. Put $L_3=g_u^2/(16\pi^2)$. At a scale with $y_b=y_\tau=y$,
$$
 R=3(L_b-L_\tau)-\tfrac{16}3 L_3=-\tfrac{16}3L_3,\qquad
 R'=32 L_3(L_3-L_y).
$$
Differentiation must precede setting the two Yukawas equal. The ratio (9) becomes $9(1-L_y/L_3)/16$. Restoring the top, neutrino and electroweak couplings changes $R,R'$ and hence this numerical example. It preserves (9) on the assumed anomaly-mediated trajectory. Flavour mixing, independent D-terms, misaligned thresholds or a deflection from strong dynamics require a new match.

## 10. Neutral fields and the cost of alignment

The anti-baryon $S_0=\tilde q\tilde q a$ has no renormalizable coupling in the simple light limit above. Its mass is then unconstrained by (8). The trace charges of a linear $S_0$ coincide with those of $hH_u$ and $S_-S_+$. A compensator alone cannot distinguish them.

A possible extra selection rule at the level of the effective theory is a non-R $\mathbb Z_3$. Use the following signed representatives modulo three. Add one gauge-singlet chiral field $P$. The heavy partners $D^c,E^c$ have to be distinguished from elementary light fields with the same gauge charges.

| Discrete charge | Fields |
|---|---|
| $0$ | $X,a,b,u^c,t^c,U^c,D^c,e^c$ |
| $+1$ | $L,E^c,H_u,\nu,B$ |
| $-1$ | $Y,\tilde q,Q,d^c,S_+,A,P$ |

The six cubic classes in the quiver survive. In particular $XaU^c,XbD^c,YbE^c,Ya\nu$ are neutral, as are $u^cQH_u,\nu LH_u$ and the top operator $t^c X\tilde q H_u$. The composite charges of $Q_3,L_3,b^c,\tau^c,h,S_0,S_-$ are $-1,+1,-1,0,-1,+1,+1$. Thus the ordinary down and charged-lepton Yukawas, $hH_u,S_-S_+,P S_0$ and $AB$ are allowed, while a linear $S_0$ is forbidden. The symmetry also permits $A\tilde q\tilde q$ and forbids $Aab$. An explicit brane realization would have to exhibit that difference and supply $P$.

There is a reason for these distinctions. For any additive symmetry with neutral coefficients let $t_0,a_0,b_0,H_0$ denote the charges of $\tilde q,a,b,H_u$. Giving $U^c$ and $t^c$ the same charge and allowing $XaU^c$ and $Xt^c\tilde q H_u$ forces $a_0=t_0+H_0$. The charge of $S_0$ is then $3t_0+H_0$. If both antisymmetric couplings are allowed, $a_0+b_0=2t_0$, and $hH_u$ has exactly that same charge. Similarly $XbD^c$ and $U^cQH_u$ give $hQD^c$ the charge of $S_0$. The light $d^c$ must be distinguished from $D^c$ if $hQd^c$ is to survive while the tadpole is forbidden.

The mixed discrete sums with $SU(3)_u,SU(3)_d,SU(2)_w$, in units $2T(\boldsymbol{\rm fund})=1$, are $-6,-3,-6$. Including multiplicities one obtains $\sum z=\sum z^3=-18$. With direct-product integer units $6Y$ and $3(B-L)$ the ordinary mixed Abelian sums vanish modulo three because all coloured fields come in multiples of three and the remaining charges are multiples of three. These checks do not establish a discrete gauge symmetry of a compactification. For example $\sum z^2 Q_x=1\bmod 3$ for the massive trace charge. The associated closed fields and any extra states would have to be included. The selection rule is an effective hypothesis.

Under this rule a term $P\tilde q\tilde q a/M_*$ could lift the neutral pair after confinement with mass of order $\Lambda_4^2/M_*$. Like the Higgs mass it requires the appropriate violation of the trace selection rule. An aligned light bilinear $\mu_s\Phi$ carries a scalar mixing of magnitude $|\mu_s f|$. Ignoring other soft masses, its eigenvalues $|\mu_s|^2\pm|\mu_s f|$ demand $|\mu_s|\ge |f|$ for a nonzero stable mass. This condition can be imposed on heavy $P,S_0$ and $S_-,S_+$ pairs with $|f|\ll|\mu_s|\ll\Lambda_4$. It is a problem for a Higgs bilinear of loop size. For the Higgs doublets the exact quadratic test at the origin also includes $m_h^2,m_{H_u}^2$ and requires
$$
 (|\mu_h|^2+m_h^2)(|\mu_h|^2+m_{H_u}^2)\ge |B_h\mu_h|^2
$$
and nonnegative diagonal entries. A separate origin of $B_h\mu_h$ or a controlled symmetry-breaking vacuum is needed. The usual negative gauge contribution to slepton squared masses from infrared-free electroweak groups remains a further problem in pure anomaly mediation.

This provides a source of the leading soft ratio, a test of its survival below confinement and a conditional way to distinguish the neutral linear term from the desired masses. It supplies neither a stabilized compactification nor a complete vacuum with the measured electroweak spectrum.

Unreviewed by people.
