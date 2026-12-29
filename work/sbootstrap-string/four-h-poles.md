# Two matched singlet planes and the lepton poles

Tree-level 99 gauge action in the proposed free \(12+20\) branch. The light block has two up orientations, two down orientations and a common third down channel. The **same prepared fermions** also give two diagonal charged-lepton poles and one symmetric cross orientation. The statements below concern projected, amputated polarizations. No identification of the extra gauge currents or their removal is assumed.

## 1. Basis and direct mass check

Use the [orthogonal matrix and Yukawa conventions](odd-physical.md), \(\kappa=\tfrac12{\rm tr}\), and a coupling \(g\) for unit generators of the full orthogonal algebra. If the entire embedding is rescaled by a common index, \(g\) here is the corresponding effective unit coupling. The reflected Cartan acts on complex vector labels \(c_\pm^a,h_{i\pm}\) with eigenvalues \(\pm m,\pm k_i\), \(a=1,2,3\), \(i=1,2\). The unreflected commuting Cartan acts by \(a_0\) on colour and \(b_i=a_0\) on both singlet signs. Charges are \(1/6,1/2\), respectively. The reflection \(R\) exchanges the signs. Write \(X^\pm=(X\pm RX)/\sqrt2\) for two distinct orthogonal images. Hermitian conjugation of the root is denoted by a bar in the field subscript, independently of parity. Use
\[
 U_i=P_{c_+,h_{i-}},\quad D_i=H_{c_-,h_{i-}},\quad
 S=P^\dagger_{c_+^a,c_-^b},\quad
 L_{ij}=P_{h_{i-},h_{j+}},\quad N_{ij}=H_{h_{i-},h_{j-}}.
\]
At distinct colours \(S^+\) is antisymmetric in \(a,b\) and coincides with the light \(S_0\) orientation. The symbol \(S\) on a fermion below denotes this projected gaugino.
\[
 d_i=m-k_i>0,\quad s=2a_0>0,\quad u_i^2=d_i^2+s^2,\quad
 M_{L,ij}^2=(d_i-d_j)^2+s^2,\quad M_{N,ij}^2=(d_i-d_j)^2.
\]
Here \(d_i,s,u_i\) are the masses of \(D_i,S,U_i\). Take distinct \(d_1,d_2\) and small \(d_i,s\) compared with \(m\), on the principal KK branch. The opposite reflected alignments containing \(m+k_i\) are heavy in this sense. This does not lift all other light gauge and matter modes.

Write \(r_i=d_i/u_i,\ p_i=s/u_i\), so \(r_i^2+p_i^2=1\). With positive Dirac masses the following are two orthogonal up preparations and the same down choices:
\[
\begin{array}{c|c|c}
  &F &F^c\\\hline
 U_i &\psi_{3,U_i^+}&-r_i\psi_{2,\bar U_i^-}-p_i\lambda_{\bar U_i^+}\\
 U'_i &\psi_{1,U_i^-}&p_i\psi_{2,\bar U_i^-}-r_i\lambda_{\bar U_i^+}\\
 D_i&\psi_{2,D_i^-}&-\psi_{3,\bar D_i^+}\\
 S&\lambda_{S^+}&-\psi_{3,\bar S^+}
\end{array}
\]
Indeed the reflected generator sends \(X^\pm\) to \(g_X X^\mp\) with \(g_U=d_i,\ g_D=-d_i,\ g_S=0\). The spectator eigenvalues are \(s,0,-s\). Inserting these in the mass terms of [§2](odd-physical.md) gives the displayed rows. For example the up mass rows are \((-d_i,-s)\) and \((s,-d_i)\). The angle is fixed by the masses, \(\cos\vartheta_i=r_i,\ \sin\vartheta_i=p_i\). A further rotation of the two degenerate species is a preparation choice.

At \(k_i=m\) the matched real block locks to \(SO(10)\). Its even adjoint and odd symmetric tensor branch into \(10+\overline{10}+24+1\) and \(15+\overline{15}+24+1\) under \(SU(5)\). The notation tracks these subspaces continuously at small splittings. In particular \(U\) is the even \(10\) route and \(U'\) the odd \(15\) route. The \(U^c\) probability in the odd \(15\) is \(r_i^2\), and the \(U'{}^c\) probability is \(p_i^2\). At the exact lock the \(D\) mass vanishes and the analytic helicity tests below become degenerate. The spectral claim uses the nearby split point.

## 2. Charged channels

