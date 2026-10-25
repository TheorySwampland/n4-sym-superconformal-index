# Consecutive-grid filling and positive contour

Date: 2026-10-25. The two consecutive uniform grids give an explicit endpoint-protected pure-color pattern. Its bare density is one sine ratio, its interface filling defect has an exact nodal formula, and that defect has finite-element strain \(O(M^{-1})\), stronger than its \(O(M^{-1}\log M)\) Lipschitz bound. The imaginary filling construction and the positive-arc construction apply to this pattern after the hypotheses verified below.

This note supplies the construction and action input for the separate period-spectrum calculation. It does not infer complex period injectivity from the imaginary filling derivative. The [bare filling argument](finite-beta-fast-mixture-imaginary-interface-45.md), [complete-source filling argument](finite-beta-fast-mixture-complete-source-filling-45.md), and [positive-arc construction](finite-beta-pure-band-positive-contour-45.md) are used as established inputs; their certificates are not repeated.

## Exact interlacing pattern

Let \(M\ge3\), \(h=M^{-1}\), and set

\[
 a_p=\frac pM\quad(1\le p\le M-1),
 \qquad b_p=\frac p{M-1}\quad(1\le p\le M-2).
\tag{1}
\]

For notation put \(b_0=0\), \(b_{M-1}=1\). The positive charges are at the \(a_p\), and the negative charges are at the interior \(b_p\). They interlace strictly. The corresponding binary function and its lifted coordinate are

\[
 \boxed{
 q_M(x)=\lfloor Mx\rfloor-\lfloor(M-1)x\rfloor\in\{0,1\},
 \qquad d_M(x)=x-q_M(x)=\{Mx\}-\{(M-1)x\}.
 }
\tag{2}
\]

Thus \(q_M=1\) on \((a_p,b_p)\), \(1\le p\le M-1\), and \(q_M=0\) on \((b_p,a_{p+1})\), \(0\le p\le M-2\). The first band is color zero and the last is color one. Their lengths are \(h\), so there is no wrapped logarithmic seam. Every other width is one of

\[
 b_p-a_p=\frac{p}{M(M-1)},
 \qquad a_{p+1}-b_p=\frac{M-1-p}{M(M-1)}.
\tag{3}
\]

In particular the shortest band has width \(1/[M(M-1)]\), and every width is at most \(h\). There are \(2M-3\) true seams, with alternating charges, total charge one, and the same neighboring-pair structure as in the preceding filling theorem.

On the block \(I_p=(p/M,(p+1)/M)\), the duty is

\[
 \theta_p=\frac p{M-1},\qquad
 \int_{I_p}d_M(x)dx
 =h^2\left(\frac12-\frac p{M-1}\right).
\tag{4}
\]

Unlike the preceding pattern, the middle block errors do not vanish. They are uniformly \(O(h^2)\), including the two endpoint blocks. Reflection gives the exact identities

\[
 q_M(1-x)=1-q_M(x),\qquad
 d_M(1-x)=-d_M(x),\qquad \int_0^1d_M=0.
\tag{5}
\]

The primitive of \(d_M\) has supremum norm \(O(h)\), either by summing (4) and estimating within a block, or by integrating the two fractional parts in (2). No modification at the wrapped point is necessary.

## Bare sine ratio and Fourier data

Write

\[
 L(x)=\log|2\sin\pi x|,\qquad
 G(x)=\int_0^x L(s)ds.
\tag{6}
\]

The function \(G\) is odd, continuous, and one-periodic. The finite sine product on each grid gives

\[
 \sum_{p=1}^{M-1}L(x-a_p)
 -\sum_{p=1}^{M-2}L(x-b_p)
 =\log\left|\frac{\sin\pi Mx}{\sin\pi(M-1)x}\right|.
\tag{7}
\]

Consequently the bare stationary density and its pinned cumulative mass are exactly

\[
 \boxed{
 \rho_{0,M}(x)=1-\frac i\pi
 \log\left|\frac{\sin\pi Mx}{\sin\pi(M-1)x}\right|,
 }
\tag{8}
\]

\[
 \boxed{
 \Phi_{0,M}(x)=x-\frac i\pi
 \left[\frac{G(Mx)}M-
 \frac{G((M-1)x)}{M-1}\right].
 }
\tag{9}
\]

These are the physical real band germs. Subsequent complex continuation is bandwise, with the same logarithmic branch convention as the earlier construction.

For the Fourier convention \(d_n=\int_0^1d(x)e^{-2\pi inx}dx\), equation (2) gives

