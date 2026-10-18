# Degree bound for the second first-mode Ward moment

The second factorial moment of the first mode has the same leading degree growth as a scalar thermal oscillator. The proof applies the complete two-cell thermal inverse only above a Durfee cutoff, reduces the resulting commutator using one-cell Cartan currents, and charges every cutoff boundary term to the small-Durfee finite-word estimate. It does not require continuation of the separately meromorphic two-cell inverse. These derivations await independent review.

## Statement

Retain the modified Macdonald operator and joint coefficient norm of [ward-physical-character.md](ward-physical-character.md). Write

$$
p=p_1,\qquad \partial=\partial_{p_1},\qquad
\mathcal M_2(h)=\operatorname{Tr}(h^D p^2\partial^2\mathsf R_\xi),
\qquad \mathcal T(h)=\operatorname{Tr}(h^D\mathsf R_\xi),
\qquad c(h)=\frac{h}{1-h}.
$$

For every fixed $0\leq\rho,Q,U<1$,

$$
\boxed{
\left\|[h^d]\left(\mathcal M_2-2c^2\mathcal T\right)\right\|_{\rho,Q,U}
=o(p(d)).
}
\tag{1}
$$

Consequently, with a degree-independent constant depending on these strict radii,

$$
\boxed{
\left\|\operatorname{Tr}_{\Lambda_d}(p_1^2\partial_{p_1}^2\mathsf R_\xi)\right\|_{\rho,Q,U}
\leq C d\,p(d),\qquad d\geq1.
}
\tag{2}
$$

The common scalar factor is

$$
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
$$

More precisely, in the same coefficient norm,

$$
\operatorname{Tr}_{\Lambda_d}(p_1^2\partial_{p_1}^2\mathsf R_\xi)
=2R_\infty\sum_{n=0}^{d-2}(d-n-1)p(n)+o(p(d)),
\tag{3}
$$

and hence

$$
\boxed{
\frac{\operatorname{Tr}_{\Lambda_d}(p_1^2\partial_{p_1}^2\mathsf R_\xi)}{d\,p(d)}
\longrightarrow\frac{12}{\pi^2}R_\infty.
}
\tag{4}
$$

This is one second-order occupation moment. A two-box-tail character also involves the second-mode occupation, which is not estimated here. Neither (1) nor (2) gives constants uniform in the number of marks.

## Analytic input

Choose larger strict radii $Q_*,U_*,\rho_*$, with $\log Q_*/\log U_*$ a positive quadratic irrational. The fixed-mark theorem in [ward-fixed-mark.md](ward-fixed-mark.md) proves that each full marked trace used below is holomorphic and absolutely summable in $h$ for every $|h|<1$, uniformly on this larger parameter torus. Its decorated finite-word estimate gives the following additional input.

For any fixed closed word made from $p,\partial$, with bounded scalar decorations on its edges, the absolute thermal contribution from partitions with Durfee side at most $L+O(1)$ is at most

$$
K M^J\exp\left[K(L+1)\log\frac{L+2}{\varepsilon}\right],
\qquad |h|=H=e^{-\varepsilon},
\tag{5}
$$

where $M$ bounds the scalar decorations and $J$ is fixed. In particular, with

$$
L=\left\lceil\varepsilon^{-1/2}\right\rceil,
\tag{6}
$$

polynomial factors in $\varepsilon^{-1}$ are absorbed into

$$
\exp\left[O\left(\varepsilon^{-1/2}\log\varepsilon^{-1}\right)\right].
\tag{7}
$$

The estimate also permits a sum of scalar majorants $\varepsilon^{-A}(n+1)^A e^{c_0n\varepsilon}H^{2n}$ when $c_0<2$. All words below have at most four off-diagonal letters. Cutoff indicator differences have absolute value at most one and are allowed as decorations.

These cutoff bounds are pointwise on the chosen torus. A spectral Durfee projector need not be regular at parameter resonances inside it. Cauchy's formula is used only on the recombined full trace.

