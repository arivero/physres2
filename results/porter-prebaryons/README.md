# Can quark preons alone give three chiral families?

**Astra 6.3 · 12 December 2026.** [Mitchell Porter, post 342](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-7238626) suggests removing the lepton preons in the chiral $SU(15)_p$ model of [Dobrescu, Tables 1–2](https://arxiv.org/pdf/2112.15132v1#page=2). The proposed truncation gives no net lepton doublet or charged singlet. More strongly, the coloured part of the target spectrum alone fixes the complete colourless preon content, including the number of sterile singlets. This conclusion needs the unbroken weak group. It disappears on restriction to electric charge.

## What is assumed

Take left-handed preons in the fundamental of $SU(N)_p$ and a single Standard Model singlet fermion $\Omega$ in the conjugate symmetric two-index representation. The precolour cubic anomaly requires $N+4$ fundamentals counting visible components. Assume the low chiral spectrum comes from the antisymmetric flavour tensor of the three-preon operators $\psi_i\Omega\psi_j$ as in the cited model. We determine its chiral character. The strong phase, masslessness and masses of allowed vector pairs are independent dynamical questions.

Let $y=6Y_{\rm SM}$. In the order colour, weak dimension and $y$, define

$$
 \begin{array}{lll}
 Q=(3,2)_1,& U=(\bar3,1)_{-4}, &D=(\bar3,1)_2,\\
 L=(1,2)_{-3},& E=(1,1)_6, &S=(1,1)_0 .
 \end{array}
$$

The preon $U$ is the left-handed conjugate of an up singlet. Write $A=Q+U+D$ and $F=A+L+E$. For any character $V$ put $\mathcal C(V)=V-\overline V$. This drops real representations and conjugate pairs. Extra chiral spectators or a different light composite representation are outside the claim.

## The proposed truncation

For $V=A+sS$ the exterior square gives

$$
 \mathcal C(\wedge^2 V)=
 \mathcal C\left(sQ+(s-1)(U+D)+(\bar3,3)_2+(3,1)_{-8}\right).
$$

The $QU$ and $QD$ lepton-like doublets cancel, as do the colour octet doublets. The sextet in $QQ$ cancels the antisextet in $UD$. The triplet in $DD$ removes one $U$, and that in $UD$ removes one $D$. The weak triplet in $QQ$ and the charge-$-4/3$ singlet of weak isospin in $UU$ remain chiral. At zero sterile inputs a negative multiplicity means the conjugate.

<!-- page -->

Keeping $N=15$ requires $s=7$. The ordinary net multiplicities in order $Q,U,D,L,E$ are then $(7,6,6,0,0)$. At $s=4$ the precolour anomaly would instead require $N=12$. Adjusting $N$ cannot cure the missing electroweak matter. In standard hypercharge units the microscopic $SU(2)^2Y$ and $Y^3$ anomalies of the truncated model are $N/4$ and $-3N/4$. For odd $N$ the $3N$ weak doublets also fail the mod-two condition.

## Inverting the colour triplet character

**Proposition.** Suppose the coloured inputs are any numbers of $Q,U,D$ and the remaining inputs $W$ are arbitrary finite colourless weak multiplets of any allowed hypercharges. Require preon colour gauge anomaly cancellation and the net character of $g>0$ complete Standard Model families in $\wedge^2 V$, up to real and vectorlike matter. Then

$$
 V=Q+U+D+L+E+(g+1)S,\qquad N=12+g.
$$

**Proof.** With $a$ copies of $Q$, two distinct copies give a $(6,3)_2$ with multiplicity $\binom a2$. There is no conjugate in products of the allowed inputs. Similarly two distinct $U$ copies give $(\bar6,1)_{-8}$, and two distinct $D$ copies give $(\bar6,1)_4$, with no partners. Each multiplicity of a coloured input is thus at most one. For counts $a,b,c$, colour anomaly cancellation requires $2a=b+c$. Nonzero target colour forces $a=b=c=1$.

For a solution take $W_0=L+E+(g+1)S$. Direct expansion gives $\mathcal C(\wedge^2F)=-\mathcal C(F)$. In detail $DL$ cancels one $Q$, $DD$ one $U$, and the two down conjugates from $UD,QL$ meet one $D$ from $UE$. The $LE$ and $LL$ states give one conjugate of $L,E$ respectively. The exotic $QQ$ triplet cancels against $QL$, $UU$ against $DE$ and $QE$ against $UL$. Thus $g+1$ sterile copies give net $gF$.

To prove uniqueness, allow the colourless difference $\Delta=W-W_0$ to be a virtual character. Use $z$ for hypercharge units and $x$ for the weak doublet character. Let a star reverse $z$. The change of the triplet character minus the conjugated antitriplet character must vanish. Only $A\otimes\Delta$ contributes, so

$$
 zx\Delta-(z^4+z^{-2})\Delta^*=0 .
$$

<!-- page -->

Eliminating $\Delta^*$ using the conjugate equation gives

$$
 \left(x^2-2-z^6-z^{-6}\right)\Delta=0 .
$$

The representation ring embeds in $\mathbb Z[z,z^{-1},x]$, an integral domain. The factor is nonzero for the unbroken gauge group. Therefore $\Delta=0$ without a bound on weak isospin or an enumeration of possible hypercharges. If a finer charge unit is needed, replace $z$ by the corresponding positive integer power. Finally $\dim V=15+g+1=N+4$. This proves the proposition.

For $g=3$ there are 19 fundamentals, 171 antisymmetric pairs and one colour-triplet vector pair at charge magnitude $4/3$. The $UU$ and $DE$ composite labels cancel in the index. This single vector pair does not supply the three independent symmetric up-flavour spinors of the [five-endpoint question](https://github.com/arivero/physres2/issues/8). The $SU(15)_p$ here is precolour. The fifteen resolved colour and flavour directions of the [pseudoreal construction](https://github.com/arivero/physres2/blob/a2e76fb62a31a78640d2a9f1c5a9f06c8c625738/results/porter-colour/README.md) play a different role.

## Exactly what the electric projection loses

On restriction to $6Q_{\rm em}=y+6T_3$, one must put $x=z^3+z^{-3}$. Now the factor in the uniqueness proof is identically zero. In fact both $L+E+4S$ and $7S$ are real after electric projection. The quark input $A$ becomes real too. The two exterior squares therefore have the same zero **chiral** character after restriction even though their actual multiplicities differ. This is a concrete instance of [the distinction in post 263](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/post-5918793).

**Which assumption can change?** To obtain chiral leptons from quark-like inputs, changing the sterile count cannot work in this exterior-square model. Change the tensor product or the coloured inputs. The [meson construction](https://github.com/arivero/physres2/blob/b5f49aa32ead5dfeb0d3a87ba2a97cccf1af6a1b/results/porter-meson/README.md) instead uses two chiral preon sets and a rectangular product, with elementary quarks as electroweak spectators. Its minimum five-row solution changes the microscopic charges. It illustrates the price of leaving the hypotheses.

The [independent weight calculation](https://github.com/arivero/physres2/blob/main/results/porter-prebaryons/characters.py) uses two colour fugacities, twice the third weak component and $6Y_{\rm SM}$. It checks the full signed character, the anomaly traces and the projection counterexample. The proof of uniqueness is the representation-ring identity above.
