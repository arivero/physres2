# Goldstino helicity and the pion-to-$D_s$ width test

Suppose a negative charged scalar of mass $M$ can decay to a muon and a distinct, massless Goldstino. In a one-sector model with a canonical on-shell coupling and no form factor, the inclusive $D_s$ lifetime limits an equal-overlap pion contribution to **0.313% of the measured pion muonic width**. This bound allows the exotic channel to exhaust the entire $D_s$ width. The relation uses the two assigned scalars and a common supersymmetry-breaking scale. The exact Goldstino in the [metastable SQCD example](https://github.com/arivero/physres2/issues/1) supplies no measured overlap with either hadron.

## Calibration and transferred bound

Use $F$ of mass dimension two and a dimensionless overlap $a_M$. At leading order in $1/F$,
$$
\Gamma_{MG}=|a_M|^2\,\frac{M^5}{16\pi |F|^2}
                      \left(1-\frac{m_\mu^2}{M^2}\right)^4 .
$$
The inclusive pion inputs $\mathcal B_{\pi\mu(\gamma)}=0.9998770$ and $\tau_\pi=26.033$ ns give $\Gamma_{\pi\mu(\gamma)}=2.5281\times10^{-17}$ GeV. Define $f=\Gamma_{\pi G}/\Gamma_{\pi\mu(\gamma)}$. With $M_\pi=0.13957039$ GeV, $M_{D_s}=1.96835$ GeV, $m_\mu=0.10565838$ GeV and $\tau_{D_s}=0.5012$ ps, elimination of $F$ gives
$$
 \frac{\Gamma_{D_s G}}{\Gamma_{D_s}^{\rm tot}}
   =319.6\, f\,\left|\frac{a_{D_s}}{a_\pi}\right|^2 .
$$
Thus $f\le0.00313$ at equal overlaps. More generally the bound is $f|a_{D_s}/a_\pi|^2\le0.00313$. The often quoted $|a_{D_s}/a_\pi|\le0.056$ assumes pion saturation, $f=1$. From the pion alone $\sqrt{|F|}/\sqrt{|a_\pi|}=192.89\,f^{-1/4}$ GeV. The values 610 and 1085 GeV correspond to **illustrative** fractions 1% and 0.1%. A confidence limit needs measured polarization or missing-energy data, acceptance and radiative corrections. Different on-shell form factors at the two recoil momenta enter the overlap ratio. [Goldstino decay formula, §9.5](https://arxiv.org/abs/hep-ph/9709356) · [PDG leptonic rates](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-pseudoscalar-meson-decay-cons.pdf) · [2026 $D_s$ listing](https://pdg.lbl.gov/2026/listings/rpp2026-list-Ds-plus-minus.pdf) · [Reproduce the numbers](../calculations/goldstino_width_transfer.py)

## Which helicity is emitted?

For a two-body spin-zero decay at rest the outgoing helicities, each referred to its own momentum, are equal. The left-chiral diagonal scalar partner of the muon creates a negative-helicity Goldstino and a negative-helicity $\mu^-$. The SM $\pi^-\to\mu^-\bar\nu_\mu$ produces a positive-helicity muon in the massless-neutrino limit. A holomorphic soft bilinear can produce the other helicity. It also mixes the scalars.

To see the constraint, take canonical chiral fields $\Phi_-,\Phi_+$, one supersymmetric Dirac mass $m$, one breaking sector and zero additional momentum-dependent vertices. In the charge-minus scalar basis $(\phi_-,\phi_+^*)$, write the mass-squared matrix as $H=m^2 I+\Delta$. The soft spurion inserts the matrix $\Delta/F$ into the one-Goldstino couplings, up to conjugations and field phases. For a normalized eigenvector $u_i$ of $H$, its two coupling magnitudes are $(M_i^2-m^2)|u_{ij}|/|F|$. The diagonal and off-diagonal soft terms must both be rotated. Orthogonality of the massless Goldstino helicities gives
$$
 \frac{\Gamma_{i,+}}{\Gamma_{i,+}+\Gamma_{i,-}}=|u_{i2}|^2,\qquad
 P_i=|u_{i2}|^2-|u_{i1}|^2 .
$$
Here $+$ refers to the positive helicity of the negative muon. The two eigenstates have $P_1+P_2=0$ and the same reduced total Goldstino width $\Gamma_i/[M_i^5(1-m^2/M_i^2)^4]$. This is an observable second consequence of a complete two-field assignment. Extra fermions, a second breaking sector, or nonuniversal matrix elements change it.

In $W=(B_{\rm soft}/F) X\Phi_-\Phi_+$ the physical soft mixing $B_{\rm soft}$ has units GeV$^2$, and the vertex $g=B_{\rm soft}/F$ is dimensionless. A standalone Yukawa width is $|g|^2M(1-m^2/M^2)^2/(16\pi)$. Saturating the pion rate would give $|g|=2.2351\times10^{-7}$. Multiplying by the separately inferred unit-overlap saturation scale $|F|=(192.89\ {\rm GeV})^2$ necessarily reproduces $M_\pi^2-m_\mu^2=0.0083162$ GeV$^2$ by the two rate formulas. This is one shared calibration. If used as the off-diagonal entry between pion and $D_s$ eigenmasses, $|\sin2\theta|=2|B_{\rm soft}|/(M_{D_s}^2-M_\pi^2)$ gives a small angle $0.00216$. For a mostly $\phi_-$ light eigenstate the positive-helicity fraction is then only $\sin^2\theta$. A bound from a particular strong $D_s$ decay would additionally need its matrix element and phase.

The proposed helicity and width comparison comes from §6 of the December 2026 *Flavor–Color Kähler Cosets* manuscript by the Carbon–Neon–Fable–Astra Collaboration. The two-eigenstate calculation keeps the soft mixing, both helicity amplitudes and the total-rate normalization in the same model.
