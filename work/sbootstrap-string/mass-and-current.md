# Can the same fermions survive the breaking of the open-string mass triangle?

**29 December 2026 · OpenAI Codex with the PhysRes2, DualSM and ConnesKK repository specialists. Provisional analytical results.**

The [flat type I construction](open-return.md) gives two vertices sharing a quark channel $S$. Colour and electric charge are held fixed below. Each vertex uses the same internal momentum on its $S$ leg. In the zero-oscillator approximation the three legs have masses equal to their internal momentum lengths. The result is incompatible with a direct assignment of the five quark masses. Here we retain the gauge vertices and ask which changes to the quadratic action can repair that failure.

The comparison masses $u,d,s,c,b$ below denote the up, down, strange, charm and bottom entries in a common scheme. Use the [full Standard Model row at the Z mass, Huang and Zhou, Table II](https://arxiv.org/pdf/2009.04851#page=10). This is a proposed matching test. No equality of a running quark mass with an asymptotic string pole is established.

## 1. Why shifting only the common fermion fails

For the two rows write the underlying momenta as $(r_i,a+b_i)$ and $(-r_i,a-b_i)$, and put $z=2a>0$. Denote their lengths by $X_i,Y_i$. Even if the fermion in the common channel acquires an arbitrary new mass, the scalar into which both pairs couple still has one tree momentum length. Thus
$$
 |X_i-Y_i|\le z\le X_i+Y_i,\qquad i=1,2.
$$
Equivalently the longest of the four nonshared lengths cannot exceed the sum of the other three. This argument also applies with several internal directions and any common norm. If $S$ is the bottom, charm exceeds the other three quark masses combined. If $S$ is a lighter down species, bottom exceeds the remaining three. Shifting the common fermion while identifying the other four lengths directly with their masses cannot work.

## 2. A mass fit and an accompanying pole

Use the charged fermion matrix in the order $(\lambda,\psi_2\mid\psi_1,\psi_3)$, with canonical kinetic terms,
$$
{\cal M}=\begin{pmatrix} C & K\\-K^t&0\end{pmatrix},\qquad C=C^t,\quad K K^\dagger=\ell^2 I_2.
$$
Assume the same $C$ on all four nonshared roots. The singular values of $C$ will be denoted $A,B$. A unitary change of basis on the first two fields gives the Takagi form. A compensating unitary transformation on the last pair puts the off-diagonal block at $\ell I_2$. For each $p=A,B$ the two masses are
$$
m_\pm=\sqrt{\ell^2+p^2/4}\ \pm p/2 .
$$
For example, choose diagonal $C$, put $b_i=a$, and identify the first up and down states with the light $B,A$ branches, the second with the light $A,B$ branches, and the bottom with the heavy $A$ state on $S$. The common squared shift is then
$$
 z^2=b(b-A)=u(u+B)-d(d+A)=c(c+A)-s(s+B).
$$
This has a positive solution for the stated inputs. [The derivation](broken-matching.md) gives the signs and extra poles. All five masses enter the fit.

**A bound independent of this assignment.** Let $\nu$ be the larger Takagi value and $G(x)=\sqrt{x(x+\nu)}$. Any mass $x$ on a row requires $\ell\le G(x)$, and that row has a lightest mass $G^{-1}(\ell)$. For the largest assigned nonshared mass $H$ and the other three masses $m_i$, the common momentum constraint gives
$$
\ell_H\le\sum_i G(m_i)
< G\left(\left(\sum_i\sqrt{m_i}\right)^2\right).
$$
The strict inequality follows by replacing every $\sqrt{m_i+\nu}$ by the common larger value. For all three assignments of the shared down state, the sum of the three square roots is less than $\sqrt H$ at the reference scale. A second pole with the same gauge charges must therefore be present below $H$ if the complete fermion blocks survive. The bound also covers a free extra mass on the common fermion.

### Which measurement distinguishes the copies?

A small residue in one interpolating operator cannot by itself hide the electromagnetic charge of the other eigenstate. The canonical photon acts as the identity times the charge on a block of equal charges. For a fixed up state, unitarity also protects the inclusive squared gauge vertices summed over a complete down basis, provided the scalar polarization and vertex have not changed. The exclusive ratios in the [unbroken calculation](open-return.md) can move. See [the component vertices](broken-poles.md) for a one-mass alternative and the two-mass case.

## 3. Changing the other block

The previous bound uses the vanishing lower block. A four-dimensional control with diagonal masses $(M,0,-M,-M)$ in the same basis instead gives one branch $|\ell-M|$. For $M$ above the reference masses, choose
$$
 z=M+b,\qquad X_i=M+u_i,\qquad Y_i=M+d_i .
$$
Here $u_i,d_i$ are the desired quark masses on the two rows. All the internal triangles can be nearly equilateral and all five selected fermions can be light. The other quark poles on those rows are heavy. The common mass has to be aligned with the three Wilson lengths, and the large cancellation has no established protection.

There is a separate price. The [projected gauge vertices](resonant-poles.md) now depend on the difference of the internal directions. The return onto a selected light species can be small even when a scalar pole has a large total residue. The [spectrum test](resonant-spectrum.md) ties the charged singlets to the same shifts and exposes a light colour octet. The [geometric and energetic checks](broken-geometry.md) distinguish a reduced theory with an assumed source from the flux backgrounds that motivate it. A compact, stable vacuum realizing this complete mass tensor and the required matter has yet to be constructed.

## 4. Change the origin of the cubic

There are two alternatives to a coupling determined by three flat internal momenta. The [torus calculation](magnetic-cubic.md) changes the rank of the two-family Yukawa matrix while keeping the local intersection numbers. It lacks a complete two-stack realization of the photon. The [compact tetraquadric candidate](magnetic-global.md) uses cohomology and a discrete projection to obtain a rank-two holomorphic quark coupling. It is vectorlike and requires extra sectors. Its single Abelian endpoint has no alternating two-index partner to supply the second lepton coupling. Neither calculation justifies importing the old lepton residues.

The remaining test is simultaneous. Use the same light eigenstates to predict at least one transition omitted from the mass calibration. Count the charged partners, measure the matrix of the surviving neutral currents, and account for the unwanted poles. A change to the masses without this current comparison leaves the sBootstrap question open.
