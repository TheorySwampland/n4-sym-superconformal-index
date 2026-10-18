# Character estimate at the first rank coefficient

The dimension-normalized character estimate proposed in [ward-physical-character.md](ward-physical-character.md), equation (17), survives several nontrivial tests. Its complete first grand-fugacity coefficient satisfies a stronger estimate with an absolute exponential cost in the number of boxes below the first row. At the Hall boundary, its highest grand-fugacity coefficient is a tableau major-index polynomial, and an exact calculation controls the entire grand-fugacity series for the one-box tail. At $q=u=0$, a signed Bernstein operator proves the full character bound for every shape. These are new derivations awaiting independent review. They provide neither the full character estimate away from the origin nor a physical zero-pressure neighborhood.

## First coefficient

Use the notation of [ward-physical-character.md](ward-physical-character.md):

$$
X_\mu(\xi;q,u)
=\sum_{\nu\vdash d}\chi^\mu(\nu)
[p_\nu]\mathsf R_\xi p_\nu,
\qquad
\mu=(d-k,\tau),\quad |\tau|=k.
$$

Write $f^\mu=\dim\mu$, let $p(d)$ denote the partition number, and let $\|\cdot\|_{Q,U}$ be the joint Taylor coefficient norm at $|q|=Q<1$, $|u|=U<1$. There is an absolute constant $B\geq1$ such that

$$
\boxed{\qquad
\bigl\|[\xi]X_\mu\bigr\|_{Q,U}
\leq A(Q,U)\,p(d)\,f^\mu B^k.
\qquad}
\tag{1}
$$

The prefactor is independent of $d,\mu$. In particular, since $k\leq\kappa_*(\tau)$, this proves the proposed estimate at the first coefficient with its required independence from the closing tangential radii. The theorem concerns the coefficient $[\xi]$, not the norm of the complete $\xi$ series.

Set

$$
M_m=(1-q^m)(1-u^m),\qquad M=M_1.
$$

The established zero-mode formula gives

$$
[\xi]\mathsf R_\xi
=-\frac{1-qu}{M}(I-\mathscr D_0),
\qquad
[p_\nu]\mathscr D_0p_\nu
=\prod_{m\geq1}L_{a_m}(M_m/m),
\tag{2}
$$

where $\nu=(1^{a_1}2^{a_2}\cdots)$ and

$$
L_a(x)=\sum_{j=0}^a\binom aj\frac{(-x)^j}{j!}.
$$

Division by $M$ is harmless for this theorem: its coefficient norm costs only the degree-independent factor

$$
\left\|\frac{1-qu}{M}\right\|_{Q,U}
\leq\frac{1+QU}{(1-Q)(1-U)}.
\tag{3}
$$

The polynomial cancellation in (2) could improve this prefactor, but is not needed.

## Partition convolution

There are absolute constants $C_0,c_0>0$ such that

$$
\frac{p(d-v)}{p(d)}
\leq C_0\exp\left(-\frac{c_0v}{\sqrt d}\right),
\qquad d\geq1,\quad 0\leq v\leq d.
\tag{4}
$$

