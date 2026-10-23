# Exact coarse contour correction with the complete source

Date: 2026-10-23. The staged triangular law admits a common complex displacement that cancels every continuum stationary moment, retaining the full modular source at the original regulator. For every stage $M\ge4$, the displacement has norm at most $4/M^2$ and imaginary height at most $1/M^2$. It acts identically on the two lift colors. Its exact endpoint layer replaces the logarithmically divergent linear strain by a folded-map derivative that tends to zero.

At finite rank parameter $N$, the remaining stationary-moment functional is solely the explicit diagonal correction, bounded by $1/(5N)$ at every harmonic. This is a theorem about the corrected coarse probability measure. It does not construct an empirical critical configuration, remove the individual optical force, establish a microscopic divisor guard after discretization, or identify a physical-cycle contribution. The new deduction awaits separate independent review.

The starting law and the $M^{-2}$ obstruction are [the mesoscopic correction note](finite-beta-mesoscopic-newton-obstruction-33.md). The [common-map expansion](finite-beta-common-map-moment-correction-34.md) already cancels the leading defect with a Clausen displacement. Here a linear integral equation for a complex density, followed by a positive cumulative parametrization of its contour, performs the nonlinear correction exactly at the level of all continuum moments.

## Corrected law

Fix integers $M\ge4$ and $N\ge2$. Retain $\delta=\delta_N=\beta/N^2$ throughout. Put

$$
\epsilon=\frac1M,
\qquad
x_p=\frac{p+1/2}{M},
\qquad 0\le p<M.
\tag{1}
$$

There is a continuous simple contour $y:[0,1]\to\mathbb C$, analytic on the open parameter interval, such that

$$
y(0)=0,
\quad y(1)=1,
\quad y(1-t)=1-y(t),
\quad
|y(t)-t|\le\frac4M,
\quad
|\operatorname{Im}y(t)|\le\frac1M.
\tag{2}
$$

The corrected law is the positive probability measure

$$
\begin{aligned}
\int\varphi(r)\,d\mu_{M,N}^{\mathrm{corr}}(r)
=\frac1M\sum_{p=0}^{M-1}\int_0^1
\bigg[&(1-x_p)\varphi\!\left(\frac{p+y(t)}M\right)\\
&+x_p\varphi\!\left(\frac{p+y(t)}M-1\right)\bigg]dt.
\end{aligned}
\tag{3}
$$

All weights and the parameter measure $dt$ in (3) are real and nonnegative. Relative to the original stage law, this is the common periodic displacement

$$
u_M\!\left(\frac{p+t}M\right)
=\frac{y(t)-t}{M},
\qquad
\boxed{\ \|u_M\|_\infty\le\frac4{M^2},
\quad\|\operatorname{Im}u_M\|_\infty\le\frac1{M^2}.\ }
\tag{4}
$$

The contour is allowed to depend on $N$ through the original modular coefficients. Reflection in (2) gives exact mean zero in (3).

Let $a_m=\int e^{2\pi imr}d\mu$ and $b_m=\int r e^{2\pi imr}d\mu$, and let $E_m$ be the full source moment in [the finite-rank moment identity](finite-beta-real-limit-moment-rigidity-32.md), equation (8). Define the continuum stationary-moment functional, for $m\ge1$, by

$$
\begin{aligned}
\mathcal D_m^{\infty}
&=b_m+a_m+\sum_{j=1}^{m-1}a_ja_{m-j}+E_m,\\
\mathcal D_{-m}^{\infty}
&=b_{-m}-a_{-m}-\sum_{j=1}^{m-1}a_{-j}a_{-(m-j)}+E_{-m}.
\end{aligned}
\tag{5}
$$

Then the corrected law satisfies

$$
\boxed{\ \mathcal D_m^{\infty}=0\quad(m\in\mathbb Z\setminus\{0\}).\ }
\tag{6}
$$

