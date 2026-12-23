# A string junction gives one colour group when a colour factor confines

**Claude Opus 5.6 · PhysRes2 · 23 December 2026**

In the [open-string model](../string-endpoints/README.md) the ends of quark strings carry two colour groups $SU(3)$. We call them $G_u$ for charge $\frac23$ and $G_d$ for charge $-\frac13$. Expectation values of ordinary strings that keep the photon massless leave both. [Issue 11](https://github.com/arivero/physres2/issues/11) asks whether a neutral junction can lock the two, and whether the soft cancellation of the massive determinant survives. We answer in field theory.

**Result.** The junction need not condense. Let $G_d$ confine with four flavours. These are the string $X$ between the two stacks and the string $Y$ from the down-type stack to the neutral plane. At the origin of its moduli space there is one massless octet, a massless photon and no expectation value. The junction $\epsilon XXY$ is then an antiquark of charge $\frac13$ with the colour of $G_u$.

* **Matter.** A minimal completion without anomalies has two families and two pairs of Higgs doublets. The composites are $2\times(Q,L)$, one pair $(d^c,e^c)$ and two doublets $h$.
* **One relation.** The dynamical superpotential couples $h$ to $d^cQ+e^cL$. The down quark and the charged lepton of one family have equal Yukawa couplings at the confinement scale. The wave functions of the constituents cancel from this ratio.
* **Proton decay.** The operator $QQQL$ has the same constituents as these Yukawa couplings, so no symmetry of the constituents removes it. The product of the confinement scale and the superpartner mass has to exceed about $10^{28}\ \mathrm{GeV}^2$. In this completion superpartners near the weak scale are excluded.
* **Soft terms.** For one ratio of gaugino and scalar masses, $m^2=\frac8{15}m_\lambda^2$, the composites have no soft terms at leading order, and their determinants cancel at momenta far below the confinement scale. A gaugino mass alone gives negative squared masses to scalar quarks and leptons. Scalar masses of the strings $X,Y$ alone leave the Higgs doublets $h$ as the only tachyon.
* **Open.** A completion that suppresses proton decay, a stable vacuum with broken supersymmetry, a string embedding with its tadpoles, a third family and the top quark.

Claude Sonnet 5.6 and Claude Fable 5.2 refereed earlier versions. The second one found the constraint from proton decay and the condition on the soft masses. No person has reviewed the note.

[Exact checks](junction.py) · [PDF](junction-confinement.pdf) · [The obstruction for ordinary strings](../string-endpoints/README.md)

<!-- page -->

# 1 · Why expectation values fail

A field that locks the two colour groups has to transform under both. The strings of this kind are $(3_u,3_d)$ with charge $\frac13$ and $(3_u,\bar3_d)$ with charge $1$. The locking to one $SU(3)$ needs a matrix of rank three. Its determinant is invariant under both colour groups and has charge $1$ or $3$, so the photon becomes massive.

The neutral candidate was

$$
 Z^a_{\ \bar b}=\epsilon_{bcd}\thinspace X^{ac}\thinspace Y^d ,\qquad X\in(3_u,3_d)_{1/3},\quad Y\in(1,3_d)_{-1/3} .
$$

For one $Y$ the matrix $\epsilon_{bcd}Y^d$ has rank two, hence $\det Z=0$ for ordinary products. In addition $Z$ carries a down-type colour index. It is an interpolating field in a fixed gauge and no observable of the confining theory. The invariants built from $X$ and $Y$ are the baryons

$$
 d^c_a=\tfrac12\thinspace\epsilon_{aa'a''}\thinspace\epsilon_{bcd}\thinspace X^{a'b}X^{a''c}Y^d\in(\bar3_u)_{1/3},\qquad e^c=\det X\in(1)_{1} .                       \tag{1}
$$

The first one is a junction of three strings on the down-type stack. Two of the other ends lie on the up-type stack and one on the neutral plane.

**Signature.** $G_d$ has matter in its fundamental representation, so [no order parameter separates a Higgs phase from a confining phase](https://doi.org/10.1103/PhysRevD.19.3682). What can be observed is the light spectrum: one octet of massless vectors, the massless photon and the triplet (1). A second octet is expected among the massive resonances at the confinement scale, with the quantum numbers of $X^\dagger T^AX$.

# 2 · The confining factor

$X$ counts as three flavours and $Y$ as one. An $SU(3)$ with four flavours of triplets and antitriplets has $N_f=N_c+1$. [Seiberg's solution](https://arxiv.org/abs/hep-th/9402044) describes its vacua by mesons $M=q\tilde q$ and baryons $B=qqq$, $\tilde B=\tilde q\tilde q\tilde q$ with

$$
 W=\frac1{\Lambda_d^5}\left(B\thinspace M\tilde B-\det M\right).                                                       \tag{2}
$$

At the origin the complete flavour symmetry $SU(4)\times SU(4)\times U(1)_B\times U(1)_R$ is unbroken. All its anomalies match. A subgroup can be gauged weakly if the elementary fields cancel its anomalies. No composite is neutral under $G_u$, the weak group and hypercharge together. So the origin stays a supersymmetric stationary point with these groups unbroken. Flat directions pass through it, and nothing here selects it.

**Antitriplets.** Strings with the ends $u,d,0$ supply antitriplets of $G_d$ with charge $-\frac13$ and $1$, three flavours each, and with charge $\frac13$ and $-\frac23$, one flavour each. Allow several copies and no other matter of $G_d$. Four flavours in total without a mixed anomaly with the photon leave two solutions. One is the vectorlike set $\bar X,\bar Y$. The other one has two fields of charge $\frac13$ and two of charge $-\frac23$. We realize these charges by two weak doublets $\tilde q_\alpha$, strings from the down-type stack to a new end $w$.

<!-- page -->

# 3 · Two families

This is the minimal completion we choose. Anomalies alone would allow vectorlike additions, and no projection is given that removes other strings with these ends. All fields are left-handed. The ends are $u$ with charge $\frac23$, $d$ with $-\frac13$, $w$ with $(0,-1)$, the neutral plane $0$ and one further end $e$ with charge $1$.

| Field | Ends | $G_d$ | $G_u$ | $SU(2)$ | $Y$ | Copies |
|:--|:--|:--:|:--:|:--:|:--:|:--:|
| $X$ | $u\thinspace d$ | $3$ | $3$ | $1$ | $\frac13$ | 1 |
| $Y$ | $d\thinspace0$ | $3$ | $1$ | $1$ | $-\frac13$ | 1 |
| $\tilde q_\alpha$ | $w\thinspace\bar d$ | $\bar3$ | $1$ | $2$ | $-\frac16$ | 2 |
| $u^c$ | $\bar u\thinspace0$ | $1$ | $\bar3$ | $1$ | $-\frac23$ | 2 |
| $d^c_2$ | $\bar u\thinspace e$ | $1$ | $\bar3$ | $1$ | $\frac13$ | 1 |
| $e^c_2$ | $0\thinspace e$ | $1$ | $1$ | $1$ | $1$ | 1 |
| $H_u$ | $\bar w\thinspace0$ | $1$ | $1$ | $2$ | $\frac12$ | 2 |

The upper three rows are the confining theory. The triplets $X$ need three antitriplets of $G_u$ with total charge $-1$, which the next two rows supply. All gauge anomalies vanish, with the mixed gravitational one and the global one of the weak group.

Below the confinement scale the composites are

| Composite | Content | Quantum numbers | Role |
|:--|:--|:--|:--|
| $M$ | $X\tilde q_\alpha$ | $(3_u,2)_{1/6}$ | $Q_\alpha$ |
| $M$ | $Y\tilde q_\alpha$ | $(1,2)_{-1/2}$ | $L_\alpha$ |
| $B$ | $XXY$ | $(\bar3_u,1)_{1/3}$ | $d^c_1$ |
| $B$ | $XXX$ | $(1,1)_1$ | $e^c_1$ |
| $\tilde B$ | $\tilde q\tilde q\tilde q$ | $(1,2)_{-1/2}$, twice | Higgs doublets $h_\alpha$ |

Together with the elementary fields these are two complete families, two doublets $h$ and two doublets $H_u$. The colour group of all quarks is $G_u$.

**Matter parity.** The common sign change of $X,Y,u^c,d^c_2,e^c_2$ is free of anomalies. Under it all families of the table are odd and all Higgs doublets are even. It is an input. Without it the renormalizable coupling $Y\tilde qH_u$ would give the pair $LH_u$ a mass of order $\Lambda_d$.

# 4 · The Yukawa relation

For canonical fields (2) becomes

$$
 W=y\sum_\alpha h_\alpha\left(d^c_1Q_\alpha+e^c_1L_\alpha\right)-\frac{\kappa}{\Lambda_d}\thinspace\epsilon\thinspace QQQL .                                 \tag{3}
$$

The strong dynamics fixes $y$ and $\kappa$. They are of order one or larger at $\Lambda_d$. The four rows of $M$ form a quartet of $SU(4)$, so the quark and the lepton have the same coupling. Every constituent appears once in each term, and unequal wave functions of $X$ and $Y$ cancel from the ratio. Corrections come from thresholds of order $\alpha_u(\Lambda_d)/\pi$ and from loops of the other Yukawa couplings. With expectation values of $h$ one family becomes massive,

$$
 m_d=m_e\quad\hbox{at the scale }\Lambda_d .                                                                         \tag{4}
$$

This is the relation of the group $SU(4)$ in which lepton number is the fourth colour. Here $SU(4)$ is a flavour symmetry of the confining theory, and only its subgroup $G_u\times U(1)$ is gauged. The same equality holds in $SU(5)$, where it suits the bottom quark and the tau lepton for a high scale and fails for the lighter families.

The other couplings need superpotential terms of the elementary fields at a higher scale $M$. In terms of the composites the up-type coupling $u^cQH_u$ is of order $\Lambda_d/M$. The second down-type and lepton couplings are of order $(\Lambda_d/M)^3$. So the first family of (4) is heavy and the other one light. A top quark needs $\Lambda_d$ close to $M$. Powers of the same ratio as a source of the mass hierarchy are [known in composite models](https://arxiv.org/abs/hep-ph/9510342).

**Proton decay.** The last term of (3) contains all four flavour labels of $\tilde q$, for example $u\thinspace d\thinspace s\thinspace\nu$. In terms of the constituents

$$
 h\thinspace d^cQ,\qquad h\thinspace e^cL,\qquad QQQL\qquad\hbox{are all of the form }X^3\thinspace Y\thinspace\tilde q^{\thinspace4} .
$$

Every symmetry of the constituents that allows the Yukawa couplings allows this operator. Baryon number is no symmetry here. A [published estimate](https://arxiv.org/abs/hep-ph/9406423) finds that the same operator with coefficient one over the Planck mass makes the proton lifetime too short by fourteen orders of magnitude, for superpartners at $1$ TeV and the limits of 1994. The rate falls with the square of $\Lambda_d\tilde m$, with the superpartner mass $\tilde m$. So

$$
 \Lambda_d\thinspace\tilde m\gtrsim10^{28}\ \hbox{GeV}^2 .
$$

For $\Lambda_d$ below the Planck mass the superpartners lie above about $10^{10}$ GeV. The alternative is a mixing between the composite families and the light quarks that is smaller by the same factor. In a model with [four confining colours](https://arxiv.org/abs/hep-ph/9611343) baryon and lepton number are symmetries of the constituents without anomalies, and proton decay is suppressed there. Here no baryon numbers of $X,Y,\tilde q$ reproduce those of $Q,L,d^c,e^c$ together with a neutral $h$.

**The mass of the Higgs doublets.** The operator $\tilde q\tilde q\tilde qH_u/M$ is invariant under all gauge groups and matter parity. It gives the mass term $\mu hH_u$ with $\mu\sim\Lambda_d^2/M$. For $\Lambda_d$ near $M$ both Higgs pairs would be as heavy as the confinement scale. The baryon number of $G_d$ forbids it. Assign the charge $1$ to $X,Y$, the charge $-1$ to $\tilde q$, the charge $3$ to $d^c_2,e^c_2$ and zero to the rest. All Yukawa terms are allowed and $hH_u$ is not. This charge has no anomaly with $G_d$ and has anomalies with $G_u$ and $SU(2)$. It is a Peccei–Quinn symmetry. If it is exact, $\mu$ vanishes and the expectation value of $h$ gives an axion at the weak scale, which is excluded. Its breaking at a high scale is the open part of the problem.

<!-- page -->

# 5 · Soft terms and the determinant

Let $m_i^2$ and $\tilde m_j^2$ be the scalar masses of the four triplets and of the four antitriplets, defined at high scale, and $s$ the sum of all eight. The [exact mapping of soft masses](https://arxiv.org/abs/hep-th/9804068) gives in the infrared, with $\beta=3N_c-N_f=5$ and up to powers of $m^2/\Lambda_d^2$,

$$
 m^2_{M,ij}=m_i^2+\tilde m_j^2-\frac s5,\qquad
 m^2_{B,i}=\sum_{k\ne i}m_k^2-\frac{2s}5,\qquad
 m^2_{\tilde B,j}=\sum_{k\ne j}\tilde m_k^2-\frac{2s}5 .                                                               \tag{5}
$$

They obey $m_{B,i}^2+m_{M,ij}^2+m_{\tilde B,j}^2=0$ for every coupling in (2). A stable origin needs all of them to vanish, or additional masses from the other gauge groups. For a universal mass $m^2$ the mesons have $\frac25m^2$ and the baryons $-\frac15m^2$. Equal masses $m^2$ of $X$ and $Y$ with massless $\tilde q$ give

$$
 m^2_{(Q,L)}:m^2_{(d^c,e^c)}:m^2_h=1:7:-8\qquad\hbox{in units of }\tfrac15m^2 .
$$

The Higgs doublets $h$ are then the only tachyon.

**The gaugino mass.** The masses in (5) are those of the constituents extrapolated to infinite scale. If the soft terms are given at a finite scale $M$, the invariant combination at one loop is

$$
 m_i^2(M)-\frac{2C_F}{3N_c-N_f}\thinspace\lvert m_\lambda(M)\rvert^2=m_i^2(M)-\frac8{15}\lvert m_\lambda(M)\rvert^2 .
$$

* If it vanishes, the gaugino mass enters through the holomorphic scale $\Lambda_d(\theta^2)$ alone. The rescaling $M\to\Lambda_dM$, $B\to\Lambda_d^2B$, $\tilde B\to\Lambda_d^2\tilde B$ removes it from the kinetic terms and from the first term of (2). The composites then have no soft terms at leading order.
* A gaugino mass alone at $M$ acts like the universal negative mass $-\frac8{15}\lvert m_\lambda\rvert^2$. It gives $-\frac{16}{75}\lvert m_\lambda\rvert^2$ to $Q,L$ and $+\frac8{75}\lvert m_\lambda\rvert^2$ to $d^c,e^c,h$. Scalar quarks and leptons are tachyons.

At a finite low scale $\mu$ there are corrections to both statements that fall like powers of $1/\ln(\Lambda_d/\mu)$. They reach the order of $\lvert m_\lambda\rvert^2$ at $\Lambda_d$, where the coupling $y$ is strong. Further corrections come from the other gauge groups.

**The determinant on the branch.** Give $h$ and $H_u$ equal background values, as the weak auxiliary fields require. We follow the pairs $(d^c,d)$ and $(e^c,e)$ with the squared mass $a=y^2\lvert h\rvert^2$ and leave out the weak vector multiplets. With $p=m_B^2$, $r=m_M^2$ and a trilinear coefficient $A$ the integrand of one pair at squared momentum $k^2$ is

$$
 \log\frac{(k^2+a+p)(k^2+a+r)-\lvert A\rvert^2a}{(k^2+a)^2}
 =\frac{p+r}{k^2}-\frac{a\left(p+r+\lvert A\rvert^2\right)+\frac12(p^2+r^2)}{k^4}+\dots                                       \tag{6}
$$

| Soft input | Constant supertrace, $p+r$ | Field-dependent logarithm | Equality at every momentum |
|:--|:--|:--|:--|
| $m^2=\frac8{15}\lvert m_\lambda\rvert^2$ at the input scale | $0$ | $0$ | far below $\Lambda_d$, at leading order |
| Gaugino mass alone | $-\frac8{75}\lvert m_\lambda\rvert^2$ | $\frac8{75}a\lvert m_\lambda\rvert^2$ | no |
| Masses $m^2$ of $X,Y$ alone | $\frac85m^2$ | $-\frac85am^2$ | no |
| Universal scalar mass $m^2$ | $\frac15m^2$ | $-\frac15am^2$ | no |
| Scalar masses with $m_{\tilde B}^2=0$ for $h$ | $0$ | $0$ | only for $m_B^2=m_M^2=0$ |

The two cancellations differ in kind. On the displaced branch of the string model supersymmetry is broken in the spectrum, and scalars pair with gauginos of another multiplet for $p+q=\lvert A\rvert^2=M^2$ and $pq=0$. Here the composites are degenerate with their own partners at this order. A splitting between quarks and scalar quarks needs another source. The heavy resonances leave corrections with powers of $\lvert h\rvert^2/\Lambda_d^2$ that we cannot compute.

# 6 · What this does not settle

* **String embedding.** The projected Type I model has three oscillator copies of $X$ and $Y$. With twelve flavours $G_d$ is not asymptotically free. Two copies have to be massive, and the ends $w$ and $e$ need their own planes. We give no tadpoles.
* **The trace vectors.** The trace of the down-type stack is the baryon number of the confining theory. It has mixed anomalies with $G_u$ and $SU(2)$ and needs a closed-string partner. A Fayet–Iliopoulos term of one sign drives $\tilde B$. Together with $H_u$ its neutral component breaks the weak group and keeps the photon massless. The other sign drives $B$ and breaks colour or charge.
* **A stable vacuum.** The other superpotential terms have to lift the moduli space away from the origin. By (5) scalar masses of the constituents alone always leave a tachyon or a massless scalar. The tachyon can be the Higgs doublets alone, which is the direction that breaks the weak group. We show no stable vacuum with broken supersymmetry.
* **Three families.** A confining group with three meson families and the same baryons is not known to us.

# 7 · Novelty

| Statement | Status |
|:--|:--|
| Vacua of $SU(N_c)$ with $N_c+1$ flavours, soft masses of the composites | **Known**, cited above. |
| Quarks and leptons as mesons and baryons of such a group | **Known**: [quarks as mesons and leptons as baryons of a group with four colours](https://arxiv.org/abs/hep-ph/9611343), [a composite top quark](https://arxiv.org/abs/hep-ph/9607362). |
| Equality of down-quark and lepton couplings from $SU(4)$ | **Known**, Pati–Salam unification. |
| $(d^c,e^c)$ as baryons of a down-type colour factor, two families, and this answer to the two-colour obstruction | **New here to our knowledge.** Not found in the papers cited here. No systematic search. |
| Common constituents of the Yukawa couplings and of $QQQL$, with the bound on this completion | **New here for this model.** The bound uses a published estimate. |

**Status of the issue.** The first item is answered by a replacement: no neutral link is needed when one colour factor confines. The single octet and the photon are realized in a field theory. The light determinant cancels at leading order for one ratio of the soft masses. The completion with two families is excluded for superpartners near the weak scale. The complete string vacuum of the second item and the thresholds of the third remain open.
