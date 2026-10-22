# Explicit exclusion of the upper infinity notch

Date: 2026-10-22. A certified vertex of the indented contour, followed by explicit angular and radial estimates, proves that the actual marked \(\chi_2\) contact detector satisfies

$$
\boxed{|u|>\frac3{40}}
\tag{1}
$$

throughout the upper notch

$$
|\operatorname{Re}w|\le\frac1{16},\qquad
\pi-\frac1{16}\le\operatorname{Im}w<\pi,
\qquad w=\Log\frac m{1-m}.
\tag{2}
$$

There is no opposite-pair contact or canonical bundle jump there. The proof uses the actual continued branch and requires no identification of a braided Fredholm asymptotic at infinity. No new ODE trajectory is computed: the three initial inequalities are read from the existing certified vertex data.

## Actual transformed equation and seed

Use the [marked spinor lift](complex-gap-schlesinger-strip-flow.md), and set

$$
t=\frac1{1-m}=1+e^w.
\tag{3}
$$

For \(\operatorname{Im}t>0\), one also has \(\operatorname{Im}m>0\). Since \(dt/dw=t-1\), the exact transformed equations are

$$
\boxed{
a_t=\frac{bu}{t},\qquad
b_t=\frac{au}{t(1-t)},\qquad
u_t=-\frac{ab}{1-t}.}
\tag{4}
$$

Put \(P=a+b\), \(Q=a-b\). Then

$$
\begin{aligned}
P_t&=\frac{uP}{t}+\frac{u(P+Q)}{2(1-t)},\\
Q_t&=-\frac{uQ}{t}-\frac{u(P+Q)}{2(1-t)},\\
u_t&=-\frac{P^2-Q^2}{4(1-t)}.
\end{aligned}
\tag{5}
$$

Take \(d=1/16\) and the already certified contour vertex

$$
w_*=d+i(\pi-d),\qquad t_*=1-e^{d-id},\qquad R=|t_*|.
\tag{6}
$$

The [seed assertions](complex-gap-upper-infinity-seed.json), checked by [the interval extraction script](complex_gap_upper_infinity_seed.py) from [the indented count data](complex-gap-indented-count.json), establish

$$
\boxed{
0<R<\frac1{10},\qquad
M_*:=\max(|P_*|,|Q_*|)<\frac7{25},\qquad
\left|u_*+\frac{3i}{20}\right|<\frac1{500}.}
\tag{7}
$$

For orientation, \(t_*\approx-0.0624160+0.0664876i\), \(R\approx0.0911941\), \(M_*\approx0.279106\), and \(u_*\approx0.000606718-0.151551234i\). These decimal values do not enter the proof. The source vertex belongs to the actual lower-anchor continuation used in the certified contour, so (7) is not an arbitrary Painlevé initial condition.

The argument below proves (1) on the larger punctured upper half-disk

$$
0<|t|\le R,\qquad 0\le\arg t\le\pi,
\tag{8}
$$

with its boundary values understood as the continued upper-lip germs.

## Angular initialization

Write \(t=Re^{i\theta}\), starting at \(\theta_*\in(0,\pi)\). To reach any angle in \([0,\pi]\), the angular distance is at most \(\pi\). Let \(s\) denote angular arclength, in either direction. Bootstrap

$$
\left|u+\frac{3i}{20}\right|\le\frac1{20}.
\tag{9}
$$

Then \(|u|\le1/5\). From (5), the upper right derivative of \(M=\max(|P|,|Q|)\) obeys

$$
D^+M
\le\left(|\operatorname{Im}u|+\frac{R|u|}{1-R}\right)M
\le\frac29M.
\tag{10}
$$

Therefore

$$
M(s)<\frac7{25}e^{2s/9}
\le\frac7{25}e^{2\pi/9}<\frac35.
\tag{11}
$$

For the last inequality one may use \(\pi<22/7\) and the rational Taylor bound \(e^{44/63}<15/7\).

The change in \(u\) is controlled by

$$
\left|\frac{du}{ds}\right|
\le\frac{R}{2(1-R)}M(s)^2
\le\frac1{18}\left(\frac7{25}\right)^2e^{4s/9}.
$$

Using \(e^{4\pi/9}<e^{88/63}<21/5\), its integrated bound gives

$$
\begin{aligned}
\left|u+\frac{3i}{20}\right|
&<\frac1{500}
+\frac1{18}\left(\frac7{25}\right)^2
\frac{e^{4\pi/9}-1}{4/9}\\
&<\frac1{500}+\frac{98}{3125}
=\frac{417}{12500}<\frac1{25}<\frac1{20}.
\end{aligned}
\tag{12}
$$

