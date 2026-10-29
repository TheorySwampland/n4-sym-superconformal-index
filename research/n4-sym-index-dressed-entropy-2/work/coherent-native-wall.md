# Coherent native wall

Date: 2026-10-28. Fifteenth analytic batch, baseline `e8f2f40`. **A complete coherent direction of the actual one-rank wall residual has a nonzero evaluated signed amplitude through every rank. Separately, the positive correlated norm required by the original one-rank inequality has the same quadratic pressure as the complete Gaussian average of its largest canonical singular volume.** The full signed wall and that positive volume still have unknown rates. Neither result is a new finite cap for the signed fourth-power trace. New derivations await independent review.

The unit entry was reread in full, together with the fifteenth coordination record. The Markdown style skill remains in use. No degree, field, rank-state, or contact cutoff is imposed on the completed contributions below. No report, commit, scan, or unchanged-proof review was performed.

## Original residual

Keep the physical sources
\[
x=ir,\quad r=e^{-\delta_N},\quad u=v=it,\quad
p=te^{-i\pi/4},\quad q=rp,\qquad
t\in\{1/4,2/9\},\quad \delta_N=1/\log(N+e),
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\quad
g_m=(1-x^m)h_m,\quad G=\sum_mg_m/m.
\]
Retain the complete original subtraction
\[
D_N=\prod_{j=2}^N(1-x^j),\quad
B_h=\prod_m(1-h_m)^{-1},\quad A=e^{-G}B_h,
\qquad U_N=I_N-A/D_N.
\tag{1}
\]
The original singlet remains in this identity.

The exact one-rank Laguerre wall is
\[
\mathcal D_{N,\mathbf k}
=(x;x)_N\int_{U(N)}e^{\sum_mx^m|P_m|^2/m}
\prod_mL_{k_m}\left(\frac{1-x^m}{4m}|P_m|^2\right)dU,
\]
\[
\zeta_m=-\frac{4h_m}{1-4h_m},\quad
Z_4=\prod_m(1-4h_m)^{-1},\quad
s_{\mathbf k}=(3/4)^{\sum_mk_m}.
\]
The complete physical weighted sum is
\[
\boxed{
U_N=\frac{e^{-G}Z_4}{D_N}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
(\mathcal D_{N,\mathbf k}-s_{\mathbf k}).
}
\tag{2}
\]
Its full finite-rank convergence is an input from [the correlated-rank theorem](native-correlated-rank.md). The unboundedness of the reflected multiplier is not repeated as a substitute for estimating (2).

## Complete signed coherent packet

The [signed-wall companion](signed-laguerre-wall.md) uses the positive degree weights \(\rho_m=|\zeta_m|\) and the complete Hilbert pairing
\[
\langle a,b\rangle_\rho
=\sum_{\mathbf k}\boldsymbol\rho^{\mathbf k}
a_{\mathbf k}\overline{b_{\mathbf k}}.
\]
The full wall belongs to this space at every fixed rank; the proof bounds its entire weighted series, not a finite section. Define
\[
S_\rho=\|s\|_\rho^2=\prod_m(1-9\rho_m/16)^{-1},
\quad \mathfrak C_N=\langle\mathcal D_N,s\rangle_\rho,
\quad \xi_N=\mathfrak C_N-S_\rho.
\]
Orthogonal projection gives the exact physical decomposition
\[
\boxed{
U_N=U_N^\parallel+U_N^\perp,
\qquad U_N^\parallel=\frac{A}{D_N}\frac{\xi_N}{S_\rho},
}
\tag{3}
\]
\[
U_N^\perp=\frac{e^{-G}Z_4}{D_N}
\sum_{\mathbf k}\boldsymbol\zeta^{\mathbf k}
\left[\mathcal D_{N,\mathbf k}
-\frac{\mathfrak C_N}{S_\rho}s_{\mathbf k}\right].
\tag{4}
\]
The physical \(\boldsymbol\zeta\), original rank, and stable subtraction are unchanged. This is a complete coherent component of (2), rather than an auxiliary source value identified with the physical answer.

