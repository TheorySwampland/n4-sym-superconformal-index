# Period response in the finite-element strain norm

Date: 2026-10-25. The complete complex period differential for the consecutive-grid pattern differs from its real bare differential by at most \(0.016+o_M(1)\) in the finite-element strain norm. The imaginary interface contribution is \(O(\kappa\log M)\), where \(\kappa=O(M^{-1}\log M)\). This is smaller than the uniform bare margin \(0.164\) supplied by the consecutive-grid spectral calculation. Thus the actual complete period determinant is nonzero for every sufficiently large stage.

The estimate concerns the period differential on the translation quotient. It is not a small-norm comparison of the unnormalized finite-part matrix \(B_{\rm eff}\) with its bare counterpart. The invertible finite factor from [the native period reduction](finite-beta-pure-contour-period-kernel-46.md) is used only after the period determinant is established.

## Pattern, norm, and target

Put \(h=M^{-1}\), \(k=M-1\), and take the actual real seams

\[
 a_p=\frac pM\quad(1\le p<M),\qquad
 b_p=\frac p{M-1}\quad(1\le p<M-1),
 \tag{1}
\]

with charges \(+1\) and \(-1\), respectively. They alternate, their total charge is one, and zero is regular. On the real circle,

\[
 q(x)=\lfloor Mx\rfloor-\lfloor(M-1)x\rfloor,\qquad
 d(x)=\{Mx\}-\{(M-1)x\}.
 \tag{2}
\]

List the \(J=2M-3\) seams cyclically as \(x_j\). Their gaps satisfy

\[
 c h^2\le \ell_j=x_{j+1}-x_j\le Ch.
 \tag{3}
\]

The last gap crosses the regular wrapped point. For a periodic endpoint vector \(U\), let \(u\) be its continuous piecewise-linear interpolant, and define

\[
 \|U\|_X^2=\sum_j\frac{|U_{j+1}-U_j|^2}{\ell_j}
              =\int_0^1|u'|^2dx.
 \tag{4}
\]

This is a norm modulo common translation. Choose the representative \(\int_0^1u\,dx=0\), so that

\[
 \|u\|_2\le\frac1{2\pi}\|U\|_X,\qquad
 \|u\|_\infty\le C\|U\|_X.
 \tag{5}
\]

Let \(z_j=x_j+i y_j\), interpolate \(z(x)=x+i y(x)\), and assume the known filling solution lies in

\[
 \kappa=\|y'\|_\infty\le Ch\log(2M).
 \tag{6}
\]

All norms in this note use the real gaps (3), including after the interfaces have moved.

Write \(\mathcal B_ZU\) for the cumulative complete-period derivative, considered modulo a constant endpoint vector. Its consecutive differences are exactly the variations of the cyclic band masses. At real interfaces with the analytic source removed,

\[
 \mathcal B_x^{\,0}=I-\frac i\pi K_x,\qquad
 (K_xU)_j=\sum_{r\ne j}\sigma_r
 L(x_j-x_r)(U_j-U_r),\qquad
 L(s)=\log|2\sin\pi s|.
 \tag{7}
\]

An anchored cumulative primitive adds a common scalar to the right side of (7), which has zero \(X\)-norm.

## Imaginary interface response without a seam-count loss

Continue each logarithmic germ to the moving reference graph and put

\[
 e(x,s)=L(z(x)-z(s))-L(x-s).
 \tag{8}
\]

Away from \(x=s\), differentiation uses only the first derivatives of the piecewise-linear graph. For periodic distance \(r=|x-s|_{\rm circ}\),

\[
 |e|\le C\kappa,\qquad
 |\partial_x e|+|\partial_s e|\le\frac{C\kappa}{r},
 \qquad
 |\partial_x\partial_s e|\le\frac{C\kappa}{r^2}.
 \tag{9}
\]

The same bounds hold by one-sided limits at vertices. No second derivative of \(y\) is used.

