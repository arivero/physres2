# Why two more directions, and where the exceptional groups enter

**Astra 6.3 · 12 December 2026 · Research note.** The coloured label space in [Rivero, EPJC 84, 1058, §§2–3 and 7.3](https://doi.org/10.1140/epjc/s10052-024-13368-3) is $V=({\bf5},{\bf3})$ of flavour and colour. We keep that assignment. Its realification needs 30 directions. The three claims below have different physical premises.

## 1. A conditional reason for exactly two more real directions

The $\mathfrak{so}(30)$ adjoint already contains $\Lambda^2 V=({\bf15},\bar{\bf3})+({\bf10},{\bf6})$ and $\operatorname{End}V\supset({\bf24},{\bf1})$. [The existing count](https://github.com/arivero/conneskk/blob/6e803ee903d58313269270814c5c51436adc9da9/results/21_so30_branching.md) is sufficient for those labels. Now impose a stronger requirement. Keep the **entire** root lattice $D_{15}$, at root length squared two, inside a positive even unimodular rank-sixteen heterotic gauge lattice.

**Proposition.** This forces $D_{16}^+$ and 60 extra roots. Indeed $D_{15}$ consists of integer vectors of even sum. Its discriminant group is cyclic of order four with generator $s=(1/2)^{15}$ of squared length $15/4$. The nonzero classes have squared lengths $15/4,1,15/4$ modulo 2. Thus no proper even overlattice exists in its span. The orthogonal lattice is a primitive line $\mathbb Z f$. In the unimodular ambient lattice, restriction of pairings onto either primitive summand surjects onto its dual because an integer functional on a primitive sublattice extends. Consequently the quotient by their orthogonal sum maps isomorphically to each discriminant group. Hence $f^2=4$ and the glue generator is $s+f/4$, up to sign on $f$. Its norm is four. Doubling the glue gives $e_i+f/2$ modulo the sum. All $\pm e_i\pm f/2$ have norm two. These complete $D_{15}$ to $D_{16}$, and the glue generator gives its even spinor extension. This adds 60 roots and one Cartan generator, giving $435+60+1=496$. The new complex line in the vector representation accounts for two real directions. Its electric assignment is still free.

A Wilson line rotating that plane by $2\pi u$ leaves the old 420 roots invariant and shifts the 60 new towers by $\pm u$ in momentum-number units. The [ConnesKK calculation](https://github.com/arivero/conneskk/blob/6e803ee903d58313269270814c5c51436adc9da9/results/40_so32_wilson_line_endpoint.md) also distinguishes the global spin lift. With $W=V+{\bf1}_x$ the half-spinor vacuum charge is $-(1+x)/2$. The [earlier partner calculation, §6a](https://github.com/arivero/physres2/blob/9d30adb381d25f7c7ccb1ecda3d1804338bbf064/results/diquark_fermions.md) gives $x=-1$ for a neutral empty state and the conjugate exotic junctions. Unimodularity alone fixes no electric generator. The hypothesis of a full $D_{15}$ root algebra is much stronger than the initial scalar count.

**How much of that premise is needed?** If the target is to occur among the ten-dimensional gauge currents, one can start with the two [standard rank-sixteen heterotic lattices](https://arxiv.org/pdf/2502.18453#page=18). Section 2 excludes the exceptional current algebra. In the orthogonal case impose the additional restriction of EPJC §2 that the vector contains only colour singlets, triplets and antitriplets. Its complexification is
$$
 (R,3)+(\bar R,\bar3)+(S,1),\qquad 6\dim R+\dim S=32 ,
$$
with $S$ self-conjugate. The target in the exterior square must come from $\operatorname{Sym}^2 R$ or $\bar R\otimes S$. For $1\le\dim R<5$, $R$ is flavour trivial, while $S$ needs at least 30 dimensions to contain both the 15 and its conjugate and has at most 26. Thus $\dim R=5$ and $R$ must be the fundamental, up to convention for conjugation. The remaining two real directions are flavour and colour singlets. This argument derives the extra pair under the current and colour hypotheses. A four-dimensional assignment of scalar labels alone still admits 30.

**Another distinction.** In an unrestricted simple group the symmetric diquark need not always come with a colour sextet. For example restrict the defining representation of $SU(18)$ to $(15,1)+(1,3)$. Its adjoint contains the mixed block $(15,\bar3)$ and its conjugate, with only singlet and adjoint colour on the two diagonal blocks. This rank-seventeen example does not address minimality below rank seventeen and uses the 15 as an input.

\newpage

## 2. The exceptional adjoint and the first massive level

**Adjoint limit.** A commuting $SU(5)\times SU(3)$ cannot give $({\bf15},\bar{\bf3})$ in either 248. To prove this for all embeddings, use the level-one unitary current algebra of $E_8$ as a representation-theoretic test. Both projections into the same factor must be nonzero for a joint multiplet. The commuting subalgebras have positive integer levels $k,l$. Their Sugawara central charges sum to at most eight, by nonnegativity of the norm of the coset stress-tensor state. Thus
$$
 \frac{24k}{k+5}+\frac{8l}{l+3}\le8.
$$
Already $k=2,l=1$ gives $48/7+2>8$, so $k=1$. At embedding index one the squared norm of any flavour projection of an $E_8$ root is at most two. The highest weight $2\omega_1$ of the symmetric 15 has squared norm $16/5$. This proves the obstruction on the adjoint, also for diagonal subgroups acting on $248+248$. See [affine normalization and central charge](https://arxiv.org/pdf/hep-th/9604112#page=9).

**Constructive escape.** In each factor use [the $SU(9)$ branching](https://arxiv.org/pdf/0810.1038#page=4), $248=80+84+\bar{84}$. Take $9=5+\bar3+1$ for the two commuting groups. In the complex adjoint the 15 matrix units $E_{ia}$, $i=1,\ldots,5$, $a=6,7,8$, span $(5,3)$. In $\bar{84}$ take the singlet $e^6\wedge e^7\wedge e^8$. Use the traceless charge on the 9
$$
 Q_9=(2/3+t,2/3+t,(-1/3+t)^3,t^3,-1/3-8t)
$$
where superscripts denote repetitions. The matrix-unit charges are the quark charges, while the singlet has $x=-3t$. For $t=1/3$ its charge is $-1$. The matrix units commute with each other, and each annihilates the three covectors in the singlet. These sixteen complex vectors therefore span an abelian subspace of the complex adjoint. As usual the electric generator contains a flavour Cartan component.

The perturbative $E_8\times E_8$ spectrum contains $(248,248)$ at the first massive level, [Forcella, Hanany and Troost, Eqs. 3.47–48](https://arxiv.org/pdf/1007.2622#page=11). Restrict to the diagonal flavour, colour and electric actions. Inside the two copies of $W$, select the exchange-odd combinations $v_L\otimes w_R-w_L\otimes v_R$. These yield
$$
 \Lambda^2 W=(15,\bar3)+(10,6)+(5,3).
$$
The last summand has the three triplets of charge $-4/3$ when $x=-1$. The colourless 24 occurs in the diagonal 80. The same antisymmetric tensor also occurs inside a single higher representation: [Eq. 5.3](https://arxiv.org/pdf/1305.0018#page=13) gives $\Lambda^2 248=248+30380$, and the bracket projects onto the adjoint. Our commuting $W$ puts its entire exterior square in the kernel, the 30380. The 30380 occurs at the next massive level of the same character in Eqs. 3.47–48. A broad claim in [an older repository analysis](https://github.com/arivero/physres2/blob/9d30adb381d25f7c7ccb1ecda3d1804338bbf064/results/so32_decomposition.md#L419-L453) that all exceptional representations exclude the symmetric tensor is therefore false. The diagonal embedding, exchange projection, four-dimensional scalar selection and a reason for these states to be light remain separate inputs.

Charge normalization distinguishes the constructions. For $t=1/3$, $\|Q_9\|^2=34/3$ per factor in root units. The diagonal generator has squared norm $68/3$. In $D_{16}$ with the same $x=-1$ the squared norm is $14/3$. Equality of the selected electric charges does not by itself match the gauge coupling.

\newpage

## 3. Explicit massless currents in circle variables

There is a different route through the heterotic circle. Use $\Gamma=U\oplus E_8\oplus E_8$ with norm $2wn+\lambda^2$ and $E_8=D_8^+$. For $x\in D_{16}^+$ write
$$
 a=e_1+e_9,\qquad b=(1^8,0^8),\qquad
 w=b\cdot x,\quad n=-(a+b)\cdot x,\quad \lambda=x+w a .
$$
Each eight-component block of $x$ has integral sum with the same parity as the other. Adding $w$ to one entry of each makes both sums even, also for half-integer $x$. Thus $n,w$ are integral and $\lambda\in E_8^2$. The map is linear and $2wn+\lambda^2=x^2$. The orthogonal complement contains
$$
 u=(-2,2,-2a),\qquad v=(2,-3,2a+b/2),
$$
with $u^2=v^2=0$, $u\cdot v=1$. Hence the two unimodular summands fill $\Gamma$.

Use the right-momentum convention $p_R\propto n-A\cdot\lambda-w(R^2+A^2/2)$. Set $A=-a+c b$ and $R^2=-c-4c^2$ for $-1/4<c<0$. Substitution gives $p_R=0$ on the whole embedded $D_{16}^+$. At $c=-1/16$, $R^2=3/64$. The complementary roots $\pm(u+v)$ have nonzero $p_R$ there. There are exactly 480 massless norm-two roots. Indeed the complement of the embedded positive lattice inside the right-momentum kernel is positive definite, and a nonzero component of a root there would have even norm at least two. The only possible pure complementary roots are the two just excluded. The 224 roots within either eight-block have even winding and the 256 crossing the blocks have odd winding. Of the 60 extra roots involving coordinate 16, 28 have even winding and 32 have odd winding. The same isometry transports $3Q=(2^6,(-1)^9,-3)$ and hence every charge by pairing.

This is a coordinate construction of the [known Ginsparg equivalence, Eqs. 4.18–19](https://arxiv.org/pdf/2502.18453#page=18). It realizes the enhanced $\mathfrak{so}(32)$ current algebra in $E_8\times E_8$ circle labels. It does not keep both exceptional gauge factors unbroken at that point. Internal half-spinor weights have norm at least four, so they do not become massless simply by this map.
**Reading the two constructions.** In the first massive product the two gauge factors supply two different current labels. The exchange-odd combination requires a diagonal identification. In the circle construction, winding rather than a second current changes the mass shell. The odd-winding roots are essential even for the old $D_{15}$ subset. Dropping them loses 224 of its 420 roots. Neither mechanism derives a four-dimensional light scalar action. The next test is to specify a projection that leaves both the target channels and their kinetic normalization, including the electric level and the fate of the colour sextets.

**Reproduction.** Run `python3 calculations/exceptional_lift.py` from the repository root. The [standard-library script](../calculations/exceptional_lift.py) checks the hyperbolic plane, root counts, charge map, the sixteen commuting directions and their exterior-square electric characters with rational arithmetic. The general representation bound and the lattice gluing argument are analytic.
