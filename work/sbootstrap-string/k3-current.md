# One visible abelian current on a smooth heterotic K3

The model is a perturbative large-volume \(E_8\times E_8\) compactification on a smooth K3, with no five-branes. The checks concern the supersymmetric bundle, perturbative spectrum and six-dimensional anomaly coefficients. A product two-torus without Wilson lines is a further reduction. The last section gives an F-theory geometry to test. No path in moduli space from a specified orbifold is assumed.

## A current in two coordinate systems

In the orthonormal \(E_8\) coordinates ordered \((d^3,h,p,p_2,p_3,p_4)\), put
\[
 q'=(-1,-1,-1,3,0,3,-3,0),\qquad
 r=(-1,-1,-1,1,1,1,-1,1)/2.
\]
The root \(r\) has an even number of minus signs, \(r^2=2\), and \(q'\cdot r=6\). Its Weyl reflection gives
\[
 s_r(q')=q'-6r=(2,2,2,0,-3,0,0,-3).
\]
Colour roots involving differences of the first three entries are fixed. On coordinates \(1,2,3,5,8\) this is \(q=3Q={\rm diag}(2,2,2,-3,-3)\) of the regular \(SU(5)_a\), of norm 30. The orthogonal roots consist of twelve \(D_3\) roots on the other three coordinates and eight half-integral roots with equal signs on the five selected entries. These give the commuting \(A_4\) of \(SU(5)_b\). The cocharacter is primitive since an adjacent colour-to-doublet charge difference is five and other roots pair to one. The reflection identifies the generator and colour roots. Transporting a full background would also require its shifts, bundle, projections, winding and momentum data.

## Primitive projective realization

In the abstract K3 lattice \(E_8(-1)^2\oplus U^3\) take cyclic indices modulo five and
\[
 \ell_i=(e_i-e_{i+1},\,e'_i-e'_{i+2}),\quad
 m=u_1-2v_1,\quad m'=u_2-5v_2,\quad t=u_3+d v_3,\quad d>0.
\]
Each \(U\) has null basis with \(u_i v_i=1\). These \(E_8(-1)\)'s are cohomology summands, independent of the two gauge algebras. The two five-cycles partition the edges of the complete graph, so
\(\sum\ell_i=0,\ \ell_i\ell_j=1-5\delta_{ij}\), \(m^2=-4,\ (m')^2=-10,\ t^2=2d\). The graph of the two cycles is primitive since the first four differences project to a primitive \(A_4\) in the first \(E_8\). Indeed any lattice point in its span has three zero final coordinates and is an integral vector of sum zero. The three remaining vectors are individually primitive in disjoint summands.

For integral \(a_i\), the negative of the square of \(\sum a_i\ell_i\) is \(\sum_{i<j}(a_i-a_j)^2\), at least four unless the class vanishes. Thus the rank-six negative lattice orthogonal to \(t\) has no roots of square \(-2\). Choose a generic K3 period perpendicular to the indicated primitive lattice of signature \((1,6)\), giving exactly this Néron–Severi lattice. By the K3 period theorem and the chamber description of the ample cone one can choose the marking so \(t\) is ample. A negative definite Picard group alone would not have an integral ample class. Scale the Kähler class along \(t\).

## Flux, charge and massless algebra

Use \(SU(5)_a\times SU(5)_b\) modulo the common central identification inside the first \(E_8\). Take a traceless five-line sum with Chern classes \(\ell_i\) in the second factor and \(M\oplus M^{-1}\), \(c_1(M)=m\), on the last two entries of the first factor. In the hidden \(E_8\) take \(M'\oplus (M')^{-1}\), \(c_1(M')=m'\), on a root \(SU(2)\) with commutant \(E_7\). These bundles lift to simply connected groups. Indeed the matrix flux is a sum of integral simple difference cocharacters, for instance \(\sum_{i=1}^4\ell_i(e_i-e_5)\) in \(SU(5)_b\). No fractional abelian flux is needed. The regular simply laced embeddings have index one. All lines are holomorphic, slope zero and stable. The direct sums are polystable, solving the Hermitian Yang–Mills equations using the primitive harmonic representatives.

Using the basic \(E_8\) trace, normalized on an embedded root \(SU(2)\) by its doublet trace, the instanton numbers are
\[
 k_{\rm vis}=-\tfrac12\sum_i\ell_i^2-m^2=10+4=14,\qquad
 k_{\rm hid}=-(m')^2=10.
\]
Their sum 24 saturates the integrated K3 Bianchi identity. This is the cohomological and leading supersymmetry test, without an all-orders metric solution. [Honecker §§2,4](https://arxiv.org/pdf/hep-th/0602101#page=4) gives the K3 reduction and index conventions.

Before axion masses the unbroken algebra is \(su(3)+u(1)^6\) in the first factor and \(e_7+u(1)\) in the second. The mass map \(T\mapsto (T,\bar F)\) has image the full six-dimensional negative span. Six vectors absorb six hypermultiplets, leaving \(su(3)+u(1)_q+e_7\), as in the [K3 Stückelberg reduction, §4.4](https://arxiv.org/pdf/1112.5106#page=22). The surviving visible connected subgroup is \((SU(3)\times U(1)_q)/\mathbb Z_3\). The map to \(SU(5)_a\) is \((g,e^{i\theta})\mapsto{\rm diag}(e^{2i\theta}g,e^{-3i\theta}\mathbf1_2)\). The kernel generator has \(\theta=2\pi/3,\ g=e^{2\pi i/3}\mathbf1_3\). This checks the correlation between colour triality and charge. The rank calculation by itself does not classify disconnected gauge remnants.

## Multiplets, including the neutral sectors

With a suitable fundamental convention for \(SU(5)_b\),
\[
 248=(24,1)+(1,24)+(10,5)+(\overline{10},\bar5)
       +(5,\overline{10})+(\bar5,10).
\]
Here \(5_a=3_2+2_{-3}\) and \(10_a=(\bar3,1)_4+(3,2)_{-1}+(1,1)_{-6}\). A nontrivial constituent line \(A\) has neither \(H^0(A)\) nor \(H^0(A^{-1})\), since a nonempty effective divisor would have positive intersection with the ample class. Serre duality and K3 Riemann–Roch give \(h^1(A)=-2-c_1(A)^2/2\). Count a conjugate pair once as a full hypermultiplet. Charges in the table are \(q=3Q\).

| Source | Multiplet | Line class up to simultaneous conjugation | Multiplicity |
|---|---|---|---|
| \((24,1)\) | \(3_5\) | \(\pm m\) | 0 |
| \((10,5)\) | \(\bar3_4,1_{-6}\) | \(\ell_i\) | 0 |
| \((10,5)\) | \(3_{-1}\) | \(\ell_i\pm m\) | \(5\cdot2\cdot2=20\) |
| \((5,\overline{10})\) | \(3_2\) | \(-\ell_i-\ell_j,\ i<j\) | \(10\cdot1=10\) |
| \((5,\overline{10})\) | \(1_{-3}\) | \(-\ell_i-\ell_j\pm m\) | \(10\cdot2\cdot3=60\) |
| \((1,24)\) | \(1_0\) | \(\ell_i-\ell_j,\ i<j\) | \(10\cdot3=30\) |
| \((24,1)\) | \(1_0\) | \(2m\) | 6 |
| Hidden \((56,2)\) | \(56_0\) | \(m'\) and conjugate | 3 full or 6 half |
| Hidden \((1,3)\) | \(1_0\) | \(2m'\) | 18 |

The 54 singlets from root directions can carry charges under the massive abelian generators. They are neutral under the surviving continuous group. Fourteen geometric and two-form hypers remain from \(20-6\). The six-dimensional dilaton belongs to the single tensor multiplet. Thus
\[
 H=3(10+20)+60+3\cdot56+54+14=386,\quad
 V=8+1+133=142,\quad H-V+29=273 .
\]
There are no colour sextets in this regular \(E_8\) branching. Vanishing of the \(4/3,5/3,2\) channels follows from the actual line cohomology. It is a massless-spectrum statement. The construction retains six-dimensional \((1,0)\) supersymmetry. A generic product \(T^2\) with trivial gauge Wilson lines gives four-dimensional \(\mathcal N=2\), with vectorlike hypermultiplets and four additional metric and two-form vectors including the graviphoton. The zero modes here carry no torus momentum or winding. No weak \(SU(2)\), three chiral families or quark–diquark supercharge has been derived.

## Anomaly prediction and cross-check

Use the [Park–Taylor anomaly equations (2.22)–(2.26)](https://arxiv.org/pdf/1110.5916#page=10) with fundamental colour trace and \(a=K\). The irreducible \(F_q\,{\rm tr}F_3^3\) coefficient vanishes precisely when
\[
 2n_u-n_d=0
\]
if the only coloured hypermultiplets are \(3_2,3_{-1}\) and their conjugates as full hypers. Conjugation changes both factors in the mixed cubic coefficient.

In this perturbative model \(b_{qq}=30b_3\). The ten-dimensional basic quadratic trace restricts to \({\rm tr}_5\) on the index-one \(SU(5)_a\). On the unbroken fields it is \({\rm tr}_3 F_3^2+30F_q^2\), since \({\rm tr}_5 q^2=30\) and the cross term vanishes. The two-form Bianchi coupling uses this trace. Its one-loop partner has the same relative factor since \(E_8\) has no primitive quartic invariant, the degree-four gauge term is proportional to the square of the quadratic trace, and \((q,\bar F)=(su(3),\bar F)=0\) on the background. Mixed internal traces with the second factor and curvature also multiply the same external quadratic trace. This argument assumes both generators embedded purely in this simple factor, with no admixture of other gauge or tensor currents.

With this coefficient relation the multiplicities are forced even without the explicit line calculation, provided the only other charged matter is \(n_e\) singlets of charge magnitude three and there is no further coloured matter. In fundamental trace units \(C_{3}=1/2,\ C_{\rm adj}=9\) for the reducible quartic colour invariant. Thus
\[
 30b_3^2=4n_u+n_d=6n_u,\qquad
 b_3^2=\frac{(n_u+n_d)/2-9}{3}=\frac{n_u}2-3 .
\]
Consequently \(n_u=10,\ n_d=20,\ b_3^2=2\). The pure abelian equation
\[
 3\cdot30^2 b_3^2=3(16n_u+n_d)+81n_e=54n_u+81n_e
\]
then gives \(n_e=60\).

As a direct check, \(\sum\dim(R)q^2=720,\ \sum\dim(R)q^4=5400\). In the integral hyperbolic plane choose \(s^2=-2,\ f^2=0,\ sf=1\) and put
\[
 D=s+2f,\quad a=-2D,\quad b_3=D,\quad b_7=s,\quad b_{qq}=30D .
\]
Then \(a^2=8,\ a b_3=-4,\ b_3^2=2,\ a b_7=0,\ b_7^2=-2,\ b_3b_7=0\). The hidden coefficients follow from \(\lambda_{E_7}=12,\ A_{56}=1,\ A_{133}=3,\ C_{56}=1/24,\ C_{133}=1/6\). The abelian products are \(a b_{qq}=-120,\ b_{qq}^2=1800,\ b_3 b_{qq}=60,\ b_7 b_{qq}=0\). A positive tensor direction proportional to \(s+bf,\ b>2\) has positive product with all three gauge coefficients.

## Relation to the projected current and the open spectrum question

In [the free-shift comparison](reduction.md#surviving-matter), use \(\theta=(1^8)/2\), \(P_{ij}=e_i+e_j-\theta\), \(v_D\) the colour average of \(P_{dp}\), and \(v_L=P_{hp}\). Then
\[
 X=3v_D+v_L=(-1,-1,-1,-1,2,-2,-2,-2),
 \qquad X^2=20,\quad X\cdot q'=0 .
\]
This gives \(X\)-charges \((2,5,5,0)\) on \(dd,dp,hp,p_2p_3\). The root \(\alpha=e_5-e_8\) of the \(SU(2)\subset SU(5)_a\) is fixed by \(s_r\). Consequently
\[
  (s_r X,\bar F)=4m+\text{a combination of the }\ell_i ,
\]
which is nonzero because \(m\) is orthogonal to their span. More generally the active Cartan subspace orthogonal to \(q\) and to colour is precisely the real span of the five visible flux generators. All those vectors become massive in this compactification. At leading order in the common gauge kinetic trace, \(e^2/g_3^2=(1/2)/(30/9)=3/20\). For colour-singlet abelian exchange between the down and positive lepton charges the residue after dividing by \(g_3^2\) is
\[
  \frac{3}{20}\begin{pmatrix}1/9&-1/3\\-1/3&1\end{pmatrix}.
\]
It has rank one, unlike the free-shift determinant \(5/3\). This comparison uses the common norm and colour generators. The K3 replaces the shifted orbifold vacuum. It does not keep its one-family multiplicity, nor does the reflection reconstruct its projected-out transition.

For [PhysRes2 issue 20](https://github.com/arivero/physres2/issues/20), the concrete gain is a smooth exceptional bundle with one communicating visible abelian vector and a protected charged multiplicity relation. The complete [96 + 18 comparison](https://github.com/arivero/physres2/issues/20#issuecomment-8125809224) includes charged exotic channels missing here. Nothing in this cohomology supplies a physical mapping between the same hadronic states, or a mechanism to give the unwanted superpartners large masses in that spectrum. This is a separate comparison vacuum.

## Extended F-theory check

The lattice above is the intersection lattice of \(\mathbb F_2\), with negative section \(s\) and fibre \(f\). Choose \(z\in |D|\) disjoint from \(s\). The canonical class is \(K=-2D\). In fractional charge units the proposed height is \(b_{QQ}=(10/3)D=2(-K)-(2/3)D\). The subtraction is the diagonal inverse Cartan entry for a marked section on a nonidentity \(I_3\) component. No \(E_7\) subtraction is wanted.

A test model is the Tate equation
\[
 y^2+Axy+z C y=x^3+z B x^2+z^2 P x,\qquad
 A,B,C,P\in H^0(\mathcal O(nD)),\quad n=2,3,5,6
\]
with marked point \((0,0)\). Put
\[
 u=(A^2+4zB)/12,\quad v=zC/2,\qquad
 F=z^2P+zAC/2-3u^2,\quad G=v^2-u^3-uF .
\]
Then the short Weierstrass equation has coefficients \(F,G\) and marked point \((u,v)\). Generically \(z=0\) carries split \(I_3\) since the leading quadratic invariant is \(A^2\). The leading discriminant is proportional to
\[
 z^3 A^3 C (C^2-ABC+A^2P).
\]
The loci \(z=C=0\) and \(z=C^2-ABC+A^2P=0\) have lengths 10 and 20. At \(A=z=0\) with \(C\ne0\) the orders give type IV. The locus \(C=P=0\) away from \(z\) has length 60.

For the other gauge divisor, tune \(F=O(s^3)\), \(G=O(s^5)\) with the marked point away from the singular point. On \(s\), \(z\) is a unit. Choose \(u_0\ne0\). Prescribe the first five jets of \(F\) with its first three zero. Solve \(v^2=u^3+uF\bmod s^5\) recursively starting from \(v_0^2=u_0^3\). This fixes the jets of \(C\) and then \(P\) to order four. A section of \(nD\) expands as \(\sum_{i=0}^n s^i z^{n-i}c_{2i}\), where \(c_{2i}\) has degree \(2i\) on the ruling base. Thus all the specified jets exist globally. The order-five jet of \(G\) is free. The first nonzero \(F_3,G_5\) have degrees 6 and 10 on \(s\) and can have disjoint zeros. This yields generic type III* and six enhancements at \(F_3=0\) compatible with six neutral half-\(56\)'s. The section has \(v_0\ne0\), so meets the smooth identity component there. This tuning does not force any \((4,6)\) point on \(s\).

There is an independent parameter count. The coefficient spaces have \(9+16+36+49=110\) dimensions. Vanishing of the first three \(F\) jets and first five \(G\) jets imposes \(9+25=34\) conditions. Add three for \(|D|\). Subtract four for \(A\to A+z\delta\), \(\delta\in H^0(D)\), compensating \(B,P\) to preserve \(u,F\). Subtract seven for the automorphisms of \(\mathbb F_2\) and one for the Weierstrass rescaling. This gives 67, matching 68 singlet hypers minus the universal one. A global crepant resolution, Mordell–Weil rank and integral generator, charged fibre intersections and an actual heterotic duality map remain to be verified. The locus counts and parameter count are tests of a candidate.
