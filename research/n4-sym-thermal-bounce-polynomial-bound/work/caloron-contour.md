# Caloron weight on a continued profile contour

## Result and scope

The exact rank-dependent one-loop weight found in [caloron-determinant.md](caloron-determinant.md) does not by itself suppress a continued moduli integral. A fully evaluated BPST-shaped profile model with precisely that weight has

\[
\boxed{
J_N^\gamma(z_b)
=C\,N^{5/2}\exp(Nh_*)[1+O(N^{-1})],
\qquad
\operatorname{Re}h_*=\log(1+\pi^4/16)>0,
\quad C\ne0.
}
\tag{1}
\]

Its physical positive-real integral and its undeformed endpoint integral are bounded uniformly in rank. The growth in (1) comes from the residue required by the prescribed continuation, with a nonzero Gaussian saddle. Thus it is an explicit contour calculation, rather than an estimate obtained only by locating complex profile poles.

The exact Harrington–Shepard denominator also admits a completed model calculation: [caloron-hs-contour.md](caloron-hs-contour.md) derives its center integral, Stieltjes monodromy, and actual residue cycle $a=-i\pi z_bv$, $0\leq v\leq1$. Its continued amplitude is a nonzero constant times $N^{-3/2}e^{Nh_0}[1+O(N^{-1})]$, where $\operatorname{Re}h_0=2+2\log\sinh(\pi/2)=3.666947407326\ldots$. Global saddle dominance there has an analytic local proof and an Arb interval certificate away from the origin.

These results concern the explicitly stated models. They do not evaluate the saturated and thermally normalized cubic insertion in [caloron-insertion.md](caloron-insertion.md), supply its leading coefficient, or control corrections along $\lambda_N=\sqrt N$. Consequently they do not decide problem 117.

## Positive-real model

Put $y=x^2=(\pi\rho/\beta)^2$ and write the rank-dependent weight as

\[
W_N(y)=(1+2y)^{2N}e^{-4Ny}
=e^{Nh(y)},
\qquad h(y)=2\log(1+2y)-4y.
\tag{2}
\]

For integer $N$, the first expression is entire in $y$. The logarithm in the second expression is only a convenient local representation. On the nonnegative real ray, $0<W_N(y)\leq1$.

Let $q(u)=u(1-u)$ and define, initially for real positive $z$,

\[
J_N(z)=\int_0^1du\,q(u)^2
\int_0^\infty dy\,
\frac{yW_N(y)}{[y+\pi^2q(u)z^2]^4}.
\tag{3}
\]

This is an absolutely convergent positive integral. It is a center-integrated product of two BPST-shaped profiles, since ordinary Feynman parametrization gives

\[
\begin{aligned}
&\int_{\mathbb R^4}
\frac{d^4c}
{[y+|c|^2]^3[y+|c-\pi z e_0|^2]^3}\\
&\hspace{1cm}=
\frac{3\pi^2}{2}
\int_0^1du\,
\frac{q(u)^2}{[y+\pi^2q(u)z^2]^4}.
\end{aligned}
\tag{4}
\]

Equation (4) follows by combining the denominators, shifting $c$, and using
$\int d^4c\,(c^2+M^2)^{-6}=\pi^2\Gamma(4)(M^2)^{-4}/\Gamma(6)$.
The size density $y\,dy$ in (3) is part of the chosen model; it makes the small-size corner integrable. It has not been obtained from the complete SYM insertion and measure. In particular the BPST model is not a thermal-periodic correlator.

At the initial point $r_b=1/\sqrt2$, dropping $W_N\leq1$ and doing the size integral gives

\[
0<J_N(r_b)\leq
\int_0^1du\,\frac{q^2}{6(\pi^2q/2)^2}
=\frac{2}{3\pi^4}.
\tag{5}
\]

## Exact sheet and residue

For fixed $u\in(0,1)$ set $t=\pi^2qz^2$. Along the prescribed arc

\[
z=2^{-1/2}e^{3\pi i s/4},\qquad 0\leq s\leq1,
\]

the continuous argument of $t$ increases from zero to $3\pi/2$. It crosses the negative real axis from above at $s=2/3$. Accordingly the pole $y=-t$ crosses the positive size contour from below to above. The continued contour passes above that pole, adding a clockwise residue relative to the final straight positive ray.

More explicitly, for any entire $f$ with the required decay on the positive ray,

\[
S_a(t)=\int_0^\infty\frac{f(y)}{(y+t)^a}\,dy,
\quad a\in\mathbb N,
\]

has the continuation

\[
\boxed{
S_a^\gamma(t_b)
=S_a^{\rm pr}(t_b)
-\frac{2\pi i}{(a-1)!}f^{(a-1)}(-t_b).
}
\tag{6}
\]

Here $S_a^{\rm pr}$ denotes the undeformed integral with the principal cut in the $t$ plane. The sign is also fixed by the boundary values $S_1(-s+i0)=\operatorname{PV}S_1-i\pi f(s)$ and $S_1(-s-i0)=\operatorname{PV}S_1+i\pi f(s)$. Differentiating $S_1$ with respect to $t$ proves (6) for higher pole order; the derivative signs cancel those from $f(-t)$.

There is an independent exact special-function check. For $f(y)=P(y)e^{-4Ny}$ with polynomial $P$, polynomial division gives

\[
S_1(t)=E_P(t)+P(-t)e^{4Nt}E_1(4Nt),
\tag{7}
\]

