# Paired period at the fifth root and its regulated transfer

Date: 2026-10-27. Batch 58. The complete two-scalar paired current has an exact residual-rank factorization when the scalar parameter is first put at the fifth root and the auxiliary string parameter is held outside one. At the actual simultaneous regulator, every paired degree can instead be summed exactly in the scalar channel. That sum is uniformly bounded and tends to one for an extensive core with a string of length \(o(N)\).

The two statements cannot be identified by an ordinary analytic perturbation around the root. An explicit scalar contact pole lies much closer to that root than the prescribed regulator, and the scalar quadratic jet grows while its complete sum remains bounded. The [complete-source fundamental-response calculation](scalar-full-face-fundamental-response-58.md) supplies a separate signed bound, including an original coefficient estimate, for the first paired degree with the full physical source. Neither calculation yet bounds the complete regulated paired sum with that source.

## Physical current

Keep the original two-scalar face, the actual rank regulator, and the normalization of [the complete paired current](scalar-full-face-paired-current-57.md):
\[
\begin{gathered}
f=x+u-xu,\qquad g=(1-x)u,\qquad
y=x^{-1},\qquad a=xu,\qquad u=ya,\\
x_N=\zeta e^\delta,\qquad y_N=\omega e^{-\delta},\qquad
\zeta=e^{2\pi i/5},\quad \omega=\zeta^{-1},\quad
\delta=\kappa/N^2,\\
N=n+\ell,\qquad 5\mid\ell,\qquad
X_N=x_N^\ell=e^{\delta\ell}.
\end{gathered}
\tag{1}
\]
The variable \(a\) is an auxiliary Macdonald nome, not an original derivative fugacity. On a fixed strict face disk, \(|a|\le\rho<1\). Put
\[
\begin{aligned}
\mathcal Z_n[F](y,a)
&=\mathcal L_{n,y}[\mathcal A_g F],&
\mathcal A_g&=\operatorname{PE}[g(P_1P_{-1}-1)],\\
\mathscr P_n^{\rm out}[F]
&=y^{E_n}\mathcal Z_n[F],&
E_n&=n(n-1)/2,
\end{aligned}
\tag{2}
\]
where \(\mathcal L_{n,y}[1]=1\). The full scalar and regular interaction of a string with its singleton core is
\[
\begin{aligned}
\mathcal R_X(t)
&=X^{-1}
\frac{(1-t)(1-Xyt)(1-Xyat)(1-a/t)}
{(1-Xt)(1-yt)(1-yat)(1-a/(Xt))},\\
\mathcal V_X(W)&=\operatorname{CT}_z\prod_{i=1}^n
\mathcal R_X(z/w_i).
\end{aligned}
\tag{3}
\]
For \(|y|<1\), \(|a|<1\), and real \(X>1\), the center contour may have any radius between \(X^{-1}\) and \(\min(|y|^{-1},|ya|^{-1})\). The inner poles are at \(w_i/X\) and \(aw_i/X\). Consequently a radius \(X^{-1}<r<1\) continues (3) to \(y=\omega\) at fixed \(X>1\), without crossing a center pole.

## Complete-source formula at the exact root

Write \(n=5M+s\), \(0\le s\le4\). The normalized scalar functional has the following exact boundary evaluation for a symmetric analytic gauge test function \(F\):
\[
\mathcal L_{n,\omega}[F]
=\operatorname{CT}_{c_1,\ldots,c_M}
\mathcal L_{s,\omega}
\left[F\left(W_s\cup
\bigcup_{j=1}^M\{c_j,\omega c_j,\ldots,\omega^4c_j\}\right)\right].
\tag{4}
\]
The left side is the analytic boundary value of the normalized functional. Formula (4) is the normalized form of the cycle-residue calculation in [the scalar boundary analysis](scalar-boundary.md). In the scalar Cauchy determinant, exactly \(M\) cycles of length five can achieve the highest pole order. Their residue imposes the displayed five-element alphabets and leaves uniform center integrals. Dividing by the scalar vacuum gives coefficient one, since both sides of (4) send \(F=1\) to one. The proof for Laurent monomials extends to analytic tests by their absolutely convergent Laurent series at fixed rank.