\[
 \boxed{
 (d_M)_0=0,\qquad
 (d_M)_n=
 \frac{(M-1)\mathbf1_{M-1\mid n}-M\mathbf1_{M\mid n}}
 {2\pi i n}\quad(n\ne0).
 }
\tag{10}
\]

Thus every nonzero mode below \(M-1\) vanishes exactly. This is useful input for the separate complete-source gap calculation. Only the weaker consequence that each fixed Fourier mode tends to zero is needed for the action statement below.

The density does not converge strongly to one in \(L^2\). Orthogonality of the Fourier modes, including their common multiples, gives

\[
 \|\rho_{0,M}-1\|_2^2=\|d_M\|_2^2
 =\frac16-\frac1{6M(M-1)}.
\tag{11}
\]

For example, the covariance of the two centered fractional parts is \(1/[12M(M-1)]\); their individual variances are \(1/12\). The relevant convergence is bounded weak \(L^2\) convergence, with the color information retained.

## Exact band defect

Define

\[
 J(t)=\int_0^1\log\sin(\pi t u)\,du,
 \qquad 0<t\le1.
\tag{12}
\]

For a color-one band \((a_p,b_p)\), use \(t=p/(M-1)\). For a color-zero band \((b_p,a_{p+1})\), use \(t=(M-1-p)/(M-1)\). Substitution into (8), including both outer bands with \(t=1\), gives

\[
 \boxed{
 \frac1{|I|}\int_I
 \log\left|\frac{\sin\pi Mx}{\sin\pi(M-1)x}\right|dx
 =J(t)-J((1-h)t).
 }
\tag{13}
\]

For instance, on \((a_p,b_p)\) put \(x=a_p+(b_p-a_p)u\). The numerator is \(|\sin\pi t u|\), while the denominator is \(|\sin\pi(1-h)t(1-u)|\); reversing \(u\) in the denominator proves the formula. The color-zero calculation reverses numerator and denominator arguments within the interval in the same way and gives the displayed difference again.

Differentiating the integral after the substitution \(v=tu\) shows

\[
 |tJ'(t)|\le C[1+|\log(1-t)|].
\tag{14}
\]

The estimate at \(t=0\) follows by subtracting \(\log(\pi tu)\); the only remaining singularity at \(t=1\) is logarithmic. Integrating (14) over \([(1-h)t,t]\), with the integrable endpoint singularity when \(t=1\), yields

\[
 \boxed{
 \max_I\frac{|\operatorname{Im}\int_I\rho_{0,M}dx|}{|I|}
 \le Ch\log(2M).
 }
\tag{15}
\]

This direct calculation covers the shortest bands without a frozen-duty pointwise approximation. Alternatively, the remote-block proof of the preceding filling theorem still works: subtracting the constant cotangent kernel handles the zero-mean part of each block, while (4) contributes at most \(Ch^2/R\) from a block at distance \(R\). Summing these new constant-kernel contributions gives \(Ch\log M\), the same order. Exact middle-block mean matching is therefore unnecessary.

## Exact nodal defect and finite-element strain

Let \(P=-\operatorname{Im}\Phi_{0,M}\), evaluated at the ordered seams and the pinned endpoints, and interpolate these values linearly. Formula (9) gives

\[
 \boxed{
 P(a_p)=\frac{G(a_p)}{\pi(M-1)},
 \qquad P(b_p)=\frac{G(b_p)}{\pi M},
 \qquad P(0)=P(1)=0.
 }
\tag{16}
\]

In particular \(\|P\|_\infty\le Ch\). Define the real-reference finite-element strain by

\[
 \|v\|_{\mathrm{FE}}^2
 =\sum_I\frac{|v(I_+)-v(I_-)|^2}{|I|}
 =\int_0^1|v_{\mathrm{lin}}'(x)|^2dx.
\tag{17}
\]

The slope of \(P\) on a color-one band is exactly

\[
 \frac{P(b_p)-P(a_p)}{b_p-a_p}
 =\frac1{\pi M}\fint_{a_p}^{b_p}L(x)dx
 -\frac{G(a_p)}{\pi p},
 \qquad 1\le p\le M-1.
\tag{18}
\]

On a color-zero band it is

\[
 \frac{P(a_{p+1})-P(b_p)}{a_{p+1}-b_p}
 =\frac1{\pi(M-1)}\fint_{b_p}^{a_{p+1}}L(x)dx
 +\frac{G(b_p)}{\pi(M-1-p)},
 \quad0\le p\le M-2.
\tag{19}
\]

