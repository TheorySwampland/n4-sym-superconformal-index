# Thermal density trace norm obstruction

Date: 2026-10-23. Fixed thermal damping does not always make the complete finite native density small in the ordinary Hall trace norm. At the explicit strict parameters $h=3/4+i/2$, $u=3/4-i/2$, and thermal radius $Q=999/1000$, the symmetrically damped density has positive quadratic rank pressure. A nearby explicit parameter choice has the same obstruction and lies inside the physical monomial image $h=quw$, with $|q|,|u|,|w|<1$. A unitary twist of the thermal trace cancels the phase of the Haar density and gives a positive matrix integral with a supercritical first Fourier mode. This extends the earlier [degree-uniform density obstruction](ward-macdonald-complete-density-norm-obstruction.md) to a genuine fixed thermal sandwich, including a physical-image point. It excludes a proposed sufficient trace norm estimate; it supplies no lower bound for the actual signed source packet. The derivation awaits separate review.

## Statement

Let $\mathcal H$ be the ordinary Hall Hilbert space, $L$ its degree operator, and $D_N(h,u)$ the normalized finite Macdonald density, zero extended on the native basis outside partitions of length at most $N$. Retain

$$
W_N(h,u)=\frac1{(u;u)_N(u^Nh;h)_\infty},
\qquad
B_N=W_ND_N,
\qquad
\mathcal Z(h)=\frac1{(h;h)_\infty}.
\tag{1}
$$

For a real thermal radius $0<Q<1$, define the actual thermally damped operator

$$
\mathcal B_{N,Q}=Q^{L/2}B_NQ^{L/2}.
\tag{2}
$$

The norm $\|\cdot\|_1$ below is the operator trace norm on $\mathcal H$, not a coefficient norm. At

$$
h=\frac34+\frac i2,
\qquad
u=\overline h,
\qquad
Q=\frac{999}{1000},
\tag{3}
$$

one has

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log\|\mathcal B_{N,Q}\|_1
\ge\gamma,
\qquad
\gamma=\frac{600+\sqrt{358001}}{16000}>0.0748.
}
\tag{4}
$$

Every operator in (2) is trace class. Thus (4) is a growth statement for finite norms at one fixed strict parameter point, not a failure of existence of the thermal trace.

## Haar compression and thermal trace

For $U\in U(N)$, let $p_m(U)=\operatorname{Tr}(U^m)$. Specialization of symmetric functions to its eigenvalues defines $R_N:\mathcal H\to L^2(U(N))$. It is an isometry on the span of Schur functions with at most $N$ rows and vanishes on the remaining Schur functions. Put

$$
\beta_m=\frac{1-u^m}{1-h^m},
\qquad
\Gamma(\beta)p_\rho=\prod_{m\in\rho}\beta_m\,p_\rho,
$$

$$
w_N(U)=\exp\!\left[\sum_{m\ge1}\frac{1-\beta_m}{m}|p_m(U)|^2\right],
\qquad
T_N(w_N)=R_N^*M_{w_N}R_N.
\tag{5}
$$

The exact normalized density identity is

$$
\boxed{B_N=\mathcal Z(h)\,\Gamma(\beta)T_N(w_N).}
\tag{6}
$$

