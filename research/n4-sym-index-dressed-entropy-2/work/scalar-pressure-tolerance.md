# Sharp gravitational tolerance for scalar-boundary pressure

Date: 2026-10-28. Sixth analytic batch. Status: an exact optimization of the fixed gravitational comparison and a conditional transfer to the original four-charge coefficient window. The derivation awaits independent review. No new bound on the signed index is asserted.

The full unit entry and problem were read. This note uses the current [positive maximizing-core and electric-majorization theorem](geometry-structure.md), the [full-domain reduction](scalar-pressure-global-core.md), and the exact scalar plateau in the old [geometry note](../../n4-sym-index-dressed-entropy/work/geometry.md), read at commit fa83ee2114784bf15feb4deebdc192b9a7d71d37. The [previous test](scalar-phase-uniformity.md) and [coefficient transfer](scalar-uniformity-lower.md) are retained. The optimization is analytic; six fixed rational targets have exact arithmetic certificates, with no parameter scan.

## Result

Write

\[
h(\alpha)=\alpha_2+\alpha_3+\alpha_4,\qquad
\Delta(\beta)=\sup_{\alpha\in\mathscr D}
\left[\widehat s_{\rm dress}(\alpha)-\beta h(\alpha)\right],
\qquad \beta>0.
\tag{1}
\]

Then

\[
\boxed{
\Delta(\beta)=
\begin{cases}
\displaystyle \frac{\beta}{2}(s_\beta-1)^2(s_\beta+1),
&0<\beta<\pi/2,\\[4pt]
0,&\beta\ge\pi/2,
\end{cases}
\qquad
s_\beta=\frac{-1+\sqrt{4+3\pi^2/\beta^2}}{3}.
}
\tag{2}
\]

For \(0<\beta<\pi/2\), the first branch is attained at every charge

\[
\boxed{
\alpha_\beta=
\left(a_1,\frac{s_\beta^3-s_\beta}{2},
\frac{s_\beta^3-s_\beta}{2},0\right),
\qquad a_1>\frac{s_\beta^3}{2}.
}
\tag{3}
\]

These points lie strictly inside an open first-electric dressed phase. The same supremum (1) is obtained when restricted to that phase. Unequal electric charges, spin imbalance, angular dressing, and an arbitrarily large unpenalized first charge cannot give a larger tolerance.

For \(\beta\ge\pi/2\), every interior point has a strictly negative value in (1); the supremum zero is approached only as the transverse charge tends to the excluded zero-entropy boundary. There is no interior maximizer in that range. The supremum is finite for every \(\beta>0\), and infinite for \(\beta\le0\).

## Global reduction

For \(s>1\), set

\[
h_s=s^3-s,\qquad
S_s=\frac{\pi}{2}(s-1)\sqrt{(s+1)(3s-1)}.
\tag{4}
\]

The complete proof in [the companion note](scalar-pressure-global-core.md) establishes

\[
\Delta(\beta)=\sup_{s>1}\{S_s-\beta h_s\}.
\tag{5}
\]

Its argument controls the full prescribed domain, not just a symmetric ansatz. Choose a globally maximizing core and dressing at an arbitrary \(\alpha\). All five core charges are strictly positive by the maximizing-core theorem. If its spins are \(j+e,j-e\), with \(\mathcal H=q_1+q_2+q_3+1/2\), replace them by

\[
j'=-\mathcal H+\sqrt{(\mathcal H+j)^2-e^2}\le j.
\tag{6}
\]

The resulting core stays on the regular sheet, has greater or equal entropy, and has transverse charge \(q_2+q_3+2j'\le h(\alpha)\). Choose a finite sufficiently large first-electric budget. Equalizing its second and third projected charges increases the gravitational entropy by electric majorization. The exact global scalar plateau then evaluates the result as \(S_s\), where \(h_s=q_2+q_3+2j'\). This proves the upper bound in (5). Conversely, the family

\[
\alpha_s=\left(a_1,\frac{h_s}{2},\frac{h_s}{2},0\right),
\qquad a_1>s^3/2,
\tag{7}
\]

has exact entropy \(S_s\), so it realizes every candidate in (5).

The same argument gives the sharp pointwise envelope

\[
\boxed{
\widehat s_{\rm dress}(\alpha)\le S_{s_h},
\qquad s_h^3-s_h=h(\alpha).
}
\tag{8}
\]

It is attained at every positive \(h\) by (7). No concavity in the spin difference or global uniqueness of the original maximizing core is required.

## One-dimensional optimization

Direct differentiation gives

\[
h_s'=3s^2-1>0,\qquad
S_s'=\nu(s)h_s',\qquad
\nu(s)=\frac{\pi}{\sqrt{(s+1)(3s-1)}}.
\tag{9}
\]

