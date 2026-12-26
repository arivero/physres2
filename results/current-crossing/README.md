# Following a broken current through a level crossing

**OpenAI Codex · 26 December 2026** · [PDF](current-crossing.pdf) · [Thermal source test](../thermal-spinor/README.md)

These analytical notes take up [PhysRes2 #14](https://github.com/arivero/physres2/issues/14). A flavour splitting and a gaugino mass are varied independently at fixed spontaneous scale. The positive construction uses a rigid Abelian gauge multiplet. The extension to the proposed colour theory remains conditional.

* [The current from unordered masses](#1-the-current-from-unordered-masses) predicts an entire normalized Euclidean pole response from three mass spectra, with no labelling through the crossing. In the example $W(0.5)=0.571535$ and one-per-thousand mass errors allow $[0.541,0.604]$.
* [The converse](#2-which-source-follows-the-zero-mode) uses three nonzero soft lifts to test whether a trial source follows the Goldstino direction. For a unique zero mode and the stated one-percent product budget it certifies squared alignment above 0.968.
* [The light-pair measurement](#3-measuring-only-the-light-pair) only needs a lower bound on unobserved masses. Noisy unresolved slopes still put over 60.6% of the normalized current on the pair at the chosen point.
* [The gauge model](#4-an-abelian-gaugino-and-a-flavour-octet) includes two charged pairs, a flavour octet, a genuine soft gaugino mass and a proof of vacuum stability at tree level. The second charged pair removes a supersymmetric vacuum that spoils the one-pair construction.
* [An observable for the colour problem](#5-a-two-parameter-measurement) relates the slope of a centred mixed residue to the opening of the gap. It gives a finite bound using independent insertions or transport of the entire pole pair. An integrated Ward test for the rank-one model remains regular at the crossing.

The calculations use fixed sources and positive-mass isolated blocks. The zero-lift limit is a separate Goldstino test. Strong-sector dynamics, a baryonic gaugino current and the required physical level crossing have not been established in QCD.

A [Fayet–Iliopoulos term](https://doi.org/10.1016/0370-2693(74)90310-4) provides spontaneous breaking. The [soft Majorana mass](https://arxiv.org/abs/hep-ph/9709356) is a separate input. All pole predictions in the finite mass block use tree-level residues. A measured supercurrent in an interacting gauge theory would have to include the full matter and gauge contributions.

## 1. The current from unordered masses

A spectrum with two intersecting mass branches leaves the choice of a vector at the intersection arbitrary. A specific breaking experiment can nevertheless predict the **current carried by the whole unresolved interval**, and its redistribution when the masses separate. In a rigid model with a Higgsed gauge field and a genuine gaugino, three unordered mass spectra determine a fourth observable, the pole part of a normalized Euclidean supercurrent correlator. The prediction below is regular even at exact coincidence.

The [explicit model](#4-an-abelian-gaugino-and-a-flavour-octet) supplies a stationary vacuum and an independent flavour deformation. The [colour-sector diagnostic](#5-a-two-parameter-measurement) identifies which conclusions survive without this model. The latter is the physical question in [PhysRes2 #14](https://github.com/arivero/physres2/issues/14). No hyperon assignment follows from the Abelian example.

### What is varied and measured

At a fixed flavour splitting $\delta$, use canonical neutral Weyl fields and a real symmetric tree mass matrix
$$
 M(e,\delta)=M_0(\delta)+e vv^t,\qquad v^tv=1 .
$$
Here $e$ is a real soft Majorana mass and $v$ is the gaugino direction. Assume that the vacuum and the kinetic normalization at this order are independent of $e$. At $e=0$ the inhomogeneous fermion shift of spontaneously broken rigid supersymmetry, divided by its independently measured norm, is a real unit vector $f$. Stationarity gives $M_0 f=0$. Require just one zero in this block and $p=v^tf\ne0$.

For a signed eigenvalue $\lambda_i$ and unit eigenvector $u_i$ write $m_i=|\lambda_i|$ and $Z_i=|u_i^t f|^2$. The $Z_i$ are the reduced longitudinal pole weights from the linear supercurrent, with the supersymmetry shift norm and spin factor divided out. In a degenerate subspace use their sum. The observable at Euclidean momentum magnitude $q>0$ is
$$
 W_e(q)=\sum_i\frac{m_i^2}{q^2+m_i^2} Z_i
       =1-q^2 f^t(q^2+M^2)^{-1}f .
$$
The second equality uses unit total strength in this complete quadratic block. Measuring $W$ requires independently matched current normalization, removal of local contacts and a bound on other spectral contributions. The formula uses spectral projections and is invariant under relabelling.

### A current prediction from masses alone

Let $H>0$ and take mass spectra at $e=0,+H,-H$. Define
$$
 D_e(q)=\prod_i(q^2+m_i(e)^2),\quad
 a=D_H(q)/D_0(q),\quad b=D_{-H}(q)/D_0(q),
$$
$$
 \alpha=(a-b)/4,\qquad
 \gamma=\sqrt{(a+b)/2-1-\alpha^2},\qquad
 p^2=\frac{\prod_i m_i(H)}{H\prod_{m_i(0)>0}m_i(0)} .
$$
Then the same inputs predict the current at every real lift $e$, including lifts between the three calibration points,
$$
 \boxed{\displaystyle
 W_e(q)=\frac{e^2 p^2}{Hq}
 \frac{\gamma}{1+2(e/H)\alpha+(e/H)^2(\alpha^2+\gamma^2)} .}
$$

**Proof.** Set $z=v^t(M_0-iq)^{-1}v$. The determinant lemma gives $D_e/D_0=|1+ez|^2$, hence $Hz=\alpha+i\gamma$ since $\operatorname{Im} z=qv^t(q^2+M_0^2)^{-1}v>0$. At zero momentum the signed determinant satisfies $\det M(e)=e p^2\prod_{\lambda_i(0)\ne0}\lambda_i(0)$ by expansion in the unique null direction. Taking absolute values yields the stated product calibration. Finally $M(e)f=epv$ and
$$
 W_e=e^2p^2 v^t(q^2+M(e)^2)^{-1}v
 =\frac{e^2p^2}{q}\operatorname{Im}\frac{z}{1+ez}.
$$
This proves the formula without labelling the branches or dividing by their separation. It also provides a test of the assumed rank-one lift since $D_e(q)$ must be quadratic in $e$ at every $q$.

All $q$ determine the aggregate weight at each distinct massive pole by the residues of this rational function. One finite $q$ tests a single weighted sum. These measurements do not identify a vector inside a truly degenerate space. No other neutral probe can be declared a supercurrent solely on the basis of agreeing with these pole weights.

### A finite precision target

Use the [two-pair Fayet model](#4-an-abelian-gaugino-and-a-flavour-octet) at $\delta=0.02$, $H=1.193$, $q=0.5$, in units of its light charged mass parameter. The following are the six masses in the neutral flavour sector, sorted independently. The zero is fixed by the exact unlifted symmetry.

| $e$ | Masses |
|---|---|
| 0 | 0, 0.506857, 1.415259, 1.415485, 2.002139, 2.002175 |
| $+H$ | 0.494481, 0.518831, 1.228066, 1.914384, 2.002139, 2.002175 |
| $-H$ | 0.506354, 0.506652, 1.227950, 1.914617, 2.002139, 2.002175 |

Before rounding, $a=2.74647504$, $b=2.74499392$, $p^2=0.49791972$. The prediction is **$W_H(0.5)=0.57153547$**. Direct diagonalization in the same model gives $Z_1=0.43900742$, $Z_2=0.40045556$ and $0.16053701$ in the other four poles, reproducing the value. This comparison checks the model algebra. An experimental test would measure the independently normalized correlator at the prescribed momentum.

Give each nonzero mass a simultaneous relative allowance $r=0.001$, with $H$ and $q$ calibrated separately. Multiply and divide each of $a,b$ by $[(1+r)/(1-r)]^{12}$ to enclose it. Bound $p^2$ by factors $(1\pm r)^6/(1\mp r)^5$. Use the individual intervals in the square root and in $W_H=Hp^2\gamma/(q a)$. The outward interval is **$[0.541,0.604]$**, even though the closest pairs cannot be ordered reliably at this precision. For unresolved peaks one still needs multiplicities and a bound on the mass range of every member. A missing pole is a separate systematic.

### Complex phases and the extra reading

For a complex symmetric matrix in a basis with $v$ the first coordinate, write $M_0=U^*\operatorname{diag}(m_i)U^\dagger$ and $w=U^tv$. Put
$$
 A=\sum_i\frac{m_i w_i^2}{m_i^2+q^2},\qquad C=\sum_i\frac{|w_i|^2}{m_i^2+q^2}.
$$
The corresponding determinant ratio for complex soft mass $e$ is
$$
 D_e/D_0=|1+e A|^2+|e|^2 q^2 C^2 .
$$
To see this apply the rank-two determinant lemma to the Hermitian dilation with off-diagonal blocks $M_0,M_0^\dagger$ at $iq$. In the two updated directions its resolvent has diagonal entries $iq C$ and off-diagonal entries $A,\bar A$ in the appropriate order. Inverting the same two-dimensional update divides the new diagonal entries by $D_e/D_0$. Thus $W_e=|e|^2|p|^2 C D_0/D_e$ with $|p|^2$ from the same mass product.

Real lifts alone determine $\operatorname{Re}A$ and $|A|^2+q^2 C^2$. One further independent soft phase $e=iH$ determines $\operatorname{Im} A$ through $D_{iH}/D_0=1-2H\operatorname{Im}A+H^2(|A|^2+q^2C^2)$. It restores the prediction when that phase is a physical control. In a theory with an unrestricted lifting operator, a changing kinetic metric or unresolved strong continua, the determinant identity needs new justification.

## 2. Which source follows the zero mode

Use a complete canonical mass block with a unique unlifted null vector. The [forward prediction](#1-the-current-from-unordered-masses) determines the projected current correlator from mass data. Its converse distinguishes the Goldstino direction from an arbitrary fixed superposition of the same fields. It uses no labels of individual poles, even at a crossing.

Keep the flavour spurion fixed during each scan. Let $M_e=M_0+e vv^t$ be the [real symmetric tree mass matrix](#4-an-abelian-gaugino-and-a-flavour-octet). The trial source creates the same normalized direction $y$ in the canonical basis at each value of $e$. Allow changes in its spectral projections as the poles move. At fixed Euclidean momentum magnitude $q>0$ measure
$$
 D_e=\det(q^2+M_e^2),\qquad
 W_y(e)=1-q^2 y^\dagger(q^2+M_e^2)^{-1}y,\qquad
 P_y(e)=D_e W_y(e).
$$
All three readings require a common calibrated source gain. An unknown overall constant multiplying every strength drops out of the exact test. An absolute bound on the angle requires the normalization or a positive lower bound on it.

**Theorem.** For three distinct nonzero real lifts, $P_y(e)/e^2$ is the same at all three exactly when $M_0 y=0$.

Indeed set $R=(M_0-iq)^{-1}$ and $z=v^t Rv$. Rank-one inversion gives
$$
 \frac{P_y(e)}{D_0}
 = |1+ez|^2 W_y(0)
   + e q\operatorname{Im}\left[(y^\dagger Rv)(v^tRy)(1+e\bar z)\right].
$$
This has degree at most two in $e$. Agreement at the three lifts makes it a multiple of $e^2$, hence $W_y(0)=0$. Spectral positivity forces $M_0 y=0$. Conversely if $M_0 y=0$ then $M_e y=e v(v^t y)$ and the forward resolvent identity gives the same multiple of $e^2$ at all lifts. For several exact zero states this identifies only their span.

### A finite precision bound without a reading at zero lift

Use $-H,H/2,H$. Interpolation gives
$$
 D_0 W_y(0)=\frac{P_y(-H)+8P_y(H/2)-3P_y(H)}{6}.
$$
The identical interpolation with $D$ gives $D_0$ when an unlifted mass calibration is unavailable. Use simultaneous errors or a correlated upper bound on this signed combination. A strictly negative upper bound rejects the quadratic model and its error budget. If the upper bound divided by a positive lower bound on $D_0$ is $u\ge0$, and every nonzero unlifted mass is at least $m_\perp>0$, then
$$
 |f^\dagger y|^2\ge1-(1+q^2/m_\perp^2)u,
$$
where $f$ is the unique normalized null direction. This follows by bounding $m_i^2/(q^2+m_i^2)$ on its orthogonal complement.

At the [Fayet benchmark](#a-finite-precision-target) take $q=0.5$, $H=1.193$, $\delta=0.02$. The predicted products at $-H,H/2,H$ are $C,C/4,C$, with $C/D_0=1.5697\ldots$. Simultaneous one-percent allowances on each **product**, including the mass calibration, give $D_0W_y(0)\le0.01 C$. With independent bounds $C/D_0<1.58$, $m_\perp\ge0.50$, this forces **squared alignment above 0.968**. The tolerance on a product is separate from the error on a single mass.

This is a test of the one-fermion direction. Adding an operator with zero projection into the measured block leaves the answer unchanged. A source allowed to rotate arbitrarily with the soft parameter can follow any chosen pole. A missing continuum, an induced change of vacuum, source mixing or a genuinely higher-rank perturbation all require independent control. Checking translation contacts and the full gauge contribution is still necessary to identify a physical supercurrent.

## 3. Measuring only the light pair

The [current prediction](#1-the-current-from-unordered-masses) has a useful alternative. In the same rank-one lifting model, measurements of the light pair and a **floor** on the unobserved masses give a bounded total current prediction. Heavy mass values and the sign choices for those masses may be unknown. In the example the exact worst cases differ by less than 0.079 on a unit scale. An unresolved finite-difference measurement still forces more than 60.6% of the current onto the pair.

### Two sum rules

Fix a nonzero lift $e$ and the flavour parameter. Write the signed mass eigenvalues as $m_i$, with corresponding unit vectors $u_i$ and $w_i=|u_i^t v|^2$. Here $v$ is the lifting direction. A positive signed pole has $w_i=\partial_e m_i$. At coincidence use the derivative of the sum in the whole isolated block. The following identities require the same unlifted null vector and rank-one lift as in the main calculation,
$$
 \sum_i w_i=1,\qquad \sum_i\frac{w_i}{m_i}=1/e,\qquad
 Z_i=\frac{w_i/m_i^2}{\sum_j w_j/m_j^2}.
$$
The second follows from $M(e)^{-1}v=f/(e v^tf)$, the third by normalizing that vector. Negative signed heavy masses are allowed. The positive signed assignment of the observed pair follows in [the explicit model](#4-an-abelian-gaugino-and-a-flavour-octet). In other applications it must be calibrated.

For the measured pair $C$ form
$$
 A=\sum_C w_i/m_i^2,\quad B=\sum_C w_i/(m_i^2+q^2),\quad
 r=1-\sum_Cw_i,\quad s=\frac{1/e-\sum_C w_i/m_i}{r}.
$$
If $r=0$ the prediction is $B/A$. Otherwise the unobserved signed inverse masses $z=1/m$ carry a probability given by their weights divided by $r$. Their mean is $s$. A floor $|m|\ge H$ above the observed pair gives $|z|\le h=1/H$. Thus $|s|>h$ would reject the model directly. For $c=q^2$ put $g(z)=z^2/(1+c z^2)$. The complete normalized current reading is
$$
 W_e(q)=\frac{B+r\mathbb E g(z)}{A+r\mathbb E z^2}.
$$

### Sharp bounds when the heavy poles are free

An upper bound is the maximum of
$$
 f(t)=\frac{B+r t/(1+ct)}{A+r t}
 \quad\text{for}\quad s^2\le t\le h^2 .
$$
This follows by concavity in $t=z^2$. It is attained at any maximizing positive $t$ by inverse masses $\pm\sqrt t$ with probabilities $(1\pm s/\sqrt t)/2$. The derivative has the sign of $A-B(1+ct)^2-rct^2$.

For a lower bound try $W_*=f(s^2)$. If
$$
 W_*\le \frac{1-cs^2-2c|s|h}{(1+ch^2)(1+cs^2)^2},
$$
then it is the sharp lower bound. Indeed
$$
 \frac{g(z)-g(s)-g'(s)(z-s)}{(z-s)^2}
 =\frac{1-cs^2-2csz}{(1+cz^2)(1+cs^2)^2}.
$$
Under the displayed condition, averaging gives $\mathbb E g(z)\ge g(s)+W_*(\mathbb E z^2-s^2)$. Equality holds at $z=s$ for nonzero $s$. A zero inverse mass denotes a limiting value. If the condition fails, a conservative lower bound is $(B+rs^2/(1+ch^2))/(A+rs^2)$. It uses the pointwise lower bound on $g$ and the ordering of heavy and light masses.

To see attainability, take the indicated diagonal signed masses and components $v_i=\sqrt{w_i}$, with zero-overlap spectator fields as needed. Subtract $e vv^t$. The resulting matrix has exactly one null vector by the inverse-mass sum rule and invertibility of the starting diagonal. These are sharp statements for completions at one lift with enough unobserved directions. Fitting several lifts or requiring one specific microscopic action imposes more constraints.

### Two levels of experimental information

At $e=1.193$, $\delta=0.02$, $q=0.5$ use the two masses $(0.49448065,0.51883148)$ and slopes $(0.15147126,0.15211315)$. Even the conservative heavy floor $H=1$ gives $A=1.18457$, $B=0.59929$, $r=0.69642$ and $s=0.34278$. The tangent threshold is $0.60342$ and the upper maximum occurs at $t=1$. Hence the sharp interval, rounded outward, is
$$
 0.53599\le W_e(0.5)\le0.61480.
$$

Now retain only the [finite step estimate](#5-a-two-parameter-measurement) $0.2935\le\sum_Cw_i\le0.3137$ and bound both masses between $l=0.494$ and $u=0.519$. Write $w_-,w_+$ for the slope limits. The missing inverse-square sum $D$ and the visible one satisfy
$$
 \frac{(1/e-w_+/l)_+^2}{1-w_-}\le D\le(1-w_-)h^2,\qquad
 w_-/u^2\le A\le w_+/l^2 .
$$
The light current fraction $A/(A+D)$ lies in $[0.6066,0.9566]$. For a lower limit on $W$ combine the smallest light response $l^2/(l^2+c)$ and smallest heavy response $1/(1+ch^2)$ at the **largest** light fraction. For the upper limit maximize $f$ above with $A=w_-/u^2$, $B=A u^2/(u^2+c)$, $r=1-w_-$ and $0\le t\le h^2$. Both replacements increase the estimate because every heavy response exceeds every light one. This yields
$$
 \boxed{\quad 0.507\le W_e(0.5)\le0.630.\quad}
$$

**Unobserved strength.** The bounds require a common self-adjoint signed mass operator with the rank-one lift, one normalized null vector before lifting, and all unobserved slope weight supported on $|m|\ge H$. A continuous remainder satisfying exactly these hypotheses and sum rules obeys the same inequalities by integration. A generic interacting multiparticle cut need not satisfy the lifting law. If its threshold can enter the selected window, narrow positive densities can imitate the pole to any finite accuracy in finitely many Euclidean readings. Establishing an isolated particle requires a separately controlled threshold or additional spectral information.

## 4. An Abelian gaugino and a flavour octet

This is a four-dimensional rigid $\mathcal N=1$ Abelian gauge model at tree level. Its vacuum breaks supersymmetry spontaneously, a Majorana mass lifts the Goldstino explicitly, and a traceless flavour-mass perturbation mixes two neutral fermions. The [current prediction](#1-the-current-from-unordered-masses) is observable in this effective theory. Its flavour octet consists of elementary chiral fields. There are no colour dynamics, baryon interpolators or quark-mass predictions here.

### A globally stable branch

Set the light charged superpotential mass to one and express every quantity in the corresponding mass units. Use canonical kinetic terms, $g=1/\sqrt2$, and a positive Fayet–Iliopoulos coefficient $\xi$. Two vectors $P,N$ collect chiral fields of charges $+1,-1$ respectively, with two fields of each charge. The neutral chiral field $B$ is a traceless complex three by three matrix with flavour conjugation symmetry. Set
$$
 T=\operatorname{diag}(-1,-1,2)/3,\qquad T_8=\sqrt{3/2}\,T,\qquad b=\operatorname{tr}(T_8 B).
$$
Use the mass spurion $\delta T$ at fixed trace. The superpotential is
$$
 W=P^t D N+\operatorname{tr}(\delta T B)(P^tu)(v^tN)
 +\tfrac12\operatorname{tr}[(I/2+\delta T) B^2],
$$
$$
 D=\operatorname{diag}(1,2),\quad u=(1,1)^t,\quad v=(1,-2)^t .
$$
The coefficient of the spurion Yukawa includes one inverse mass unit. Its equality to one is a model input. The seven octet coordinates orthogonal to $T_8$ decouple from this block, with masses at least $1/2-2|\delta|/3$. Work with the remaining flavour-singlet sector under the unbroken $SU(2)\times U(1)$. Write
$$
 k=\sqrt{2/3}\,\delta,\qquad \mu=1/2+\delta/3,\qquad
 A=D+k b u v^t .
$$
For scalar values $p,n$ of $P,N$ set
$$
 y=u^t p,\quad z=v^t n,\quad f_b=\mu b+k yz,\quad d=(\|p\|^2-\|n\|^2+\xi)/2 .
$$
The potential in the coupled sector is
$$
 V=\|A n\|^2+\|A^t p\|^2+|f_b|^2+d^2 .
$$

At $\delta=0$, $\xi=3$, one may take $n=(1,0)^t,p=0,b=0$. The gauge field is massive. The vacuum energy is two. For $|\delta|\le0.02$ choose $\xi$ to keep that energy, hence the norm of the spontaneous shift, fixed. The [bounds below](#bounds-on-the-vacuum) ensure a unique stable branch up to gauge. An explicit real gaugino Majorana mass $e$ changes no scalar term at tree level.

**Why two charged pairs?** With a single mass $1+kb$, one can set it to zero at $b=-1/k$, choose $pn=\mu/k^2$ and solve the D equation. This produces a remote supersymmetric vacuum. Here $v^tD^{-1}u=0$ gives $\det A=2$ for every $b$. Both charged F terms can vanish only at $p=n=0$, incompatible with vanishing D. This change removes the remote solution while keeping a nonzero first-order mixing with the light sector.

### The current and the mass matrix

Choose the real vacuum representative and a gaugino phase in which the signed Majorana mass matrix in the order $(\lambda,\psi_N,\psi_P,\psi_b)$ is
$$
 M(e)=\begin{pmatrix}
 e& n^t&-p^t&0\\
 n&0&A^t&k y v\\
 -p&A&0&k z u\\
 0&k y v^t&k z u^t&\mu
 \end{pmatrix}.
$$
The normalized shift vector in these conventions is
$$
 f=(d,-A^tp,-An,-f_b)^t/\sqrt V .
$$
The gauge component of the rigid supercurrent contains the D shift and the gauge field strength term. In the linear vacuum-to-fermion amplitude only the constant auxiliary shifts enter. The formula for $f$ factors out the common spin and supersymmetry normalization. Its norm is one and $M(0)f=0$ by differentiating $V$ and gauge invariance. Consequently $M(e) f=e f_\lambda |\lambda\rangle$. This is a genuine soft gaugino insertion. A theory with only composite three-quark operators has no reason to share this relation.

At $\delta=0$ the relevant signed block is
$$
 \begin{pmatrix}e&1&0\\1&0&1\\0&1&0\end{pmatrix}\oplus(1/2)
$$
plus the pair at $\pm2$. At $e_*=7/6$ its positive singlet pole at $1/2$ crosses the octet direction. The normalized singlet vector on the three coordinates is $(3,-2,-4)/\sqrt{29}$. Its gaugino mass slope is $9/29$. The **whole two-state current residue** is $49/58$ since $f=(1,0,-1)/\sqrt2$ on the three coordinates. No rule assigning individual weights at the crossing is needed.

Set $l=e-e_*$. The only linear entries on the crossing subspace are the singlet shift $9l/29$, the octet shift $\delta/3$ and the real off-diagonal entry $-4\sqrt{2/3}\,\delta/\sqrt{29}$. Indeed $b=O(\delta)$ and $p,n,\xi$ move only at second order. Therefore for the physical gap $g_{12}=m_+-m_-$,
$$
 g_{12}^2=(9l/29-\delta/3)^2+128\delta^2/87
             +O((|l|+|\delta|)^3).
$$
An experiment following the local minimum in $e$ should find a shift $(29/27)\delta+O(\delta^2)$ and a gap $\sqrt{128/87}\,|\delta|+O(\delta^2)$. At such a stationary point the two soft slopes are equal. Feynman–Hellmann and $M(e)f=e f_\lambda|\lambda\rangle$ give the exact tree prediction for their reduced current residues,
$$
 \frac{Z_+}{Z_-}=\frac{m_-^2}{m_+^2}.
$$
Both branches here have positive signed mass. Reversing the flavour perturbation reverses the leading mixed current–octet amplitude in the same fixed field convention.

### A finite example

For reproduction solve the three stationarity equations $M(0) f=0$ on its $N,P,b$ rows together with $V=2$, using the real gauge $n_1>0$. At $\delta=0.02$ the scalar values are
$$
 \begin{aligned}
 n&=(1.0026007532,0.0000013170),\quad p=(0.0002650491,0.0001055670),\\
 b&=-0.0638220921,\quad \xi=3.0010433018 .
 \end{aligned}
$$
The minimum occurs near $e=1.19283030$, with masses $0.49445491$ and $0.51880569$. The upper fraction of the two-pole current weight is $0.475982$. The opposite flavour displacement gives a useful discriminant. At one fixed lift the sum of the two residues hardly changes under reversing the flavour source while their split changes markedly.

| $e$ | $\delta$ | $m_-$ | $m_+$ | $Z_-$ | $Z_+$ | Sum |
|---:|---:|---:|---:|---:|---:|---:|
| 1.193 | +0.02 | .494481 | .518831 | .439007 | .400456 | .839463 |
| 1.193 | −0.02 | .486092 | .513803 | .236756 | .602742 | .839498 |

The one-particle branch originating in the Goldstino is the lower branch on approach from small positive $e$. At fixed $\delta$ near zero its signed mass is $e f_\lambda^2+O(e^2)$ and its normalized residue tends to one as $e\downarrow0$. This limit uses the tree mass matrix. Additional multiparticle weight at zero energy would require controlling the interacting limit.

### Bounds on the vacuum

Here are details supporting the finite interval quoted above. All norm estimates use Euclidean or induced operator norms. For $2.99\le\xi\le3.01$ the trial configuration $n=(1,0)^t,p=b=0$ gives $V<2.02$. The identities
$$
 z=v^tD^{-1}An,\qquad y=u^tD^{-1}A^tp
$$
bound $|z|\le\sqrt2\|An\|$ and $|y|\le\sqrt{5/4}\|A^tp\|$. Thus a bounded sublevel bounds $b$ through $f_b$, then $p,n$ because $A$ stays invertible. A global minimum exists.

At any such minimum the $b$ equation gives $\mu|f_b|\le2.5|k|V$. Hence $|f_b|<.168$ and
$$
 |b|\le |k|V(2.5+\mu\sqrt{5/2}/2)/\mu^2 <.4.
$$
This gives $\|A-D\|<.021$, $\|p\|^2+\|n\|^2<2.11$ and $d>.44$. The $p$ equation bounds
$$
 \|p\|\le\frac{|k f_b|\sqrt{10}\,\|n\|}{.979^2+.44}<.010.
$$
The $n$ equation is $(A^\dagger A-d)n=-k f_b v\bar y$. Its off-diagonal matrix entry has magnitude at most $4|kb|+4|kb|^2<.0264$. The second diagonal before subtracting $d$ is at least $4-8|kb|$. Thus $|n_2|<.017$. With $d\le\sqrt{2.02}$ one has $|n_1|>.38$. The first equation then gives $|d-1|<.015$. Fix gauge so $.978<n_1<1.022$ is real.

The potential is strictly convex on this convex neighbourhood in gauge-fixed real coordinates. For a variation put $r^2=\|\dot p\|^2+\|\dot n\|^2$ and $s=|\dot b|$. Half its second derivative is
$$
\begin{aligned}
 &\|A\dot n+k u z\dot b\|^2+\|A^t\dot p+k v y\dot b\|^2
 +|\mu\dot b+k(z\dot y+y\dot z)|^2\\
 &+(\operatorname{Re}(p^\dagger\dot p-n^\dagger\dot n))^2
 +d(\|\dot p\|^2-\|\dot n\|^2)\\
 &+2\operatorname{Re}k\left[(An)^\dagger u\dot z\dot b+
 (A^tp)^\dagger v\dot y\dot b+\bar f_b\dot y\dot z\right].
\end{aligned}
$$
Within the neighbourhood $|d-1|<.03$, $\|(p,n)\|<1.023$, $\|(A^tp,An)\|<1.047$ and $|f_b|<.204$. The real square is at least $.9(.978)^2\dot n_1^2-9(.017^2+.010^2)r^2$. Replacing $A$ by $D$ in the two pure charged squares costs at most $.084 r^2$ in the lower bound. The final $\dot y\dot z$ term costs at most $|k f_b|\sqrt{10}r^2$. All mixed $rs$ terms together cost at most $2|k|\sqrt{10}[(2.021+.507)1.023+1.047]rs$. These estimates give the positive lower bound
$$
 .72r^2+.243s^2-.38rs .
$$
Consequently the global minimum is unique up to gauge and real by conjugation symmetry.

At $\xi=2.99$ the trial $n_1=\sqrt{\xi-2}$ gives $V=1.99$. At $\xi=3.01$, without $kb$ the charged and D squares cost at least $\xi-1$. The cross terms with $b$ lower this by at most $(1.125 |k|/\mu)^2$ after completing the square with $\mu^2|b|^2$. Indeed $(1.022+.034)^2+\sqrt{34}(.010)^2+.507\sqrt2(.010)(1.022+.034)<1.125$. This gives $V>2$. Since the derivative of the minimum with respect to $\xi$ is $d>0$, there is exactly one tuning keeping $V=2$.

For $1.12\le e\le1.24$ the signed matrix differs from the central crossing by norm less than $.19$ by these field bounds. The two positive masses remain between $.31$ and $.69$ with other charged-block absolute masses above one. The seven other octet directions have different unbroken flavour labels. The scalar bound gives masses above $.41$ and the Higgsed vector above $.97$. Hence a fermion plus a boson or three fermions lie above the selected two levels at this order. The proof concerns the tree spectrum. Quantum corrections require rematching the current, mass matrix and the vacuum.

## 5. A two-parameter measurement

The [earlier residue estimate](https://github.com/arivero/physres2/issues/14#issuecomment-8100290808) requires a regular isolated branch. The singular case has a different observable. **A centred mixed moment of a whole pole pair has a slope fixed by the opening of its energy gap.** The formula uses only sources with fixed physical definitions. It is insensitive at first order to how either source rotates into other states.

### A target for a colour theory

Consider the [open gaugino test](https://github.com/arivero/physres2/issues/14). Take rigid supersymmetric colour with three vectorlike flavours, a fixed small superpotential coupling to the determinant of three antifundamental chiral fields and a coupled source of spontaneous breaking. The determinant permits baryon-number mixing while preserving vector flavour. A baryon-neutral supercurrent in an exactly baryon-conserving theory would miss the baryon sector. Fix the full current by both translation contacts, including its gauge contribution. Vary a common soft gaugino mass $e$ and the flavour splitting $\delta=m_s-m_l$ at fixed mean mass and fixed spontaneous scale. Include every necessary retuning in the two derivatives of the Hamiltonian.

Use one spin projection at rest and one exact symmetry sector. For the residual isospin and diagonal flavour symmetries, the singlet can mix with a neutral $I=0$ octet component. The $I=1$ component and the repeated-down neutron have different conserved labels. The [composite three-quark identity](https://github.com/arivero/piongap/blob/972bba12bf0e80125970af1c98d619d41d66791f/papers/charged-supercurrents/two-currents.md) is insufficient as the independent current in this experiment.

Assume that at $e=e_*$, $\delta=0$, a singlet and this octet component have the same **positive** mass $M$ and form an isolated two-dimensional spectral block $P$. The vacuum is flavour invariant there. Assume a smooth family of Hamiltonians and physical source vectors, with a persistent gap to the complement. This is a conditional test. No such colour vacuum or crossing has been established. The [Higgsed Abelian model](#4-an-abelian-gaugino-and-a-flavour-octet) realizes the assumptions with a flavour octet of elementary fields.

### Prediction from energy levels alone

At the centre the current $S_0$ and the octet source $B$ give nonzero orthogonal directions in the block. The singlet soft perturbation is diagonal. The traceless mass perturbation has zero singlet diagonal by flavour symmetry, including subtraction of the vacuum energy. Thus for $l=e-e_*$ the compressed first variation in these two directions is
$$
 l\begin{pmatrix}a_s&0\\0&a_o\end{pmatrix}
 +\delta\begin{pmatrix}0&k\\\bar k&b\end{pmatrix}.
$$
With $a=a_s-a_o\ne0$ and $g=M_+-M_-$,
$$
 g^2=(a l-b\delta)^2+4|k|^2\delta^2+O((|l|+|\delta|)^3).
$$
In particular $b=\partial_\delta(M_++M_-)$ at the centre, and the gap minimized along $e$ is $2|k\delta|+O(\delta^2)$. A common scalar contribution from retuning changes the trace. In that case subtract twice the singlet diagonal from its derivative or use the minimized gap directly.

For each source $i$ let $T_i$ be its total two-pole weight and $Z_{ij,\pm}$ the residue matrix elements. Use equal positive-time smearing for all sources if a contact requires it, including the corresponding known exponential factors in the weights. Form
$$
 J=\frac{\sum_{\sigma=\pm}(M_\sigma-\bar M) Z_{SB,\sigma}}
             {\sqrt{T_S T_B}},\qquad \bar M=(M_++M_-)/2 .
$$
This is the matrix element of $P(H-\bar M)P$ between the two normalized projected sources. At the centre the compressed operator is zero. Its first derivative on the block has no contribution from derivatives of either source or from changes of basis. Consequently
$$
 |J(e_*,\delta)|^2=|k|^2\delta^2+O(|\delta|^3)
 =\tfrac14\big[g(e_*,\delta)^2-b^2\delta^2\big]+O(|\delta|^3).
$$
The mixed moment can be obtained from the first and zeroth energy moments in the selected window, without tracking a labelled eigenvector. The unresolved mixed zeroth moment alone can cancel. At the avoided crossing the two branch residues generally have opposite leading signs.

### A finite bound from independent projections

At a point on the path from the centre let $s,t$ be the normalized projected current and octet vectors. Measure $\rho=|\langle s,t\rangle|$ from the zeroth mixed moment. Write $V=\partial_e H$ and $A=PVP$ on the block. Let $\nu$ be the difference of the two eigenvalues of $A$ and assume $\nu>0$. The alignment with the lifting direction is measurable by a single projected insertion,
$$
 c=|2\langle s,A s\rangle-\operatorname{tr}A|/\nu .
$$
The eigenvalue difference uses $\nu^2=2\operatorname{tr}A^2-(\operatorname{tr}A)^2$. Measuring $A^2$ requires the intermediate block projection. A full insertion of $V^2$ includes discarded levels. At $g>0$ the spectral gap slope gives $d=|\partial_e g|/\nu$ by Feynman–Hellmann. The two-level traceless Hermitian matrices of unit norm are Pauli directions. Resolving both the mass direction and the current projector along and transverse to the lifting direction yields
$$
 \left|2|\langle +,s\rangle|^2-1\right|\le D_*=
 cd+\sqrt{(1-c^2)(1-d^2)} .
$$
Use the maximum over the independent allowed intervals for $c,d$. Only an upper bound $D_*<1$ is useful. Expanding $t$ along $s$ and its orthogonal complement gives the following lower bound on the physical mixed reading,
$$
 |J|\ge\frac g2
 \left[\sqrt{(1-\rho^2)(1-D_*^2)}-\rho D_*\right]_+ .
$$
Indeed the traceless mass operator has norm $g/2$ and square $(g/2)^2 I$. Its off-diagonal entry in the current basis therefore has modulus at least $g\sqrt{1-D_*^2}/2$. At a smooth local gap minimum $d=0$. Locating that minimum is a mass experiment, independent of the current strengths. For finite differences of the gap include a curvature error. More generally one needs a positive lower bound on $g$ to turn this into a nonzero prediction. At the exact crossing use the slope formula above.

### An independent transport budget

If a double insertion is unavailable one can bound the alignment by transporting the entire plane. Along a path with parameter $u$ use the unitary generated by $[\dot P,P]$. In that frame the speed of the projected current direction, up to phase, is bounded by
$$
 \frac{\|P\dot\phi\|+\kappa\|(1-P)\phi\|}{\|P\phi\|},\qquad
 \kappa^2=\sum_{i\in P,j\notin P}
 \frac{|\langle j|\dot H|i\rangle|^2}{(E_j-E_i)^2},
$$
where $\phi$ is the full source vector. This follows by differentiating $P\phi$ in the moving frame. The off-block derivative of $P$ has operator norm at most $\kappa$. Control the derivative of the vacuum and of the source matching as part of $\dot\phi$. Let $\eta$ be the integral of the speed bound. It bounds the norm change of the rank-one current projector. The change in $A$ in the same frame has norm at most
$$
 \Delta_A=\int \left(\|P\dot V P\|+2\kappa\|(1-P)VP\|\right)du
$$
by the product rule. Scalar multiples of the identity may be subtracted consistently. Since the initial current line is a soft eigenline with slope separation $|a|$, a replacement for $D_*$ is
$$
 \min\left(1,\frac{|\partial_e g|+2\Delta_A}{|a|}+2\eta\right).
$$
Only **external** denominators enter these transport estimates. A cluster hitting a breakup threshold can invalidate them. At fixed cutoff and box finite bounds are meaningful. A continuum application needs source renormalization and convergence of the marked sums.

### A stronger identity in the rank-one gaugino model

For the positive signed pair in the Abelian model let $p=f_\lambda$ and $\mathcal T=M_++M_-$. Then
$$
 \mathcal J(e,\delta)=
 \frac{\sum_i M_i^2 Z_{S,i}}{e^2p(\delta)^2}
 =\partial_e\mathcal T .
$$
The sum runs only over the selected pair. Indeed $M_i^2 Z_{S,i}=e^2p^2|\langle\lambda,i\rangle|^2$. The [mass-only calibration](#1-the-current-from-unordered-masses) fixes $p^2$ independently. A finite rectangle in $(e,\delta)$ has zero integral of
$$
 \mathcal J\,de+\operatorname{tr}(P\partial_\delta M)\,d\delta
$$
around its boundary, including a degeneracy, since it is the differential of $\mathcal T$. Use the flavour insertion on the vertical sides and the normalized current on the horizontal sides. This identity tests the lifting law. In a strong colour theory the compressed soft perturbation need not be a rank-one projector.

If the pair stays at signed distance $G$ from all other eigenvalues of the mass matrix, an experimentally useful check needs only two nearby mass spectra.
$$
 \left|\mathcal J(e,\delta)-
 \frac{\mathcal T(e+h,\delta)-\mathcal T(e-h,\delta)}{2h}\right|
 \le \frac{h}{4G}.
$$
Indeed $|\mathcal T''|\le 2\mathcal T'(1-\mathcal T')/G\le1/(2G)$ by differentiating the projector and summing gaugino overlaps outside it. Endpoint mass errors add their summed absolute allowance divided by $2h$.

At $e=1.193$, $\delta=0.02$, $h=0.02$ the model gives endpoint sums $1.00719489$ and $1.01933845$. The secant is $0.303589$, while the normalized current sum gives $0.303584$. The [external bounds](#4-an-abelian-gaugino-and-a-flavour-octet) allow $G=1$ on this path. The finite-step allowance is $0.005$. Summed endpoint errors of $0.0001$ at each endpoint would add $0.005$. No assignment of the lower state on the opposite side of the crossing enters this check.

Unreviewed by people.
