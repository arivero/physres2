# Bloom Dynamics: Instanton Landscape and Phase Selection

## Setup

The Koide parametrization writes the signed square roots as:

    z_k(delta) = 1 + sqrt(2) cos(delta + 2 pi k / 3),    k = 0, 1, 2

with masses m_k = M_0 z_k^2. The Koide ratio Q = sum(m) / (sum sqrt(m))^2 = 2/3
is an algebraic identity of this parametrization (for all delta where every z_k > 0).

The seed delta_0 = 3 pi/4 sits on the boundary z_0 = 0. The physical lepton value
is delta ~ 132.73 deg, displaced 2.27 deg from the seed.

The "bloom problem": what potential V(delta) selects the physical phase while
keeping the system on the Koide manifold?


## 1. The cos(9 delta) Landscape

First test the trial potential $-B\cos(9\delta)$ with $B>0$.
For the mass-root angle, the [determinant expansion](cos9delta_derivation.md)
contains lower harmonics too.

This potential has 9 equally spaced minima at delta_n = 2 pi n / 9 (n = 0,...,8),
or equivalently 3 distinct minima within each Koide period [0, 2pi/3):

    delta = 0 deg,  40 deg,  80 deg

The physical lepton delta is at 132.73 deg. The nearest cos(9 delta) minimum
is at n=3, i.e., delta = 120 deg, at a distance of 12.73 deg.

The cos(9 delta) value at the physical point: cos(9 * 132.73 deg) = -0.416.
This is neither a minimum (+1) nor a maximum (-1) -- the physical value does NOT
sit at a cos(9 delta) extremum. The instanton potential alone does not select
the physical delta.


## 2. The Bion Contribution

The bion sum S_bloom(delta) = sum_k omega^k z_k, with omega = exp(2pi i/3), simplifies
analytically using the orthogonality of cube roots of unity:

    sum_k omega^k = 0   (the constant "1" in z_k drops out)

    S_bloom(delta) = sqrt(2) sum_k omega^k cos(delta + 2pi k/3)

Using cos theta = (e^{i theta} + e^{-i theta})/2:

    omega^k e^{i 2pi k/3} = e^{i 4pi k/3},    sum_k = 0
    omega^k e^{-i 2pi k/3} = 1,                sum_k = 3

Therefore:

    S_bloom(delta) = (3 sqrt(2)/2) e^{-i delta}

This is an exact result. The modulus |S_bloom|^2 = 9/2 = 4.5 for ALL delta.

The naive Kahler correction |S_bloom|^2 is a constant and generates no potential
for delta. The bion contribution is trivial for signed square roots.

When z_k is replaced by |z_k| (relevant when some z_k < 0, i.e., near or beyond
the seed), the modulus develops nontrivial delta-dependence with minima near 60 deg
where |S|^2 drops to 1.67. However, the physical leptons sit entirely in the z_k > 0
regime, so this absolute-value structure is irrelevant for the bloom.


## 3. The Combined Potential

As a separate model, impose a difference term by hand. Its centre and relative phase require independent input.

    V_bion = A * |S_bloom(delta) - 2 S_bloom(delta_0)|^2
           = A * (9/2) * [5 - 4 cos(delta_0 - delta)]

This is a cosine potential centered at the seed, minimized at delta = delta_0 = 135 deg.

Combined with the instanton term:

    V(delta) = A * (9/2) [5 - 4 cos(delta_0 - delta)] + B cos(9 delta + phi)

For $A>0$, $B<0$ and zero phase the seed term favours $135^\circ$
and the nearest harmonic minimum is $120^\circ$. One can fit the
lepton angle by varying the ratio.

For the stationarity condition dV/ddelta = 0 at the physical delta, the ratio
B/A depends on the phase phi:

