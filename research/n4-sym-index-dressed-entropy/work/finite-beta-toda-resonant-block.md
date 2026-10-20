# Macroscopic resonant block in the physical Toda recurrence

Date: 2026-10-20. The fivefold resonant block of the Toda recurrence changes at leading order on the physical source scale $w=N^2W$, even though $q_N-\zeta=O(N^{-2})$. Its linear resolvent has a uniform ordinary-Bessel limit, and its previously vanishing Bell feedback becomes order one. An exact projection of the nonlinear Toda equation gives the corresponding macroscopic multiplier $\beta^2(n/N)^2$ with an explicit uniform error. Thus freezing the recurrence at the exact root discards a nontrivial part of the actual large-rank problem.

The estimates apply uniformly on a complex neighborhood of the physical source interval $0.6\le y\le6.6$. They are operator and finite rank-series identities, not an asymptotic for the complete signed solution. No large-rank zero-free region or lower bound is obtained. The derivation has not received an independent review.

## Normalization

Use the general-$q$ Toda identity and Bell recurrence of [finite-beta-scalar-toda.md](finite-beta-scalar-toda.md), with the positive-root convention

$$
\zeta=e^{2\pi i/5},\qquad
\theta=\frac\pi5,\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
\delta_N=\frac\beta{N^2},\qquad
q_N=\zeta e^{-\delta_N},\qquad
a=|1-\zeta|^2=4\sin^2\theta.
\tag{1}
$$

Write

$$
u_q(s,w)=\log B_q(s,w)=\sum_{n\ge1}\ell_n(w;q)s^n,
\qquad \mathcal L_w=w\partial_w^2+\partial_w,
$$
$$
c_n(q)=q^n+q^{-n}-2,\qquad
\lambda_n(q)=\frac{qc_n(q)}{(1-q)^2}.
\tag{2}
$$

The forcing $P_n$ includes the factor $(1-q)^{-2}$, as in that note, so

$$
(\mathcal L_w-\lambda_n)\ell_n=P_n,\qquad \ell_n(0)=0.
\tag{3}
$$

The actual physical source is

$$
W_N(y)=y\,g_1(\delta_N),\qquad
g_1(\delta)=(1-\zeta e^{-\delta})
\left[1-\frac{(1-p\zeta^2e^{\delta/2})^2}{(1-p)^2}\right],
\qquad p=e^{-\beta-i\pi/5}.
\tag{4}
$$

On any fixed bounded $y$ interval, $W_N(y)=y\,g_1(0)+O(N^{-2})$. All uniform operator estimates below hold on any fixed disk $|W|\le M$. Choosing $M>6.6|g_1(0)|$ with a positive margin therefore includes the desired source interval and a complex neighborhood for every sufficiently large $N$.

## Linear resonant limit

The exact spectral expression is

$$
\lambda_n(q_N)=
\frac{\sin^2(n\theta+i n\delta_N/2)}
{\sin^2(\theta+i\delta_N/2)}.
\tag{5}
$$

For $5\mid n$, put $\xi=n/N$. Equation (5) becomes

$$
\lambda_n(q_N)=-\frac{\sinh^2(n\delta_N/2)}
{\sin^2(\theta+i\delta_N/2)}.
\tag{6}
$$

Taylor expansion on the fixed compact interval $0\le\xi\le1$ gives

$$
\boxed{
\mu_{N,n}:=N^2\lambda_n(q_N)
=-\frac{\beta^2\xi^2}{a}
\left[1+\frac{\beta^2\xi^2/12-i\beta\cot\theta}{N^2}
+O_\beta(N^{-4})\right].}
\tag{7}
$$

The remainder is uniform over all resonant ranks $0\le n\le N$. Define

$$
U_{N,n}(W)=N^{-2}\ell_n(N^2W;q_N),\qquad
f_{N,n}(W)=P_n(N^2W;q_N).
$$

Then (3) becomes exactly

$$
(\mathcal L_W-\mu_{N,n})U_{N,n}=f_{N,n},\qquad U_{N,n}(0)=0.
\tag{8}
$$

Its limiting operator at rank fraction $\xi$ is consequently

$$
\boxed{\mathcal L_W+\alpha_\xi^2,\qquad
\alpha_\xi=\frac{\beta\xi}{\sqrt a}.}
\tag{9}
$$

At the exact root the resonant operator is instead $\mathcal L_W$. The two are different for every fixed $\xi>0$.

## Uniform forced resolvent

For an analytic forcing $f$, let $R_\mu f$ denote the regular solution of

$$
(\mathcal L_W-\mu)R_\mu f=f,\qquad (R_\mu f)(0)=0.
$$

The zero-parameter inverse and the entire resolvent expansion are

$$
R_0f(W)=W\int_0^1\log(1/t)f(tW)\,dt,
\qquad
R_\mu=\sum_{j\ge0}\mu^jR_0^{j+1}.
\tag{10}
$$

