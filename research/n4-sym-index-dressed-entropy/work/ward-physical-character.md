# Physical activity and near-row character

The independent-cycle bound in [ward-macdonald-allmode.md](ward-macdonald-allmode.md) has a radius constant that deteriorates as the two tangential radii close. The physical activities impose additional algebraic structure. This note gives an exact character expansion that retains it: low order in the small physical variables sees only characters with few boxes below their first row. Weighted tableau estimates control these tails without a factorial loss. A stated, still unproved, character-trace estimate would give a transverse radius proportional to the remaining angular gap and would meet the counterexample criterion. The full physical letter is included by the existing arbitrary-activity Ward operator; no additional operator extension is needed. The reduction and its combinatorial estimates are complete new derivations awaiting review; the needed character-trace estimate is not claimed.

## Parameter and scope

Use the Ward convention

$$
q=x_1,\qquad u=x_2,\qquad z=x_3,\qquad s=y,
\qquad h=\frac{quz}{s}.
\tag{1}
$$

Thus $s,h$ are the two angular fugacities. Keep $s,h,z$ independent during the algebra. The full physical activity alphabet is

$$
A_m=-b_m
=\frac{s^m+h^m-(sh)^m-z^m}{1-z^m}
=h^m+(1-h^m)\frac{s^m-z^m}{1-z^m}.
\tag{2}
$$

Write $\Psi_Ap_m=A_mp_m$, extended multiplicatively, and let $\mathsf R_\xi(q,u)$ be the modified Macdonald ratio in [ward-gaussian.md](ward-gaussian.md). Define

$$
\mathcal F_{\rm full}(\xi;q,u;s,h,z)
=\operatorname{Tr}_\Lambda(\Psi_A\mathsf R_\xi).
\tag{3}
$$

This includes the full physical index exactly. In the arbitrary-activity constant-term identity of [ward-gaussian.md](ward-gaussian.md), take

$$
a_m=\frac{b_m}{1+b_m}
=1-\frac{1-z^m}{(1-s^m)(1-h^m)}.
$$

The Haar letter becomes

$$
q^m+u^m-(qu)^m+(1-q^m)(1-u^m)a_m
=1-\frac{(1-q^m)(1-u^m)(1-z^m)}
{(1-s^m)(1-h^m)}.
$$

The scalar diagonal of the unperturbed Haar integrand is $[(1-qu)/((1-q)(1-u))]^N$, exactly the scalar in that constant-term identity. Therefore

$$
\boxed{\quad
\sum_{N\ge0}\xi^N I_N^U
=\frac{G(\xi;q,u)}{F(s,h,z)}\mathcal F_{\rm full},
\qquad
F=\prod_{m\ge1}(1-A_m)^{-1}
=\frac{(z;z)_\infty}{(s;s)_\infty(h;h)_\infty}.
\quad}
\tag{3a}
$$

The same exact activity conversion is developed in [ward-physical-trace.md](ward-physical-trace.md). It uses the existing Gaussian identity with different activities, rather than deforming its Macdonald operator.

For the sharper one-variable valuation below, first set $s=0$ and denote the resulting trace by $\mathcal F$. Its activity is $c_m=(h^m-z^m)/(1-z^m)$. The full two-variable estimate is given after the one-variable reduction.

At $s=z=0$, $\Psi_A=h^D$ is scalar on every homogeneous space and

$$
\mathcal F(\xi;q,u;h,0)
=\sum_\lambda h^{|\lambda|}R_\lambda(\xi;q,u).
\tag{4}
$$

This complete scalar trace converges in the joint coefficient norm for every $|h|<1$ and every fixed strict $|q|,|u|<1$. Indeed, the cell product defining $R_\lambda$ is bounded uniformly in $\lambda$ by

$$
P(\rho,Q,U)
=\prod_{i,j\ge0}
\frac{1+\rho Q^jU^i}{1-\rho Q^{j+1}U^{i+1}}<\infty,
\qquad \rho,Q,U<1.
\tag{5}
$$

