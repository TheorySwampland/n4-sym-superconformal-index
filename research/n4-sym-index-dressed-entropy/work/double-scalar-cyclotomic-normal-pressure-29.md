# Physical pressure of the lower cyclotomic normal coefficient

Date: 2026-10-23. Every normal coefficient of sublinear order at an isolated cyclotomic nome wall has an upper quadratic-rank rate bounded by the already determined highest-coefficient pressure. Its exact completed current exposes at most twice its order, times the polygon size, in original gauge roots. The remaining roots are still paired as complete physical polygons. No full-rank absolute source norm is introduced.

For the original central binomial filter, these sublinear-order coefficients are much smaller: their logarithms divided by \(N^2\) tend to minus infinity when the filter degree is at least a fixed multiple of \(N^2\). The highest coefficient and every sublinear band of its lower normal coefficients therefore remain in the diffuse part of this contact. A central signal requires a normal order proportional to rank. The actual scalar residue has precisely such a macroscopic order and is not bounded sharply by the present theorem.

The complete source is the one in [cyclotomic theta contact](double-scalar-cyclotomic-theta-current.md). The exact current reduction is [the normal defect identity](double-scalar-cyclotomic-defect-current-29.md); the highest signed asymptotic is [the complex polygon saddle](double-scalar-polygon-complex-saddle.md). The new deduction awaits independent review.

## Parameter and coefficient

Keep fixed \(a\ge1\), \(d\ge2\), a primitive \(d\)-th root \(\omega\), and a compact subset \(\mathcal U_*\) of the attractive complex neighborhood constructed in the polygon-saddle theorem. It is a neighborhood of a real point

\[
0<p<1,\qquad u>1,\qquad qu<p^{2a},\qquad q>0.
\tag{1}
\]

All additional physical divisors remain isolated from the chosen root annulus. The nomes and the second scalar are fixed while the first scalar varies normally:

\[
t=t_0(1-h)^{1/d},\qquad t_0=\omega p^{-a},\qquad
\lambda=\omega(1-h)^{1/d},\qquad w=pq/(tu).
\tag{2}
\]

For ranks \(N=dm\), write the full regular physical source as

\[
F_N(Z;h)=\mathfrak c(h)^N\prod_{i<j}U(z_i/z_j,h)\,B_N(Z),
\qquad
\mathfrak K(z;t,u)=U(z,h)Q_\lambda(z).
\tag{3}
\]

Here \(U\) is the canceled holomorphic pair factor from the contact theorem, not an independently selected model. Define the completed normal coefficient

\[
C_{N,j}[B_N]
=[h^j]\bigl(h^m\mathcal I_N^{\rm cl}(h;B_N)\bigr),
\qquad j\ge0.
\tag{4}
\]

Set \(\ell=\log K(1)\), where \(K\) is the full powered polygon kernel at \(h=0\). The parameter neighborhood can be reduced so that \(\operatorname{Re}\ell>0\) throughout \(\mathcal U_*\). The highest coefficient obeys

\[
\log|C_{N,0}[1]|=\frac{N^2}{2d}\operatorname{Re}\ell+O(N\log N)
\tag{5}
\]

uniformly on this compact set, and is eventually nonzero.

## Exact finite-border source

The defect-current identity says that a term contributing to order \(j\) has at most

\[
n\le\min(N,2dj)
\tag{6}
\]

exposed original roots. The number \(n\) is divisible by \(d\); the other roots are \(g=(N-n)/d\) unmarked regular polygons. The exact marginal supplied to the remaining cycle operator is

\[
M_{N,n}(X;h)=\int_{\mathbb T^g}
F_N\left(\bigsqcup_{b=1}^g\{v_b,\omega v_b,\ldots,\omega^{d-1}v_b\}\sqcup X;h\right)d\mu(V),
\tag{7}
\]

where \(X=(x_1,\ldots,x_n)\) still carries its original marks. All physical interactions and the original filter remain inside (7). The remaining operators pair only these \(n\) exposed variables. They are not assigned a new rank-\(n\) index source.

To exhibit the bulk interaction, define the invariant product

\[
\mathcal K_h(z^d)=\prod_{r=0}^{d-1}U(\omega^rz,h),\qquad
\Omega_d(h)=\prod_{0\le r<s<d}U(\omega^{r-s},h).
\tag{8}
\]

The first product is invariant under \(z\mapsto\omega z\), so it defines a holomorphic function of \(z^d\) on a common annulus. It is even under inversion and satisfies \(\mathcal K_0=K\), by the exact gamma multiplication identity. Put \(A_b=v_b^d\). The entire marginal is

