# A signed exceptional lift of the freely translated four-singlet model

The starting gauge and scalar matrices are those of [four-h-geometry](four-h-geometry.md). The [Type I construction](odd-type-i.md) uses a supersymmetric freely acting orientifold. The following is a perturbative heterotic construction with the same marked gauge-root vertices. It uses the [integral circle map](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/scalar-projection/scalar-projection.tex#L176-L220) with a new ordering, a different gauge involution and a translated second circle.

## 1. The source theory and both global tests

Reflect four real internal coordinates. On the first spectator circle take \(R_1^2=3\) in string units and zero Wilson line. Translate the second spectator by half a covering period. The gauge-lattice shift \(V\) equals \(1/2\) on the three \(u_c\), the two \(h_{i-}\) and five inert labels, and zero on \(d_c,h_{i+}\) and the remaining inert label. Write
\[
 S=V+\widehat w_2/2,\qquad v=(1,-1,0)/2 .
\]
Here \(\widehat w_2\) is the null unit winding vector pairing to one with the unit momentum \(\widehat n_2\). The lattice is \(D_{16}^+\oplus U_1\oplus U_2\), with the geometric reflected lattice understood. We have \(2V=(1^{10},0^6)\in D_{16}\) up to ordering, \(S^2=5/2\), and \(2(S^2-v^2)=4\). The order-two action obeys the shift-orbifold level matching condition. On the untwisted shortest gauge spinor weights the lift has order two. In particular its phase on \((1/2)^{16}\) is \(-1\). This choice matters beyond the adjoint.

Let \(q=3Q\) have entries \(1/2\) on the six coloured labels and \(3/2\) on all ten others. Put \(H_c=(1,1,-2)\) on both coloured triples and zero elsewhere. Then \(q\in D_{16}^+\) since its coordinate sum is 18. The central combination \(C=(q+H_c)/3\) has entries \((1/2,1/2,-1/2)\) on each triple and \(1/2\) everywhere else. Its sum is six. The pairings are \(q\cdot S=6,\ C\cdot S=2\). The colour–electric quotient therefore holds on all canonical lattice weights and their shifted coset. A triplet of \(q=-1\) makes the subgroup faithful.

One must specify what is meant by the electric direction after turning on the second Wilson line. Let \(B\) denote dimensionless **covering-circle** holonomies, equal to \(a_0\) on the six coloured planes, \(b_i\) on each pair \(h_{i\pm}\), and \(s_j\) on the six inert labels. A dimensionful mass parameter is converted to these units using the covering radius. If quotient-circle holonomies are used instead, \(B\) is twice the quotient row. The canonically labelled charge retains the quotient, with a possible winding-current admixture. The purely local left direction has lattice representative \(q_L=q+(q\cdot B)\widehat n_2\), since a state of winding \(w_2\) has gauge momentum \(p+w_2 B\). The colour Cartan is orthogonal to \(B\). Thus the local centre \(C_L\) tests to \(2+q\cdot B/6\) on \(S\). The condition \(q\cdot B\in6\mathbb Z\) suffices on the full lattice and shifted sectors, and is necessary for this local congruence. Explicitly
\[
 q\cdot B=3a_0+3(b_1+b_2)+\tfrac32\sum_j s_j .
\]
At \(b_i=a_0\), choose generic inert entries summing to \(-6a_0\) for a purely left \(q\). Avoid forcing every \(s_j=-a_0\), which can cancel holonomies on unwanted sum roots. If the inert entries instead vanish and the common angle is small and nonzero, the canonical charge and the local left one differ on winding states. All the target vertices below have \(w_2=0\).

## 2. First spectator and the exceptional basis

Choose the first octet in the order
\[
 (u_1,d_1,h_{1-},h_{1+};u_2,d_2,h_{2-},h_{2+})
\]
and the second as \((u_3,d_3,\text{six inert})\). Let \(a=e_{u_1}-e_{u_3}\), \(b=(1^4,(-1)^4,0^8)\). The scalar \(a_0\) is independent of the map vector \(a\). For original first-circle winding and momentum \((W,N)\), define
\[
\begin{split}
 F(p)&=(w,n,\lambda)=(b\cdot p,-(a+b)\cdot p,p+(b\cdot p)a),\\
 u_0&=(-2,2,-2a),\qquad t_0=(2,-3,2a+b/2),\\
 L(W,N,p)&=F(p)+Nu_0+Wt_0 .
\end{split}
\]
The two block sums of \(p\) have parity \(b\cdot p\bmod2\). Reversing four signs preserves parity also for half-integers. Thus \(\lambda\in E_8\oplus E_8\). The identities \(a^2=2,\ b^2=8,\ a\cdot b=1\) give \(2wn+\lambda^2=p^2\) on \(F\), and \(u_0,t_0\) are null, pair to one, and are orthogonal to this image. Unimodularity gives an integral isometry onto the target lattice. The other coordinates are unchanged.

Set \(A_E=-a-b/16,\ R_E^2=3/64\). Direct substitution gives
\[
 8\left(n-A_E\cdot\lambda-\frac98 w\right)=N-3W .
\]
The oriented right momentum is therefore unchanged after division by \(\sqrt2 R_E\) on the left functional and \(\sqrt2 R_1\) on the right. The map has no right chirality reversal. A change to a zero exceptional Wilson line would change the masses.

The vectors \(q,V,B\) annihilate \(a,b\), hence map to \((0,0,q),(0,0,V),(0,0,B)\) by linear extension. The two exceptional blocks contain four and six negative planes. The first-circle shift is absent from the transported orbifold generator. In contrast \(F(H_c)=(0,-3,H_c)\) and \(F(C)=(0,-1,C)\). The colour centre carries one unit of signed exceptional momentum. Discarding that entry would fail to transport the full marked charge.

## 3. The odd connection and the conjugated reflection

Before diagonalization \(T\) is a sum of the three Hermitian differences connecting \(u_c,d_c\) with coefficient \(m\), and the two connecting \(h_{i-},h_{i+}\) with coefficient \(k_i\). All five commute. Every root in this real current has zero exceptional winding. The ordered roots \(e_{u_c}-e_{d_c}\) have \(n=(-1,0,1)\) and the singlet differences have \(n=0\). The right-momentum test in section 2 proves that these are massless before the reflected deformation. Their opposite momenta cannot be dropped from the two Hermitian currents.

Rotate the five pairs in the covering theory, carrying the parity with them. Use the label \(d_c\) for the eigenstate \(c_+\), \(u_c\) for \(c_-\), and analogously use \(h_{i+},h_{i-}\) for the two singlet eigenstates. The Cartan row \(G\) has entries \(+m,-m\) and \(+k_i,-k_i\) in these pairs. It annihilates \(a,b,B,q,H_c\), so its image is \((0,0,G)\). The real Wilson deformation is exactly marginal in the toroidal covering CFT. The reflected coordinate and the gauge direction are both odd, and the boost mixing them commutes with the full conjugated action. This gives the deformed orbifold. It does not by itself establish loop stabilization.

Write \(R\) for the permutation of the five eigenstate pairs on the charge lattice. The inert signs act by phases. In this basis \(Rb=b,\ RG=-G\), but \(Ra\ne a\). Define \(\Delta=Ra-a\). In exceptional coordinates the transported lattice action is
\[
 LRL^{-1}(w,n,\lambda)=
 (w,n-\Delta\cdot\lambda-2w,\ R\lambda-w\Delta).
\]
Indeed \(\lambda=p+wa+Wb/2\) in the full map, and \(\Delta\cdot a=-2,\ \Delta\cdot b=0,\ \Delta^2=4\). This is a permutation accompanied by an integral Wilson-line change. It preserves the oriented right momentum. The action must also carry the original order-two lift on state phases and the spectator-2 translation. Acting only by the bare permutation on the exceptional gauge weights would lose part of the momentum assignment.

## 4. Partner weights and an interaction check

Write \(\beta_c=(1,-1,0)_c\), \(\sigma_i=(1,-1)_i\), and \(\nu_c=(1,0,-1)_c\). These are respectively \(b\) on a coloured pair, \(b\) on a singlet pair and \(a\) on \(u_c\). Use \(P_{ij}=e_i+e_j\) and \(H_{ij}=e_i-e_j\) for the corresponding weights in the diagonal basis. For every entry in this table the original first circle has \(W=N=0\). The exceptional gauge weight is \(\lambda=p+wa\) and \(n=-w-a\cdot p\).

| State | \(p\) | \(w\) | \(n\) |
|---|---|---:|---:|
| \(U_i^c\) | \(P_{d_c,h_{i-}}\) | \(\beta_c+\sigma_i\) | \(-w\) |
| \(D_i^c\) | \(H_{u_c,h_{i-}}\) | \(\beta_c-\sigma_i\) | \(-w-\nu_c\) |
| \(S_c\) | \(-P_{d_j,u_k}\), distinct \(j,k,c\) | \(\beta_c\) | \(-w+\nu_k\) |
| \(L_{ij}\) | \(P_{h_{i-},h_{j+}}\) | \(\sigma_i+\sigma_j\) | \(-w\) |
| \(N_{ij}\), \(i\ne j\) | \(H_{h_{i-},h_{j-}}\) | \(\sigma_i-\sigma_j\) | \(-w\) |

The two off-diagonal neutral-state windings are \(2,-2\). The diagonal neutral Cartans have no lattice momentum. The lepton windings \(L_{11},L_{22},L_{12}\) are \(2,-2,0\). For example \(U_1^1\) gives \((w,n)=(2,-2)\) and squared exceptional gauge weight ten. The circle contributes minus eight, restoring squared length two. An exceptional gauge-root truncation at zero winding would discard this state. These winding labels depend on the chosen first-circle frame.

For distinct colours \(j,k,c\), the three incoming weights of \(U_i^j,D_i^k,S_c\) sum to zero. The exceptional winding sum is \(\beta_j+\beta_k+\beta_c=0\), the signed momenta also cancel, and hence so do all gauge components. The same holds for the reflected image. In root units the left vertex is fixed by
\[
 [H_{u_k,h_{i-}},P_{d_j,h_{i-}}]=P_{d_j,u_k}
\]
in the exterior matrix convention. Its magnitude is one. Reflection projection has to combine the two amplitudes with the internal NS or Ramond phase. The lift preserves their relative phase, even when the image momenta are different.

## 5. Cocycles, right movers and the scope of the comparison

Use ordered integral bases of the source and exceptional lattices. On \(D_d^+\), \(d=8,16\), take \((1^d)/2,\alpha_2,\ldots,\alpha_d\) with \(\alpha_j=e_j-e_{j+1}\) for \(j<d\), \(\alpha_d=e_{d-1}+e_d\). Order each circle by winding then momentum. If \(K\) is the lower triangle of its Gram matrix with half diagonal, take \(\epsilon(x,y)=(-1)^{x^tKy}\) in basis coordinates, giving \((-1)^{nw'}\) on the first target circle. For \(M\) the matrix of \(L\) define
\[
 D=M^tK_E M-K_D,\qquad
 \eta(x)=(-1)^{\sum_{j<k}D_{jk}x_jx_k}.
\]
The two symmetric sums of the forms agree, so \(D\) is antisymmetric with zero diagonal and
\[
 \eta(x+y)/[\eta(x)\eta(y)]=\epsilon_E(Mx,My)/\epsilon_D(x,y).
\]
Thus \(V_x\mapsto\eta(x)V'_{Mx}\) is an explicit current lift. One can equivalently pull the entire target cocycle back from the given source convention, including the exterior matrix phases. If the source parity acts with coefficient \(r(x)\) on a lattice vertex and permutes \(x\) to \(Rx\), its target coefficient is \(r(x)\eta(Rx)/\eta(x)\). This is why a change to individual lattice signs cannot alter a pole eigenvalue. The pre-rotation shift and the cover rotation fix the spinor lift, which should not be inferred solely from the permutation on vector labels.

The first-circle isometry preserves the right momentum including orientation. The spectator-2 and reflected contributions to the right momentum are unchanged because \(B,G\) are transported unchanged and orthogonal to the first-circle Wilson row. For zero original winding the internal covariant momenta are, up to common conventions, \(G\cdot p\) and \(B\cdot p\) in the two corresponding radius units. The reflection reverses the former and preserves the latter. In particular at equal active spectator entries the \(U,D,S\) contributions in momentum units are \(2a_0,0,-2a_0\) after dividing the dimensionless covering entry by its radius. The \(G\) contributions are \(m-k_i,-(m-k_i),0\) for this ordering. The physical masses, spin polarizations, GSO projection and chiral spinor contractions on this branch transport without any further chirality flip. The half translation contributes \((-1)^{n_2}\) in canonical momentum labels. On \(n_2=0\) one keeps the NS and Ramond combinations of opposite or equal parity prescribed by the source right oscillator. Replacing the complete reflected pair by a single winding weight would generally give the wrong vertex.

The original unshifted first circle has no additional massless length-two states beyond \(F(D_{16})\) at the marked radius. In particular \(p_R=0\) would require \(N=3W\) with circle norm \(6W^2\). The freely translated twisted sector has \(w_2\in\mathbb Z+1/2\). At zero right momentum the left squared norm is at least \(2R_2^2w_2^2\), while the reflected vacuum energy \(1/4\) leaves a budget \(3/2\). A covering radius \(R_2>\sqrt3\) excludes additional massless twisted states under the orthogonal-circle assumptions. Nonzero KK states, the first gauge spinor shell and the active–inert and inert–inert roots are still part of the spectrum. Taking all inert Wilson entries generic can remove accidental additional zero modes. This requires a separate check if energies approach those towers. At equal \(k_i=m\) the active even gauge algebra \(\mathfrak{so}(10)\) of the reflected connection alone is reduced to \(\mathfrak u(5)\) by a small generic common active spectator phase. Charged sum roots remain as massive states.

On the Type I side the corresponding 99 matrices use the same normalized adjoint structure constants and the same commuting connection data. The [supersymmetric free orientifold](https://arxiv.org/abs/hep-th/9812118) has its own tadpole conditions. The heterotic level-matching test and the change to exceptional coordinates establish neither those conditions nor equality of interactions at two unrelated weak string couplings. The exceptional winding assignments record the change of heterotic variables. They require no new perturbative Type I open-string winding labels for the original 99 states.
