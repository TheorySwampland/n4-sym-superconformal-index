# Exact oriented scalar contour

Date: 2026-10-18. An exact Hall–Littlewood symmetrization reorganizes the full physical index into an oriented scalar factor and the original regular source. On the ordered gauge circles selected by the label-dependent shift, no scalar pole is crossed. The possible scalar-root poles remain in an explicit finite product; all of their Laurent coefficients are retained. The construction is a finite-rank identity at the fifth-root benchmark, not a pure Chern–Simons approximation and not a pressure estimate. Its regular-source margin on the shifted contour is of order $N^{-1}$.

## Physical scalar factor

Use the benchmark and inward balanced regulator

\[
\omega=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\omega},\qquad
\beta=-\log|p|=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},
\]
\[
t=\zeta e^{-\delta},\qquad
x_2=x_3=v=p\zeta^2e^{\delta/2},\qquad
p=q,\qquad \delta>0.
\tag{1}
\]

Thus $tv^2=p^2$. Equivalently, the additive first-flavor regulator is $\Delta_1=1/5+i\delta/(2\pi)$ and $\Delta_{2,3}=2/5+\omega-i\delta/(4\pi)$. The exact single-letter coefficient splits as

\[
f_m=1-\frac{(1-t^m)(1-v^m)^2}{(1-p^m)^2}
=t^m+(1-t^m)h_m,\qquad
h_m=1-\frac{(1-v^m)^2}{(1-p^m)^2}.
\tag{2}
\]

Set

\[
a_m=\frac{(1-t^m)h_m}{m},\qquad
R_N(t,z)=\sum_{m\ge1}a_m p_m(z)p_{-m}(z),\qquad
A(t)=\sum_{m\ge1}a_m.
\tag{3}
\]

This is the original physical regular source after extracting only the first scalar factor. It includes the remaining scalar descendants, both transverse chirals, and the vector contribution. No modular correction is discarded. The notation differs from the modular Fourier source in finite-beta-source.md.

Define

\[
S_t(x)=\frac{(1-x)(1-x^{-1})}{(1-tx)(1-t/x)},\qquad
\mathcal A_t(z)=\prod_{i<j}\frac{1-z_i/z_j}{1-tz_i/z_j}.
\tag{4}
\]

The normalized $U(N)$ Haar integral is exactly

\[
I_N^U(t)=\frac1{N!(1-t)^N}
\oint_{\mathbb T^N}
\prod_{i<j}S_t(z_i/z_j)\,e^{R_N(t,z)}
\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{5}
\]

The factor $(1-t)^{-N}$ includes the scalar Cartan contribution.

## Symmetrization identity

For unnormalized permutation summation,

\[
\boxed{\displaystyle
\sum_{\pi\in S_N}\mathcal A_t(z_{\pi(1)},\ldots,z_{\pi(N)})
=[N]_t!\prod_{i<j}S_t(z_i/z_j),\qquad
[N]_t!=\prod_{j=1}^N\frac{1-t^j}{1-t}.}
\tag{6}
\]

Here is a direct proof fixing the normalization. Divide the left side by the symmetric product on the right. The resulting sum is

\[
\sum_{\pi\in S_N}
\prod_{i<j}\frac{z_{\pi(i)}-t z_{\pi(j)}}{z_{\pi(i)}-z_{\pi(j)}}.
\tag{7}
\]

Its possible poles at coincident variables cancel in transposed pairs. It is a homogeneous rational function of degree zero with no remaining finite pole, hence constant. In the hierarchy $|z_1|\gg\cdots\gg|z_N|$, the summands tend to $t^{\operatorname{inv}(\pi)}$. Inserting the largest label successively gives $\sum_\pi t^{\operatorname{inv}(\pi)}=\prod_{j=1}^N(1+t+\cdots+t^{j-1})$, proving (6).

The source in (3) is symmetric. All permuted integrals on the original common torus therefore agree, and (5) becomes

\[
\boxed{\displaystyle
I_N^U(t)=\frac1{(t;t)_N}
\oint_{\mathbb T^N}\mathcal A_t(z)e^{R_N(t,z)}
\prod_i\frac{dz_i}{2\pi iz_i}.}
\tag{8}
\]

There is no remaining $N!$ factor. The exact abelian factor is $I_1^U=(1-t)^{-1}e^{A(t)}$. Consequently

\[
\boxed{\displaystyle
I_N^{SU}(t)=
\frac{E_N(t)}{\prod_{j=2}^N(1-t^j)},\qquad
E_N(t)=\oint_{\mathbb T^N}
\mathcal A_t(z)e^{R_N(t,z)-A(t)}
\prod_i\frac{dz_i}{2\pi iz_i}.}
\tag{9}
\]

Both factors inside the integral depend only on ratios. Its common $U(1)$ circle factors out, so (9) is also the determinant-one torus integral. This $E_N$ is the full scalar-normalized index. It is not the rank-convolution quotient $Q_N$ of scalar-retained-residue.md; no retained-rank endpoint conclusion is asserted for it.

## Ordered gauge shift

Put

\[
\rho_j=\frac{N+1-2j}{2},\qquad
R_j=\exp\!\left(-\frac{\beta\rho_j}{N}\right),\qquad
C_j=\{z:|z|=R_j\}.
\tag{10}
\]

