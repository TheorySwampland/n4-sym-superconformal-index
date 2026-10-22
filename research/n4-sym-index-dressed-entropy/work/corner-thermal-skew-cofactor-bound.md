# Additive skew-cofactor expansion and polynomial thermal Gram bound

The complete thermal perturbation can be separated into a fully summed baseline skew-cofactor matrix and an active Gaussian Schur Gram matrix. The active matrix has an all-degree joint coefficient-majorant bound with constant

$$
L_\theta=\frac8{1-QUW}=O(\theta)
\tag{1}
$$

at the radii of [the positive-pressure criterion](corner-positive-pressure-criterion.md). The formula retains the complete baseline and all mixed cofactors. It gives an explicit sufficient baseline-matrix estimate for equation (30) of that criterion, but does not prove that estimate. The derivation awaits independent review.

## Complete additive expansion

Put $h=tuw$ and use normalized coherent fields $x_m,y_m$ with

$$
p_m[X]=\sqrt m\,x_m,
\qquad p_m[Y]=\sqrt m\,y_m.
$$

The complete finite-rank Cauchy kernel is

$$
\mathscr D_N(X,Y)
=\sum_{\ell(\lambda)\le N}s_\lambda[X]s_\lambda[Y].
\tag{2}
$$

For a sequence $g=(g_m)$, let $\mathbb E_g$ denote the formal Gaussian pairing $\mathbb E_g(x_my_n)=\delta_{mn}g_m$, with no same-side contractions. Then the $U(N)$ adjoint integral is

$$
\mathcal I_N^U(v)=\mathbb E_{f(v)}\mathscr D_N(X,Y),
\tag{3}
$$

where

$$
\begin{aligned}
f_m(v)&=1-
\frac{(1-t^m)(1-u^m)(1-v^mw^m)}
 {(1-v^m)(1-h^m)},\\
f_m^0&=1-\frac{(1-t^m)(1-u^m)}{1-h^m},\\
\delta_m(v)&=f_m(v)-f_m^0
=-\frac{(1-t^m)(1-u^m)(1-w^m)}{1-h^m}
  \frac{v^m}{1-v^m}.
\end{aligned}
\tag{4}
$$

The exact additive heat identity is

$$
\boxed{
\mathcal I_N^U(v)
=\mathbb E_{f^0}
\exp\!\left(\sum_{m\ge1}\delta_m(v)
 \frac{\partial^2}{\partial x_m\partial y_m}\right)
\mathscr D_N(X,Y).
}
\tag{5}
$$

Equivalently, introduce an independent formal Gaussian pair of alphabets $A,B$ with covariance $\delta(v)$ and average $\mathscr D_N(X+A,Y+B)$. Schur addition gives

$$
\mathscr D_N(X+A,Y+B)
=\sum_{\ell(\lambda)\le N}\sum_{\alpha,\beta\subseteq\lambda}
s_{\lambda/\alpha}[X]s_{\lambda/\beta}[Y]
s_\alpha[A]s_\beta[B].
\tag{6}
$$

The two Gaussian pairings force $|\alpha|=|\beta|$. For $\alpha,\beta\vdash d$, define the complete baseline cofactor matrix and the active Gram matrix by

$$
\begin{aligned}
\mathcal B_{N;\alpha\beta}
&=\sum_{\ell(\lambda)\le N}
 \mathbb E_{f^0}
 \bigl(s_{\lambda/\alpha}[X]s_{\lambda/\beta}[Y]\bigr),\\
\mathcal G_{d;\alpha\beta}(v)
&=\mathbb E_{\delta(v)}
 \bigl(s_\alpha[A]s_\beta[B]\bigr).
\end{aligned}
\tag{7}
$$

Thus

$$
\boxed{
\mathcal I_N^U(v)
=\sum_{d\ge0}\sum_{\alpha,\beta\vdash d}
\mathcal B_{N;\alpha\beta}\mathcal G_{d;\alpha\beta}(v).
}
\tag{8}
$$

The $d=0$ term is precisely the signed zero-thermal-activity index. In (7), the sum over $\lambda$ is retained before any norm is taken. It contains every mixed cofactor arising from (5), rather than independent bounds for coherent subset terms.

