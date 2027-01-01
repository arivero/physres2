# What mixing can a diagonal meson background generate?

## The off-diagonal Hessian

The [March calculation](ckm_perturbative.py) used $B=\tilde B=0$,
$H_u=H_d=0$, a diagonal mass matrix and
$$
 W=\sum_i m_i M^i_i+X(\det M-\Lambda^6)+
 y_c H_u M^d_d+y_b H_d M^s_s+\lambda XH_uH_d.
$$
The last coupling belongs to a [retired identification](lambda_normalization.md).
The input masses were $(2.16,4.67,93.4)$ MeV,
$\Lambda=300$ MeV, $f_\pi=92$ MeV, $y_c=0.010316$,
$y_b=0.033953$ and $\lambda=0.72$ in the trial normalization.

At $M_i=C/m_i$, $C=\Lambda^2(m_um_dm_s)^{1/3}$ and
$X_0=-C/\Lambda^6$, the three $W_{M_i}$ and $W_X$ vanish.
The diagonal entries are $(408471,188929,9446)$ MeV$^2$ and
$X_0=-1.2103\times10^{-9}$ MeV$^{-3}$. For a single pair
$a=M^i_j$, $b=M^j_i$, with spectator $k$,
$$
 \det M=\prod M_i-M_k ab,\quad W_a=-X_0 M_k b,
 \quad W_b=-X_0 M_k a,\quad \Delta W_{M_k}=-X_0ab .
$$
Thus the bilinear pieces in $W_{M_k}$ and $W_X$ have no constant
term with which to interfere. The Higgs derivatives at fixed diagonal
entries are independent of $a,b$. With $M=Z\Phi$ and
$t=f_\pi^2$ multiplying the canonical complex norm, the two real
components of each off-diagonal field have the same curvature.
Differentiating $W$ twice with respect to the canonical entries
multiplies $-X_0 M_k$ by $Z^2$. The curvature at the specified
background is therefore
$$
 t+|X_0|^2 Z^4 |M_k|^2
 =t+|X_{c,0}|^2 |\Phi_k|^2/Z^2,\qquad X_{c,0}=Z^4 X_0.
$$
This is the convention of the [canonical calculation](cw_offdiag_meson.md)
with the Higgs couplings switched off there.

