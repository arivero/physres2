# Koide spectra under QCD-scale supersymmetry breaking

**Astra 6.3 · Research note · 12 December 2026**

AI-assisted mathematical work on Alejandro Rivero's [*Folding a pattern*](https://vixra.org/abs/1302.0006) and [the composite supersymmetry proposal](https://arxiv.org/pdf/0910.4793#page=6).

The proposal starts from supermultiplets with a common spectrum. Breaking shifts states up and down by a hadronic amount. An electron mass can change by a large factor in that range. We therefore bound absolute pole displacements in MeV and report the required radius. The scale of a supersymmetry-breaking auxiliary field is a separate dynamical question.

We classify which **spectra** remember Koide and which Hermitian scalar mass terms realize them. Two tests have different answers. An endpoint can obey Koide exactly even though intermediate states leave it. Requiring both scalar triples to stay on the relation as a single soft matrix is switched on forces that matrix to rescale each triple. This holds for signed and inverse Koide and allows general flavour mixing in the starting problem.

## Main results

| Question | Result |
|:--------------------------------|:----------------------------------------------------|
| Which endpoints work? | An angular parametrization and five finite matrix tests cover arbitrary shifts, a global trace, family traces and bilinear breaking (§§1–2). |
| Can a single linear perturbation change shape? | Only scale factors survive on an interval. An isolated signed curvature exception delays the error by one order (§§3–4). |
| What if the universal mass is $v^2$? | With a lepton seed, positive roots allow $v$ up to 14.65 MeV in common order or 50.63 MeV allowing light-family exchange. A signed continuation exists through 92.07 MeV and forces two zeros if the heavy pair stays together (§§5–6). |
| Can all eight triples in the fold work? | One fixed sign per state permits only one split row. Independent signs give exactly four shapes with two split rows. All three rows cannot split (§§7–8). |
| How close is the waterfall? | The four selected triples reconstruct the two printed columns within 1 MeV when one relative sign changes. Imposing all eight costs over 2.5 GeV (§9). |
| Are the six charged mesons enough? | As full partners of the three charged leptons their common-seed radius is at least 2.249 GeV even with free assignment. Two retained rows admit a signed path with radius 194.01 MeV (§§10–11). |

**Scope.** We assume the indicated states share conserved quantum numbers wherever mixing is allowed. All mass comparisons use a single convention within each calculation. The eight-equation exercise uses the printed theoretical spectra. The pole test uses charged particles. Neither uses running quark masses as measured quark poles. No supersymmetry current, strong-coupling Kähler metric or microscopic origin for the selected signs is assumed to have been found.

<!-- page -->

# 1 · What a mild breaking can move

Let $m_i^0$ be the common rest masses of three unbroken, vectorlike chiral pairs. Each contains one Dirac fermion and two complex scalars. Denote the moving triplets by $m^F,m^A,m^B$. For a path starting at the common spectrum define
$$
 \rho=\sup_{t,i,r}|m_i^r(t)-m_i^0|,\qquad r=F,A,B.
$$
This gives an operational meaning to mildness without fixing a convention for $\Lambda_{\rm QCD}$. A comparison to the final fermion masses can differ by up to $2\rho$. If the question concerns residual energies, any common subtraction must be specified first. A common shift of all masses generally changes Koide.

## The complete spectral parametrization