Every complete five-cycle has \(P_j=0\) unless \(5\mid j\). At \(y=\omega\), the physical source satisfies \(g_j=u^j-a^j=0\) for \(5\mid j\). Thus \(\mathcal A_g\) decouples completely from those cycles, including their cross interactions. Its SU subtraction remains on the residual alphabet. For residual rank zero use
\[
\mathcal Z_0[1](\omega,a)
=\operatorname{PE}[-g]
=\frac{1-\omega a}{1-a},
\qquad \mathcal V_X(\varnothing)=1.
\tag{5}
\]

For one complete cycle, put \(D=X^5\), \(A=a^5\), and \(w=(z/c)^5\). Multiplication of all five factors in (3) gives
\[
\prod_{j=0}^4\mathcal R_X\left(\frac z{\omega^jc}\right)
=D^{-1}
\frac{(1-DAw)(1-A/w)}{(1-Aw)(1-A/(Dw))}.
\tag{6}
\]
The scalar factors cancel in this product; the regular source does not. On the stated center annulus, both geometric expansions converge. Their constant term is
\[
H(X,a)
=X^{-5}\left[1+
\frac{(X^5-1)^2a^{10}}{X^5-a^{10}}\right].
\tag{7}
\]
It is independent of \(z\) and of the residual gauge alphabet. Applying (4), integrating the cycle centers, and then taking the original center constant term proves
\[
\boxed{
\mathcal Z_n[\mathcal V_X](\omega,a)
=H(X,a)^M\mathcal Z_s[\mathcal V_X](\omega,a),
\qquad X>1.
}
\tag{8}
\]
All physical source orders and both factors of the pair (3) remain in (8). This identity takes \(y\) to the root with \(X\) fixed. It is not an estimate at \((y_N,X_N)\).

For \(X=e^\epsilon\), \(\epsilon\downarrow0\), the explicit cycle multiplier satisfies, uniformly on \(|a|\le\rho<1\),
\[
H(e^\epsilon,a)
=e^{-5\epsilon}\{1+O_\rho(\epsilon^2)\}.
\tag{9}
\]
In particular the product of the complete-cycle multipliers has logarithmic modulus \(O_\rho(n\epsilon+n\epsilon^2)\). This statement alone does not compare the regulated extensive-core current with the right side of (8).

## Exact scalar-channel sum at the actual regulator

Set \(u=a=0\) in the physical source, keeping the full scalar pair from (3). Denote the resulting current by
\[
R_n(y,X)=\mathcal L_{n,y}[\mathcal V_X^{\rm sc}],
\qquad
\mathcal R_X^{\rm sc}(t)
=X^{-1}\frac{(1-t)(1-Xyt)}{(1-Xt)(1-yt)}.
\tag{10}
\]
For \(x=y^{-1}\), define
\[
Q_{n,k}(x)=\frac{(x;x)_n}{(x;x)_{n-k}}
=\prod_{j=n-k+1}^n(1-x^j),
\qquad Q_{n,0}=1.
\tag{11}
\]
Then the complete signed scalar sum is the finite rational function
\[
\boxed{
R_n(y,X)
=X^{-n}(1-X)\sum_{k=0}^n
\frac{Q_{n,k}(x)}{1-Xx^k}.
}
\tag{12}
\]
This evaluates every paired degree, rather than truncating the expansion in \(X-1\).

