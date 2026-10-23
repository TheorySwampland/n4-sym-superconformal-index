# Exact Wick transfer of the finite Whittaker operator

Date: 2026-10-23. The complete finite-variable Whittaker Gram operator is an explicit Gaussian inverse heat transform of the Hall Schur cutoff. This identifies the missing operator estimate precisely, but does not prove it. The Gaussian transform is unbounded on the space of bounded Fock operators for every one-mode parameter outside the nonpositive real axis, even when the parameter lies in the unit disk. A proof for the physical Whittaker operator must therefore use the special correlated Schur cutoff, rather than only its operator norm. The derivation and symbolic author certificate below await separate review.

The entry and physical problem were read in full. The target and the complete physical source are those of the [Whittaker trace](one-nome-whittaker-trace-31.md) and [source contraction](one-nome-source-contraction-31.md). No physical source mode is removed in this calculation.

## Hall kernel and normalized density

Let $\Pi_N$ be the orthogonal projection in the Hall symmetric-function Hilbert space onto the Schur functions $s_\lambda$ with $\ell(\lambda)\le N$. For two power-sum alphabets $X=(X_m)$ and $Y=(Y_m)$, its coherent kernel is

$$
K_N(X,Y)=\sum_{\ell(\lambda)\le N}s_\lambda[X]s_\lambda[Y]
=\int_{U(N)}\exp\!\left[\sum_{m\ge1}
\frac{X_m\operatorname{Tr}U^m+Y_m\operatorname{Tr}U^{-m}}m\right]dU.
\tag{1}
$$

The $U(N)$ extension implements the homogeneous bilinear form; the charge-zero source used in the physical $SU(N)$ index has the same integral. Write

$$
a_m=\frac{p^m}{1-p^m},\qquad b_m=1-p^m,
\qquad |p|<1.
$$

Relative to normalized Haar measure, the normalized pure-vector density is exactly

$$
W_{N,p}(U)=\exp\!\left[-\sum_{m\ge1}
\frac{a_m}{m}\bigl(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1\bigr)\right].
\tag{2}
$$

Indeed, the Cartan factor $(p;p)_\infty^{N-1}$ and the $N$ diagonal terms in the pair product leave the scalar $\exp(\sum_m a_m/m)$. The latter satisfies

$$
\exp\!\left(\sum_{m\ge1}\frac{a_m}{m}\right)
=\prod_{m\ge1}(1-p^m)^{-1}.
\tag{3}
$$

Consequently the complete finite Whittaker Gram kernel is

$$
\boxed{
K_{N,p}(X,Y)=
\left[\prod_{m\ge1}b_m^{-1}\right]
\exp\!\left[-\sum_{m\ge1}a_m m
\frac{\partial^2}{\partial X_m\partial Y_m}\right]K_N(X,Y).
}
\tag{4}
$$

Each paired derivative inserts $\operatorname{Tr}U^m\operatorname{Tr}U^{-m}/m$ in (1). For fixed $N$, the compact-torus integral and the convergent sum $\sum_m|a_m|/m$ justify the heat exponential, initially with finitely many external source coordinates. Thus (4) is an identity of complete kernels, not a truncation in $p$ or source degree.

The full stable Hall kernel is $K_\infty(X,Y)=\exp(\sum_mX_mY_m/m)$. Applying (4) gives

$$
K_{\infty,p}(X,Y)
=\exp\!\left(\sum_{m\ge1}\frac{b_mX_mY_m}{m}\right),
\tag{5}
$$

which is exactly the stable Whittaker power-sum norm. The product in (3) cancels the scalar factors produced by the heat evolution.

## The actual operator

Replace $X_m,Y_m$ in (4) by $X_m/\sqrt{b_m},Y_m/\sqrt{b_m}$. The result is the coherent kernel of the full operator $D_N$ in [the trace note, equation (3)](one-nome-whittaker-trace-31.md):

$$
D_NP_\lambda=
\begin{cases}
(p;p)_{\lambda_N}^{-1}P_\lambda,&\ell(\lambda)\le N,\\
0,&\ell(\lambda)>N.
\end{cases}
\tag{6}
$$

This identification includes the bottom-part norm factor. The scaled kernel is not merely the kernel of a length projection.

For clarity, normalizing the power-sum basis by the complex square roots of $z_\nu\prod_{m\in\nu}b_m$ makes the stable bilinear Gram matrix the identity. Normalizing instead by the positive square roots of $z_\nu\prod_{m\in\nu}|b_m|$ gives the positive Hilbert norm used in the trace estimate. The two bases differ by diagonal phases. The scaled symmetric Gram matrix in (4) is therefore unitarily similar to the matrix of $D_N$ in that positive norm; no additional norm loss is hidden in this identification.

The important structural feature is that the heat exponential lowers the source degree on both sides. Its output in one fixed degree receives contributions from arbitrarily high degrees of the Hall cutoff. The fact that $D_N=1$ below degree $N$ is thus a cancellation statement involving that entire cutoff.

## One-mode transform

Use the Bargmann coordinates $u=X_m/\sqrt m$ and $v=Y_m/\sqrt m$. For a parameter $z\ne1$, put $b=1-z$ and define

$$
(\mathscr W_zK)(u,v)
=\frac1b
\left[\exp\!\left(-\frac zb\partial_u\partial_v\right)K\right]
\left(\frac u{\sqrt b},\frac v{\sqrt b}\right).
\tag{7}
$$

