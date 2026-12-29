# The 99 disk in the half-five-brane orientifold

The observable is a pole of four on-shell 99 states at the orbifold point. Keep the brane distribution, internal polarizations and massless gauge coupling fixed. Vary the Chan–Paton state and the Mandelstam invariants. The calculation is at disk order, before Higgs expectation values and supersymmetry breaking. It gives the massless spinor residue and an exact selection rule for the massive open-string poles of this amplitude.

## Background and assumptions

Take the Bianchi–Sagnotti–Gimon–Polchinski Type I orientifold of \(T^4/\mathbb Z_2\), with no D9 Wilson lines, half a physical D5 at each of the 16 fixed points and a spectator \(T^2\) with trivial Wilson lines. The D5s fill the noncompact directions and the spectator torus. Choose generic radii and zero internal external momenta. The six-dimensional theory with eight supercharges gives four-dimensional \(\mathcal N=2\). Use

- [Gimon and Polchinski, §§2–4, (3.11)–(3.15), (4.4)–(4.8)](https://arxiv.org/pdf/hep-th/9601038#page=14) for the orientifold, gauge and matter projections and the [D5 counting](https://arxiv.org/pdf/hep-th/9601038#page=21).
- [Berkooz et al., §§3.1–3.2, (3.5)–(3.10)](https://arxiv.org/pdf/hep-th/9605184#page=20) for the change of variables, D1 string and [surviving central charge](https://arxiv.org/pdf/hep-th/9605184#page=23).
- [Aldazabal et al., §6, pp. 36–37, PDF p. 38](https://arxiv.org/pdf/hep-th/9706158#page=38) for the dual perturbative heterotic shift \(V=(1^{15},-3)/4\). Coincident D5s give a different model.
- [Schlotterer, §§8.1.1–8.1.2, (8.1.7)–(8.1.12)](https://edoc.ub.uni-muenchen.de/13381/1/Schlotterer_Oliver.pdf#page=235) for the massless open-string disk normalization and beta integrals. The projected states, reduced amplitudes and comparisons below are deductions.

## 1. Projecting the massless fields

In the complex basis \(W\oplus W^*, W=\mathbb C^{16}\), choose
\[
\gamma_{\Omega,9}=\begin{pmatrix}0&I\\I&0\end{pmatrix},
\qquad \gamma_{R,9}=\mathrm{diag}(iI,-iI).
\]
The phase of \(\gamma_R\) drops out of conjugation. This is the complex basis of the GP action with the order-four lift of the geometric reflection. The D9 reversal matrix is symmetric, the D5 reversal matrix antisymmetric as required by the 59 sector. In 99 the unreflected ten-dimensional vector multiplet obeys \(L=-\gamma_\Omega L^t\gamma_\Omega^{-1}\), also for its gaugino by the preserved supersymmetry. Impose \(\gamma_R L\gamma_R^{-1}=rL\) with oscillator sign \(r=\pm1\). Direct block multiplication gives
\[
H(T)=\begin{pmatrix}T&0\\0&-T^t\end{pmatrix}\quad (r=+1),\qquad
P(B)=\begin{pmatrix}0&B\\0&0\end{pmatrix},\quad
P(C)^\dagger \quad (r=-1),\qquad B^t=-B,\ C^t=-C .
\]
These are complexified generators. The real form pairs conjugate polarizations. NS polarizations in spacetime and on \(T^2\) have \(r=+1\), those on the reflected \(T^4\) have \(r=-1\). For complex plane charges \(h_i=\pm1/2\) of a Ramond spin field take \(r=\exp[i\pi(h_1-h_2)]\). Relative to GP this reverses the second complex plane convention. Equal signs are even. For each of the four even and four odd internal spin weights the ten-dimensional GSO condition fixes the four-dimensional chirality. Thus per real gauge direction the even sector has two vector helicities, two real scalars and four fermion states, and the odd sector has four real scalars and four fermion states with no vector. There are 256 even and 240 odd real directions. Equivalently there are a \(\mathfrak u(16)\) vector multiplet and **two full hypermultiplets in** \(R_{120}=\Lambda^2 W\).

For comparison with the finite geometry, the restriction to fifteen indices is exactly the action of \(\mathrm{Ad}(I)\) on \(\mathfrak{so}(30)\) for \(I=(i,-i)\). It gives 225 even and 210 odd directions. The unreflected torus supplies scalars on the meson generators alongside vectors. The odd representation restricts to \((15,\bar3)+(10,6)+(5,3)\), including the extra line. See [ConnesKK, Thm 11.3](https://github.com/arivero/conneskk/blob/13a635e/paper/real_structure_note.tex#L118-L128). This comparison concerns parity and fields. The five-dimensional interval Yang–Mills action alone has no such spectator scalars or supersymmetry.

### Which hypermultiplet enters the pole

Choose a preserved four-dimensional \(\mathcal N=1\) subalgebra and the following all-incoming spin representatives. A sign denotes a weight of magnitude \(1/2\). The first two entries are spacetime weights. For the gaugino use \((--;--+)\), for the incoming conjugate-channel hyperino \((++;-+-)\), and for the NS scalar \(+H_1\), with \(H_i\) the bosonized internal fermions. Their five charges sum to zero. The first and second Ramond states have opposite reflection signs and the same ten-dimensional GSO chirality. Replacing the hyperino by the state of internal weight \((+--)/2\) spoils charge conservation. The conjugate polarization at the other vertex selects the conjugate state. With the even NS scalar \(-H_3\) the corresponding second Ramond representative is \((++;+++)\).

Explicitly write the two odd \(\mathcal N=1\) chiral matrices of NS weights \(-H_1,-H_2\) as \((B_i,C_i)\) in \(R_{120}\oplus R_{120}^*\). The even chiral matrix of weight \(+H_3\) is \(\Phi\). The projected cubic commutator has the two contractions \(C_2\rho(\Phi)B_1-C_1\rho(\Phi)B_2\), up to a common phase. Thus the hypermultiplets can be labeled \((B_1,C_2)\) and \((B_2,-C_1)\). The chosen incoming \(+H_1\) scalar with upper block \(P(B)\) is a \(C_1^\dagger\) excitation. The other member of the Yukawa vertex is in \(C_1\), with lower block \(P(C)^\dagger\). The intermediate outgoing fermion has the charge of \(C_1^\dagger\). Changing the hypermultiplet basis rotates this description. There is one selected normalized linear combination and no factor two from the multiplicity.

## 2. Normalization and three-point disk

Use the invariant form \(\kappa(L,M)=\tfrac12\operatorname{tr}_{32}(LM)\) and Hermitian norm \(\|L\|^2=\kappa(L^\dagger,L)\). Then
\[
\|H(T)\|^2=\operatorname{tr}_{16}T^\dagger T,\qquad
\|P(B)\|^2=\tfrac12\operatorname{tr}_{16} B^\dagger B
=\sum_{i<j}|B_{ij}|^2 .
\]
The normalized images of the states \(e_i\wedge e_j\) are the blocks \(E_{ij}-E_{ji}\). The factor \(1/2\) divides out the doubled trace for both gauge and matter states. One could use the full trace instead and rescale every state and the gauge coupling together. The projection preserves an invariant oscillator times its projected Chan–Paton matrix, so a second sum over an independent image state would double count. Define \(g_9\) by the canonically normalized four-dimensional 99 nonabelian covariant derivative \(D=\partial-i g_9 A^a T_a\), \(\operatorname{tr}_{16} T_aT_b=\delta_{ab}\). If \(g_{9,10}\) is the flat Type I coupling in the same trace convention then \(g_9^{-2}=\operatorname{Vol}(T^4)\operatorname{Vol}(T^2)/(2g_{9,10}^2)\) at tree level with constant dilaton. The orbifold volume is common to all these zero modes.

In pictures \((-1,-1/2,-1/2)\), the NS and Ramond vertices have matter and superghost parts \(e^{-\phi}\xi\cdot\psi\) and \(e^{-\phi/2}u^{\cal A}S_{\cal A}\). The free spin-field OPE has matrix \(\Gamma^M/\sqrt2\) for the real fermion \(\psi^M\), with \(\{\Gamma^M,\Gamma^N\}=2\eta^{MN}\). The spin correlator, ghosts and three fixed-vertex ghosts cancel the position factors. Fix the common disk coefficient by a spacetime vector coupled to two gauginos, \(g_9 u_2\Gamma^\mu u_3\). On a unit complex internal polarization \((\hat e_a+i\hat e_b)/\sqrt2\), the gamma matrix is \(\sqrt2\) times a unit oscillator raising or lowering operator. This gives the selected Yukawa coefficient \(\sqrt2 g_9\). The two boundary orderings give the commutator. With \(Z=P(C)^\dagger\), transpose reversal implies \(\operatorname{tr}_{32} ZH(T)P(B)=-\operatorname{tr}_{32} ZP(B)H(T)\). Their normalized difference is
\[
c(C;T,B)=\kappa(Z,[H(T),P(B)])
=\tfrac12\operatorname{tr}_{16} C^\dagger(TB+BT^t)
=\operatorname{tr}_{16} C^\dagger TB.
\]
The two terms are equal by skew symmetry. The relative normalization to the vector coupling follows from the same commutator for three even generators. The resulting three-point amplitude is \(\sqrt2 g_9\, c(C;T,B)\langle2\,\psi\rangle\) with the fixed external spinor convention, up to a common phase. In a chiral Lagrangian this is the gauge Yukawa term and its Hermitian conjugate. Using the conjugate representation for the incoming fermion can reverse a common sign.

## 3. Massless spinor factorization

Set \(x=e_1\wedge e_6,\ y=e_9\wedge e_2,\ a=e_1\wedge e_9\) and use the same letters for their skew matrices. For the atom pairs \((x,E_{96}),(y,E_{12})\) the actions \(\rho(T)B=TB+BT^t\) are \(a,-a\). Under \(q=3Q=(2,-1,-1,-1,2,-1,-1,-1\,;\,2,2,2,2,-1,-1,-1,-3)\), the scalar has \(Q=1/3\), the gaugino \(+1\) and the intermediate Ramond state \(+4/3\). The supercharge is neutral. The charged gaugino acts through the interaction vertex.

Take all momenta incoming, legs \(1,2,3,4=(S_i,\lambda_i,S_j^\dagger,\bar\lambda_j)\), and \(P=p_1+p_2\). At the massless complex pole, the two vertices sew by \(\langle2P\rangle[P4]=\langle2|p_1|4]\equiv N\), with a common crossing phase fixed on the diagonal. Strip the pole \(1/s_{12}\), \(2g_9^2\) and \(N\). The residue is
\[
R_{i\bar j}=\sum_C c(C;T_i,B_i)c(C;T_j,B_j)^*
=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]
The eigenvalues are \(2,0\). The eigenvectors are coherent states of both particles. A relative external rephasing changes the off-diagonal phase. A pure flavour statement requires the **same** colour-singlet gaugino on both legs,
\[
J=(E_{12}+E_{96}+E_{10,3})/\sqrt3 .
\]
For this choice \(R\) is divided by three. Now \(B=(x-y)/\sqrt2\) has symmetric flavour and antisymmetric colour, whereas \(D=(x+y)/\sqrt2\) has antisymmetric flavour and symmetric colour. Their reduced residues are \(2/3,0\). The zero applies to this pole with this current. For a check on a mixed channel, the normalized \(J_{uc}=(E_{15}+E_{9,11}+E_{10,12})/\sqrt3\) takes \(e_5\wedge e_{11}\) to \((e_1\wedge e_{11}-e_9\wedge e_5)/\sqrt3\), again of squared norm \(2/3\). The even scalar uses \([H(T),H(T')]=H([T,T'])\). Reversing all orientations conjugates the amplitudes.

## 4. Direct disk integral and the massive test

Use \(S,U,T=\alpha'_I(s_{12},s_{23},s_{13})\), \(s_{ij}=-(p_i+p_j)^2\) in mostly plus signature, \(S+U+T=0\). Fix \(z_1=0,z_3=1,z_4=\infty\) and integrate \(z_2=x'\) in pictures \((-1,-1/2,0,-1/2)\). The derivative of the internal coordinate at 3 has no momentum contraction, so only \(p_3\cdot\psi\,\psi^{\bar1}\) contributes there. The \(H_1\) and superghost contractions each give an exponent \(-1/2\) at zero. At one the \(+1/2\) from \(H_1\) cancels the \(-1/2\) from the spacetime spin correlator. The spinor factor is proportional to \(N\) by momentum conservation. Including the Koba–Nielsen factor leaves the signed form
\[
\frac{dx'}{x'}|x'|^{-S}|1-x'|^{-U}.
\]
The sign across zero also follows from the commutator residue of the two orderings. With \(t=(P(B_i),H(T_i),P(B_j)^\dagger,H(T_j)^\dagger)\), define \(d_{abcd}=\operatorname{tr}_{32}(t_a t_b t_c t_d)\). This equals the sum of the forward and reverse traces taken with \(\tfrac12\operatorname{tr}_{32}\), since four transpose signs multiply to \(+1\). The relative ordering of the two external fermions is fixed. Integrating the three intervals \(0<x'<1,\ x'<0,\ x'>1\) gives the analytic continuation
\[
\frac{\mathcal A}{2g_9^2\alpha'_I N}
=d_{1234}\mathrm B(-S,1-U)-d_{1243}\mathrm B(-S,-T)
+d_{1324}\mathrm B(-T,1-U).
\]
For the second interval the boundary order is \(2134\), which is the reverse of \(1243\) up to a cyclic permutation. Substituting \(x'=-y/(1-y)\) and reversing the \(y\) limits gives the displayed minus sign. On the third interval use \(y=1/x'\). The overall sign is chosen so that the massless diagonal has positive reduced residue. At generic \(U\), the third term is regular in \(S=n=0,1,\ldots\). From the gamma function residues and \(-T=S+U\),
\[
\operatorname{Res}_{S=n}\frac{\mathcal A}{2g_9^2\alpha'_I N}
=\frac{(U)_n}{n!}\big[-d_{1234}+(-1)^n d_{1243}\big],
\qquad (U)_n=U(U+1)\cdots(U+n-1),\quad (U)_0=1 .
\]
Equivalently, on the two sides of zero expand \((1-x')^{-U}\) in powers of \(x'\). Replacing \(x'\) by \(-|x'|\) reverses the simple pole and multiplies the \(n\)-th term by \((-1)^n\). This checks the relative ordering sign without evaluating a beta function.

This formula sums the degenerate intermediate states coupled by these vertices. At even \(n\) the bracket is the commutator Gram matrix, since \(\tfrac12\operatorname{tr}_{32}[t_1,t_2][t_3,t_4]=d_{1234}-d_{1243}\) and \([t_3,t_4]=-[P(B_j),H(T_j)]^\dagger\). At odd \(n\) it is minus the anticommutator Gram matrix. For the common \(J\),
\[
\begin{array}{c|cc}
 &[H(J),P(\,\cdot\,)]_{\rm upper\ right}&
 \{H(J),P(\,\cdot\,)\}_{\rm upper\ right}\\ \hline
 B&2(E_{19}-E_{91})/\sqrt6&0\\
 D&0&-2(E_{19}+E_{91})/\sqrt6
\end{array}
\]
Both nonzero entries have squared norm \(2/3\). Thus the reduced \(B,D\) diagonal residues at \(S=n\) are \((2/3,0)(U)_n/n!\) for even \(n\) and \((0,-2/3)(U)_n/n!\) for odd \(n\). The symmetric Chan–Paton matrix at the first excited level is consistent with the opposite reversal parity at that level. In particular at \(S=1\) the \(B/D\) residue ratio vanishes for generic angle, and \(D(1)/B(0)=-U\) after stripping the common numerator. At \(T=U=-1/2\) the first massive \(D\) residue is \(1/3\). A comparison of \(B/D\) at one pole avoids the conversion of Regge slopes between frames. Each statement is for these polarization and colour projections.

## 5. Which strings can be constituents

At disk order joining two 99 vertices leaves a boundary on 9. A single 59 or 95 insertion cannot close the boundary. Equivalently the Chan–Paton product of two 99 matrices has zero component in 59, 95 or 55. Closed-string exchange is absent in this open degeneration and a closed state cannot carry the nonabelian quantum numbers of \(a\). Trivial Wilson lines and zero external internal momenta give no additional exchanged internal momenta in the untwisted 99 disk. Loops, backgrounds with expectation values and amplitudes with boundary-changing fields are separate questions.

With one half-five-brane at each fixed point one has \(m_I=1\) in GP (4.7). The 55 antisymmetric representation is zero, with one full fundamental 59 hypermultiplet per point. After the axionic couplings the massless central direction obeys \(A_I=-4\widetilde A\) in the conventions of [Berkooz et al., §3.2](https://arxiv.org/pdf/hep-th/9605184#page=23). A 59 fundamental has central charge \(-3\), a 99 antisymmetric \(+2\). This charge is independent of the traceless \(q\) above. A pair of these 59 fundamentals has central charge \(-6\), so a direct overlap with the positive 99 antisymmetric would require a further \(+8\) dressing or breaking of that symmetry. Indeed all products built solely from these fundamental fields and their conjugates have central charge in \(3\mathbb Z\). The ordinary unbroken \(\mathcal N=2\) vector coupling of the 59 fields does not provide a three-hypermultiplet Yukawa interaction.

There is a positive two-dimensional realization of the gauge currents. A Type I D1 with its image, away from fixed points and D5s, has 32 real left-moving 19 fermions generating the local level-one orthogonal current algebra [Berkooz et al., §3.1, pp. 20–21](https://arxiv.org/pdf/hep-th/9605184#page=22). Pair them into \(\chi_i,\bar\chi_i\) with \(\chi_i(z)\bar\chi_j(0)\sim\delta_{ij}/z\). Write \(j_{ab}=:\chi_a\bar\chi_b:\) and \(k_{ij}=:\chi_i\chi_j:\). The current on each sheet is paired with its image, with even \(j\) and odd \(k\) under the D9 complex structure. The invariant odd vertex also uses a reflected polarization. Wick contraction gives
\[
j_{ab}(z)k_{ij}(0)\sim
\frac{\delta_{bi}k_{aj}+\delta_{bj}k_{ia}}{z}.
\]
The conjugate ordering \(k_{ij}^\dagger=:\bar\chi_j\bar\chi_i:\) gives unit two-point coefficient for \(i\ne j\). This is the same normalized exterior-square action. The 19 fermions are genuine D-string endpoint fields in two dimensions. An individual 19 mode is subject to the D1 gauge projection. This construction supplies bilinear currents, without identifying their individual factors with four-dimensional quarks.

## Scope of the duality statement

The charge-resolved spectrum and the normalized massless representation matrices are consistent with the proposed heterotic/Type I identification for this distribution. Under that duality the descriptions label one family of backgrounds with a change of moduli, \(D_I=-D_h,\ r_I^2=e^{-D_h}r_h^2\) in [Berkooz et al., (3.5)](https://arxiv.org/pdf/hep-th/9605184#page=20). The weak heterotic sphere and the weak Type I disk are expansions at opposite ten-dimensional couplings. The massless gauge Yukawa is fixed by the common algebra and supersymmetry. Its reduced residue alone cannot prove the full duality or an identification of the massive excitations. A circle map of the heterotic lattice does not turn a perturbative Type I disk into an \(E_8\times E_8\) sphere. A four-dimensional constituent completion would require projected physical fields, a gauge-covariant bilinear with the full charges and statistics, and a nonzero overlap with the same propagating multiplet after canonical normalization. None of those last dynamical requirements follows from the 99 current matrix.

## 6. A comparison of the full tree amplitudes

The following is an independent deduction from the disk above and the heterotic current algebra with the spin convention agreed with PhysRes2. Normalize each reduced amplitude \(\widehat{\mathcal A}\) to residue \(c=2/3\) for \(B\) at \(S=0\). Strip the same spinor numerator, the respective physical gauge coupling squared times two and the appropriate Regge scale. Use the same names \(S,U,T\) for the numerical arguments of the two functions. The disk uses \(\alpha'_I s_{ij}\), the heterotic sphere \(\alpha'_h s_{ij}/4\). The comparison concerns this rescaling. Let \(\Delta=\widehat{\mathcal A}_B-\widehat{\mathcal A}_D\) and
\[
V(S,U)=\frac{\Gamma(1-S)\Gamma(1-U)}{\Gamma(1-S-U)} .
\]
Then the two tree amplitudes obey the meromorphic identity
\[
\boxed{\quad \Delta_I=\frac{c}{S}V(S,U),\qquad
\Delta_h=\frac{\Delta_I}{V(-S,-U)} .\quad}
\]
The gamma quotient is the familiar open-to-closed four-point form factor. The projected subtraction selects a single open ordering and removes the disconnected gauge-current contraction of the sphere.

**Disk proof.** The matrices \(B B^\dagger=D D^\dagger\) and \(B^\dagger B=D^\dagger D\) are the same diagonal projector on indices \(1,2,6,9\) divided by two. Thus \(d_{1243}=d_{1324}=1/3\) for either state. The trace \(d_{1234}\) is \(-1/3\) for \(B\) and \(+1/3\) for \(D\), by the two Gram matrices. Only \(-c\,\mathrm B(-S,1-U)\) remains, which proves the first equation.

**Sphere proof.** Fix the same current positions \(0,z,1,\infty\), with currents for \(K=P(B)\) or \(P(D)\), \(L=H(J)\), \(K^\dagger\), \(L^\dagger\). The unit level-one currents give a disconnected contraction 1 and no other two-point pairing. The pole of the \(L\) current at zero has coefficient
\(\kappa(L^\dagger,[K^\dagger,[L,K]])=-\|[L,K]\|^2\).
At one the coefficient is \(\kappa(L^\dagger,[[L,K^\dagger],K])=\|[L,K^\dagger]\|^2\).
The two squared norms coincide for each state by direct multiplication. Equivalently their difference measures the expectation of \([J,J^\dagger]\), zero for one up and one down flavour. They are \(c,c\) in \(B\) and \(0,0\) in \(D\). The holomorphic four-current difference is therefore \(-c/[z(1-z)]\). The common right-moving spin correlator is \(1/\bar z\) by the same real-fermion contractions as on the disk. In the sign convention with residue \(+c\) at \(S=0\), this gives
\[
\Delta_h=-\frac{c}{\pi}\int_{\mathbb C}
\frac{|z|^{-2S-2}|1-z|^{-2U}}{1-z}\,d^2z .
\]
For \(a=-S,b=-U\) with \(\Re a,\Re b>0\) and \(\Re(a+b)<1/2\), write \(f=|z|^{2a-2}|1-z|^{2b-2}\). The integrand apart from \(-c/\pi\) is \((1-\bar z) f\). Integration of \(\partial_{\bar z}[\bar z(1-\bar z)f]\) has no boundary terms in this region and gives
\[
\int (1-\bar z) f=\frac{b}{a+b}\int f .
\]
Introduce positive Schwinger parameters \(s,t\) for the denominator powers \(1-a,1-b\) of the two distances in \(f\). The Gaussian integral is \(\pi(s+t)^{-1}\exp[-st/(s+t)]\). Integrate \(s+t\) first at fixed \(s/(s+t)\). The remaining Euler beta integral gives
\[
\pi^{-1}\int f=\frac{\Gamma(a)\Gamma(b)\Gamma(1-a-b)}
{\Gamma(1-a)\Gamma(1-b)\Gamma(a+b)} .
\]
With \(a+b=T\), substitution and meromorphic continuation give
\[
\Delta_h=\frac{c}{S}\prod_{X=S,U,T}
\frac{\Gamma(1-X)}{\Gamma(1+X)}
=\frac{c}{S}\frac{V(S,U)}{V(-S,-U)} .
\]

**Checks and scope.** In the \((S-n)^{-1}\) residue convention, at generic \(U\)
\[
\operatorname{Res}_{S=n}\Delta_I=c\frac{(U)_n}{n!},\qquad
\operatorname{Res}_{S=n}\Delta_h=
\frac{(1+U)_n}{n!}\operatorname{Res}_{S=n}\Delta_I .
\]
At \(S=1,T=U=-1/2\) the disk difference is \(-1/3\) and the heterotic difference \(-1/6\). The sphere \(D\) current factor alone is \(1\), so its first massive residue is \(-U\) by extracting the \(z^0\bar z^1\) coefficient of \(|1-z|^{-2U}\) before multiplication by \(1/\bar z\). Hence its \(B/D\) residue ratio there is \(2/3\), compared with zero on the disk. At small dimensionless arguments the disk factor has a term \(-\zeta(2)SU\), while the sphere quotient cancels this term and begins its corrections with \(2\zeta(3)SUT\). This verifies equal massless normalizations and shows how the massive response differs. The identity follows from the free worldsheet fields and current algebra and makes no all-coupling claim.

### Individual amplitudes as functions of the difference

All the following ratios are meromorphic, with cancellations performed before evaluating at a zero of a denominator. Put \(s_\pi=\pi S/2\), \(u_\pi=\pi U/2\), \(t_\pi=\pi T/2\). The complete two-channel answers are
\[
\begin{aligned}
 \widehat{\mathcal A}_{I,D}
 &=\Delta_I\frac{\sin s_\pi\sin u_\pi}{\cos t_\pi},
 &\widehat{\mathcal A}_{I,B}
 &=\Delta_I\frac{\cos s_\pi\cos u_\pi}{\cos t_\pi},\\
 \widehat{\mathcal A}_{h,D}
 &=-\Delta_h\frac{SU}{cT(T+1)},
 &\widehat{\mathcal A}_{h,B}
 &=\Delta_h\left(1-\frac{SU}{cT(T+1)}\right).
\end{aligned}
\]
For the disk \(D\) all three traces are \(c/2\). Euler reflection gives
\[
\frac{\widehat{\mathcal A}_{I,D}}{\Delta_I}
=-\frac{\sin(\pi S)+\sin(\pi U)+\sin(\pi T)}{2\sin(\pi T)}
=\frac{\sin s_\pi\sin u_\pi}{\cos t_\pi}.
\]
The remaining disk expression follows by addition of \(\Delta_I\). For the sphere let \(I(a,b)=\pi^{-1}\int f\). The \(D\) correlator is the integral with holomorphic factor 1 and right factor \(1/\bar z\). Thus it is the first moment \(\pi^{-1}\int z f_{a,b+1}\), equal to \(aI(a,b+1)/(a+b+1)\) by integration by parts. Take \(\Re a,\Re(b+1)>0,\ \Re(a+b+1)<1/2\) for this step, then continue both formulas. Since \(I(a,b+1)/I(a,b)=b^2/(a+b)^2\) while \(\Delta_h=-cbI(a,b)/(a+b)\), the two sphere expressions follow. The apparent tachyon denominator at \(T=-1\) cancels against the gamma quotient. These expressions give the even and odd open-string pole selection and the sphere ratio \(1-cT(T+1)/(SU)\) directly.
