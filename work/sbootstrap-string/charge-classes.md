# Electric cocharacters of the free-shift family

This classifies generators in one perturbative heterotic background. The enhanced lattice is in [junction-lattice §1](junction-lattice.md) and the cover, orbifold and projection in [free-shift §§1–3](free-shift.md). A norm here is the squared length of the primitive integer generator \(3Q\), with roots of length squared two. A comparison with anomaly conditions for smooth six-dimensional vacua needs a separate map of bundles, matter and levels.

The answer depends on which currents are allowed to enter the photon.

| Class | Outcome for \(\kappa=48\) |
|---|---|
| Purely left in the active \(E_8\) | Both candidate vectors fail the order-two twisted charge test for every holonomy. |
| Purely left with the 14 inactive weights still neutral, covering \(R_2>3\) | No solution, even allowing a spectator left current. |
| Purely left with the four active rows fixed and all extra vectors neutral | At \(z-b=1/6\) the generator \(q-3k+3\rho\) works. It charges the inactive hypers. An orthogonal Wilson deformation can remove them. |
| Left and right mixtures | The active norm-48 candidates can be completed using the negative lattice direction of the first circle. Their positive kinetic length is no longer 48. |

## 1. Which light spectrum is being fixed

Write the active basis in order \(d_1,d_2,d_3,h,p,p_2,p_3,p_4\), where \(p_4=8\). Define
\[
\begin{split}
 \theta&=(1^8)/2,\quad q=(-1^3,3,0^4),\quad H_c=(1,1,-2,0^5),\\
 F&=(1^7,-3),\quad k=e_{p_2}-e_{p_3},\quad
 \xi=4b,\quad \eta=z-b,\quad r=1/3,\\
 Y&=Y_0+\tfrac{\xi}{2}F+\eta k,\qquad
 A_0=3Y_0=(-1/2,-1/2,-1/2,3/2,-5/2,-1/2,-1/2,-1/2).
\end{split}
\]
The covering holonomy is \(3Y\). Each light weight is \(P_{ij}=e_i+e_j-\theta\). Fix the four rows \(dd,dp,hp,p_2p_3\) with \(q\)-charges \(-2,-1,3,0\), including all colour components. Then \(q\cdot Y=2,\ F\cdot Y=8\xi-2/3,\ k\cdot Y=2\eta\). The three vectors \(q,F,k\) are mutually orthogonal with squared lengths \(12,16,2\).

Let \(H=\{0,r,-r\}\) modulo one. The following list is a set of equations for all active enhancement walls. A sign means either choice. The \(d\)-difference roots always survive.

| Additional surviving fields | Wall modulo one |
|---|---|
| Differences among the first seven slots | \(\eta\in H\cup\{1/2\}\) |
| Differences involving the last slot | \(2\xi\in H\) or \(2\xi\pm\eta=0\) |
| Four-plus half roots and the isolated \(\theta\) | \(\xi\in H\) or \(\xi\pm\eta\in H\) |
| Additional matter away from those vector walls | \(2\xi\pm\eta=-r\) |

To see completeness, the first seven offsets in \(a\) are \(\sigma=(0,0,0,-r,r,\eta,-\eta)\) modulo one and the eighth coefficient is \(-7b\). The \(\theta\) phase is \(\xi+r\). Four offsets taken out of seven give every element of \(H+\{0,\eta,-\eta\}\), as do sums of two distinct slots. The four-plus phases are \(\pm(\xi+\sum\sigma)\). The first-seven odd phases are \(\sigma_i+\sigma_j+r\) and \(\xi+\sigma_i+\sigma_j-r\). With the last slot they are \(-2\xi+\sigma_i+r\) and \(-\xi+\sigma_i-r\). Imposing \(\pm r\) on odd phases gives the last line after removing the vector walls. This derivation only uses the two spectator circles and generic geometric moduli specified in the free-shift note.

## 2. All purely active left generators

