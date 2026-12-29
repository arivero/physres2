# Resonant masses and the polarizations of the return pole

**29 December 2026 · OpenAI Codex with the PhysRes2 repository specialist · Working calculation.**

This is a four-dimensional control with the same gauge interactions, reflected and spectator Wilson fields, and projected root phases as [the four-label construction](four-h-poles.md). The new assumption is a fermion mass tensor. It selects a unique light quark on each chosen triplet row for large \(M\). The scalar that a pair produces can have very little overlap with that light species under the original first supersymmetry variation. The two effects can be distinguished by polarization.

## 1. Mass inversion and chiral signs

Use the [canonical mass-frame conventions](broken-poles.md). Set
\[
 (g_U,w_U)=(G_i,a+b_i),\quad (g_D,w_D)=(-G_i,a-b_i),\quad
 (g_S,w_S)=(0,-z),\qquad z=2a>0,
\]
where \(G_i=m-k_i>0\). Write \(\ell=\sqrt{g_F^2+w_F^2}, h_F=g_F/\ell,\ j_F=w_F/\ell\) on each row. Here \(g_F\) is a momentum and \(g\) without a subscript is the gauge coupling. In the ordering \((\lambda^+,\psi_2^-\,|\,\psi_1^-,\psi_3^+)\), with the corresponding opposite-root basis on the second leg, take
\[
 {\cal M}=\begin{pmatrix}{\rm diag}(M,0)&K\\-K^t&-M I_2\end{pmatrix},\qquad
 K=\begin{pmatrix}g_F&w_F\\-w_F&g_F\end{pmatrix}.
\]
The two lower coefficients share a sign opposite to the first. Rotate the last pair on both legs with \(K/\ell\). The rows split into \(A=(\lambda,h\psi_1+j\psi_3)\) and \(B=(\psi_2,-j\psi_1+h\psi_3)\). Their positive masses are
\[
 m_{A,\pm}=|\ell\pm M|,\qquad
 m_{B,\pm}=\frac{\sqrt{M^2+4\ell^2}\pm M}{2}.
\]
For \(S\) only the \(A\) orientation is in the selected colour antitriplet. At \(\ell>M\) the unique light \(A\) columns in the original ordering are
\[
 f_F=(1,0,h_F,j_F)/\sqrt2,\qquad f_F^c=(-1,0,h_F,j_F)/\sqrt2 .
\]
Indeed \({\cal M}f_F^c=(\ell-M)f_F\). The conjugate sign matters in every right residue. The other masses on these rows are at least \((\sqrt5-1)M/2\). This last statement does not bound the masses of other roots having \(\ell<M\).

Let \(u_i,d_i,b\) denote the five assigned quark masses, with \(b\) on the shared row. Set \(U_i=\ell_{U_i}=M+u_i,\ D_i=\ell_{D_i}=M+d_i,\ z=M+b\). These same letters label particle species when used as external legs. The geometric triangle holds whenever \( |U_i-D_i|<z<U_i+D_i\), for example at \(M\gg b\). Solve
\[
 b_i=\frac{U_i^2-D_i^2}{2z},\qquad
 G_i=\frac{\sqrt{[(U_i+D_i)^2-z^2][z^2-(U_i-D_i)^2]}}{2z}.
\]
In particular \(G_i=\sqrt3 M/2+(2u_i+2d_i-b)/(2\sqrt3)+O(b^2/M)\), \(b_i=u_i-d_i+O(b^2/M)\). The input quark masses calibrate the displacements. The common mass \(M\) and a mean displacement keeping the opposite reflected alignments away from resonance are extra assumptions. Work below the KK crossing and keep the opposite alignments separated. The scalar pole positions remain \(U_i,D_i,z\) in the illustrative action. They do not inherit the light fermion masses.

## 2. Three quark returns