Consequently the norm of (4) at $|h|=H<1$ is at most $P(\rho,Q,U)\mathcal Z(H)$, where $\mathcal Z(H)=\prod_{m\ge1}(1-H^m)^{-1}$. The prefactor may diverge as $Q,U\uparrow1$. The same improvement of the scalar trace is recorded in [ward-thermal-slice.md](ward-thermal-slice.md) and [ward-conjugate-ray.md](ward-conjugate-ray.md). Only the nonzero-$z$ defect needs a new estimate.

## Contracted character

For $\nu\vdash d$, put

$$
d_\nu=[p_\nu]\mathsf R_\xi p_\nu.
$$

For an irreducible symmetric-group character $\chi^\mu$, define

$$
X_\mu(\xi;q,u)
=\sum_{\nu\vdash d}\chi^\mu(\nu)d_\nu
=\operatorname{Tr}_{\Lambda_d}(\mathsf K_\mu\mathsf R_\xi),
\tag{6}
$$

where $\mathsf K_\mu$ is Kronecker multiplication by $s_\mu$:

$$
\mathsf K_\mu p_\nu=\chi^\mu(\nu)p_\nu.
$$

There is no extra factor $z_\nu^{-1}$ in (6). The ordinary trace in the power basis has already fixed that normalization. The Frobenius identity $p_\nu[A]=\sum_{\mu\vdash d}\chi^\mu(\nu)s_\mu[A]$ gives

$$
\boxed{\quad
\mathcal F
=\sum_{d\ge0}\sum_{\mu\vdash d}
s_\mu\!\left[\frac{h-z}{1-z}\right]X_\mu.
\quad}
\tag{7}
$$

For $\mu=(d)$, the character is trivial, and

$$
X_{(d)}=\operatorname{Tr}_{\Lambda_d}\mathsf R_\xi
=\sum_{\lambda\vdash d}R_\lambda,
\qquad
\|X_{(d)}\|_{\rho,Q,U}\le p(d)P(\rho,Q,U).
\tag{8}
$$

Here $p(d)$ is the number of partitions of $d$. This proves the entire first-row sector with no transition-matrix estimate.

## Transverse valuation

Use one-based cell coordinates and write $\operatorname{hook}_\mu(i,j)$ for the hook length. Principal Schur specialization gives

$$
s_\mu\!\left[\frac{h-z}{1-z}\right]
=h^d z^{n(\mu)}
\prod_{(i,j)\in\mu}
\frac{1-h^{-1}z^{j-i+1}}
{1-z^{\operatorname{hook}_\mu(i,j)}}.
\tag{9}
$$

One elementary derivation first takes $h=z^{-L}$. The alphabet becomes $z^{-L}+z^{-L+1}+\cdots+1$, so the finite principal-specialization alternant proves (9). Both sides are polynomial in $h$ after clearing the displayed $z$ denominators; infinitely many such specializations prove the identity over $\mathbb Q(z)$.

Let $b(\mu)$ count the cells with $i\ge j+2$ and let $r(\mu)$ count the cells with $i=j+1$. Rewriting the negative powers of $z$ in (9) gives the polynomial-numerator form

$$
\begin{aligned}
s_\mu\!\left[\frac{h-z}{1-z}\right]
={}&(-1)^{b(\mu)}(h-1)^{r(\mu)}z^{\kappa(\mu)}\\
&\times
\frac{
\displaystyle\prod_{\substack{(i,j)\in\mu\\i\le j}}
(h-z^{j-i+1})
\displaystyle\prod_{\substack{(i,j)\in\mu\\i\ge j+2}}
(1-hz^{i-j-1})}
{\displaystyle\prod_{(i,j)\in\mu}
(1-z^{\operatorname{hook}_\mu(i,j)})},
\end{aligned}
\tag{10}
$$

where

$$
\kappa(\mu)=\sum_{(i,j)\in\mu}\min(i-1,j).
\tag{11}
$$

The numerator remaining after extracting $z^{\kappa(\mu)}$ has a nonzero constant term as a polynomial in $h$. Therefore the $z$ valuation over $\mathbb Q(h)$ is exactly $\kappa(\mu)$.

Write $\mu=(L,\tau)$, where $L=\mu_1$, $\tau=(\mu_2,\mu_3,\ldots)$, and $k=|\tau|=d-L$. Then