where $E_P$ is a polynomial in $t$. On this path the continuous argument at the endpoint exceeds the principal argument by $2\pi$, and $E_1^{\gamma}=E_1^{\rm pr}-2\pi i$. This follows directly from $E_1'(w)=-e^{-w}/w$ and the residue at zero, and again yields (6). Thus no asymptotic contour choice is being used to fix the sheet.

In (3), $f_N(y)=yW_N(y)$, $a=4$, and $z_b^2=-i/2$. Therefore the exact continued endpoint is

\[
\begin{aligned}
J_N^\gamma(z_b)&=J_N^{\rm pr}(z_b)+\Delta J_N,\\
\Delta J_N&=-\frac{2\pi i}{6}
\int_0^1du\,q(u)^2 f_N'''(s(u)),\\
s(u)&=\frac{i\pi^2}{2}q(u).
\end{aligned}
\tag{8}
\]

The $u$ endpoints cause no additional monodromy: the original double integral is integrable there, and the residue integrand is analytic in $q$ at zero. Equivalently, (6) may first be integrated on $\varepsilon<u<1-\varepsilon$ and then continued to $\varepsilon=0$ by the convergent endpoint expressions.

The straight-ray endpoint term in (8) remains uniformly bounded:

\[
\begin{aligned}
|J_N^{\rm pr}(z_b)|
&\leq\int_0^1du\,q^2
\int_0^\infty\frac{y\,dy}{[y^2+(\pi^2q/2)^2]^2}\\
&=\frac{2}{\pi^4}.
\end{aligned}
\tag{9}
\]

Replacing the inherited contour by the straight ray would discard the second term in (8), even though both endpoint formulae are finite at every rank.

## Nonzero saddle

Along the residue curve,

\[
\operatorname{Re}h(s(u))
=\log[1+\pi^4q(u)^2].
\tag{10}
\]

This has a unique strict maximum at $u_*=1/2$. It is also a complex stationary point because $s'(u_*)=0$. Define

\[
\begin{aligned}
y_*&=s(1/2)=\frac{i\pi^2}{8},
&w&=\frac{\pi^2}{4},\\
h_*&=2\log(1+iw)-\frac{i\pi^2}{2},
&Q&=\frac{\pi^4}{2(1+iw)}.
\end{aligned}
\tag{11}
\]

With $v=u-1/2$,

\[
h(s(u))=h_*-Qv^2+O(v^4),
\qquad\operatorname{Re}Q>0.
\tag{12}
\]

The third derivative in (8) is exactly

\[
f_N'''(y)=e^{Nh(y)}
\left\{
y[N^3(h')^3+3N^2h'h''+Nh''']
+3[N^2(h')^2+Nh'']
\right\},
\tag{13}
\]

where

\[
h'=-\frac{8y}{1+2y},\qquad
h''=-\frac8{(1+2y)^2},\qquad
h'''=\frac{32}{(1+2y)^3}.
\]

Since $y_*\ne0$ and $h'(y_*)\ne0$, its leading $N^3$ amplitude does not vanish. Complex Gaussian asymptotics on the original real $u$ interval now give

\[
\begin{aligned}
\Delta J_N
&=C\,N^{5/2}e^{Nh_*}[1+O(N^{-1})],\\
C
&=-\frac{2\pi i}{6}\frac1{16}
y_*[h'(y_*)]^3\sqrt{\frac\pi Q}\\
&=\frac{i\sqrt2\,\pi^{15/2}}{384}
\left(1+\frac{i\pi^2}{4}\right)^{-5/2}\ne0.
\end{aligned}
\tag{14}
\]

The square roots have the branches reached from $\operatorname{Re}Q>0$. On the complement of any fixed neighborhood of $u_*$, (10) is separated from its maximum by a strictly positive number, so that part of the integral is exponentially smaller than the local Gaussian contribution. This also rules out cancellation of (14) by a second saddle of equal size. The bounded term (9) cannot cancel it either, establishing (1).

Numerically,

\[
\begin{aligned}
\operatorname{Re}h_*&=1.95841283368894624\ldots,\\
\operatorname{Im}h_*&=-2.56331727572310161\ldots,\\
C&=0.300555722365644055
-1.67799533131833978\,i+\cdots.
\end{aligned}
\]

The executable [caloron-contour.py](caloron-contour.py) evaluates the exact residue integral after removing $N^{5/2}e^{Nh_*}$. Its ratio to $C$ is $1.00433796+0.00474308i$ at $N=64$, $1.00108318+0.00118696i$ at $N=256$, and $1.00027071+0.00029681i$ at $N=1024$, consistent with the derived $O(N^{-1})$ error. The analytic argument above establishes the rate and nonzero coefficient; the computation checks the normalization and phase.

## Consequence for the caloron route

Multiplying this model by $e^{-8\pi^2\sqrt N}$, the instanton action along the proposed coupling sequence, would leave its positive linear-in-$N$ rate unchanged. Multiplication by the fixed nonzero external factor $z_b^6$ or by any nonzero polynomial rank prefactor also leaves that rate unchanged. Thus real-size positivity of $F=-h$ cannot alone prove that a continued caloron sector is polynomially bounded.

Transferring (1) to the physical observable would require deriving the actual profile and size density, proving that the surviving Wick and Grassmann sum has a nonzero coefficient on the relevant vanishing cycle, including the thermal normalization subtraction and remaining determinants, and controlling the weak-coupling calculation on the required increasing-'t Hooft-coupling sequence. A cancellation or a different contour in any of those steps can invalidate the model's implication for SYM. The result isolates an explicit possible amplification mechanism and a precise missing calculation; it is not an approximate counterexample presented as an exact one.
