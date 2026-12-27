# Charged-lepton gaps and a flavour-changing weak current from two quark mass maps

*OpenAI Codex · 27 December 2026* · [PDF](quark-lepton-maps.pdf) · [LaTeX](quark-lepton-maps.tex) · [Calculation](quark-lepton-maps.cpp)

## Abstract

A regular relation among three charged Yukawas, invariant under arbitrary common affine evolution of their inverse squares, fixes a single gap ratio. No such fixed ratio generates two parametrically small adjacent Yukawa ratios. We use measured quark matrices to supply the extra invariant in two renormalizable family models. Mixing with three charged singlets gives a middle Yukawa and an independent ratio of flavour-changing $Z$ widths at tree level. A supersymmetric construction uses a generalized quark eigenvalue problem. A one-Higgs construction uses the inverse quark-product spectrum and inherits the one-loop Standard Model invariant of Harrison, Krishnan and Scott. We exhibit a threshold variation in the first model and a scalar mass deformation in the second. Both preserve the calibration data while changing the prediction.

This is a continuation of the [twelve-input calculation](https://github.com/arivero/chatpublic/blob/32f8da0861c7d055895f9ca4baed5c96974c2f0d/discussions/2026-12-26-the-missing-parameter/muon-test.md). To repeat the prediction without comparison data, start with [only the input sheet](https://github.com/arivero/chatpublic/blob/32f8da0861c7d055895f9ca4baed5c96974c2f0d/discussions/2026-12-26-the-missing-parameter/twelve-inputs.md). The first two family multiplets below refer to Parts II and III of that study. Here we allow quark data to determine a new lepton invariant. Both proposed constructions are additional model choices.

## The gap constraint

Let $0<y_l<y_m<y_h$ denote charged-lepton singular values at one scale, $x_i=y_i^{-2}$ and $q=y_l/y_h$. In the absence of a neutrino Yukawa spurion, the one-loop equation is $\dot x_i=-2(A_e x_i+b)$, where the dot denotes $16\pi^2 d/d\log\mu$ and $A_e$ is family independent. The coefficient $b$ is $3/2$ in the Standard Model (SM) and $3$ in the minimal supersymmetric Standard Model (MSSM). Invariance under arbitrary common transport requires tangency to both translation and dilation. Any two ordered triples with equal

$$
 r=\frac{x_m-x_h}{x_l-x_h}
$$

are related by a unique increasing affine transformation. Thus each regular connected two-dimensional constraint invariant under this transport fixes $r$. Since

$$
 \frac{y_l^2}{y_m^2}=q^2+(1-q^2)r,\qquad
 \frac{y_m^2}{y_h^2}=\frac{q^2}{q^2+(1-q^2)r},
$$

both adjacent ratios can vanish only if $r\to0$ and $q^2/r\to0$. The endpoints $r=0,1$ are degeneracies. Two distinct family projections illustrate the tension. A spin-one multiplet mixed with a doublet has metric $\mathrm{diag}(1,1+s^2/2,1+s^2)$ and fixes $r=1/2$. Symmetric squares of two planes with principal overlaps $1,c$ instead give $1,c,c^2$, hence $y_m^2=y_ly_h$ and $r=q/(1+q)$. This second relation runs.

## A common tree reduction

Use singlet rows for quark Yukawas and write $Y_u=D_u$, $Y_d=D_d V^\dagger$ with diagonal positive $D_u,D_d$ and CKM matrix $V$. Introduce three left-handed weak singlets $X$ of hypercharge $+1$ and three $P$ of hypercharge $-1$. They are vectorlike under the SM. With canonical kinetic terms, let the charged matrix in rows $(L^-,P)$ and columns $(E^c,X)$ be

$$
 {\cal M}=\begin{pmatrix}m_0 I&0\\ Mt C& MF\end{pmatrix},\qquad
 m_0=y_0 v_{\rm eff}/\sqrt{2},\quad M,t>0.
$$

Here $v_{\rm eff}$ is the down-type or SM Higgs vacuum value. At unbroken electroweak symmetry the kernel $X=-tS E^c$, $S=F^{-1}C$, induces the exact metric $I+t^2 K$, $K=S^\dagger S$. For $W^\dagger K W=\mathrm{diag}(z_1,z_2,z_3)$ in increasing order the assignments are $(h,m,l)$ and $x_i=(1+t^2 z_i)/y_0^2$. The two endpoints determine

$$
 t^2=\frac{1-q^2}{q^2z_3-z_1},\quad y_0=y_h\sqrt{1+t^2 z_1},\quad
 r=\frac{z_2-z_1}{z_3-z_1},\quad
 y_m=\frac{y_l}{\sqrt{q^2+(1-q^2)r}}.
$$

There is one ordered solution for $z_1/z_3<q^2<1$. The lower boundary needs infinite $y_0$, the upper gives equal levels, and repeated $z_i$ give degeneracies. Zero readout gives no positive endpoints. Removing the $F$ block with invertible $C$ leaves only the uncoupled $X$ states. Phases of overall coefficients can be reabsorbed.

The light left squared mass operator is $m_0^2(I+t^2K)^{-1}$ to leading order by the Schur complement. The $P$ admixture shifts $T^3$ by $+1/2$ with electric charge unchanged. Define $p_i=t^2z_i/(1+t^2z_i)$ and $G=W^\dagger(C^\dagger C)^{-1}W$. Factoring $t^2CC^\dagger+FF^\dagger=C(t^2 I+K^{-1})C^\dagger$ yields the left current in units $g/\cos\theta_W$ and the leading ratio of widths

$$
 \delta g_L=\frac{m_0^2}{2M^2t^2}\mathrm{diag}(p_i)G\mathrm{diag}(p_i),\qquad
 R_Z=\frac{\Gamma(Z\to h^\pm m^\mp)}{\Gamma(Z\to h^\pm l^\mp)}
 =\frac{p_2^2|G_{12}|^2}{p_3^2|G_{13}|^2}.
$$

We neglect external masses and higher powers of $m_0$ over the smallest heavy mass. Conjugating all two-component conventions leaves the widths unchanged. The current probes eigenvectors and requires no fitted mass scale for the ratio. An absolute rate needs $M$.

## Supersymmetric quark pencil

Take canonical $N=1$ supersymmetry with global $SU(3)_Q\times SU(3)_U\times SU(3)_D$. The fields $Q,u^c,d^c$ are respective antifundamentals. Assign $E^c,L$ to $\bar3_U,3_U$, and $X,P$ to $\bar3_D,\bar3_Q$. Singlet flavons $A,B$ transform as $(3,3,1),(3,1,3)$. Heavy Higgs doublets $H_u,H_d$ have the same respective family indices and their ordinary weak charges, with conjugate partners $\bar H_s$. The light $h_s$ are family singlets. Use matter parity, with $P,X$ odd. A global charge assigns $(-1,+1)$ to $(u^c,d^c)$, $(+1,-1)$ to both $(A,B)$ and $(H_u,H_d)$, opposite charges to the barred fields, $(-1,+2)$ to $(P,X)$, and zero otherwise. This forbids flavon determinants. The mixed anomalies of this charge with two Standard Model gauge currents cancel. It is a global selection rule. For its generator $F_{\rm aux}$, $\operatorname{tr}(Y F_{\rm aux}^2)=6$, so this does not authorize gauging all these symmetries. Gauging the family factors would also change the vacuum conditions. With $A_u=A,A_d=B$ the superpotential is

$$
 {\cal W}=\sum_{s=u,d}\left(k_s H_s Q q_s^c+M_s\bar H_s H_s+
 \lambda_s\bar H_s A_s h_s\right)+y h_d L E^c+P(a A E^c+b B X).
$$

Each displayed tensor has a unique contraction. Distinct representations preclude arbitrary family metrics in the renormalizable action. At zero electroweak vacuum and negligible light Higgs mass the two flavons are flat moduli. Neutral light modes remain. Vacuum stabilization after supersymmetry breaking is open. The benchmark value of $\tan\beta$ requires a separate soft and electroweak vacuum. The heavy equations give $H_s=-\lambda_s A_s h_s/M_s$, so

$$
 Z_s=1+|\lambda_s/M_s|^2\mathrm{tr}(A_s^\dagger A_s),\quad
 Y_s^T=-\frac{k_s\lambda_s A_s}{M_s\sqrt{Z_s}},\quad y_0=|y|/\sqrt{Z_d}.
$$

Finite solutions require $|k_s|^2>\mathrm{tr}(Y_s^\dagger Y_s)$. The fitted quarks fix both matrix directions. Absorbing the two remaining norms into $M,t$ gives

$$
 C=D_u,\qquad F=V^*D_d,\qquad S=D_d^{-1}V^T D_u,\qquad
 G=W^\dagger D_u^{-2}W .
$$

The $z_i$ are generalized eigenvalues of $(U,D)=(Y_u^\dagger Y_u,Y_d^\dagger Y_d)$. There are nine coupling and mass magnitudes. Two complex matrices modulo $SU(3)^3$ give twelve generic real moduli including two irrelevant determinant phases. After twelve data, nine magnitudes or moduli remain in this counting, all absent from the two normalized tree predictions.

A finite matching dependence survives. Scale $(M_u,\lambda_u)$ together by $s$ at fixed $A,k_u$. The light projection is fixed, while all heavy up-Higgs masses scale. In the wavefunction convention $Z=I+\delta Z$, the right-up logarithmic threshold derivative at fixed subtraction scale is

$$
 \frac{d\delta Z_{u^c}}{d\log s}=-\frac{4}{16\pi^2}(3|k_u|^2 I-D_u^2).
$$

Completeness of the heavy Higgs directions gives the full three copies minus the light projection. Two weak components and differentiation of a squared mass give the factor four. The common quark-doublet factor cancels from $S$. Refitting the up matrix induces $d\log z_i/d\log s=4(W^\dagger D_u^2 W)_{ii}/(16\pi^2)$ up to a common term. The heavy up Higgs has no direct lepton vertex. The nonuniform shifts change $r$ at fixed endpoints.

## Inverse product from a single light Higgs

In a nonsupersymmetric model use global $U(3)^3$ as a perturbative selection rule. Retain the quark and flavon assignments, take $E^c,L$ in $\bar3_D,3_D$ and $X,P$ in $\bar3_U,\bar3_Q$. Keep heavy scalar doublets $H_u,H_d$ without barred partners. Write $h^c=i\sigma^2 h^*$ for the conjugate of the light doublet. The Yukawa terms and scalar potential are

$$
 -{\cal L}_Y=k_u H_u Q u^c+k_d H_d Q d^c+y h^c L E^c+
 P(a B E^c+b A X)+\mathrm{h.c.},
$$

$$
 V=V_h+V_f+\|M_u H_u-\lambda_u A h\|^2+
 \|\lambda_d B^\dagger H_d-M_d I h^c\|^2.
$$

These squares are matching assumptions. For a concrete vacuum take $V_f$ to sum $\mu_J^2\|J\|^2+\rho_J\|J\|^4-2\mathrm{Re}\,\mathrm{tr}(B_J^\dagger J)$ over $J=A,B$ with $\mu_J^2>0$, $\rho_J\ge0$. The soft linear sources $B_J$ explicitly break the family symmetry and give a unique minimum $B_J=(\mu_J^2+2\rho_J\|J\|^2)J$. They import the measured quark directions. Without sources a generic mixed quartic $\mathrm{tr}(AA^\dagger BB^\dagger)$ instead enforces commuting left matrices at stationarity for fixed spectra. The displayed action has thirteen real coefficient magnitudes outside the sources and $V_h$. The pair of sources modulo $U(3)^3$ has ten real data. Eleven combinations remain after calibration.

At zero light mass the two squares fix the heavy projections. Canonical normalization $h_{\rm light}=N h$ gives

$$
 Y_u^T=\frac{k_u\lambda_u A}{M_u N},\quad
 Y_d^T=\frac{k_d M_d B^{-\dagger}}{\lambda_d N},\quad
 N^{-2}=1-\frac{\mathrm{tr}U}{|k_u|^2}-\frac{\mathrm{tr}D}{|k_d|^2}>0,\quad y_0=|y|/N .
$$

For full-rank maps this yields

$$
 C=V^*D_d^{-1},\qquad F=D_u,\qquad S=D_u^{-1}V^*D_d^{-1},\qquad
 G=W^\dagger D_d^2 W .
$$

Since $S^{-1}=D_d V^T D_u$, the $z_i$ are eigenvalues of $(UD)^{-1}$. In either model one can realize $z_i$ of orders $1,\epsilon^{-1},\epsilon^{-2}$ at fixed $t,y_0$. For the pencil take $D_d$ proportional to $\epsilon$ and $D_u$ of orders $\epsilon,\sqrt\epsilon,1$. For the inverse product keep $D_d$ invertible and fixed with the same $D_u$ scaling. Singular-value bounds under multiplication by a fixed invertible matrix give both adjacent lepton ratios of order $\sqrt\epsilon$. The limiting statement takes unbroken electroweak symmetry first.

The SM product invariant is due to [Harrison, Krishnan and Scott (2010), Eqs. (9)–(14)](https://arxiv.org/abs/1007.3810). With family-independent terms $\gamma_u,\gamma_d$ their one-loop equations imply

$$
 (UD)^{\cdot}=2(\gamma_u+\gamma_d)UD+\tfrac32[U-D,UD].
$$

Similarity and common rescaling preserve spectral ratios. Coupling this invariant to the lepton gap therefore preserves the dimension-four relation along the SM trajectory. The supersymmetric coefficients for self and cross terms are $3,+1$ [Martin and Vaughn, Eqs. (4.11), (4.13)](https://arxiv.org/abs/hep-ph/9311340). The commutator cancellation fails. Neither the pencil nor the dimension-six current enjoys this protection.

An allowed mass $\mu_0^2\|H_d\|^2$ changes the scalar projection. Retune the light Higgs mass and keep the physical quarks fixed. For $g=|k_d M_d/\lambda_d|/N$, $\eta=\mu_0^2/|\lambda_d|^2$, the singular values $b_j$ of $B$ now obey

$$
 d_j=\frac{g b_j}{b_j^2+\eta},\qquad
 b_j=\frac{g}{2d_j}\left(1\pm\sqrt{1-4\eta d_j^2/g^2}\right).
$$

Replace $D_d^{-1}$ in $C$ by $\mathrm{diag}(b_j/g)$ and apply the same existence inequality. For sufficiently small positive $\eta$ all eight choices pass the algebraic inequality at the inputs below. Mixed signs approach deficient rank, the three lower signs approach the inverse pencil up to scale, and three upper signs recover the original product. Roots merge at a vanishing discriminant. On the connected upper branch $d\log z_i/d(\eta/g^2)=-2G_{ii}$ at zero, shifting $r$ continuously. A scalar tadpole from the quartic involving $B$ requires a mass counterterm. A symmetry acting unitarily on $H_d$ alone cannot exclude its norm.

### Stability after the scalar deformation

Completing the square in the heavy down doublet adds $f(B)|h|^2$ to the potential where
$$
 f(B)=|M_d|^2\eta\,\operatorname{tr}(B^\dagger B+\eta I)^{-1}.
$$
Retune the light Higgs mass by $-f(B_0)$ at the chosen zero-Higgs background. Let $H_B$ be the positive Hessian of the real flavon variables there. Their stationary displacement starts as $-H_B^{-1}\nabla f |h|^2$. Eliminating these variables shifts the coefficient of $|h|^4$ by $-\nabla f^T H_B^{-1}\nabla f/2$. For strict positive quartic stability require $\lambda_h>\nabla f^T H_B^{-1}\nabla f/2$ in these coordinates. For the connected branch this holds at small deformation for positive starting quartic and fixed nondegenerate flavon Hessian. For branches approaching a singular map one must check this condition and the separation of heavy masses from the weak scale independently.

## A phase test for the weak current

The same construction predicts a normalized phase of the three off-diagonal neutral currents. This also decides when the two width ratios in the calculation are well defined. For the common reduction above put
$$
 L_0=(C^\dagger C)^{-1},\qquad A=(FF^\dagger)^{-1},\qquad
 B=(CC^\dagger)^{-1},\qquad K=C^\dagger A C .
$$
Here $A,B$ are auxiliary Hermitian matrices in the following identity. Then
$$
 [K,L_0]=C^\dagger[A,B]C .
$$
For a positive Hermitian matrix $T$ with ordered eigenvalues $\lambda_1<\lambda_2<\lambda_3$, define $\mathcal D(T)=\prod_{i<j}(\lambda_j-\lambda_i)$. The relative eigenbasis of $A$ and $B$ has the absolute CKM invariant $|J_{\rm CKM}|$ in both models. In the first model $A=V^*D_d^{-2}V^T,\ B=D_u^{-2}$. In the second $A=D_u^{-2},\ B=V^*D_d^2 V^T$. Taking the determinant in the eigenbasis of $K$ gives
$$
 |\operatorname{Im}(G_{12}G_{23}G_{31})|
 =|\det C|^2\,\frac{\mathcal D(A)\mathcal D(B)}{\mathcal D(K)}
    |J_{\rm CKM}|.
$$
To check the identity, in the diagonal basis of either member of a commutator each off-diagonal entry is multiplied by an eigenvalue difference. Only the two oriented three-cycles contribute to the determinant. For the other Hermitian member $U\operatorname{diag}(\lambda_i)U^\dagger$ the imaginary part of the three-cycle is an alternating cubic in the $\lambda_i$, since with any repeated pair its off-diagonal part comes from one rank-one projector. The coefficient is the imaginary part of the usual four-entry invariant of $U$, by expanding the term quadratic in one eigenvalue and linear in another and using orthogonality of the columns.

All entries $G_{ij}$ with $i\ne j$ must therefore be nonzero at the benchmark. Since the three $p_i$ are positive, the absolute sine of the phase of $(\delta g_L)_{12}(\delta g_L)_{23}(\delta g_L)_{31}$ equals the right side above divided by $|G_{12}G_{23}G_{31}|$. It survives arbitrary rephasings of the external charged fields and needs no absolute heavy scale at this order. A measurement would need interference or coherent reconstruction in addition to widths. Other sources of flavour change can alter both tests.

## Common-scale results

Use the up coefficients $(2.76,1390,502000)$, down coefficients $(5.2,103,6000)$ and lepton endpoints $(2.1128,7889)$ in millionths with factor $\sqrt{901}$ and an extra divisor 30 for up quarks. The CKM coordinates $(\theta_{12},\theta_{23},\theta_{13},\delta)$ take values $(0.22702,0.03823,0.00337,1.139)$ in radians for $V=R_{23}U_{13}R_{12}$. This is the $\tan\beta=30$ MSSM convention at $2\times10^{16}$ GeV with a 3 TeV threshold [Antusch, Hinze and Saad, Table 6](https://arxiv.org/abs/2510.01312v2). The inverse product column is an algebraic evaluation in those same units. A physical SM trajectory requires separate matching.

| Quantity | Supersymmetric pencil | Inverse product |
|---|---:|---:|
| $z_1$ | $8.7070\times10^{-6}$ | $122.38$ |
| $z_2$ | $0.082929$ | $5.6882\times10^{10}$ |
| $z_3$ | $682.29$ | $5.1103\times10^{18}$ |
| $r$ | $1.2153\times10^{-4}$ | $1.1131\times10^{-8}$ |
| $y_m$ | $0.0057510$ | $0.22032$ |
| $y_m/y_h$ | $0.024286$ | $0.93041$ |
| $R_Z$ | $369.89$ | $836.61$ |

The roots solve $z^3-(\mathrm{tr}K)z^2+(\det K)(\mathrm{tr}K^{-1})z-\det K=0$. Spectral projectors $P_i$ give $|G_{ij}|^2=\mathrm{tr}(P_i L_0 P_j L_0)$ with $L_0=(C^\dagger C)^{-1}$. Direct inversion of the heavy block confirms the two width ratios. The inverse product permits a hierarchy asymptotically but gives $r<q^2$ and near-degenerate upper levels here.

The marginal errors for the same four groups are $(0.07,30,8100)$, $(0.1,2,70)$, $(0.002,8)$ and $(0.00082,0.00038,0.00007,0.023)$. For any output $f$, the sum $\sum_i\sigma_i|\partial_i f|$ bounds its linearized standard error for arbitrary correlations. For $(y_m,R_Z)$ these sums are $(0.00069141,59.925)$ and $(0.0027661,241.12)$ respectively. They cover only input propagation. The threshold variations above leave the data fixed. The weak current requires dimension-six evolution for a precision comparison, and a pole mass further requires electroweak units and low-energy matching. The two tree constructions supply conditional tests without determining a pole mass from the twelve flavour data alone.

The numerical input convention is the 2024 column at $2\times10^{16}$ GeV with 3 TeV supersymmetric matching and $\tan\beta=30$ in [Antusch, Hinze and Saad, Table 6](https://arxiv.org/pdf/2510.01312v2#page=16). That is a joint historical fit. The SM product result above evaluates the algebraic relation on the same twelve inputs. The intervening supersymmetric evolution prevents interpreting it as an SM trajectory.

The supersymmetric pencil gives $y_m=0.0057510$, well below the withheld MSSM benchmark of approximately $0.01336$. The second construction gives a nearly degenerate upper pair in the common-scale exercise. Neither result establishes a successful physical mass prediction. The independent $Z$ width ratios would require additional control of radiative contributions to the two decays, as well as an accessible heavy scale for any appreciable absolute signal. No measured flavour-changing width has been used.

## Reproducing the calculation

From this directory use GNU C++ with quadmath.

~~~sh
g++ -std=gnu++17 -O2 quark-lepton-maps.cpp -lquadmath -o /tmp/quark-lepton-maps
/tmp/quark-lepton-maps
~~~

### Exact reduction

Use the eight central coefficients $(2.76,1390,502000,5.2,103,6000,2.1128,7889)$ with marginal errors $(0.07,30,8100,0.1,2,70,0.002,8)$, converting both by $10^{-6}\sqrt{901}$ with an additional divisor 30 for $u,c,t$. Form $V=R_{23}U_{13}R_{12}$ from $(\theta_{12},\theta_{23},\theta_{13},\delta)=(0.22702,0.03823,0.00337,1.139)$ radians, with marginal errors $(0.00082,0.00038,0.00007,0.023)$. The upper-right element of $U_{13}$ is $s_{13}e^{-i\delta}$.

Write the matrix pair $(S,L_0)$ as $(D_d^{-1}V^T D_u,D_u^{-2})$ for the pencil and $(D_u^{-1}V^*D_d^{-1},D_d^2)$ for the inverse product. Here $D_u,D_d$ contain the positive quark inputs. Use $K=S^\dagger S$, $K^{-1}=S^{-1}(S^{-1})^\dagger$, $T=\mathrm{tr}K$, $R=\mathrm{tr}K^{-1}$ and $P=|\det S|^2$. The eigenvalues $z_1<z_2<z_3$ solve

$$
 z^3-Tz^2+PRz-P=0.
$$

Compute $z_3$ from the largest root, initialized at $T$, and $1/z_1$ from the largest reciprocal root obtained by swapping $T,R$ and inverting $P$. Recover $z_2=P/(z_1z_3)$. This avoids subtracting nearly equal leading terms. Compute the largest eigenprojector of $K$ as $P_3=(K-z_1I)(K-z_2I)/[(z_3-z_1)(z_3-z_2)]$, the largest eigenprojector $P_1$ of $K^{-1}$ in the same manner, and $P_2=I-P_1-P_3$.

With $q=y_l/y_h$, compute

$$
 r=\frac{z_2-z_1}{z_3-z_1},\quad y_m=\frac{y_l}{\sqrt{q^2+(1-q^2)r}},\quad
 t^2=\frac{1-q^2}{q^2z_3-z_1},\quad p_i=\frac{t^2z_i}{1+t^2z_i},
$$

$$
 R_Z=\frac{\Gamma(Z\to h^\pm m^\mp)}{\Gamma(Z\to h^\pm l^\mp)}
 =\frac{p_2^2\,\mathrm{tr}(P_1L_0P_2L_0)}{p_3^2\,\mathrm{tr}(P_1L_0P_3L_0)}.
$$

These are leading tree widths, neglecting final-state masses and higher powers of the electroweak scale over heavy masses. For a separate physical calculation use mass rows $(m_0 I,0)$ and $M(tC,F)$, choosing $C=D_u,F=V^*D_d$ for the pencil and $C=V^* D_d^{-1},F=D_u$ for the inverse product. Then $FS=C$. The heavy singlet contribution to the left $Z$ current is proportional to $J=C^\dagger(t^2 CC^\dagger+FF^\dagger)^{-2}C$. The ratio of $\mathrm{tr}(P_1 J P_j J)$ for $j=2,3$ gives the same answer with relative differences below $5\times10^{-24}$ in binary128 arithmetic. The inverse-product dimension-four gap ratio is one-loop invariant in a one-Higgs SM interval. The pencil and the current ratios do not have this protection. Finite matching terms are independent of these numerical checks.

### Sensitivities

Let $a_i$ be a calibration coordinate with marginal error $\sigma_i$ and $f$ any positive output. Each row below reports $s_i=\sigma_i\partial_{a_i}f/f$ for the stated column. The sum of absolute values bounds the fractional first-order variation for a simultaneous box of one marginal error per coordinate. By the triangle inequality for random variables in $L^2$, it also bounds the linearized standard error for arbitrary input correlations. This is neither a nonlinear enclosure nor a confidence level. No pole or threshold uncertainty is included.

The source is [quark-lepton-maps.cpp](quark-lepton-maps.cpp). It uses binary128 real and complex components, centered shifts by $10^{-6}\sigma_i$ and half that size, and Richardson extrapolation. The maximum difference of the two pre-extrapolation fractional responses is below $9\times10^{-17}$. The final residual called “Higgs map residual” is $\|C-FS\|_F/\|C\|_F$.
