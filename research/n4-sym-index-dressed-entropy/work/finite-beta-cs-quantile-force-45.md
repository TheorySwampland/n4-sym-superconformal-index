# Force error of the Chern–Simons midpoint quantiles

Date: 2026-10-25. Batch 45. The symmetric midpoint quantiles of the [positive-mass CS contour](finite-beta-cs-positive-mass-contour-44.md) have a uniform complete-force error

\[
\boxed{\quad
\max_j|\mathcal F_{N,j}-\mathcal F_d(r_{N,j})|
\le C\left(d^{1/6}N^{-1/3}+\frac1{Nd}\right),
\qquad Nd\ge C_0,
\quad}
\tag{1}
\]

for all sufficiently small positive \(d\). The constants are uniform in the original regulator interval. The first term is an ordinary diagonal/soft-edge effect; the second bounds the nonzero integer seams. Every physical analytic bath mode is retained.

The rightmost quantile has a strictly nonzero universal leading defect of order \(d^{1/6}N^{-1/3}\) whenever \(d\to0\) and \(Nd\to\infty\). Consequently local layer resolution \(Nd\gg1\) and pointwise force accuracy relative to the continuum \(O(d)\) residual are different requirements. The latter holds uniformly under \(Nd^{5/2}\to\infty\), and fails at the outer quantile if \(Nd\to\infty\) but \(Nd^{5/2}\to0\). These statements are derived from the force kernel, without differentiating an action-error bound.

## Definition

Let \(r_d(x)=x+iy_d(x)\), \(-1\le x\le1\), be the positive-mass graph, and let \(R_d(u)\) be its cumulative-mass parametrization, \(-1/2\le u\le1/2\). Its endpoints are \(\pm a\), with \(a=1+i\eta\), \(\eta\asymp\sqrt d\). The established graph bounds are

\[
\frac d{2\pi}\le y_d'(x)<2,
\qquad 0<w_d(x)\le3,
\qquad d\mu_d=du=\rho_d(r)\,dr.
\tag{2}
\]

Use the midpoint masses and quantiles

\[
u_j=\frac{j-(N+1)/2}{N},\qquad r_j=R_d(u_j),\qquad
\sum_jr_j=0.
\tag{3}
\]

In the complete modular force normalization of the [endpoint moment equation](finite-beta-endpoint-moment-block-44.md), set

\[
\mathcal F_{N,j}=ir_j+\frac1N\sum_{k\ne j}\cot\pi(r_j-r_k)
+\mathscr B_\delta[P_N,L_N](r_j),
\tag{4}
\]

where \(P_{N,m}=N^{-1}\sum_ke^{2\pi imr_k}\) and \(L_{N,m}=N^{-1}\sum_kr_ke^{2\pi imr_k}\). The continuum force at the same point is

\[
\mathcal F_d(r)=ir+\operatorname{PV}\int\cot\pi(r-r')\,d\mu_d(r')
+\mathscr B_\delta[P^0,L^0](r).
\tag{5}
\]

The trace-zero quadratic pair contribution is exactly \(ir_j\) at finite rank. The analytic pair-force terms vanish on their diagonal, so omitting the self particle in (4) agrees with their moment formula. An exposed bounded analytic head can also be retained: its source is evaluated at the same \(r_j\), while the associated smooth moment error is covered by the bath estimate below.

The exact bare equation and the complete moment bounds give \(\sup_{\Gamma_d}|\mathcal F_d|\le C d\). This does not assert that the continuum residual vanishes.

## Integer seam and complete bath

Split the cotangent force exactly as

\[
\cot\pi z=\frac1{\pi z}+J(z),\qquad J(0)=0.
\tag{6}
\]

Only \(J\) has the nonzero integer poles. For a fixed target \(r_j\), horizontal monotonicity and (2) imply

\[
\operatorname{Var}_{u\in[-1/2,1/2]}J(r_j-R_d(u))\le\frac C d.
\tag{7}
\]

