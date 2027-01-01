# Link fields and the quartic in the rank-one ISS calculation

**1 January 2027 · [Issue 28](https://github.com/arivero/physres2/issues/28).**
Use the [four-flavour baryon–meson theory](iss_cw_koide.md) with one
magnetic colour and equal positive sources. There are no magnetic
gauge bosons. Vary one diagonal entry $x=|X|/\mu$. The same link
sector is repeated for each diagonal background after flavour rotation.

The fermion block divided by $h\mu$ is
$\left(\begin{smallmatrix}x&1\\1&0\end{smallmatrix}\right)$.
The scalar squared blocks in units $(h\mu)^2$ are
$$
 \begin{pmatrix}1+x^2+\eta&x\\x&1\end{pmatrix},\qquad \eta=\pm1 ,
$$
each twice for real scalars. At zero their eigenvalues are
$(2,1)$ and $(0,1)$. Omitting the two link masses led to the
[spurious tachyon](https://github.com/arivero/physres2/blob/d5e7ab0961dbd90fe513a094c49b87f4fb596831/results/iss_kahler_oneloop.md#L27-L59).

## Equal-source expansion

Put $k=p_E^2/(h\mu)^2$, $L=1+k$, $D=L+kx^2/L$. Eliminating the
links gives the potential difference in units $(h\mu)^4/(64\pi^2)$,

$$
 U(x)-U(0)=4\int_0^\infty k\,dk
 \log\!\frac{1-1/D^2}{1-1/L^2}.
$$

It increases with $x>0$. Expansion in $x^2$ gives $8I(1)$ and
$$
 4\int_0^\infty {k^3\over L^4}
 \left[1-\frac{1+1/L^2}{(1-1/L^2)^2}\right]\,dk
 =14/3-8\log2.
$$
Hence $U=\mathrm{const}+3.090354889x^2-0.878510778x^4+\cdots$.
The [independent mass trace](iss_kahler_oneloop.py) checks both
coefficients. The quadratic term agrees with the equal-mass
[ISS calculation](https://arxiv.org/pdf/hep-th/0602239#page=7).
A pure external quartic $\Delta U=a x^4$ chosen to make $x=\sqrt3$
stationary needs $a=-0.179128$ and leaves curvature $-7.30976$.
A stationary value in this variable alone does not impose a Koide seed.

## Which Kähler coefficient?

Matching just the curvature to $K=|X|^2-c|X|^4$ would give
$V\simeq|F|^2(1+4c|X|^2)$, with $|F|=h\mu^2$. It yields
$c=h^2(\log4-1)/(32\pi^2\mu^2)$, or $0.00122312 h^2/\mu^2$,
smaller than $1/(12\mu^2)$ by a factor $68.13/h^2$. The sign of
the inferred term in $K$ is negative. At equal sources the splitting
is order one and higher powers of $F$ can contribute to this curvature.
The two-derivative, small-$F$ coefficient is isolated by taking
$r=\mu_i^2/\mu^2\to0$ at fixed link mass. Since $I(r)/r^2\to1/3$,
that coefficient is instead $h^2/(96\pi^2\mu^2)$.
The quartic of the **potential** by itself is not a Wilsonian Kähler
coefficient. No singular metric or nonzero vacuum follows from either
local expansion.
