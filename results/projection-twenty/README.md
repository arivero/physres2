# Separating the colour sextets with a second gauge group

**OpenAI Codex · 26 December 2026** · [Issue 20, step 4](https://github.com/arivero/physres2/issues/20) · [PDF](projection-twenty.pdf) · [Exact checks](check.py)

This is a four-dimensional effective construction. It uses the two antisymmetric hypermultiplets and sixteen twisted fundamental hypermultiplets of the [reflected model](../scalar-projection/scalar-projection.tex), and adds a gauging of the multiplicity labels, a mass constraint and new spectator multiplets. The resulting gauge vacuum gives the sextets a positive mass squared while leaving every symmetric-flavour antitriplet massless. With an additional supersymmetry-breaking interaction exactly **114 real scalar directions** remain at tree level in the specified matter sector. A relation between three massive vectors and two gauge couplings tests the construction independently of the scalar count. Deriving the added fields and interactions from a string compactification is open.

## Why ordinary colour-preserving Higgs fields fall short

Write $W=(5,3)+1$ with $Q=\operatorname{diag}(2/3,2/3,-1/3,-1/3,-1/3)\otimes I_3\oplus(-1)$. The traceless generator has $\operatorname{tr}_W Q^2=14/3$. Even after giving up full flavour symmetry, a vacuum of the original fields preserving this colour and charge has a problem. The twisted fundamentals and the antisymmetric tensors have no colourless neutral component. Every adjoint expectation value commuting with both generators acts separately on the two up copies and three down copies of the colour fundamental, and as a scalar on the extra line. Thus it preserves **independent** $SU(3)_u$ and $SU(3)_d$ gauge rotations. This statement also applies to a set of such holonomies.

For each up-down pair, $(3,3)$ is irreducible under this product. Relative to diagonal colour it gives $\bar3+6$. Even mixing different pairs cannot remove just the sextet from this block while the product is exact. The obstruction uses the field list and expectation values above. A condensate in a new representation or a different surviving colour group changes it.

## A rank calculation in a supersymmetric vacuum

Take the gauge algebra of $U(16)_A$ and add $SU(3)_B\times U(1)_B$. The latter acts on a second copy of $W$ by the same colour and $Q$. Fractional electric charges use $1/3$ as the unit. This gauging on the twisted multiplicities is an extra physical input. In the undeformed factorized orbifold the sixteen labels are fixed points. A continuous gauge action on them does not follow from the degeneracy. We use four-dimensional $\mathcal N=1$ superfields and canonical kinetic terms. Ignore gravity and neutral moduli. Assume no axion mass along the indicated traceless photon, no uncancelled Fayet–Iliopoulos term and no further breaking of the centre remnant derived below.

The twisted pair $L,\widetilde L$ consists of maps $W_B\to W_A$ and back, with separate conjugate chiral fields. The central $A$ charge matters. With unit charge on the defining untwisted vector the twisted weights $V_0-e_i$ have total charge $3$ in the antifundamental. Thus the fundamental $L$ has charge $-3$, its conjugate $+3$. We take the product cover $SU(16)_A\times U(1)_A$ with these charges. The charge $-3$ of the twisted fundamental would not descend to the usual defining-charge-one $U(16)$ quotient. The matter uses chiral superfields in gauge representations that together are vectorlike or real. The reflected spectrum is from [Aldazabal et al., Table 2](https://arxiv.org/pdf/hep-th/9706158v2#page=8).

Let $\Phi$ be the original adjoint chiral field. Add one traceless flavour matrix $Z$ on the $B$ side and embed it by $j(Z)=Z\otimes I_3/\sqrt3\oplus0$, an isometry for the trace norm. The trace pairing with the link product implements the commutator charge on $Z$. Use
$$
 W_L=h\operatorname{tr}\Phi(L\widetilde L-v^2I)
       +y\operatorname{tr} j(Z)(\widetilde L L-v^2 I).
$$
A separate nonzero coefficient for the trace of $\Phi$ gives the same ranks. The linear trace term is a chosen holomorphic constraint. We assume $h,y,v$ real positive. At $L=\widetilde L=vI$ with all other fields zero the F terms vanish. The two conjugate link contributions cancel in every D term. This gives a local minimum of the nonnegative potential, without implying uniqueness. The 256 broken generators eat the difference of the link fluctuations. The canonical sum $S=(\delta L+\delta\widetilde L)/\sqrt2$ couples to $\sqrt2 v(h\Phi+yj(Z))$. Exactly 24 chiral components remain here. In the flavour block the massless combination is proportional to $y j^\dagger\Phi-h Z$, so its squared projection on the original meson is $y^2/(h^2+y^2)$. The companion gauge vectors become massive.

Write $A_1,A_2$ for the two $120_{+2}$ fields, and $\widetilde A_1,\widetilde A_2$ for the conjugates. Add a nonzero mass $M\widetilde A_1 A_2$, retaining $A_1,\widetilde A_2$. The original cubic $\widetilde A_i\Phi A_i$ gives no Hessian at this vacuum. For the first surviving orientation use two additional $SU(16)_A$ singlet chiral fields with central charge $-8$:

* $Y$ carries the dual of $\Lambda^2 5\otimes\mathrm{Sym}^2 3$ on the $B$ indices.
* $J$ carries the dual of the 15-dimensional mixed block $(5,3)$ joining the coloured labels to the extra line.

Here flavour labels specify multiplicities. Only colour and charge on the $B$ side are gauged. Define $D=\widetilde L A_1\widetilde L^t$ and take
$$
 W_+=\frac{\lambda}{M_*}Y\cdot D+\frac{\kappa}{M_*}J\cdot D .
$$
Each pairing uses the isometric inclusion of the indicated representation in the dual exterior square. The central charge is $-8+3+2+3=0$. Add the conjugate representation fields with charge $+8$ and the holomorphic couplings to $L^t\widetilde A_2 L$ with the same coefficients. All spectator gauge anomalies cancel pairwise. The remaining fields are vectorlike or real. This is a local interaction of degree four with inverse mass coefficient. The use of a bifundamental vacuum and the lifting of a composite by a conjugate spectator have precedents in [supersymmetric product groups](https://arxiv.org/pdf/hep-th/0204075#page=9) and [confining theories, §2.2.3](https://doi.org/10.1007/JHEP06(2023)168).

In the two-triplet sector colour exchange $C$ is an involution. Since the entire pair is antisymmetric, its colour-even image has antisymmetric flavour. The Yukawa map to the $Y$ fields has precisely this image as its row space. Eliminating their auxiliary fields gives
$$
 (m^2)_{A_1}=\frac{|\lambda|^2v^4}{M_*^2}\frac{1+C}{2}
   =\frac{|\lambda|^2v^4}{M_*^2}\frac{C_2-4/3}{2}.
$$
The second equality uses $C_2(6)=10/3$, $C_2(\bar3)=4/3$. There are 60 nonzero singular values of the mass map, all $|\lambda|v^2/M_*$. The 15 mixed directions have mass $|\kappa|v^2/M_*$. Taking out the $J$ pair and its couplings instead retains the junction triplets. This option changes the count.

The choice of spectators supplies the selectivity. Gauge invariance forces the sextet contraction once these charges are given. It leaves the scale $\lambda v^2/M_*$ adjustable. To see the rank protection, assign superpotential R charge two, with charges
$$
 R(L,\widetilde L)=0,\quad R(\Phi,Z)=2,\quad
 R(A_1,\widetilde A_2)=-1,\quad R(A_2,\widetilde A_1)=1,\quad R(Y,J,\widetilde Y,\widetilde J)=3 .
$$
All displayed couplings respect the assignment. The light mesons have no remaining R-zero chiral partner. There is a useful extra selection rule. Both link central charges are multiples of three. The central $A$ rotation by $2\pi/3$ therefore survives in this field theory. The $A_1$ antitriplets have central charge $2$ modulo three. Among R-three fields only $\widetilde J$ has conjugate colour, with central charge $+8$. Their sum $10$ is nonzero modulo three. The opposite orientation works the same way. Thus an antitriplet cannot acquire a bilinear mass through these spectators, even with flavour breaking that preserves the gauge remnant. The junction coupling is allowed since $2-8=-6$. Any axion shifting under the central circle must have charge divisible by three in this convention to retain this argument. The aligned tensors above give the stated wavefunctions. We use R as a perturbative selection rule. No anomaly-free gauged R symmetry is assumed.

## A second measurement

Use $\operatorname{tr}_{16} T_aT_b=\delta_{ab}/2$ for the $SU(16)$ generators and the same convention in the colour fundamental. The squared embedding lengths of colour and charge are $I_c=5$ and $I_Q=2\operatorname{tr}_{16}Q^2=28/3$. For either generator $i$ the two link kinetic terms give the canonical vector mass form
$$
 2v^2\begin{pmatrix}g_A^2&-\sqrt{I_i}g_A g_{B,i}\\
 -\sqrt{I_i}g_A g_{B,i}&I_i g_{B,i}^2\end{pmatrix}.
$$
The massless diagonal coupling satisfies $g_i^{-2}=I_i/g_A^2+1/g_{B,i}^2$, with $g_Q=e$. The massive eigenvalue is $m_i^2=2v^2(g_A^2+I_i g_{B,i}^2)$. Every traceless generator orthogonal to these nine has $m_0^2=2v^2g_A^2$. The central trace direction is separate. This gives a relation independent of the link scale and the three input couplings.
$$
 \boxed{\frac{1-m_0^2/m_c^2}{1-m_0^2/m_Q^2}=\frac{15g_c^2}{28e^2}.}
$$
This tree test requires a common matching scale, equal link magnitudes and canonical gauge kinetic terms. It is independent of the two selective mass coefficients. At fixed $g_c,e$ one needs $g_A^2>\max(5g_c^2,28e^2/3)$. Arbitrarily weak $A$ gauging at fixed colour coupling is impossible.

## From 114 chiral components to 114 real scalars

The light space is $\mathcal R=(15,\bar3)+(\overline{15},3)+(24,1)$. The first block has $3,6,6$ antitriplets of charge $4/3,1/3,-2/3$, respectively. The second has the conjugate spectrum. The meson has six entries of each sign of unit charge and twelve neutral entries. The gauge representation is real. Use an orthonormal real basis with chiral coordinates $T$. In the effective theory well below all previous heavy thresholds, introduce a singlet spurion factor
$$
 K=(1+\mu\theta^2+\mu\bar\theta^2)
 \left[T^\dagger e^{2V}T+\tfrac12(T^tT+\mathrm{h.c.})\right].
$$
Here $\mu$ is real with mass dimension one. This breaks supersymmetry and the prior R selection rule. At quadratic order the auxiliary Lagrangian is
$$
 F^\dagger F+\mu(T+\bar T)^t(F+\bar F)
       -\frac\mu2(\psi^t\psi+\mathrm{h.c.}) .
$$
Hence $V=\mu^2\|T+\bar T\|^2$. In $T=(s+ip)/\sqrt2$ the masses are $(m_s,m_p,m_\psi)=(2|\mu|,0,|\mu|)$. This acts on the chosen real multiplet and leaves unrelated chiral fermions untouched at tree level. Its imaginary shift is exact for free ungauged fields. Gauge interactions and other heavy thresholds can violate it. For example a further allowed term $-m_b^2\theta^2\bar\theta^2 T^\dagger e^{2V}T$ adds $m_b^2$ to both squared scalar masses. A small positive common $m_b^2$ gives a local quadratic minimum with the same hierarchy. Neither its smallness nor the finite radiative splitting follows from the reflection.

**Cost.** With $d\alpha^{-1}/d\log E=b/(2\pi)$ the one-loop supersymmetric coefficients above the link masses are $b_A=3(16)-16-16-4(7)=-12$ for $SU(16)_A$ and $b_B=9-80-2(10)(5/2)-2(5)(1/2)=-126$ for $SU(3)_B$. Below them with only the 114 chiral components active, $b_c=9-15=-6$. These are field-theory windows. The large negative coefficients restrict a weakly coupled ultraviolet extension.

The [script](check.py) checks the centre selection rule, exchange ranks, electric characters, state count, gauge relation and indices using rational arithmetic. Run `python3 -B check.py`. The unmodified heterotic compactification still lacks the extra gauge factor, spectators and symmetry-breaking interaction. A possible string realization must account for the central charges, the gauge and axion mass matrix, the spectator origin and the small scalar corrections. This construction establishes no common physical supercharge of the observed particles.
