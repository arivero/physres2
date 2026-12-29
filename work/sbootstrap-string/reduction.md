# A colour and electromagnetic sector from an exceptional circle enhancement

Research calculation for the sBootstrap programme. The first target is the vectorlike charge content that [ConnesKK assigns to nine dimensions](https://github.com/arivero/conneskk/blob/13a635e/STRATEGY.md#L22-L45). The construction below reaches that representation in a specified perturbative massless sector. A second calculation detects extra massless currents. The colour embedding and electromagnetic generator are choices to be tested.

## 1. Before assigning charge

Start with the heterotic circle lattice $U\oplus D_{16}^+$ and norm $2wn+\lambda^2$. Choose seven of the sixteen coordinates, including the extra line $h$, set $A=-\mathbf1_7/2$ on them and zero elsewhere, and take $R^2=1/8$ in the convention $p_R\propto n-A\cdot\lambda-w(R^2+A^2/2)$. This is the known [$E_8\oplus D_9$ circle enhancement](https://arxiv.org/pdf/2007.10358#page=21). For a massless root, $s$ the sum on the seven gives $n=w-s/2$. Integrality forces $s$ even and excludes half-integral spinor labels. The active coordinates become

$$
z=(\lambda_1-w/2,\ldots,\lambda_7-w/2,-w/2).
$$

They fill $E_8$, with an orthogonal $D_9$ on the other coordinates. At winding zero the active roots are the 84 of $D_7$. Winding $\pm1$ gives 64 per sign and $\pm2$ gives 14 per sign. The result is 156 extra roots. The larger value in [Eq. (3.16)](https://arxiv.org/pdf/1805.11128#page=25) appears to include $(1^7,\pm1,0^8)$ and its images. They have $|n|=3/2$ for $|w|=2$ and fail the paper’s [integer-momentum condition](https://arxiv.org/pdf/1805.11128#page=18). This check concerns the count. The enhancement itself was already known.

### The orbifold grading

Reflect $T^4$ and act by the character $V=(1^{15},-3)/4$, with the exceptional entry on $h$. The massless active algebra splits as $E_7\oplus A_1$ and its odd $(56,2)$. Put $\theta=\mathbf1_8/2$. Relative to $SU(8)$ the even roots are differences, four-index roots $\sum_{i\in I}e_i-\theta$ for $|I|=4$, and $\pm\theta$. The odd roots are

$$
e_i+e_j,\quad e_i+e_j-\theta,\quad\text{and their negatives},\qquad i<j.
$$

These give the two weights of the $A_1$ doublet for each pair. The other factor has even algebra $\mathfrak u(9)$ and odd $\Lambda^2\mathbf9$ and conjugate. See the [full circle map](junction-lattice.md) for the lattice outside the root system. The nine labels of this last factor count neither spacetime dimensions nor internal coordinates.

## 2. Two readings of the same kind of junction

First, take two triples $U,D$ and two lines $h,l$ inside the eight. A four-index coupling in $U\otimes\Lambda^2D\otimes h$ proportional to the alternating tensor is invariant precisely when $U=(\det D\,z_h)^{-1}D$ in the chosen bases. Here $z_h$ is the phase on $h$ and the determinant of the eight sets $z_l=\det D\,z_h^2$. Thus $\Lambda^2D$ and $(U\otimes h)^*$ have the same transformation law **before** assigning any electric unit. In another embedding, a down block can be $\bar3\otimes\bar3$ of two initially independent groups. On their diagonal it is $3+\bar6$. Electric charge alone cannot distinguish it from three triplets. The charged current into a remaining triplet has no singlet on the $\bar6$ part. See [the colour–flavour test](junction-lattice.md).

### A different reduction

Now keep colour on just three entries $d_i$ and put $K=(d_1,d_2,d_3,h)$ and $P=(p,p_2,p_3,p_4)$, with $p_4$ the eighth circle coordinate. Initially take $q=3Q=(-1,-1,-1,3;0,0,0,0)$. Thus the remaining triplet of labels can serve as flavour. In these coordinates the even root

$$
\Gamma=e_{d_1}+e_{d_2}+e_{d_3}+e_h-\theta
$$

is neutral and commutes with colour. Set $\alpha=e_{d_a}+e_{d_b}$ and $\beta=e_{d_c}+e_h-\theta$ for distinct colours. Then $\alpha+\beta=\Gamma$ and $\alpha\cdot\beta=-1$. The root operator for $-\Gamma$ takes $\alpha$ to $-\beta$ with unit modulus in a unit-root basis. This is the volume pairing on $\Lambda^2 K$. The first state has two down indices, the other has one colour index and the determinant line. They have the same residual charge. The sphere of unit vectors in the real six of this exterior square is $SU(4)/USp(4)=S^5$. Its existence as a homogeneous space doesn't establish a metric compactification. See [the nine-dimensional comparison](nine-dim.md).

A preserved supercharge keeps each gauge root. The root rotation is an additional current, and a Wilson line can select linear combinations of its two inputs. A gauge rotation by itself gives no physical mixing probability between separately identifiable particles. This limitation also applies to the [first junction and its Weyl transforms](junction-pole.md).

## 3. Remove the unwanted charged vectors

Gauge holonomy alone encounters a sharp problem. The up triplet or its conjugate has the pair labels $dh$ or $dd$, and a down triplet has $dp_i$. If their $\theta$ signs agree, choose a shared colour index. The difference is an even charged root. If their signs differ, choose disjoint colours. The sum is then an even charged four-index root. A toral projection retaining both also keeps a charged vector. Small departures obey the corresponding bound on its mass by the triangle inequality for shifted momenta.

For a concrete alternative, on two hexagonal two-tori add rotations by $+2\pi/3,-2\pi/3$ and a translation by a third of the other spectator circle. Use an inactive root $\rho=e_i-e_j$ divided by three for the gauge shift. The rotation and gauge shift both have norm squared $2/9$. With the order-two shift the order-six test gives $6[(3/2+2/9)-2(5/6)^2]=2$. The translation is null as a lattice shift. Use the commuting lifts with no discrete torsion. See [the full conditions and massive sectors](free-shift.md).

Set $r=1/3$, take irrational $b$, and put $Y=a+t\theta$, where in the displayed order of $K,P$

$$
a=(b,b,b,b+2r,\ b-2r,b+1/6,b-1/6,-7b),\qquad t=2b-r.
$$

These are phases on the quotient circle. Use $3Y$ on the cover. The new rotation gives the internal polarizations phases $\pm r$ absent from the spacetime vector. Even roots survive only for integral pairing with $Y$. Among differences only the colour roots survive. Every four-index sum has irrational part $\pm4b$ and the remaining $A_1$ roots have phase $\pm 2t$.

### Surviving matter

The odd roots have phases $a_i+a_j\pm t$. For pairs without $p_4$ only the minus sign can cancel the irrational part, and for pairs including $p_4$ neither sign can do so. Among the first seven entries the offsets in sixths are $(0,0,0,4,-4,1,-1)$. Their sum for a pair plus two must be $\pm2$ modulo six. This leaves the following weights $P_{ij}=e_i+e_j-\theta$ and their conjugates.

| Pair | Gauge phase mod 1 | Colour | $Q$ | Number |
| --- | ---: | --- | ---: | ---: |
| $dd$ | $+1/3$ | $\bar3$ | $-2/3$ | 3 |
| $dp$ | $-1/3$ | $3$ | $-1/3$ | 3 |
| $hp$ | $+1/3$ | $1$ | $1$ | 1 |
| $p_2p_3$ | $+1/3$ | $1$ | $0$ | 1 |

Counting one hypermultiplet per weight pair gives eight quaternionic dimensions. The two Weyl fermions of each have opposite charges. This realizes the colour and electric character of one Dirac family including a neutral lepton in this sector. The choice of triplet and holonomy is an input. Additional neutral states and gauge fields are present. The original $\Gamma$ has phase $4b+2r$ and is removed from the massless spectrum. It would be inconsistent to keep its massless transition in this vacuum.

### Global charge matters

Locally $q=3Q$ gives the table. On the freely translated winding sectors the purely left generator with this active weight has a problem. With $H_c=(1,1,-2)$ acting on the three colours, $(q+H_c)/3=e_h-e_{d_3}$ is precisely an unwanted charged gauge root. The test for an honest $U(3)$ quotient on the translated coset would keep it. In fact $Y\cdot q=2$, so the centre test fails by $2/3$.

There is a repair using only the active $E_8$. Write $k=e_{p_2}-e_{p_3}$ and use

$$
q'=q+3k,\qquad k\cdot Y=1/3,\qquad q'\cdot Y=3.
$$

All four rows have zero pairing with $k$. On the covering circle the purely left lift is shifted by nine units of momentum. Now $(q'+H_c)/3$ pairs integrally with the translated sectors and the original reflection shift. The shift of the heavy charges is real. At one left-moving level, $q'^2=30$ gives the projected ratio $e^2/g_3^2=(1/2)/(30/9)=3/20$. This uses the norm of the chosen line. A measurement involving all massless fields has a different answer.

## 4. An observable that tests the missing step

Average each triplet over colour and denote the four resulting weights by $v_U,v_D,v_L,v_N$ in table order. With $D=\sum_i e_{d_i}$ they are

$$
v_U=2D/3-\theta,\quad v_D=D/3+e_p-\theta,\quad
v_L=e_h+e_p-\theta,\quad v_N=e_{p_2}+e_{p_3}-\theta .
$$

Since $P_{ij}\cdot P_{kl}$ is the number of common indices, the reduced Abelian spin-one pole in this basis is

$$
G=\begin{pmatrix}
4/3&2/3&0&0\\
2/3&4/3&1&0\\
0&1&2&0\\
0&0&0&2
\end{pmatrix}.
$$

The determinant of the down–lepton block is $5/3$. With only one photon it would vanish for every choice of charge normalization. With all four rows the determinant is $8/3$. For example, the projected photon contributes $-1/5$ to the up–lepton entry and the other exchanges cancel it at this order. The rank test is insensitive to an invertible redefinition of the Abelian gauge fields.

One problematic current is $X=3v_D+v_L$. It has $X^2=20$, is orthogonal to $q'$ and acts on the four rows with charges $(2,5,5,0)$. The one visible-neutral active hypermultiplet cannot break it. Nor can that hypermultiplet condense by itself in the zero Fayet–Iliopoulos vacuum. The moment maps require $|z|^2=|\tilde z|^2$ and $z\tilde z=0$. The two fields must both vanish.

There is a useful restriction on nearby tunings. For the unmodified charge $Q=v_L-v_D$, any colourless neutral odd root pairs equally with $dp$ and $hp$. If this common product is $+1$, one difference is an even root of zero phase, because the two required phases are opposite. For $-1$ use the sum instead. Either case brings back an electrically charged vector. Therefore keeping those phases and excluding such vectors forces this class of potential Higgs roots to commute with $X$. For the modified $q'$ the equality must be rechecked whenever a new state has nonzero $k$ weight. The explicit spectrum above is sufficient at the stated point.

## What to try next

An alternative with a single communicating Abelian generator exists at the level of a smooth K3 compactification. It preserves the same colour and electromagnetic embedding and changes the matter multiplicities. See [the flux and anomaly calculation](visible-current.md).

A candidate decoupling mechanism has to lower the rank of the massless exchange to one, retain the photon charge lattice, and keep the fermion transition with its normalized strength. Give the additional axion or Higgs charges explicitly and compute the kernel of their gauge mass matrix. A different possibility is a vectorlike boundary with a smaller current algebra. Both routes require their own consistency and spectrum tests. No weak chirality, dynamical identification of the top, or QCD confinement follows from this one-family construction.