For $v\leq d/2$, this follows directly from the two-sided bounds supplied by the [Hardy–Ramanujan asymptotic formula, equation (1.41)](https://ramanujan.sirinudi.org/Volumes/published/ram36.html). For $v>d/2$, the exponential difference between $\sqrt d$ and $\sqrt{d-v}$ absorbs the polynomial prefactor after reducing $c_0$. The finitely many remaining degrees are absorbed into $C_0$.

Let

$$
\mathcal Z(h)=\prod_{m\geq1}(1-h^m)^{-1}
=\sum_{d\geq0}p(d)h^d.
$$

For every integer $L\geq0$ and every $0\leq r\leq d$, equation (4) implies

$$
[h^{d-r}]\mathcal Z(h)(1-h)^{-L}
\leq C_0p(d)(C_1\sqrt d)^L
\tag{5}
$$

with a single absolute $C_1$ independent of $L,r,d$. Indeed, apply (4) in the coefficient convolution and sum the negative-binomial series at $h=\exp(-c_0/\sqrt d)$. This avoids a factorial depending on $L$.

The scalar zero-mode trace is

$$
\begin{aligned}
\mathcal C(h;q,u)
&:=\operatorname{Tr}(h^D\mathscr D_0)\\
&=\mathcal Z(h)
\exp\left[-\sum_{m\geq1}\frac{M_m}{m}
\frac{h^m}{1-h^m}\right]\\
&=\prod_{j\geq1}
\frac{1-quh^j}{(1-qh^j)(1-uh^j)}.
\end{aligned}
\tag{6}
$$

The $\mathscr D_0$ eigenvalue on $\widetilde H_\lambda$ is $1-MB_\lambda$, where

$$
B_\lambda=\sum_{(i,j)\in\lambda}q^{j-1}u^{i-1}.
$$

Consequently,

$$
\|[h^d]\mathcal C\|_{Q,U}
\leq D(Q,U)p(d),
\qquad
D(Q,U)=1+\frac{(1+Q)(1+U)}{(1-Q)(1-U)}.
\tag{7}
$$

Thus every marked trace below can use $D(Q,U)\mathcal Z(h)$ as its scalar coefficient majorant.

## Finite mark

Let $f$ be a Schur-positive Frobenius characteristic of degree $r$, and write $F=\dim f$. The Kronecker operator associated with the induced characteristic $h_{d-r}f$ acts on $p_\nu$ by

$$
\sum_{\sigma\vdash r}\chi_f(\sigma)
\prod_m\binom{a_m(\nu)}{a_m(\sigma)}.
\tag{8}
$$

In particular, $|\chi_f(\sigma)|\leq F$.

For a marked cycle type $\sigma=(1^{a_1}2^{a_2}\cdots)\vdash r$, write $\ell=\sum_m a_m$ and

$$
\mathsf B_\sigma=\prod_m\binom{N_m}{a_m},
\qquad N_m=p_m\partial_{p_m}.
$$

The one-oscillator trace identity and differentiation of its activity give the exact expression

$$
\boxed{\quad
\operatorname{Tr}\bigl(h^D\mathsf B_\sigma\mathscr D_0\bigr)
=\mathcal C(h;q,u)\,h^r
\prod_m
\frac{1}{(1-h^m)^{a_m}}
L_{a_m}\left(\frac{M_m}{m(1-h^m)}\right).
\quad}
\tag{9}
$$

To verify the differentiation step, for $x=M_m/m$ put

$$
F_m(c)=\frac{1}{1-c}\exp\left(-\frac{xc}{1-c}\right).
$$

Then

$$
\frac{c^a}{a!}\partial_c^a F_m(c)
=F_m(c)\left(\frac{c}{1-c}\right)^a
L_a\left(\frac{x}{1-c}\right).
$$

Taking $c=h^m$ proves (9), including its factorial normalization.

Suppose now $1\leq r<\sqrt d$. Since $\|M_m\|_{Q,U}\leq4$, expansion of the Laguerre polynomials, equation (5), and coefficientwise replacement of $(1-h^m)^{-1}$ by $(1-h)^{-1}$ give

$$
\begin{aligned}
\left\|[h^d]\operatorname{Tr}
\bigl(h^D\mathsf B_\sigma\mathscr D_0\bigr)\right\|_{Q,U}
&\leq
C_0D(Q,U)p(d)\,
X^\ell\prod_m L_{a_m}(-4X/m),\\
X&=C_1\sqrt d.
\end{aligned}
\tag{10}
$$

For every $a\geq0$ and $x>0$,

$$
L_a(-x)\leq\frac{x^a}{a!}\exp(a^2/x).
\tag{11}
$$

Indeed, set $j=a-v$ in the finite Laguerre sum and use $a!/(a-v)!\leq a^v$. Combining (10)–(11) yields

$$
\left\|[h^d]\operatorname{Tr}
\bigl(h^D\mathsf B_\sigma\mathscr D_0\bigr)\right\|_{Q,U}
\leq
C_0D(Q,U)p(d)
\frac{(4C_1^2d)^\ell}{z_\sigma}
\exp\left(\frac{\sum_m ma_m^2}{4C_1\sqrt d}\right).
\tag{12}
$$

Here $z_\sigma=\prod_m m^{a_m}a_m!$. Since $\sum_mma_m^2\leq r^2<r\sqrt d$, the last factor is at most an absolute constant to the power $r$. The remaining cycle sum is exact:

$$
\sum_{\sigma\vdash r}\frac{d^{\ell(\sigma)}}{z_\sigma}
=[t^r](1-t)^{-d}
=\binom{d+r-1}{r}.
\tag{13}
$$

For $r<\sqrt d$ and $d\geq4$, the ratio of this rising binomial coefficient to $\binom dr$ is bounded by an absolute constant. Thus (8) gives

$$
\left\|\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_{h_{d-r}f}\mathscr D_0\bigr)\right\|_{Q,U}
\leq A_0(Q,U)p(d)C_2^r\binom dr F.
\tag{14}
$$