Then $R_1<\cdots<R_N$ and $\prod_jR_j=1$. These circles are precisely the additive contours $u_j=y_j+\omega\rho_j/N$, $y_j$ real modulo one. The real angular shift only changes the starting point of a full circle.

Use the simultaneous homotopy $R_j(s)=\exp(-s\beta\rho_j/N)$, $0\le s\le1$. For every oriented scalar denominator, $i<j$ gives

\[
\left|t\frac{z_i}{z_j}\right|
=\exp\!\left[-\delta-\frac{s\beta(j-i)}N\right]<1.
\tag{11}
\]

Thus none of these poles crosses the contour. The numerator of $\mathcal A_t$ is holomorphic; its collision zeros cause no obstruction.

The full regular source is also holomorphic on a neighborhood of the swept cycles. Indeed,

\[
h_m=\frac{2(v^m-p^m)+p^{2m}-v^{2m}}{(1-p^m)^2},
\qquad
|h_m|\le C_\beta\bigl(|p|e^{\delta/2}\bigr)^m
\tag{12}
\]

for the small regulators considered here. The largest gauge ratio on the homotopy is $e^{\beta(1-1/N)}$. Hence the entire series in (3) converges normally with strict margin

\[
|p|e^{\delta/2}e^{\beta(1-1/N)}
=e^{-\beta/N+\delta/2}<1
\qquad\text{provided}\qquad
0<\delta<\frac{2\beta}{N}.
\tag{13}
\]

For example, $\delta\le\beta/N$ leaves at least $\beta/(2N)$ in the exponent. This argument retains every mode of the source and excludes all nonscalar divisors on the homotopy; it does not use a finite Fourier cutoff.

Consequently the exact global shifted identity is

\[
\boxed{\displaystyle
E_N(t)=\oint_{C_1\times\cdots\times C_N}
\mathcal A_t(z)e^{R_N(t,z)-A(t)}
\prod_i\frac{dz_i}{2\pi iz_i}.}
\tag{14}
\]

The homotopy is performed after the exact symmetrization (6). Moving an ordinary half-Haar summand before this reorganization would encounter scalar poles; that different termwise contour operation is not being silently used. Equation (14) keeps the ordinary half-Haar numerator, an ordered scalar denominator, and the full physical regular action.

## Scalar-root coefficient

For each fixed $N$, the right side of (14) is holomorphic in a neighborhood of $t=\zeta$. Choose the local branch $v=p\zeta^2(t/\zeta)^{-1/2}$. For example, $|\log(t/\zeta)|<\beta/(4N)$ keeps both the ordered denominators and the source series uniformly inside their strict convergence domains on these fixed circles. Thus the inward limit may be taken after symmetrization and deformation.

Let $M=\lfloor N/5\rfloor$ and write

\[
\prod_{j=2}^N(1-t^j)=(1-t^5)^M C_N(t),\qquad C_N(\zeta)\ne0.
\tag{15}
\]

Its nonzero value is explicitly

\[
C_N(\zeta)=M!\prod_{\substack{2\le j\le N\\5\nmid j}}(1-\zeta^j).
\tag{16}
\]

With $x=1-t^5$, take $t(x)=\zeta(1-x)^{1/5}$ and

\[
H_N(x)=\frac{E_N(t(x))}{C_N(t(x))}.
\]

The complete local polar part of the physical index is

\[
\boxed{\displaystyle
I_N^{SU}(t(x))
=\sum_{k=0}^{M-1}\frac{H_N^{(k)}(0)}{k!}x^{k-M}
+\text{a function holomorphic at }x=0.}
\tag{17}
\]

For $M=0$ the sum is empty. The finite product contains every possible scalar-root pole; zeros of $E_N$ can reduce the actual pole order. All Laurent jets in (17) are obtained from the original source integral (14), not from a selected maximal residue or a substituted smaller-rank index. This is how the scalar-wall contribution is retained after the oriented reorganization.

For a polynomial inward scale $\delta=cN^{-K}$ with fixed $K>1$ and $c>0$, the scalar prefactor has only subquadratic logarithmic cost:

\[
\log\left|\prod_{j=2}^N(1-t^j)\right|^{-1}
=M\log(1/\delta)-\log(M!)-M\log5+O(N)
=O(N\log N).
\tag{18}
\]

The estimate uses $1-e^{-5k\delta}\asymp5k\delta$ for $k\le M$ and a fixed lower bound for the four nonresonant fifth-root phases. An exponentially small regulator need not have this subquadratic cost and is not covered by that conclusion.

## Remaining analytic task

Equations (9) and (14) provide an exact full-period representation on the proposed label-shifted contour while preserving the complete physical source and every scalar-root Laurent coefficient. They avoid the need to enumerate scalar-wall chains individually. Expanding the original scalar Cauchy determinant and moving the labeled circles gives a finite open-chain residue decomposition of the same meromorphic functional; equation (6) combines that bookkeeping before contour transport.

The new integrand is not a one-body determinant weight: its ordered denominator and the full $R_N$ remain. In addition, the regular-source annulus on the shifted cycle has only an $N^{-1}$ margin. A sharp signed estimate of (14), including possible cancellation or zeros of $E_N$, is still required to obtain the benchmark pressure or a coefficient lower bound.