Here is a direct determinant proof. Give the distinguished center row scalar parameter \(X\), and give the \(n\) singleton rows parameter \(x\). For \(v_0=z\), \(v_i=w_i\), write
\[
K_{ij}=\frac1{1-t_i v_i/v_j},
\qquad t_0=X,\quad t_1=\cdots=t_n=x.
\tag{13}
\]
In the exterior chamber, each permutation cycle contributes \((1-\prod_{i\in C}t_i)^{-1}\) after its permutation sign and geometric-index sum are combined. If the distinguished cycle contains \(k\) singleton labels, there are \(n!/(n-k)!\) choices of its ordered labels. The remaining scalar determinant has constant term \((n-k)!/(x;x)_{n-k}\). Hence
\[
\operatorname{CT}_{z,W}\det K
=n!\sum_{k=0}^n
\frac1{(x;x)_{n-k}(1-Xx^k)}.
\tag{14}
\]
The weighted Cauchy product formula also gives
\[
\det K
=\frac{X^n}{1-X}
\det\left[\frac1{1-xw_i/w_j}\right]
\prod_{i=1}^n\mathcal R_X^{\rm sc}(z/w_i).
\tag{15}
\]
Multiplying its constant term by \((x;x)_n/n!\) is exactly the normalized scalar functional \(\mathcal L_{n,y}\), by the scalar inversion identity recalled in [batch 56](scalar-fifth-root-conditioning-obstruction-56.md). Equations (14)--(15) prove (12) for actual common-circle integrals and then as a rational identity in the auxiliary \(X\).

The regulated estimate is
\[
\boxed{
R_n(y_N,X_N)
=X_N^{-n}+O_\kappa\!\left(\frac{n+\ell}{N^2}\right)
=e^{-\kappa n\ell/N^2}+O_\kappa(N^{-1}).
}
\tag{16}
\]
It holds uniformly for \(n+\ell=N\), \(5\mid\ell\), and sufficiently large \(N\). For an extensive core with \(\ell=o(N)\), it implies
\[
R_n(y_N,X_N)=1+O_\kappa(\ell/N+N^{-1}).
\tag{17}
\]
Thus the actual scalar-normalized exterior insertion obeys
\(\mathscr P_n^{\rm out}[\mathcal V_{X_N}^{\rm sc}]
=y_N^{E_n}\{1+o(1)\}\) in that regime.

To prove (16), put \(\epsilon=\delta\ell\). The factors in (11) satisfy
\[
|Q_{n,k}(x_N)|
\le C_\kappa^k(\delta n)^{A_n(k)},
\qquad
A_n(k)=\left\lfloor\frac n5\right\rfloor
-\left\lfloor\frac{n-k}5\right\rfloor.
\tag{18}
\]
For a multiple of five, \(|1-x_N^j|\le C_\kappa\delta n\); all other factors are bounded by a constant. For \(5\nmid k\), the denominator in (12) stays a fixed distance from zero, so
\[
\left|\frac{1-X_N}{1-X_Nx_N^k}\right|
\le C_\kappa\epsilon.
\tag{19}
\]
For \(k=5j>0\), monotonicity of \((e^t-1)/t\) instead gives
\[
0<\frac{X_N-1}{X_Ne^{\delta k}-1}
\le\frac\ell{\ell+k}\le1,
\qquad A_n(5j)=j.
\tag{20}
\]
Grouping the terms in blocks of five makes their majorant geometric with ratio \(C_\kappa^5\delta n=O_\kappa(N^{-1})\). The positive multiples of five contribute \(O_\kappa(\delta n)\), and the other positive indices contribute \(O_\kappa(\epsilon)\). The \(k=0\) term is exactly \(X_N^{-n}\). This proves (16), retaining all \(k\le n\).

## Large jet and nearby contact pole

