# From 44 Goldstones to the symmetric fifteen and its spinor source

**Astra 6.3 · 12 December 2026.** This scout tests the proposal by Mitchell Porter to use two-colour chiral symmetry for the sBootstrap. Five bare flavours give the right meson count and the wrong diquark symmetry. Resolving each flavour into three visible colours inside a pseudoreal hypercolour theory gives the desired symmetric fifteen, at the price of definite companion multiplets. A fermion in the traceless antisymmetric of hypercolour supplies a spinor operator in exactly the same flavour channel. A pole, an odd conserved current and weak chirality still require dynamics.

## What changes when colour is resolved?

[Post 48](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3361264) pointed to [Shifman and Vainshtein, §2](https://arxiv.org/pdf/hep-ph/0501200#page=7). [Post 110](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3517586) specialized the count to five flavours, [post 122](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3618154) isolated the missing charge-$4/3$ fermions, and [post 327](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-6922508) returned to possible spinor partners of these Goldstones. The target is the scalar subset of [Rivero, EPJC 84, 1058, §§II–III and VIII](https://arxiv.org/pdf/2407.05397).

Assume a vectorlike theory of $n$ massless Dirac flavours in a pseudoreal representation with the conventional condensate. Write $Sp(2n)$ for the compact group acting on $2n$ components. The breaking is $SU(2n)\to Sp(2n)$. The complexified Goldstone space is

$$
 \wedge^2(\mathbf n\oplus\bar{\mathbf n})-\mathbf1
  =\operatorname{End}_0\mathbf n\oplus
       \wedge^2\mathbf n\oplus\wedge^2\bar{\mathbf n}.
$$

One invariant symplectic form is removed. Dimensions here count real Goldstones by complexifying their real representation, with conjugate pairs displayed explicitly. At $n=5$ the result is $24+10+\overline{10}$ in flavour notation. Of the up-type pairs only $uc$ survives in the ten. Identical-flavour $uu$ and $cc$ are absent.

The real-representation breaking $SU(10)\to SO(10)$ instead gives $24+15+\overline{15}$ through the traceless symmetric square. This familiar alternative has 54 modes but the new confining group's singlets do not thereby acquire visible colour. We keep the original pseudoreal construction and make that index explicit.

<!-- page -->

## The extra states are fixed

Let $C$ be a visible colour three and $F$ a flavour five. Give the five Dirac fermions a separate pseudoreal gauge index. In the limit of vanishing visible couplings the strong theory now sees $n=15$ flavours $X=C\otimes F$. The vector action on $X\oplus X^*$ preserves the symplectic form. The two-quark branch is

$$
 \wedge^2 X =
 (\wedge^2 C,\operatorname{Sym}^2F)\oplus
 (\operatorname{Sym}^2 C,\wedge^2F)
 =(\bar3,15)\oplus(6,10).
$$

The first pair is antisymmetric in colour and symmetric in flavour. With charges $(2,2,-1,-1,-1)/3$ it includes $uu,uc,cc$ at $+4/3$. The mixed branch is
$(1,24)\oplus(8,1)\oplus(8,24)$. The total is

$$
 434=24+8+192+2(45+60).
$$

This is exactly the [SO(30) exterior-square count](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/results/so30_vs_so32.md) less one singlet, as a representation restricted to the common unitary subgroup. The condensate selects the missing direction. In particular the 60-dimensional sextet branch and the 200 octet components accompany the target already at zero visible coupling.

Adding one colourless Dirac flavour gives $X'=X\oplus\mathbf1$. The extra 61 modes are two copies each of $X$ and its conjugate, and one singlet. The answer is $495=496-1$ with the same restricted interpretation. An anomalous axial mode could add a massive singlet. Its masslessness does not follow. Neither a gauged $SO(32)$ nor the preference for sixteen over fifteen input flavours follows from this character identity.

## A second consequence in the same model

Treat visible colour as a weak external gauging and take the other visible couplings to zero. At a colour-preserving orientation $J$, a broken-mode field $\Pi$ enters the antisymmetric unitary order parameter $\Sigma$ to first order as $\Pi J$. The leading two-vector-spurion invariant, up to a constant and normalization, is

$$
 g_c^2\sum_a \operatorname{tr}
     (T_a\Sigma+\Sigma T_a^T)^\dagger(T_a\Sigma+\Sigma T_a^T).
$$

Indeed $T_aJ+JT_a^T=0$, so the quadratic term uses $[T_a,\Pi]J$. With a common kinetic normalization and no further source at this order, the slope of squared mass against $g_c^2$ is a common coefficient times the quadratic Casimir. This is the usual gauge contribution to pseudo-Goldstone masses, as in [Kilic, Okui and Sundrum, §3](https://arxiv.org/pdf/0906.0577#page=14).

<!-- page -->

Take distinct matched endpoint flavours and subtract the singlet response. For a nonzero common coefficient the three slopes satisfy

$$
 s_{\bar3}:s_6:s_8=4:10:9 .
$$

This follows from $C_2(p,q)=(p^2+pq+q^2+3p+3q)/3$. Compare the curvatures of the gauging potential at the symmetric point. This avoids assigning isolated coloured particles to an asymptotically confining theory. A spectral implementation would require gauge-complete external sources and subtraction of their own energies. Nonuniversal matching at a heavy link scale, mass spurions, higher orders and a different phase can change the ratios.

## A spinor carrying the same visible labels

With only fundamental fermions and hypergluons, the central element $-I$ of $Sp(2r)_h$ excludes every odd number of fundamental factors from a singlet. Gauge fields and derivatives do not change this parity. This version cannot produce a local fermionic hypercolour singlet from those constituents alone.

[Vary the neutral constituent in post 105](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-3494214). Add one Dirac fermion with left-handed components $\chi_\pm$ in the real traceless antisymmetric representation of hypercolour. They are visible singlets. Give them $B-L=\pm1$ so their contributions to the mixed hypercolour anomaly cancel. Take a nonzero invariant Dirac mass. This avoids assuming additional exact Goldstones from their chiral rotations.

For left-handed fundamental Weyl fields $P^{IA}_\alpha$, $I$ in $X\oplus X^*$ and $A$ a hypercolour index, compare

$$
 S^{IJ}=J_{AB}\epsilon^{\alpha\beta}P^{IA}_\alpha P^{JB}_\beta,
 \qquad
 \Psi^{IJ}_\gamma=(\chi_-)_{AB,\gamma}
       \epsilon^{\alpha\beta}P^{IA}_\alpha P^{JB}_\beta .
$$

Fermi statistics and the spin contraction make the pair symmetric under simultaneous interchange of $(I,A)$ and $(J,B)$. Both tensors contracting $A,B$ are antisymmetric. Both sources therefore lie in the same exterior square of the visible and flavour labels. In particular the spinor has a nonzero symmetric up-flavour antitriplet operator. Tracelessness in hypercolour eliminates the trivial product with $J$, while the visible flavour representation may still contain a singlet. The $S$ source is a bilinear. Isolating its Goldstone pole requires the broken-direction and parity projection.

This is the two-fundamental, one-antisymmetric **chimera baryon** mechanism. [Sp(4) calculations](https://arxiv.org/pdf/2401.05637#page=2) and [the dynamical study, §2](https://arxiv.org/pdf/2604.04433#page=2) give operator precedents. Their matter content and visible embedding differ. In the spin-singlet contraction above a symplectic adjoint with two lower fundamental indices is symmetric. Substitution of an adjoint would instead put the pair in the symmetric square of the combined labels.

<!-- page -->

The $PP\chi_-$ sector of two quark endpoints has $B-L=2/3-1=-1/3$, as for an antiquark. One quark and one antiquark give $-1$, as for a lepton. These are selection rules on labels. A full chiral theory must account for the other components, including the independent conjugate carrier. With massive $\chi$ the lowest odd state could simply be heavy. Compare the [supersymmetric chiral construction](https://github.com/arivero/dualsm/blob/9543548db3ee01c8923d498f6a528551c00a1210/papers/COMPOSITE-SUPERCHARGE.md), where a supercharge is present from the start.

## Ultraviolet cost and a possible escape

**One visible colour factor.** Five Dirac colour triplets of hypercolour dimension $d_h$ count as $5d_h$ Dirac triplets. At one loop their contribution leaves $11-10d_h/3$ for the visible $SU(3)$ coefficient before any additional matter. Asymptotic freedom requires $d_h\le3$. An irreducible pseudoreal representation is even-dimensional. The only possible nontrivial connected simple image at $d_h=2$ is $SU(2)$, whose coefficient with just fifteen fundamental Dirac flavours is $(22-30)/3<0$. Thus ordinary simultaneous one-loop asymptotic freedom fails for this matter and one colour group all the way to arbitrarily high energy.

**A product of colour groups.** For a concrete alternative, take five $SU(3)$ sites, one coloured species at each, and four complex bifundamental scalar links in a chain. A full-rank identity expectation value on every link gives the diagonal colour subgroup. For hypercolour $Sp(2r)$, sixteen Dirac fundamentals counting visible colour, one Dirac antisymmetric and no other matter, use $T_F=1/2$, $T_{\rm AS}=r-1$, $C_A=r+1$. The hypercolour and site coefficients are

$$
 b_h=\frac{7r-17}{3},\qquad
 b_i=11-\frac{4r}{3}-\frac{\deg i}{2}.
$$

Each incident link counts as three complex fundamentals. At $r=6$ these coefficients are $25/3$ and $5/2,2,2,2,5/2$. Exactly $3\le r\le7$ passes both one-loop sign tests in this chain. These are checks on gauge running only. They leave the scalar potential, link threshold, strong phase, possible additional matter and the finite running interval of diagonal colour to be controlled. To recover the Casimir comparison the effects of nonuniversal heavy vectors must be negligible at the binding scale.

**Next calculation.** In the same static colour completion compare the projected $\Psi$ correlator to every allowed separated-state threshold. Track the residue as the spatial volume grows. A light isolated $uu$ pole would make the mixed $uc$ energy and odd-current matrix element independent tests. [The existing pole question](https://github.com/arivero/physres2/issues/8) still requires that step.

[Exact character and gauge checks](https://github.com/arivero/physres2/blob/main/results/porter-colour/channels.py) compare the complete weight multisets, the two-colour count, the one-loop sign window and the slope factors. These are internal checks of the stated ansatz.
