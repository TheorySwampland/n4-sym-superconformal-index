# Full source in an accretive parameter domain

Date: 2026-10-20. The complete original-node Schur source matrix admits a rank-independent bound on every equal-radius parameter bidisk of radius less than \(1/\sqrt2\), with an explicit source-degree base. The proof controls both full source alphabets by Gaussian domination of the Haar pairing. After coefficient majorization and restoration of the inverse Cauchy factor, it gives the completed numerator a universal base \(8\) whenever both parameter radii are strictly below \(\sqrt{5/12}\). This is a restricted-domain full-matrix result. It does not establish the bound on arbitrary strict parameter bidisks or estimate the full coupled Hall recursion there. The derivation below awaits independent review.

## Source and statement

Use the original source of [the row-source note](ward-node-row-source.md):

\[
P_N(F,G;q,u)
=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}+(1-u)FZ+(1-q)GZ^{-1}
\right],
\qquad
\Phi_N=\operatorname{Exp}[-FG]P_N.
\tag{1}
\]

Let \(P_{N,r}\) and \(\Phi_{N,r}\) be their degree-\((r,r)\) coefficient matrices in the orthonormal Schur basis. Write

\[
\overline T(Q,U)_{\alpha\beta}
=\sum_{a,b\ge0}|[q^au^b]T_{\alpha\beta}|Q^aU^b.
\tag{2}
\]

For \(0\le s<1/\sqrt2\), define

\[
\begin{aligned}
\kappa(s)&=
\begin{cases}
(1-s)^2,&0\le s\le\tfrac12,\\
\tfrac12-s^2,&\tfrac12\le s<1/\sqrt2,
\end{cases}\\
K(s)&=
\begin{cases}
\dfrac{1+s}{1-s},&0\le s\le\tfrac12,\\[1mm]
\dfrac{2(1-s^2)}{1-2s^2},&\tfrac12\le s<1/\sqrt2,
\end{cases}\\
Z(s)&=\prod_{m\ge1}\kappa(s^m)^{-1}.
\end{aligned}
\tag{3}
\]

The product is finite: all sufficiently large \(m\) use \(\kappa(s^m)=(1-s^m)^2\).

The signed matrix satisfies

\[
\boxed{
\|P_{N,r}(q,u)\|_{\mathrm{op}}
\le Z(s)K(s)^r,
\qquad |q|,|u|\le s,
\quad N,r\ge0.
}
\tag{4}
\]

Consequently, for \(0\le Q,U<s<1/\sqrt2\), put
\[
A_s(Q,U)=\frac{Z(s)}{(1-Q/s)(1-U/s)}.
\]
Then

\[
\boxed{
\begin{aligned}
\|\overline P_{N,r}(Q,U)\|_{\mathrm{op}}
&\le A_s(Q,U)\,p(r)K(s)^r,\\
\|\overline\Phi_{N,r}(Q,U)\|_{\mathrm{op}}
&\le A_s(Q,U)\,p(r)(1+K(s))^r.
\end{aligned}
}
\tag{5}
\]

Here \(p(r)\) is the partition number, with \(p(0)=1\). Every source shape is included, and the prefactor is independent of \(N\).

## Haar-to-Hall domination

Let \(f\) be a homogeneous symmetric function. Schur orthogonality gives
\[
\mathbb E_{U(N)}|f(Z)|^2
=\sum_{\ell(\lambda)\le N}|[s_\lambda]f|^2
\le\|f\|_{\mathrm{Hall}}^2.
\tag{6}
\]
The same inequality applies to any product \(p_\nu f\).

Suppose \(0\le d_m<1\) and \(\sum_m d_m<\infty\). Expanding the nonnegative weight and applying (6) term by term gives
\[
\begin{aligned}
&\mathbb E_{U(N)}
\exp\!\left(\sum_{m\ge1}\frac{d_m}{m}|p_m(Z)|^2\right)
|f[AZ]|^2\\
&\qquad\le
\mathbb E_{\mathrm{Gauss}}
\exp\!\left(\sum_{m\ge1}\frac{d_m}{m}|p_m|^2\right)
|f[Ap]|^2.
\end{aligned}
\tag{7}
\]
The Gaussian variables \(p_m\) are independent centered complex Gaussians with variance \(m\); their polynomial norm is the Hall norm. An alphabet multiplier \(A\) in (7) means a diagonal substitution \(p_m\mapsto A_mp_m\).

Writing \(f=\sum_{\nu\vdash r}f_\nu p_\nu\), the right side of (7) is exactly
\[
\left(\prod_{m\ge1}(1-d_m)^{-1}\right)
\sum_{\nu\vdash r}|f_\nu|^2z_\nu
\prod_{m\ge1}
\left(\frac{|A_m|^2}{1-d_m}\right)^{m_m(\nu)}.
\tag{8}
\]
One may first use finitely many modes in (7), apply ordinary Gaussian integration, and pass to the limit by monotone convergence. In the application below, both the coefficient product and the finite-\(N\) weight converge.

## Scalar accretivity

For \(|a|,|b|\le v<1/\sqrt2\), minimization over the two disks gives
\[
\Re[(1-a)(1-b)]\ge\kappa(v)>0.
\tag{9}
\]
For completeness, set \(t=|1-b|\), so \(1-v\le t\le1+v\). Minimizing over \(a\) gives
\[
\Re(1-b)-v|1-b|
\ge\frac{1+t^2-v^2}{2}-vt.
\]
The minimum of this quadratic on the indicated interval is \((1-v)^2\) for \(v\le1/2\), and \(1/2-v^2\) for \(v\ge1/2\). Boundary values \(|b|=v\) attain the displayed lower bound.

