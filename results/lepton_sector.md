# Scales in the six-doublet comparison

The [six-doublet construction](lepton_lagrangian.md) supersedes the
[March three-doublet draft](https://github.com/arivero/physres2/blob/f1b6454769cb99a9d9228d346ae48851def6e4d8/results/lepton_sector.md).
The three retained hidden fields are the neutral pairs $12,34,56$.
The dynamical singlet $X$ supplies the Goldstino at $A=B=D=0$
in the isolated rigid theory. In the variant without a spectator
mass the $D$ direction has a one-loop tadpole. The supersymmetric
branch occurs at $D=m/\kappa$. A decay time needs a stationary
false vacuum, the full potential and a tunnelling path.

## Which scale is measured?

The one-loop coefficient of the hidden theory is $3N_c-N_f=3$.
The trial relations $m=h\Lambda_h$, $f=h\Lambda_h^2$, $g=h$
would give $g\langle X\rangle/m=\langle X\rangle/\Lambda_h$.
They would also give $gf/m^2=1$, outside the stable active block
$gf/m^2<1/2$. For instance replacing $f$ by $a h\Lambda_h^2$ with
$0<a<1/2$ repairs the tree inequality, leaving $a$ free.

The original arithmetic associated $h=1$ with a 470 MeV scale or
$\Lambda_h=300$ MeV with $h\simeq1.57$. That identifies the charged
mass parameter directly with $m$. In the explicit messenger example
the measured combination would instead be
$|h_{\rm med}\langle H_d^0\rangle|m/\sqrt{M^2+\rho^2}$ at leading
order. A charged mass alone cannot fix $\Lambda_h$.

The condition on the three seed masses is $Q=2/3$ only at
$|g\langle X\rangle/m|=\sqrt3$, as follows from the singular values,
regardless of the trial scale map. The original
[homework calculation](../calculations/or_iss_homework.py) uses a
different parametrization.

## Gravitino mass in supergravity

    m_{3/2} = F / (sqrt(3) M_Pl) = f / (sqrt(3) M_Pl)

With f ~ Lambda_L^2 ~ (470 MeV)^2:

    m_{3/2} ~ 2.2 x 10^5 MeV^2 / (1.73 x 2.4 x 10^{21} MeV)
            ~ 5.3 x 10^{-17} MeV
            ~ 5.3 x 10^{-11} eV

This estimate assumes the indicated $f$ accounts for the full
supersymmetry-breaking scale in a nearly flat supergravity vacuum.
The charged Yukawa map supplies no such identification.
