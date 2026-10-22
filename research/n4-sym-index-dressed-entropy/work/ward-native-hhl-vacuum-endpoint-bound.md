# HHL creation bound and thermal core cutoff

Date: 2026-10-23. The Haglund–Haiman–Loehr filling formula gives a polynomial parameter-gap bound for every complete straight-shape creation coefficient. Schur positivity and the ordinary character bound extend this estimate to all bath partitions whose degree after removing determinant columns is at most $b_N$, with a common subquadratic logarithmic prefactor whenever $b_N\log(N+1)=o(N^2)$. This includes every fixed bound on reduced width and all determinant layers. The source base remains polynomial in the parameter gap. Unrestricted reduced degree remains uncontrolled. The extension does not assume skew positivity, which already fails under the direct normalization of a one-box example. The vacuum endpoint result complements the stronger rank-independent paired estimate in [the vacuum Plancherel bound](ward-node-vacuum-plancherel-bound.md). The derivation awaits separate review.

## Transformed filling formula

Use the native parameters $(h,u)$, with strict radii $0<H,U<1$, and the normalization

$$
\begin{aligned}
c_\lambda&=\prod_{s\in\lambda}(1-h^{a(s)}u^{l(s)+1}),&
c'_\lambda&=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{l(s)}),\\
\mathcal H_\lambda[X;h,u]
&=J_\lambda[X/(1-u);h,u]
=u^{n(\lambda)}\widetilde H_\lambda[X;h,u^{-1}],&
E_\lambda(h,u)&=[p_1^r]\mathcal H_\lambda[X;h,u],
\end{aligned}
\tag{1}
$$

