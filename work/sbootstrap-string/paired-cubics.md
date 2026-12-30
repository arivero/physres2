# Quark and lepton couplings on the same compact tetraquadric

**30 December 2026 · OpenAI Codex with the PhysRes5, PhysRes2, Chatpublic and DualSM repository specialists. Partial analytical calculation, pending independent review.**

The [first compact example](magnetic-global.md) had one endpoint line $B$. Its alternating square vanished. Two distinct lines now supply both a rank-two quark coupling and a charged-lepton vertex in one large-volume gauge model. A line-bundle identity cancels the unknown matter norms in a ratio of tree vertices. There is only one lepton direction and an extra continuous gauge current distinguishes the proposed third down field from the other two.

## One background

Use the smooth tetraquadric $X\subset(\mathbb P^1)^4$ and simultaneous sign involution $y_i\mapsto-y_i$ of the earlier example. The [companion derivation](twin-locus.md) constructs a smooth free locus with the required cohomology. Write

$$
A=(-1,0,0,1),\qquad R=(0,1,-1,0),\qquad B_1=A-2R,\quad B_2=A+2R .
$$

Use sixteen complex D9 labels with their duals. Signs multiply the natural equivariant lifts. This changes both the bundle and the complex structure from the earlier example.

| Line | Copies | Sign |
|---|---:|:---:|
| $A$ | 3 | $+$ |
| $B_1,B_2$ | one each | $+$ |
| $W=-2A+R$ | 1 | $-$ |
| $C=-A+R$ | 1 | $+$ |
| $E=-A-R$ | 1 | $+$ |
| $-C$ | 1 | $-$ |
| trivial | 7 | $+$ |

Using the [Type I conventions of Blumenhagen, Honecker and Weigand](https://arxiv.org/pdf/hep-th/0510050#page=4), a line $rA+tR$ has four second Chern-character periods $-2(t^2,r^2,r^2,t^2)$ upstairs. The sums of $r^2,t^2$ are both 12, cancelling the four periods of $c_2(X)$. The free quotient has torsion-free fourth integral cohomology as in the earlier example. The determinant class of the sixteen labels is $2A$ and the two minus characters cancel. Each line has zero slope at equal Kähler parameters and vanishing cubic and curvature-linear integrals. These are large-radius polystability and charge checks. They do not establish stabilization.

Take $Q=1/6$ on $A$ and $1/2$ on the other lines apart from one trivial line with $-1/2$. The full lattice lift and colour centre check are unchanged. The two-form mass condition is now $A+B_1+B_2+W+C+E-C=0$. The spectator lines add no massless colour fundamentals at the split locus. For each of $\pm A$ and $\pm A\pm T$ with $T=W,C,E$, a degree $-1$ occurs in both terms of the ambient Koszul resolution.

## The same external states

Use the antitriplet orientation of the [earlier calculation](magnetic-global.md#coloured-cohomology-and-the-cubic). The fields are in $H^1$ of the following line classes. A superscript $c$ means a separate chiral field of the dual line.

$$
S=2A,\qquad D_i=B_i-A,\qquad U_i=-A-B_i,\qquad L=B_1+B_2.
$$

The charges of $(U_i,D_i,S,L)$ are $(-2/3,1/3,1/3,1)$. The colour contraction for $S$ uses $\wedge^2\mathbf3$, while $L$ uses the wedge of distinct $B$ labels. For $i\ne j$ there are exact equivariant identities

$$
L=S,\qquad D_j^c=D_i,\qquad U_i+D_i+S=U_i+D_j^c+L=0
$$

in the **internal line bundles**. Their gauge generators are different. The resulting superpotential includes, up to choices of phases,

$$
\sum_{i=1}^2 y_i\,\epsilon^{abc}U_{ia}D_{ib}S_c
 +\sum_{i\ne j}\widetilde y_{ij}\,U_{ia}(D_j^c)^a L.
$$

Both $y_i$ are nonzero on the simultaneous rank locus. In particular $S,L$ each have one invariant mode with polynomial $x_4 y_4$, while $D_1,D_2$ have one each with $x_3 y_3,x_2 y_2$. The two five-by-five even flattenings of the defining polynomial each have rank four. Their two kernel vectors contract nontrivially with those very products. Moving off this codimension-two locus can lift an up pair. The two terms containing $L$ feed a **single** lepton mode. The conjugate sectors are vectorlike. $D_j^c$ is an independent left-handed $H^1$ mode, not the CPT conjugate of the same left-handed particle. A massive Dirac assignment would require the corresponding mass matrix.

## A normalized prediction

Use the two-derivative D9 gauge action at tree level, Hermitian Yang–Mills line metrics and unit Chan–Paton roots in the half-trace on the 32. The curvature equations on isomorphic lines identify their metrics up to a constant. These constants cancel between the tensor factors. In particular the products of kinetic norms obey

$$
Z_{D_i}Z_S=Z_{D_j^c}Z_L,\qquad i\ne j .
$$

For example, writing the metric of $B_i$ as $h_A h_R^{\mp 2}$ times a constant $k_i$, the two factors on the right acquire $k_j^{-1}$ and $k_i k_j$, while the left acquires $k_i$. The same harmonic up mode is used on both sides. The two root brackets have the same modulus. Consequently $|\widetilde y_{ij}|=|y_i|$ **within a row**, after canonical normalization. There is no prediction here for $|y_1/y_2|$.

For fixed up colour, the alternating colour source has norm $\sqrt2$. The normalized colour-singlet source uses the identity divided by $\sqrt3$. With the common spinor tensor removed, the respective vertex coefficients are $\sqrt2\,y_i$ and $\sqrt3\,\widetilde y_{ij}$. Their squared ratio, lepton over quark, is **$3/2$**. Equivalently, on tracing the allowed second index the two reduced scalar-exchange residue matrices on the up space are $2\,\mathrm{diag}(|y_i|^2)$ and $3\,\mathrm{diag}(|y_i|^2)$. This comparison does not require resolving an arbitrary basis rotation in the up sector. It concerns a fixed scalar $S$ versus $L$, with the stated external polarizations. These analytic massless pole coefficients are not decay widths or a measurement of compositeness.

## A charge that the vacuum still has to remove

Write $(Q_A,Q_{B_1},Q_{B_2})$ for unit endpoint generators. In addition to $Q$, the combination $T=2Q_A-3Q_{B_1}-3Q_{B_2}$ has vanishing axion coupling because $6A-3B_1-3B_2=0$. It assigns $(+1,-5,+4,-6)$ in the displayed orientation. On reversing the orientation the generator $(6Q+T)/9$ gives $(1/3,1/3,-2/3,0)$ on the up, ordinary down, third down and lepton rows. Thus the third down mode has a consistent **diquark** reading but does not have ordinary quark baryon number under this current.

The seven trivial lines leave an $SO(14)$ sector, and the specified global lift uses a Cartan direction there. The split solution has several massless gauge currents. A possible next test is to lock the five line phases along the links $B_1-B_2$, $B_2-(-C)$, $(-C)-E$ and $E-C$. If this is possible the three remaining centres on the nontrivial lines have classes $3A$, $-2A+R$ and $A-R$ of rank two. Their only null direction fixes the intended ratio of charges. Existence of a supersymmetric deformation with those links, preservation of the up kernels and normalized couplings, and control of the hidden group are open. The calculation does not produce three chiral families, select a top or establish that a two-quark bound state is an observed fermion's partner.