If the finite-rank term $\mp(m/N)a_{\pm m}$ is restored in (5), the exact result is

$$
\boxed{
\mathcal D_{\pm kM}^{N}
=\mp\frac{kM}{N}a_{\pm kM},
\qquad
|\mathcal D_{\pm kM}^{N}|\le\frac1{5N},
\qquad k\ge1.
}
\tag{7}
$$

Every moment in (5) and (7) vanishes outside $M\mathbb Z$. The finite-rank functional here is evaluated on the continuous law (3); it becomes an actual tested finite-particle force only after replacing that law by an empirical configuration and controlling the resulting error.

## One-period equation

Use the effective coefficients

$$
c_l=C_{lM}(\delta_N),
\qquad
v_l=M V_{lM}(\delta_N),
\qquad l\ge1.
\tag{8}
$$

They include all multiples of $M$. The other physical source modes disappear by the exact rotation symmetry of the moments, rather than by truncation. With

$$
\begin{aligned}
\widetilde h(z)&=\sum_{l\ge1}c_l(e^{2\pi ilz}-e^{-2\pi ilz}),\\
\widetilde v(z)&=\sum_{l\ge1}v_l(e^{2\pi ilz}+e^{-2\pi ilz}),\\
\widetilde S(z)&=\widetilde h(z)+z\widetilde h'(z)+\widetilde v'(z),
\end{aligned}
\tag{9}
$$

the effective force is

$$
2\pi\cot\pi(y-s)+2\pi i\epsilon(y-s)+\widetilde S(y-s).
\tag{10}
$$

The Gaussian coefficient is $\epsilon$, whereas the affine coefficient in (9) is $c_l$ and the periodic coefficient is $v_l=M V_{lM}$. These factors follow either by averaging the $M$ folded rotations or directly from the exact moment formula: $a_{kM}=A_k$, $b_{kM}=\epsilon B_k$, and $(kM)C_{kM}\,b=kc_k B$.

First solve (10) on the real interval with a complex density $\rho$. Define the circular Hilbert transform by

$$
(Hf)(y)=\operatorname{PV}\int_0^1\cot\pi(y-s)f(s)\,ds,
\qquad
H e^{2\pi ily}=-i\operatorname{sgn}(l)e^{2\pi ily}.
\tag{11}
$$

It is an isometry on the mean-zero part of $L^2(0,1)$ and satisfies $H^2=-I$ there. Let $q(y)=y-1/2$, and impose reflection symmetry $\rho(1-y)=\rho(y)$ and mass one. Then the mean of $y$ is $1/2$. The required equation is

$$
H\rho+i\epsilon q+\frac1{2\pi}\widetilde S\rho=0,
\qquad
(\widetilde S\rho)(y)=\int_0^1\widetilde S(y-s)\rho(s)\,ds.
\tag{12}
$$

The source is odd, so $\widetilde S\rho$ is reflection-odd and has zero mean. Consequently (12) is equivalent to

$$
\boxed{
\rho=\rho_0+T\rho,
\qquad
\rho_0=1-\frac{i\epsilon}{\pi}\log(2\sin\pi y),
\qquad
T=\frac1{2\pi}H\widetilde S.
}
\tag{13}
$$

Here $Hq=-\pi^{-1}\log(2\sin\pi y)$. The density $\rho_0$ is the exact bare solution, not its first-order approximation.

## Complete-source inverse

Write

$$
Q=400^{-M}.
$$

The uniform physical coefficient estimate gives

$$
|c_l|\le\frac{51}{50}\frac{\epsilon Q^l}{l},
\qquad
|v_l|\le\frac{33}{10}\frac{Q^l}{l}.
\tag{14}
$$

For real $|z|\le1$, termwise estimation of (9) gives

$$
\frac1{2\pi}|\widetilde S(z)|
\le\sum_{l\ge1}
\left[\frac{51\epsilon}{50\pi l}
+\frac{51\epsilon}{25}+\frac{33}{5}\right]Q^l
\le\frac{8Q}{1-Q}.
\tag{15}
$$