On analytic functions on $|W|\le M$ with the supremum norm, the radial integral gives

$$
\|R_0^{j+1}\|\le\frac{M^{j+1}}{((j+1)!)^2}.
\tag{11}
$$

Indeed, the positive iterated radial kernel has its norm bounded by its action on the constant function one, and $R_0^k1=W^k/(k!)^2$. Set

$$
C(z)=\sum_{j\ge0}\frac{z^j}{((j+1)!)^2}.
$$

For $|\mu|,|\nu|\le B$, equations (10)–(11) imply

$$
\|R_\mu\|\le M C(BM),\qquad
\|R_\mu-R_\nu\|\le|\mu-\nu|M^2C'(BM).
\tag{12}
$$

Combining (7), (8) and (12) proves the uniform estimate

$$
\boxed{
\|U_{N,n}-R_{-\alpha_\xi^2}f_{N,n}\|
\le C_{\beta,M}N^{-2}\|f_{N,n}\|,
\qquad 5\mid n,\quad 0<n\le N.}
\tag{13}
$$

No positivity or zero-free hypothesis on the forcing is used. The regular inverse exists for every complex $\mu$; zeros of Bessel functions do not produce poles of this initial-value resolvent.

For $\xi>0$, its Green kernel can equivalently be written

$$
R_{-\alpha_\xi^2}f(W)=\int_0^W K_\xi(W,V)f(V)\,dV,
$$
$$
K_\xi(W,V)=\pi\left[
J_0(2\alpha_\xi\sqrt V)Y_0(2\alpha_\xi\sqrt W)
-J_0(2\alpha_\xi\sqrt W)Y_0(2\alpha_\xi\sqrt V)
\right].
\tag{14}
$$

Branches are continued consistently along the integration ray. Formula (10) is the branch-free definition, including $\xi=0$, where the kernel is $\log(W/V)$.

The constant forcing already witnesses failure of uniform freezing:

$$
R_{-\alpha_\xi^2}1
=\frac{1-J_0(2\alpha_\xi\sqrt W)}{\alpha_\xi^2}
=W-\frac{\alpha_\xi^2W^2}{4}+O(W^3),
\qquad R_01=W.
\tag{15}
$$

Thus the limiting operators differ by an order-one analytic function. This test concerns the resolvent itself, rather than asserting that the actual Bell forcing is constant. Equation (13) controls error relative to the forcing norm; if signed cancellation makes the output much smaller, it is not a relative asymptotic for that output.

## Nonlinear resonant feedback

The resonant term also reenters the Bell exponential. Since $c_n=2\cosh(n\delta_N)-2$ when $5\mid n$,

$$
\boxed{
c_n(q_N)\ell_n(N^2W;q_N)
=\beta^2\xi^2\left[1+\frac{\beta^2\xi^2}{12N^2}
+O_\beta(N^{-4})\right]U_{N,n}(W).}
\tag{16}
$$

At the root, all of these terms vanish identically. At macroscopic rank they have a finite coefficient multiplying the naturally rescaled cumulant. Hence the root decoupling of the fivefold sector, used in [root-recurrence.md](root-recurrence.md), is not uniform on the physical field scale.

There is an exact nonlinear identity isolating the whole sector. Let

$$
D=s\partial_s,\qquad
\Pi_0F(s)=\frac15\sum_{j=0}^4F(\zeta^js),\qquad
C_N=\frac{(1-q_N)^2}{q_N},\qquad
U_N(s,W)=N^{-2}u_{q_N}(s,N^2W).
\tag{17}
$$

The Toda equation is equivalent, as a formal rank series, to

$$
\log(1+C_N\mathcal L_WU_N)
=\log\frac{1+s/q_N}{1+s}
+N^2(q_N^D+q_N^{-D}-2)U_N.
\tag{18}
$$

Every logarithm in (18) is defined by its unit constant term, so this identity imposes no analytic zero-free assumption in $s$. The projection commutes with $D$ and satisfies $\zeta^D\Pi_0=\Pi_0$. Averaging (18) over the five rotations therefore gives

$$
\boxed{
\Pi_0\log(1+C_N\mathcal L_WU_N)
=v_N(s)+2N^2\left[\cosh\left(\frac{\beta D}{N^2}\right)-1\right]\Pi_0U_N,}
\tag{19}
$$
$$
v_N(s)=\frac15\log\frac{1+s^5e^{5\beta/N^2}}{1+s^5}.
\tag{20}
$$

This retains the cancellations inside the nonlinear logarithm. It does not replace them with an absolute majorant or a positivity hypothesis.

For a quantitative limiting symbol, work modulo $s^{N+1}$ and use the coefficient norm $\|\sum_{n=0}^Na_ns^n\|_1=\sum_{n=0}^N|a_n|$. The same statements hold with a supremum over a fixed $W$ disk. The elementary bounds $e^x-1\le xe^x$ and $\cosh x-1-x^2/2\le x^4\cosh x/24$ give

