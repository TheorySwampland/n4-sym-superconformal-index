# Dual Fredholm representation and mark radius

Date: 2026-10-25. Batch 41. The exploration entry was reread in full. The unequal-rank dual insertion gives an exact beta transform of a dual Fredholm coefficient series. A finite-order differential operator in the mark inverts that transform. Both series have exactly the same Taylor radius, so the transform cannot regularize a zero-radius series. A pure-vector benchmark shows that the finite-rank insertion can cancel every nonconstant coefficient even when every uninserted dual sector is nonzero. These statements identify the signed quantity required for either a positive-radius theorem or a physical zero-radius theorem; neither theorem is proved here.

## Averaged inserted coefficient

Use the complete geometrically decaying source $f$, $C(f)=\prod_k(1-f_k)$, the reciprocal letter

$$
f_k^!=\frac{f_k}{f_k-1},\qquad \gamma_k(f^!)=-f_k,
$$

and the exact nested-contour construction in [the dual-insertion note](marked-unequal-rank-dual-insertion-41.md). In particular, for $Z=RU$ with $U\in U(N)$,

$$
A_k(Z)=(f_k-2)P_{-k}(Z),\qquad B_k(Z)=f_kP_k(Z),
$$

$$
W_f(U)=\exp\sum_{k\ge1}\frac{f_k}{k}|\operatorname{Tr}U^k|^2.
$$

Define the signed background average

$$
b_{N,r}(f)
=\int_{U(N)}W_f(U)
\mathfrak G_{N,r}[f^!;A(RU),B(RU)]\,dU.
\tag{1}
$$

This notation is local to this note; it is not the boundary-flux coefficient of batch 39. The exact identity is

$$
\boxed{
b_{N,r}(f)=\binom{N+r}{N}\frac{a_{N,r}(f)}{C(f)}.
}
\tag{2}
$$

Each coefficient in (1) is an ordinary convergent finite-dimensional contour integral retaining the complete source. The outer measure is a complex weight, not a probability measure. Taking its modulus before estimating the inserted sector would lose another possible cancellation.

## Dual Gaussian determinant at each fixed coefficient

There is a standard Gaussian realization of the inserted equal-rank contour. It requires no infinite marked-order interchange. Let $\xi_k$ be independent standard circular complex Gaussians and put

$$
v_{+,k}=\sqrt{-f_k/k}\,\xi_k-\frac{A_k(Z)}k,
\qquad
v_{-,k}=\sqrt{-f_k/k}\,\overline{\xi_k}+\frac{B_k(Z)}k.
\tag{3}
$$

Use the same square-root branch in the two random coefficients. Form $V_+(z)=\sum_kv_{+,k}z^k$, $V_-(z)=\sum_kv_{-,k}z^{-k}$ and the Borodin–Okounkov kernel with

$$
b(z)=e^{V_-(z)-V_+(z)},\qquad c(z)=b(z)^{-1},
\qquad \mathcal K_N=Q_NH(b)H(\widetilde c)Q_N.
\tag{4}
$$

This fixes the signs of the mean fields in (3). The contour vertex in its $r$-th minor is

$$
\exp\sum_k\left[-v_{+,k}Q_k+v_{-,k}Q_{-k}\right],
\qquad Q_k=P_k(X)-P_k(Y).
$$

Gaussian contraction consequently gives

$$
\mathbb E_\xi
\exp\sum_k\left[-v_{+,k}Q_k+v_{-,k}Q_{-k}\right]
=\exp\sum_k\frac{f_kQ_kQ_{-k}+A_kQ_k+B_kQ_{-k}}k,
\tag{5}
$$

which is precisely the inserted contour source.

For this pointwise realization, choose the inner radius also larger than $\sqrt\sigma$, where $f_k=O(\sigma^k)$. Thus

$$
\max(\sqrt\sigma,\sigma R)<\rho<1<R<\sigma^{-1/2}
\tag{6}
$$

is sufficient after taking $R$ close enough to one. The physical choices $R=101/100$, $\rho=97/100$, and $\sigma=e^{-13/170}$ satisfy these conditions. The random fields are almost surely analytic on an annulus containing both contours. The kernel (4) is trace class, and its sample Fredholm determinant is entire in its mark.

At every fixed $r$, the contour vertex is at most exponential in a summable linear combination of $|\xi_k|$, with coefficients proportional to $r$. Its Gaussian integral is finite, uniformly over the compact background group. Hence fixed-coefficient Gaussian and contour integration is legitimate and

$$
\boxed{
b_{N,r}(f)
=\int_{U(N)}W_f(U)
\mathbb E_\xi\,[v^r]\det(I-v\mathcal K_N(\xi;RU))\,dU.
}
\tag{7}
$$

The construction uses covariance $-f$, not the original covariance $f/(1-f)$. The deterministic means carry the rank imbalance. Equation (7) does not assert integrability of the entire random determinant on any nonzero mark disk.

## Beta transform and inverse derivative

Write the coefficient series

$$
\mathcal A_N(u)=\sum_{r\ge0}a_{N,r}u^r,
\qquad
\mathcal B_N(u)=\sum_{r\ge0}b_{N,r}u^r.
$$

For $N\ge1$, the elementary beta moment is

$$
N\int_0^1t^r(1-t)^{N-1}\,dt
=\binom{N+r}{N}^{-1}.
$$

Together with (2), it gives