There are two useful equivalent descriptions of this matrix:

$$
\begin{aligned}
\mathcal B_{N;\alpha\beta}
&=\mathbb E_{U(N)}\!\left[
\operatorname{Exp}[f^0ZZ^{-1}]
 s_\alpha[Z]s_\beta[Z^{-1}]
\right],\\
\mathcal B_{N;\alpha\beta}
&=\operatorname{Tr}\!\left(
\Pi_N M_{s_\alpha}\Psi_{f^0}M_{s_\beta}^\dagger
\right).
\end{aligned}
\tag{9}
$$

The second equality is formal in the physical parameters; $\Psi_{f^0}$ multiplies the power sum $p_m$ by $f_m^0$. Neither equality assigns a positive norm to the signed baseline functional.

All identities are coefficientwise finite in the physical variables and $v$. Indeed, $f_m^0$ has positive $t,u$ degree at least $m$, while $\delta_m(v)$ has $v$ valuation at least $m$. This also justifies the regrouping in (8).

## Active degree and hole count

Every covariance monomial contributing to the degree-$d$ Gram matrix in (7) has $v$ valuation at least $d$. Therefore

$$
[v^r]\mathcal G_d(v)=0\qquad(d>r).
\tag{10}
$$

The active partitions consequently satisfy

$$
|\alpha|=|\beta|=d\le r,
\qquad
D(\alpha)^2,D(\beta)^2\le r.
\tag{11}
$$

Here $D$ is the ordinary Durfee size. These are bounds on the newly introduced partitions $\alpha,\beta$. The baseline partition $\lambda$ in (7) remains unbounded. In particular, (11) is not a bound on all holes appearing in the full baseline contraction, and it does not assign a typical thermal degree to the sum over $r$.

## All-degree thermal Gram estimate

Take independent parameter radii $0<Q,U,W<1$ and put $H=QUW$. From (4),

$$
\left\|
\frac{(1-t^m)(1-u^m)(1-w^m)}{1-h^m}
\right\|_{Q,U,W}
\le
\frac{(1+Q^m)(1+U^m)(1+W^m)}{1-H^m}
\le L,
\qquad L=\frac8{1-H}.
\tag{12}
$$

Let $p(d)$ be the number of partitions of $d$, and let $\overline{\mathcal G}_{d,r}$ be the matrix whose $(\alpha,\beta)$ entry is the full joint Taylor coefficient norm $\|[v^r]\mathcal G_{d;\alpha\beta}\|_{Q,U,W}$. Then, for $r\ge d\ge1$,

$$
\boxed{
\left\|\overline{\mathcal G}_{d,r}\right\|_{\mathrm{op}}
\le p(d)L^d\binom{r-1}{d-1}
\le(2L)^d\binom{r-1}{d-1}.
}
\tag{13}
$$

To prove this, let $U_d$ be the real orthogonal character matrix from the Schur basis to the normalized power sums $p_\nu/\sqrt{z_\nu}$. Gaussian orthogonality gives

$$
\mathcal G_d(v)
=U_d\operatorname{diag}_{\nu\vdash d}
 \left(\prod_{m\ge1}\delta_m(v)^{k_m(\nu)}\right)U_d^{\mathsf T}.
\tag{14}
$$

For $\nu\vdash d$, the joint coefficient majorant of its diagonal entry is bounded coefficientwise in $v$ by

$$
L^{\ell(\nu)}v^d
\prod_m(1-v^m)^{-k_m(\nu)}
\le L^d\frac{v^d}{(1-v)^d}.
\tag{15}
$$

The absolute-entry matrix $|U_d|$ has operator norm at most its Frobenius norm $\sqrt{p(d)}$. Applying this to (14), then extracting $v^r$ from (15), proves the first inequality in (13). The elementary bound $p(d)\le2^{d-1}$ gives the second.

At the corner radii, $H=e^{-c/\theta}$, so $L=O(\theta)$. Thus (13) controls the complete active Gram matrix with a polynomial thermal constant, after all signs in each actual coefficient have been combined. No independent coherent-ratio packet estimate is used.