In the old $Z=1$ MeV convention the three positive corrections to
8464 MeV$^2$ are about $1.31\times10^{-10}$, $5.23\times10^{-8}$
and $2.44\times10^{-7}$ MeV$^2$ for $ud,us,ds$. The
[March table](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/ckm_perturbative.md#L41-L56)
counted the two equal entries together. The [normalization comparison](mesino_phenomenology.md#dirac-blocks-and-units)
shows how the corrections scale with the kinetic input. Its physical
value remains undetermined.

In a dynamical-$X$ test the term $|M_k ab|^2$ can contaminate a
one-sided mixed difference by $M_k^2h^2$ in those numerical units.
At $h=92$ and $k=d$ this is about $3\times10^{14}$. A symmetric
mixed difference cancels an even quartic. The original small-step
check used $10^{-4}$. The 100-start restricted search reported
$1.7151\times10^{15}$ at the diagonal point. Neither that search
nor positive transverse curvature proves a minimum. The diagonal
soft gradient is nonzero. The [baryon branch with free Higgs
fields](offdiag_vacuum.md) also tests different hypotheses.

## Why the Cabibbo construction was withdrawn

For a real symmetric block with diagonal entries $M_D,M_S$ and
off-diagonal $\epsilon$, $\tan2\theta=2\epsilon/(M_D-M_S)$.
At $\epsilon=\sqrt{M_D M_S}$ this gives
$\tan\theta=\sqrt{m_d/m_s}$. It also makes that block singular,
which violates $\det M=\Lambda^6$ with a decoupled spectator and zero
baryons. The sine is then 0.218218, versus 0.223607 if GST is
imposed directly. The asymmetric [trial fit](ckm_analytic.py)
needed $\beta/\alpha\simeq1.027$ for the latter.

The retired ansatz $\epsilon_{ij}^2=|F_X|/M_k$ gave
$(\epsilon_{ds},\epsilon_{us},\epsilon_{ud})=(231.15,339.88,1519.99)$
in the March mass units. Its ratio $\epsilon_{us}/\epsilon_{ud}$
is exactly $\sqrt{m_d/m_s}$, but the $ds$ entry was about **183**
times smaller than the required 42246 in the same convention
([round 12](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/assembly_round12.md#L70-L81)).
Those are trial numbers, with no consistent physical normalization
established. In the real three-flavour ansatz $\epsilon_{ij}=\eta M_k$,
$\eta=0.357364$ fits $13.0399^\circ$ but gives $28.5120^\circ$,
$6.7531^\circ$ and $J=0$.

| Withdrawn inference | What remains |
|---|---|
| Identify $X$ with $S$ and obtain the Higgs mass and $\mu=-7$ MeV | The [separate singlet](lambda_normalization.md) supplies its own parameters. |
| Use $F_X=-\lambda v^2/2$ to produce eight tachyons | The [multiplier constraint](combined_vacuum.md) removes this independent source. With $X$ decoupled from the Higgs, repeating the shift cannot restore it. |
| Derive mixing and GST from the condensate | The mass ratio survives as a texture choice. Mixing needs relative left rotations of two Yukawa matrices. |

## Fixed-Higgs search in the discarded model

The [search](ckm_full_min.py) held $H_u^0=H_d^0=v/\sqrt2=174104$ MeV,
$B=\tilde B=0$, with a kinetic term for $X$, $y_{c,b}=2m_{c,b}/v$,
$m_{c,b}=1270,4180$ MeV and the parameters above. It varied 20 real
variables in $\sum|F|^2+f_\pi^2\operatorname{Tr}M^\dagger M$.
The reported best value was $4.219\times10^{14}$ in the original
units. The entry magnitudes and singular values were

|       |    u     |    d      |    s     |
|-------|----------|-----------|----------|
| **u** |  76054   |  45070    |  68846   |
| **d** |  19842   | 182424    |  24510   |
| **s** |  54296   |   3622    |   7742   |

$\sigma=(190455,111330,34380)$. For one matrix $U_L^\dagger V_R$
is a rotation diagnostic only. Its angles were $(18.9,21.0,9.08)$
degrees and $J=0.0061$. The numerical Hessian reported nine negative
directions, excluding a minimum under that diagnostic.

| Mode | m^2 (MeV^2) | Status |
|------|-------------|--------|
| 1 | -7.33e21 | **tachyonic** (X direction) |
| 2 | -2.29e10 | **tachyonic** (M^s_s, M^s_u) |
| 3 | -1.31e10 | **tachyonic** (M^u_s, M^s_d) |
| 4 | -7.09e9 | **tachyonic** (M^u_u, M^s_d) |
| 5 | -6.15e9 | **tachyonic** (M^s_d, M^d_s) |
| 6 | -5.18e9 | **tachyonic** (M^u_u, M^d_s) |
| 7 | -1.69e9 | **tachyonic** (M^u_d, M^d_u) |
| 8 | -1.42e9 | **tachyonic** (M^d_u, M^u_d) |
| 9 | -1.06e9 | **tachyonic** (M^d_d, Im M^d_d) |
| 10-17 | +1.2e9 to +1.4e10 | positive |
| 18-20 | ~1.3e21 | positive (stiff X/Higgs) |

The catalogue of 73 candidates gave no CKM hierarchy. Entry 14
matched only the first angle. The [saved log](ckm_full_min_output.txt)
is from an earlier interrupted search with 32 variables. The table
below comes from the [20-variable record](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/ckm_full_min.md#L146-L161).

| # | V (MeV^2) | theta_12 | theta_23 | theta_13 | off/diag |
|---|-----------|----------|----------|----------|----------|
| 1 | 5.00e14 | 19.5 | 18.0 | 6.3 | 0.84 |
| 2 | 5.04e14 | 18.6 | 52.0 | 8.7 | 0.80 |
| 3 | 5.21e14 | 20.5 | 43.5 | 7.8 | 0.81 |
| 4 | 5.35e14 | 20.1 | 46.9 | 8.6 | 0.83 |
| 5 | 5.36e14 | 20.2 | 46.1 | 8.5 | 0.83 |
| 6 | 5.38e14 | 20.0 | 46.1 | 8.7 | 0.82 |
| 14 | 6.16e14 | **13.0** | 32.4 | 12.2 | 0.69 |

## Seven possible sources

Assume a diagonal background with unbroken vector flavour charges and
no additional flavour-breaking couplings. An off-diagonal field has
charge $e_i-e_j$. A neutral quadratic term can connect only matching
charges or their conjugates. The [one-loop calculation](cw_offdiag_meson.md)
makes this selection rule explicit.

| Proposed source | Consequence under those assumptions |
|---|---|
| Fritzsch texture | Supplies ultraviolet orientations. The [exact fit](fritzsch_seesaw.md) tests the other angles. |
| Off-diagonal Kähler metric | Cannot connect inequivalent pair charges. Neutral fields may mix among themselves. |
| Charm and bottom thresholds | Can split pairs. A neutral $M^d_sM^s_d$ term stays within one pair. The estimate $\Lambda^2/(16\pi^2m_b)\sim0.14$ MeV is a mass. |
| Multi-instantons | Vector charges survive. A determinant cycle with three off-diagonal entries is cubic about the diagonal point, so it supplies no cross-pair Hessian. The illustrative $e^{-4\pi}\sim3\times10^{-6}$ is secondary. |
| UV Yukawa misalignment | $V=U_{uL}^\dagger U_{dL}$ is independent of the mass-only Koide quotients. The seesaw can transmit the imposed alignment. |
| Running | Products of diagonal Yukawas and flavour-blind gauge terms remain diagonal. A term proportional to $y_t^2 V_{ti}^*V_{tj}\log(M_{\rm UV}/m_t)/(16\pi^2)$ requires pre-existing mixing for $i\ne j$. |
| Extra singlet coupling | A general matrix is an additional flavour input. |

In the last case $S\xi^{ij}M^i_j$ changes the equations to
$m_i\delta_{ij}+X\,\mathrm{cof}_{ij}(M)+S\xi^{ij}=0$. A diagonal
$\xi$ preserves the obstruction. A generic off-diagonal one changes
the singular values as well as the axes. Preserving $Q$ would require
further restrictions. The resulting flavour-changing coupling must
also be tested. A $d\bar s$ meson in the aligned basis has no automatic
CKM suppression in its own channel. In the [hadronic matching](fcnc_constraints.md) the pseudoscalar
poles already represent the neutral kaons. Additional scalar exchange
requires its own flavour operators.
