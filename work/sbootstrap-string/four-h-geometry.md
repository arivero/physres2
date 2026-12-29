# Two paired singlet planes in the free D9 model

## The active orthogonal geometry

Use the supersymmetric, freely acting Type I model in [the odd Higgs calculation](odd-type-i.md). Its [tadpoles and projected spectrum](https://arxiv.org/pdf/hep-th/9812118#page=14) allow \(P=\operatorname{diag}(1_{12},-1_{20})\) on the real 32. The D9 reversal is orthogonal. The quotient reflects four internal coordinates, translates another circle by half a period and leaves a second spectator circle unreflected. Work near the trivial holonomy in a range where the lattice levels other than the specified zero branches are heavy. All mass parameters \(m,k_i,a,b_i\) below have momentum units. A spectator phase in turns is its momentum times the spectator radius.

Start with positive planes \(d^3,h_{1+},h_{2+}\) and negative planes \(u^3,h_{1-},h_{2-}\). Here the signs designate the **original** parity. The six remaining complex planes have one positive and five negative signs. Give all six coloured labels \(Q=1/6\) and all ten singlets \(Q=1/2\). Turn on one real reflected connection \(X_1\) whose gauge-coupling-weighted matrix is
\[
 m\sum_{a=1}^3(H_{u_a d_a}+H_{d_a u_a})
 +\sum_{i=1}^2 k_i(H_{h_{i+}h_{i-}}+H_{h_{i-}h_{i+}}).
\]
Here \(H_{ef}=\operatorname{diag}(E_{ef},-E_{fe})\), and \(P_{ef}\) has upper right block \(E_{ef}-E_{fe}\) only. Both have unit norm for \(\tfrac12\operatorname{tr}_{32}(M^\dagger M)\) when \(e\ne f\). The image under orientation reversal is included. This constant connection has negative parity and is flat. The spectator Wilson generator assigns \(a\) to both coloured triples and \(b_i\) to both singlet labels of the \(i\)-th pair. It commutes with the reflected connection and the parity.

In the eigenbasis of the reflected connection write \(c_\pm=(d\pm u)/\sqrt2\) and \(H_{i\pm}=(h_{i+}\pm h_{i-})/\sqrt2\). The new signs designate eigenvalues \(\pm m,\pm k_i\). Parity exchanges the two labels of each pair. Since both original labels in a pair have equal charge, there is no conjugation of the electric weight in this change of basis. In particular **both** \(H_{i+}\) and \(H_{i-}\) have charge \(+1/2\).

At \(k_1=k_2=m\ne0\) before the spectator holonomy, the active twenty real directions carry a complex structure. In real blocks of dimension ten it can be written \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), after an orthogonal change of basis preserving the two parity spaces. A skew matrix commuting with \(J\) has form
\[
 \begin{pmatrix}A&B\\-B&A\end{pmatrix},\qquad A^t=-A,\quad B^t=B .
\]
The even gauge algebra is \(\mathfrak{so}(10)\), dimension 45. The odd matter coefficients are \(\operatorname{Sym}^2{\bf10}={\bf54}+{\bf1}\), dimension 55. The surviving fields are one vector multiplet per even direction and a full hypermultiplet valued in the real odd representation. The dimensions refer to real generator directions, or equivalently to complex dimensions after complexification. They do not count individual scalar polarizations.

Write \(F=\mathbb C^3_c\oplus\mathbb C^2_h\) in the \(U(5)\) subgroup of the ten-dimensional vector so \({\bf10}_{\mathbb C}=F+\bar F\). Then
\[
 \begin{split}
 {\bf45}_{\mathbb C}&=\Lambda^2F+\Lambda^2\bar F+(\mathbf{24}+\mathbf1),\\
 {\bf55}_{\mathbb C}&=\operatorname{Sym}^2 F+\operatorname{Sym}^2\bar F+(\mathbf{24}+\mathbf1).
 \end{split}
\]
The traceless odd sector gives the exact \(15+\overline{15}+24\). Its trace is an extra singlet, the direction of the common deformation. For the full 32 at this stage the residual twelve real spectator directions contribute \(46\) even and \(20\) odd directions of \(\mathfrak{so}(12)\), under \(\mathfrak{so}(2)+\mathfrak{so}(10)\). The active–spectator block at mass \(m\) has \(120\) even and \(120\) odd directions. The active complement at \(2m\) has \(45\) even and \(45\) odd. Indeed \(100+66+240+90=496\), with total parity dimensions \(256,240\).