There is also the source-sensitive estimate
\[
\boxed{
\frac{|1-b|^2}
{\min\{1,\Re[(1-a)(1-b)]\}}
\le K(v).
}
\tag{10}
\]
The denominator is positive by (9). If it equals one, the ratio is at most \((1+v)^2\). Otherwise minimize the real part as above. The resulting upper bound is the maximum on \(1-v\le t\le1+v\) of
\[
\frac{2t^2}{t^2-2vt+1-v^2}.
\tag{11}
\]
Its derivative has the sign of \(1-v^2-vt\). For \(v\le1/2\), the maximum occurs at \(t=1+v\) and equals \((1+v)/(1-v)\). For \(v\ge1/2\), it occurs at \(t=(1-v^2)/v\) and equals \(2(1-v^2)/(1-2v^2)\). These values also dominate \((1+v)^2\), proving (10). The function \(K(v)\) is increasing and at least one.

## Full matrix estimate

Fix \(|q|,|u|\le s<1/\sqrt2\). Put
\[
c_m=q^m+u^m-(qu)^m,\qquad
d_m=\max\{0,\Re c_m\}.
\tag{12}
\]
Since
\[
1-d_m
=\min\{1,\Re[(1-q^m)(1-u^m)]\},
\]
equation (9) gives \(0\le d_m<1\) and
\[
\prod_m(1-d_m)^{-1}\le Z(s).
\tag{13}
\]
Also \(d_m\le2s^m+s^{2m}\), so the summability needed in (7) holds.

The modulus of the background in (1) is
\[
\exp\!\left(\sum_m\frac{\Re c_m}{m}|p_m(Z)|^2\right),
\]
which is bounded by the positive weight with coefficients \(d_m\). Applying (10) with \(a=q^m,b=u^m\), and then using monotonicity of \(K\), gives
\[
\frac{|1-u^m|^2}{1-d_m}
\le K(s^m)\le K(s).
\tag{14}
\]
The same bound holds with \(q,u\) exchanged. A partition of \(r\) has at most \(r\) parts, so (7)–(8) yield
\[
\mathbb E_{U(N)}
e^{\sum_m d_m|p_m(Z)|^2/m}
|f[(1-u)Z]|^2
\le Z(s)K(s)^r\|f\|_{\mathrm{Hall}}^2,
\tag{15}
\]
and the analogous estimate for \(g[(1-q)Z]\).

The matrix pairing defined by (1) is the Haar integral of these two source polynomials against the original complex background. Take its absolute value and use Cauchy–Schwarz with the positive dominating weight. Equation (15) on both sides proves (4).

This step keeps all source entries together. It does not replace the original background by its coefficient majorant, whose quadratic rank cost was retained in [the fixed-rank estimate](ward-node-low-rank-euler-matrix.md).

## Coefficient majorization

Each matrix entry is holomorphic on the strict parameter bidisk. On the torus \(|q|=|u|=s\), its absolute value is at most the operator bound (4). Two-variable Cauchy estimates therefore give
\[
\overline P_{N,r}(Q,U)_{\alpha\beta}
\le A_s(Q,U)K(s)^r.
\tag{16}
\]
There are \(p(r)\) rows and columns, so the operator norm of this nonnegative matrix is at most \(p(r)\) times its maximum entry. This proves the first line of (5).

Multiplication by the degree-\((k,k)\) exterior Cauchy coefficient has the transpose-permutation coefficient matrix, up to an overall sign. The squared norm of the Littlewood–Richardson multiplication map
\(\Lambda_{r-k}\otimes\Lambda_k\to\Lambda_r\)
is \(\binom rk\), as in [the enlarged-source estimate](ward-node-enlarged-littlewood-source.md). Thus
\[
\begin{aligned}
\|\overline\Phi_{N,r}\|
&\le
\sum_{k=0}^r
\binom rk\,\|\overline P_{N,r-k}\|\\
&\le
A_s(Q,U)p(r)\sum_{k=0}^r\binom rk K(s)^{r-k},
\end{aligned}
\]
which is the second line of (5).

## Universal source base on a smaller bidisk

The elementary partition bound \(p(r)\le\exp(\pi\sqrt{2r/3})\) shows that the factor \(p(r)\) can be absorbed into any strictly larger source base, at a constant cost independent of \(N\). Therefore every
\[
L>1+K(s)
\]
gives
\[
\|\overline\Phi_{N,r}(Q,U)\|
\le A_{Q,U,s,L}L^r
\qquad(N,r\ge0).
\tag{17}
\]

In particular, \(1+K(s)<8\) when \(s<\sqrt{5/12}\). Choosing an outer \(s\) between the requested radii and this threshold proves
\[
\boxed{
\max(Q,U)<\sqrt{\frac5{12}}
\quad\Longrightarrow\quad
\|\overline\Phi_{N,r}(Q,U)\|
\le A(Q,U)\,8^r,
\qquad N,r\ge0.
}
\tag{18}
\]

More generally, the completed-source threshold
\[
L_*=\frac{e^\pi-1}{2}
\]
from [the thermal source transfer](ward-node-thermal-skew-trace.md) can be met by a base \(L<L_*\) whenever
\[
\boxed{
\max(Q,U)
<
\sqrt{\frac{L_*-3}{2L_*-4}}
=
\sqrt{\frac{e^\pi-7}{2(e^\pi-5)}}
\approx0.6669897399.
}
\tag{19}
\]
The inequality is strict: one first chooses the outer parameter radius \(s\), and then leaves positive source-base slack to absorb \(p(r)\).

Equations (18)–(19) supply a complete thin/mixed matrix estimate in the stated parameter domain with no native-rank cost. Applying a physical thermal criterion still requires its own parameter substitution and activity inequality. No statement outside the domain of (19), or about an arbitrary compact subset of the full strict tangential bidisk, is inferred.
