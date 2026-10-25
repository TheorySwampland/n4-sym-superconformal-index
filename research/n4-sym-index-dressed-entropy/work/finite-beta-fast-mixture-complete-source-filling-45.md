# Complete-source filling for a fast pure-color mixture

Date: 2026-10-25. Moving the interfaces in the imaginary direction resolves the filling-reality equation without inverting the complex endpoint matrix. The complete analytic source does not destroy this mechanism: its derivative on band periods has a uniform norm below \(0.189+o_M(1)\). This yields a contraction after the bare alternating-charge estimate is included.

The result concerns the complete coarse continuum equation and its band masses. Positive contours require the separate local inverse-arc statement, and a stationary particle array requires a new microscopic analysis at these alternating interfaces. No discrete critical array, original-cycle incidence, or cancellation estimate follows from filling reality alone.

## Input and norm

Use the symmetric endpoint-protected pure pattern of [the imaginary-interface construction](finite-beta-fast-mixture-imaginary-interface-45.md). Put \(h=M^{-1}\). The first block has color zero, the last block has color one, and the intervening blocks carry mean-matched binary patterns. Its real interfaces satisfy

\[
0=x_0<x_1<\cdots<x_J=1,
\qquad c h^2\le x_{j+1}-x_j\le C h.
\tag{1}
\]

The effective seam charges consist of adjacent opposite-charge pairs and one unpaired charge \(+1\); the artificial wrap charge is zero. Write

\[
z_j=x_j+i y_j,
\qquad y_0=y_J=0,
\qquad
\|y\|_{\mathrm{Lip}}
=\max_j\frac{|y_{j+1}-y_j|}{x_{j+1}-x_j}.
\tag{2}
\]

Interpolate \(y\) linearly between the real interfaces, producing a periodic reference graph \(\Gamma_y\). Restrict to the reflection subspace used by that construction, so the trace moment is zero. Throughout,

\[
\kappa=\|y\|_{\mathrm{Lip}}
\le K h\log(2M).
\tag{3}
\]

This graph is a reference contour for Cauchy integrals. It need not itself carry positive mass. The same branch of every band density is used when its positive arc is subsequently constructed.

For a cumulative vector \(v_0=0\), use the band norm

\[
\|v\|_{\mathrm{band}}
=\max_j\frac{|v_{j+1}-v_j|}{x_{j+1}-x_j}.
\tag{4}
\]

The bare construction supplies three estimates, uniformly in (3): the imaginary cumulative defect at \(y=0\) is \(O(h\log M)\) in (4); the nonlinear bare remainder has Lipschitz constant \(O(\kappa\log M)\); and its band Hilbert mass obeys

\[
\frac1{x_{j+1}-x_j}
\left|\int_{z_j}^{z_{j+1}}H_{\Gamma_y}d\,dz\right|
\le C(h+\kappa)\log(2M).
\tag{5}
\]

Here \(d(z)=z-q(z)\), with the fixed pure color on each band. The full bare endpoint differential has an additional real component, bounded in band norm by \(C\log(2M)\|\dot y\|_{\mathrm{Lip}}\). These are estimates for signed contour integrals, rather than pointwise Fourier expansions of discontinuous data on a complex graph.

## Exact complete equation on the reference graph

Let \(H=H_{\Gamma_y}\) be the normalized periodic Cauchy operator, and let convolution mean integration against \(dz\) on the reference graph. Write

\[
\rho_0=1+iHd,
\qquad K=h_\delta+v_\delta',
\tag{6}
\]

where \(h_\delta\) denotes the physical analytic kernel; it is distinct from the mesh width \(h\). The complete equation from [the fast-mixture calculation](finite-beta-fast-mixture-coarse-equation-44.md) is