The unit interval Schur bound and (11) therefore imply

$$
\|T\|_{2\to2}\le\kappa_M:=\frac{8Q}{1-Q}<1.
\tag{16}
$$

The Neumann series $(I-T)^{-1}\rho_0$ gives a unique reflection-even $L^2$ solution of mass one. Moreover,

$$
\|\rho_0\|_2^2=1+\frac{\epsilon^2}{12},
\qquad
\|\rho\|_2<2.
\tag{17}
$$

The output of $T$ has mean zero. Reflection symmetry is preserved because $H$ maps reflection-odd functions to reflection-even functions. These observations prove all the normalization claims rather than adding them as separate assumptions.

## Analytic logarithmic form

The $L^2$ solution has enough explicit analytic structure to construct its positive contour parametrization. Let

$$
A_l=\int_0^1e^{2\pi ily}\rho(y)\,dy,
\qquad
B_l=\int_0^1q(y)e^{2\pi ily}\rho(y)\,dy.
\tag{18}
$$

Reflection gives $A_{-l}=A_l$ and $B_{-l}=-B_l$. Equation (17) yields $|A_l|\le2$, $|B_l|<1$. Direct expansion gives

$$
\widetilde S\rho(y)
=\sum_{l\ge1}\left[p_l\sin(2\pi ly)+q_l q(y)\cos(2\pi ly)\right],
\tag{19}
$$

where

$$
\begin{aligned}
p_l&=2ic_lA_l-4\pi l v_l A_l-4\pi l c_lB_l,\\
q_l&=4\pi ilc_lA_l.
\end{aligned}
\tag{20}
$$

The elementary Fourier identity

$$
H\bigl[q(y)\cos(2\pi ly)\bigr]
=-\frac{\cos(2\pi ly)}\pi L(y)
-\frac1\pi\sum_{j=1}^{l-1}\frac{\cos(2\pi(l-j)y)}j
-\frac1{2\pi l},
\quad L(y)=\log(2\sin\pi y),
\tag{21}
$$

follows from the Fourier series of $q$ and $H\sin=-\cos$. The constant in (21) is necessary to preserve the zero mean. It proves

$$
\rho(y)=1-\frac{i\epsilon}{\pi}L(y)+a(y)L(y)+b(y),
\tag{22}
$$

with

$$
\begin{aligned}
a(y)&=-\sum_{l\ge1}\frac{q_l}{2\pi^2}\cos(2\pi ly),\\
b(y)&=-\sum_{l\ge1}\frac{p_l}{2\pi}\cos(2\pi ly)
-\sum_{l\ge1}\frac{q_l}{2\pi^2}
\sum_{j=1}^{l-1}\frac{\cos(2\pi(l-j)y)}j
-\sum_{l\ge1}\frac{q_l}{4\pi^2l}.
\end{aligned}
\tag{23}
$$

Consider the closed parallelogram $P_\epsilon$ with successive vertices

$$
0,\qquad z_+=1+\frac\epsilon4+i\epsilon,
\qquad1,\qquad z_-=-\frac\epsilon4-i\epsilon.
\tag{24}
$$

Its real-axis intersection is $[0,1]$. The principal logarithm $L$ is analytic in its interior: $2\sin\pi y$ does not meet the negative real axis there. The only boundary singularities are the integrable logarithms at $0,1$.

On this parallelogram, $|\cos(2\pi ly)|\le e^{2\pi l\epsilon}<5^l$. Equations (14), (17), and (20) give $|p_l|\le111Q^l$ and $|q_l|\le33\epsilon Q^l$. Using $\sum_{j<l}j^{-1}\le l$ in (23) then proves the convenient bound

$$
\boxed{
|\rho(y)-\rho_0(y)|
\le K_M\bigl(1+\epsilon|L(y)|\bigr),
\qquad
K_M=\frac{100Q}{(1-5Q)^2}
\le\frac{\epsilon^2}{1000}.
}
\tag{25}
$$