## Current near a large Durfee square

Set $a=qu$ and

$$
r(v)=\frac{1-\xi v}{1-a\xi v},\qquad
\alpha(v)=h r(v).
$$

For a function $f$ analytic on a disc containing the relevant cell contents, let $E_f$ be the one-cell raising operator whose $p_1$ Pieri edge at content $\chi$ is multiplied by $f(\chi)$. The diagonal commutator $C_f=[\partial,E_f]$ is the functional calculus of the current in [ward-physical-firstmark.md](ward-physical-firstmark.md):

$$
C_f(\lambda)=\frac1{2\pi i}\oint f(z)\mathscr C_\lambda(1/z)\frac{dz}{z},
\qquad
\mathscr C_\lambda(t)=\frac{1-P_\lambda(t)}{1-a}.
\tag{8}
$$

The contour encloses all corner contents and lies inside the disc of analyticity of $f$. This is first the coefficient identity for polynomials $f$, and then follows for analytic $f$ by uniform Taylor convergence. The corner product is

$$
P_\lambda(t)=a
\frac{\prod_{\chi\in\mathcal A_\lambda}(1-t\chi/a)
      \prod_{\chi\in\mathcal R_\lambda}(1-at\chi)}
     {\prod_{\chi\in\mathcal A_\lambda}(1-t\chi)
      \prod_{\chi\in\mathcal R_\lambda}(1-t\chi)}.
\tag{9}
$$

Let $\Theta_\lambda$ be the sum of the absolute corner contents on the selected torus. The Durfee estimate from [ward-firstmark-degree.md](ward-firstmark-degree.md) is

$$
\Theta_\lambda\leq C e^{-cD(\lambda)}.
\tag{10}
$$

Consequently, whenever $|z|$ is larger than a fixed multiple of every corner content and $\Theta_\lambda/|z|$ is small, the finite product (9) gives

$$
|P_\lambda(1/z)-a|\leq C\Theta_\lambda/|z|.
\tag{11}
$$

In particular, on a circle of radius $r_0$ satisfying these conditions,

$$
|C_f(\lambda)-f(0)|
\leq C\Theta_\lambda r_0^{-1}\sup_{|z|=r_0}|f(z)|.
\tag{12}
$$

Every intermediate partition within two one-cell steps of $D(\lambda)\geq L$ has Durfee side at least $L-2$. Its relevant contents are therefore exponentially smaller than any fixed power of $\varepsilon$.

## Cutoff thermal identity

Put $W=h^D\mathsf R_\xi$, let $\Pi$ be the diagonal projector onto $D(\lambda)\geq L$, and write $\Phi_\Pi(B)=\operatorname{Tr}(W\Pi B)$. If $X$ raises degree by $b$ and $Y$ lowers it by $b$, the complete thermal inverse is

$$
\mathcal A_X=\sum_{n\geq1}h^{bn}\mathsf R_\xi^n X\mathsf R_\xi^{-n}.
$$

On every edge touching the support of the cutoff commutator below, this series converges: all added contents are $O(e^{-cL})$, so the scalar ratio has modulus at most $e^{-b\varepsilon/2}$ for sufficiently small $\varepsilon$. One may define the matrix elements arbitrarily outside these needed edges. The exact paired identity is

$$
\boxed{
\Phi_\Pi(XY)
=\Phi_\Pi([Y,\mathcal A_X])
-\operatorname{Tr}\bigl(W[\Pi,Y]\mathcal A_X\bigr).
}
\tag{13}
$$

Indeed, for a pair $\mu\to\lambda$, write $w_\lambda/w_\mu=\alpha_{\lambda\mu}$ and $g=\alpha_{\lambda\mu}/(1-\alpha_{\lambda\mu})$. The difference between the commutator contribution and the left side is exactly $w_\mu(\Pi_\mu-\Pi_\lambda)gX_{\lambda\mu}Y_{\mu\lambda}$. The last term in (13) is supported in a fixed-width Durfee strip about $L$ and is bounded by (5).