\[
\begin{aligned}
M_{N,n}(X;h)
={}&\mathfrak c(h)^N\Omega_d(h)^g
\prod_{i<j\le n}U(x_i/x_j,h)\\
&\times\int_{\mathbb T^g}
\prod_{b<c}\mathcal K_h(A_b/A_c)^d
\prod_{b=1}^g\prod_{i=1}^n\mathcal K_h(A_b/x_i^d)
\,B_N(Z_{\rm pol}\sqcup X)\,d\mu(A).
\end{aligned}
\tag{9}
\]

The degree-\(d\) Haar covering preserves normalized measure. Formula (9) includes the internal polygon activity, the full polygon–defect coupling, and every defect–defect physical factor. It is valid with the original balancing relation (2) at nonzero \(h\).

## Bound for the actual marginal

Choose a fixed \(\rho>0\), small enough that \(U\) is holomorphic and bounded whenever its ratio argument has logarithmic modulus at most \(4\rho\), and \(|h|\) is in a fixed disk. The complex polygon-saddle construction and its even Taylor argument extend to the analytic pair family \(\mathcal K_h\). After shrinking that disk and the parameter neighborhood if necessary,

\[
\operatorname{Re}\log\mathcal K_h(e^{i\phi})
\le\operatorname{Re}\log\mathcal K_h(1),
\qquad
\log\mathcal K_h(1)=\ell+O(|h|),
\tag{10}
\]

uniformly in the real angle \(\phi\). This is a bound for the entire unmarked-polygon pair kernel. It follows from the strict attractive inequality at \(h=0\), continuity away from zero, and the even quadratic expansion near zero.

On the exposed annulus \(|\log|x_i||\le2\rho\), every mixed and defect pair in (9) is bounded by a fixed constant. Their combined logarithmic cost is at most \(C Nn\). The Cartan and internal polygon factors cost at most \(CN\). For

\[
|h|\le2r_N,\qquad r_N=\frac{c_\rho}{N},
\tag{11}
\]

the change of the bulk pair action in (10) costs only \(CN\). Thus, for insertion one,

\[
\sup_{|h|\le2r_N}\sup_{|\log|x_i||\le2\rho}|M_{N,n}(X;h)|
\le
\exp\!\left[
\frac d2g(g-1)\operatorname{Re}\ell+CN(n+1)
\right].
\tag{12}
\]

Integrating the still-complete polygon kernel absolutely in this estimate loses no \(N^2\) pressure: (10) has its actual diagonal maximum, and the signed saddle theorem already supplies the matching bulk pressure. The bound does not take the supremum of the original full \(N\)-root source before the cycle reduction.

Only \(n\) variables need conversion to the angular Wiener norm. The standard coefficient estimate from the larger \(2\rho\) annulus gives

\[
\|M_{N,n}\|_\rho\le(C/\rho)^n
\sup_{|\log|x_i||\le2\rho}|M_{N,n}(X)|.
\tag{13}
\]

This contributes \(O(n)\) at the fixed chosen radius.

## Lower normal order

The exact defect-current estimate, at (11), is

\[
|C_{N,j}[B_N]|
\le e^{C_dN}r_N^{-j}
\max_{\substack{0\le n\le\min(N,2dj)\\ d\mid n}}
\sup_{|h|\le2r_N}\|M_{N,n}(h)\|_\rho.
\tag{14}
\]

It includes the nonresonant cycles, the longer resonant cycles, and all normal differences of the simple polygon cycles. The original \(1/N!\) cancels the permutation count; no separate residue history is treated as the completed coefficient.

Since \(g\le m\) and \(\operatorname{Re}\ell>0\), equations (12)–(14) prove, for every \(0\le j\le m-1\),

\[
\boxed{
|C_{N,j}[1]|
\le\exp\!\left[
\frac{N^2}{2d}\operatorname{Re}\ell
+C N\bigl(1+\min(N,j)\bigr)
+j\log(CN)
\right].
}
\tag{15}
\]

The constant is independent of rank and normal order on the compact parameter set. In particular, if \(J_N=o(N)\), then

\[
\limsup_{\substack{N\to\infty\\d\mid N}}
\frac1{N^2}\log\max_{0\le j\le J_N}|C_{N,j}[1]|
\le\frac{\operatorname{Re}\ell}{2d}.
\tag{16}
\]

The nonzero highest coefficient (5) supplies the reverse bound. Consequently

\[
\boxed{
\lim_{\substack{N\to\infty\\d\mid N}}
\frac1{N^2}\log\left(\sum_{j=0}^{J_N}|C_{N,j}[1]|\right)
=\frac{\operatorname{Re}\ell}{2d}
\qquad(J_N=o(N)).
}
\tag{17}
\]

For an individual lower coefficient, (15) is an upper bound; it does not rule out cancellation or a zero. Equation (17) is an envelope in normal order of one meromorphic component, not the four-charge coefficient envelope in the research problem.

## Central filter requires macroscopic normal order

Keep the original collective statistic and binomial partition,