$$
\boxed{\quad
\kappa(\mu)=\kappa_*(\tau)
:=\sum_{(i,j)\in\tau}\min(i,j)\ge k.
\quad}
\tag{12}
$$

Consequently $[z^a]\mathcal F$ only contains characters with at most $a$ boxes below the first row. This is an exact restriction before taking a norm. It is stronger than keeping only small total symmetric-function degree: the first row may be arbitrarily long.

## Specialization norm

Fix $0<H<1$ and $0\le Z<1$, and define

$$
C_0(H,Z)
=\frac{\displaystyle\prod_{j\ge1}(1+Z^j/H)}
{\displaystyle\prod_{j\ge1}(1-Z^j)},
\qquad
a(H,Z)=\frac{1+H}{1-Z}.
\tag{13}
$$

For every $\mu=(L,\tau)$ with $|\tau|=k$,

$$
\boxed{\quad
\left\|s_\mu\!\left[\frac{h-z}{1-z}\right]\right\|_{H,Z}
\le C_0(H,Z)H^L a(H,Z)^k Z^{\kappa_*(\tau)}.
\quad}
\tag{14}
$$

To prove this, the first-row numerator in (10) has norm $\prod_{j=1}^L(H+Z^j)$. Its hook lengths are distinct positive integers, so its denominator is bounded by $\prod_{j\ge1}(1-Z^j)^{-1}$. Every remaining numerator factor has norm at most $1+H$, including $h-1$, and every remaining inverse hook factor has norm at most $(1-Z)^{-1}$. There are exactly $k$ such cells. This proves (14). The estimate retains the full factor $H^L$; replacing it by a uniform exponential in $d$ would discard the scalar summation mechanism.

## Tableau tail estimate

Let $f^\tau$ be the number of standard tableaux of shape $\tau$. For $0\le x<1$,

$$
\boxed{\quad
\sum_{\tau\vdash k}f^\tau x^{\kappa_*(\tau)}
\le\left(\frac{2x}{1-x}\right)^k.
\quad}
\tag{15}
$$

A standard tableau is a path in Young's lattice. At any partition, among its addable cells there are at most two with $\min(i,j)=r$: one can lie in row $r$ and one in column $r$. The sum of outgoing edge weights $x^{\min(i,j)}$ is therefore at most $2x/(1-x)$. Iterating this bound for $k$ steps proves (15), because the product of edge weights along a tableau path is exactly $x^{\kappa_*(\tau)}$.

In particular $f^\tau\le3^{\kappa_*(\tau)}$, by taking $x=1/3$. A useful dimension comparison is

$$
\dim\mu\le\binom dk f^\tau,
\qquad \mu=(d-k,\tau).
\tag{16}
$$

Choose the $k$ labels placed below the first row, then choose their standard tableau. The remaining first-row order is forced. Some choices violate a column inequality, so this gives an upper bound. Equations (15)–(16) are why summing the tail character dimensions need not create a factorial divergence.

## Sufficient character estimate

Here is a sufficient new estimate, not a theorem of this note. Suppose that, for fixed $\rho<1$, there is $B=B(\rho)\ge1$, independent of $Q,U<1$, such that

$$
\boxed{\quad
\|X_\mu\|_{\rho,Q,U}
\le A(\rho,Q,U)\,p(d)\,B^{\kappa_*(\tau)}\dim\mu,
\qquad \mu=(d-k,\tau).
\quad}
\tag{17}
$$

The prefactor $A$ must be independent of $d,\mu$. It may diverge arbitrarily as $Q,U\uparrow1$. The first-row case $k=0$ is already (8). The fixed-radius independent-cycle theorem does not prove (17): it leaves an exponential cost in the full degree $d$, including the arbitrarily long first row.

The dimension normalization does retain a cancellation that a full Schur operator norm loses. The exact top-coefficient formula in [ward-hall-coefficient.md](ward-hall-coefficient.md) implies

$$
[\xi^d]X_\mu(\xi;0,1)=(-1)^d\dim\mu.
\tag{17a}
$$

Only $d_{(1^d)}$ survives in that top coefficient. The corresponding full operator has Hall norm $\sqrt{d!}$, but its normalized contracted character is exactly one. Thus that known factorial obstruction does not rule out (17).