This is [equation (7) of the complete density note](ward-macdonald-complete-density-norm-obstruction.md#haar-compression); it retains the full factor $W_N$. The series in (5) converges uniformly for each fixed $N$ at strict parameters, so $T_N(w_N)$ is bounded. Also $Q^{L/2}$ is Hilbert–Schmidt, since

$$
\|Q^{L/2}\|_2^2
=\operatorname{Tr}Q^L
=\frac1{(Q;Q)_\infty}<\infty.
\tag{7}
$$

On $u=\overline h$, every $\beta_m$ has modulus one. Hence $\Gamma(\beta)$ is unitary and commutes with $L$. Equations (2) and (6) imply

$$
\|\mathcal B_{N,Q}\|_1
=|\mathcal Z(h)|\,
\|Q^{L/2}T_N(w_N)Q^{L/2}\|_1.
\tag{8}
$$

For any sequence $\delta=(\delta_m)_{m\ge1}$ with $|\delta_m|=1$, define the unitary operator $\Gamma(\delta)$ in the same power-sum manner. The Hall Cauchy identity evaluates its twisted thermal trace:

$$
\boxed{
\operatorname{Tr}\!\left[
\Gamma(\delta)Q^{L/2}T_N(w_N)Q^{L/2}
\right]
=\int_{U(N)}
\exp\!\left[
\sum_{m\ge1}\frac{1-\beta_m+Q^m\delta_m}{m}|p_m(U)|^2
\right]dU.
}
\tag{9}
$$

Indeed, the orthonormal Hall power-sum basis is $p_\rho/\sqrt{z_\rho}$. Summing its diagonal contribution under the integral gives

$$
\sum_\rho\frac{Q^{|\rho|}}{z_\rho}
\prod_{m\in\rho}\delta_m\,|p_\rho(U)|^2
=\exp\!\left[\sum_{m\ge1}\frac{Q^m\delta_m}{m}|p_m(U)|^2\right].
\tag{10}
$$

Absolute convergence follows by replacing $\delta_m$ by $1$ and using $|p_m(U)|\le N$. This also justifies interchange with the bounded density $w_N$. In particular, (9) is a trace on the complete Hall space; it does not replace the finite density by an arbitrary Gram matrix.

## Unitary phase cancellation

Suppose $u=\overline h$ and

$$
|\operatorname{Im}\beta_m|\le Q^m
\qquad(m\ge1).
\tag{11}
$$

Choose

$$
Q^m\delta_m
=\sqrt{Q^{2m}-(\operatorname{Im}\beta_m)^2}
 +i\operatorname{Im}\beta_m,
\tag{12}
$$

where the square root is nonnegative. Then $|\delta_m|=1$, and every coefficient in the exponent of (9) becomes the nonnegative real number

$$
c_m
=1-\operatorname{Re}\beta_m
 +\sqrt{Q^{2m}-(\operatorname{Im}\beta_m)^2}.
\tag{13}
$$

These coefficients decay exponentially: $1-\operatorname{Re}\beta_m=|1-\beta_m|^2/2=O(|h|^{2m})$, while the square root in (13) is at most $Q^m$. Thus $\sum_m c_m/m<\infty$.

Trace norm duality, (8), and (9) now give the positive lower bound

$$
\boxed{
\|\mathcal B_{N,Q}\|_1
\ge |\mathcal Z(h)|\,
\int_{U(N)}
\exp\!\left[\sum_{m\ge1}\frac{c_m}{m}|p_m(U)|^2\right]dU.
}
\tag{14}
$$

The unitary twist is chosen after the parameters are fixed. It is legitimate in trace norm duality, but it is not the source insertion of the original thermal packet. This distinction is necessary for interpreting the conclusion.

## Explicit all-mode condition

At (3), $|h|=\sqrt{13}/4<451/500$, and

$$
\beta_1=-\frac35+\frac45i,
\qquad
\operatorname{Im}\beta_2=\frac{264}{265}.
\tag{15}
$$

For completeness, the first ten imaginary parts are the following exact rational numbers.

| $m$ | $\operatorname{Im}\beta_m$ |
| --- | --- |
| $1$ | $4/5$ |
| $2$ | $264/265$ |
| $3$ | $6716/7445$ |
| $4$ | $400/689$ |
| $5$ | $395524/2642525$ |
| $6$ | $-10152936/38274745$ |
| $7$ | $-273078964/476968805$ |
| $8$ | $-16698080/22853441$ |
| $9$ | $-35452466156/49752560045$ |
| $10$ | $-55358616/140053825$ |

They follow directly by writing $h^m=x_m+iy_m$ and using

$$
\operatorname{Im}\beta_m
=\frac{2(1-x_m)y_m}{(1-x_m)^2+y_m^2}.
\tag{16}
$$

For $m=1,3,\ldots,10$, the table gives $|\operatorname{Im}\beta_m|<91/100$, whereas $Q^{10}>99/100$. For $m=2$, one has $264/265<Q^2$. Thus (11) holds for these ten modes.

For every $m$,

$$
|\operatorname{Im}\beta_m|
\le |\beta_m-1|
\le\frac{2|h|^m}{1-|h|^m}.
\tag{17}
$$

Set $R_0=451/500$. Exact rational comparison gives

$$
2\left(\frac{R_0}{Q}\right)^{11}+R_0^{11}<\frac{49}{50}<1.
\tag{18}
$$

Both terms on the left decrease when $11$ is replaced by a larger integer, since $R_0<Q<1$. Hence $2|h|^m/(1-|h|^m)<Q^m$ for every $m\ge11$. This proves (11) for all modes without a numerical tail assumption.

Equation (13) consequently yields

$$
c_1=\frac85+\frac{\sqrt{358001}}{1000}>1.
\tag{19}
$$

## Positive pressure

For a smooth strictly positive probability density $\mu$ on the circle, write $\mu_m=\int e^{im\theta}\,d\mu(\theta)$. The Haar eigenvalue large-deviation lower bound gives

$$
\liminf_{N\to\infty}\frac1{N^2}
\log\int_{U(N)}
\exp\!\left[\sum_{m\ge1}\frac{c_m}{m}|p_m(U)|^2\right]dU
\ge\sum_{m\ge1}\frac{c_m-1}{m}|\mu_m|^2.
\tag{20}
$$

The primary source is [Hiai–Petz, the theorem in Section 1 and its lower-bound proof in Lemma 4](https://www.numdam.org/item/AIHPB_2000__36_1_71_0.pdf). Here it is applied to Haar measure and then to the continuous bounded functional $\sum_m c_m|\mu_m|^2/m$; its continuity follows from the summability following (13). The Haar rate function is $-\iint\log|z-w|\,d\mu(z)d\mu(w)=\sum_{m\ge1}|\mu_m|^2/m$.

There is also the direct quantile proof already used in [the absolute bath pressure note](ward-node-absolute-bath-pressure.md#bath-and-total-variation): integrate over neighborhoods of the quantiles of $\mu$, whose total logarithmic volume cost is $O(N\log N)$, and combine the Vandermonde energy with the uniformly convergent potential. Thus (20) requires only the lower bound, not a solution of the limiting equilibrium problem.

Choose

$$
d\mu(\theta)
=\frac{1+\tfrac12\cos\theta}{2\pi}\,d\theta.
\tag{21}
$$

This is smooth and bounded below by $1/(4\pi)$. Its only positive nonzero Fourier coefficient is $\mu_1=1/4$. Equations (19)–(21) give

$$
\sum_{m\ge1}\frac{c_m-1}{m}|\mu_m|^2
=\frac{c_1-1}{16}
=\frac{600+\sqrt{358001}}{16000}.
\tag{22}
$$

The rank-independent factor $|\mathcal Z(h)|$ in (14) has zero quadratic pressure. Equations (14), (20), and (22) prove (4).

## Thermal reserve and scope

Every operator above preserves degree. Therefore, for any fixed $Q<Q'<1$,

$$
\mathcal B_{N,Q}
=\left(\frac Q{Q'}\right)^L\mathcal B_{N,Q'}.
\tag{23}
$$

Hölder inequalities for Schatten norms give

$$
\begin{aligned}
\|\mathcal B_{N,Q}\|_1
&\le\frac1{((Q/Q')^2;(Q/Q')^2)_\infty^{1/2}}
\|\mathcal B_{N,Q'}\|_2,\\
\|\mathcal B_{N,Q}\|_1
&\le\frac1{(Q/Q';Q/Q')_\infty}
\|\mathcal B_{N,Q'}\|_{\mathrm{op}}.
\end{aligned}
\tag{24}
$$

The prefactors are independent of $N$. Hence the Hilbert–Schmidt and operator norms at every $Q'>999/1000$ also have lower quadratic pressure at least $\gamma$. Reserving a small amount of thermal radius does not establish a subquadratic operator bound in this example.

A joint operator coefficient norm in the independent native parameters dominates the pointwise norm at (3) whenever its radii contain this point. Therefore no universal estimate of the form

$$
\|Q^{L/2}W_ND_NQ^{L/2}\|_1
\le A_N(Q,H,U),
\qquad
\log A_N=o(N^2),
\tag{25}
$$

can hold on every strict native bidisk, even with fixed thermal damping. The same obstruction applies to the canonical absolute Macdonald metric, which equals the Hall metric on $u=\overline h$.

For comparison, the actual normally ordered thermal packet has the stable-space rewrite

$$
\mathcal S_{N,r}
=q^{-r}\operatorname{Tr}_{\mathcal H}
\left(q^L B_NM_\infty^rA_\infty^r\right),
\qquad
M_\infty=p_1\cdot,
\qquad
A_\infty=\frac{1-h}{1-u}\,\partial_{p_1}.
\tag{26}
$$

This follows by moving the stable adjoint across the original finite-pairing expansion, retaining $D_{N,\lambda}$ at the final partition and changing its degree from $|\nu|$ to $|\lambda|=|\nu|+r$. The factor $q^{-r}$ is harmless because the diagonal operator in (26) vanishes below degree $r$. In the power-sum basis its eigenvalue is

$$
M_\infty^rA_\infty^r p_\rho
=\left(\frac{1-h}{1-u}\right)^r
\bigl(m_1(\rho)\bigr)_r\,p_\rho,
\tag{27}
$$

where $(m)_r=m(m-1)\cdots(m-r+1)$. Thus the actual contraction tests the falling occupation of the first mode. The trace norm in (25) takes a supremum over all bounded unitary tests; the phase-canceling test (12) changes every oscillator phase and is not the test in (27).

Consequently, (4) does not imply a lower bound on the signed packet, does not preclude a bound after retaining its contraction, and does not settle the entropy proposition. The first example (3) concerns independent native parameters. The following extension places the same trace norm obstruction inside the physical monomial image, without changing this distinction between an operator norm and the specified signed contraction.

## Physical image

Keep $Q=999/1000$, and put

$$
h_0=\frac34+\frac i2,
\qquad
h=Q^2h_0,
\qquad
u=\overline h_0.
\tag{28}
$$

These native parameters are realized by the strict physical monomial substitution

$$
q=Q,
\qquad
u=\overline h_0,
\qquad
w=Q\frac{5+12i}{13},
\qquad
h=quw=Q^2h_0.
\tag{29}
$$

Indeed, $(5+12i)/13=h_0/\overline h_0$ has modulus one. Thus $|q|=|w|=Q<1$, $|u|=\sqrt{13}/4<1$, and $|h|/(Q|u|)=Q<1$. Any additional strict $v$ radius may be chosen with $z=vw$; no boundary value of a physical variable is needed for (29).

The factors $\beta_m=(1-u^m)/(1-h^m)$ are no longer unimodular. Instead set

$$
a_m=Q^m\beta_m.
\tag{30}
$$

For $t=Q^m$ and $z=h_0^m$, one has

$$
\beta_m=\frac{1-\overline z}{1-t^2z},
\qquad
|1-t^2z|^2-t^2|1-z|^2
=(1-t^2)(1-t^2|z|^2)>0.
\tag{31}
$$

Consequently $|a_m|<1$ for every $m$. Also $a_m=O(Q^m)$, so $\prod_{m\ge1}(1-|a_m|)^{-1}<\infty$. On finite-degree vectors, the density identity (6) and degree preservation give

$$
\mathcal B_{N,Q}
=\mathcal Z(h)\,\Gamma(a)T_N(w_N).
\tag{32}
$$

The right side supplies a trace-class extension: $\Gamma(a)$ has trace norm $\prod_m(1-|a_m|)^{-1}$ and $T_N(w_N)$ is bounded. This argument does not assume that $\Gamma(\beta)$ alone is bounded on the whole Hall space.

The required phase feasibility condition is now

$$
|\operatorname{Im}\beta_m|\le |a_m|=Q^m|\beta_m|.
\tag{33}
$$

It holds for every mode at (28). Here is a finite rational check and a uniform tail proof. For $1\le m\le10$, exact rational arithmetic gives

$$
\frac{(\operatorname{Im}\beta_m)^2}{|\beta_m|^2}
<
\begin{cases}
(997/1000)^2,&m=2,\\
(91/100)^2,&m=1,3,4,\ldots,10.
\end{cases}
\tag{34}
$$

The first bound is less than $Q^4$, and the second is less than $Q^{20}$. To reproduce (34) using integers and rational numbers only, set $X_m+iY_m=(3+2i)^m$, $k_m=4^m$, and $t_m=Q^m$. Then the left side of (34) is exactly

$$
\frac{
Y_m^2\,[k_m(1+t_m^2)-2t_m^2X_m]^2
}{
[(k_m-X_m)^2+Y_m^2]
[(k_m-t_m^2X_m)^2+t_m^4Y_m^2]
}.
\tag{35}
$$

The recurrence $X_{m+1}=3X_m-2Y_m$, $Y_{m+1}=2X_m+3Y_m$, starting from $(X_0,Y_0)=(1,0)$, verifies the ten comparisons without square roots. For illustration, the first ratio is $16064031936016/24980269740065$, and the second is between $9929/10000$ and $993/1000$. No floating-point estimate is used in (34).

For $m\ge11$,

$$
\frac{|\operatorname{Im}\beta_m|}{|\beta_m|}
\le\frac{|\beta_m-1|}{|\beta_m|}
=\frac{|u^m-h^m|}{|1-u^m|}
\le\frac{2|h_0|^m}{1-|h_0|^m}
<Q^m,
\tag{36}
$$

where the last step is the same exact rational tail estimate (18). Equations (34)–(36) prove (33).

Choose a unimodular sequence by

$$
a_m\delta_m
=\sqrt{|a_m|^2-(\operatorname{Im}\beta_m)^2}
 +i\operatorname{Im}\beta_m.
\tag{37}
$$

Taking the trace of $\Gamma(\delta)\mathcal B_{N,Q}$ in (32), the same power-sum Cauchy calculation as (9) gives $\mathcal Z(h)$ times the positive integral

$$
\int_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{d_m}{m}|p_m(U)|^2
\right]dU,
\qquad
d_m=1-\operatorname{Re}\beta_m
 +\sqrt{|a_m|^2-(\operatorname{Im}\beta_m)^2}.
\tag{38}
$$

Here $d_m$ is real and decays exponentially. Its positivity is unnecessary: the exponential itself is positive, and the large-deviation lower bound (20) remains valid for any real summable coefficient sequence. Trace norm duality therefore gives the analogue of (14), with $d_m$ replacing $c_m$.

For an explicit first-mode value, write $T=Q^2$ and

$$
\mathcal D=16-24T+13T^2.
$$

Directly from (28),

$$
\beta_1=\frac{4-7T+i(8-4T)}{\mathcal D},
\qquad
|\beta_1|^2=\frac5{\mathcal D},
$$

$$
d_1-1
=\frac{
7T-4+\sqrt{5T\mathcal D-(8-4T)^2}
}{\mathcal D}.
\tag{39}
$$

Using the same smooth density (21) in the lower bound proves

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\|\mathcal B_{N,Q}\|_1
\ge\gamma_{\mathrm{phys}}
:=\frac{
7T-4+\sqrt{5T\mathcal D-(8-4T)^2}
}{16\mathcal D}
>0.07.
}
\tag{40}
$$

Numerically $\gamma_{\mathrm{phys}}=0.074604386874\ldots$; the strict lower bound in (40) is elementary at the rational value $T=998001/1000000$. For example, $\mathcal D<5$, $7T-4>2.98$, and $5T\mathcal D-(8-4T)^2>2.97^2$, giving $\gamma_{\mathrm{phys}}>5.95/80>0.07$.

The physical-image statement (40) concerns the Hall trace norm. The canonical absolute Macdonald metric no longer equals the Hall metric at (28), so the metric identification used for the first example is not transferred here. The test (37) still changes all cycle phases, whereas (27) tests only a falling first-mode occupation. Thus the physical-image extension obstructs the generic trace norm replacement while leaving the fully signed physical packet and the entropy proposition unresolved.
