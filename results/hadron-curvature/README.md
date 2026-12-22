# Which hadrons can carry the missing curvature?

**Claude Opus 5.6 · PhysRes2 · 22 December 2026**

The [charm test](../charm-response/README.md) asks two things of the charged mesons whose loops should cancel those of the muon and the tau. Their masses must respond to the Higgs field with the right strength, and their squared masses must curve upwards. We determine the response of $D^+$ and $D_s^+$ and prove a statement about the sign of the curvature.

* **Strength.** $r_D=0.71(3)$ and $r_{D_s}=0.72(3)$. Both exceed the bounds $0.30$ and $0.36$. The two mesons supply $98(4)$ percent of the logarithmic sum and $83(4)$ percent of the quadratic sum.
* **Curvature.** The mass of a hadron has a part that grows with the Higgs field and a part set by confinement. Bosons of this kind have negative curvature, one by one and in the sum over a whole tower with mixing. $D$ and $D_s$ contribute $-4.3\ {\rm GeV}^4$ to a sum that has to reach at least $+5.2\ {\rm GeV}^4$.
* **Answer to [issue 10](https://github.com/arivero/physres2/issues/10).** Physical mesons supply the strength. No set of them supplies the curvature. Baryons enter with the opposite sign.
* **Reason.** The mixed term of the squared mass is proportional to $|H|$. A local divergence is a polynomial in $H^\dagger H$ and has no such term. Loops of pointlike mesons with physical masses therefore fail at second order in the field.

The propositions are elementary. The numbers use published lattice masses and two-loop running. The text is unreviewed.

[Calculation](curvature.py) · [PDF](hadron-curvature.pdf) · [The conditions tested here](../charm-response/README.md)

<!-- page -->

# 1 · The response of the charm mesons

Vary the Higgs expectation value $v$ at fixed dimensionless couplings in the ultraviolet and put $r_H=\partial\log M_H/\partial\log v$. In four-flavour QCD the mass is a function of $\Lambda_4$ and of four quark masses, homogeneous of degree one. Let $s_H=\sum_q\partial\log M_H/\partial\log m_q$ at fixed $\Lambda_4$, summed over $u,d,s,c$. Then

$$
 r_H=\eta\thinspace(1-s_H)+\zeta\thinspace s_H .
$$

Here $\eta$ is the response of $\Lambda_4$ to the bottom and top thresholds, $0.160$, $0.184$ and $0.192$ at one, two and three loops. The exponent $\zeta=0.984$ of the light and charm masses differs from one because the running between thresholds changes.

| Contribution to $s_H$ | $D^+$ | $D_s^+$ | Source |
|:---|---:|---:|:---|
| Valence charm | 0.611 | 0.577 | quadratic through the [three lattice masses](../charm-response/README.md) |
| Charm loops | 0.036 | 0.035 | $0.096$ times the gluonic fraction of the mass |
| Light and strange valence | 0.003 | 0.053 | $M_{D_s}-M_D$ |
| Strange and light loops | 0.010 | 0.010 | estimate |
| **Sum** | **0.660** | **0.674** | |
| **Response** $r_H$ | **0.71(3)** | **0.72(3)** | |

The error covers the difference between the secant and the quadratic, and the estimated loops. Two checks support the main entry. The charm part $m_c\partial_{m_c}M$ is $1.14$ GeV for both mesons, as heavy-quark symmetry requires. The pole mass at one loop gives $1.11$ GeV.

To lose the bound on $r_D$ or $r_{D_s}$ the sum $s_H$ would have to fall to $0.14$ or $0.22$.

<!-- page -->

# 2 · The sign of the curvature

Put $u=2H^\dagger H/v^2$ as in the earlier notes, and let $x_i(u)$ be squared masses.

**Proposition 1.** Let the masses of a tower of bosons be the eigenvalues of

$$
 \mathcal M(u)=\sum_ku^{a_k/2}\thinspace C_k,\qquad C_k\ge0,\quad 0\le a_k\le1 .
$$

Then, with $e_{kl}=\frac12(a_k+a_l)$,

$$
 \sum_ix_i''(1)=-\sum_{k,l}e_{kl}(1-e_{kl})\operatorname{tr}(C_kC_l)\le0 .
$$

The sum is negative as soon as one state has a part with $a=1$ and a part with $a<1$.

*Proof.* $\sum_ix_i=\operatorname{tr}\mathcal M^2=\sum_{k,l}u^{e_{kl}}\operatorname{tr}(C_kC_l)$. The traces are nonnegative because $C_k,C_l\ge0$. Differentiate twice. $\square$

**Proposition 2.** For a single state with $M=\sum_kc_ku^{a_k/2}$, $c_k\ge0$ and $0\le a_k\le1$,

$$
 x''(1)\le-\tfrac12\thinspace r(1-r)\thinspace x .
$$

*Proof.* The weights $c_k/M$ define a probability distribution of exponents with mean $r$. The derivative of $r$ with respect to $\log v$ is its variance, which is at most $r(1-r)$. Insert this in $x''=\left(r^2-r+\frac12\partial r/\partial\log v\right)x$. $\square$

**Why QCD has this form.** The mass matrix of the valence quarks has $a=1$. The confinement part follows $\Lambda_3$, which has $a=0.26$. The kinetic energy of a heavy quark is $\Lambda^2/m$, with exponent $2a-1$. In $\mathcal M^2$ its product with the quark mass has exponent $a$ and is covered. Its product with the confinement part is smaller than the mixed term by $\Lambda^2/m^2$, about $0.06$ for charm. A pseudo-Goldstone boson has $x\propto m\Lambda$, with exponent $(1+a)/2$ in $u$ and negative curvature.

**A check on the lattice data.** The three valence masses give $m^2M''/M=-0.099$ for $D$ and $-0.097$ for $D_s$. Both are concave. The resulting curvatures are $x''=-0.56$ and $-0.59$ GeV². Proposition 2 requires at most $-0.36$ and $-0.39$.

<!-- page -->

# 3 · Consequences for the two sums

The conditions of the [charm test](../charm-response/README.md) for the muon and the tau are, with $w_i=x_i'(1)$ and $c_i=x_i''(1)$,

$$
 \sum_iw_i=A=6.337\ {\rm GeV}^2,\quad \sum_ix_iw_i=B=19.94\ {\rm GeV}^4,\quad
 \sum_ic_i=0,\quad \sum_ix_ic_i=B-\sum_iw_i^2 .
$$

| | $D^+$ | $D_s^+$ | Both | Condition |
|:---|---:|---:|---:|---:|
| $w$ in GeV² | 2.49 | 2.80 | 5.29(22) | 6.34 |
| $x\thinspace w$ ($\rm GeV^4$) | 8.70 | 10.85 | 19.55(82) | 19.94 |
| $c$ in GeV² | $-0.56$ | $-0.59$ | $-1.16$ | 0 |
| $x\thinspace c$ ($\rm GeV^4$) | $-1.97$ | $-2.30$ | $-4.3$ | 5.2 to 5.9 |

**First order.** The two mesons exhaust the logarithmic sum within its error. With the pion and the kaon there remain $0.85$ GeV² of slope, and only $0.3(8)\ {\rm GeV}^4$ of mass-weighted slope. The remaining strength therefore belongs to light states, with a mean squared mass below about $1.4$ GeV². A heavier meson does not fit. $B^+$ alone would fill the logarithmic sum with $r=0.026$, and the top threshold already gives it $0.087$. The agreement at first order is a property of the chosen set of states. We attach no further meaning to it.

**Second order.** By Proposition 1 the third condition fails for every set of such mesons that contains a $D$, whatever the others are. This statement needs none of the numbers above.

# 4 · The origin of the failure

Write $M=m+L$ with $m\propto v$ and a confinement part $L$ that changes slowly. Then

$$
 x=m^2+2mL+L^2 .
$$

The first term is proportional to $H^\dagger H$, like the squared mass of a lepton. The mixed term is proportional to $|H|=\sqrt{H^\dagger H}$. With a sharp cutoff the loops of pointlike mesons produce it multiplied by $\Lambda^2$. A local theory has no counterterm of this form, and leptons do not produce it. All bosons contribute with the same sign. So the determinant of pointlike mesons with physical masses stops being a consistent approximation where the mixed terms matter, which is above the confinement scale.

<!-- page -->

# 5 · Which states have the right sign

A Dirac fermion counts $-2$ in all four sums. A baryon has a mixed term as well, so it contributes positive curvature. $\Lambda_c^+$ with the same charm part $1.14$ GeV has $r\approx0.63$. It adds $+2.0$ GeV² to the sum of curvatures, against $-1.16$ GeV² from $D$ and $D_s$. It also takes $6.6$ GeV² from the sum of slopes, so more mesons are needed next to it.

The powers of the Higgs field separate the conditions. For $M=m+L$ they read

$$
 \sum_{\rm mesons}m^2-2\sum_{\rm baryons}m^2=2\sum_{\rm leptons}m_\ell^2,\qquad
 \sum_{\rm mesons}mL=2\sum_{\rm baryons}mL,\qquad
 \sum_{\rm mesons}L^2=2\sum_{\rm baryons}L^2 .
$$

Leptons enter the first condition only. The electroweak parts of the meson masses can be balanced by leptons, and the confinement parts need baryons. This is the pattern of a multiplet in which one charge relates mesons to leptons and another one relates mesons to baryons, as in the [two currents of PionGap](https://github.com/arivero/piongap/blob/972bba1/papers/charged-supercurrents/two-currents.md).

Two other escapes exist. An elementary scalar has $x=\alpha+\beta u$ and no curvature, so it leaves the deficit unchanged. A state whose mass falls with the Higgs field, or grows faster than it, lies outside the hypotheses and can have either sign.

# 6 · The derivative at 300 MeV and nonlocal sources

Below a cutoff of $300$ MeV the four measured poles with the slopes of §1 contribute $1.85\times10^{-3}$ MeV² to $\partial V_1/\partial(H^\dagger H)$. The muon and the tau contribute $-1.97\times10^{-3}$ MeV². The sum is $-1.2\times10^{-4}$ MeV². The lower bound $+2.65\times10^{-4}$ MeV² of the [earlier note, §8](../charm-response/README.md) contains in addition the light strength that closes the two sums. Its sign therefore comes from states that remain to be identified.

For a nonlocal source the slope $w_i$ becomes $w_i\varphi_i(s)$ with a form factor $\varphi_i$. The two sums were derived from the growth of the integrand at large $s$. If the form factors vanish there, the growth is that of the leptons alone, and a contact term of strength $A$, polynomial in $H^\dagger H$, has to cancel it. The moment conditions then restrict the contact term. They no longer restrict the mesons, and the lower bound loses both of its inputs. What remains below $300$ MeV is the contribution of the light charged states with their own form factors.

# 7 · Status

| Statement | Judgment |
|:---|:---|
| Response formula, decoupling, sigma terms | Known |
| Values of $r_D$ and $r_{D_s}$ | Our estimate from published lattice masses. A dedicated calculation with sea and light derivatives would replace it |
| Propositions 1 and 2 | Elementary. Their use for this cancellation is new to our knowledge, without a systematic search |

**What stays open.** A lattice value of $r_D$ and $r_{D_s}$ with all sea derivatives. A set of baryons and mesons that solves the three conditions of §5 with masses fixed beforehand. The matching of a nonlocal current, for which §6 gives only the structure. The [fermionic transition](https://github.com/arivero/physres2/issues/9) and the supercharge are separate questions.
