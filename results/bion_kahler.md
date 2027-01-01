# Bion-Induced Effective Potential for a Pseudo-Modulus in SU(3) on R^3 x S^1

## Setup

**1 January 2027.** Compare two actions in the same explicitly
normalized holonomy potential. For a centre-symmetric SU(3) holonomy
the action of one constituent is $S_0=8\pi^2/(3g^2)=2\pi/(3\alpha_s)$.
At $\alpha_s=0.3$ this gives 6.981. Use $S_b=2S_0$ when counting the
two leading actions, as in [Ünsal, Eq. (3.4)](https://arxiv.org/pdf/0709.3269#page=18)
and [Eq. (3.22)](https://arxiv.org/pdf/0709.3269#page=21) for adjoint
matter. The [older numerical model](https://github.com/arivero/physres2/blob/d5e7ab0961dbd90fe513a094c49b87f4fb596831/results/bion_kahler.md)
used $2S_0/3$ after the division by three was already included in $S_0$.
Its convention is tabulated separately below. Neither action alone
determines the matching to the proposed matter sector.

## Task 1: Magnetic bion types

The extended Dynkin diagram of SU(3) is a triangle with vertices alpha_0, alpha_1, alpha_2, where the simple roots are

    alpha_1 = (1, -1, 0),    alpha_2 = (0, 1, -1)

and the affine root is

    alpha_0 = -(alpha_1 + alpha_2) = (-1, 0, 1).

Every pair of distinct roots is adjacent. A magnetic bion is a correlated monopole--anti-monopole pair on adjacent roots. The three adjacent pairs are

    (alpha_1, alpha_2),   (alpha_2, alpha_0),   (alpha_0, alpha_1).

Each pair admits two orientations (the bion and its conjugate), giving 6 oriented bion types. Up to conjugation there are **3 distinct bion types**, related by the Z_3 symmetry of the extended Dynkin diagram.

The magnetic charges of the six oriented bions are:

| Bion | Constituents | Magnetic charge |
|------|-------------|-----------------|
| B_1  | (alpha_1, alpha_2-bar) | (1, -2, 1) |
| B_2  | (alpha_2, alpha_1-bar) | (-1, 2, -1) |
| B_3  | (alpha_2, alpha_0-bar) | (1, 1, -2) |
| B_4  | (alpha_0, alpha_2-bar) | (-1, -1, 2) |
| B_5  | (alpha_0, alpha_1-bar) | (-2, 1, 1) |
| B_6  | (alpha_1, alpha_0-bar) | (2, -1, -1) |


## Task 2: Mass dependence

For *fundamental* flavours the boundary phases and the holonomy
determine which constituent has the zero modes. See
[Poppitz and Ünsal, Eqs. (2.31)–(2.32)](https://arxiv.org/pdf/0812.2085#page=14)
and [Eqs. (2.44)–(2.45)](https://arxiv.org/pdf/0812.2085#page=17).
Giving every constituent the same zero mode for every flavour is not
the general index rule. For numerical comparison only, use the
March ansatz $P=[\prod_f(m_f/\Lambda)]^2$. At $\Lambda=300$ MeV
and the old inputs $(2.16,4.67,93.4,1270,4180)$ MeV this is
$4.23626\times10^{-6}$. Two of these masses exceed the chosen scale.
No heavy-flavour threshold matching is implied.

## Task 3: Bion potential and quartic expansion

The holonomy charges for the three roots in the center-symmetric vacuum are

    q_0 = 0,    q_1 = 1,    q_2 = -1.

If the pseudo-modulus X couples to the holonomy as Omega = exp(2 pi i X / Lambda), the bion potential is a sum over adjacent pairs of cos(2 pi (q_a - q_b) X / Lambda). The charge differences are:

    (alpha_1, alpha_2):  q_1 - q_2 = 2
    (alpha_2, alpha_0):  q_2 - q_0 = -1
    (alpha_0, alpha_1):  q_0 - q_1 = -1

Since cos(-theta) = cos(theta), the potential simplifies to

    V_bion(X) = A exp(-S_bion) [cos(4 pi X/Lambda) + 2 cos(2 pi X/Lambda)].

To expand in powers of phi = 2 pi X / Lambda:

    cos(2 phi) = 1 - 2 phi^2 + (2/3) phi^4 + ...
    2 cos(phi) = 2 -   phi^2 + (1/12) phi^4 + ...

Summing:

    V_bion = A exp(-S_bion) [3 - 3 phi^2 + (3/4) phi^4 + ...].

The phi^4 coefficient is 3/4 (exact). In terms of X/Lambda:

    V_bion = A exp(-S_bion) [3 - 12 pi^2 (X/Lambda)^2 + 12 pi^4 (X/Lambda)^4 + ...].

The **coefficient of |X|^4/Lambda^4** is

    (3/4)(2 pi)^4 = 12 pi^4 = 1168.91.

Numerical verification confirms the expansion matches the exact expression to better than 10^{-4} for phi < 0.3.


## Quartic in the scalar potential

Fix $A=-C_0 P\Lambda^4/g^4$ and $g^2=4\pi\alpha_s$ in the
displayed potential. Its quadratic term is positive for $C_0P>0$.
The dimensionless coefficient multiplying $X^4$ on the real slice is
$$
 c_V=-\frac{3(2\pi)^4}{4g^4} C_0 P e^{-S_b}
     =-\frac{3\pi^2}{4\alpha_s^2} C_0 P e^{-S_b}.
$$
The factor four matters. A quartic in the potential and a quartic
in the Kähler potential enter different equations. For example
$K=|X|^2+c_K|X|^4/\Lambda^2$ shifts the inverse metric, and hence
$|F|^2/K_{X\bar X}$, already at order $|X|^2$. Comparing $c_V$ to
$-1/12$ is a normalization exercise, with no inference about $c_K$.

For $S_b=a/\alpha_s$ the magnitude peaks at $\alpha_s=a/2$.
The [reproducer](bion_kahler.py) gives the following for $C_0=1$.

| Assumed $a$ | $c_V$ at 0.3 for $P=1$ | Couplings for $c_V=-1/12$, $P=1$ | Maximum magnitude with five-mass $P$ |
|---|---:|---|---:|
| $4\pi/9$ (March) | −0.783105 | 0.175177, 8.69786 | $8.7072\times10^{-6}$ |
| $4\pi/3$ (two actions) | −0.0000709943 | 0.885673, 6.98236 | $9.6747\times10^{-7}$ |

The smaller roots have actions 7.97061 and 4.72950.
With the old one-mass ansatz $P=(m/\Lambda)^2$, the required
mass at $\alpha_s=0.3$ would be 97.86 MeV or 10.28 GeV respectively.
Large couplings and masses beyond the active regime are formal
solutions only. In particular the $N_f=4,N_c=3$ magnetic group is
trivial. It supplies no magnetic SU(3) bion calculation.
