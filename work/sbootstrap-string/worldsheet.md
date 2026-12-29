# Can a local string current transport the adjoint fermion?

**Working calculation for the sBootstrap question, 29 December 2026.** A constrained current reproduces the required motion at every separation. A positive wave action with the same static current predicts a nonzero transition into the first excited even orbital. The two theories can therefore be separated by driving the ends. Both require a new coupling between the carrier and the current.

## Physical input and scope

In the [QCDString electric trap](https://github.com/arivero/qcdstring/blob/e44416c/outputs/2025-where-the-flux-lives/endpoint-partner-test.md#L43-L74) two fundamental ends and a mobile adjoint form a singlet of an extra one-dimensional \(SU(2)\). Electric flux gives the exterior slope \(8\sigma/3\), where \(\sigma\) is the common fundamental tension. Work in the dimensionless nonrelativistic units of [PhysRes2, §§1–3](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.md), at fixed particle content and spin projection, with \(\hbar=1\). Use \(\tau\) for time and \(t\) for the kinetic coefficient. For end masses \(am,bm\) and carrier mass \(m\), set

\[
 k=1/a+1/b,\quad t=1+1/(a+b),\quad \gamma=b/(a+b),
 \quad p=-\gamma r,\quad q=(1-\gamma)r,\quad r>0 .
\]

Grant the compensated rest offset and tuned contacts in [DualSM, §§1–3](https://github.com/arivero/dualsm/blob/c3f800a/papers/ADJOINT-TRANSPORT.md#L19-L103). Neither follows from electric flux. Let \(D\) be the distance to \([p,q]\), \(L=t^{1/3}\), \(f(y)=\mathrm{Ai}(y)/\mathrm{Ai}(0)\) and \(g_0=-f'(0)\). The frozen orbital operator and its normalized ground state are

\[
 h_r=-t\partial_x^2+D-t^{2/3}g_0[\delta(x-p)+\delta(x-q)],
 \qquad h_r\phi=0,\qquad
 W=f(D/L)^2,\quad A=Lg_0^2,\quad Z=r+2A,\quad \phi=\sqrt{W/Z}.
\]

The two exterior regions will be called caps. Each contributes \(A\) to \(Z\) by the Airy integral. The even Hamiltonian is \(H_e=-k\partial_r^2+V(r)\), with \(V=3r/8\) in the trap. The proposed map is \(J\psi=\phi\psi\). Ordinary recoil breaks the equality even when the static contact is retuned [as proved in PhysRes2, §2](https://github.com/arivero/physres2/blob/f0e0156e80e327c320983203c5b61f23631df2ff/results/adjoint-recoil/README.md#switch-on-the-static-contact).

## A local action with a constrained current

Use physical distance \(x\) on the straight sheet extended through the two caps. Introduce one material field \(U(\tau,x)\), with \(U(-\infty)=0,\ U(+\infty)=1\). The density \(n=U_x>0\) and flux \(j=-U_\tau\) obey \(n_\tau+j_x=0\) identically. Let \(u=j/n\). Add the following terms to the end action \(\int d\tau[\dot r^2/(4k)-V(r)]\), with one occupied fermion component \(\chi\) in the odd sector.

\[
 \begin{split}
 S_{\rm con}&=\int d\tau\,dx\ \Lambda\,\partial_x(U_x/W),\\
 S_\chi&=\int d\tau\,dx\left[
 \frac i2\chi^\dagger\overleftrightarrow{\partial_\tau}\chi+
 \frac i2 u\chi^\dagger\overleftrightarrow{\partial_x}\chi-
 \chi^\dagger h_r\chi\right].
 \end{split}                                                     \tag{1}
\]

Here \(a\overleftrightarrow{\partial}b=a\partial b-(\partial a)b\). Treat the current constraint by classical reduction before quantizing the end coordinate. It fixes

\[
 n_0=W/Z=\phi^2,\qquad U_0=\int_{-\infty}^x n_0\,ds,\qquad
 u_0=\dot r\,v,\qquad v=-\partial_rU_0/n_0 .
\]

In the interior \(v=[x+A(1-2\gamma)]/Z\). In the left and right caps respectively it is \(-\gamma+T(D)/Z\) and \(1-\gamma-T(D)/Z\), where
\(T(y)=\int_y^\infty f(s/L)^2 ds/f(y/L)^2\).
Thus the same local prescription yields both identical cap lengths and the full Airy tail law.

The unit advection coefficient and the choice of susceptibility \(W\) in (1) are physical assumptions. They are forced within a restricted class. Use an arbitrary identical positive cap weight \(w(y)\), with unit bulk weight, and a constant advection coefficient \(\beta\). Matching the interior slope for all \(r\) requires \(\beta/(r+2\int w)=1/(r+2A)\), hence \(\beta=1\) and \(\int w=A\). The tail law then requires \(F/w=T\), where \(F(y)=\int_y^\infty w\). The initial value problem \(F'=-F/T,\ F(0)=A\) fixes \(w=f^2\) in physical distance units. A microscopic calculation can test the whole susceptibility independently of the contact energy.

## Why this changes the physics

Writing \(B_v=v\partial_x+v_x/2\), the carrier equation reads \(i(\partial_\tau+B_u)\chi=h_r\chi\). Its laboratory probability current is \(2t\,\mathrm{Im}(\chi^\dagger\partial_x\chi)+u|\chi|^2\). The second term advects a real profile that would have zero ordinary current. Keep the trap and all position probes fixed in \(x\). A passive relabelling \(x\mapsto U\) transforms those probes and the ordinary kinetic term together and cannot generate this additional measured flow.

With \(G_v=-iB_v\) Hermitian, the first-order action contains \(-\dot r G_v\) in the one-particle sector. The end momentum is \(\dot r/(2k)-G_v\). Quantize by the symmetric generator and its full covariant square, including the quadratic term. This is an ordering choice. On the transported Neumann form domain of [DualSM §3](https://github.com/arivero/dualsm/blob/c3f800a/papers/ADJOINT-TRANSPORT.md#L80-L103),

\[
 H_o=k(-i\partial_r+G_v)^2+h_r+V,\qquad
 (\partial_r+B_v)\phi=\frac{\partial_r n_0+\partial_x(vn_0)}{2\phi}=0,
 \qquad H_oJ=JH_e.                                             \tag{2}
\]

Equation (1) is local in its fields but elliptic on every time slice. It transmits the density constraint instantaneously. Eliminating it gives a spatially nonlocal interaction between the ends and the particle.

## What a propagating current predicts

Replace \(S_{\rm con}\) by a positive-energy acoustic field with the same static susceptibility,

\[
 S_c=\frac{\mathcal K}{2}\int d\tau\,dx\,
 \frac{c^{-2}U_\tau^2-U_x^2}{W},\qquad \mathcal K>0,\quad c>0.  \tag{3}
\]

At fixed \(r\) it gives \(U_0\) and a common static energy \(\mathcal K/(2Z)\). It also adds inertia for moving ends. Compare the same sheet in both sectors with externally prescribed ends, in the classical probe limit where the carrier's feedback on (3) is negligible. The following is linear response in the displacement, with no free incoming waves. Work off the sheet resonances, or use the retarded prescription. The tails can first be regulated at large fixed distance and the linearized limit taken before removing that cutoff.

Drive \(r=r_0+\epsilon e^{-i\omega\tau}\), with the real part understood. Write \(U=U_0(r_0)+\epsilon e^{-i\omega\tau}\xi\), \(\xi_0=\partial_r U_0\), and \(\Omega=\omega/c\). Varying (3) and subtracting the differentiated static equation gives

\[
 (\mathcal A-\Omega^2)\xi=\mathcal A\xi_0,\qquad
 \mathcal A=-W\partial_x W^{-1}\partial_x,\qquad v_\omega=-\xi/\phi^2 . \tag{4}
\]

The equation is in the weak sense across both moving contacts. At fixed \(r_0\), set \(B=\partial_x-\phi'/\phi\). The ground-state transform gives three useful identities,

\[
 B^\dagger B=h_r/t,\qquad
 \phi^{-1}\mathcal A\phi=BB^\dagger,\qquad
 B^\dagger(\xi_0/\phi)=-2\partial_r\phi .
\]

The derivative jumps of \(\phi\) give the two attractive contacts in \(B^\dagger B\). The putative zero mode \(1/\phi\) of \(B^\dagger\) is nonnormalizable. Thus the current waves have frequencies \(c\sqrt{E_n/t}\), where \(h_r|n\rangle=E_n|n\rangle\), \(n\ge1\). In the transport residual \(R=(\partial_r+B_{v_\omega})\phi\), the static piece cancels and \(R=B^\dagger[(\xi-\xi_0)/\phi]/2\). Moving \(B^\dagger\) through the resolvent of (4) gives

\[
 \boxed{\quad R_n(\omega)=
 \frac{\omega^2}{\omega^2-c^2E_n/t}\,d_n,\qquad
 d_n=\langle n|\partial_r\phi\rangle .\quad}                       \tag{5}
\]

This statement concerns the specified wave action. In particular it gives \(O(\omega^2)\) residual per unit end speed for slow drive. An arbitrary sudden displacement would require an immediate change of \(n_0=1/Z\) in the middle of the string, beyond the domain of dependence of a retarded local wave driven only at the ends. Exact transport for all such histories requires another ingredient.

## A measurable line

For equal end masses, \(d_1=0\) by parity and **\(d_2\ne0\)**. On \(x\ge0\), choose the first excited even eigenfunction positive beyond its unique node. The function \(\partial_r\log\phi\) is constant on the interior and jumps upward at the right cap, where it increases strictly. This follows from \((f'/f)'=y-(f'/f)^2<0\), using \((f')^2-yf^2=\int_y^\infty f^2 ds\). Subtract its value at the node using orthogonality to \(\phi\). The remaining overlap has one sign and is strictly positive on a set of nonzero measure. For unequal masses the midpoint also translates, giving a nonzero odd overlap \(d_1=-(1/2-\gamma)\langle1|\partial_x\phi\rangle\).

For a small cosine drive the instantaneous excitation amplitude obeys \(\dot c_n=-\dot r\,e^{iE_n\tau}R_n\) to first order in the steady harmonic response. At \(\omega=E_2\), away from any excited sheet pole, the leading secular probability over a duration \(\mathcal T\) is \(\epsilon^2 E_2^2\mathcal T^2 |R_2|^2/4\) before saturation. Relative to the same trap with the advection vertex disabled the ratio is

\[
 \left|\frac{E_2}{E_2-c^2/t}\right|^2 .
\]

Measure \(c\) independently. The constrained theory predicts zero excitation. The propagating model predicts the displayed finite line, with a sign change in the amplitude across resonance. Resonant mixing, backreaction and widths need a coupled treatment.

This gives a test of the carrier interaction on the specified one-dimensional string. A four-dimensional supercurrent, a mechanism cancelling the rest offset and a microscopic origin for unit advection remain open. The proposed two-vortex mode lives in a separate Higgs vacuum with a separation modulus. Its two-core overlap does not determine the recoil vertex in (1). A static D5–D9 overlap would likewise need a derivation of the velocity-dependent vertex on this line.