Let \(f=u'\) and define

\[
 F_e(x)=\sum_r\sigma_r e(x,x_r)[u(x)-U_r].
 \tag{10}
\]

Its values at the seams are \((K_Z-K_x)U\). Its derivative is

\[
 F_e'=
 \left(\sum_r\sigma_r e(x,x_r)\right)f(x)
 +\sum_r\sigma_r\partial_xe(x,x_r)
                   [u(x)-U_r].
 \tag{11}
\]

The first coefficient is bounded by \(C\kappa\log(2M)\). Pair neighboring opposite charges before estimating: a pair of width \(b\) at distance \(r\ge2h\) contributes \(C\kappa b/r\), and the paired intervals are disjoint. There are only boundedly many seams within distance \(O(h)\) of any point, because each charge class is a uniform grid. The unpaired term is bounded by \(C\kappa\).

For the second term of (11), differentiate a far pair with respect to its source location. Its absolute contribution is bounded by an integral over that pair of

\[
 C\kappa\left[
 \frac{|u(x)-u(s)|}{r^2}+\frac{|f(s)|}{r}
 \right].
 \tag{12}
\]

After writing \(u(x)-u(s)\) as an integral of \(f\), both resulting convolution majorants have \(L^1\) norm \(C\kappa\log(2M)\). The nearby terms have a uniform \(L^2\) bound \(C\kappa\|f\|_2\): use the anchored Hardy averaging inequality for
\((u(x)-U_r)/(x-x_r)\), and the bounded overlap of the \(O(h)\) neighborhoods. The short gaps \(O(h^2)\) do not add a factor \(M\).

The derivative of the linear interpolant of nodal values is the band-average projection of the ordinary derivative. That projection is an \(L^2\) contraction. Therefore

\[
 \boxed{
 \|K_Z-K_x\|_{X\to X}\le C\kappa\log(2M)=o_M(1).
 }
 \tag{13}
\]

This is an operator estimate, rather than an entrywise estimate summed over \(J\) seams.

The same argument with \(e\) replaced by \(L\) gives a useful companion estimate:

\[
 \|K_Z\|_{X\to X}\le C\log(2M).
 \tag{14}
\]

For its multiplier term, the band average of \(|\sum\sigma_rL(z-z_r)|^2\) is at most \(C\log^2(2M)\); the shortest gap is \(ch^2\). The remaining term uses (12) without \(\kappa\).

## A sharp moment derivative bound

At the real ideal pattern,

\[
 \|d\|_2^2=\frac16\left(1-\frac1{M(M-1)}\right)\le\frac16.
 \tag{15}
\]

The exact moment derivative in an arbitrary complex endpoint direction is

\[
 Dd_n[U]=\sum_j\sigma_jU_j e^{-2\pi inx_j}.
 \tag{16}
\]

Since \(\sum\sigma_j\delta_{x_j}=1-d'\), integration by parts gives

\[
 Dd_n[U]=u_n+\int_0^1d(x)
       [u'(x)-2\pi in u(x)]e^{-2\pi inx}dx.
 \tag{17}
\]

Thus, for \(n\ne0\),

\[
 \boxed{
 |Dd_n[U]|\le A_{|n|}\|U\|_X,\qquad
 A_n=\frac1{2\pi n}+\frac{n+1}{\sqrt6}
       <0.49(n+1).
 }
 \tag{18}
\]

The corresponding zero-mode bound is \(|Dd_0[U]|\le\|U\|_X/\sqrt6\). The directional vector need not have a small Lipschitz norm.

On the graph (6), the exact identity becomes

\[
 Dd_n[U]=\int_0^1
 \left\{z'u+d[u'-2\pi in z'u]\right\}
 e^{-2\pi in z(x)}dx.
 \tag{19}
\]

Consequently (18) changes only by
\(C\kappa(1+|n|)^2e^{2\pi|n|\|y\|_\infty}\|U\|_X\).
The exponential source coefficients absorb this polynomial and the small graph-height factor.

## The analytic source response

Use the exact complete decomposition

\[
 \rho=\rho_0+aHd+\sigma,\qquad
 \rho_0=1+iHd,
 \tag{20}
\]

from complete filling, and set \(K=h_\delta+v_\delta'\). The leading analytic response is

\[
 (D\sigma[U])_n=\alpha_n Dd_n[U]+\mathcal E_n[U],
 \tag{21}
\]

where

\[
 \alpha_n=
 \frac{-i\operatorname{sgn}(n)
 [K_n\operatorname{sgn}(n)-(h_\delta')_n]}
 {2\pi[1+i\operatorname{sgn}(n)K_n/(2\pi)]}.
 \tag{22}
\]

Its coefficient majorants are

\[
 |\alpha_n|\le\frac{c_n}{1-k_n},\qquad
 c_n=\left[\frac{1.02}{2\pi n}+4.32\right]\eta^n,\qquad
 k_n=\left[\frac{1.02}{2\pi n}+3.3\right]\eta^n,
 \qquad \eta\le\frac1{400}.
 \tag{23}
\]

In particular \(c_n/(1-k_n)<4.53\eta^n\). Parseval, (18), and both Fourier signs give

\[
 \begin{aligned}
 \|\alpha_nDd_n[U]\|_{\ell^2_n}
 &\le
 \left(2\sum_{n\ge1}
       \left[\frac{c_n}{1-k_n}A_n\right]^2\right)^{1/2}
       \|U\|_X\\
 &<0.016\,\|U\|_X.
 \end{aligned}
 \tag{24}
\]

This strict decimal bound follows from the elementary series
\[
 \sum_{n\ge1}(n+1)^2r^n
       =\frac{r(4-3r+r^2)}{(1-r)^3},
 \qquad r\le\frac1{160000},
\]
and the rational bounds \(4.53\) and \(0.49\) above. It does not rely on a numerical spectral computation.

For completeness, the remainder in (21) has a uniform directional bound

\[
 \|\mathcal E[U]\|_{\rm an}=o_M(1)\|U\|_X,\qquad
 \|Da[U]\|_{\rm an}\le C\|U\|_X.
 \tag{25}
\]

These estimates must be obtained from the analytic coefficient equations, not by differentiating a bound in the graph Lipschitz norm. The required coefficient facts are exact:

\[
 (\rho_0)_n=\operatorname{sgn}(n)d_n,\qquad
 (dHd)_n=-i\sum_{m=1}^{n-1}d_m d_{n-m}
                  -i d_0d_n\quad(n>0),
 \tag{26}
\]

with the conjugate-sign version for negative \(n\). At the real ideal pattern, \(d_0=0\) and \(d_n=0\) for \(0<|n|<M-1\). On (6), every fixed exponentially weighted low-moment norm of \(d\) is \(o_M(1)\). Differentiate the analytic closure for \(a,\sigma,\rho,d\rho\) using (18)–(19). Every omitted product in (21) retains one such small baseline moment or one small analytic coefficient after differentiation. The convolution multipliers decay geometrically, so they absorb the polynomial \(n\)-bounds in (19). The complete coefficient resolvent stays uniformly invertible. This proves (25) without a factor \(\|U\|_{\rm Lip}\), which could be as large as \(M\|U\|_X\).

An analytic density response \(\tau\) produces cumulative band integrals with

\[
 \sum_j\frac{\left|\int_{z_j}^{z_{j+1}}\tau(z)dz\right|^2}{\ell_j}
       \le(1+o_M(1))\|\tau\circ z\|_2^2.
 \tag{27}
\]

The graph differs from the real circle by \(o_M(1)\) in this analytic coefficient estimate. Endpoint advection of the baseline \(\sigma\) contributes at most
\(C\|\sigma\|_{C^1}\|U\|_X=o_M(1)\|U\|_X\).
Equations (24)–(27) therefore bound the entire \(\sigma\)-period response by
\((0.016+o_M(1))\|U\|_X\).

## The oscillatory multiplier has a small period response

The term \(aHd\) in (20) is not analytic as a density. Its small response follows from band averaging, with the logarithmic endpoint cancellation retained.

Put

\[
 p(x)=Hd(z(x))z'(x).
 \tag{28}
\]

At the fixed base graph, \(\|p\|_2\le C\), and the bare filling estimate gives

\[
 \max_j\frac1{\ell_j}
 \left|\int_{x_j}^{x_{j+1}}p(x)dx\right|
       \le C(h+\kappa)\log(2M).
 \tag{29}
\]

Under a piecewise-linear endpoint motion \(u\), its material derivative is exactly

\[
 \boxed{
 Dp[U]=-\frac1\pi\partial_x
 \left[\sum_r\sigma_r
 L(z(x)-z_r)(u(x)-U_r)\right].
 }
 \tag{30}
\]

All moving-endpoint logarithms cancel before this derivative is estimated. The same proof as (14) gives the stronger, unprojected bound

\[
 \|Dp[U]\|_2\le C\log(2M)\|U\|_X.
 \tag{31}
\]

For the period derivative of \(ap\), the term \(aDp[U]\) is bounded by
\(C\|a\|_\infty\log(2M)\|U\|_X=o_M(1)\|U\|_X\).
The advection term \(a'u\,p\) is bounded by
\(C\|a'\|_\infty\|U\|_X\).

The remaining term is \(Da[U]\,p\), where \(Da[U]\) is analytic. On each band subtract its value at the left endpoint. Its constant part uses (29), while its variation is at most
\(Ch\|Da[U]\|_{C^1}\). Jensen's inequality then yields

\[
 \|\text{band-average projection of }Da[U]p\|_2
 \le C[(h+\kappa)\log(2M)+h]\|U\|_X=o_M(1)\|U\|_X.
 \tag{32}
\]

This proves that the entire \(aHd\)-period derivative is \(o_M(1)\) in the \(X\)-norm. It does not assert that the derivative density itself is exponentially small or pointwise small at a seam.

Combining the two source terms gives

\[
 \boxed{
 \|\mathcal B_Z-\mathcal B_Z^{\,0}\|_{X\to X}
       \le0.016+o_M(1).
 }
 \tag{33}
\]

At real ideal endpoints the baseline source correction is exponentially small, as proved in [the source-gap note](finite-beta-consecutive-grid-source-gap-47.md). The derivative in an arbitrary direction has low moments (18), so the constant \(0.016\) in (33) must not be replaced by an exponentially small quantity.

## Consequence for the complete period determinant

The [consecutive-grid bare calculation](finite-beta-pure-circular-period-inverse-47.md) supplies

\[
 \operatorname{Re}\langle U,\mathcal B_x^{\,0}U\rangle_X
       \ge c_*\|U\|_X^2,
 \qquad
 c_*=1-\frac{1+\sqrt{1+\pi^2/6}}{\pi}>0.164.
 \tag{34}
\]

This note uses that spectral result as its input; it does not repeat its Hardy-space argument. Equations (13) and (33) imply

\[
 \boxed{
 \operatorname{Re}\langle U,\mathcal B_ZU\rangle_X
 \ge[\,c_*-0.016-o_M(1)\,]\|U\|_X^2.
 }
 \tag{35}
\]

For every sufficiently large \(M\), the right side is at least \(0.14\|U\|_X^2\). Thus the complex complete period differential is invertible on the translation quotient, with inverse norm at most \(1/0.14\).

In the notation of the native reduction, the representative compatible with this quotient is

\[
 B_{\rm per}=(I+D)^{-1}B_{\rm eff}
                   =-Q^{-1}D\Psi.
 \tag{36}
\]

It sends the translation vector to itself. Its consecutive differences are the period response estimated above. No small bound for \(I+D\) is required: its established invertibility transfers (35) to \(\det B_{\rm eff}\ne0\). The physical regulator limit still retains the complete analytic source.

## A sharper bound for the solved interface height

The [exact bare imaginary forcing for the ideal pattern](finite-beta-consecutive-grid-positive-construction-47.md) has \(X\)-norm and supremum at most \(Ch\), while the baseline complete-source period defect is \(O(\eta^{M-1})\) in the same norms. These are the separate construction and source-gap inputs.

Along the known Lipschitz-ball solution path \(x+i s y\), the imaginary derivative in a real height direction equals the identity plus an operator of \(X\)-norm at most \(0.016+o_M(1)\): at the real configuration the bare matrix \(K_x\) is real, and the remaining bounds are (13) and (33). Integrating the reality equation and absorbing that correction gives

\[
 \boxed{
 \|y\|_X+\|y\|_\infty\le Ch.
 }
 \tag{37}
\]

The reflection and pinned normalization remove the additive height constant. This does not replace the known \(\|y'\|_\infty=O(h\log M)\) bound used in the geometry estimates.

Integrating (19) along this height path and using (37) improves the analytic coefficient bounds to
\(\|a\|_{\rm an}+\|\sigma\|_{\rm an}=O(h)\).
The positive inverse arcs have height \(O(h)\) relative to their endpoint graph, so the assembled complete contour also has total height \(O(h)\).

The completed result is a uniform finite-element estimate for the actual complex period response, sufficient to preserve the new bare margin. Its particle consequence uses the separate native reduction and the actual discrete seam and global inverse arguments; no finite-rank conclusion is inferred from the response estimate alone.
