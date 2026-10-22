# Certified interval enclosure of the first boundary anchor

Date: 2026-10-22. The first negative-slit Sturm anchor now has a rigorous Arb enclosure. Explicit bounds for every omitted series tail accompany outward-rounded ball arithmetic. Strict signs and a certified positive half-interval eigenfunction establish that the enclosed point is the unique first anchor from [the boundary spectrum theorem](complex-gap-negative-modulus-boundary-spectrum.md).

The certificate is [complex-gap-boundary-anchor-ball.json](complex-gap-boundary-anchor-ball.json), produced by [complex_gap_boundary_anchor_ball.py](complex_gap_boundary_anchor_ball.py). It uses python-flint 0.9.0 at 384-bit precision and Taylor degree 512. The earlier [floating-point anchor](complex-gap-boundary-anchor.md) supplies proposed centers only; the proof below does not assume that its reported digits are correct.

## Enclosed initial data

Define the following exact terminating decimal centers:

$$
\begin{aligned}
L_*={}&20.40349603397428026060880869749243684601610903823615153712194390369633151369995488,\\
r_*={}&0.02346242171219268306143183762863300006992648944650242302485429056425737012332048708.
\end{aligned}
\tag{1}
$$

The exact first anchor satisfies

$$
\boxed{
|L_0-L_*|<10^{-60},\qquad
|r_0-r_*|<10^{-70}.}
\tag{2}
$$

Its actual modulus and accessory parameter are

$$
\mu_1=(e^{L_0}-1)^{-1},\qquad
m_0=-\mu_1,\qquad h_0=-r_0.
\tag{3}
$$

The output balls include \(\mu_1,m_0,r_0,h_0\), the lifted initial values

$$
a_0=b_0=\sqrt{r_0},\qquad u_0=0,
\tag{4}
$$

and the lower-lip strip point

$$
w_0=-L_0-i\pi.
\tag{5}
$$

For interchange, each JSON ball contains integers \(M,R,E\) in its decimal-enclosure field, representing the rigorous enclosure

$$
[M-R,M+R]\,10^E.
\tag{6}
$$

The exported radii are slightly larger than the mathematical bracket radii because serialization also rounds outward. They are approximately \(1.000000007\times10^{-60}\) for \(L\), \(1.376832\times10^{-69}\) for \(\mu\), and \(1.000000007\times10^{-70}\) for \(r\). The human-readable display field can be wider still because it rounds the printed midpoint; consumers should use the integer representation (6).

## Trace-radius enclosure

Use

$$
F(\mu,r)=r\Delta_{-\mu}(-r)^2-\kappa,
\qquad
\kappa=\frac1{4\pi^2}.
\tag{7}
$$

The exact positive Fredholm product makes \(F\) strictly increasing in \(r\), with \(F_r\ge1\), and decreasing in \(\mu\). Let \(L_\pm=L_*\pm10^{-60}\), \(r_\pm=r_*\pm10^{-70}\). The ball image of the full \(L\)-interval supplies bounds \(\mu_{\min},\mu_{\max}\).

The worst-corner evaluations certify

$$
F(\mu_{\min},r_-)<0,\qquad
F(\mu_{\max},r_+)>0.
\tag{8}
$$

Their respective values are enclosed near

$$
-1.14558732220434417\times10^{-70},
\qquad
+1.14558732205974604\times10^{-70},
\tag{9}
$$

with numerical ball radii smaller than \(7\times10^{-116}\). Monotonicity therefore places the unique trace-three radius \(r(\mu)\) in \((r_-,r_+)\) for every \(L\in[L_-,L_+]\).