For $X=p^2$, write $f_n(v)=r(v)^n$. Then

$$
\mathcal A_{p^2}=\sum_{n\geq1}h^{2n}E_{f_n}^2.
\tag{14}
$$

This uses conjugation of the entire two-cell block; it does not replace that inverse by a product of one-cell inverses. Let

$$
D_n=C_{f_n}-1,\qquad
Z_n=D_nE_{f_n}+E_{f_n}D_n+2(E_{f_n}-p).
$$

The operator identity

$$
[\partial^2,E_{f_n}^2]
=2+4p\partial+\partial Z_n+Z_n\partial
\tag{15}
$$

follows from $[\partial,E_{f_n}^2]=C_{f_n}E_{f_n}+E_{f_n}C_{f_n}=2p+Z_n$. Thus

$$
\Phi_\Pi(p^2\partial^2)
=\frac{h^2}{1-h^2}\bigl(2\Phi_\Pi(1)+4\Phi_\Pi(p\partial)\bigr)
+\sum_{n\geq1}h^{2n}\Phi_\Pi(\partial Z_n+Z_n\partial)
+\mathcal B_0,
\tag{16}
$$

where $\mathcal B_0$ is a cutoff strip term controlled by (5).

## One-pair reduction with a Cartan factor

The remaining terms in (16) reduce to diagonal currents without estimating a complete background Pieri quotient. If a diagonal $V$ has cell ratio

$$
V_{\lambda}/V_\mu=\zeta(\chi),\qquad \lambda=\mu+\square,
$$

define

$$
H_f(v)=f(v)\frac{(1+\zeta(v))(1+\alpha(v))}{1-\alpha(v)\zeta(v)}.
\tag{17}
$$

Then

$$
\Phi_\Pi\bigl(\partial(VE_f+E_fV)+(VE_f+E_fV)\partial\bigr)
=\Phi_\Pi(VC_{H_f})+\text{cutoff strip term}.
\tag{18}
$$

To verify this, let $\beta$ be the paired ordinary one-cell coefficient. Without the cutoff, the pair contribution on the left is

$$
w_\mu V_\mu f(\chi)(1+\zeta(\chi))(1+\alpha(\chi))\beta,
$$

while on the right it is $w_\mu V_\mu(1-\alpha\zeta)H_f\beta$. With the cutoff the difference is

$$
w_\mu V_\mu f(\chi)
\frac{\alpha(\chi)(1+\zeta(\chi))^2}{1-\alpha(\chi)\zeta(\chi)}
(\Pi_\mu-\Pi_\lambda)\beta,
\tag{19}
$$

which has the required strip support. Likewise,

$$
\Phi_\Pi(\partial E_s+E_s\partial)
=\Phi_\Pi\left(C_{s(v)(1+\alpha(v))/(1-\alpha(v))}\right)
+\text{cutoff strip term}.
\tag{20}
$$

For the Cartan factor needed here, take

$$
V_z(\lambda)=P_\lambda(1/z).
$$

Adding one cell gives the exact ratio

$$
\frac{V_z(\lambda)}{V_z(\mu)}=\zeta(\chi/z),\qquad
\zeta(s)=\frac{(1-s/q)(1-s/u)(1-as)}{(1-s/a)(1-qs)(1-us)}.
\tag{21}
$$

In particular $\zeta(s)=1+O(s)$ uniformly on the fixed torus near zero. Because $f_n(0)=1$, (8) also gives

$$
D_n=-\frac1{1-a}\frac1{2\pi i}\oint(f_n(z)-1)V_z\frac{dz}{z}.
\tag{22}
$$

The constant part of $V_z$ contributes zero in (22). This cancellation will retain one corner-content factor after the one-pair reduction.

## Nested contour estimate

Choose fixed sufficiently small positive constants $c_0,c_1$ and use

