# Labelwise stability of the node Euler matrix

The full normalized node Euler matrix agrees coefficientwise with its stable infinite-rank value once the native rank exceeds the smaller source length plus the total parameter degree. Subtracting the exact degree-zero homology sharpens this to a support statement for the higher-homology Euler correction. The stable range is sharp already for an off-diagonal entry with two marks. These support statements do not reduce the presently proved quadratic rank background to a subquadratic one.

The derivation below is formal and awaits independent review. It concerns the original node source from [the enlarged Littlewood note](ward-node-enlarged-littlewood-source.md), rather than the independent-thermal source.

## Stable value

Write

$$
P_N(F,G;q,u)
=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}
+(1-u)FZ+(1-q)GZ^{-1}
\right]
=\sum_{r,\alpha,\beta\vdash r}
(P_{N,r})_{\alpha\beta}s_\alpha(F)s_\beta(G).
\tag{1}
$$

For fixed parameter and source degrees, define the stable Haar pairing by declaring all Schur functions orthonormal, without the finite-rank length restriction. Its source is

$$
\boxed{
P_\infty(F,G;q,u)
=Z_\infty(q,u)\operatorname{Exp}[FG],
\qquad
Z_\infty(q,u)
=\prod_{m\ge1}\frac1{(1-q^m)(1-u^m)}.
}
\tag{2}
$$

Indeed, stable Haar moments are those of independent complex Gaussian power sums with covariance
$
\mathbb E(p_m\overline p_n)=m\delta_{mn}.
$
For each mode put
$
c_m=q^m+u^m-(qu)^m.
$
Completing the formal Gaussian moment series gives the vacuum factor
$
(1-c_m)^{-1}
$
and the source coupling

$$
\exp\!\left[
\frac{(1-u^m)(1-q^m)}
{m(1-c_m)}
p_m(F)p_m(G)
\right]
=
\exp\!\left[\frac{p_m(F)p_m(G)}m\right].
$$

Since $1-c_m=(1-q^m)(1-u^m)$, multiplication over the modes proves (2). Each coefficient uses finitely many modes, so no analytic Gaussian interchange is needed. In matrix form,

$$
(P_{\infty,r})_{\alpha\beta}
=Z_\infty(q,u)\delta_{\alpha\beta}.
\tag{3}
$$

## Labelwise finite-rank range

For all $\alpha,\beta\vdash r$ and $a,b\ge0$,

$$
\boxed{
N\ge\min\{\ell(\alpha),\ell(\beta)\}+a+b
\quad\Longrightarrow\quad
[q^au^b](P_{N,r})_{\alpha\beta}
=[q^au^b]Z_\infty(q,u)\delta_{\alpha\beta}.
}
\tag{4}
$$

The source degree $r$ does not occur in this sufficient range.

To prove it, expand the background into its three Cauchy factors:

