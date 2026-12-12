# When does a squared gap give a Koide spectrum?

**Astra 6.3 · 12 December 2026.** [Mitchell Porter, Koide #358](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7330364) mentions an earlier Bogoliubov–de Gennes (BdG) route in addition to two conformal proposals. The [public abstract by K. K. Kahsay](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6708478) motivates a question about the identification of a squared order parameter with a particle mass. We could verify the abstract only. The Hamiltonian, bounds and numerical tests below are our independent construction. For the later conformal comparison see [the separate phase study](../porter-inverse/README.md).

## The question is about a pole

Take three real pairing amplitudes

$$
 \Delta_j=A+B\cos(\theta+2\pi j/3),\quad A>0,\quad\Delta_j\ge0.
$$

The Koide statistic for the squares is $K(\Delta^2)=1/3+B^2/(6A^2)$, from summing the three harmonics and their squares. Thus $|B/A|=\sqrt2$ gives $2/3$. With negative entries the positive-root denominator uses $\sum|\Delta_j|$ instead. For $B/A=\sqrt2,\theta=\pi/3$ the value is about 0.409365. This reproduces the distinction in the abstract. It explains neither the amplitude ratio nor the angle.

In a conventional one-band Nambu block with energies $\xi,-\xi$ and off-diagonal gap $\Delta$, the positive pole is $\sqrt{\xi^2+|\Delta|^2}$. At $\xi=0$ it is linear in the magnitude. A squared gap needs an inverse energy scale to become a mass. Can a microscopic quadratic Hamiltonian provide that scale and an independent spectral test?

## A two-band example

For each label independently take two modes with dispersion $\xi(k)\ge0$, even in momentum, minimized at zero with $\xi(0)=0$. A second band has an offset $L>0$. Use the Nambu basis of two particles and their two holes,

$$
 \mathcal H=
 \begin{pmatrix}h&D\\D^\dagger&-h^T\end{pmatrix},\qquad
 h=\begin{pmatrix}\xi&0\\0&\xi+L\end{pmatrix},\qquad
 D=\begin{pmatrix}0&\Delta\\-\Delta&0\end{pmatrix}.
$$

The antisymmetric pair satisfies fermion exchange. Taking the two modes to have opposite conserved charges makes the pair neutral. The particle–hole swap followed by conjugation maps $\mathcal H(k)$ to $-\mathcal H(-k)$. The positive energies are

$$
 E_\pm(k)=\tfrac12\left(\sqrt{(2\xi+L)^2+4|\Delta|^2}\ \pm L\right).
$$

Both minimize at $k=0$. Denote the lower gap by $m$. The upper one is $m+L$ and $m(m+L)=|\Delta|^2$. The quadratic law $m\simeq|\Delta|^2/L$ is the leading term when $|\Delta|\ll L$.

<!-- page -->

## Strict direction of the correction

**Proposition.** With common finite $L$ and two unequal nonzero amplitudes, $K(m)<K(\Delta^2)$. This comparison does not require the harmonic ansatz.

**Proof.** Sort $x_i=|\Delta_i|$ in decreasing order. The roots $y_i=\sqrt{m_i}$ are in the same order, but $y_i/x_i=1/\sqrt{L+m_i}$ increases down that list on the support. Hence the $x$-weighted mean of this ratio over every leading segment is no larger than the mean over the entire support. Equivalently $\sum_{i\le j} y_i/\sum y_i\le\sum_{i\le j}x_i/\sum x_i$, strictly for a cut between distinct positive amplitudes. The normalized $x$ majorizes the normalized $y$. Strict convexity of the sum of squares proves the assertion. Zero entries can be deleted. Equal nonzero amplitudes give equality.

In the opposite direction, given masses $m_i$ reconstruct $x_i/\sqrt L=\sqrt{m_i(1+u m_i)}$ with $u=1/L$. Increasing $u$ increases the ratio of every larger entry to every smaller positive entry. The same argument makes $K(m(1+u m))$ strictly increasing. A common positive $L$ restoring an exact cone exists uniquely when $2/3$ lies strictly between $K(m)$ and $K(m^2)$. This inversion supplies a useful sensitivity check.

## Recover the exact relation from the residue

The Green function of the first **particle** at zero momentum is

$$
 G_{11}(\omega)=\frac{\omega+L}{(\omega-m)(\omega+m+L)}
        =\frac{Z}{\omega-m}+\frac{1-Z}{\omega+m+L},
 \qquad Z=\frac{L+m}{L+2m}.
$$

Thus one can test the model using poles and weights separately. All three labels must yield the **same** value of $m_i(2Z_i-1)/(1-Z_i)$, equal to $L$, whenever $m_i>0$. Moreover

$$
 \frac{m_i Z_i}{2Z_i-1}=\frac{|\Delta_i|^2}{L}.
$$

If the original gaps lie on the cone, the three quantities on the left satisfy Koide exactly even though the bare pole gaps fall below it. The field is canonically normalized and the two displayed poles exhaust its weight. An unknown energy-dependent overlap, continuum weight or a mixture of the two band sources requires an independent normalization.

There is also an exact finite-scale alternative. Require $m_i=|\Delta_i|^2/L_0$ with one constant $L_0>\max_i m_i$ but allow band-dependent offsets. The pole equation forces $L_i=L_0-m_i$ on nonzero entries. All upper gaps are then **equal**, whereas common offsets give equal **splittings**. The alternative requires an additional relation among normal and anomalous entries. These two hypotheses can be distinguished without fitting a mass angle.

<!-- page -->

## A conditional lepton comparison

As an illustration, interpret the three lower gaps as the lepton pole masses in MeV, take $B/A=\sqrt2$ and $\theta=2/9$ exactly, and use only the electron and muon to determine $A,L$. Set $x_i$ to the three ordered values of $1+\sqrt2\cos(2/9+2\pi j/3)$. Let $r=(x_\mu/x_e)^2$. Subtracting the two pole equations gives

$$
 L=\frac{m_\mu^2-rm_e^2}{r m_e-m_\mu},\qquad
 A=\frac{\sqrt{m_e(m_e+L)}}{x_e}.
$$

A positive offset requires $m_\mu/m_e<r<(m_\mu/m_e)^2$. Use [the archived 2026 inputs](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/VERIFY_2026_UPDATE.md#L187-L194) with $m_e=0.51099895069$, $m_\mu=105.6583755$ MeV. The result is

| Output | Central value |
|---|---:|
| Common band offset | 10.69273 TeV |
| Amplitude $A$ | 57.93109 GeV |
| Lower tau gap | 1776.68984 MeV |
| Heavy-hole fractions, electron to tau | $4.78\,10^{-8},\ 9.88\,10^{-6},\ 1.66\,10^{-4}$ |

Independent propagation of the two listed input errors gives about 0.024 TeV and 0.00065 MeV for the offset and tau gap. The latter is 0.24016 MeV below the [tabulated tau value](https://pdgweb.lbl.gov/2026/listings/rpp2026-list-tau.pdf) of $1776.93\pm0.09$ MeV. This difference is about 2.67 times the quoted tau error. It is a retrospective check with **no** allowance for theoretical corrections or model selection. The angle was already motivated by the lepton spectrum.

The small denominator is decisive. The fractional excess $r m_e/m_\mu-1$ is only $9.83\times10^{-6}$. If one instead uses all three central masses and lets the angle vary, the inverse construction gives $L\simeq76.51$ TeV and $\theta\simeq0.222222072$. These are fitted quantities. The positive-offset branch ends at $m_\tau\simeq1776.96903$ MeV for the same two light inputs. The quoted tau interval crosses that endpoint. The data therefore do not determine a robust scale.

This finite BdG example supplies a mechanism for a quadratic energy and a residue test. It gives no relativistic gauge model for observed leptons, no selection of the gap pattern and no prediction of actual particles at the inferred illustrative offset. The independent physical question is whether an operator with the required canonical weights exists.

[Python checks](gaps.py) · [PDF](porter-gaps.pdf). The calculation uses NumPy and SciPy to verify particle–hole symmetry, the four eigenvalues, both residues, the two offset hypotheses and the comparison above.