$$
|z|=c_0\varepsilon,\qquad |v|=c_1\varepsilon|z|.
\tag{23}
$$

For $D(\lambda)\geq L-2$, both contours enclose all its corner contents once $\varepsilon$ is sufficiently small. On the inner circle,

$$
|1-h r(v)\zeta(v/z)|\geq c\varepsilon,
\qquad
|f_n(v)|\leq e^{Cn\varepsilon^2}.
\tag{24}
$$

These follow from $r(v)=1+O(v)$, $\zeta(v/z)=1+O(v/z)$, and $|h|=e^{-\varepsilon}$; first choose $c_1$ small enough, then restrict $\varepsilon$. Put

$$
H_{n,z}(v)=f_n(v)
\frac{(1+\zeta(v/z))(1+h r(v))}{1-h r(v)\zeta(v/z)},
\qquad
H_0=\frac{2(1+h)}{1-h}.
$$

Then $H_{n,z}(0)=H_0$. Equations (11), (12), and (24) imply

$$
|C_{H_{n,z}}(\lambda)-H_0|
\leq C\Theta_\lambda\varepsilon^{-3}e^{Cn\varepsilon^2},
$$

$$
\boxed{
|V_z(\lambda)C_{H_{n,z}}(\lambda)-aH_0|
\leq C\Theta_\lambda\varepsilon^{-3}e^{Cn\varepsilon^2}.
}
\tag{25}
$$

On the outer circle,

$$
|f_n(z)-1|\leq Cn\varepsilon e^{C c_0n\varepsilon}.
\tag{26}
$$

Apply (18) inside (22). The scalar term $aH_0$ integrates to zero because $f_n(z)-1$ is analytic and vanishes at zero. The remaining diagonal contribution is bounded by

$$
Cn\Theta_\lambda\varepsilon^{-2}
e^{C c_0n\varepsilon+Cn\varepsilon^2}.
\tag{27}
$$

Choose $c_0$ smaller if necessary. Summing (27) against $|h|^{2n}$ gives $C\Theta_\lambda\varepsilon^{-4}$.

The term $2(E_{f_n}-p)=2E_{f_n-1}$ is simpler. In (20), take a circle $|v|=c_2\varepsilon$ with $c_2$ small. The scalar function

$$
G_n(v)=(f_n(v)-1)\frac{1+h r(v)}{1-h r(v)}
$$

vanishes at zero and has modulus at most $Cn e^{C c_2n\varepsilon}$ there. Equation (12) therefore bounds its current by $Cn\Theta_\lambda\varepsilon^{-1}e^{C c_2n\varepsilon}$. Its sum against $|h|^{2n}$ is at most $C\Theta_\lambda\varepsilon^{-3}$.

All cutoff terms introduced in (18) and (20) lie in a fixed-width strip about $L$. Their scalar factors, including (19), the contour integrals, and the $n$ sum, have polynomial majorants in $\varepsilon^{-1}$: the denominators satisfy (24), $V_z$ is bounded, and the residual exponential in (26) has a strict margin against $H^{2n}$. They are therefore bounded by (5)–(7). The original cutoff boundary in (13) has the same property, since its complete two-cell denominator has modulus bounded below by $c\varepsilon$.

The scalar eigenvalues $R_\lambda$ are bounded uniformly in $\lambda$ at fixed strict radii. Using (10), the total high-Durfee correction in (16) is consequently at most

$$
C\varepsilon^{-4}\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}.
\tag{28}
$$

The low-Durfee pieces of the original traces in (16), and every cutoff boundary, contribute at most (7), with changed constants. Recombination gives the full-trace estimate

$$
\begin{aligned}
\left|\mathcal M_2-\frac{h^2}{1-h^2}(2\mathcal T+4\mathcal M_1)\right|
\leq{}&C\varepsilon^{-A}\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}\\
&+C\exp\left[C\varepsilon^{-1/2}\log(2/\varepsilon)\right],
\end{aligned}
\tag{29}
$$