## Sufficient baseline estimate

Define the nonnegative scalar quantity

$$
b_{N,d}
=\sum_{\alpha,\beta\vdash d}
\|\mathcal B_{N;\alpha\beta}\|_{Q,U,W}.
\tag{16}
$$

Suppose, as an additional hypothesis, that for all $d\ge0$,

$$
\boxed{
 b_{N,d}\le A_{\theta,N}J_\theta^d
 \binom{N^2+d-1}{d},
\qquad
\limsup_{N\to\infty}\frac{\log A_{\theta,N}}{N^2}\le0,
}
\tag{17}
$$

with $J_\theta$ polynomially bounded along the prescribed approach. No proof of (17) is supplied here.

Equations (8), (13), and (16) then give a coefficientwise generating-series bound

$$
\begin{aligned}
\sum_{r\ge0}v^r\|[v^r]\mathcal I_N^U(v)\|_{Q,U,W}
&\le\sum_{d\ge0}b_{N,d}
 \left(\frac{2Lv}{1-v}\right)^d\\
&\le A_{\theta,N}
 \left(\frac{1-v}{1-C_\theta v}\right)^{N^2},
\qquad C_\theta=1+2LJ_\theta.
\end{aligned}
\tag{18}
$$

The factor $(1-v)/(1-C_\theta v)$ has nonnegative coefficients and is coefficientwise bounded by $(1-C_\theta v)^{-1}$. Hence

$$
\boxed{
\|[v^r]\mathcal I_N^U(v)\|_{Q,U,W}
\le A_{\theta,N}C_\theta^r
\binom{N^2+r-1}{r}.
}
\tag{19}
$$

This is the required thermal form for the $U(N)$ integral, with a polynomial constant whenever (17) has one.

For the $SU(N)$ index, multiply by the exact center factor $\operatorname{Exp}[-f(v)]$. At fixed strict $Q,U,W$, this scalar has finite joint Wiener norm on $|v|\le1/2$, so its thermal coefficients are bounded by $A_\theta^{\rm cen}2^r$, independently of $N$. Convolution changes the prefactor by this rank-independent constant and permits the replacement $C_\theta\mapsto C_\theta+2$ in (19). Thus it does not alter the subquadratic-rank requirement or polynomial dependence of the thermal base.

## Stable baseline and remaining finite cutoff

Replacing $\Pi_N$ by the identity makes the cofactor matrix explicit: it is $Z_{\rm st}(f^0)$ times the Gaussian Schur Gram matrix with covariance $(1-f_m^0)^{-1}$. Consequently the complete stable contraction has the exact ratio

$$
\frac{\mathcal I_{\rm st}(v)}{\mathcal I_{\rm st}(0)}
=\prod_{m\ge1}\frac{1-v^m}{1-v^mw^m}.
\tag{20}
$$

This keeps the cancellation between the stable cofactor matrix and the active covariance. The thermal ratio has a universal exponential coefficient bound, for example by taking its Wiener norm at $|v|=1/2$ and $W\le1$.

The stable cofactor matrix itself also satisfies a polynomial-base analogue of (17). Indeed,

$$
K=\frac{1+H}{(1-Q)(1-U)}
\tag{21}
$$

bounds the joint norm of every $(1-f_m^0)^{-1}$. The same character-matrix argument gives a bound of the form $A_\theta(4K)^d$ for the sum of its degree-$d$ entry norms. Here $A_\theta$ is independent of rank, and $K=O(\theta^{2\kappa})$ at the prescribed radii.

The missing estimate is therefore the finite-cutoff baseline matrix (7). Coalescing the complete hook divided differences yields power-sum insertions, and hence exactly these baseline moments; it does not supply a subquadratic norm bound for them. A separate absolute bound on the baseline Haar weight introduces a quadratic-rank prefactor and does not prove (17).

The established result is the exact complete skew-cofactor expansion (8), the active cutoff (11), and the polynomial all-degree Gram estimate (13). Their transfer to the desired pressure is fully explicit in (17)–(19). Controlling the actual finite-rank baseline cofactors remains open.