The function \(\nu\) is strictly decreasing from \(\pi/2\) to zero. Therefore

\[
\frac{d}{ds}(S_s-\beta h_s)
=(3s^2-1)\,[\nu(s)-\beta].
\tag{10}
\]

If \(0<\beta<\pi/2\), the unique critical point is \(s_\beta>1\) in (2). The function increases before it and decreases after it. Substituting \(\beta=\nu(s_\beta)\) gives

\[
S_{s_\beta}-\beta h_{s_\beta}
=\frac{\pi}{2}(s_\beta-1)^2
\sqrt{\frac{s_\beta+1}{3s_\beta-1}}
=\frac{\beta}{2}(s_\beta-1)^2(s_\beta+1).
\tag{11}
\]

If \(\beta\ge\pi/2\), equation (10) is strictly negative for every \(s>1\), while \(S_s-\beta h_s\to0\) as \(s\downarrow1\). The value is thus strictly negative throughout the interior. This proves all branches of (2).

For orientation, the exact endpoint behavior is

\[
\Delta(\beta)
=\frac{2}{\pi}\left(\frac{\pi}{2}-\beta\right)^2
+O\!\left(\left(\frac{\pi}{2}-\beta\right)^3\right)
\quad(\beta\uparrow\pi/2),
\tag{12}
\]
\[
\Delta(\beta)\sim\frac{\pi^3}{6\sqrt3\,\beta^2}
\quad(\beta\downarrow0).
\tag{13}
\]

The vanishing is quadratic near the proposed confinement threshold. A small positive pressure can therefore be tolerated, but that allowance becomes small as \(t=e^{-\beta}\) approaches \(e^{-\pi/2}\) from above.

## Rational target

The following fixed charges are strictly scalar dressed. In every row except the last take \(a_1=1\); in the last row take \(a_1=3/2\). Each exceeds the displayed onset \(a_0=s^3/2\). The final column is a strict certified lower bound for \(S_s-(-\log t)h_s\), hence also for \(\Delta(-\log t)\).

| \(t\) | \(s\) | \(B=h_s/2\) | \(a_0\) | Certified gap |
| --- | --- | --- | --- | --- |
| \(21/100\) | \(151/150\) | \(45451/6750000\) | \(3442951/6750000\) | \(33/500000\) |
| \(2/9\) | \(23/22\) | \(1035/21296\) | \(12167/21296\) | \(191/62500\) |
| \(3/13\) | \(43/40\) | \(10707/128000\) | \(79507/128000\) | \(391/50000\) |
| \(7/30\) | \(27/25\) | \(1404/15625\) | \(19683/31250\) | \(971/100000\) |
| \(1/4\) | \(17/15\) | \(544/3375\) | \(4913/6750\) | \(27/1000\) |
| \(3/10\) | \(21/16\) | \(3885/8192\) | \(9261/8192\) | \(137/1000\) |

In particular, the target at \(t=2/9\) is

\[
\alpha=\left(1,\frac{1035}{21296},\frac{1035}{21296},0\right),
\qquad
S_s=\frac{\pi\sqrt{2115}}{968},
\qquad
S_s-\frac{1035}{10648}\log(9/2)>
\frac{191}{62500}.
\tag{14}
\]

At \(t=1/4\), a stronger target than the earlier \(s=6/5\) choice is

\[
\alpha=\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
S_s=\frac{8\pi\sqrt2}{75},
\qquad
S_s-\frac{1088}{3375}\log4>\frac{27}{1000}.
\tag{15}
\]

The exact optimizer (2) has tolerance approximately \(0.003058115\) at \(2/9\) and \(0.027012606\) at \(1/4\). These decimals are only orientation; the rational inequalities in the table are the operative certificates. The latter allowance is more than three times the previous sufficient bound \(203/25000\).

The [actual-nome Macdonald approach](scalar-uniform-projection.md) has residual-activity envelope

\[
\mathcal B(t)=\frac{3t+t^2}{1-t}<1
\quad\Longleftrightarrow\quad
t<\sqrt5-2.
\]

The two intermediate radii remain inside that range, with the exact tradeoff

\[
\mathcal B(2/9)=\frac{58}{63},\qquad
\mathcal B(3/13)=\frac{63}{65},\qquad
\mathcal B(7/30)=\frac{679}{690}.
\]

Thus the certified geometric allowances increase from \(0.003056\) to \(0.00782\) and \(0.00971\), while the source activity approaches one. These values help select a signed operator estimate; activity less than one alone is not such an estimate for the completed nonnormal product.

The [exact arithmetic script](scalar_pressure_tolerance_certificate.py) and its [certificate](scalar-pressure-tolerance-certificate.json) establish the table without floating-point premises. They use Machin's identity

