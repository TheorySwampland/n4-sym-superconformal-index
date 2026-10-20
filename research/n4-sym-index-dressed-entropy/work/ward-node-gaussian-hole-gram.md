# Gaussian Gram formula for the filled-tail hole sector

The complete coherent conjugation of the Schur length projection has an exact expansion by the number of fermionic holes below its boundary. Its coefficients are Schur functions indexed by Frobenius coordinates. Gaussian averaging at the geometric mode covariance $Q^m$ makes these coefficients orthogonal and gives explicit diagonal Gram operators. The $h$-hole sector has Gaussian suppression $Q^{h^2}$, with one or two finite Pochhammer factors accounting for its particle and hole choices.

This is an all-order regrouping: the coherent exponential, all hole-preserving motion, and all bath degrees entering these Gram operators are retained before estimation. It does not identify the remaining oscillator scaling in the original node channel with a contraction. Consequently it does not yet bound the full node source. The derivation below awaits independent review.

## Filled-tail coordinate

Use the Hall Fock space, the Schur length projection $\Pi_N$, and the oscillators

$$
a_m=\sqrt m\,\partial_{p_m},
\qquad
a_m^\dagger=p_m/\sqrt m
\tag{1}
$$

from [the boundary channel](ward-node-boundary-channel.md). The occupied sites of a partition $\lambda$ are $\lambda_i-i$. Translate every site by $N$. The filled tail is then

$$
\mathsf L=\{-1,-2,\ldots\},
\qquad
\mathsf U=\{0,1,\ldots\}.
$$

A charge-$N$ wedge basis vector can be denoted by $|S;B\rangle$, where $S\subset\mathsf U$ is its finite set of occupied upper sites and $B\subset\mathbb Z_{\ge0}$ records its tail holes: $b\in B$ means that site $-b-1$ is unoccupied. The charge condition is

$$
|S|-|B|=N.
\tag{2}
$$

Let $\mathsf Q_{N,h}$ project to $|B|=h$. Thus $\mathsf Q_{N,0}=\Pi_N$. On source degree $r$, the possible hole numbers satisfy

$$
\boxed{\qquad h(N+h)\le r.\qquad}
\tag{3}
$$

Indeed, $h$ holes mean that precisely $N+h$ occupied sites lie above the original cut. In partition coordinates this requires $\lambda_{N+h}\ge h$, so the diagram contains the rectangle $(h^{N+h})$. The same rectangle attains equality.

## Coherent graph

First use finitely many formal variables $t_m$ and put

$$
\mathsf A(t)=\sum_{m\ge1}t_m a_m,
\qquad
p_m[T]=\sqrt m\,t_m.
\tag{4}
$$

In the wedge realization, $\mathsf A(t)$ is the normally ordered second quantization of the one-particle lowering operator

$$
L(t)=\sum_{m\ge1}\frac{t_m}{\sqrt m}\,\mathsf S_-^m.
$$

Let $E=e^{L(t)}$. Its entries are

$$
E_{x,y}=h_{y-x}[T]\quad(y\ge x),
\qquad E_{x,y}=0\quad(y<x),
\tag{5}
$$

because $\sum_{j\ge0}h_j[T]z^j=\exp(\sum_m t_mz^m/\sqrt m)$. Relative to $\mathsf L\oplus\mathsf U$, write

$$
E=
\begin{pmatrix}E_{LL}&E_{LU}\\0&E_{UU}\end{pmatrix}
=
\begin{pmatrix}I&H\\0&I\end{pmatrix}
\begin{pmatrix}E_{LL}&0\\0&E_{UU}\end{pmatrix},
\qquad
H=E_{LU}E_{UU}^{-1}.
\tag{6}
$$

The block-diagonal factor preserves every hole sector and commutes with $\Pi_N$. The off-diagonal factor fills a tail hole by removing an upper particle; it acts trivially on the filled-tail subspace. Second quantization therefore gives

$$
\boxed{
\mathsf G_N(t)
:=
e^{\mathsf A(t)}\Pi_Ne^{-\mathsf A(t)}
=
\Pi_N\exp[-d\Gamma(H)].
}
\tag{7}
$$

The identity can first be read in finite wedges and fixed total degree. All shifts are lowering, so no scalar central term is produced by the block factorization. It then extends coefficientwise to the semi-infinite wedge.

Here

$$
d\Gamma(H)
=\sum_{a,b\ge0}H_{b,a}\,
\psi^\dagger_{-b-1}\psi_a.
$$

Every term lowers the hole number by exactly one. Thus