The determinant is computed by the exact endpoint recurrences in [the anchor method](complex-gap-boundary-anchor.md#canonical-trace-three-condition), at matching point \(x=1/2\). Both scalar column coefficient sequences satisfy an absolute envelope

$$
|c_j|\le \Lambda^j,\qquad
\Lambda=1+3\mu_{\max}+r_{\max}.
\tag{10}
$$

Indeed, on the checked range \(0<\mu<1/100\), \(0<r<1/30\), the absolute coefficients in either two-step recurrence are bounded by numbers \(A,B\ge0\) with \(A\ge1\) and \(A+B\le\Lambda\). The inequality \(\Lambda^2\ge A\Lambda+B\) closes the induction from the normalized first coefficients.

For a polynomial retained through degree \(N\), (10) gives explicit value and derivative tails at \(x>0\):

$$
\left|\sum_{j>N}c_jx^j\right|
\le\frac{(\Lambda x)^{N+1}}{1-\Lambda x},
\tag{11}
$$
$$
\left|\sum_{j>N}jc_jx^{j-1}\right|
\le
\Lambda(\Lambda x)^N
\frac{(N+1)-N\Lambda x}{(1-\Lambda x)^2}.
\tag{12}
$$

These tails are added as zero-centered Arb balls before forming the canonical determinant. They are not estimates from the last retained term.

## Certified Dirichlet propagation

Write \(j=(t+\mu)v'\) and use the weighted state \(Y=(v/6,j)\). The initial Frobenius series at \(t=\mu/4\) has a coefficient envelope with \(\Lambda_{\rm D}=1+2\mu_{\max}+r_{\max}\). Its value and derivative tails are bounded by (11)–(12), with the factor \(1/6\) for its first component.

The initial regular branch is positive throughout \(0<t\le\mu/4\). In the coordinate \(z=t/\mu\),

$$
\frac{v(z)}z
\ge
1-\frac{\Lambda_{\rm D}^2 z}{1-\Lambda_{\rm D}z}
>0.
\tag{13}
$$

The certified lower bound for the last expression at \(z=1/4\) exceeds \(0.648\).

At a later center \(c>0\), put \(d=c+\mu\) and \(z=(t-c)/d\). The exact first-order equation is

$$
\frac{dY}{dz}
=
\begin{pmatrix}
0&1/[6(1+z)]\\
-6rd/[(c+dz)(1-c-dz)]&0
\end{pmatrix}Y.
\tag{14}
$$

For each step the program chooses the Cauchy radius

$$
R=\frac{c_{\min}}{2d_{\max}},
\tag{15}
$$

rounded downward, and checks that all denominator lower bounds on this disk are strictly positive. A valid matrix norm bound is

$$
K=
\max\left\{
\frac{1}{6(1-R)},
\frac{6r_{\max}d_{\max}}
{(c_{\min}-d_{\max}R)(1-c_{\max}-d_{\max}R)}
\right\},
\tag{16}
$$

rounded upward. If \(\|Y(0)\|_\infty\le B\), radial integration of the analytic linear equation gives

$$
\sup_{|z|\le R}\|Y(z)\|_\infty\le M:=Be^{KR}.
\tag{17}
$$

Consequently the scalar Taylor coefficients of \(v/6\) are bounded by \(M/R^j\). For an endpoint with \(q=|z|/R<1\), the omitted value and derivative tails are

$$
E_0=\frac{Mq^{N+1}}{1-q},
\qquad
E_1=\frac MR q^N
\frac{(N+1)-Nq}{(1-q)^2}.
\tag{18}
$$

The script uses steps \(\Delta t\le c/4\), checks \(q<0.51\), and adds both tails with directed outward rounding. The flux tail is obtained from \(j=6(1+z)(v/6)_z\).

The same Taylor polynomial is evaluated on a real interval ball covering the entire step. Adding \(E_0\) proves positivity there. On all 52 steps, uniformly over the full \(L,r\) box, the certified lower bound for \(v/6\) after the initial segment exceeds \(0.0369\). The largest added Taylor tail is below \(8.78\times10^{-151}\).

## Strict midpoint signs and uniqueness

The midpoint is \(t_{\rm mid}=\sqrt{\mu(1+\mu)}-\mu\). To avoid unnecessary dependency inflation, the trace radius is separately isolated at each fixed endpoint \(L_\pm\), using monotone ball bisection of (7). Each resulting radius ball has width below \(10^{-100}\). If a bisection residual contains zero, the bound \(F_r\ge1\) gives a valid final root enclosure directly.

Propagation with these radius enclosures proves the strict flux signs

$$
\begin{aligned}
j(L_-/2)
&\in
7.3832311855038471421570405\times10^{-62}
\ \pm4.29\times10^{-88},\\
j(L_+/2)
&\in
-7.38323118550384714214840340\times10^{-62}
\ \pm8.91\times10^{-89}.
\end{aligned}
\tag{19}
$$

Here the arguments denote the logarithmic coordinate from the floating anchor note. Continuity produces a zero of the midpoint flux on the exact trace-three branch between \(L_-\) and \(L_+\).

The full-box positivity proof applies to that zero. Reflection in the symmetric logarithmic interval gives a positive Dirichlet eigenfunction on the whole interval. It therefore belongs to the first eigenvalue. The proved strict monotonicity of \(\lambda_1(\mu)/r(\mu)\) makes this first crossing unique and proves (2) for the actual marked boundary anchor.

This certificate is suitable as rigorous initial uncertainty for the Schlesinger lift. It does not itself certify a contact count on an interior contour.

## Reproduction

From the repository root:

    uv run research/n4-sym-index-dressed-entropy/work/complex_gap_boundary_anchor_ball.py \
        --floating-data research/n4-sym-index-dressed-entropy/work/complex-gap-boundary-anchor.json \
        --output research/n4-sym-index-dressed-entropy/work/complex-gap-boundary-anchor-ball.json

Arb's midpoint-radius and directed-bound semantics are documented in [the python-flint arb interface](https://python-flint.readthedocs.io/en/latest/arb.html). The program asserts every strict sign, disk separation, tail ratio, and full-step positivity condition before writing a successful certificate.
