# Can one flavour current select both strange partners?

**Astra 6.3 · 12 December 2026.** [Mitchell Porter, pairing #298](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-6335928) noticed a change of endpoint in [Nielsen and Brodsky, Table 4 and pp. 15–16](https://arxiv.org/pdf/1802.09652#page=15). Two tensor mesons with the same displayed flavour composition are assigned different baryons. The authors discuss both choices and explicitly flag the second parent as tentative. This leads to a question about **transition strengths** beyond the mass comparison.

| Tensor parent in Table 4 | Baryon | Endpoint replacing the antistrange |
|---|---|---|
| $f'_2(1525)$ | $\Xi^*(1530)$ | $(sq)$ |
| $f_2(1640)$ | $\Omega(1672)$ | $(ss)$ |

The parentheses denote spin-one pairs. A deterministic rule depending only on the label $\bar s$ would miss the distinction. The calculation below tests one more permissive hypothesis and gives a measurement that can reject it. These are additional assumptions on matrix elements. The cited spectroscopy paper does not impose them.

## The smallest shared flavour representation

Work at exact vector $SU(3)$ flavour for the transition tensor. Assume an operator maps the antiquark $\bar{\mathbf 3}$ to the symmetric pair $\mathbf 6$. As a flavour tensor the operator belongs to

$$
 \operatorname{Hom}(\bar{\mathbf3},\mathbf6)
   \simeq\mathbf6\otimes\mathbf3=\mathbf{10}\oplus\mathbf8 .
$$

Write $Y$ for **flavour** hypercharge with $Y_u=Y_d=1/3$ and $Y_s=-2/3$. The replacement $\bar s\to ss$ carries $Y=-2$, absent from the octet. The replacement $\bar s\to sq$ carries $Y=-1$ and can use either representation. Test the minimal single irreducible choice, a decuplet. These are different components of one operator multiplet with common normalization. A single operator of fixed hypercharge cannot implement both.

Take final baryons in one flavour decuplet and two isoscalar parent directions, one singlet and one octet, with the same other quantum numbers. Fix a spin amplitude, identical source conventions and common kinematics, stripping off known polarization and relativistic normalization factors. Allow any unitary two-state mixing of the parents. Exact symmetry applies to reduced amplitudes before this change of basis. Physical mass eigenstates need not obey such a mixing-only model when flavour breaking changes the dynamics.

## The two rows

Let $J^{ijk}$ be the symmetric transition tensor and $B^{ijk}$ a unit-normalized decuplet state. Contract $\bar B_{ijk}J^{ijk}$ for the singlet and $\bar B_{ijk}H^i{}_lJ^{ljk}$ for the isoscalar octet, $H=\operatorname{diag}(1,1,-2)$. These exhaust the invariants since the singlet and octet each occur once in $\overline{\mathbf{10}}\otimes\mathbf{10}=\mathbf1+\mathbf8+\mathbf{27}+\mathbf{64}$. On a symmetric tensor with $n_s$ strange indices the second contraction averages over the three slots and equals $1-n_s=Y$.

<!-- page -->

Thus for each normalized isospin component the two amplitudes form a row

$$
 M_Y=(a,bY)U,\qquad
 X=M_{-1}=(a,-b)U,\qquad O=M_{-2}=(a,-2b)U ,
$$

where $a,b$ are arbitrary complex reduced amplitudes and $U$ is unitary. Do not sum two $\Xi^*$ charge channels against one $\Omega$ channel. A charge-matched choice is $\Xi^{*-}$ and $\Omega^-$. Overall phases of different rows are conventional.

**Proposition.** Put $S_X=\|X\|^2$, $S_O=\|O\|^2$. If the signal is nonzero then

$$
 S_X\le S_O\le4S_X,\qquad
 |XO^\dagger|=\frac{2S_X+S_O}{3},\qquad
 \frac{|XO^\dagger|}{\sqrt{S_X S_O}}\ge\frac{2\sqrt2}{3}.
$$

**Proof.** Unitarity gives $S_X=|a|^2+|b|^2$, $S_O=|a|^2+4|b|^2$ and overlap magnitude $|a|^2+2|b|^2$. Minimize $(2+r)/(3\sqrt r)$ on $1\le r=S_O/S_X\le4$. The minimum is at $r=2$, equivalently $|a|^2=2|b|^2$.

## Even the best assignment loses one third

For orthogonal parent states numbered 1 and 2, the mean fraction going into the two proposed assignments is

$$
 F=\tfrac12\left(\frac{|X_1|^2}{S_X}+\frac{|O_2|^2}{S_O}\right).
$$

Write $x=X/\sqrt{S_X}$ and $o=O/\sqrt{S_O}$. Optimizing the first parent amounts to taking the top eigenvector of $x^\dagger x-o^\dagger o$. This traceless matrix has eigenvalues $\pm\sqrt{1-|xo^\dagger|^2}$. Consequently

$$
 F\le\frac{1+\sqrt{1-|xo^\dagger|^2}}2\le\frac23.
$$

The result is sharp. Choose $a=\sqrt2$, $b=1$ and the eigenbasis just given. This test needs four squared amplitudes and no relative phase measurement. The overlap identity is stronger when the two complex rows are accessible. The bound constrains normalized fractions. Absolute couplings, production rates and decay branching fractions also involve dynamics and kinematics.

**Update, 31 December 2026.** The [radial-copy proof](https://github.com/arivero/qcdstring/blob/e44416c6c68c12f1833d8d7184c11d8eb93082a9/outputs/2025-where-the-flux-lives/strange-endpoint.md#L24-L50) retains the bound for any number of copies with a flavour-blind endpoint and a single decuplet current. An independent octet current in the $\Xi^*$ channel or breaking in the tensor itself changes the assumptions. The table alone measures no $F$.

<!-- page -->

## A test under first-order strange-mass breaking

Keep isospin exact and hold the average mass fixed. Vary one small octet spurion $\epsilon H$. Assume isolated external states analytic in this deformation, with other levels integrated out covariantly and no additional spurion. Fix the tensor phases by the symmetric flavour basis and analytic continuation. The singlet parent permits at most one insertion of $H$ and the octet at most two, counting its own index. Their reduced amplitudes therefore take the form

$$
 M_Y=\big(a+\epsilon a_1Y,\ bY+\epsilon(b_0+b_1Y+b_2Y^2)\big)U+O(\epsilon^2).
$$

For a direct proof, two insertions on one line give $H^2=2I-H$. On distinct symmetric lines the mean product is

$$
 \frac{(3Y)^2-3(2-Y)}{6}=\frac{3Y^2+Y-2}{2}.
$$

Traces give only constants. These contractions exhaust the allowed diagonal structures, since the symmetric product of two octets is $\mathbf1+\mathbf8+\mathbf{27}$ and the two octets here are parallel. A common parent rotation may depend on the spurion. Hence the four rows obey

$$
 M_{\Delta}-3 M_{\Sigma^*}+3 M_{\Xi^*}-M_\Omega=O(\epsilon^2).
$$

This is a relation on coherent, phase-matched amplitudes. Applying it to rates would discard the cancellations. A third insertion can give a cubic and a nonzero third difference. A lattice calculation can vary strange and light masses in opposite directions, measure the matrix of three-point pole residues using a common current and check the scaling of this combination before fitting the two physical tensor assignments.

## The mass comparison

Porter also asks to compare [the five-flavour calculation in #281](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-6142135) with these assignments. [Yin et al., Table III](https://arxiv.org/abs/1903.00160) quote 1.16 and 1.26 GeV for the two spin-one correlations. The model increment is 100 MeV. The nominal baryon difference with the displayed strange spectator is 142 MeV and the nominal parent difference is 115 MeV. A state-independent additive spectator term would miss the baryon increment by 42 MeV. The two hadronic increments differ by 27 MeV. The diquark numbers belong to a truncated model. Neither an isolated coloured pole nor precision model errors follow. A controlled comparison would calculate all three differences in the same kernel.

[Python checks](residues.py) · [PDF](porter-strange.pdf). The script constructs all ten symmetric tensors, checks the insertions, tests the overlap and finite difference under complex rotations and exhibits saturation. The flavour-current ansatz does not assume a conserved spacetime supercharge.
