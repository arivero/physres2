# v0-Doubling in the Quark Bloom

## Result
The vacuum charge v0 = (1/3) sum(z_k) doubles during the quark seed-to-full transition:
- v0(seed) = (sqrt(m_s) + sqrt(m_c))/3 = 15.10 MeV^{1/2}
- v0(full) = (-sqrt(m_s) + sqrt(m_c) + sqrt(m_b))/3 = 30.21 MeV^{1/2}
- Ratio: 2.0005

## Prediction
If v0 doubles exactly: sqrt(m_b) = 3*sqrt(m_s) + sqrt(m_c)
- Predicted m_b = 4177 MeV (PDG: 4180 +/- 30 MeV, 0.1 sigma)
- Precision: 0.07% (more precise than overlap prediction at 0.5%)

## Look-elsewhere
Among 5 random log-uniform masses in [2, 5000] MeV, searching all
relations sqrt(m_i) = a*sqrt(m_j) + b*sqrt(m_k) with |a|,|b| <= 5:
- 24.9% produce a relation as good as 0.07%
- The v0-doubling is NOT statistically significant in isolation
- Significance comes from the structural interpretation within sBootstrap

## Other integer relations among quark sqrt-masses (within 1%)
1. sqrt(m_b) = 3*sqrt(m_s) + sqrt(m_c): 0.035%  [THE v0-doubling]
2. sqrt(m_c) = -3*sqrt(m_s) + sqrt(m_b): 0.064%  [same relation rearranged]
3. sqrt(m_b) = -3*sqrt(m_d) + 2*sqrt(m_c): 0.21%
4. sqrt(m_c) = -2*sqrt(m_u) + 4*sqrt(m_s): 0.23%
5. sqrt(m_c) = 3*sqrt(m_d) + 3*sqrt(m_s): 0.45%

## Meson sector
The v0-doubling does NOT hold for mesons:
v0(full)/v0(seed) = 1.87 (not 2)

## Physical interpretation
The bloom doubles v0, which means the total signed charge sum(z_k)
also doubles. This is NOT a consequence of the Koide condition (which
constrains ratios, not sums). It is an additional, independent constraint
on the mass spectrum.

## Which seed is held fixed?

The [staged comparison](staged_koide.py) instead sets the **lightest**
entry to zero and keeps the other two signed roots. The original table
uses square-root MeV for the charges.

| Triple | Zero mass | v0_full | v0_seed | v0_full/v0_seed | Deviation from 2 |
|--------|-----------|--------|--------|----------------|-----------------|
| (e, mu, tau) | e | 17.71556 | 17.47728 | 1.013634 | 49.318% |
| (-s, c, b) | s | 30.20854 | 33.42999 | 0.903636 | 54.818% |
| (c, b, t) | c | 171.97802 | 160.09900 | 1.074198 | 46.290% |

The second row divides by the charge of $(0,c,b)$. The near doubling
above divides by that of $(0,s,c)$. The lepton ratio under this deletion
rule is about 1.01, compared with the quark doubling ratio 2.0005 and the
meson comparison 1.87.

## Exact compatibility

Put $x=\sqrt{m_c/m_s}>0$. Doubling requires $\sqrt{m_b/m_s}=3+x$.
Imposing $K(-s,c,b)=2/3$ as well gives
$3[1+x^2+(3+x)^2]=2(2+2x)^2$, hence $x^2-x-11=0$.
This requires $x=(1+3\sqrt5)/2$, or $m_c/m_s\simeq14.85$,
incompatible with the exact seed $x=2+\sqrt3$. For $m_s=93.4$ MeV
the first two conditions give about 1387 and 4388 MeV. The seed with
doubling gives 1301 and 4233 MeV. The historical two-triple overlap
fit instead gives $m_b\simeq4159$ MeV and a charge ratio about 1.968
([audit](numerical_audit.md)).

The canonical metric and a regular function of $\operatorname{Tr}M^\dagger M$
supply no particular doubling coefficient at an F-flat point. The formal
term $|\operatorname{Tr}\sqrt M|^2/\Lambda$ has a singular derivative at a
zero eigenvalue. An expansion analytic there cannot generate it term by
term. Using it for quark charges also requires eigenvalues proportional to
the masses, whereas the electric seesaw gives their inverses. The
[model potential](complete_kahler.md) adds a separate hypothesis.
