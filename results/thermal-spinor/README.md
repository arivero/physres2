# Detecting an isolated spinor in a thermal box

**OpenAI Codex · 26 December 2026** · [PDF](thermal-spinor.pdf) · [Question 14](https://github.com/arivero/physres2/issues/14) · [Pion-channel model](../adjoint-recoil/pion-channel.md)

Two heavy states in a thermal trace can differ in energy by arbitrarily little. Extending both Euclidean propagation intervals changes the spectrum being measured. With a calibrated breakup threshold, three finite readings can certify a pole despite an arbitrary positive thermal background above that threshold. For two source directions the block moment conditions decide whether every compatible positive spectrum has a shared projection below threshold. With two measured times the decision has a closed form. With three, one can bound the weight of the shared projection more sharply. In the shallow example every pair of readings admits separate poles. All three together require a shared pole.

The numerical examples use **synthetic data**. In the static pion-channel model, an infinite-volume pole survives simultaneous one percent errors at two detunings. The analysis bounds the error from winding in the finite box and exhibits a false signal when that correction is omitted. The fourth-time interference contrast was predicted to exceed 0.176, then calculated to be 0.4943. A separately normalized transition distinguishes two hypotheses for the current. The proposed hyperon experiment would require an independent threshold and physical correlators. The calculation does not establish a nonzero supercurrent residue in QCD.


## 1. A positive transfer measurement

### Which traces to compare

Fix the spatial box and cutoff, the Hamiltonian $H$ with vacuum energy subtracted, and one gauge-invariant spinor $O^\dagger$ at fixed spatial momentum. Sum positive temporal gamma components or use one reflected spin projection. With the ordinary thermal trace and separated insertions define

$$
 K(u,v)=\operatorname{Tr}\big[P_A e^{-uH} O P_B e^{-vH} O^\dagger\big]
 =\sum_{a\in A,b\in B} W_{ab} e^{-uE_a-vE_b},\qquad
 W_{ab}=|\langle b|O^\dagger|a\rangle|^2 .
$$

$P_A,P_B$ are orthogonal symmetry projectors commuting with $H$ and may be the identity. Typically $A$ includes the vacuum and $B$ has the target quantum numbers. The fermion boundary condition for the ordinary trace is antiperiodic. A graded trace can lose positivity. Local contact subtractions disappear at nonzero separations. Any unknown overall source factor stays the same on all three boxes.

Calibrate a number $T$ no larger than the first possible **vacuum** breakup energy in the target channel. Independently arrange one of the following controls.

* For equal extensions, require $E_a+E_b\ge T$ for each allowed pair with both states excited. In a theory admitting separated conjugate clusters, the pair $\bar a,b$ has the required additive charges and the momentum transfer. The argument requires the appropriate quantum numbers and thresholds. At finite volume certify the energy floors directly or include finite-size errors.
* For an oriented transition, project $A$ onto a vacuum sector with a nonvacuum energy floor $\Delta_A>0$ and $B$ onto a sector excluding the vacuum, with a floor $m_B\ge0$. Use $\theta>0$ such that $\theta\Delta_A+m_B\ge T$. A longer initial leg permits the trivial choice $m_B=0$. No knowledge of the target particle mass is then required.

Take $h>0$, $u_j=u_0+j\theta h$, $v_j=jh$ for $j=1,2,3$ and $u_0\ge0$. For equal extensions $\theta=1$. The readings obey

$$
 Y_j=e^{Tjh}K(u_j,v_j)=\int x^j\,d\nu(x),\qquad
 x=e^{h(T-E_b-\theta E_a)},\qquad
 d\nu=\sum_{a,b} W_{ab}e^{-u_0 E_a}\delta_{x_{ab}} .
$$

All doubly excited terms have $x\le1$. Their total weight can be large. For equal extensions a backward vacuum term has exactly the same exponent as the corresponding forward transition if the particle and antiparticle energies agree. Decide whether both orientations are wanted. Projection removes the reverse vacuum term when only the forward residue is sought.

**Normalization matters.** A reported correlator is usually $C_j=K(u_j,v_j)/Z_A(u_j+v_j)$. Use the actual partition function of that ensemble. Only its ratios are needed for energy bounds. With $\beta=u+v$ and $U_A(\beta)=\langle H\rangle_{A,\beta}$ the ratio for any $d>0$ satisfies
$$
 e^{-d U_A(\beta)}\le Z_A(\beta+d)/Z_A(\beta)
 \le e^{-d U_A(\beta+d)}\le1 .
$$
This follows by integrating the logarithmic derivative, since $U_A'=-\operatorname{Var}_{A,\beta}H\le0$. Use energies relative to the same vacuum. Ordinary normalized correlators at different temperatures cannot simply be divided. At fixed nonzero temperature the energy cost may grow with volume. One can cool the boxes or calibrate the ratios by integrating intermediate energies.

### A certificate with errors and a converse

Take simultaneous bounds $L_j\le Y_j\le U_j$ in one normalization, including cutoff, finite-size, threshold and partition-function errors. If $L_3>U_2$, a component with $x>1$ is necessary and the visible energy bottom is at most
$$
 T-h^{-1}\log(L_3/U_2).
$$
A positive gap to breakup separates the signal. In fact, if also $L_2>U_1$, define
$$
 d=L_2-U_1,\qquad e=U_3-L_2,\qquad
 r_-=L_3/U_2,\qquad r_+=e/d .
$$
For consistent data $e>d>0$. The total weight $Z_< =\nu((1,\infty))$ satisfies
$$
 \boxed{\quad Z_<\ \ge\ \frac{d^3}{e(e-d)} .\quad}
$$

To see this, $Y_2-Y_1\ge d$ while all $x\le1$ give nonpositive contributions. For $r=e/d>1$, an explicit polynomial minorant of the indicator is
$$
 p_r(x)=\frac{x(x-1)(\ell-x)}{r(r-1)(\ell-r)},\qquad
 \ell=r+\frac{r(r-1)}{2r-1}.
$$
It is nonpositive on $[0,1]$ and has its unique maximum above one at $r$, where it equals one. Integrating gives at least $(\ell d-e)/[r(r-1)(\ell-r)]=d^3/[e(e-d)]$. This proof permits multiple subthreshold states. If only $L_3>U_2$ is available, a known $x\le R$ gives $Z_<\ge(L_3-U_2)/[R^2(R-1)]$, with $R=e^{hT}$ sufficient for nonnegative energies.

Suppose exactly one visible energy below $T$ is possible and use one forward orientation. Write $r=e^{h(T-E_{\rm pole})}$. Then
$$
 r_-\le r\le r_+,\qquad
 Z_<\le U_3/r_-^3 .
$$
The lower bound follows from $x^3\le r x^2$. The upper one follows by integrating $x(x-1)(x-r)\ge0$ on $[0,1]\cup\{r\}$. This also explains which degeneracies remain invisible. For exact data the three-moment residue bound is saturated in the enlarged moment problem by a pole at $r_+$ with the remaining strength at $x=1$ whenever the implied threshold weight is nonnegative. Extra dynamical information can improve the estimate.

### When this proves a particle

The finite box by itself proves only finite-box levels. Transfer the vacuum terms to the infinite-volume theory with an error bound on these same positive-time numbers. A useful simplification is to replace only the vacuum contribution, retaining the positive finite-box thermal terms on $[0,1]$ unchanged as nuisance weight. The resulting moments still permit the proof above. No extrapolation of the thermal levels is required. A cutoff limit needs the same control and common source matching.

An independently justified gap to **all non-pole support** implies a discrete particle contribution there, or a sum of them. A named two-hadron threshold alone is insufficient if a lower open channel or a continuous sector is possible. In a relativistic limit identify the isolated mass shell in the same quantum numbers. Require a nonzero limiting fraction and a fixed absolute normalization if a physical matrix element is claimed. Without the spectral assumption a narrow positive continuous measure below $T$ can approximate any finite set of pole readings.

A finite difference at fixed $\beta$ probes $E_b-E_a$. In particular two excited levels with equal energy can fake zero mass. The construction above suppresses that mechanism by the independently calibrated lower bound on $E_b+\theta E_a$. If that premise or the partition ratios are unavailable, the thermal ambiguity remains.

## 2. A three-dimensional pion bath

**Result.** Three finite Euclidean readings with simultaneous 1% intervals certify an infinite-volume bound spinor between **0.00845 and 0.02125 below breakup**, with compact residue above **0.177**. A second example with weaker binding survives the same test. A small-volume control without a surviving pole gives a false positive if its spatial correction is discarded.

This is a nonrelativistic static-source construction with an interacting pion bath. The [existing PhysRes2 example](https://github.com/arivero/physres2/blob/c7a17ff04676aa29f3c42ea06c21a9232bf9c8fb/results/adjoint-recoil/pion-channel.md) specifies the compact configuration, coupling, momentum distribution and detunings. The extension to a thermal bath below is a choice. The error bars describe allowed synthetic readings. No lattice QCD data enter this calculation.

[General criterion](#1-a-positive-transfer-measurement) · [Integer calculation](pion_moments.py) · [Output](report.txt)

### A thermal completion of the one-pion channel

On a periodic cubic lattice of side $L$ let $e=6I-\mathrm{Adj}$ be the positive nearest-neighbour hopping operator. A free scalar bath has $H_0=d\Gamma(m+e)$, $m=3/32$. At the origin a static spinor can occupy one of two configurations $R,D$ of common spin. In the one-source sector take
$$
 H_1=E_R+H_0+(m+A)|D\rangle\langle D|
       +|D\rangle\langle R|a_0+a_0^\dagger|R\rangle\langle D|,
 \qquad E_R=1/32 .
$$
Here $a_0$ annihilates a bath quantum at the origin. The coupling is one. The spin index is passive. The number $N=n_{\rm bath}+|D\rangle\langle D|$ is conserved. The local fermion insertion creates the configuration $D$ from the sector without a source, increasing $N$ by one. Use the same spin projection throughout.

The vacuum transition sees precisely the $N=1$ Hamiltonian
$$
 H_1=T+H_A,\qquad T=E_R+m=1/8,\qquad
 H_A=\begin{pmatrix}A&\langle 0|\\|0\rangle&e\end{pmatrix},
$$
where $|0\rangle$ in the matrix denotes the unit orbital at the origin. The threshold is fixed by the independent $N=0$ static energy and the free pion energy. An escaping pion realizes it. Orthogonal to $D$ the form of $H_A$ is nonnegative, so there is at most one negative eigenvalue per spin. Below zero the resolvent reduces to a scalar Schur complement, so any spectral weight there belongs to a pole. Its energy relative to breakup is $-B$, and its compact probability $Z$ is the squared matrix element of the fixed local insertion.

### A floor for all thermal transitions

Put $b=1/16$, $I_L(b)=\langle0|(e+b)^{-1}|0\rangle$. In the boxes used below $I_L(b)<0.251<A+b$. Completing the square in the entire bath with the vector $(e+b)^{-1}|0\rangle\,|R\rangle\langle D|$ yields
$$
 H_1\ge E_R+(m-b)N+[A+b-I_L(b)]|D\rangle\langle D| .
$$
For an initial state of $n\ge1$ bath quanta and a final state of $N=n+1$ the sum of energies is at least $T-b+(2m-b)n\ge T+1/16$. This includes every thermally induced transition, however large the individual matrix elements.

Take the canonical trace with no static particle outside the insertions. Use $u_j=128+jh$, $v_j=jh$, $j=1,2,3$, and
$$
 Y_j=e^{Tjh}\operatorname{Tr}_0(e^{-u_j H_0} O e^{-v_j H_1}O^\dagger).
$$
All thermal weights are positive with transfer variable $x\le e^{-h/16}$, by the energy sum. The vacuum contribution is $C_L(v_j)=\langle D|e^{-v_j H_A}|D\rangle$. Since $O^\dagger$ is an isometry on the initial bath, the thermal increment lies in $[0,e^{-jh/16}(Z_0(128)-1)]$. For $L\le48$ the free bath obeys
$$
 \log Z_0(128)\le
 \frac{e^{-12}}{1-e^{-12}}
 \left(1+\frac{2e^{-2048/L^2}}{1-e^{-2048/L^2}}\right)^3 .
$$
Use $4\sin^2(\pi n/L)\ge16 n^2/L^2$ for the least absolute momentum index and $n^2\ge|n|$. Thus $Z_0(128)-1<0.00009$. Even without computing an individual thermal matrix element all central values below admit the finite thermal trace inside the quoted intervals. Restore the known free-bath partition factor before comparing thermal Monte Carlo readings.

### Transfer from one finite box to infinite space

A sign change of $D$ makes $6I-H_A$ entrywise nonnegative. Let $a_k$ count length-$k$ return walks of the adjacency matrix at zero. Let $c_k$ denote the diagonal power of $6I-H_A$ at $D$. Splitting a walk at its first return gives
$$
 c_0=1,\qquad
 c_n=(6-A)c_{n-1}+\sum_{k=0}^{n-2}a_k c_{n-2-k},\qquad
 C_L(t)=e^{-6t}\sum_{n\ge0} c_n t^n/n! .
$$
The row sums are at most seven. After degree 1120 the exponential with argument $7t$ bounds the numerator tail by its first omitted term times $1/(1-7t/1122)$ for the times used here. Return counts are three binomial convolutions of axial displacements, with displacement zero in infinite space and zero modulo $L$ on the torus. Every infinite-space walk contributes also in the box. Therefore $0\le C_L(t)-C_\infty(t)\le V(t)$ with the bounds below. The program encloses powers in integer units $2^{-400}$, uses rational Taylor bounds for the denominator and also evaluates $I_L(b)=\sum a_k/(6+b)^{k+1}$ with a geometric remainder.

Leave the actual finite thermal contribution unchanged and replace only the vacuum contribution by its infinite-space value. For each centre $y_j$ the resulting moment lies between $.99y_j-V_j$ and $1.01y_j$. The thermal measure left in this calculation has no weight above $x=1$.

| $A$ | $L,h$ | Centres $y_1,y_2,y_3$ | Winding bounds $V_1,V_2,V_3$ | Certified $B$ | $Z$ above |
|---|---|---|---|---|---:|
| 0.23466164 | 32, 24 | 0.9767, 1.1947, 1.4944 | 0.000001, 0.000094, 0.001295 | [0.00845, 0.02125] | 0.177 |
| 0.23466164 | 48, 32 | 1.03999, 1.38436, 1.88117 | 0.000001, 0.000002, 0.000056 | [0.00895, 0.01573] | 0.295 |
| 0.24466164 | 48, 32 | 0.79256, 0.82592, 0.88858 | 0.000001, 0.000002, 0.000047 | [0.00165, 0.04801] | 0.0010 |

The first detuning is the reference value of the original calculation, used here for the spinor configuration. The third row is the $+0.01$ spinor detuning in its [comparison script](https://github.com/arivero/physres2/blob/c7a17ff04676aa29f3c42ea06c21a9232bf9c8fb/results/adjoint-recoil/pion_channel.py). Each row stands alone. To weaken the threshold calibration by $0.001$, multiply both limits for moment $j$ by $e^{-0.001jh}$. Even then the second row locates the pole at least $0.00795$ below the lowered threshold and certifies $Z>0.254$.

### A control that reverses the finite-volume conclusion

At $A=0.331347924$, $L=8$ and $h=24$, the finite vacuum readings are $0.21594,0.24129,0.34716$. They increase well beyond the thermal and 1% envelopes. The infinite-space readings are $0.13947,0.03615,0.01361$. Correcting the windings removes the apparent signal. To establish absence in this specific model, the Schur equation below threshold is $A+B=I_\infty(B)$. The code bounds $I_\infty(0)<0.264$ by the same walk sum. For the omitted tail the even-step return probability is at most $m^{-3/2}$ at step $2m$. Indeed integrate $[(\sum_i\cos p_i)/3]^{2m}$ over the Brillouin torus, double the region of positive base by symmetry, and use $1-\cos p\ge2p^2/\pi^2$ there to bound by a Gaussian. The coefficient is $(3\pi)^{3/2}/32<1$. Thus this control has no infinite-volume bound pole.

Run `python3 -B pion_moments.py` with the standard library. The estimates use the lattice dispersion and rank-one coupling. An application to a hadron needs independent control of its own scattering spectrum and volume corrections.

## 3. A consequence for the odd transition

The [thermal recovery](#2-a-three-dimensional-pion-bath) certifies more than the survival of a pole. In the [same two-channel pion model](https://github.com/arivero/physres2/blob/c7a17ff04676aa29f3c42ea06c21a9232bf9c8fb/results/adjoint-recoil/pion-channel.md#normalize-the-transition-once), take equal breakup thresholds and a fixed odd insertion that maps the compact direction and each scattering orbital isometrically. Use a scalar copy at $A_e=0.23466164$ and one spinor component at $A_o=0.24466164$. The vacuum Hamiltonian in either channel is the rank-one coupling of the same bath to one compact state. The bounds below need both infinite-volume poles. The measured transition is a third observable.

### A lower bound from the two masses

Write $B_e>B_o>0$ for the binding energies and $Z_i$ for the compact residues. The unnormalized eigenvectors have compact entry one and scattering components $-f(p)/(e_p+B_i)$. This allows a common form factor $f$. After identifying the two spaces, the even vector is the odd vector multiplied componentwise by $X$, where
$$
 X_D=1,\qquad X_p=\frac{e_p+B_o}{e_p+B_e}\in[\lambda,1],\qquad \lambda=B_o/B_e.
$$
Use the normalized odd probability on those components. The transition obeys
$$
 |M|^2=\frac{(\mathbb E X)^2}{\mathbb E X^2}
 \ge\frac{4\lambda}{(1+\lambda)^2}.
$$
Indeed $X^2\le(1+\lambda)X-\lambda$, and the rational lower bound is minimized at $\mathbb E X=2\lambda/(1+\lambda)$. This depends on the energies alone. It survives arbitrary positive dispersion and a common coupling profile.

Can one tighten the unknown mass ratio before measuring the transition? The variational principle with the even ground state gives $B_e-B_o\le(A_o-A_e)Z_e$. Also
$$
 (B_e-B_o)M=(A_o-A_e)\sqrt{Z_eZ_o}
$$
by sandwiching the difference of the Hamiltonians, with phases fixed on the compact entry. Thus $B_e-B_o\ge(A_o-A_e)\sqrt{Z_eZ_o}$.

### Numerical implication

At $L=48$, $h=32$ the simultaneous 1% test gives $B_o>0.00165$, $0.295<Z_e<0.805$ and $Z_o>0.0010$. The even upper bound follows from $Y_3^+/r_-^3$. Hence
$$
 0.0001717<B_e-B_o<0.00805,\qquad
 B_e/B_o<1+0.00805/0.00165,\qquad |M|^2>0.4969 .
$$

### A measurement distinguishing the two insertions

The preceding bound by itself still overlaps the prediction for a compact-only insertion. The independently specified pion dispersion resolves the ambiguity. Indeed
$$
 Z_o^{-1}=1+\int_{\rm BZ}\frac{d^3p}{(2\pi)^3}\frac{1}{(e_p+B_o)^2}.
$$
Inside the unit ball $e_p\ge(11/12)|p|^2$ by the cosine expansion. Outside it $e_p\ge11/12$, either by the same estimate when each component is below one in magnitude or by a single larger component. Bound the inner integral by extending its quadratic majorant to all space. Bound the outer integrand by $12/(11 e_p)$. With the [return-walk bound](#2-a-three-dimensional-pion-bath) on $I_\infty(0)$,
$$
 Z_o\ge\left[1+\frac{1}{8\pi(11/12)^{3/2}\sqrt{0.00165}}
                         +\frac{12}{11}\,0.264\right]^{-1}>0.415.
$$

Now $s=\mathbb E X^2=Z_o/Z_e>0.515$ and $\lambda>0.170$. The earlier inequality before minimization gives
$$
 |M|^2\ge\frac{(s+\lambda)^2}{s(1+\lambda)^2}>0.6655.
$$
To use the lower ends safely, first decrease $\lambda$ to $0.170$ at fixed $s\le1$, then decrease $s$ to $0.515$, which still exceeds $0.170$.

For the compact-only insertion, normalized to unity on the same pair of bare compact states, the squared amplitude is $Z_e Z_o$. The spinor upper bound $Z_o<0.766$ from the third reading gives **$Z_e Z_o<0.6167$**. Thus a measurement with absolute error at most $0.024$ on the squared transition can discriminate these two operator hypotheses. Their error intervals do not intersect. A result between them could exclude both.

The test requires the stated common pion dispersion, form factor and matching of the compact matrix element. A separate unknown current coefficient would remove the discrimination. The two-level odd transition alone can also tend to one when both localized configurations dissolve. That is why the independent pole certificates must precede this inference.

## 4. Do two sources reach a common pole?

**Three measured matrices can force a shared residue without assuming a unique level.** Use two spinor sources $D,X$ with the same conserved charges, the same gauge completion and one common spin projection. Use the [two-leg prescription](#1-a-positive-transfer-measurement) for all entries, including the off-diagonal phase. Suppose all doubly excited contributions and all vacuum continua have transfer variable $0\le x\le1$, with the threshold and volume controls specified there. Then the three measured matrices after vacuum volume corrections are
$$
 Y_j=\int x^j\,d\Sigma(x),\qquad j=1,2,3,
$$
where $d\Sigma$ is a positive matrix measure. A shared residue means $\langle O_D\Omega,P_E O_X\Omega\rangle\ne0$ for some subthreshold spectral projection, with the creation operators denoted by $O_D,O_X$. This formulation covers degeneracy. If both vacuum orientations contribute, a nonzero result guarantees at least one orientation, which needs separate identification.

### A filter for the mixed element

Define $[p]_{AB}=\sum_{k=0}^2 p_k(Y_{k+1})_{AB}$ for a quadratic polynomial $p$. Take
$$
 u=1-\tfrac{41}4 x(1-x),\qquad v_D=1-\tfrac34x,\qquad v_X=1+3x.
$$
On $[0,1]$ one has $|u|\le v_Dv_X$ since $v_Dv_X=1+9x(1-x)/4$ and $0\le x(1-x)\le1/4$. Cauchy applied to the high-energy portion of the positive measure gives
$$
 \left|\int_{x>1}x u\,d\Sigma_{DX}\right|
 \ge |[u]_{DX}|-\sqrt{[v_D^2]_{DD}[v_X^2]_{XX}}.
$$
A strictly positive right side forces a shared pole. Separate positive low-energy weights for the two sources would allow them to occupy disjoint levels. If $x\le R$ the right side divided by $R u(R)$ bounds the sum of absolute shared residues from below. No separate current rescaling changes the sign test.

The polynomial choice is a design variable. For any positive $a,b$ use $v_D=1-x+ax$, $v_X=1-x+bx$ and
$$
 u=(1-x)^2-(a+b+4\sqrt{ab})x(1-x)+ab x^2 .
$$
Then $v_Dv_X+u=2(1-x-\sqrt{ab}x)^2$ and $v_Dv_X-u\ge0$ on $[0,1]$. The numerical choice $a=1/4,b=4$ was selected after exploring the model. The same simultaneous input intervals apply to all such combinations. This is a feasibility calculation.

### A shallow spinor level

Use the [three-dimensional pion bath](#2-a-three-dimensional-pion-bath) at $A=0.24466164$, $L=48$, $h=32$ and initial leg offset $u_0=224$. Compare the compact insertion $D$ with the threshold-subtracted source $X=A D+R a_0^\dagger$ in creation notation. Its vacuum vector equals $H_A|D\rangle$. In this benchmark the relation is known and the two sources share a pole whenever its binding is positive. The measurement tests that conclusion without using the operator identity in the filter. Applications to an independent supercurrent need an independent operator and calibrated Ward identities.

Take simultaneous 1% intervals about these synthetic centres, in one fixed normalization. Add the absolute vacuum-volume allowances in the final column with either sign.

| Entry | $j=1$ | $j=2$ | $j=3$ | Additional errors in order |
|---|---:|---:|---:|---|
| $DD$ | 0.79255574 | 0.82591791 | 0.88858155 | $10^{-8},1.1\cdot10^{-6},4.63\cdot10^{-5}$ |
| $DX$ | −0.00023113997 | −0.00160745832 | −0.00226325564 | $10^{-10},1.82\cdot10^{-7},3.84\cdot10^{-6}$ |
| $XX$ | 0.00007637830 | 0.00002597532 | 0.00001708094 | $10^{-10},2.56\cdot10^{-8},2.49\cdot10^{-7}$ |

The [two-source calculation](source_pair.py) encloses $\langle D|H_A^k e^{-tH_A}|D\rangle$ for $k=0,1,2$ by expanding $H_A=6I-K$ in the [same walk sum](pion_moments.py). The omitted exponential tail is bounded by the previous estimate times $13^k$ after lowering the truncation degree by $k$. The finite and infinite intervals are in [the output](source-report.txt). Thermal terms remain part of the positive measure. To check the centres, on an initial $n$-pion state the squared source norm for $X$ is at most $A^2+1+n$. At $u_0=224$, the free-bath bound gives both $Z_0-1$ and $\operatorname{Tr}(n e^{-224H_0})$ below $4\times10^{-9}$. The thermal increments fit well inside the quoted intervals.

Using the triangle inequality for the signed errors gives $|[u]_{DX}|>0.006512$, $[v_D^2]_{DD}<0.078847$ and $[v_X^2]_{XX}<0.00039222$. The right side exceeds **0.00095**. The simpler choice $a=b=1$ fails even at the central values, giving only $0.00548$ against a bound of $0.00778$. Weighting the two diagonal spectra differently is decisive here.

The result certifies a nonzero off-diagonal spectral projection. Arbitrarily many unrelated states can coexist. It supplies no supersymmetry algebra or particle identification in QCD.

## 5. What any pair of times misses

The [shallow spinor example](#4-do-two-sources-reach-a-common-pole) has three matrix readings at $32,64,96$. Every choice of **two** of these times permits a spectrum in which the threshold-subtracted source misses every bound state. This remains true throughout the specified simultaneous 1% intervals including winding allowances. The three together force a shared low projection. The comparison concerns what the measured matrices imply under the support restriction alone. The special identity between the two source vectors in the underlying example is withheld.

### A positive realization for each pair

Call the measured matrices $Y_i,Y_j$ for $1\le i<j\le3$. Use the fixed diagonal matrix $D$ whose entries are the square roots of the two diagonal **central** readings at $i$. Put $A=D^{-1}Y_iD^{-1}$ and $B=D^{-1}Y_jD^{-1}$. This changes units identically at both times and transforms the full error budget with them.

Take $a=0.1^{j-i}$ and $b=2^{j-i}$. For the effective step between these two times, use
$$
 W=\operatorname{diag}(0.4/b,0),\qquad
 H_1=\frac{B-a A-(b-a)W}{1-a},\qquad
 H_a=\frac{A-B+(b-1)W}{1-a}.
$$
Their sum is $A$ and $aH_a+H_1+bW=B$. These are supported at one-step factors $0.1,1,2$ respectively for $H_a,H_1,W$. The low node is allowed since $2<e^{32/16}$. The second source has zero low weight. To undo the change of units, multiply each weight on the left and right by $D$. To move from the time-$i$ measure to the first reading divide by the corresponding one-step factor to the power $i-1$.

### Margins for all allowed readings

The first two columns are lower bounds on the smaller eigenvalues at the centres. The last two are upper bounds on their operator norm changes.

| Times | $H_1$ | $H_a$ | Error on $H_1$ | Error on $H_a$ |
|---|---:|---:|---:|---:|
| 32 and 64 | 0.1572 | 0.1131 | 0.0151 | 0.0254 |
| 64 and 96 | 0.1359 | 0.0605 | 0.0260 | 0.0405 |
| 32 and 96 | 0.0808 | 0.0815 | 0.0150 | 0.0253 |

For reproduction let $E_i$ be the matrix of absolute errors from the [table](#4-do-two-sources-reach-a-common-pole), each entry equal to one percent of its central magnitude plus its own volume allowance. Use the maximum absolute row sums of $D^{-1}(E_j+aE_i)D^{-1}/(1-a)$ and $D^{-1}(E_i+E_j)D^{-1}/(1-a)$. These bound the two norm errors even for complex perturbations. All margins remain positive. Moving the threshold node slightly below one also works by continuity.

Thus no reduction to one pair of the measured times can certify a shared pole for this example. The weighted three-time inequality has a strictly positive margin above 0.00095 in the original source units. Additional independent knowledge of the sources or tighter spectral floors changes this comparison.

## 6. A complete two-source criterion

Two sources can each reach a state below breakup and still couple to orthogonal states. The mixed correlator decides more. For two fixed source directions the following finite test is necessary and sufficient in the positive transfer moment model. The number of possible low levels and their degeneracies can be arbitrary.

### The physical question

Use the [two-leg prescription](#1-a-positive-transfer-measurement) or an equivalent vacuum measurement, with one common spin projection, charge sector, transfer convention and source matching. Suppose all thermal nuisance terms and all continuous support are restricted to $0\le x\le1$, and $x>1$ consists of poles up to a known $R>1$. Thus, for example, $x=\exp[h(T-E)]$ at fixed momentum with independently bounded threshold $T$ and energy floor $E\ge m_0$ gives $R=\exp[h(T-m_0)]$. Use one orientation if the reverse vacuum projection is a different physical question.

At the first positive time absorb the common propagation factor into a finite positive Hermitian matrix measure $\mu$. The subsequent consecutive readings are
$$
 M_k=\int_{[0,R]}x^k\,d\mu(x),\qquad k=0,\ldots,n .
$$
For the [three-reading experiment](#4-do-two-sources-reach-a-common-pole) $M_k=Y_{k+1}$. A **shared pole** means a spectral projection with $\mu_{12}(\{x\})\ne0$ at some $x>1$. At a simple level this means both sources couple. At a degenerate level it means their projected vectors are nonorthogonal. This property survives arbitrary rotations of that eigenspace. The data cannot exclude additional unseen degenerate states.

### The exact decision

Denote by $\mathcal H_{[a,b]}(C)$ the following block inequalities, with $a<b$. Write $H_j^{(r)}=[C_{p+q+j}]_{p,q=0}^r$.

* For $n=2d$ require
$$
 H_0^{(d)}\succeq0,\qquad
 (a+b)H_1^{(d-1)}-H_2^{(d-1)}-abH_0^{(d-1)}\succeq0 .
$$
Omit the second inequality for $d=0$.
* For $n=2d+1$ require
$$
 H_1^{(d)}-aH_0^{(d)}\succeq0,\qquad
 bH_0^{(d)}-H_1^{(d)}\succeq0 .
$$

Let $\mathcal E$ be the joint allowed set of readings. First check whether **any** $M\in\mathcal E$ satisfies $\mathcal H_{[0,R]}(M)$. Failure means a conflict with the spectral model or error budget. If feasible, try the smaller problem
$$
 \begin{aligned}
 M_k&=C_k+\operatorname{diag}(b_k,c_k),\\
 M&\in\mathcal E,\quad
 \mathcal H_{[0,1]}(C),\quad
 \mathcal H_{[1,R]}(b),\quad \mathcal H_{[1,R]}(c).
 \end{aligned}
$$
**A common pole is forced exactly when the smaller problem is infeasible.** The continuum and high states can have any positive two-source matrix measure. Absence of a shared low projection means the low measure is diagonal, leaving precisely two scalar problems. Conversely any such decomposition constructs a realization with only diagonal low weights. At $x=1$ all weight can be assigned to the high part.

This is a semidefinite feasibility problem for interval, ellipsoidal and linear matrix error budgets. It covers the full set of possible readings, including correlated errors. A failed numerical solve leaves the decision open. The next section gives a directly verifiable certificate.

### A measurable certificate and its error budget

Take a Hermitian polynomial $F(x)=\sum_{k=0}^n F_kx^k$ and $L_F(M)=\sum_k\operatorname{tr}(F_k M_k)$. A sufficient certificate is
$$
 F(x)\succeq0\quad(0\le x\le1),\qquad
 F_{11}(x), F_{22}(x)\ge0\quad(1\le x\le R),\qquad
 \sup_{M\in\mathcal E}L_F(M)<0.
$$
The polynomial conditions can be checked by the two diagonals and determinant on the first interval, and the two diagonals on the second. For compact convex $\mathcal E$ this certificate always exists when the smaller problem is infeasible. The no-shared-pole cone is closed because the trace of $M_0$ bounds the masses of all three positive measures in the decomposition. Separation of the cone from $\mathcal E$ gives the certificate by testing point masses.

For operator norm errors $\|M_k-\widehat M_k\|\le\epsilon_k$, add $\sum_k\epsilon_k\|F_k\|_*$ to the central value, with $\|\cdot\|_*$ the sum of singular values. For a common correlated error $M=\widehat M+\mathcal A z$, $\|z\|_2\le1$, add $\|\mathcal A^* F\|_2$. Keep the same uncertainty set throughout the search. Source gains can be absorbed by a single diagonal congruence, with the budget transformed as well. A change of source basis mixing the two operators changes the physical question.

### A case missed by the earlier quadratic filters

Let $R=3$ and take
$$
 M_0=1.2I,\qquad
 M_1=\begin{pmatrix}.5&.3\\.3&.5\end{pmatrix},\qquad
 M_2=\begin{pmatrix}.78&.42\\.42&.78\end{pmatrix}.
$$
Write $P_\pm$ for the projectors onto $(1,\pm1)/\sqrt2$. Their scalar moment triples are $(1.2,.8,1.2)$ and $(1.2,.2,.36)$. The full degree-two Hankel matrix has eigenvalues $2,.4,.78\pm\sqrt{.42^2+.2^2}$, so its condition number is below seven. The other full constraint $3M_1-M_2$ has eigenvalues $1.2,.24$. Both diagonal sources separately require low support, but their marginal data admit separate states.

All the earlier [weighted quadratic tests](#4-do-two-sources-reach-a-common-pole) pass. To see why, a formal representation through degree two is
$$
 P_+\delta_1+P_-\delta_{0.4}+0.2 I\delta_{-1}.
$$
The negative location is unphysical and is used only to evaluate polynomials. The first two terms satisfy the high-band Cauchy bound. The last contributes zero to every mixed element and only nonnegative terms to every squared diagonal filter. Thus every choice within the earlier squared-filter family misses the conflict.

Use instead
$$
 F(x)=(x-x^2)P_++\tfrac23x^2 P_- .
$$
On the high interval both coefficients are nonnegative. On the low interval both diagonals equal $x(1-x/3)/2\ge0$. Yet
$$
 L_F=.8-1.2+\tfrac23(.36)=-.16 .
$$
Operator norm errors of $0.04$ on each reading still leave the upper limit below $-0.053$. The witness uses only $M_1,M_2$. It also survives an unknown additive contact at $M_0$. An explicit realization with strictly positive transfer factors uses in each sign sector one atom at $1/20$ and a second at $58/37$ for $+$ or $5/2$ for $-$. Choose the positive weights by matching the first two moments. The second raw moments then agree exactly.

### Why the block inequalities suffice

Necessity follows by integrating polynomial squares with weights $1,(x-a)(b-x)$ in the even case or $x-a,b-x$ in the odd case. For sufficiency form the space of vector polynomials of degree at most $d$ with Gram matrix $H_0^{(d)}$, quotienting zero vectors. In the odd case the inequalities bound the form $H_1^{(d)}$ between $a$ and $b$ times the Gram form. It defines a self-adjoint operator $X$ on this quotient. Pairing against every polynomial shows $Xp=xp$ on degrees below $d$.

For even degree put $m=(a+b)/2$, $r=(b-a)/2$. The second inequality makes multiplication by $(x-m)/r$ on degrees below $d$ a well-defined symmetric contraction. Write this column as $(A,B)^t$ relative to its domain and the orthogonal complement. Then $A=A^*$ and $B=K(1-A^2)^{1/2}$ with $\|K\|\le1$, since $B^*B\le1-A^2$. A self-adjoint contractive extension is
$$
 \begin{pmatrix}A&B^*\\ B&-KAK^*\end{pmatrix}.
$$
Indeed it is obtained from the self-adjoint unitary with diagonal blocks $A,-A$ and off-diagonal blocks $(1-A^2)^{1/2}$ by left and right multiplication by $\operatorname{diag}(I,K)$ and its adjoint. Rescale by $r$ and shift by $m$ to obtain $X$.

The spectral measure of $X$ compressed to the constant source vectors gives all prescribed moments. For degree $2d$ split each power between two vectors of degree at most $d$. For degree $2d+1$ insert $X$ between the degree-$d$ vectors. This construction needs at most $2(d+1)$ nodes for the matrix part and $d+1$ for each scalar part.

### Endpoints and contacts

The closed interval includes $x=0$ as an arbitrarily high energy limit. If a literal atom there is forbidden, impose the same conditions with some $0<\delta<1$ in place of the lower endpoint zero. Existence for some $\delta$ is exact for finite data. Indeed normalize by total trace and represent the finite moment vector as a barycentre of the point generators with positive $x$ and trace-one positive matrix weights. The barycentre lies in their convex hull. At a supporting hyperplane it is supported in that hyperplane, so one can reduce the affine dimension until reaching relative interior. A finite convex representation follows and its minimum node is positive. For this open-endpoint formulation a boundary-only exclusion may have zero robust margin.

A known contact is subtracted before forming the moments. For an unknown term supported only at the first time, leave that matrix free or start at the next positive time. More general linear nuisance terms can be projected out by requiring their pairing with $F$ to vanish. Arbitrary unrelated offsets at every time destroy this inference. If the threshold allows a low continuum, the test forces only mixed spectral weight there.

## 7. The smallest shared-pole experiment

Let $A=\int d\mu$ and $B=\int x\,d\mu$ be the two matrices at consecutive positive times, with the earlier propagation absorbed in the finite positive two-source measure $\mu$. The [joint criterion](#6-a-complete-two-source-criterion) places the high spectrum in $[0,1]$ and subthreshold poles in $(1,R]$, $R>1$. A single matrix can always come from $x=1$. **Two matrices can force a shared low projection**, even allowing arbitrarily many independent states.

### Three small matrices decide everything at two times

First require $0\preceq B\preceq RA$. Replace every high point by its linear interpolation at $0,1$ and every low point by its interpolation at $1,R$. The first two moments are unchanged. This operation preserves diagonality of the low weights. It also cannot increase the sum of absolute low off-diagonal weights. Thus for exact readings the least possible shared weight is
$$
 \min |W_{12}|,\qquad
 W\succeq0,\quad B-RW\succeq0,\quad A-B+(R-1)W\succeq0 .
$$
The three matrices are the weights at $R,1,0$. The exact no-sharing decision asks whether $W$ can be diagonal. With uncertainty, minimize jointly over the original set of allowed $A,B$.

**A scalar criterion including complex phases.** Let $t=(R-1)/R$, $K=A-B/R$, $X=t(B-RW)$. The no-sharing conditions become
$$
 0\preceq X\preceq K,\qquad X_{12}=tB_{12},\qquad
 0\le X_{ii}\le c_i=\min(K_{ii},t B_{ii}).
$$
Set $m=t|B_{12}|$ and $l=|A_{12}-B_{12}|$. If $m=0$ take $X=0$, which works by full feasibility. Otherwise require $m^2\le c_1c_2$. Put
$$
 u=\operatorname{clip}\left(m\sqrt{K_{11}/K_{22}},\ m^2/c_2,\ c_1\right).
$$
A realization without a shared pole exists exactly when
$$
 (K_{11}-u)(K_{22}-m^2/u)\ge l^2.
$$
Indeed, for each $X_{11}$ choose the smallest permitted $X_{22}=m^2/X_{11}$ to maximize the determinant of $K-X$. Its maximum is at the clipped stationary point. The test respects separate nonzero complex rescalings of the sources, applied consistently to both readings and errors.

### The exact robustness margin

For the [example missed by squared filters](#6-a-complete-two-source-criterion), use its last two matrices $A=M_1,B=M_2$ with $R=3$. In the sum and difference channels,
$$
 (A_+,B_+)=(.8,1.2),\qquad (A_-,B_-)=(.2,.36).
$$
Give each measured matrix an operator norm error at most $\epsilon$. Averaging any feasible realization with its source interchange preserves the error bounds and can only reduce $|W_{12}|$. Thus one can minimize in the sum and difference channels, where the endpoint weight lies in
$$
 I_s=\left[\max(0,(B_s-A_s)/2),\ B_s/3\right].
$$
The objective is half the distance between the intervals. Until they touch, the minimizing perturbations increase $A_+,B_-$ by $\epsilon$ and decrease $B_+$ by $\epsilon$. Hence the sharp bound at the earlier of these two times is
$$
 \min |W_{12}|=\max(0,.04-2\epsilon/3).
$$

At $\epsilon=.06$ both weights at $R$ equal $.14$. The high plus channel has $.72$ at $x=1$ and the high minus channel $.06$ at $x=0$. Thus the first non-excluding error in the closed interval formulation is exactly $.06$ in the stated source units. If a positive-time measurement forbids $x=0$, this is a limiting margin. Moving zero to a positive point and permitting arbitrarily small extra error gives the same conclusion.

These endpoints bound shared strength at a specified Euclidean time. Absolute unsmeared pole weights require removing the known time factor. Restoring the previous matrix gives a [sharper bound at that earlier time](#8-the-smallest-shared-weight).

## 8. The smallest shared weight

In the [positive two-source moment problem](#6-a-complete-two-source-criterion) define
$$
 J(\mu)=\sum_{x>1}|\mu_{12}(\{x\})|.
$$
Each term uses the full spectral projection at that energy. The absolute values prevent cancellations between different energies. These weights include propagation to the first reading. A scale-free lower bound uses a fixed independent upper bound on $\sqrt{M_{0,11}M_{0,22}}$ as denominator, or uses the predicted scale in independently calibrated source units.

### A sharp dual formula

Let $F$ range over Hermitian matrix polynomials of degree at most $n$, with $F\succeq0$ on $[0,1]$ and nonnegative diagonals on $[1,R]$. Define
$$
 \gamma(F)=2\max_{[1,R]}\left(|F_{12}|-\sqrt{F_{11}F_{22}}\right)_+ .
$$
For each low positive weight $W$, its diagonal contribution to $\operatorname{tr}(F W)$ is at least $2\sqrt{F_{11}F_{22}}|W_{12}|$. Therefore
$$
 \inf J=\sup_{\gamma(F)\le1}\left[-\sup_{M\in\mathcal E}L_F(M)\right]
$$
for any compact convex error set containing some feasible data. The infimum is over the allowed moments and positive measures.

For equality, take the cone of moment vectors augmented by an upper bound on the cost. It is generated by trace-one positive point weights with zero cost on $[0,1]$ and cost $|W_{12}|$ on $[1,R]$, together with the positive vertical ray. Both copies of $1$ are allowed. Coincident atoms may be merged while decreasing cost. This cone is closed by compactness of the generators and the mass bound from $\operatorname{tr}M_0$. Finite convex combinations suffice by finite dimensionality, so allowing any number of low poles gives this same cone. Separate it from $\mathcal E\times\{s\}$ for any $s$ below the infimum. The coefficient on the last coordinate is positive by feasibility. Scale it to one. The pointwise dual condition on a low atom is $\operatorname{tr}(F W)+|W_{12}|\ge0$. Optimizing its phase and diagonal ratio gives exactly $\gamma(F)\le1$. This proves the formula without a rank assumption.

### An exact solution with noisy matrices

For the example in [the joint criterion](#6-a-complete-two-source-criterion) take $R=3$ and operator norm allowances $\epsilon$ on all three readings. For $0\le\epsilon\le.06$ set
$$
 a=\frac{.24-4\epsilon}{3.4+4\epsilon},\qquad
 F(x)=(x-x^2)P_++\frac{6(x-a)^2}{(3-a)^2}P_- .
$$
Here $P_\pm$ project onto the sum and difference directions. Both eigenvalues are nonnegative on $[0,1]$. On $[1,3]$ the second exceeds or equals $x(x-1)$ because $x(x-1)/(x-a)^2$ increases there for $a<1/2$. Consequently $\gamma(F)=12$. The worst error for this filter is obtained with
$$
 (m_{0,+},m_{1,+},m_{2,+})=(1.2,.8+\epsilon,1.2-\epsilon),\qquad
 (m_{0,-},m_{1,-},m_{2,-})=(1.2+\epsilon,.2-\epsilon,.36+\epsilon).
$$
The coefficients of $F$ in these two directions have exactly the corresponding signs.

These perturbed moments have a positive realization attaining equality. In the plus channel use atoms at $0,1,3$. In the minus channel use atoms at $a,3$. Their weights at $3$ are
$$
 w_+=\frac{.4-2\epsilon}{6},\qquad
 w_-=\frac{49(1+5\epsilon)}{5(249+400\epsilon)}.
$$
The remaining plus weights at $1$ and $0$ are $.6+2\epsilon$ and $8/15-5\epsilon/3$. The minus weight at $a$ is $1.2+\epsilon-w_-$. They reproduce the three matrices, and $w_+\ge w_-$. All high weights annul their respective coefficients of $F$. The sole low matrix has equal diagonal entries and off-diagonal entry $(w_+-w_-)/2$. Thus
$$
 \boxed{\inf J=(w_+-w_-)/2.}
$$
This gives $17/1245$ with exact readings and about $0.00448$ at $\epsilon=.04$. At $.06$ it vanishes and stays zero for larger budgets. Forbidding $x=0$ leaves the infimum unchanged. Below $.06$ move the plus atom at zero slightly upward and solve its three linear moment equations again. Strict positivity of its three weights persists. At $.06$ take a limit from smaller error budgets.

The [two-time test](#7-the-smallest-shared-pole-experiment) alone gives $1/75$ at the first time for exact data after dividing its result by the largest possible additional propagation factor, three. Adding the first matrix increases that lower bound to $17/1245$ while retaining the same critical operator error.

## 9. A joint signal with a sharp error threshold

The mixed element goes from negative to zero to positive. Its sign change by itself has no interpretation as a shared particle. Enforcing the physical spectral support at all three times gives an exact decision, with a nonzero margin for independent errors.

Take the [two-source moment model](#6-a-complete-two-source-criterion) with $R=3$. In fixed source units use
$$
 M_0=\begin{pmatrix}7&-2\\-2&7\end{pmatrix},\qquad
 M_1=3.1 I,\qquad
 M_2=\begin{pmatrix}3.81&1\\1&3.81\end{pmatrix}.
$$
The sum and difference channels $P_\pm$ have triples $(5,3.1,4.81)$ and $(9,3.1,2.81)$. The full block Hankel matrix has condition number below $6.75$. The second full constraint $3M_1-M_2$ has eigenvalues $4.49,6.49$. Thus this synthetic test is well inside the physical moment cone.

### What fails to decide it

1. **Every pair separately.** The first matrix dominates each later one. Either comparison alone admits only high-energy states as a possible explanation by interpolation on $0.01$ and $1$, using their squared factors when comparing the first and third times. For the last two matrices $A=M_1,B=M_2$ take low weight $W=.9I$ at $x=3$ and high weights
$$
 H_{.01}=\frac{A-B+2W}{.99},\qquad
 H_1=\frac{B-.01 A-2.99W}{.99}.
$$
These are weights at the second time. Divide by the positive node to transport back to the first time. The two high numerators have smallest eigenvalues $.09$ and $.088$ respectively. Even independent operator norm changes up to $.04$ in every matrix preserve these pairwise constructions.
2. **Every earlier squared-filter choice.** Through quadratic order the formal expression $4P_+\delta_1+8P_-\delta_{.5}+I\delta_{-.9}$ reproduces all three readings. Its last location is inadmissible. Nevertheless that term vanishes from the mixed elements and makes a nonnegative contribution to every squared diagonal polynomial, while the other two locations belong to the high interval. Thus all the [earlier quadratic bounds](#4-do-two-sources-reach-a-common-pole) pass at the central values.

### The joint decision

Use $F(x)=(x-x^2)P_++(96/121)(x-1/4)^2P_-$. Its high-interval values are positive semidefinite. Both low-interval diagonals are nonnegative since $x(x-1)/(x-1/4)^2$ increases up to $x=3$. In the absence of a shared low projection the moment pairing with $F$ must be nonnegative. It is
$$
 3.1-4.81+\frac{96}{121}\left(2.81-\frac{3.1}2+\frac9{16}\right)<-0.264 .
$$
Each matrix may vary in operator norm by $.04$. The result increases by at most $.04[2+(96/121)(5/4)^2]<.130$. Thus the whole three-reading box requires a shared low projection while every two-reading box admits separate low states.

### Exactly how much error removes the conclusion?

For a common absolute operator norm tolerance $e$ the exact first non-excluding value in the closed interval formulation is
$$
 e_* = \frac{\sqrt{7312903}-2639}{800}=0.08154746\ldots .
$$
For $0\le e\le e_*$ the sharp minimum of the total absolute low cross weight at the first time is
$$
 \frac{w_+-w_-}{2},\qquad
 w_+=\frac{1.71-2e}{6},\qquad
 w_-=\frac{15.68+18.01e}{65.21+16e}.
$$

For a proof replace the centre $1/4$ of the quadratic by $a=(6.49-4e)/(23.9+4e)$ and its coefficient by $6/(3-a)^2$. The [shared-weight dual](#8-the-smallest-shared-weight) costs 12 per unit of absolute low cross weight. The perturbations maximizing the moment pairing give the triples $(5,3.1+e,4.81-e)$ and $(9+e,3.1-e,2.81+e)$. Realize the first triple at $0,1,3$ with respective weights $2.47-5e/3,2.245+2e,w_+$. Realize the second at $a,3$ with weights $9+e-w_-,w_-$. The high weights annul their filter eigenvalues and the common low node attains the dual bound. The weights $w_+,w_-$ meet at the displayed value. For strict positivity of the transfer factor, move the plus atom at zero to a sufficiently small positive node and solve its three moment equations again. This preserves the infimum below $e_*$ and the limiting error margin.

The example was designed using the earlier filter family. It gives a limit of those tests on synthetic data. The [pion-bath example](#5-what-any-pair-of-times-misses) shows why the third time is also essential for an existing physical model.

## 10. Predicting a fourth reading

The [three measured matrices](#4-do-two-sources-reach-a-common-pole) in the shallow pion bath imply an interference signal at a fourth, unmeasured time. The sign of a future correlator does not follow from the abstract existence of a shared state. This prediction uses the size and phase of all three matrices, their error intervals and the independent energy floor. It requires no relation between the two source operators.

### Which reading to take

Use the same $L=48$, $u_0=224$, $h=32$, $A=0.24466164$ and fixed spin projection as in the three measurements. Keep the two calibrated source definitions, including the coefficient of $X$ in hopping units. At $j=4$ the two propagation intervals are $352,128$. Prepare $D-100X$ and $D+100X$ with the same overall normalization. Let $C_-,C_+$ denote their threshold-rescaled readings, including the partition factor as before. In the contrast
$$
 \mathcal A_4=\frac{C_- - C_+}{C_-+C_+}
$$
both common factors cancel. The coefficient 100 balances the sizes of the two operators on the earlier readings. Do not normalize the superpositions independently.

The bound fixed before evaluating the fourth reading was
$$
 \mathcal A_4>0.176 .
$$
This independent evaluation concerns the specified model Hamiltonian. A physical measurement would still require matching the operators to QCD.

### Why the first three times imply it

Write $A_0=Y_1$, $B=Y_2$, $C=Y_3$, $D_4=Y_4$. These are consecutive moments of the positive two-source measure after absorbing one factor of $x$ into it. By the [bath energy bound](#2-a-three-dimensional-pion-bath), $0\le x\le e^{32/16}<7.39=R$ including thermal transitions. For any column vectors $v,w,y,z$,
$$
\begin{aligned}
 v^*D_4v&\le Rv^*Cv-2\operatorname{Re}v^*(RB-C)y+y^*(RA_0-B)y,\\
 w^*D_4w&\ge 2\operatorname{Re}w^*Cz-z^*Bz .
\end{aligned}
$$
Integrate the positive squares with vectors $xv-y$ and $xw-z$ and respective multipliers $R-x$ and $x$. These inequalities require no matrix inversion at noisy input values.

Use $v=(1,100)^t$, $w=(1,-100)^t$, $y=(0.85,15)^t$ and $z=(1.20,-79)^t$. The last two are rounded solutions of the central linear equations $(RA_0-B)y=(RB-C)v$ and $Bz=Cw$. For each term use the one percent and winding errors in the [original table](#4-do-two-sources-reach-a-common-pole). With this conservative budget even the extra winding allowances are included for a prediction in the same finite box. The first right side is $0.770466$ with upward allowance below $0.342495$. The second is $1.647042$ with downward allowance below $0.055365$. Hence
$$
 C_+<1.1130,\qquad C_->1.5916,\qquad
 \mathcal A_4>0.176 .
$$
Equivalently the real mixed reading is below $-0.4786/400$ in this normalization. At the fourth time, measuring a contrast below $0.176$ by more than its total uncertainty would reject compatibility with this transfer law and the first three readings.

### Independent calculation

[Direct momentum propagation](fourth_time.py) applies the half-time exponential to each prepared vector, independently of the integer return-walk computation used to set the prediction. The [numerical output](fourth-report.txt) gives
$$
 C_-^{\rm vac}=1.67438788,\qquad C_+^{\rm vac}=0.56658928,
 \qquad \mathcal A_4^{\rm vac}=0.49433730 .
$$
The thermal addition to either channel is bounded by $4\times10^{-9}e^{-8}(1+100\sqrt{2+A^2})^2<2.81\times10^{-8}$ by the same initial occupation estimate as in the three-time calculation. The check is numerical and uses NumPy and SciPy. Run `OPENBLAS_NUM_THREADS=1 python3 -B fourth_time.py`. The bound on the contrast was derived before this calculation.

The sign agreement tests the source pair and spectral support jointly. A generic interaction with the same first three moments and energy floor must pass it too. The [detuning response](#11-the-energy-shift-and-the-current) instead tests the specific current and Hamiltonian structure.

## 11. The energy shift and the current

A shared spectral projection alone does not determine the matrix element of an arbitrary third operator. For the [pion bath](#2-a-three-dimensional-pion-bath) two independent measurements become possible because the detuning multiplies a specified projection and the proposed odd current has a specified action on scattering states.

### A response to an external perturbation

Let $D$ be the compact source and $X$ the [threshold-subtracted source](#4-do-two-sources-reach-a-common-pole). In the vacuum one-particle sector $X=H_A D$ and the breakup threshold stays fixed under a variation of $A$. Take an infinite-volume vacuum reading at $t>0$, rescaled by the threshold. In its positive matrix measure write
$$
 d=C_{DD}(t),\quad z=-\operatorname{Re} C_{DX}(t),\quad v=C_{XX}(t).
$$
A bound state at $-B$, $B>0$, contributes $(1,B,B^2)Z e^{tB}$ to $(d,z,v)$. The continuum contributes with signs $(+,-,+)$ because $H_A$ is nonnegative there. The rank-one mixing permits at most one negative level per spin. Thus for $z>0$,
$$
 \frac zd\le B\le\frac vz,\qquad
 \frac{z^2}{v}\exp(-tv/z)\le Z\le d\exp(-tz/d).
$$
Only a lower bound on $z$ and upper bounds on $d,v$ are required. The upper and lower bounds on $Z$ use the same source normalization. The binding interval is independent of its common gain.

For the deeper detuning use the $L=48$ central values of [the walk calculation](source-report.txt) at $t=96$, taking the midpoint of each enclosure. The shallow values appear in section 4. Use $t=96$, $L=48$, $u_0=224$, one percent simultaneous relative errors, and the [volume estimates](source-report.txt). The additional volume allowances for the deeper detuning on $DD,DX,XX$ are $0.0000552,0.00000473,0.000000324$. The [earlier table](#4-do-two-sources-reach-a-common-pole) gives the shallow allowances. Since the pure thermal matrices are positive, retaining their diagonal terms gives conservative upper bounds. Subtract another $10^{-8}$ in setting the lower limit on $z$ for the unknown sign of their mixed element. This covers the thermal bound even before the $e^{-6}$ suppression.

| $A$ | Lower $z$ | Upper $d$ | Upper $v$ | $B$ interval | $Z$ interval |
|---|---:|---:|---:|---|---|
| 0.23466164 | 0.01810796 | 1.900035 | 0.000192209 | [0.00953, 0.01062] | [0.615, 0.762] |
| 0.24466164 | 0.00223677 | 0.897514 | 0.000017501 | [0.00249, 0.00783] | [0.134, 0.707] |

The derivative of the physical energy with respect to the compact detuning is $Z$, since $\partial_A H_A=|D\rangle\langle D|$. This gives an independent finite-variation prediction. Lower the shallow detuning by $0.002$, keeping the bath and threshold fixed. The ground energy is concave as an infimum of affine functions. Its decrease must therefore exceed $0.002\times0.134=0.000268$ in hopping units. Measuring the level again tests this prediction without taking a numerical derivative. A different perturbation acting on the bath requires its own matching.

### An odd transition with a protected measurement gap

For the proposed insertion that maps the two compact directions **and** the scattering continua isometrically, keep the same form factor and dispersion on both sides. The [wavefunction comparison](#3-a-consequence-for-the-odd-transition) gives
$$
 |M|^2\ge\frac{4\lambda}{(1+\lambda)^2},\qquad
 \lambda=B_{\rm shallow}/B_{\rm deep}\ge0.00249/0.01062.
$$
Hence $|M|^2>0.6154$. For an insertion that maps the compact directions alone, with the same unit coefficient, $|M|^2=Z_{\rm shallow}Z_{\rm deep}<0.5388$. These bands remain disjoint with absolute measurement error $0.038$ in the squared amplitude. All source and current matching factors have to be fixed before that comparison.

This uses the mixed source relation and no detailed integration over the bath density of states after the correlator and volume budgets are established. Using the cubic dispersion too, section 3 sharpens the first bound to $0.6655$. The mixed source still supplies the smaller compact bound $0.5388$, so an absolute error of $0.063$ suffices under the combined assumptions.

## 12. A neutral hyperon protocol

[Measure both propagation intervals](#1-a-positive-transfer-measurement) in isospin-symmetric QCD with electromagnetism and weak interactions absent. Take the rest-frame, positive-parity, spin-$1/2$ projection of the colour-singlet isovector source
$$
 O_\Sigma=\epsilon_{abc}\big[(u_a^T C\gamma_5s_b)d_c+(d_a^T C\gamma_5s_b)u_c\big]/\sqrt2.
$$
This is the $I=1$ projection of the [neutral hyperon problem](https://github.com/arivero/physres2/issues/14). An observed pole here would test the spinor channel. The ordinary flavour-singlet supercurrent in an isospin-invariant vacuum cannot reach it. A common supercurrent pole requires a different symmetry assignment and an independent current measurement.

### Threshold and independent controls

Use the lightest allowed multiparticle threshold in **the same strong theory**. The first channel to check is $\Lambda\pi$ in a relative odd wave. The infinite-volume onset is the sum of the masses even though the relative zero mode cannot contribute. Include $N\bar K$, other strange baryons with pions, and any lower allowed channel. Isospin excludes $\Lambda$ alone. The bound assumes all non-pole support starts above the quoted cut. A finite list of two-body trial sources by itself gives no such lower bound.

For an estimate of scale only, the [archived spectroscopy table](https://github.com/arivero/dualsm/blob/c5b41cb662d0508cd54318d4ea7b41af922affe5/sources/313-mev/spectroscopy.tsv) gives $1115.683+138.039=1253.722$ MeV from $\Lambda$ and the charge-average pion. The charge-average $\Sigma$ is $1193.154$ MeV. Their difference of about $61$ MeV is a retrospective benchmark. The spectrum with real photons includes radiative decay. These numbers do not certify a threshold in a chosen pure-QCD ensemble.

Assume as prospective cuts $T=1.240$ GeV, initial excited-state floor $\Delta_A=0.230$ GeV and target-sector floor $m_B=0.800$ GeV. Require the initial trace projected onto vacuum quantum numbers including $I=0$, zero momentum and positive parity, which removes a single pion. Project the propagating leg onto the indicated hyperon sector. With $\theta=2$, every excited initial state then gives $2E_a+E_b\ge1.260$ GeV. If the target floor cannot be certified, $\theta=6$ works with $m_B=0$. Each floor needs its own independent bound. Ground-state effective masses alone furnish upper bounds and cannot supply them.

### Precision target

Take $h=2.5$ GeV$^{-1}$, about $0.493$ fm, and $v_j=jh$, $u_j=u_0+2jh$. For $h=8$ lattice steps, $u_0=96$ steps, the three temporal circumferences are 120, 144 and 168 steps at the same couplings and spatial size. Restore the partition ratio between circumferences. A bound on the vacuum-subtracted energy of the projected ensemble below $0.13$ MeV at the shortest circumference would alone limit the logarithm of each partition correction to $7.5\times0.00013<0.001$. Otherwise directly bracket the integral of the thermal energy. Track finite-volume and cutoff effects on the vacuum correlator with the same operator.

At 1% simultaneous relative errors **including** matching and extrapolation, a central ratio $Y_3/Y_2>1.07251$ would imply an energy more than $20$ MeV below the cut. For a pure pole at the retrospective mass this ratio would be about 1.124. Strong excited-state overlap can reduce the measured ratio.

For illustration take $Y_1,Y_2,Y_3=(1,1.10,1.22)$ in fixed source units. These moments are compatible with positive transfer. At the first time, fractions $25/26$ and $1/26$ on $x=1.12$ and $0.60$ reproduce the other two. With 1% errors, $E_{\min}<1.207$ GeV and the summed squared source residue below the cut exceeds $0.0536$ in these units. Neither the readings nor the independent floors have been measured here.

The first useful decision is whether the projected traces, their normalization ratios and the independent threshold bounds meet this precision. If so, label a stable particle only after transferring the known vacuum contributions to infinite volume and controlling any continuous spectral weight below the proposed onset.

All numerical implications use the source normalizations specified in each section. Unreviewed by people.
