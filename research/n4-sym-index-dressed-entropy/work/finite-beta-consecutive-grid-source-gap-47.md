# The consecutive-grid source gap

Date: 2026-10-25. At the real consecutive-grid interfaces, the bare density and its color-weighted first moment have an exact Fourier gap through degree \(M-2\). The full physical source therefore changes that density by only \(O(400^{-(M-1)})\) in \(L^2\), uniformly in the original regulator. This is a property of the reference configuration, not an exponentially small bound for its arbitrary endpoint derivative.

The [consecutive-grid construction](finite-beta-consecutive-grid-positive-construction-47.md) supplies the real pattern, its band estimates, and its positive filling continuation. This note records the complete-source consequence of its exact arithmetic structure. The [complete period-response theorem](finite-beta-consecutive-grid-period-response-47.md) supplies the separate operator calculation.

## Exact Fourier support

Put \(k=M-1\) and use

\[
q_M(x)=\lfloor Mx\rfloor-\lfloor kx\rfloor\in\{0,1\},
\qquad
d_M(x)=x-q_M(x)=\{Mx\}-\{kx\}.
\tag{1}
\]

The actual logarithmic seams are the interlacing grids
\(a_p=p/M\), \(1\le p<M\), and \(b_p=p/k\), \(1\le p<k\). The wrapped point is regular. Both fractional parts in (1) have mean \(1/2\), so \((d_M)_0=0\). With the convention
\(f_n=\int_0^1f(x)e^{-2\pi inx}dx\),

\[
\boxed{
(d_M)_n=
\frac{k\mathbf1_{k\mid n}-M\mathbf1_{M\mid n}}{2\pi in},
\qquad n\ne0.
}
\tag{2}
\]

In particular,

\[
(d_M)_n=0\quad(0<|n|<k),\qquad
|(d_M)_n|\le\frac1\pi\quad(n\ne0).
\tag{3}
\]

The exact bare density is

\[
\rho_{0,M}=1+iHd_M
=1-\frac i\pi\log\left|
\frac{\sin(M\pi x)}{\sin(k\pi x)}\right|,
\qquad He_n=-i\operatorname{sgn}(n)e_n.
\tag{4}
\]

Thus \((\rho_{0,M})_n=\operatorname{sgn}(n)(d_M)_n\) for \(n\ne0\). Its nonconstant modes have the same gap.

There is also an exact norm identity. The two sawtooths have variance \(1/12\). Since \(M\) and \(k\) are coprime, their common nonzero Fourier frequencies are the multiples of \(Mk\), giving covariance \(1/(12Mk)\). Hence

\[
\boxed{
\|d_M\|_2^2=\frac16\left(1-\frac1{Mk}\right),
\qquad
\|\rho_{0,M}\|_2^2
=1+\frac16\left(1-\frac1{Mk}\right).
}
\tag{5}
\]

The order-one density oscillation is retained. Smallness of the physical source response comes from its Fourier support, not from a small bare density norm.

## The color-weighted moment has the same gap

The Hardy product identity, with the zero mean in (1), is

\[
(d_MHd_M)_n
=-i\sum_{m=1}^{n-1}(d_M)_m(d_M)_{n-m}
\quad(n>0),
\tag{6}
\]

with reversed sign for \(n<0\), and zero mean. Opposite-sign frequency interactions cancel exactly. Therefore the quadratic term has no nonzero frequency below \(2k\). Since

\[
d_M\rho_{0,M}=d_M+i,d_MHd_M,
\tag{7}
\]

we obtain

\[
\boxed{
(d_M\rho_{0,M})_0=0,
\qquad
(d_M\rho_{0,M})_n=0\quad(0<|n|<k).
}
\tag{8}
\]

Moreover \(|d_M|\le1\), so
\(\|d_M\rho_{0,M}\|_2\le\|\rho_{0,M}\|_2\). These are precisely the moments appearing in the complete affine lift source. Omitting the color-weighted product would not justify a complete-source gap estimate.

## Complete density at the real interfaces

Keep all physical coefficients at \(\delta\), including \(\delta_N=\beta/N^2\), and write

\[
K_\delta=h_\delta+v_\delta',
\qquad
E_d^{\rm force}\rho
=K_\delta*\rho+d_M h_\delta'*\rho
-h_\delta'*(d_M\rho).
\tag{9}
\]

The full normalized density is the exact solution

\[
\rho_M=\rho_{0,M}+T_d\rho_M,
\qquad T_d=\frac1{2\pi}H E_d^{\rm force},
\qquad \|T_d\|_{2\to2}<0.014.
\tag{10}
\]

