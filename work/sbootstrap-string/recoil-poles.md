# The two ends and the first fermion pole of a recoiling string

**Working derivation, 29 December 2026.** The original finite-speed action has a strictly positive energy mismatch when its current density fluctuates independently of the ends. One local change to the carrier gradient gives exact transport at finite speed. Its conserved charge has unit residue. Two operators confined to the caps see only the mean fraction of the material in those caps, even when both act on precisely the same constituents.

## Input and new assumption

Use the [QCDString electric trap](https://github.com/arivero/qcdstring/blob/e44416c/outputs/2025-where-the-flux-lives/endpoint-partner-test.md#L43-L74), the normalized two-end spin and gauge projection of [PhysRes2 §3](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.md#3--how-much-of-the-pole-does-the-operator-see) and the [DualSM conventions](https://github.com/arivero/dualsm/blob/07214531/papers/ADJOINT-TRANSPORT.md#L9-L75). Work at fixed spin component after removing the centre of mass. The ends sit at \(p=-\gamma r,\ q=(1-\gamma)r\), with separation kinetic energy \(kP_r^2\). The extra adjoint sees the exterior linear potential. Grant the compensated rest energy and tuned contacts. Its frozen Hamiltonian \(h_r\) has nodeless zero mode \(\phi_r=\sqrt{W/Z}\), where

\[
 W=f(D/L)^2,\quad f(y)=\mathrm{Ai}(y)/\mathrm{Ai}(0),\quad
 L=t^{1/3},\quad A=Lf'(0)^2,\quad Z=r+2A .
\]

Here \(D\) is distance to the segment and \(t\) the carrier kinetic coefficient. The following uses the propagating sheet in [worldsheet.md, (3)](worldsheet.md), with both ends dynamical,

\[
 S_e=\int d\tau\left\{\frac{\dot r^2}{4k}-V(r)
 +\frac{\mathcal K}2\int dx\,\frac{c^{-2}U_\tau^2-U_x^2}{W}\right\},
 \qquad n=U_x,\quad j=-U_\tau,\quad J^\mu=(n,j).
\]

Take \(U(-\infty)=0,\ U(\infty)=1\), so \(\int n\,dx=1\). The material description requires \(n>0\). Use a common regulated monotone configuration space, smooth fields at the cutoff, finite mode number and reflecting boundaries where necessary. One can truncate the caps, use the truncated integral for \(Z\), and take the natural factorized boundary condition on the orbital. The Gaussian wave action alone does not impose monotonicity on all quantum configurations. Results about isolated poles assume a simple even ground state \(\Omega\), energy \(E_0\), gap \(\Delta>0\), and a self-adjoint common quantization \(H_e\). No removal of these regulators is proved.

## 1. A local material carrier and its Ward identity

Introduce a Grassmann amplitude \(\xi\) per unit material, with a constant fermionic shift symmetry. The following action implements this assumption with the conserved density and flux themselves,

\[
 S_f=\int d\tau dx\left[
 \frac i2 J^\mu \xi^\dagger\overleftrightarrow{\partial_\mu}\xi
 -t n |\partial_x\xi|^2\right].                                      \tag{1}
\]

The shift variation is a boundary term because \(\partial_\mu J^\mu=0\). In the canonical distance field \(\chi=\sqrt n\,\xi\), the time derivative is canonical, the velocity is exactly \(j/n\), and the gradient becomes \(t|B_n\chi|^2\) with \(B_n=\partial_x-\tfrac12\partial_x\log n\). Thus the advection vertex has one coefficient fixed by the same current as the time derivative. For \(n=\phi_r^2\), \(tB_n^\dagger B_n=h_r\) including the contact jumps. For a moving density the new term relative to the original action is the local potential

\[
 t\left[\frac{(\sqrt n)''}{\sqrt n}-\frac{\phi_r''}{\phi_r}\right].
\]

The microscopic assumption is that the gradient measures variation per unit material amplitude. Conservation of \(J^\mu\) alone does not require the new potential. For a local scalar correction to \(-t\partial_x^2\) it is fixed by demanding a zero mode \(\sqrt n\) on every density configuration.

The equation of motion and the flux boundary condition give

\[
 \partial_\tau(n\xi)+\partial_x(j\xi-itn\,\partial_x\xi)=0,\qquad
 Q=\int dx\,n\xi,\qquad
 [H,Q]=0,\qquad \{Q,Q^\dagger\}=1 .                              \tag{2}
\]

For the quantum statement change to \(y=U(\tau,x)\), with \(X\) the inverse position, and \(F(\tau,y)=\xi(\tau,X)\). The full first-order form is \(i\int dy\, F^\dagger\overleftrightarrow{\partial_\tau}F/2\). This removes the velocity from the symplectic form **before** quantizing the sheet and ends. In a single occupied spin channel the resulting Hamiltonian and isometry are

\[
 H_o=H_e\otimes1-t\partial_y\!\left[n(X)^2\partial_y\right],\qquad
 (J\psi)(r,U;y)=\psi(r,U),\qquad 0<y<1 .                          \tag{3}
\]

Use the positive gradient form with natural zero flux. The coefficient is an operator of the moving sheet. The constant \(y\) subspace reduces the entire form, proving \(H_oJ=JH_e\). Equivalently \(Q^\dagger=\int_0^1 F^\dagger dy\) creates its unit vector. The derivative of the carrier energy with respect to any sheet or end coordinate vanishes on this subspace, so backreaction there is exactly zero in addition to the common sheet stress. Excited modes do exert stress. This construction includes the momentum terms quadratic in the connection that would arise by quantizing in distance coordinates. It assumes the same ordering and vacuum subtraction in both sectors.

For a prescribed rapid displacement the tracked density is \(n(\tau,x)\), which propagates, rather than the instantaneous equilibrium density \(W/Z\). Equation (5) of the previous note tests a different moving operator. Changing coordinates alone leaves the difference intact, as section 3 shows.

## 2. First normalized two-leg pole

For a source \(g_i(r,U;y)\) let \(O_i^\dagger=\int dy\,g_i F^\dagger\), with the fixed end projection understood. Normalize it by \(\langle\int |g_i|^2dy\rangle_\Omega=1\) before looking for a pole. Define \(m_i=\int g_i dy\), \(g_i^\perp=g_i-m_i\), and \(\bar m_i=\langle m_i\rangle_\Omega\). The resolvent between the two preparations splits exactly,

\[
 \begin{split}
 G_{ij}(z)&=\langle O_i^\dagger\Omega|(z-H_o+E_0)^{-1}|O_j^\dagger\Omega\rangle\\
 &=\langle m_i\Omega|(z-H_e+E_0)^{-1}|m_j\Omega\rangle
 +\langle g_i^\perp\Omega|(z-H_\perp+E_0)^{-1}|g_j^\perp\Omega\rangle .
 \end{split}                                                     \tag{4}
\]

Here \(H_\perp\) acts on functions of zero material mean. Under the gap hypotheses below, the first pole is at zero transfer energy. Its residue is \(\bar m_i^*\bar m_j\). The Ward identity gives \(G_{Qi}=\bar m_i/z\) and \(G_{QQ}=1/z\). The diagonal strength outside the pole is the sum of \(\operatorname{Var}_\Omega(m_i)\) and \(\langle\|g_i^\perp\|^2\rangle_\Omega\). These two terms resolve excitations of the moving background and of the orbital complement separately.

Use left and right cap preparations \(g_i=\mathbf1_{C_i}(X)/\sqrt{\mu_i}\), with \(C_L=\{x<p\}\), \(C_R=\{x>q\}\). The independently measurable cap charges are \(\mu_L=\langle U(p)\rangle,\ \mu_R=\langle1-U(q)\rangle\). Disjoint support makes the full strength matrix the identity. The first residue and the integrated remainder are

\[
 \boxed{\quad Z^{(0)}=
 \begin{pmatrix}\mu_L&\sqrt{\mu_L\mu_R}\\
 \sqrt{\mu_L\mu_R}&\mu_R\end{pmatrix},\qquad
 Z^{(\mathrm{rest})}=I-Z^{(0)} .\quad}                             \tag{5}
\]

The common spin and phase convention is fixed by (2). For symmetric ends, the even cap source has strength \(2\mu\) and the odd one has zero. The missing even fraction \(1-2\mu\) is the mean interior charge. The off-diagonal pole is cancelled in the equal-time sum by the excited states. With frozen ends and sheet each \(\mu=A/(r+2A)\), which tends to zero at long length while the full charge keeps unit residue. Sharp caps are admissible for this unweighted spectral sum. Smeared probes use (4).

A detector built from the same ends and the distance field \(\chi\) can instead use the fixed Airy orbital \(f(D/L)/\sqrt A\) on each cap. This has unit norm without any dynamical material insertion. Its pole amplitudes are

\[
 \alpha_i=\frac1{\sqrt A}\left\langle\int_{C_i} f(D/L)\sqrt n\,dx\right\rangle_\Omega,
 \qquad |\alpha_i|^2\le\mu_i .
\]

Cauchy–Schwarz on the cap and on the background ensemble gives the bound. Equality requires the shape \(n\propto f^2\) in that cap and a nonfluctuating integrated cap charge. Thus the material and fixed detectors agree at equilibrium and generally separate under recoil.

The static two-end orbital insertion covering the whole trap has \(g_s=\phi_r(X)/\sqrt{n(X)}\). Its exact ground strength in (3) is

\[
 Z_s=\left\langle\int dx\,\phi_r\sqrt n\right\rangle_\Omega^2\le1 .
\]

The inequality is strict if \(n\ne\phi_r^2\) on configurations of positive weight. A large residue from a composite interpolator can coexist with a nonzero deficit. Neither a static overlap nor a rank-one pole alone proves the current identity (2).

## 3. What happens with the original moving Hamiltonian

Keep the same material coordinates and advection but retain the old \(h_r\) at every instant. Then \(H_o^{\rm old}=H_e\otimes1+K_s\), where \(s=(r,U)\), \(K_s\) is unitarily equivalent to \(h_r\), and its kernel vector is \(\eta_s(y)=\phi_r(X)/\sqrt{n(X)}\). Write \(P_s=|\eta_s\rangle\langle\eta_s|\), and let \(E_1(r)>0\) be the first frozen orbital gap. Define

\[
 b_s=\frac{\Delta E_1(r)}{\Delta+2E_1(r)},\qquad
 \beta=\langle b_s\rangle_\Omega-
       \left\|\langle b_s P_s\rangle_\Omega\right\| .
\]
Then
\[
 \boxed{\inf\operatorname{spec}H_o^{\rm old}-E_0\ \ge\ \beta>0}
                                                                  \tag{6}
\]
whenever the kernels are not collinear on the support of the ground state. This includes independent material-density fluctuations at fixed separation.

To prove (6), decompose any vector as \(\Omega F+G\), with \(G\) orthogonal to the even ground in its background variable. Reserve \(\Delta\|G\|^2/2\). Minimize the remaining \(\Delta\|G\|^2/2+\int ds\, E_1\|(1-P_s)(\Omega F+G)\|^2\) pointwise over \(G\). The lower bound is \(\langle b_s\|(1-P_s)F\|^2\rangle_\Omega\). The averaged positive trace-class operator in (6) has trace \(\langle b_s\rangle_\Omega\) and rank at least two. Also \(\beta\le\Delta/2\). This proves strict separation without a uniform orbital gap. For (3), the same proof on the zero-mean complement gives a gap at least \(\langle b_s\rangle_\Omega>0\) with \(E_1\) replaced by the positive first material-gradient eigenvalue at each regulated configuration. This justifies isolating the pole in (4).

### Leading shift and leaked spectral strength

There is a quantitative comparison when the common sheet and end Hamiltonian is harmonic near a stable minimum, with small zero-point displacements at fixed cutoff. Use its **coupled** normal modes \(b_\lambda\) of frequency \(\omega_\lambda>0\), retaining both end inertia and sheet inertia. The first variation of \(\eta_s\), evaluated at equilibrium \(n_0=\phi^2\), is

\[
 a=-\frac{\delta n-\partial_r n_0\,\delta r}{2n_0}
   =\sum_{m>0,\lambda} a_{m\lambda}|m\rangle
        (b_\lambda+b_\lambda^\dagger).
\]

Here \(|m\rangle\) are the frozen orbitals in material coordinates with energies \(E_m\). Smooth the contacts or use a co-moving form regulator for a differentiable expansion. The exact zero-vector equation gives \(\delta K|0\rangle=-K_0 a\) and \(\langle0|K^{(2)}|0\rangle=\langle a|K_0|a\rangle\), where \(K^{(2)}\) denotes the quadratic term. Eliminating the excited states gives the inverse ground-entry resolvent through quadratic order,

\[
 G_{QQ}^{\rm old}(z)^{-1}
 =z-\sum_{m,\lambda}|a_{m\lambda}|^2
  \left[E_m+\frac{E_m^2}{z-E_m-\omega_\lambda}\right]+\cdots .
\]

Thus the first positive shift is \(\sum |a_{m\lambda}|^2 E_m\omega_\lambda/(E_m+\omega_\lambda)\). The leading missing pole weights for the material and static-orbital insertions, respectively, are

\[
 1-Z_Q^{\rm old}=\sum|a_{m\lambda}|^2
       \frac{E_m^2}{(E_m+\omega_\lambda)^2}+\cdots,\qquad
 1-Z_s^{\rm old}=\sum|a_{m\lambda}|^2
       \frac{\omega_\lambda^2}{(E_m+\omega_\lambda)^2}+\cdots .       \tag{7}
\]

The second expression includes the variation of the source itself. The leading lost strengths sit in orbital-plus-wave states. No continuum convergence of these sums is assumed.

## 4. Independent measurement of the first mechanical recoil line

In the same harmonic approximation let \(r_*\) minimize \(V+\mathcal K/(2Z)\), with curvature \(\kappa>0\). Use \(M=1/(2k)\), \(\mu_w=\mathcal K/(c^2Z_*)\), and \(\nu_m^2=c^2E_m/t\). Expand \(\delta U=\partial_r U_0\,\delta r+\phi\sum_m u_m\chi_m\). The orthonormal wave profiles of [worldsheet.md, (4)–(5)](worldsheet.md) are \(\chi_m=B_{\!n_0}|m\rangle_x/\sqrt{E_m/t}\) in distance space. Write \(\zeta_m=-2\langle m|\partial_r\phi\rangle_x/\sqrt{E_m/t}\). The quadratic action contains

\[
 2L_e^{(2)}=M\dot{\delta r}^{\,2}-\kappa\,\delta r^2+
 \mu_w\sum_m[(\dot u_m+\zeta_m\dot{\delta r})^2-\nu_m^2u_m^2].
\]

Eliminating \(u_m\) gives the displacement response to a separation force at \(s=\omega^2\). Omit modes with \(\zeta_m=0\) from this response and from the effective mass below.

\[
 D(s)^{-1}=\kappa-s\left[M+\mu_w\sum_m
                 \frac{\zeta_m^2\nu_m^2}{\nu_m^2-s}\right].
\]

For equal end masses \(\zeta_1=0,\ \zeta_2\ne0\) by parity and the single node on the positive half-line. There is exactly one bright root \(0<s_b<\nu_2^2\) by strict monotonicity. Its effective mass is \(M_b=M+\mu_w\sum_m\zeta_m^2\nu_m^4/(\nu_m^2-s_b)^2\). With the midpoint removed, the first term in the connected Euclidean correlator of the two end positions is

\[
 \langle\delta p(\tau)\delta q(0)\rangle_c
 \supset-\frac{\gamma(1-\gamma)}{2M_b\sqrt{s_b}}
                e^{-\sqrt{s_b}|\tau|}.
\]

Its fraction of the energy-weighted separation sum is \(M/M_b<1\). The same root contributes \(a_{mb}=-\langle m|\partial_r\phi\rangle_x\,s_b/[(\nu_m^2-s_b)\sqrt{2M_b\sqrt{s_b}}]\) to (7), in particular a nonzero \(m=2\) term. In (3) the recoil line is identical on the two paired states because background observables commute with the material zero mode. This mechanical correlator and the fermionic two-leg pole (5) have different energy references and different normalizations.

**Physical limit.** The current in (2) generates an internal fermionic shift. Its bracket counts one unit of material, whereas a [four-dimensional supertranslation](https://github.com/arivero/dualsm/blob/07214531/papers/ONE-CURRENT-TWO-PROBES.md#L39-L47) has momentum-dependent normalization on independent gauge and matter probes. The action does not identify a lepton, generate the rest cancellation, or supply an embedding into a Type I 59 Higgs vacuum. A microscopic realization must derive both the momentum vertex and the simultaneous density-dependent potential, and preserve the gauge projection. Equations (5)–(7) provide separate tests of that claim.