This strictly improves the bootstrap and proves existence on the full upper semicircle. Equations (11)–(12) yield the uniform initial bounds for every radial ray:

$$
\boxed{M<\frac35,\qquad
\left|u+\frac{3i}{20}\right|<\frac1{25}
\quad (|t|=R,\ 0\le\arg t\le\pi).}
\tag{13}
$$

The two exponential comparisons used above can be verified using the positive exponential series through degree twenty, with the tail bounded by its first term divided by \(1-x/22\). Thus their stated constants require only rational arithmetic.

## Radial invariant bound

Fix an angle and set \(t=Re^{-s+i\theta}\), \(s\ge0\), so \(r=|t|=Re^{-s}\). Equations (5) become

$$
\begin{aligned}
P_s&=-uP-\frac{tu}{2(1-t)}(P+Q),\\
Q_s&=uQ+\frac{tu}{2(1-t)}(P+Q),\\
u_s&=\frac{t(P^2-Q^2)}{4(1-t)}.
\end{aligned}
\tag{14}
$$

Bootstrap

$$
\left|u+\frac{3i}{20}\right|\le\frac3{40}.
\tag{15}
$$

It follows that \(|\operatorname{Re}u|\le3/40\) and \(|u|\le9/40\). Hence

$$
D^+M\le\left(\frac3{40}+\frac9{40}\frac r{1-r}\right)M.
$$

Since

$$
\int_0^\infty\frac{Re^{-s}}{1-Re^{-s}}\,ds
=-\log(1-R)\le\frac R{1-R}<\frac19,
$$

the angular bound (13) implies

$$
\boxed{
M(s)<\frac35e^{1/40}e^{3s/40}
<\frac8{13}e^{3s/40}.}
\tag{16}
$$

Here \(e^{1/40}<40/39\) follows by comparing its exponential series with the geometric series.

The total radial variation of \(u\) is therefore finite and bounded by

$$
\begin{aligned}
|u(s)-u(0)|
&\le\int_0^s\frac{Re^{-v}}{2(1-Re^{-v})}M(v)^2\,dv\\
&<\frac1{18}\left(\frac8{13}\right)^2
\int_0^\infty e^{-17v/20}\,dv\\
&=\frac{1280}{51714}<\frac1{40}.
\end{aligned}
\tag{17}
$$

Combining (13) and (17) gives

$$
\left|u+\frac{3i}{20}\right|
<\frac1{25}+\frac1{40}
=\frac{13}{200}<\frac3{40},
\tag{18}
$$

which strictly improves (15). The estimates persist for all \(s\ge0\). On every finite radial interval the components remain bounded, so the analytic ODE continues without a finite pole. Finally,

$$
|u|\ge\frac3{20}-\left|u+\frac{3i}{20}\right|>\frac3{40}.
$$

This proves (1) on (8), and also excludes a canonical bundle jump there, since the spinors and \(\Sigma\) remain finite at every nonzero \(t\).

## Coverage of the actual notch

For a point of (2), write \(w=x+i(\pi-s)\), with \(|x|\le d\), \(0<s\le d\). Then

$$
\operatorname{Im}t=e^x\sin s>0,
\qquad
|t|^2=(e^x-1)^2+2e^x(1-\cos s).
\tag{19}
$$

The latter expression increases with \(s\in[0,d]\). At fixed \(s\), its maximum for \(-d\le x\le d\) is at an endpoint: in the variable \(v=e^x\) it is the convex quadratic \(v^2-2v\cos s+1\). The positive endpoint is larger, because their difference is

$$
(e^d-e^{-d})(e^d+e^{-d}-2\cos s)>0.
$$

Thus the maximum is attained at \((x,s)=(d,d)\), which is precisely the seed (6). Hence every point of the upper notch lies in (8). The fixed singular point \(w=i\pi\), where \(t=0\), is not in the principal domain and is not claimed to be an ordinary continuation point.

## Branch scope

The starting vertex, angular paths, and radial paths all belong to the actual upper \(t\)-half-plane continuation. This explicitly avoids replacing that germ by the scalar Fredholm power-series germ reached from the lower bank of \(0<t<1\). No braid identification or unproved asymptotic formula is needed.

The [indented-body certificate](complex-gap-indented-count.json) supplies the certified seed and the contact count outside the two notches. Combined with the two strip tails and the established exclusion of \(\chi_2\) in the lower modulus half-plane, (1) removes the last upper-notch region for principal opposite-pair matching. The complete covering statement is recorded separately.
