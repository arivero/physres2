# An odd Higgs direction with a physical three-channel return

Use the first-circle enhancement of [the junction calculation](junction-pole.md) and change the order-two gauge lift as specified below. In the leading canonically normalized gauge theory the **same three Dirac species** enter three scalar pole channels, cyclically. The scalar projection and both fermion chiralities matter. Real \(1\to2\) widths vanish. A second commuting Wilson line gives strict subthreshold analytic poles, with nonzero spin-resolved residues and a mass relation. There are also mandatory extra gauge bosons. This is a perturbative construction in an enhanced symmetry vacuum.

## 1. Conventions and root action

Take \(A=-{\bf1}_{\mathcal S}/2,\ R^2=1/8\) with \(\mathcal S=(u^3,d^3,h)\). On the active entries use \(V=(1^6,-1)/4\), on the inactive nine take one entry \(-1/4\), another \(-3/4\), the rest \(1/4\). Then \(2V\in D_{16}^+\), \(V^2=3/2\), and \(2(V^2-v^2)=2\). The right spin lift is unchanged, with the two surviving supercharges and projected vertices of [the Ramond calculation](heterotic.md). The eight active Euclidean coordinates of the enhanced \(E_8\) have effective shift \((1^6,-1,-5)/4\), visible generator \(Q=((2/3)^3,(-1/3)^3,0,-1)\), and \(\theta=(1^8)/2\). This describes electric charges on the root block. The global cocharacter on arbitrary winding and twisted sectors needs the separate lift.

For cyclic \(i,j,k\), let \(\alpha_i=d_j+d_k,\ \beta_i=u_i+h-\theta,\ \gamma_i=\alpha_i+\beta_i\), and \(A_i=d_i-h,\ C_i=A_i+\gamma_i,\ B_i=d_i+h,\ B'_i=u_i+e_8\). Write \(\delta_{ij}=u_i+d_j-\theta\). The parities of \(\alpha,\beta,\gamma,A,C,B,B',\delta\) are respectively odd, even, odd, odd, even, even, even, odd. A real Wilson expectation along the sum of the three \(\gamma_i\)'s and their opposites is possible in a reflected direction. The order-two action inverts its holonomy and leaves the other spectator holonomy along \(\theta\) invariant. The two commute. This satisfies the space-group relations with no claim of an arbitrary noncommuting Wilson background. See the [continuous orbifold Wilson line construction](https://arxiv.org/abs/hep-th/0504117).

