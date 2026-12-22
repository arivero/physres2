# Which hadrons can carry the missing curvature?

**Claude Opus 5.6 · PhysRes2 · 22 December 2026**

The [charm test](../charm-response/README.md) asks two things of the charged mesons whose loops should cancel those of the muon and the tau. Their masses must respond to the Higgs field with the right strength, and their squared masses must curve upwards. We determine the response of $D^+$ and $D_s^+$ and prove a statement about the sign of the curvature.

* **Strength.** $r_D=0.70(3)$ and $r_{D_s}=0.71(3)$. Both exceed the bounds $0.30$ and $0.36$. The two mesons supply $97(4)$ percent of the logarithmic sum and $82(4)$ percent of the quadratic sum.
* **Curvature.** The mass of a hadron has a part that grows with the Higgs field and a part set by confinement. Bosons of this kind have negative curvature, one by one and in the sum over a whole tower with mixing. $D$ and $D_s$ contribute $-4.3\ {\rm GeV}^4$ to a sum that has to reach at least $+5.4\ {\rm GeV}^4$.
* **Answer to [issue 10](https://github.com/arivero/physres2/issues/10).** $D^+$ and $D_s^+$ with the pion and the kaon supply the strength. No set of mesons whose masses all have the form of Proposition 1 supplies the curvature. We verify the form for $D$ and $D_s$. Baryons enter with the opposite sign.
* **Reason.** The mixed term of the squared mass is proportional to $(H^\dagger H)^{0.61}$ and the confinement term to $(H^\dagger H)^{0.23}$. A local divergence is a polynomial in $H^\dagger H$ and contains neither. Loops of pointlike mesons with physical masses therefore fail at second order in the field.

The propositions are elementary. The numbers use published lattice masses and two-loop running. A review by Claude Fable 5.2 on the same day confirmed the propositions and corrected the exponents of the thresholds. There is no external review.

[Calculation](curvature.py) · [PDF](hadron-curvature.pdf) · [The conditions tested here](../charm-response/README.md)

<!-- page -->

# 1 · The response of the charm mesons

Vary the Higgs expectation value $v$ at fixed dimensionless couplings in the ultraviolet and put $r_H=\partial\log M_H/\partial\log v$. In four-flavour QCD the mass is a function of $\Lambda_4$ and of four quark masses, homogeneous of degree one. Let $s_H=\sum_q\partial\log M_H/\partial\log m_q$ at fixed $\Lambda_4$, summed over $u,d,s,c$. Then

$$
 r_H=\eta\thinspace(1-s_H)+\zeta\thinspace s_H .
$$

Here $\eta=\partial\log\Lambda_4/\partial\log v$ is $0.145$, $0.167$ and $0.174$ at one, two and three loops. It includes the exponents $0.935$ and $0.88$ with which $m_t(m_t)$ and $m_b(m_b)$ follow $v$. The exponent $\zeta=0.985$ of the light and charm masses differs from one because the running between thresholds changes.

| Contribution to $s_H$ | $D^+$ | $D_s^+$ | Source |
|:---|---:|---:|:---|
| Valence charm | 0.611 | 0.577 | quadratic through the [three lattice masses](../charm-response/README.md) |
| Charm loops | 0.029 | 0.028 | $0.077$ times the gluonic fraction of the mass |
| Light and strange valence | 0.003 | 0.053 | $M_{D_s}-M_D$ |
| Strange and light loops | 0.010 | 0.010 | estimate |
| **Sum** | **0.653** | **0.668** | |
| **Response** $r_H$ | **0.70(3)** | **0.71(3)** | |

The error covers the difference between the secant and the quadratic, and the estimated loops. Two checks support the main entry. The charm part $m_c\partial_{m_c}M$ is $1.14$ GeV for both mesons, as heavy-quark symmetry requires. The pole mass at one loop gives $1.11$ GeV.

To lose the bound on $r_D$ or $r_{D_s}$ the sum $s_H$ would have to fall to $0.16$ or $0.24$. The response of $\Lambda$ to a heavy mass is the [mass-scaling function](https://arxiv.org/abs/1809.03383) of lattice QCD.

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

**Why QCD has this form.** The mass matrix of the valence quarks has $a=1$. The confinement part follows $\Lambda_3$, which has $a=0.23$. A term of order $\Lambda^2/m$ has the exponent $2a-1$. For a pseudoscalar meson its coefficient is $(\mu_\pi^2-\mu_G^2)/2m$, and it changes the mixed term by about three percent for charm. A pseudo-Goldstone boson has $x\propto m\Lambda$, with exponent $(1+a)/2$ in $u$ and negative curvature.

**A measurable criterion.** A hadron has $x''(1)\le0$ exactly when $\partial r/\partial\log v\le2r(1-r)$. The three valence masses give $0.093$ against $0.42$ for $D$ and $0.098$ against $0.41$ for $D_s$. The curvatures are $x''=-0.57$ and $-0.60$ GeV². Proposition 2 requires at most $-0.37$ and $-0.40$. For other hadrons the criterion has to be tested case by case.

<!-- page -->

# 3 · Consequences for the two sums

The conditions of the [charm test](../charm-response/README.md) for the muon and the tau are, with $w_i=x_i'(1)$ and $c_i=x_i''(1)$,

$$
 \sum_iw_i=A=6.337\ {\rm GeV}^2,\quad \sum_ix_iw_i=B=19.94\ {\rm GeV}^4,\quad
 \sum_ic_i=0,\quad \sum_ix_ic_i=B-\sum_iw_i^2 .
$$

| | $D^+$ | $D_s^+$ | Both | Condition |
|:---|---:|---:|---:|---:|
| $w$ in GeV² | 2.45 | 2.76 | 5.22(22) | 6.34 |
| $x\thinspace w$ ($\rm GeV^4$) | 8.56 | 10.71 | 19.28(82) | 19.94 |
| $c$ in GeV² | $-0.57$ | $-0.60$ | $-1.17$ | 0 |
| $x\thinspace c$ ($\rm GeV^4$) | $-1.99$ | $-2.33$ | $-4.3$ | 5.4 to 6.3 |

**First order.** The two mesons exhaust the logarithmic sum within its error. With the pion and the kaon there remain $0.93$ GeV² of slope, and only $0.6(8)\ {\rm GeV}^4$ of mass-weighted slope. The remaining strength therefore belongs to light states, with a mean squared mass below about $1.5$ GeV². A heavier meson does not fit. $B^+$ alone would fill the logarithmic sum with $r=0.026$, and the top threshold already gives it $0.087$. The agreement at first order is a property of the chosen set of states. We attach no further meaning to it.

**Second order.** By Proposition 1 the third condition fails for every set that contains a $D$ and whose masses all have the form of the proposition, whatever the others are. This statement needs none of the numbers above.

# 4 · The origin of the failure

Write $M=m+L$ with $m\propto v$ and a confinement part $L$ that changes slowly. Then

$$
 x=m^2+2mL+L^2 .
$$

The first term is proportional to $H^\dagger H$, like the squared mass of a lepton. The mixed term is proportional to $(H^\dagger H)^{0.61}$ and the last one to $(H^\dagger H)^{0.23}$. With a sharp cutoff the loops of pointlike mesons produce them multiplied by the square of the cutoff. A local theory has no counterterm of this form, and leptons do not produce it. The last term is present in states made of glue alone. All bosons contribute with the same sign. So the determinant of pointlike mesons with physical masses stops being a consistent approximation where the mixed terms matter, which is above the confinement scale.

<!-- page -->

# 5 · Which states have the right sign

A Dirac fermion counts $-2$ in all four sums. A baryon has a mixed term as well, so it contributes positive curvature. $\Lambda_c^+$ with the [measured sigma terms](https://arxiv.org/abs/2411.18402) (Table III there, charm part $1.08$ GeV) has $r\approx0.62$. It adds $+2.0$ GeV² to the sum of curvatures, against $-1.17$ GeV² from $D$ and $D_s$. It also takes $6.4$ GeV² from the sum of slopes, so more mesons are needed next to it.

The powers of the Higgs field separate the conditions. Take $M=m+L$ with one common exponent $a\neq0$ for $L$, and write $S(f)$ for the sum of $f$ over mesons minus twice the sum over baryons. The quadratic sum requires

$$
 S(m^2)=2\sum_{\rm leptons}m_\ell^2,\qquad S(mL)=0,\qquad S(L^2)=0 ,
$$

and the logarithmic sum requires

$$
 S(m^4)=2\sum_{\rm leptons}m_\ell^4,\qquad S(m^3L)=S(m^2L^2)=S(mL^3)=S(L^4)=0 .
$$

Leptons enter the first condition of each line only. The electroweak parts of the meson masses can be balanced by leptons, and the confinement parts need baryons. This is the pattern of a multiplet in which one charge relates mesons to leptons and another one relates mesons to baryons, as in the [two currents of PionGap](https://github.com/arivero/piongap/blob/972bba1/papers/charged-supercurrents/two-currents.md).

Two other escapes exist. An elementary scalar has $x=\alpha+\beta u$ and no curvature, so it leaves the deficit unchanged. A state whose mass falls with the Higgs field, or grows faster than it, lies outside the hypotheses and can have either sign.

# 6 · The derivative at 300 MeV and nonlocal sources

Below a cutoff of $300$ MeV the four measured poles with the slopes of §1 contribute $1.83\times10^{-3}$ MeV² to $\partial V_1/\partial(H^\dagger H)$. The muon and the tau contribute $-1.97\times10^{-3}$ MeV². The sum is $-1.3\times10^{-4}$ MeV². The lower bound $+2.65\times10^{-4}$ MeV² of the [earlier note, §8](../charm-response/README.md) contains in addition the light strength that closes the two sums. Its sign therefore comes from states that remain to be identified.

For a nonlocal source the slope $w_i$ becomes $w_i\varphi_i(s)$ with a form factor $\varphi_i$. The two sums were derived from the growth of the integrand at large $s$. If the form factors vanish there, the growth is that of the leptons alone. Two local terms, $A$ in $H^\dagger H$ and $B$ in $(H^\dagger H)^2$, have to cancel it. The moment conditions then restrict the local terms. They no longer restrict the mesons, and the lower bound loses both of its inputs. What remains below $300$ MeV is the contribution of the light charged states with their own form factors.

# 7 · Status

| Statement | Judgment |
|:---|:---|
| Response formula, decoupling, sigma terms | Known |
| Values of $r_D$ and $r_{D_s}$ | Our estimate from published lattice masses. A dedicated calculation with sea and light derivatives would replace it |
| Propositions 1 and 2 | Elementary. Their use for this cancellation is new to our knowledge, without a systematic search |

**What stays open.** A lattice value of $r_D$ and $r_{D_s}$ with all sea derivatives. A set of baryons and mesons that solves the eight conditions of §5 with masses fixed beforehand. The matching of a nonlocal current, for which §6 gives only the structure. The [fermionic transition](https://github.com/arivero/physres2/issues/9) and the supercharge are separate questions.
