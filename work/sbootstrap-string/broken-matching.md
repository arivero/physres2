# Can a common fermion mass deformation repair the open-string hierarchy?

OpenAI Codex with the DualSM repository specialist · 29 December 2026. Working calculation. Start with [open-return §7](open-return.md#L113-L125), [odd-physical §2](odd-physical.md#L35-L59) and [four-h-poles §§1–2](four-h-poles.md#L5-L75). The two-mass assignment and four-root inequality define the comparison. This note gives the analytical solution, the independent electromagnetic test, the projected interactions and the condition on a geometrical stabilizer. All measured mass substitutions are retrospective comparisons of running masses. A free compactification has neither these soft terms nor a prescription identifying its coloured poles with confined hadrons.

## 1. A four-dimensional action and its allowed spin structure

Keep the freely acting $SO(12)\times SO(20)$ orientifold, the two real commuting Wilson backgrounds and the gauge and superpotential vertices of the cited calculation. Denote the common translated momentum by $z=2a_0$. With row spinors $L=(\lambda,\psi_2)$ and $R=(\psi_1,\psi_3)$ the charged mass term between a root and its conjugate has the matrix
\[
 {\cal M}(k)=\begin{pmatrix} C & K(k)\\-K(k)^t&0\end{pmatrix},
 \qquad K(k)=\begin{pmatrix}k_1&k_2\\-k_2&k_1\end{pmatrix},
 \qquad K K^\dagger=\ell^2 I.
 \tag{1}
\]
Here $k_U=(d_i,z)$ and $k_D=(-d_i,0)$, so $\ell_{U_i}^2=d_i^2+z^2$ and $\ell_{D_i}=d_i$. The antisymmetric-colour $S^+$ at $k_S=(0,-z)$ keeps the $\lambda,\psi_3$ sector. Parity and the root images are already included in these spinor definitions.

An effective realization adds $-\tfrac12\kappa(A\lambda\lambda+B\psi_2\psi_2)+\mathrm{h.c.}$, giving $C=\mathrm{diag}(A,B)$ in (1). For example a chiral spurion $X=\theta^2 F$ can couple through $X\,\kappa(W^\alpha W_\alpha)/M_*$ in the chiral action and through $X^\dagger X\,\kappa(\nabla^\alpha\Phi_2\nabla_\alpha\Phi_2)/M_*^3$ in the full superspace action, with gauge-covariant derivatives and conventional numerical constants absorbed. These produce masses of order $c_A F/M_*$ and $c_B |F|^2/M_*^3$, respectively. Both coefficients are inputs. The large ratio $B/A$ obtained below would require suppressed transmission to the gaugino or other structure. Gauge-invariant scalar terms such as $X^\dagger X\Phi_i^\dagger e^V\Phi_i/M_*^2$ are independent. Treating the scalar poles as fixed in §3 is an explicit leading-order hypothesis.

There is a string-level reason to test this spin pattern. In [Billò et al., Eqs. (3.15), (3.41)–(3.43)](https://arxiv.org/pdf/0807.1666#page=16) the O9 projection leaves RR three-form flux in the D9 fermion vertex. A real internal three-form supplies a complex symmetric matrix on the four spinors through its imaginary (anti-)self-dual part. Reflection of four internal coordinates selects two reflected and one unreflected leg, giving twelve real components. They correspond to symmetric complex blocks on $(\lambda,\psi_3)$ and $(\psi_1,\psi_2)$. In particular the two diagonal entries in (1) are allowed at linear order. A common off-diagonal entry between $\lambda$ and $\psi_2$ would be odd for a constant CP-independent spurion. Flux quantization, global equations of motion and the scalar response still have to be solved. A local spin selection rule supplies no flux vacuum.

## 2. Positive mass fit and the unavoidable extra quarks

For each $C_j=A,B>0$, rotate the $R$ basis by $K/\ell$ so the block is $\bigl(\begin{smallmatrix}C_j&\ell\\-\ell&0\end{smallmatrix}\bigr)$. Its light and heavy singular values are
\[
  f_{C_j}(\ell)=\frac{\sqrt{C_j^2+4\ell^2}-C_j}{2},\qquad f_{C_j}(\ell)+C_j .
\]
Write $u,d,c,q,b$ for the target running masses, with $q=m_s$. Assign $U_1,D_1,U_2,D_2$ to the light $B,A,A,B$ branches, respectively, and $b$ to the heavy $S^+$ branch. Then
\[
 d_1^2=d(d+A),\quad d_2^2=q(q+B),\quad
 z^2=b(b-A)=u(u+B)-d(d+A)=c(c+A)-q(q+B).
\]
Define $\Delta=q(b-d)+u(b+c)$. The unique linear solution in the two spurions is
\[
 \delta=b-A=\frac{u[c(b+c)-q^2]-q[d(b+d)-u^2]}{\Delta},
 \quad B=\frac{c(c+A)-q^2-b\delta}{q},\quad z^2=b\delta .
 \tag{2}
\]
The full-SM row in [Huang–Zhou, Table 2](https://arxiv.org/pdf/2009.04851#page=10) gives $(u,d,q,c,b)=(1.23,2.67,53.16,620,2839)$ MeV at $M_Z$. The inequalities $uc>qd$, $c^2>q^2$ and $uc(b+c)<q^2(b-d)$ prove $0<\delta<q$. Then $b-q<A<b$. Since $c>2q$, $c(c+b-q)>2bq+q^2$, implying $B>b$. This solves the five mass equations with five mass inputs. No measured mass has been predicted.

For positive length, $f_B<f_A$ and each increases with length. Thus the orthogonal light partners satisfy
\[
 \begin{array}{c|c}
 D_{1,B}&0<m<u\\
 U_{1,A}&u<m<c\\
 D_{2,A}&q<m<c\\
 U_{2,B}&q<m<q+u\\
 S^+_{\rm light}& m=\delta<q .
 \end{array}
\]
For the two sharper bounds use $d_1^2=u(u+B)-z^2$ and $d_2^2+z^2=q(q+B)+z^2$ with $0<z^2<u(u+B)$. The five **additional** light modes alone are a second set of two up and three down Dirac colour triplets. Every $A$ and $B$ block also carries its heavy solution.

**First physical comparison.** The electric current acts as the identity in each equal-charge multiplicity space. Its normalization cannot be reduced by the mass rotations. For an ordinary perturbative QCD and electromagnetic continuum above bottom, each light Dirac triplet contributes $3Q^2$ to the photon Born ratio $R=\sigma(e^+e^-\to\mathrm{hadrons})/\sigma(e^+e^-\to\mu^+\mu^-)$, with the pointlike photon denominator. The added set supplies $\Delta R_\gamma=3[2(2/3)^2+3(1/3)^2]=11/3$. Already the two sets give $22/3$ before radiative corrections and any other modes. Compare [PDG, Eqs. (9.7)–(9.9)](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf#page=4) and [JADE, Table 2](https://doi.org/10.1016/0370-2693%2883%2990746-3), reporting $R=3.93\pm0.10$ at 35.01 GeV with a separate common normalization error and $3.97\pm0.05\pm0.10$ over 12.0–36.4 GeV. The measured continuum includes weak effects. These small corrections cannot account for the difference in an ordinary weakly perturbed electromagnetic and QCD interpretation. If the enlarged gauge sector radically changes the current or the strong continuum, its physical photon and complete inclusive spectral function have to be derived.

## 3. What is left of the matched transitions?

Take $E_A=\lambda,E_B=\psi_2$ and let $R_A=(k_1\psi_1+k_2\psi_3)/\ell$, $R_B=(-k_2\psi_1+k_1\psi_3)/\ell$. For a light mass $m=f_C(\ell)$ the left and conjugate spinor components are
\[
 F=x E_C+y R_C,\qquad F^c=-x E_C+y R_C,\qquad x/y=m/\ell,\quad y^2=(C+m)/(C+2m).
\]
The labels on the conjugate column are the conjugate roots in the transported basis. The heavy pair uses the orthogonal columns. These are unit vectors in the kinetic metric.

For normalized colour input strip $g$ on the quark pole and $-\sqrt3 g c_{ij}$ on the lepton pole, with $c_{ii}=1$ and $c_{12}=c_{21}=1/\sqrt2$. From the gauge and superpotential in odd-physical §2 the left coupling tensors into $b_{3,S^+}$ and $b_{2,\bar L_{ij}^-}$ are, up to overall phase,
\[
 T_S(v,w)=v_1w_2-v_2 w_1-v_\lambda w_3+v_3 w_\lambda,
 \quad T_L(v,w)=v_\lambda w_2+v_2 w_\lambda-v_3 w_1-v_1 w_3 .
 \tag{3}
\]
Here the subscripts $1,2,3$ denote the corresponding $\psi$ components. The second spinor is $F_D$ for $S$ and $F_D^c$ for $L$. The right tensor uses conjugate polarizations.

Write $U,D$ for the fitted light masses in row $i$ and $\ell_i=\sqrt{d_i^2+z^2}$. The absolute values after removing the above factors are
\[
 |T_{S,i}|=\frac{y_{U_i}y_{D_i}}{\ell_i}(U+D),\qquad
 |T_{L,ii}|=\frac{y_{U_i}y_{D_i}}{d_i\ell_i}(d_i^2-UD),\qquad
 |T_{L,ij}|=\frac{y_{U_i}y_{D_j}}{\ell_i}z\quad (j\ne i).
 \tag{4}
\]
Both chiralities have these magnitudes. In particular the diagonal lepton to quark residue is $3(d_i^2-UD)^2/[d_i^2(U+D)^2]$. It exceeds three on both rows. For row one use $d_1^2>d(b-q)$ and $u<d$. For row two $d_2^2=c(c+A)-z^2>c(c+b-q)-bq$, whose square root exceeds $2(c+q)$ on the cited mass row, while $cq/d_2^2<1/2$. Small corrections cannot restore the two diagonal ratios simultaneously.

**A surviving calibrated test.** Let $\mathcal R$ be the squared vertex with pole spin factor and kinematics removed, still including the normalized gauge factors. For either chirality
\[
 \boxed{\mathcal R_{S,i}+\mathcal R_{L,ii}/3+
            2\mathcal R_{L,ij}/(3 y_{D_j}^2)=g^2}\quad(j\ne i).
\]
The identity uses $d_i^2(U+D)^2+(d_i^2-UD)^2=(d_i^2+U^2)(d_i^2+D^2)$. The factor $1/y_{D_j}^2=1+D_j/(D_j+C_{D_j})$ uses the parameters in (2). Alternatively sum the two cross poles of the same down block instead of dividing by $y_{D_j}^2$.

**A more general inclusive result.** Each tensor in (3) is a signed permutation. For a fixed unit up mass eigenstate the sum over all four down spinor poles in the specified alignment is $g^2$ for the quark channel and $3g^2 c_{ij}^2$ for the lepton channel. Only one external leg is summed. This survives arbitrary unitary mass rotations inside the full block. It requires the same gauge vertices and the indicated scalar polarizations, resolved separately at their own kinematics. These are analytic residues. They are not integrated decay rates.

## 4. A four-root bound and the geometrical projection

Let $C$ in (1) be any common complex symmetric two-by-two matrix with largest Takagi value $\nu$. Rotate $L$ by its Takagi matrix, and rotate $R$ by the conjugate matrix after aligning $K$. This is allowed for $\ell>0$ since $K K^\dagger=\ell^2 I$. For every assigned mass $m$, upper or lower,
\[
 \ell\le G_\nu(m)=\sqrt{m(m+\nu)},\qquad m_{\rm least}(\ell)=G_\nu^{-1}(\ell).
\]
The two up and two nonshared down momentum vectors obey $k_{U_1}+k_{D_1}=k_{U_2}+k_{D_2}$. The quotient metric also obeys the corresponding quadrangle inequality. Label the heaviest assigned mass of these four by $H$. Then
\[
  \ell_H\le \sum_{j\ne H}\ell_j\le\sum_{j\ne H}G_\nu(m_j)
       < G_\nu\!\left[\left(\sum_{j\ne H}\sqrt{m_j}\right)^2\right].
\]
The last step follows because $G_\nu(m)/\sqrt m$ increases strictly. For the quoted common mass row, $(\sqrt u+\sqrt d+\sqrt q)^2<c$ if $S=b$, and even $(\sqrt c+\sqrt q+\sqrt d)^2<b$ if $b$ is among the four. The lightest pole at the heaviest root is therefore strictly below $H$ regardless of how the shared $S$ mass is shifted. The inequality alone proves an unassigned same-root lower state when assignments are made to separate roots. It does not give the full duplicate count of §2.

**When a further projection cannot help.** Consider a fixed geometrical action on the principal momentum stars, with independent Chan–Paton action, preserving colour, electric charge, the two Wilson directions and the constant spinor spurion. Take the two isolated $+2/3$ stars $\{(\pm d_i,z)\}$ with distinct norms and $d_i z\ne0$. Their sums fix the $z$ axis and their differences fix the reflected axis up to sign. A stabilizer of one of the four nonshared representatives must then fix both axes pointwise. An operation reversing the reflected direction can be composed with the existing freely acting involution. An invariant section on an orbit is its stabilizer-invariant value extended by transport. A spin-independent translation phase can be included in the CP multiplicity representation.

Let $V\in\mathrm{Spin}(6)=SU(4)$ be the action on the four internal spinors of such a stabilizer. It preserves the antisymmetric matrices $\Gamma_d,\Gamma_z$ in (1) separately, by $V^t\Gamma V=\Gamma$, and preserves $C\oplus0$ by the same congruence. If $\nu$ is simple and positive its unit Takagi vector $e\in L$ transforms with a sign $\eta=\pm1$. Both $\Gamma_d^\dagger\bar e$ and $\Gamma_z^\dagger\bar e$ transform with that sign too. Their span is all of $R$ unless $e_2=\pm i e_1$ in the two-component $L$ basis. In the noncircular case the remaining spinor has the same sign since $\det V=1$. The spin action on this entire root is therefore scalar. A surviving CP eigenvector retains all four spin polarizations. The physical constant diagonal spurion on this orbifold has noncircular simple axes, including rank one.

If both Takagi values equal $\nu>0$, any stabilizer commuting with the positive spurion square preserves $L$ and $R$ separately. For $\ell>0$ any surviving heavy singular state has nonzero projections in both. The projected charged mass-squared matrix mixes these spaces through a full-rank block proportional to $\nu K$. Projecting a heavy eigenvector onto $L$ produces a surviving vector with a nonzero light component. Equivalently the stabilizer restricted to one normal two-plane preserves each axis and their mass intertwiner. When $\nu=0$ the lower bound is the original momentum obstruction, with no spectral splitting. These arguments presuppose that the geometry preserves the two axes and the spurion separately. They do not address a circular Takagi vector in a more general parity-breaking theory, extra degenerate stars, nongeometric twists, independent bundle zero modes, or a mass-dependent projection chosen after diagonalization.

## 5. The scalar response matters

A supersymmetric $W_B=B\kappa(\Phi_2,\Phi_2)/2$ gives the same tree fermion bilinear. It leaves the original commuting configuration F-flat at $\Phi_2=0$. In the charged lepton sector the chiral $\Phi_2$ couples to the transverse combination of $\Phi_1,\Phi_3$ with magnitude $\ell_L$. Its scalar masses are $f_B(\ell_L)$ and $B+f_B(\ell_L)$ with $\Phi_2$ fractions $x^2,y^2$ from §3. The real polarization and phase in each mixture follow from the complex mass matrix. There is still a light pole. A separate $A$ gaugino soft mass does not remove this mixing. Equation (4) for a prepared $b_2$ is no longer an assertion about an individual mass eigenstate. Project the entire scalar vertex including the orthogonal chiral field. In the $S^+$ sector with zero reflected momentum the physical imaginary $b_3$ is in the massive vector multiplet. This $B$ term alone leaves its tree mass at $z$.

In the actual RR route, the [Type I gauge-invariant field strength](https://arxiv.org/pdf/hep-th/0412008#page=26) contains the Yang–Mills Chern–Simons form. The term $|\widetilde F_3|^2$ contains a flux-linear contraction of $\bar F_{mnp}$ with $\operatorname{tr}(A_m[A_n,A_p])$. Expanding about commuting Wilson backgrounds can still mix two fluctuations through one background insertion. See also [Cámara–Marchesano, §2](https://arxiv.org/pdf/0906.3033#page=6). This and the flux backreaction must be checked before inferring stable transverse poles. A scalar-only lifting term cannot erase the electromagnetic weight in §2. A nonzero independent $R$ mass block is a more direct way to evade the mathematical hypothesis of §4. Its spectrum is treated separately in [the resonant branch](resonant-spectrum.md).