Indeed, near a nonzero integer \(m\in\{\pm1,\pm2\}\), put \(v=\operatorname{Re}(r_j-r_d(x))\). Then \(|v|\) is bounded below, and the imaginary difference is at least a constant times \(d\). The identity \(|\sin\pi(v+iy)|^2=\sin^2\pi v+\sinh^2\pi y\) bounds the derivative of the regular force by \(C[(v-m)^2+d^2]^{-1}\). Integrating in horizontal position, with \(|dr_d/dx|<\sqrt5\), gives (7). Near zero, the subtraction in (6) removes the pole and its derivative. Away from the finitely many integer neighborhoods, the derivative is uniformly bounded.

For an absolutely continuous function of mass, the midpoint-rule error is at most its total variation divided by \(2N\). Since \(J(0)=0\), there is no missing self term. Thus

\[
\left|\frac1N\sum_{k\ne j}J(r_j-r_k)
-\int J(r_j-R_d(u))\,du\right|\le\frac C{Nd}.
\tag{8}
\]

The complete analytic bath has a stronger \(C/N\) bound. Each of its moment tests has total variation bounded by a polynomial in \(m\) times \(e^{2\pi m\eta}\), independently of the endpoint derivative of \(R_d\): integrate the test derivative against contour arclength. The coefficient bounds \(|C_m|\le51\,400^{-m}/(50m)\), \(|V_m|\le33\,400^{-m}/(10m)\) then sum the force and derivative errors absolutely. Consequently

\[
\sup_j|\mathscr B_\delta[P_N,L_N](r_j)
-\mathscr B_\delta[P^0,L^0](r_j)|\le\frac C N.
\tag{9}
\]

The same constants work for \(0\le\delta\le\beta/4\), including \(\delta_N=\beta/N^2\). Neither (8) nor (9) truncates the physical product.

## Exact diagonal cancellation

