# Nonstationary columns and a smaller center tail

Date: 2026-10-22. The pure finite-strip Gaussian–vector determinant has an explicit singular-value bound once the real center parameter satisfies \(|\xi|>K\). Only a subset of its columns needs to be nonstationary. Their exact endpoint-ray representation admits low-rank approximations with geometric error, and their exterior volume controls the full determinant. This gives a negative quadratic rate for the complete tail \(|\xi|\geq(1+\eta)K\), for every fixed \(\eta>0\), and an exponentially small tail already beyond \(K+c\sqrt K\) for \(c>2\). The deduction awaits independent review.

The object is the pure backbone of [the finite-strip Fresnel determinant](finite-beta-full-strip-fresnel-endpoint.md), with its entire center chirp retained. The previous [endpoint-ray tail estimate](finite-beta-center-tail-sector.md) controls \(|\xi|\geq3K\). The new estimate fills the interval between that tail and a neighborhood of \(|\xi|=K\). It does not settle the remaining region \(\sqrt K\ll|\xi|<K\), nor transfer the result to an averaged full physical source.

## Finite matrix and column norm

Let \(K\geq2\) and, for real \(\xi\), define

$$
m_n(\xi)=\int_{-1}^1e^{i\pi Ku^2+2\pi i(n+\xi)u}\,du,
\qquad
M_K(\xi)=[m_{j-k}(\xi)]_{j,k=0}^{K-1}.
\tag{1}
$$

Put \(D_K(\xi)=\det M_K(\xi)\) and \(E_K(\xi)=e^{i\pi\xi^2}D_K(\xi)\). The complete center integral is

$$
\mathcal Z_K=e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi.
\tag{2}
$$

Since \(M_K(-\xi)=M_K(\xi)^{\mathsf T}\), it suffices to bound positive \(\xi\). On the real axis \(|E_K|=|D_K|\).

The exact periodized one-body function is

$$
f_\xi(q)=e^{i\pi Kq^2+2\pi i\xi q}
\left[1+(-1)^K e^{-2\pi i(Kq+\xi)}\right],\qquad 0\leq q\leq1.
\tag{3}
$$

Its integer Fourier coefficients are the moments in (1), up to the immaterial Fourier-sign convention. The cross term integrates to zero because \(K\) is a nonzero integer. Parseval therefore gives

$$
\boxed{\sum_{n\in\mathbb Z}|m_n(\xi)|^2=2.}
\tag{4}
$$

Every column of \(M_K(\xi)\) consequently has Euclidean norm at most \(\sqrt2\). This uniform bound retains both finite angular endpoints.

## A nonstationary column block

Write

$$
d=\xi-K>0,
\tag{5}
$$

and choose an integer \(1\leq r\leq K\) with \(r-1<d\). Let \(V_{K,r}(\xi)\) be the first \(r\) columns of \(M_K(\xi)\), with column indices \(k=0,\ldots,r-1\). For every entry in this block,

$$
\xi+j-k-K=d+j-k>0.
\tag{6}
$$

Thus each of these moment contours has the convergent upward endpoint-ray deformation, even though moments in other columns may still have a stationary point. The exact representation is

$$
\begin{aligned}
(V_{K,r})_{jk}
&=\int_0^\infty b_\xi(y)
e^{-2\pi(d+j)y}e^{2\pi ky}\,dy,\\
b_\xi(y)
&=i(-1)^K e^{-i\pi Ky^2}
\left[e^{-2\pi i\xi}-e^{2\pi i\xi-4\pi Ky}\right],
\qquad |b_\xi(y)|\leq2.
\end{aligned}
\tag{7}
$$

Both endpoint populations remain in the same coefficient \(b_\xi\). In particular, (7) makes no replacement by a completed Gaussian or a single endpoint contribution.

Expand only \(e^{2\pi ky}\). Define

$$
a_{j\ell}=\int_0^\infty b_\xi(y)e^{-2\pi(d+j)y}
\frac{(2\pi y)^\ell}{\ell!}\,dy.
\tag{8}
$$

The elementary Laplace integral yields

$$
|a_{j\ell}|\leq\frac1{\pi(d+j)^{\ell+1}}.
\tag{9}
$$

For \(n\geq0\), let \(A_n\) be the matrix with entries
\(\sum_{\ell=0}^{n-1}a_{j\ell}k^\ell\), with \(A_0=0\). It has rank at most \(n\). Set

$$
\rho=\frac{r-1}{d}<1,\qquad
B_{K,r}(d)=\frac{\sqrt{r\sum_{j=0}^{K-1}(d+j)^{-2}}}{\pi(1-\rho)}.
\tag{10}
$$

Summing the coefficient bound (9) gives the entrywise remainder

$$
|(V_{K,r}-A_n)_{jk}|
\leq\frac{\rho^n}{\pi(1-\rho)(d+j)}.
\tag{11}
$$

Therefore

$$
\boxed{\|V_{K,r}-A_n\|_{\rm F}\leq B_{K,r}(d)\rho^n.}
\tag{12}
$$

When \(r=1\), the expressions with \(\rho=0\) have their usual limiting interpretation; in particular the zeroth power is one. No approximation of the oscillatory factor in \(b_\xi\) was made.

## Singular value and determinant estimate

The rank-\(n\) approximation inequality, followed by (12), gives