The corresponding identity-operator trace is at most $p(d)\binom dr F$, because the induced representation has dimension $\binom dr F$. Equations (2)–(3) therefore prove (14) with $\mathscr D_0$ replaced by $[\xi]\mathsf R_\xi$, after changing only $A_0$ and $C_2$. The case $r=0$ follows directly from (7).

## Tail comparison

For $\mu=(d-k,\tau)$, the Bernstein creation identity is

$$
s_\mu
=\sum_{j=0}^k(-1)^j h_{d-k+j}e_j^\perp s_\tau.
\tag{15}
$$

The characteristic $e_j^\perp s_\tau$ is Schur-positive of degree $r=k-j$, and its dimension is at most $f^\tau$. This follows by restricting the $S_k$ representation to $S_r\times S_j$ and retaining the sign representation of $S_j$.

The hook formula also supplies the useful two-sided comparison

$$
2^{-k}\binom dk f^\tau
\leq f^\mu
\leq\binom dk f^\tau.
\tag{16}
$$

For the lower bound, put $L=d-k$. The exact ratio is

$$
\frac{f^\mu}{\binom dk f^\tau}
=\prod_{j=1}^{\tau_1}
\frac{L-j+1}{L-j+1+\tau'_j}.
$$

Each reciprocal factor is at most $1+\tau'_j\leq2^{\tau'_j}$; their exponents sum to $k$.

If $k<\sqrt d$, then for $d\geq4$ one has $k\leq d/2$, so $\binom dr\leq\binom dk$ for $r\leq k$. Combining (14)–(16) proves (1), with a universal exponential base. The finitely many cases $d<4$ are absorbed into the constants.

For the complementary range $k\geq\sqrt d$, a direct bound is enough. The elementary Bessel-series estimate gives

$$
\|L_a(M_m/m)\|_{Q,U}
\leq L_a(-4/m)
\leq \exp(4\sqrt{a/m}).
$$

Therefore, for every $\nu\vdash d$,

$$
\begin{aligned}
\bigl\|[p_\nu]\mathscr D_0p_\nu\bigr\|_{Q,U}
&\leq \exp\left(4\sum_m\sqrt{a_m/m}\right)\\
&\leq \exp\left(\frac{4\pi}{\sqrt6}\sqrt d\right).
\end{aligned}
\tag{17}
$$

The last inequality is Cauchy–Schwarz applied to $\sum_m\sqrt{ma_m}/m$. Using $|\chi^\mu(\nu)|\leq f^\mu$, summing over the $p(d)$ cycle types, and applying (2)–(3) proves (1) in this range as well.