The visible subgroup is \(U(3)\) when the centre vector \((3Q+H_c)/3\) is integral on the full shifted lattice. In these conventions \((q+H_c)/3=e_h-e_{d_3}\). A correction to \(q\) preserving every light row has vanishing pairing with all \(P_{ij}\) above. This forces equal entries on the first five slots, their double as the sum of the next two entries and minus three times their value on the last slot. The orthogonal lattice in \(E_8\) is exactly \(\mathbb Z F/2\oplus\mathbb Z k\). Thus before testing shifts the only possibilities are
\[
 q_{m,n}=q+3mF/2+3nk,\quad m,n\in\mathbb Z,\qquad
 \kappa=12+36m^2+18n^2.
\]
The order-two shift on the active block is \(V_E=(1,1,1,-3,1,1,1,-3)/4\). It pairs to \(-1\) on \(e_h-e_{d_3}\), to \(3/2\) on \(F/2\), and to zero on \(k\). Hence \(m\) must be even. In particular odd \(m\) fails even integrality of \(3Q\) on this coset.

The covering momentum in the purely left lift is \(3Y\cdot q_{m,n}\). Its centre pairing with the freely translated coset must be integral, giving \(Y\cdot q_{m,n}\in3\mathbb Z\). With \(m=2a\) the full answer is
\[
 \boxed{aX+nZ=r\pmod1,\quad X=8\xi-2/3,\quad Z=2\eta,\qquad
 \kappa=12+144a^2+18n^2 .}
\]
Primitivity follows from the test row of charge \(-1\). Untwisted integrality is necessary as well as sufficient for the untwisted tower, since rotated oscillators can supply every sixth root of unity and neutral oscillators can restore level matching.

This gives a construction in both directions.

* At fixed holonomy the answer is an affine coset of the kernel of \((a,n)\mapsto aX+nZ\bmod1\), or the empty set. When \(1,X,Z\) are rationally independent it is empty. With a single primitive direction \((a_0,n_0)\) having rational value \(h/d\) in lowest terms, one needs \(3\mid d\) and \((a,n)=j(a_0,n_0)\), \(jh=d/3\bmod d\). For two rational parameters write \(X=A/D,Z=B/D\) with \(\gcd(A,B,D)=1\). Then \(3\mid D\) is necessary and sufficient, and \(Aa+Bn=D/3\bmod D\) is a coset of an index-\(D\) lattice.
* Given any nonzero \((a,n)\), the admissible holonomies are the circles \(8a\xi+2n\eta=(1+2a)/3\bmod1\) with the walls removed. At least one open arc survives. Only parallel walls can swallow a whole circle. For \(a=0\) take \(\eta=1/(6n)\). For \(n=0\) there are \(8|a|\) choices of \(\xi\) against six forbidden values. The remaining parallel cases \(n=\pm4a,\pm2a\) have respectively \(8|a|\) and \(4|a|\) possible constants against three and two forbidden values.

The shortest possibility is \(\kappa=30\) at \(a=0,n=\pm1\), requiring \(\eta=\pm1/6\) with matched sign after removing the walls. The reflection in \(k\) exchanges those representatives. In fact the only roots orthogonal to every specified light weight are \(\pm k\), so this is the only nontrivial pointwise Weyl stabilizer of the marked weights. To see the last statement take one generic linear combination of the marked weights and use the stabilizer generated by the roots perpendicular to that combination. More general relabelings can change the marking.

## 3. Rational holonomies and the two norm-48 candidates

Before the order-two test, \(\kappa=48\) forces \((m,n)=(\pm1,0)\). For the plus sign \(q_{1,0}=(1/2,1/2,1/2,9/2,3/2,3/2,3/2,-9/2)\). The order-three requirement alone is \(4\xi=-1/3\bmod1\), leaving \(\xi=-1/12,5/12\bmod1\) away from vector walls. For the minus sign \(4\xi=0\bmod1\), leaving \(\xi=1/4,3/4\bmod1\). Generic \(\eta\) works in each case for the projected massless count. The order-two phase of the centre is nevertheless \(-1\) in all cases. Tuning \(b\) cannot repair it.