Put
\[
\eta_m=3\rho_m/4,\quad
\widehat h_m=-\frac{\eta_m}{4(1-\eta_m)},\quad
\widehat v_m=\frac{\widehat h_m}{1-\widehat h_m},\quad
\Psi_N=\sum_m\frac{\widehat v_m}{m}(x^{-m}-1).
\]
The companion completes every degree and source mode and proves
\[
\boxed{
U_N^\parallel
=\frac{A}{D_N}\frac{x^{N+1}}{1-x}
(1-e^{\Psi_N})
\{1+O_t(e^{-N\delta_N/4})\}.
}
\tag{5}
\]
The coefficient \(1-e^{\Psi_N}\) stays away from zero. Indeed \(\widehat v_m<0\), and at the quarter root
\[
\operatorname{Re}\Psi_N\longrightarrow
-\sum_{m\text{ odd}}\widehat v_m^{(0)}/m
-2\sum_{m\equiv2\ (4)}\widehat v_m^{(0)}/m>0.
\]
Consequently the actual signed packet is eventually nonzero and
\[
\boxed{\lim_{N\to\infty}
(N\delta_N)^{-1}\log|U_N^\parallel|=-1.}
\tag{6}
\]
Its phase includes \(i^{N+1}\); no rank subsequence is selected.

For scope, the evaluation device for \(\mathfrak C_N/S_\rho\) is a scalar-first canonical source with the exact real negative activities \(\widehat h_m\). Its full higher-return tail is controlled by a fieldwise estimate on a complete analytic core and an original-gauge estimate of the whole field exterior. The first return is moved past every scalar pole between its original circle and a circle tending to radius \(1/2\). The pole at \(x\), every further pole \(x^k\), and the remaining inner contour are all included. Combining this return with the bare scalar normalization gives (5). The original physical source is only used through the exact projection (3); its unstable Gaussian margin is not replaced by the negative correlation source.

The full complement satisfies
\[
\sum_{\mathbf k}\prod_m(3\rho_m/4)^{k_m}
\left[\mathcal D_{N,\mathbf k}
-\frac{\mathfrak C_N}{S_\rho}s_{\mathbf k}\right]=0.
\tag{7}
\]
It still appears at the physical weights in (4). Its signed value is unestimated. Since (5) tends to zero, both added-one native quadratic pressures of \(U_N\) are those of (4). The dependence on \(|\zeta_m|\) makes this a native-slice construction; it is not inserted into a holomorphic four-charge contour.

## The actual positive correlated norm

The other companion, [correlated-contact-norm.md](correlated-contact-norm.md), addresses the norm actually required by the original one-rank inequality. With
\[
V_Z(z)=\sum_m\sqrt{g_m/m}(Z_mz^m+\overline Z_mz^{-m}),
\quad K_Z=D_xT(e^{V_Z}),\quad X=x^4=r^4,
\quad E_N=N(N-1)/2,
\]
define
\[
\mathfrak T_N=(X;X)_NX^{-E_N}
\mathbb E\|\bigwedge^N(K_Z^4)\|_1,
\]
\[
\mathfrak P_N=(X;X)_NX^{-E_N}
\mathbb E\prod_{j=0}^{N-1}s_j(K_Z^4).
\tag{8}
\]
Every source field and Hardy factor remains inside the same average. The second quantity is the largest canonical singular volume, not a selected diagonal minor.

The new complete reduction is
\[
\boxed{
\log\mathfrak T_N-\log\mathfrak P_N=o(N^2).
}
\tag{9}
\]
It holds through every rank at the prescribed slow radius, for raw and added-one logarithms. Both raw lower quadratic pressures are nonnegative.

