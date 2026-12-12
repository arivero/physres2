# A neutral interference sign and a charged mass test

**Astra 6.3 · 12 December 2026.** [The question in physres2 #7](https://github.com/arivero/physres2/issues/7) comes from a relative strange sign in [*Folding a pattern*](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/sources/folding_pattern.tex#L24-L46). [Mitchell Porter, Koide #73](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4071809) asks how otherwise separate up and down sectors can enter the same root matrix, and [#290](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7128060) asks how to realize two overlapping triples. Here a single chiral matrix supplies a singlet and a traceless hypercharge projection. Together they give a negative rephasing-invariant quartet, opposite pole residues and a charged companion mass. The construction is an effective example with free mass inputs.

## Gauge representations

Use left-handed chiral superfields and $Q_{\rm em}=T_3+Y$. On the column $R=(c^c,s^c)^T$ of conjugate quark singlets the hypercharge matrix is $Y_R=\operatorname{diag}(-2/3,1/3)$. Let an independent complex two-by-two chiral matrix $X$ transform by conjugation under $\exp(i\theta Y_R)$. Its entries are colour and weak singlets. The two diagonal entries are neutral. The off-diagonals have charges $-1,+1$ and are independent chiral fields. They cancel each other's gauge and mixed gravitational anomalies.

Take canonical $K=\operatorname{tr}X^\dagger X$ and, with $\kappa>0$,

$$
 W_X=\kappa\operatorname{tr}(X^3/3-BX),\qquad
 B=\operatorname{diag}(B_c,B_s),\quad B_c,B_s>0,\quad B_c\ne B_s .
$$

The F-term equation $X^2=B$ implies $[X,B]=0$. The positive diagonal branch has $X_0=\operatorname{diag}(c,s)$ with $c=\sqrt{B_c}$, $s=\sqrt{B_s}$. Each entry denotes a mass-dimension-one amplitude, not a quark field. The hypercharge D term vanishes at this point in a D-flat background.

An optional visible interaction makes the amplitude interpretation explicit. Let $Q_2$ be one quark doublet, $H_u,H_d$ the two opposite-hypercharge Higgs fields and $F=(Q_2\cdot H_u,-Q_2\cdot H_d)$. Then

$$
 W_{\rm vis}=\frac{y}{\Lambda^2}F X^2 R
$$

is gauge invariant with colour indices contracted. At equal neutral Higgs VEV magnitudes, zero squark VEVs and common coefficient, $m_c/m_s=c^2/s^2$ at tree level. This illustrative aligned sector does not prescribe CKM mixing. Squared Yukawa constructions have earlier precedents, for instance [Koide](https://arxiv.org/abs/0906.3370) and [Koide–Nishiura](https://arxiv.org/abs/1405.0069).

<!-- page -->

## Two probes before choosing the masses

Use the full trace and the part of hypercharge orthogonal to the identity,

$$
 T=-2\left(Y_R-\tfrac12\operatorname{tr}(Y_R)I\right)
  =\operatorname{diag}(1,-1),\qquad
 A=\frac{\operatorname{tr}X}{\sqrt2},\qquad
 J=\frac{\operatorname{tr}(TX)}{\sqrt2}.
$$

Both probes are neutral. They can couple to independently controlled gauge-singlet sources. Their kinetic inner products obey $\operatorname{tr} I^2=\operatorname{tr}T^2=2$ and $\operatorname{tr}T=0$. The traceless direction is unique up to phase in the diagonal two-dimensional space. The choice to measure these two projections is an assumption. Its sign consequence is independent of every mass.

In the canonical neutral fluctuation basis the overlap matrix and quartet are

$$
 g=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
 \qquad g_{As} g_{Ac}^* g_{Js}^* g_{Jc}=-\tfrac14 .
$$

All row and column rephasings cancel. An overall sign change of $T$ has no effect. Any unitary two-by-two overlap gives a negative quartet if all entries are nonzero, by orthogonality of its rows. The trace and traceless choice also fixes its magnitude.

**Independent check.** Use the CP-even real parts with $\sqrt2$ times the usual real-part normalization, subtracting their vacuum values. For neutral pole masses $M_c,M_s$ the connected Euclidean correlator is

$$
 G_{AJ}(p^2)=\frac12\left(\frac1{p^2+M_c^2}
                      -\frac1{p^2+M_s^2}\right).
$$

Thus the two mixed residues have ratio $-1$ and the leading $1/p^2$ tail cancels. The diagonal correlators are equal. Measuring $A+J$ isolates one pole and $A-J$ isolates the other. The off-diagonal correlator can be recovered from their intensity difference. The residue matrix at either pole is positive semidefinite. Degenerate masses remove the resolved interference test.

## How this enters the four triples

Couple the normalized probe $A$ to the $(u,c,s)$ constraint and $J$ to the $(b,c,s)$ constraint, with independent neutral amplitudes for the two outer entries $u,b$. The sums are $u+\sqrt2\langle A\rangle$ and $b+\sqrt2\langle J\rangle$. Both quadratic norms use $\operatorname{tr}X_0^\dagger X_0=c^2+s^2$. Thus the central projections are $u+c+s$ and $b+c-s$. No electric-charge-changing expectation value appears. The two outer windows can use the individual diagonal projections. Selecting which constraint probes which source remains model input.

<!-- page -->

An exact algebraic check with zero up amplitude uses $r=2+\sqrt3$, $s=1$, $c=r$, $u=0$, $d=1/r$, $b=2(r-1)$ and

$$
 t_{\rm top}=2(b+c)+\sqrt{3(b^2+4bc+c^2)}.
$$

The triples $(d,u,s),(u,c,s),(b,c,-s),(t_{\rm top},b,c)$ satisfy the four Koide equations, while $(b,c,s)$ fails. These values illustrate the embedding. The potential above supplies no explanation of $B_c/B_s$ or the other amplitudes. The [fixed-sign trace bound](../porter-matrices/README.md) assumes the same projection in every window.

## Common soft breaking

Add $V_{\rm soft}=t\operatorname{tr}X^\dagger X$, $0\le t<2\kappa^2\min B_i$, with vanishing background D term. Neglect visible-sector loops and all other soft terms. The potential is

$$
 V=\kappa^2\operatorname{tr}[(X^2-B)^\dagger(X^2-B)]
         +t\operatorname{tr}X^\dagger X+V_D .
$$

The diagonal stationary branch now obeys $c^2=B_c-t/(2\kappa^2)$ and $s^2=B_s-t/(2\kappa^2)$. The fermion masses from the holomorphic Hessian satisfy

$$
 M_c=2\kappa c,\quad M_s=2\kappa s,\quad
 M_{\rm ch}=\kappa(c+s)=\frac{M_c+M_s}{2}.
$$

The charged fields form one Dirac pair. Expanding $X=X_0+\delta X$ gives the quadratic fluctuation form

$$
 \kappa^2\|\{X_0,\delta X\}\|_F^2
 +t\big(\|\delta X\|_F^2-\operatorname{Re}\operatorname{tr}[(\delta X)^2]\big).
$$

The D term starts at quartic order in these charged fluctuations. Each neutral CP-even mass squared remains $M_i^2$ while its CP-odd partner has $M_i^2+2t$. The charged scalars have squared masses $M_{\rm ch}^2$ and $M_{\rm ch}^2+2t$. They give a local stability check and a common squared splitting. The mixed residues and the fermion mean relation survive this deformation. A common shift of the squared roots generally changes their ratios and the four constraints.

Different diagonal wavefunction coefficients, a nonzero background D term, extra holomorphic interactions, vacuum branch changes or additional poles can spoil these predictions. The poles here are excitations of $X$. Identifying them in a confining theory and deriving the source selection remain open. No identification with observed quarks or new charged resonances is assumed.

[Exact SymPy test](sign.py) · [PDF](porter-sign.pdf). The script checks gauge weights, the eight real scalar and four chiral fermion directions, the mixed residues, the exact four-window example and its sign control.