| phi (deg) | B/A     | d^2V/ddelta^2 |
|----------:|--------:|--------------:|
|         0 | -0.087  |          15.1 |
|        30 | -0.137  |           9.0 |
|        90 |  0.190  |          32.0 |
|       250 | -0.988  |          97.7 |
|       270 | -0.190  |          32.0 |

This is a continuous family of fits. The curvature near 250 degrees
is the largest in the displayed sample. Choosing the phase after seeing
the lepton masses spends the angular prediction.

## 4. Precision Delta Measurement

Using PDG masses: m_e = 0.51099895 MeV, m_mu = 105.6583755 MeV, m_tau = 1776.86 MeV.

Extraction:
- sqrt(M_0) = (sqrt(m_e) + sqrt(m_mu) + sqrt(m_tau)) / 3 = 17.7156 MeV^{1/2}
- M_0 = 313.841 MeV
- delta = 2.316625 rad = 132.7328 deg

Precision comparison:
- delta mod (2pi/3) = 0.222230 rad
- 2/9              = 0.222222 rad
- Residual = 7.41 x 10^{-6} rad

| Quantity | Value |
|---------:|------:|
| delta mod (2pi/3) | 0.2222296315 rad |
| 2/9 | 0.2222222222 rad |
| Residual | 7.41 x 10^{-6} rad |
| Residual / (2/9) | 33.3 ppm |
| Residual / (2pi/3) | 3.5 ppm |
| sigma(delta) from m_tau | 8.35 x 10^{-6} rad |
| Significance | 0.89 sigma |

The physical delta agrees with the rational value 2/9 to 33 ppm (relative to 2/9)
or 3.5 ppm (relative to the period 2pi/3). The deviation is 0.89 sigma given
the m_tau uncertainty of 0.12 MeV.

Note: the Koide Q for the physical lepton masses deviates from 2/3 by -9.2 ppm,
so the masses do not lie exactly on the parametrization manifold. The small
reconstruction errors (10^{-4} in sqrt(m)) reflect this.


## 5. Q = 2/3 Identically on the Koide Manifold

Algebraic proof:

    sum z_k = 3 + sqrt(2) * 0 = 3     (sum of equispaced cosines vanishes)
    sum z_k^2 = 3 + 0 + 2 * 3/2 = 6   (using sum cos^2 = 3/2)

    Q = sum(m) / (sum sqrt(m))^2 = M_0 * 6 / (sqrt(M_0) * 3)^2 = 6/9 = 2/3

This holds for all delta where every z_k > 0. At the boundary (z_k = 0, the seed),
Q is still 2/3. Therefore:

    dQ/ddelta = 0       (identically)
    d^2Q/ddelta^2 = 0   (identically)

A rotation of delta is automatically Q-preserving. The bloom problem is not about
protecting Q -- it is about what dynamics selects the VALUE of delta.

Numerical verification: max |Q - 2/3| = 7.8 x 10^{-16} over the z_k > 0 regime
(machine epsilon).

When some z_k < 0 (beyond the seed), the standard Koide identity breaks because
sqrt(m_k) = |z_k| is no longer equal to z_k. In that regime Q drops below 2/3.


## 6. Implications

The bloom problem decomposes into two distinct questions:

(a) **What holds the system on the Koide manifold?** Since Q = 2/3 is an exact
identity of the parametrization, any dynamics that keeps the system parametrized
by (M_0, delta) automatically preserves Q. The Koide condition is NOT a tuning
condition on the potential -- it is a geometric property of the mass manifold.

(b) **What selects the phase?** The anchored term varies even though
the modulus of the unanchored weighted sum is constant. The anchoring
and the competing harmonic are assumptions. The observed displacement
can be fitted but its size remains unexplained.

The bloom rotation (seed to physical) is exactly:

    delta_seed mod (2pi/3) - delta_phys mod (2pi/3)
        = pi/12 - 2/9  (if 2/9 is exact)
        = 0.03958 rad = 2.268 deg

