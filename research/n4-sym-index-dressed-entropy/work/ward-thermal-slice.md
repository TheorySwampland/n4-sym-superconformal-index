# Thermal pairing on a real parameter slice

The exact partial trace for the Ward evaluation ratio admits a unitary beam-splitter factorization when the two tangential parameters are real. It gives a degree growth factor tending to one as the thermal parameter tends to one, uniformly in the other real parameter. Consequently the complete physical activity trace has a transverse convergence radius independent of that thermal limit on this slice. A separate scalar-trace estimate holds in the full complex bidisc, with every strict geometric activity radius. Neither statement supplies the required norm in two independent complex tangential variables. The positivity and interpolation obstructions below explain this distinction. These are new derivations awaiting independent review.

## Convention

Use the modified Macdonald evaluation ratio from [ward-gaussian.md](ward-gaussian.md),

$$
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda\widetilde H_\lambda,
\qquad
R_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
$$

For a power partition $\nu$ of degree $d$, put

$$
d_\nu(\xi;q,u)=[p_\nu]\mathsf R_\xi p_\nu.
$$

The exact two-copy formula of [ward-partial-trace.md](ward-partial-trace.md) is

$$
\mathsf R_\xi
=(\xi u;u)_\infty\operatorname{Tr}_X
\left[\Gamma_*(T_\xi\otimes1)\right],
\qquad
T_\xi P_\lambda(X;q,0)=\xi^{\lambda_1}P_\lambda(X;q,0).
\tag{1}
$$

In mode $m$, $\Gamma_*$ substitutes the two power sums according to

$$
A_m=
\begin{pmatrix}
u^m&1\\
-(1-u^m)&1
\end{pmatrix}.
\tag{2}
$$

Let $\|\cdot\|_\rho$ mean the absolute Taylor coefficient norm in $\xi$ at radius $0\le\rho<1$. Parameters held real in a theorem are not included in this norm.

## Real thermal bound

For $-1<q<1$ and $0<u<1$, define

$$
A(\rho,u)
=\frac{(-\rho u;u)_\infty}
{(\rho\sqrt u;\sqrt u)_\infty}.
$$

Then every power partition satisfies

$$
\boxed{\qquad
\|d_\nu(\xi;q,u)\|_\rho
\le A(\rho,u)u^{-d/2}.
\qquad}
\tag{3}
$$

The prefactor is finite at each fixed $u<1$, is independent of $q$ and $d$, and is allowed to diverge as $u\uparrow1$. The degree growth factor $u^{-1/2}$ tends to one. Parameter exchange gives the corresponding estimate with $q,u$ interchanged when the thermal parameter is positive. Regularity of each degree block extends the bound in $q$ to the endpoints $q=\pm1$.

Here is a proof that keeps the entire thermal pairing. Set $v_m=u^{m/2}$ and externally rescale the second oscillator by

$$
S_m=\operatorname{diag}(1,\sqrt{u^m(1-u^m)}).
$$

The resulting similar matrix factors exactly as

$$
S_m^{-1}A_mS_m=D_mB_m,
\qquad
D_m=\operatorname{diag}(v_m,v_m^{-1}),
\qquad
B_m=
\begin{pmatrix}
v_m&\sqrt{1-v_m^2}\\
-\sqrt{1-v_m^2}&v_m
\end{pmatrix}.
\tag{4}
$$

Only the external oscillator is rescaled. Thus $T_\xi$, which acts on the internal copy, is unchanged, and every requested external power-sum diagonal is unchanged. An arbitrary mode-dependent internal rescaling would not have this property, since it need not commute with $T_\xi$.

For real $-1<q<1$, the $q$-Whittaker Hermitian form

$$
\langle p_\alpha,p_\beta\rangle_q
=\delta_{\alpha\beta}z_\alpha
\prod_{m\in\alpha}(1-q^m)
$$

is positive. Give both copies this same form. Each $B_m$ is real orthogonal, so its substitution on the two normalized bosonic oscillators is unitary. The product over modes is therefore unitary on their Fock space; denote it by $\mathcal U$.

For the substitution convention $\Gamma_A f(v)=f(Av)$, composition reverses matrix order. Therefore (4) lifts to

$$
\Gamma_{DB}=\Gamma_B\Gamma_D
=\mathcal U\,u^{(D_X-D_Y)/2}.
\tag{5}
$$

Take an orthonormal $q$-Whittaker basis $e_\lambda$ in the internal copy and the normalized power vector $e_\nu$ externally. Before multiplication by $(\xi u;u)_\infty$, its partial-trace diagonal is

$$
u^{-d/2}\sum_\lambda
\xi^{\lambda_1}u^{|\lambda|/2}
\langle e_\lambda\otimes e_\nu,
\mathcal U(e_\lambda\otimes e_\nu)\rangle.
\tag{6}
$$

Every matrix element in this sum has absolute value at most one. Its $\xi$ coefficient norm is consequently at most

$$
u^{-d/2}\sum_\lambda\rho^{\lambda_1}u^{|\lambda|/2}
=\frac{u^{-d/2}}{(\rho\sqrt u;\sqrt u)_\infty}.
\tag{7}
$$