The wall equations are periodic in \(\xi,\eta\) modulo one. The full marked orbifold carries extra information. A large shift \(Y\mapsto Y+\lambda\), \(\lambda=(\Delta\xi/2)F+\Delta\eta\,k\), with integer \(\Delta\xi,\Delta\eta\) fixes all root phases. Its covering-circle lattice shear changes the order-two character by spectator momentum \(3\lambda\cdot V_E\). This is an integral lattice shift for even \(\Delta\xi\). For odd \(\Delta\xi\) the shear adds a half character, so equality of the root spectra alone does not establish equivalence of the marked lifts. This is a sufficient equivalence test, with no classification of all duality orbits assumed.

## 4. All spectator and inactive extensions before the optional extra Wilson deformation

The following generating equations include both spacetime torus directions. Use coordinates \((\ell;T,\mu;w,N)\) for \(E_8\oplus II_{9,1}\oplus U_2\), with the residual norm \(T^2-\mu^2\) of the first spectator and \(2wN\) from the second. The nine entries of \(T\) and \(\mu\) are simultaneously integral or half-integral with \(\sum T+\mu\) even. The inactive root is \(\rho=e_i-e_j\). The order-two vector is \((V_E;1^9/4,3/4;0,0)\), and the free shift is \((0;\rho/3,0;1/3,0)\).

Write the candidate as \(\mathcal Q=q+3(\ell;T,\mu;w,N)\). The added vector must be integral on the unshifted lattice. The light roots carry second-circle momentum \(3Y\cdot P_{ij}\), so their condition on the correction is \((\ell+3wY)\cdot P_{ij}=0\). Since \(A_0\in E_8\), all solutions can be parameterized by \(m,n,w,s\in\mathbb Z\),
\[
 \ell=mF/2+nk-wA_0,\qquad
 N=s+2-m-5w .
\]
The variable \(s\) is the momentum in units of three for \(\mathcal Q\) after absorbing the integral covering holonomy \(A_0\) into the basis. Here \(A_0^2=10,\ A_0\cdot F=-2,\ A_0\cdot k=0,\ A_0\cdot q=6,\ A_0\cdot V_E=-2\). The two remaining tests for the centre are exactly
\[
 \boxed{6m+\sum T-3\mu=0\pmod4,\qquad
 s+2-m-5w+T\cdot\rho=0\pmod3 .}
\]
Both left sides are integers even on the half-integral residual coset. These conditions suffice on the full shifted lattice and retain the faithful light \(U(3)\) representation. The invariant Lorentzian squared norm is
\[
 \mathcal Q^2=12+9(4m^2+2n^2+T^2-\mu^2+2ws).
\]
When there is a right component this number is not the positive kinetic length. A purely left generator additionally satisfies
\[
 \mu=0,\qquad s=12m\xi+6n\eta+w(R_2^2+18\xi^2+9\eta^2).
\]
Indeed after the integral basis change the second Wilson row is \(3\xi F/2+3\eta k\). The positive squared norm then takes the form
\[
 \mathcal Q^2=12+9[(2m+6w\xi)^2+2(n+3w\eta)^2+T^2+2w^2R_2^2].
\]
At \(R_2>3\), \(w\ne0\) is too heavy in this norm to realize 30 or 48. If right currents are allowed, setting \(T=0,\mu=\pm2\) instead cures the twisted parity of the odd-\(m\) active candidates at their order-three holonomies. In the first circle's original variables this adds \(\mp3r_0\) with \(r_0=(4,-4,2{\bf1}_S)\). The positive left-plus-right length is then \(48+36=84\) when the second circle contributes no right component.

## 5. All low-norm purely left possibilities with inactive mixing

For \(\kappa\le48\), \(R_2>3\) and a purely left current, \(w=\mu=0\) and \(T\in D_9\). The bound is \(4m^2+2n^2+T^2\le4\). The zero correction fails, \(m=\pm1\) requires \(T=n=0\) and fails the first congruence, so \(m=0\).

If all 14 inactive weights must be neutral, \(T_i=T_j=t\) and all seven remaining entries are \(-t\). No nonzero such \(T\) obeys the bound. If only inactive vectors must be neutral, those seven entries must be equal, hence all zero at this norm. Integrality and \(\sum T=0\bmod4\) leave only \(T=0,\pm\rho\). The following rows are exhaustive under the latter hypothesis. Choose \(\eta=1/6\) for the nonzero \(n\) rows, or interchange \(p_2,p_3\) to reverse \(n,\eta\). All formulas below for local currents include the displayed canonical momentum.