The seed phase
pi/12 is exact (from 3pi/4 mod 2pi/3); the physical phase 2/9 is empirical.

Whether the closeness of delta mod (2pi/3) to 2/9 (33 ppm, 0.89 sigma) is
accidental or has a deeper origin remains an open question.

## Cartan angle, seeds and sign choices

The [Yukawa comparison](yukawa_koide.py) uses $y_k=2m_k/v$,
$v=246.22$ GeV and $\tan\beta=1$. A common rescaling leaves the
angle unchanged. For signed roots on the cone, expand their diagonal
matrix on $I,\lambda_3=\mathrm{diag}(1,-1,0)$ and
$\lambda_8=\mathrm{diag}(1,1,-2)/\sqrt3$. Relative to the identity
coefficient $\sqrt{y_0}$ the other two coefficients are
$\sqrt6(\cos\theta,\sin\theta)/2$. The cosine difference is
$\sqrt3\sin(\pi/3+\delta)$ and the sum of the first two cosines minus
twice the third is $3\cos(\pi/3+\delta)$. Hence $\theta=\pi/6-\delta$.
The angle formula persists off the cone but the radius changes.

The [March fits](bloom_delta.py) measure the rotation from $135^\circ$.
Here $y_0=2M_0/v$. None of these three angles or the seed angle
$-105^\circ$ is an exact multiple of $30^\circ$ at these inputs.

| Triple | M0 (MeV) | y0 | delta (deg) | Delta_delta (deg) | theta (deg) |
|--------|----------|-----|-------------|-------------------|-------------|
| (e, mu, tau) | 313.8409 | 2.5493e-03 | 132.7328 | -2.2672 | -102.7328 |
| (-s, c, b) | 912.5557 | 7.4125e-03 | 157.2106 | 22.2106 | -127.2106 |
| (c, b, t) | 29576.4391 | 2.4024e-01 | 123.9330 | -11.0670 | -93.9330 |

The ratio of the two quark rotations is $-2.0069$. Their combination
$\Delta_{scb}+2\Delta_{cbt}=0.001336$ radians changes by about 0.001
under a 4% shift of $m_s$. For the preceding pair $(s,c,0)$ the
reference angle instead is $255^\circ$, giving $-97.789^\circ$.
The charges $15.100476$ and $30.208537$ have ratio 2.000502 and
squared ratio 4.002010. See [the seed comparison](v0_doubling.md).

For the [unweighted sum](bloom_bion_potential.py), put $v_0=1$ and
$z_k=1+\sqrt2\cos(\delta+2\pi k/3)$. Adiabatic signs give
$\sum s_k|z_k|=\sum z_k=3$ exactly. Frozen positive signs instead give
$(\sum|z_k|)^2=9$ throughout $[-15,15]$, $[105,135]$ and $[225,255]$
in degrees modulo 360. The zeros are at $(135,225)$ for $k=0$,
$(15,105)$ for $k=1$ and $(255,345)$ for $k=2$. In each remaining
interval precisely one $z_j$ is negative. The square is then
$(3-2z_j)^2$, with maximum $(1+2\sqrt2)^2\simeq14.657$ at
$60,180,300$ degrees. The corner at $135^\circ$ has values 9 and
9.1198 at offsets of $-0.01$ and $+0.01$ radians. The value 13.015
at $157.21^\circ$ gives a restoring force towards the seed.
Flipping just the first sign gives
$(-|z_0|+|z_1|+|z_2|)^2$, which equals $(3-2z_0)^2$ when all roots
are positive and 9 when only $z_0$ is negative.

## Angular stability with all determinant harmonics

