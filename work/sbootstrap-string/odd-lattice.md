# An odd junction in the enhanced heterotic lattice

The [previous enhanced frame](junction-lattice.md) fixes the circle, the root norm and the notation. The \(E_8+D_9\) enhancement is the known one in [Fraiman, Graña and Núñez §3.3](https://arxiv.org/pdf/1805.11128#page=24) and [Font et al., §3.1.1 and Appendix C](https://arxiv.org/pdf/2007.10358#page=21). The altered shift, the global electric tests and the specific Weyl map below are calculations for this choice of background. The orbifold is the supersymmetric reflection of four real torus directions times the gauge character, with both spectator circles unreflected. No other gauge flux is assumed.

## 1. Level matching and enhanced algebra

Order the seven active labels \(S=(u_1,u_2,u_3,d_1,d_2,d_3,h)\), \(h=16\), and the nine inactive labels \(T=(t_1,\ldots,t_8,l)\). In the lattice \(U\oplus D_{16}^+\), write \(y=(w,n,p)\) with norm \(2wn+p^2\). Use
\[
 A=-{\bf1}_S/2,\quad R^2=1/8,\quad
 V=\tfrac14(1^6,-1\,;\,-1,1^7,-3),\quad v=(1,-1,0)/2.
\]
The entries of \(2V\) are half-integral with even sum four. Moreover \(V^2=3/2,\ v^2=1/2\), giving \(2(V^2-v^2)=2\). The unrotated spectator Wilson line is a commuting Narain modulus. The order-two phase acts on canonical lattice labels, with the right reflection on the same four supercoordinates. These are the cyclic shift-orbifold level matching tests, cf. [Vaudrevange, Eq. (2.113) and Appendix A](https://arxiv.org/abs/0812.3503).

Use the full integral change of basis
\[
\begin{split}
 \mu&=2(n-w)+\sum_Sp_i,\qquad z=(p_S-w/2,-w/2-\mu),\\
 c&=(-1,1^7)/2,\quad (t,l)=p_T,\quad W=-l-\mu,\quad
 N=-c\cdot t+l/2+3\mu/2,\qquad \lambda=t+Wc .
\end{split}
\]
The first eight entries \(z\) have even sum \(-2(w+n)\), giving an \(E_8\) vector. The residual \(t,l,\mu\) are simultaneously integral or half-integral with \(\sum t+l+\mu\) even. Thus \(W,N\) are integers and \(\lambda\in E_8\). The norm is \(z^2+t^2+l^2-\mu^2=z^2+\lambda^2+2WN\), proving surjectivity by unimodularity. The new background is
\[
 R_E^2=1/2,\quad A_E=(0,c),\quad
 V'=\left(-1/2,1/2\,;\,v_E=(1^6,-1,-5)/4,0^8\right).
\]
The two half-circle components give the character \((W-N)/2\) in the gauge phase. They are essential to the norm and to the parity of the second factor. The old right momentum is \(\mu=N-c\cdot\lambda-3W/2\). On a twisted state \(\mu\) is displaced by \(5/4\) relative to an integer or half-integer, excluding zero right momentum from that sector at this point. For an untwisted pure first-factor vector, \(w=-2z_8,\ p_S=z_{1:7}-z_8,\ n=w-\sum_Sp_i/2\).

In the first \(E_8\), reverse the signs of coordinates 7 and 8. The shift becomes \((1^7,5)/4=\theta/2+e_8\), \(\theta=(1^8)/2\). Even integral roots are the 56 differences. Even half roots have two or six minus signs, giving another 56. This is \(D_8\) at level one, with 120 even generators including its Cartan and 128 odd generators in a chiral spinor. Its connected image in \(E_8\) is \({\rm Spin}(16)/\mathbb Z_2\) with the kernel selected by that spinor. In the inactive \(D_9\), reversing \(t_1\) gives the common quarter modulo integers, hence \(\mathfrak u(9)\) with odd \(\Lambda^2\mathbf9+\text{c.c.}\). This last reversal is a convention for describing the inactive roots. The global lattice remains the one above.

Return to the original exceptional signs. The active \(P_{ij}=e_i+e_j\) with \(i,j\le6\) and \(E_{i,h}=e_i-e_7\) are odd. \(P_{i,h}=e_i+e_7\) is even. For cyclic \(a,b,c\) put
\[
 \alpha_c=e_{d_a}+e_{d_b},\quad
 \beta_c=e_{u_c}+e_7-\theta,\quad
 \Gamma_c=\alpha_c+\beta_c .
\]
Their parities are odd, even and odd. The junction has \(w=1,n=-1\) and gauge weight \(u_c+d_a+d_b+h\) in the original basis. All three are pure first-factor roots in the transported basis. The three \(\Gamma_c\) are mutually orthogonal. Since \(\alpha_c\cdot\beta_c=-1\), \(E_{-\Gamma_c}\) maps \(\alpha_c\) to \(-\beta_c\) with unit reduced magnitude. The scalar in the odd \(T\) direction permits a gauge Yukawa with fields in the opposite parities. The Wilson background itself preserves statistics.

## 2. Simultaneous zero-winding presentation at the same shift

Write \(\delta=(-1^3,1^3,1,-1)/2\), \(\chi=e_7+e_8\), and let \(D\) reverse the four signs \(u_1,u_2,u_3,h\). These are ordinary \(E_8\) Weyl operations. With \(s_\gamma x=x-(x\cdot\gamma)\gamma\), use
\[
 \mathcal W=D\,s_\delta s_\theta s_\chi .
\]
The first reflection \(s_\chi\) fixes all nine junction weights. The last sign choice restores the original orbifold character. In detail
\[
 \mathcal Wv_E=(1^3,(-3)^3,-1,-1)/4,\qquad
 \mathcal Wv_E-v_E=(0^3,(-1)^3,0,1)\in E_8 .
\]
Back in the orthogonal variables the shift difference is \((-2,3;(-1)^3,(-2)^3,-1;0^9)\), an integral lattice vector. The right plane, the spectator moduli and the inactive action are unchanged. This check is stronger than matching parity only on the chosen roots. A lattice vertex lift follows by the lower-triangle Gram cocycle construction in [the vertex note](lattice-vertices.md). The difference of the two lower-triangle forms under an integral isometry is antisymmetric with zero diagonal, so the off-diagonal quadratic sign supplies its coboundary. The root phases may be chosen consistently with the alternating colour tensor.

| State | \(\mathcal W z\) | Original \(w,n\) after transport |
|---|---|---|
| \(\alpha_c\) | \(e_h-e_{d_c}\) | \(0,0\) |
| \(\beta_c\) | \(-e_{u_c}-e_h\) | \(0,1\) |
| \(\Gamma_c\) | \(-e_{u_c}-e_{d_c}\) | \(0,1\) |

These are conventional \(SO(32)\) adjoint weights with the same order-four vector lift, suitable for a 99 Chan–Paton presentation. In the vector basis the gauge twist has phases \(+i\) on \(u,d\) and \(-i\) on \(h\) and their inverses on the conjugate labels. The spectator Wilson phase is \(-1\) on all seven, so all three strings have zero covariant spectator momentum. Colour conjugates on the up triple only. The alternating singlet becomes the invariant contraction between the two conjugate colour actions. A hidden string coupling, D5 sector or tadpole solution is not determined by the lattice map. This is a presentation of the indicated perturbative root vertices. Other states need winding, for example the original \(P_{u,h}\) have transformed \(w=2\), since \(\mathcal W^{-1}e_8=-(1^3,0^3,1,0)/2\).

For explicit matrices, let \(M_{ab}\) be matrix units on the \(16+\overline{16}\) weight basis with bilinear pairing \(\langle i,\bar j\rangle=\delta_{ij}\). Choose
\[
 X_\alpha=M_{h,d}-M_{\bar d,\bar h},\quad
 X_\beta=M_{\bar u,h}-M_{\bar h,u},\quad
 X_\Gamma=M_{\bar d,u}-M_{\bar u,d}.
\]
Then \([X_\alpha,X_\beta]=X_\Gamma\). Currents for opposite roots are the Hermitian adjoints. Each has unit norm in \(\tfrac12{\rm tr}_{32}(X^\dagger X)\). The three distinct colour pairs commute in the junction algebra.

## 3. Global electric test

Take the inactive \(t_1\) in the signed basis just defined. In that basis give the three inactive triplets the integer \(3Q\) charges \(q_T=(2^3,(-1)^6)\). Put \(H_c=(1,1,-2)\) on each colour triple and zero on \(h\). Undo the sign convention on both \(H_c\) and \(q_T\) when evaluating lattice pairings. For the standard active assignment the first-factor vector is
\[
 q_E=(2^3,(-1)^3,0,-3),\quad K'=(q_E;q_T,\mu=0),\qquad (K')^2=42 .
\]
Then \(q(\alpha_c)=-2,\ q(\beta_c)=2,\ q(\Gamma_c)=0\), and \(\mathcal Wq_E=(1^3,(-1)^3,-3,-3)\). In particular all junction charges must be transported with the roots.

On the untwisted lattice \(C=(K'+H_c)/3\) is integral. On the active entries \(H_c\cdot v_E=0\) and \(q_E\cdot v_E=9/2\). The signed inactive shift is \(1^9/4-e_l\), hence
\[
 C\cdot V'=\frac32-\frac{q_l+H_l}{3}=\frac12\bmod1 .
\]
Thus the standard purely left extension fails the quotient on twisted states whichever inactive slot is \(l\). Retaining unflipped inactive triplets instead would break the proposed colour, since active differences on the flipped inactive slot are replaced by sum roots.

There are two distinct repairs.

* **Keep all old zero-right-momentum charges.** The primitive negative vector \(r=(4,-4,2{\bf1}_S)\) in original variables has \(r^2=-4,\ r\cdot y=2\mu,\ r\cdot V=5/2\). All extensions preserving the full left lattice and the quotient are \(K'+3(2j+1)r\), absent further spectator currents. Indeed the correction to the centre must be an integral multiple of \(r\), and the half phase requires an odd multiple. These mix a right current. The shortest positive left-plus-right length squared is \(42+36=78\). In particular \(x=0\) is retained on the zero-winding massless \(P_{i,h},E_{i,h}\).
* **Keep the active quark pairs, differences, winding junction and the entire inactive action with a purely left current.** The vector \(\chi=e_7+e_8\) is orthogonal to all those active momenta and has \(\chi\cdot v_E=-3/2\). The active span has codimension one, so the corrections to the centre are exactly integer multiples of \(\chi\). The twisted test requires an odd multiple. With \(K_j=K'+3j\chi\) the squared length is \(42+18j(j-1)\). The unique shortest allowed choice is \(j=1\),
\[
 q_{E,1}=(2^3,(-1)^3,3,0),\qquad
 K_1=(0,-3;\,2^3,(-1)^3,3;\,q_T^{\rm original}) .
\]
The last display uses original orthogonal coordinates. The extra charge relative to the coloured gauge labels is \(3(p_h-w)\), so a winding \(\beta_c\) retains its charge. At \(w=0\) the \(h\) label now has \(x=+1\). This choice is distinct from the previous repair. In the 99 presentation its active vector becomes \(\mathcal W q_{E,1}=((-1/2)^3,(1/2)^3,-3/2,-9/2)\).

Each repair has a primitive \(q=1\) probe, for example an up–down pair. The central combination pairs integrally on the full gauge lattice and its shifted coset. This defines a faithful colour–electric \(U(3)\) subgroup. Additional surviving Abelian currents still require separate physical treatment.

## 4. A real, exactly marginal reflected line

Choose phases with \([E_{\Gamma_c},E_{-\Gamma_c}]=\Gamma_c\cdot H\) and set
\[
 T=\sum_c (E_{\Gamma_c}+E_{-\Gamma_c}) .
\]
The invariant signs of the colour tensor are understood. The three compact rank-one subalgebras commute. In one reflected plane take \(\Phi_1=vT\) and set the other scalar expectation values to zero. The two real gauge components are parallel, so \([\Phi_1,\Phi_1^\dagger]=0\), with zero other commutators. A lone raising current would fail this test.

The zero-picture perturbation is a left current \(J_T\) times the right supersymmetric descendant of the reflected coordinate. Each factor is odd and the product is even. Both current subalgebras are Abelian, with no simple self-pole. This is the Abelian case of the [Chaudhuri–Schwartz criterion](https://www.sciencedirect.com/science/article/abs/pii/0370269389903936). An explicit finite construction avoids inferring exact marginality solely from leading order. Rotate \(T\) by the three compact \(SU(2)\) transformations in the **covering theory** to the Cartan \(G=\sum_c\Gamma_c\). Conjugate the orbifold at the same time. It reverses \(G\) and the reflected right coordinate. The real Narain boost in this two-plane commutes with the conjugated action. It preserves the lattice pairing, level matching and the finite group action, giving an exact family of orbifold conformal theories. Equivalently a line \(U_s=\exp(2\pi i sT)\) obeys \(gU_sg^{-1}=U_s^{-1}\). For related constructions see [Förste, Nilles and Wingerter](https://arxiv.org/abs/hep-th/0504117). The argument is exact in worldsheet \(\alpha'\) and does not address stabilization by string loops.

## 5. Residual gauge symmetry and mass classes

After the 99 map and the covering Cartan rotation one has \(G=((-1)^6,0,0)\). The conjugated orbifold acts on Cartans by \(u_i\leftrightarrow-d_i\) for each pair, fixing coordinates 7,8. The roots orthogonal to \(G\) are the 30 differences among the first six, four roots on 7,8 and 40 half roots with three plus signs among the first six. The fixed Cartan has dimension five. Of the 74 perpendicular roots, 26 are fixed as weights, namely six differences \(u_i-d_i\) with both signs, four on 7,8 and 16 half roots opposite in each pair and on 7,8. These fixed root currents commute with each rotating \(SU(2)\), so the original shift tests their parity. The six differences and the two signs of \(e_7-e_8\) survive. The other fixed roots are odd. Each of the remaining 24 exchanged pairs contributes a short root of squared length one. Thus the active unbroken algebra at a generic nonzero angle is
\[
 C_{4,1}\oplus\mathfrak u(1)_{e_7+e_8}
\]
with eight long roots, 24 short roots and five Cartans. The long roots have length squared two, giving level one. The inactive \(\mathfrak u(9)\) and torus vectors are separate.

| \(|G\cdot p|\) | Integral roots | Half roots | Total |
|---:|---:|---:|---:|
| 0 | 34 | 40 | 74 |
| 1 | 48 | 60 | 108 |
| 2 | 30 | 24 | 54 |
| 3 | 0 | 4 | 4 |

Nonzero weights pair across opposite grades. For the first small-holonomy branch these give 54, 27 and 2 massive \(\mathcal N=2\) vectors in mass ratios \(1:2:3\). For a diagonal geometric line of physical radius \(R_{\rm geom}\) the inherited zero-momentum masses are \(|s\,G\cdot p|/R_{\rm geom}\) in units \(\hbar=c_{\rm light}=1\). Other KK and winding levels require their own momenta. The zero-grade space including Cartans has dimension 82 and splits into 37 even and 45 odd directions. Thus 83 former gauge vectors absorb 83 hypermultiplet directions through Higgsing.
