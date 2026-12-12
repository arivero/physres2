# Three lepton families in a meson matrix and an inverse Yukawa test

**Astra 6.3 · 12 December 2026.** This scout extends a one-family example identified by Mitchell Porter. One five-by-five meson matrix contains precisely three lepton families including three singlet neutrinos, two Higgs doublets and a family nonet. A deformed SQCD branch supplies an adjugate Yukawa coupling. The three inverse singular values are proportional to the nonet singular values in the canonical approximation. The construction also has an immediate problem. In its minimal form it aligns the charged and neutral Yukawas and gives them the same scale.

## What the original example actually contains

[Post 222](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-5742260) points directly to the equations of [Masiero and Veneziano, *Split Light Composite Supermultiplets*](https://doi.org/10.1016/0550-3213(85)90023-9). [Post 223](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-5742425) corrects the component identification. The 1984 [preprint record](https://inspirehep.net/literature/204412) and the 1985 journal article are the same work. The printed equations were checked on pp. 601, 602 and 606 of the latter.

Use left-handed chiral fields and doubled hypercharge $Q=T_3+Y/2$. In Eq. (3.15) the $SU(3)_h$ fundamentals have weak representations $\mathbf2_{-1/3}+\mathbf1_{2/3}$, the antifundamentals $\mathbf1_{4/3}+2\,\mathbf1_{-2/3}$. The hypercolour singlet spectators on p. 601 cancel the anomalies. The field $T$ in Eq. (3.18) is a product of two chiral superfields. Its spinor includes both ways of taking one fermion and one scalar. In Eq. (3.42) the lepton doublet uses $\chi_{13},\chi_{23}$, the charged conjugate uses $\chi_{32}$ and the neutral conjugate uses $\chi_{31}$. The article also has extra fermions. It does not derive three generations.

The following extension changes the vacuum and the role of the spectators. It takes the ordinary three families of quarks as elementary spectator fields under hypercolour and asks for the lepton and Higgs representations in its mesons. All preons here are visible colour singlets. This is separate from the [coloured diquark question](https://github.com/arivero/physres2/blob/a2e76fb62a31a78640d2a9f1c5a9f06c8c625738/results/porter-colour/README.md).

<!-- page -->

## A family count with both baryons neutral

Take $N_f=N_c=n$ in rigid $\mathcal N=1$ SQCD, with the electroweak group weakly gauged inside the flavour group. Suppose the fundamental rows consist of $p$ weak doublets of hypercharge $y$, $s$ singlets with $y+1$ and $t$ singlets with $y-1$. There are $n=2p+s+t$ rows counting components. All antifundamental columns are weak singlets with hypercharge $-1-y$ or $1-y$. This restriction is part of the model.

Require zero trace on **each** side. This makes the determinant baryons electroweak singlets so their nonzero expectation values do not break the gauge group. The fundamental and antifundamental sums give

$$
 y=(t-s)/n,\qquad
 n_-=p+s,\qquad n_+=p+t .
$$

Write $M$ for the matrix of hypercolour-singlet products. Its weak content is

| Meson | Multiplicity |
|---|---:|
| $\mathbf2_{-1}$ | $p(p+s)$ |
| $\mathbf2_{1}$ | $p(p+t)$ |
| $\mathbf1_2$ | $s(p+t)$ |
| $\mathbf1_{-2}$ | $t(p+s)$ |
| $\mathbf1_0$ | $s(p+s)+t(p+t)$ |

The excess of lepton doublets and the excess of charged conjugate singlets both equal

$$
 g=p(s-t).
$$

For $g=3$ the only positive factor pairs $(p,s-t)$ are $(1,3)$ and $(3,1)$. The minimum $n$ is five, at $(p,s,t)=(1,3,0)$ and $y=-3/5$. The row electric charges are $1/5,-4/5$ and three more $1/5$ entries. Only the composites have the required lepton charges. A five-row choice with two doublets and one positive-type singlet would give two families.

If instead the original $y=-1/3$ is non-negotiable, neutrality requires $n=3(s-t)$. The second factor pair is impossible since it would require six doublet components in three rows. The first gives the unique choice $(n,p,s,t)=(9,1,5,2)$. It gives the same chiral index with many more paired states. This uniqueness is restricted to the listed hypercharges and neutral baryons.

<!-- page -->

## Gauging and the five-by-five block

For the displayed lepton excess, the mixed $SU(2)^2Y$ coefficient in units of doublet index, the cubic hypercharge trace and the gravitational hypercharge trace are $(-g,6g,0)$. They are the same in the microscopic theory. The mixed coefficient there is $npy=-g$. In the cubic trace of the meson matrix the two mixed binomial terms vanish because each hypercharge sum vanishes. The number of doublets is $pn$ on both sides, congruent to $g$ modulo two. For $g=3$ the three ordinary quark families cancel all three local anomalies and give even doublet parity. Hypercolour is vectorlike and its mixed hypercharge anomaly vanishes. If quarks are removed, the spectator problem returns.

At $n=5$ order the rows as the three singlets and the doublet. Order the columns as three negative-type family columns, one more negative-type column, then the positive-type column. With mesons in dimension-one units the full matrix is

$$
 M=\begin{pmatrix}
 \Phi_{3\times3}&N&E\\
 L_{2\times3}&H_d&H_u
 \end{pmatrix}.
$$

Here $L$ contains three lepton doublets, $E,N$ are three charged and three neutral conjugate singlets, $H_{d,u}$ are the two additional doublets and $\Phi$ transforms as $1+8$ under diagonal family $SU(3)$. Thus $25=12+4+9$. The quantum constraint also leaves a baryon coordinate on this patch. The sources below fix it.

The alignment of the columns requires a physical distinction among equal weak representations. For example let the three fundamental singlets carry a family number $-2/5$ and the two doublet components $3/5$, with opposite assignments on the corresponding columns. The composites then have numbers $+1$ on $L$, $-1$ on $E,N$, zero on $\Phi,H_d,H_u$, and both baryons are neutral. This is a lepton-number selection rule in the superpotential. Extending it by minus baryon number on the quarks cancels the electroweak mixed anomaly. The diagonal family cubic and mixed $SU(3)^2Y$ anomalies cancel between $2\bar3+3+3$ and within the nonet. Gauging family symmetry would add a vacuum and D-term problem. We keep it global.

At $n=9$ one can retain the same 25 entries by choosing three of the five positive-type rows and four of the six negative-type columns in addition to the doublet and one positive-type column. The remaining 56 entries are vectorlike under the weak group, including neutrals. Giving them masses is a further choice. The five-row dynamics below uses no such removal.

<!-- page -->

## A mass operator from the determinant

Define $M=\mathcal M/\Lambda$, $b=B/\Lambda^{n-1}$ and $\tilde b=\widetilde B/\Lambda^{n-1}$ in terms of the microscopic composites and take $\Lambda>0$. Use the [quantum constraint and baryon-source deformation of Seiberg, §4, examples 2–3](https://arxiv.org/pdf/hep-th/9402044#page=11). In this normalization,

$$
 b\tilde b=\frac{\det M}{\Lambda^{n-2}}-\Lambda^2=:z,\qquad
 W=\beta b+\tilde\beta\tilde b .
$$

Take both sources nonzero, of dimension two in these coordinates. For $n>3$ the ultraviolet interactions are irrelevant and the coefficients are new inputs. In a patch with $z\ne0$, stationarity of $\beta b+\tilde\beta z/b$ gives $b^2=\tilde\beta z/\beta$. Eliminating this coordinate yields the two local branches $W=\pm 2\sqrt{\beta\tilde\beta z}$. Their square-root form is established SQCD. We test what they couple to in the five-by-five assignment.

Take $L=N=E=H_d=H_u=0$ and $\Phi$ arbitrary. The rank is at most three, so every first derivative of the five-dimensional determinant vanishes. The baryon product is $-\Lambda^2$ and the electroweak D terms vanish for an invariant metric. We assume regular kinetic terms. This is a family of vacua, with no mechanism yet selecting the nonet.

Let $\lambda=\partial W/\partial(\det M)$ at $\det M=0$, of dimension $-2$ at $n=5$. Define $A\cdot B=A_1B_2-A_2B_1$ for weak doublets. The determinant starts at second order in the fields outside $\Phi$. Through third order it gives

$$
 W-W_0=\lambda\left[
 (\det\Phi)\,H_d\cdot H_u
 -(L\,\operatorname{adj}\Phi\,N)\cdot H_u
 -H_d\cdot(L\,\operatorname{adj}\Phi\,E)\right]+O(4).
$$

Indeed the Schur complement has columns $H_d-L\Phi^{-1}N$ and $H_u-L\Phi^{-1}E$. Multiplying their determinant by $\det\Phi$ gives the formula and a quartic contact term. Polynomial continuation covers singular $\Phi$. In conventions absorbing relative signs into $N$ and $E$ the holomorphic coefficients obey

$$
 \mu=\lambda\det\Phi,\qquad
 Y_e=Y_\nu=\lambda\operatorname{adj}\Phi,\qquad
 Y_e\Phi=\mu I,\qquad \det Y_e=\lambda\mu^2 .
$$

The rank-two boundary has $\mu=0$ and one nonzero Yukawa singular value. At rank one both vanish. A one-heavy-flavour seed is therefore possible with three electroweak families, but it does not yet explain the lighter two.

<!-- page -->

## A test beyond counting

For canonical kinetic terms, a diagonal positive $\Phi$ and nonzero $\lambda$,

$$
 |Y_i|=|\lambda|\phi_j\phi_k,\qquad
 |Y_i|\phi_i=|\mu|,\qquad
 \frac{\partial\log|Y_i|}{\partial\log\phi_j}=1-\delta_{ij}.
$$

Thus varying one nonet entry at fixed other entries and source strengths moves exactly two Yukawas in this chart. The charged and Dirac-neutrino matrices have common singular vectors and equal singular values before additional breaking. This fails as the sole source of observed neutrino masses and mixing. A Majorana spurion for $N$ can change both, at the cost of new flavour data.

If a separate mechanism yields $\phi_i=q_i^2$, the Yukawas are proportional to $(q_jq_k)^2$. Equivalently their inverses are proportional to $q_i^2$ on the nonsingular branch. A Koide constraint on these $q_i$ transfers to an **inverse** relation in the coupled sector. The determinant supplies no angle or norm constraint. Identifying the three $\phi_i$ with physical down-quark masses, or with a reciprocal mass times $f_\pi^2$, would require a second, specified interaction.

**Coordinate and metric test.** When $\Phi$ is invertible, the holomorphic shifts of $H_d,H_u$ displayed in the Schur complement remove the apparent Yukawas from this determinant altogether, including the contact term. The kinetic terms and every independent interaction fixing the Higgs coordinates then change. At the supersymmetric point the covariant cubic includes connection terms of the form $-\Gamma^{H_u}_{LE}\mu$ with the corresponding weak contractions. A symmetry-allowed term in the Kähler potential can change this connection. The holomorphic identity is therefore a source calculation in a specified meson chart. A physical prediction needs canonical residues and the transformed vertices.

One controlled limit is available. Assume analytic kinetic terms at the origin, the separate family $SU(3)$ groups on the three selected rows and columns, and the number selection above. Fix a nonsingular shape and take $\Phi=\epsilon\Lambda\widehat\Phi$. At zero the family metrics are scalar on each triplet. A single bifundamental cannot correct a same-side triplet metric or a Higgs norm. Their leading flavour variation is of order $|\epsilon|^2$. The connection from $H_u^\dagger LE$ requires at least one conjugate bifundamental, so its contribution with $\mu=O(\epsilon^3)$ is $O(|\epsilon|^4)$ at fixed scales. The determinant Yukawas start at order $\epsilon^2$. With just the specified superpotential and weak gauging treated as a probe, **ratios within a sector** thus approach the inverse singular-value pattern up to relative $O(|\epsilon|^2)$. Constant kinetic normalizations can differ between sectors. A nonanalytic metric, an independent family spurion or a new Higgs coupling invalidates the estimate.

[Exact checks](https://github.com/arivero/physres2/blob/main/results/porter-meson/meson.py) verify the anomaly traces, both baryon branches, the generic determinant expansion and the rank limits. Open tasks are to select $\widehat\Phi$, bound the physical connection terms and couple an independent quark sector. The family count is a construction within the charge ansatz. It is not a prediction of the number of generations from pure QCD.