Jensen's inequality bounds the total energy of the averaged-\(L\) terms by \(Ch^2\|L\|_2^2\). The remaining color-one contribution is

\[
 \frac1{\pi^2M(M-1)}
 \sum_{p=1}^{M-1}\frac{|G(p/M)|^2}{p}\le Ch^2.
\tag{20}
\]

Indeed, \(G(x)=O(x[1+|\log x|])\) at zero, and the Riemann sums for \(G(x)^2/x\) remain bounded. Reflection gives the same estimate for (19). Thus

\[
 \boxed{
 \|P\|_{\mathrm{FE}}+\|P\|_\infty\le Ch,
 \qquad \|P\|_{\mathrm{Lip}}\le Ch\log(2M).
 }
\tag{21}
\]

The finite-element estimate concerns the initial forcing vector. An estimate for the full displaced period-response operator is a separate assertion; (21) does not identify the Lipschitz contraction norm with that operator's energy norm.

## Imaginary filling transfer

The exact bare period map is unchanged when the interface locations are replaced by (1):

\[
 \mathcal F_j(z)=z_j-\frac i\pi\sum_k c_k
 [G(z_j-z_k)-G(-z_k)].
\tag{22}
\]

Here \(G\) denotes the appropriate holomorphic germ away from integer arguments, and a self argument is identically zero. Its real cumulative filling derivative satisfies

\[
 D_y\operatorname{Im}\mathcal F_j(x+iy)\big|_{y=0}[V]=V_j.
\tag{23}
\]

The paired nonlinear estimate from the earlier filling theorem uses only neighboring opposite charges of separation at most \(h\), one unpaired positive charge, and minimum band width at least \(ch^2\). All three hold by (1)–(3). For \(\kappa=\|y\|_{\mathrm{Lip}}\), its exact remainder therefore obeys

\[
 \|\mathcal R(y)\|_{\mathrm{Lip}}\le C\kappa^2\log(2M),
 \qquad
 \operatorname{Lip}_{\kappa}(\mathcal R)\le C\kappa\log(2M).
\tag{24}
\]

Together with (15), this proves the bare contraction \(y=P+\mathcal R(y)\) and gives

\[
 \boxed{
 \|y\|_{\mathrm{Lip}}\le Ch\log(2M),\qquad
 m_I\in\mathbb R_{>0},\qquad
 m_I=|I|[1+O(h\log^2(2M))].
 }
\tag{25}
\]

The full complex period differential remains bounded by \(C\log(2M)\) in the band Lipschitz norm, just as in the earlier proof; this is what controls the real mass change in (25). It is not a complex inverse claim. Reflection preserves the exact period map and the contraction ball, so uniqueness gives \(y(1-x)=-y(x)\).

The complete-source filling theorem applies for the same reason. Its input consists of (15), (24), the just-mentioned complex period bound, and paired low-moment estimates. The latter follow either from the primitive bound after (5), or directly from (10); the imaginary displacement derivative uses only the neighboring charge pairing. The original physical source and regulator are retained. Thus (25) also holds for the complete filling solution, uniformly over the regulator interval used in that theorem. Its analytic decomposition is

\[
 \rho=\rho_0+aHd+\sigma,
 \qquad \|a\|_{\rm an}+\|\sigma\|_{\rm an}
 \le C(h+\kappa).
\tag{26}
\]

The sharper source estimate supplied by the exact spectral gap (10) belongs to the separate complete-source calculation and is not needed for this transfer.

## Positive-arc hypothesis

The positive-arc theorem uses the actual alternating real seam set in a rational Cauchy model. It permits all band widths between \(ch^2\) and \(Ch\), so (3) supplies its local geometric input. Its periodic-versus-rational comparison also requires endpoint pairings whose lengths shrink proportionally to distance from the wrapped endpoint. Here these are exact:

\[
 b_p-a_p=\frac{a_p}{M-1},\qquad
 a_{p+1}-b_p=\frac{1-b_p}{M}.
\tag{27}
\]

The first pairing is used near zero and the second near one. Their remote derivative sum is \(O(\log M)\), with a bounded number of unpaired terms away from the relevant endpoint. Combined with the exact band-average bound (15), this gives the same \(O(h\log M)\) periodic-versus-rational density comparison on each model inverse lens.

For the moved interfaces, the affine endpoint alignment, the Lipschitz height bound (25), and the minimum width in (3) give the same relative density error