$$
\mathsf G_{N,h}(t)
:=
\mathsf G_N(t)\mathsf Q_{N,h}
=
\frac{(-1)^h}{h!}\,
\Pi_N(d\Gamma(H))^h\mathsf Q_{N,h}.
\tag{8}
$$

Equation (8) retains the exact hole factorial.

## Hook coefficient and exterior minor

The inverse of $E_{UU}$ has entries $(-1)^{a-y}e_{a-y}[T]$ for $0\le y\le a$. Consequently

$$
\begin{aligned}
H_{b,a}
&=\sum_{y=0}^a
h_{b+y+1}[T](-1)^{a-y}e_{a-y}[T]\\
&=(-1)^a s_{(b+1,1^a)}[T].
\end{aligned}
\tag{9}
$$

The last identity is the hook Jacobi–Trudi formula. In Frobenius notation the hook is $(b\mid a)$.

For finite sets

$$
A=\{a_1>\cdots>a_h\},
\qquad
B=\{b_1>\cdots>b_h\},
$$

let $\lambda(A,B)$ be the partition with Frobenius arm coordinates $A$ and leg coordinates $B$. Its Durfee size is $h$ and

$$
|\lambda(A,B)|=\sum_{a\in A}a+\sum_{b\in B}b+h.
\tag{10}
$$

Giambelli applied to (9) gives

