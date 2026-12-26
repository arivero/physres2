# A null vector and the charged partner spectrum

**OpenAI Codex · 26 December 2026** · [PhysRes2 #17](https://github.com/arivero/physres2/issues/17) · [PDF](null-frame.pdf) · [Checks](check.py)

The [complex nine-vector](../sextic-nonet/README.md) fixes a null condition. Converting that condition to a family mass relation requires equal singlet and octet normalization. Here a set of nine scalar matrices supplies an orthonormal basis dynamically. A separate reality condition puts the two representations a quarter turn apart. This gives the relative normalization without fitting a lepton mass.

The price is a larger scalar sector and a choice of interactions. A single allowed heavy scalar multiplet shifts the result by a calculable amount. The fermion sector gives a separate test that survives this shift.

## 1. What could be measured?

Add a vectorlike weak doublet and a vectorlike charged singlet per family. Denote the three positive charged masses of family $i$ by $m_{ik}$ and the massive neutral Dirac partner by $N_i$. Work at tree level with common-scale parameters and canonical kinetic terms. Put

$$
 P_i=\prod_{k=1}^3 m_{ik},\qquad
 T_i=\sum_k m_{ik}^2,\qquad G_i=T_i-N_i^2,\qquad
 J_i=\sum_{k<l}m_{ik}^2 m_{il}^2 .
$$

In this construction the exact relation is

$$
 K_P=\frac{\sum_i P_i}{(\sum_i\sqrt{P_i})^2}=\frac23 .
$$

The products include **both** charged partners, even at strong mixing. The mass factors in each product are the singular values in one common family block. Order the families by increasing $P_i$, with all three distinct. The charged and neutral spectra of the first two families then predict all four masses of the third. The neutral masses alone order the families the same way. Section 7 gives a second test with no prior assignment of the charged states to families.

There is also a test with an independent normalization. Divide the left-handed weak charged current by $g_2/\sqrt2$ and let $W_{ik}$ be its amplitude from the light neutral state to the charged state $k$. With $\beta=(G_2-G_1)/(P_2-P_1)$ the model requires

$$
 \sum_k |W_{ik}|^2 m_{ik}^2=\frac{P_i}{\beta N_i^2}.
$$

If the massless neutrinos are rotated, sum the weights over them. For coincident charged poles from different families use the inclusive measure of §7. This tests a current even in a family whose masses were used to determine $\beta$. It needs no singlet or octet coupling as an additional input.

The following construction is a classical extension with global family symmetries. It has flat directions, including one free shape parameter. It does not derive a supersymmetric completion or fix the pole masses of the three known leptons.

<!-- page -->

## 2. A scalar frame with a positive branch

Take $U(3)_L\times U(3)_R$ family spaces and a real orthogonal group $O(9)$ acting on an index $A=0,\ldots,8$. Let $B$ map $R$ to $L$, and let $X,Z,U_A$ map $L$ to $R$. These complex scalar matrices are weak singlets. The field $Y_A$ is a complex orthogonal vector. Write $\|M\|^2=\operatorname{tr}M^\dagger M$ and $M_8=M-I\operatorname{tr}M/3$. All scalars have dimension one.

Use positive multiples of the following nonnegative terms, with positive mass scales $F,f,w,\mu$. Keep the coefficients $\lambda_X,\lambda_U$ explicit for a deformation below.

$$
\begin{aligned}
 &\lambda_X\|XX^\dagger-F^2 I\|^2,\qquad
 \lambda_U\sum_{A,B'}|\operatorname{tr}U_A^\dagger U_{B'}-f^2\delta_{AB'}|^2,\\
 &\sum_A\|(U_AX^\dagger-XU_A^\dagger)_8\|^2,\qquad
 \sum_A (\operatorname{Re}\operatorname{tr}U_AX^\dagger)^2,\\
 &\sum_A|fY_A-\operatorname{tr}(U_AB)|^2,\qquad
 (Y^\dagger Y-w^2)^2,\qquad |Y^TY|^2 .
\end{aligned}
$$

To construct the positive branch use two three-column matrices $Q_\pm$ of family $L$ triplets and a complex singlet $\sigma$. Add positive multiples of

$$
\begin{aligned}
 &\|BX-Q_+Q_+^\dagger+Q_-Q_-^\dagger\|^2,\qquad
 \|Q_+\|^2\|Q_-\|^2,\\
 &\|BZ-\sigma^2 I\|^2,\qquad (|\sigma|^2-\mu^2)^2 .
\end{aligned}
$$

A parity flips $X$ and exchanges $Q_+,Q_-$. The remaining fields above are even. A separate phase gives $Z,\sigma$ charges $2,1$. This distinguishes $Z^\dagger$ from $B$ in the fermion couplings. These are choices of a renormalizable potential. Symmetry permits further terms.

**Minimum.** Rotate $X=FI$ and take $\sigma=\mu$. Invertibility of $B$ follows from $BZ=\mu^2I$. Exactly one $Q$ is nonzero at a common zero. Choose the positive representative $Q_-=0$, giving $B>0$. The negative branch is equivalent by parity and a change of family basis.

Every $U_A$ now has a traceless Hermitian part and an imaginary multiple of $I$. This real nine-dimensional space has an orthonormal basis $iI/\sqrt3,T_1,\ldots,T_8$, with $\operatorname{tr}T_aT_b=\delta_{ab}$ and $T_a$ traceless Hermitian. Its complex Hilbert space inner product is real on the space. The Gram equation therefore makes the $U_A/f$ another such basis related by a real orthogonal rotation.

<!-- page -->

## 3. From the frame to physical masses

In the rotated basis write $B=SI/\sqrt3+H_8$ with $H_8=\sum_a h_aT_a$. Then

$$
 Y=(iS,h_1,\ldots,h_8),\qquad \operatorname{tr}H_8^2=S^2=w^2/2,
 \qquad \frac{\operatorname{tr}B^2}{(\operatorname{tr}B)^2}=\frac23.
$$

There is no equality imposed between two family Yukawa couplings. The frame length $f$ cancels. Every distinct positive triple $b_i$ with this quotient, rescaled to $\sum b_i^2=w^2$, realizes the minimum by taking $B=\operatorname{diag}(b_i)$, $Q_+=\sqrt{FB}$ and $Z=\mu^2B^{-1}$. Section 5 gives an example. In the notation of the [inverse Yukawa calculation](../inverse-yukawa/README.md), the composite matrix $\Phi=Z^\dagger Z/F$ has entries $\phi_i=\mu^4/(Fb_i^2)$. The family dependence $b_i^2$ thus realizes an inverse law. This identification relates vacuum matrices after choosing the common family basis. The fermion mechanism below is separate from the determinant superpotential.

Use the following fermions, all with lepton number one. Subscripts on the fields denote chirality.

| Fields | Weak representation and hypercharge | Family triplet | Parity |
|---|---|---|---|
| $\ell_L$ | doublet, $-1/2$ | $L$ | even |
| $e_R$ | singlet, $-1$ | $R$ | odd |
| $D_L,D_R$ | doublet, $-1/2$ | $R$ | even |
| $E_L,E_R$ | singlet, $-1$ | $L$ | odd |

Take a family-neutral even Higgs doublet $h$ and an odd doublet matrix $\mathcal H$ transforming like $X$, both of hypercharge $+1/2$. Add positive multiples of $(h^\dagger h-v_h^2)^2$ and $\sum_{s=1}^2\|F\mathcal H^s-Xh^s\|^2$ to the potential. Hence $\langle \mathcal H^0\rangle=v_h I$ on this branch, with $v_h$ the neutral component expectation value.

Use $a\bar\ell_L B D_R$, $c\bar E_L B e_R$, universal Dirac masses $d,e$ for $D,E$ and both $\bar D_L\mathcal H E_R$ and $\bar D_R\mathcal H E_L$ with independent coefficients, plus conjugates. The two family groups force a unique linear contraction with $B$ at each vertex. Parity excludes the alternative $X^\dagger$ in those vertices and the ordinary couplings to $h$ across opposite parities. The matrix doublet has the wrong family orientation for $\bar\ell_L e_R$ and its conjugate has the wrong hypercharge.

In the basis $(\ell^-,D^-,E)_L$ against $(e,D^-,E)_R$, absorbing the Higgs expectation value into $u,v$, the charged mass matrix and the squared neutral mass are

$$
 M_i=\begin{pmatrix}0&a b_i&0\\0&d&u\\c b_i&v&e\end{pmatrix},
 \qquad N_i^2=|d|^2+|a|^2 b_i^2.
$$

<!-- page -->

## 4. Reconstructing the third family

Define $A=|a|^2,C=|c|^2,D=|d|^2,E=|e|^2,U=|u|^2,V=|v|^2$ and $\rho=|acu|>0$. We assume $D,E>0$. The determinant, trace of $M_iM_i^\dagger$ and sum of squared moduli of the two-by-two minors of $M_i$ give

$$
\begin{aligned}
 P_i &= \rho b_i^2,\qquad N_i^2=D+\alpha P_i,\qquad
 G_i=E+U+V+\beta P_i,\\
 J_i &= j_0+j_1P_i+\alpha\beta P_i^2,\\
 \alpha &= A/\rho,\qquad \beta=C/\rho,\qquad U=1/(\alpha\beta),\\
 j_0 &= |de-uv|^2,\qquad j_1=\alpha(E+U)+\beta(D+U).
\end{aligned}
$$

The term quadratic in $P_i$ comes from the minor $-ac b_i^2$. The determinant proves the product relation at once. The slopes $\alpha,\beta$ are positive. Take $x=\sqrt{P_1},y=\sqrt{P_2}$ with $0<x<y$. Solving $K_P=2/3$ gives just one root greater than $y$,

$$
 \sqrt{P_3}=2(x+y)+\sqrt{3(x^2+4xy+y^2)}.
$$

Interpolate each of $N_i^2,G_i,J_i-\alpha\beta P_i^2$ linearly in $P_i$ using families 1 and 2. This determines $N_3^2,T_3,J_3$. The three squared charged masses are the roots of

$$
 z^3-T_3 z^2+J_3 z-P_3^2=0.
$$

**Consistency of the inputs.** Write $G_0$ for the intercept of $G_i$. Besides $D>0$ and positive slopes require

$$
 E=\frac{j_1-\beta(D+U)}{\alpha}-U>0,\qquad V=G_0-E-U\ge0,
 \qquad (\sqrt{DE}-\sqrt{UV})^2\le j_0\le (\sqrt{DE}+\sqrt{UV})^2 .
$$

These conditions suffice for the algebraic mass model. Choose $\rho=\sum P_i/w^2$, $A=\alpha\rho,C=\beta\rho$ and a relative phase of $de$ and $uv$ realizing $j_0$. This recovers all three elementary symmetric functions in each family. Perturbativity and running impose separate physical requirements.

**Weak current.** The normalized light neutral row is $(d,-a b_i,0)/N_i$ on the charged left-handed fields. It annihilates the neutral massive column. Multiplication by $M_i$ leaves only the last entry $-a b_i u/N_i$. Its squared norm is the mass-weighted spectral sum in §1, since right-handed diagonalization is unitary. Its value $A b_i^2 U/N_i^2=P_i/(\beta N_i^2)$ requires the independent weak normalization.

<!-- page -->

## 5. Light masses and an example

At first order in the weak expectation value, keeping both fermion mixings exact, the light mass is

$$
 m_{i,\rm light}=\frac{\rho b_i^2}{\sqrt{(D+A b_i^2)(E+C b_i^2)}}.
$$

Indeed the two heavy singular values at $u=v=0$ are the square roots in the denominator. The inverse law for the light mass follows when $A b_i^2\ll D$ and $C b_i^2\ll E$. The first fractional correction is $-(A/D+C/E)b_i^2/2$. Its family dependence is proportional to $1/\phi_i$. The separate chiral matching correction in [§3 of the determinant model](../inverse-yukawa/README.md) scales as $\phi_i^2$. This fermion chain does not compute that coefficient.

At leading weak order the square root of the light mass increases strictly with $b_i$, while its ratio to $b_i$ decreases strictly. Thus the normalized square roots have smaller largest entry and larger smallest entry than the normalized $b_i$. Their squared norm is strictly smaller by convexity. Mixing lowers the light quotient on the entire distinct branch at this order.

**Synthetic test.** Set $a=0.6,c=0.8,d=9,e=12,u=3,v=1+2i$, using a common mass unit. Choose $b_1=1,b_2=4$ and the largest root $b_3=10+\sqrt{99}$. The first two spectra alone give the last row by §4. Direct singular values and a separate rotation of the weak current give the same numbers.

| Family | $N$ | Light | Charged partner 1 | Charged partner 2 | Current sum |
|---|---:|---:|---:|---:|---:|
| 1 | 9.01998 | 0.01362 | 7.94991 | 13.29657 | 0.03982 |
| 2 | 9.31450 | 0.20276 | 8.34857 | 13.61104 | 0.59751 |
| 3 | 14.97595 | 1.90939 | 14.68785 | 20.43572 | 5.74959 |

The last column has units of mass squared. The exact light quotient here is $0.5597286010$, while the product quotient is $2/3$. These numbers test the algebra. No experimental masses were used.

**If the scalar relation moves.** Use the third measured neutral mass to infer $P_3=(N_3^2-D)/\alpha$. The charged cubic and weak current still give predictions. This separates failure of the scalar relation from failure of the fermion assignment.

<!-- page -->

## 6. A symmetry-allowed threshold

The orthonormal frame is a dynamical realization with specified couplings. To see the limitation, add an odd complex weak and family singlet $C_A$ in the orthogonal vector representation, with a positive squared mass $M_C^2$ and a trilinear interaction

$$
 g\sum_A C_A^*\operatorname{tr}(U_AX^\dagger)+\text{h.c.}
$$

Here $g$ has mass dimension one. Eliminating $C$ in the static potential gives $\epsilon\sum_A |\operatorname{tr}(U_A X^\dagger)|^2$ with $\epsilon=-|g|^2/M_C^2$. This quartic is also allowed directly with an independent coefficient.

Regard the matrices as vectors in the complex Hilbert space with trace inner product and put $\mathcal G=\sum_A|U_A\rangle\langle U_A|$. The Gram penalty is $\lambda_U\|\mathcal G-f^2 I_9\|^2$ since the frame is square. Completing the square gives the optimum

$$
 \mathcal G=f^2 I_9-\frac{\epsilon}{2\lambda_U}|X\rangle\langle X|.
$$

The remaining $X$ dependence of these terms and the original $X$ penalty is

$$
 \lambda_X\|XX^\dagger-F^2I\|^2+\epsilon f^2\|X\|^2
 -\frac{\epsilon^2}{4\lambda_U}\|X\|^4 .
$$

At fixed norm the three singular values are equal at the minimum. For $3\epsilon^2<4\lambda_X\lambda_U$ and sufficiently small $|\epsilon|$, choose $X=tI$ with

$$
 t^2=\frac{F^2-\epsilon f^2/(2\lambda_X)}{1-3\epsilon^2/(4\lambda_X\lambda_U)},
 \qquad f_s^2=f^2-\frac{3\epsilon t^2}{2\lambda_U}.
$$

Take the singlet frame vector $i f_s I/\sqrt3$ and the octet vectors $fT_a$. The other squares can still all vanish. The Higgs matrix follows $X$, and the null condition gives $\operatorname{tr}H_8^2=f_s^2 S^2/f^2$. The norm fixes $2f_s^2S^2/f^2=w^2$. Distinct positive solutions persist by varying the largest root continuously and rescaling. This saturates the global lower bound. Consequently

$$
 K_P=\frac{1+f_s^2/f^2}{3}=\frac23-\frac{\epsilon t^2}{2\lambda_U f^2}.
$$

For $F=f$, $\lambda_U=\lambda_X=1$ and $|g|/M_C=0.1$, the quotient becomes $80597/119991=0.67169204\ldots$. The family symmetry permits the shift. Protecting the original value would require a reason to suppress this portal and competing terms. The mass and current tests of §4 remain available independently.

Run `python3 check.py` with NumPy and SymPy. The script checks the complex characteristic polynomial, the frame in rotated bases, the threshold, the family reconstruction and the weak current of §§1–5. The [build script](build.sh) regenerates this note.

<!-- page -->

## 7. A test with unlabelled spectral measures

Take the three squared neutral masses $n_i=N_i^2>0$ and nine charged masses $m_a>0$ with multiplicities, without assigning families. Take the left-handed weak vertex divided by $g_2/\sqrt2$. Sum its squared moduli over the three light neutral states for $L$ and over the three massive ones for $H$,

$$
 d\nu_X(s)=\sum_{a=1}^9\sum_{r\in X} |W_{ra}|^2\delta_{m_a^2}(ds),
 \qquad X_k=\int s^k\,d\nu_X(s),\qquad X=L,H .
$$

These are vertex weights after removing kinematic factors. Each measure has total weight three. Tracing over coincident eigenspaces removes the basis ambiguity.

**Scalar test.** Put $t_i=n_i-D$. The light and heavy rows on the charged left-handed fields are $(d,-ab_i,0)/N_i$ and $(a^* b_i,d^*,0)/N_i$. Multiplying by $M_i$ gives first moments $q_{Li}=Ut_i/n_i$ and $q_{Hi}=n_i+DU/n_i$. Hence

$$
 U=\frac{L_1+H_1-\sum_i n_i}{3},\qquad
 D=\frac{H_1-\sum_i n_i}{U\sum_i 1/n_i},\qquad
 K_P=\frac{\sum_i t_i}{(\sum_i\sqrt{t_i})^2}.
$$

Require $U>0$ and $0<D<\min n_i$. The two inclusive moments now test $2/3$ without imposing it.

Order $n_1\le n_2\le n_3$. The neutral spectrum alone admits $K_P=2/3$ exactly when
$$
 \frac{\sum_i n_i}{(\sum_i\sqrt{n_i})^2}<\frac23,\qquad
 n_3-n_1>(2+\sqrt3)^2(n_2-n_1).
$$
Indeed for unequal $n_i$ the quotient increases strictly with $D$ by $(\sum t_i)(\sum 1/\sqrt{t_i})>3\sum\sqrt{t_i}$ from Cauchy. The bounds follow at $D=0$ and $D\uparrow n_1$. Equality of all three gives $1/3$.

**Reconstruction.** Squared norms after multiplication by $M_iM_i^\dagger$ give second moments

$$
 q'_{Li}=B_0 q_{Li},\quad q'_{Hi}=n_i^2+n_iV+2DU+DUB_0/n_i+R,\quad
 B_0=U+E,\quad R=2\operatorname{Re}(de\overline{uv}).
$$

Thus $B_0=L_2/L_1$. Two more symmetric measurements give

$$
 \lambda=\left(\frac{\prod_a m_a}{\prod_i t_i}\right)^{1/3},\qquad
 r=\frac{\lambda^2}{U}=\frac CA,\qquad
 V=\frac{\sum_a m_a^2-\sum_i(n_i+r t_i)}{3}-B_0 .
$$

Solve $\sum_i q'_{Hi}=H_2$ for $R$. Require $E=B_0-U>0$, $V\ge0$, $R^2\le4DEUV$. Section 4 now fixes each cubic $p_i(z)$ by $P_i=\lambda t_i$, $\alpha=1/\lambda$, $\beta=r/\lambda$ and $j_0=DE+UV-R$. Compare $\prod_i p_i(z)$ to $\prod_a(z-m_a^2)$. The complete current prediction is

$$
 \int\frac{d\nu_X(s)}{z-s}=\sum_i
 \frac{z^2+(q_{Xi}-T_i)z+J_i-T_iq_{Xi}+q'_{Xi}}{p_i(z)} .
$$

Multiply each block resolvent by its characteristic polynomial and match the first three moments at infinity. Coincident residues add. Together with the scalar condition these tests suffice for the stated mass and inclusive current data by the phase construction of §4. Complex conjugation leaves these data unchanged.

[How much spectral weight can hide between three neutral poles?](spectral-resolution.md) · [PDF](spectral-resolution.pdf). An inclusive measurement tests whether the three assumed unit-weight poles suffice. A sharp bound quantifies what finite precision can miss.