Set \(c_{ii}=1,\ c_{ij}=1/\sqrt2\) for distinct indices. The parity maps \(L_{ij}\to-L_{ji}\), so
\[
 L_{ii}^-=L_{ii},\qquad L_{12}^-=(L_{12}+L_{21})/\sqrt2,\qquad
 L_{12}^+=(L_{12}-L_{21})/\sqrt2 .
\]
For matching colours,
\[
 [\bar U_i^+,D_j^-]=c_{ij}\bar L_{ij}^-,\qquad
 [\bar D_j^+,U_i^-]=-c_{ij} L_{ij}^-.
\]
Only the same colour contracts. For example the first bracket gets \(\bar L_{ij}/2\) from \(c_+\) and \(\bar L_{ji}/2\) from \(c_-\). Thus the full lepton signal here lies in the symmetric \(15\), with no antisymmetric \(10\) contribution from either spinor orientation. One ordered cross pair has projected fraction \(1/2\) compared with the diagonal, before any spinor mixing.

In the following reduced coupling matrix columns are the two Dirac bilinears \(F_a F_b,\bar F_a^c\bar F_b^c\), and rows use \(U_i,U'_i\), respectively. A row is a coherent physical spin preparation. Define
\[
 {\cal A}_i=\begin{pmatrix}0&-p_i\\1&-r_i\end{pmatrix}.
\]
For a fixed ordered colour pair with normalized root matrices, suppress a common phase per scalar orientation. The coefficients into the imaginary scalar components are
\[
 (U_i,U'_i)D_i\to b_{3,S^+}:\quad (g/\sqrt2){\cal A}_i,\qquad
 (U_i,U'_i)D_j^c\to b_{2,\bar L_{ij}^-}:\quad -g c_{ij}{\cal A}_i .
\]
The root component displayed is the scalar coefficient in the interaction. The corresponding physical outgoing orientation is its crossed conjugate.

To check the first matrix, \([U_i^-,D_i^-]=-\bar S^+/\sqrt2\) and \([\bar U_i^+,\bar D_i^+]=S^+/\sqrt2\). The left \(U\) has no superpotential coupling to \(S\) from \(\psi_3\psi_2\). Its right partner has a \(-p_i\lambda\) component. The left \(U'\) contributes the superpotential term \(g\Phi_{3,S^+} U'_i D_i\), and the right partner has \(-r_i\lambda\). The real \(a_{3,S^+}\) is eaten when \(s\ne0\). For the second matrix the left \(U_i,D_j^c\) are both \(\psi_3\), giving zero. The opposite chirality gauge term uses the first of the lepton brackets. For \(U'_i\), the left superpotential term from \(\psi_1\psi_3\) and the right gauge term from \(\lambda\psi_2\) give the row \((1,-r_i)\) after the common scalar factor. No term cancels the projected signal. Both real polarizations of \(\Phi_2\) are physical. Summing them doubles the lepton result relative to the single polarization used here.

The other two quark returns are also present. The bracket \([S^+,D_i^-]=\bar U_i^-/\sqrt2\) gives the purely left \(b_{2,U_i^-}\) coupling. The scalar partner projections on the two up rows are \((-r_i,p_i)\). The \(S^+U_i^+\) gauge vertex reaches \(b_{3,D_i^+}\) and \(S^+U_i^-\) reaches \(b_{1,D_i^-}\) through \([S^+,U_i^\pm]=-\bar D_i^\pm/\sqrt2\). For each of these selected imaginary polarizations the left magnitude per ordered colour is \(g/\sqrt2\) and the relative right coefficient is \(-p_i\). Extra degenerate scalar or vector polarizations must be kept separate. The vanishing projection \(r_i\to0\) or \(p_i\to0\) matters when approaching the endpoints of the mass range.

### Protected ratio within this action

Use the normalized \(\epsilon/\sqrt2\) colour antitriplet for the quark pole and the normalized \(\delta/\sqrt3\) singlet for the lepton. The coupling matrices become \(g{\cal A}_i\) and \(-\sqrt3g c_{ij}{\cal A}_i\). Thus every nonzero chirality-resolved residue of the same preparation differs by \(3c_{ij}^2\), giving **3 on the diagonal and \(3/2\) on the cross**. The spin kinematics must first be stripped at the appropriate pole. The left strengths summed over the two up rows are equal to the corresponding summed right strengths since \(r_i^2+p_i^2=1\). With the \(U\) preparation alone the two cross flavour orientations have a common right residue matrix
\[
 \frac{3g^2}{2}\binom{p_1}{p_2}(p_1,p_2).
\]
Its nonzero eigenvalue is half the sum of the two diagonal right residues. Its projection direction satisfies \(\tan\varphi=p_2/p_1=u_1/u_2\). The left projection with \(U'\) has equal components. The phases here fix one root convention. Transporting coherent sources rephases the matrix, with no change to the eigenvalues.

For each lepton pole \(\Delta=M_L^2-u_i^2-d_j^2=-2d_id_j\), and the chiral spin Gram determinant of [§3](odd-physical.md) is \(-4s^2d_j^2\). For the quark return set \(j=i\). The continued traces of the two rows of \({\cal A}_i\) are \(-2d_i d_j p_i^2\) and \(+2d_i d_j p_i^2\). Their sum cancels. The polarization-resolved matrices survive. The pole positions obey
\[
 M_{L,ii}=s,\qquad M_{L,12}^2-M_{L,ii}^2=(d_1-d_2)^2 .
\]
These are three charged orientations at two distinct masses. All displayed massive poles are below the external two-body threshold. Analytic factorization does not give a nonzero decay rate.

## 3. Neutral cross and diagonal tests

Let \(x=c_+^a,\ \tilde x=c_-^a\). On matching colours,
\[
 [U_i^\sigma,\bar U_j^\tau]
 =\tfrac12\left(H_{h_{i-}h_{j-}}+\sigma\tau H_{h_{i+}h_{j+}}
   +\delta_{ij}(H_{xx}+\sigma\tau H_{\tilde x\tilde x})\right).
\]
Hence the \(\delta/\sqrt3\) source gives \(\sqrt{3/2}N_{ij}^{\sigma\tau}\), with the diagonal addition \(C^{\sigma\tau}/\sqrt2\), where \(C^\pm=\sum_a(H_{xx}\pm H_{\tilde x\tilde x})/\sqrt6\). The odd neutral orientation is part of \(24+1\) in the symmetric tensor, the even one of \(24+1\) in the adjoint.

Take \(U_i U_j^c\). The left \(\psi_3\psi_2\) term gives \(-g r_j\Phi_{1,\bar N_{ij}^-}\) per matching colour. The \(\lambda\psi_3\) term gives \(-g p_j\Phi_{3,N_{ij}^+}^*\). Add the conjugates with \(i,j\) reversed for the right coefficients. At \(i\ne j\) the real \(a_{1,\bar N^-}\) is eaten by the broken vector while \(b_1,a_3,b_3\) are physical. For the colour-singlet source, up to common phases, the reduced rows are
\[
 \begin{array}{c|c}
 b_{1,\bar N^-}&\sqrt{3/2}\,g\,(r_j,-r_i)\\
 b_{3,\bar N^+}&\sqrt{3/2}\,g\,(p_j,-p_i)\\
 a_{3,\bar N^+}&\sqrt{3/2}\,g\,(p_j,+p_i)
 \end{array}.
\]
The two imaginary rows have summed left strength \(3g^2/2\), with fraction \(p_j^2=s^2/u_j^2\) in the even orientation, and the same total on the right with fraction \(p_i^2\). Their off-diagonal entry is \(-3g^2(r_i r_j+p_i p_j)/2\). Their Gram determinant divided by \((3g^2/2)^2\) is
\[
 (r_j p_i-r_i p_j)^2=\frac{s^2(d_i-d_j)^2}{u_i^2u_j^2}.
\]
In particular the even neutral right strength equals the crossed charged right strength from the same \(U_i\) after stripping kinematics. The crossed neutral spin trace has \(\Delta=-2(d_i d_j+s^2)\), determinant \(-4s^2(d_i-d_j)^2\). The imaginary rows cancel in the summed analytic spin trace but are linearly independent. The real even channel is an additional contribution. For \(U'_i U'{}^c_j\) the two imaginary rows reverse their common signs and have identical strengths.

At \(i=j\) retain the full directions \(\sqrt3N_{ii}^\pm+C^\pm\) with the common factor \(1/\sqrt2\) in the current. Both Cartans commute with the reflected and spectator backgrounds. All indicated scalars are massless and no \(a_1\) component is eaten. The odd direction has zero projection on the normalized trace \((\sqrt3 C^--N_{11}^--N_{22}^-)/\sqrt5\), and the even direction has squared fraction \(3/5\) along \((\sqrt3 C^++N_{11}^++N_{22}^+)/\sqrt5\). The spin Gram at the diagonal elastic zero-transfer point annihilates the imaginary \((1,-1)\) rows. The real \((1,1)\) rows and current exchange require a separate soft analysis. It would be incorrect to extract the two chirality amplitudes at that kinematical point by inverting the singular Gram matrix.

All ratios here assume the common gauge normalization, the indicated projections and the same external fermions. A further symmetry breaking that splits the matched colour and singlet modes, independent kinetic terms or inaccessible members of a degenerate multiplet require a new matching calculation. The construction determines neither observed fermion masses nor the disappearance of unwanted light vectors.