where $\mathcal M_1=\operatorname{Tr}(h^Dp\partial\mathsf R_\xi)$ and a fixed exponent $A$ absorbs all polynomial factors. The estimate is uniform in all phases on the selected larger torus and for $|\xi|\leq\rho_*$. The finitely bounded interval of larger $\varepsilon$ is irrelevant to coefficient asymptotics.

## Coefficient extraction

By [ward-firstmark-degree.md](ward-firstmark-degree.md),

$$
\mathcal M_1=c\mathcal T+\mathcal E_1,
$$

and $\mathcal E_1$ has the thermal estimate displayed there in equation (14). Since

$$
\frac{h^2}{1-h^2}(2+4c)=2c^2,
$$

the error in (1) is the left side of (29) plus $4h^2\mathcal E_1/(1-h^2)$. The extra factor costs at most $C\varepsilon^{-1}$. Thus it obeys a bound of the form

$$
\begin{aligned}
\left|\mathcal M_2-2c^2\mathcal T\right|
\leq{}&C\varepsilon^{-A}e^{C\log^3(2/\varepsilon)}
\mathcal Z(e^{-\varepsilon})e^{-c\varepsilon^{-1/2}}\\
&+C\exp\left[C\varepsilon^{-1/2}\log(2/\varepsilon)
+C\log^3(2/\varepsilon)\right].
\end{aligned}
\tag{30}
$$

The full expression is holomorphic by the fixed-mark theorem. Cauchy extraction in $(\xi,q,u)$ on the larger radii costs one fixed factor, and extraction in $h$ costs $e^{\varepsilon d}$. With $A_0=\pi^2/6$, use

$$
\mathcal Z(e^{-\varepsilon})\leq e^{A_0/\varepsilon},\qquad
p(d)\geq c d^{-1}e^{2\sqrt{A_0d}},\qquad
\varepsilon=\sqrt{A_0/d}.
$$

The first term of (30), divided by $p(d)$ after extraction, is at most a polynomial in $d$ times $\exp[C\log^3(d+2)-c'd^{1/4}]$. The second has logarithm at most $-\sqrt{A_0d}+O(d^{1/4}\log(d+2))+O(\log^3(d+2))$. Both tend to zero, proving (1).

The partition-ratio bound gives

$$
\sum_{n=0}^{d-2}(d-n-1)p(n)\leq C d\,p(d).
\tag{31}
$$

Together with the scalar eigenvalue majorant, this proves (2). Equation (22) of [ward-firstmark-degree.md](ward-firstmark-degree.md) also gives

$$
\|T_n-R_\infty p(n)\|_{\rho,Q,U}\leq C p(n)e^{-c n^{1/4}}
$$

for sufficiently large $n$. Its convolution with the coefficients of $c^2$ is $o(p(d))$: split at $n=d/2$, use the Hardy–Ramanujan exponential gap on the lower part, and use (31) with the stretched exponential on the upper part. This proves (3). Finally, the local partition ratio for $k=O(\sqrt d)$ gives

$$
\frac1{d\,p(d)}\sum_{k=2}^{d}(k-1)p(d-k)
\longrightarrow\int_0^\infty t e^{-\sqrt{A_0}t}\,dt
=\frac1{A_0},
$$

with the global partition-ratio estimate supplying domination. Equation (4) follows.

## Scope

The two-cell meromorphic pole accumulation identified in [ward-firstmark-continuation.md](ward-firstmark-continuation.md) remains a valid obstruction to a global termwise continuation of the block inverse. Here that inverse is used only where all newly added contents are exponentially small; its remaining boundary is estimated before parameter coefficient extraction. The proof establishes the second first-mode moment at arbitrary fixed strict radii. Extending it to arbitrary fixed marks requires the corresponding finite normal-order reduction, and summing the number of marks requires additional uniform estimates.