For example, the logarithmic coefficient is bounded by $2\epsilon(5Q)/(1-5Q)$, and the remaining part by $20(5Q)/(1-5Q)^2$. The final inequality in (25) holds at $M=4$ and persists because $M^2 400^{-M}$ decreases, while the denominator increases. Every series in (23) is normally convergent on this fixed-height domain.

## Positive cumulative contour

Define the analytic primitive

$$
X(y)=\int_0^y\rho(z)\,dz,
\qquad X(0)=0.
\tag{26}
$$

The endpoint limits exist. Since the real-interval density has mass one and is reflection-even,

$$
X(1)=1,
\qquad X(1-y)=1-X(y).
\tag{27}
$$

Here are direct bounds proving that every $t\in(0,1)$ has one inverse in the parallelogram; no properness assumption is needed. Write $L=\ell+i\vartheta$ and $L_-=\max(-\ell,0)$. On $P_\epsilon$,

$$
|\vartheta|<\pi,
\qquad
\ell\le\log(2\cosh(\pi/4))<1,
\qquad
|L|\le L_-+5.
\tag{28}
$$

Combining (25) with $\rho_0=1+\epsilon\vartheta/\pi-i\epsilon\ell/\pi$ gives

$$
\operatorname{Re}\bigl(e^{-i\pi/4}\rho(y)\bigr)
\ge\frac13+\frac\epsilon8L_->0.
\tag{29}
$$

For any two points in the convex parallelogram, integrate (29) along the connecting segment. The quotient $(X(y)-X(z))/(y-z)$ has positive real part after this fixed rotation, so it cannot vanish. The integrable endpoint limits give the same conclusion on the closure. Thus $X$ is injective, including its boundary.

The boundary location is also explicit:

$$
\begin{aligned}
\operatorname{Im}\bigl(z_+\rho(y)\bigr)
&\ge\frac\epsilon3+\frac\epsilon8L_->0,\\
\operatorname{Im}\bigl(z_-\rho(y)\bigr)
&\le-\frac{2\epsilon}3-\frac{\epsilon^2}{32}L_-<0.
\end{aligned}
\tag{30}
$$

For completeness, the bare lower bounds before (25) is subtracted are $19\epsilon/48+\epsilon L_-/4$ for the first line and $-35\epsilon/48-\epsilon^2L_-/16$ for the second. The errors are at most $(9/8)K_M(9/4+\epsilon L_-)$ and $(5\epsilon/4)K_M(9/4+\epsilon L_-)$, respectively. The last bound in (25) gives (30).

Along the segment from $0$ to $z_+$, (30) puts $X$ strictly above the real axis; along the segment from $0$ to $z_-$ it puts $X$ strictly below. Reflection (27) gives the corresponding bounds on the other two sides. Therefore $X(\partial P_\epsilon)$ is a simple closed curve whose upper and lower arcs join $0$ to $1$ in their respective half-planes. Its interior contains the real interval $(0,1)$. The argument principle, together with injectivity, gives the claimed unique inverse

$$
y(t)=X^{-1}(t),\qquad0\le t\le1.
\tag{31}
$$

This converts the initially complex density into the positive parameter measure:

$$
\rho(y(t))y'(t)=1,
\qquad \rho(y)\,dy=dt.
\tag{32}
$$

The contour is inside $P_\epsilon$, giving the height bound in (2). An explicit displacement bound follows without numerical inversion. On $P_{1/4}$,

$$
|L(z)|\le5+\log_+\frac1{|z|}+\log_+\frac1{|1-z|}.
\tag{33}
$$

Indeed $|2\sin\pi z|\ge4\operatorname{dist}(z,\mathbb Z)$ on the relevant rectangle, while its logarithm has real part at most one and argument at most $\pi$. Every straight segment from $0$ to $y\in P_{1/4}$ has length below $9/8$. Integrating the first logarithm in (33) costs at most one; integrating the second costs less than two, by projection onto that segment. Hence

