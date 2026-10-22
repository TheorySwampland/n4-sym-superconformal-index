# Physical closure of a Frobenius packet

Date: 2026-10-22. The full physical thermal trace of the origin Frobenius expansion has an exact formal Gaussian contraction. Its particle cutoff survives in the combined degree of the two node parameters and the physical thermal variable, but not in thermal degree alone. Every particle number already contributes at zero thermal activity. The complete lowest-degree packet is explicit, and the sector formed by these lowest layers has quadratic rank pressure $O(V)$ on the target radii. Higher layers remain uncontrolled, so this does not establish the signed pressure estimate in [the positive-pressure criterion](corner-positive-pressure-criterion.md). The derivation awaits independent review.

## Physical trace

Write $q$ for the variable denoted $t$ in the criterion, and put

\[
M_m=(1-q^m)(1-u^m),\qquad h=quw.
\]

Use the $U(N)$ integral

\[
\mathcal I_N^U(q,u,v,w)
=\mathbb E_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{f_m}{m}|p_m(Z)|^2
\right],\qquad
f_m=1-\frac{M_m(1-(vw)^m)}{(1-v^m)(1-h^m)}.
\tag{1}
\]

All identities below are formal in $q,u,v,w$. The scalar passage to the $SU(N)$ adjoint convention is discussed at the end.

Let $\Phi_N(F,G;q,u)$ be the enlarged node source and let $Jp_m=-p_m$. Regard its Schur matrix as an operator on Hall Fock space, and set

\[
\mathsf B_N=\Phi_NJ,\qquad
\Psi_{\mathbf d}p_\nu
=\left(\prod_i d_{\nu_i}\right)p_\nu.
\]

For a sequence $\mathbf a=(a_m)$, define

\[
\mathcal H_{\mathbf a}
=\exp\!\left[
\sum_{m\ge1}ma_m
\frac{\partial^2}{\partial p_m(F)\partial p_m(G)}
\right].
\tag{2}
\]

Power-sum orthogonality gives

\[
\operatorname{Tr}(\Psi_{\mathbf d}\mathsf B_N)
=\left.\mathcal H_{-\mathbf d}\Phi_N\right|_{F=G=0}.
\tag{3}
\]

In one normalized mode $x=p_m(F)/\sqrt m$, $y=p_m(G)/\sqrt m$, the required Gaussian identity is

\[
\left.e^{-d\partial_x\partial_y}
e^{-xy+Ax+By}\right|_{x=y=0}
=\frac1{1-d}\exp\!\left[-\frac{dAB}{1-d}\right].
\]

Applying it inside the node source gives

\[
\operatorname{Tr}(\Psi_{\mathbf d}\mathsf B_N)
=\prod_{m\ge1}(1-d_m)^{-1}
\mathbb E_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{1-M_m/(1-d_m)}m|p_m(Z)|^2
\right].
\tag{4}
\]

Consequently (1) is obtained with

\[
\boxed{
d_m=1-\frac{(1-v^m)(1-h^m)}{1-(vw)^m}
=h^m+\frac{v^m(1-h^m)(1-w^m)}{1-(vw)^m},
\qquad
\mathcal I_N^U=\prod_m(1-d_m)
\operatorname{Tr}(\Psi_{\mathbf d}\mathsf B_N).
}
\tag{5}
\]

The zero-$v$ trace is the geometric thermal trace $h^E$. Equation (5) retains the actual mode multipliers of its perturbation.

## Closed packet

