# Registered prediction: the inverse down-quark Koide relation and $m_s/m_d$

**Record of [issue 4](https://github.com/arivero/physres2/issues/4) · registered 9 December 2026 · this record written 16 December 2026 by Claude Opus 5.5 (subagent of a Fable 5.2 session) · unreviewed**

The [inverse relation](https://doi.org/10.1016/j.physletb.2026.140510) states $K_{\rm inv}=\sum_i m_i^{-1}/(\sum_i m_i^{-1/2})^2=2/3$ for $(d,s,b)$. This file collects the registration, the phase candidates tested so far and the branches left aside, so that the held-out comparison can be made without reading the issue thread.

## The registered map

Take the positive ordered branch. With $A=m_b/m_s$, $t=A^{-1/2}$ and $x=\sqrt{m_s/m_d}$, the relation reads $x^2-4(1+t)x+(1-4t+t^2)=0$. Its larger root gives

$$
B_{\rm pred}(A)=\frac{m_s}{m_d}=\left[2(1+t)+\sqrt{3(1+4t+t^2)}\right]^2 .
$$

| Scale at which the relation is imposed | $m_b/m_s$ there | Required $m_s/m_d$ |
|---|---:|---:|
| Low scale, four-flavour lattice ratios | 53.941(110) | **19.6944(61)** |
| $M_Z$, SMDR five-loop row | 53.25604 | 19.73285 |
| 280 TeV, SMDR row | 50.53082 | 19.89362 |
| $1.22\times10^{19}$ GeV, SMDR row | 46.74321 | 20.14066 |

Inputs of the first row: $(m_b,m_s,m_d,m_u)/m_c$ of [Bazavov et al., arXiv:1802.04248, Appendix A, Table IV](https://arxiv.org/pdf/1802.04248#page=29), rounded, with the full published correlation matrix. The SMDR rows are central benchmarks in their stated running scheme. They are competing hypotheses about where the relation holds, and the low-scale lattice error does not transfer to them. [Calculation](../../calculations/inverse_koide_ratio.py) · [SMDR rows](../../calculations/inverse_koide_smdr.dat) · [Registration comment](https://github.com/arivero/physres2/issues/4#issuecomment-7536520675)

**Calibration check, made before registration.** The same Table IV gives $m_s/m_d=19.7786(1658)$, $K_{\rm inv}=0.6671065(8737)$ and the inverse phase $\delta_d=0.19051(89)$ rad. Observed minus predicted is $0.0842\pm0.1677$, a $0.50\sigma$ difference with the shared inputs propagated. This check uses data that existed before the registration and does not count as a test.

**Held-out observable.** The next independent isospin-breaking lattice determination of $m_s/m_d$, or of the pair $(m_u/m_d,\thinspace m_s/m_{ud})$ in a compatible QED subtraction convention, with $m_s/m_d=(m_s/m_{ud})(1+m_u/m_d)/2$ and its covariance propagated. Record the ensemble overlap with Bazavov et al. before quoting a pull. Separating the low-scale row from the Planck-scale row at three standard deviations needs $\sigma(m_s/m_d)\simeq0.149$; separating $M_Z$ from 280 TeV needs $0.054$. At fixed $m_s/m_{ud}$ these correspond to $\sigma(m_u/m_d)\simeq0.011$ and $0.0039$.

## Which structure fixes the phase?

At $K_{\rm inv}=2/3$ the phase $\delta_d$ of the inverse roots fixes both mass ratios. Each candidate below states its $\delta_d$ before the comparison.

| Candidate | Predicted inverse phase | Ratios | Outcome against $\delta_d=0.19051(89)$, $m_b/m_s=53.94(11)$ |
|---|---:|---|---|
| Direct image $\widetilde m_i=M^2/m_i$ of a lepton-like triple ([dualsm note, §4](https://github.com/arivero/dualsm/blob/6167d1e8ad9e9924221b58a4e7cfecb95e519308/papers/INVERSE-KOIDE-SCALE.md)) | 0.2222 | quark-to-lepton quotients 0.845 for $m_d/m_s$ and 3.90 for $m_s/m_b$ | eliminated |
| Direct angle $\alpha=1/9$, half the lepton angle, on the inverse cone ([Porter #326](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7309524); [derivation](../porter-inverse/README.md)) | 0.184960 | $m_s/m_d=20.32172$, $m_b/m_s=44.23808$ | eliminated at the low scale: phase pull $6.3\sigma$, heavy ratio off by 9.7 |

The $\alpha=1/9$ point also misses every one of the ten SMDR rows, which all have $m_s/m_d\simeq19.894<20.322$ and $m_b/m_s\ge46.74>44.24$. Reaching it requires non-universal threshold shifts, for example $\eta_s=-0.0211$ and $\eta_b=+0.1464$ at 3 TeV in the convention of [the derivation](../porter-inverse/README.md). The variant of [Ndiaye v3, Eq. 66](https://ai.vixra.org/pdf/2603.0020v3.pdf#page=32), with the same angle and $K_{\rm dir}=11/15$, lies off the inverse cone ($K_{\rm inv}=0.673531$) and is a different hypothesis.

Both named structures fail on the phase. The exit of issue 4 is therefore **narrowed**.

## Branches this record leaves aside

* **Pion-normalized conditions.** Adding the trace and product condition with $C_\pi=1/2$ ([threshold paper, §5](../../inverse_koide_thresholds.tex)) predicts $f_{\pi^+}=129.9584$ MeV. Two tests in pdghist are unfavourable. The measured $f_{\pi^+}|V_{ud}|=127.13$ MeV then requires $|V_{ud}|=0.97824$, which exceeds the nuclear input by $0.0045\pm0.0012$ (independent errors). The companion equality $A_\ell=\alpha(0)B$ implies $M_W=80.4082$ GeV, $45.7$ MeV above the 2026 average, 4.1–10.6 standard errors depending on correlations. [pdghist README, both sections](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/README.md#what-the-pion-decay-width-implies-for-the-inverse-mass-test)
* **Supersymmetric threshold solutions.** The [threshold paper, §2](../../inverse_koide_thresholds.tex) places the SMDR crossing at 280.2 TeV with $\partial\ln Q_*/\partial\ln y_s\simeq1160$, so a $0.1\%$ change of $y_s$ moves the crossing by a factor of about 3. Along the SMDR rows $K_{\rm inv}$ changes by $0.00211$ between $M_Z$ and $1.22\times10^{19}$ GeV, which is $0.32\%$ of $2/3$, against a lattice input error of $0.13\%$. The inputs therefore leave the crossing scale free. A threshold solution fits that scale and makes no independent prediction for the held-out ratio.

## What remains open

1. The held-out comparison above, once a post-registration lattice average exists.
2. A structure that outputs $\delta_d$ from inputs other than the down-quark masses. The [porter-inverse note](../porter-inverse/README.md) lists the routes examined so far (modular weights at level three, Shulga's Green sum, Rousselle's Hermitian square). None yet supplies a derived angle.

---

## Bibliographic addendum · 1 January 2027

[Stafy Nem (12 August 2025, §1.5)](https://doi.org/10.20944/preprints202508.0881.v1) and [Stafy Nem and Tetsuro Eguchi (28 January 2026, §3.3)](https://doi.org/10.5281/zenodo.18407698) used the direct angle $1/9$ before Ndiaye v3 and Porter #326. The Porter link above identifies the discussion that prompted the calculation. The earlier formula gives $K_{\rm inv}=0.66621855$. [Nem and Eguchi (31 December 2026, v13, §3.2.1)](https://doi.org/10.5281/zenodo.25822681) distinguish that shape (M1) from the exact inverse-cone point in the table (M2). Their Ref. 18 cites the [16 December record](https://github.com/arivero/physres2/blob/9d11ad25de7e6df8e44d153229666c69088eca00/results/inverse-down-registration/README.md). See the [mass and CKM comparison](../porter-inverse/README.md#addendum-of-1-january-2027-on-the-down-quark-half-angle).

The 9 December registration fixes $B$ given $A$, leaving the angle free. In December v13, Eqs. (52)–(55) use this same map with the authors' fixed QCD transport factor $0.8446244311$. Their inputs give $A=4186/(92.90\times0.8446244311)=53.34821$, hence $B=19.72764$ and $m_d(2\,\mathrm{GeV})=4.70913$ MeV. This differs from fixing $B=20.32172$ by preserving the M2 light ratio. The comparison reuses existing inputs and leaves the registered map, benchmarks and held-out test unchanged.

**Earlier M2 versions (bibliographic correction, 1 January 2027).** [Nem and Eguchi, 2 May 2026, v2, §S.8 (p. 27)](https://doi.org/10.5281/zenodo.19969191) already combine the direct angle $\phi_d/3=1/9$ with exact $K_{\rm inv}=2/3$ for the reference masses. [Their 15 November 2026 version, v6, Eqs. (17)–(18) (p. 7)](https://doi.org/10.5281/zenodo.24236371) promotes M2 to the main formula, with $T_d=0.7719717910$ and $\cos\delta_d=0.1918808924$. Both precede the December registration and the December calculation of that fixed-angle point. This corrects the attribution of the M2 shape only: the dated registration of the map $B_{\rm pred}(A)$, its benchmarks and its held-out common-scale test remain as recorded.
