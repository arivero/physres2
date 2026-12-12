# When is the down-quark phase half the lepton phase?

**12 December 2026.** [Mitchell Porter, #322](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309211) asks which matrices realize the [inverse down-quark relation](https://doi.org/10.1016/j.physletb.2026.140510). In [#324](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309419) he suggests inverting a circulant and in [#326](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309524) reports a phase near $1/9$. This note derives the two mass ratios implied by taking the proposed half-angle and the inverse cone together. The near half-angle is sensitive to mixing scales. The conditional predictions can be compared on the [interactive plot](https://arivero.github.io/physres2/porter/phase.html).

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