Use the exact dressing from [the origin Frobenius expansion](ward-node-frobenius-dressing.md#exact-thermal-dressing):

\[
\Phi_N
=Z_\infty\mathcal S_q^F\mathcal S_u^G
\mathcal H_{\boldsymbol\Delta}\Phi_N^\circ,
\qquad
Z_\infty=\prod_mM_m^{-1},\qquad
\Delta_m=M_m^{-1}-1.
\tag{6}
\]

Here $\mathcal S_q^F$ multiplies $p_m(F)$ by $(1-q^m)^{-1}$, and similarly for $\mathcal S_u^G$. Closing (6) by (3) combines the two heat operators before any estimate:

\[
\left.\mathcal H_{-\mathbf d}
\mathcal S_q^F\mathcal S_u^G
\mathcal H_{\boldsymbol\Delta}\Phi_N^\circ\right|_0
=\left.\mathcal H_{\mathbf e}\Phi_N^\circ\right|_0,
\]

where

\[
\boxed{
e_m=\Delta_m-\frac{d_m}{M_m}
=\frac{(1-v^m)(1-h^m)}{(1-(vw)^m)(1-q^m)(1-u^m)}-1.
}
\tag{7}
\]

The scalar factors combine as well:

\[
\boxed{
\mathcal I_N^U
=\mathcal S(\mathbf e)
\left.\mathcal H_{\mathbf e}\Phi_N^\circ\right|_0,
\qquad
\mathcal S(\mathbf e)=\prod_{m\ge1}(1+e_m).
}
\tag{8}
\]

Let $\mathcal K_{N,D}^\circ$ denote the complete $D$-particle summand of the origin expansion, and put

\[
\begin{aligned}
\chi_{N,D}(\mathbf e)
&=\left.\mathcal H_{\mathbf e}\mathcal K_{N,D}^\circ\right|_0\\
&=\sum_{\substack{a_1>\cdots>a_D\ge0\\b_1>\cdots>b_D\ge0}}
(-1)^{\sum_i(a_i+b_i)+D}
\left\langle
s_{(a_i\mid b_i+N)},
\Psi_{\mathbf e}s_{(b_i\mid a_i+N)}
\right\rangle_{\rm Hall}.
\end{aligned}
\tag{9}
\]

For $D=0$, this expression is one. In (9), $\Psi_{\mathbf e}p_\nu=(\prod_i e_{\nu_i})p_\nu$, and the Hall pairing is bilinear. Define the full physical packet by

\[
\mathcal I_{N,D}^U=\mathcal S(\mathbf e)\chi_{N,D}(\mathbf e).
\]

Then $\mathcal I_N^U=\sum_{D\ge0}\mathcal I_{N,D}^U$ coefficientwise. Equations (7)–(9) keep both node channels, the complete Frobenius minors, and the physical thermal contraction together. No positivity of the pairing sequence is assumed.

## Combined valuation

Give $q,u,v$ degree one and $w$ degree zero. Since $h=quw$, every monomial in $e_m$ has degree at least $m$, and its degree-$m$ part is

\[
e_m^{\rm lead}=q^m+u^m-v^m+(vw)^m.
\tag{10}
\]

A term of (9) has common source degree

\[
R=\sum_i(a_i+b_i)+D(N+1)\ge R_D:=D(N+D).
\tag{11}
\]

Its Hall contraction is homogeneous of weighted degree $R$ in the variables $e_m$, with $e_m$ of weight $m$. Hence every resulting monomial has total $q,u,v$ degree at least $R_D$. The scalar $\mathcal S(\mathbf e)$ has nonnegative degree and constant term one. Therefore

\[
\boxed{
[q^a u^b v^r w^s]\mathcal I_{N,D}^U=0
\quad\text{whenever}\quad
a+b+r<D(N+D).
}
\tag{12}
\]

The same restriction holds for $\chi_{N,D}$. In particular, only finitely many particles contribute at any fixed joint coefficient, even after the full thermal closure. Equation (12) does not give a bound on $D$ in terms of $r$ alone.

## Complete leading layer

The unique pair attaining equality in (11) is

\[
a_i=b_i=D-i,\qquad
\alpha=(D^{N+D}),\qquad |\alpha|=R_D.
\]

Its sign is $(-1)^D$. Thus the entire degree-$R_D$ layer of either $\chi_{N,D}$ or $\mathcal I_{N,D}^U$ is

\[
\boxed{
(-1)^D
\left\langle s_\alpha,
\Psi_{q+u-v+vw}s_\alpha\right\rangle_{\rm Hall}.
}
\tag{13}
\]

The alphabet in (13) is plethystic: its $m$-th multiplier is exactly (10).

At $v=0$, the coproduct of a Schur function gives

\[
\left\langle s_\alpha,\Psi_{q+u}s_\alpha\right\rangle
=\sum_{\mu,\nu}(c_{\mu\nu}^{\alpha})^2
q^{|\mu|}u^{|\nu|}.
\]

For the rectangle $\alpha=(D^H)$, $H=N+D$, the coefficient $c_{\mu\nu}^{\alpha}$ is one precisely when $\mu\subseteq\alpha$ and

\[
\nu_i=D-\mu_{H+1-i}\qquad(1\le i\le H),
\]

and is zero otherwise. Indeed, $S_\alpha(\mathbb C^H)=\det^D$, so the relevant tensor-product multiplicity is the pairing between an irreducible representation and its determinant-twisted dual. It follows that the complete leading layer at zero thermal activity is

\[
\boxed{
(-1)^D\sum_{\mu\subseteq(D^{N+D})}
q^{|\mu|}u^{R_D-|\mu|}.
}
\tag{14}
\]

All coefficients in (14) have the same sign. At equal positive parameter radius $Q=U=\rho$, its coefficient norm is exactly

\[
\boxed{
\binom{N+2D}{D}\rho^{D(N+D)}.
}
\tag{15}
\]

The binomial counts partitions inside the rectangle by their boundary paths.

## Thermal bound for the leading layer

Write $L=N+D$, $\alpha=(D^L)$, $R=DL$, and

\[
F_\alpha(A)=\langle s_\alpha,\Psi_A s_\alpha\rangle_{\rm Hall}.
\]

For $Q=U=\rho>0$, $V,W\ge0$, and $VW<\rho$, the complete leading polynomial obeys

\[
\boxed{
\left\|F_\alpha(q+u-v+vw)\right\|_{\rho,\rho,V,W}
\le
\binom{N+2D}{D}\rho^R
\left(\frac{1+V/\rho}{1-VW/\rho}\right)^{(N+D)^2}.
}
\tag{16}
\]

Here the norm is the absolute coefficient norm after the polynomial has been combined. To prove (16), expand its four alphabet slots. The resulting terms are

\[
(-1)^{|\kappa|}
c^{\alpha}_{\lambda,\mu,\nu,\kappa}
c^{\alpha}_{\lambda,\mu,\nu,\kappa'}
q^{|\lambda|}u^{|\mu|}(vw)^{|\nu|}v^{|\kappa|}.
\tag{17}
\]

The prime comes from $s_\kappa[-X]=(-1)^{|\kappa|}s_{\kappa'}[X]$. Every nonzero term has

\[
|\lambda|+|\mu|+|\nu|+|\kappa|=R,
\]

so its absolute radial weight is

\[
\rho^R(VW/\rho)^{|\nu|}(V/\rho)^{|\kappa|}.
\]

Fix $\lambda\subseteq\alpha$, $\nu$, and $\kappa$, and use characters of $U(L)$. For $\mu\subseteq\alpha$, write $\mu^c_i=D-\mu_{L+1-i}$. Rectangular complement gives

\[
c^{\alpha}_{\lambda,\mu,\nu,\kappa}
=[s_{\mu^c}]\,s_\lambda s_\nu s_\kappa,
\qquad
c^{\alpha}_{\lambda,\mu,\nu,\kappa'}
=[s_{\mu^c}]\,s_\lambda s_\nu s_{\kappa'}.
\tag{18}
\]

The Laurent characters form an orthonormal basis for the central Haar $L^2$ space. Multiplication by the character $s_\nu s_\kappa$ has operator norm at most

\[
\dim_L\nu\,\dim_L\kappa,
\qquad \dim_L\nu=s_\nu(1^L),
\]

because each unitary character is bounded by its dimension. Cauchy–Schwarz in $\mu$, followed by Parseval, therefore gives

\[
\sum_{\mu\subseteq\alpha}
c^{\alpha}_{\lambda,\mu,\nu,\kappa}
c^{\alpha}_{\lambda,\mu,\nu,\kappa'}
\le (\dim_L\nu)^2\dim_L\kappa\,\dim_L\kappa'.
\tag{19}
\]

The bound includes the cases in which a character vanishes in $L$ variables. Sum over the $\binom{L+D}{D}$ possible $\lambda\subseteq\alpha$, and enlarge the remaining two partition sums. The ordinary and dual Cauchy identities give

\[
\sum_\nu (\dim_L\nu)^2x^{|\nu|}
=(1-x)^{-L^2},\qquad
\sum_\kappa\dim_L\kappa\,\dim_L\kappa' y^{|\kappa|}
=(1+y)^{L^2}.
\tag{20}
\]

Equations (17)–(20), with $x=VW/\rho$ and $y=V/\rho$, prove (16). In particular, the negative alphabet retains the exterior factor $1+y$ after the full rectangular coefficient pairing.

There is a pressure bound after summing every lowest-degree packet. Define this selected sector by

\[
\mathcal L_N(q,u,v,w)
=\sum_{D\ge0}(-1)^D
F_{(D^{N+D})}(q+u-v+vw).
\tag{21}
\]

It contains the minimal joint-degree layer of each physical packet, rather than all layers of the physical index. Set

\[
a=-\log\rho,\qquad
\beta=\log\frac{1+V/\rho}{1-VW/\rho}.
\]

If $\beta\le a/2$, then (16) and $\binom{N+2D}{D}\le2^{N+2D}$ imply

\[
\begin{aligned}
\|\mathcal L_N\|_{\rho,\rho,V,W}
&\le2^N e^{\beta N^2}
\sum_{D\ge0}4^D
e^{-(a-2\beta)ND-(a-\beta)D^2}\\
&\le2^N C(a,\beta)e^{\beta N^2},\\
C(a,\beta)&=\sum_{D\ge0}4^D e^{-(a-\beta)D^2}<\infty.
\end{aligned}
\tag{22}
\]

Consequently

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\bigl(1+\|\mathcal L_N\|_{\rho,\rho,V,W}\bigr)
\le\beta.
}
\tag{23}
\]

On the target radii $\rho=e^{-\eta/2}$, $V=e^{-\theta}$, $W=e^{\eta-c/\theta}$, with $\eta=\theta^{-\kappa}$ and $\kappa>1$, one has $a=\eta/2$ and

\[
\beta=O(e^{-\theta}),\qquad \beta<a/2
\]

for sufficiently large $\theta$. Thus this complete leading sector has the required small-pressure scale. The constant $C(a,\beta)$ may deteriorate with $\theta$, but is independent of rank and hence does not enter (23).

## Axis and particle sum

At $u=v=0$, one has $h=0$ and

\[
e_m=\frac{q^m}{1-q^m},\qquad
\mathcal S(\mathbf e)=(q;q)_\infty^{-1}.
\]

Equation (14), or directly the unique minimal rectangle in (9), gives for every $D\ge1$

\[
\boxed{
\chi_{N,D}(\mathbf e)
=(-1)^Dq^{D(N+D)}+O\!\left(q^{D(N+D)+1}\right),
\qquad
\mathcal I_{N,D}^U
=(-1)^Dq^{D(N+D)}+O\!\left(q^{D(N+D)+1}\right).
}
\tag{24}
\]

Thus the zero-$v$ coefficient of every particle packet is nonzero. The proposed cutoff $D(N+D)\le r$ in physical thermal degree would already fail on this axis.

There is also an exact sum of all packets on this axis. The ordinary Schur Cauchy identity and Haar orthogonality give

\[
\mathcal I_N^U(q,0,0,w)
=\sum_{\ell(\lambda)\le N}q^{|\lambda|}
=\frac1{(q;q)_N}.
\]

Combining this with (8) yields

\[
\boxed{
\sum_{D\ge0}\chi_{N,D}\!\left(\left(\frac{q^m}{1-q^m}\right)_{m\ge1}\right)
=(q^{N+1};q)_\infty.
}
\tag{25}
\]

This is a sum over the complete packets. It does not identify their individual terms with those of the ordinary $q$-binomial expansion of the product.

## All-wing leading activity

The leading-sector bound does not justify replacing the full activity $\mathbf e$ by its leading alphabet before summing every Frobenius wing. There is a direct global distinction already at rank one. Set $v=0$ and introduce the different activity

\[
A_m=q^m+u^m,\qquad
\mathcal J_N(\mathbf A)=
\prod_m(1+A_m)\left.\mathcal H_{\mathbf A}\Phi_N^\circ\right|_0.
\tag{26}
\]

This expression includes all origin packets and all their wings, with the nonlinear terms of the physical activity omitted. The same one-mode contraction used in (4) gives

\[
\mathcal J_N(\mathbf A)
=\mathbb E_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{A_m}{m(1+A_m)}|p_m(Z)|^2
\right].
\]

At $N=1$ the Haar variable disappears, so

\[
\boxed{
\mathcal J_1(\mathbf A)
=\exp\!\left[\sum_{m\ge1}\frac{q^m+u^m}{m(1+q^m+u^m)}\right].
}
\tag{27}
\]

The first mode has an essential singularity on $1+q+u=0$. In particular, at $q=u=-1/2$ all modes $m\ge2$ are analytic and their exponent converges normally in a neighborhood; their nonzero analytic factor cannot remove the first-mode singularity. The unprefactored sum $\left.\mathcal H_{\mathbf A}\Phi_1^\circ\right|_0$ has the same essential singularity, with an additional factor $(1+q+u)^{-1}$.

Consequently the joint coefficient norm of either all-wing rank-one expression is infinite on every bidisk with equal radius $\rho>1/2$. If that norm were finite, its series would define a holomorphic function throughout the open bidisk, contradicting (27). This is an obstruction for the substituted leading activity, not for the physical index.

For the actual zero-$v$ activity, equation (7) instead has

\[
1+e_m=\frac{1-(quw)^m}{(1-q^m)(1-u^m)}.
\tag{28}
\]

It does not vanish at $q=u=-1/2$ for strict $|w|<1$. Thus the higher joint-degree terms in the physical activity change precisely the denominator responsible for (27). An all-wing extension must retain this part of the two-channel cancellation. The selected sector (21) and the substituted all-wing model (26) are different series; only the former is estimated by (23).

## Scope

For the adjoint $SU(N)$ convention, multiply (1) and each packet by the rank-independent scalar

\[
\exp\!\left[-\sum_{m\ge1}\frac{f_m}{m}\right].
\]

It is a formal series of nonnegative $q,u,v$ degree with constant term one, so the joint valuation and the complete minimal layers remain unchanged, as does the axis leading coefficient in (24). Its coefficient norm is finite at the strict radii of the criterion and contributes no quadratic rank pressure.

The surviving cutoff is a joint valuation statement. On the target radii, the node degrees already present at $v=0$ can pay the Frobenius cost, so it cannot be converted into a thermal particle bound. Equations (16)–(23) control the entire collection of minimal layers, but higher joint-degree terms of each complete packet still require a signed estimate. No bound of the form (30) in the positive-pressure criterion follows from this leading-sector result alone.
