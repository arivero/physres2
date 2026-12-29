# Can one Type I compactification bind the 59 fields and couple them to the 99 states?

OpenAI Codex with the DualSM, ConnesKK and PhysRes5 repository specialists · 29 December 2026. Working calculation. DualSM [c3f800a](https://github.com/arivero/dualsm/tree/c3f800a8cbea2f3b3896d4faee4086ba53a6d60a). The geometric examples and pole calculations are deductions for this comparison. They use leading large-volume open-string theory and a four-dimensional supersymmetric confined description. A full string amplitude, a stabilized vacuum and a Standard Model identification remain open.

## 1. Which projection allows a mass coupling?

In the half-five-brane-per-fixed-point model on $T^4/\mathbb Z_2$, a 59 fundamental has surviving central charge $-3$, a 99 antisymmetric $+2$. See [Berkooz et al., §3.2, p. 23](https://arxiv.org/pdf/hep-th/9605184#page=23). The $SU(16)$ contraction would use a **conjugate** 99 antisymmetric, so its total charge is $-3-3-2=-8$. The symplectic rank-six stack is absent there. Further reduction on an unfluxed two-torus keeps eight supercharges. The vector-multiplet vertex with a hypermultiplet and its conjugate does not imply a three-hypermultiplet superpotential. Moving branes or changing the compactification changes these tests.

Consider instead Type I on a smooth elliptically fibred Calabi–Yau threefold with O9, a D9 bundle and wrapped D5s. [Witten, §3](https://arxiv.org/pdf/hep-th/9511030#page=14) identifies the six-dimensional symplectic stack and 59 matter. [Kachru–Seiberg–Silverstein, §3.1](https://arxiv.org/pdf/hep-th/9605036#page=7) derive the spin-twisted restriction count, and [Cvetič–Weigand, Table I](https://arxiv.org/pdf/0711.0209v3#page=2) give the compact Type I spectrum. Use a left-chiral convention in which the independent 59 modes are
\[
  H^0(C,\Theta\otimes V_{32}|_C),\qquad \Theta^2=K_C.
\]
The dual orientation is identified by the orientifold. Simultaneous conjugation changes the handedness convention. On $C=\mathbf P^1$, a D9 weight line of degree $d$ supplies $d$ modes for $d>0$, from $H^0(\mathcal O(d-1))$. For $d<0$ the dual weight supplies $-d$. A zero degree supplies none. At a rigid $(-1,-1)$ curve there are no adjoint Wilson or antisymmetric geometric zero modes since $H^1(\mathcal O_C)=H^0(N_{C/X})=0$.

## 2. A compact pair of rigid stacks

Use a generic smooth Weierstrass fibration $p:X\to B$ over $B=dP_5=\mathrm{Bl}_5\mathbf P^2$, with section $\sigma$, fibre $F$ and $c=c_1(B)=3H-\sum E_i$. The points are general. Thus $c^2=4$, $c_2(B)=8$, and $\sigma^2=-\sigma p^*c$. The Weierstrass linear system is free away from the zero section by the base sections of $-6K_B$. Its equation has a nonzero transverse derivative at the section. Singular fibres are allowed. By [Friedman–Morgan–Witten, (7.27)–(7.28)](https://arxiv.org/pdf/hep-th/9701162v2#page=75),
\[
 c_2(X)=12\sigma c+52F .
\]
Suppress base pullbacks below. Choose $D=E_1-E_2$, $L=p^*\mathcal O_B(D)$ and
\[
 V_{32}=(W\otimes L)\oplus(W^*\otimes L^{-1}),\qquad W=\mathbb C^{16}.
\]
It has an orthogonal pairing. There are sixteen complex D9 lines with images. The probe parity condition holds because $16D$ is even. For $J=a\sigma+bc$, $b>a>0$ in the ample region, $Dc=0$ implies $J^2c_1(L)=c_1(L)c_2(X)=c_1(L)^3=0$. Hence the perturbative FI term vanishes, and at large overall volume the D9 kinetic coefficient is positive. Both D5 areas are $b-a$. See [Blumenhagen–Honecker–Weigand (BHW), (7), (11), (24)–(31)](https://arxiv.org/pdf/hep-th/0510050#page=4) and [Cvetič–Weigand, §II](https://arxiv.org/pdf/0711.0209v3#page=2).

Use $C_+=\sigma E_2$, $C_-=\sigma E_1$. Their normal sequences split because each term is $\mathcal O(-1)$ and $H^1(\mathcal O)=0$. They are disjoint, and the respective degrees of $L$ are $+1,-1$. Put six D5 charge units on each, i.e. a 12-dimensional symplectic Chan–Paton space on each. In the BHW convention the total D5 class is
\[
 [5]=c_2(X)+16\,\mathrm{ch}_2(L)=12\sigma c+36F,\quad
 [5]-6[C_+]-6[C_-]=6\sigma h+36F,\qquad h=2c-E_1-E_2 .
\]

**Spectator realization.** The curves $H-E_1-E_2$ and $2H-\sum E_i$ are disjoint $(-1)$-curves. Contract them. The pullback of the new anticanonical class is $h$, with $h^2=ch=6$. Take a smooth genus-one $C_0\in|h|$ and set $S=p^{-1}(C_0)$, $s=\sigma|_S$, $M=\mathcal O_{C_0}(c)$ of degree six. A general $R\in |6s+6p^*M|$ on $S$ is the desired sixfold cover. In Weierstrass coordinates use $1,x,y,x^2,xy,x^3$ with respective coefficient lines $M^6,M^4,M^3,M^2,M,\mathcal O$. The constant nonzero coefficient of $x^3$ avoids $s$. The linear system is free and big, hence a general member is smooth and connected. Here $R^2=216$, $K_SR=36$, $g(R)=127$. Its image class in $X$ is $6\sigma h+36F$ and $D\cdot R=0$.

One D5 charge unit on $R$ can have a flat symplectic Wilson bundle $A\oplus A^{-1}$. A general $A\in\mathrm{Pic}^0(R)$ avoids the finite union of theta translates for $\Theta_R\otimes A^{\pm1}\otimes L^{\pm1}|_R$. These degree-126 bundles then have no sections. There is no massless 59 on the spectator. A split Wilson bundle leaves an abelian gauge field. An irreducible flat $SU(2)$ perturbation removes this continuous centralizer while preserving the zero count by semicontinuity. For instance take all surface $b_i$ holonomies trivial and all $a_i$ diagonal, choosing phases away from the theta divisors. These characters form a maximally totally real torus in the Jacobian. Rotate one of two noncentral $a_i$ slightly away from the common axis. The surface relation still holds. Neutral spectator and geometric moduli remain. This is a choice of holonomy. Its dynamical selection remains open.

## 3. What the disk couples

At zero charged vevs the visible algebra contains $\mathfrak{su}(16)$. The diagonal D9 $U(1)$ has a Stückelberg coupling proportional to $16D$ and remains a perturbative selection rule. The two 59 fields are $P_+\in(12,1;W)_{+1}$ and $P_-\in(1,12;W^*)_{-1}$. The 55 groups have no central $U(1)$. Their mixed abelian anomalies have opposite signs and magnitude eight for fundamental index $1/2$, requiring the corresponding axion transformation as in [BHW, (13)](https://arxiv.org/pdf/hep-th/0510050#page=6). In particular the instanton factors in the two Pfaffians must transform. The cubic $SU(16)$ anomalies cancel between opposite stacks, and each symplectic stack has an even number of defining Weyl fields.

The 99 massless chiral fields are three $A_r\in\Lambda^2 W$ with charge $+2$ and three $X_r\in\Lambda^2 W^*$ with charge $-2$. In fact
\[
 H^1(X,L^{\pm 2})=H^1(B,\mathcal O_B(\pm 2D)),\qquad h^1=3.
\]
The other Leray contribution $H^0(B,K_B\pm 2D)$ vanishes. On the base $h^0(\pm 2D)=h^2(\pm 2D)=0$ by ampleness of $c$, and Riemann–Roch gives $1+(\pm2D)^2/2=-3$. There is no adjoint chiral zero mode from $H^1(X,\mathcal O_X)$.

For $C_+$ a 99 field $\alpha\in H^1(X,L^{-2})$ deforms the restricted $\bar\partial$ operator. On the spin-twisted 59 zero modes this gives
\[
 H^0(\mathcal O)\xrightarrow{\ \alpha|_{C_+}\ }H^1(\mathcal O(-2)).
\]
The map from global $\alpha$ onto $H^1(C_+,\mathcal O(-2))$ is surjective. In the base restriction sequence the obstruction group $H^2(B,-2D-E_2)$ vanishes because $(K_B+2D+E_2)c=-3$. The opposite stack uses $2D,E_1$ with the same argument. Pair the resulting class with the second 59 mode by Serre duality. This is the holomorphic tree vertex, also described by the open-string product in [Aspinwall–Katz, (22)–(25)](https://arxiv.org/pdf/hep-th/0412209#page=8) and the restriction dependence of [Kachru–Silverstein, §§2.2–2.3](https://arxiv.org/pdf/hep-th/9608194v2#page=6). The symplectic and D9 contractions both change sign, so the two commuting chiral fields give a nonzero symmetric contraction in their combined indices. This determines **rank**, leaving the physical disk normalization open.

With $J_\pm$ the symplectic forms set $\mathcal M_\pm=P_\pm^t J_\pm P_\pm$. In each multiplicity space choose the active 99 linear combination $X_0$ or $A_0$ given by restriction. Contract skew tensors by summing $i<j$. At the retained order
\[
 W_{\rm tree}=y_+X_0\cdot\mathcal M_+ + y_- A_0\cdot\mathcal M_- .
\]
Here $1+1-2=0$ and $-1-1+2=0$. Each nonzero restriction couples all 120 components.

## 4. Confinement and physical overlap

Gauge the visible currents weakly compared with the symplectic strong scales. Each $USp(12)$ has $N_c=6$, $2N_f=16$, $b_0=13$. In the decoupled four-dimensional limit its regular origin is s-confining, with the [Intriligator–Pouliot (8)](https://arxiv.org/pdf/hep-th/9505006#page=6) superpotential
\[
 W=W_{\rm tree}-\sum_{\eta=\pm}\frac{\operatorname{Pf}\mathcal M_\eta}{32\Lambda_\eta^{13}}.
\]
The Pfaffians have degree eight in the raw mesons of dimension two. Their Hessians vanish at zero. The $F$ and $D$ terms vanish there in this truncation. For a common large Kähler scaling $t$, $\mathrm{Re}\,f_9$ grows as $t^3/g_s$ while $\mathrm{Re}\,f_5$ grows as $t/g_s$. Thus the 9 gauge probe can be much weaker at matching. Thresholds, the normalized Yukawas and further instantons need independent control. Take $|\mu_\pm|\ll\Lambda_\pm\ll M_{\rm KK}$ and weak visible gauging as the regime for the following pole calculation.

For one sector write $m=\sqrt{Z_M}\mathcal M_+/\Lambda_+$ and $x=\sqrt{Z_X}X_0$ in a diagonal normalized frame. The isolated quadratic term is $W_2=\mu\, x\cdot m$, $\mu=y_+\Lambda_+/\sqrt{Z_XZ_M}$. These positive kinetic coefficients are physical matching inputs. The other branch exchanges $X$ and $A$. The two sectors pair one 99 and one 59 multiplet of opposite chirality each. At this order **two vectorlike pairs** of unlifted 99 antisymmetrics survive. They carry sextets as well as antitriplets. No net family chirality results. The one-loop visible coefficient in $T(W)=1/2$ units changes from $48-42-12=-6$ above confinement to $48-28=20$ below both pair masses. At finite visible coupling a coloured or $SU(16)$-charged propagator is a matching object. Use global probes in the decoupling limit or specify external dressing. An isolated coloured asymptotic state has not been shown.

In a canonical two-derivative description, omit the universal Feynman factor $i$. With $s=p^2$ the pole terms for one skew component are
\[
 \langle m\,m^\dagger\rangle=\langle x\,x^\dagger\rangle=\frac{1}{s-|\mu|^2},\qquad
 \langle m\,x\rangle=0,\qquad
 \langle F_m\,x\rangle_{\rm pole}=\frac{-\mu^*}{s-|\mu|^2}.
\]
The auxiliary equation is $F_m=-\mu^*x^\dagger$ to linear order. The mixed Weyl propagator $\langle\psi_m\psi_x\rangle$ has the same pole and numerator $\mu^*\epsilon_{\alpha\beta}$ up to spinor phase. The four-component charged fermion is $(\psi_m,\bar\psi_x)$. The full 59 top component interpolates the perturbative 99 scalar's conjugate. In microscopic fields this component contains $J(\phi F+F\phi-\psi\psi)$, whereas the bottom contains $J\phi\phi$ and the middle component $J(\phi\psi+\psi\phi)$. Matching a bare two-fermion operator would also require its auxiliary and contact terms. There is **no** ordinary mixed two-bottom scalar pole in this quadratic action. These statements use the same local supercharge, as in [DualSM §3](https://github.com/arivero/dualsm/blob/c3f800a/papers/COMPOSITE-SUPERCHARGE.md#L47-L85). They leave the mass and the absolute residue of the microscopic source undetermined.

### If a common bottom scalar pole is required

A test at the next scale uses a massive 99 chiral pair $A_n,X_n$ with opposite charges and mass $M_n$. In a fixed canonical source basis set
\[
 W_2=x_0\mu_0 m+x_n(\mu_n m+M_n a_n).
\]
The positive-charge block $(m,a_n)$ then has squared-mass matrix
\[
 H_+=\begin{pmatrix}|\mu_0|^2+|\mu_n|^2&\mu_n^*M_n\\
 M_n^*\mu_n&|M_n|^2\end{pmatrix},\qquad
 [(s-H_+)^{-1}]_{12}=\frac{\mu_n^*M_n}{(s-s_l)(s-s_h)}.
\]
This gives a light residue $\mu_n^*M_n/(s_l-s_h)$ and the opposite heavy residue. At large volume restriction to $C_+$ is a distribution on smooth $L^{-2}$-valued $(0,1)$-forms, annihilating exact modes by Stokes. It is supported on the curve and cannot be a finite sum of smooth harmonic functionals. Hence some coexact mode has nonzero restriction. The holomorphic quadratic gauge term $\int_X\Omega\wedge A\wedge\bar\partial X$ pairs coexact modes with the dual charge. This supplies a candidate $\mu_n$. Its numerical normalized value, tower sums and any other terms of order $\Lambda/M_{\rm KK}$ remain to be computed. A local quartic $\mathcal M_+\mathcal M_-$ alone cannot certify overlap, since a redefinition of $X_0$ or $A_0$ moves it into the source and metric. Canonicalize the full kinetic and mass matrices and transport the fixed external sources before testing a cross residue.

## 5. Which quantum numbers and which currents?

Choose $W=(\mathbf5,\mathbf3_c)\oplus\mathbf1_E$. Then
\[
 \Lambda^2 W=(15,\bar3)\oplus(10,6)\oplus(5,3).
\]
The symmetric 15 follows from the antisymmetric symplectic and colour contractions. Ordinary two-quark spin-zero antitriplets lack the former sign. The five flavour charges $2/3,2/3,-1/3,-1/3,-1/3$ require $q_E=-1$ by tracelessness. This is also the $USp(12)^2 Q$ anomaly equation. A neutral last endpoint changes the photon problem. The singlet line pairs with the three down types to give $(3,-4/3)$ opposite the three $(\bar3,+4/3)$ up pairs. The surviving nonabelian D9 group is much larger than colour. Assigning two weak doublets on the five labels leaves only two doublets of the required conjugate squark type and produces weak triplets in the up sector. No colour singlet lies in $\Lambda^2W$. See [DualSM §6](https://github.com/arivero/dualsm/blob/c3f800a/papers/COMPOSITE-SUPERCHARGE.md#L152-L171).

In an unbroken $SU(16)$-invariant block with metric $K_{\rm copies}\otimes I$, canonical normalization preserves the gauge action $I_{\rm copies}\otimes\rho(T)$. In the project convention $\operatorname{tr}_5(t_A t_B)=\delta_{AB}$, $\operatorname{tr}_3(s_as_b)=\delta_{ab}$, $T_A=t_A\otimes I_3/\sqrt3$, $C_a=I_5\otimes s_a/\sqrt5$, the reduced scalar–gaugino strengths on $(15,\bar3)$ are $(56/15,8/15)$ and on $(10,6)$ they are $(12/5,4/3)$. This follows from the two-index Casimirs with the stated embedding factors. For $e_1\wedge e_6,e_9\wedge e_2$ the actions of $E_{96},E_{12}$ into $e_1\wedge e_9$ are $+1,-1$. The helicity-preserving gauge residue after stripping $2g^2$ and the spin numerator has eigenvalues $2,0$ for those two inputs, or $2/3,0$ for the unit flavour generator, with a complete degenerate intermediate copy. The same test applies to a normalized composite at momenta small compared with confinement. It cannot determine a mixing angle between equivalent copies. Unequal poles must be resolved separately. This calculation uses the four-dimensional gauge vertex and gives no identification of these states with the other orbifold's KK or winding states.

## 6. The 24 and the genus test

**A guaranteed location at finite mass in the two-stack model.** $H^1(X,\mathcal O_X)=0$ removes a harmonic 99 adjoint chiral. The 99 vector has massive partners from nonconstant internal harmonics $Y_n$ in the unbroken $SU(16)$ block. In four-dimensional $\mathcal N=1$ the massive vector multiplet includes one real scalar $s_n$ and a Dirac spinor. Its adjoint contains $(24,1)$. At gauge-theory order let $\rho_i$ be a normalized 59 zero-mode density on $C_i$, and take $\int_XY_nY_m=\delta_{nm}$. Then
\[
 g_{ni}=g_{10}\int_{C_i}\rho_iY_n,\qquad
 {\cal L}_{D_n}=\tfrac12D_n^2+D_n\left(M_n s_n+\sum_i g_{ni}J_i\right),
 \qquad J_i=P_i^\dagger T_iP_i .
\]
The conjugate action is in $T_i$. Eliminating $D_n$ gives a contact and a real scalar exchange with reduced residue $M_n^2 g_{ni}g_{nj}$ in the spin-zero channel. The constant mode gives $g_{10}/\sqrt{\mathrm{Vol}(X)}$. The normalized delta-density on a curve differs from the volume average, so some nonconstant harmonic has nonzero coupling. This is a calculable way to look for an adjoint pole in a 59 particle–antiparticle channel at the KK scale. The full adjoint and the vector accompany it. No light chiral 24 has been obtained by this argument.

**One higher-genus stack.** On a smooth elliptic fibre $F$, $L|_F$ and the trivial spin structure are trivial, and $h^0(\Theta L)=h^0(\Theta L^{-1})=1$. Thus a rank-14 stack would have 32 fundamentals before counting 55 fields. The fibre moves in two complex directions. More generally on any smooth connected curve with both sections $s_\pm$, the product $s_+s_-$ is a nonzero canonical form. Its Serre dual in $H^1(\mathcal O_C)$ is a Wilson deformation of the 55 connection. In the adjoint $\Phi$ of the symplectic gauge group it gives the holomorphic interaction
\[
 \langle\omega,s_+s_-\rangle\ P_+^t J_{\rm Sp}\,\Phi\,P_- ,\qquad \omega\in H^1(C,\mathcal O_C).
\]
A symmetry preserving both individual line modes also preserves their product under the natural equivariant spin pairing. On a rational quotient a single descended line bundle cannot have both $H^0$ and $H^1$. For a fluxless smooth stack, continuous flat Cartan holonomies at $P_\pm=0$ are tree-level vacua, forbidding a common quadratic adjoint mass from that same action. At the full symplectic point the Wilson fields cannot be omitted from the beta function or superpotential. See [Witten, §§3–4.1](https://arxiv.org/pdf/hep-th/9511030#page=18). Extra fluxes, instantons or different Chan–Paton projections would require a calculation of the lift and of its effects on the 59 modes. The pure-fundamental $USp(28)$ confinement formula is not justified for this smooth genus route.

## 7. A single rigid stack with 32 fundamentals

The coordinator's second design replaces the genus mechanism with several degrees on a rigid rational curve. Take $B=dP_2$, $c=3H-E_1-E_2$, $c^2=7$, and
\[
 D_1=-E_1+E_2,\qquad D_2=H-2E_1-E_2,\qquad D_3=D_1+D_2=H-3E_1 .
\]
They are orthogonal to $c$, have squares $-2,-4,-8$ and $D_1D_2=-1$. The physical triplet lines have divisors $(D_2,-D_2,D_3,-D_2,-D_1)$, with charges $(2,2,-1,-1,-1)/3$. Add a neutral line $2D_1$ and the orthogonal images of all lines. The parity sum is $2D_1$ in this orientation. The charge-weighted flux vanishes. The large-volume FI calculation of §2 applies. The visible D9 algebra before axion masses is $\mathfrak u(9)\oplus\mathfrak u(3)\oplus\mathfrak u(3)\oplus\mathfrak u(1)$ in the positive orientation below. The map from the four centres to internal two-forms has rank two. The electric generator is traceless on the real 32 and orthogonal to the flux. Diagonal colour is an embedded subgroup. Independent block rotations and extra gauge bosons survive. The five-label $SU(5)$ is at best an accidental symmetry of the ungauged 59 kinetic terms.

The Weierstrass surface over $E_1$ is a rational elliptic surface. For generic nodal fibres take a section $\sigma'$ disjoint from the zero section on this surface. For example, two exceptional curves of a generic blown-up cubic pencil give disjoint sections. Its normal bundle in $X$ is $\mathcal O(-1)^2$, by the same normal sequence. Its class in $X$ is $\sigma E_1+F$ for the generic Weierstrass model with no further divisor classes. Its intersection with $\sigma$ is zero and its area is $b$ at $J=a\sigma+bc$. This is a section over $E_1$ only.

Here $c_2(X)=12\sigma c+82F$. The five triplet lines cost $33F$ and the neutral line costs $4F$. Fourteen D5 charge units on $\sigma'$ leave
\[
 \sigma(12c-14E_1)+31F=
 2\sigma(H-E_1-E_2)+\sigma[24(H-E_1)+10(H-E_2)]+31F .
\]
PhysRes5 gives the effective representative on the right, with a genus-207 curve from a smooth bidegree $(24,10)$ after contraction of $H-E_1-E_2$ and general fibres. It avoids $\sigma'$. Nevertheless the total residual degree for any of the positive D9 lines of degree $d_i$ is $-14d_i$. Flat spectator holonomy cannot eliminate this index. There are extra 59 sectors with opposite net chirality. The calculation below is the visible stack and the 99 modes that couple to it.

### The 59 space and the full set of 99 restrictions

Write $V_k=H^0(\mathbf P^1,\mathcal O(k))$, with $V_{-1}=0$. The positively oriented D9 blocks $A,B,C,N$ have Chan–Paton spaces $R_i$ and divisors $T_i$ as follows.

| Block | $\dim R_i$ | $T_i$ | $d_i=T_i E_1$ | Under diagonal colour and electric charge |
|---|---:|---|---:|---|
| $A$ | 9 | $D_2$ | 2 | $3_{2/3}\oplus\bar3_{-2/3}\oplus\bar3_{1/3}$ |
| $B$ | 3 | $D_3$ | 3 | $3_{-1/3}$ |
| $C$ | 3 | $D_1$ | 1 | $\bar3_{1/3}$ |
| $N$ | 1 | $2D_1$ | 2 | $1_0$ |

Thus $F_{59}=\bigoplus_iR_i\otimes V_{d_i-1}$ has dimension $18+9+3+2=32$. It has the charge content of $W_0\oplus W_0^*$ where $W_0=(5,3)\oplus1_0$ with the original five charges. The two neutral modes are independent. This count uses the degrees and the image choice. It does not derive the number of families. In the formal limit without 99 couplings, the $USp(28)$ theory has $N_c=14$, $N_f=16$, and
\[
 \mathcal M\in\Lambda^2F_{59},\qquad \dim\Lambda^2 F_{59}=496,\qquad
 W_{\rm dyn}=-\operatorname{Pf}\mathcal M/(2^{13}\Lambda^{29}).
\]
The representation is that of an accidental $SU(32)$ antisymmetric. It has the desired orthogonal branching under a chosen real form. This does not establish a conserved $SO(32)$ gauge algebra in four dimensions.

For nonzero $T$ in the span of $D_1,D_2$, Leray and Riemann–Roch give $h^1(X,p^*\mathcal O_B(T))=-1-T^2/2$, and the same number for $-T$. The trivial line has $h^1=0$. All active chiral 99 vertices with the two positive 59 weights lie in the $-(T_i+T_j)$ sectors. The opposite sum is inert on this stack, as are the differences. Because the zero modes are pullbacks, restriction to $\sigma'$ is ordinary restriction to $E_1$. It is onto for every active sum by
\[
 H^2(B,-T_i-T_j-E_1)=0,\qquad c(K_B+T_i+T_j+E_1)=-6.
\]
Serre duality on $E_1$ then pairs each 99 functional with multiplication $V_{d_i-1}\otimes V_{d_j-1}\to V_{d_i+d_j-2}$. Multiplication is onto by monomials. For the diagonal the same holds on the symmetric polynomial square with antisymmetric Chan–Paton indices. Thus the rank per available Chan–Paton component is exactly $d_i+d_j-1$.

| Pair | CP components of the sum | 99 sum multiplicity per orientation | Active rank per component | Total rank | Difference multiplicity per orientation |
|---|---:|---:|---:|---:|---:|
| $AA$ | 36 | 7 | 3 | 108 | 0 |
| $BB$ | 3 | 15 | 5 | 15 | 0 |
| $CC$ | 3 | 3 | 1 | 3 | 0 |
| $NN$ | 0 | absent | 0 | 0 | 0 |
| $AB$ | 27 | 10 | 4 | 108 | 0 |
| $AC$ | 27 | 3 | 2 | 54 | 1 |
| $AN$ | 9 | 7 | 3 | 27 | 3 |
| $BC$ | 9 | 7 | 3 | 27 | 1 |
| $BN$ | 3 | 13 | 4 | 12 | 1 |
| $CN$ | 3 | 8 | 2 | 6 | 0 |

The sum sectors have 846 components of each orientation. The differences add 132 in both orientations combined. At this order 360 chiral mesons pair with 360 99 fields. There remain 1464 unpaired 99 components before any other sector has a vev. Those 99 fields must be retained for an anomaly and threshold calculation.

### Exactly which mesons remain?

View an element of $\Lambda^2 F_{59}$ as a tensor of bihomogeneous polynomials in $u,v$ with Chan–Paton coefficients, odd under simultaneous interchange. The map uses the restriction to $u=v$. For diagonal Chan–Paton blocks the restricted tensor is automatically alternating in those indices. Its vanishing is equivalent to divisibility by $\epsilon(u,v)=u_0v_1-u_1v_0$, the equation of the diagonal in $\mathbf P^1\times\mathbf P^1$. Division lowers both degrees by one and reverses the exchange sign. This proves the coordinator's proposed kernel formula
\[
  \ker r=\epsilon\,\mathrm{Sym}^2F',\qquad
  F'=\bigoplus_iR_i\otimes V_{d_i-2}=A\oplus 2B\oplus N .
\]
Here $\epsilon$ includes its one-dimensional determinant weight. The kernel has dimension $16\cdot17/2=136=496-360$. In particular
\[
 F' = 3_{2/3}\oplus 2(3_{-1/3})\oplus \bar 3_{-2/3}
       \oplus\bar 3_{1/3}\oplus1_0 .
\]
There are seven colour singlets, of charges $(+1,0,-1)$ with multiplicities $(1,4,2)$. There is only one up triplet in $F'$, so its charge-$4/3$ square is a colour sextet. **No antitriplet of charge $4/3$ remains in this kernel.** Neither the mesonic 24 nor the desired symmetric 15 survives intact as light composites. At nonzero masses one must distinguish the lifted modes from the kernel. A massive 99–meson pair still has the component overlaps of §4.

## 8. Can an inert conjugate restore all 496?

For each active 99 vector of fields $x$ there are enough opposite 99 modes $a$ inert on the visible curve. Consider the *hypothetical* quadratic terms in canonical frames
\[
 W_{\rm test}= x^t(\mu m+H a),\qquad H\ {\rm invertible},
\]
on the active image. Here $m$ denotes normalized mesons. With no other mass terms the exact light embedding is
\[
 (m,a)=\binom{I}{-H^{-1}\mu} Z^{-1/2}\chi,\qquad
 Z=I+\mu^\dagger (H^{-1})^\dagger H^{-1}\mu .
\]
The mixed scalar residue is $-Z^{-1}(H^{-1}\mu)^\dagger$, and the same matrix multiplies the chirality-preserving fermion pole. For a single channel the meson fraction is $|H|^2/(|H|^2+|\mu|^2)$ and the elementary fraction is its complement. The Pfaffian has no quadratic term. Eliminating the heavy pair leaves every meson coordinate without a superpotential mass in this approximation. The operator multiplying $a$ must have no independent coupling to another meson with a vev or light spectrum that changes the projection.

**Why geometry has not supplied $H$.** For the split D9 bundle on either del Pezzo base, all endomorphism summands have slope zero with respect to the ample class $c$. Hence $H^2(B,\mathrm{End}\,V_B)=0$ and $H^0(B,K_B\otimes\mathrm{End}\,V_B)=0$. Every first-order 99 deformation on $X$ is pulled up from an unobstructed base deformation. The skew subbundle is a direct summand, with the same vanishings. Ordinary D9 bundle deformations on this branch cannot generate the required perturbative holomorphic mass. More generally, for a $c$-semistable pullback with the same splitting along $E_1$, Serre duality gives
\[
 H^2(B,\mathrm{End}\,V_B(-E_1))^*
   =\mathrm{Hom}(V_B,V_B\otimes(K_B+E_1))=0
\]
by the strictly lower target slope. The restriction onto the skew endomorphism deformations of the curve remains surjective. A mass from some other sector, a changed restriction type or a bundle outside this pullback regime is required.

**Single-instanton screen.** A bare neutral mass of a 99 weight and its exact conjugate has no net centre charge. With no additional charged insertions a Euclidean D1 must have zero net D9 charge for every unitary block. By [Cvetič–Weigand, Table II](https://arxiv.org/pdf/0711.0209v3#page=2) this requires $D_1\cdot p_*[\beta]=D_2\cdot p_*[\beta]=0$ in the split example. Thus the projected curve class is $k c$ for integral $k\ge0$. If $k>0$, a smooth rational curve of that class in the zero section is impossible by adjunction, since its arithmetic genus is $1+7k(k-1)/2$. For a curve outside the section, positivity of its intersection with $\sigma$ gives area at least $7kb$, versus $b$ for the visible stack. For $k=0$ the generic Weierstrass fibres are smooth elliptic or irreducible singular genus-one fibres. There is no smooth embedded rational fibre component. These facts strongly suppress the elementary smooth, isolated, neutral D1 mechanism in the same large-volume limit. A tiny $H$ would leave the light state almost entirely elementary. Singular maps, charged vevs and several-instanton effects require separate calculations.

## 9. A test of the actual massive exotic in the split vacuum

The flip removes a direction from the zero-mass kernel. It also produces a candidate physical pole. The following comparison keeps the two 59 fields, their 99 partner, the gauge generator and the two probes in one compactification. It holds in the weak D9 limit at leading order in the four-dimensional local action.

The up triplet belongs to $A$ and the down triplet to $B$. A generator converting the latter into the former does not commute with the flux. However, the **conjugate** orientation inside $A$ contains both an anti-up and an anti-down, with degree two. Write $A=U\oplus\bar U\oplus\bar D$ for three colour blocks. The actual unbroken generator and its normalization are
\[
 J_-=\frac1{\sqrt3}\sum_{a=1}^3 E_{\bar U_a,\bar D_a},\qquad
 \operatorname{tr}_9(J_-^\dagger J_-)=1 .
\]
It has charge $-1$. There are three active copies $\Lambda^2 A\otimes\mathrm{Sym}^2 V_1$ and the disk restriction is onto their dual. The universal $U(9)$ action commutes with the kinetic matrices in copy space. Thus in each normalized mass eigenmultiplet produced by the nonzero singular values, for a common normalized copy vector suppressed below,
\[
 J_-(\bar U_1\wedge\bar D_2)=
   \frac{\bar U_1\wedge\bar U_2}{\sqrt3},\qquad
 J_-(\bar U_2\wedge\bar D_1)=
   -\frac{\bar U_1\wedge\bar U_2}{\sqrt3}.
\]
Use analytic factorization, since real three-point kinematics for equal masses and a massless gaugino is at threshold. The gauge spinor residue stripped of $2g_A^2$ and the spin numerator has eigenvalues $(2/3,0)$. CPT conjugation gives the charge-$+4/3$ process. Strip the same factor on the unit colour-singlet inputs
\[
 |S_+\rangle=\frac1{\sqrt3}\sum_a U_a\wedge\bar D_a,\qquad
 |S_0\rangle=\frac1{\sqrt3}\sum_a U_a\wedge\bar U_a .
\]
Then $J_-|S_+\rangle=|S_0\rangle/\sqrt3$. **The ratio of the bright exotic residue to the charged-to-neutral singlet residue is two.** This relation uses the two colour-antisymmetric inputs coherently and the same pole projection and common copy on both sides. A mere sum of rates is not this test. The CPT-conjugate charged singlet belongs to the conjugate process. The comparison uses a fixed canonically normalized complex root generator, or equivalently its two real generators combined with their common normalization.

A further prediction is the unwanted degeneracy. At each such mass the $36$ components of $\Lambda^2 A$ are
\[
 \bar3_{4/3}\oplus 3_{-4/3}\oplus 3_{2/3}
 \oplus(1\oplus8)_0\oplus(1\oplus8)_{1}
 \oplus(3\oplus\bar6)_{-1/3}.
\]
The massive conjugate chiral belongs to the dual representation. An unbroken $U(9)$ forbids splitting off its octets and sextet. A subsequent breaking must recalculate both the poles and their residues. The colour-singlets here are not the complete flavour adjoint. The test is a four-dimensional gauge calculation in this branch, distinct from a string-frame equality for all winding vertices.

### Why the intermediate spectrum could be resolved

PhysRes5's scale argument gives a possible hierarchy. At fixed shape let $J=tJ_0$ and keep the string coupling small. In the leading ten-dimensional reduction the 99 harmonic one-form norm in dimensionless connection coordinates is of order $M_s^2t^2/g_s$. The change of the 59 internal Dirac operator is of order $M_s/\sqrt t$ per unit coordinate. For nonzero shape overlaps this gives $y_{\rm KK}\sim\sqrt{g_s}/t^{3/2}$ against $g_5^2\sim g_s/t$. For $USp(2N_c)$ with $N_f=N_c+2$ one has $b_0=2N_c+1=4 C_F$. The gauge term in $16\pi^2\,d\log y/d\log\mu$ for two 59 legs is $-4C_F g_5^2$, identical to the leading $16\pi^2\,d\log g_5/d\log\mu$. If other running is subleading, the ratio $y/g_5$ stays of order $1/t$ up to a fixed perturbative matching value of $g_5$. Assuming regular strong matching independent of this hierarchy gives $m_{\rm pair}/\Lambda=O(1/t)$. This can separate the composite scale from the 360 pole masses. Both scales shrink in string units. The argument does not fix a physical mass or show that an individual resonance remains narrow in the presence of all other interactions.

The next comparison should determine the canonically normalized $AA$ restriction matrix and the first extra operators from the same D9 and D5 action. Resolve the three massive copies, test the mixed fermion and top-component poles of §4, and compare the two gauge residues at each pole. A change to an isolated light 24 plus 15 requires a mechanism that modifies the restriction, gauge symmetry or mass matrix, with the extra 59 sectors and all associated thresholds included.
