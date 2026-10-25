# Cumulative Whittaker inverse bound

Date: 2026-10-25. Batch 43. The homogeneous finite Cauchy compression for the $q$-Whittaker reference has an explicit inverse bound in the physical coefficient Wiener norm. Its logarithmic cost is

$$
O\!\left(\frac{m^2}{\tau}
+m^2\log\left(1+\frac d{m^2}\right)+\sqrt d\right),
$$

uniformly through all complex fugacity phases. The associated projection and finite norm correction on the full stable symmetric-function space are controlled with $m^2/\tau^2$ in place of $m^2/\tau$. These estimates remove the quantitative inverse obstruction for this reference and retain every finite physical jet. They do not yet bound the complete normal-ordered self operator, so no improved original index entropy is claimed here.

The [entry](../ENTRY.md) was reread in full. The target and the operator obstruction are recorded in [batch 42](cumulative-macdonald-obstruction-42.md). The present proof changes the reference to Macdonald parameter $t_M=0$; it does not assert the same inverse bound for the earlier two-parameter reference. No numerical calculation is used. The new estimates await separate review.

## Reference and norm

Write $w=x_1$ and use the physical factorization

$$
A_k=\frac1{1-w^k},\qquad
B_k=\frac{(1-p^k)(1-q^k)}{(1-x_2^k)(1-x_3^k)},
\qquad \gamma_k=A_kB_k-1.
\tag{1}
$$

The physical $q$ in (1) still satisfies $pq=x_1x_2x_3$. The Macdonald parameters are $(q_M,t_M)=(w,0)$. Since $h(w)=2$, put

$$
Q=e^{-2\tau},\qquad
\mathcal P(Q)=\frac1{(Q;Q)_\infty},\qquad
L(\tau)=\log\mathcal P(Q)
\le\frac{\pi^2}{12\tau}.
\tag{2}
$$

For a matrix or rectangular operator series $F(w)=\sum_{r\ge0}F_rw^r$, define

$$
\|F\|_{\tau,\mathrm{op}}
=\sum_{r\ge0}\|F_r\|_{\mathrm{op}}Q^r.
\tag{3}
$$

The coefficient operators use the ordinary positive Hall inner product. This norm is submultiplicative and bounds the operator at every $|w|\le Q$. Thus an estimate in (3) controls coefficients and all complex phases, rather than only the positive real parameter.

Let $\Lambda_d$ be the homogeneous degree-$d$ symmetric-function space, and let $V_{m,d}$ have the Schur basis indexed by $|\lambda|=d$, $\ell(\lambda)\le m$. Set

$$
p_m(d)=\dim V_{m,d},\qquad
C_{m,d}=\binom{d+m^2-1}{d}.
\tag{4}
$$

Let $E_m:\Lambda_d\to V_{m,d}$ restrict Schur coordinates and let $E_m^*$ include them. Define

$$
\mathcal C_A\mathsf p_\lambda=A_\lambda\mathsf p_\lambda,
\qquad A_\lambda=\prod_k(1-w^k)^{-m_k(\lambda)},
\qquad \mathcal B_{m,d}=E_m\mathcal C_AE_m^*.
\tag{5}
$$

Here $m\ge1$ and $d\ge0$ are arbitrary integers. The main estimate is

$$
\boxed{
\|\mathcal B_{m,d}^{-1}\|_{\tau,\mathrm{op}}
\le p_m(d)C_{m,d}
\exp\bigl[(3m^2+2m)L(\tau)\bigr].
}
\tag{6}
$$

In particular, for $d>0$,

$$
\boxed{
\log\|\mathcal B_{m,d}^{-1}\|_{\tau,\mathrm{op}}
\le\frac{\pi^2(3m^2+2m)}{12\tau}
+\pi\sqrt{\frac{2d}{3}}
+m^2\left[1+\log\left(1+\frac d{m^2}\right)\right].
}
\tag{7}
$$

In degree zero the compression and its inverse are the identity.

## Branching bound for the basis matrix