$$
\operatorname{Exp}[(q+u-qu)ZZ^{-1}]
=
\sum_{\lambda,\mu,\kappa}
q^{|\lambda|}u^{|\mu|}(-qu)^{|\kappa|}
s_\lambda(Z)s_\lambda(Z^{-1})
s_\mu(Z)s_\mu(Z^{-1})
s_\kappa(Z)s_{\kappa'}(Z^{-1}).
\tag{5}
$$

Put $A=|\lambda|$, $B=|\mu|$, and $h=|\kappa|$. The left source expands as

$$
s_\alpha[(1-u)Z]
=
\sum_{\tau\subseteq\alpha}
(-u)^{r-|\tau|}
s_\tau(Z)s_{(\alpha/\tau)'}(Z),
\tag{6}
$$

and the right source has the analogous expansion with $q,\beta$. Let $k=r-|\tau|$ and let $j$ be the right source parameter degree. A term contributing to bidegree $(a,b)$ satisfies

$$
a=A+h+j,\qquad b=B+h+k.
\tag{7}
$$

Every Schur summand on the left of the resulting Haar pairing has length at most

$$
\ell(\alpha)+k+A+B+h
=\ell(\alpha)+a+b-h-j
\le\ell(\alpha)+a+b.
\tag{8}
$$

Here one uses that a skew Schur function of degree $k$ has no Schur constituent of length exceeding $k$, and that lengths add under a nonzero Littlewood–Richardson product. The right side similarly has length at most $\ell(\beta)+a+b$.

Finite Haar pairing differs from stable pairing only by omitting matching Schur labels whose length exceeds $N$. If every label on either one side fits in rank $N$, no matching label is lost. Equations (8) and its right counterpart prove (4).

## Correction to degree-zero homology

The [degree-zero corank calculation](ward-node-degree-zero-corank.md) gives, for $r\ge1$,

$$
(P_{N,r}^{H_0})_{\alpha\beta}
=
\mathbf1_{\alpha=\beta,\ \ell(\alpha)\le N}
B_{N-\ell(\alpha)}(q,u),
\tag{9}
$$

where $B_n$ is the Hilbert series of the $n$-fold symmetric product of the node. Define

$$
E_{N,r}=P_{N,r}-P_{N,r}^{H_0}.
\tag{10}
$$

The coefficient of $q^au^b$ in $B_n$ counts pairs of positive-part partitions of sizes $a,b$ whose combined number of parts is at most $n$. In particular,

$$
[q^au^b]B_n=[q^au^b]Z_\infty
\qquad\text{when }a+b\le n.
\tag{11}
$$

For a diagonal entry, condition (4) places (9) in the range (11). For an off-diagonal entry, both the stable matrix and (9) vanish. Hence

$$
\boxed{
[q^au^b](E_{N,r})_{\alpha\beta}=0
\qquad\text{if}\qquad
N\ge\min\{\ell(\alpha),\ell(\beta)\}+a+b.
}
\tag{12}
$$

Also $E_{N,r}(0,0)=0$ for every $N,r$: both terms of (10) reduce to the Schur projection onto labels of length at most $N$. The vacuum correction is identically zero by the unmarked invariant calculation.

Thus the full Euler correction is invisible in every fixed parameter degree once the rank is large relative to the smaller source length. This is a statement about Euler coefficients and does not assert that the separate positive homology groups vanish.

## Additional support

Define the number of boxes below row $N$ and the equal-size diagram distance by

$$
t_N(\alpha)=\sum_{i>N}\alpha_i,
\qquad
d(\alpha,\beta)=r-|\alpha\cap\beta|.
\tag{13}
$$

Any nonzero coefficient of the full matrix satisfies

$$
\boxed{
[q^au^b](P_{N,r})_{\alpha\beta}\ne0
\quad\Longrightarrow\quad
a\ge t_N(\beta),\qquad
b\ge t_N(\alpha),\qquad
a+b\ge d(\alpha,\beta).
}
\tag{14}
$$

For the first two inequalities, a surviving summand of (6) must have $\ell(\tau)\le N$. Consequently $|\tau|$ is at most the number of boxes in the first $N$ rows of $\alpha$, giving $k\ge t_N(\alpha)$ and then $b\ge k$. The right source is the same argument.

For the distance inequality, let $\tau\subseteq\alpha$ and $\sigma\subseteq\beta$ be the ordinary source subdiagrams in a surviving term. Their sizes are $r-k$ and $r-j$. A common Schur label $\gamma$ in the Haar pairing has size $r+s$, where $s=A+B+h$, and contains both $\tau$ and $\sigma$. Therefore

$$
|\alpha\cup\beta|
\le|\tau\cup\sigma|+k+j
\le r+s+k+j
=r+a+b-h.
\tag{15}
$$

Since $|\alpha\cup\beta|=r+d(\alpha,\beta)$, (15) proves the last inequality of (14).

The correction $E_{N,r}$ obeys the same support restrictions: its subtracted matrix is diagonal and has no label of length exceeding $N$. Combining (12)–(14), a nonzero correction coefficient must satisfy

$$
\boxed{
\begin{aligned}
a&\ge t_N(\beta),&
b&\ge t_N(\alpha),\\
a+b&\ge
\max\left\{
1,\,
N-\min\{\ell(\alpha),\ell(\beta)\}+1,\,
d(\alpha,\beta)
\right\}.
\end{aligned}
}
\tag{16}
$$

These are necessary support conditions, not coefficient estimates.

## Sharp boundary with two marks

Take $\alpha=(2)$ and $\beta=(1,1)$. The [complete one-row source formula](ward-node-row-source.md) gives

$$
\sum_{N\ge0}\xi^N(P_{N,2})_{(2),(1,1)}
=
-\frac{\xi q(1-qu)}
{(\xi q;q)_\infty
(\xi qu;q)_2
(\xi u;u)_\infty}.
\tag{17}
$$

For fixed $N\ge1$, the lowest nonzero total parameter degree is exactly $N$, and its homogeneous layer is

$$
\boxed{
\left.(P_{N,2})_{(2),(1,1)}\right|_{\deg(q,u)=N}
=-\sum_{i=0}^{N-1}q^{i+1}u^{N-1-i}.
}
\tag{18}
$$

Indeed, after the numerator $\xi q$, the least parameter cost for each additional power of $\xi$ is one, obtained only from the factors $(1-\xi q)^{-1}$ and $(1-\xi u)^{-1}$. All other denominator letters have total parameter degree at least two. The $-qu$ part of the numerator also has higher degree.

Here $\min\{\ell(\alpha),\ell(\beta)\}=1$, so (18) attains the first permitted total degree $N$ in (12). The linear stable range cannot be improved to a quadratic gap in $N$ without imposing further conditions. This example does not obstruct a subquadratic rank background: at fixed strict radii its leading layer is at most $N\max(Q,U)^N$.

## Consequence for a low-length block

Let $L_K$ denote the orthogonal projection onto Schur labels of length at most $K$, with $K\le N$. For a matrix series $A$, write $\overline A(Q,U)$ for the entrywise absolute Taylor coefficient majorant. Every entry of either $L_KE_{N,r}$ or $E_{N,r}L_K$ has total parameter degree at least

$$
L=N-K+1.
$$

Choose $\max(Q,U)<\theta<1$ and put $Q_1=Q/\theta$, $U_1=U/\theta$. Coefficientwise rescaling gives

$$
\begin{aligned}
\|L_K\overline E_{N,r}(Q,U)\|,
\ \|\overline E_{N,r}(Q,U)L_K\|
&\le
\theta^{N-K+1}\|\overline E_{N,r}(Q_1,U_1)\|\\
&\le
\theta^{N-K+1}
\left[
\mathfrak A_N(Q_1,U_1)+Z_\infty(Q_1,U_1)
\right],
\end{aligned}
\tag{19}
$$

where the [fixed-rank source bound](ward-node-low-rank-euler-matrix.md) supplies

$$
\mathfrak A_N(Q,U)
=
\left[
\frac{(1+QU)\sqrt{(1+Q)(1+U)}}
{(1-Q)^{3/2}(1-U)^{3/2}}
\right]^{N^2}.
\tag{20}
$$

The last step uses
$
\overline E\le\overline P+\overline P^{H_0}
$
entrywise and the rank-independent norm bound $Z_\infty$ for the diagonal term.

Equation (19) gives exponential suppression of a low-length block, but it retains the quadratic exponent in (20). An iterative control of the complementary high-length block, or a coefficient bound exploiting cancellation there, is still absent. The exact stability and support results above therefore do not prove the required condition $\log A_N=o(N^2)$ for a universal-source-base estimate.