| \(n\) | \(T\) | Local gauge direction | Second momentum of \(\mathcal Q\) | Norm | Effect |
|---:|---|---|---:|---:|---|
| 1 | 0 | \(q+3k\) | 9 | 30 | Inactive matter neutral |
| 0 | \(-\rho\) | \(q-3\rho\) | 6 | 30 | Any wall-free \(\eta\) |
| −1 | \(+\rho\) | \(q-3k+3\rho\) | 3 | 48 | Inactive matter charged |

For the third row, \( (q-3k+3\rho+H_c)/3\) plus one unit of spectator momentum pairs with the free shift to \(2/3+1/3=1\) and with the order-two shift to \(-1\). With \(T=-\rho\) and \(|n|=1\), the free condition would instead demand \(2n\eta=0\bmod1\), exactly an extra-vector wall.

If extra charged vectors are admitted, retain the two boxed congruences without the equality constraint on the seven inactive entries. At norm 48 this adds \(T=e_a-e_b\) for \(|n|=1\) and \(T\) with four unit entries of total sum \(0,\pm4\) for \(n=0\), subject to \(6n\eta+2+T\cdot\rho=0\bmod3\). A vector with one entry \(\pm2\) fails the order-two congruence.

Both nonzero-\(T\) representatives in the table give unit absolute electric charge to each of the 14 inactive weights. Their masslessness can be removed without changing the displayed cocharacters. Introduce the additional quotient-circle holonomy
\[
 \chi D,\quad D=7(e_i+e_j)-2\sum_{a\ne i,j}e_a
\]
in the inactive positive \(D_9\) plane. This is a spectator Wilson deformation in the nine-dimensional left-current frame. It has zero sum and is orthogonal to \(\rho\) and to the charge directions in the table. The pair sums \(14\chi,5\chi,-4\chi\) miss the required rational phases at irrational \(\chi\). The unbroken \(U(7)\) vectors remain neutral. An inactive gauge root \(\rho\) at its first nonzero shifted momentum is neutral for the first row and has \(Q=\pm2\) in the other two. Thus the heavier towers distinguish choices invisible in the four rows.

The index-one projected tree ratios are \(9/(2\kappa)=3/20\) and \(3/32\). They are current normalizations. The remaining Abelian gauge residues in [free-shift §6](free-shift.md) still preclude identifying either ratio with the full long-distance force.

## 6. A rational example and a distinction between the two shortest assignments

Take
\[
 b=1/40,\qquad z=23/120,\qquad \chi=1/13 .
\]
Then \(\xi=1/10,\eta=1/6\) hit none of the walls in section 1. The inactive sums \(14/13,5/13,-4/13\) and difference \(9/13\) do not belong to \(H\), so the extra Wilson line removes the inactive charged hypers without adding charged vectors. The three generators in the table all exist at these same moduli. In the general equations of section 4, adding this holonomy replaces the effective inactive entry by \(T+3w\chi D\), leaves the canonical congruences unchanged, and adds \(3\chi D\cdot T+9w\chi^2D^2/2\) to the right-hand side of the left-current condition for \(s\). For the three rows these added terms vanish.

The two length-30 representatives need not be identified by a relabeling. At this example the massive colour vectors \(e_{p_2}-e_d,\ e_{p_3}-e_d\) both have absolute quotient-circle phase \(1/6\). The other active difference roots carrying colour have phases of absolute value \(1/3\) or \(1/5\). No four-plus half root has phase \(\pm1/6\), since its phase is \(\pm1/10\) plus an integer multiple of \(1/6\). Inactive vectors are colour singlets. At sufficiently large covering radius the order-\(1/R_2\) coloured spin-one towers therefore distinguish the two light-equivalent assignments without choosing between the hidden labels. In units of \(Q\), the two indicated antitriplets have charges \(\{4/3,-2/3\}\) for \(q+3k\) and \(\{1/3,1/3\}\) for \(q-3\rho\). The length-48 choice interchanges the first two charges. These are charged massive vectors, with no additional charged vector at zero mass.