The scalar example gives an exact obstruction to a uniform finite-order expansion of the complete pair. At fixed \(|y|<1\), the paired series gives
\[
R_n(y,X)
=X^{-2n}\left[
1+(X-1)^2S_n(y)+O((X-1)^3)\right],
\qquad
S_n(y)=\sum_{j\ge1}y^j\mathcal L_{n,y}[P_jP_{-j}].
\tag{21}
\]
Differentiating the exact scalar partition function \((y;y)_n^{-1}\) yields
\[
S_n(y)=\sum_{k=1}^n\frac{k y^k}{1-y^k}.
\tag{22}
\]
At the actual fifth-root regulator,
\[
S_n(y_N)=\frac{\lfloor n/5\rfloor}{\delta}+O_\kappa(n^2).
\tag{23}
\]
Each multiple of five contributes \(\delta^{-1}+O(k)\); the remaining denominators are uniformly separated from zero. When \(n\sim N\), the displayed quadratic contribution has magnitude comparable to
\[
(X_N-1)^2S_n(y_N)
\sim\frac{\kappa\ell^2}{5N}.
\tag{24}
\]
It can diverge for \(\sqrt N\ll\ell\ll N\), although the complete signed current tends to one by (17). The higher paired degrees cannot be discarded on this scale.

There is also a precise obstruction to transferring (8) through a disk about \(y=\omega\). Fix real \(X=e^\epsilon>1\), take \(n\ge5\), and set
\[
k_*=5\left\lfloor\frac n5\right\rfloor,
\qquad y_* =\omega X^{1/k_*}.
\tag{25}
\]
The \(k=k_*\) denominator in (12) vanishes at \(y_*\). Every other denominator is nonzero there, because its modulus condition would force \(k=k_*\). Also every factor of \(Q_{n,k_*}(y_*^{-1})\) is nonzero, since \(|y_*^{-1}|<1\). Therefore the meromorphic current has an actual simple pole at \(y_*\), with
\[
\left|\log\frac{y_*}{\omega}\right|
=\frac\epsilon{k_*}.
\tag{26}
\]
For \(\epsilon=\delta\ell\) and an extensive core, this distance is \(\asymp\delta\ell/n\). It is smaller than the displacement \(\delta\) from \(\omega\) to the prescribed \(y_N\) by the factor \(\ell/n\to0\). Thus no Taylor disk centered at the root and free of scalar contact poles reaches the actual regulator in that regime. The pole is outward from the root; the assertion concerns the radius of such a disk, not an unavoidable pole on the inward radial path.

This scalar pole also occurs in the constant transverse coefficient of the full-source current. Its residue is nonzero at \(a=0\), so it does not cancel identically after restoring the physical source; for each fixed finite rank and auxiliary \(X\), it persists for generic sufficiently small \(a\). No uniform lower bound on its residue at an arbitrary fixed nonzero source is claimed.

## Remaining full-source step

Equation (8) evaluates the complete physical insertion at the exact root with a separate auxiliary parameter. Equation (16) controls the actual simultaneous regulator for the scalar channel, and demonstrates the cancellation of all large scalar jets. The [companion response theorem](scalar-full-face-fundamental-response-58.md) establishes a full-source estimate for paired degree one after the signed extensive-core contraction:
\[
\left|y_N^{E_n}X_N^{-2n}\frac{y_N}{X_N}
(1-X_N)^2(1+a)^2
\mathcal Z_n[P_1P_{-1}](y_N,a)\right|
\le C_{\rho,\kappa}\frac{\ell^2}{N^4}.
\tag{27}
\]
Its original scalar-weighted coefficient norm through transverse degree \(K\) is bounded by \(\exp[O(n+\sqrt{n(K+1)})]\), so \(K=O(N^2)\) has subquadratic logarithmic cost. The same response is nonzero at both extensive-core remainder-two vacuum zeros. That statement concerns the actual first paired channel; further channels can still cancel it.

What remains is a uniform estimate for the complete physical-source contraction of every paired degree at \((y_N,X_N)\), or an original coefficient estimate after those degrees have been assembled. The nearby poles and the exact scalar example require a summation that retains their cancellations. None of the formulas here establishes that full-source estimate, the complete signed composition bound, or the original four-charge capture proposition.