The argument has retained all cycle and Laguerre factorials. Replacing them by an exponential estimate in total degree before summing the marked cycles would lose the small-tail conclusion.

## Highest Hall coefficient

At $q=0$, the result of [ward-hall-coefficient.md](ward-hall-coefficient.md), equation (3), gives

$$
[\xi^d]X_\mu(\xi;0,u)
=(-1)^d (u;u)_d
s_{\mu'}\left[\frac1{1-u}\right].
\tag{18}
$$

Indeed, the sign $(-1)^{\ell(\nu)}$ in the power-diagonal formula is $(-1)^d$ times the sign character. Tensoring $\chi^\mu$ with that character gives $\chi^{\mu'}$, and the Frobenius formula supplies the displayed Schur specialization.

Standardization of semistandard tableaux, equivalently the principal Schur specialization, gives

$$
(u;u)_d s_{\mu'}\left[\frac1{1-u}\right]
=\sum_{T\in\operatorname{SYT}(\mu')}u^{\operatorname{maj}(T)}.
$$

Consequently

$$
\boxed{\qquad
\bigl\|[\xi^d]X_\mu(\xi;0,u)\bigr\|_{U}
\leq f^\mu,\qquad 0\leq U\leq1.
\qquad}
\tag{19}
$$

This holds for every shape. The much larger unweighted Schur operator norm at this coefficient, discussed in the earlier note, does not produce a counterexample to the contracted-character estimate.

## Hall one-box tail

At $q=0$, the complete one-box-tail series can also be controlled for every fixed strict $\rho,U<1$. Let

$$
\mathcal S(h;\xi,u)
=\operatorname{Tr}(h^D N_1\mathsf R_\xi),
\qquad
\mathcal P(h,v)=\prod_{j\geq1}(1-vh^j)^{-1}.
$$

There is a degree-independent $A_1(\rho,U)$ such that

$$
\boxed{\qquad
\|X_{(d-1,1)}(\xi;0,u)\|_{\rho,U}
\leq A_1(\rho,U)\,p(d)(d-1),
\qquad d\geq2.
\qquad}
\tag{20}
$$

Here is an explicit trace formula proving it. In the ordinary Hall–Littlewood convention $t=u^{-1}$, let $m_j=m_j(\lambda)$ be the multiplicity of the part $j$. The paired one-box Pieri coefficients give the diagonal of $N_1$ in that basis:

$$
w_\lambda
=\frac{1}{1-t}
\left[
1-t^{m_1}
+\sum_{j\geq2}(1-t^{m_j})(1-t^{m_{j-1}+1})
\right].
\tag{21}
$$

The scalar and plethystic changes to the modified basis preserve this diagonal. Summing the independent part occupations gives a telescoping identity:

$$
\sum_\lambda h^{|\lambda|}v^{\ell(\lambda)}w_\lambda
=\mathcal P(h,v)
\frac{vh(1-th)}{(1-h)(1-tvh)}.
\tag{22}
$$

For example, the first occupation contributes $vh/(1-tvh)$; the remaining sum is

$$
(1-t)\sum_{j\geq2}
\frac{vh^j}{(1-tvh^j)(1-tvh^{j-1})}
=\frac{(1-t)vh^2}{(1-h)(1-tvh)}.
$$

At this boundary, $R_\lambda=(\xi;u)_{\ell(\lambda)}$. The elementary $q$-binomial expansion gives

$$
(\xi;u)_\ell
=(\xi;u)_\infty
\sum_{n\geq0}\frac{\xi^n u^{n\ell}}{(u;u)_n}.
$$

Hence the exact formula is

$$
\boxed{\quad
\mathcal S
=(\xi;u)_\infty
\sum_{n\geq0}\frac{\xi^n}{(u;u)_n}
\mathcal P(h,u^n)
\frac{u^nh-u^{n-1}h^2}
{(1-h)(1-u^{n-1}h)}.
\quad}
\tag{23}
$$

The $n=0$ rational factor is to be simplified to $h/(1-h)$. Its apparent pole at $h=u$ cancels exactly. For $n\geq1$, all $u$ exponents are nonnegative and the only $h$ denominators have radius at least one. Thus the formula also extends to $u=0$ after this simplification.

For $|u|=U<1$, the coefficient norm of $\mathcal P(h,u^n)$ is coefficientwise bounded by $\mathcal Z(h)$. The numerator in (23) costs at most $2$, and its two denominators are majorized by $(1-h)^{-2}$. Equation (5) with $L=2$ therefore bounds the degree-$d$ coefficient of every summand by $Cdp(d)$. The remaining joint $(\xi,u)$ norm is finite because

$$
\|(\xi;u)_\infty\|_{\rho,U}
\leq\prod_{j\geq0}(1+\rho U^j),
\qquad
\|(u;u)_n^{-1}\|_U
\leq\prod_{j\geq1}(1-U^j)^{-1},
\qquad
\sum_{n\geq0}\rho^n<\infty.
$$

Finally, $X_{(d-1,1)}=[h^d](\mathcal S-\operatorname{Tr}(h^D\mathsf R_\xi))$, and the scalar trace already obeys the degree-independent eigenvalue bound from [ward-physical-character.md](ward-physical-character.md), equation (8). Since $d\leq2(d-1)$ for $d\geq2$, this proves (20).

A more explicit choice follows by summing the $q$-binomial majorant instead of bounding its terms separately:

$$
A_1(\rho,U)
=C\,\frac{(-\rho;U)_\infty}{(\rho;U)_\infty},
\qquad
\sum_{n\geq0}\frac{\rho^n}{(U;U)_n}
=\frac1{(\rho;U)_\infty},
\tag{24}
$$

with an absolute $C$. Thus this entire Hall family satisfies the proposed normalized character estimate with no exponential tail loss. There is no restriction relating $\rho$ to an auxiliary scalar radius $H<1$.

## Full origin bound

The origin theorem in [ward-baxter-finite.md](ward-baxter-finite.md) gives

$$
\mathsf R_\xi\big|_{q=u=0}
=(1-\xi)(1-\xi D_0)^{-1},
\qquad
JD_0J=\mathcal B_0,
\qquad
\mathcal B_0s_\lambda=s_{(0,\lambda)},
\tag{25}
$$

where $Jp_m=-p_m$. The operator $\mathcal B_0$ is a signed partial permutation of the Schur basis: its nonzero columns are distinct signed basis vectors. Thus $\|\mathcal B_0^n\|_{\mathrm{Hall}}\leq1$ for every $n\geq0$. The proof uses Jacobi–Trudi straightening and does not identify a singular limiting Macdonald basis with an orthogonal basis.

The conjugation $J$ is Hall-unitary because it acts on the orthogonal power basis by the signs $(-1)^{\ell(\nu)}$. It commutes with $\mathsf K_\mu$, which is diagonal in that same basis. Moreover

$$
\|\mathsf K_\mu\|_{\mathrm{Hall}}
=\max_{\nu\vdash d}|\chi^\mu(\nu)|
=f^\mu.
$$

Consequently

$$
\left|\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_\mu D_0^n\bigr)\right|
=\left|\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_\mu\mathcal B_0^n\bigr)\right|
\leq p(d)f^\mu.
\tag{26}
$$

Expanding the resolvent in (25) and retaining the factor $1-\xi$ proves

$$
\boxed{\qquad
\|X_\mu(\xi;0,0)\|_\rho
\leq\frac{1+\rho}{1-\rho}\,p(d)f^\mu,
\qquad 0\leq\rho<1,
\quad \text{every }\mu\vdash d.
\qquad}
\tag{27}
$$

This is the complete proposed character estimate at the origin, with $B=1$. It does not use positivity of the coefficients. A bound at this single point does not imply a neighborhood estimate uniform in the character degree.

## Positivity obstruction

The tempting stronger assertion that every $(-1)^j[\xi^j]X_\mu(\xi;0,u)$ has nonnegative $u$ coefficients is false. Exact Hall–Littlewood character contraction gives, for $\mu=(5,3)$,

$$
\begin{aligned}
[\xi^2]X_{(5,3)}(\xi;0,u)
={}&2u^{10}+8u^9+23u^8+54u^7+99u^6\\
&+167u^5+218u^4+241u^3+168u^2+78u-6.
\end{aligned}
\tag{28}
$$

The negative constant already has a short certificate using the Bernstein operator. In degree eight,

$$
\operatorname{Tr}\mathsf K_{(5,3)}=39,
\qquad
\operatorname{Tr}(\mathsf K_{(5,3)}\mathcal B_0)=6,
\qquad
\operatorname{Tr}(\mathsf K_{(5,3)}\mathcal B_0^r)=0
\quad(r\geq2).
$$

Together with (25), these give the complete origin polynomial

$$
X_{(5,3)}(\xi;0,0)
=(1-\xi)(39+6\xi)
=39-33\xi-6\xi^2.
\tag{29}
$$

For the middle trace, the nonzero signed contributions are listed below. Each entry is the sign of the Bernstein transition times the Kronecker coefficient $g_{(5,3),\lambda,\beta}$.

| $\lambda$ | $\beta$ with $\mathcal B_0s_\lambda=\pm s_\beta$ | Signed contribution |
| --- | --- | --- |
| $(6,1^2)$ | $(5,1^3)$ | $-1$ |
| $(5,3)$ | $(4,2^2)$ | $2$ |
| $(5,1^3)$ | $(4,1^4)$ | $-1$ |
| $(4^2)$ | $(3^2,2)$ | $1$ |
| $(4,3,1)$ | $(3,2^2,1)$ | $3$ |
| $(4,1^4)$ | $(3,1^5)$ | $-1$ |
| $(3^2,2)$ | $(2^4)$ | $1$ |
| $(3^2,1^2)$ | $(2^3,1^2)$ | $2$ |

These sum to $6$; every Kronecker coefficient supported by $\mathcal B_0^r$ for $r\geq2$ vanishes in this example. The values can be reproduced from $g_{\alpha,\lambda,\beta}=\sum_{\nu\vdash8}\chi^\alpha(\nu)\chi^\lambda(\nu)\chi^\beta(\nu)/z_\nu$, together with Jacobi–Trudi straightening. In particular, $\chi^{(5,3)}(\nu)=([z^3]-[z^2])\prod_{m\in\nu}(1+z^m)$, whose sum over $\nu\vdash8$ is $39$. The exact Hall computation is retained in [the Sage calculation](../tmp/hall_character_positivity.sage) and [its result](../tmp/hall_character_positivity_result.json); [a second calculation](../tmp/hall_bernstein_two_row.py) uses the Bernstein transitions directly.

Thus coefficient positivity cannot turn the full Hall coefficient norm into one evaluation. This is compatible with the cancellation-based bound (27), and does not disprove the normalized character hypothesis.

## Remaining estimate

No partition family tested here disproves the proposed physical character bound. Equation (1) controls every shape at one grand-rank coefficient; equation (19) controls one different coefficient at the Hall boundary; equation (20) controls the full grand series for one Hall tail; equation (27) controls every character at the origin. None bounds the complete grand-rank series uniformly for all tails and both nonzero Macdonald parameters.

In particular, the uniform exponential base in (1) cannot be summed over grand rank without a new estimate on its rank dependence. Nor does analyticity of a finite marked trace, by itself, supply a transverse radius uniform in the number of marks. The full physical weighted trace, or a sufficiently summable hierarchy of its marked traces, remains the missing input for the corner zero-pressure criterion.