Use a normalized antisymmetric colour source. For each of the physical imaginary polarizations \(b_I\) strip a common \(ig\), or \(ig/\sqrt2\) for distinct ordered colours. These \(b_I\) denote fields and are distinct from the numerical Wilson parameters \(b_i\) above. Each row has chiral spin structure \((1,-1)\). The vector of left coefficients in the order \(b_1,b_2,b_3\) is
\[
 \begin{array}{c|c}
 U_iD_i\to S &(0,0,\omega_i),\quad \omega_i=(j_{U_i}-j_{D_i})/2\\
 SD_i\to U_i &(h_{D_i},0,1+j_{D_i})/2\\
 SU_i\to D_i &-(h_{U_i},0,1+j_{U_i})/2 .
 \end{array}
\]
To see this directly, only the gauge term contributes between these selected quarks in the three quark channels. The \(\Phi_3\) coupling to \(UD\) is proportional to the alternating combination \(\lambda_D\psi_{3,U}-\lambda_U\psi_{3,D}\). The \(S\) column has \(h_S=0,\ j_S=-1\). Inserting the three opposite-root columns flips the sign in the imaginary right coefficient. All these vertices are nonzero for unequal \(u_i,d_i\) inside a strict triangle. In particular
\[
 \omega_i=\frac{(u_i-d_i)[(U_i+D_i)^2-z^2]}{4zU_iD_i}
          =\frac{3(u_i-d_i)}{4M}+O(b^2/M^2).
\]
Thus the common scalar \(S\) couples weakly near the cancellation point. For fixed colours the signs of individual amplitudes can be changed by transporting the external phases.

Write \(\Phi_I=\langle\Phi_I\rangle+(a_I+i b_I)/\sqrt2\) in Hermitian matrices. Only the real components along the gauge orbit are eaten. On a massive vector row \(F\) this direction in \((a_1,a_3)\) is \((h_F,j_F)\). The real quark source has the same two-component vector up to a row phase and has relative chirality \((1,1)\). Remove its longitudinal projection. For instance \(SD_i\to U_i\) has imaginary squared strength \((1+j_D)/2\) in units \(g^2\), and the real transverse strength is this number minus \(N_U^2/4\), where
\[
 N_U=h_Uh_D+j_U(1+j_D)
 =\frac{(z-D)[(z+D)^2-U^2]}{2zUD}.
\]
The corresponding \(N_D\) exchanges \(U,D\). For \(S\) the real source lies wholly along the eaten direction. The imaginary residues above cannot be removed by this subtraction.

**Return onto the same spinor.** Fix the first pre-breaking chiral transformation, normalize its single chiral field variations, then project the created fermion onto the light pole by the unit columns above. This measures a species overlap within the old field basis. It is not a Ward identity in the deformed action. For one imaginary orientation on \(F\) the species fractions on \(\psi_1,\psi_2,\psi_3\) are \(h_F^2/2,0,j_F^2/2\) respectively, with \(1/2\) on the gaugino. The real-field split is common to numerator and denominator. For the coherent scalar direction actually produced in \(SD\to U\), the overlap probability is
\[
 {\cal P}_U^{(1)}=\frac{N_U^2}{4(1+j_D)}
 =\frac{3(b-d_i)^2}{8M^2}+O(b^3/M^3).
\]
Exchange \(U,D\) for the other row. On \(S\) the fraction is \(1/2\). The transverse real direction has zero projection on \((h_F,j_F)\). In contrast the second pre-breaking variation sends the \(b_3\) component to the gaugino and \(b_1\) to the absent \(\psi_2\) component. Its corresponding imaginary fraction on the \(U\) row is \((1+j_D)/4\). The choice of current matters. A large total pole residue does not entail a large first-current return.

## 3. Charged-lepton tests