$$
\boxed{
\sigma_{n+1}(V_{K,r})\leq B_{K,r}(d)\rho^n,
\qquad 0\leq n<r.
}
\tag{13}
$$

For example, this follows by restricting to the nullspace of a rank-\(n\) approximation and applying the singular-value min–max principle. The exterior volume of the first \(r\) columns is thus at most
\(B_{K,r}(d)^r\rho^{r(r-1)/2}\). Wedge these columns with the remaining \(K-r\) columns, each of norm at most \(\sqrt2\) by (4). This proves the finite-rank bound

$$
\boxed{
|D_K(\xi)|
\leq2^{(K-r)/2}B_{K,r}(d)^r\rho^{r(r-1)/2},
\quad d=|\xi|-K>r-1.
}
\tag{14}
$$

This is a bound on the complete determinant, not on selected entries or an unsigned surrogate for the original core integral.

For a particularly simple choice, assume \(2\leq d\leq2K\) and set \(r=\lfloor d/2\rfloor\). Then \(\rho\leq1/2\), and

$$
\sum_{j=0}^{K-1}(d+j)^{-2}\leq d^{-2}+d^{-1},\qquad
B_{K,r}(d)\leq\frac2\pi.
\tag{15}
$$

Consequently,

$$
\boxed{
|E_K(\xi)|=|D_K(\xi)|
\leq2^{(K-r^2)/2}(2/\pi)^r
\leq2^{(K-r^2)/2},
\qquad r=\left\lfloor\frac{|\xi|-K}{2}\right\rfloor.
}
\tag{16}
$$

The quadratic loss in \(r\) comes from the product of geometrically decreasing singular values. A bound on the norm of a single column would not give it.

## Complete center tail from a smaller cutoff

Let \(K+2\leq R\leq3K\), choose \(1\leq r\leq K\) with \(r-1<R-K\), and put \(d_R=R-K\), \(\rho_R=(r-1)/d_R\). For fixed \(r\), both \(\rho\) and \(B_{K,r}(d)\) decrease as \(d\) increases. Thus (14) bounds the entire interval \(R\leq|\xi|\leq3K\) by its value at \(R\).

Retain the explicit far-tail quantity from the previous endpoint-ray note:

$$
T_K^{\rm far}
=\frac{2^{K+1}G_K}{(2\pi)^K(K^2-1)}(K+1)^{1-K^2},
\qquad G_K=\prod_{j=0}^{K-1}(j!)^2.
\tag{17}
$$

Its proof bounds the integral of the absolute value, so it also bounds the absolute tail here. Combining the two estimates gives

$$
\boxed{
\int_{|\xi|\geq R}|E_K(\xi)|\,d\xi
\leq2(3K-R)\,2^{(K-r)/2}
B_{K,r}(d_R)^r\rho_R^{r(r-1)/2}
+T_K^{\rm far}.
}
\tag{18}
$$

For \(r=\lfloor(R-K)/2\rfloor\), a simpler version is

$$
\boxed{
\int_{|\xi|\geq R}|E_K(\xi)|\,d\xi
\leq2(3K-R)\,2^{(K-r^2)/2}(2/\pi)^r
+T_K^{\rm far}.
}
\tag{19}
$$

In particular, for every fixed \(c>2\),

$$
\boxed{
\int_{|\xi|\geq K+c\sqrt K}|E_K(\xi)|\,d\xi
\leq
\exp\left[-\frac{\log2}{8}(c^2-4)K+O_c(\sqrt K+\log K)\right].
}
\tag{20}
$$

More generally, when \(\sqrt K\ll d_K\leq K\), the cutoff \(R=K+d_K\) gives
\(\log\int_{|\xi|\geq R}|E_K|\leq-(\log2)d_K^2/8+O(K+d_K+\log K)\).

For a fixed macroscopic excess \(R=(1+\eta)K\), \(0<\eta\leq1\), the general bound is slightly sharper. Choose \(r=\lfloor\vartheta\eta K\rfloor\) with fixed \(0<\vartheta<1\). Then \(B_{K,r}(\eta K)=O_\vartheta(1)\), and the leading quadratic exponent in (18) is
\(\tfrac12\vartheta^2\eta^2\log\vartheta\). It is minimized at \(\vartheta=e^{-1/2}\). Hence

$$
\boxed{
\int_{|\xi|\geq(1+\eta)K}|E_K(\xi)|\,d\xi
\leq\exp\left[-\frac{\eta^2}{4e}K^2+O_\eta(K+\log K)\right],
\qquad 0<\eta\leq1.
}
\tag{21}
$$

The far-tail exponent \(-3K^2/2+O(K\log K)\) is strictly stronger than the exponent in (21), so it does not weaken this conclusion. These absolute estimates also bound the signed center-tail contribution in (2).

## Remaining central region

The method uses actual nonstationarity of whole columns. It gives no such block when \(|\xi|<K\). Accordingly, (18)–(21) isolate a smaller finite center problem but do not show that the dominant region has width \(O(\sqrt K)\) around zero. The region between that scale and \(|\xi|=K\) still requires a separate signed or singular-value argument.

No one-body auxiliary field has been inserted in (7). A full-source extension would need a controlled endpoint-ray representation or an alternative low-rank approximation for that actual field, including its source average. The pure-backbone estimate above does not supply that extension by itself.