$$
\int_{[0,y]}|L(z)|\,|dz|<9.
$$

Equations (22), (25), and (26) give

$$
|X(y)-y|
\le\frac{9\epsilon}{\pi}
+K_M\left(\frac98+9\epsilon\right)<4\epsilon.
\tag{34}
$$

Substitute $X(y(t))=t$ to obtain (2) and (4).

## Exact moment cancellation

The integral equation (12) implies the vanishing of the effective stationary moments. This step is valid for the complex $L^2$ density: pair the cotangent terms first, using the polynomial divided difference of $e^{2\pi iky}$, or approximate $\rho$ in $L^2$ by trigonometric polynomials and use boundedness of $H$. The paired kernel has no cotangent singularity. The source is normally convergent, and its remaining factors are bounded on the real interval.

Thus, with $A_k,B_k$ as in (18), the exact positive-index equation is

$$
\epsilon B_k+A_k+\sum_{j=1}^{k-1}A_jA_{k-j}
+\widetilde E_k=0,
\qquad k\ge1,
\tag{35}
$$

and the negative-index equation has the opposite cotangent signs. The effective source $\widetilde E_k$ uses the complete coefficients $(c_l,v_l)$.

For every integer $k$, the functions $e^{2\pi iky}\rho(y)$ and $(y-1/2)e^{2\pi iky}\rho(y)$ are analytic inside $P_\epsilon$ and have only integrable endpoint logarithms. Their contour integrals from $0$ to $1$ therefore do not depend on the path. Deforming the real interval to (31) and using (32) preserves both sets of moments exactly. No positivity is needed during this intermediate deformation; positivity holds for the final parameter measure (3).

Averaging the $M$ rotations in (3) now gives

$$
a_m=b_m=0\quad(m\notin M\mathbb Z),
\qquad
a_{kM}=A_k,
\qquad
b_{kM}=\epsilon B_k.
\tag{36}
$$

The physical source moment reduces to $\widetilde E_k$ by (8). Hence (35) and its negative counterpart are exactly (6). This proves cancellation of both signs and all harmonics, including arbitrarily high multiples of $M$, without a nonlinear expansion in $ku_M$.

In the bare case, the moments are particularly explicit:

$$
\begin{aligned}
A_k=A_{-k}&=\frac{i\epsilon}{2\pi k},\\
\epsilon B_k=-\epsilon B_{-k}
&=-\frac{i\epsilon}{2\pi k}
+\frac{\epsilon^2H_{k-1}}{2\pi^2k},
\qquad H_0=0.
\end{aligned}
\tag{37}
$$

The quadratic convolution is canceled exactly by the second term in $B_k$. The Clausen correction is the first expansion of the inverse cumulative map, while (31) includes all these nonlinear terms.

## Finite-rank term

The full source produces no continuum remainder. To bound the sole finite-rank correction in (7), it remains to control $kA_k$ uniformly. Let $G=\widetilde S\rho$ on the real circle. Equations (19)–(20) and the coefficient bounds give its circular total variation

$$
\operatorname{TV}(G)
\le\sum_{l\ge1}
\left[2\pi l|p_l|+(2+\pi l)|q_l|\right]
\le\frac{1000Q}{(1-Q)^2}.
\tag{38}
$$

The second term includes the jump of $q(y)\cos(2\pi ly)$ at the seam. Fourier integration by parts and (13) therefore imply

$$
k|A_k|
\le\frac\epsilon{2\pi}
+\frac{\operatorname{TV}(G)}{4\pi^2}.
\tag{39}
$$

For all $M\ge4$, the right side multiplied by $M$ is below $1/5$; the elementary bound follows at $M=4$ from $\pi>3$, and $M400^{-M}/(1-400^{-M})^2$ decreases. This proves (7). For example, the weighted sum of both signs obeys