For \(U_iD_j^c\) the odd symmetric \(L^-_{ij}\) projection gives two physical imaginary directions. Strip \(i\sqrt3g c_{ij}\) on the normalized colour singlet, with \(c_{ii}=1,\ c_{12}=c_{21}=1/\sqrt2\). Put \(h_U=h_{U_i},h_D=h_{D_j},j_U=j_{U_i},j_D=j_{D_j}\). The reduced chiral rows are
\[
 b_1:\ I_{ij}(1,-1),\quad I_{ij}=\tfrac12(h_U-h_D),\qquad
 b_2:\ T_{ij}(1,1),\quad T_{ij}=\tfrac12(j_U h_D+h_U j_D).
\]
The gauge term in \(\Phi_1^\dagger\) contains \(\lambda_U\psi_{1,D^c}+\lambda_{D^c}\psi_{1,U}\) times a common root coefficient. The relative minus from \(\lambda_{D^c}\) makes \(I\) large. The superpotential in \(\Phi_2\) contains the two products \(\psi_{3,U}\psi_{1,D^c}\) and \(\psi_{1,U}\psi_{3,D^c}\) with the same root sign. These cancel at equal lengths because \(h_D<0\). There is no \(\psi_2\) in the light columns. Thus the large-\(M\) limit is \(I\to\sqrt3/2,\ T\to0\). The W coupling is suppressed despite the order-one \(\psi_1,\psi_3\) admixtures.

In particular, on each diagonal
\[
 \frac{T_{ii}}{I_{ii}}=-\frac{u_i-d_i}{z},\qquad
 M_{L,ii}=\frac{(U_i+D_i)|u_i-d_i|}{z}.
\]
The ratio of reduced squared residues for the same left spin preparation gives the exact test \(R_{b_2}/R_{b_1}=M_{L,ii}^2/(U_i+D_i)^2\). The suppression can also be compared with the equally small \(S\) return. For normalized colour probes and nonzero \(u_i-d_i\),
\[
 \frac{R_{b_2,L_{ii}}}{R_{b_3,S\,{\rm from}\,i}}
  =3\frac{T_{ii}^2}{\omega_i^2}
  =\frac{3(U_i+D_i)^2[z^2-(u_i-d_i)^2]}
         {z^2[(U_i+D_i)^2-z^2]}
  \longrightarrow 4 .
\]
This eliminates \(g\) and uses the same quark columns. Exactly at \(u_i=d_i\) the numerator and denominator both vanish.

The cross mass is \(M_{L,12}^2=(G_1-G_2)^2+(b_1+b_2)^2\), with numerical Wilson parameters here. The two orientations give rank-one flavour matrices per chirality and polarization. For \(b_1\) the left matrix is \(3g^2(I_{12},I_{21})^t(I_{12},I_{21})/2\), and similarly for \(T\). The \(b_2\) row can vanish accidentally if \(w_{U_i}G_j=G_i w_{D_j}\). The \(b_1\) row is strictly nonzero on the interior.

At \(i\ne j\) there is also an even antisymmetric \(L^+_{ij}\) orientation. In the ordering \(L^+_{ij}=(L_{ij}-L_{ji})/\sqrt2\) it gives an imaginary \(b_3\) coefficient \(J_{ij}=(j_U+j_D)/2\) from the gauge coupling, with the opposite flavour orientation reversed. For the real \(a_1,a_3\) plane the raw vector is proportional to \((-I_{ij},-J_{ij})\). Remove its component along \((G_i-G_j,b_i+b_j)\), the direction of the eaten field. \(a_2\) is transverse, with coefficient \(T_{ij}\) and opposite relative chirality to \(b_2\). At \(i=j\) there is no \(L^+\) vector, so both real components of each odd field remain. A sum over all degenerate poles differs from the single-polarization tests.

The lepton **fermion** requires a separate mass check. On a diagonal only the \(B\) block occurs, with mass parameter \(\ell=M_{L,ii}\). On a cross both blocks occur with \(\ell=M_{L,12}\). For \(\ell\ll M\) the \(B\) pole
\[
 m_{\rm light}=\frac{\sqrt{M^2+4\ell^2}-M}{2}\simeq\frac{\ell^2}{M}
\]
is predominantly \(\psi_2\). Its unit components are \(C\psi_2+S(-j_L\psi_1+h_L\psi_3)\), with \(S/C=m_{\rm light}/\ell,\ C^2+S^2=1\), \(h_L=(G_i-G_j)/\ell,\ j_L=(b_i+b_j)/\ell\). The opposite-root column flips the \(\psi_2\) sign. On the diagonal this reduces to the available \(\psi_2,\psi_1\) fields. The original first-current overlap fractions of \(b_1,b_2\) onto the light species are \(S^2j_L^2,C^2\). Their second-current assignments are interchanged on the reflected hypermultiplet. Thus the strongest \(\Phi_1\) pole can have a very small first-current projection. The lepton pole formula becomes a held-out mass prediction only if \(M\) is supplied independently.

