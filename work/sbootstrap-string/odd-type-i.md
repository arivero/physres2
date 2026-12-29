# An odd Higgs and the three fermion couplings in the D9 sector

## A level-one realization in a freely acting orientifold

Use Type IIB on \(T^4\times S^1_R\times S^1_L\), with ordinary \(\Omega\) and
\[
 R_f:(z_1,z_2,x,y)\mapsto(-z_1,-z_2,x+\pi R,y).
\]
Here \(R,L\) are the covering radii, \(z_1,z_2\) are complex coordinates on the reflected torus, and the two real circles are unreflected. Take zero discrete two-form and the supersymmetric spin lift with twists \((1/2,-1/2,0)\). This is the momentum-shift orientifold of [Antoniadis, D’Appollonio, Dudas and Sagnotti, §4, (4.1)–(4.11)](https://arxiv.org/pdf/hep-th/9812118#page=14). [Antoniadis, Bachas and Dudas, §6, (6.1)](https://arxiv.org/pdf/hep-th/9906039#page=28) also give its geometric action and spectrum. The D9 model and its tadpole solution are established results. The charge embedding, selected triangle and Higgs calculation below are deductions.

The half shift removes fixed loci of \(R_f\). In the untwisted Klein term with \(\Omega R_f\), annulus with \(R_f\), and Möbius term with \(\Omega R_f\), the spectator momentum sum contains \((-1)^m\). After transformation there is no zero transverse winding in these terms. For example \(\sum_m(-1)^m e^{-\pi t m^2/R^2}=(R/\sqrt t)\sum_n e^{-\pi R^2(n+1/2)^2/t}\). In the twisted Klein trace \(\Omega\) reverses a nonzero half-winding. The explicit transverse amplitudes (4.3), (4.4) and (4.8) give \(\alpha=32,\ \beta=0,\ \gamma=n_+-n_-\) in (4.9)–(4.10), where \(n_++n_-=32\). There is no D5 sector. A nonzero difference \(n_+-n_-\) is allowed.

Let \(\gamma_{\Omega,9}=1\) and \(\gamma_{R_f,9}=P=\mathrm{diag}(1_{12},-1_{20})\) in a real basis. The corresponding complex vector planes have six positive and ten negative signs. Their rotation lift squares to \(+1\) since the number of negative planes is even. For the covering-circle massless oscillators the Chan–Paton matrix \(M\) obeys \(M=-M^t\) in the real basis and
\[
 PMP^{-1}=(-1)^m r_{\rm osc} M .
\]
Vectors and the spectator polarizations have \(r_{\rm osc}=1\), reflected NS polarizations have \(-1\), and Ramond spinors have \(\exp[i\pi(s_1-s_2)]\) on their internal weights \(s_i=\pm1/2\). Thus at zero momentum the even sector gives the adjoint \(\mathcal N=2\) vector multiplets of \(\mathfrak{so}(12)+\mathfrak{so}(20)\). The odd sector gives a full hypermultiplet in \((12,20)\). At odd \(m\) the assignments reverse. There is no 59 sector imposing the signs of the fixed-point orientifold.

The independent perturbative \(\mathrm{Spin}(32)/\mathbb Z_2\) heterotic level-matching test for a purely geometric half shift gives \(2(V^2-v^2)=4\) for ten negative planes, \(V=(1^{10},0^6)/2,\ v=(1/2,-1/2,0)\), and \(2V\in D_{16}^+\). Four negative planes would instead give 1 and fail this heterotic null-shift test. This test is separate from the open unoriented tadpoles. We have not matched the two descriptions at finite coupling.

## Charges and the Higgs

Choose active positive complex planes \(d_1,d_2,d_3\) and active negative planes \(u_1,u_2,u_3,h\). There are three further positive and six further negative planes. The two triples carry a common fundamental colour action. Choose
\[
 q=3Q=((1/2)^6,(3/2)^{10})
\]
in the order of the two coloured triples followed by \(h\) and the nine spectators. This makes the six coloured labels carry \(Q=1/6\) and all ten singlet labels \(Q=1/2\). The single labels are internal Chan–Paton data. The physical adjoint charges are their sums and differences. The sums of entries in \(q\) and in \((q+H_c)/3\) are 18 and 6, with \(H_c=(1,1,-2)\) on both triples. Both are half-integral vectors in \(D_{16}^+\). Their pairings with the ten-plane shift are 6 and 2, respectively. Thus the usual colour quotient holds even on the shifted heterotic lattice. The diagonal colour index is two, \(\operatorname{tr}_{3}t^2=1/2\), and the root-length-two kinetic indices are \(I_3=1,\ I_Q=q^2/9=8/3\). A common tree coupling gives \(e^2/g_3^2=3/8\). Other commuting gauge fields remain.

Use the complex matrix conventions of [the disk calculation](type-i.md), so \(H_{ab}=\mathrm{diag}(E_{ab},-E_{ba})\), \(P_{ab}\) has upper right block \(E_{ab}-E_{ba}\) only, and \(\bar P_{ab}=P_{ab}^\dagger\). The invariant form is \(\kappa(X,Y)=\tfrac12\operatorname{tr}_{32}(XY)\). Each complex root has unit Hermitian norm. These matrices already include the image under orientation reversal. Because the signs \(p_a\) of the real two-planes are real, **both** \(H_{ab}\) and \(P_{ab}\) have sign \(p_a p_b\).

Take one real reflected scalar \(X_1\) along
\[
 T=\sum_i(H_{u_i d_i}+H_{d_i u_i}),\qquad \langle X_1\rangle=v_T T .
\]
It is Hermitian, electrically neutral, a colour singlet and odd under \(P\), as a reflected scalar requires. In complex scalar convention \(\Phi_1=(X_1+iY_1)/\sqrt2\). A single constant connection is flat and its holonomy satisfies \(P\exp(i\ell mT)P^{-1}=\exp(-i\ell mT)\), with \(m=g_9|v_T|\) in canonical gauge units and \(\ell\) the reflected covering circumference. The two terms in \(T\) obey the real condition and make the commutator with its adjoint zero. No supersymmetry breaking is assumed. The calculation uses the branch close enough to the origin that the displayed zero-momentum states have not crossed the first excited lattice modes.

## The three couplings

For cyclic colours \((a,b,c)\) use the normalized matrices
\[
\begin{gathered}
 A_a=H_{d_a h},\quad C_a=H_{u_a h},\quad
 L_a=P_{d_a h},\quad F_a=P_{u_a h},\\
 B_a=\bar P_{d_b d_c},\quad B'_a=\bar P_{u_b u_c},\quad
 S_a=(B_a+B'_a)/\sqrt2,\qquad
 R_a=(P_{u_b d_c}-P_{u_c d_b})/\sqrt2 .
\end{gathered}
\]
They give
\[
 [T,A_a]=C_a,\quad[T,C_a]=A_a,\quad
 [T,L_a]=F_a,\quad[T,F_a]=L_a,\qquad
 [T,S_a]=-2R_a^\dagger,\quad[T,R_a^\dagger]=-2S_a.
\]
Use fermions \({\cal U}_a=\psi_3(F_a)\), \({\cal D}_a=\psi_2(A_a)\), and \({\cal S}_a=\lambda(S_a)\). Their electric charges are \(2/3,-1/3,-1/3\). They have internal half-signs \(+++, +--, --+\), respectively. The three boundary commutators are
\[
 [S_a,A_b]=-\bar P_{d_c h}/\sqrt2,\quad
 [S_a,F_b]=-H_{h u_c}/\sqrt2,\quad
 [F_a,A_b]=-P_{u_a d_b}.
\]
The first two select NS polarizations \(+H_2,-H_3\), respectively. The last selects \(-H_1\) and its projection onto \(R_c\) has magnitude \(1/\sqrt2\). These follow by adding the internal spin weights and taking the opposite NS weight. Each cyclic coefficient has magnitude \(1/\sqrt2\) multiplying the canonically normalized complex-scalar vertex \(\sqrt2 g_9\). The first two resulting scalar channels have mass \(m\), and the third has mass \(2m\) in its antisymmetric part. The scalar tangent in \(X_1\) is eaten by a vector. The physical \(Y_1\) projection contributes a further magnitude \(1/\sqrt2\) relative to the complex scalar. The orthogonal symmetric \(ud\) combination commutes with \(T\) and is an additional sextet channel. Treating the full \(ud\) source as a pure \(2m\) scalar would overcount it.

These are couplings in the gauge multiplet and hypermultiplet of a supersymmetric open-string vacuum. A particle appearing as a pole of two fermion sources need not be a dynamically bound state. The spacetime supercharge acts on the oscillators with fixed gauge label. The change of label in the massive equations is due to the displayed commutators with the background.

## Multiplicities and the extra circle

On the vector 32 the eigenvalues \(+1,-1,0\) of \(T\) have multiplicities \(6,6,20\). On its exterior square there are 15 states of each sign of eigenvalue two, 120 of each sign of eigenvalue one and \(36+190=226\) zero eigenvalues. The parity involution exchanges the two signs at each nonzero eigenvalue. The even zero modes have algebra \(\mathfrak{so}(6)_{\rm diag}+\mathfrak{so}(6)+\mathfrak{so}(14)\), dimension 121. There are also 105 odd zero directions. These are counts of gauge-algebra labels at the first holonomy, before the second circle and before removing the Goldstone directions. In particular there are ten choices of a singlet endpoint with charge \(1/2\), seven with \(P=-1\).

Pick three negative planes \(h_i\) and on the unused spectator circle assign independent Wilson phases \(b_i\) in turns. Both \(d_a,u_a\) carry the same phase \(a_0\) so the second connection commutes with \(T\) and \(P\). Set \(\mu=mL\). On the lowest branches with no wrap of the momenta,
\[
 (M_{U_i}L)^2=\mu^2+(a_0+b_i)^2,\quad
 (M_{D_i}L)^2=\mu^2+(a_0-b_i)^2,\quad
 (M_S L)^2=4(\mu^2+a_0^2).
\]
Here \(U_i,D_i\) denote one chosen quark species for each row, and \(S\) has **no** \(h\) index. The squares follow from the two commuting covariant derivatives. For nonzero \(b_i\mu\) the internal vectors \((\mu,a_0+b_i),(\mu,a_0-b_i)\) are not parallel. Thus \(M_S<M_{U_i}+M_{D_i}\), and likewise all triangle inequalities are strict. These tree poles need no binding potential. This statement concerns the named thresholds. It does not bound other cuts or establish stability in the interacting four-dimensional theory.

When the Wilson phase is nonzero, a physical polarization must be transverse to both internal momentum contributions taken together. In particular the spectator direction orthogonal to the Wilson line remains a physical scalar. A complex polarization along the unreflected plane has overlap of magnitude \(1/\sqrt2\) with that real component. The component in the Wilson direction has a Goldstone subtraction which depends on the ratio of the two momentum terms. The chiral fermion mass matrices square to the displayed masses on each row because the two internal gamma matrices anticommute.

## Charged leptons, neutral labels and the simultaneous light window

The three singlet planes supply the three charged root pairs \(P_{h_i h_j},\bar P_{h_i h_j}\) for \(i<j\), with masses \(|b_i+b_j|/L\). They also give neutral \(H_{h_i h_j}\) with masses \(|b_i-b_j|/L\) and three neutral Cartan directions. They form the six charged and nine neutral real generator directions of \(\mathfrak{so}(6)\). All are even in this choice. Their particles therefore include vectors and fermions in addition to the spectator scalar polarizations. The root count alone supplies neither an isolated lepton spectrum nor the twelve neutral real labels of the five-flavour adjoint.

The CP vertex must use the correct fermion species. In particular \([P_{u_a h_i},H_{h_j d_b}]=0\), and the chiral mass partner \(\psi_3(H_{h_j u_b})\) has the same internal spin weight as \(\psi_3(P_{u_a h_i})\). Neither gives the proposed scalar vertex with these choices. In contrast
\[
 [H_{h_j u_b},P_{u_a h_i}]=\delta_{ab}P_{h_j h_i}
\]
and \(\lambda(H_{h_j u_b})\), \(\psi_3(P_{u_a h_i})\) give the NS weight \(-H_3\) at the conjugate scalar. The magnitude of this vertex on the transverse real component is \(g_9\) before the singlet colour sum. It vanishes for equal rows. Neutral currents follow from pairing a root with opposite orientation, for example \([P_{u_a h_i},\bar P_{u_a h_j}]=H_{h_i h_j}\) at \(i\ne j\). The field assignments and the two separate charged and neutral probes matter.

For \(b_1=b_2=a_0\), use the correlated rotation shared by PhysRes2,
\[
 D_\chi=\cos\chi\,\psi_2(A_{h_1})+\sin\chi\,\psi_1(A_{h_2}),\qquad
 D_\chi^c=\cos\chi\,\psi_3(C_{h_1}^\dagger)-\sin\chi\,\lambda(C_{h_2}^\dagger).
\]
An index \(h_j\) on a matrix indicates the substitution of that singlet line. The colour index is suppressed. Phases have been absorbed into the Weyl basis. Both down-row Wilson differences vanish, so the two formulas are an equal-mass Dirac pair. With \(U_1=\psi_3(P_{u h_1})\), the original \(U_1D_\chi\) contraction through \(R\) has amplitude proportional to \(\cos\chi\) and the \(U_1 D_\chi^c\) charged singlet through \(P_{h_1h_2}\) to \(\sin\chi\). In the left-left channel the normalized \(\epsilon/\sqrt2\) and \(\delta/\sqrt3\) colour sums give squared couplings \(g_9^2\cos^2\chi\) and \(3g_9^2\sin^2\chi\) to their specified physical imaginary or transverse scalar components, before the external spinor factors. The rotation is chosen in a degenerate space. Its orthogonal combinations have the same masses.

### Counting S as the third down species

Set \(x=a_0>0,\ b=b_3>0,\ b_1=b_2=x\). To keep \(S,U_1,U_2,D_1,D_2\) and the three charged singlet pairs, while removing \(U_3,D_3\) from a window \(E\), the necessary and sufficient inequalities for this list are
\[
 \max\{4(\mu^2+x^2),(x+b)^2\}<(EL)^2<\mu^2+(b-x)^2 .
\]
Equivalently \((b-x)^2>3\mu^2+4x^2\) and \(4xb<\mu^2\). The interval is nonempty. For instance take
\[
  \mu=10x,\qquad b=20x,\qquad (EL)^2=450x^2,\qquad 0<x<1/200 .
\]
In squared mass units \((x/L)^2\) the levels are
\[
\begin{array}{c|rrrrrrrr}
 &D_{1,2}&U_{1,2}&S&D_3&U_3&P_{12}&P_{13},P_{23}&H_{13},H_{23}\\\hline
 M^2 &100&104&404&461&541&4&441&361
\end{array}
\]
and \(H_{12}\) is massless. The other seven singlet phases can be taken between \(1/4\) and \(1/3\), keeping their coloured rows above the cut. For fixed generic radii choose \(x\) sufficiently small relative to the remaining tower gaps. This is a finite window on selected fields. Other states such as the orthogonal \(B-B'\) combination, the colour sextet, unbroken neutral currents and the extended-supersymmetry partners remain. In particular removing \(U_3\) and \(D_3\) this way is different from a model of three doublets in which only the top becomes heavy.

**Overlap limitation.** Every retained coloured label in that list has zero \(h_3\) Cartan charge. The Higgs and second Wilson line preserve that generator. All products of these retained fields have zero \(h_3\) charge, while \(P_{13}\) and \(P_{23}\) have one unit. Thus only \(P_{12}\) can have a charged-lepton residue with these retained endpoints, although all three poles exist below the threshold. In particular \(U_i+S^\dagger\) is not an allowed root. Coupling all three needs additional charged sources, mixing beyond the conserved Cartan, or a different window. This selection rule is independent of the tunable angle.

## Relation to the winding assignment and the fixed-point orientifold

For the proposed enhanced lattice use \(t=(\lambda_S-w{\bf1}/2,-2n-\sum_S\lambda+3w/2)\) and right coordinate \(2n+\sum_S\lambda-2w\), on the seven active labels ordered \((u^3,d^3,h)\). Write \(\theta=(1^8)/2,\ \delta=(-1^3,1^3,1,-1)/2\) and \(s_v\) for root reflection. With the altered shift \((1^6,-1,-5)/4\) in these eight coordinates, \(W_0=s_\delta s_\theta\) sends the original \(dd,\ u_i+h-\theta,\ \gamma_i\) to \(-d_i-h,\ u_i+h,\ u_i-d_i\). It sends the original \(A_i,C_i,B_i,B'_i,\delta_{ij}\) to \(d_i-h,\ u_i-h,\ -d_j-d_k,\ -u_j-u_k,\ u_i+d_j\), respectively. These are exactly the seven-plane, zero-winding labels used above. The effective shift becomes \(((1/2)^3,0^3,-1/2,-1)\), giving the even and odd assignments of the free model on this subalgebra. This is a matching of the active interactions. The complete shift, spectators and geometry differ between the vacua.

A more restrictive simultaneous GP frame for just the first three roots exists. With \(F\) flipping the three \(u\) coordinates and \(h\), set \(W=F W_0s_{e_h+e_8}\). It maps the triple to \(h-d_i,-u_i-h,-u_i-d_i\), of windings zero and momenta \(0,1,1\). Direct transformation gives \(W(V)-V=(-2,3;-1^3,-2^3,-1;0^9)\) in \(U\oplus D_{16}^+\), so the whole shift is preserved. The colour action on \(u\) is conjugated and the new active \(3Q\) entries are \((1^3,-1^3,-3,-3)\). In this basis both external matter labels use the singlet endpoint. The remaining \(A,C\) have winding \(-1\), and \(B,B'\) have winding \(+1\).

At level one the whole \(W_0\) triangle cannot be put into the ordinary half-five-brane GP 99 projection. The listed \(d_i\pm h,u_i\pm h\) and their negatives generate \(\mathfrak{so}(14)\). Its required involution is represented by \(P_{14}=\mathrm{diag}(1_6,-1_8)\). In GP the 99 complex structure \(J\) squares to \(-1\). A real action on 32 decomposes into \(m=1\) or \(2\) vector copies and trivial summands since the next irreducible representations exceed 32 dimensions. By Schur's lemma \(J\) on the vector summands must be \(P_{14}\otimes R_m\), with \(R_m^2=-1\), so \(m=2\). Conversely \(R_2\) a quarter-turn realizes the projected subalgebra in GP with \(X\mapsto X\otimes1_2\) and two additional quarter-turns on the four singlets. This doubles the trace index and divides the unit-generator coupling by \(\sqrt2\). The freely acting model gives the level-one construction directly. Neither change of frame turns a colour-preserving one-body Chan–Paton action into an operation changing the number of colour-trivial endpoints in an exterior product.