The partition identity follows by writing the successive row gaps: width is their sum, while size is their height-weighted sum. Finally,

$$
\|(\xi u;u)_\infty\|_\rho
\le(-\rho u;u)_\infty,
$$

which proves (3). Absolute convergence of (7) also justifies the partial trace as an analytic expression at these real parameters; the argument is not merely a formal Hilbert-space calculation.

## Physical activity trace

Let $\Psi_{\mathbf c}$ act on power sums by $p_m\mapsto c_mp_m$, and set

$$
c_m=\frac{s^m+h^m-(sh)^m-z^m}{1-z^m}.
$$

This is the full physical activity, including the second angular fugacity $s$. The exact grand-rank identity uses the same evaluation ratio as above:

$$
\sum_{N\ge0}\xi^N I_N^{U}
=\frac{G}{F}\operatorname{Tr}(\Psi_{\mathbf c}\mathsf R_\xi),
\qquad
G=\frac1{(\xi;q)_\infty(\xi u;u)_\infty},
\qquad
F=\frac{(z;z)_\infty}{(s;s)_\infty(h;h)_\infty}.
$$

At $s=0$, this reduces to $c_m=-b_m=(h^m-z^m)/(1-z^m)$. Keep $q,u$ real as in (3), and take the joint coefficient norm in $(\xi,s,h,z)$ at radii $(\rho,S,H,Z)$. If

$$
\gamma_m=u^{-m/2}\frac{S^m+H^m+(SH)^m+Z^m}{1-Z^m}<1
\quad\text{for all }m,
\qquad
\sum_m\gamma_m<\infty,
$$

then

$$
\boxed{\qquad
\|\operatorname{Tr}(\Psi_{\mathbf c}\mathsf R_\xi)\|_{\rho,S,H,Z}
\le A(\rho,u)\prod_{m\ge1}(1-\gamma_m)^{-1}.
\qquad}
\tag{8}
$$

Indeed, the trace in the power basis is $\sum_\nu c_\nu d_\nu$. Applying (3) and summing the nonnegative occupation majorant proves (8).

A simple sufficient condition is

$$
\boxed{\qquad S+H+SH+(1+\sqrt u)Z<\sqrt u.\qquad}
\tag{9}
$$

It implies $S+H+SH+Z<\sqrt u(1-Z)$. For every $m$, use $S^m+H^m+(SH)^m+Z^m\le(S+H+SH+Z)^m$ and $(1-Z)^m\le1-Z^m$; strict geometric decay also gives summability. Consequently every fixed triple $S,H,Z$ satisfying

$$
S+H+SH+2Z<1
\tag{10}
$$

is admissible for all real $u$ sufficiently near one, with the same transverse radii. In the physical limit $S=V$ and $H=Z/V$, this sufficient condition becomes $Z<V(1-V)/(1+3V)$. The scalar factor $G/F$ has finite coefficient norm at fixed strict radii, so it adds only a rank-independent prefactor before extraction of $\xi^N$. Thus the real-slice estimate already includes the second angular fugacity. It does not control coefficients in the independent complex tangential variables $q,u$, and therefore does not yet give the joint coefficient estimate required for the entropy comparison.

## Scalar trace in the complex bidisc

There is a stronger full-complex estimate when the activity is purely geometric. Fix strict parameter radii $Q,U<1$ and $\rho<1$. The product

$$
P(\rho,Q,U)
=\prod_{i,j\ge0}
\frac{1+\rho Q^jU^i}
{1-\rho Q^{j+1}U^{i+1}}
\tag{11}
$$

is finite. Since each partition occupies a subset of the nonnegative quadrant, factorwise coefficient estimates give

$$
\|R_\lambda\|_{\rho,Q,U}\le P(\rho,Q,U)
\tag{12}
$$

uniformly in its size and shape. The denominator product also stays finite when one of $Q,U$ is zero, with the evident limiting interpretation.

For a scalar $h$, $\Psi_{h^m}=h^D$ commutes with $\mathsf R_\xi$. Thus for every $H<1$,

$$
\boxed{\qquad
\|\operatorname{Tr}(h^D\mathsf R_\xi)\|_{\rho,Q,U,H}
\le P(\rho,Q,U)\prod_{m\ge1}(1-H^m)^{-1}.
\qquad}
\tag{13}
$$

In particular the common geometric activity radius is one. Divergence of $P$ as $Q,U\uparrow1$ is only a prefactor at each fixed pair of strict radii. Equation (13) does not control the physical defect $c_m-h^m=(1-h^m)(s^m-z^m)/(1-z^m)$, since this changes the multiplier separately in each power-sum mode.

## Positivity locus

The real-slice proof is a paired trace estimate, not an assertion that $\mathsf R_\xi$ is normal. In fact normality already fails on real parameter resonances, as shown below. The standard spectral positivity locus also cannot furnish the missing analytic continuation.

On the parameter torus write

$$
q=e^{2iA},\qquad u=e^{-2iB},\qquad 0<A,B<\pi.
$$

