# Local exponential asymptotic with an empty coefficient window

Date: 2026-10-17. A prescribed holomorphic exponential asymptotic on a complex open neighborhood, even with exponentially small multiplicative error, does not force coefficient mass near its logarithmic gradient. This remains false under a fixed-domain global bound $\exp(O(n))$. The following elementary Taylor construction controls the full prescribed function, rather than only its gradient and Hessian.

## Construction

Let $F$ be holomorphic on a neighborhood of the closed polydisc

$$
P_R=\{z:|z_j-z_{0j}|\le R_j,\ 1\le j\le d\},
$$

where $z_0\in(\mathbb C^*)^d$ and $R_j<|z_{0j}|$. Choose an inner polydisc $P_r$ with $0<r_j<R_j$, and put

$$
\rho_j=\frac{r_j}{R_j},\qquad \rho=\max_j\rho_j<1.
$$

Fix a vector $K\in\mathbb Z_{\ge0}^d$. Local logarithm branches give the holomorphic function

$$
G(z)=F(z)-\sum_jK_j\log z_j.
$$

Define

$$
M=\sup_{P_R}\operatorname{Re}G,\qquad
m=\inf_{P_r}\operatorname{Re}G.
\tag{1}
$$

Expand $H_n=e^{nG}$ at $z_0$ and truncate each Taylor degree at $J_n=\lceil Ln\rceil$:

$$
H_n(z)=\sum_{\nu\in\mathbb Z_{\ge0}^d}b_{n,\nu}(z-z_0)^\nu,
\qquad
q_n(z)=\sum_{0\le\nu_j\le J_n}b_{n,\nu}(z-z_0)^\nu,
\qquad
f_n(z)=z^{nK}q_n(z).
\tag{2}
$$

Multivariable Cauchy estimates give

$$
|b_{n,\nu}|\le e^{nM}\prod_jR_j^{-\nu_j}.
\tag{3}
$$

Every omitted multi-index has at least one component greater than $J_n$. Summing these geometric tails, with overlaps harmlessly overcounted, gives

$$
\sup_{P_r}|H_n-q_n|
\le e^{nM}\left[\prod_j\frac1{1-\rho_j}\right]
\sum_j\rho_j^{J_n+1}
\le C e^{nM}\rho^{J_n+1}.
\tag{4}
$$

Since $|H_n|\ge e^{nm}$ on $P_r$,

$$
\sup_{P_r}\left|\frac{f_n}{e^{nF}}-1\right|
\le C e^{n(M-m)}\rho^{J_n+1}.
\tag{5}
$$

For any prescribed $c>0$, choose the fixed constant $L$ so that

$$
L\log(1/\rho)>M-m+c.
$$

Then

$$
\boxed{f_n(z)=e^{nF(z)}\bigl[1+O(e^{-cn})\bigr]
\quad\text{uniformly on }P_r.}
\tag{6}
$$

For sufficiently large $n$, $f_n$ is zero-free on $P_r$, and its logarithm can be chosen to satisfy $\log f_n=nF+O(e^{-cn})$ there. Thus the construction satisfies both the zero-free logarithmic interpretation of a local exponential asymptotic and the stronger multiplicative interpretation.

## Empty window

After expanding $(z-z_0)^\nu$ in standard monomials, every exponent in $f_n$ satisfies

$$
nK_j\le a_j\le nK_j+J_n\qquad(1\le j\le d).
\tag{7}
$$

Let $\alpha_j=z_j\partial_{z_j}F(z_0)$ be real. Choose one coordinate $j$ and an integer $K_j>\alpha_j+\epsilon$, with the remaining components of $K$ nonnegative. Then

$$
\boxed{\sum_{\|a/n-\alpha\|_\infty<\epsilon}|[z^a]f_n|=0}
\tag{8}
$$

for every $n$, even though (6) reproduces the entire prescribed function $F$. In particular, any prescribed nondegenerate logarithmic Hessian, including a positive definite real Hessian, is unchanged.

## Global coefficient bound

For a fixed positive vector $t$, define the weighted coefficient norm

$$
\|p\|_{1,t}=\sum_a|[z^a]p|\,t^a.
$$

The binomial theorem implies