The proof keeps every canonical state. Writing the exact four-step product as \(K_Z^4=D_XA_Z\), its full Wiener–Hopf bounds give
\[
e^{-C(Z)}X^j\le s_j(K_Z^4)\le e^{C(Z)}X^j,
\]
with \(C(Z)\) a complete geometrically weighted Gaussian norm having a uniform quadratic exponential-moment bound. For any decreasing singular sequence and \(0<\epsilon<1\),
\[
e_N(s)\le\left(\prod_{j<N}s_j\right)^{1-\epsilon}e_N(s^\epsilon).
\]
Gaussian Hölder then removes the entire canonical-state sum at logarithmic cost
\(O(\epsilon N^2+\epsilon N+(\epsilon\delta_N)^{-1})\).
Choosing \(\epsilon=\sqrt{\delta_N}\) proves (9); no state cutoff is used.

The precise remaining positive operator is
\[
H_Z=(K_Z^4)^*K_Z^4,
\qquad
\prod_{j<N}s_j(K_Z^4)
=\sup_{F^*F=I_N}\det(F^*H_ZF)^{1/2}.
\tag{10}
\]
This retains all eight Hardy steps. Its full Gaussian averaging has the exact entropy variational formula
\[
\begin{split}
\log\mathfrak P_N={}&\log(X;X)_N-E_N\log X\\
&+\sup_{\mathcal Q\ll\gamma}
\left\{\mathbb E_{\mathcal Q}
\sup_{F^*F=I_N}\tfrac12\log\det(F^*H_ZF)
-D(\mathcal Q\Vert\gamma)\right\}.
\end{split}
\tag{11}
\]
In particular a full Cameron–Martin shift by \(Nz\) pays exactly \(N^2\|z\|_2^2\). A conditional singular-volume calculation alone does not pay this cost or complete the Gaussian integral.

The companion also supplies an exact lower-test identity. For a finite head of precisions \(a_m\) with \(\operatorname{Re}a_m\ge1\), the bounded Gaussian multiplier \(e^{-\sum(a_m-1)|Z_m|^2}\) changes \(g_m\) to \(g_m/a_m\) after the fixed-rank integral. Hence
\[
\mathfrak T_N\ge\left|\prod_ma_m^{-1}\right|
\left|\mathfrak A_N^{(4)}(g_m/a_m)\right|.
\tag{12}
\]
The current on the right is the complete cyclic four-gauge integral with all contacts. Choosing the first precision to make its first regular activity real and positive produces a prospective strong-source test, but no full-cycle lower amplitude is proved. A positive common-arc contribution cannot bound that signed integral while the quarter-separated pole current remains.

## Exact contact interface and limitation

The complete all-occupation contact saddle remains zero-error equivalent to (2) on the native slice. The new [center-sewing theorem](coherent-prefix-cycle.md) further shows that every mean-zero center component is a negative endpoint component with zero pressure. Its neutral part contains
\[
e^{g_1P_1P_{-1}}\operatorname{erf}z_*,
\qquad z_*^2=g_1P_1P_{-1}+d_*^2,\quad d_*^2\ge0,
\]
and its exact complementary endpoint contains \(\operatorname{erfc}z_*\). The latter has modulus at most \(e^{-d_*^2}\). Adding it restores the same paired source as the Laguerre generating identity. All prefix domains and contacts remain; on the shrinking graph this angular debit is only subquadratic. It is not a new bound for (4).

The original one-rank inequality continues to use the positive norm in (8), whose quadratic pressure is now exactly that of (10)–(11). The signed fourth-power trace and the evaluated contact determinant are not substituted for that norm. Conversely, the positive norm is not asserted to give a sharp signed wall estimate.

## Remaining task

The completed signed result is the actual full-degree physical packet (5), with its nonzero all-rank decay (6) and exact orthogonal complement. The completed positive result is the equality of pressures (9), which removes canonical-state entropy while retaining the full weighted contact operator and Gaussian integration.

The signed value of (4), and the rate of the positive volume (10), are not evaluated. The stable-direction projection does not estimate its coherent orthogonal complement. The strong-source common-arc test does not control its complete competing cycle. Thus the intended full native rate remains open; no original four-charge coefficient entropy, equality region, or counterexample follows from this batch.
