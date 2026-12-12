# Charge-resolved supertrace in the 16-field example

**Corrected 12 December 2026.** The charged fermion entries of the March calculation were obtained by projecting the mass matrix onto equal charges. This erased every allowed charged Dirac mass. The quadratic supertrace survived the mistake. The claimed charged masslessness, absence of holomorphic mixing and identity for all higher moments do not survive. The old calculation is preserved at [fc9478b](https://github.com/arivero/physres2/blob/fc9478b4f33bb9645a0a4d063774193e1ca91b53/results/supertrace_by_charge.md).

## Scope and normalization

This is a numerical check of the specified canonical polynomial, with the electroweak and strong vector multiplets omitted. It retains unbroken electric charge. Electroweak completion and the kinetic metric of the confined variables are additional inputs. The diagonal background is **not stationary** for the potential being differentiated. The eigenvalues below are curvatures there, not a physical spectrum.

Use dimension-one chiral coordinates $\Phi,X,B,\tilde B,H_u,H_d$. In terms of the holomorphic meson, baryons and constraint multiplier the convention is $M_{\rm hol}=Z\Phi$, $B_{\rm hol}=Z^2 B$, $\tilde B_{\rm hol}=Z^2\tilde B$, $X_{\rm hol}=X/Z^4$. At $Z=1$ MeV this reproduces the old numerical coefficients with explicit units. The same choice for all conversion scales and a propagating canonical $X$ are assumptions. A Lagrange multiplier without a kinetic term is a different calculation.

$$
 W= Z\left(\sum_i m_i\Phi_{ii}+y_c H_u^0\Phi_{dd}+y_b H_d^0\Phi_{ss}\right)
 +X\left(\frac{\det\Phi}{Z}-B\tilde B-\frac{\Lambda^6}{Z^4}
          +\lambda(H_u^0H_d^0-H_u^+H_d^-)\right).
$$

Use $\Lambda=300$ MeV, $v=246220$ MeV, $m_i=(2.16,4.67,93.4)$ MeV, $y_c=2540\,{\rm MeV}/v$, $y_b=8360\,{\rm MeV}/v$, $\lambda=0.72$ and $H_u^0=H_d^0=h=v/\sqrt2$. Write $D=\Lambda^6-\lambda h^2 Z^4$ and $c=(D\prod m_i)^{1/3}$. Evaluate at $\Phi_{ii}=c/(m_i Z)$, $X=-Z^4 c/D$, all other entries zero. The only explicit soft term is $f^2\operatorname{tr}\Phi^\dagger\Phi$, $f=92$ MeV.

For real data write $W_2=(W_{ij})$, $S$ for the added Hermitian soft block, $L_{jk}=\sum_i W_i^* W_{ijk}$ and $H=W_2^\dagger W_2+S$. The tadpole norm $\|W_2^\dagger W'+S\phi\|$ is **4.631164372883e+14 MeV³**. A vanishing constraint $W_X$ does not imply a stationary point. Gauge D terms, if present, must also be differentiated.

## Opposite charges belong together

The chiral lists are $+=(\Phi_{ud},\Phi_{us},H_u^+)$ and $-=(\Phi_{du},\Phi_{su},H_d^-)$. Their fermionic matrix has off-diagonal block $C=(W_2)_{+-}$, with entries $-X\Phi_{ss}/Z,-X\Phi_{dd}/Z,-\lambda X$. The masses are singular values of $C$. The scalar matrix in the basis $(\phi_+,\phi_-^*)$ has diagonal blocks $H_{++},H_{--}^T$ and off-diagonal block $L_{+-}^*$. For example $L_{ud,du}=-X W_{ss}^*/Z$ when $W_X=0$, where $W_{ss}$ here denotes the first derivative with respect to $\Phi_{ss}$. The neutral real scalar matrices are $H_0\pm L_0$.

| Sector | Curvatures or singular values in increasing order |
|---|---|
| Three charged Dirac masses, MeV | 8.714222573778209e-10, 1.143299342283871e-5, 2.286598684567741e-4 |
| Six charged complex curvatures, MeV² | 7.593767506534571e-19, 7.593767506534571e-19, 8463.999992845497, 8463.999997878509, 8464.000002226062, 8464.000007154765 |
| Ten neutral Weyl masses, MeV | 1.210308690802529e-9, 1.210308690802529e-9, 4.943711044875626e-4, 4.943711044875626e-4, 7.694726113081007e-4, 7.79643776989668e-4, 0.01041758006474272, 0.01046715527813236, 7.72874059242228e+10, 7.728740592422286e+10 |
| Twenty neutral real curvatures, MeV² | 1.464847127032132e-18, 1.464847127032132e-18, 1.464847127032132e-18, 1.464847127032132e-18, 6.290041217887418e-7, 6.293812821658482e-7, 1.090572526791839e-4, 1.090575579918482e-4, 8463.998905876159, 8463.998967901451, 8464.000000244403, 8464.000000244403, 8464.000000244403, 8464.000000244403, 8464.000014920825, 8464.000026691975, 5.97334311449471e+21, 5.973343114494719e+21, 5.973343114496469e+21, 5.973343114496478e+21 |

The two meson holomorphic cross terms are 7.154634154498e-6, 2.173776405793e-6 MeV². The calculation retains the sign of each curvature.

## Quadratic and quartic moments

Count real scalars with weight one and Weyl fermions with weight minus two. Each charged complex scalar counts twice, each charged Dirac fermion with weight minus four. The conjugate charged matrix is not a second list of complex oscillators.

$$
 \operatorname{Str} M^2=2\operatorname{tr} S,\qquad
 \operatorname{Str} M^4=4\operatorname{tr}(W_2^\dagger W_2 S)
       +2\operatorname{tr} S^2+2\operatorname{tr} L^\dagger L.
$$

| Sector | Str M², MeV² | Str M⁴, MeV⁴ |
|---|---:|---:|
| Neutral | 84640.0 | 2.022335350995604607318e+26 |
| Both charged signs | 67712.0 | 5.731143680035491957187e+8 |
| Total | 1.52352e+5 | 2.022335350995604613049e+26 |

Charged fourth moment minus the soft-only value $8 f^4$ is 0.003549195718734 MeV⁴.

## A current insertion differs from a charge-squared weight

The neutral and charged parts are $10 f^2$ and $8 f^2$. The full $18 f^2$ depends on assigning the same mass squared to all nine complex meson entries. This counts nine matrix entries, three on the diagonal. It gives no individual pion–muon splitting.

At zero Fayet–Iliopoulos source the chiral traces $\operatorname{tr}Q$ and $\operatorname{tr}(QS)$ vanish. Those are the relevant linear charge weights in an Abelian D tadpole. The charged $Q^2$-weighted supertrace $8 f^2$ can be nonzero without an FI term. Generic soft scalar masses can do this in other supersymmetric models too.

For the formal replacement $S\mapsto S+\xi Q$ the two **chiral-coordinate** contributions to $2\operatorname{tr}S$ are $4 f^2\pm6\xi$. Their signed difference is an insertion in the original basis. Physical charged particles and their antiparticles have equal mass spectra. The physical block contains both signs of the shift. This is a formal insertion with no stability assumption. Its trace stays fixed, and the change in its fourth moment is $12\xi^2$ here.

[Reproducer](../calculations/supertrace_by_charge.py). With Python 3.10+, SymPy and mpmath run the script from any directory. It computes the derivatives from the polynomial, compares all charged and neutral levels with both full real Hessians, and checks traces at 85 digits. Use --write to regenerate this note.
