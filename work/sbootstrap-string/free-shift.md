# The free order-three projection and a shortest visible generator

The starting enhanced lattice is in section 1 of [the junction calculation](junction-lattice.md). For the underlying models see [Fraiman, Graña and Núñez §3.3](https://arxiv.org/pdf/1805.11128#page=24) and [Aldazabal et al., Table 2](https://arxiv.org/pdf/hep-th/9706158#page=38). The [earlier untwisted projection](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/scalar-projection/scalar-projection.tex#L104-L159) gives the separate spacetime parities. The combined projection and charge selection below are deductions. Take no additional discrete torsion or Wilson data.

## 1. Space group and level matching

Take two hexagonal internal planes and a spectator torus. On the first two planes let the order-two and order-three rotations have twists \(v_2=(1,-1,0)/2\), \(v_3=(1,-1,0)/3\). On the second spectator circle the latter translates by one third of the covering period. The shifts on the original integral lattice are
\[
 S_2=V=(1^{15},-3)/4,\qquad
 S_3=\rho/3+\widehat w_2/3,\quad \rho=e_i-e_j\in D_9 .
\]
Here \(\widehat w_2\) is the null unit winding vector pairing to one with the unit momentum \(\widehat n_2\). The root \(\rho\) lies on the inactive nine labels. Use an ordinary symmetric torus rotation and an inner gauge phase. Both actions commute, including their supersymmetry-preserving spin lifts. The product generates a cyclic action of order six and its cube and fourth power recover the two generators. The cover lattice is even self-dual. Both \(2S_2\) and \(3S_3\) are integral. With the convention \(N(S^2-v^2)\in 2\mathbb Z\) for the corresponding cyclic generator, the tests are
\[
\begin{split}
2(S_2^2-v_2^2)&=2,\qquad 3(S_3^2-v_3^2)=0,\\
6((S_2+S_3)^2-(v_2+v_3)^2)&=2 .
\end{split}
\]
In fact \(S_2\cdot S_3=0\) and \(v_2\cdot v_3=1/3\). The orders two, three and six exhaust all nontrivial subgroups. This uses the equivalent spin lift \(v_2+v_3=(5,-5,0)/6\), differing from \((-1,1,0)/6\) by a root. There are no further shifts on the two rotated tori. These are the shift-orbifold level matching tests, cf. [Vaudrevange, Eq. (2.113) and Appendix A](https://arxiv.org/abs/0812.3503). Continuous holonomies on the common spectator are deformations of the Narain moduli. The shifts above refer to canonical lattice labels and are transported with the lattice.

Use the direct exceptional frame, \(A_1=(0,c)\), \(R_1^2=1/2\), \(A_2=(3Y,0)\), covering radius \(R_2>3\) in string units, rectangular spectator metric and zero antisymmetric tensor. The two rows are orthogonal. Take generic hexagonal areas away from extra gauge enhancement, for example large enough to exclude nonzero internal geometric winding. The earlier order-two shift has a momentum half on the first exceptional circle. Keep this component. The inactive root can be taken between two of the seven equal entries of \(c=(-1,1^7)/2\), so its image has zero exceptional winding and momentum.

## 2. Why no other sectors add light charged states

At zero right momentum on the second circle the left squared length is at least \(2R_2^2 w_2^2\). For any translated sector \(|w_2|\ge1/3\) and the bound exceeds two, the full left budget even before twisted zero-point energies. This argument also excludes nonzero integral winding. For the unshifted order-two winding sector use \(\mu=2(n-w)+\sum_S(p+V)_i\) on the first circle. The seven active entries of \(V\) sum to \(3/4\). Thus \(\mu\) is a quarter or three quarters modulo one even on half-spin weights. The first right momentum cannot vanish. These bounds leave the ordinary untwisted sector with \(w_2=0\). Untwisted left oscillators at weight one can only occupy the zero lattice weight, giving neutral currents or moduli. In the charged sector the left momentum must be a root. Extra neutral supergravity and torus fields are not counted as gauge roots.

For an original root \(p\) now written in the exceptional frame, zero right momentum on the second circle requires \(n_2=3Y\cdot p\). The translation supplies \(n_2/3\) in the order-three phase. Thus the relevant phase is \(Y\cdot p+\rho\cdot p/3\). Even vector roots require zero modulo one. Odd matter roots require one of \(\pm1/3\) from a reflected right polarization, with the opposite phase on the conjugate. On the two complex reflected planes there are two real-plane pairs of NS weights, with conjugate phases. For a fixed admissible root two right NS polarizations and the corresponding Ramond states survive. A root and its negative therefore count as one hypermultiplet weight pair.

## 3. Active spectrum

Use the order \((d,d,d,h,p,p_2,p_3,p_4)\), where \(p,p_2,p_3\) are the former \(u\) labels and \(p_4=8\). Write \(\theta=(1^8)/2,\ r=1/3\),
\[
 Y=a+t\theta,\quad
 a=(b,b,b,b+2r,b-2r,z,2b-z,-7b),\qquad t=2b-r .
\]
Take first \(1,b,z\) rationally independent. Only the three \(d\) entries have integral differences. The even four-plus half roots have phase the sum of four \(a_i\), never integral since their coefficient of \(b\) has strict sign according to whether the last slot is present. The isolated \(\theta\) has phase \(2t\). Hence the active vector algebra is \(\mathfrak{su}(3)+6\mathfrak u(1)\). Odd \(E_8\) roots up to signs are \(e_i+e_j\) and \(e_i+e_j-\theta\), with phases \(a_i+a_j\pm t\). Only the minus branch can cancel the irrational part, and then only among the first five slots or the pair \(p_2p_3\).

The useful specialization \(z=b+1/6\) keeps the answer. In sixths the first seven offsets from \(b\) are
\[
 (0,0,0,4,-4,1,-1).
\]
Only the down differences are integral. The even half roots still have slope \(\pm4\) in \(b\). On the first seven indices the odd minus phases have numerator equal to the sum of two offsets plus two, modulo six. Only numerators two and four survive. Roots involving the last slot and all plus-branch roots have a nonzero irrational coefficient. The result in both cases is

| indices of \(e_i+e_j-\theta\) | multiplicity | \(Y\cdot p\) | \(n_2\) | \(q=3Q\) |
|---|---:|---:|---:|---:|
| \(dd\) | 3 | \(1/3\) | 1 | −2 |
| \(dp\) | 3 | \(-1/3\) | −1 | −1 |
| \(hp\) | 1 | \(1/3\) | 1 | 3 |
| \(p_2p_3\) | 1 | \(1/3\) | 1 | 0 |

These are eight hypermultiplet weights, including one neutral weight, plus their conjugate states. All have \((W,N)=(0,0)\) on the first exceptional circle and \((w,n)=(1,0)\) in the original orthogonal coordinates. The sign reverses on conjugation. Indeed each has \(z_8=-1/2\) and the original gauge weight is the sum of the two indicated unit vectors. The old junction \(\delta=ddd\,h-\theta\) has phase \(4b+2r\). The odd \(dh-\theta\) has phase zero, forbidden by the order-three matter condition. Its companion \(dh\) has irrational phase. The massless junction of the unfiltered background is absent.

In the inactive algebra the shift leaves \(\mathfrak u(7)+2\mathfrak u(1)\). The odd pairs containing exactly one of \(i,j\) and one of the other seven give 14 further hypermultiplet weights. They are singlets for the visible generators considered below. A further commuting Wilson deformation in the nine-dimensional left plane proportional to \(7(e_i+e_j)-2\sum_{k\ne i,j} e_k\) has pair sums 14, 5 and −4. A generic irrational coefficient removes those 14 without charging the inactive currents. This last deformation is optional.

## 4. The quotient on winding states

The visible generator before the second Wilson deformation is \(q=(-1^3,3,0^4)\). With \(H_c=(1,1,-2)\) on down colour, \((q+H_c)/3=e_h-e_{d_3}\). This integral vector pairs to \(-1\) on \(S_2\) and zero on \(S_3\) in canonical labels. The unmodified canonical charge still obeys the full congruence, but now includes a winding-current contribution relative to the purely left active gauge charge.

For a Cartan direction \(x\) in the first \(E_8\) its local left current after the second Wilson line is represented in the undeformed lattice by
\[
 L_Y(x)=x+3(Y\cdot x)\widehat n_2 .
\]
Pairing this with a state adds \(3w_2Y\cdot x\) to \(x\cdot p\). Since \(Y\cdot q=2\), \(Y\cdot H_c=0\), the putative central identification \((L_Y(q)+H_c)/3\) pairs to \(2/3\) on \(S_3\). This is the phase which projects out the active charge-\(4/3\) gauge root \(e_h-e_{d_3}\). A pure unmodified colour-plus-electric Cartan would fail the quotient on translated sectors.

Set \(z=b+1/6\) and \(k=e_{p_2}-e_{p_3}\). It is an \(E_8\) root with \(k\cdot S_2=0\) since the two entries have equal original shift. It annihilates all eight surviving weights. The adjusted generator
\[
 q'=q+3k,\qquad Y\cdot q'=3,\qquad L_Y(q')=q'+9\widehat n_2
\]
has squared length 30. Its central combination with colour is
\[
 \frac{L_Y(q')+H_c}{3}= e_h-e_{d_3}+k+3\widehat n_2 .
\]
This integral vector pairs to \(-1,+1\) on \(S_2,S_3\), respectively. Thus every untwisted or shifted weight has \(q'+{\rm triality}=0\bmod3\). The surviving \(dp\) fundamental has \(q'=-1\), making the quotient faithful. No colour singlet carries fractional electric charge in this normalization. This is a global subgroup statement. The construction leaves other neutral vectors massless.

There is a physical test of the translation phase in the massive spectrum. In the order-three twisted sector take shifted inactive momentum \(\rho/3\), \(w_2=1/3,\ n_2=2\), and a right NS vector weight with shifted internal entries \((-2/3,-1/3)\). The twist vacuum shift is \(2/9\). Subtracting the common \(p_R^2/2\), the left and right mass conditions are
\[
 1/9+2/3+2/9-1=0,\qquad 5/18+2/9-1/2=0 .
\]
The translation, gauge and negative right phases add to \(2/3+2/9+1/9=1\). Choose a pair of nonzero order-three fixed points exchanged by inversion on a hexagonal plane. The order-two projection retains one linear combination on this orbit. The state is a colour singlet with \(L_Y(q)=2\) and \(L_Y(q')=3\). Its electric charge changes from \(2/3\) to \(1\). Untwisted integrality is also necessary at high levels. Left oscillators on the rotated planes realize every sixth root of unity for the product action. Additional neutral spacetime oscillators on either side can repair the integer level difference without changing the charge.

## 5. A restricted extremum

Fix the displayed light charges, the colour embedding and the absence of inactive or right-moving current admixtures. Every active Cartan correction \(\Delta\) commuting with colour and annihilating the displayed weights has the form
\[
 \Delta=dF+v k,\qquad F=(1^7,-3).
\]
Indeed \(\theta\cdot\Delta=2\Delta_d\), \(\Delta_h=\Delta_p=\Delta_d\), and \(\Delta_{p_2}+\Delta_{p_3}=2\Delta_d\). The eighth entry is then fixed. Integrality makes \(d,v\) rational. Since
\[
 Y\cdot F=32b-2/3,\qquad Y\cdot k=1/3,
\]
the translated-sector congruence forces \(d=0\) for irrational \(b\). The original lattice congruence requires \(v/3\in\mathbb Z\), because \(k\) is primitive. The free translation then requires \(2+v/3\in3\mathbb Z\). Thus
\[
 v=3+9m,\quad m\in\mathbb Z,\qquad
 (q+v k)^2=12+2(3+9m)^2 .
\]
The unique shortest generator in this class is \(q'\). In index-one colour normalization \({\rm tr}_{\mathbf3} T^2=1/2\), the electric direction \(Q'=q'/3\) therefore gives the maximal tree-level projected ratio
\[
 \frac{e^2}{g_3^2}=\frac{1/2}{30/9}=\frac3{20}.
\]
This extremum does not dynamically select one photon. Allowing winding currents restores the bare canonical charge, and an inactive-sector alternative \(L_Y(q)-3\rho\) cancels the centre phase by \(-\rho^2/3\) while charging the extra inactive matter. At generic rationally independent \(1,b,z\) no purely active left correction works, since \(Y\cdot k=2(z-b)\) then forces \(v=d=0\). The special relation on the Wilson parameters is a genuine extra input.

The lower bound itself survives without the irrationality assumption. For any active correction preserving these light charges and the quotient, \(\Delta/3\in E_8\) and \(q\cdot\Delta=0\). The zero correction fails on the translated sector. Hence
\[
 (q+\Delta)^2\ \ge\ 12+9\cdot2=30 .
\]
Equality requires a root in the plane spanned by \(F,k\). Since \(F^2=16,\ F\cdot k=0\), a nonzero coefficient of \(F\) of magnitude at least \(1/2\) would already give squared length at least four. Thus only \(\pm k\) occur. The translated congruence requires \(\pm2(z-b)=1/3\bmod 1\). The branches with \(z-b=\pm1/3\bmod1\) coincide with existing \(h,p\) offsets, restoring additional vectors. Keeping the displayed spectrum leaves \(z-b=\pm1/6\bmod1\), related by interchange of the two hidden labels.

## 6. A second tree measurement

The normalization of a projected current does not suffice to compute the long-distance gauge force. For \(P_{ij}=e_i+e_j-\theta\), one has \(P_{ij}\cdot P_{kl}=|\{i,j\}\cap\{k,l\}|\). Average each colour multiplet's source over its three components to remove traceless colour exchange. With common level-one coupling and kinematic factors stripped, the massless Abelian vector residue on the four rows in table order is
\[
 \begin{pmatrix}
 4/3&2/3&0&0\\
 2/3&4/3&1&0\\
 0&1&2&0\\
 0&0&0&2
 \end{pmatrix}.
\]
This matrix has rank four. For instance the selected electric generator contributes \((-2)(3)/30=-1/5\) between \(dd\) and \(hp\), but the total Abelian entry is zero. Other currents cancel this pole. These external states have zero spectator right momentum and winding, so the torus does not add a separate charge after choosing the transported orthogonal gauge directions. This test projects on vector exchange only.

In the given massless spectrum, only the \(p_2p_3\) hypermultiplet can acquire an active charged expectation value preserving the specified colour and electric direction. Its weight is orthogonal to the other three rows and every inactive weight. For this single hyper the zero-Fayet–Iliopoulos \(\mathcal N=2\) moment maps along its own direction require \(|z_+|^2-|z_-|^2=0\) and \(z_+z_-=0\), forcing both fields to vanish. Thus this spectrum gives no infinitesimal supersymmetric Higgs branch that removes the extra vector poles while preserving the designated subgroup. This statement concerns the tree gauge theory at the indicated point. It does not constrain additional axion couplings, enhancement with extra charged matter or supersymmetry breaking.