$$
\|v_N\|_1\le\frac{\beta e^{\beta/N}}{5N},
$$
$$
\left\|2N^2\left[\cosh\left(\frac{\beta D}{N^2}\right)-1\right]
-\beta^2\left(\frac DN\right)^2\right\|_{1\to1}
\le\frac{\beta^4\cosh(\beta/N)}{12N^2}.
\tag{21}
$$

Consequently (19) has the precise finite-rank form

$$
\Pi_0\log(1+C_N\mathcal L_WU_N)
=\beta^2(D/N)^2\Pi_0U_N+\mathcal R_N\Pi_0U_N+v_N,
\qquad \|\mathcal R_N\|_{1\to1}=O_\beta(N^{-2}).
\tag{22}
$$

Its resonant symbol at $n/N=\xi$ is $\beta^2\xi^2$. In contrast, setting $q=\zeta$ before taking this scale gives exactly

$$
\Pi_0\log(1-a\mathcal L_WU)=0.
\tag{23}
$$

Equation (22) deliberately retains $C_N$ inside the nonlinear logarithm. Although $C_N=-a+O(N^{-2})$, replacing it there requires additional control of the actual solution; a small parameter change alone gives no uniform logarithmic estimate for large signed coefficients.

## Canonical cancellation constraint

The unnormalized grand determinant gives a particularly simple finite-$q$ form. Put

$$
G_N(s,W)=N^{-2}\log\Xi_{q_N}(s,N^2W),\qquad
J_N=\log(1+C_N\mathcal L_WG_N).
$$

The logarithm of the vacuum factor is

$$
v_q(s)=\log(-s;q)_\infty
=\sum_{n\ge1}\frac{(-1)^{n+1}}{n(1-q^n)}s^n,
$$

and satisfies exactly

$$
(q^D+q^{-D}-2)v_q=\log\frac{1+s/q}{1+s}.
$$

Since the vacuum is independent of $W$, equation (18) becomes

$$
\boxed{J_N=N^2(q_N^D+q_N^{-D}-2)G_N.}
\tag{24}
$$

In particular, at the actual canonical rank $N=5K$,

$$
\boxed{
[s^N]J_N=2N^2[\cosh(\beta/N)-1]\,[s^N]G_N
=\left[\frac{\pi^2}{15}+O(N^{-2})\right][s^N]G_N.}
\tag{25}
$$

This is an exact relation between signed coefficients at every complex source before its final asymptotic expansion. At the other four residue classes there is instead an exact uniform gap:

$$
|q_N^n+q_N^{-n}-2|
=2\left[\cosh(\beta n/N^2)-\cos(2\pi n/5)\right]\ge a,
\qquad 5\nmid n.
\tag{26}
$$

Thus in the same truncated coefficient norm,

$$
\|(1-\Pi_0)G_N\|_1
\le\frac1{aN^2}\|(1-\Pi_0)J_N\|_1.
\tag{27}
$$

The nonresonant components have an $N^2$ multiplier, whereas the macroscopic resonant components have a finite multiplier bounded away from zero when $n/N\ge\varepsilon>0$. This gives an exact separation of the five blocks. A uniform bound on $J_N$ would constrain the nonresonant components, but no such bound on the actual physical solution is asserted here.

The canonical form is only used at finite $q_N$. The vacuum resonant coefficients of $\log\Xi_q$ diverge as $q\to\zeta$ at fixed rank; the valid exact-root comparison remains the relative identity (23). Formally deleting the radial shift in (24) would erase the finite multiplier in (25), and is therefore not a valid macroscopic approximation without an additional cancellation argument.

## Nonresonant spectral shift

For completeness, let $n\equiv r\pmod5$ with $1\le r\le4$ and $\xi=n/N$. The regular square root of (5), chosen positive at the root, gives

$$
\lambda_n(q_N)=\lambda_r
+\frac{i\beta\xi}{N}\frac{\sin(2r\theta)}{2\sin^2\theta}
+O_\beta(N^{-2}),
\qquad \lambda_r=\frac{\sin^2(r\theta)}{\sin^2\theta}.
\tag{28}
$$

The corresponding argument of the regular homogeneous Bessel solution is

$$
2\sqrt{\lambda_n(q_N)N^2W}
=2N\sqrt{\lambda_rW}
+i\beta\xi\frac{\cos(r\theta)}{\sin\theta}\sqrt W
+O_{\beta,M}(N^{-1}).
\tag{29}
$$

Thus the nonresonant blocks acquire a finite complex argument shift; the resonant block acquires the new finite resolvent (9). Neither change is captured by using the exact-root spectrum without a scale analysis.

The remaining task is to control the actual coupled solution of (8), (16) and (19), including its signed Bell forcing, and then the canonical coefficient extraction. The operator convergence (13) and symbol estimate (21) do not supply that missing cancellation control. They identify a nontrivial physical block that any uniform Toda asymptotic across the stated source interval must retain.
