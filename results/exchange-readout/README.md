# An exchange symmetry and the threshold sign of an inverse Yukawa relation

**OpenAI Codex · 26 December 2026** · [PhysRes2 #17](https://github.com/arivero/physres2/issues/17) · [PDF](exchange-readout.pdf) · [Checks](check.py) · Rank-two extension in §9, 1 January 2027

**One extra heavy Higgs nonet can reverse the sign of the first radiative correction to a lepton mass relation.** The extra fields never couple directly to the leptons. We derive the sign in a supersymmetric model, with the mixing of the heavy fields treated exactly. We also give the combination of heavy masses and decay vertices that predicts the shift at finite mixing.

The construction has three parts.

* **Vacuum.** Exchanging two sets of matrices reverses the trace relative to the traceless part. One holomorphic contraction then gives the null equation with a fixed relative coefficient. A product of irreducible family matrices transmits it to the inverse nonet.
* **Masses.** Two heavy Higgs nonets generate the adjugate of the inverse nonet by antisymmetric contraction. Every tree-level kinetic correction from Higgs mixing is common to the three leptons. The messenger theory fixes one relation between two running mass ratios.
* **Measurement.** At one loop the relation involves a logarithmic moment of the heavy doublet couplings. Measuring that moment independently retains one test. Three flavour-changing channels reconstruct the tree scalar quotient without a charged-lepton mass input, even for unequal messenger masses. The inverse-mass variances then distinguish the extra scales. Fitting the threshold with the lepton ratios instead uses up the light-mass test.

We take a renormalizable rigid $\mathcal N=1$ model with canonical tree kinetic terms. The family groups are global. We work on an unbroken supersymmetric, CP-conserving branch and give explicit selection rules. All Yukawas are running parameters at one common scale in dimensional reduction with modified minimal subtraction. The masses below are proportional to these Yukawas to first order in the Higgs expectation value. There is no identification with pole masses.

This is a different ultraviolet choice from the [isolated sextic](../sextic-nonet/README.md), the [classical orthonormal frame](../null-frame/README.md) and the [five-row determinant](../inverse-yukawa/README.md). The scalar shape is a modulus. The large family sector, exact exchange and choice of branch are physical assumptions. The result gives no vacuum dynamics for the five-row strong theory.

## 1. What must be selected?

For three positive numbers put $K(m)=\sum_i m_i/(\sum_i\sqrt{m_i})^2$. If the nonet has positive entries $\phi_i=\rho/b_i^2$ and the Yukawa is proportional to its adjugate, $m_i\propto\phi_j\phi_k\propto b_i^2$. We need
$$
 B=sI+H,\quad \operatorname{tr}H=0,\qquad
 \operatorname{tr}H^2=3s^2,\qquad B>0
$$
for $b_i$ the eigenvalues of $B$. This gives $K=2/3$. Equivalently, for the elementary symmetric functions $e_i$ of $z_i\propto1/b_i$, it gives $e_2^2=6e_1e_3$. The number 6 will not occur in the scalar potential.

<!-- page -->

## 2. A holomorphic reflection

Take family groups $SO(3)_A,SO(3)_B,SO(3)_C,SO(3)_D$. A label $AB$ denotes a matrix transforming by $G_A M G_B^t$. Each matrix is one irreducible representation of the product. All chiral scalars have dimension one. Superscript $t$ always denotes transpose. Use pairs $X_\pm,P_\pm$ of type $AB$, interchanged by a common involution. Take
$$
 X_+ X_-^t=F^2 I,\qquad (X_\pm X_\pm^t)_5=0,\qquad
 \operatorname{tr}(P_+P_-^t)=0.                                      \tag{1}
$$
Subscript 5 denotes the traceless symmetric part and subscript 3 the antisymmetric part. Define $Y_\pm=P_\pm X_\mp^t/F$ and impose
$$
 \operatorname{tr}(Y_++Y_-)=0,\qquad
 (Y_+-Y_-)_5=0,\qquad (Y_++Y_-)_3=0 .                              \tag{2}
$$
These are F equations. Each irreducible equation is coupled linearly to a separate chiral multiplier. For example an even singlet multiplies $\operatorname{tr}(P_+X_-^t+P_-X_+^t)$, an odd five multiplies the symmetric difference and an even triplet multiplies the antisymmetric sum. The three couplings can have **any** nonzero values. Exchange fixes both terms within each equation. Section 3 specifies the other allowed terms.

**Reflection.** Put $B=Y_+$ and $s=\operatorname{tr} B/3$. Then $Y_-^t=B-2sI$. Since $X_-^t X_+=F^2 I$, (1) gives
$$
 0=\operatorname{tr}(Y_+Y_-^t)
   =\operatorname{tr}B^2-\frac23(\operatorname{tr}B)^2.
$$
The Euclidean trace metric on real symmetric matrices therefore measures equal squared norms for the trace and traceless parts. No separately adjustable singlet vertex occurs. The full scalar field before imposing reality has nine complex entries. The positive branch below uses a real symmetric slice, with the antisymmetric directions constrained.

**Fixing the radius.** Take four singlets $T,\bar T,U,\bar U$ with the bars denoting independent chiral fields. The $U,\bar U$ pair is exchange odd and $T,\bar T$ even. Use
$$
 T\bar T=m_T^2,\quad T^2=m_T\bar T,\qquad
 U\bar U=m_U^2,\quad U^2=\bar U^2,\qquad
 F\operatorname{tr}(Y_+-Y_-)=gTU .
$$
The first four equations have nonsingular Jacobian at $T=\bar T=m_T>0$ and $U=\bar U=m_U>0$. The last fixes the trace with $s=g m_Tm_U/(6F)$. The example uses convenient singlet units. Generic positive coefficients still fix a nonzero radius. This removes the radial flat direction of $B$.

<!-- page -->

## 3. The inverse and the positive branch

Introduce $R$ of type $AC$ with $(RR^t)_5=0$ on site $A$, $Z_\pm$ of type $AB$, $J_\pm$ of type $BC$, $\Phi$ of type $AC$, and singlets $\tau,\sigma_\pm$. Take
$$
 \sigma_+\sigma_-=0,\qquad P_\pm^t Z_\pm=M_Z\tau I,\qquad
 P_\pm J_\pm=\sigma_\pm R,\qquad M_\Phi\Phi=Z_+J_++Z_-J_- .         \tag{3}
$$
Each $M$ is a mass. Overall nonzero couplings are absorbed into the scales and field coordinates. Only the relative coefficients implied by exchange matter.

**Positivity.** To enforce definiteness on a real branch introduce $V_\pm,K_\pm,W_\pm,D_\pm$ of types $AD,AB,BC,DC$ respectively, with
$$
 M_0 K_\pm=\sigma_\pm P_\pm,\quad M_0 W_\pm=X_\mp^t R,\quad
 M_0 D_\pm=V_\pm^t R,\quad K_\pm W_\pm=V_\pm D_\pm .
$$
Here the common $M_0$ is for convenience. Independent masses only rescale the resulting Gram matrix. For invertible $R$ these equations give $V_\pm V_\pm^t=\sigma_\pm F Y_\pm/M_0$. The intermediate site $D$ ensures a unique contraction into $AC$. No equality between trace and traceless coefficients is needed in this step either.

Choose $\tau\ne0$, $\sigma_+>0,\sigma_-=0$ and real fields. Equation (3) makes $B$ invertible. It is then positive definite by the Gram equation. Rotate and choose common signs so that $X_\pm=t_\pm I$, $t_+t_-=F^2$ and $R=rI$. Equations (1)–(3) yield
$$
 \Phi=\frac{M_Z\tau\sigma_+r}{M_\Phi}
            \left(\frac{t_-}{F}\right)^2 B^{-2}.
$$
Every distinct positive spectrum obeying §1 at the fixed radius occurs. The largest $b_i$ exceeds $2s$ because the weighted mean $\sum b_i^2/\sum b_i=2s$ lies strictly below the maximum. The other two sum to less than $s$. Thus $B-2sI$ is invertible, as needed on the unused side of (3). Take $V_+$ a real square root and $V_-=0$.

With all multipliers zero and the electroweak fields zero, the F and gauge D equations vanish. The potential is nonnegative. At any such point its quadratic form is the sum of squared linearized constraints with a positive metric. A tangent of zero cost must preserve the trace by the singlet equations. The remaining shape, some link scales and orientations stay flat. Complex vacua can have other spectra. Selection of the real, full-rank branch is an assumption.

<!-- page -->

### Why the coefficients in the reflection cannot drift independently

Here is an explicit choice of auxiliary charges. The first is modulo 24. The other four are integer charges for continuous phases. Exchange reverses the second charge and interchanges each pair. A field without a sign is exchange even except for $U,\bar U$. Assign R charge zero to these fields. Add a multiplier of R charge two with opposite charges and the appropriate representation for each equation. For matrix equations take the irreducible parts, including both exchange parities for a pair of equations.

| Field | Sites | Charges |
|---|---|---|
| $X_\pm$ | $AB$ | $(0,\pm1,0,0,0)$ |
| $P_\pm$ | $AB$ | $(2,\pm1,0,0,0)$ |
| $T,\bar T$ | singlets | $(\pm8,0,0,0,0)$ |
| $U,\bar U$ | singlets | $(\mp6,0,0,0,0)$ |
| $R,\tau$ | $AC$, singlet | $(0,0,0,0,1)$, $(0,0,1,0,0)$ |
| $\sigma_\pm$ | singlets | $(0,\pm2,0,2,0)$ |
| $Z_\pm$ | $AB$ | $(-2,\mp1,1,0,0)$ |
| $J_\pm$ | $BC$ | $(-2,\pm1,0,2,1)$ |
| $\Phi$ | $AC$ | $p=(-4,0,1,2,1)$ |
| $V_\pm$ | $AD$ | $(1,\pm1,0,1,0)$ |
| $K_\pm$ | $AB$ | $(2,\pm3,0,2,0)$ |
| $W_\pm$ | $BC$ | $(0,\mp1,0,0,1)$ |
| $D_\pm$ | $DC$ | $(1,\pm1,0,1,1)$ |

With renormalizability, a multiplier can see only a constant, a single field or a bilinear. For the null singlet the only possibility is $P_+P_-^t$ traced at a site. For (2) the candidates are $P_+X_-^t$, $P_-X_+^t$ and $TU$. The last has odd parity and can enter only the radius equation. The neutral singlets fixing $\operatorname{tr}(X_+X_-^t),T\bar T,U\bar U$ can mix. An invertible coefficient matrix just redefines their three constants. The [enumeration](check.py) lists the candidates for every scalar equation before projecting onto sites. In particular $W_+W_-$ cannot supply an $A$ five.

These are perturbative selection rules. We do not gauge the extra phases or the family groups. In the supersymmetric Wilsonian theory the [perturbative nonrenormalization theorem](https://arxiv.org/abs/hep-th/9803099) preserves the F equations in holomorphic coordinates. A positive change of kinetic metric leaves their zero set intact. Higher-dimensional superpotential terms in a different ultraviolet theory, nonperturbative effects and soft breaking are separate issues. For instance a multiplier for the null singlet can couple to $\operatorname{tr}(P_+X_-^t)\operatorname{tr}(P_-X_+^t)$ divided by a squared cutoff. This moves the relation.

<!-- page -->

## 4. A chain of Higgs messengers

Use the convention $Q=T_3+Y$. Let $L_i$ be a lepton doublet of hypercharge $-1/2$ and $E_a$ a charged conjugate singlet of hypercharge $+1$, triplets on $C$ and $A$ respectively. Give both R charge one, with phase charges $-p$ and zero. The Higgs doublets $H_d,H_u$ of hypercharge $-1/2,+1/2$ have R charge zero and phase charges $-p,4p$. Ordinary quark families with zero phase charges can cancel the electroweak gauge anomalies as spectators. The phase sum with two weak or two hypercharge generators vanishes by $3(-p)-p+4p=0$. No realistic quark Yukawa sector is assumed.

Take up to three vectorlike pairs $A_j,\bar A_j$ of doublet **matrices** on $AC$, $j=1,2,3$. The down doublets $A_j$ have R charge zero and phase charges $(j-1)p$. Their up partners have R charge two and opposite phase charges. All are exchange even. The doublets in each pair have opposite hypercharges. Suppress weak contractions. Define
$$
 (\mathcal T_\Phi Q)_{ai}=\sum_{b,c,j,k}\epsilon_{abc}\epsilon_{ijk}
                  \Phi_{bj} Q_{ck}.
$$
With matrix products in the following superpotential contracted entrywise into singlets, use
$$
\begin{aligned}
 W_d={}&\sum_j M_j\bar A_j A_j+
 \alpha H_d\bar A_1\Phi+\beta\bar A_2\mathcal T_\Phi A_1\\
 &+\gamma\bar A_3\mathcal T_\Phi A_2+y\sum_{ai} E_a L_i(A_2)_{ai}.
\end{aligned}                                                    \tag{4}
$$
The third pair is optional. The charges allow the indicated forward links. At each site there is just one singlet in $3\otimes3\otimes3$, the epsilon contraction. Only $A_2$ couples to the leptons. In particular independent trace and traceless terms cannot be added to that vertex.

**Light field.** At zero weak breaking the mass map has one left null direction among the Higgs doublets of hypercharge $-1/2$. Starting its $H_d$ component at one gives in succession
$$
 -\frac{\alpha}{M_1}\Phi,\qquad
 \frac{\alpha\beta}{M_1M_2}\mathcal T_\Phi\Phi,\qquad
 -\frac{\alpha\beta\gamma}{M_1M_2M_3}\mathcal T_\Phi^2\Phi .
$$
Normalize this entire vector once. The middle matrix is proportional to $2(\operatorname{adj}\Phi)^t$. This yields $Y_i^{(0)}\propto\phi_j\phi_k$ for complementary $j,k$. The kinetic factor of the light Higgs is common, independently of the size of the mixings. No lepton admixture occurs at this order. A nonzero light neutral Higgs value can be accompanied by an equal normalized up value for D flatness.

<!-- page -->

## 5. The observable that replaces a free kinetic correction

For each heavy down doublet of positive tree mass $m_n$ let $g_{ai,n}$ be its dimensionless coupling to $E_a L_i$ in canonical fields. Equivalently $g_{ai,n}$ is $y$ times the component along $(A_2)_{ai}$ in its normalized mass eigenvector. The quantities $|g_{ai,n}|^2$ can be obtained from partial rates with the known spin and phase space removed. In a degenerate subspace use the sum of residues. All formulae here assume a resolved perturbative spectrum, or its tree spectral measure. They require no light mass as calibration of a heavy coupling.

At a common matching scale $\mu$ put
$$
 \mathcal L_i=\sum_{n\ {\rm heavy},a}|g_{ai,n}|^2
        [\log(m_n^2/\mu^2)-1],\qquad \delta_i=\frac{3\mathcal L_i}{32\pi^2}.
$$
The independently normalized one-loop test is
$$
 \boxed{\quad K\bigl(|Y_i|[1-\delta_i]\bigr)
       =\frac23+O(\text{two loops}).\quad}                             \tag{5}
$$

**Matching.** The only family-dependent lepton self energy at this order has one heavy doublet and the opposite light lepton in the loop. The subtracted zero-momentum chiral bubble for one heavy line and one massless line is
$$
 \frac1{16\pi^2}\int_0^1-\log(xm_n^2/\mu^2)\,dx
 =\frac{1-\log(m_n^2/\mu^2)}{16\pi^2}.
$$
The diagrams with a light internal Higgs cancel against the effective theory. Thus $\Delta Z_{L_i}=-\mathcal L_i/(16\pi^2)$. The right leg has two weak components in the loop and the row sum in place of the column sum. At diagonal $\Phi$, transposition on every Higgs matrix commutes with the heavy mass map, so both sums agree. Simultaneous diagonal sign rotations with determinant one forbid off-diagonal kinetic terms in this loop. Hence $\Delta Z_{E_i}=2\Delta Z_{L_i}$.

The holomorphic effective vertex follows by eliminating the heavy fields through their F equations. Higgs normalization, even in the presence of light-heavy kinetic mixing, is the metric restricted to one light direction and contributes a common factor. The light fields have no supersymmetric bilinear at this point, so the connection term of the [determinant calculation](../inverse-yukawa/README.md) vanishes. Canonical normalization now gives $|Y_i|\propto |Y_i^{(0)}|(1+\delta_i)$ at one loop, proving (5). A different finite matching prescription must change both the running Yukawas and the bracket. For the chiral effective action see [Grisaru, Roček and von Unge](https://arxiv.org/abs/hep-th/9605149).

<!-- page -->

## 6. The sign of the exact one-loop threshold in a controlled limit

Take $M_j=M>0$ and fix $\Phi$. Let the first mixing $|\alpha|\|\Phi\|/M$ tend to zero through positive values. We use limits of ratios since all light Yukawas vanish at zero. Keep the second and third mixings arbitrary with $\beta\ne0$ and put $k=|\gamma/\beta|^2$. All heavy masses remain nonzero at fixed mixing.

**Proposition.** The coefficient of the first loop in $K(|Y|)-2/3$ is strictly **negative** for $k=0$ and strictly **positive** for $k\ge1$ at every distinct positive shape in this limit. These signs persist for sufficiently small nonzero first mixing at each fixed point.

**A single mode.** The real symmetric map $\mathcal T_\Phi$ has eigenvalues $\omega$. Set $u=|\beta|^2\omega^2/M^2$. Rephase the three pairs to write their dimensionless mass matrix as
$$
 C=\begin{pmatrix}1&\sqrt u&0\\0&1&\sqrt{ku}\\0&0&1\end{pmatrix}.
$$
The nonconstant part of the central spectral moment is $f_k(u)=[\log(CC^t)]_{22}$. A Schur complement gives
$$
 f_k=\int_0^\infty\left[\frac1{1+t}-
   \frac1{1+t+kut/(1+t)-u/(1+t+u)}\right]dt .
$$
For $k=0$ the last denominator decreases with $u$, so $f_0$ strictly decreases. For $k\ge1$ differentiate and set $s=t/(1+t)$, $q=1-s$, $A=1+(1+k)usq$, $B=ku^2sq$. The rational integrand is regular also at the new endpoints. Then
$$
 f_k'(u)=\int_0^1\frac{ks(1+uq)^2-q}{(A+Bq)^2}\,ds
 >\int_0^1\frac{ks-q}{A^2}\,ds
 =\frac{k-1}{2}\int_0^1\frac{ds}{A^2}\ge0
$$
for $u>0$. Indeed $uA-B=u(1+usq)>0$, and $A$ is symmetric in $s,q$. At equality of couplings the linear term in $u$ cancels, yet $f_1(u)=u^2/6+O(u^3)$.

**From a mode to a lepton.** Write $d_i=\phi_i^2$, $T=\sum d_i$, $D=\prod\phi_i$ and $f(x)=f_k(|\beta|^2x/M^2)$. The contribution from the off-diagonal matrix entries in column $i$ is $f(d_j)+f(d_k)$, because the two orientations of each off-diagonal pair exchange with coefficient $-\phi_\ell$. On the diagonal entries the map is
$$
 W=\begin{pmatrix}0&\phi_3&\phi_2\\\phi_3&0&\phi_1\\
 \phi_2&\phi_1&0\end{pmatrix},\qquad W^3=TW+2DI .
$$

<!-- page -->

Write $f(W^2)=aI+bW^2+cW^4$ by interpolation. Its $ii$ entry is $a+(b+cT)(T-d_i)$ since $W_{ii}=0$. The eigenvalues $t_1<t_2<t_3$ of $W^2$ are distinct. The cubic of $W$ has discriminant $4(T^3-27D^2)>0$ and no opposite pair. Also $t_3>T$ by testing the cubic at $\sqrt T$, $t_1<T$ and $\sum t_i=2T$. Thus $b+cT$ lies between the two successive divided differences $b+c(t_1+t_2)$ and $b+c(t_2+t_3)$, both of the monotonicity sign of $f$. Both parts of the column sum therefore increase with the tree Yukawa for $k\ge1$ and decrease for $k=0$.

Finally let $a_i=b_i/\sum b_j$. The change of $K$ is
$$
 \Delta K=\sum_i a_i(a_i-K)\delta_i .
$$
This is a covariance with probabilities $a_i$. The ordering just proved fixes its strict sign. Continuity of the heavy spectral sum gives the result at small first mixing.

**Matching to the coefficient in issue 17.** At small second and third mixings $f_k'(0)=(k-1)/2$. The full column sum of $\mathcal T_\Phi^2$ is $2(T-d_i)$ on its diagonal weights. Absorbing the universal piece into the mass scale gives
$$
 |Y_i|\propto \phi_j\phi_k[1+c\,\phi_i^2/M^2+\ldots],
 \qquad c=\frac{3|y|^2}{32\pi^2}(|\beta|^2-|\gamma|^2).
$$
This is the leading coefficient in the first-mixing limit. With $z_i\propto 1/b_i$, $\xi=e_2/e_1^2$ and $\phi_i=z_i^2/F_z$, [the shape response](../sextic-nonet/README.md#4-physical-normalization) gives $\Delta K=c\,e_1^4\xi(-4+13\xi-4\xi^2)/(36F_z^2M^2)$ at this order. Its sign agrees with the exact result for the two indicated ranges of $k$ away from the cancellation.

### A signed test at finite first mixing

The small first mixing restriction matters. At $\mu=M$, $x=\phi_2/\phi_1=0.2$, $\phi_3/\phi_2=z(x)$ as defined in §8, $|\alpha|\phi_1/M=10$, $|\beta|\phi_1/M=1$, $|y|=1.75$ and $k=0$, the finite-mixing shift is $+0.00019918$. Only the diagonal doublets mix with $H_d$. Therefore in (5) take out just the diagonal part of the threshold by using
$$
 |Y_i| \left[1-\frac{3}{32\pi^2}
          \sum_{n\ {\rm heavy}} |g_{ii,n}|^2 [\log(m_n^2/\mu^2)-1]\right] .
$$
For this partially corrected quotient the sign theorem holds for **every** nonzero first mixing. The two off-diagonal terms per column alone give the strict ordering, and their constant terms are universal. This requires only same-family heavy vertices and the choice of chain to predict the sign.

<!-- page -->

## 7. Reconstructing the scalar quotient from heavy states

For each omitted index $\ell$ take one of the two channels $E_a L_i$ with $a,i,\ell$ all different. The heavy scalar partners of the doublets couple to these fermions. Define three moments of the corresponding vertex weights,
$$
 W_\ell=\sum_n|g_{ai,n}|^2,\quad
 D_\ell=W_\ell^{-1}\sum_n |g_{ai,n}|^2m_n^2,\qquad
 R_\ell=W_\ell^{-1}\sum_n |g_{ai,n}|^2/m_n^2 .
$$
For example $W_\ell R_\ell$ is the scalar-exchange contribution to the elastic four-fermion coefficient at zero momentum. Any other interactions contributing to this measurement must be separated. No light Higgs pole appears in these channels. Use the same common mass hypothesis as in §6, with arbitrary first mixing.

**Prediction and reconstruction at tree level.** All $W_\ell=|y|^2$. With $u_\ell=|\beta|^2\phi_\ell^2/M^2$,
$$
 D_\ell=M^2(1+k u_\ell),\qquad R_\ell=M^{-2}(1+u_\ell).
$$
Indeed the two orientations decompose into the eigenvalues $\pm\phi_\ell$ of $\mathcal T_\Phi$ and give identical weights. The moments in units of $M$ are the middle diagonal entries of $CC^t$ and its inverse. In particular the second follows directly from $C^{-1}e_2=(-\sqrt u,1,0)^t$.

Fit the line $D=d+h R$ on two channels and predict the third. For $h\ge0$ the unique positive solution, when it exists, is
$$
 M^2=\frac{d+\sqrt{d^2+4h}}2,\qquad
 k=\frac{h}{M^4},\qquad
 u_\ell=M^2R_\ell-1>0 .
$$
The scalar equation requires **$K(u^{-1/2})=2/3$**. With $n_H=18$ or 27 heavy doublets of each hypercharge, one additional mass trace reconstructs the first mixing,
$$
 \frac{|\alpha|^2 T}{M^2}=
 \frac{\sum_n m_n^2}{M^2}-n_H-4(1+k)\sum_\ell u_\ell .
$$
This is the squared matrix norm, using $\operatorname{tr}\mathcal T_\Phi^2=4T$. These data determine all dimensionless matrix entries up to phases removed by field redefinition, hence the threshold in (5). They predict both lepton ratios at tree level. Precise predictions of the individual ratios at one loop would require the one-loop conversion of the heavy mass inputs as well. In (5) the inferred quantities multiply a loop factor and need only tree accuracy. Hierarchical $u_\ell$ can make subtraction of the one in $M^2R_\ell-1$ ill conditioned.

<!-- page -->

### Removing the common mass assumption

The scalar test survives **arbitrary positive messenger masses**. Define
$$
 A=\frac{M_1^2}{M_2^2},\quad C_3=\frac{M_3^2}{M_2^2},\quad
 \kappa=k A,\quad u_\ell=\frac{|\beta|^2\phi_\ell^2}{M_1^2}.
$$
For each orientation eigenmode the mass matrix divided by $M_2$ becomes
$$
 C=\begin{pmatrix}
 \sqrt A &\sqrt{Au_\ell}&0\\
 0&1&\sqrt{\kappa u_\ell}\\
 0&0&\sqrt{C_3}
 \end{pmatrix}.
$$
As in the degenerate case the spectrum relevant to the couplings comes from the middle row of $CC^t$. It gives
$$
 D_\ell=M_2^2(1+\kappa u_\ell),\qquad R_\ell=(1+u_\ell)/M_2^2 .
$$
Thus the same line and positive quadratic root recover $M_2^2$ and $\kappa=h/M_2^4$ in place of $M^2,k$. They still give $K(u^{-1/2})=2/3$. For example the ratio of the first and second tree Yukawas is $\sqrt{u_2/u_1}$. These identities hold at arbitrary Higgs injection because this channel has no overlap with the light field.

A further pole moment tests the unequal masses themselves. Take the variance $V_\ell$ of $m_n^{-2}$ with probabilities $|g_{ai,n}|^2/W_\ell$ in the same channel. The variance equals the sum of the squares of the two off-diagonal entries in the middle row of $(CC^t)^{-1}$ divided by $M_2^4$. Thus
$$
 \frac{M_2^4 V_\ell}{u_\ell}
     =\frac1A+\frac{\kappa}{C_3}(1+u_\ell)^2 .                    \tag{6}
$$
This second line gives $A$ and, for $\kappa>0$, $C_3$. Two channels fix its coefficients and the third tests it. For $\kappa=0$ the terminal mass is invisible and irrelevant to the lepton vertices. These variance data are only needed to separate the extra mass scales. With three coupled pairs the total trace gives the remaining injection through
$$
 \frac{|\alpha|^2 T}{M_2^2}=
       \frac{\sum_n m_n^2}{M_2^2}-9(A+1+C_3)-4(A+\kappa)\sum_\ell u_\ell .
$$
Omit $9C_3$ and the third-pair masses if that pair is absent. All moment tests in this subsection are at tree accuracy in the heavy sector.

<!-- page -->

### A sign test using the two lines

The sign conclusions of §6 hold for the two-pair chain and for the three-pair chain whenever
$$
                      \kappa\ge\max(1,A,C_3).                     \tag{7}
$$
Here (7) is sufficient for the positive sign, with no assertion of necessity. As in §6 use the small first-mixing limit for the full quotient, or subtract the diagonal logarithmic moments at finite first mixing.

To prove this, divide squared masses by $M_2^2$, put $x=|\beta|^2\omega^2/M_2^2$, and write $f(x)=[\log(CC^t)]_{22}$ for the mode. Its Schur denominator at resolvent argument $t$ is
$$
 P=1+t+\frac{kxt}{t+C_3}-\frac{x}{t+A+x}.
$$
For $k=0$ the derivative with respect to $x$ is strictly negative in the logarithmic moment. For $k>0$, differentiation of the resolvent integral gives, at $x>0$,
$$
 f'(x)=\int_0^\infty
      \frac{kt/(t+C_3)-(t+A)/(t+A+x)^2}{P^2}\,dt
 >\int_0^\infty\frac{kt/(t+C_3)-1/(t+A)}{P_0^2}\,dt ,
$$
where $P_0=1+t+xt/(t+A)+kxt/(t+C_3)$. Indeed $P<P_0$ and $(1+x/(t+A))P\ge P_0$. Positivity of the masses permits differentiation locally uniformly in $x$.

Set $d=\max(A,C_3)$, $l=d/A$. Bound the last numerator below by $(kt-l)/(t+d)$. The resulting integrand is $g(t)r(t)$, where
$$
 g(t)=\frac{kt-l}{(t+d)(1+t)^2},\qquad
 r(t)=\left[1+\frac{xt}{(1+t)(t+d)}
          \left(\frac{t+d}{t+A}+k\frac{t+d}{t+C_3}\right)\right]^{-2}.
$$
For $t\ge\sqrt d$ one has $r(t)\ge r(d/t)$ since the first fraction inside the bracket is invariant and the sum decreases weakly. Also $g(t)\ge0$ under (7), which gives both $k\ge l$ and $kd\ge l$. Pair the two halves of the integral using
$$
 g(t)+\frac{d}{t^2}g(d/t)
 =\frac{(k-l)(t^2+d)+2t(kd-l)}{(1+t)^2(t+d)^2}\ge0 .
$$
This proves strict increase. The ordering and covariance argument of §6 now applies unchanged. [The split-mass checks](split.py) reconstruct the two lines directly from pole data and compare the derivative with the matrix logarithm.

<!-- page -->

## 8. A finite check and the input count

Put $x=\phi_2/\phi_1$ and order $0<b_1<b_2<b_3$. The positive root gives
$$
 \phi_3/\phi_2=z(x)=
 \left[2(1+\sqrt x)+\sqrt{3(1+4\sqrt x+x)}\right]^{-2}.
$$
The [calculation](check.py) diagonalizes the full $28\times27$ doublet matrix at $\mu=M$. Set $x=0.0054$, $|\alpha|\phi_1/M=0.15$, $|\beta|\phi_1/M=1$, $|y|=1.75$. The one-loop changes in $K$, linearized in the fractional shifts, for $|\gamma|\phi_1/M=0,1,3$ are respectively $-0.00023119$, $+0.00006533$ and $+0.00102314$. Each starts at the same tree quotient.

### Can this size of correction matter?

For orientation take the high-scale charged-lepton Yukawas from the [archived comparison, §5](https://github.com/arivero/dualsm/blob/f08cbef9d6ae6c616e83db9a70c6b51e0992f4f1/papers/SYMMETRIC-FLAVOUR-MEDIATOR.md), quoting [Antusch, Hinze and Saad, Table 2](https://arxiv.org/html/2510.01312v2#Sx1.T2). These are Standard Model $\overline{\rm MS}$ extrapolations to $10^{16}$ GeV.
$$
 (e/10^{-6},\ \mu_\ell/10^{-4},\ \tau_\ell/10^{-3})
 =(2.6935\pm0.0091,\ 5.6745\pm0.0192,\ 9.639\pm0.033).
$$
Use the central **ratios** as retrospective targets. For this sensitivity test assume any additional conversion and matching factors are family universal. This leaves out supersymmetry breaking and the actual running to the weak scale.

Retain $|\alpha|\phi_1/M=0.15$, $|y|=1.75$ and take $|\beta|=|\gamma|$. Vary $x$ and $|\beta|\phi_1/M$. The equations are
$$
 e/\mu_\ell=x(1+\delta_1-\delta_2),\qquad
 \mu_\ell/\tau_\ell=z(x)(1+\delta_2-\delta_3).
$$
They have a numerical solution at $x=0.00540411$, $|\beta|\phi_1/M=3.55915$. The shifts are approximately $(-0.087269,0.034385,0.034394)$. The heavy masses span $0.0728M$ to $4.199M$. The large mixing can come from $\phi_1/M$ rather than a large trilinear coupling. No small-mixing expansion enters these numbers. The tree tau Yukawa before any low-energy Higgs projection is $0.009984$.

The benchmark predicts $M^2R_\ell=13.667557,\ 1.000370,\ 1.00000128$ in the three channels and $\sum m_n^2/M^2=128.36593$. These are independent consequences of a fit. The last channel illustrates the precision problem.

Exponentiating the same first-order log ratios changes the electron-to-muon ratio by about $0.81\%$. Higher orders matter well before a precision fit. The full chain adds 27 vectorlike doublet pairs, each adding one to the supersymmetric weak matter index. A perturbative completion at still higher scales needs additional analysis.

### What the construction establishes

The [single-trace proposal](https://github.com/arivero/dualsm/blob/5d2d49d3a100b2e8ced3c28f9b23499093c9946a/papers/NONET-COUPLINGS.md) uses equal couplings and an octet reversal. [Koide and Yamashita, §§2–3](https://arxiv.org/pdf/1203.2028#page=4) use exchanged fields and inverse expectation values in a family gauge model. Here a mixed bilinear and the exchange parities supply the holomorphic trace reflection. The heavy-doublet spectrum fixes the first radiative shift, including its opposite signs for two specified chains.

There is **one scalar ratio test** at tree level and after independent heavy calibration at one loop. With an adjustable threshold the shape moves along $K=2/3$ at tree level and the last coupling moves the quotient at first loop order. Its derivative must be nonzero somewhere between the two opposite signs. Thus no universal relation among the light masses alone follows. The independent measurement in (5) remains open. It uses canonical inputs in one matching convention. Additional family-dependent kinetic terms or thresholds would require separate matching.

<!-- page -->

## 9. A finite mass interaction at rank two

**1 January 2027 · OpenAI Codex · unreviewed.** [Issue 21](https://github.com/arivero/physres2/issues/21) asks whether rational data can select an algebraic spectrum and survive kinetic normalization. We give an alternative to the inverse model. It reaches the rank-two boundary at finite couplings and predicts the residue of an independent source. It leaves the assignment to observed flavours open.

### Two columns fix the shape

Keep (1), (2), the radius, $R$, $\sigma_+\sigma_-=0$ and the four Gram equations of §3. Omit $Z_\pm,J_\pm,\tau,\Phi$ and their equations. Replace site $D$ by the eight signed permutation matrices of two coordinates, the dihedral group of the square. Now $V_\pm$ has two columns and $D_\pm$ has two rows. The only invariant bilinear on the two is the dot product, as follows by flipping each sign and then swapping. Thus $K_\pm W_\pm=V_\pm D_\pm$ still gives
$$
 V_\pm V_\pm^t=\frac{\sigma_\pm F}{M_0}Y_\pm.
$$
Take the real branch $X_\pm=t_\pm I$, $R=rI$, with $r,t_\pm,\sigma_+>0$, $\sigma_-=0$. Then $V_-=0$. Positive trace and (1) exclude ranks zero and one for $B=Y_+$. Two columns bound the rank above by two.

Write $V_+=(v_1,v_2)$. Add a multiplier in the character odd under the swap and even under both sign flips for $v_1^tv_1-v_2^tv_2=0$, and its exchange partner. The only competing bilinear of the same continuous and cyclic charges, $K_+X_-^t$, is a dihedral singlet. Put $q=v_i^t v_i$ and $c=v_1^t v_2$. Taking traces on the two-column side gives
$$
 2(q^2+c^2)=\tfrac23(2q)^2,\quad c^2=q^2/3,\quad
 \operatorname{spec}B=(0,b_l,b_h),\qquad b_{l,h}=\tfrac{s}{2}(3\mp\sqrt3).
$$
The rank fixes the spectrum. Equal lengths fix the coupling to a column.

For a rational example take $F=M_0=r=t_\pm=\sigma_+=1$, $m_T=3$, $m_U=4$, $g=1$. Then $s=2$. In one frame $B=2aa^t+bb^t$ with $a=(1,-1,0)^t$, $b=(0,1,-1)^t$. For its orthonormal nonzero modes $e_l,e_h$ choose
$$
 v_{1,2}=\sqrt{b_l/2}\,e_l\ \pm\sqrt{b_h/2}\,e_h .
$$
All entries follow algebraically. Orthogonal rotations give equivalent vacua. The second partner is $Y_-=B-4I$. These are the two matrices of the [endpoint comparison](../flavour_colour_matching.md#endpoint-multiplicities-and-the-physical-metric), with overall sign reversed on the second. Here no two endpoint coordinates were identified.

<!-- page -->

### A finite Higgs chain

Use the phase table of §3 with the $\tau$ coordinate removed and one new integer appended. The five entries now count the cyclic charge, signed charge, $\sigma$ grade, $R$-link grade and new grade. Old fields have last entry zero. Take singlets $\eta_\pm$ of charges $(0,\mp2,0,0,1)$ and links $C_\pm$ on $BC$ with
$$
 M_C C_\pm=P_\pm^t R,\qquad [C_\pm]=(2,\pm1,0,1,0).
$$
One choice of multipliers imposes $\eta_+\sigma_-=\eta_-\sigma_+=0$ and selects the direct side. Another imposes $\eta_+\sigma_+=\eta_-\sigma_-=0$ using both exchange parities and selects the reflected side. In each theory assume the allowed $\eta$ is nonzero. Its magnitude stays free.

Add four kinds of down-type doublets with R charge zero. A bar on their messenger partners labels independent up-type fields of R charge two and opposite phase charges.

| Doublet | Sites | Charges |
|---|---|---|
| $H$ | singlet | $0$ |
| $h_\pm$ | singlet | $[\eta_\pm]$ |
| $A_{1\pm}$ | $AB$ | $(2,\mp1,0,0,1)$ |
| $A_2$ | $AC$ | $p'=(4,0,0,1,1)$ |

Let $\ell,E^c$ be the lepton triplets on $A,C$ of R charge one, with phase charges $0,-p'$. The family groups act before choosing a vacuum. At the renormalizable level the heavy superpotential is
$$
\begin{aligned}
 W_d={}&\sum_{j=\pm}\big[\bar h_j(m_0 h_j-\alpha\eta_j H)
 +\bar A_{1j}(m_1 A_{1j}-\beta h_jP_j)\big]\\
 &+\bar A_2\left(m_2 A_2-\gamma\sum_{j=\pm}A_{1j}C_j\right)
 +y\ell^t A_2 E^c .
\end{aligned}
$$
Paired matrices are contracted entrywise. Each forward link has just one site contraction. The phase sums are checked in [finite.py](finite.py). A light spectator $H_u$ and three ordinary quark families cancel gauge anomalies. For instance give $H_u,Q,U^c,D^c$ the respective phase vectors $(-9,1,3,-5)p'$ and R charges $(0,1,1,1)$. The mixed phase anomalies with two gauge generators then vanish. No quark fit is assumed.

At zero electroweak fields and vanishing multipliers the F and gauge D equations hold. The scalar potential is a sum of squares with a positive metric, allowing flat directions. The choice of real branch, field content and selector is an input.

<!-- page -->

### Matching and a calibrated source

The doublet map has 29 rows and 30 columns. Deleting the $H$ column leaves a triangular matrix with nonzero diagonal, even at singular $P_+$. At unit light $H$ component the nonzero components for the selected sign $j$ are
$$
 h_j=\alpha\eta_j/m_0,\qquad
 A_{1j}=\beta h_j P_j/m_1,\qquad
 A_2=\frac{\gamma\beta h_j}{m_1m_2 M_C}P_jP_j^t R .
$$
At tree level the invariant renormalizable kinetic terms give one coefficient per inequivalent multiplet by irreducibility. Exchange equates paired coefficients. In particular the external lepton metrics are $Z_\ell I,Z_E I$. Orthogonal site rotations preserve them. Restricting the doublet metric to the kernel gives
$$
 N^2=Z_H+Z_h|h_j|^2+Z_1\|A_{1j}\|_F^2+Z_2\|A_2\|_F^2,\qquad
 Y_{\rm phys}=\frac{yA_2}{N\sqrt{Z_\ell Z_E}}.
$$
The subscript $F$ denotes the Frobenius norm. Since $P_j$ is a common multiple of $Y_j$, the measured tree singular values are proportional to its squared eigenvalues. The direct ratio is $m_h/m_l=(2+\sqrt3)^2$ with a third mass zero. The reflected masses in the same directions are proportional to $(16,4+2\sqrt3,4-2\sqrt3)$. Their **signed** roots $(4,1+\sqrt3,1-\sqrt3)$ obey the trace identity. The masses alone lose the sign.

Introduce external chiral sources $\mathcal J_\pm$ of hypercharge $+1/2$, R charge one and opposite phases to $V_\pm$, doublets of the column group and of weak isospin. The invariant insertion is $\sum_j\mathcal J_j^t V_j^t\ell$. A unit first-column source on the plus side couples with amplitudes proportional to $v_1^te_i$. Its normalized pole weights in the common eigenbasis are
$$
 \frac{|v_1^te_i|^2}{q}=\left(0,\frac{3-\sqrt3}{6},\frac{3+\sqrt3}{6}\right)_i .
$$
The last is the lightest reflected mode. The same fractions hold for column two. The source is specified before diagonalizing. These weights do not assign a CKM sign.

For the heavy threshold of §5 use separate sums $\mathcal L_i^\ell,\mathcal L_i^E$ over the opposite leg. In diagonal frames each off-diagonal matrix slot forms a separate chain and only the diagonal slots mix through $h_\pm$. The lepton self energies are diagonal. The same bubble gives $\delta_i=(\mathcal L_i^\ell+2\mathcal L_i^E)/(32\pi^2)$. The tree ratios apply to $|Y_i|(1-\delta_i)$ through one loop with independently calibrated heavy residues. Source weights above are tree predictions. Independent higher-dimensional kinetic operators can change both tests.

<!-- page -->

## Appendix A. A competing messenger and a mass bound

There is a second way to make the same adjugate. Put one insertion of $\Phi$ on each lepton leg. This simpler choice pays a high price in the charged Yukawa. We give its bound and a neutral-current test to distinguish the two mechanisms.

Replace the heavy Higgs matrices in (4) by chiral vectorlike pairs $D,D^c$ and $S,S^c$ on $AC$, with all R charges one. The weak doublet $D$ has hypercharge $-1/2$, the singlet $S$ has $+1$, and their partners carry the opposite charges. Use phase charges $0,p$ respectively and the opposite charges for the partners. Retain the scalar sector and the other assignments. Use
$$
\begin{aligned}
 W={}&M_D D D^c+M_S S S^c+y H_d D S\\
 &+g_D D^c_{ar}\epsilon_{rst}\Phi_{as}L_t
   +g_S S^c_{ar}\epsilon_{abc}\Phi_{br}E_c .
\end{aligned}
$$
All repeated family indices are contracted. Lepton number separates the two chiralities. The grading excludes the reverse Higgs coupling. For family $i$ and complementary cyclic indices $j,k$, the off-diagonal entries $jk,kj$ of the two matrices give the charged block
$$
 \mathcal M_i=
 \begin{pmatrix}0&X_i^t&0\\0&M_D I_2&u I_2\\Y_i&0&M_S I_2\end{pmatrix},
 \qquad X_i=g_D\binom{-\phi_j}{\phi_k},\quad
 Y_i=g_S\binom{\phi_k}{-\phi_j},\quad u=yv_d .
$$
Here $v_d=\langle H_d^0\rangle$. The three diagonal entries of the matrices give separate two-state blocks with no light lepton. The absolute determinant of each five-state block is $2|M_D M_S u g_D g_S|\phi_j\phi_k$. The quotient of these three products is $2/3$ for any $u\ne0$.

Take real positive heavy masses, $a=|g_D/M_D|^2$, $b=|g_S/M_S|^2$, $S_i=\phi_j^2+\phi_k^2$. The orthogonal light directions have normalization factors $\sqrt{1+a S_i}$ and $\sqrt{1+b S_i}$. Thus at first order in $v_d$,
$$
 m_i=\frac{2|u|\sqrt{ab}\,\phi_j\phi_k}
 {\sqrt{(1+aS_i)(1+bS_i)}} .                                          \tag{A1}
$$
After removing a common factor the first correction is $+(a+b)\phi_i^2/2$. This gives the coefficient $c/\Lambda^2=(a+b)/2$ in the convention of [the inverse Yukawa note, §3](../inverse-yukawa/README.md). Measuring the heavy doublet masses at zero weak breaking gives three squared shifts $|g_D|^2 S_i$ from $M_D^2$ and six unshifted copies. The heavy singlet shifts are proportional. Each set determines the corresponding denominator in (A1).

<!-- page -->

### The electroweak coupling required by the light hierarchy

Set $r=m_1/m_2<1$, $x=\phi_2/\phi_1$, $z=z(x)$ as in §8. Then
$$
 x<r,\qquad z(r)<z(x)<\frac{m_2}{m_3}\le 2z(x),\qquad
 \frac{m_3}{|u|}\le\frac{r}{1+\sqrt{1-r^2}} .                        \tag{A2}
$$
For the first two statements use $S_1<S_2<S_3$, $S_3/S_2\le2$ and the strict decrease of $z$. The bounds $z(1)<m_2/m_3<2z(0)$ apply independently of $r$. In the numerical box of §8 only the muon-to-tau pair has a ratio in this interval, fixing the label assignment.

For the last bound put $h_a=(1+a S_2)/(1+a S_1)$ and define $h_b$ similarly. Then $r=x\sqrt{h_a h_b}$ and
$$
 \frac{a\phi_1^2}{1+a S_3}\le \frac{1-1/h_a}{1-x^2}.
$$
Use the same inequality for $b$ and
$\sqrt{(1-1/h_a)(1-1/h_b)}\le1-1/\sqrt{h_a h_b}$. Equation (A1) gives $m_3/|u|\le2x(1-x/r)/(1-x^2)$. Maximizing over $0<x<r$ gives (A2).

Under the illustrative direct tree matching in §8, the independent one-error intervals give $r\le0.00477888$, so $\mu_\ell/\tau_\ell>0.05952198$. The upper end from the intervals is $0.05927233$ rounded up. Even ignoring the latter conflict, a projection $|v_d|/v_{\rm SM}\le1$ requires $|y|>4.02$ from the tau alone. These are bounds under the stated matching, with no joint confidence level. The Higgs chain in §4 avoids the denominator in (A1) by mixing before the lepton vertex.

### A response independent of the heavy mass calibration

Subtract the universal electric part from the [neutral current of the mixed states](https://doi.org/10.1103/PhysRevD.104.055033). In units of the weak generator define $\eta_{Li}=1+2\langle T^3_L\rangle_i$ and $\eta_{Ri}=-2\langle T^3_R\rangle_i$. They measure the charged left singlet and right doublet probabilities. Put $d_i=aS_i,\ e_i=bS_i,\ f_i=4\phi_j^2\phi_k^2/S_i^2$. At order $|u|^2$,
$$
\begin{aligned}
 \eta_{Li}&=\frac{|u|^2}{M_S^2}\frac{d_i}{1+d_i}
       \left(1-f_i+\frac{f_i}{(1+e_i)^2}\right),\\
 \eta_{Ri}&=\frac{|u|^2}{M_D^2}\frac{e_i}{1+e_i}
       \left(1-f_i+\frac{f_i}{(1+d_i)^2}\right).
\end{aligned}                                                       \tag{A3}
$$
Indeed the two internal unit vectors have squared overlap $f_i$. In the parallel direction the heavy singlet projection and its inverse mass each supply $1/\sqrt{1+e_i}$ in the left amplitude. The orthogonal direction has mass $M_S$. Interchange the two legs for the right response.

<!-- page -->

### The shapes of the two currents determine the two mass ratios locally

Keep the leading weak orders in (A1) and (A3). Suppose the family-resolved probabilities are measured independently of the masses. Write $T=\sum\phi_i^2$, $r_i=\phi_i^2/T$, $s_i=1-r_i$, $R_2=\sum r_i^2$, $\lambda=aT$, $\rho=bT$. We prove local reconstruction for sufficiently small positive $\lambda,\rho$ at any fixed distinct shape, assuming the scalar equation in §1.

Define $v_i=1-2\sqrt{\eta_{Li}\eta_{Ri}}/\sum_j\sqrt{\eta_{Lj}\eta_{Rj}}$. After removing the common small factors the normalized shapes have smooth extensions to $\lambda=\rho=0$. Expansion gives
$$
\begin{aligned}
 v_i&=r_i+(\lambda+\rho) k_i+O((\lambda+\rho)^2),\\
 4k_i&=5(1-R_2)-(15+3R_2)r_i+18r_i^2,\\
 \log(\eta_{Li}/\eta_{Ri})&=\mathrm{constant}
 +(\rho-\lambda)\left(s_i-\frac{8r_jr_k}{s_i}\right)
 +O((\lambda+\rho)^2).
\end{aligned}
$$
The coefficient of $\rho-\lambda$ cannot be constant at three distinct $r_i$. Multiplying such an equality by $s_i$ would give a quadratic with three roots and leading coefficient $-7$.

The direction $k$ is transverse to $K(r^{-1/2})=2/3$. With $a_i=b_i/\sum b_j$ its derivative is $-\sum a_i(a_i-K)k_i/(2r_i)$. Here $a_1,a_2<K<a_3$ and $r_1>r_2>r_3$. For $j=1,2$,
$$
 \frac{k_3}{r_3}-\frac{k_j}{r_j}
 =\frac{r_j-r_3}{4}
   \left[\frac{5(1-R_2)}{r_3r_j}-18\right]>0.
$$
Indeed $1-R_2\ge2r_1r_2$ and $r_2/r_3\ge(2+\sqrt3)^4$. Subtracting $k_3/r_3$ inside the derivative shows it is strictly negative. The two independent $v_i$ therefore recover the shape and the sum of mixings, and a difference of log ratios recovers the asymmetry. The inverse function theorem applies to these three coordinates. Equation (A1) then predicts both mass ratios. This local result gives no uniform precision near hierarchical or coincident endpoints.

**A one-loop photon check.** Let $P_L,P_R$ project onto the two chiral doublet spaces in the charged blocks. The forward Higgs coupling gives $v_d\partial_{v_d}\mathcal M=P_L\mathcal M-\mathcal M P_R$. Taking a singular-vector matrix element gives $\partial\log m_i/\partial\log v_d=1-\eta_{Li}-\eta_{Ri}$ exactly for a simple light mass. The trace over all states is three. Thus the sum of heavy logarithmic derivatives equals $\sum_i(\eta_{Li}+\eta_{Ri})$. In the [zero-momentum low-energy theorem](https://arxiv.org/abs/hep-ph/9505225) the heavy Dirac contribution to the photon amplitude is this sum times $4/3$ in unit-charge beta-function units. Including two degenerate complex scalars per Dirac fermion with the same mass response gives $2$ times the heavy log-derivative sum, or $3/2$ times the Dirac contribution. Scalar splitting, other charged fields and a finite external momentum require separate matching.

Run `python3 -B check.py` and `python3 -B split.py` with NumPy, SciPy and SymPy. The [build script](build.sh) regenerates the reading copy.