\[
 \left|\lambda_I\rho(T_I(z))-g_I(z)\right|
 \le\varepsilon_M|g_I(z)|,
 \qquad \varepsilon_M\le Ch\log^2(2M)\longrightarrow0.
\tag{28}
\]

All hypotheses of the inverse-lens argument are now verified for this new pattern: real positive endpoint periods, actual-seam logarithms, the protected regular wrap, the relative density bound, and separation of nonadjacent bands by at least \(ch^2\). That argument produces positive-mass arcs which glue to a simple periodic contour, avoid every nontrivial integer chord, and remain in the physical source strip. In particular,

\[
 \sup_{z\in\Gamma_{M,\delta}}|\operatorname{Im}z|
 \le Ch\log(2M),\qquad
 \min_I m_I\asymp M^{-2}.
\tag{29}
\]

There are logarithmic tips precisely at the \(2M-3\) true seams, with leading coefficient \(-ic_j/\pi+o(1)\). The two adjacent germs have the same leading coefficient at each individual seam. Zero and one remain regular and join periodically. No independent contour assertion is being inferred from positive periods alone; the verified inverse-lens and separation hypotheses provide that step.

The reflection of the complete density and the reflected arc construction imply that the positive lifted measure \(d\mu_{M,\delta}(r)=dt\), with \(r=z(t)-q(t)\), has exact mass one and trace zero. In particular,

\[
 \int r\,d\mu_{M,\delta}(r)=0.
\tag{30}
\]

## Colored weak limit and action input

On the real reference, \(\rho_{0,M}=1+iHd_M\) is bounded in \(L^2\). For \(n>0\), the Hardy product identity gives

\[
 (d_MHd_M)_n=-i\sum_{j=1}^{n-1}(d_M)_j(d_M)_{n-j},
 \qquad(d_MHd_M)_0=0,
\tag{31}
\]

with the opposite sign for negative modes. Equations (10) and (31) show that each fixed nonzero mode of both \(\rho_{0,M}\) and \(d_M\rho_{0,M}\) eventually vanishes. Also \(|d_M|\le1\), so these sequences are bounded in \(L^2\). The complete real-reference density satisfies \(\rho_M=\rho_{0,M}+o_{L^2}(1)\) by the same complete-source resolvent used in (26). Therefore

\[
 \rho_M\rightharpoonup1,\qquad
 d_M\rho_M\rightharpoonup0,\qquad
 (1-q_M)\rho_M\rightharpoonup1-x,\qquad
 q_M\rho_M\rightharpoonup x
 \quad\text{weakly in }L^2.
\tag{32}
\]

All bounds and limits are uniform in the regulator interval. The small-Lipschitz graph pullback changes the density by \(O(\kappa)\) in \(L^2\), so the same colored weak limits hold there. These are the exact compact-kernel inputs required by [the complete action theorem](finite-beta-positive-band-action-limit-46.md). Its logarithmic kernel and ordered contact kernel are Hilbert-Schmidt; the Gaussian term uses \(q_M^2=q_M\), and the analytic source uses the original uniform geometric majorant. Its endpoint-fixed positive-arc deformation then preserves the continued action. Consequently the same conclusion holds for the new consecutive-grid contour:

\[
 \boxed{
 \sup_{0\le\delta\le\beta/4}
 |\mathcal E_\delta[\mu_{M,\delta}]-S_\delta|
 \longrightarrow0.
 }
\tag{33}
\]

The contact sheet in that theorem is retained; the statement does not replace it by a principal real sine logarithm.

The positive measures themselves converge weakly to the triangular law. One direct proof uses (25): band masses differ relatively from their real widths by \(O(h\log^2M)\), each arc lies within \(O(h\log M)\) of its real band, and the duty \(p/(M-1)\) differs from \(x\) on block \(I_p\) by \(O(h)\). Hence their bounded-Lipschitz distance from

\[
 (1-|r|)\mathbf1_{[-1,1]}(r)\,dr
\tag{34}
\]

is \(O(h\log^2(2M))\). This positive-measure statement is consistent with (11): the complex real-reference density remains oscillatory, while its cumulative geometry and colored weak limit converge.

At every fixed stage the [all-integer quantile construction](finite-beta-pure-band-quantile-residual-46.md) therefore applies unchanged, with constants depending on \(M\). It supplies trace-centered arrays, a small logarithmically weighted residual, and the complete action quadrature input. The actual complex period spectrum, its transfer to the displaced complete contour, and original-cycle incidence remain separate questions.