The modified star form has power weights $z_\nu\prod_{m\in\nu}(-1)^{m-1}(1-q^m)(1-u^m)$. With $\omega p_m=(-1)^{m-1}p_m$, define in degree $d$

$$
(f,g)_{A,B}=e^{-id(A-B)}\langle f,\omega\overline g\rangle_*.
$$

The inversion identity $\overline{\widetilde H_\lambda}=q^{-n(\lambda')}u^{-n(\lambda)}\omega\widetilde H_\lambda$ and star orthogonality make the modified Macdonald eigenvectors orthogonal in this Hermitian form. Its power weights are explicitly

$$
(p_\nu,p_\nu)_{A,B}
=z_\nu\prod_{m\in\nu}4\sin(mA)\sin(mB).
\tag{14}
$$

Positivity in every degree forces $A=B$. Indeed, if $A\ne B$, the Cesàro mean of $f_m=\sin(mA)\sin(mB)$ is zero, while

$$
\lim_{L\to\infty}\frac1L\sum_{m=1}^L f_m^2
=\frac14+\frac18\mathbf1_{\{A+B=\pi\}}>0.
$$

This contradicts $0\le f_m^2\le f_m$ if all $f_m$ are nonnegative. Therefore, excluding the fully degenerate endpoints, the positive locus is $qu=1$, where the ratio is identically the identity operator.

Away from roots, positivity through degree $d$ is equivalent to matching the signs of $\sin(mA)$ and $\sin(mB)$ for $1\le m\le d$. Those signs give the parities of $\lfloor mA/\pi\rfloor$ and $\lfloor mB/\pi\rfloor$. Successive floors increase by zero or one, so their parities determine the floors. Hence $A/\pi$ and $B/\pi$ lie in the same Farey interval of order $d$, and in particular

$$
|A-B|<\pi/d,\qquad |1-qu|\le2\pi/d.
\tag{15}
$$

On this positive set, a power diagonal is a convex combination of eigenvalues, giving the valid bound $\|d_\nu\|_\rho\le[(1+\rho)/(1-\rho)]^d$. The set, however, shrinks with degree. For any integer $n\ge1$ the polynomial

$$
\left[\frac d{2\pi}(1-qu)\right]^{nd}
$$

is bounded by one there and has degree at most $nd$ in either parameter, while its value at fixed independent parameters with $qu\ne1$ grows as $\exp(nd\log d+O(nd))$. Positivity on these sets and a parameter-degree estimate therefore do not alone give an exponential continuation bound.

## Normality and interpolation obstruction

The degree-two modified eigenvectors are

$$
\widetilde H_{(2)}=\tfrac12((1+q)p_1^2+(1-q)p_2),
\qquad
\widetilde H_{(1,1)}=\tfrac12((1+u)p_1^2+(1-u)p_2).
$$

At a nonreal conjugate pair $u=\overline q$, $|q|<1$, orthogonality in a positive power-sum-diagonal metric with weights $a,b$ would require $b/a=-((1+q)/(1-q))^2>0$. The Cayley transform has positive real part, so this is impossible.

At real $q=u=r\in(-1,1)$ the regular degree-two ratio has the stronger form

$$
\mathsf R_\xi=R_rI-aM,
\qquad
R_r=\frac{(1-\xi)(1-\xi r)}{(1-\xi r^2)(1-\xi r^3)},
$$

$$
a=\frac{(1-\xi)\xi(1-r^2)}{2(1-\xi r^2)(1-\xi r^3)^2},
\qquad
M=\begin{pmatrix}
1-r^2&-(1+r)^2\\
(1-r)^2&-(1-r^2)
\end{pmatrix}.
\tag{16}
$$

Here $M^2=0$ and $M\ne0$. For $0<|\xi|<1$ this is a nontrivial Jordan block, hence nonnormal in every positive metric. Formula (16) follows by taking the regular limit of the two spectral projectors: $(R_{(2)}-R_{(1,1)})/(q-u)$ equals

$$
-\frac{(1-\xi)\xi(1-qu)}{(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2)}.
$$

Finally, even a hypothetical uniform bound on the entire interior conjugate disk would require more structure to continue to independent complex parameters. Let $T_k$ denote the Chebyshev polynomial and consider the entire symmetric family

$$
f_d(\xi;q,u)=1+\xi^d\bigl[T_{d^2}(2qu-1)-1\bigr].
\tag{17}
$$

It has constant term one, equals one on $qu=1$, and its coefficient of $\xi^n$ has separate parameter degree at most $nd$. On $u=\overline q$, $|q|\le1$, it obeys $\|f_d\|_\rho\le1+2\rho^d$. At fixed $q=u=iR$, $0<R<1$, however, it grows like

$$
\exp\left(d^2\operatorname{arcosh}(1+2R^2)+O_\rho(d)\right).
$$

This family is an obstruction to that interpolation inference, not a counterexample to the actual Ward ratio. Equations (3), (8), and (13) show that full thermal pairing and a scalar geometric trace already have strong cancellation. A bound for the defect trace in independent complex parameters remains the required step.