**1 January 2027 · [Issue 30](https://github.com/arivero/physres2/issues/30).**
Use the direction of the traceless projection of the signed roots,
even when the data lie slightly off the cone. For
$(x_0,x_1,x_2)=(-\sqrt{93.4},\sqrt{1270},\sqrt{4180})$ set
$$
 \delta_*=\operatorname{atan2}\!\left(\sqrt3(x_2-x_1),2x_0-x_1-x_2\right)
          =157.2106386^\circ .
$$
The older angle near 159 degrees inverted only the first entry while
fixing the ideal radius. The following trial operates at fixed unit
mean and ideal radius $\sqrt2$, using only the fitted angle.

**Choice of potential.** At zero baryons the actual SQCD determinant
is fixed. For an independent order parameter on a real slice take
$\Sigma/M=\operatorname{diag}(z_0^2,z_1^2,z_2^2)$ with
$z_k=1+\sqrt2\cos(\delta+2\pi k/3)$. A singlet field $P$ with
$W_{\rm aux}=P\sqrt{V_0}[u-(\det\Sigma/M^3)^3]$ gives a positive
square at $P=0$ in a canonical metric. Add a separate, phenomenological
penalty for changing the sum of magnitudes at fixed signs. With $V_0>0$,

$$
 f=-1/2+\cos(3\delta)/\sqrt2,\quad G=f^6,\quad
 S=\sum_k|z_k|,\quad W=(S-3)^2,\quad V/V_0=rW+(u-G)^2 .
$$

Here $u$ is real and $r\ge0$. This ansatz needs both the independent
field and the sign prescription. It includes the interference and
absolute square. In $G$ and $G^2$ the [ninth-to-third coefficient
ratios](cos9delta_derivation.md) are $35/102$ and $17831/30771$.
There is no selection rule here for dropping the lower harmonics.

**Local test.** Near $\delta_*$ only the first root is negative, so
$S=1-2\sqrt2\cos\delta$. With primes in radians and $G'\ne0$ the
stationary family and its curvature are
$$
 u=G+\frac{rW'}{2G'}=0.193720773+0.220931896r,\qquad
 \frac{V''}{V_0}=2(G')^2+r\left(W''-\frac{W'G''}{G'}\right).
$$
It is an angular minimum for $r<1.10439950$ and an angular maximum
above that threshold, to the displayed precision. At $r=0.1$,
$u=0.21581396$ and $V''/V_0=16.51395$. At equality the quadratic test
is inconclusive. The fitted angle by itself says nothing about radial
curvature, tunnelling or a minimum in all fields.

**Why the old answers differed.** For $AS^2-B\cos9\delta$ with $A>0$,
$B/A=-(S^2)'/(9\sin9\delta_*)=+2.07020$ and $V''/A=135.432$.
Using $(S-3)^2$ instead gives $+0.34868$ and $24.8068$. These are
two different restoring terms. In the archived trial
$-f^{2p}+rW$, first choose $r=(f^{2p})'/W'$ for stationarity.

| $p$ | $r$ | Angular second derivative |
|---:|---:|---:|
| 1 | 2.25323 | −5.93910 |
| 2 | 2.60752 | −24.87243 |
| 3 | 2.26314 | −37.20970 |
| 6 | 0.87683 | −32.57470 |

In fact the derivative divided by $(f^{2p})'$ equals
$W''/W'-(2p-1)f'/f-f''/f'$ for the second-derivative test at a
stationary point. It decreases with $p$ at this angle. A negative
absolute square needs independent justification. The measured
lepton value near $2/9$ radians has $9\sin(9\delta)\simeq9\sin 2$
and is not stationary under an unshifted negative ninth cosine.

[Reproducer](../calculations/bloom_equilibrium.py) · [comparison plot](../calculations/bloom_equilibrium.png)
· [early sign scan](bloom_bion_potential.py). Run `python3 -B calculations/bloom_equilibrium.py --plot`
to write a fresh figure under `tmp/figures/bloom_equilibrium/`. The
[March comparisons](https://github.com/arivero/physres2/blob/d5e7ab0961dbd90fe513a094c49b87f4fb596831/calculations/bloom_equilibrium.py)
retain their original single-entry angle.