Equation (4), followed by the norm scaling, is the product of these maps with $z=p^m$. For the coherent kernel $K_t(u,v)=e^{tuv}$, direct solution of the heat equation gives

$$
\boxed{
\mathscr W_zK_t
=\frac1{1-z+zt}
\exp\!\left(\frac{tuv}{1-z+zt}\right).
}
\tag{8}
$$

In particular $\mathscr W_zK_1=K_1$: the identity kernel is fixed. The maps also satisfy

$$
\mathscr W_z\mathscr W_w=\mathscr W_{z+w-zw},
\tag{9}
$$

where both sides are defined. The underlying multiplicative parameter is $1-z$. This is a Gaussian transform of operator kernels; it is not conjugation by a bounded invertible operator and does not preserve idempotence.

Let $E_M=|M\rangle\langle M|$ be the one-mode number projection. Extracting the coefficient of $t^M$ in (8) gives the exact finite formula

$$
\boxed{
\mathscr W_z(E_M)
=\sum_{n=0}^{M}
\binom Mn\frac{(-z)^{M-n}}{(1-z)^{M+1}}E_n.
}
\tag{10}
$$

Since $\|E_M\|=1$, this implies

$$
\boxed{
\|\mathscr W_z(E_M)\|
\ge\frac1{(M+1)|1-z|}
\left(\frac{1+|z|}{|1-z|}\right)^M.
}
\tag{11}
$$

The triangle inequality is strict, $|1-z|<1+|z|$, precisely when $z$ is outside the nonpositive real axis. Therefore the transform (7) is unbounded on bounded Fock operators for every such $z$. This includes the physical parameter $p$ and does not depend on proximity to the unit circle. It rules out a generic bounded-map proof starting only from $\|\Pi_N\|=1$.

For comparison, if $z=-r$ with $r\ge0$, let $a$ be the annihilation operator and $\mathsf n=a^\dagger a$. Then

$$
\mathscr W_{-r}(A)=\sum_{k\ge0}L_k A L_k^\dagger,
\qquad
L_k=\left[\frac{r^k}{(1+r)^{k+1}k!}\right]^{1/2}
(1+r)^{-\mathsf n/2}a^k.
\tag{12}
$$

The binomial generating function gives $\sum_kL_kL_k^\dagger=1$. Thus (12) is a unital completely positive contraction. The physical sequence $p^m$ does not lie in this contractive regime. Even a negative real $p$ has positive even powers, so one cannot infer a contraction of the complete product from its first mode.

## Source transfer and the convergence boundary

Let $H_h=h^{\mathsf n}$. Formula (10) and the binomial theorem give, for every $M$,

$$
\operatorname{Tr}\!\left(\mathscr W_z(E_M)H_h\right)
=\frac1{1-z}\left(\frac{h-z}{1-z}\right)^M.
\tag{13}
$$

Thus the adjoint source transform is the exact Möbius map

$$
\mathscr W_z^*(H_h)
=\frac1{1-z}H_{(h-z)/(1-z)}
\tag{14}
$$

on finite-degree inputs. In all modes, $z=p^m$ and $h=h_m$ turn $(h_m-p^m)/(1-p^m)$ into the original single-letter mode $f_m$. This recovers the full Haar source algebraically.

The domain of absolute trace rearrangement is different from $|h|<1$. For example, $\mathscr W_z(1)=1$ implies

$$
\operatorname{Tr}(\mathscr W_z(1)H_h)=\frac1{1-h}
\qquad (|h|<1),
$$

whereas termwise use of $1=\sum_{M\ge0}E_M$ in (13) requires

$$
\left|\frac{h-z}{1-z}\right|<1.
\tag{15}
$$

At the physical target $\theta=1.3$, $|h_1|=0.85049\ldots$, but $f_1=2.88577\ldots+6.48567\ldots i$ has modulus greater than seven. Consequently (14) cannot be used there to replace the contracting physical trace by an absolutely convergent Hall trace. The cancellation discarded by that rearrangement is exactly the unresolved issue.

The [source-contraction bound](one-nome-source-contraction-31.md) remains valid and useful. What is still required is a bound on the particular correlated input $\Pi_N$ after the complete product (7), or a direct source-weighted bound on that output. Neither the unboundedness statement (11) nor the failure of (15) proves growth of the physical $D_N$ or of the physical index.

Two companion results sharpen this distinction. The [complete operator-norm obstruction](one-nome-whittaker-norm-obstruction-32.md) proves that the actual unweighted $D_N$ has a positive quadratic rank rate in every positive diagonal power-sum norm. The [Hall-duality and regularized-kernel note](one-nome-whittaker-hall-duality-32.md) obtains an actual uniform degree bound when the regularization satisfies $r^m<\Re(1-p^m)/|1-p^m|$. At the target this absolute bound requires a degree base greater than $1.95508\ldots$, whereas source contraction permits only a base below $7/6$. It does prove convergence at the confined control $\theta=2$. The unresolved target is therefore the stronger degree-weighted estimate or a direct cancellation estimate for the complete physical trace.

## Author certificate

Run [the symbolic certificate](one-nome-wick-transfer-32.py) with

```sh
uv run --with sympy python research/n4-sym-index-dressed-entropy/work/one-nome-wick-transfer-32.py
```

The exact assertions check the heat equation behind (8), its scalar normalization, the composition law, the one-mode number-projection formula through degree eight, and the finite source trace. The all-degree formulas follow from the coefficient extraction and binomial identities displayed above. The certificate does not assert a bound on the actual Schur cutoff or a pressure asymptotic.