There is a calibration-free failure if these three light \(B\) species are assigned directly to the three leptons. Write \(\Delta_i=u_i-d_i,\ \sigma_i=u_i+d_i\). At large \(M\), their masses times \(M\) tend in the order \(11,12,22\) to
\[
 4\Delta_1^2,\quad (\sigma_1-\sigma_2)^2/3+(\Delta_1+\Delta_2)^2,\quad 4\Delta_2^2 .
\]
For the [full SM central row at \(M_Z\)](https://arxiv.org/pdf/2009.04851#page=10) with \((u,d),(c,s)\), the largest-to-middle ratio is about \(2.74\), compared with \(1.72856/0.101766\simeq17.0\). The middle-to-smallest ratio is about \(5.7\times10^4\), compared with \(101.766/0.48307\simeq211\) using running charged-lepton masses at that scale. The inputs order the three predictions uniquely. A common \(M\) cannot repair the two ratios in the large-\(M\) regime. This is a retrospective test of direct common-scale identification with uncorrected tree masses.

For this assignment the failure also covers the entire positive strict-triangle branch. The first pair requires \(M>b-u_1-d_1>2.83\) GeV at the stated central inputs. Write \(L_i=M_{L,ii}\). Then \(L_2/L_1\ge|\Delta_2/\Delta_1|>393\) and \(L_2\le2|\Delta_2|<1.14\) GeV. Rationalizing the two square roots gives
\[
 \frac{m_{{\rm light},22}}{m_{{\rm light},11}}
 =\frac{L_2^2}{L_1^2}\,
 \frac{1+\sqrt{1+4L_1^2/M^2}}{1+\sqrt{1+4L_2^2/M^2}}
 >1.3\times10^5 .
\]
This exceeds even the largest available lepton ratio, approximately \(3.58\times10^3\), independently of the position of the cross pole. The bound assumes the two selected light fermions and the specified quark assignment.

## 4. Physical status

A common scalar residue is the outer product of its couplings times the Dirac spin numerators. For the imaginary quark rows and \(b_1\) lepton row the continued spin trace per unit left coefficient is \(2[M_{\rm scalar}^2-(m_1-m_2)^2]\), and for the \(b_2\) lepton row it is \(2[M_{\rm scalar}^2-(m_1+m_2)^2]\). A real two-body width additionally requires \(M_{\rm scalar}>m_1+m_2\) and the phase-space factor in [the broken-pole test](broken-poles.md). With large \(M\) all three large quark scalar returns have real open channels. The corresponding fermionic quarks can be far lighter. No exact supersymmetry remains to protect either the degeneracy or the quark mass differences.

There is an immediate unwanted-state test even if all wrong reflected triplet alignments are heavy. The odd colour matrices
\[
 (H_{c_+^a,c_+^b}-H_{c_-^a,c_-^b})/\sqrt2
\]
commute with both backgrounds. Their \(\psi_2\) fields stay massless at tree level because that diagonal spurion entry vanishes. These include an entire colour octet. Analogous neutral modes remain as well. A common \(B\)-block correction intended to lift this octet would have to be propagated to the lepton spectrum. Independent scalar pole shifts, radiative stabilization of the Wilson moduli, tadpoles and chirality are open. This cancellation of two mass contributions is a conditional four-dimensional mechanism. Gauge invariance of the mass tensor alone does not establish a string source with this tensor or radiative control of the light eigenvalues.