Let $P_\lambda(X;w,0)$ be the monic $q$-Whittaker polynomial, and let $U=U_{m,d}(w)$ be its coefficient matrix in the Schur basis of $V_{m,d}$. The Gelfand–Tsetlin branching formula is the $t_M=0$ specialization of the Macdonald tableau formula; see [Borodin–Corwin, §3.1.2, equation (3.7)](https://arxiv.org/pdf/1111.4408#page=56). A horizontal-strip step from a row $\lambda$ of length $n$ to an interlacing row $\mu$ has weight

$$
\psi_{\lambda/\mu}(w)
=\prod_{i=1}^{n-1}
\begin{bmatrix}
\lambda_i-\lambda_{i+1}\\
\lambda_i-\mu_i
\end{bmatrix}_{w}.
\tag{8}
$$

Each Gaussian binomial has nonnegative coefficients and counts partitions inside a rectangle. It is therefore coefficientwise bounded by $\mathcal P(w)=(w;w)_\infty^{-1}$. Across a complete pattern with $m$ rows, there are $m(m-1)/2$ factors in (8). The number of patterns with top row $\lambda$ equals $s_\lambda(1^m)$.

For each coefficient in $w$, the Hall norm of the corresponding Schur-coordinate column is the $L^2(U(m))$ norm of that polynomial. This is bounded by its supremum on the unitary torus, which in turn is bounded by the sum of its monomial coefficients. Positivity in the branching formula consequently proves

$$
\sum_{r\ge0}Q^r
\|[w^r]P_\lambda(\,\cdot\,;w,0)\|_{L^2(U(m))}
\le e^{m(m-1)L/2}s_\lambda(1^m).
\tag{9}
$$

This does not assume positivity of the Schur transition coefficients. Summing column norms and applying Cauchy–Schwarz gives

$$
\|U\|_{\tau,\mathrm{op}}
\le e^{m(m-1)L/2}
\sum_{\substack{|\lambda|=d\\\ell(\lambda)\le m}}s_\lambda(1^m)
\le e^{m(m-1)L/2}\sqrt{p_m(d)C_{m,d}}.
\tag{10}
$$

The last identity uses the Schur Cauchy formula
$\sum_{|\lambda|=d}s_\lambda(1^m)^2=C_{m,d}$.
It keeps the degree dependence at the scale $m^2\log(1+d/m^2)$ rather than $d/\tau$.

## Finite Gram identity and inverse

Pad $\lambda$ to length $m$, set $\lambda_{m+1}=0$, and write $\delta_i=\lambda_i-\lambda_{i+1}$. The stable norm, finite correction, and normalized finite norm simplify to

$$
\begin{aligned}
n_\lambda&=\prod_{i=1}^m(w;w)_{\delta_i},\\
D_{m,\lambda}&=(w;w)_{\lambda_m}^{-1},\\
h_\lambda=n_\lambda D_{m,\lambda}
&=\prod_{i=1}^{m-1}(w;w)_{\delta_i}.
\end{aligned}
\tag{11}
$$

The reference weight and its integral are

$$
W_A(U)=\exp\left[-\sum_{k\ge1}
\frac{w^k}{k(1-w^k)}|\operatorname{Tr}U^k|^2\right],
\qquad Z_m=(w;w)_\infty.
\tag{12}
$$

These formulas follow directly by setting $t_M=0$ in the finite Macdonald norm identities in [the preceding operator note](cumulative-macdonald-obstruction-42.md#reference-factor-and-finite-norm). Let $G=G_{m,d}(w)$ be the Gram matrix of (12) on the degree-$d$ Schur characters. Orthogonality gives the exact identity

$$
U^{\mathsf T}GU=Z_m\operatorname{diag}(h_\lambda),
\qquad
U^{-1}=Z_m^{-1}\operatorname{diag}(h_\lambda^{-1})
U^{\mathsf T}G.
\tag{13}
$$

The transpose in (13) is bilinear, not a Hermitian adjoint. Taking the coefficient norm remains valid at arbitrary complex phases.

There are uniform coefficientwise positive majorants

$$
|Z_m^{-1}|\preceq\mathcal P(w),\qquad
|\operatorname{diag}(h_\lambda^{-1})|
\preceq\mathcal P(w)^{m-1},\qquad
|\operatorname{diag}(n_\lambda)|
\preceq\mathcal P(w)^m.
\tag{14}
$$

For the middle formula, extend each finite reciprocal Pochhammer to the infinite one. For the last formula, replace every factor $1-w^j$ by $1+w^j$, then majorize $1+w^j$ by $(1-w^j)^{-1}$. Because the same positive series bounds every diagonal entry coefficientwise, (14) bounds the operator coefficient norm without a dimension factor.

Likewise, $|\operatorname{Tr}U^k|\le m$ and the exponential series in (12) give

$$
\|G\|_{\tau,\mathrm{op}}
\le\exp\left[m^2\sum_{k\ge1}\frac{Q^k}{k(1-Q^k)}\right]
=e^{m^2L}.
\tag{15}
$$

One can read (15) as compression of multiplication by each reference-weight coefficient on $L^2(U(m))$; its operator norm is bounded by that coefficient's supremum. It does not require a positive reference weight at complex $w$.

Equations (10), (13)–(15) prove

$$
\boxed{
\|U^{-1}\|_{\tau,\mathrm{op}}
\le e^{(m^2+m)L}\|U\|_{\tau,\mathrm{op}}
\le e^{(3m^2+m)L/2}\sqrt{p_m(d)C_{m,d}}.
}
\tag{16}
$$

Finally, the finite Cauchy identity is

$$
\mathcal B_{m,d}=U\operatorname{diag}(n_\lambda^{-1})U^{\mathsf T},
\qquad
\mathcal B_{m,d}^{-1}
=U^{-\mathsf T}\operatorname{diag}(n_\lambda)U^{-1}.
\tag{17}
$$

Combining (14), (16), and (17) proves (6). Notice also that $U$ is unitriangular with polynomial $w$ entries by (8). Its inverse, $n_\lambda$, and hence $\mathcal B_{m,d}^{-1}$ are finite polynomials in $w$. There is no analytic inverse tail to reconstruct.

For the simpler bound (7), use

$$
\log p_m(d)\le\pi\sqrt{2d/3},\qquad
\log C_{m,d}
\le d\log\left(1+\frac{m^2}{d}\right)
+m^2\log\left(1+\frac d{m^2}\right).
\tag{18}
$$

The first follows from the partition product and a one-variable Cauchy bound. For the second, bound the degree-$d$ coefficient of $(1-r)^{-m^2}$ at $r=d/(d+m^2)$. The inequality $d\log(1+m^2/d)\le m^2$ then proves (7).

## Finite correction in fixed coordinates

On $V_{m,d}$, let

$$
D_{m,d}^{\rm fin,\pm}
=U\operatorname{diag}(D_{m,\lambda}^{\pm1})U^{-1}.
$$

Both diagonal series have the coefficientwise majorant $\mathcal P(w)$. The same proof therefore gives

$$
\boxed{
\|D_{m,d}^{\rm fin,\pm}\|_{\tau,\mathrm{op}}
\le p_m(d)C_{m,d}e^{(2m^2+1)L}.
}
\tag{19}
$$

Thus the finite correction is controlled in the fixed Schur norm, not only by its eigenvalues in the parameter-dependent Macdonald basis.

## Lift to the stable space

The full stable projection requires the rectangular lift
$\mathcal L_{m,d}(w)=\mathcal C_A(w)E_m^*$.
Write $\mathcal C_A(w)=\sum_{r\ge0}C_rw^r$. In the orthonormal power-sum basis, the $C_r$ are commuting positive semidefinite diagonal operators. Set $Q_*=e^{-\tau}$, so $Q/Q_*=e^{-\tau}$. Cauchy–Schwarz gives

$$
\begin{aligned}
\|\mathcal L_{m,d}\|_{\tau,\mathrm{op}}
&\le\sum_{r\ge0}Q^r
\sqrt{\operatorname{Tr}(E_mC_r^2E_m^*)}\\
&\le\frac{
\sqrt{\operatorname{Tr}(E_m\mathcal C_A(Q_*)^2E_m^*)}}
{\sqrt{1-e^{-2\tau}}}.
\end{aligned}
\tag{20}
$$

The last step uses positivity of every cross trace
$\operatorname{Tr}(E_mC_rC_sE_m^*)$.
The compressed operator inside the trace has Cauchy modes

$$
(1-e^{-k\tau})^{-2}
\le1+\frac2{k\tau}+\frac1{k^2\tau^2}.
$$

The homogeneous kernel estimate, followed by a trace bound by $p_m(d)$ times the operator norm, yields

$$
\boxed{
\log\|\mathcal L_{m,d}\|_{\tau,\mathrm{op}}
\le R_{m,d}(\tau),
}
\tag{21}
$$

where

$$
\begin{aligned}
R_{m,d}(\tau)
={}&\frac{m^2\zeta(3)}{2\tau^2}
+\frac{m^2\zeta(2)}\tau
+\frac12\log p_m(d)
+\frac12F_m(d)
-\frac12\log(1-e^{-2\tau}),\\
F_m(d)
={}&d\log(1+m^2/d)+m^2\log(1+d/m^2),
\qquad F_m(0)=0.
\end{aligned}
\tag{22}
$$

No physical radius is changed in the result: $Q_*$ is only an auxiliary radius in the Cauchy–Schwarz estimate of the original $Q$-weighted coefficient norm.

The exact projection is

$$
\Pi_m^A=\mathcal L_{m,d}\mathcal B_{m,d}^{-1}E_m.
\tag{23}
$$

Let $\mathcal D_m^{(+)}$ and $\mathcal D_m^{(-)}$ act on $P_\lambda$ by $D_{m,\lambda}$ and $D_{m,\lambda}^{-1}$ for $\ell(\lambda)\le m$, and by zero otherwise. These are not inverse operators on the whole stable space. They satisfy

$$
\mathcal D_m^{(\pm)}
=\mathcal L_{m,d}\mathcal B_{m,d}^{-1}
D_{m,d}^{\rm fin,\pm}E_m.
\tag{24}
$$

Consequently,

$$
\begin{aligned}
\log\|\Pi_m^A\|_{\tau,\mathrm{op}}
&\le R_{m,d}+(3m^2+2m)L+\log(p_m(d)C_{m,d}),\\
\log\|\mathcal D_m^{(\pm)}\|_{\tau,\mathrm{op}}
&\le R_{m,d}+(5m^2+2m+1)L
+2\log(p_m(d)C_{m,d}).
\end{aligned}
\tag{25}
$$

For $0<\tau\le1$, these bounds have the scale

$$
O\!\left(\frac{m^2}{\tau^2}
+m^2\log\left(1+\frac d{m^2}\right)+\sqrt d\right),
\tag{26}
$$

with absolute constants. This is a bound on the oblique realization in a fixed positive Hilbert norm, including the length projection.

## Physical cutoff and remaining estimate

Every operator in this note has nonnegative physical grading in its $w$ expansion. Truncating at physical height $H$, equivalently at $w$ degree $\lfloor H/2\rfloor$, cannot increase any norm in (3). Thus the estimates apply directly to finite physical jets. Combining homogeneous blocks through $d\le D$ adds at most a factor $D+1$ by the triangle inequality, which contributes only $\log(D+1)$ to the logarithmic bound.

In particular, when $m=O(aN)$ and $d=O(aN^2)$, the finite compression inverse has rank-normalized cost

$$
O\!\left(\frac{a^2}{\tau}
+a^2\log(1+a^{-1})\right)+o_N(1),
$$

and the full stable correction has the same statement with $a^2/\tau^2$. The rank limit is taken at fixed positive $a,\tau$. This avoids a degree-over-$\tau$ loss and is compatible with the charge-dependent sector cutoff of [batch 41](cumulative-fredholm-upper-41.md).

The remaining self operator still has the exact form

$$
\mathcal W_{m,b}
=\sum_{\mathbf n}\frac{(-b)^{\mathbf n}}{\mathbf n!}
\partial_{\mathsf p}^{\mathbf n}
\mathcal D_m^{(+)}M_{\mathsf p^{\mathbf n}},
\qquad b_k=B_k-1,
\tag{27}
$$

placed between the two cross kernels and rectangular shifts. Equation (25) controls its finite correction, but taking absolute values of the terms in (27) can still discard the cancellation that makes the identity case explicitly resumable. This note proves the inverse and conditioning bounds needed to address that operator; it does not replace the complete shifted contraction by a positive measure or establish a new bound for the original signed index coefficients.