$$
\|(z-z_0)^\nu\|_{1,t}
=\prod_j(t_j+|z_{0j}|)^{\nu_j}.
$$

Consequently,

$$
\begin{aligned}
\|f_n\|_{1,t}
&\le t^{nK}e^{nM}
\prod_j\sum_{v=0}^{J_n}
\left(\frac{t_j+|z_{0j}|}{R_j}\right)^v\\
&\le t^{nK}e^{nM}(J_n+1)^d
\prod_j\max\left(1,\frac{t_j+|z_{0j}|}{R_j}\right)^{J_n}
=\exp(O_t(n)).
\end{aligned}
\tag{9}
$$

The total degree is $O(n)$. Equation (9) bounds the unweighted coefficient $\ell^1$ norm by taking $t_j=1$, and bounds the analytic supremum on every fixed polydisc $|z_j|\le t_j$. In particular, every fixed annulus or product of annuli has the required coarse global $\exp(O(n))$ bound. The constants may depend on the local neighborhood, $F$, the degree shift, and the requested approximation accuracy; no sharp global exponential envelope is asserted.

## Integer real coefficient

Suppose additionally that $z_0\in(0,1)^d$, that the polydiscs are chosen inside $|z_j|<1$, and that $F$ is of real type:

$$
F(\overline z)=\overline{F(z)}.
$$

Then $f_n$ has real coefficients. Put $t_j=z_{0j}+r_j<1$ and $m_F=\inf_{P_r}\operatorname{Re}F$. Choose $K$ before choosing $L$, large enough that it excludes the desired window and

$$
K\cdot\log t<m_F-c.
\tag{10}
$$

This is possible because each $\log t_j<0$. Round each standard-monomial coefficient of $f_n$ to a nearest integer, leaving all zero coefficients outside (7) zero, and call the result $\widetilde f_n$. On $P_r$ the rounding error obeys

$$
|\widetilde f_n-f_n|
\le\frac12\sum_{a_j\ge nK_j}|z|^a
\le\frac12\prod_j\frac{t_j^{nK_j}}{1-t_j}.
\tag{11}
$$

After division by $|e^{nF}|\ge e^{nm_F}$, (10) makes this error $O(e^{-cn})$. Thus integer real coefficients preserve the empty window and the exponentially accurate prescribed local asymptotic. Rounding changes the unweighted $\ell^1$ norm by at most $O(n^d)$ and preserves the global bound (9), with adjusted constants.

This first integer-coefficient construction applies to a real-type function near a real point in the unit polydisc. The conjugate-patch construction below extends it to an arbitrary holomorphic function near a nonreal point.

## Prescribed vacuum

A vacuum coefficient equal to $1$ can be retained whenever the target window excludes the origin. Choose $K$ with at least one positive component. Replace $H_n$ in (2) by

$$
H_n(z)=z^{-nK}\bigl(e^{nF(z)}-1\bigr)
$$

and set $f_n=1+z^{nK}q_n$. The same Taylor-tail estimate works without any lower bound on $H_n$. Indeed, with

$$
M_* =\max\left\{
\sup_{P_R}\operatorname{Re}(F-K\cdot\log z),
\sup_{P_R}\operatorname{Re}(-K\cdot\log z)
\right\},
\qquad
B_K=\sup_{P_r}\sum_jK_j\log|z_j|,
$$

one has $\|H_n\|_{P_R}\le2e^{nM_*}$ and

$$
\sup_{P_r}\left|\frac{1+z^{nK}q_n}{e^{nF}}-1\right|
\le C e^{n(M_*+B_K-m_F)}\rho^{J_n+1}.
\tag{12}
$$

A sufficiently large fixed $L$ gives (6) again. The only coefficient outside the high-degree block is the prescribed vacuum. Under the real-type hypotheses, round the high-degree block as in (11) while keeping the vacuum exactly equal to $1$. This works even if $\operatorname{Re}F$ is negative on the local neighborhood; no assumption that the vacuum is exponentially subleading is needed.

## Nonreal interpolation point

The real-type restriction can be removed when at least one coordinate of $z_0$ is nonreal. Assume also $0<|z_{0j}|<1$ for every coordinate, as needed for the final integer rounding. Fix a nonreal coordinate $z_{0j}$ and define the affine polynomial