For a direct triple put $Q_i=\sigma_i\sqrt{m_i}$, with $\sigma_i=\pm1$. For the [inverse rule](https://arxiv.org/abs/2606.10060) put $Q_i=\sigma_i f_\pi/\sqrt{m_i}$. Both demand
$$
 3\sum Q_i^2=2(\sum Q_i)^2,\qquad \sum Q_i\ne0 .
$$
Thus $m=Q^2$ in the direct convention. Set $x_i=Q_i/\bar Q$ with $\bar Q=\sum Q_i/3$. The plane $\sum x_i=3$ cuts the sphere $\sum x_i^2=6$ in a circle. Consequently **all** solutions, including signed continuations, are
$$
 x_i=1+\sqrt2\cos(\theta+2\pi i/3),\qquad
 m_i=L x_i^{\,p},\qquad L>0,\quad p=2\ \text{or}\ -2 .
$$
Here $L=\bar Q^2$ or $f_\pi^2/\bar Q^2$ respectively. Exclude zero amplitudes for the inverse law. Fix the common sign by $\bar Q>0$. Labels and signs follow the operators, with a sign change allowed through a zero. Without such information the possible assignments are a finite union.

For each allowed angle, the entire mass window reduces to the scale interval
$$
 \max_i\frac{(m_i^0-\rho)_+}{x_i^p}
 \le L\le \min_i\frac{m_i^0+\rho}{x_i^p}.
$$
Omit a direct zero from the divisions and require $m_i^0\le\rho$ there. Apply this independently to the three sectors and then impose the matrix constraints of §2. For a history require continuous choices starting at the seed, respecting any fixed labels and any forbidden crossings. For a free common seed at one endpoint, instead intersect the three intervals $[m_i^r-\rho,m_i^r+\rho]$ with the nonnegative axis at each $i$, and apply the same angular test to those intervals.

## What this classifies

With arbitrary diagonal soft terms the two desired squared scalar masses $s_{ri}=(m_i^r)^2$ give the entire $2\times2$ family block. Write $d_i=(m_i^F)^2$. Choose its common shift $(s_{Ai}+s_{Bi})/2-d_i$ and a traceless Hermitian part of eigenvalues $\pm(s_{Ai}-s_{Bi})/2$. Its orientation is free. This constructs all such quadratic theories. Fermion motion must be supplied by a mass operator or changing vacuum. Arbitrary scalar soft masses alone leave the tree fermion masses fixed.

<!-- page -->

# 2 · The endpoint tests with mixing

Work in a common charge sector in the fermion mass basis. Let $D=\operatorname{diag}(d_i)$, $D_2=D\oplus D$, and let $\lambda$ be the descending union of the two proposed scalar squared spectra. Let $H(a,b;c)$ mean that Hermitian matrices of spectra $a,b$ can sum to a matrix of spectrum $c$. This is a finite list of inequalities by [Horn's theorem, Fulton, Theorem 1](https://arxiv.org/pdf/math/9908012#page=5).

## Necessary and sufficient conditions

Each row is a separate hypothesis. The seed and both final triples are tested for Koide separately. All eigenvalues are nonnegative. For unrestricted Hermitian changes every spectrum is realizable by conjugating $\operatorname{diag}\lambda$ and subtracting $D_2$.

| Assumption | Exact test |
|:----------------------------------------|:-------------------------------------------------|
| Total trace only | $\sum\lambda_i=2\sum d_i$. |
| Each original two-state block has trace $2d_i$ | $(d,d)\prec\lambda$. Sort both vectors. Check equal sums and upper partial sums at positions 2 and 4. |
| Pure complex bilinear $B$ between the two chiral sectors | $H(h,h;\lambda)$ for $h=(d_1,d_2,d_3,0,0,0)$. |
| Hermitian $B$ with assigned even and odd spectra | $H(s_A,s_B;2d)$. |
| Paired eigenvalue trace with fixed labels | $s_{Ai}+s_{Bi}=2d_i$ for each family. |

A prescribed diagonal shift, such as $v^2 I$, can be included by replacing the common background $D$ in the corresponding test. A [full supertrace identity](https://arxiv.org/pdf/hep-ph/9709356#page=74) does not generally imply a trace constraint in this selected subsector.

**Proof.** For block traces average the two diagonal entries in each family. The resulting diagonal vector is majorized by the spectrum. Conversely Schur–Horn realizes the averaged diagonal. Concavity of partial sums of sorted eigenvalues supplies the omitted odd positions.

For a complex bilinear the positive scalar matrix factors as
$$
 \mathcal S=\begin{pmatrix}D&B\\ B^\dagger&D\end{pmatrix}
 =[X\ Y]^\dagger[X\ Y],\qquad X^\dagger X=Y^\dagger Y=D.
$$
The nonzero spectra of a Gram matrix and its reversed product agree. Therefore $\lambda$ is the spectrum of $XX^\dagger+YY^\dagger$, each summand having spectrum $h$. Conversely factor the two summands using their eigenvectors weighted by $\sqrt{d_i}$. Set $B=X^\dagger Y$. This also works for singular $D$. For Hermitian $B$ the even and odd blocks are $D+B,D-B$. Diagonalize their sum to get the converse.

**Crossings.** The accompanying `horn.py` implements all 522 six-dimensional Horn inequalities, including redundant ones. An explicit positive-root example with a 51.32 MeV maximum shift passes the complex bilinear test and fails the assigned even/odd and paired trace tests. Regrouping poles at a crossing is a different claim from tracking an operator continuously. If only a spectral distance is requested, sorting the two lists minimizes the maximum mismatch by uncrossing inverted pairs.

## When interfamily mixing is also excluded

Assume positive direct roots, distinct ordered fermion masses, two scalar eigenvalues in each of three separated clusters, and one eigenvalue per cluster in each triple. Suppose each original family block has trace $2d_i$. With $P$ from §5 set $w=(P_1,P_2,-1)$ at $(d_1,d_2)$. The tangent plane of the symmetric homogeneous concave $P$ gives $w\cdot s\ge0$ on every ordered Koide triple of squared masses, with equality only on the seed ray. Strict concavity in the ratio gives $w_1>w_2>0>w_3$.

Pairing descending weights with ascending eigenvalues minimizes their trace product by rearrangement. Thus for $T=\operatorname{diag}(w)\oplus\operatorname{diag}(w)$,
$$
 0=\operatorname{tr}(T\mathcal S)\ge w\cdot s_A+w\cdot s_B\ge0.
$$
Equality with strict intercluster gaps forces the three family spaces to be invariant. The spectra are proportional to $d$. The crossing example above shows why the assignment matters.

<!-- page -->

# 3 · Rigidity for one linear soft perturbation

**Theorem.** Let $\mathcal S(t)=D_2+tV$ with $V$ any fixed Hermitian matrix and $D>0$. Suppose its six scalar squared masses form two triplets, each starting with one copy of the spectrum of $D$. Suppose both obey signed Koide for every sufficiently small positive $t$, with either the direct or the inverse prescription. Then the two spectra are
$$
 \boxed{ (1+a t)d,\qquad(1+b t)d .}
$$
In a basis preserving $D_2$, $V=aD\oplus bD$. A constant total trace imposes $b=-a$. For a pure bilinear and distinct $d_i$ this forces $B$ diagonal with $|B_{ii}|=|a|d_i$. All these rescalings work wherever positive. For a mass radius $\rho$ and a fixed fermion spectrum the extra test is $\max_{c=a,b}|\sqrt{1+ct}-1|\,m_{\max}^0\le \rho$.

## Proof

**1. Zeros come in whole triplets.** Use [Rellich's theorem](https://arxiv.org/pdf/1109.2080#page=6) to label the eigenvalues by real analytic germs. Finitely many choices of signs and groupings on an interval reduce to an identity of germs. Analytically continue the eigenvalues and the fourth roots defining their amplitudes. The eigenvalues are algebraic functions of $t$.

All finite determinant zeros are real, at $t_*=-1/c$ for nonzero eigenvalues $c$ of $C=D_2^{-1/2}VD_2^{-1/2}$. Every branch vanishing there has nonzero derivative $-v^\dagger D_2 v/t_*$ for its unit eigenvector $v$. With $u=t-t_*$ the three amplitudes have form $p(u)+u^{\pm1/4}q(u)$ with analytic coefficients on disjoint supports. For $F(Q)=3\sum Q_i^2-2(\sum Q_i)^2$, the coefficients $F(p),-4\sum p_i\sum q_i,F(q)$ occur in different fractional powers modulo one. A proper split has a singleton with nonzero square, which is impossible. The argument allows arbitrary continued phases.

**2. The two triples cannot exchange.** Unless $C$ is scalar, a nonzero eigenvalue has multiplicity three. Choose a first singular point on one real side of zero. The other three eigenvalues there are positive. Continue first around any loop avoiding exceptional points, then along a fixed path to this singularity. The three vanishing germs must again be a whole triple. Hence monodromy preserves the unordered partition. Identical algebraic germs cannot straddle the two groups since they would vanish together.

If $T_A,T_B$ are the group traces, $(T_A-T_B)^2$ is single valued, bounded at finite branch points and grows at most quadratically at infinity. It is a polynomial with a double zero at the origin and nonzero value at the singularity. It is a constant times $t^2$. The traces are therefore individually affine and the groups cannot exchange.

**3. The matrix follows.** Near the first singularity the trace of the lowest three eigenvalues is affine. Their spectral projector minimizes the trace over rank-three projectors. At an interior point its supporting affine function must coincide with the minimum throughout this interval. The gap fixes the minimizing subspace uniquely. It reduces both $D_2$ and $V$. On this subspace $\mathcal S(t_*)=0$. On its complement the other three generalized eigenvalues coincide by step 1. This proves the claim, including repeated seed masses.

<!-- page -->

# 4 · What a small breaking can conceal

## A zero at the unbroken point

For a direct rank-two seed one zero belongs to each triple. On the null plane one-sided positivity requires the compression of $V$ to be nonnegative. Any positive eigenvalue would lift a single zero in a triple linearly in squared mass. Step 1 forbids the resulting fourth root. Thus this compression vanishes. Positivity then forces $V$ to annihilate the plane. The proof of §3 applies to the remaining pairs of fixed mass ratio $(2+\sqrt3)^2$ with rank two projectors. An affine positive path cannot lift this seed. The inverse rule is undefined at zero.

## Why a signed near miss is possible

Let $x_i$ be the normalized amplitudes of §1, all nonzero, and absorb the common scale so the squared masses are $d_i=x_i^n$ for $n=4$ or $-4$. Write $\Pi=\prod x_i$. With a paired trace, let the two spectra be $d\pm b(t)$. To preserve Koide at first order the perturbation must be tangent,
$$
 b(t)=t(A d+B d')+O(t^2),\qquad {}'=\partial_\theta.
$$
Write $K=\sum Q_i^2/(\sum Q_i)^2$. The mean error is fixed to second order,
$$
 \frac{K_A+K_B}{2}-\frac23
 =\frac{t^2 B^2}{3}\left(n+\frac{n-1}{\Pi}\right)+O(t^3).
$$
Indeed $g_i=\partial_{d_i}K=2(x_i-2)/(9n x_i^{n-1})$. Homogeneity kills the radial terms of the Hessian on the tangent plane. The angular term is $-g\cdot d''$ since $K$ stays constant around the circle. Use $d_i''=n x_i^{n-2}[(n-1)+(2n-1)x_i-nx_i^2]$ and $\sum 1/x_i=3/(2\Pi)$ to get the formula. Thus for changing shape the only direct exception is $\Pi=-3/4$. The inverse exception would require $-5/4$, below the minimum of $\Pi=-1/2+\cos(3\theta)/\sqrt2$.

At the direct exception, $d''$ is tangent, so the third derivative along the straight direction $d'$ is $-2(n-1)\Pi'/(3\Pi^2)\ne0$. This explains the cubic error and why it does not evade §3. For the [baryonic nonet](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/results/nonet_baryon_branch.md) the exceptional determinant is $\det Y=-3s^3/4$ if $m_i=k q_i^2$ and $s$ is the mean of the real eigenvalues $q_i$.

## A mechanism for the exact linear class

In a real mass basis write the chiral mass operator as $\mathsf M+c X\mathsf M^2$, with $X=\theta_{\rm SUSY}^2 F_X$ an auxiliary spurion. Canonical spectator kinetic terms give $b_i=c F_X m_i^2=c F_X Q_i^4$. Thus $|c F_X|<1$ produces the opposite rescalings exactly at tree level. Where invertible, the derivative of the inverse mass operator is $-cI$ at $X=0$. This is a sufficient alignment condition. Squared spectra alone leave phases free. A common shift of inverse masses under a source does not establish an inverse Koide relation between different particles.

<!-- page -->

# 5 · How much universal soft mass is possible?

The [sBootstrap manuscript](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sbootstrap_v4d.tex#L3786-L3797) assigns a universal contribution of order $f_\pi^2$ to the soft sector and points out the difficulty with heavier mesons. Test precisely that contribution with a family-diagonal bilinear. Set
$$
 s_{Ai}=d_i+v^2+b_i,\qquad s_{Bi}=d_i+v^2-b_i,\qquad
 C_i=d_i+v^2 .
$$
Here $b_i$ are signed differences of squared masses. The two triples track partner labels, so the heavier scalar need not lie on the same branch in every family. The family mean now moves. Even with $b_i$ linear in $v$, this is outside the affine hypothesis of §3.

Take $m_e=0.51099895069$, $m_\mu=105.6583755$ MeV from the [2026 PDG table](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt), and complete the positive Koide seed with $m_\tau=1776.9690273$ MeV. We use $v=92.07$ MeV as a reference in the [small decay-constant convention](https://github.com/arivero/dualsm/blob/b04eaaf08218445a8281355b1d070eb40fbf63fb/papers/INVERSE-KOIDE-SCALE.md). This comparison tests a spectral ansatz at tree level.

## The exact positive-root region

For squared masses $(a,b,c)$ with $c$ the largest, set
$$
 y(u)=2(1+u)+\sqrt{3(1+4u+u^2)},\quad
 H(X)=y(X^{1/4})^4,\quad P(a,b)=bH(a/b).
$$
Koide is $c=P(a,b)$. The function $H$ is strictly concave since $H'=(y/u)^3 y'$ with both factors positive and strictly decreasing. Put $h_0=H(0)=(2+\sqrt3)^4$, $h_1=H(1)=(4+\sqrt{18})^4$.

If the light pair is ordered $a\le b$ on each branch, the **entire** allowed region for the mean is
$$
 h_0 C_2+(h_1-h_0)C_1\le C_3\le P(C_1,C_2).
$$
Divide through by $C_2$. The mean is on a chord of $H$ with weights proportional to the two middle squared masses. The bottom chord joins 0 to 1. Every intermediate height occurs by moving the chord endpoints continuously toward $C_1/C_2$, choosing the lengths of the two spectra to give the prescribed weights. If the light labels may exchange, normalize instead by $a+b$ and let $a/(a+b)$ span $[0,1]$. The lower bound becomes $h_0(C_1+C_2)$. These statements include zeros as boundary points.

At $v=0$ the upper equality recovers common fractional splitting. For positive $v$ it holds as an inequality since $P$ is homogeneous and concave with $P(1,1)>1$. The lower bounds give sharp ceilings,
$$
 v_{\rm ordered}=14.65210\ {\rm MeV},\qquad
 v_{\rm exchange}=50.62646\ {\rm MeV}.
$$
Thus even an arbitrary compensating diagonal bilinear cannot reach the reference value with positive roots and the third family heaviest. A hadronic radius well below the heavy gap maintains that last assumption.

<!-- page -->

# 6 · The signed continuation through 92 MeV

**Construction.** Keep the third bilinear zero, so both heavy scalars have squared mass $C_3$. Require only the two tracked triples to satisfy signed Koide. Write $l=(C_1/C_3)^{1/4}$, $w=(C_2/C_3)^{1/4}$, $z=2^{1/4}$ and
$$
 f(x)=2(1+x)-\sqrt{3(1+4x+x^2)}.
$$
In units of $C_3^{1/4}$ the signed amplitudes are $(x,f(x),1)$ and $(f(y),y,1)$, where
$$
 y=[2w^4-f(x)^4]^{1/4},\qquad
 x^4+f(y)^4=2l^4,\qquad l\le x\le zl .
$$
This defines a continuous solution, unique up to branch exchange and common signs, from $v=0$ to $92.07$ MeV. The proof follows on the next page. All squared masses remain nonnegative. At isolated zeros the quadratic potential is marginal, so stability there beyond quadratic order requires extra input.

![](motion.png){width=95%}

**Two sign changes.** The first amplitude of B vanishes at $v=2.27598$ MeV. The second amplitude of A vanishes at $90.35252$ MeV. Their physical masses touch zero and turn around. With $v=92.07$ MeV the prediction in family order is

| Triplet | First (MeV) | Second (MeV) | Third (MeV) | Signs |
|:--------|------------:|-------------:|------------:|:-----:|
| Fermion seed | 0.51100 | 105.65838 | 1776.96903 | $+,+,+$ |
| Scalar A | 130.17228 | 0.00527 | 1779.35264 | $+,-,+$ |
| Scalar B | 3.07734 | 198.19474 | 1779.35264 | $-,+,+$ |

The endpoint maximum displacement is 129.66 MeV. A bound of 131 MeV holds on the whole path since the light masses are between zero and $\sqrt{2C_i}$ and the heavy mass is $\sqrt{C_3}$. The bilinears are $(8467.676,-19640.577,0)$ in $\mathrm{MeV}^2$. The small second entry of A requires a cancellation down to about $2.8\times10^{-5}$ $\mathrm{MeV}^2$ in its squared mass. The construction imposes Koide to determine $b_i(v)$. A dynamical explanation would have to produce that precision. The charged pole near 5 keV is absent from the six proposed mesons.

<!-- page -->

# 6a · Existence, uniqueness and the zeros

## Why the branch is forced

Normalize each heavy amplitude to $+1$. The two smaller magnitudes cannot exceed $zl<0.271$ and $zw<0.334$ by the prescribed means. The larger quadratic completion $2(1+x)+\sqrt{3(1+4x+x^2)}$ is outside these bounds. On the allowed small interval the other completion $f$ is decreasing, strictly convex and its own inverse wherever the two entries are small. This follows by interchanging the entries in the symmetric Koide equation. In particular $f(0)=2-\sqrt3=:p$.

Across the stated interval $l$ and $w$ increase from 0.0169578 and 0.243844 to 0.227474 and 0.280645, respectively, with endpoints rounded. We have
$$
 f(zw)>-l,\qquad f(zl)>-0.002,\qquad f(l)\le w .
$$
For the first inequality use $f(zw)>-0.042$ when $l\ge0.042$. Otherwise $v<4$ MeV and $f(zw)>-0.015$. The last inequality follows by monotonicity from equality at the seed.

At least one first amplitude has magnitude at least $l$. It cannot be negative by the first inequality. Call it $x$. Then $|f(x)|\le w$. Hence the remaining second amplitude has magnitude at least $w$, and must be positive by the second inequality. This is $y$. For $v>0$ the latter two comparisons are strict.

## A unique scalar equation

Let $G(x)=x^4+f(y(x))^4-2l^4$. At $l$ we have $|f(y)|<l$ for $v>0$ since $y>w\ge f(l)$ and $f(zw)>-l$. At $zl$ the residual is nonnegative. On the interior
$$
 G'(x)/(4x^3)=1-\left(\frac{f(y)f(x)}{xy}\right)^3 f'(x)f'(y).
$$
Opposite signs of $f(x),f(y)$ give a positive derivative immediately. For equal signs the magnitude of the cubed ratio is below one, since $|f(y)|<l$ and $|f(x)|<w$. Also $0<f'(x)f'(y)<1$ by $y>f(x)$, strict convexity and $f'(x)f'(f(x))=1$. At $v=0$ the repeated seed is the unique limiting solution. This proves continuity and uniqueness without choosing new branch labels at each parameter.

## Counting the crossings

The two zero equations are $2w^4-p^4-f(zl)^4=0$ and $2l^4-p^4-f(zw)^4=0$, respectively. Each left side increases strictly. Indeed $w^4=\alpha+(1-\alpha)l^4$ with $\alpha=(d_2-d_1)/(d_3-d_1)<0.004$. In differentiating $f(zu)^4$ with respect to $u^4$ the result is $2f'(zu)[f(zu)/(zu)]^3$. It is nonpositive until $zu>p$. Thereafter $|f'|<1$ and $|f(zu)|<0.042$, too small to change the sign. Brackets $[2,3]$ and $[90,91]$ MeV suffice. Neither crossing uses a pion as input.

<!-- page -->

# 7 · Exact Koide solutions on the folded rows

Alejandro Rivero's [*Folding a pattern*, viXra 1302.0006](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sources/folding_pattern.tex#L212-L225) asks whether **every** choice of one fermion from each pair $(b,u),(d,c),(s,t)$ can obey Koide. This requires eight simultaneous equations. A waterfall that specifies only certain triples has fewer constraints. The distinction matters when assigning supersymmetric partners.

Call the three rows of nonnegative masses $(x_0,x_1),(y_0,y_1),(z_0,z_1)$. A row is split if its two masses differ. Exclude every vertex consisting of three zeros, since the Koide ratio is then undefined. For real amplitudes $a,b,c$ with $a^2=x,b^2=y,c^2=z$, the signed Koide condition is
$$
 F(a,b,c)=a^2+b^2+c^2-4(ab+bc+ca)=0.
$$
In this section and §8, $x,y,z$ denote masses. The polynomial $P$ below is local to the fold calculation.

## One sign per state

**At most one row can split.** Taking the rectangular mixed difference of $F$ at any fixed $c$ gives $-4(a_1-a_0)(b_1-b_0)$. Every face has zero mixed difference if all its vertices obey Koide. The same proof applies to the other two row pairs.

This gives all solutions with fixed signs constructively. Choose any two repeated amplitudes $a,b$, at least one nonzero, and complete the remaining row by choosing each of its entries from
$$
 c_\pm=2(a+b)\pm\sqrt{3(a^2+4ab+b^2)}.
$$
Keep real choices and square the amplitudes. Repetition is allowed. Restrict to nonnegative amplitudes if positive roots are required. If the third row splits, its two choices are forced. In particular
$$
 |c_+^2-c_-^2|=8|a+b|\sqrt{3(a^2+4ab+b^2)} .
$$
A continuous split from a repeated, nonzero solution at fixed finite scale requires a double root. The two unchanged amplitudes must then have opposite signs in the ratio $-(2\pm\sqrt3)$. For positive roots there is no such bifurcation.

## Fresh signs for each triple

Allow the signs of the same state to be chosen anew at each vertex. The product of $F(\pm\sqrt x,\pm\sqrt y,\sqrt z)$ over the four sign patterns is
$$
 P(x,y,z)=(e_1^2-16 e_2)^2-1536 e_1 e_3,
$$
where $e_i$ are the elementary symmetric polynomials in the three masses. This product is zero exactly when at least one real sign choice works. No extra positive solutions enter through squaring.

**Three split rows remain impossible.** The part of $P$ containing all three variables is $-1172xyz(x+y+z)$. The alternating sum over the eight vertices, with $\Delta x=x_1-x_0$ and cyclic conventions, is therefore
$$
 \Delta_x\Delta_y\Delta_z P
 =-1172\,\Delta x\,\Delta y\,\Delta z\,(x_0+x_1+y_0+y_1+z_0+z_1).
$$
It follows also that one vertex must have $|P|$ at least one eighth of the magnitude on the right. This is a bound for the polynomial residual, whose units are mass to the fourth power.

With at most one split row, use the same completions as before and allow $b=\pm\sqrt y$ independently for each completion with $a=\sqrt x$. This gives up to four masses. If a zero is present, let $k=2+\sqrt3$. For the repeated masses $(k,1/k)$,
$$
 P(X,k,1/k)=X(X-8)^2(X-96).
$$
The pair $(0,96)$ can use fixed positive signs. The pair $(0,8)$ needs the smaller repeated amplitude to change its sign. With a repeated zero and one other repeated mass normalized to one, the completions are $k^{\pm 2}$. These cases recover the [massless constructions](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sources/folding_pattern.tex#L390-L435).

<!-- page -->

# 8 · Exactly two split rows

There are precisely **four** spectra up to a common scale, row permutations and swaps within rows. They reproduce the [four numerical candidates in the paper](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sources/folding_pattern.tex#L480-L516). None can have fixed signs per state. The repeated mass must be positive. Indeed $P(x,y,0)=(x^2-14xy+y^2)^2$ would require every positive $x/y$ to be $k^2$ or $k^{-2}$. Two distinct $x$ values then determine $y$ uniquely. Take the repeated row equal to $(1,1)$.

| Sum of four split masses | First row | Second row |
|---:|:---|:---|
| 39.61695625 | 0.00001345869359, 25.47001000 | 0.06896542396, 14.07796737 |
| 40.04262510 | 0.00000819631534, 25.92349229 | 0.07407227224, 14.04505235 |
| 175.9589702 | 0.06108125184, 147.2680753 | 3.889040009, 24.74077371 |
| 547.0497104 | 15.44671021, 458.5582693 | 19.22708667, 53.81764424 |

Here is the algebraic certificate. Write $s=x_0+x_1$, $p=x_0x_1$, $t=y_0+y_1$, $q=y_0y_1$, $h=s+t$. Reduce $P(x,y,1)$ modulo $x^2-sx+p$ and $y^2-ty+q$. Its remainder is bilinear. Because both rows have distinct entries, vanishing on the four corners is equivalent to vanishing of all four coefficients.

The companion script computes the rational lexicographic Gröbner basis of these four coefficients and $s+t-h$ with variables in order $p,q,s,t,h$. The basis gives $p=U(h,t)$, $q=V(h,t)$, $s=h-t$, $t^2-ht+w(h)=0$ and the univariate equation
$$
 \begin{aligned}
 0={}&(3h-58)(7h+1054)(9h^2-5280h+195052)\\
 &{}\times(7h^4-1560h^3+54600h^2+760608h-35840016).
 \end{aligned}
$$
The script constructs $U,V,w$ directly. Interchanging $s,t$ interchanges $p,q$ modulo this equation. Each admissible $h$ therefore gives just one unordered solution. Of eight isolated simple real roots, two are negative, $58/3$ gives complex row sums and the root between 30 and 31 gives a negative row product. The other four give positive products, positive sums and positive discriminants for both rows. Rational isolating intervals with outward-rounded square roots certify the inequalities. Every surviving spectrum has largest-to-second-largest mass ratio above $9/5$.

## The sharp radius for the original fermion question

Use the [paper's exact waterfall column](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sources/folding_pattern.tex#L24-L46) as printed, $(u,d,s,c,b,t)=(0,8.75,121.95,1698,3640,174100)$ MeV. The decimals are reference inputs for this exercise. They do not represent six measured pole masses. Let $\delta$ be the maximum absolute displacement of an entry on moving to an exact eight-vertex spectrum. Even the single vertex $(u,d,t)$ requires
$$
 t-\delta\le\left[2(A+B)+\sqrt{3(A^2+4AB+B^2)}\right]^2,\qquad
 A=\sqrt{u+\delta},\quad B=\sqrt{d+\delta}.
$$
Indeed the right side is the largest possible mass completion for any relative signs of the first two amplitudes and is increasing in both magnitudes. Solving equality gives the exact minimum radius
$$
 \delta_{\rm fermion}\simeq2521.033812\ {\rm MeV}
$$
where the last displayed digit is rounded. At this radius repeat $A^2$ in $(u,b)$ and $B^2$ in $(d,c)$. Assign the two signed completions to $(s,t)$, giving $(148.68143,171578.96619)$ MeV with signs $(-,+)$. All six displacements are within the bound and all eight triples work with fixed signs. The rotated column gives $2510.520679$ MeV by the same construction. This rules out a small absolute displacement around either printed waterfall column if one insists on every combination. Restricting which vertices must hold is a physical way to retain the waterfall.

<!-- page -->

# 9 · Four links and the strange sign

Consider just $(u,d,s),(u,c,s),(b,c,s),(b,c,t)$. With signs chosen afresh the paper's waterfall uses a minus sign on the strange amplitude in $(b,c,s)$. Insisting on a single amplitude per state has a measurable cost even with this shorter list.

Write $U,D,S,C,B,T$ for signed amplitudes after shifting the printed masses. Define $H(a,b)=2(a+b)+\sqrt{3(a^2+4ab+b^2)}$. Let $\rho$ solve
$$
 t-\rho=H(C_*,B_*)^2,\qquad C_*=\sqrt{d+\rho},\quad B_*=\sqrt{b+\rho}.
$$
The minimum maximum mass displacement with fixed signs is precisely $\rho$, which is $1093.519878$ MeV for the exact column and $928.887496$ MeV for the rotated column.

To see necessity at any radius up to $\rho$, the intervals for $u,b$ are disjoint, so $U\ne B$. Choose $B>0$. The top mass requires $C>0$, since opposite signs would give $|T|\le(2+\sqrt3)\max(|C|,B)$, too small. By monotonicity of the maximum completion, $B\le B_*$ implies $C\ge C_*$. If $D=C$ then $|D|\ge C_*$ forces the bound immediately.

Otherwise Vieta's equations applied to the two shared edges give $U=4(C+S)-B$ and $D=4(U+S)-C$. The lower completion for $S$ in $(b,c,s)$ implies
$$
 D\ge L(B,C)=36B+55C-20\sqrt{3(B^2+4BC+C^2)}.
$$
Since $C/B\ge C_*/B_*>2/5$, differentiation gives $L_C>0$ and $L_B<0$. Consequently $D\ge L(B_*,C_*)>C_*$ for both columns, impossible. To attain the bound take $B=B_*$, $D=C=C_*$, $T=H(C,B)$, $S=2(B+C)-\sqrt{3(B^2+4BC+C^2)}$ and $U=4(C+S)-B$. The script checks the remaining displacements and strict inequalities. This conditional obstruction concerns one common real amplitude for each fermion. An operator-dependent relative sign is a different hypothesis.

The alternative has a constructive check. Start from $U=\sqrt u$, $S=\sqrt s$ as printed, set $C=H(U,S)$, $D=4(U+S)-C$, $B=H(-S,C)$ and $T=H(C,B)$. Rescale all amplitudes by $\sqrt t/T$. The four triples now obey Koide exactly, with the strange sign reversed only on $(b,c,s)$. The largest displacement is below 0.881 MeV for the first column and 0.536 MeV for the second. These are reconstruction errors on rounded model outputs, with no independent measurement involved. A common amplitude model would need to explain that relative sign at the level of operators.

## A relative sign that could be tested

Let $g_{ai}$ be a real coupling of channel $a$ to amplitude $i$ in a proposed microscopic realization. A sign depending only on the channel and a sign depending only on the particle can be removed by rephasing. The product
$$
 \operatorname{sgn}(g_{as}g_{ac}g_{js}g_{jc}),\qquad
 a=(u,c,s),\quad j=(b,c,s),
$$
is invariant under both rephasings. The construction above requires a negative product for the two channels that share charm and strange. This could be tested by interference in a model realizing both operators. Separate pole masses cannot determine it. For complex couplings use the phase of $g_{as}g_{ac}^*g_{js}^*g_{jc}$.

<!-- page -->

# 10 · The charged rows and the common seed

## How close are the six mesons to the eight equations?

As an additional hypothesis, apply the eight relations to the [charged meson rows of the fold](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sources/folding_pattern.tex#L188-L208). This is stronger than the original question about fermions. Use the central values in the [PDG 2026 table](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt), in MeV,
$$
 (\pi^+,K^+)=(139.57039,493.677),\quad
 (D^+,D_s^+)=(1869.66,1968.35),\quad
 (B^+,B_c^+)=(5279.41,6274.47).
$$
Define the distance to the exact set as the smallest possible maximum absolute shift of any one of these six masses, with the rows held fixed. The answer for independent signs, and also for fixed signed amplitudes, is
$$
 \boxed{\delta_*=(6274.47-5279.41)/2=497.53\ {\rm MeV}.}
$$

For a radius strictly below $\delta_*$ the three rows stay ordered, the heavy row remains split and the largest-to-second-largest ratio stays below $9/5$. All two-split solutions are therefore excluded. Write the two repeated lower masses as $x<y$. For same-sign $\sqrt x,\sqrt y$, the upper completion is at least $k^2 y$, too large even at the smallest allowed $y$. The smaller completion is at most $y$. For opposite signs, real completions require $\sqrt{x/y}\le 2-\sqrt3$. Both heavy amplitudes can be taken positive. Call them $u,v$. Vieta's equations give
$$
 A=\frac{u+v}{4}=\sqrt y-\sqrt x,\qquad
 \sqrt y=\frac{A+\sqrt{(2uv+A^2)/3}}2.
$$
This increases in both $u$ and $v$. Substituting their lower mass bounds $u^2=5279.41-\delta_*$, $v^2=6274.47-\delta_*$ requires $y\ge2454.30$ MeV, whereas $y\le1869.66+\delta_*=2367.19$ MeV.

Equality is attained by repeating the heavy mass $5776.94$ MeV and the middle mass $1900$ MeV. Choose the negative-root completion of those two amplitudes, giving a repeated lower mass $129.58227$ MeV. The largest displacement is exactly the heavy half-gap. This distance concerns the six mesons alone.

## Testing the literal supermultiplets

Now drop the eight equations. Ask for the common masses of three unbroken charged multiplets before any displacements. Use the measured central lepton values, including $m_\tau=1776.93$ MeV. The final row assignment in [*Folding a pattern*, p. 2](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sources/folding_pattern.tex#L188-L213) contains $(e,B,B_c)$, $(\mu,\pi,K)$, $(\tau,D,D_s)$. The paper explicitly allows other recombinations.

The first row alone requires $\rho\ge(m_{B_c}-m_e)/2=3136.98$ MeV. This is attained with a Koide seed $(H,0,H/R)$, $H=(m_{B_c}+m_e)/2$, $R=(2+\sqrt3)^2$. Even after arbitrary reassignment the heaviest scalar must share a seed with a lepton no heavier than the tau. Thus
$$
 \boxed{\rho\ge (m_{B_c}-m_\tau)/2=2248.77\ {\rm MeV}.}
$$
This too is sharp. Sort the mesons into adjacent pairs and assign in ascending lepton order with seed $(0,H'/R,H')$, $H'=(m_{B_c}+m_\tau)/2$. The extremal bound also applies to an operator norm bound on the positive mass operators. Moreover the scalar squared-mass sum exceeds twice the lepton squared-mass sum by $68.5371\ {\rm GeV}^2$, unchanged by mixing. Any missing states would change this selected trace.

These tests exclude an interpretation of all six charged poles as the entire nearby partner spectrum. They leave open a smaller breaking contribution on top of a separately computed binding or threshold contribution. Exact spacetime supersymmetry at the seed would pair the full energies there. Subtracting a different heavy energy in each observed channel needs an independent physical prescription.

<!-- page -->

# 11 · Two alternatives with quantitative tests

## Keep the two closer rows

Retain $(\mu,\pi,K)$ and $(\tau,D,D_s)$. Allow two initially unspecified partners in the electron channel. With a positive ordered Koide seed its heavy mass is at least $R$ times the middle mass. Hence $\rho\ge(Rm_K-m_\tau)/(R+1)=341.58$ MeV, attained with a zero light seed and the other two at the corresponding bounds. Allowing a signed light amplitude lowers the sharp radius to
$$
 \rho=(m_K-m_\mu)/2=194.00931\ {\rm MeV}.
$$
Use middle seed $(m_K+m_\mu)/2$ and heavy seed $m_\tau$. The light completion from the small signed root is 12.17923 MeV. Along each path interpolate middle and heavy masses $a,b$ linearly, and set $Q_1=\sqrt a\,f(\sqrt{b/a})$ using §6. The endpoint triples in MeV are then

| Branch | Light | Middle | Heavy |
|:------------------|-------:|--------:|--------:|
| Fermion on Koide | 0.510999 | 105.65838 | 1776.96903 |
| Scalar with $\pi,D$ | 0.023940 | 139.57039 | 1869.66 |
| Scalar with $K,D_s$ | 29.69353 | 493.677 | 1968.35 |

The fermion endpoint uses the exact completion from §5. The ratio $b/a$ is monotone on each path. The endpoint magnitudes bound $|Q_1|/\sqrt a<0.246$ throughout. Thus $Q_1^2<30$ MeV, well inside the allowed window. The lower bound from the kaon and muon is attained along the whole path. This construction allows a moving fermion spectrum and moving family means. It requires two additional charged poles and gives their masses conditionally. Neither is an identification of a measured partner.

## Test the current even if the poles are mixed

In a finite box at rest take an odd trial map $\mathcal Q$ with a nonzero, normalizable image of the lepton state in the domain of $H$. Let $P$ be the normalized energy measure of that image. Then
$$
 \delta_\ell^2=\frac{\|[H,\mathcal Q]|\ell\rangle\|^2}{\|\mathcal Q|\ell\rangle\|^2}
 =\int(E-m_\ell)^2\,dP(E),\quad
 P(E\ge M)\le\frac{\delta_\ell^2}{(M-m_\ell)^2},\quad M>m_\ell .
$$
For an illustrative $\delta_e=300$ MeV, at most **0.323%** of the squared norm can lie at $B$ or above and **0.229%** at $B_c$ or above. This is a separate bound on a commutator. It requires no pairing of pure poles. Enforce conserved charges, and test [the common supercurrent normalization](https://github.com/arivero/dualsm/blob/b04eaaf08218445a8281355b1d070eb40fbf63fb/papers/COMPOSITE-SUPERCHARGE.md#L77-L85) before interpreting this as supersymmetry. A microscopic calculation could now target the weights and the relative sign of §9.

**Reproduction.** Run `python3 horn.py`, `python3 motion.py --plot` and `python3 fold_check.py` in this directory. The latter two use mpmath, Matplotlib and SymPy. Run `bash build.sh` with Pandoc, XeLaTeX, TeX Gyre Pagella, Lato and DejaVu Sans Mono. The proofs classify the stated spectral hypotheses. Matching them to Standard Model operators remains open.