where $r=|\lambda|$ and $n(\lambda)=\sum_i(i-1)\lambda_i$. Theorem 2.2 and the inversion-triple decomposition in equations (13) and (18) of [Haglund–Haiman–Loehr](https://math.berkeley.edu/~mhaiman/ftp/jim-conjecture/formula.pdf) give

$$
r!E_\lambda(h,u)
=\sum_{\sigma:\lambda\overset{\sim}{\longrightarrow}[r]}
h^{\operatorname{inv}(\sigma)}
u^{n(\lambda)-\operatorname{maj}(\sigma)}.
\tag{2}
$$

The coefficient of the squarefree monomial $x_1\cdots x_r$ is $r!$ times the coefficient of $p_1^r$, which explains the normalization in (2). These are arbitrary bijective fillings, not standard Young tableaux.

Both exponents in (2) are nonnegative. The nonnegativity of $\operatorname{inv}$ is the inversion-triple decomposition. For the other exponent, the descent at a nonbottom cell $s$ has weight $l(s)+1$, and the sum of these weights over every nonbottom cell is

$$
\sum_j\binom{\lambda'_j}{2}=n(\lambda).
\tag{3}
$$

Thus $\operatorname{maj}(\sigma)\le n(\lambda)$ term by term. In particular, $E_\lambda$ has nonnegative coefficients and $\|E_\lambda\|_{H,U}=E_\lambda(H,U)$.

## Conditional row sum

For $m\ge0$, write

$$
[m]_H!=\prod_{j=1}^m\frac{1-H^j}{1-H},
\qquad [0]_H!=1.
$$

Fix the disjoint set of labels assigned to each row of $\lambda$. The sum of $H^{\operatorname{inv}}$ over all permutations within these fixed row sets is exactly

$$
\prod_i[\lambda_i]_H!.
\tag{4}
$$

To see this, first fix the entire row immediately below a row with $m$ labels. For an upper entry $x$, its below entry $y$, and a later entry $z$ in the same upper row, its inversion-triple contribution is

$$
T(x,y,z)=\mathbf1_{x>z}+\mathbf1_{z>y}-\mathbf1_{x>y}.
\tag{5}
$$

Read the available upper labels in increasing cyclic order starting immediately after $y$. For a choice $x$ of cyclic rank $k+1$, the sum of (5) over all remaining upper labels is $k$. Thus, at the next upper-row position, the possible contributions range once each over $0,1,\ldots,m-1$. After selecting $x$, the same argument applies at the next position with its own fixed below entry. Sequential summation gives $[m]_H!$, regardless of the labels or their order in the lower row. The bottom row has the ordinary inversion statistic and the same factorial sum. Sum the top row first and proceed downward to obtain (4).

There are $r!/\prod_i\lambda_i!$ assignments of disjoint label sets to the rows. Since the $U$-weight in (2) is at most one, (4) gives

$$
\boxed{
E_\lambda(H,U)
\le\prod_i\frac{[\lambda_i]_H!}{\lambda_i!}
\le\frac{(1-H)^{-r}}{\prod_i\lambda_i!}
\le\frac{N^r}{r!(1-H)^r},
\qquad \ell(\lambda)\le N.
}
\tag{6}
$$

The first inequality is an equality at $U=1$. No parameter-radius enlargement or estimate on individual creation paths occurs in this argument.

## Complete straight endpoint

Let $M_N$ be multiplication by $p_1$ in the finite Macdonald $P$ basis. The exponential Cauchy identity gives the exact complete endpoint coefficient

$$
a_\lambda=(M_N^r)_{\lambda,\varnothing}
=\frac{r!(1-h)^rE_\lambda(h,u)}{c'_\lambda(h,u)},
\qquad |\lambda|=r,\quad\ell(\lambda)\le N.
\tag{7}
$$

Set

$$
L(H)=\frac{1+H}{1-H},
\qquad C_0(H)=(H;H)_\infty^{-1},
\qquad m_\lambda=\frac{r!}{\prod_{i=1}^N\lambda_i!}.
$$

Within each row, the arm length runs once through $0,\ldots,\lambda_i-1$. Hence $\|1/c'_\lambda\|_{H,U}\le C_0(H)^N$, and (6) implies

$$
\boxed{\|a_\lambda\|_{H,U}\le C_0(H)^N L(H)^r m_\lambda.}
\tag{8}
$$

Partitions with at most $N$ rows form a subset of the weak $N$-part compositions of $r$, so the multinomial theorem gives

$$
\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}m_\lambda\le N^r,
\qquad
\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}m_\lambda^2\le N^{2r}.
\tag{9}
$$

Thus summing complete endpoints introduces no additional factorial or source base beyond $NL(H)$.

## Balanced endpoint and paired vacuum

Retain the exact finite Gram coefficient from [the paired Pieri calculation](ward-node-paired-pieri-amplification.md),

$$
g_{N,\lambda}=D_{N,\lambda}\frac{c'_\lambda}{c_\lambda},
\qquad
D_{N,\lambda}
=\prod_{i=1}^{N}
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}.
\tag{10}
$$

The analytic square root with constant term one is well defined on the strict bidisk. With $\widetilde M_N=G_N^{1/2}M_NG_N^{-1/2}$ and $g_{N,\varnothing}=1$, the complete balanced endpoint is

$$
\widetilde a_\lambda
=(\widetilde M_N^r)_{\lambda,\varnothing}
=r!(1-h)^rE_\lambda
\sqrt{\frac{D_{N,\lambda}}{c_\lambda c'_\lambda}}.
\tag{11}
$$

Define the common constants

$$
\begin{aligned}
C(H,U)&=\bigl((U;H)_\infty(H;H)_\infty\bigr)^{-1/2},\\
\phi(x)&=2-\sqrt{1-x},\\
\Delta_{1/2}(H,U)
&=\prod_{a,d\ge0}
\frac{\phi(H^aU^{d+1})}{\sqrt{1-H^{a+1}U^d}},\\
D_+(H,U)&=\prod_{a,d\ge0}
\frac{1+H^aU^{d+1}}{1-H^{a+1}U^d},\\
W_*(H,U)&=\bigl((U;U)_\infty(H;H)_\infty\bigr)^{-1}.
\end{aligned}
\tag{12}
$$

All products converge at strict radii. For the half-power numerator, $\|(1-z)^{1/2}\|_x=\phi(x)$; the reciprocal half-power has nonnegative coefficients. The factors of $D_{N,\lambda}$ use a subset of the pairs $(a,d)$ in (12), and the hook factors are bounded one row at a time. Consequently

$$
\left\|\sqrt{D_{N,\lambda}}\right\|_{H,U}\le\Delta_{1/2},
\qquad
\left\|(c_\lambda c'_\lambda)^{-1/2}\right\|_{H,U}\le C(H,U)^N.
\tag{13}
$$

Equations (6), (9), (11), and (13) prove the grouped endpoint bound

$$
\boxed{
\sum_{\substack{\lambda\vdash r\\\ell(\lambda)\le N}}
\|\widetilde a_\lambda\|_{H,U}^{\,2}
\le\Delta_{1/2}(H,U)^2 C(H,U)^{2N}
\bigl(N^2L(H)^2\bigr)^r.
}
\tag{14}
$$

For the paired vacuum packet, $A_N=G_N^{-1}M_N^{\mathsf T}G_N$ gives the exact identity

$$
M_{N,r}=\langle p_1^r,p_1^r\rangle_{N;h,u}
=\sum_\lambda\widetilde a_\lambda^{\,2}
=(r!)^2(1-h)^{2r}\sum_\lambda
\frac{D_{N,\lambda}E_\lambda^2}{c_\lambda c'_\lambda}.
\tag{15}
$$

These are algebraic squares. Estimating (15) directly, without separately estimating its two square roots, slightly improves the common prefactor:

$$
\boxed{
\|W_NM_{N,r}\|_{H,U}
\le W_*(H,U)D_+(H,U)C(H,U)^{2N}
\bigl(N^2L(H)^2\bigr)^r,
\quad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
}
\tag{16}
$$

For fixed strict radii, the logarithm of the prefactor in (14) or (16) is $O_{H,U}(N)$. At the native scale $H=e^{-c/\theta}$, the source factor has $L(H)=2\theta/c+O(1)$ and hence $\log L(H)=O(\log\theta)$. This is a complete vacuum endpoint estimate with polynomial source cost. The rank-independent $r!\mathcal J_0(H,U)^r$ bound in the earlier vacuum note remains stronger for the paired packet in substantial degree ranges; (14) controls the separate balanced endpoint majorants that the earlier Cauchy argument did not estimate.

## Nonempty bath obstruction

The normalization in (7) cannot be transferred to arbitrary skew endpoints by assuming positive coefficients. A direct one-box example already prevents that step. Let $\nu=(2)$ and $\lambda=(2,1)$. The exact $P$-basis Pieri coefficient is

$$
a_{\lambda\nu}=(M_N)_{(2,1),(2)}
=\frac{(1-h^2)(1-hu^2)}{(1-h^2u)(1-hu)},
\qquad N\ge2.
\tag{17}
$$

The most direct skew analogue of $r!E_\lambda$ would be

$$
\frac{c'_\lambda}{c'_\nu}\frac{a_{\lambda\nu}}{1-h}
=\frac{1-hu^2}{1-hu}
=1+hu-hu^2+h^2u^2-h^2u^3+\cdots.
\tag{18}
$$

It is neither a polynomial nor coefficientwise nonnegative. Formula (18) does not exclude every possible skew normalization or filling formula. It shows that the positive straight-shape argument used in (2)–(8) is unavailable for this direct skew normalization.

The actual packet sums a bath partition $\nu$ with its degree weight $q^{|\nu|}D_{N,\nu}$ and uses $(M_N^r)_{\lambda\nu}$. Replacing $r$ by $|\nu|+r$ in a straight-shape bound is not by itself a thermal estimate: any new exponential cost in $|\nu|$ must be absorbed by the original thermal radius. The following character argument gives a controlled extension when the degree remaining after determinant translation is sufficiently small.

## Character transfer from a finite bath core

Let $|\nu|=n$, $|\lambda|=d=n+r$, and expand the ordinary Macdonald polynomial in power sums,

$$
P_\nu=\sum_{\rho\vdash n}d_{\nu\rho}p_\rho.
$$

The [Macdonald positivity theorem of Haiman](https://arxiv.org/abs/math/0010246) states that the Schur coefficients of $\mathcal H_\lambda$ are nonnegative polynomials in $h,u$. The Frobenius character formula and $|\chi^\kappa(\tau)|\le f^\kappa$ therefore give the coefficient-norm estimate

$$
\boxed{
\|[p_\tau]\mathcal H_\lambda\|_{H,U}
\le\frac{d!}{z_\tau}E_\lambda(H,U),
\qquad\tau\vdash d.
}
\tag{19}
$$

Indeed, write $\mathcal H_\lambda=\sum_\kappa K_{\kappa\lambda}s_\kappa$. The left side of (19) is at most $z_\tau^{-1}\sum_\kappa K_{\kappa\lambda}(H,U)f^\kappa$, and this last sum is $d!E_\lambda(H,U)$. This uses straight Schur positivity only.

For the ordinary infinite-variable Macdonald pairing, $P_\lambda,Q_\lambda$ are dual and

$$
\langle p_\tau,p_\tau\rangle_{h,u}
=z_\tau\prod_{m\in\tau}\frac{1-h^m}{1-u^m},
\qquad
Q_\lambda=\frac{\mathcal H_\lambda[X(1-u)]}{c'_\lambda}.
\tag{20}
$$

The expansion coefficients of $p_1^rP_\nu$ in $N$ variables are the same stable coefficients for endpoints of length at most $N$; all longer $P_\lambda$ vanish on specialization. Pairing with $Q_\lambda$ in (20) cancels every factor $1-u^m$ before taking norms. With $a_{\lambda\nu}=(M_N^r)_{\lambda\nu}$, define

$$
R_\nu(H,U)=\sum_{\rho\vdash n}\|d_{\nu\rho}\|_{H,U}
\prod_{m\in\rho}(1+H^m).
$$

Then (19) gives

$$
\|a_{\lambda\nu}\|_{H,U}
\le C_0(H)^N(1+H)^r d!E_\lambda(H,U)R_\nu(H,U).
\tag{21}
$$

There is a uniform bound on $R_\nu$ using the same character estimate at degree $n$. Since $P_\nu=\mathcal H_\nu[X(1-u)]/c_\nu$,

$$
R_\nu\le
\frac{n!E_\nu(H,U)}{(U;H)_\infty^N}
\sum_{\rho\vdash n}\frac1{z_\rho}
\prod_{m\in\rho}(1+H^m)(1+U^m).
\tag{22}
$$

The last partition sum is exactly

$$
[z^n]\exp\left(\sum_{m\ge1}\frac{(1+H^m)(1+U^m)}m z^m\right)
=[z^n]\frac1{(1-z)(1-Hz)(1-Uz)(1-HUz)}
\le\binom{n+3}{3}.
\tag{23}
$$

Using (6), $n!E_\nu(H,U)\le[N/(1-H)]^n$. Also, by (6) and the multinomial theorem,

$$
\sum_{\substack{\lambda\vdash d\\\ell(\lambda)\le N}}d!E_\lambda(H,U)
\le\left(\frac N{1-H}\right)^d.
$$

Combining (21)–(23), with $C(H,U)$ from (12), proves

$$
\boxed{
\sum_{\substack{\lambda\vdash n+r\\\ell(\lambda)\le N}}
\|(M_N^r)_{\lambda\nu}\|_{H,U}
\le C(H,U)^{2N}\binom{n+3}{3}
\left(\frac N{1-H}\right)^{2n}
\bigl(NL(H)\bigr)^r.
}
\tag{24}
$$

Formula (24) holds for every finite bath degree $n$. Its source base is independent of $n$, while its bath prefactor is explicit. In particular, for $n\le BN$ with fixed $B$, that prefactor has logarithm $O_{B,H,U}(N\log(N+1))$.

## Determinant translation and rectangular bath

For $b\ge0$, finite-variable Macdonald polynomials satisfy

$$
P_{\alpha+(b^N)}(x_1,\ldots,x_N)
=(x_1\cdots x_N)^bP_\alpha(x_1,\ldots,x_N).
\tag{25}
$$

Determinant multiplication commutes with $p_1$ and is an isometry of the finite bilinear pairing, so both the creation coefficients and their balanced versions are invariant under simultaneous determinant translation of the two endpoints. For a rectangular initial partition $(b^N)$, the diagonal paired insertion is therefore exactly the vacuum insertion:

$$
(A_N^rM_N^r)_{(b^N),(b^N)}=M_{N,r}.
\tag{26}
$$

The full rectangular bath sector of the actual thermal packet is consequently

$$
\mathcal S^{\mathrm{rect}}_{N,r}
=W_NM_{N,r}\sum_{b\ge0}q^{Nb}D_{N,(b^N)}.
\tag{27}
$$

The density bound $\|D_{N,\alpha}\|_{H,U}\le D_+(H,U)$ gives

$$
\boxed{
\|\mathcal S^{\mathrm{rect}}_{N,r}\|_{Q,H,U}
\le\frac{W_*D_+^2}{1-Q^N}\,C(H,U)^{2N}
\bigl(N^2L(H)^2\bigr)^r,
\qquad 0<Q<1.
}
\tag{28}
$$

Thus all determinant layers of the vacuum sector are included at once, with one common density cost and rank-linear logarithmic prefactor.

## Thermal core cutoff

Fix a nonnegative integer $b$, and retain every bath partition whose reduced degree is at most $b$:

$$
\mathcal S^{\le b}_{N,r}
=W_N\sum_{\substack{\ell(\nu)\le N\\|\nu|-N\nu_N\le b}}
q^{|\nu|}D_{N,\nu}(A_N^rM_N^r)_{\nu\nu}.
\tag{29}
$$

Zero parts are included in the length-$N$ notation. Write $\nu=\alpha+(k^N)$ with $\alpha_N=0$, so $n=|\alpha|=|\nu|-N\nu_N\le b$. Retaining the original thermal weight controls the total number of cores and layers:

$$
\sum_{\substack{\alpha_N=0\\|\alpha|\le b}}Q^{|\alpha|}
\sum_{k\ge0}Q^{Nk}
\le\frac1{(Q;Q)_{N-1}(1-Q^N)}
=\frac1{(Q;Q)_N}
\le\frac1{(Q;Q)_\infty}.
$$

To retain the finite Gram ratio in a paired insertion, define

$$
\begin{aligned}
D_-(H,U)&=\prod_{a,d\ge0}
\frac{1+H^{a+1}U^d}{1-H^aU^{d+1}},\\
\mathcal B_+(H,U)&=\frac{(-U;H)_\infty}{(H;H)_\infty},&
\mathcal B_-(H,U)&=\frac{(-H;H)_\infty}{(U;H)_\infty}.
\end{aligned}
\tag{30}
$$

The common hook and density estimates in [the determinant-layer packet](corner-native-layer-source-packet.md) give

$$
\|g_{N,\lambda}\|_{H,U}\le D_+\mathcal B_-^N,
\qquad
\|g_{N,\alpha}^{-1}\|_{H,U}\le D_-\mathcal B_+^N.
\tag{31}
$$

Using the exact identity

$$
(A_N^rM_N^r)_{\alpha\alpha}
=\sum_\lambda a_{\lambda\alpha}^2\frac{g_{N,\lambda}}{g_{N,\alpha}},
\tag{32}
$$

and then (24), bounds the diagonal by the square of its complete endpoint sum times the single Gram-ratio cost (31). Determinant translation allows this bound for every layer $k$. Multiplication by the retained density and summation in (29) prove

$$
\boxed{
\|\mathcal S^{\le b}_{N,r}\|_{Q,H,U}
\le\mathcal A_{N,b}(Q,H,U)
\bigl(N^2L(H)^2\bigr)^r,
}
\tag{33}
$$

with the explicit common prefactor

$$
\mathcal A_{N,b}
=\frac{W_*D_+^2D_-}{(Q;Q)_\infty}
\left[\mathcal B_+\mathcal B_-C(H,U)^4\right]^N
\binom{b+3}{3}^{\!2}
\left(\frac N{1-H}\right)^{4b}.
\tag{34}
$$

At fixed $Q,H,U$, its logarithm is $O_{Q,H,U}(N+b\log(N+1)+\log(b+1))$. Therefore any integer cutoff $b=b_N$ satisfying

$$
b_N\log(N+1)=o(N^2)
\tag{35}
$$

gives a common subquadratic logarithmic prefactor. The source base in (33) remains $L(H)^2$, whose logarithm is only $O(\log\theta)$ at $H=e^{-c/\theta}$. Every bath with fixed reduced width $\nu_1-\nu_N\le B$ has reduced degree at most $BN$, so is included with a prefactor of logarithm $O_{B,Q,H,U}(N\log(N+1))$. More generally, reduced widths $B_N$ with $B_N\log(N+1)=o(N)$ also lie inside a qualifying cutoff.

The unrestricted bath cannot be recovered by summing (24) against $Q^n$ at a fixed thermal radius: the squared estimate contains $[N/(1-H)]^{4n}$, which defeats that geometric weight for large $N$. Thus (33) controls the stated complete thermal core sector and all its determinant layers, but supplies no bound for the remaining unrestricted-degree thermal sector and does not resolve the universal entropy proposition.