$$
t(z)=\frac{z_j-\overline{z_{0j}}}{z_{0j}-\overline{z_{0j}}}.
\tag{13}
$$

For a polynomial $p$, write $p^\#(z)=\overline{p(\overline z)}$, its coefficientwise conjugate. Then $t^\#=1-t$. Shrink the inner polydisc so that $|t-1|\le\eta$, where $\eta=1/16$ suffices, and so that $t_j^{\mathrm{out}}:=|z_{0j}|+r_j<1$ for all coordinates.

For an integer $s\ge1$, consider the binomial polynomial

$$
\chi_s(t)=\sum_{k=s}^{2s-1}\binom{2s-1}{k}t^k(1-t)^{2s-1-k}.
\tag{14}
$$

Its coefficients are real and

$$
\chi_s(1-t)=1-\chi_s(t).
\tag{15}
$$

For $|t|\le\eta$, each summand contains at least $s$ powers of $t$ and at most $s-1$ powers of $1-t$. Summing the binomial coefficients gives

$$
|\chi_s(t)|\le[4\eta(1+\eta)]^s.
$$

By (15), on the chosen inner patch one therefore has

$$
|1-\chi_s(t(z))|\le\sigma^s,
\qquad \sigma=4\eta(1+\eta)<1.
\tag{16}
$$

Let $f_n^+$ be the complex-coefficient approximant already constructed, either with no vacuum or with its prescribed vacuum. Put $s_n=\lceil Bn\rceil$ and

$$
p_n=\chi_{s_n}(t)f_n^+
 +[1-\chi_{s_n}(t)](f_n^+)^\#.
\tag{17}
$$

Since $\chi_{s_n}(t)^\#=1-\chi_{s_n}(t)$, one has $p_n^\#=p_n$: every coefficient of $p_n$ is real. Both summands retain the coordinatewise minimum degree $nK$. If a vacuum was prescribed, their vacuum contributions add to exactly $1$.

The global coefficient estimate (9) implies, for a fixed $A$ and all sufficiently large $n$,

$$
\sup_{P_r}|(f_n^+)^\#-f_n^+|\le e^{An}.
$$

Hence, with $m_F=\inf_{P_r}\operatorname{Re}F$,

$$
\sup_{P_r}\left|\frac{p_n-f_n^+}{e^{nF}}\right|
\le e^{n(A-m_F)}\sigma^{s_n}.
\tag{18}
$$

Choose the fixed $B$ so that $B\log(1/\sigma)>A-m_F+c$. Then the real-coefficient polynomial $p_n$ still satisfies the prescribed local asymptotic (6). The selector has degree $O(n)$ and coefficient norm $\exp(O(n))$, so these same properties hold for $p_n$. Multiplication by the selector preserves the high-degree support, although it enlarges its upper endpoint by $O(n)$.

Finally choose $K$, before the Taylor and selector degrees, so that

$$
K\cdot\log t^{\mathrm{out}}<m_F-c.
$$

Rounding the nonvacuum coefficients of $p_n$ to integers has exactly the geometric-tail error bound (11), with $t^{\mathrm{out}}$ in place of $t$. It therefore preserves the exponentially accurate relative asymptotic, the empty target window, and the optional vacuum equal to $1$.

Thus every prescribed holomorphic $F$ near a nonreal point of the punctured unit polydisc admits such a model with integer real coefficients. The construction also interpolates the conjugate function on the conjugate patch automatically. It imposes no reality condition on $F$ at the original nonreal point.

## Scope

In the four quotient coordinates of the index, the nonnegative orthant lies inside the physical support cone $C=\{a:a_i\ge0,\ a_i+a_4\ge0\ (i=1,2,3)\}$. The constructed nonnegative-exponent support therefore obeys this cone restriction, including after the real-coefficient interpolation, integer rounding, and optional vacuum insertion.

These are countermodels to a coefficient-inference principle based only on local holomorphic exponential asymptotics and coarse global analytic growth. They are not a construction of the physical index and do not decide its coefficient entropy. In particular, their $\exp(O(n))$ constants need not match the numerical majorant available for the superconformal index. A positive implication requires additional global control, coefficient structure, or another hypothesis that excludes the explicit high-degree approximation mechanism.