$$
\boxed{
\mathcal A_N(u)
=C(f)N\int_0^1(1-t)^{N-1}\mathcal B_N(tu)\,dt,
}
\tag{8}
$$

$$
\boxed{
\mathcal B_N(u)
=\frac1{C(f)N!}\frac{d^N}{du^N}
\left[u^N\mathcal A_N(u)\right].
}
\tag{9}
$$

Equations (8)–(9) always hold coefficientwise, or exactly after the same finite Taylor truncation in $u$ on both sides. On the physical one-nome curve they also hold as locally finite formal series in $p$, since $a_{N,r}=O(p^{r^2+17Nr})$ and $C(f(p))$ has nonzero constant term. At $N=0$ their replacement is simply $\mathcal A_0=C\mathcal B_0$.

If either mark series has positive convergence radius, the corresponding ordinary analytic identities hold inside that disk. A sufficient condition for representing $\mathcal B_N$ there by the expectation of the intact determinant in (7) is a locally uniform integrable bound for that determinant over the Gaussian field and background group. That condition is not supplied by fixed-coefficient integrability.

## Exact equality of mark radii

For every fixed $N$, $\binom{N+r}{N}^{1/r}\to1$. Therefore (2) immediately proves

$$
\boxed{
\limsup_{r\to\infty}|b_{N,r}|^{1/r}
=\limsup_{r\to\infty}|a_{N,r}|^{1/r}.
}
\tag{10}
$$

The equality includes zero and infinity. Thus the two coefficient series have exactly the same mark radius. The beta average is only a polynomial damping in the coefficient order; it cannot turn zero radius into positive radius.

This supplies equivalent signed targets for the two possible outcomes. A locally uniform exponential bound on the averaged inserted coefficients $b_{N,r}$ gives positive radius. A lower bound along an unbounded subsequence such as

$$
|b_{N,r}|\ge e^{cr^2-O(r\log r)},\qquad c>0,
\tag{11}
$$

would prove zero radius at that source. The lower bound must concern the complex average (1), not the supremum or absolute envelope of its integrand.

The reciprocal first mode does not decide between these outcomes. Algebraically,

$$
\Re f_1^!-1
=\frac{\Re f_1-1}{|f_1-1|^2}.
\tag{12}
$$

At the physical point, $f_1^!=p_*-\delta_1=1.0413365259\ldots-0.1421669507\ldots i$, so it remains in $\Re f_1^!>1$. This explains why a positive dual norm can have a growing quadratic pressure, but it supplies no lower bound of the form (11). In particular, the post-contraction Bessel obstruction in [batch 40](marked-complementary-sector-40.md) concerns a different positive functional.

## An exact cancellation benchmark

The need to retain the insertion and the background average is substantive. Take the complete pure-vector source

$$
f_k^{\rm pv}=-\frac{p^k}{1-p^k},\qquad 0<p<1.
$$

Its reciprocal source is the ordinary one-scalar letter $(f^{\rm pv})_k^!=p^k$. For every $N\ge1$, the exact pure-vector result is

$$
a_{N,0}(f^{\rm pv})=1,\qquad
a_{N,r}(f^{\rm pv})=0\quad(r\ge1).
\tag{13}
$$

Consequently every nonconstant background-averaged inserted coefficient in (1) vanishes.

By contrast, the uninserted dual sectors are all nonzero. For the one-scalar source $f_k=p^k$, Schur orthogonality gives the marked coefficients directly from the Durfee rectangle:

$$
a_{N,j}^{\rm scalar}
=(p;p)_\infty
\frac{p^{j(N+j)}}{(p;p)_j(p;p)_{N+j}}>0.
\tag{14}
$$

The quadratic factor makes its mark series entire. Thus its binomial transform is an ordinary convergent identity,

$$
G_N^{(r)}[p^k]
=(-1)^r\sum_{j\ge r}\binom jr a_{N,j}^{\rm scalar},
\qquad (-1)^rG_N^{(r)}[p^k]>0.
\tag{15}
$$

The finite-rank insertion and its outer integral therefore annihilate a family whose every uninserted member is nonzero. Its pointwise cost $e^{O(Nr)}$ cannot be used to infer preservation of a signed large-$r$ free energy. This benchmark does not determine the physical source's behavior, but it rules out that inference as a general argument.

## Finite formal sum rule

There is also a finite expression for the coefficientwise continuation of one weighted marked sum. Using the formal change of mark $\mathcal A_N(u)=\sum_{m\ge0}G_N^{(m)}(1-u)^m$ and applying (9) at $u=1$ gives

$$
\boxed{
\sum_{r\ge0}\binom{N+r}{N}a_{N,r}
=\sum_{k=0}^{N}(-1)^k\binom Nk G_N^{(k)},
\qquad G_N^{(0)}=1.
}
\tag{16}
$$

On the one-nome curve, (16) is an exact locally finite identity in each nome Taylor degree. Its right side has a well-defined physical value because it is a finite sum of complete sectors. This provides a coefficientwise analytic continuation of the left side, not proof that the infinite numerical sum on the left converges at the physical point. The distinction remains necessary if its mark radius is zero.

The dual transform thus preserves both possibilities rather than forcing entire analyticity. Establishing the signed growth or decay of the averaged inserted coefficients in (1), or of an equivalent complete dual determinant before a positive norm is taken, remains the decisive step. The finite-jet route is unaffected by this unresolved choice.