Under (17), equations (14)–(16) imply

$$
\boxed{\quad
\|\mathcal F\|_{\rho,Q,U,H,Z}
\le A(\rho,Q,U)C_0(H,Z)
\mathcal Z\!\left(
H+\frac{2BZ(1+H)}{(1-Z)(1-BZ)}
\right),
\quad}
\tag{18}
$$

whenever $BZ<1$ and the argument of $\mathcal Z$ is less than one. Indeed, enlarge the admissible tails at each $d,k$ to all partitions of $k$ and use (15). The resulting inner sum is

$$
\sum_{k=0}^d\binom dk H^{d-k}
\left(a(H,Z)\frac{2BZ}{1-BZ}\right)^k,
$$

which is the displayed $d$th power. Summing $p(d)$ gives (18). A simple sufficient radius is

$$
0\le Z\le\frac{1-H}{16B}.
\tag{19}
$$

At each fixed $H<1$, this radius is independent of the two closing tangential gaps. It also deteriorates only linearly as $H\uparrow1$. The next section shows that the same character hypothesis already controls the full physical activity, including $s>0$.

## Full physical alphabet

For the activity (2), the exact counterpart of (7) is

$$
\mathcal F_{\rm full}
=\sum_{d\ge0}\sum_{\mu\vdash d}
s_\mu\!\left[\frac{s+h-sh-z}{1-z}\right]X_\mu.
\tag{19a}
$$

There is a useful positive supersymmetric majorant for the Schur factor. At radii $|s|=S$, $|h|=H$, $|z|=Z$, its positive alphabet and absolute negative alphabet are respectively

$$
\begin{aligned}
\alpha&=(H,S,HZ,SZ,HZ^2,SZ^2,\ldots),\\
\beta&=(HS,Z,HSZ,Z^2,HSZ^2,Z^3,\ldots).
\end{aligned}
\tag{19b}
$$