\[
\rho=\rho_0+
\frac1{2\pi}H\left[K*\rho+d\,h_\delta'*\rho
-h_\delta'*(d\rho)\right],
\qquad \int_{\Gamma_y}\rho\,dz=1.
\tag{7}
\]

At \(y=0\) its operator norm on \(L^2\) is below \(0.014\). Pulling back a graph with slope \(\kappa=o(1)\) changes the Cauchy operator and the smooth convolution operators by \(O(\kappa)\) in operator norm. For the Cauchy term, expand the divided difference kernel in \(i[y(x)-y(s)]/(x-s)\); the bounded commutator estimates for a Lipschitz graph give the stated bound. Consequently (7) has a uniform resolvent for all sufficiently large \(M\) in (3).

The scalar mean equation is retained. Applying \(H\) to the force only discards a constant, and pairing the complete force with \(\rho\) makes that constant vanish by pair antisymmetry. Thus the solution of (7) satisfies the complete averaged force equation exactly on every open band, with the original regulator and every source mode.

For later estimates it is useful to split (7) exactly. Set

\[
B=h_\delta'*\rho,
\qquad A=K*\rho-h_\delta'*(d\rho),
\qquad a=\frac{B}{2\pi},
\tag{8}
\]

and

\[
\sigma=\frac1{2\pi}\left[HA+[H,M_B]d\right].
\tag{9}
\]

Then

\[
\boxed{\rho=\rho_0+a\,Hd+\sigma.}
\tag{10}
\]

Both \(a\) and \(\sigma\) are analytic on a fixed neighborhood of the reference graph. The commutator in (9) is analytic because its Hardy coefficients contain only opposite-sign interactions with the exponentially decreasing coefficients of \(B\). This decomposition isolates the logarithmic band singularity in the explicit factor \(Hd\).

## Low contour moments

Define moments by contour integration,

\[
d_n=\int_{\Gamma_y}d(z)e^{-2\pi inz}\,dz.
\tag{11}
\]

Cauchy transposition against Laurent tests gives, exactly,

\[
(\rho_0)_0=1,
\qquad (\rho_0)_n=\operatorname{sgn}(n)d_n
\quad(n\ne0).
\tag{12}
\]

If \(a_j\) are the effective seam charges, integration by parts also gives

\[
d_n=-\frac1{2\pi in}\sum_j a_j e^{-2\pi inz_j},
\qquad
\dot d_n=i\sum_j a_j e^{-2\pi inz_j}\dot y_j.
\tag{13}
\]

The neighboring opposite-charge pairs have total interval length at most one. The one unpaired charge costs at most \(\|\dot y\|_\infty\). Applying the fundamental theorem of calculus to
\(e^{-2\pi inz}\dot y\) on each paired interval therefore yields

\[
\boxed{
|\dot d_n|
\le [2+2\pi|n|+o_M(1)]
e^{2\pi|n|\|y\|_\infty}
\|\dot y\|_{\mathrm{Lip}}.
}
\tag{14}
\]

The protected pattern has \(d_n=O(|n|h)\) on the real reference circle; the endpoint modification contributes only \(O(h^2)\) there. Integrating (14) gives a polynomial-in-\(|n|\) bound of size \(O(h+\kappa)\), with the displayed harmless exponential factor.

The Hardy product identity retains the same form on the displaced graph. For \(n>0\),

\[
(dHd)_n=-i\sum_{m=1}^{n-1}d_m d_{n-m},
\qquad (dHd)_0=0,
\tag{15}
\]

with the reversed sign for negative \(n\). Reflection gives \(d_0=0\). Without that symmetry one must also retain \(-i\operatorname{sgn}(n)d_0d_n\). Formula (15) follows from the two native Hardy components and Cauchy multiplication; it does not require a pointwise Fourier series on \(\Gamma_y\).

All convolutions below include an exponential source multiplier. Therefore (12)–(15) imply, in any fixed slightly narrower analytic norm,

\[
\|a\|_{\mathrm{an}}+\|\sigma\|_{\mathrm{an}}
\le C(h+\kappa),
\tag{16}
\]

and their derivatives in an interface direction are bounded by \(C\|\dot y\|_{\mathrm{Lip}}\). One way to obtain (16) without an a priori analytic ansatz is to apply (7) once to \(\rho_0\): its smoothed moments are \(O(h+\kappa)\), so its right-hand correction is \(O(h+\kappa)\) in native \(L^2\). The uniform resolvent gives this bound for \(\rho-\rho_0\); (8)–(9) then give the analytic bounds. The same graph-operator argument gives their differentiated bounds.

## The analytic source response

For \(n\ne0\), substitution of (10) into (8)–(9), followed by (12)–(15), gives

\[
\boxed{
\sigma_n=
\frac{-i\operatorname{sgn}(n)
 [K_n\operatorname{sgn}(n)-(h_\delta')_n]}
 {2\pi[1+i\operatorname{sgn}(n)K_n/(2\pi)]}
\,d_n+R_n.
}
\tag{17}
\]

The zero mode is included in the remainder. Uniformly in (3),

\[
\|R\|_{\mathrm{an}}\le C(h+\kappa)^2,
\qquad
\|\dot R\|_{\mathrm{an}}
\le C(h+\kappa)\|\dot y\|_{\mathrm{Lip}}.
\tag{18}
\]

For completeness, each omitted term has two small factors. The low moments of \(aHd\) are a convolution of the analytic \(a\), of size \(h+\kappa\), with the low moments of \(Hd\), of the same size. The low moments of \(d\sigma\) have the same property. Those of \(daHd\) use (15). The commutator in (9) has one analytic coefficient of \(B\) and one low moment of \(d\). Differentiating any such product leaves one small factor. Exponential source decay absorbs every polynomial moment factor in these bounds.

The complete-source majorants are

\[
|C_n|\le\frac{1.02}{n}\eta^n,
\qquad |V_n|\le\frac{3.3}{n}\eta^n,
\qquad \eta\le\frac1{400}.
\tag{19}
\]

Hence the absolute multiplier in (17) is bounded by

\[
\frac{c_n}{1-k_n},
\qquad
k_n=\left[\frac{1.02}{2\pi n}+3.3\right]\eta^n,
\qquad
c_n=\left[\frac{1.02}{2\pi n}+3.3+1.02\right]\eta^n.
\tag{20}
\]

Combining (14) and (20), including both Fourier signs, gives the explicit bound

\[
\boxed{
2\sum_{n\ge1}(2+2\pi n)\frac{c_n}{1-k_n}
<0.189.
}
\tag{21}
\]

This is an elementary geometric-series majorant: the first term is below \(0.18727\), and the remaining terms total less than \(0.00081\), using the corresponding geometric sums of \(n\eta^n\) and \(\eta^n/n\). Direct summation gives approximately \(0.1880654\) at the upper endpoint \(\eta=1/400\). The proof uses the strict upper bound in (21), not that decimal evaluation.

## From density response to period response

Let \(S_j(y)\) be the cumulative correction obtained by integrating \(\rho-\rho_0\) from the pinned interface to \(z_j\). Equation (10) contains an oscillatory term, so an \(L^\infty\) estimate for \(Hd\) would be inappropriate. Instead, on each band write

\[
\int a\,Hd\,dz
=a(z_j)\int Hd\,dz
+\int[a(z)-a(z_j)]Hd\,dz.
\tag{22}
\]

The first term uses the signed estimate (5). For the second, the band length is at most \(Ch\), and the average absolute logarithmic size is at most \(C\log(2M)\), including the bands of width \(h^2\). Consequently

\[
\left\|\left(\int_0^{z_j}aHd\,dz\right)_j\right\|_{\mathrm{band}}
\le C(h+\kappa)^2\log(2M).
\tag{23}
\]

Its derivative is at most
\(C(h+\kappa)\log(2M)\|\dot y\|_{\mathrm{Lip}}\). Here the derivative of the bare band Hilbert mass is estimated using the full bare endpoint differential, not just its imaginary component.

For the analytic term \(\sigma\), differentiation of a band integral gives the integral of \(\dot\sigma\) and its two endpoint terms. The endpoint terms have band norm at most \(C(h+\kappa)\|\dot y\|_{\mathrm{Lip}}\) by (16). Equations (17)–(21), together with (18) and (23), therefore prove

\[
\boxed{
\|DS(y)\dot y\|_{\mathrm{band}}
\le [0.189+o_M(1)]\|\dot y\|_{\mathrm{Lip}},
\qquad \|S(0)\|_{\mathrm{band}}\le Ch.
}
\tag{24}
\]

The error is uniform on (3), in the reflection subspace, and in the original regulator family. It can be bounded by a constant times \(h\log^2(2M)\). No source frequency has been deleted.

## Complete filling-reality theorem

Let \(\Phi_j(y)=\int_0^{z_j}\rho\,dz\), with the bandwise continuation fixed above. The bare imaginary-interface identity and (24) give

\[
\operatorname{Im}\Phi(y)
=y+b+R_{\mathrm{bare}}(y)+\operatorname{Im}S(y),
\tag{25}
\]

where

\[
\|b\|_{\mathrm{band}}\le Ch\log(2M),
\qquad
\operatorname{Lip}(R_{\mathrm{bare}})
\le C\kappa\log(2M).
\tag{26}
\]

For a fixed sufficiently large \(K\), the map

\[
y\longmapsto-b-R_{\mathrm{bare}}(y)-\operatorname{Im}S(y)
\tag{27}
\]

preserves the ball (3). Its contraction constant is below \(1/2\) for all sufficiently large \(M\), by (24) and \(h\log^2M\to0\). The map respects reflection and the pinned endpoints. Thus there is a unique solution in that ball, with

\[
\boxed{
\operatorname{Im}\Phi_j(y)=0\quad\text{for every interface},
\qquad \|y\|_{\mathrm{Lip}}\le Kh\log(2M).
}
\tag{28}
\]

Moreover, the real part of the full bare endpoint differential is at most logarithmically larger than the imaginary shift. Combining it with (24) gives the complete band masses

\[
\boxed{
m_j=\Phi_{j+1}-\Phi_j
=(x_{j+1}-x_j)
\left[1+O\!\left(h\log^2(2M)\right)\right]>0.
}
\tag{29}
\]

Therefore the nonreal filling obstruction from batch 44 is removed for this endpoint-protected fast pattern by small imaginary interface motion. The [positive-band contour theorem](finite-beta-pure-band-positive-contour-45.md) supplies the remaining geometric step. It uses a rational Cauchy model containing every actual seam, rather than a frozen-duty approximation. Its inverse extends through a fixed mass lens uniformly over the shortest bands. The complete density is a relative \(O(h\log^2M)\) perturbation there, and exact filling reality then gives positive inverse arcs. Adjacent endpoint sectors and a quantitative separation estimate preserve their global simplicity.

Combining the two results produces a simple periodic contour \(\Gamma_M\) with positive mass, normalized to one, such that

\[
\sup_{z\in\Gamma_M}|\operatorname{Im}z|
\le Ch\log(2M),
\qquad \overline f(z)=0
\quad\text{on every open pure-color band}.
\tag{30}
\]

The full force is transferred from the reference graph by native Cauchy deformation with each endpoint fixed. No source pole is crossed. Because the color is pure on each band, its averaged force is the corresponding individual-color continuum force. The logarithmic interfaces themselves are excluded from this pointwise statement.

Let \(z_M(t)\), \(0\le t\le1\), be the folded positive cumulative parametrization. At an interface its cumulative mass differs from its real reference position by at most \(Ch\log^2M\), by (29). Each intervening arc has diameter at most \(Ch\), up to the smaller interface strain. Consequently

\[
\sup_t|z_M(t)-t|\le Ch\log^2(2M).
\tag{31}
\]

On an interior block the real color-one length is \(h\theta_p\); the protected endpoint modification changes only \(O(h^2)\) of that length. Equation (29) changes the total color-weighted mass by \(O(h\log^2M)\). Thus the positive lifted measures with positions \(z_M(t)-q_M(t)\) converge weakly to

\[
\boxed{(1-|r|)\,\mathbf1_{[-1,1]}(r)\,dr.}
\tag{32}
\]

Reflection keeps their trace exactly zero. All imaginary pair differences are \(O(h\log M)\), so they lie in a fixed strict complete-source pole strip for large \(M\). Simplicity excludes nontrivial integer chords of the folded contour; the identified logarithmic color interfaces are its prescribed endpoints, not an additional pole crossing.

The conclusion retains a separate particle question. The bands have alternating logarithmic endpoint singularities and some widths of order \(h^2\). The earlier fixed-color cell inverse does not automatically apply to their microscopic junctions. Filling reality and continuum stationarity do not remove the deterministic diagonal terms in the [finite-rank Ward identity](finite-beta-finite-rank-loop-contact-45.md).