The coefficient bounds are

\[
|C_n(\delta)|\le\frac{1.02}{n}\eta^n,
\qquad |V_n(\delta)|\le\frac{3.3}{n}\eta^n,
\qquad \eta\le\frac1{400}.
\tag{11}
\]

Equations (3) and (8) imply

\[
\begin{aligned}
\|K_\delta*\rho_{0,M}\|_2
&\le C\eta^k\|\rho_{0,M}-1\|_2,\\
\|h_\delta'*\rho_{0,M}\|_2
&\le C\eta^k\|\rho_{0,M}-1\|_2,\\
\|h_\delta'*(d_M\rho_{0,M})\|_2
&\le C\eta^k\|d_M\rho_{0,M}\|_2.
\end{aligned}
\tag{12}
\]

The constants are independent of \(M\) and of the original regulator family. Multiplication by \(d_M\) costs at most one. The resolvent in (10) consequently gives

\[
\boxed{
\|\rho_M-\rho_{0,M}\|_2
\le C\eta^{M-1}.
}
\tag{13}
\]

The same result holds in the exact analytic decomposition from [complete filling](finite-beta-fast-mixture-complete-source-filling-45.md):

\[
\rho_M=\rho_{0,M}+a_MHd_M+\sigma_M.
\tag{14}
\]

For every fixed derivative order \(r\),

\[
\|a_M\|_{C^r}+\|\sigma_M\|_{C^r}
\le C_r(1+M)^{r+2}\eta^{M-1}.
\tag{15}
\]

To obtain (15), apply the analytic convolutions to (13) and to the gapped reference moments, and use the Hardy commutator formula for \(\sigma_M\). Differentiation inserts only powers of the source frequency. The displayed polynomial is a convenient upper bound; its precise power is not needed for exponential smallness.

For the cumulative source correction \(S_j\), (13) directly gives
\(\max_j|S_j|\le C\eta^{M-1}\). Jensen's inequality on each band also bounds the finite-element strain norm of its interpolated cumulative values by \(\|\rho_M-\rho_{0,M}\|_2\). Since the shortest real band has length comparable to \(M^{-2}\), Cauchy–Schwarz bounds each individual band average by an additional factor \(CM\). Thus

\[
\boxed{
\|S(0)\|_{\rm FE}+\|S(0)\|_\infty
\le C\eta^{M-1},
\qquad
\|S(0)\|_{\rm band}\le C M\eta^{M-1}.
}
\tag{16}
\]

Every source mode is included in (13)–(16). The force compatibility constant is removed by the same exact pair-antisymmetry argument as in the complete density construction.

## Why the endpoint derivative is different

Let \(U\) be a periodic piecewise-affine endpoint displacement, with mean zero, and let \(X=\|U'\|_2\). At real interfaces the exact charge-moment variation is

\[
\dot d_n=\sum_j\sigma_jU(x_j)e^{-2\pi inx_j}
=U_n+\int_0^1d_M(x)
\frac{d}{dx}\left[U(x)e^{-2\pi inx}\right]dx.
\tag{17}
\]

Unlike (2), this expression generally has low frequencies. Poincaré, the single-mode derivative estimate, and (5) give the useful uniform bound

\[
\boxed{
|\dot d_n|\le
\left[\frac1{2\pi|n|}+\frac{1+|n|}{\sqrt6}\right]X,
\qquad n\ne0.
}
\tag{18}
\]

The complete source derivative is therefore small because of the source multipliers, but it is not exponentially small in \(M\). For example, its leading analytic response has multiplier bounded by

\[
\frac{c_n}{1-k_n},
\quad
c_n=\left[\frac{1.02}{2\pi n}+3.3+1.02\right]\eta^n,
\quad
k_n=\left[\frac{1.02}{2\pi n}+3.3\right]\eta^n.
\tag{19}
\]

Combining (18)–(19) in \(\ell^2\) gives a fixed small bound for the analytic response. The complete period-response theorem includes the oscillatory band-average term and the actual imaginary-interface perturbation, and proves the full response bound \(0.016+o_M(1)\). That bound is distinct from the reference gap theorem (13).

Likewise, after the interfaces move to make their periods real, their low moments are no longer forced to vanish by divisibility. Applying (13) unchanged to those displaced interfaces would discard their geometric source response. The exact reference gap, the non-exponential derivative bound (18), and the separate small displacement estimate are the three distinct inputs needed for the full physical period matrix.