## Two readings of the same 54 coefficients

In the chosen complex polarization define
\[
 Q_A=\operatorname{diag}((1/6)^3,(1/2)^2),\qquad
 Q_F=3Q_A-\tfrac56 I_F=\operatorname{diag}((-1/3)^3,(2/3)^2).
\]
Here \(I_F\) means the central \(U(5)\) generator, acting oppositely on \(\bar F\). A pair receives the sum of its two charges and an endomorphism receives their difference. The tables use the same colour action on the first three labels throughout.

| Odd coefficient in \(15+24\) | Dimension | Colour | \(Q_A\) | \(Q_F\) |
|---|---:|---|---:|---:|
| Symmetric \(cc\) | 6 | sextet | \(1/3\) | \(-2/3\) |
| Mixed \(cH\) | 6 | two triplets | \(2/3\) | \(1/3\) |
| Symmetric \(HH\) | 3 | three singlets | \(1\) | \(4/3\) |
| \(c\bar H\) | 6 | two triplets | \(-1/3\) | \(-1\) |
| \(H\bar c\) | 6 | two antitriplets | \(1/3\) | \(1\) |
| Neutral endomorphisms, trace removed | 12 | octet and four singlets | 0 | 0 |

The \(\overline{15}\) reverses the pair charges. The even \(10\) instead has one antisymmetric colour pair \(\bar3_{1/3}\), two mixed triplets \(3_{2/3}\) and one off-diagonal singlet \(1_{1}\) in \(Q_A\) units. Thus the same three symmetric \(HH\) coefficients furnish the three charged singlet channels of the particle reading and the three exotic \(+4/3\) labels of the flavour reading. In the latter the six \(-2/3\) labels are one sextet and its six negative unit-charge meson labels are coloured. The numbers agree with the [flavour harmonics](https://github.com/arivero/conneskk/blob/13a635e/results/129_the_six_dimensional_floor_and_the_two_ends.md#L50-L58). A physical \((15,\bar3_c)\) with independent flavour and colour actions would require a distinct colour multiplicity of the flavour 15. It is absent from this single 54.

For the electric interpretation \(q_A=3Q_A\) is half-integral on the vector labels. The active 10 alone sees \(-I\) under \(2\pi q_A\), trivial on its tensor square. The **global** lift uses the spectators as well. In the original two colour triples and ten singlets \(q_A=((1/2)^6,(3/2)^{10})\), of even sum 18. With \(H_c=(1,1,-2)\) on each colour triple, \((q_A+H_c)/3\) is half-integral of even sum 6. Both are in \(D_{16}^+\) and their pairings with the ten-negative-plane shift \(V=(1^{10},0^6)/2\) are 6 and 2. Hence the colour quotient holds on the shifted heterotic comparison as well. In the root metric the active index for \(Q_A\) is \(2\operatorname{tr}_F Q_A^2=7/6\). The other six planes add \(3/2\), giving \(I_Q=8/3\). The colour index is one in \(\operatorname{tr}_3 t^2=1/2\) units. A common tree coefficient gives \(e^2/g_3^2=3/8\) for this current.

The flavour circle admits a different lift, for instance \(q_F=3Q_F\) repeated twice on the active labels with \(q=3\) on one positive and one negative spectator and zero on the others. Its sum is eight and \(V\cdot q_F=2\). But the colour quotient for electromagnetism fails already on the light \(HH\) singlets with \(3Q_F=4\). It also fails on the \(c\bar H\) triplet with \(3Q_F=-3\). Spectator charges cannot repair either action. Within the selected \(SO(10)\), a commuting colour action must lie in the \(U(3)\times U(2)\) centralizer of \(Q_F\). The two equal-weight \(H\) labels therefore cannot acquire a nontrivial colour triplet action. These are complementary assignments and no dynamics here selects a unique photon from the commuting Cartans.

## Complete nearby active census

Set \(r=(m,m,m,k_1,k_2)\), \(s=(a,a,a,b_1,b_2)\). A gauge root has squared mass equal to the sum of the squares of its evaluations on the two commuting connections. For \(r_I\) close to \(m>0\) and a window much smaller than \(m\), same-sign differences of eigenlabels and opposite-sign sums stay light. Their parity images have equal squared mass. The other active roots have a first momentum of magnitude \(r_I+r_J\). The orthogonal projection determines the following entire 100-dimensional real window. The numbers include conjugate generator directions.

| Type | Mass squared | Even dimension | Odd dimension |
|---|---|---:|---:|
| Colour differences and diagonal | \(0\) | 9 | 9 |
| \(c\bar H_i\), each \(i\) | \((m-k_i)^2+(a-b_i)^2\) | 6 | 6 |
| \(H_i\bar H_i\), both diagonal | \(0\) | 2 | 2 |
| \(H_1\bar H_2\) | \((k_1-k_2)^2+(b_1-b_2)^2\) | 2 | 2 |
| \(cc\) | \(4a^2\) | 6 | 12 |
| \(cH_i\), each \(i\) | \((m-k_i)^2+(a+b_i)^2\) | 6 | 6 |
| \(H_iH_i\), each \(i\) | \(4b_i^2\) | 0 | 2 |
| \(H_1 H_2\) | \((k_1-k_2)^2+(b_1+b_2)^2\) | 2 | 2 |
| **Total** | | **45** | **55** |

For a difference \(e_{I+}-e_{J+}\), the image is \(e_{I-}-e_{J-}\). There is one even and one odd linear combination. For a sum \(e_{I+}+e_{J-}\) the action on the matrix is
\[
 P_{I+,J-}\longmapsto P_{I-,J+}=-P_{J+,I-}.
\]
Thus the even states are antisymmetric on the five labels and the odd states symmetric. For \(I=J\) the matrix itself has negative parity. In particular \(H_iH_i\) is a genuine allowed coefficient involving two distinct D9 planes. It is not a nonexistent root twice one elementary weight. Neutral off-diagonal \(N_{12}\) and its conjugate are obtained from \(H_1\bar H_2\), with two further diagonal singlets in each parity and the colour trace.

At nonzero splittings some of the odd scalar components supply the Goldstone directions of massive even vectors. The table counts the projected gauge labels prior to that subtraction. In particular the \(cc\) sextet hypermultiplet has the same mass as the even antisymmetric triplet vector sector, and the off-diagonal charged \(H_1H_2\) hypersector shares its mass with an even charged vector. The two diagonal charged sectors have no even vector with that label. A generic Wilson line on the remaining six complex planes removes their off-diagonal roots from a sufficiently small window, leaving six extra neutral Cartan directions. Additional degeneracies and additional light spectator roots require their own count.

## Explicit endpoint and lepton residues

Define matrices of unit Hermitian norm as follows. Colour indices are \(r,s\), row indices \(i,j\), and \((r,s,t)\) is cyclic. A superscript \(e\) means the even partner of a difference,
\[
\begin{aligned}
 U_{ri}&=(P_{c_{r+},H_{i-}}-P_{c_{r-},H_{i+}})/\sqrt2,\\
 D_{ri}&=(H_{c_{r-},H_{i-}}-H_{c_{r+},H_{i+}})/\sqrt2,\\
 D^e_{ri}&=(H_{c_{r-},H_{i-}}+H_{c_{r+},H_{i+}})/\sqrt2,\\
 S_t^\dagger&=(P_{c_{r+},c_{s-}}-P_{c_{s+},c_{r-}})/\sqrt2,\\
 L_{ij}&=\frac{P_{H_{i-},H_{j+}}+P_{H_{j-},H_{i+}}}{\sqrt{2(1+\delta_{ij})}}.
\end{aligned}
\]
The parities of \(U,D,S,L\) are respectively odd, odd, even, odd. The difference between the two placements of the colour index on the D9 pair gives
\[
 [U_{ri},D_{sj}]=-\delta_{ij}\epsilon_{rst} S_t^\dagger/\sqrt2,\qquad
 [U_{ri},(D^e_{sj})^\dagger]
 =\delta_{rs}\sqrt{(1+\delta_{ij})/2}\, L_{ij}.
\]
For the first identity \(H\) replaces the \(H_{i-}\) endpoint of \(U\) or the \(H_{i+}\) endpoint of its image. For the second it replaces the colour endpoint on the **opposite** image. At equal rows the two contributions add to the same matrix. The even combination in the second bracket would vanish for equal rows. Invariance of the trace gives the cyclic \(S D\) and \(S U\) projections of the first identity with the same magnitude. The zero-mode Cartan selection rule is now different from the three-unpaired-line example. Both retained \(U\) and \(D\) row doublets carry the two singlet-plane charges, so all three symmetric sums of those charges can enter the second bracket.

Take the left-handed spin representatives \(\psi_1(U),\psi_2(D),\lambda(S)\) with respective internal half-signs \(-+-,+--,--+\). Their three pairs require NS weights \(+H_3,+H_2,+H_1\) for \(UD,SD,SU\), where \(H_i\) in these weights denotes a bosonized internal worldsheet fermion. These are allowed NS projections of even, odd and odd parity. In the background the chirality partners are fixed by the internal Clifford operator. With \(\Delta_j=m-k_j\), its reflected component on \(D_{sj}\) is \(-\Delta_j D^e_{sj}\). The spectator component is \((a-b_j)D_{sj}\). The two gamma matrices anticommute. Thus for \(M_{D_j}>0\) the normalized conjugate left-handed partner of the chosen \(D_j\) contains \(\psi_3((D^e_{sj})^\dagger)\) with magnitude \(|\Delta_j|/M_{D_j}\). Its other component has the original odd parity. Combining \(\psi_3\) of signs \(+++\) with \(\psi_1\) of signs \(-+-\) selects the physical reflected \(-H_2\) polarization of the conjugate \(L_{ij}\). This polarization is transverse to both background directions. Consequently the left-left coefficient for that complex scalar has magnitude
\[
 \sqrt2 g_9\,\delta_{rs}
 \sqrt{(1+\delta_{ij})/2}\,\frac{|\Delta_j|}{M_{D_j}} .
\]
This is a projected chiral vertex. The opposite chiral part must be included for a fixed massive spin state. The \(UD\) scalar of the spectator plane and the \(SU\) scalar of the first reflected plane require the usual Goldstone subtraction. In either plane the real direction orthogonal to the connection is physical and has magnitude \(1/\sqrt2\) in a unit complex polarization. At \(\Delta_j=0\) and \(a\ne b_j\) the displayed lepton component vanishes. At the fully degenerate point the representation statement survives but the massive choice of chiral partner is undefined.

## A strict light window and a heavier up channel

A scale-separated example takes
\[
 m=20\epsilon,\quad (k_1,k_2)=(18,17)\epsilon,\quad
 a=4\epsilon,\quad (b_1,b_2)=(1,2)\epsilon,\quad E=9\epsilon .
\]
Choose \(\epsilon>0\) small compared with the first lattice gaps and the generic spectator angles in mass units. In units \(\epsilon^2\) the squared masses are
\[
 (U_1,U_2)=(29,45),\quad (D_1,D_2)=(13,13),\quad S=64,
 \qquad (L_{11},L_{12},L_{22})=(4,10,16),\quad N_{12}=2 .
\]
The three \(D\)-charge choices in the named triangle are \(D_1,D_2,S\), with no separate third singlet-line row counted in this window. These are selected fermions in the full table, not a projection onto exactly five quark particles. All six named scalar couplings \(U_iD_i\) and \(U_iD_j^c\) can be tested away from a threshold. For \(U_iD_i\) the internal vectors have opposite reflected momenta and determinant \(2a\Delta_i\) up to sign. For the charged-lepton channels use the opposite image of the conjugate down root. Its momentum is \((-\Delta_j,-a+b_j)\), compared with \((\Delta_i,a+b_i)\) on \(U_i\). Their sum gives \(M_{L_{ij}}\), and the four determinants in units of \(\epsilon^2\) are \(4,11,3,12\). Every determinant is nonzero, making the corresponding two-body triangle inequalities strict. In particular these are poles below the named production thresholds, understood by analytic continuation. The argument does not prove a composite binding energy or stability against all other channels.

An unpaired negative spectator \(h_3\) at \(b_3=-4\epsilon\) gives a heavier up-labelled channel with \(M_{U_3}=20\epsilon\) and a down-labelled companion \(M_{D_3}=\sqrt{464}\epsilon\). Every active–spectator state using it costs at least \(17\epsilon\) from its reflected momentum alone. It leaves the light table and the number of spectator Cartans unchanged if the other spectator phases are generic. Thus a heavy up counterpart can be exhibited, together with a nearby extra down channel. No family-selection dynamics singles it out. The original issue of eliminating the other charged vectors, equivalent fermions and the sextet remains open.
