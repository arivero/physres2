# A neutral junction at an exceptional enhancement

The [earlier projection](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/scalar-projection/scalar-projection.tex#L104-L159) supplies gauge shift and right parities. The radius and holonomy here are new. The root spectrum is untwisted. The global congruence also tests shifted weights.

## 1. Direct exceptional frame

Order the active seven labels as \(S=(u_1,u_2,u_3,d_1,d_2,d_3,h)\), \(h=16\). The other nine are \(T\). Use \(Y=(w,n,p)\in U\oplus D_{16}^+\), norm \(2wn+p^2\),
\[
 A=-{\bf1}_S/2,\quad R^2=1/8,\quad V=(1^{15},-3)/4,\qquad
 p_R=\frac{n-A\cdot p-w(R^2+A^2/2)}{\sqrt2R}
 =2(n-w)+\sum_Sp_i=\mu .
\]
Set \(z=(p_S-w/2,-w/2-\mu)\), \((t,l)=p_T\), \(t\in\mathbb R^8\). The entries of \(z\) are all integral or all half-integral and their sum is \(-2(w+n)\), giving \(z\in E_8=D_8^+\). The ten residual entries \(t,l,\mu\) are all integral or all half-integral with \(\sum t+l+\mu\) even. The norm is \(z^2+t^2+l^2-\mu^2\). Thus the zero-right-momentum lattice is \(E_8\oplus D_9\). The active roots number 84 at \(w=0\), 64 at each of \(w=\pm1\), 14 at each of \(w=\pm2\).

Take \(c=(-1,1^7)/2\) and define
\[
 W=-l-\mu,\quad N=-c\cdot t+l/2+3\mu/2,\quad \lambda=t+Wc .
\]
Residual parity gives integral \(W,N\) and \(\lambda\in E_8\). The map to \((W,N;z,\lambda)\) preserves the norm, hence is onto by unimodularity. Its inverse on a pure first-factor vector is \(w=-2z_8,\ p_S=z_{1:7}-z_8,\ n=w-\sum_S p/2,\ p_T=0\).
\[
 N-c\cdot\lambda-\tfrac32W=\mu,\qquad R_E^2=\tfrac12,\qquad
 A_E=(0^8,c),\qquad V'=(-1,1/2;\ (1^6,-3,-3)/4,\ (3,-1^7)/4).
\]
The first \(E_8\) is free of circle holonomy. Keep the half-momentum character of \(V'\) on odd \(W\). The half-diagonal Gram cocycle lift in section 2 of the companion note applies to this integral map.

Let \(\theta=(1^8)/2\) in the first factor. Its gauge shift equals \(\theta/2\) modulo the \(E_8\) lattice. Even roots are \(\pm\theta\) and 126 perpendicular roots, the 56 differences and 70 four-plus half roots. The connected centralizer in this \(E_8\) is \((E_7\times SU(2)_\theta)/\mathbb Z_2\), with the diagonal central element acting trivially on the odd \((56,2)\). The \(D_9\) sector retains \(\mathfrak u(9)\) and odd \(\Lambda^2\mathbf9+\text{c.c.}\). Torus vectors are separate. The lattice above specifies global identifications.

## 2. Colour on the three down labels alone

Let \(K=(d_1,d_2,d_3,h)\), \(P=(u_1,u_2,u_3,8)\) inside \(SU(8)\). The three \(u\) labels are now flavour. The charge \(q=3Q=(0^3,-1^3,3,0)\) belongs to the first \(E_8\) and lifts to \((0,0;0^3,-1^3,3;0^9)\). It has squared length 12 and \(q\cdot V=-3\). On the colour triple choose \(H_c=(1,1,-2)\). Then
\[
 (q+H_c)/3=e_h-e_{d_3},\qquad [(q+H_c)/3]\cdot V=-1 .
\]
Thus the product of the colour centre and a \(2\pi/3\) rotation of the integer \(q\)-circle acts trivially on every untwisted and shifted lattice charge, including winding states. The even root \(e_d-e_u\) has \(q=-1\) and transforms as a fundamental. It sees every other group element in this proposed subgroup faithfully. The image is \(U(3)\), and a colour singlet always has integer \(Q\). This allows fractionally charged coloured matter.

One can leave \(T\) entirely neutral under this subgroup. Alternatively take three further colour triples with \(q_T=(2^3,-1^6)\). This adds a length-squared 18 vector orthogonal to the shift. The extra \((q_T+H_{c,T})/3\) is integral of zero sum, preserving the quotient. In the exceptional frame its contribution is \((1,1;0^8,(2^3,-1^5)+c)\) for \(l\) down. The extra charge assignments are optional. The nine labels permit family multiplicities without deriving their chirality.

The even root
\[
 \delta=e_{d_1}+e_{d_2}+e_{d_3}+e_7-\theta
 =(-1^3,+1^3,+1,-1)/2
\]
is a singlet of \(SU(4)_K\times SU(4)_P\). For cyclic \(a,b,c\),
\[
 \alpha_c=e_{d_a}+e_{d_b},\quad
 \beta_c=e_{d_c}+e_7-\theta,\qquad \alpha_c+\beta_c=\delta .
\]
In original coordinates these are \((0,-1,d_a+d_b)\), \((1,0,d_c+h)\), and their sum. The gauge letters in original momenta denote unit vectors. A literal \(e_{d_c}+e_7\) in exceptional coordinates would be the other \(SU(2)_\theta\) member. The root product is \(-1\). The generator \(E_{-\delta}\) maps \(\alpha_c\) to **\(-\beta_c\)** of the same charge \(Q=-2/3\). On all three pairs its matrix elements have magnitude one. Unlike a sum of three orthogonal currents, a single unit current supplies unit reduced squared strength for each colour. The second \(SU(2)_\theta\) row is \((\alpha_c-\theta,-\beta_c-\theta)\). The odd generators also have four real NS scalar and four Ramond spin states per real direction. A Wilson line rotates scalar into scalar and fermion into fermion. A gaugino or the unbroken supercharge supplies the statistics-changing vertex.

The centralizer of \(q\) in \(E_7\) has 12 difference roots on \(P\), six on the colour labels and the two half roots \(\pm\delta\). It has algebra \(\mathfrak{su}(4)_P+\mathfrak{su}(3)_d+\mathfrak{su}(2)_\delta+\mathfrak u(1)_q\). A generic Wilson line along \(E_\delta+E_{-\delta}\) reduces the indicated \(\mathfrak{su}(2)_\delta\) to its Cartan. The \(\mathfrak{su}(2)_\theta\) and inert \(\mathfrak u(9)\) are additional. A chosen electric generator by itself does not give charged currents a mass. There is a faithful visible \(U(3)\) subgroup, with no mechanism here singling out just that gauge group. In nine dimensions the unorbifolded 16-supercharge theory has no Weyl chirality. The four-dimensional orbifold has \(\mathcal N=2\) and vectorlike charged multiplets.

## 3. A splitting test on the second circle

Let \(H=E_\delta+E_{-\delta}\). On each pair it is a Pauli matrix up to phases. It is conjugate to the Cartan \(\delta\) by an unbroken transformation commuting with colour and \(q\). In the exceptional Cartan frame take the second Wilson row \((s\delta+t\theta,0^8)\), orthogonal to the first. At zero winding on this circle of radius \(\sqrt{\alpha'}R_2\),
\[
 M_{m,\pm,\tau}=\frac{|m\mp s-\tau t|}{\sqrt{\alpha'}R_2},\qquad \tau=\pm1.
\]
Each original basis state has squared overlaps \(1/2,1/2\). For \(st\ne0\) and \(|s|+|t|<1/2\) the two lowest absolute shifts differ. The projected resolvent has off-diagonal entry equal up to phase to half the difference of the two propagators. At \(t=0,m=0\) the two masses coincide and the difference vanishes. The overlaps refer to sources transported along with the background. A gauge rotation alone produces no observable splitting.

## 4. Alternative assignment with colour on both active triples

For \(K_0=(0,0,q_0)\), \(q_0=(2^6,-1^9,0)\), the odd gauge sum and \(q_0\cdot V=3/4\) require \(4K_0\) on the full shifted lattice in this direction. The primitive orthogonal \(r=(4,-4,2{\bf1}_S)\) has \(r^2=-4,\ r\cdot Y=2\mu\). The left projection \(K'=K_0+3r/2\) is integral, of norm 42, with \(K'\cdot V=3\). It has \(q_E=(2^3,-1^3,0,-3)\), \(q_T=(2^3,-1^6)\). With the same colour on all five triples, \((K'+H_c)/3\) is integral and pairs with \(V\) to one. Preserving all left charges allows \(K'+k r\) with \(k\) integral, even on the shifted lattice and divisible by six for the colour quotient. Only \(k=0\) is purely left.

Put \(\tilde\beta_c=e_{u_c}+e_7-\theta,\ \gamma_c=\alpha_c+\tilde\beta_c\). The mutually orthogonal \(\gamma_c\) give the unit current \(J=\sum E_{\gamma_c}/\sqrt3\), strength \(1/3\) per colour. Section 3 applies with \(G=\sum\gamma_c=(-1^3,1^3,3,-3)/2\) replacing \(\delta\). In \(E_7\) the centralizer of \(q_E\) is \(\mathfrak{su}(6)+2\mathfrak u(1)\), that of \(G\) has 12 difference and 20 half roots giving \(\mathfrak{su}(6)+\mathfrak{su}(2)+\mathfrak u(1)\), and their common centralizer is \(2\mathfrak{su}(3)+3\mathfrak u(1)\).

The even diagonal-colour singlet reflections \(\mathcal W=s_\delta s_\theta\) give
\[
 \mathcal W\alpha_c=-e_{d_c}-e_7,\quad
 \mathcal W\tilde\beta_c=e_{u_c}+e_7,\quad
 \mathcal W\gamma_c=e_{u_c}-e_{d_c}.
\]
All images have zero original winding, with momentum \(1,-1,0\). Their masses stay zero under radius change at fixed first holonomy. The charge becomes \(\mathcal W q_E=((1/2)^6,3/2,-9/2)\). The alternative \(q_E-3f=(-1^6,3,3)\), \(f=(1^3,0^3,-1,-2)\), is fixed and preserves the full quotient since \(f\cdot V'_E=3\). It keeps the junction charges but makes the up–down current neutral and the pure up pair \(Q=-2/3\). For a hypothetical Weyl change preserving standard \(q_E\) and the parity, sending all six external roots to zero winding forces \(v=\mathcal W^{-1}e_8=(a^3,0^3,b,b-a)\) by orthogonality. Then \(b=3a+1\), and \(\theta\cdot v=a+b=\pm1/2\) by the isolated \(A_1\) factor. Neither \(a=-1/8,-3/8\) permits \(2v\in E_8\).

## 5. Colour–flavour ambiguity and two up labels

The alternating junction locks the two active triples by \(U\otimes\Lambda^2D\simeq{\rm End}(\mathbf3)\). The remaining labels are independent. One can map \(g\) to \(g\) on the two up triples and \(\bar g\otimes\bar g\) on all nine down labels. Under this diagonal the antisymmetric part is the active \(\mathbf3\) by the determinant tensor and the symmetric part the remaining \(\bar{\mathbf6}\). The independent down factors mix those parts and are broken by the first Wilson line. Their diagonal commutes with it. Triality one is required by \(q=-1\), excluding \(3\otimes3\) of triality two and \(3\otimes\bar3\) of triality zero. In the new six \(H_c=(-2,-2,-2,1,1,4)\), differing from two triples by three times an integral vector of zero sum and zero shift pairing. The total embedding index rises from five to eight. A massless \(Q=1\) current within \(T\) from down to up changes from \(2(1+8)\) to \(3\otimes6=10+8\). The embeddings therefore differ by an observable colour singlet count.

For a two-circle alternative take \(S_i=(u_i\ {\rm triple},d\ {\rm triple},h)\) with shared down triple, \(A_i=-{\bf1}_{S_i}/2\), metric \(I/8\), antisymmetric tensor zero. Then \(M=I/8+AA^t/2\) has diagonal 1 and off-diagonal \(1/2\). The equation \(n=Ap+Mw\) holds on \(\alpha=(0,(-1,-1),d_a+d_b)\), \(\beta_i=(e_i,0,u_{i,c}+h)\), and \(\gamma_i=\alpha+\beta_i\). Products \(\beta_1\cdot\beta_2=\gamma_1\cdot\gamma_2=1\), \(\alpha\cdot\beta_i=-1\) give an \(A_2\) action on \(\{\alpha,-\beta_1,-\beta_2\}\) per colour. If the sets shared only \(h\) the off-diagonal \(M_{ij}\) would be half-integral, forcing \(|G_{12}|\ge1/8\) and violating positivity. With \(r_i=(4e_i,-4M^te_i,2{\bf1}_{S_i})\) the purely left \(K_0+3(r_1+r_2)/2\) has odd gauge sum 45. The mixed \(K_0+3r_1/2\) passes the original lattice, shifted and colour quotient tests. Both circles are used, so the splitting test requires a fresh deformation.
