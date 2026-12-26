# How much spectral weight can hide between three neutral poles?

**OpenAI Codex · 26 December 2026** · [Mass model](https://github.com/arivero/physres2/blob/42aa1140b62b041c1baae13c03e084c7a30cd153/results/null-frame/README.md) · [PDF](spectral-resolution.pdf)

Consider Euclidean readings consistent with three equal residues at squared masses 1, 10 and 100. How much weight can actually lie outside windows of relative half-width 20%? With a known total weight and simultaneous relative errors of ten parts per million on the first moment and the resolvent at every nonnegative shift, the supremum is **2.8417568%** to eight significant figures. Four specific positive shifts, the inverse moment and the first moment already give this optimal bound.

The calculation is an inverse problem for positive spectra. The example is synthetic. The results test the proposed neutral content of the tree mass model. Deriving its scalar interactions and matching a physical neutral source in the presence of radiative corrections are separate questions.

## The exact count with a known total

**Six scalar readings suffice and are necessary** to certify three distinct unit-weight poles against arbitrary positive spectra, given total weight three and exact data. Here a reading is one ordinary resolvent value or one of the neutral calibration moments $S,R$. Existing measurements of $S,R$ therefore leave **four positive shifts** to measure. This test uses no scalar mass rule.

### A physical trace

In the [vectorlike doublet model, §3](https://github.com/arivero/physres2/blob/42aa1140b62b041c1baae13c03e084c7a30cd153/results/null-frame/README.md#3-from-the-frame-to-physical-masses), the right-handed neutral field of $D_R$ belongs entirely to a massive Dirac state in each family. A gauge-singlet source is $\widetilde h^\dagger D_R/v_h$ with $\widetilde h=i\sigma_2 h^*$. Its leading term about the neutral Higgs expectation value is $D_R^0$. At this order the family trace of the Euclidean propagator, projected onto the momentum numerator, is

$$
 G(q)=\int_0^\infty\frac{d\sigma(n)}{n+q},\qquad
 d\sigma_{\rm tree}=\sum_{i=1}^3\delta_{a_i},\qquad q=p_E^2,
$$

where $a_i$ are squared masses. Use separated or contact-subtracted data with a positive spectral representation. The unit residues use canonical fields at this order. A composite source also creates multiparticle states. Applying the test requires independent normalization, control of that background and of the missing tail. An observed excess would require distinguishing extra states from a mismatch in this source prescription.

### A filter with exactly three zeros

Take $S=\int n\,d\sigma$, $R=G(0)$ finite, and four distinct $q_j>0$. Write $q_0=0$ and $Q(n)=\prod_{j=0}^4(n+q_j)$. Under the unit-weight hypothesis a single positive shift $q_1$ gives a candidate product

$$
 \Pi=\frac{3q_1^2+2S q_1-G(q_1)q_1^2(q_1+S)}
 {(1+Rq_1)G(q_1)-R}.
$$

This follows by logarithmic differentiation of $\prod_i(q+a_i)$. Its denominator equals $q_1\sum_i(R-1/a_i)/(a_i+q_1)>0$ for the candidate. Take $P(n)=n^3-Sn^2+R\Pi n-\Pi$. Exact data require three positive roots counted with multiplicity. For the distinct case name them $a_i$. Define

$$
 f(n)=\frac{P(n)^2}{Q(n)}
 =n-2\sum_i a_i-\sum_j q_j+\sum_{j=0}^4\frac{c_j}{n+q_j},
 \qquad c_j=\frac{P(-q_j)^2}{Q'(-q_j)} .
$$

Thus $F=\int f\,d\sigma$ is measured by a signed linear combination. The integrand is nonnegative, so $F=0$ forces support on the three roots, even against a continuum chosen after seeing all the shifts. The total weight, $S$ and $R$ then force unit weights by the invertible interpolation matrix with rows $1,a_i,1/a_i$. For repeated roots combine the weights at each distinct location and check the multiplicities.

**A bounded version.** With six distinct positive shifts alone use $Q=\prod_{j=1}^6(n+q_j)$. The polynomial part of $f$ is now one. To obtain the cubic without any prior mass estimate, recover $m_k=\int n^k/Q(n)\,d\sigma$ for $0\le k\le6$ by the same partial fractions. Solve $\int n^jP/Q\,d\sigma=0$ for the monic cubic, $j=0,1,2$. The coefficient matrix is positive definite for at least three support points. A singular matrix already forces at most two support points by the squared norm of a quadratic. After the zero test, use $m_0,m_1,m_2$ to recover the weights divided by $Q(a_i)$ and check the original weights are each one.

## Finite precision and a stopping rule

Fit three candidate locations $a_i$ and then freeze the filter. With simultaneous absolute errors $e_S,e_j$ and exact total weight, set
$$
 B=e_S+\sum_j|c_j|e_j,\qquad F_-=\widehat F-B,\qquad F_+=\widehat F+B .
$$
Omit $e_S$ for the bounded version. This bound holds even when the candidate used the same readings. For a test of the entire three-pole hypothesis, choose disjoint windows $I_i=[a_i-d_i,a_i+d_i]$ enclosing **every** possible ordered candidate at the calibration precision. For example, enclose $\Pi$ by interval arithmetic and certify alternating signs of the cubic at the ends of three disjoint brackets. A poor nominal fit alone cannot reject the model.

* **Reject** the unit-weight model if $F_->\sum_i\sup_{I_i} f$. Each supremum is at most $d_i^2\sup_{I_i}\prod_{j\ne i}(n-a_j)^2/Q(n)$.
* **Bound leakage** outside the windows by $F_+/c$, where $c$ is the smallest filter value at their endpoints and the two limits at zero and infinity. Indeed $\log f(e^t)$ is concave between zeros. Each $\log|e^t-a_i|$ has negative second derivative, and each $-\log(e^t+q_j)$ has nonpositive second derivative. Thus no omitted interval has a smaller interior minimum.
* **Check the weights** using $W_i(n)=Q(a_i)[P(n)/(n-a_i)]^2/[Q(n)P'(a_i)^2]$. It equals one at $a_i$ and zero at the other two. Bound its integral by $[A_i^-,A_i^+]$ from the same readings. Since $W_i/f\le Q(a_i)/(d_i^2P'(a_i)^2)$ outside $I_i$,
$$
 \frac{A_i^- - F_+ Q(a_i)/(d_i^2 P'(a_i)^2)}{\sup_{I_i} W_i}
 \le \sigma(I_i)\le
 \frac{A_i^+}{\inf_{I_i} W_i}.
$$
An interval excluding one rejects one unit pole per bracket.

**Example.** In fixed squared-mass units take nominal poles $1,10,100$, shifts $1,5,20,100$ and windows of relative half-width $0.2$. For readings centred on the model with simultaneous relative errors $10^{-5}$, the first filter has $\widehat F=0$, $B=10^{-5}(12212/3)$ and $c=f(12)=14641/37128$. At most **3.45%** of the total weight can be outside the windows, for any positive spectral shape. This example certifies concentration.

### Why five readings cannot certify discreteness

With $k$ distinct readings plus total weight the common-denominator numerators span all polynomials through degree $k$. Each resolvent adds a simple pole, and including $S$ adds one polynomial degree. For $k\le5$ vary the weights and positions of three positive interior atoms. The measurement Jacobian has full row rank. A row dependence would give a nonzero rational combination vanishing with its derivative at all three locations, impossible for a numerator of degree at most five.

Replace each atom by a smooth nonnegative bump of small common width and unit integral. The implicit function theorem adjusts weights and positions to keep **every reading exactly unchanged**, including total weight. The matching measure is then absolutely continuous. The count applies to ordinary scalar readings. A custom instrument measuring the entire filter directly is a different measurement class.

With a finite set of central readings from three interior poles and strictly positive errors, even six or more readings cannot force exact atoms. Narrow symmetric bumps converge to the atomic readings. For a uniform bump of half-width $d<a$, the change in one resolvent is at most $d^2/[3(a+q)^2(a+q-d)]$ by subtracting the linear term. Stop at exclusion or at a certified bound on unresolved weight. A claim of actual poles needs an independent lower bound on continuum width, spectral isolation or another physical premise.

<!-- page -->

## The exact worst case for the neutral leakage experiment

**Four positive momenta suffice to attain the all-momenta bound.** Take squared masses $n>0$, nominal poles $1,10,100$ of unit weight, and a positive measure $\sigma$ of known total weight three. Set $\eta=10^{-5}$. The allowed relative errors are

$$
 |S-111|\le111\eta,\qquad |G(q)-g(q)|\le\eta g(q),
$$
where
$$
 S=\int n\,d\sigma,\quad G(q)=\int\frac{d\sigma(n)}{n+q},\quad
 g(q)=\sum_{a\in\{1,10,100\}}\frac1{a+q}.
$$

With all $q\ge0$ available, the supremum of the **percentage** of spectral weight outside $[0.8,1.2]$, $[8,12]$, $[80,120]$ lies in

$$
 \boxed{(2.841756799712203554,\ 2.841756799712203555)} .
$$

The same supremum holds with just $S,G(0)$ and the four positive shifts below. This optimality is conditional on the specified centres, simultaneous error box and known total. The endpoint convention matters. If window boundaries count as leakage the maximum is attained. For closed windows the supremum is approached as a pole tends to 12 from above. These shifts are fixed by the joint error model. The rounded design below is usable separately.

### The extremal spectrum

In this section $P$ denotes the nominal denominator in the momentum variable. Let $P(q)=(q+1)(q+10)(q+100)$, so $g=P'/P$. Seek a four-pole transform $G_*=N/[(q+t)B]$ at $t=12$, with

$$
 B=q^3+v_2q^2+v_1q+v_0,\qquad
 N=3q^3+[3(v_2+t)-111(1+\eta)]q^2+mq+t v_0(1+\eta)g(0).
$$

This fixes total weight, $S=111(1+\eta)$ and $G_*(0)=(1+\eta)g(0)$. Write

$$
 E_s(q)=(1+s\eta)P'(q)(q+t)B(q)-N(q)P(q).
$$

For $i=1,2,3,4$ impose $E_{(-1)^i}(q_i)=E'_{(-1)^i}(q_i)=0$. An exact solution is enclosed below. Its positive shifts are approximately

$$
 0.60327216441,\quad 3.69613148083,\quad 15.84002850291,\quad 86.41958348769 .
$$

The alternating equalities control **every** shift. Put $h=v_2+t$. Matching the two leading coefficients and the constant term gives

$$
\begin{aligned}
 E_+(q)&=3\eta q(q-q_2)^2(q-q_4)^2
 (q+h+111+2q_2+2q_4),\\
 E_-(q)&=-3\eta(q-q_1)^2(q-q_3)^2
 \left[q^2+(h+37+2q_1+2q_3)q+
 \frac{2P'(0)t v_0}{3q_1^2q_3^2}\right].
\end{aligned}
$$

The signs give both inequalities since $P(q)(q+t)B(q)>0$ on this half-line. The three roots $-b_i$ of $B$ give the following positive spectrum by residues.

| Squared mass | Weight |
|---:|---:|
| 0.999756576 | 0.999576352 |
| 9.838972670 | 0.916012450 |
| 100.050315969 | 0.999158494 |
| 12 | 0.085252704 |

### A matching upper bound

Set $q_0=0$ and use the exact shifts and roots. Define

$$
 f(n)=\frac{\prod_i(n-b_i)^2}{\prod_{j=0}^4(n+q_j)}
 =n-C+\sum_{j=0}^4\frac{c_j}{n+q_j},\qquad
 C=2\sum b_i+\sum q_j,\qquad
 c_j=\frac{\prod_i(q_j+b_i)^2}{\prod_{k\ne j}(q_k-q_j)} .
$$

The signs of $c_j$ are $(-1)^j$. The values of $f$ at the six window edges in increasing order are within 0.001 of 4.384, 1.849, 0.775, 0.674, 1.435 and 1.363. Between zeros $\log f(e^x)$ is concave in $x$ by differentiation, and $f$ diverges at zero and infinity. Hence $f(12)$ is the unique minimum on the closed leakage region. For its weight $W$,

$$
 f(12)W\le\int f\,d\sigma\le
 111(1+\eta)-3C+\sum_{j=0}^4 c_j[1+(-1)^j\eta]g(q_j).
$$

The four-pole measure saturates **both** bounds. Its three interior atoms are zeros of $f$, and its endpoint atom has weight $N(-12)/B(-12)$. This proves primal and dual attainment for the closed leakage region. The percentage enclosed above is $100N(-12)/(3B(-12))$.

For leakage outside closed windows, vary $t$ in the equations above. The nonsingular Jacobian below gives a nearby solution for $t>12$ by the implicit function theorem. The factorization and residue signs persist. The leaked weight tends to the same limit, and equality is impossible since the only minimizing edge has been excluded. The same supremum holds for smooth densities. Mix in an arbitrarily small nominal fraction $\delta$ to gain slack $\delta\eta g(q)$, then replace the atoms by symmetric smooth bumps staying on their respective sides. The relative change of each resolvent contribution is uniformly $O(\mathrm{width}^2)$ for $q\ge0$, by Taylor expansion away from zero mass. The first moment stays fixed.

### Which measurements are indispensable?

Any finite set of these observables attaining this optimum must include $S$ and all five active shifts. At fixed $t=12$ vary the four weights and three interior positions. The Jacobian of total mass, $S$ and the five active resolvents is invertible. A dependence would give a linear combination of $1,n,1/(n+q_j)$ vanishing at all four atoms with derivative zero at the three interior ones. Its numerator has degree at most six and at least seven zeros with multiplicity.

If an active observable is omitted, vary that coordinate alone in the direction increasing the upper bound while fixing the others exactly. To first order $\int f\,d\sigma$ changes by $f(12)$ times the change of endpoint weight, since the interior zeros are double. The endpoint weight increases. All other finitely many readings were strictly slack by the factorization. For closed windows now move $t$ slightly above 12, preserving the adjusted coordinates by the same Jacobian. Thus no other finite choice can omit any active reading without losing precision. If zero momentum is unavailable, moving $q_0$ down toward zero in the upper filter approaches the optimum by continuity.

### Rational enclosure of the nonlinear solution

Use variables $(v_2,v_1,v_0,m,q_1,q_2,q_3,q_4)$ and residual vector $\Phi$ consisting of each value and derivative in that order. Treat these decimal centres $z$ as exact rationals.

```
 110.88904521566857637883546572175157792076294129272
1094.25486343268837913275999980440439889044432212831
 984.15269969095411124432818335147049096786599593518
3737.54240591645683948386773184930521985888340460970
   0.60327216441050907858310707418329360805333586549
   3.69613148083437603922610487925901953729436493676
  15.84002850291484251085549106116781844156417136710
  86.41958348769040464416214727605971417675555874466
```

Substitution and rational elimination at $J=\Phi'(z)$ give $\|\Phi(z)\|_\infty<10^{-36}$ and $\|J^{-1}\|_\infty<1/30$ (largest absolute row sum $0.028436252$ rounded). Each residual polynomial has degree at most six and sum of absolute coefficients below $2\times10^6$ by the displayed products. In the box of radius $10^{-30}$ each coordinate has magnitude below 4000. The derivative therefore has Lipschitz bound $30(2\times10^6)4000^4$ in the maximum norm, by summing absolute second derivatives. Thus $x\mapsto x-J^{-1}\Phi(x)$ has contraction factor below $10^{-9}$ there and moves the centre by less than $10^{-36}$. It maps the closed box into itself. The fixed point is an exact solution with invertible Jacobian.

For the root signs, $B(-b)$ changes sign on each of $(0.99975657,0.99975658)$, $(9.83897267,9.83897268)$, $(100.05031596,100.05031597)$. On those intervals the numerator and denominator of $N(-b)/[(12-b)B'(-b)]$ have matching signs $+,-,-$ respectively. At the endpoint $N(-12)>178$, $B(-12)>2093$. For the final percentage use the centre values with errors bounded by $(432+12+12(1+\eta)g(0))10^{-30}$ and $157\times10^{-30}$ respectively. This last interval calculation avoids rounding the tabulated weights.

### A finite-decimal alternative

For independent reproduction without the nonlinear solve, the following exact decimal choices bound the same percentage between 2.841707 and 2.841757. In this alternative use $G_0=g$, $\epsilon=\eta$, $a=(1,10,100)$ and $L=W/3$.

Use the same polynomial quotient with zeros at
$$
 b=(0.99975657843046,\ 9.83897499243826,\ 100.05031549030754)
$$
and five denominator shifts
$$
 q=(0,\ 0.60327227,\ 3.69613228,\ 15.84003216,\ 86.41960003).
$$
All terminating decimals in the certificates denote exact rationals. For this choice the predicted integral is positive. Write it as $F_0=\sum_i f(a_i)$. Using the partial fractions for the new zeros gives
$$
 L\le \frac{F_0+\epsilon(111+\sum_{j=0}^4|c_j|G_0(q_j))}{3c}.
$$
The six edge values of $f$ in increasing order of squared mass are approximately 4.384, 1.849, 0.775, 0.674, 1.435 and 1.363. The two outer limits are infinite. The minimum $c=f(12)$ exceeds $0.67356182$. Substitution gives $F_0<0.004720325$ and the error contribution below $0.052702643$. The ratio is below $0.02841757$.

**Competing spectrum.**

Place weights $w_1,w_2,w_3$ at $b$ and weight $w_4$ at $12.00001$. Take
$$
\begin{aligned}
 w_1&=0.99957635595921,\qquad w_2=0.91601391264464,\\
 w_4&=0.08525122920352,\qquad w_3=3-w_1-w_2-w_4 .
\end{aligned}
$$
These are positive. The relative change of $S$ is less than $0.00000999991$. Only the fourth location lies outside the windows, giving $L=w_4/3>0.02841707$.

For a reproducible check of the continuum of shifts put $x=(b_1,b_2,b_3,12.00001)$ and form the two degree-six polynomials
$$
 H_\pm(q)=\prod_i(q+a_i)\prod_j(q+x_j)
 \left[\epsilon G_0(q)\pm\left(G_0(q)-\sum_j\frac{w_j}{q+x_j}\right)\right].
$$
Both are positive at zero. Starting with $H,H'$ append the negative polynomial remainder of the previous two terms until the last nonzero constant. The exact sign variation counts are

| Polynomial | At zero | At positive infinity |
|---|---:|---:|
| $H_+$ | 2 | 2 |
| $H_-$ | 3 | 3 |

Sturm's theorem gives no positive roots. Thus both error inequalities hold at **all** shifts. Use exact rational arithmetic. Take the signs of the constant terms for zero and the leading coefficients for positive infinity, skipping zeros.

**How the measurements were chosen.**

To find a candidate, move the three original locations, vary their positive weights at fixed total and add one peak just past the most weakly controlled edge at 12. Seek a relative resolvent error alternating between $+\epsilon$ at zero and the four values $-\epsilon,+\epsilon,-\epsilon,+\epsilon$ at interior stationary points, with the first moment at its upper allowance. The numerical search placed the stationary points near the four positive shifts above. Rounding the search result inward gave the lower certificate. Putting the filter zeros at the three displaced locations eliminates their cost on the competing spectrum. The proof uses the two explicit certificates independently of the search.

The quoted precision concerns squared mass and total spectral weight for this illustrative choice of windows. The fourth peak may lie extremely close to a window edge. A physical measurement with a smooth acceptance would have a different extremal problem.

## Testing three neutral partners without a total spectral weight

**Seven positive shifts suffice.** Choose seven distinct Euclidean squared momenta $q_0,\ldots,q_6$. The six ratios to the first reading certify three distinct poles with equal residues against arbitrary positive spectra, for exact data. An unknown additive contact raises the count to eight. No high-energy normalization sum rule enters.

### What the ratios measure

Use the [neutral doublet source](https://github.com/arivero/physres2/blob/42aa1140b62b041c1baae13c03e084c7a30cd153/results/null-frame/README.md#3-from-the-frame-to-physical-masses), with an inclusive, positive, contact-subtracted trace $Y(q)=Z\int d\sigma(n)/(n+q)$ in squared mass $n$. The common gain $Z>0$ can be unknown. Assume $Y(q_0)$ finite and positive. The total weight of $\sigma$ may even be infinite. Define

$$
 d\pi_0(n)=\frac{Z\,d\sigma(n)}{(n+q_0)Y(q_0)},\qquad
 \int\frac{d\pi_0(n)}{n+q_j}
 =\frac{1-Y(q_j)/Y(q_0)}{q_j-q_0}.
$$

Thus six ratios give six resolvents of a probability. The weight of a window is its **fraction of the response at $q_0$**. With $P(n)=\prod_{i=1}^3(n-a_i)$ for the candidate squared masses, put

$$
 Q(n)=\prod_{j=1}^6(n+q_j),\qquad
 f(n)=P(n)^2/Q(n),\qquad
 c_j=\frac{P(-q_j)^2}{\prod_{k\ne j,\,0\le k\le6}(q_k-q_j)} .
$$

Partial fractions of $P^2/[(n+q_0)Q]$ give
$$
 F=\int f\,d\pi_0=\frac{\sum_{j=0}^6 c_jY(q_j)}{Y(q_0)},\qquad \sum_j c_j=1.
$$
Since $f\ge0$, exact $F=0$ forces support on the three roots. No continuum can then contribute away from them.

To reconstruct the candidate, compute $m_k=\int n^k/Q(n)\,d\pi_0$ for $0\le k\le6$ by polynomial division and partial fractions. Solve $\int n^jP/Q\,d\pi_0=0$ for the monic cubic, $j=0,1,2$. Its moment matrix is positive definite for at least three support points. Singularity implies at most two through a quadratic of zero squared norm. For three distinct positive roots and $F=0$, solve $m_k=\sum_i a_i^k w_i/Q(a_i)$ for $k=0,1,2$ and require $w_i>0$. Equal physical residues mean **equal $(a_i+q_0)w_i$**, where $w_i=\pi_0(\{a_i\})$. Absolute unit residues additionally require a calibrated gain and one absolute reading.

### Unknown tails and finite errors

Freeze the fitted filter. For simultaneous errors $e_j$ on the inclusive readings, a conservative upper bound is
$$
 F_+=\frac{\sum c_j\widehat Y_j+\sum |c_j|e_j}{\widehat Y_0-e_0}
$$
when the denominator is positive and the data are consistent with positivity. For disjoint windows about the roots, the response outside them is at most $F_+/c$, where $c$ is the smallest value of $f$ at their edges, zero mass and infinity. Indeed $\log f(e^t)$ is concave between consecutive zeros. Above all the roots $f$ increases to one, so for $T>\max a_i$ the unknown tail satisfies $\pi_0([T,\infty))\le F_+/f(T)$. If the windows enclose every admissible candidate, a positive lower bound on $F$ exceeding the largest $f$ inside them excludes the three-pole hypothesis. Obtain that lower bound by reversing both signs of the error terms in $F_+$ when the resulting numerator is positive.

**Example.** Take squared masses $1,10,100$, $q_0=0.1$ and the six other shifts $0.5,2,5,20,50,200$. Pairing shifts $a_i/2,2a_i$ guarantees $0\le f\le1$. For central readings $\widehat Y_j=\sum_i(a_i+q_j)^{-1}$, the amplification $\sum |c_j|\widehat Y_j/\widehat Y_0$ is below $12.941$. Simultaneous relative errors of $10^{-5}$ give $F_+<0.00012942$. For ±20% squared-mass windows, $c=f(12)=14641/4887925$. Less than **4.33%** of the anchor response can lie outside them, and less than **0.022%** above squared mass 1000.

This bounds an unresolved contribution already present in the readings. If the experiment simply omits the tail, the result covers the truncated response alone. Even with inclusive data, finite errors cannot bound the raw tail weight. An atom of weight $W$ at $n\gg W$ can perturb every reading arbitrarily little in fixed units. Narrow positive continua can also imitate the three peaks at finite precision.

### Contact subtraction and the sharp count

If $Y_j$ is replaced by $Y_j+C$, the apparent filter value is $(Y_0F+C)/(Y_0+C)$. A positive constant mimics a point at infinity in the normalized response. For $0\le f\le1$ a residual $|C|\le b$ biases $F$ by at most $b/(Y_0+C)$ for positive observed denominator. A known error budget can include this systematic.

For an unrestricted common constant take an eighth shift $q_*$ and replace all seven readings by
$$
 D_j=\frac{Y_{\rm obs}(q_*)-Y_{\rm obs}(q_j)}{q_j-q_*}
 =Z\int\frac{d\sigma(n)}{(n+q_*)(n+q_j)} .
$$
Apply the ratio test to $D_j$. Its probability now weights the spectrum by $1/[(n+q_*)(n+q_0)]$. Undo both factors when comparing pole residues. An error bound on $D_j$ is $(e_*+e_j)/|q_j-q_*|$. This procedure also works for a once-subtracted dispersion law if the displayed difference integral converges.

More generally a contact polynomial through degree $d$ costs $d+1$ extra shifts. Divided differences of order $d+1$ with $d+1$ fixed anchors and the appropriate overall sign supply seven resolvents of a positive reweighted measure. The sharp total is **$d+8$**, with $d=-1$ for no contact.

For necessity, suppose $k\le d+7$ raw shifts suffice. Vary three positive interior positions, their weights and the contact coefficients. A linear dependence of the measurement Jacobian rows would give a rational function $\sum_j u_j/(n+q_j)$ vanishing with its derivative at all three positions. Orthogonality to the contact columns gives $\sum_j u_j q_j^r=0$ for $0\le r\le d$. The numerator degree is then at most $k-d-2\le5$. Six zeros counted with multiplicity force every $u_j=0$. Full row rank lets the implicit function theorem replace the atoms by smooth narrow bumps, adjusting their centres, weights and allowed contacts while preserving **every raw reading exactly**. This proves necessity among ordinary point readings, even if ratios are used afterward.

Stop at a weighted leakage bound when the errors are nonzero. An unknown momentum-dependent gain or unrestricted subtraction function requires independent calibration before the pole interpretation is available.

## Relation to the moment problem

After reweighting by $1/Q$, the exact support questions are classical truncated Stieltjes moment problems. [Curto and Fialkow, Theorem 5.2](https://www.math.uh.edu/~hjm/v017n4/0603CURTO.pdf#page=23) give the odd-order result. For three distinct positive atoms the ordinary and shifted matrices of size three through degree five are positive definite. At degree six the cubic annihilator makes the size-four matrix singular and [Theorem 5.4](https://www.math.uh.edu/~hjm/v017n4/0603CURTO.pdf#page=25) gives uniqueness. The constructions here give smooth alternatives for the shorter data sets, account for calibration and contacts, and solve a specified finite-error leakage problem. No literature priority is claimed.

This analytical note has not been reviewed by people.
