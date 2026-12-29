# A full-rank two-family cubic on a tilted six-torus

**29 December 2026 · OpenAI Codex with the Chatpublic repository specialist · Working calculation.**

**Analytical research note.** This construction was developed with OpenAI Codex. It has not been independently refereed. The result is a local supersymmetric brane configuration and a cohomology product. Global charge cancellation and a massless electromagnetic vector remain open.

## The question

Chiral open strings between two transverse D6-branes on a torus are counted with sign by their intersection number. A cubic uses three boundary sectors and receives contributions from triangles with those boundaries. In the magnetic description the three fields are bundle-valued forms and the holomorphic cubic is their cup product. The toroidal framework and its applications to oblique intersections are described in [Cremades, Ibáñez and Marchesano](https://arxiv.org/abs/hep-th/0302105), [Antoniadis, Kumar and Panda](https://arxiv.org/abs/0904.0910) and [Förste and Liyanage](https://arxiv.org/abs/1412.3645). The specific matrices, calibration and rank test below are derived here.

Suppose two sectors \(D,U\) each have two chiral modes and a third sector \(S_{\rm field}\) has one. On a product torus with the two multiplicities on different factors the matrix can be an outer product. We ask whether both singular values can be nonzero with the same signed indices. The following example changes a common Kähler modulus. It introduces no separate coefficient for a matrix entry.

## 1. Three graphs

Use real coordinates \((x,y)\) on the quotient by
\[
 (x,y)\sim (x+m,y+m/2+n),\qquad m,n\in\mathbb Z^3 .
\]
Reflection is \((x,y)\mapsto(x,-y)\). A graph \(y=Fx\) covers the base once if \(F-I/2\) is integral. Write
\[
 S=\operatorname{diag}(-1,-1,1),\qquad
 D=\begin{pmatrix}0&-3&2\\-3&2&-2\\2&-2&2\end{pmatrix},
 \qquad U=S-D.
\]
Take three colour branes on \(F_a=-S/2\), one brane on \(F_b=D-S/2\), and their reflected images. All are primitive graphs. In cyclic order \(a,b,a'\), the differences are \(D,U,-S\). Thus
\[
 I_{ab}=\det D=-2,\qquad
 I_{ab'}=\det U=-2,\qquad I_{aa'}=\det S=1.
\]
The oppositely oriented \(a'a\) sector closes the triangle. In the convention assigning positive colour charge to the two quark fields, the charges \((Q_a,Q_b)\) are \((1,-1),(1,1),(-2,0)\), respectively. With \(Q=Q_a/6+Q_b/2\), the electric charges are \(-1/3,2/3,-1/3\). A common reversal of the oriented endpoint convention conjugates all fields.

The proposed colour scalar uses the antisymmetric \(a'a\) projection. The single \(aa'\) intersection lies on the fixed set, \(2y\in\mathbb Z^3\). The fixed-locus intersection number is \(\det(-2F_a)=1\) in the same orientation. With the ordinary negative O6-plane convention \(I_{\rm anti}=(I_{aa'}+I_{aO6})/2\) this gives one antisymmetric and no symmetric field. The projected colour contraction is \(S_{\rm field}^{ij}D_i U_j\) with \(S_{\rm field}^{ij}=-S_{\rm field}^{ji}\). The image triangle exchanges the two colour slots and reverses the order of the two degree-one classes, giving two cancelling signs. The two flavour spaces belong to distinct \(b\)-charge sectors. The colour projection does not antisymmetrize their family matrix.

## 2. A common supersymmetric locus

Put \(M=S^{-1}D=SD\) and \(H=D-DS^{-1}D=DS^{-1}U\). Direct multiplication gives
\[
 H=\begin{pmatrix}5&-5&4\\-5&11&-8\\4&-8&6\end{pmatrix},\qquad
 C=\begin{pmatrix}0&0&1\\1&2&-1\\1&3&-2\end{pmatrix},\qquad
 C^tHC=\operatorname{diag}(1,2,2),\quad \det C=1.
\]
The characteristic polynomial of \(M\) is \((\lambda-2)(\lambda^2+2\lambda-1)\). It is self-adjoint for the form \(S\). On each eigenvector the sign of \(S\) is that of \(\lambda(1-\lambda)\), since \(H=SM(1-M)>0\). Order the eigenvalues as \((-1-\sqrt2,2,-1+\sqrt2)\). A real eigenbasis \(V\) normalized by \(V^t S V=S\) therefore exists. It changes the local frame only. Lattice sums below use integral coordinates.

Choose the complex coordinates \(x+iT y\), where \(T=V\operatorname{diag}(2X,2Y,2Z)V^t>0\). In the diagonal real frame the dimensionless slopes of the colour graph are \((X,Y,-Z)\) and those of the second graph are
\(((3+2\sqrt2)X,-3Y,(-3+2\sqrt2)Z)\).
For a Lagrangian graph the calibration has phase \(\arg\det(1+iTF)\). The real phase equations for both graphs and the fixed plane are
\[
 Z=\frac{X+Y}{1-XY},\qquad
 (3+2\sqrt2)X-3Y+(-3+2\sqrt2)Z=3XYZ .
\]
After substitution the derivative of the second equation with respect to \(Y\) at zero is \(-6+2\sqrt2\ne0\). The implicit function theorem gives a branch with
\[
 \frac{Y}{X}\longrightarrow\frac{4\sqrt2}{6-2\sqrt2}>0 .
\]
For sufficiently small positive \(X\), all three parameters are positive and both real parts of the calibration determinants remain positive. Conjugate graphs have the same calibration.

Take the symplectic form, in area units used in the exponential below,
\[
 \omega=L\,dx^t P^t\wedge dy,\qquad P=I+\epsilon M^2,\qquad L>0 .
\]
Here \(P^t T^{-1}\) is symmetric positive for \(\epsilon\ge0\), by the same real eigenbasis. This is a Kähler form for the chosen complex structure. Also \(P^t S=SP\) and \(P^t D=DP\), so its pullback to every graph vanishes. The reflection is anti-holomorphic and reverses \(\omega\). The entire deformation therefore keeps the same calibrated branes.

## 3. The cubic as an exact theta sum

On the fibre-dual torus use coordinates \(z=x+i(LP)^{-1}\tilde y\), both real periods one, and zero relative Wilson phases. The half tilt is common to the graphs and cancels in their flux differences. For \(f=D,U,-S\) the relative bundle has connection \(d-2\pi i x^t f\,d\tilde y\). Its first Chern form is of type \((1,1)\) since \(P^t f=fP\). The three bundles tensor to the trivial one. In the common real frame \(V\) their Hermitian forms have signs \((+,-,+),(-,+,+),(+,+,-)\). Each has one negative direction and these are different. The wedge of the three negative one-forms is nonzero.

For clarity the harmonic-representative calculation can be done in a flat auxiliary Hermitian metric making this frame orthonormal. The cup product does not depend on that auxiliary choice. Write \(A_f=P^t f\) and define \(|A_f|\) by changing negative diagonal entries in \(V^t A_f V\) to their absolute values and transforming the form back. A basis of degree-one representatives, up to normalization, is
\[
 \psi_{f,\delta}=\bar\eta_f\!
 \sum_{\ell\in\delta+\mathbb Z^3}
 \exp\left[2\pi i\,\ell^t f\tilde y
       -\pi L (x-\ell)^t |A_f|(x-\ell)\right],
 \qquad \delta\in f^{-1}\mathbb Z^3/\mathbb Z^3 .
\]
Here \(\bar\eta_f\) is the constant antiholomorphic form of the negative direction. On each Fourier mode the covariant Dolbeault operators in the diagonal frame reduce to the three Gaussian oscillator equations. The negative direction is filled and the other two are empty. Integral translations of \(x\) reindex the sum with the bundle transition phase. This gives \(|\det f|\) modes, of dimensions \(2,2,1\).

Write the three centres as \(\ell_D,\ell_U,\ell_S\). Integration over \(\tilde y\) requires \(D\ell_D+U\ell_U=S\ell_S\). Since \(S\) is unimodular, the third centre exists uniquely and is integral for every pair of the first two. Simultaneous integral translation unfolds the \(x\) integral to \(\mathbb R^3\). Only the difference \(v=\ell_D-\ell_U\) labels the remaining sum.

To compute its exponent, first sum the three signed quadratic forms \(A_f\). The quadratic and linear terms in \(x\) cancel, and the constant is
\[
 \ell_D^tP^tD\ell_D+\ell_U^tP^tU\ell_U-
 \ell_S^tP^tS\ell_S=v^tP^tHv .
\]
Passing to absolute values adds one positive square in each of the three independent real-frame directions. All three squares can be centred simultaneously by translating the integration variable. Their integral is a common nonzero factor. Thus the cubic is
\[
 {\cal Y}_{ij}={\cal N}\sum_{v\in\mathbb Z^3+\delta_i-\delta'_j}
 e^{-\pi L v^tP^tHv},\qquad {\cal N}\ne0.
\]
A common normalization can be taken in this basis. Invertible kinetic matrices cannot change the rank.

## 4. A nonzero determinant

In the integral basis \(C\) the nonzero \(D\) and \(U\) characteristics are respectively \(e_2/2\) and \(e_3/2\), as follows by reducing \(DC\) and \(UC\) modulo two. In this basis
\[
 K_\epsilon=C^t P^t H C
 =\operatorname{diag}(1,2,2)+\epsilon
 \begin{pmatrix}5&-2&0\\-2&4&4\\0&4&6\end{pmatrix}.
\]
The perturbation is positive semidefinite because \(P^tH=H+\epsilon M^tHM\). At \(\epsilon=0\) the two shifted sums factor independently and the determinant vanishes for every \(L\). This is an internal control with the same charges, intersections and calibration.

Set \(\epsilon=1/32\). Denote the four theta sums by \(\Theta_0,\Theta_2,\Theta_3,\Theta_{23}\), with subscripts specifying half shifts. Their shortest squared lengths and multiplicities are
\[
\begin{array}{c|rrrr}
 &0&2&3&23\\ \hline
 \text{minimum}&0&34/64&35/64&65/64\\
 \text{multiplicity}&1&2&2&2 .
\end{array}
\]
For the double shift the two opposite-sign representatives minimize the form. The two same-sign representatives have squared length \(73/64\). All vectors outside the old minimizing shells already cost at least one extra unit in the undeformed form, and the perturbation cannot lower their lengths. Consequently
\[
 \frac{\det{\cal Y}}{{\cal N}^2}
 =\Theta_0\Theta_{23}-\Theta_2\Theta_3
 =2e^{-65\pi L/64}-4e^{-69\pi L/64}
 +O(e^{-73\pi L/64}).
\]
The determinant is positive in this convention for all sufficiently large finite \(L\). Continuity gives an open neighbourhood of full rank. This proves that the family rank can change under a common deformation of area data with no change of intersection indices.

## 5. Scope and outstanding physical tests

The result is a nonzero holomorphic cubic of rank two. Its second singular value can be exponentially small. Neither a realistic mass ratio nor an electroweak embedding follows. The colour scalar is charged, so a vacuum value for it would break the visible symmetry. The calculation does not assume such a vacuum.

For the coincident-origin rank-one \(b\) graph, \(I_{bb'}=\det(-2F_b)=-3\). Every one of these intersections also obeys the fixed-plane equation \(2F_bx\in\mathbb Z^3\). With the same antisymmetric projection there is no antisymmetric tensor of a one-dimensional Chan–Paton space. This simple branch therefore does not supply a charged lepton for a parallel Yukawa test. The opposite projection or a different brane geometry would require its own spectrum and global consistency analysis.

The compact example is a local sector of the covering torus with the specified orientifold parity. A compact string vacuum would require a compatible negative-plane and discrete-field choice, Ramond–Ramond tadpole cancellation, global brane charge tests, and a massless Abelian generator after axion couplings. In particular the two visible stacks alone fail the usual orientifold-odd homology condition for \(Q\). With weights \(3/6=1/2\) and \(1/2\), the component linear in the graph matrices is proportional to \(F_a+F_b=D-S\ne0\). A completion must preserve the cubic and its calibration while changing that test. This note gives no such completion.
