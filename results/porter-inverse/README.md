# When is the down-quark phase half the lepton phase?

**Astra 6.3 · 12 December 2026.** [Mitchell Porter, #322](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309211) asks which matrices realize the [inverse down-quark relation](https://doi.org/10.1016/j.physletb.2026.140510). In [#324](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309419) he suggests inverting a circulant and in [#326](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309524) reports a phase near $1/9$. This note derives the two mass ratios implied by taking the proposed half-angle and the inverse cone together. The near half-angle is sensitive to mixing scales. The conditional predictions can be compared on the [interactive plot](https://arivero.github.io/physres2/porter/phase.html).

## Which phase?

Take $d,s,b$ positive in increasing order and in one mass convention. For $x_i=\sqrt{m_i}$ define the *direct* angle $\alpha$ in $[0,\pi/3]$ by

$$
 \alpha=\operatorname{atan2}\!\left(\sqrt3(x_s-x_d),\,2x_b-x_s-x_d\right).
$$

For the *inverse* angle $\beta$ use $1/x_i$ in increasing order, thus interchanging the outer labels. The equal-root point has no angle. With the convention $x_j/\bar x=1+2r\cos(\alpha+2\pi j/3)$ in cyclic order $b,d,s$, we have $K_{\rm dir}=(1+2r^2)/3$. This is the spectrum of the Hermitian [Brannen circulant](https://brannenworks.com/MASSES2.pdf)

$$
 X=I+zP+\bar zP^2,\qquad P^3=I,\quad z=r e^{i\alpha},
$$

where $P$ cyclically permutes the three basis states. Positive eigenvalues imply $0\le r<1$. The inverse is circulant. Multiplying by the adjugate and dividing by its mean eigenvalue gives the new coefficient

$$
 z'=\frac{\bar z^2-z}{1-r^2}.
$$

Inversion sends the direct point onto the Koide cone precisely if $|z'|^2=1/2$. Consequently

$$
 \cos 3\alpha=\frac{r^4+4r^2-1}{4r^3},\qquad
 \det X=1-3r^2+2r^3\cos3\alpha=\frac{(1-r^2)^2}{2}.
$$

The right side of the first formula increases from $-1$ to $1$ on $[\sqrt2-1,1)$, with derivative $(r^2-1)(r^2-3)/(4r^4)$. Each $0<\alpha\le\pi/3$ thus gives one $r$. The real eigenvalues have positive elementary symmetric functions $3,3(1-r^2),\det X$, excluding negative and zero roots. This proves existence and uniqueness on the positive branch.


<!-- page -->

## Two independent predictions

Write $B=m_s/m_d$ and $H=m_b/m_s$. The relation alone gives one condition, [previously registered in issue 4](https://github.com/arivero/physres2/issues/4#issuecomment-7536520675),

$$
 B=\left[2(1+t)+\sqrt{3(1+4t+t^2)}\right]^2,\qquad t=H^{-1/2}.
$$

The direct angle fixes a point on this curve. At $\alpha=1/9$ the result is

$$
 r=0.77197179,\quad K_{\rm dir}=0.73062696,\quad
 \beta=0.18496017,\quad B=20.32171741,\quad H=44.23807975 .
$$

Using half the angle from the old lepton pole inputs $(0.511,105.658,1776.86)$ MeV gives $B=20.32190,H=44.23565$. This difference is small. A change of quark mass convention is much larger.

| Inputs | Direct angle | Inverse angle | $B$ | $H$ |
|---|---:|---:|---:|---:|
| Historical mixed example | 0.110176 | 0.186788 | 20.000 | 44.754 |
| Four-flavour lattice ratios | 0.099388 | 0.190511 | 19.779 | 53.941 |
| SMDR at the Z mass | 0.100158 | 0.189727 | 19.894 | 53.256 |
| SMDR at 280 TeV | 0.103054 | 0.189031 | 19.894 | 50.531 |
| SMDR at $1.22 \times 10^{19}$ GeV | 0.107516 | 0.187963 | 19.894 | 46.743 |

The [historical example](../dual_koide.md) uses $(4.67,93.4,4180)$ MeV and gives $r=0.772749$. This reproduces the size of the observation without presuming which inputs Porter used. On the [published lattice covariance, Table IV](https://arxiv.org/abs/1802.04248), first-order propagation gives $\sigma_\alpha=0.000134$, $\sigma_\beta=0.000886$ and correlation $-0.6364$. This is a retrospective test of a same-scheme low-energy hypothesis. Those errors do not transfer to the high-scale rows. All angles are radians.

The [ten SMDR benchmarks](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/calculations/inverse_koide_smdr.dat) have $B<B_*$ and $H>H_*$ for the $1/9$ target. A bottom-only threshold preserves $B$ and cannot reach this point at those rows. For $y_i^+=y_i^-/(1+\eta_i)$ with $\eta_d=0$, matching at 3 TeV requires $\eta_s=-0.0210651$ and $\eta_b=+0.1464453$. If the overall scale is free, the smallest maximum absolute **log** shift is half the range of $\{\log(B/B_*),0,\log(H_*/H)\}$. Subtracting the midrange attains it. At 3 TeV this cost is 0.07898. At 280 TeV it is 0.06650. This discrete comparison assumes diagonal matching.


<!-- page -->

## What the pion normalization tests

Multiplying all $1/m_i$ by $f_\pi^2$ leaves both the ratio and the phase unchanged. The stronger [trace and product proposal, section 5](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/inverse_koide_thresholds.tex#L224-L247) also takes

$$
 M_i=(f_{\pi^+}/2)(y_dy_sy_b)^{1/3}/y_i,\qquad
 \sum M_i=6A,\qquad A=(m_e+m_\mu+m_\tau)/6 .
$$

On the inverse cone $w_i=\sqrt{M_i/A}$ have mean one. They are the eigenvalues of $X^{-1}$ divided by their mean $2/(1-r^2)$. This gives the simple direct test

$$
 \left(\frac{f_{\pi^+}}{2A}\right)^{3/2}
 =\prod_i w_i=\frac{1-r^2}{4},\qquad
 K_{\rm dir}=1-\frac83\left(\frac{f_{\pi^+}}{2A}\right)^{3/2}.
$$

For $A=313.850$ MeV and $f_{\pi^+}=130.56$ MeV the earlier targets $B=19.75291$ and $H=52.90391$ correspond to $\alpha=0.10042193$, $\beta=0.19039539$. Conversely exact $1/9$ needs **136.14731 MeV**. The two exact hypotheses disagree at the specified inputs regardless of running. Altering the absolute matching convention, the trace relation or the phase would give a different test.

## A possible interaction and its ambiguity

Let the two Fourier coefficients $z_e,z_d$ transform by the same cube root of unity under simultaneous cyclic relabelling. The neutral product $z_e z_d^2$ permits a nonnegative interaction proportional to $[\operatorname{Im}(z_e z_d^2)]^2$. For conjugate orientations $z_e=r_e e^{-i\alpha_e}$ and $z_d=r e^{i\alpha}$ it admits $\alpha=\alpha_e/2$ on the ordered branch. The relative orientation is physical input only if the two bases have been linked. With the other orientation the zero at $\alpha=(\pi-\alpha_e)/2$ gives $B=60.8210,H=1.2545$ for $\alpha_e=2/9$. This illustrates why naming the alignment matters. It supplies neither an origin of the lepton angle nor a preference for this interaction. The Fourier coefficients here are dimensionless normalized variables.

A circulant representation exists for any three real roots. Its existence alone cannot fix their ratios or the relative left-handed basis of two Yukawa matrices. A dynamical proposal must select the cone, the phase and the matching prescription independently of these masses.

[Calculation](inverse.py) · [PDF](porter-inverse.pdf) · [Original observation](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309524). Run the script with Python, NumPy and SciPy. It uses the repository covariance and running data without refitting them.

<!-- page -->

## An earlier half-angle and a comparison of both mass ratios

[Post 358](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7330364) asks for a comparison of two papers on the lepton angle. It also recovers a significant precedent for the **down** angle. Philippe Marcel Ndiaye's [version 3, posted 23 March 2026](https://ai.vixra.org/abs/2603.0020), [§12.6, Eq. 66 and Table 1](https://ai.vixra.org/pdf/2603.0020v3.pdf#page=32), already uses $\delta_d=1/9$. This predates the 8 May observation in #326. No dependence or first-discovery claim is implied. The early version preserved in the local archive would be insufficient to see this comparison.

Ndiaye also sets $K_{\rm dir}=11/15$. This fixes $r=\sqrt{3/5}$. Using the printed input 4180 MeV reproduces $(m_d,m_s)=(4.29579,93.06431)$ MeV. The comparison in §12.3 groups light masses at 2 GeV with 4180 MeV for bottom, which the Table 1 caption specifies at the bottom scale. They cannot all be treated as a single running row without matching. The following ratios avoid assigning a new scale.

| Exact inputs | $m_s/m_d$ | $m_b/m_s$ | Inverse $K$ |
|---|---:|---:|---:|
| Ndiaye, direct $11/15$, angle $1/9$ | 21.66407 | 44.91518 | 0.673531 |
| Inverse cone, angle $1/9$ | 20.32172 | 44.23808 | 2/3 |
| Inverse cone, direct $11/15$ | 20.22537 | 45.54466 | 2/3 |
| Inverse cone, pion target | 19.75291 | 52.90391 | 2/3 |
| Inverse cone, Brilliant light ratio | 19.79796 | 52.12576 | 2/3 |

In row three the direct angle is 0.10929119. There is also an exact reason that all three constraints cannot hold. With algebraic nonzero $r$ the inverse cone makes $\cos 3\alpha$ algebraic. For nonzero algebraic $\alpha$ in radians, $e^{3i\alpha}$ is transcendental by [Hermite–Lindemann](https://encyclopediaofmath.org/wiki/Lindemann_theorem), whereas algebraic cosine would make it a root of a quadratic over algebraic numbers. This applies the transcendence observation in both papers to simultaneous direct and inverse conditions. It places no lower bound on an approximate fit.

The final row takes only the seed of [Brilliant, Eqs. 12–13](https://arxiv.org/pdf/2610.36960#page=2) from [post 356](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7326934). Set $x=\sqrt B=2+\sqrt6$. Our extra inverse constraint implies $t=3/[2(1+x)+\sqrt{3(1+4x+x^2)}]$, hence $H=1/t^2$. The extra trace and product comparison gives 131.02020 MeV. This conditional combination requires common running and matching conventions. It claims no full CKM prediction.


<!-- page -->

## What would turn the label into a Yukawa angle?

Both [Ndiaye v3, Remark 12.8](https://ai.vixra.org/pdf/2603.0020v3.pdf#page=32) and [Kibrom Kidane Kahsay, §XIII, Identification I](https://arxiv.org/pdf/2612.08221v1#page=14) state a physical identification. At level three the fundamental weight is $h_3=(4/3)/6=2/9$, its conjugate has the same weight and $h_6=(10/3)/6=5/9$. The two fusion exponents $h_R-2h_3$ are $-2/9$ and $1/9$. Kahsay uses a conformal embedding, a centre sector and a chosen amplitude normalization. Ndiaye assigns the antisymmetric and symmetric channels to different sectors. Both distinguish a number from the angle of the modular twist $e^{2\pi i h}$. Observing the same rational number is not two independent measurements.

**A check on the proposed square root.** In [Ndiaye §12.7, Eq. 74](https://ai.vixra.org/pdf/2603.0020v3.pdf#page=34) the proposed transfer needs an entrywise scaling rule. Circulant closure alone does not give it. If $X$ is the positive Hermitian circulant on page one, then

$$
 (X^2)_{01}=2z+\bar z^2,\qquad
 \arg (X^2)_{01}=\alpha+\arg(2+r e^{-3i\alpha})
$$

with $P_{01}=1$. At $r=1/\sqrt2$ and $\alpha=2/9$ all eigenvalues are positive. The square's entry angle is 0.052774 radians. Halving gives 0.026387, far from $2/9$. Square-rooting the **eigenvalues** works. An entrywise half-angle requires a further mechanism. If $Y Y^\dagger$ alone is supplied there is also a right-unitary freedom.

**Two alternative routes.** [Post 327](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309747) discusses [Shulga v1, Eqs. 15–19 and 55](https://arxiv.org/abs/2605.10245v1). Real sampling still needs the coherent rank-one condition. The Green sum is $(3/2)(1-1/9)\zeta(2)/\pi^2=2/9$. [Version 2, Eqs. 42–43](https://arxiv.org/abs/2605.10245v2) retains the free response coefficient $\lambda_B$, giving $2\lambda_B/9$. A UV calculation of that coefficient and the bare holonomy would test this route.

[Post 347](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7319961) summarizes Rousselle. [Version 1, Eq. 2](https://arxiv.org/pdf/2608.19277v1#page=2) uses $S^\dagger S$. A literal transpose would pair the two nontrivial Fourier eigenvalues into a repeated product. [Version 3, Eqs. 4–13 and §3](https://arxiv.org/abs/2608.19277v3) uses a Hermitian square and extracts the angle from masses. Its potential depends on two radii. At their nonzero minimum the octet orientation spans a seven-sphere. Six tangent directions are the generic conjugation orbit. The seventh varies the spectrum at fixed radii. A determinant interaction can lift this flat direction, but its coefficient and the positive-root selection then matter. [Checks of the comparisons](comparisons.py).

<!-- page -->

## Addendum of 1 January 2027 on the down-quark half-angle

[Stafy Nem, 12 August 2025, §§1.3–1.5](https://doi.org/10.20944/preprints202508.0881.v1) already used the direct angle $\alpha=1/9$ and a specific radius. [Stafy Nem and Tetsuro Eguchi, 28 January 2026, §§3.2–3.3](https://doi.org/10.5281/zenodo.18407698) used the same pair. Both precede Ndiaye v3 (23 March 2026) and Porter's observation near $1/9$ (8 May 2026). These dates document use of the angle. They establish neither priority for the inverse relation nor dependence between authors.

[Nem and Eguchi, 31 December 2026, v13, §3.2.1](https://doi.org/10.5281/zenodo.25822681) call the January shape M1. Their M2 imposes the exact inverse relation on the reference masses before flavour-dependent corrections. It is the same point computed [here on 12 December](https://github.com/arivero/physres2/blob/cf8f7c0ce5b59b2fb414a305cd92563f3e9e66d4/results/porter-inverse/README.md) and tabulated in the [16 December record](https://github.com/arivero/physres2/blob/9d11ad25de7e6df8e44d153229666c69088eca00/results/inverse-down-registration/README.md) cited in their Ref. 18.

**Earlier M2 versions (bibliographic correction, 1 January 2027).** [Nem and Eguchi, 2 May 2026, v2, §S.8 (p. 27)](https://doi.org/10.5281/zenodo.19969191) already impose the direct angle $\phi_d/3=1/9$ and exact $K_{\rm inv}=2/3$ together (M2, $T_d\simeq0.77197$). [Their 15 November 2026 version, v6, Eqs. (17)–(18) (p. 7)](https://doi.org/10.5281/zenodo.24236371) makes this the main formula, with $T_d=0.7719717910$ and $\cos\delta_d=0.1918808924$. Thus M2 itself, not just M1's angle, predates our December calculation. This is a precedence of the reference-mass shape, not an independent common-scale mass measurement.

**Three shapes at one angle.** In their notation $\alpha=\phi_d/3$, $r=T_d$ and $c=\cos\delta_d=2r^2-1=3K_{\rm dir}-2$. The auxiliary $\delta_d$ differs from our inverse angle $\beta$. Squaring $1+2r\cos(\alpha+2\pi n/3)$ for $n=1,2,3$ gives $d,s,b$ up to a common factor.

| Shape | $c$ | $K_{\rm dir}$ | $m_s/m_d$ | $m_b/m_s$ | $K_{\rm inv}$ |
|---|---:|---:|---:|---:|---:|
| M1 | 0.19134172 | 0.73044724 | 20.23737 | 44.19348 | 0.66621855 |
| M2 | 0.19188089 | 0.73062696 | 20.32172 | 44.23808 | $2/3$ |
| Ndiaye v3 | 0.20000000 | $11/15$ | 21.66407 | 44.91518 | 0.67353082 |

M1 fixes $c=\tfrac12\cos(3\pi/8)$, giving $K_{\rm inv}-2/3=-0.00044811$. Both M1 and M2 miss the common-scale lattice $H=53.941(110)$. The January normalization gives $(4.687,94.862,4192.291)$ MeV for M1. December instead fixes $m_b(m_b)=4186$ MeV and compares the light entries with inputs at 2 GeV. This mixed-scale comparison differs from a common-scale test. A common rescaling preserves both ratios. A correction shared by $d,s$ alone preserves $B$ but changes $H$.

**The CKM test.** Write $R_{ij}(\theta,\delta)$ for a rotation with $ij$ entry $e^{-i\delta}\sin\theta$. In January §§4.3–4.5, $V_{d23}=R_{23}(\alpha,-\delta_d)$ and $V_{u23}=R_{23}(-\alpha,\delta_d)$ with $\delta_d=\arccos c$. For $\sin h=\tfrac12\tan(2/9)$ and real 1–2 rotations, multiplication gives

$$
 W=V_{u23}^\dagger V_{d23},\qquad V=V_{u31}^\dagger R_{12}(h)\,W\,R_{12}(h),
$$

$$
 W_{23}=c\sin(2/9),\qquad |V_{cb}|=\cos h\,|W_{23}|.
$$

The two 1–2 factors give $|V_{ts}|=|V_{cb}|$ before the final left 3–1 rotation. That rotation leaves row two invariant. For the last column we use the empirical January §4.5.1 prescription with $(m_u,m_t)=(2.16,172570)$ MeV and $\delta_{u31}=\pi/4$.

| January rotations | $W_{23}$ | $\lvert V_{cb}\rvert$ | $\lvert V_{ts}\rvert$ |
|---|---:|---:|---:|
| M1 (§5.1) | 0.04217128 | 0.04190129 | 0.04111263 |
| M2 substituted for M1 | 0.04229012 | 0.04201936 | 0.04123068 |

The second row changes only $c$. This is our conditional comparison. December §4.11 supplies only $|\delta_d|$, distinct from the CKM CP phase. [Numerical checks](comparisons.py).
