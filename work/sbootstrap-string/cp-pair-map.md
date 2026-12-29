# Can an adjoint D9 pair map realize the 15 and the 24?

Internal calculation for the Rivero discussion, 29 December 2026. The coordinator proposed the common-colour hypothesis and the three-copy example. This note gives an explicit analytic verification, the normalized strength constraints and the obstruction for physical endpoint states. All claims concern the Chan–Paton Lie bracket. Worldsheet oscillator coefficients and mode projections must be evaluated separately. For comparison see [Rivero §§II–III](https://arxiv.org/abs/2407.05397), [the common-centralizer argument](https://github.com/arivero/physres2/blob/8f40392/results/string-endpoints/README.md#L96-L127) and [the distinct symplectic binding mechanism](https://github.com/arivero/dualsm/blob/0721453/papers/COMPOSITE-SUPERCHARGE.md#L11-L45).

**Result.** With three colour copies the algebra admits a rank-15 symmetric pair map and a rank-25 meson map on one five-plane. Its two up vectors mix distinct charges of an independent surviving gauge current. In the free common-centralizer branch **no five-plane of single-species gauge eigenstates** attains both ranks. A second bound applies to the three holomorphic oscillator directions of the untwisted massless gauge sector even if the current problem could be removed independently.

## 1. The actual CP products

Write $V_{\mathbb C}=(C\otimes M)\oplus(C^*\otimes M^*)\oplus R$, where $C=\mathbf3$ of colour, $\dim M=m$, and $R$ is the complexification of a real orthogonal space of dimension $32-6m$. Pair the first two summands by evaluation. Use an orthonormal real frame on $R$ and its complex bilinear extension $g$. Let $T$ have weights $1,-1,0$ on these three summands, and let $L$ be the electric generator on $R$, zero on coloured directions. Then $Q=cT+L$. These generators are in Hermitian charge conventions.

Denote a coloured basis vector by $e_{a\alpha}$ and its dual by $e^{a\alpha}$. Inside $\Lambda^2V_{\mathbb C}$ the two triplet types are
\[
 J_a(A)=\sum_\alpha e_{a\alpha}\wedge A_\alpha,\qquad
 P_a(S)=\tfrac12\sum_{b,d,\alpha,\beta}\epsilon_{abd}S_{\alpha\beta}
 e^{b\alpha}\wedge e^{d\beta},\qquad S=S^t .
\]
Here $A\in M\otimes R$, a matrix with rows $A_\alpha$, and $S\in\mathrm{Sym}^2 M^*$. Their squared norms are $\|A\|_F^2,\|S\|_F^2$ for the unit exterior basis. The $(T,L)$ charges are $(1,\ell)$ and $(-2,0)$ respectively, with $A$ supported on $R_\ell$.

Use $(u\wedge v)x=u(v,x)-v(u,x)$. For incident colours 1 and 2, the colour-antitriplet projection of the bracket of $(A,S)$ and $(B,D)$ is, up to a common sign,
\[
 \Phi((A,S),(B,D))=
 \big(\mathrm{sym}(AgB^t),\ SB+DA\big)
   \in\mathrm{Sym}^2 M\oplus (M^*\otimes R),\qquad
 \mathrm{sym}(X)=(X+X^t)/2 .
 \tag{1}
\]
The two entries multiply the conjugate CP structures $\bar P_3$ and $\bar J_3$. The Lie bracket is antisymmetric in the full states and its colour projection uses the antisymmetric colour tensor. The remaining flavour map is symmetric. Two copies of the same flavour still require different incident colours.

A colour-singlet incoming meson uses $\sum_a|a,\bar a\rangle/\sqrt3$. Take the second input to be the conjugate of $(B,D)$. In the target, use the isometric generator $E_{\alpha\beta}=\sum_a e_{a\alpha}\wedge e^{a\beta}/\sqrt3$. The projected bracket has components, up to overall sign,
\[
 \Psi((A,S),\overline{(B,D)})=
 \left(AB^\dagger-2D^\dagger S,\quad
    \sqrt3\sum_\alpha A_\alpha\wedge\bar B_\alpha\right)
 \in\mathrm{End}\,M\oplus\Lambda^2R .
 \tag{2}
\]
The sign reversal and factor two come from the two dual-colour slots of $P$. For example, each dual index occurs for two choices of the missing colour. The crossed $J,\bar P$ and $P,\bar J$ contractions vanish because the coloured indices cannot pair.

## 2. Charges and an explicit full-rank plane

A scalar contraction of three colour triplets uses exactly two $J$ and one $P$ by (1). Thus a nonzero $UDD$ coupling requires either $c=1/6$ with a down $P$, or $c=-1/3$ with an up $P$. For $c=1/6$ an up is purely $J$ with $\ell=1/2$. The orthogonal pairing of two such rows vanishes. No $UU$ antitriplet is obtained, even allowing mixtures of down species.

For $c=-1/3$, a down is $J$ with $\ell=0$, while an up can combine $J$ with $\ell=1$ and $P$. The exotic triplet of charge $-4/3$ lies in $J$ with $\ell=-1$. Choose $m=3$ and $R=R_0^8\oplus R_+^3\oplus R_-^3$ with $R_-=\overline{R_+}$, $g(R_+,R_+)=0$. Take three standard orthonormal $e_s$ in $M$, orthonormal neutral $r_0,r_1,r_2,r_3$ and Hermitian-orthonormal $w_1,w_2\in R_+$. Define
\[
 n_s=(r_0+r_s)/\sqrt2,\quad
 B_s=e_s\otimes n_s,\quad
 v_1=(1,2,3)^t/\sqrt{14},\quad v_2=(3,2,1)^t/\sqrt{14}.
\]
Let $K$ be the matrix with zeros on its diagonal and ones elsewhere. Put
\[
 S_1=I/\sqrt3,\quad S_2=K/\sqrt6,\quad
 D_s=(B_s,0),\qquad U_i=(\sqrt{1-p_i}\,v_i\otimes w_i,\sqrt{p_i}\,S_i),\qquad 0<p_i<1.
\]
These five CP flavour vectors are orthonormal. The $n_s$ are independent and have pairwise inner products $1/2$ for distinct labels. The $v_i$ have no zero components and have nonzero mutual inner product. On the sixteen positive planes $3Q=(-1^9,3^3,0^4)$ has integer entries and even sum zero. It belongs to $D_{16}\subset D_{16}^+$. The third charged singlet plane enters the lattice assignment even though two suffice in the example.

**Pair ranks.** For $DD$ the six outputs are $g(n_s,n_t)e_s\odot e_t$, a basis of $\mathrm{Sym}^2M$. For $U_i D_s$ they are proportional to $S_i e_s\otimes n_s$. For each $s$, $e_s$ and $K e_s$ are independent. Independence of the three $n_s$ then gives rank six. The $U_iU_i$ outputs lie on $S_i v_i\otimes w_i$ and are nonzero. The mixed $U_1U_2$ output has components proportional to $K v_1\otimes w_1$ and $v_2\otimes w_2$. Since $K v_1$ is not parallel to $v_1$, it adds a third direction. The three sectors have distinct charges, yielding $6+6+3=15$.

**Meson ranks.** For $D_s\bar D_t$ the $\Lambda^2R$ term vanishes and the first component is proportional to $e_s e_t^\dagger$ with a nonzero coefficient, giving nine independent entries. The $\Lambda^2R$ projections of the $U_i\bar U_j$ are proportional to $\langle v_j,v_i\rangle\, w_i\wedge\bar w_j$, giving four independent neutral entries regardless of their $M$ projections. For $U_i\bar D_s$ the charged component is proportional to $(v_i)_s w_i\wedge n_s$. These six entries and their six conjugates are independent. The resulting complex rank is $9+4+6+6=25$. Restriction to $\mathrm{End}_0(\mathbb C^5)$ gives 24, also after projecting the output orthogonally away from the image of the input identity. Injectivity proves this last assertion. There is no derivation here of a mechanism lifting that trace, of closure of these 24 currents as an $SU(5)$, or of absence of colour sextets.

## 3. Invariant strengths and the cost of projection

For a unit up vector $(A,S)$ let $p=\|S\|_F^2$, so $\|A\|_F^2=1-p$. For a unit down vector $(B,0)$, use the fixed distinct incident colours of (1). For a meson use the normalized singlet of (2) and divide its squared strength by the displayed factor three. Then
\[
 R_{UD}=\|SB\|_F^2\le p,\qquad
 R_{U\bar D}/3=\|A^t\bar B\|_F^2\le 1-p,\qquad
 R_{UU}=4\|SA\|_F^2\le4p(1-p).
\]
The charged and neutral singlet slots of $R$ are orthogonal, so the wedge norm in the second expression has no subtraction. All inequalities are Hilbert–Schmidt bounds. In particular unrestricted equal-flavour strength is largest only at equal weights with matched rank-one support. For a fixed up state and all down states to saturate the first bound, $S$ would have rank one and every $B$ would be supported on the same line of $M$. The six $DD$ directions would then collapse.

For three orthonormal $B_s$, put $K_D=\sum B_s B_s^\dagger$. If their span is invariant under a compact background group $H$ and $M$ is irreducible, partial trace gives $K_D=(3/m)I$. The exact summed strengths before any further projection are
\[
 \sum_s R_{UD_s}=\frac3m p,\qquad
 \sum_s R_{U\bar D_s}/3=\frac3m(1-p).
\]
This follows already from the partial trace hypothesis. The explicit example has $K_D=I$ even without an invariant three-plane. The physical $UDD$ trilinear projects the first output onto $\overline{\mathrm{span}\{B_t\}}$. Consequently
\[
 \sum_{s,t}\left|\langle\bar B_t,SB_s\rangle\right|^2
   \le \sum_s\|SB_s\|^2.
\]
Equality requires the entire $S D$ image to lie in that conjugate three-plane. Equality for both independent up rows would bound the full mixed rank by three. In the example the $UDD$ entries, up to a common sign, are $\sqrt{p_i}\,(S_i)_{st}g(n_s,n_t)$. The two ordered sums of squares give $p_1$ and $p_2/4$. Thus the first projection saturates while the second necessarily leaks. The identical-up strengths are $4p_1(1-p_1)/3$ and $4p_2(1-p_2)\,25/42$, respectively. These are CP factors, without spacetime dynamics or oscillator form factors.

## 4. Why the mixed flavour plane cannot be five physical species in the free branch

The assumed unbroken colour commutes with every holonomy and every adjoint vacuum matrix. Each such background therefore acts on the complex coloured block by $I_C\otimes h$ and acts separately on $R$. In particular **$T$ survives independently**. Preserving $Q$ then preserves $L=Q-cT$. In the three-copy example an integral generator orthogonal to $3Q$ in the defining trace is $Z=T+L=(1^9,1^3,0^4)$. On $J_U$ and $P_U$ it has charges $+2$ and $-2$ respectively. Hence a charge eigenstate cannot be the mixed up vector of §2. Exact mass degeneracy cannot supply an intertwiner between different gauge weights.

Even if a five-dimensional subspace is only required to be invariant under the extra gauge current, its up plane splits into pure $J$ and pure $P$ subspaces. For an up plane of dimension two with $k$ independent $P$ states, (1) factors the $UU$ map through the mixed tensor product of dimension $k(2-k)\le1$. Every diagonal square of a charge eigenvector vanishes. The six-dimensional mixed pair target requires $3k\ge6$ while the charged meson target requires $3(2-k)\ge6$. These conditions cannot hold together. A physical state of two distinguishable species $P_iJ_j+P_jJ_i$ may carry definite total charge. For $i=j$ it still uses two different gauge weights. It cannot serve as two copies of one up-quark eigenstate.

There is an independent flavour test. The required neutral and charged $R$ slots force $32-6m\ge4$, hence $m\le4$. A colour-commuting $SU(5)$ acting on these CP factors acts trivially on $M$ because it has no nontrivial representation of dimension below five. It therefore acts trivially on $P$ as well. A genuine fundamental quintet cannot project nontrivially onto $P$. The rank construction is a linear embedding of labels only.

## 5. A separate Schur bound for surviving untwisted modes

Let $H$ be the compact group generated by holonomies and the exponentials of the compact infinitesimal vacuum data. If $M$ has a proper invariant complex summand, its orthogonal projector and its conjugate on the dual block support independent colour rotations commuting with the background. The single-colour hypothesis therefore requires $M$ irreducible. Extra gauge sectors, if present, must still satisfy this necessary condition in the stated common-centralizer setting.

**Character modes.** Suppose each physical external CP vector transforms through a single character, as when a one-dimensional oscillator phase compensates it. A nonzero $J$ projection gives a character-twisted intertwiner from $M^*$ into $R_\ell$ and has rank $m$ by irreducibility. With both a neutral down and a charged up $J$ projection this needs $\dim R_0\ge m$, $\dim R_+\ge m$, hence $32\ge9m$. The six $DD$ CP directions require $\dim\mathrm{Sym}^2 M\ge6$ and therefore $m=3$. If the six outputs are independent, $\mathrm{Sym}^2 M$ is now spanned by six character lines, so its group matrices commute. Every commutator on $M$ is in the kernel of the symmetric square, which for a unitary space is $\{\pm I\}$ by diagonalization. Its determinant is one, excluding $-I$ in odd dimension. The matrices on $M$ all commute, contradicting irreducibility at $m=3$.

**An entire three-polarization chiral sector.** Allow a nonabelian action on the three holomorphic internal oscillators of the free untwisted D9 gauge multiplet. Write $T_{\rm osc}$ for their representation or its dual according to orientation. The number of independent $DD$ antitriplet multiplets of this orientation is at most
\[
  \dim\mathrm{Hom}_H(T_{\rm osc},\mathrm{Sym}^2M).
\]
Each character occurs in $\mathrm{Sym}^2 M$ at most once since $\mathrm{Hom}_H(\chi,M\otimes M)\simeq\mathrm{Hom}_H(M^*\otimes\chi,M)$ has dimension at most one. For three character oscillators the bound is three, including repeated oscillators. For an irreducible three-dimensional oscillator it is at most $\lfloor10/3\rfloor=3$. For a line and a two-dimensional irreducible it is at most five, since the total dimension of $\mathrm{Sym}^2 M$ is at most ten and a contributing line spends one of those dimensions. All cases fall short of six. This bound is per chiral orientation. Counting both chiralities as separate inputs, twisted sectors, additional branes, nontrivial bundle cohomology and excited levels requires a new state count. The current obstruction in §4 is independent of this oscillator bound.

## 6. A concrete charge for a possible extension

Within the common-centralizer branch a colour singlet from $\Lambda^2 V$ has $T=0$. No electromagnetically neutral adjoint vev can remove just the extra generator. In the $c=-1/3$ example a mass mixing $J_U^\dagger P_U$ has $(T,L)=(-3,-1)$. A compensator could carry $(+3,+1)$ and therefore $Q=0$, $Z=+4$. Three colour fundamentals of one multiplicity contracted by $\epsilon_{abc}$ and one $w_+$ supply that component of $\Lambda^4 V$. Its four distinct vector weight slots have squared length four on the usual orthogonal lattice. It is not a two-end adjoint field. A viable extension must derive an independent field or collective order parameter of this charge, its gauge-compatible vacuum and the light eigenvectors after the mixing. It must also enlarge or change the projected $DD$ sector where §5 applies. The achieved algebraic rank specifies what such a construction would have to preserve.