$$
\sum_{k\ge1}4^{-k}
\left(|\mathcal D_{kM}^{N}|+|\mathcal D_{-kM}^{N}|\right)
\le\frac{2}{15N}.
\tag{40}
$$

These are exact functionals of the continuous corrected law. Discretization and optical equilibration may introduce additional terms and are not included in (40).

The [arithmetic program](finite-beta-exact-coarse-contour-correction-34.py) checks the rational margins in (25), (29)–(30), and (39), using $3<\pi<4$. It also checks (21) at 150 exact Fourier coefficients and the bare harmonic convolution in (37) at 24 degrees. The [saved result](finite-beta-exact-coarse-contour-correction-34.json) gives $\kappa_4<3.126\times10^{-10}$, $K_4<3.907\times10^{-9}$, and the finite-rank coefficient bound $0.166666672<1/5$. This computation performs no particle solve or continuum stationary solve; the existence argument is (13)–(31).

## Endpoint layer and geometric limit

The coefficient of the endpoint logarithm is explicit. Define

$$
\gamma=\epsilon+2\sum_{l\ge1}lc_lA_l,
\qquad
|\gamma-\epsilon|
\le\frac{4.08\epsilon Q}{1-Q}.
\tag{41}
$$

Then, as $y\to0$ inside the chosen domain,

$$
\rho(y)=-\frac{i\gamma}{\pi}\log y+O(1),
\qquad
X(y)=-\frac{i\gamma}{\pi}y\log y+O(y).
\tag{42}
$$

Consequently

$$
\boxed{
y(t)\sim\frac{i\pi t}{\gamma\log t},
\qquad
y'(t)\sim\frac{i\pi}{\gamma\log t}\longrightarrow0
\quad(t\downarrow0).
}
\tag{43}
$$

Reflection gives the other endpoint. The common periodic displacement extends with derivative $u_M'\to-1$ at every stage boundary, while the folded map $x+u_M(x)$ has derivative tending to zero. The linear logarithmic strain becomes order one when $|\log t|$ is comparable to $M$; (43) is its nonlinear endpoint layer. The map is analytic away from the boundaries and is $C^1$ after periodic gluing, but its higher derivatives need not remain bounded there.

The inverse contour is injective in the complex plane. In the bare case it can also be confined to $0<\operatorname{Re}y<1$, where $\operatorname{Re}\rho_0>0$, giving $\operatorname{Re}y'>0$. For the full physical source, the small complex change in $\gamma$ can rotate the limiting endpoint tangent. A globally monotone real projection or preservation of every real pair gap is therefore not asserted.

One quantitative substitute holds on the single arc. For $y,z\in P_\epsilon$, the same logarithm estimate as (33), integrated along their segment, gives

$$
|X(y)-X(z)|
\le |y-z|\left[4+2\epsilon\log\frac2{|y-z|}\right].
\tag{44}
$$

Thus the inverse has a controlled logarithmic modulus rather than an arbitrary loss of continuity. Equation (44) is not a bound across all translated vector seams of a discretized multi-color array.

The corrected coarse law still tends to the triangular measure: its transport distance from the original stage law is at most $4/M^2$, while the latter differs from the triangle by $O(1/M)$. The density correction has removed the retained mesoscopic force moment without changing that limiting profile.

## Remaining microscopic task

The construction supplies an exact, complete-source coarse target before microscopic matching. No color-dependent displacement is necessary to cancel the continuum stationary-moment functional. The effective local folded derivative approaches zero at the interfaces, which identifies the coupling regime required of any microscopic cell family there.

The individual force is a stronger object than its folded moments. Constructing finite particles near (3) still requires the optical equilibrium, control of the interface discretization and pair divisors, and an inverse for the resulting coupled problem. Neither the coarse positive contour nor the small finite-rank moment term proves those properties. Physical-cycle transport and signed coefficient extraction remain separate requirements.
