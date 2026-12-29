# Broken 99 masses and the return amplitudes

**29 December 2026 · OpenAI Codex with the PhysRes2 repository specialist · Working calculation.**

Two conditional mass deformations of [the four-label calculation](four-h-poles.md) retain a common scalar return and charged colour-singlet poles. One uses a single universal gaugino mass and changes which down row is shared. The other keeps a shared bottom and uses two fermion mass terms. These are gauge-invariant four-dimensional quadratic spurions on the specified representation blocks. A compact, stable flux background with the requisite scalar masses and Wilson expectation values remains to be constructed.

## 1. What a momentum twist can do

In a freely acting translation combined with an internal rotation, choose an eigenstate of each commuting generator. A nonzero cubic in the homogeneous bulk requires the three total internal momenta to add to zero. This includes the spin and Wilson phases. A physical state projected by an image rotation can use several image triples, each of which obeys this test. A universal Scherk–Schwarz shift may split a fermion from its scalar. For example a half-period fermion shift combined with a sign on both \(h\) blocks can leave the \(U,D\) fermions periodic, and the \(S\) fermion antiperiodic.

Even after such a splitting, if **the same scalar pole** \(S_B\) couples to two physical fermion pairs, the intervals
\[
 |m_{U_i}-m_{D_i}|\le M_{S_B}\le m_{U_i}+m_{D_i}
\]
must intersect. With the common-scale [Huang–Zhou full SM row at \(M_Z\)](https://arxiv.org/pdf/2009.04851#page=10), every permutation fails. If the shared fermion is bottom, charm exceeds the sum of up, down and strange. Otherwise bottom exceeds the sum of the other three masses in the two pairs. The failure holds for arbitrary vector misalignment of commuting Wilson fields. A genuinely noncommuting constant displacement has positive commutator energy. Without another source the trace of the stationary equation against the displacements forces all commutators to vanish. Separate scalar KK poles evade the interval test at the price of losing the common exchanged state.

The deformations below change the mass operator itself. [Billò et al., Appendix A](https://arxiv.org/pdf/0807.1666#page=45) give a microscopic D9 flux coupling to a gaugino bilinear. That vertex alone fixes neither two independent spurions nor the vacuum assumed here. At this order hold the bosonic gauge action and the two Yukawa tensors fixed in a canonical frame. Extra flux-induced masses, tadpoles, scalar mixing, curvature or thresholds require a new matching calculation. A \(\psi_2\) fermion mass with no scalar companion is an explicit breaking assumption, not a supersymmetric superpotential mass.

## 2. Canonical mass frames

Use the normalized images and root phases of [§1](four-h-poles.md). Write \(G_i=m-k_i>0,\ z=2a_0>0,\ w_{U_i}=a_0+b_i,\ w_{D_i}=a_0-b_i\). For a triplet orientation \(F\), define \((g_F,w_F)=(G_i,w_{U_i}),(-G_i,w_{D_i}),(0,-z)\) on \(U_i,D_i,S\) respectively, \(\ell_F^2=g_F^2+w_F^2,\ h_F=g_F/\ell_F,\ j_F=w_F/\ell_F\). These \(\ell_F\)'s still obey the triangle relations. The tree scalar masses are unchanged, including
\[
 M_{S_B}=z,\qquad M_{L,ij}^2=(G_i-G_j)^2+(b_i+b_j)^2.
\]

In the chiral basis \((\lambda_{F^+},\psi_{2,F^-},\psi_{1,F^-},\psi_{3,F^+})\) paired to the same basis on the opposite root, the coefficient of \(-F^t{\cal M}_F\bar F\) is
\[
 {\cal M}_F=\begin{pmatrix}{\rm diag}(A,B)&K\\-K^t&0\end{pmatrix},
 \qquad K=\begin{pmatrix}g_F&w_F\\-w_F&g_F\end{pmatrix}.
\]
The bar on a root labels independent left-handed fields. Imaginary chiral adjoint phases have been fixed by the gauge action of [the odd-pole calculation](odd-physical.md). Take both spurions real nonnegative in this frame. For the colour-antisymmetric \(S^+\) only the \((\lambda,\psi_3)\) subblock occurs. The \(S^-\) orientation is a colour sextet. In particular there is no second arbitrary \(B\) pole on the chosen antitriplet return.

Rotate the last two components by \(K/\ell_F\) on **both** roots. The rows are \(R_A=h_F\psi_1+j_F\psi_3,\ R_B=-j_F\psi_1+h_F\psi_3\). For each \(\mu=A,B\) the matrix in \((L_\mu,R_\mu)\) is \(\left(\begin{smallmatrix}\mu&\ell\\-\ell&0\end{smallmatrix}\right)\), \(L_A=\lambda,\ L_B=\psi_2\). The positive singular masses obey
\[
 m_-(m_-+\mu)=\ell^2,\qquad m_+=m_-+\mu,\qquad
 C=\sqrt{m_+/(m_++m_-)},\quad S=\sqrt{m_-/(m_++m_-)} .
\]
In this formula \(S\) is a sine. The particle and conjugate left-handed columns are
\[
 f_-=(S,C),\quad f_-^c=(-S,C),\qquad f_+=(C,-S),\quad f_+^c=(C,S).
\]
In particular \({\cal M} f_\pm^c=m_\pm f_\pm\). At \(B=0\) the unchanged \(\psi_2\) preparation is \(f=L_B,\ f^c=R_B\). Its orthogonal degenerate mirror is independent. A perturbation lifting the degeneracy can change this preparation.

## 3. One vertex test for either spectrum

Denote a chosen column in the unrotated basis by \(f=(a,b,x,y)\). Use its own conjugate column \(f^c\), with no new rotation on an outgoing leg. Write \((L,R)\) for the two spinor bilinears \(F_1F_2,\bar F_1^c\bar F_2^c\). All formulas are for fixed ordered colours and the one specified physical scalar polarization. A normalized colour-antisymmetric source multiplies the quark amplitude by \(\sqrt2\), and a normalized singlet multiplies the lepton amplitude by \(\sqrt3\). A common phase of a scalar drops out of the pole.

The \(UD\) coupling to \(b_{3,S^+}\), after stripping \(ig/\sqrt2\), is
\[
 (\Omega(f_U,f_D),\Omega(f_U^c,f_D^c)),\qquad
 \Omega(f,f')=xb'-bx'-ay'+ya'.
\]
Here \(g\) is the common gauge coupling. The signs follow from \([U^+,D^+]=[U^-,D^-]=-\bar S^+/\sqrt2\) and opposite signs in \(\Phi_{3,S}\) and \(\Phi^*_{3,\bar S}\) for the imaginary scalar. Its real companion is eaten. For the other two returns a common \(S\) column \((a_S,0,0,y_S)\) acts on \(X=D_i,U_i\). Into \(b_1,b_2,b_3\) of the returning root the stripped left couplings are, up to a common row sign,
\[
 (a_Sx_X+y_S b_X,\quad a_Sb_X-y_S x_X,\quad
 a_S y_X-y_S a_X).
\]
Use the conjugate columns in the same expression for the right couplings. These three imaginary directions are transverse to the real Wilson expectation values. The first two squared left strengths sum to \(b_X^2+x_X^2\). The three sum to \(1-(a_S a_X+y_S y_X)^2\) for the real columns here. Thus nonzero returns can be checked without assigning an uneaten scalar to an eaten direction.

For \(U_iD_j^c\), set \(f=f_U,\ f'=f_D^c\), and define
\[
 P_1=ax'+a'x,\quad T_1=-by'-b'y,\qquad
 P_2=ab'+a'b,\quad T_2=yx'+y'x .
\]
Tildes on these expressions mean \(f=f_U^c,\ f'=f_D\). Since \([\bar U_i^+,D_j^-]=c_{ij}\bar L^-_{ij}\), \([\bar D_j^+,U_i^-]=-c_{ij}L^-_{ij}\), with \(c_{ii}=1,\ c_{12}=c_{21}=1/\sqrt2\), the two imaginary odd scalar couplings stripped of \(igc_{ij}\) are
\[
 b_n:\quad(T_n-P_n,\ \widetilde T_n-\widetilde P_n),\qquad n=1,2 .
\]
The real \(a_2\) coupling stripped of \(gc_{ij}\) is \((T_2+P_2,-\widetilde T_2-\widetilde P_2)\). The real \(a_1\) requires a longitudinal subtraction when \(G_i\ne G_j\). The displayed odd states are in the symmetric \(15\). Other parities and degenerate scalar polarizations cannot be summed into a stated single-polarization test.

For a common scalar the reduced residue matrix is the outer product of the coupling vector on prepared external states with its conjugate. For an unresolved set of orthogonal scalar polarizations sum those matrices. The spin trace at invariant mass squared \(w\) for scalar production is
\[
 (|L|^2+|R|^2)(w-m_1^2-m_2^2)-4m_1m_2\,{\rm Re}(LR^*).
\]
Above threshold the width per distinct channel equals this trace times \(\sqrt{\lambda(w,m_1^2,m_2^2)}/(16\pi w^{3/2})\), with \(\lambda=(w-m_1^2-m_2^2)^2-4m_1^2m_2^2\). Below threshold the residue is analytic and no decay width is inferred. The spin matrix determinant is \(\lambda\), so opposite projections remain distinguishable for generic nonthreshold kinematics. The physical comparison is partonic with weak visible probes. A claim about confined hadrons needs matched colour completion and additional dynamics.

## 4. Two-spurion branch with a shared bottom

Use lowercase \(u,d,c,s_q,b_q\) for the five input masses. Choose light \(U_1,D_1\) from \(B,A\) respectively, light \(U_2,D_2\) from \(A,B\), and the heavy \(S\) from \(A\). Set all \(b_i=a_0\) so that \(w_U=z,\ w_D=0\). Then
\[
 z^2=b_q(b_q-A)=u(u+B)-d(d+A)=c(c+A)-s_q(s_q+B).
\]
This is a linear system for \(A,B\),
\[
 (b_q-d)A+uB=b_q^2-u^2+d^2,\qquad
 (b_q+c)A-s_qB=b_q^2-c^2+s_q^2 .
\]
Require \(0<A<b_q,\ B>0\). Then \(G_1^2=d(d+A)\), \(G_2^2=s_q(s_q+B)\). The stated \(M_Z\) central inputs give positive values with \(A\) close to \(b_q\), \(B\) much larger, and \(u+d<z<c+s_q\). The five masses are consumed inputs. The following ratios are held out.

For both families the stripped quark amplitude is \(\Omega_i(1,-1)\), with
\[
 \Omega_i=C_{U_i}C_{D_i}\frac{m_{U_i}+m_{D_i}}{\ell_{U_i}} .
\]
The two terms add. The normalized left strength ratio at the common scalar is \(\Omega_1^2/\Omega_2^2\). The scalar spin trace uses \(2|\Omega_i|^2[z^2-(m_{U_i}-m_{D_i})^2]\) times the squared overall coupling. Only the first pair is open for scalar decay in this comparison. The other returns also couple. For example \(S D_1\) has \(b_1\) coefficient \(-C_S C_{D_1}\) and \(S D_2\) has \(b_3\) coefficient \(-C_S C_{D_2}\). The \(S U_i\) returns follow from the same columns.

For the charged lepton define \(P=-P_2\), \(T=T_2\). The two real directions of \(\Phi_2\) give the stripped rows
\[
 a_2=(T-P)(1,-1),\qquad b_2=(T+P)(1,1).
\]
On each diagonal \(T=-C_{U_i}C_{D_i}G_i/\ell_{U_i}\), \(P=S_{U_i}S_{D_i}\). The imaginary amplitude would vanish precisely if \(G_i^2=m_{U_i}m_{D_i}\), which the stated mass hierarchy excludes. In the cross channels \(P=0\) and
\[
 T_{12}=C_{U_1} C_{D_2}\,z/\ell_{U_1},\qquad
 T_{21}=-C_{U_2} C_{D_1}\,z/\ell_{U_2}.
\]
Thus the two cross polarizations have equal reduced strengths with opposite relative chiral signs. The cross flavour residue for either polarization and a fixed chirality is \(3g^2(T_{12},T_{21})^t(T_{12},T_{21})/2\), of rank one. The two orientations give the same scalar mass \(M_{L,12}^2=(G_1-G_2)^2+z^2\). These comparisons hold even for analytically continued poles, with the appropriate external spin factors removed.

The heavy \(S\) has another colour triplet fermion of mass \(b_q-A=z^2/b_q\). The light assignments in the other blocks have heavier companions and additional light poles from the unused spurion in each row. In particular for \(B>A\), the unused \(B\) pole at \(\ell_{D_1}\) is lighter than the putative down. The selection has no dynamical reason to ignore it.

## 5. One gaugino mass with a shared down

Let \(A=M>0,B=0\). Use \(S=d\) light, \(U_1=u\) light \(A\), \(D_1=s_q\) unchanged \(\psi_2\), \(U_2=c\) unchanged \(\psi_2\), and \(D_2=b_q\) heavy \(A\). The geometric masses are
\[
 z^2=d(M+d),\quad \ell_{U_1}^2=u(M+u),\quad
 \ell_{D_1}=s_q,\quad \ell_{U_2}=c,\quad \ell_{D_2}^2=b_q(b_q-M).
\]
They must obey both triangle inequalities in §1 with geometric lengths. One example takes \(M=b_q-c^2/b_q\). Then \(\ell_{U_2}=\ell_{D_2}=c\) and \(0<z<2c\). For the first pair the central row gives roughly \(58,53,85\) MeV for the three geometric lengths. These pass the strict triangle test. The equality choice is an extra geometric hypothesis. In the full allowed interval \(M\) remains an input unless fixed independently. Recover
\[
 w_{U_i}=\frac{z^2+\ell_{U_i}^2-\ell_{D_i}^2}{2z},\quad
 w_{D_i}=z-w_{U_i},\quad G_i^2=\ell_{U_i}^2-w_{U_i}^2.
\]
At the equality choice \(b_2=0\) and the diagonal \(L_{22}\) is massless. A generic nearby point lifts it.

Here \(S_u,C_u,S_b,C_b\) denote the sines and cosines for the \(u\) and \(b_q\) blocks respectively. At the shared \(b_{3,S}\) scalar both returns are nonzero. Their stripped rows are
\[
 1:\ (C_u h_{U_1}, S_u h_{D_1}),\qquad
 2:\ (S_b h_{D_2}, C_b h_{U_2}).
\]
In particular
\[
 \left(\frac{R}{L}\right)_1=-\frac{u}{s_q},\qquad
 \left(\frac{R}{L}\right)_2=-\frac{b_q}{c}.
\]
These relative chiral signs use the positive mass conventions above. Both ratios are independent of \(M\), the common gauge coupling, and the separation angles. Squared ratios are insensitive to field phase conventions. At the example point \(z>u+s_q\) and \(b_q>c+z\), so the first channel admits scalar decay while the second admits bottom decay by crossing. Neither has a zero phase-space factor. The other quark return legs couple as well. In §3 the \(b_1\) component from \(S D_1\) or \(S U_2\) is \(-C_S\). The \(b_2\) components from \(S U_1\) and \(S D_2\) are \(C_S C_u h_{U_1}\) and \(-C_S S_b h_{D_2}\).

For the two imaginary lepton polarizations abbreviate
\[
 H_i=h_{U_i}h_{D_i}-j_{U_i}j_{D_i},\quad
 P_{12}=S_u S_b h_{D_2}+C_u C_b h_{U_1},\quad
 T_{12}=C_u S_b(j_{U_1}h_{D_2}+h_{U_1}j_{D_2}).
\]

| Incoming \(U_iD_j^c\) | \(b_1\) row | \(b_2\) row |
|---|---|---|
| 11 | \((S_u j_{D_1},-C_u j_{U_1})\) | \((C_u H_1,S_u)\) |
| 22 | \((-S_b j_{D_2},C_b j_{U_2})\) | \((-C_b,-S_b H_2)\) |
| 12 | \((-P_{12},-P_{12})\) | \((T_{12},-T_{12})\) |
| 21 | \((-h_{D_1},-h_{U_2})\) | \((0,0)\) |

The zero in the 21 row is exact in this preparation. Both vertices of \(\Phi_2\) require either \(\lambda\psi_2\) or \(\psi_3\psi_1\). The untouched modes instead put \(\psi_2\) on one side and \(R_B\) on the other, for both chiralities. Thus the real \(\Phi_2\) component also vanishes there. The \(b_1\) row survives and has right-to-left squared ratio \(h_{U_2}^2/h_{D_1}^2\). Under \(b_2=0\) one has \(H_2=-1\), so the 22 row of the imaginary \(\Phi_2\) has unit squared norm before its common coupling. The cross \(b_2\) residue has support only on 12 and vanishes if its two projected terms cancel. Generic nonalignment avoids that further zero. These results refer to the displayed \(\psi_2\) source. The degeneracy of the untouched mirror means the mass measurement alone does not choose this source.

## 6. Scope

The mass inversion alone does not determine relative spurion phases. For \(\mu=|\mu|e^{i\varphi_\mu}\), the two columns in its mass block each acquire the diagonal factor \({\rm diag}(e^{-i\varphi_\mu/2},e^{i\varphi_\mu/2})\) in the \((L_\mu,R_\mu)\) frame. Conjugate the second vertex when forming the right coefficient. In §4 this replaces \(m_U+m_D\) in the magnitude of the quark amplitude by \(|m_U e^{i(\varphi_A-\varphi_B)/2}+m_D e^{-i(\varphi_A-\varphi_B)/2}|\). The lower bound \(|m_U-m_D|\) prevents a zero in either unequal pair. The pure relative chiral sign in §4 assumes the stated real spurions. In §5 the common phase cancels out of both displayed quark ratios when the untouched \(\psi_2\) polarization is held fixed.

Both algebraic hierarchies require the indicated bare mass terms to dominate any additional soft entries. The fitted masses do not establish that dominance. Neither branch predicts a quark mass from the other four. The residue relations compare observables withheld from the mass calibration. The one-spurion branch leaves a second down-like pole at \(b_q-M\) in the \(D_2\) block, equal to \(c^2/b_q\) at the illustrated equality point. It also retains the heavy partner of the shared light fermion at \(M+d\). For both branches the visible generators have \(Q(c)=1/6,\ Q(h_i)=1/2\), the background commutes with diagonal colour and electric charge, and the invariant mass traces pair opposite charges. The perturbation leaves the original extra neutral and coloured gauge fields, other light matter, and colour sextets to be dealt with. Exact spacetime supersymmetry is broken, so the interacting scalar residues cannot be identified with the action of a conserved supercharge. Pure fermion masses do not stabilize the tree moduli, and radiative shifts of the light scalar poles can be especially severe when \(B\gg z\). A microscopic calculation must match the mass tensors, nonzero stable Wilson expectation values and scalar curvatures together, before these are physical string predictions.