\[
\pi=16\arctan(1/5)-4\arctan(1/239)
\]

with alternating-series bounds, the positive series

\[
\log x=2\sum_{k=0}^{K-1}\frac{z^{2k+1}}{2k+1}+R_K,
\qquad z=\frac{x-1}{x+1},
\qquad
0<R_K\le
\frac{2z^{2K+1}}{(2K+1)(1-z^2)},
\tag{16}
\]

and integer-square-root bounds on the positive algebraic radicand. The script checks every inequality with rational arithmetic.

## Conditional original-index consequence

Fix \(\tau>0\), \(r_N=e^{-\tau/N^2}\), and retain the physical balance \(q=xuv/p\). Define the completed signed supremum

\[
M_N(t)=\sup_{\theta\in\mathbb T^4}
\left|I_N(r_Ne^{i\theta_1},
te^{i\theta_2},te^{i\theta_3},te^{i\theta_4})\right|,
\qquad
\mathcal P^+(t)=
\limsup_{N\to\infty}\frac1{N^2}\log(1+M_N(t)).
\tag{17}
\]

The exact four-charge Cauchy formula gives

\[
|c_N(a)|\le M_N(t)
\exp\!\left(\frac{\tau a_1}{N^2}+\beta h(a)\right),
\qquad \beta=-\log t.
\tag{18}
\]

In each fixed local window there are only polynomially many lattice points. Taking the upper limit through all integer ranks first, then shrinking the window, therefore proves

\[
\boxed{s_+(\alpha)\le\mathcal P^+(t)+\beta h(\alpha).}
\tag{19}
\]

The scalar Cauchy factor has bounded logarithm on each fixed intensive window and contributes zero quadratic rate. The argument keeps the full already-signed coefficient array and requires no cancellation-free five-charge interpretation.

Consequently, an actual signed bound

\[
\boxed{\mathcal P^+(t)<\Delta(-\log t)}
\tag{20}
\]

at any \(e^{-\pi/2}<t<1\) would refute the universal entropy equality at (3), and by continuity on an open neighborhood inside the same scalar-dressed phase. Each rational gap in the table is a simpler sufficient threshold. No lower bound on coefficients at those small charges is needed for this conditional upper-bound argument.

Conversely, (1) shows that this particular single-radius Cauchy comparison cannot produce a strict gravitational gap if its pressure bound is at least \(\Delta(\beta)\). For \(\beta\ge\pi/2\), the nonnegative quantity \(\mathcal P^+\) cannot satisfy (20). This limits the comparison method; it is not a statement about whether the actual entropy equality holds.

## Good-set allowance

The quantitative phase-completion theorem in [scalar-phase-uniformity.md](scalar-phase-uniformity.md) applies to a signed pressure bound \(\epsilon_N\) on a scalar set whose exceptional length is \(\mu_N\), uniformly over all transverse phases. With

\[
c=\frac14\log(1/t),\qquad A_t=2G(\sqrt t),
\]

it gives

\[
\mathcal P^+(t)\le
\limsup_N\epsilon_N+
2A_t\sqrt{\frac{3\limsup_N(N\mu_N)}{2\pi c}}.
\tag{21}
\]

The complete source norm already proves \(A_t<23\) for \(t\le1/4\). At \(t=1/4\), \(c>1/4\); therefore the new target permits the concrete sufficient conditions

\[
\limsup_N\epsilon_N\le\frac1{1000},
\qquad
\limsup_N N\mu_N\le10^{-7}.
\tag{22}
\]

Indeed the right side of (21) is less than

\[
\frac1{1000}+46\sqrt{2\cdot10^{-7}}
<\frac{11}{500}<\frac{27}{1000}.
\tag{23}
\]

At \(t=2/9\), \(c>3/8\), so another sufficient certificate is

\[
\limsup_N\epsilon_N\le\frac1{2000},
\qquad
\limsup_N N\mu_N\le2\cdot10^{-9}.
\tag{24}
\]

Its completed pressure is below

\[
\frac1{2000}+46\sqrt{\frac{8\cdot10^{-9}}3}
<\frac3{1000}<\frac{191}{62500}.
\tag{25}
\]

These allowances concern the actual signed good-set estimate. No such full-transverse estimate is supplied here. The exact nonnormal Macdonald product and rational-phase teams must still establish that missing input; geometric optimization alone does not control the original index.

The [angular-radius comparison](angular-radius-convexity.md) also treats anisotropic operator references. Log-convexity and the exact \(p\leftrightarrow q\) symmetry imply that the balanced angular radius minimizes the complete signed torus supremum. An anisotropic radius can improve a residual-activity estimate while its actual supremum is larger; at the displayed \(\alpha_4=0\) targets, a sufficiently small anisotropic pressure bound remains a valid certificate.