Write \(\rho_j=\rho_d(r_j)=1/R_d'(u_j)\), and subtract the singularity in the mass coordinate:

\[
g_j(u)=\frac1{\pi(r_j-R_d(u))}
-\frac{\rho_j}{\pi(u_j-u)}.
\tag{10}
\]

The removable value is

\[
g_j(u_j)=-\frac{\rho_d'(r_j)}{2\pi\rho_d(r_j)}.
\tag{11}
\]

Let \(H_n=\sum_{k=1}^n1/k\), \(H_0=0\). The exact ordinary-Cauchy force error is

\[
\begin{aligned}
E^{\rm C}_{N,j}
={}&\frac{\rho_j}{\pi}\left[
H_{j-1}-H_{N-j}
-\log\frac{j-1/2}{N-j+1/2}\right]\\
&+\left[\frac1N\sum_kg_j(u_k)-\int g_j(u)\,du\right]
-\frac{g_j(u_j)}N.
\end{aligned}
\tag{12}
\]

The logarithm is the principal-value integral of \((u_j-u)^{-1}\) on the mass interval. Thus (12) retains both the principal-value cancellation and the missing finite diagonal part. Estimating the original singular derivative by its absolute value would lose this cancellation.

For \(q_j=\min(j-1/2,N-j+1/2)\), the harmonic bracket is bounded by \(Cq_j^{-2}\); on a fixed mass-bulk interval it is \(O(N^{-2})\). The remaining task is to control the regular remainder, including the soft-edge region.

## Uniform density scale and the upper bound

Let \(\Delta=1-|\operatorname{Re}r|\) denote horizontal distance to the nearer outer endpoint. The explicit inverse-cosine density has, near either endpoint, the uniform factorization

\[
|\rho_d(r)|\asymp\sqrt{\Delta(\Delta+\eta)},
\qquad
v\asymp\Delta^{3/2}\sqrt{\Delta+\eta},
\tag{13}
\]

where \(v\) is remaining endpoint mass. To verify it near \(a\), factor the inverse-cosine discriminant at its two roots \(1\pm i\eta\). Its remaining analytic factor is uniformly nonzero in a fixed small endpoint neighborhood. On the graph, \(|a-r|\asymp\Delta\), while \(|1-i\eta-r|\asymp\Delta+\eta\). Equation (2) makes horizontal density comparable to \(|\rho_d|\), and integration gives the mass estimate. Local differentiation yields, in endpoint mass coordinates,

\[
|R_d^{(k)}(v)|\le C\frac{\Delta(v)}{v^k},\qquad k=1,2,3,
\quad |R_d'(v)|\asymp\frac{\Delta(v)}v.
\tag{14}
\]

The comparison constants are independent of small \(d\). These estimates contain both the soft layer \(v\ll d\) and the triangular shoulder \(v\gg d\).

The interior branch points cause no extra variation blowup. On every fixed horizontal compact subset away from the outer endpoints, \(y_d=O(d)\), \(|\rho_d|\) is bounded below, and

\[
|\rho_d'|\le C_\epsilon,
\qquad
\int|\rho_d''(r_d(x))|\,dx\le C_\epsilon.
\tag{15}
\]

For example, differentiation of (2) in the contour note gives

\[
\rho_d''(r)=\frac{2\pi^2 i}{t}
\frac{e^{-d/2}(1-e^{-d})\cos\pi r}
{(1-e^{-d}\cos^2\pi r)^{3/2}}.
\tag{16}
\]

Near the center its modulus is bounded by \(C d(d+x^2)^{-3/2}\), whose integral is uniform. Elsewhere on that compact subset it is uniformly bounded.

Equations (13)--(15) imply

\[
|g_j(u_j)|+\operatorname{Var}(g_j)\le\frac C{\Delta_j},
\qquad \Delta_j=1-|\operatorname{Re}r_j|.
\tag{17}
\]

Here is the relevant singular-integral estimate. Near an endpoint target of mass \(v_j\), divide the source interval into \(v\in[v_j/2,2v_j]\) and its two complements. In the central piece, rescale mass by \(v_j\) and position by \(\Delta_j\); (14) and the subtracted pole in (10) give a bounded-variation remainder of size \(C/\Delta_j\). On either complement, integrate the derivative of each term in (10) separately. Monotonicity and (13) bound the physical term by \(C/\Delta_j\), while \(|\rho_j|\asymp v_j/\Delta_j\) gives the same bound for the mass pole. For targets in a fixed interior compact set, write the divided difference of \(R_d\) as an average of \(R_d'\); (15) bounds the variation of the resulting second divided difference. The remote endpoint pieces are integrable because their distance from that target is positive. This proves (17) uniformly through the interior central layer.

Moreover, (13) gives \(|\rho_j|\le C(q_j/N)/\Delta_j\) near an endpoint. Combining the harmonic bound, (12), (17), and the midpoint variation bound proves

\[
\boxed{\quad |E^{\rm C}_{N,j}|\le\frac C{N\Delta_j}.\quad}
\tag{18}
\]

If \(Nd\ge C_0\), the extreme quantiles lie in the soft layer, and (13) gives

\[
\min_j\Delta_j\asymp d^{-1/6}N^{-2/3}.
\tag{19}
\]

Equations (8), (9), and (18)--(19) prove (1). On any fixed horizontal bulk interval, (17) improves to a uniform constant, so

\[
\sup_{|\operatorname{Re}r_j|\le1-\epsilon}
|\mathcal F_{N,j}-\mathcal F_d(r_j)|\le\frac{C_\epsilon}{Nd}.
\tag{20}
\]

At the central particle of an odd rank, reflection makes the complete force and its continuum counterpart exactly zero. A generic nonzero bulk defect should not be assigned to that particle.

## A nonzero outer-quantile defect

Retain the exact endpoint coefficient from the contour construction,

\[
K_d=-\frac{2i}{t}\sqrt{-2i\pi\sqrt{1-e^{-d}}},
\qquad
L_d=\left(\frac3{2K_d}\right)^{2/3},
\tag{21}
\]

with the branch specified by positive cumulative mass. Then

\[
L_d=\left(\frac{9\pi}{8}\right)^{1/3}e^{i\pi/6}d^{-1/6}(1+O(d)),
\]

\[
a-R_d(1/2-v)=L_dv^{2/3}
\left[1+O\left((v/d)^{2/3}\right)\right],
\qquad 0\le v\le c d.
\tag{22}
\]

The error and its first three scaled derivatives are uniform. This follows directly by expanding the endpoint inverse cosine on a disk of radius proportional to \(\sqrt d\), then inverting its \(3/2\)-power primitive.

Set \(q=1/2\), \(f(s)=(s^{2/3}-q^{2/3})^{-1}\), and define the real constant

\[
\mathfrak e_*=
-\operatorname{PV}\int_0^1 f(s)\,ds
+\sum_{n=2}^{\infty}
\left[f(n-1/2)-\int_{n-1}^{n}f(s)\,ds\right].
\tag{23}
\]

The tail converges absolutely because \(f''(s)=O(s^{-8/3})\). It has a strict sign:

\[
\boxed{\qquad
\mathfrak e_*<-\frac1{8\,2^{2/3}}<0.
\qquad}
\tag{24}
\]

For \(s>q\), \(f\) is strictly convex, so every tail-cell midpoint defect in (23) is negative. In the first cell subtract \([\alpha q^{\alpha-1}(s-q)]^{-1}\), \(\alpha=2/3\). Its principal-value integral is zero because \(q=1/2\). Concavity of \(s^\alpha\) makes the remaining integrand positive on both sides. On \(q\le s\le1\), Taylor's integral remainder bounds it below by \((1-\alpha)q^{2-2\alpha}/(2\alpha)=2^{-2/3}/4\). Integrating this half-cell proves (24).

For any sequence \(d\to0\), \(N\to\infty\), \(Nd\to\infty\), the rightmost quantile consequently satisfies

\[
\boxed{\quad
\mathcal F_{N,N}-\mathcal F_d(r_N)
=\frac{N^{-1/3}}{\pi L_d}\,[\mathfrak e_*+o(1)].
\quad}
\tag{25}
\]

To justify the limit, first keep a fixed number of outer mass cells and use (22), subtracting the mass pole exactly in the target cell. Their scaled errors converge to the corresponding terms of (23). For subsequent cells still in \(v\le cd\), (14) and (22) bound the normalized second derivative by \(Cs^{-8/3}\); their total midpoint error after cell \(M\) is \(O(M^{-5/3})\). Outside that endpoint layer, total variation bounds the unscaled ordinary-Cauchy error by \(C/(N\sqrt d)\), which is smaller than the scale in (25) by \(O((Nd)^{-2/3})\).

At this outer target the integer-seam estimate also improves to \(C/(N\sqrt d)\). The seam at difference one meets the central contour, whose height is \(O(d)\), while the target height is \(\eta(1+o(1))\asymp\sqrt d\). The seam at difference two meets the negative half, giving at least the same imaginary separation. The derivative integral used in (7) therefore has width \(\sqrt d\). The complete bath error (9) is smaller still. This proves (25) for the entire physical force, not merely its ordinary Cauchy term. Reflection gives the opposite defect at the leftmost quantile.

## Crossover and limitation

The endpoint layer has width \(\sqrt d\), mass of order \(d\), and hence order \(Nd\) particles. Equation (22) gives

\[
\frac{|a-r_N|}{\sqrt d}\asymp(Nd)^{-2/3}.
\tag{26}
\]

The same local resolution parameter compares an interior integer-seam width \(d\) with a bulk mesh \(N^{-1}\). Thus \(Nd\gg1\) resolves both layers. It does not ensure that the force error is smaller than the continuum residual.

The uniform estimate (1) yields

\[
\boxed{\quad Nd^{5/2}\to\infty
\quad\Longrightarrow\quad
\max_j|\mathcal F_{N,j}-\mathcal F_d(r_j)|=o(d).
\quad}
\tag{27}
\]

Indeed, the edge term divided by \(d\) is \((Nd^{5/2})^{-1/3}\), and the seam term divided by \(d\) is \((Nd^2)^{-1}\). Conversely, in the resolved regime \(Nd\to\infty\), (25) shows that the edge error dominates \(d\) when \(Nd^{5/2}\to0\). Since \(\mathcal F_d=O(d)\), the actual outer-particle force then has the same nonzero leading defect. At \(d\asymp N^{-2/5}\), a genuine balance would require the continuum and discrete coefficients; neither one can be discarded.

For \(d=N^{-\alpha}\), the uniform \(o(d)\) regime is \(\alpha<2/5\); the resolved but edge-dominated regime is \(2/5<\alpha<1\). If \(Nd\) stays bounded, the extreme quantiles leave the CS soft layer and (25) cannot be extrapolated. The bulk bound alone gives \(o(d)\) for \(\alpha<1/2\), which is weaker than uniform particlewise control.

These pointwise estimates concern the explicit midpoint array. They are separate from the weak discrete endpoint-projection identity and its singular test-function anomalies, and from any Newton correction to a genuine critical array. No criticality, signed neighborhood integral, or physical-cycle incidence follows from force consistency alone.

## A surviving bulk residual and noncriticality

The complete physical continuum force has an explicit nonzero leading value at the horizontal point \(x=1/2\). The exact moment expansions \(P_m^0=d/t_0+O_m(d^2)\), \(L_m^0=-d/t_0+O_m(d^2)\), and \(r_d(1/2)=1/2+O(d)\) give

\[
\frac{\mathcal F_d(r_d(1/2))}{d}
=\frac{i}{2t_0}\left[1+2\sum_{m\ge1}mC_m(\delta)(-1)^m\right]+o(1).
\tag{28}
\]

All sine terms vanish at the limiting half-integer point; the lifted cosine term gives the displayed series. The remainder is uniform in the regulator by the complete coefficient and moment majorants. Since

\[
\sum_{m\ge1}m|C_m(\delta)|\le\frac{51}{50\cdot399},
\]

\[
\left|\frac{i}{2t_0}\left[1+2\sum_{m\ge1}mC_m(\delta)(-1)^m\right]\right|
\ge\frac{1-102/(50\cdot399)}{4\pi}>\frac3{40},
\tag{29}
\]

this force does not vanish to higher order. A nearest midpoint quantile has horizontal distance \(O(N^{-1})\) from \(1/2\). The continuum force and its derivative are \(O(d)\) on that fixed interior neighborhood, so this replacement changes (28) by \(O(N^{-1})\) after division by \(d\). Combining with the bulk estimate (20) proves

\[
\boxed{\quad Nd^2\to\infty
\quad\Longrightarrow\quad
\max_j|\mathcal F_{N,j}|\ge\frac d{20}
\quad\text{eventually}.
\quad}
\tag{30}
\]

In particular this applies throughout the uniform \(o(d)\) force-consistency regime (27). The arrays approximate a noncritical continuum profile there.

There is a stronger qualitative conclusion. For every sequence \(d_N\to0\), \(Nd_N\to\infty\), the raw midpoint array is eventually not an exact critical configuration. If infinitely many ranks were critical, extract a subsequence of the ratio \((Nd^{5/2})^{-1/3}\). If this ratio tends to infinity, the nonzero edge defect (25) dominates the \(O(d)\) continuum force, contradicting criticality. Otherwise it has a bounded subsequence, on which \(d\gtrsim N^{-2/5}\), hence \(Nd^2\to\infty\); equation (30) is then the contradiction.

Thus the only remaining microscopic window for exact criticality of these uncorrected midpoint arrays has \(Nd=O(1)\). This statement does not exclude nearby arrays: controlling how a displacement changes the singular discrete force is a further requirement. It also does not replace the separate weak endpoint-projection calculation.