$$
\det H_{B,A}
=(-1)^{\sum_{a\in A}a}
s_{\lambda(A,B)'}[T].
\tag{11}
$$

The conjugate partition in (11) is required by the direction of the lowering shift. For example, at $N=0$ the coherent row has coefficient $s_\lambda[-T]=(-1)^{|\lambda|}s_{\lambda'}[T]$.

Let $\mathsf F_{A,B}$ be the signed partial isometry that fills the holes $B$ and deletes the upper particles $A$. It is zero unless the input has exactly those holes and contains all of $A$. Its nonzero action is

$$
|S;B\rangle\longmapsto \pm|S\setminus A;\varnothing\rangle,
\qquad A\subset S.
\tag{12}
$$

The fermionic expansion of $(d\Gamma(H))^h/h!$ is the exterior minor expansion. Absorbing its ordering signs and (11) into a scalar $\varepsilon_{A,B}\in\{1,-1\}$ yields

$$
\boxed{
\mathsf G_{N,h}(t)
=
\sum_{\substack{A,B\subset\mathbb Z_{\ge0}\\|A|=|B|=h}}
\varepsilon_{A,B}\,
s_{\lambda(A,B)'}[T]\,
\mathsf F_{A,B}.
}
\tag{13}
$$

There is one term for each pair of finite Frobenius-coordinate sets, with no remaining $h!$ multiplicity. In particular, the entire coherent expansion has been grouped before taking a norm.

## Geometric Gaussian covariance

Fix $0<Q<1$. Let the $t_m$ be independent centered circular complex Gaussians with

$$
\mathbb E_Q(t_m\overline{t_n})=\delta_{mn}Q^m.
\tag{14}
$$

This is covariance $Q^m$, not $Q^m/(1-Q^m)$. For a power-sum monomial $p_\nu[T]$, Gaussian moments give

$$
\mathbb E_Q\!\left(
p_\nu[T]\overline{p_\mu[T]}
\right)
=\delta_{\nu\mu}z_\nu Q^{|\nu|}.
$$

Character orthogonality therefore implies the exact Schur orthogonality

$$
\boxed{
\mathbb E_Q\!\left(
s_\lambda[T]\overline{s_\mu[T]}
\right)
=\delta_{\lambda\mu}Q^{|\lambda|}.
}
\tag{15}
$$

All infinite expressions below can be defined by finite degree truncation and the resulting $L^2$ limit. The positive diagonal sums calculated below prove their convergence.

Equations (13)–(15) show that distinct hole sectors are orthogonal in the forward Gaussian Gram operator:

$$
\mathbb E_Q\!\left(
\mathsf G_{N,h}^\dagger\mathsf G_{N,k}
\right)=0
\qquad(h\ne k).
\tag{16}
$$

For $h=k$, only identical Frobenius-coordinate pairs survive. Thus the Gram operator is diagonal in the wedge basis.

## Exact forward Gram

On a basis vector $|S;B\rangle$ with $|B|=h$ and $|S|=N+h$,

$$
\boxed{
\mathbb E_Q\!\left(
\mathsf G_{N,h}^\dagger\mathsf G_{N,h}
\right)|S;B\rangle
=
Q^{h+\sum_{b\in B}b}
e_h\!\left[\,Q^a:a\in S\,\right]
|S;B\rangle.
}
\tag{17}
$$

This follows directly from (12): the surviving particle choices are the $h$-element subsets $A\subset S$, and (10) supplies their weights.

The largest value occurs for

$$
B=\{0,\ldots,h-1\},
\qquad
S=\{0,\ldots,N+h-1\}.
$$

Indeed, these sets minimize every occupied index, and $0<Q<1$. Using the finite $Q$-binomial identity for the elementary symmetric function gives the exact norm

$$
\boxed{
\left\|
\mathbb E_Q\!\left(
\mathsf G_{N,h}^\dagger\mathsf G_{N,h}
\right)
\right\|
=
Q^{h^2}{N+h\brack h}_Q
\le
\frac{Q^{h^2}}{(Q;Q)_h}.
}
\tag{18}
$$

Here

$$
{N+h\brack h}_Q
=\frac{(Q;Q)_{N+h}}{(Q;Q)_N(Q;Q)_h},
\qquad
(Q;Q)_h=\prod_{j=1}^h(1-Q^j).
$$

The maximizing vector is precisely the rectangle from (3), of degree $h(N+h)$. Thus (18) also identifies the first source degree at which its full-sector norm is attained.

## Exact reverse Gram

For an output vector $|S;\varnothing\rangle$ with $|S|=N$, the reverse process can insert upper particles only in the complement of $S$. The tail-hole set is unrestricted. Hence

$$
\boxed{
\begin{aligned}
&\mathbb E_Q\!\left(
\mathsf G_{N,h}\mathsf G_{N,h}^\dagger
\right)|S;\varnothing\rangle\\
&\qquad=
\frac{Q^{h(h+1)/2}}{(Q;Q)_h}
e_h\!\left[\,Q^a:a\in\mathbb Z_{\ge0}\setminus S\,\right]
|S;\varnothing\rangle.
\end{aligned}
}
\tag{19}
$$

The prefactor is the sum over all $h$ distinct tail holes:

$$
\sum_{|B|=h}Q^{h+\sum B}
=\frac{Q^{h(h+1)/2}}{(Q;Q)_h}.
$$

Removing the exclusion of $S$ from the elementary symmetric function proves

$$
\boxed{
\mathbb E_Q\!\left(
\mathsf G_{N,h}\mathsf G_{N,h}^\dagger
\right)
\le
\frac{Q^{h^2}}{(Q;Q)_h^2}\Pi_N.
}
\tag{20}
$$

The right side is the exact operator norm for every finite $N$. For $N=0$ it is attained. For $N>0$, take the $N$ occupied upper sites arbitrarily far to the right; their excluded weights then tend to zero.

The classical Durfee-square decomposition of a partition gives

$$
\sum_{h\ge0}\frac{Q^{h^2}}{(Q;Q)_h^2}
=\frac1{(Q;Q)_\infty}.
\tag{21}
$$

One proof removes the $h\times h$ square and independently records the right and lower wings, each a partition with at most $h$ parts. Equations (16), (18), and (20) consequently imply uniform bounds for the complete coherent family:

$$
\begin{aligned}
\left\|\mathbb E_Q(\mathsf G_N^\dagger\mathsf G_N)\right\|
&\le
\sup_{h\ge0}\frac{Q^{h^2}}{(Q;Q)_h}
<\infty,\\
\mathbb E_Q(\mathsf G_N\mathsf G_N^\dagger)
&\le\frac1{(Q;Q)_\infty}\Pi_N.
\end{aligned}
\tag{22}
$$

Both bounds are independent of native rank. For the second line, cross products with different input hole sectors vanish even before averaging. For the first, they vanish by (16), leaving a direct sum over $h$.

For completeness, the corresponding scalar exterior-minor identity is

$$
\det(I+sH^\dagger H)
=
\sum_\lambda s^{D(\lambda)}|s_\lambda[T]|^2.
\tag{23}
$$

It follows from Cauchy–Binet and (11). Averaging the coefficient of $s^h$ and using (15) recovers exactly

$$
\boxed{
\mathbb E_Q\,e_h(H^\dagger H)
=\frac{Q^{h^2}}{(Q;Q)_h^2}.
}
\tag{24}
$$

Thus the two Pochhammer factors arise from distinct particle and hole choices, rather than an estimate that separately expands their histories.

## Exact vacuum-loop resummation

The bad covariance in the double normal-order series can be replaced by a strict geometric covariance before an absolute estimate. This operation is exact, but leaves a compressed oscillator pair.

In one mode write $a=a_m$, $\Pi=\Pi_N$, and

$$
c=\Pi a\Pi\big|_{\operatorname{Ran}\Pi}.
$$

Lowering preserves $\operatorname{Ran}\Pi$, while $\Pi a^\dagger(I-\Pi)=0$. Therefore

$$
e^{za}\Pi=e^{zc}\Pi,
\qquad
\Pi e^{wa^\dagger}=e^{wc^\dagger}\Pi.
$$

The Weyl relation and (7) give the exact identity

$$
\boxed{
\bigl(e^{za}\Pi e^{-za}\bigr)e^{wa^\dagger}
=
e^{-zw}e^{zc}e^{wc^\dagger}\Pi e^{-za}.
}
\tag{25}
$$

Let the formal Gaussian pairing be
$
\mathbb E_b(z^jw^k)=\delta_{jk}j!b^j.
$
For every polynomial $H(z,w)$,

$$
\boxed{
\mathbb E_b\!\left[e^{-zw}H(z,w)\right]
=\frac1{1+b}\,
\mathbb E_{b/(1+b)}H(z,w).
}
\tag{26}
$$

For matched powers $z^jw^j$, this is the elementary sum
$
\sum_{\ell\ge0}(-1)^\ell(j+\ell)!b^{j+\ell}/\ell!
=j!b^j(1+b)^{-j-1};
$
unmatched powers vanish. The identity is formal at $b=0$ and continues wherever the regrouped expressions are defined.

The one-mode normal-order formula for the right channel is

$$
\mathcal T_x^R(\Pi)
=
\mathbb E_{x/(1-x)}
\left[
\bigl(e^{za}\Pi e^{-za}\bigr)e^{wa^\dagger}
\right].
$$

Applying (25)–(26) sums its vacuum contractions and yields

$$
\boxed{
\mathcal T_x^R(\Pi)
=(1-x)\,
\mathbb E_x\!\left[
e^{zc}e^{wc^\dagger}\Pi e^{-za}
\right].
}
\tag{27}
$$

Thus the covariance $x/(1-x)$ has been replaced by $x$, with its scalar contraction factor retained. For $\Pi_0$ one has $c=0$, and (27) gives $(1-x)\Pi_0$ directly; no divergent absolute series in $x/(1-x)$ is introduced.

The same calculation works simultaneously in all modes. Put $c_m=\Pi_Na_m\Pi_N$ on the filled-tail subspace. The $c_m$ commute among themselves, and their adjoints do also, by the invariance properties used above. With independent formal Gaussian pairs of covariance $q^m$,

$$
\boxed{
\mathcal T_q^R(\Pi_N)
=
\left(\prod_{m\ge1}(1-q^m)\right)
\mathbb E_q\!\left[
e^{\sum_m t_mc_m}
e^{\sum_m w_mc_m^\dagger}
\Pi_Ne^{-\sum_m t_ma_m}
\right].
}
\tag{28}
$$

For real $0\le q<1$, the pairs can be realized by $w_m=\overline{t_m}$ and the geometric Gaussian covariance (14). Equations (27)–(28) retain all vacuum contractions and arbitrary internal degrees. They do not estimate the compressed pair $e^{\sum t_mc_m}e^{\sum w_mc_m^\dagger}$ separately.

## Channel limitation

The coherent operator $\mathsf G_N(t)$ in (7) is the generating function of the nested annihilation commutators with $\Pi_N$. Equations (17)–(24) resum its hole-preserving motion and then sum every internal parameter degree at the covariance (14). They hold at every strict $Q<1$ and retain the suppression of arbitrarily many holes.

The original right node channel also contains an oscillator scaling. In its direct Gaussian form it is

$$
\mathcal T_q^R(\Pi_N)
=
\left(\prod_{m\ge1}(1-q^m)\right)
\mathbb E_q\!\left[
e^{\sum_m t_ma_m}\Pi_N
e^{\sum_m\overline{t_m}a_m^\dagger}
\right]
\prod_{m\ge1}(1-q^m)^{n_m},
\tag{29}
$$

where the Gaussian pairing is formal at complex $q$, with
$
\mathbb E_q(t_m\overline{t_n})=\delta_{mn}q^m.
$
For real $0\le q<1$ it is an ordinary Gaussian expectation. Equation (29) is the original Kraus expansion, not the coherent conjugation (7).

Replacing the middle expression of (29) by $\mathsf G_N$ introduces additional oscillator operators. Equivalently, (28) displays the remaining compressed oscillator pair explicitly after the vacuum loops have been removed. Its contraction with the independent left $u$ channel is not controlled by (22). In particular, no bound for the joint coefficient majorant of $P_{N,r}$ follows by simply taking the product of the two scalar bounds in (22). Doing so would omit the unresolved operators.

The exact formulas above provide a normed, all-order hole expansion at the appropriate strict geometric covariance. The remaining step is to retain this expansion through the two actual channel contractions. The critical range $N\asymp\sqrt r$ and the required subquadratic native-rank bound remain open.
