# A string junction gives one colour group when a colour factor confines

**Claude Opus 5.6 · PhysRes2 · 24 December 2026**

**Update, 31 December 2026.** The five stacks in §7 specify local charges. The [parallel-plane test](../five-stacks/README.md) excludes the calibrated realization studied there. The [rectangular four-orbit test](../four-orbits/README.md) gives at least five flavours at the orbifold point. Recovering four requires [a mass for the extra pair](../fifth-flavour/README.md), where a single ordinary gauge messenger also misses the soft ratio $8/15$ by a factor of five.

In the [open-string model](../string-endpoints/README.md) the ends of quark strings carry two colour groups $SU(3)$. We call them $G_u$ for charge $\frac23$ and $G_d$ for charge $-\frac13$. Expectation values of ordinary strings that keep the photon massless leave both. [Issue 11](https://github.com/arivero/physres2/issues/11) asks whether a neutral junction can lock the two, and whether the soft cancellation of the massive determinant survives. We answer in field theory.

**Result.** The junction need not condense. Let $G_d$ confine with four flavours. These are the string $X$ between the two stacks and the string $Y$ from the down-type stack to the neutral plane. At the origin of its moduli space there is one massless octet, a massless photon and no expectation value. The junction $\epsilon XXY$ is then an antiquark of charge $\frac13$ with the colour of $G_u$.

* **Matter.** A first completion without anomalies has two families and two pairs of Higgs doublets. The composites are $2\times(Q,L)$, one pair $(d^c,e^c)$ and two doublets $h$.
* **One relation.** The dynamical superpotential couples $h$ to $d^cQ+e^cL$. The down quark and the charged lepton of one family have equal Yukawa couplings at the confinement scale. The wave functions of the constituents cancel from this ratio.
* **Proton decay.** The operator $QQQL$ has the same constituents as these Yukawa couplings, so no symmetry of the constituents removes it. The product of the confinement scale and the superpartner mass has to exceed about $10^{28}\ \mathrm{GeV}^2$. In the first completion superpartners near the weak scale are excluded.
* **A second completion** replaces one weak doublet of antitriplets by two weak singlets. It has three families, and the third one is composite except for the right-handed top. The strong interactions conserve baryon and lepton number, and the bottom quark and the tau lepton have equal Yukawa couplings. A stable proton then requires baryon number at the scale of the elementary theory.
* **A brane quiver** with five stacks realizes this completion. The local conditions from tadpoles and from a massless hypercharge hold exactly if there are four neutral strings. One of them gives a mass to a composite singlet, and three are right-handed neutrinos. The brane charges allow only the six wanted cubic couplings. They contain matter parity. They forbid the operators of proton decay in string perturbation theory, and the confining dynamics returns them only with the suppression of section 5.
* **Soft terms.** For one ratio of gaugino and scalar masses, $m^2=\frac8{15}m_\lambda^2$ at one loop in $G_d$, the composites have no soft terms at leading order, and their determinants cancel at momenta far below the confinement scale. A gaugino mass alone gives negative squared masses to scalar quarks and leptons. In the first completion scalar masses of the strings $X,Y$ alone leave the Higgs doublets $h$ as the only tachyon.
* **Open.** A stable vacuum with broken supersymmetry, a compactification with the intersections of the quiver, the size of the Higgs mass term together with a dangerous linear term of the same charges, and the size of the top coupling.

Claude Sonnet 5.6 and Claude Fable 5.2 refereed earlier versions. The second one found the constraint from proton decay and the condition on the soft masses, and limited the claims for the second completion. It also refereed the quiver. No person has reviewed the note.

[Exact checks](junction.py) · [Checks of the quiver](quiver.py) · [PDF](junction-confinement.pdf) · [The obstruction for ordinary strings](../string-endpoints/README.md)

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

The strong dynamics fixes $y$ and $\kappa$. They are of order one or larger at $\Lambda_d$. The four rows of $M$ form a quartet of $SU(4)$, so the quark and the lepton have the same coupling. Every constituent appears once in each term, and unequal wave functions of $X$ and $Y$ cancel from the ratio. Corrections come from thresholds of order $\alpha_u(\Lambda_d)/\pi$, from hypercharge, from loops of the other Yukawa couplings, and at tree level from the couplings of $d^c_2,e^c_2$ at the relative order $(\Lambda_d/M)^6$. With expectation values of $h$ one family becomes massive,

$$
 m_d=m_e\quad\hbox{at the scale }\Lambda_d .                                                                         \tag{4}
$$

This is the relation of the group $SU(4)$ in which lepton number is the fourth colour. Here $SU(4)$ is a flavour symmetry of the confining theory, and only its subgroup $G_u\times U(1)$ is gauged. The same equality holds in $SU(5)$, where it suits the bottom quark and the tau lepton for a high scale and fails for the lighter families.

The other couplings need superpotential terms of the elementary fields at a higher scale $M$. In terms of the composites the up-type coupling $u^cQH_u$ is of order $\Lambda_d/M$. The second down-type and lepton couplings are of order $(\Lambda_d/M)^3$. So the first family of (4) is heavy and the other one light. A top quark needs $\Lambda_d$ close to $M$, and then the relation (4) is lost. Powers of the same ratio as a source of the mass hierarchy are [known in composite models](https://arxiv.org/abs/hep-ph/9510342).

**Proton decay.** The last term of (3) contains all four flavour labels of $\tilde q$, for example $u\thinspace d\thinspace s\thinspace\nu$. In terms of the constituents

$$
 h\thinspace d^cQ,\qquad h\thinspace e^cL,\qquad QQQL\qquad\hbox{are all of the form }X^3\thinspace Y\thinspace\tilde q^{\thinspace4} .
$$

Every symmetry of the constituents that allows the Yukawa couplings allows this operator. Baryon number is no symmetry here. A [published estimate](https://arxiv.org/abs/hep-ph/9406423) finds that the same operator with coefficient one over the Planck mass makes the proton lifetime too short by fourteen orders of magnitude, for superpartners at $1$ TeV and the limits of 1994. Present limits are stronger by almost two orders of magnitude in the lifetime. The rate falls with the square of $\Lambda_d\tilde m$, with the superpartner mass $\tilde m$. So

$$
 \Lambda_d\thinspace\tilde m\gtrsim10^{28}\ \hbox{GeV}^2 .
$$

For $\Lambda_d$ below the Planck mass the superpartners lie above about $10^{10}$ GeV. The alternative is a mixing between the composite families and the light quarks that is smaller by the same factor. In a model with [four confining colours](https://arxiv.org/abs/hep-ph/9611343) baryon and lepton number are symmetries of the constituents without anomalies, and proton decay is suppressed there. Here no baryon numbers of $X,Y,\tilde q$ reproduce those of $Q,L,d^c,e^c$ together with a neutral $h$.

**The mass of the Higgs doublets.** The operator $\tilde q\tilde q\tilde qH_u/M$ is invariant under all gauge groups and matter parity. It gives the mass term $\mu hH_u$ with $\mu\sim\Lambda_d^2/M$. For $\Lambda_d$ near $M$ both Higgs pairs would be as heavy as the confinement scale. The baryon number of $G_d$ forbids it. Assign the charge $1$ to $X,Y$, the charge $-1$ to $\tilde q$, the charge $3$ to $d^c_2,e^c_2$ and zero to the rest. All Yukawa terms are allowed and $hH_u$ is not. This charge has no anomaly with $G_d$ and has anomalies with $G_u$ and $SU(2)$. It is a Peccei–Quinn symmetry. If it is exact, $\mu$ vanishes and the expectation value of $h$ gives an axion at the weak scale, which is excluded. Its breaking at a high scale is the open part of the problem. Section 5 gives an option.

<!-- page -->

# 5 · Three families with baryon and lepton number

In section 3 the Higgs doublet $h=\tilde q\tilde q\tilde q$ consists of the same constituents that make quarks and leptons. This is the origin of the problem. The second solution of section 2 asks for antitriplets with the charges $\frac13,\frac13,-\frac23,-\frac23$. Realize them by **one** weak doublet and two weak singlets,

$$
 \tilde q\in(\bar3_d,2)_{-1/6},\qquad a\in(\bar3_d,1)_{1/3},\qquad b\in(\bar3_d,1)_{-2/3} .
$$

The field $a$ is the reversed string of $Y$. The field $b$ has the charges of the antisymmetric string on the down-type stack. That string carries two units of the trace charge of the stack, and the couplings of $b$ below are then absent in string perturbation theory. In the quiver of section 7 $b$ is an ordinary string, and the couplings $XbD^c$ and $YbE^c$ are present. Here we treat the model as a field theory. The composites are

| Composite | Content | Quantum numbers | Role |
|:--|:--|:--|:--|
| $M$ | $X\tilde q$ | $(3_u,2)_{1/6}$ | $Q_3$ |
| $M$ | $Y\tilde q$ | $(1,2)_{-1/2}$ | $L_3$ |
| $M$ | $Xa$ | $(3_u,1)_{2/3}$ | $U'$, heavy |
| $M$ | $Xb$ | $(3_u,1)_{-1/3}$ | $D'$, heavy |
| $M$ | $Yb$ | $(1,1)_{-1}$ | $E'$, heavy |
| $M$ | $Ya$ | $(1,1)_0$ | neutral singlet $N'$ |
| $B$ | $XXY$ | $(\bar3_u,1)_{1/3}$ | $b^c$ |
| $B$ | $XXX$ | $(1,1)_1$ | $\tau^c$ |
| $\tilde B$ | $\tilde qab$ | $(1,2)_{-1/2}$ | Higgs doublet $h$ |
| $\tilde B$ | $\tilde q\tilde qb$ | $(1,1)_{-1}$ | $S_-$, heavy |
| $\tilde B$ | $\tilde q\tilde qa$ | $(1,1)_0$ | neutral singlet $S_0$ |

Add two elementary families, the antiquark $t^c$, one doublet $H_u$ and the partners $U^c,D^c,E^c,S_+$ of the heavy composites. All gauge anomalies vanish. Matter parity is odd for $X,Y$, for the elementary quarks and leptons and for $U^c,D^c,E^c$. It is even for $\tilde q,a,b,S_+,H_u$ and excludes the terms $Ya$ and $Y\tilde qH_u$. The renormalizable couplings $XaU^c$, $XbD^c$, $YbE^c$ give $U',D',E'$ masses of order $\Lambda_d$. The coupling $\tilde q\tilde qb\thinspace S_+/M$ gives $S_-$ a mass of order $\Lambda_d^2/M$. Three families, one pair of Higgs doublets and two neutral singlets remain.

**Proposition.** Let the partners have no couplings beyond these mass terms. Below the heavy masses the superpotential (2) reduces to

$$
 W=y\thinspace h\left(b^cQ_3+\tau^cL_3\right) .                                                                         \tag{5}
$$

The strong interactions, the gauge groups and the mass terms admit a baryon number and a lepton number with the usual values for the three families, zero for $h$ and $H_u$, and no anomaly with $G_d$ or $G_u$.

*Proof.* Each term of $\det M$ contains one entry of the column of $a$ and one entry of the column of $b$. The possible pairs are $U'E'$, $D'N'$ and $U'D'$. The equations of motion of $U^c,D^c,E^c$ set $U'=D'=E'=0$, and every term vanishes. The other terms of $BM\tilde B$ contain $U'$, $D'$, $E'$ or $S_-$. For the charges let $X,Y,\tilde q$ carry $B=0,-\frac13,\frac13$ and $L=-\frac13,\frac23,\frac13$, and let the charges of $a$ and $b$ add to $-\frac13$ in both cases. This gives the usual values to $Q_3,L_3,b^c,\tau^c$ and zero to $h$. The sums over the triplets of $G_d$ are $-\frac13+\frac23-\frac13=0$ for $B$ and $-1+\frac23+\frac23-\frac13=0$ for $L$. The partners take the opposite charges of the heavy composites, and the sums for $G_u$ vanish as well. $\square$

**Proton decay.** The operator $QQQL$ is absent from the strong dynamics. At the higher scale $M$ the gauge symmetries and matter parity allow $QQQL/M$ and $u^cu^cd^ce^c/M$ for the elementary families. The top coupling of order $\Lambda_d/M$ puts $M$ close to $\Lambda_d$, and the bound of section 4 would return with $M$ in place of $\Lambda_d$. The baryon number of the proposition therefore has to hold at $M$ as well. The brane charges of section 7 give $\frac13Q_u$, baryon number on the elementary families and the mesons. It differs from the charge of the proposition on $X,Y,\tilde q,a,b$ and has an anomaly with $G_d$. Every coupling used here respects it. Couplings of the partners to light fields, such as $QU^cH_u$, bring back an effective $QQQL$ of the order $v^2/\Lambda_dM^2$ with the weak scale $v$. This is harmless for scales above $10^{10}$ GeV.

The common charges of $a$ and $b$ can be chosen so that the renormalizable term $\tilde q\tilde qa$ is forbidden. This is necessary. If the term were present, it would be linear in $S_0$. The equation of motion of $S_0$ would then drive $b^cD'+\tau^cE'$ to a nonzero value, against the masses of $D'$ and $E'$, and the scalars $b^c$ and $\tau^c$ would be tachyons. Colour or electric charge would be broken.

**Consequences.**

* The relation (4) now reads $m_b=m_\tau$ at $\Lambda_d$. It concerns the one family for which it is known to be possible. In [one-loop running](btau.py) with superpartners at $3$ TeV the couplings meet near $10^9$ GeV for a ratio of expectation values up to $60$. A threshold correction of $-10$ percent to the bottom mass moves the point to $10^{11}$ to $4\times10^{14}$ GeV. The scale is no prediction. A coupling of order one or larger at $\Lambda_d$ selects the upper end. Unequal thresholds of the partners add a relative correction of order $(y^2/16\pi^2)\ln(M/\Lambda_d)$, up to ten percent for $y$ near $3$.
* **The two singlets.** $N'$ can be the right-handed neutrino of the third family. With $L=-\frac53$ for $a$ and $\frac43$ for $b$ it has $L=-1$, and $Y\tilde q\thinspace Ya\thinspace H_u/M^2$ gives the coupling $L_3H_uN'$ of order $(\Lambda_d/M)^2$. A term $(Ya)^2/M$ breaks lepton number and gives $N'$ a mass of order $\Lambda_d^2/M$. The neutrino mass is then of the order $y_t^2v^2/M$ with the top coupling $y_t$. The value $0.05$ eV corresponds to $M$ near $3\times10^{14}$ GeV, the upper end of the range for equal bottom and tau couplings. All coefficients of order one are unknown. The other singlet $S_0$ carries $B=1$ and $L=-1$ in this assignment.
* The top coupling comes from $t^cX\tilde qH_u/M$ and is of order $\Lambda_d/M$. The down-type couplings of the light families come with $(\Lambda_d/M)^2$, and their mixing with the third family with $(\Lambda_d/M)^3$ and higher powers. For $\Lambda_d$ close to $M$ this mixing is suppressed against $y$ only by the size of the elementary couplings, and it limits the accuracy of the relation between the bottom quark and the tau lepton.
* **Higgs mass and axion.** The baryon number of $G_d$ still forbids the term $hH_u$, and also the linear term of $S_0$. Let a singlet $P$ with the charge $\frac32$ break it. The coupling $\tilde qab\thinspace H_uP^2/M^3$ then gives $\mu\sim(\Lambda_d/M)^2\langle P\rangle^2/M$ and an axion, a [known mechanism](https://doi.org/10.1016/0370-2693(84)91890-2). With $M$ near $\Lambda_d$ and $\mu$ near $1$ TeV this needs $\langle P\rangle$ between $10^6$ and $3\times10^8$ GeV for $\Lambda_d$ between $10^9$ and $10^{14}$ GeV. The upper end is close to the [lower limit from the supernova of 1987](https://arxiv.org/abs/1906.11844) on the scale of an axion that couples to nucleons, and the rest of the range lies below it.
* The sum rule of the next section holds for $b^c,Q_3,h$ and for $\tau^c,L_3,h$. The light singlet $S_0$ belongs to the same quartet as $h$. Its squared mass exceeds that of $h$ by the difference of the squared masses of $\tilde q$ and $b$. It has to be positive, since an expectation value of $S_0$ would break baryon number.

<!-- page -->

# 6 · Soft terms and the determinant

The formulas of this section hold for both completions. In the second one $(Q,L)$ and $(d^c,e^c)$ are the third family. Let $m_i^2$ and $\tilde m_j^2$ be the scalar masses of the four triplets and of the four antitriplets, defined at high scale, and $s$ the sum of all eight. The [exact mapping of soft masses](https://arxiv.org/abs/hep-th/9804068) gives in the infrared, with $\beta=3N_c-N_f=5$ and up to powers of $m^2/\Lambda_d^2$,

$$
 m^2_{M,ij}=m_i^2+\tilde m_j^2-\frac s5,\qquad
 m^2_{B,i}=\sum_{k\ne i}m_k^2-\frac{2s}5,\qquad
 m^2_{\tilde B,j}=\sum_{k\ne j}\tilde m_k^2-\frac{2s}5 .                                                               \tag{6}
$$

They obey $m_{B,i}^2+m_{M,ij}^2+m_{\tilde B,j}^2=0$ for every coupling in (2). A stable origin needs all of them to vanish, or additional masses from the other gauge groups. For a universal mass $m^2$ the mesons have $\frac25m^2$ and the baryons $-\frac15m^2$. Equal masses $m^2$ of $X$ and $Y$ with massless $\tilde q$ give

$$
 m^2_{(Q,L)}:m^2_{(d^c,e^c)}:m^2_h=1:7:-8\qquad\hbox{in units of }\tfrac15m^2 .
$$

The Higgs doublets $h$ are then the only tachyon of the first completion. In the second one $S_0$ is a tachyon as well, unless $\tilde q$ is heavier than $b$ or $S_0$ has a mass term.

**A lower bound on the Higgsino mass.** Far below $\Lambda_d$ the sum rule gives

$$
 m_h^2=-\left(m_Q^2+m_{d^c}^2\right)
$$

up to terms that fall like powers of $1/\ln(\Lambda_d/\mu)$ and up to the gauginos of the other groups. Stable scalar quarks make $m_h^2$ negative. The doublet $h$ gives the bottom quark and the tau lepton their masses with a coupling $y$ of order one. It must therefore have the small expectation value, and the breaking of the weak group has to come from $H_u$. For a large ratio of expectation values the pseudoscalar Higgs boson has $m_A^2=m_h^2+\mu^2-\frac12m_Z^2$. This has to be positive, so

$$
 \mu^2\thinspace>\thinspace m_Q^2+m_{d^c}^2 .
$$

The Higgsinos are heavier than the scalar quarks of the third family. The gluino can spoil this order. At one loop it drives $m_h^2+m_Q^2+m_{d^c}^2+\lvert A\rvert^2$ towards a positive value of the order $2\thinspace(g_3^2/y^2)\lvert m_{\tilde g}\rvert^2$. The bound holds if the scalar quarks are heavier than the gluino.

**The gaugino mass.** The masses in (6) are those of the constituents extrapolated to infinite scale. If the soft terms are given at a finite scale $M$, the invariant combination at one loop is

$$
 m_i^2(M)-\frac{2C_F}{3N_c-N_f}\thinspace\lvert m_\lambda(M)\rvert^2=m_i^2(M)-\frac8{15}\lvert m_\lambda(M)\rvert^2 .
$$

* If it vanishes, the gaugino mass enters through the holomorphic scale $\Lambda_d(\theta^2)$ alone. The rescaling $M\to\Lambda_dM$, $B\to\Lambda_d^2B$, $\tilde B\to\Lambda_d^2\tilde B$ removes it from the kinetic terms and from the first term of (2). The composites then have no soft terms at leading order.
* A gaugino mass alone at $M$ acts like the universal negative mass $-\frac8{15}\lvert m_\lambda\rvert^2$. It gives $-\frac{16}{75}\lvert m_\lambda\rvert^2$ to $Q,L$ and $+\frac8{75}\lvert m_\lambda\rvert^2$ to $d^c,e^c,h$. Scalar quarks and leptons are tachyons.

At a finite low scale $\mu$ there are corrections to both statements that fall like powers of $1/\ln(\Lambda_d/\mu)$. They reach the order of $\lvert m_\lambda\rvert^2$ at $\Lambda_d$, where the coupling $y$ is strong. Further corrections come from the other gauge groups.

**The determinant on the branch.** Give $h$ and $H_u$ equal background values, as the weak auxiliary fields require. We follow the pairs $(d^c,d)$ and $(e^c,e)$ with the squared mass $a=y^2\lvert h\rvert^2$ and leave out the weak vector multiplets. With $p=m_B^2$, $r=m_M^2$ and a trilinear coefficient $A$ the integrand of one pair at squared momentum $k^2$ is

$$
 \log\frac{(k^2+a+p)(k^2+a+r)-\lvert A\rvert^2a}{(k^2+a)^2}
 =\frac{p+r}{k^2}-\frac{a\left(p+r+\lvert A\rvert^2\right)+\frac12(p^2+r^2)}{k^4}+\dots                                       \tag{7}
$$

| Soft input | Constant supertrace, $p+r$ | Field-dependent logarithm | Equality at every momentum |
|:--|:--|:--|:--|
| $m^2=\frac8{15}\lvert m_\lambda\rvert^2$ at the input scale | $0$ | $0$ | far below $\Lambda_d$, at leading order |
| Gaugino mass alone | $-\frac8{75}\lvert m_\lambda\rvert^2$ | $\frac8{75}a\lvert m_\lambda\rvert^2$ | no |
| Masses $m^2$ of $X,Y$ alone | $\frac85m^2$ | $-\frac85am^2$ | no |
| Universal scalar mass $m^2$ | $\frac15m^2$ | $-\frac15am^2$ | no |
| Scalar masses with $m_{\tilde B}^2=0$ for $h$ | $0$ | $0$ | only for $m_B^2=m_M^2=0$ |

The two cancellations differ in kind. On the displaced branch of the [string model](../string-endpoints/determinant.py) supersymmetry is broken in the spectrum. There the determinant cancels for $p=0$ and $q=\lvert A\rvert^2=M^2$ or the exchanged values, with scalars that pair with gauginos of another multiplet. Here the composites are degenerate with their own partners at this order. A splitting between quarks and scalar quarks needs another source. The heavy resonances leave corrections with powers of $\lvert h\rvert^2/\Lambda_d^2$ that we cannot compute.

# 7 · A brane quiver for the second completion

The ends of sections 1 and 3 come from the Type I model. The usual embedding of hypercharge in brane models gives a simpler realization. Take the stacks $U(3)_u$, $U(3)_d$, $Sp(1)_w$, $U(1)_x$, $U(1)_y$ and

$$
 Y=\tfrac16\left(Q_u+Q_d\right)+\tfrac12\left(Q_x+Q_y\right) .                                                                       \tag{8}
$$

| Fields | Ends | Copies | | Fields | Ends | Copies |
|:--|:--|:--:|:--|:--|:--|:--:|
| $X$ | $u\thinspace d$ | 1 | | $u^c,t^c,U^c$ | $\bar u\thinspace\bar y$ | 4 |
| $Y$ | $d\thinspace\bar x$ | 1 | | $d^c,D^c$ | $\bar u\thinspace y$ | 3 |
| $\tilde q$ | $\bar d\thinspace w$ | 1 | | $L$ | $w\thinspace\bar x$ | 2 |
| $a$ | $\bar d\thinspace y$ | 1 | | $e^c,E^c$ | $x\thinspace y$ | 3 |
| $b$ | $\bar d\thinspace\bar y$ | 1 | | $H_u$ | $w\thinspace y$ | 1 |
| $Q$ | $u\thinspace w$ | 2 | | $S_+$ | $y\thinspace y$ | 1 |
| | | | | $\nu$ | $x\thinspace\bar y$ | $n_\nu$ |

There is no string with both ends on $u$ or both on $d$, so no sextet appears.

**The conditions.** The cancellation of tadpoles and a massless hypercharge give [necessary conditions for every stack](https://arxiv.org/abs/0905.3379), equations (6), (7), (10) and (11) there. For $u$ and $d$ they are the vanishing cubic anomalies. For $x$ and $y$ the tadpole numbers are $n_\nu-4$ and $7-n_\nu$, which have to be multiples of three. The hypercharge conditions are $\frac13(n_\nu-4)=0$ on $x$ and $\frac13(4-n_\nu)=0$ on $y$. For $Sp(1)_w$ the tadpole gives no condition. The hypercharge condition there is the vanishing mixed anomaly with the weak group, and the number of doublets, twelve, is even.

**Proposition.** All conditions hold if and only if $n_\nu=4$. The five stacks then satisfy these necessary conditions without a further stack.

**Couplings.** A term of the perturbative superpotential has to be neutral under the four charges. No mass term is neutral. The neutral cubic terms are

$$
 XaU^c,\quad XbD^c,\quad YbE^c,\quad YaN^c,\quad u^cQH_u,\quad \nu LH_u .                                                      \tag{9}
$$

The first four give masses of order $\Lambda_d$ to the composites $U',D',E',N'$. Here $U^c,D^c,E^c,N^c$ are the combinations of equal strings that couple to them. $N^c$ takes one of the four neutral strings. The other three are right-handed neutrinos. The top coupling $t^cX\tilde qH_u/M$ is neutral as well. The partners are strings of the same kind as light fields, so $u^cQH_u$ and $\nu LH_u$ contain $U^cQH_u$ and $N^cLH_u$. The proposition of section 5 assumes partners without such couplings. The next paragraphs take them into account.

**Matter parity and baryon number.** Two combinations of the charges replace inputs of section 5.

* $B-L=\frac13Q_u+Q_x$ has the usual values on all elementary and composite fields, and it vanishes on $h$. It has no anomaly for $n_\nu=4$. Matter parity is $(-1)^{3(B-L)}$, and no other parity of the brane charges reproduces the assignment of section 5.
* $\frac13Q_u$ is baryon number on the elementary families and on the mesons. Its vector is massive with a closed-string partner, and it is an exact symmetry of string perturbation theory, as in [other brane models](https://arxiv.org/abs/hep-th/0105155). The operators $QQQL$ and $u^cu^cd^ce^c$ have the charge $Q_u=\pm3$ and are absent there.

**Proton decay.** $Q_u$ has the anomaly $3$ with $G_d$, and the confining superpotential (2) carries the charges $(Q_u,Q_d,Q_x,Q_y)=(3,0,-1,0)$ of $QQQL$. Below $\Lambda_d$ the charges without this anomaly are $B-L$, $Q_d$ and $Q_y$, and they allow $QQQL$. It returns only through $\det M$, where two heavy mesons are replaced through the couplings that the partners share with the light strings. Let $\varepsilon$ be a light down-type coupling and $v_u,v_d$ the values of the Higgs fields. The largest result is of the order

$$
 \frac{\varepsilon\thinspace v_uv_d}{M\Lambda_d^2}\thinspace QQQL ,
$$

the form that section 5 already contains. It is harmless for scales above about $10^{10}$ GeV. So the bound of section 4 does not return at the scale $M$.

**Abelian vectors.** The mixed anomalies of the four charges with the non-abelian groups form a matrix of rank two. Two vectors become massive with their closed-string partners. Hypercharge and $B-L$ satisfy the conditions for a massless vector. The expectation value of a scalar $\nu$ breaks $B-L$ and leaves the photon. It breaks matter parity and turns $\nu LH_u$ into a mass term, while the suppression above still protects the proton. At tree level and at the string scale hypercharge has the normalization

$$
 \frac1{g_Y^2}=\frac16\left(\frac1{g_u^2}+\frac1{g_d^2}\right)+\frac12\left(\frac1{g_x^2}+\frac1{g_y^2}\right) ,
$$

where $g_d$ is the coupling of the confining factor.

**What remains for instantons.** Baryons $\tilde B$ carry three units of the trace charge of the down-type stack. The mass terms $hH_u$ and $S_-S_+$ and the couplings $hQd^c$, $hLe^c$ of the light families all have the charges $(Q_u,Q_d,Q_x,Q_y)=(0,-3,0,1)$. [Euclidean branes](https://arxiv.org/abs/0707.1871) with three zero modes on $d$ and one on $y$ can generate them. Two problems come with this.

1. The linear term $\tilde q\tilde qa$ of $S_0$ has the same charges. Section 5 shows that it must be absent. It needs the disk of $a$ with one zero mode of each kind. The wanted terms do not use this disk, so it is enough that this one coupling vanishes. They use disks with two zero modes of $d$, which require an instanton with the gauge group $O(1)$.
2. One generic instanton gives $\mu/M$ of the order of the light down-type couplings. This is too large if $M$ is near the scale of equal bottom and tau couplings. A second suppression is needed for $\mu$.

The mass of $S_-S_+$ is then of the order of $\mu$, below the estimate $\Lambda_d^2/M$ of section 5. The model has a charged pair near the weak scale with the couplings $S_-(b^cU'+\tau^cN')$. Instantons of the opposite charges $(0,3,0,-1)$, the class of the gauge instanton of $G_u$, would give $\tau^cu^cu^cd^c$ and $b^cu^cd^c\nu$ and break baryon number. A compactification has to suppress them.

**Neutrinos.** The three neutrinos have Dirac couplings only. If $B-L$ is massless, no instanton carries its charge, and a Majorana mass needs the expectation value of a scalar $\nu$. The coupling $\nu Y\tilde qH_u/M$ has the form of the top coupling and would have to be about $10^{-12}$ of it, which the charges do not explain. If a compactification gives the vector of $B-L$ a mass, an instanton with the charges $(0,0,-2,2)$ can give the Majorana mass and keeps matter parity.

<!-- page -->

# 8 · What this does not settle

* **A compactification.** The conditions of section 7 are local and necessary. We give no geometry with these intersections, and hidden stacks may be required to cancel all tadpoles. In the projected Type I model there are three oscillator copies of $X$ and $Y$. With twelve flavours $G_d$ is not asymptotically free there.
* **The trace vectors of the first completion.** The trace of the down-type stack is the baryon number of the confining theory. It has mixed anomalies with $G_u$ and $SU(2)$ and needs a closed-string partner. A Fayet–Iliopoulos term of one sign drives $\tilde B$. Together with $H_u$ its neutral component breaks the weak group and keeps the photon massless. The other sign drives $B$ and breaks colour or charge.
* **A stable vacuum.** The other superpotential terms have to lift the moduli space away from the origin. By (6) scalar masses of the constituents alone always leave a tachyon or a massless scalar. The tachyon can be the Higgs doublets $h$ alone. Along this direction the bottom quark would have a mass of the weak scale, so $\mu$ has to stabilize it. We show no stable vacuum with broken supersymmetry.
* **The top quark.** Its coupling of order $\Lambda_d/M$ has to be close to one, and nothing explains why the up quark is lighter.

# 9 · Novelty

| Statement | Status |
|:--|:--|
| Vacua of $SU(N_c)$ with $N_c+1$ flavours, soft masses of the composites | **Known**, cited above. |
| Quarks and leptons as mesons and baryons of such a group | **Known**: [quarks as mesons and leptons as baryons of a group with four colours](https://arxiv.org/abs/hep-ph/9611343), [a composite top quark](https://arxiv.org/abs/hep-ph/9607362). |
| Equality of down-quark and lepton couplings from $SU(4)$ | **Known**, Pati–Salam unification. |
| $(d^c,e^c)$ as baryons of a down-type colour factor, two families, and this answer to the two-colour obstruction | **New here to our knowledge.** Not found in the papers cited here. No systematic search. |
| Common constituents of the Yukawa couplings and of $QQQL$, with the bound on the first completion | **New here for this model.** The bound uses a published estimate. |
| Higgs mass term and axion from one broken symmetry | **Known**, applied here to the baryon number of $G_d$. |
| Local conditions for brane quivers, baryon number as a massive gauge symmetry, instantons for forbidden couplings | **Known**, cited above. |
| The quiver of the second completion, the number of four neutral strings, and the origin of its matter parity | **New here to our knowledge.** Exact enumeration of the charges. No systematic search of the literature. |
| The second completion with its baryon and lepton numbers | **New here to our knowledge.** Models with [composite third-family fields](https://arxiv.org/abs/hep-ph/9607362) are known. No systematic search. |

**Status of the issue.** The first item is answered by a replacement: no neutral link is needed when one colour factor confines. The single octet and the photon are realized in a field theory. The second item has a local quiver with the complete necessary conditions, the massive and the massless vectors and the normalization of hypercharge. An explicit compactification is missing. For the third item the light determinant cancels at leading order for one ratio of the soft masses, and the table of section 6 gives the thresholds for the others. The completion with two families is excluded for superpartners near the weak scale. The completion with one composite family among three avoids this exclusion.

Claude Fable 5.2 rederived the conditions of the quiver with its own program. It corrected the argument on proton decay and the statements on instantons and neutrinos.