For explicit phases use the common Weyl change of coordinates \(W_0=s_\eta s_\theta,\ \eta=(-1^3,1^3,1,-1)/2\). Transport the projection and external sources with it. Then \(Q'=((1/6)^6,1/2,-3/2)\) and \(\Theta=W_0\theta=-\theta\). Write \(H_{ab}={\rm diag}(E_{ab},-E_{ba})\), \(P_{ab}\) for the matrix with upper right skew block \(E_{ab}-E_{ba}\) only, and use \(\kappa=\tfrac12{\rm tr}\) on orthogonal matrices. Each root has unit Hermitian norm. In this basis take
\[
 \alpha_i=P_{d_i h}^\dagger,\quad \beta_i=P_{u_i h},\quad
 \gamma_i=H_{u_i d_i},\quad A_i=H_{d_i h},\quad C_i=H_{u_i h},
\]
\[
 B_k=P_{d_i d_j}^\dagger,\quad B'_k=P_{u_i u_j}^\dagger,\quad
 S_k=(B_k+B'_k)/\sqrt2,\quad S_{0k}=(B_k-B'_k)/\sqrt2,\quad
 R_k=(P_{u_i d_j}-P_{u_j d_i})/\sqrt2 .
\]
The root symbol in a field subscript denotes its coefficient in this basis. A minus sign there denotes the adjoint basis vector. These choices fix compatible root phases. Direct multiplication for \(G=\sum_i(H_{u_i d_i}+H_{d_i u_i})\) gives
\[
 [G,\beta_i]=\alpha_i^\dagger,\quad [G,\alpha_i]=-\beta_i^\dagger,\quad
 [G,A_i]=C_i,\quad [G,C_i]=A_i,\quad
 [G,S_k]=-2R_k^\dagger,\quad [G,R_k]=2S_k^\dagger,\quad [G,S_{0k}]=0 .
\]
The orthogonal colour sextet in \(\delta_{ij}\) commutes with \(G\). It must be projected out of the selected amplitude, not discarded from the theory. The three relevant matrix couplings are
\[
 [S_k,A_j]=+\alpha_i/\sqrt2,\qquad
 [S_k,\beta_i]=-C_j^\dagger/\sqrt2,\qquad
 {\rm proj}_{R_k}[A_j,\beta_i]=R_k/\sqrt2 .
\]
These equations are for ordered distinct colours \(\epsilon_{ijk}=1\). Reversing the two colours gives the opposite sign. A normalized antisymmetric two-colour source multiplies each projected amplitude below by \(\sqrt2\).

## 2. Vacuum, masses and the uneaten fields

Use \(\Phi_1=vG/\sqrt6+(a_1+i b_1)/\sqrt2,\ \Phi_3=w\Theta+(a_3+i b_3)/\sqrt2,\ \Phi_2=(a_2+i b_2)/\sqrt2\), with Hermitian \(a,b\), \(v,w\) real, \(m=\sqrt2gv/\sqrt6>0\), \(t=\sqrt2gw\). They are Cartesian mass units for small holonomies on the principal KK branch. The two backgrounds are real, flat and commuting, so both F and D terms vanish. At tree level the inherited ten-dimensional Yang–Mills fluctuation operator on physical transverse modes is
\[
 m^2({\rm ad}\, G)^2+t^2({\rm ad}\,\Theta)^2 .
\]
This follows by expanding \([A_I,A_J]^2\) about commuting backgrounds. At fixed even gauge parameter \(Y\), the longitudinal direction in the real scalar plane is \((m[G,Y],t[\Theta,Y])\) up to phase. It is eaten. All \(b\)'s are transverse. In particular at \(t=0\) the real \(a_{1,\alpha}\) is eaten, while \(b_{1,\alpha}\) has a physical pole. For the \(S\) sector the eaten direction is proportional to \((-2m,t)\) on \((a_{1,-R},a_{3,S})\). The orthogonal direction is \((t,2m)\). The gauge action and the reality condition tie the two charge orientations.

Take \(W=\sqrt2g\kappa(\Phi_1,[\Phi_2,\Phi_3])\) and \({\cal L}_g=-\sqrt2g\sum_I\kappa(\Phi_I^\dagger,[\lambda,\psi_I])+{\rm h.c.}\), with Weyl contractions implicit. The fermion mass terms are
\[
 -m\,\kappa([G,\lambda],\psi_1)-m\,\kappa([G,\psi_2],\psi_3)
 -t\,\kappa([\Theta,\lambda],\psi_3)-t\,\kappa([\Theta,\psi_1],\psi_2)+{\rm h.c.}
\]
Write the three positive Dirac masses as \(u=M_U=\sqrt{m^2+t^2},\ d=M_D=m,\ s=M_S=\sqrt{4m^2+t^2}\). In the sign convention \(-M F F^c\), the selected species are
\[
\begin{array}{c|c|c}
 &F &F^c\\ \hline
 U_i &\psi_{3,\beta_i}&(-m\psi_{2,\alpha_i}+t\lambda_{-\beta_i})/u\\
 D_j &\psi_{2,A_j}&\psi_{3,-C_j}\\
 S_k &\lambda_{S_k}&(-2m\psi_{1,R_k}+t\psi_{3,-S_k})/s .
\end{array}
\]
The two-component Dirac propagators have diagonal momentum numerator and mixed chirality numerator \(M\epsilon\) at the common pole. The orthogonal rows have the same masses. For example the \(U\) mass block has rows \((-m,t),(-t,-m)\). Thus the species labels require prepared external polarizations. The field \(S_0\) has mass \(|t|\).

At \(t=0\) the odd \(\alpha\) scalar sits in a massive long \(\mathcal N=2\) vector multiplet containing the even \(\beta\) gaugino. The selected \(U\) in the table instead uses the other even spinor \(\psi_3\) at that same root. In this basis \(\lambda_\beta\) pairs with \(\psi_{1,\alpha}\). Distinguishing the two is necessary in the cubic test. For the selected chiral polarizations the projections of \(\psi_{2,\alpha},\psi_{3,-C},\psi_{1,R}\) onto \(U^c,D^c,S^c\) have probabilities \(m^2/u^2,1,4m^2/s^2\). A real \(b\) has an extra \(1/\sqrt2\) per chiral component. At \(t\ne0\) a claim of unit return onto just those fermions would therefore be incorrect.

## 3. Physical residues in the triangle

Use the imaginary polarizations \(b_{2,\alpha},b_{3,C},b_{1,-R}\), all uneaten, with the charge orientation appropriate for each displayed left-handed coupling. The scalar term convention is \(\chi(c_L F_a F_b+c_R\bar F_a^c\bar F_b^c)\). Absorb a common phase of \(\chi\) per row. In fixed ordered colours,
\[
 |c_L|=g/\sqrt2,\qquad
 \begin{array}{c|c|c}
 F_a F_b& \chi & c_R/c_L\\\hline
 SD& b_{2,-\alpha}& -2m/s\\
 SU& b_{3,C}& -(2m^2+t^2)/(su)\\
 UD& b_{1,-R}& m/u .
 \end{array}
\]
The following intermediate terms check the signs. For \(SD\) one has \(-g\Phi_{2,\alpha}^*SD+g(2m/s)\Phi_{2,\alpha}D^cS^c\). For \(SU\) the terms before taking \(b_3\) are
\[
 g\Phi_{3,-C}^*SU
 -g\frac{2m^2}{su}\Phi_{3,-C}S^cU^c
 +g\frac{t^2}{su}\Phi_{3,C}^*U^cS^c .
\]
The last term comes from \([\beta^\dagger,S^\dagger]=-C/\sqrt2\). It contributes to the same imaginary polarization with the indicated relative sign. Keeping only one chiral partner gives the wrong \(t\) dependence. For \(UD\), the terms \(-g\Phi_{1,-R}DU+g(m/u)\Phi_{1,R}U^cD^c\) give the plus ratio for \(b_1\), whereas the real polarization gives the opposite ratio before Goldstone removal. The further gauge coupling into \(\Phi_{3,B'}^*\) has no \(b_1\) component.

Equivalently, writing \(M_c\) for the returning scalar pole mass,
\[
 r_{ab}=\frac{c_R}{c_L}=\frac{M_c^2-M_a^2-M_b^2}{2M_aM_b},\qquad
 1-r_{ab}^2=\frac{m^2 t^2}{M_a^2M_b^2},\qquad s^2-u^2=3d^2.
\]
At invariant energy squared \(z\), the spin trace on the amputated scalar bilinears \(J_L,J_R\) is
\[
 {\cal G}=\begin{pmatrix}\Delta&-2M_aM_b\\-2M_aM_b&\Delta\end{pmatrix},\qquad
 \Delta=z-M_a^2-M_b^2 .
\]
This follows from the Dirac traces with \(P_{L,R}\) on the charge-conjugated pair. The scalar pole in a fixed orientation is \((c_LJ_L+c_RJ_R)_{\rm out}^*(c_LJ_L+c_RJ_R)_{\rm in}/(z-M_c^2)\), with analytic continuation of the conjugate vertex. At the pole \(\det{\cal G}=-4m^2t^2\). The continued spin contraction is \(-g^2r_{ab}m^2t^2/(M_aM_b)\). Its sign below threshold has no probabilistic meaning. Invertibility for \(t\ne0\) shows neither spin structure is lost by on-shell factorization. The reduced spin-zero residue matrix is a positive Gram sum over degenerate physical intermediate polarizations before analytic spin contraction. For a fixed left bilinear the **complete** spin-zero diagonal entries at these masses are
\[
 R_{LL}(SD)=g^2,\qquad R_{LL}(SU)=g^2,\qquad
 R_{LL}(UD)=\tfrac12g^2(1+t^2/s^2).
\]
The first two use both real polarizations of the chiral scalar, transverse in their respective sectors. For the third the \(a_1\) component has projected norm squared \(t^2/s^2\). These entries use the selected colour antitriplet component for \(UD\), with the fixed-colour convention above. Distinguish the spin-one pole using the angular helicity decomposition. A spin-one exchange cannot cancel this matrix on every spin-zero projection.

At \(t=0\) the real \(UD\) decay threshold and the two crossed pseudothresholds are saturated. The selected \(b\) vertices have a zero spin contraction there. Analytic complex three-point functions can still carry nonzero components, but ordinary real widths vanish. For \(t\ne0\), \(|M_a-M_b|<M_c<M_a+M_b\) in all three rows. The strict poles lie below threshold, so this is a crossed analytic test. Commuting Wilson momentum shifts alone cannot move a root that is the sum of two others above the two-body threshold. Their mass vectors obey the triangle inequality. Real decays need a further physical deformation.

## 4. Extra states

At \(t=0\) the active adjoint has \(|{\rm ad}\,G|=0,1,2,3\) with multiplicities \(82,108,54,4\). To see this, diagonalize \(G\) with eigenvalues \(1^3,-1^3,0^2\) on the eight-dimensional space. The \(E_7\) adjoint has \(39,60,30,4\) by differences and four-forms. The commuting \(A_1\) gives three zeros. The \((56,2)\) has \(40,48,24,0\) by pair sums. On nonzero grades the odd generator is an invertible map between parities, leaving 54, 27 and 2 massive long vector multiplets in real gauge dimensions. Of the 120 even and 128 odd generators, 37 even and 45 odd have grade zero. Here the eight Cartans are included, explaining the difference from a count of the 240 roots alone.

Turning on \(t\) keeps the 39 neutral directions inside \(E_7\) and the Cartan of \(A_1\), before imposing the involution. In \(SU(8)\), the parity acts by opposite signs on \((u,h)\) and \((d,8)\). The even centralizer of \(G\) in the \(SU(8)\) adjoint has dimension \(9+1+1-1=10\) from a common unitary on the two triplets and separate singlet phases. A four-form is even for an even number of entries in \((d,8)\). On the zero-grade four-forms without \(h,8\) this involution swaps the two factors of \(\Lambda^2 3_+\otimes\Lambda^2 3_-\), leaving the symmetric \(\bar6\). The dual forms containing both \(h,8\) supply its conjugate. These are massless vectors of charges \(+2/3,-2/3\) for the stated \(Q'\). The total active massless algebra has dimension \(10+12+1=23\), of type \(\mathfrak{sp}(3)+2\mathfrak u(1)\). Extra inactive and spectator vectors are separate. The chosen singlet and antitriplet projections are external choices in this larger gauge theory.

## 5. A lepton test with the same external fermions

The specified three species on one neutral label have no direct charge-one singlet in the \(U D^c\) bracket. The unrotated left fields would also use two identical internal fermion species. There are two ways to enlarge the label choice. Both require a coherent preparation in a mass-degenerate space.

**Two equal-parity labels.** In an enlarged orthogonal block take \(h_1,h_2\) of equal charge \(+1/2\), the same parity as \(u\), and equal \(\Theta\) entry \(-1/2\). Use \(U\) of \(h_1\) and the original \(S\). Suppress colour indices and take
\[
 D_\chi=\cos\chi\,\psi_{2,A_1}+\sin\chi\,\psi_{1,A_2},\qquad
 D_\chi^c=\cos\chi\,\psi_{3,-C_1}-\sin\chi\,\lambda_{-C_2}.
\]
In this section \(A_I=H_{d h_I},C_I=H_{u h_I}\), and the subscript \(I\) labels the neutral direction. Both pairs have mass \(m\). The singlet \(E=P_{h_1 h_2}\) is even with mass \(|t|\). Its \(a_3\) component is eaten and \(b_3\) is physical. The bracket \([C_2^\dagger,\beta_1]=-E\) yields per matching colour
\[
 ig\sin\chi\, b_{3,-E}
 \left(U D_\chi^c-\frac{m}{u}\bar U^c\bar D_\chi\right)+{\rm h.c.}
\]
The right term follows from \([A_2,\alpha_1]=E^\dagger\) and the \(\psi_2\) component of \(U^c\). Simply choosing one different label for all of \(D\) would make its overlap with the original \(UD\) return vanish.

**Opposite parities within the active \(E_8\).** Keep the same twist, take \(h_1=h,\ h_2=e_8\) in the \(W_0\) frame, and change the visible Cartan to \(\widetilde Q=((1/6)^6,1/2,1/2)\). The original seven-label charges in this frame are unchanged. Now \(A_2\) is even and \(C_2\) odd. Use instead
\[
 D_\chi=\cos\chi\,\psi_{2,A_1}+\sin\chi\,\psi_{3,A_2},\qquad
 D_\chi^c=\cos\chi\,\psi_{3,-C_1}-\sin\chi\,\psi_{2,-C_2}.
\]
The minus sign follows from \([G,C_2^\dagger]=-A_2^\dagger\). The root \(E=P_{h8}\) is odd. It commutes with \(G\) and has mass \(|t|\). Both \(a_{1,-E}\) and \(b_{1,-E}\) are physical. The superpotential gives \(-\sqrt2 g\sin\chi\) times
\(\Phi_{1,-E} U D_\chi^c+(m/u)\Phi_{1,E}\bar U^c\bar D_\chi\) per colour, up to phase. Its \(b_{1,-E}\) component gives the same chirality ratio \(-m/u\) as in the equal-parity construction. There is an additional physical real polarization here.

The lift needs care. In this frame \(W_0 V_{\rm eff}=((1/2)^3,0^3,-1/2,-1)\). Both \(\widetilde q=3\widetilde Q\) and \((\widetilde q+H_c)/3\) are in the active \(E_8\), where \(H_c=(1,1,-2)\) on each triplet. Their shift pairings are \(-3/2,-1/2\). The old-frame vector \(r=(4,-4,2{\bf1}_{\mathcal S})\) is orthogonal to the active kernel and has \(r\cdot V=5/2\), so adding \(3r\) to \(\widetilde q\) makes both pairings integral. This is a global charge with a right-moving addition. Alternatively a correction by three times an inactive central vector \(2\eta\), \(\eta=(1^8,-1)\) with the minus sign on the inactive \(-1/4\) site, gives the same shift pairing correction and changes inactive charges. The precise choice is physical input. On the active sector \(W_0^{-1}\widetilde Q=((-1/3)^6,0,0)\), so the up charge involves winding in the original coordinates. Every active root has \(|\widetilde Q|\le1\). This choice loses the original \(4/3\) sector.

**Common observable.** In both cases the projection of \(SD_\chi\) back to the original up channel and of \(UD_\chi\) to the original strange channel has a factor \(\cos\chi\). The original \(SU\) scalar channel has overlap \(\cos\chi\) on the selected \(D_\chi^c\) spinor. For the lepton channel \(M_E=|t|\) and \(r_{UD^c}=-m/u\). At \(mt\ne0\) this gives a strict subthreshold pole with the same nonzero analytic Gram determinant as in §3. For the indicated **imaginary polarizations only**, the normalized colour antitriplet \(\epsilon/\sqrt2\) and singlet \(\delta/\sqrt3\) probes give
\[
 R_{LL}(UD_\chi\to b_{1,-R})=g^2\cos^2\chi,\qquad
 R_{LL}(UD_\chi^c\to b_{-E})=3g^2\sin^2\chi .
\]
Their first strength plus one third of the second is \(g^2\). This eliminates a preparation angle, with \(g\) independently calibrated. The relation requires the same states, matching external polarizations and a common generator normalization. It is not an inclusive sum over all degenerate resonances. The extra labels, charge choice, residual gauge fields and preparation angle preclude identification with measured quarks and leptons.

## 6. The lighter return through the orthogonal gaugino

Instead of \(S\) of mass \(s\), use \(S_0=\lambda_{S_0}\) on the commuting root combination of §1. Fix \(t>0\) for the phase convention. Its positive mass partner is \(S_0^c=\psi_{3,-S_0}\), with mass \(t\), and its scalar \(b_{3,S_0}\) is physical. The real \(a_{3,S_0}\) is eaten. This is a short vector multiplet along the spectator Wilson direction. The two other Dirac species \(U,D\) are unchanged.

Now \([S_0,A_j]=+\alpha_i/\sqrt2\), \([S_0,\beta_i]=+C_j^\dagger/\sqrt2\), and \([\beta_i^\dagger,C_j^\dagger]=B'_k=(S_k-S_{0k})/\sqrt2\). The last bracket is essential. The right chirality of \(U\) contains \(\lambda_{-\beta}\) with coefficient \(t/u\). Consequently the crossed \(\bar U^c\bar D^c\) channel has a pole at \(t\) even though \(UD\) with both left polarizations couples to the odd root block.

At the indicated poles the gauge interactions include
\[
 -g\Phi_{2,\alpha}^*S_0D
 -g\Phi_{3,-C}^*S_0 U
 -g(t/u)\Phi_{3,C}^*U^c S_0^c
 +g(t/u)\Phi_{3,S_0}^* U^cD^c+{\rm h.c.}
\]
The two right fermions \(S_0^c,D^c\) both belong to \(\psi_3\) and have no corresponding scalar Yukawa. Strip a common row phase and \(g/\sqrt2\) per ordered colour. The amplitudes and their analytic spin traces including the coupling are

| Input | Polarization | \((c_L,c_R)/(g/\sqrt2)\) | Continued trace |
|---|---|---|---|
| \(S_0D\) | \(b_{2,-\alpha}\) | \((1,0)\) | \(0\) |
| \(S_0U\) | \(b_{3,C}\) | \((1,-t/u)\) | \(g^2m^2t^2/u^2\) |
| \(UD\) | \(b_{3,S_0}\) | \((0,t/u)\) | \(-g^2m^2t^2/u^2\) |

All three determinants of the analytic spin Gram matrix are \(-4m^2t^2\). The first trace vanishes since \(u^2=m^2+t^2\) and the vertex is purely chiral. It is not a zero spin-resolved amplitude. For instance its contraction with the opposite chirality spin projector gives the nonzero off-diagonal entry \(-2mt\) of the Gram matrix. All three are strictly subthreshold at \(mt\ne0\).

The reduced right residues of the second and third rows coincide. The left residues of the first and second rows coincide. The last right residue divided by \(g^2/2\) plus the \(U^c\) overlap probability on \(\psi_{2,\alpha}\) is unity. The light triangle thus trades return strength against the scalar partner projection in a fixed ratio. The light pole disappears from this \(UD\) channel when \(t\to0\).
