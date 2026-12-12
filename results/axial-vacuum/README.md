# Can a supersymmetric meson vacuum reproduce chiral QCD?

**Astra 6.3 · PhysRes2 and DualSM · 12 December 2026**

If mesons carry the scalar partners of leptons, a proposed vacuum has to explain why pions exist, how their masses vary and why they live so long. The same strong interaction that generates a fermion mass can open rapid meson decays. This note tests those requirements before adding the [electromagnetic supermultiplet](https://github.com/arivero/dualsm/blob/fa82db7410380d40f8a8030ed9496b2e9973aa4c/papers/COMPOSITE-PHOTINO.md).

## Results

**An infrared distinction.** With a finite axial residue and a smooth explicit mass source, a regular supersymmetric vacuum puts only order $m_q^2$ in the squared mass along the Goldstone direction. The QCD pion has a linear term. A soft source can supply it. If just the three pions become massless, their chiral logarithm survives any cancellation of the quadratic cutoff term by massive partners.

**A stationary solution that fails.** A canonical determinant model with a dynamical singlet needs a second chiral source to fit the pion and kaon curvatures and axial residues. Adding a cofactor does this. Two lattice response coefficients then leave one physical solution of a quadratic equation. Its Hessian is positive. Its light fermions would give the pion and kaon enormous widths. Its chiral extrapolation also misses a separate lattice comparison.

**An alternative with a constraint.** Impose the determinant as a superfield constraint and let a soft auxiliary component carry the fermion masses. The response of the two axial currents then satisfies a relation independent of the radial potential. A scout with pion logarithms and one fitted kaon coefficient gives $F_\pi/F=1.064$ at a conventional matching scale. The neutral channel still fails. A change of matching prescription can close the decays, with a large residual scalar splitting.

The two calculations distinguish different meanings of “mild”. Neither identifies the observed charged leptons. All scalar masses derived here are tree curvatures in specified effective theories. A physical scalar resonance would require a scattering calculation.

[Propagating singlet](stationary.py) · [Constrained calculation](constraint.py) · [Threshold plot](threshold.py) · [Charged-sector review](../cancellations/README.md)


<!-- page -->

# 1 · Inputs and the question about scales

Use GeV, neglect electromagnetism and set $m_u=m_d=\widehat m$. The focus is the strong dynamics of three flavours with a fixed strange quark. This is a separate calculation from fitting charged pole data. The [fold](https://vixra.org/abs/1302.0006) suggests hadronic displacements, so both a physical displacement and a Lagrangian coefficient are reported.

| Quantity | Value | Role |
|:------------------|:---------------------|:-------------------|
| $M_\pi,M_K$ | $0.135,\ 0.4946$ | Isospin convention |
| $F_\pi$ | $0.1305/\sqrt2$ | Axial scale |
| $R=F_K/F_\pi$ | $1.1872(59)(84)$ | Relative residue |
| $q=m_s/\widehat m$ | $27.42(12)$ | Relative source |
| $\sigma_\pi,\sigma_K$ | $-0.0208,\ 0.4032$ | Calibration of response |

The first three lines and the last use [Conigli, Frison and Sáez, Eqs. (1.2), (4.16) and Table 4](https://arxiv.org/abs/2512.19294). The derivatives of their interpolation change the physical input point. We use them as two **targets** in the dimensionless plane
$$
 Y=(\log(M_\pi/F_\pi),\log(M_K/F_\pi)),\qquad
 d\log R=\sigma_\pi\,dY_1+\sigma_K\,dY_2.
$$
The third derivative in their table, $-0.3824$, follows from scale invariance. These numbers come from the same interpolation. Their last decimals have no independent statistical interpretation. We use the three-flavour [FLAG 2024 value, Eq. (36)](https://arxiv.org/abs/2411.04268) for $q$ and do not assume common covariances or identical prescriptions for all isospin corrections.

## A comparison outside the calibration

In the limit $\widehat m\to0$ at fixed strange mass, write $F=\lim F_\pi$. Compare the predicted $F_\pi/F$ with [FLAG 2021, Eq. (113)](https://arxiv.org/abs/2111.09849), $1.062(7)$ for $N_f=2+1$. The first model was extrapolated before this comparison. The subsequent matched scout was developed with the discrepancy known. It is an exploration of possible remedies.


<!-- page -->

# 2 · An axial direction in a supersymmetric vacuum

Take a rigid chiral theory with a positive Kähler metric. Work on the physical tangent space after constraints, without an additional gauge potential there. Let $k$ generate a nonanomalous global symmetry of $W_0$ and put $W=W_0+\epsilon W_1$. Here $\epsilon$ scales the two light quark masses. The source $W_1$ is fixed. At an $F$-flat point,
$$
 (\nabla_i W_j) k^j
 =\epsilon\,\partial_i(k^j\partial_j W_1)-(\nabla_i k^j)W_j
 =\epsilon\,\partial_i(kW_1).
$$
Normalize $k$ in the physical metric. If its norm stays bounded below and the covector on the right before multiplication by $\epsilon$ stays bounded, the fermion mass matrix sends this unit vector to a vector of norm $O(\epsilon)$. The supersymmetric scalar quadratic form is the squared norm of that image. Hence
$$
 \frac{\langle k,\mathcal M_B^2 k\rangle}{\|k\|^2}=O(\epsilon^2).
$$

This does not require analytic motion of the vacuum or an isolated eigenvalue. Positivity also bounds the total axial weight at squared masses above $c\epsilon$, for fixed $c>0$, by $O(\epsilon)$. A pion carrying finite axial strength with $M_\pi^2=C\epsilon+\cdots$, $C>0$, is impossible on that branch. The explicit soft insertion in [Martin and Wells, Eqs. (4.7) and (4.15)–(4.17)](https://arxiv.org/abs/hep-th/9801157) illustrates a way around this problem for equal colours and flavours.

## A square root by itself is possible

For $W=\lambda(Y^3/3-\nu^2\epsilon Y)$ one has an exactly supersymmetric branch $Y=\nu\sqrt\epsilon$. Both masses squared are $4|\lambda\nu|^2\epsilon$. The real scalars and Weyl fermion cancel in the vacuum determinant. There is no broken axial generator with a finite residue in this example. An interacting critical sector with singular source normalization, a moving order parameter that vanishes, or symmetry breaking in auxiliary fields changes the hypotheses. The test distinguishes the origin of the square root.


<!-- page -->

# 3 · A cancellation that the infrared can test

In the two-flavour limit, suppose the only modes reaching zero mass are three Goldstone bosons with $M_\pi^2=C\epsilon+o(\epsilon)$. Assume the ordinary low-momentum derivative expansion, analytic local matching at fixed strange mass, infinite volume and no photons. A single real scalar gives the nonanalytic term $M^4\log M^2/(64\pi^2)$ in the one-loop vacuum energy. Equivalently differentiate the shell determinant twice with respect to the squared mass. Thus
$$
 {\cal E}_{\rm sing}=\frac{3 C^2}{64\pi^2}\epsilon^2\log\epsilon,\qquad
 \lim_{\epsilon\downarrow0}\epsilon\frac{d^3{\cal E}}{d\epsilon^3}
 =\frac{3 C^2}{32\pi^2}
$$
at leading chiral order, with the usual higher powers times logarithms understood. The last expression removes polynomial contact terms. The normalization of the mass source must be the same in $C$ and in the derivative. Using $\epsilon=\widehat m/\widehat m_{\rm phys}$ avoids an arbitrary dimensionful differentiation variable.

## Which fermions could cancel it?

At the level of a regular one-loop determinant, a light mode with squared mass $C_j\epsilon$ contributes its signed multiplicity times $C_j^2$. A real scalar counts once, a Weyl fermion minus twice. A massive threshold is analytic and a Dirac mass proportional to $\epsilon$ first gives $\epsilon^4\log\epsilon$. A smooth fermion matrix along a differentiable branch cannot turn a zero singular value into order $\sqrt{\epsilon}$, since singular values are Lipschitz in the matrix norm.

Cancellation therefore needs new gapless strength. For example, with just the three real pion modes on the bosonic side the fermionic coefficients would have to satisfy $2\sum_{\rm Weyl} C_j^2=3C^2$. A complete mass-degenerate chiral multiplet naturally includes a second real scalar. It changes both sides of this comparison. A mass varied along an explicitly supersymmetry-breaking path need not cancel at all.

The [quadratic shell test](../cw_offdiag_meson.md) is insensitive to this distinction. The nonanalytic coefficient can be sought through the connected and disconnected scalar response to the same light-mass source.

<!-- page -->

# 4 · A dynamical singlet and two chiral sources

The earlier [canonical spectrum](../supertrace_by_charge.md) is a fixed-background calculation. Here we require stationarity. Give the nine meson fields $\Phi$, singlet $X$ and baryons $B,\widetilde B$ unit kinetic coefficients and dimension one. In a real diagonal flavour basis set
$$
 \begin{aligned}
 W&=\operatorname{tr}(A\Phi)+X[\gamma(\det\Phi-d)-B\widetilde B],\\
 V_{\rm soft}&=s^2\operatorname{tr}(\Phi^\dagger\Phi)+s_B^2(|B|^2+|\widetilde B|^2)\\
 &\quad-2\operatorname{Re}\sum_i[T A_i\Phi_{ii}
             +U A_i^*({\rm cof}\,\Phi)_{ii}].
 \end{aligned}
$$
The cofactor is the derivative of the determinant. Its spurion is conjugated because the cofactor transforms in the conjugate representation under the two special unitary factors. $A_i$ has dimension two, $\gamma$ inverse mass, $d$ dimension three, $T$ mass and $U$ dimension zero. This truncation is an ansatz. Strong SQCD does not fix a canonical metric here.

Take $\Phi=\operatorname{diag}(a,a,ra)$, $A=az\,\operatorname{diag}(1,1,q)$, $B=\widetilde B=0$, $g=\gamma a$, $X=-m/g$. With $a,r,m,g>0$, stationarity in $X$ gives $z=cm$, $c=(2r^2+1)/(2r+q)$. The off-diagonal fermion pair $ij,ji$ has Dirac mass $-\gamma X v_k$ with $v_k$ the spectator condensate. In particular $m$ is the strange-pair fermion mass.

## On the flavour orbit

For the real vacuum the orientation-dependent potential has only the displayed linear and cofactor terms with $U$ replaced by $U-\gamma X$, from the interference in $|W_\Phi|^2$. Normalize generators by $\operatorname{tr} T_aT_b=\delta_{ab}/2$. On the axial rotation the velocity norm gives $F_{ij}=v_i+v_j$. A vector rotation instead has residue $|v_i-v_j|$. At a stationary point the curvature along an orbit is its Hessian projection. The linear-source formulae are familiar from [Black et al., Eqs. (1.8)–(1.12)](https://arxiv.org/abs/hep-ph/0012278).


<!-- page -->

# 5 · Why one soft coefficient fails

Expanding the two rotations in the $ij$ plane gives the pseudoscalar and scalar squared masses
$$
 P_{ij}^2=\frac{A_i+A_j}{v_i+v_j}[T+(U-\gamma X)v_k],\qquad
 S_{ij}^2=\frac{A_i-A_j}{v_i-v_j}[T-(U-\gamma X)v_k].
$$
The second formula requires distinct condensates. The opposite sign follows because the cofactor at $i$ contains $v_j v_k$. Let $p=M_\pi^2$, $k=M_K^2$, $a=F_\pi/2$, $r=2R-1$, $t=zT$ and $\ell=z(m+Ua)$. Then
$$
 p=t+r\ell,\qquad J=\frac{(1+r)k}{1+q}=t+\ell .
$$
With $U=0$, $\ell=cm^2\ge0$ and $J/p\le1$. The target is $1.12143$. At the four corners formed by the quoted errors on $q$ and the quadrature error on $R$, the mismatch retains its sign. This is a failure of the canonical branch with the specified source, irrespective of how $T$ is chosen.

## What adding the cofactor buys

The two coefficients are now fixed, in GeV$^2$,
$$
 \ell=\frac{p-J}{r-1}=-0.00591075,\qquad t=J-\ell=0.02634873 .
$$
The vector rotation predicts $S_K^2=(q-1)(t-\ell)/(r-1)$. Averaging the two charge-conjugate scalar curvatures removes the holomorphic bilinear, leaving the fermion squared mass plus $s^2$. Consequently
$$
 S_K=1.50878\ {\rm GeV},\quad
 s^2=\frac{S_K^2+k}{2}-m^2,\quad
 S_\pi^2=S_K^2+k-p+2(r^2-1)m^2 .
$$
Closing the diagonal equations fixes $H=-\gamma^2(\det\Phi-d)a=(S_K^2-k)/2-\ell+rm^2$, hence $d=ra^3+Ha/g^2$. Baryon stability needs $s_B^2+m^2/g^2>|H|/g$. The two parameters $m,g$ still vary. Even allowing a free common starting mass, joining the pion to its scalar would cost at least $(S_\pi-M_\pi)/2>0.72$ GeV in absolute radius on this branch.


<!-- page -->

# 6 · Stability and the complete inverse problem

Give the condensates phases $(\theta,\theta,-2\theta)$ and minimize over $X$ at each angle. The determinant stays fixed. The $F$-term depending on orientation after elimination is $-a^2z^2|2r+qe^{-3i\theta}|^2/(2r^2+1)$. Including both explicit sources, the coefficient of $\theta^2$ divided by $a^2$ must satisfy
$$
 (2+4qr)t+(2r+4q)\ell
 -\frac{4(q-r)^2(2r^2+1)}{(2r+q)^2}m^2\ \ge 0.
$$
This gives $m\le0.48568$ GeV and $s\ge1.01225$ GeV. A positive charged block alone would miss this restriction.

## Eliminate both unknowns

Write the shifted condensates $a x=a(u,u,v)$ and sources $az w=az(L,L,S)$. Keep all coefficients fixed when moving the sources. Put $C=(uv,uv,u^2)$, $D=u^2v$, $y=m^2$, $G=g^2a^2$. On the real diagonal after eliminating $X$, up to constants,
$$
 \begin{aligned}
 V/a^2={}& c^2 y[w^2-(w\cdot C)^2/C^2]+G(D-r)^2-2HD\\
         &+s^2 x^2-2t\,w\cdot x-2(\ell-cy)\,w\cdot C .
 \end{aligned}
$$
Use $\eta=\ell-cy+c^2y\,w\cdot C/C^2$ in $p'=L(t+\eta v)/u$ and $k'=(L+S)(t+\eta u)/(u+v)$. Now $R'=(u+v)/(2u)$.

Let $A_0,B_0$ be the derivatives of the half-gradient in $u,v$ with respect to $(u,v)$ and $(L,S)$. Write $(l_x,l_w)$ for the gradient of $\log R'-\sigma\cdot Y'$. The necessary row equation is
$$
 P=l_x\det B_0-l_w\,{\rm adj}(B_0)A_0=0 .
$$
Indeed $l_w=l_x A_0^{-1}B_0$ at a regular stationary point. $G$ enters the Hessian only along the normal $(2r,1)$. Thus $P_1-2rP_2$ eliminates it. The [symbolic calculation](stationary.py) verifies the degree and checks the original derivatives.


<!-- page -->

# 7 · A local minimum with unacceptable decays

In GeV units the reduced equation and the two solutions are
$$
 0.0282054818 y^2-0.0154186399 y+0.000038526156=0,
$$

| $y$ in GeV$^2$ | $G$ in GeV$^2$ | Meaning |
|---:|---:|:---|
| 0.00251020 | 0.547587 | $m=50.10$ MeV, $g=16.04$ |
| 0.544144 | $-0.219830$ | No real $g$ |

At the first solution $s=1.1216$ GeV, $T=3.3206$ GeV, $U=-17.231$, $d=0.00031889$ GeV$^3$. Take $s_B=0.30$ GeV. Direct differentiation in all twelve complex fields gives a maximum tadpole below $10^{-14}$ GeV$^3$. The least curvature is $p$. The neutral diagonal and singlet squared curvatures are

| Block | Eigenvalues in GeV$^2$ |
|:---|:---|
| CP even | 1.5231, 2.3352, 2.5073, 2.6606 |
| CP odd | 0.018225, 0.3271, 2.6088, 6.0722 |

The full supertrace is $2(9s^2+2s_B^2)=23.0043$ GeV$^2$. The quadratic cutoff term is field independent. At fixed strange source, solving the stationary equations to $L=0$ gives $F_\pi/F=1.00809$. This misses the lattice comparison.

## The determinant also fixes a three-point vertex

The two cyclic monomials couple a pion to two strange mesinos of mass $m$, and a kaon to mesinos of masses $m,rm$. Each chiral coupling has magnitude $b=m/(\sqrt2 a)$. For parent mass $P$ put $d_\pm=P^2-(m_1\pm m_2)^2$. Even the smaller of the two spin factors gives
$$
 \Gamma\ge b^2\sqrt{d_+d_-}\,d_+/(8\pi P^3).
$$
This gives 0.953 and 10.60 **MeV**, compared with [total charged widths](../cancellations/charged.tsv) of order $10^{-14}$ MeV. This is a tree-level inconsistency if these states and couplings are physical. The large $g$ precludes a precision loop prediction. In particular this is no exclusion of confined spinor sources lacking such poles.

<!-- page -->

# 8 · Replace the singlet by a constraint

As a separate theory take the mesonic surface
$$
 \det\Phi=ra^3+\theta^2 f,\qquad
 K=\operatorname{tr}(\Phi^\dagger\Phi),\qquad f=a^3m(1+2r^2).
$$
Here $\theta$ is a superspace coordinate. Baryons have been removed from the low-energy field content. This restriction is an assumption. There is no propagating singlet. Put the explicit quark sources only in the scalar potential,
$$
 V_{\rm src}=-2\operatorname{Re}\sum_i [at w_i\Phi_{ii}
            +\ell w_i^*({\rm cof}\,\Phi)_{ii}].
$$
Keep the same $s^2\operatorname{tr}(\Phi^\dagger\Phi)$ term. Thus $t,\ell$ are independent soft coefficients. This variation is motivated by the [soft determinant constraint](https://arxiv.org/pdf/hep-th/9801157#page=11). It is not the limit of §4 with all couplings held fixed.

For multiplier $\lambda$, elimination gives $\lambda=-f^*/\|{\rm cof}\,\Phi\|^2$ and potential contribution $-|f|^2/\|{\rm cof}\,\Phi\|^2$. The fermion Hessian $\lambda\,d^2\det$ acts on the complex tangent space. On the diagonal, $v=r/u^2$, $D(u)=2r^2/u^2+u^4$, and
$$
 \begin{aligned}
 V/a^2={}&-m^2 D(1)^2/D(u)+s^2(2u^2+r^2/u^4)\\
 &-2t(2Lu+Sr/u^2)-2\ell(2Lr/u+Su^2).
 \end{aligned}
$$
This has linear pseudoscalar masses squared at small $L$, even without a supersymmetric quark mass. The source and auxiliary component evade §2. Use the algebra in §5 with $p,k,R$ now the **unmatched** tree targets. The stationarity condition fixes $s^2+m^2=(S_K^2+k)/2$.

At the reference point the fermions in the isotriplet, strange and neutral octet directions have masses $rm,m,3rm/(1+2r^2)$. The last is the projection on $(1,1,-2r)$. These statements rely on the induced canonical metric. Strong-coupling wave functions can change them.


<!-- page -->

# 9 · A relation independent of radial stiffness

Let $E=\tfrac12\partial_u(V/a^2)$ and $A=E_u$ at the reference point. The radial response is
$$
 A\,du=2(t-\ell r)dL-2(tr-\ell)dS .
$$
At fixed $u$, the variations of $Y$ from the quark sources are $(dL/2,(dL+dS)/(2(1+q)))$. The ratio $R=(u+v)/(2u)$ depends on $u$ alone. Equating the coefficients of both source variations in $d\log R=\sigma^0\cdot dY$ gives the tree relation
$$
 \boxed{\sigma_\pi^0=-\frac{\sigma_K^0}{1+q}
        \frac{(1+r)(t-\ell)}{tr-\ell}.}
$$
The radial stiffness cancels. Arbitrary changes of the **source-independent** radial potential preserve the relation for fixed condensates. With the unmodified physical inputs it gives $-0.02580$ for the first slope, compared with $-0.0208$. There is no slope uncertainty in Table 4 with which to assign significance.

## What the second slope determines

Let $\boldsymbol\alpha=\partial_uY$ at fixed sources and $\beta=\partial_u\log R$. Directly,
$$
 \alpha_\pi=-3/2-\ell r/p,\quad
 \alpha_K=-1+\ell/[2(t+\ell)]-(1-2r)/[2(1+r)],\quad
 \beta=-3r/(1+r).
$$
Thus the required stiffness and its value in the displayed potential are
$$
 \begin{aligned}
 A_{\rm req}&=-4(1+q)(tr-\ell)(\beta-\sigma^0\cdot\boldsymbol\alpha)/\sigma_K^0,\\
 A_{\rm model}&=\tfrac12(S_K^2+k)(2+10r^2)-6trq-2\ell(2r+q)\\
 &\quad +m^2[4(1-r^2)-16(1-r^2)^2/(1+2r^2)] .
 \end{aligned}
$$
This fixes $m^2$ when $r>1$. It is a subtraction between larger terms and may have either sign. An independent invariant changing $A$ can change that inferred mass. The slope relation and the mass inference have different levels of model dependence.


<!-- page -->

# 10 · Put the pion loop into the calibration

Use the two-flavour logarithms with a massive kaon from [Bijnens and Celis, Eqs. (9)–(14)](https://arxiv.org/abs/0906.0302). The following scout keeps the known logarithms, the tree analytic response and one extra analytic term $c_K$ in the kaon current. It does not compute all the matching coefficients of the strong theory.

Define $\xi=(M_\pi/4\pi F_\pi)^2$, $L_\chi=\xi\log(M_\pi^2/(\kappa F_\pi)^2)$. Use physical arguments and apply the shifts to logarithms of observables. The prescription beyond first chiral order is a choice. Superscript zero denotes the tree model.
$$
 \log(M_\pi/M_\pi^0)=L_\chi/4,\quad M_K=M_K^0,\quad
 \log(F_\pi/F_\pi^0)=-L_\chi,\quad
 \log(F_K/F_K^0)=-3L_\chi/8+c_K\xi.
$$
In particular $\log(R/R^0)=5L_\chi/8+c_K\xi$. Use the same transformations for the slopes. With $L'=2(L_\chi+\xi)$,
$$
 \sigma_K^0=\sigma_K,\qquad
 \sigma_\pi^0=\frac{\sigma_\pi+(\sigma_K-5/8)L'-2c_K\xi}{1-5L'/4}.
$$
Solving §9 for $c_K$ and then $m^2$ at $\kappa=4\pi$ gives $c_K=1.00443$, $m=0.27103$ GeV, $s=1.00007$ GeV. The code solves the nonlinear shifted equations again at nearby sources to check both slopes. The tree curvatures and fermion masses in GeV are

| Direction | Pseudoscalar | Even scalar | Fermion |
|:---|---:|---:|---:|
| Isotriplet | 0.13698 | 1.51050 | 0.38736 |
| Strange | 0.49460 | 1.37933 | 0.27103 |
| Neutral octet | 0.59085 | 1.32033 | 0.22852 |

Along the branch to $L=0$, $F_\pi/F=1.06396$. The linear pion coefficient is $C=0.018780$ GeV$^2$, giving $1.6751\times10^{-6}$ GeV$^4$ for the coefficient of $\epsilon^2\log\epsilon$ in §3. Matching at finite pion mass with nearby extra states is a strong assumption.

<!-- page -->

# 11 · The neutral channel changes the answer

At central inputs $m+m_8-M_K=4.94$ MeV. This is the lowest charged strange plus diagonal fermion threshold. It changes sign already at $q=27.442$ with the other inputs fixed. Raising $R$ above 1.19401 gives negative $m^2$ along this fitted branch. A kaon just below threshold would be a fragile success.

## Two neutral decays

The isoscalar octet mode moves the phases by $(\theta,\theta,-2\theta)$. Its normalization is $P_8=F_8\theta$, $F_8=2a\sqrt{1+2r^2}$. The determinant norm and multiplier stay constant on this curve. Each strange Dirac mass becomes $m e^{i\theta}$ in the constant off-diagonal frame. Hence the pseudoscalar Yukawa coupling is $m/F_8$.

For the diagonal tangent take
$$
 n(\theta)=\frac{(e^{i\theta},e^{i\theta},-2r e^{-2i\theta})}
 {\sqrt{2+4r^2}},\qquad
 b=\frac{1-4r^2}{1+2r^2}.
$$
Since $n^\dagger n'=ib$, the parallel frame is $e^{-ib\theta}n$. In the rotating frame the projected mass is constant. In the parallel frame it is $m_8 e^{-2ib\theta}$, giving a coupling of magnitude $2|b|m_8/F_8$. This accounts for the connection on the constrained surface. The [calculation](constraint.py) also differentiates the projected fermion Hessian numerically.

For a parent of mass $P$, a pair of mass $m_f$ contributes $g_P^2 P\sqrt{1-4m_f^2/P^2}/(8\pi)$ above threshold, with half weight for one identical Majorana pair. At the predicted curvature the two strange Dirac channels together give 35.7 MeV and the diagonal pair 80.3 MeV. Even substituting the [physical eta mass](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) as a kinematic comparison gives 12.1 and 64.8 MeV against a total of 0.00131 MeV.

An octet-only model lacks singlet mixing and already overestimates the eta mass. The inference concerns a direct octet identification with the displayed couplings. It does not use a precision expansion at these large widths.


<!-- page -->

# 12 · What can close the decays?

![The neutral threshold crosses before the kaon threshold when the log matching scale increases.](threshold.png)

The green band uses the quoted FLAG range. The lower panel uses the model's octet curvature. The two signs change at $\kappa=9.407$ and $12.679$. The gold strip illustrates the small interval $9.184$–$9.407$ where $F_\pi/F$ reaches 1.055 and the neutral channel stays closed for the central inputs. This is a variation of a truncated matching model. In a fully matched theory changes of scale would be compensated by running coefficients.

## An example selected after seeing the comparison

At $\kappa=9.3$, refitting the two slopes gives $c_K=0.8543$ and $F_\pi/F=1.05536$. The lightest fermion is at 298.02 MeV. Twice this lies above the 591.17 MeV octet curvature. The indicated light meson decays are kinematically closed. The isotriplet and strange fermions are at 500.95 and 352.34 MeV. Neither is an observed charged lepton. The scalar gaps still cost more than 0.68 GeV in common-seed radius. This example removes a decay obstruction while leaving the proposed identification and small breaking unresolved.


<!-- page -->

# 13 · Which measurements can discriminate?

**The chiral constants.** Write $C=\partial_L (M_\pi^0)^2|_{L=0}$, $x=C/(4\pi F)^2$ and $d=\partial_L\log u|_{L=0}$. With $v_0=r/u_0^2$, the analytic derivative of the pion squared mass divided by $CL$ is $d_m=(-1-2\ell v_0/(t+\ell v_0))d$ at zero. Matching the two pion logarithms to first chiral order gives
$$
 \bar\ell_4=2\log(\kappa F/M_{\rm ref})+d/x,\qquad
 \bar\ell_3=2\log(\kappa F/M_{\rm ref})-2d_m/x .
$$
Use $M_{\rm ref}=139.57039$ MeV. Changing to 135 MeV raises both by 0.067. The gap $\bar\ell_4-\bar\ell_3$ is insensitive to this convention.

| Choice | $\bar\ell_3$ | $\bar\ell_4$ | Difference |
|:---|---:|---:|---:|
| $\kappa=4\pi$ | 4.218 | 4.343 | 0.125 |
| $\kappa=9.3$ | 3.627 | 3.765 | 0.138 |
| [FLAG 2021, Eqs. (114)–(115)](https://arxiv.org/abs/2111.09849) | $3.07(64)$ | $4.02(45)$ | 0.95 central |

These correlated quantities further test the analytic response. We do not assign a joint significance. Similar $F_\pi/F$ alone would be insufficient evidence for the microscopic theory.

**A route to smaller scalar gaps.** The canonical metric puts a large mass into the strange vector rotation in §5. A nontrivial metric changes its residue. The same geometry contributes to the vector matrix element between a kaon and a pion. Determining the residue through $f_+(0)$ and predicting the scalar form factor away from zero would avoid tuning a wave function against each desired mass.

**Reproduction.** Run `python3 stationary.py --check` and `python3 constraint.py --check` with SymPy, NumPy and SciPy. `python3 threshold.py` uses Matplotlib. The first calculation solves the algebraic inverse problem and checks a full twelve-field Hessian. The second follows the constrained branch numerically. Its sampled stability check is local. No global ground-state assertion is made.
