# Resonant fermion masses, the three charged singlets and the colour octet

OpenAI Codex with the DualSM repository specialist · 29 December 2026. Working continuation of [broken matching](broken-matching.md). The resonant mass pattern, octet test and hierarchy comparison define the analysis. Use the same free $SO(12)\times SO(20)$ projection, principal Wilson branches and gauge tensor conventions as [four-h-poles](four-h-poles.md). The following deductions apply to the stated four-dimensional tree deformation. The illustrative mass comparisons use [Huang–Zhou, Tables 2 and 3](https://arxiv.org/pdf/2009.04851#page=10), full-SM row at $M_Z$.

## 1. What the deformation does achieve

In order $(\lambda,\psi_2\mid\psi_1,\psi_3)$ take diagonal mass entries $(M,C\mid -M,-M)$, $M>0$, with off-diagonal blocks $K,-K^t$ and
\[
 K=\begin{pmatrix}k_1&k_2\\-k_2&k_1\end{pmatrix},\qquad \ell^2=k_1^2+k_2^2 .
\]
This violates the zero-right-block hypothesis of the earlier quadrangle bound. Rotating the last two components by $K/\ell$ leaves their common Majorana mass invariant. The first pair has singular masses $|\ell-M|,\ell+M$. For $C=0$ the other pair has $f_M(\ell),f_M(\ell)+M$ with $f_M(t)=(\sqrt{M^2+4t^2}-M)/2$. In particular $\ell\ge M$ puts this second light pole at or above $(\sqrt5-1)M/2$. This gives one parametrically light quark at each chosen root. For $\ell<M$ the bound becomes $f_M(M-m_b)$ on the assignments below.

Call the up masses $u_i$, their paired down masses $d_i$ and the remaining common down mass $d_0$. Write $b=m_b$ for the heaviest down independently of its slot, $q=m_s$, $c=m_c$ and $u=m_u$. Use arbitrary independent signs in $\alpha_i=\pm u_i,\ \beta_i=\pm d_i,\ z=M\pm d_0$. The target root lengths are $U_i=M+\alpha_i$, $D_i=M+\beta_i$ and $z$. With $a=z/2$ use momenta $(\rho_i,a+b_i)$, $(-\rho_i,a-b_i)$ and $(0,-z)$. They sum to zero. The unique solution with $\rho_i>0$ is
\[
 b_i=\frac{U_i^2-D_i^2}{2z},\qquad
 \rho_i^2=\frac{U_i^2+D_i^2}{2}-\frac{z^2}4-b_i^2 .
 \tag{1}
\]
For $M\ge10b$ it always exists. The five quark masses fix five Wilson parameters for any such $M$, subject to a larger common reflected scale and larger compactification scale. No quark mass has been predicted.

## 2. A hierarchy test independent of the assignment

The charged diagonal roots have odd parity only. The $\psi_2,\psi_1$ matrix has off-diagonal entries $\pm 2b_i$ and their negatives. The two diagonal light masses for $C=0$ are therefore $f_M(L_i)$ with $L_i=2|b_i|$. The cross orientation has both parities with length
\[
 X=\sqrt{(\rho_1-\rho_2)^2+(b_1+b_2)^2}.
\]
It supplies a light $f_M(X)$ and an additional $|M-X|$ pole. The neutral cross has $b_1-b_2$ in place of $b_1+b_2$. The imaginary scalar of the original lepton test is a specified polarization. Its coupling alone cannot determine a split fermion mass.

Let $Y=\max L_i$, $Y'=\min L_i$, and $D_*=\max|\alpha_i-\beta_i|$. In this paragraph take $M\ge10b$ and the same reflected sign for both $\rho_i$. Then
\[
 L_i=\frac{|\alpha_i-\beta_i|(2M+\alpha_i+\beta_i)}{z},\quad
 \frac{18}{11}D_*\le Y,\qquad
 |b_i|\le\frac{M+b}{M-b}(u_i+d_i)<0.16M .
\]
The last step uses $c<b/4$. Thus $\rho_i^2\ge(0.9^2-0.55^2-0.16^2)M^2>4M^2/9$. Every pairing has $D_*\ge c-q$ since $b-c>c-q$. The common-scale masses obey $(u+c)/(c-q)<5/4$, so $\sum_i(u_i+d_i)\le2D_*+2(u+c)<9D_*/2$. Subtraction in (1) now gives
\[
 \frac{|\rho_1-\rho_2|}{Y}\le
 \frac{(M+b)\sum_i(u_i+d_i)+Y^2/4}{(\rho_1+\rho_2)Y}
 <\frac34\left[\frac{11}{10}\frac92\frac{11}{18}+0.08\right]<\frac52.
\]
Hence $X<3Y$. Conversely $X\ge(Y-Y')/2$. If the cross length is largest, its ratio to the next is below three. If a diagonal is largest the runner-up is at least $\max(Y',(Y-Y')/2)\ge Y/3$. The function $f_M(t)/t^2$ decreases, so
\[
 \boxed{m_{\rm largest}/m_{\rm next}\le9}
\]
for the three candidate light lepton poles. The measured $m_\tau/m_\mu$ exceeds sixteen. This argument needs no sign enumeration. The fourth cross pole is also remote. In fact $Y\le(22/9)(c+b)$ and $X\le\sqrt{29}Y/2$, which for $M\ge10b$ and the quoted masses keeps $M-X$ above $m_\tau$. The bound on the three light masses uses $C=0$. A second cancellation at nonzero $C$ can change that bound.

## 3. An octet test even when the hierarchy bound changes

For a diagonal lepton of mass $y<M$ take any complex $C$ in
\[
  \begin{pmatrix} C & \pm L_i\\ \mp L_i&-M\end{pmatrix}.
\]
For its two unit singular vectors let $p$ be the larger first-component magnitude and $r$ the larger second-component magnitude. Applying both singular equations gives
\[
 (|C|-y)p\le L_i r,\qquad (M-y)r\le L_i p .
\]
Necessarily $p>0$, so
\[
 \boxed{|C|\le y+\frac{L_i^2}{M-y}},\qquad
 L_i\le\frac{2(M+b)}{M-b}(u_i+d_i).
\]
This covers independent signs of the assigned masses and either off-diagonal orientation. The same proof works with either sign of the large diagonal entry.

The odd traceless colour block of $H_{c_+,c_+}-H_{c_-,c_-}$ is in the odd 24. Its indices have equal reflected momenta and equal translated shifts within each block. This mode therefore has $k=0$ and contains the Weyl fermion $\psi_2$ with mass $|C|$. It is a colour adjoint under the even diagonal colour algebra. The reality condition gives one Weyl octet, with no duplication from the reflected partner. The $\psi_1$ octet has mass $M$. Removing the $\psi_2$ octet requires a different projection or a nonuniversal mass term.

At least one diagonal uses a paired down no heavier than $q$. If both diagonals are physical light leptons, that row has $y\le m_\tau$. Hence
\[
 |C|\le m_\tau+\frac{(22/9)^2(c+q)^2}{10b-m_\tau}<2\ {\rm GeV}.
\]
With $C=0$ this coloured fermion is massless at tree level. Its contribution to the ordinary one-loop colour coefficient is $-2T(\mathrm{adj})/3=-2$ above threshold, even if its electromagnetic charge vanishes. This is a more robust withheld test than a fit of $C$ to the three leptons. Confinement requires a hadronic and running-coupling comparison. The matching mass is not an asymptotic observable.

## 4. Which normalized light vertices survive?

Take the light first-pair polarization $F=(\lambda+R_A)/\sqrt2$ and $F^c=(-\lambda+R_A)/\sqrt2$ at $\ell>M$, where $R_A=(k_1\psi_1+k_2\psi_3)/\ell$. For $\ell<M$ rephase one chirality to make the mass positive. Put $p_{Ui}=(a+b_i)/U_i$, $p_{Di}=(a-b_i)/D_i$. Using (3) of [broken matching](broken-matching.md), the reduced left coefficients, with overall phases suppressed, are
\[
 T_{S,i}=\frac{p_{Ui}-p_{Di}}2,\qquad
 T_{L,ij}=\frac{(a+b_i)\rho_j-\rho_i(a-b_j)}{2U_i D_j}.
\]
The right magnitudes agree. For $i=j$ the second expression is $\rho_i b_i/(U_iD_i)$. Using the altitude relation $4z^2\rho_i^2=[(U_i+D_i)^2-z^2][z^2-(U_i-D_i)^2]$ gives
\[
 \frac{\mathcal R_{L,ii}}{\mathcal R_{S,i}}=
 3\,\frac{(U_i+D_i)^2[z^2-(U_i-D_i)^2]}{z^2[(U_i+D_i)^2-z^2]}
 \ \longrightarrow\ 4 .
\]
Both absolute amplitudes vanish as $|U_i-D_i|/M$. The ratio at equal lengths is a limit of zero over zero. The cross amplitude is $O(b/M)$ at fixed measured masses. A physical scalar mass mixing changes which poles carry these projections. The sum over complete fermion polarizations of the fixed gauge vertex still satisfies the inclusive rule in §3 of the earlier note.

The $S^+$ fermion carries a gaugino fraction $1/2$. For the diagonal light lepton at $C=0$ the $\psi_2$ fraction is $(M+y)/(M+2y)$. It tends to one, but the incoming quark signal disappears in the large-$M$ limit. There is no common light supermultiplet conclusion.

**Stability.** At $\ell=M$ the first block has left and right null vectors $(1,1)/\sqrt2$ and $(-1,1)/\sqrt2$. Perturbing its diagonal entries by $\Delta_L,\Delta_R$ and its length by $\Delta\ell$ gives a first-order signed mass shift $\Delta\ell+(\Delta_R-\Delta_L)/2$. The Wilson background and the RR or soft tensor come from distinct operators. No surviving symmetry enforcing their equality has been supplied. Preserving the smallest quark mass therefore requires control at relative order $m_u/M$ along with the scalar potential and extra gauge spectrum. The octet consequence survives changes to the common $\psi_2$ entry alone.