\[
Q_N(Z)=1-\frac{p_1(Z)p_{-1}(Z)}{N^2},\qquad
C_K(q)=\sum_{r=0}^{k-1}\binom Krq^r(1-q)^{K-r},
\qquad k=\lceil\tau K\rceil,
\tag{18}
\]

with fixed \(0<\tau<1\); the diffuse filter is \(D_K=1-C_K\). Each complete polygon has zero first and inverse-first moment. Therefore (7) retains the exact identity

\[
Q_N(Z_{\rm pol}\sqcup X)
=1-\frac{p_1(X)p_{-1}(X)}{N^2}.
\tag{19}
\]

The filter is thus independent of every unmarked polygon anchor and factors outside the integral in (9). On the larger exposed annulus,

\[
|1-Q_N|\le e^{4\rho}(n/N)^2.
\tag{20}
\]

For any complex \(q\) satisfying \(|1-q|\le\epsilon\le1\), the defining finite polynomial gives

\[
\begin{aligned}
|C_K(q)|
&\le [2(1+\epsilon)]^K\epsilon^{K-k+1}\\
&\le\exp\!\left\{K\left[
\log(2(1+\epsilon))+(1-\tau)\log\epsilon
\right]\right\}.
\end{aligned}
\tag{21}
\]

The first inequality keeps the full coefficient sum and its actual vanishing order at \(q=1\). The second uses \(K-k+1\ge(1-\tau)K\). At \(n=0\), the central filter is exactly zero.

For \(J\ge1\) with

\[
\epsilon_{N,J}=e^{4\rho}(2dJ/N)^2\le1,
\tag{22}
\]

apply (21) inside the full marginal estimate before the remaining cycle operator. Since the right side of (21) increases with \(\epsilon\), the result is

\[
\boxed{
\begin{aligned}
\max_{0\le j\le J}|C_{N,j}[C_K(Q_N)]|
\le\exp\!\bigg[&
\frac{N^2}{2d}\operatorname{Re}\ell+CN(J+1)+J\log(CN)\\
&+K\left\{\log(2(1+\epsilon_{N,J}))
+(1-\tau)\log\epsilon_{N,J}\right\}\bigg].
\end{aligned}
}
\tag{23}
\]

The source has already been restricted to its exposed original slots before this bound is taken. In particular the filter degree does not multiply the full rank in the angular Wiener conversion.

Suppose \(K_N\ge\kappa N^2\) for a fixed \(\kappa>0\), as in the existing physical localization hierarchy. If \(J_N=o(N)\), then \(\epsilon_{N,J_N}\to0\), and (23) proves

\[
\boxed{
\lim_{\substack{N\to\infty\\d\mid N}}
\frac1{N^2}\log\left(
\max_{0\le j\le J_N}|C_{N,j}[C_{K_N}(Q_N)]|
\right)=-\infty,
}
\tag{24}
\]

with \(\log0=-\infty\). The case \(J_N=0\) is exact vanishing. The same conclusion holds along sequences that have both zero and positive \(J_N\).

There is also a fixed-fraction statement. For sufficiently small \(\eta>0\), the term \((1-\tau)\log\epsilon_{N,\eta N}\) in (23) dominates the bounded pressure and the \(C\eta N^2\) defect allowance. Hence there are fixed \(\eta,c>0\) such that

\[
\max_{0\le j\le\eta N}
|C_{N,j}[C_{K_N}(Q_N)]|\le e^{-cN^2}
\tag{25}
\]

for all sufficiently large ranks in the stated sequence. The constants depend on the physical compact parameter set and the original filter constants; no universal fraction is asserted.

Since \(D_K=1-C_K\) is an exact polynomial identity, the difference between each unfiltered and diffuse coefficient in a sublinear normal band is bounded by (24). The full pressure envelope (17) therefore persists in the diffuse current. This statement includes the entire signed normal operation at each indicated order.

## Remaining scalar residue

The actual logarithmic scalar residue is

\[
\operatorname*{Res}_{t=t_0}\mathcal I_N^{\rm cl}(t)\frac{dt}{t}
=-\frac1d[h^{m-1}]\frac{h^m\mathcal I_N^{\rm cl}(h)}{1-h}
=-\frac1d\sum_{j=0}^{m-1}C_{N,j}[1].
\tag{26}
\]

The normal order \(m-1\sim N/d\) exceeds the sublinear range. The exact defect formula still applies there, but it can expose all original roots. Its physical mixed-source allowance in (15) is then quadratic and does not establish the highest-coefficient rate or prevent cancellation in the signed sum (26).

The new conclusion is a quantitative separation of that obligation: every sublinear normal band has a controlled physical pressure, and the central filter cannot carry a competing signal until a positive fraction of normal depth has been traversed. What remains is a bound for the macroscopic exposed-root marginal in (9), or a joint summation of those macroscopic normal orders with their surrounding Abel current. The highest-polygon asymptotic alone cannot replace this step.
