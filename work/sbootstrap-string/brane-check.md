# Type I on two smooth elliptic threefolds

I checked the following two constructions using the large-radius holomorphic description. Neither fixes the moduli or incorporates all radiative and nonperturbative corrections.

## Common formulas

Let \(p:X\to B\) be a generic smooth Weierstrass threefold with integral fibres, section \(\sigma\), fibre class \(F\) and \(B\) the plane blown up in \(r\) general points. Suppress pullbacks and write \(c=-K_B\), \(H\) for the plane line. Then \(c^2=9-r,\ e(B)=3+r\). By [Friedman–Morgan–Witten (7.28), (7.30)](https://arxiv.org/pdf/hep-th/9701162#page=75), \(c_2(X)=12\sigma c+(102-10r)F,\ \sigma^2=-\sigma c\).

For the symmetric D9 bundle \(\mathcal V=\bigoplus_i(W_i\otimes L_i\oplus W_i^*\otimes L_i^{-1})\) write \(L_i=\mathcal O_X(D_i), N_i=\dim W_i\). Take the bulk discrete B field zero. [Blumenhagen–Honecker–Weigand (7), (9)–(11)](https://arxiv.org/pdf/hep-th/0510050#page=4) count the D9 stack once. Thus
\[
 \sum N_i=16,\quad
 [5]=c_2(X)+\sum N_i\,{\rm ch}_2(L_i)=c_2(X)-\tfrac12 c_2(\mathcal V),
 \qquad\sum N_i D_i=0\pmod2 .
\]
For \(J=t(\sigma+bc)\), \(b>1,\ t\) large, \(\sigma+c\) is nef and relatively ample and \(c\) ample on the base. For all \(cD_i=0\), the D9 lines have common zero slope. In the [Type I FI and gauge kinetic formulas](https://arxiv.org/pdf/0711.0209#page=2) the integrals of \(J^2D_i,D_i^3,D_ic_2(X)\) vanish separately. The D9 gauge kinetic terms grow as \(t^3\), the D5 terms as \(t\), allowing weak gauging of the D9 flavour symmetry. [BHW (13), (16), (19)](https://arxiv.org/pdf/hep-th/0510050#page=6) give the axionic couplings. A generator of charges \(q_i\) on the \(W_i\) remains massless when \(\sum N_iq_iD_i=0\). Each \(99\) index vanishes by the cubic and linear conditions on the fluxes, which hold for every linear combination.

For the D5 sheaf \(\mathcal B=i_*\Theta[-1]\) on a curve \(C\), \(\Theta^2=K_C\), duality gives
\[
 {\rm Ext}^1_X(\mathcal B,\mathcal V)=H^0(C,\Theta\otimes\mathcal V|_C),\quad
 {\rm Ext}^1_X(\mathcal V,\mathcal B)=H^0(C,\Theta\otimes\mathcal V^*|_C).
\]
The orientifold identifies these two orientations. In the \({\rm Ext}^1\) convention the net multiplicity is minus the Euler characteristic in BHW (9). With \(n\) D5 units the fundamentals of \(USp(2n)\) on a rational curve of \(L_i\)-degree \(d_i\) occur \(\max(0,d_i)\) times in \(W_i\) and \(\max(0,-d_i)\) times in its conjugate. Net D9 matter over all D5s vanishes from \(D_i[5]=0\), so opposite signs on different D5s are mandatory when a visible stack has nonzero index. Mixed diagonal \(U(1)\)-\(Sp^2\) anomalies cancel by the BHW exchange.

## First model, two confining sectors

For \(r=5,\ D=E_1-E_2,\ L=\mathcal O_X(D),\ N=16\), the class is \(12\sigma c+36F\). Six D5 units on each \(C_+=\sigma E_2,\ C_-=\sigma E_1\) give opposite sets of sixteen fundamentals and mixed anomaly coefficients \(\pm16\) with fundamental instanton index one. The diagonal \(U(1)\) is massive. Each rational curve has normal \(\mathcal O(-1)^{\oplus2}\), eliminating adjoint Wilson modes and antisymmetric motions. For \(A=\pm2D\), \(H^0(B,A)=H^2(B,A)=H^0(B,A+K_B)=0\) by ampleness of \(c\). Riemann–Roch gives \(\chi(B,A)=-3\), and elliptic Leray gives \(h^1(X,p^*A)=3\). On \(C_+\), the restriction \(H^1(B,-2D)\to H^1(E_2,\mathcal O(-2))\) is onto because \(H^2(B,-2D-E_2)=0\) by Serre duality. Exchange 1 and 2 for \(C_-\). The class acts by the connecting homomorphism \(H^0(\mathcal O)\to H^1(\mathcal O(-2))\) of the spin-twisted bundle extension. With the Serre pairing this is the cubic \(A_{ij}J_{ab}P^{ia}P^{jb}\). Both tensors are alternating, so exchange of the chiral fields preserves the product. One linear combination of each three-dimensional multiplicity space participates. Physical normalization remains open.

Each \(USp(12)\) has \(N_c=6,N_f=8\). The confining superpotential is proportional to \({\rm Pf}(PP)/\Lambda^{13}\). Near the origin the meson and one conjugate \(99\) field acquire a supersymmetric mass. Two vectorlike \(120+\overline{120}\) pairs remain. Indeed \(H^2(B,{\rm End}\,\mathcal V_B)=0\), so these pullback deformations have no ordinary holomorphic obstruction on the base. Ignoring thresholds the common \(SU(16)\) has one-loop \(b_0=48-42-12=-6\) above confinement and \(48-28=20\) after both massive pairs leave. Later strong dynamics is a separate question. The two independent symplectic groups produce no mixed \(W\otimes W^*\) meson.

### Residual D5

Put \(h=2c-E_1-E_2=c+(H-E_1-E_2)+(2H-\sum E_i)\). The last two curves are disjoint exceptional curves. Contracting them gives a degree-six del Pezzo, and \(h\) pulls back its anticanonical system. Generic \(C\in|h|\) is smooth of genus one, with \(h^2=hc=6\). Take
\[
 R=p^{-1}(C)\cap(6\sigma+6c),\qquad [R]=6\sigma h+36F .
\]
The second divisor denotes a general member. On \(S=p^{-1}(C)\) let \(s=\sigma|_S,\ M=\mathcal O_C(c)\). The Weierstrass monomials \(1,x,y,x^2,xy,x^3\) have coefficients in powers \(6,4,3,2,1,0\) of \(M\), respectively. The global systems on the base are free. The last coefficient is a nonzero constant, so \(R\) misses \(s\) and both visible D5 stacks. The free system on \(S\) has square \(216>0\), hence a generic member is smooth and connected by Bertini. Adjunction gives \(2g_R-2=216+36=252\).

For \(q:R\to C\) the affine equations eliminate \(y^2,x^3\), leaving the weighted basis \(1,x,y,x^2,xy,x^2y\). Thus \(q_*\mathcal O_R=\bigoplus_{j=0,2,3,4,5,7}M^{-j}\). Since \(\mathcal O_C(C)=M\) and \(R\) misses the section, \(N_{R/X}=q^*(M\oplus M^6)\). In particular \(h^0(N)=6+96=102\).

On this one D5 choose a flat symplectic bundle \(U\) of rank two. Since \(D\cdot h=0\), the unwanted \(59\) sections for a split \(U=A\oplus A^{-1}\) lie in \(H^0(R,\Theta_R\otimes L^{\pm1}|_R\otimes A^{\pm1})\). The forbidden \(A\)'s form a finite union of proper translates of theta, of degree \(g_R-1\) after twisting. Choose all \(b_i\) holonomies trivial and all \(a_i\) diagonal in a symplectic basis. This real torus in the Jacobian is maximally totally real by positivity of the imaginary period matrix, so a proper analytic divisor cannot contain an open subset. Choose phases off all these divisors, with the first two noncentral. Conjugate only \(a_2\) by a small generic \(SU(2)\) element. The surface relation still holds, the common centralizer becomes discrete, and vanishing persists by semicontinuity. This gives an irreducible flat choice with no spectator \(59\) or continuous gauge factor. The split choice instead leaves a \(U(1)\).

The irreducible bundle has \(h^1(R,{\rm ad}\,U)=3(g_R-1)=378\) complex flat-bundle deformation directions. The normal motions have antisymmetric Chan–Paton tensor \(\wedge^2 U=\mathcal O_R\). These separate classical tangent counts use the six-dimensional D5 gauge field for Wilson lines and the transverse hypermultiplet for motions, as in [Witten §3](https://arxiv.org/pdf/hep-th/9511030#page=12) and [§4.1](https://arxiv.org/pdf/hep-th/9511030#page=18). BHW p.5 groups \(H^1(\mathcal O)\) with antisymmetric modes in its brief unfluxed summary. The curved irreducible-bundle calculation here uses the actual gauge connection. No claim that these neutral directions all remain flat quantum mechanically is needed.

## Second model, one rigid USp(28) sector

For \(r=2,\ D_1=-E_1+E_2,\ D_2=H-2E_1-E_2,\ D_3=D_1+D_2\), all three are \(c\)-orthogonal. Their squares are \(-2,-4,-8\). The original triplet lines are \(D_2,-D_2,D_3,-D_2,-D_1\) repeated for three colours, plus the neutral \(2D_1\). Their sum is \(2D_1\) and their half-instanton cost is \(37F\), leaving \([5]=12\sigma c+45F\). For the two up-type and three down-type labels separately the line sums vanish. Thus the usual electric charge is massless in this background. The D9 centralizer has Lie algebra \(u(9)+u(3)+u(3)+u(1)\), with a rank-two axion mass map on the abelian part. The desired diagonal colour and electric charge are embedded subgroups. The vacuum does not uniquely select them.

### Visible section and tadpole

The surface \(S=p^{-1}(E_1)\) is a generic rational elliptic surface. Restriction of the Weierstrass coefficients is onto since \((m+1)c-E_1\) is ample for \(m=4,6\), so Kodaira kills \(H^1(B,mc-E_1)\). In the cubic-pencil picture choose the zero section \(e_9\) and a disjoint exceptional section \(T=e_1\). The normal sequence for \(T\subset S\subset X\) has \(\mathcal O(-1)\) on both sides and splits. Inside \(X\) the section has class \(\sigma E_1+F\), with the coefficient of \(F\) fixed by its zero intersection with \(\sigma\).

To see why the extra lattice on \(S\) does not give a different integral class, \(e_1-e_9-f\) with \(f\) the pencil fibre lies in the integral orthogonal of \(e_9,f\), generated by \(e_i-e_{i+1}\) for \(i=1,\ldots,7\) and \(h_{\rm plane}-e_1-e_2-e_3\). Degenerate a marked pencil so the indicated pair becomes infinitely near or the indicated three points become collinear. Each corresponding exceptional root then becomes a vertical \((-2)\)-curve disjoint from \(e_9\), contracted to an ordinary double point in the Weierstrass model of the surface. The normal derivative of the Weierstrass equation transverse to \(E_1\) in the threefold may be chosen nonzero there, using the free linear system \(6c-E_1\) for the residual coefficient. The ambient threefold stays smooth. In a nearby fibre the corresponding vanishing sphere lies in a ball in the smooth threefold and has zero integral class there. Transporting back in the family proves the equality. This argument uses a generic marked pencil and independent transverse coefficients.

Fourteen D5 units on \(T\) leave
\[
 [5]_{\rm rest}=\sigma(12c-14E_1)+31F
  =2\sigma\ell+\sigma C+31F,\quad
 \ell=H-E_1-E_2,\quad C=24(H-E_1)+10(H-E_2).
\]
Blowing down \(\ell\) gives the quadric. A generic bidegree \((24,10)\) curve misses the contracted point and has genus \(23\cdot9=207\). Both section components miss \(T\). Choose the 31 smooth fibres over separate points away from all base curves. Generic flat holonomies kill their \(59\) matter. Their gauge and normal modes still exist. The two units on \(\sigma\ell\) give a separate \(USp(4)\) with 24 fundamentals. The degrees for \((D_1,D_2,D_3,2D_1)\) are
\[
 \begin{array}{c|rrrr}
 T&1&2&3&2\\
 \sigma\ell &0&-2&-2&0\\
 \sigma C &-14&-24&-38&-28 .
 \end{array}
\]
For every column \(14d_T+2d_\ell+d_C=0\). The nonzero spectator indices are unavoidable. A generic irreducible flat rank-two bundle on the genus-207 component removes its continuous gauge factor and can minimize each \(59\) cohomology to the index by the theta argument above, but leaves twice the absolute degrees in conjugate D9 representations. No spectator carries a visible \(USp(28)\) index. This matters when interpreting the 496 as part of a larger theory.

### Pairing after confinement

Reorient the lines positively on \(T\) and call the four Chan–Paton blocks \(A,B,C',N\), of sizes \(9,3,3,1\), degrees \(2,3,1,2\), classes \(D_2,D_3,D_1,2D_1\). The dimension of the fundamental multiplicity space is \(18+9+3+2=32\). There is no Wilson or normal chiral field on the visible curve. The symplectic sector has \(N_c=14,\ N_f=16\). The [confining superpotential of Intriligator–Pouliot (8)](https://arxiv.org/pdf/hep-th/9505006#page=6) is proportional to \({\rm Pf}(PP)/\Lambda^{29}\) in unrescaled mesons. The antisymmetric coordinates have dimension 496 before couplings to the \(99\) fields are added.

For block classes \(U,V\), restriction of \(H^1(B,-U-V)\) onto \(H^1(E_1,\mathcal O(-d_U-d_V))\) is onto because \(H^2(B,-U-V-E_1)=0\), by the negative \(c\)-degree of its Serre dual. Since \(T\to E_1\) is an isomorphism, the cubic rank on wavefunctions is that of polynomial multiplication
\[
 H^0(\mathcal O(d_U-1))\otimes H^0(\mathcal O(d_V-1))
 \longrightarrow H^0(\mathcal O(d_U+d_V-2)).
\]
It is \(d_U+d_V-1\). For identical blocks only the alternating Chan–Paton tensor couples. Thus the diagonal ranks are \(108,15,3,0\), and the off-diagonal ranks in lexicographic order are \(108,54,27,27,12,6\), total 360. The remaining 136 mesons at this order are
\[
 {\rm Sym}^2 A\oplus3{\rm Sym}^2 B\oplus\wedge^2 B\oplus{\rm Sym}^2 N
 \oplus 2(A\otimes B)\oplus(A\otimes N)\oplus(B\otimes N).
\]
Writing \(A=A_1+A_2+A_3\) with \(A_1=3_{2/3}\), \(A_2=\bar3_{-2/3}\), \(A_3=\bar3_{1/3}\), and \(B=3_{-1/3}\), the original \(W\) has triplet part \(A_1\otimes H^0(\mathcal O(1)) + B\otimes H^0(\mathcal O(2))\). In its exterior square the surviving colour antitriplets in \(uu,ud,dd\) number \(0,2,1\). In its tensor product with the conjugate, excluding neutral endpoints, three neutral, one positive and two negative colour singlets survive. The original complete 15 and 24 therefore do not both remain light. A physical window with all 496 accessible requires a hierarchy of canonically normalized couplings.

A single smooth elliptic fibre with trivial spin twist and trivial D9 restriction would instead give all 32 fundamentals but also an adjoint Wilson mode and two antisymmetric motions. On any smooth connected curve the simultaneous unit multiplicities \(h^0(\Theta L)=h^0(\Theta L^{-1})=1\) require degree zero by Riemann–Roch and genus at least one. Central Wilson lines preserving the full gauge group leave its adjoint bundle trivial, and a free quotient still has genus at least one. A fixed-point projection would require a separate twisted-sector calculation.

The \(uu\) pairing is stable against a class of deformations. If \(E_B\) is any \(c\)-slope-polystable orthogonal bundle, then \(H^2(B,{\rm ad}\,E_B(-E_1))=0\) by Serre duality, since \({\rm Hom}(E_B,E_B\otimes(K_B+E_1))=0\) by negative relative slope. Thus the restriction is still onto for the pullback. With two colour triplet flavours of charge \(2/3\), the positive splitting degrees on the rational curve must be \(2\) or \(1+1\). In the first case \({\rm Sym}^2 H^0(\mathcal O(1))\to H^0(\mathcal O(2))\) is an isomorphism, and in the second each relevant multiplication is between constants. All three charge-\(4/3\) antitriplets therefore pair under these assumptions. The argument presumes massless \(99\) fluctuations, exact charge and colour, and a pullback D9 bundle.

### Possible separation of scales

Keep a fixed nonsingular shape \(J=tJ_0\) at small \(g_s\) and large dimensionless \(t\), and use string-frame ratios. For a dimensionless harmonic D9 connection fluctuation \(a\), the D9 action gives
\[
 K_a\sim M_s^2 t^2/g_s.
\]
There are three volume powers and one inverse metric in the one-form norm. On the curve the normalized internal Dirac operator scales as \(M_s/\sqrt t\), so its linear perturbation scales as \(aM_s/\sqrt t\). Hence for nonzero overlap
\[
 y_{\rm KK}\sim \sqrt{g_s}\,t^{-3/2},\qquad g_5^2(M_{\rm KK})\sim g_s/t,\qquad
 y_{\rm KK}/g_5(M_{\rm KK})\sim t^{-1}.
\]
Here \(g_5\) denotes the four-dimensional gauge coupling of the wrapped D5 group. A four-dimensional Weyl rescaling changes both masses in the normalization equally.

At \(N_f=N_c+2\) one has \(b=3(N_c+1)-N_f=2N_c+1\) and \(C_F=(2N_c+1)/4\) for \(T_F=1/2\). The gauge contribution of two fundamentals to the [one-loop beta function, Martin (6.5.1), (6.5.4), (6.5.9)](https://arxiv.org/pdf/hep-ph/9709356#page=67) gives
\[
 {d\ln y\over d\ln\mu}=-{4C_Fg_5^2\over16\pi^2}+\cdots,\qquad
 {d\ln g_5\over d\ln\mu}=-{b g_5^2\over16\pi^2}+\cdots.
\]
Thus \(y/g_5\) retains its leading power \(t^{-1}\) down to fixed small \(g_5=g_*\). Higher gauge terms integrate to finite factors over that interval. Weak D9 terms integrate to order \(t^{-2}\), and Yukawa self-corrections are of order \(t^{-2}\ln t\) in the same counting. If the confining theory has a regular finite matching at its origin, if light moduli and thresholds do not add a competing scale, and if no other relevant perturbation appears, the induced pair mass satisfies \(m_{\rm pair}/\Lambda=O(t^{-1})\). This would give a regime \(m_{\rm pair}\ll E\ll\Lambda\) in which the full 496 are accessible. It is a scaling argument under the stated assumptions. At fixed string mass both scales go to zero, with \(\Lambda/M_{\rm KK}\) exponentially small in \(t/g_s\). No measured splitting or absolute mass follows.