The supersymmetric Schur function $s_\mu[\alpha\mid\beta]$ means $\sum_{\eta\subseteq\mu}s_\eta[\alpha]s_{(\mu/\eta)'}[\beta]$. The usual virtual-alphabet formula has the extra sign $(-1)^{|\mu/\eta|}$, so

$$
\left\|s_\mu\!\left[\frac{s+h-sh-z}{1-z}\right]\right\|_{H,S,Z}
\le s_\mu[\alpha\mid\beta].
\tag{19c}
$$

This positive majorant has a stronger degree restriction than the elementary $d-\mu_1$ restriction. Give $s,z$ degree one and $h$ degree zero. In (19b), the positive letter degrees are $0,1,1,2,2,\ldots$ and the negative letter degrees are $1,1,2,2,\ldots$. For $\mu=(L,\tau)$, every monomial in the supersymmetric Schur function has degree at least

$$
\kappa_2(\tau)
=\sum_{(i,j)\in\tau}\left\lceil\frac{\min(i,j)}2\right\rceil,
\qquad
\frac{\kappa_*(\tau)}2\le\kappa_2(\tau).
\tag{19d}
$$

To see this, use super semistandard tableaux with the positive and negative letters interleaved by their degree. The supersymmetric Schur function is unchanged by such an interleaving. At degree at most $r$, there are $1+2r$ positive letters and $2r$ negative letters. The subdiagram filled with these letters lies in the $(1+2r,2r)$ fat hook: it cannot contain a cell with both row index greater than $1+2r$ and column index greater than $2r$. Hence a cell $(i,j)$ has degree at least $\min(\lceil(i-1)/2\rceil,\lceil j/2\rceil)$. Summing this lower bound gives (19d). This argument is also a direct proof that the two small physical variables only activate a controlled tail.

Under the same unproved hypothesis (17), let $b=B^2$. Since each monomial has degree at least $\kappa_*/2$, its factor $B^{\kappa_*}$ is absorbed by replacing $S,Z$ with $bS,bZ$ in the positive majorant. Schur–Weyl duality in its supersymmetric form gives

$$
\sum_{\mu\vdash d}\dim\mu\,s_\mu[\alpha\mid\beta]
=\left(\sum_i\alpha_i+\sum_j\beta_j\right)^d.
\tag{19e}
$$

For finite alphabets this is the character identity for the tensor power of the underlying superspace after ordinary dimensions are taken; infinite summable alphabets follow by monotone limits. Equivalently it is the supersymmetric RSK identity for all words of length $d$.

Combining (17), (19c)–(19e), and the geometric alphabet sums proves the full conditional bound

$$
\boxed{\quad
\|\mathcal F_{\rm full}\|_{\rho,Q,U,S,H,Z}
\le A(\rho,Q,U)\,
\mathcal Z\!\left(
\frac{H+(1+H)bS+bZ}{1-bZ}
\right),
\qquad b=B^2,
\quad}
\tag{19f}
$$

provided the argument is less than one. A convenient equivalent sufficient condition is

$$
\boxed{\qquad
H+b(1+H)S+2bZ<1.
\qquad}
\tag{19g}
$$

It includes $bZ<1$ automatically. This is a full physical-activity statement; there is no remaining positive-$s$ operator-extension hypothesis.

The prefactor $G/F$ in (3a) has finite joint coefficient norm at every fixed strict tuple of radii. Extracting $\xi^N$ in (3a) therefore gives $\|I_N^U\|\le M\rho^{-N}$ under (17) and (19g). After imposing $h=quz/s$, use $H=R/V$, $S=V$, $Z=R$ to dominate all $|q|,|u|<1$. Thus fixed $0<R<V<1$ with

$$
H+bV(1+3H)<1,\qquad H=R/V,
\tag{19h}
$$

would have zero absolute coefficient pressure as the two tangential radii approach one. The rank-independent abelian factor transfers this conclusion to the specified $SU(N)$ index.

In particular, the missing character estimate (17) is strong enough to refute the universal proposition if it is true. Fix any $c\in(0,\pi^2)$, put $V=e^{-L}$, $H=e^{-c/L}$, and $R=VH$. For sufficiently large fixed $L$, condition (19h) holds, since $1-H\sim c/L$ whereas $bV(1+3H)=O_b(e^{-L})$. But the angular inverse temperatures satisfy

$$
\beta_p\beta_q
=\log(1/V)\log(1/H)=c<\pi^2.
\tag{19i}
$$

The strict interior counterexample would then follow from [corner-threshold.md](corner-threshold.md), with its prescribed order of limits. This consequence is conditional on (17). It must not be read as evidence that (17) holds: failure of that character estimate is also consistent with the present results.

## Finite marked target

The near-row traces have a concrete finite-mark description. For $d\ge2$,

$$
X_{(d-1,1)}
=\operatorname{Tr}_{\Lambda_d}\left[(N_1-1)\mathsf R_\xi\right],
\qquad N_m=p_m\partial_{p_m}.
\tag{20}
$$

More generally the Bernstein creation identity gives

$$
s_{(d-k,\tau)}
=\sum_{j\ge0}(-1)^j h_{d-k+j}\,e_j^\perp s_\tau.
\tag{21}
$$

Every summand is induced from a symmetric-group representation on $k-j$ letters. If $f$ is a Frobenius characteristic of degree $r$, the Kronecker operator associated with $h_{d-r}f$ is diagonal on $p_\nu$ with value

$$
\sum_{\substack{\sigma\subseteq\nu\\|\sigma|=r}}
\chi_f(\sigma)\prod_{m\ge1}
\binom{a_m(\nu)}{a_m(\sigma)}.
\tag{22}
$$

This is the induced-character formula: choose an invariant $r$-element subset of a permutation, hence choose complete cycles. Thus (21) expresses each tail-$k$ character as a linear combination of polynomials in $N_m$, $m\le k$, of weighted degree at most $k$. The complete trace must be retained when bounding them. Estimating the number operators and $\mathsf R_\xi$ separately would reintroduce the known nonnormality and transition-matrix losses.

The concrete next target is therefore (20), followed by uniformly controlled higher finite-mark traces. The physical reduction narrows the missing cancellation to the tail and preserves the exactly solved scalar first-row sector. It does not establish a physical zero-pressure neighborhood or decide the universal entropy proposition.
