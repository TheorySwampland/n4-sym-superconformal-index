# Signed source action in a very deep quotient cusp

Date: 2026-10-28. Fifteenth analytic batch. Status: a new uniform source formula and an algebraic source-versus-normal comparison, awaiting independent review. The exploration entry was reread in full and the fifteenth coordination and required source/normal interfaces were read. The completed standard determinant is not a target of this note. No parameter scan or unchanged-proof rerun was used.

For the three-coset configuration $S=[2]^{-1}H\setminus H$, the complete gamma source has a uniform quadratic action throughout the very deep quotient family $Y>m/\log^8m$, including growing cusp data and every shear. The action is an explicit piecewise polynomial in the reduced quotient flavor fraction, with its negative sign retained.

The source absorbs the proposed normal cost

\[
J(t)=
\begin{cases}
0,&0\le t\le1/4,\\
\min(4t-1,1-2t),&1/4\le t\le1/2.
\end{cases}
\tag{1}
\]

This comparison is proved algebraically. The estimate that the **actual complete normal product** has precisely the cost (1), including its critical and endpoint modes, is supplied by the separate [complete normal assembly](../work/deep-nonstandard-pressure.md). It is not inferred from the source identity. The source supplies no quadratic margin at $t=0,1/3,1/2$.

## Exact source and common parameter

Let $N=3m$ and use one common selected physical fugacity for all groups in the following identity:

\[
\tau_N=-\frac5{24}+iy_N,\qquad
y_N=\frac{\log4}{2\pi}\frac{2Q}{2Q-1},\qquad Q\asymp\log^2N,\quad Q\nmid N,
\]
\[
\alpha_N=-\frac{17}{36}+\frac{i\delta_N}{4\pi}+\frac1Q+t_N,
\qquad
\delta_N=\frac{2\log4}{2Q-1}.
\tag{2}
\]

The common tiny real selection $t_N$ is the one retained by the source and normal interface; in particular $t_N\to0$. Put

\[
K=[2]^{-1}H,\qquad |H|=m,\quad |K|=4m,\quad S=K\setminus H.
\]

The complete finite-rank identity from [the isogeny source note](nonstandard-isogeny-source.md) is the input

\[
\boxed{|\mathcal Z_S|^2
=|\mathcal I_1|\,|\mathcal Z_K|\,|\mathcal Z_H|^2.}
\tag{3}
\]

The three sources retain their original Cartan powers. Equation (3) was obtained using the completed periodic pair potential on actual Bethe configurations. It is not pair counting applied to a falsely elliptic gamma kernel. The present calculation does not change that interface or take an independent regulator at ranks $m$ and $4m$.

## Primitive cusp data

Write $H=H_{a,n,r}$ with $an=m$. Its quotient lattice is

\[
L_H=\frac1a\mathbb Z+\frac{a\tau_N+r}{m}\mathbb Z.
\]

A primitive quotient vector has the form

\[
\omega=\frac{C\tau_N+D}{m},\qquad
C=ah,\quad D=hr-bn,\qquad\gcd(h,b)=1.
\tag{4}
\]

The horizontal case $h=0$ is allowed. Reverse the vector if needed so that $C\ge0$, and put

\[
g=\gcd(C,D)>0,\qquad C=gc,\quad D=gd_0,
\quad\gcd(c,d_0)=1.
\]

The transformed subgroup is $(M,g,r')$, with $M=m/g$, and

\[
w=c\tau_N+d_0,\quad R=|w|^2,
\quad P'=\frac{2\pi y_N}{R},
\qquad
Y=\frac{my_N}{g^2R}.
\tag{5}
\]

For the very deep family,

\[
Y>\frac m{\log^8m}
\quad\Longrightarrow\quad
|C\tau_N+D|^2<y_N\log^8m,
\qquad C^2+D^2\le C_0\log^8m.
\tag{6}
\]

Here and below an absolute constant such as $C_0$ is distinct from the integer cusp coordinate $C$. The base torus lies in a fixed compact family, so the last comparison is uniform. In particular all deep cusp coordinates grow at most polylogarithmically, although the original horizontal size $a$ can grow much faster when $C=0$.

The two-division preimage has $L_K=\tfrac12L_H$. Its corresponding primitive vector is $\omega/2$, and its integer cusp coordinates at rank $4m$ are exactly

\[
(C_K,D_K)=(2C,2D).
\tag{7}
\]

Its reduced quotient shape and height are unchanged. All shears are retained by these lattice identities.

## Boundary action and a uniform extension

Set

\[
L=\log4,\qquad
\tau_\infty=-\frac5{24}+\frac{iL}{2\pi},\qquad
X=D-\frac{5C}{24},\qquad
\mathcal R_C=|C\tau_\infty+D|^2.
\tag{8}
\]

For $C>0$, let

\[
\beta=\{17C/36\},\qquad t=\min(\beta,1-\beta),
\qquad
\epsilon=
\begin{cases}+1,&0\le\beta\le1/2,\\-1,&1/2<\beta<1.
\end{cases}
\]

The choice of $\epsilon$ at the endpoints is immaterial. The inherited exact fixed-cusp standard action is equivalently

\[
\boxed{
P_{C,D}
=-\frac{L}{\mathcal R_C}
t(1-2t)\left(1+\epsilon t\frac X{\mathcal R_C}\right).}
\tag{9}
\]

It includes $18\mid C$ by continuity, when $t=0$ or $1/2$ and the action is zero. Define $P_{0,D}=0$ for the nonzero horizontal primitive direction.

The new uniform extension needed here is

\[
\boxed{
\sup_{H:\,Y>m/\log^8m}
\left|m^{-2}\log|\mathcal Z_H|-P_{C,D}\right|\longrightarrow0.}
\tag{10}
\]

This follows from the already established complete numerator classification plus one primitive-lattice observation. It does not apply a fixed-label error bound with an uncontrolled constant to a growing label.

To prove (10), take an arbitrary sequence in (6). If the original horizontal label $a\to\infty$, the inherited phase-uniform product estimate gives $m^{-2}\log|\mathcal Z_H|\to0$. Either $C=0$, where the comparison action is zero, or $C\ge a\to\infty$, where (9) tends to zero. If $a$ stays bounded, pass to a subsequence with $a$ fixed. The exact boundary Fourier classification has only two types: zero action, or a fixed rational shear with bounded defect, which after a further subsequence gives fixed primitive data $(C_0,D_0)$.

If the selected $(C,D)$ is bounded, it can also be fixed along a subsequence, and (4) is itself precisely a fixed rational-shear family. If $(C,D)$ is unbounded, it cannot coexist with fixed primitive data $(C_0,D_0)$. Indeed the two quotient vectors satisfy

\[
CD_0-C_0D\in m\mathbb Z.
\tag{11}
\]

For example, inserting (4) for both vectors makes the left side $m(h_0b-hb_0)$. By (6), its magnitude is $O_{C_0,D_0}(\log^4m)<m$, so it is zero. Parallel primitive vectors of the same rank-two lattice are equal up to sign. This contradicts the unboundedness of $(C,D)$. Thus an unbounded deep vector can only occur in the zero-action part of the numerator classification; (9) also tends to zero there. This proves (10) by the sequential criterion for uniform convergence.

The same proof applies to $K$ using (7), with the harmless fixed factor four in its coordinate bound. The argument uses the numerator classification at the common physical point (2), whose stated conditions are $Q\asymp\log^2m$, $Q\nmid m,4m$, $\delta_N\log m\to0$, and a vanishing real flavor shift. These conditions are already part of the isogeny source interface.

This proof provides a uniform $o(m^2)$ source error, not an explicit convergence rate. That is sufficient for a quadratic-pressure comparison with a uniform normal remainder $o(m^2)$.

## Complete three-coset action

Equations (3), (7), and (10) give

\[
\frac{\log|\mathcal Z_S|}{(3m)^2}
=\frac{P_{C,D}+8P_{2C,2D}}9+o(1),
\tag{12}
\]

uniformly in (6). The Cartan factor in (3) is retained in the error, using its inherited boundedness at the common supporting point.

The combination in (12) admits the following explicit piecewise form. Define, for $0\le t\le1/2$,

\[
G_0(t)=
\begin{cases}
t(5-18t),&0\le t\le1/4,\\
(1-2t)(9t-2),&1/4\le t\le1/2,
\end{cases}
\]
\[
G_1(t)=
\begin{cases}
t^2(5-18t),&0\le t\le1/4,\\
(1-2t)(3t-1)^2,&1/4\le t\le1/2.
\end{cases}
\tag{13}
\]

Both pieces agree at $t=1/4$. Direct substitution of $\{2\beta\}$ into (9), with $\mathcal R_{2C}=4\mathcal R_C$ and $X_{2C}=2X$, gives

\[
\boxed{
\mathcal A_S(C,D)
:=\frac{P_{C,D}+8P_{2C,2D}}9
=-\frac{L}{9\mathcal R_C}
\left[G_0(t)+\epsilon G_1(t)\frac X{\mathcal R_C}\right].}
\tag{14}
\]

For example, below the quarter strip the two contributions use $t$ and $2t$; their constant terms sum to $t(1-2t)+4t(1-4t)=t(5-18t)$. Above it the reflected doubled fraction is $1-2t$, giving $(1-2t)(9t-2)$ and $(1-2t)(3t-1)^2$. No upper envelope is taken in (14).

## Current flavor fraction and modular form of the action

To compare with the normal aliases at the actual finite-rank fugacity, retain the current transformed vertical flavor coefficient

\[
\beta_N'=\frac{17c}{36}+\frac{24d_0-53c}{48Q}-ct_N.
\]

Its quotient fraction is

\[
\boxed{
b_N=\{g\beta_N'\}
=\left\{\frac{17C}{36}+\frac{24D-53C}{48Q}-Ct_N\right\}.}
\tag{15}
\]

It is $b_N$, not the unreduced base fraction $\beta_N'$, that enters the one-period quotient symbol. Put

\[
s_N=\min(b_N,1-b_N),\qquad
\epsilon_N=\operatorname{sgn}(1/2-b_N),\qquad
\mathcal R_{C,N}=|C\tau_N+D|^2=g^2R.
\]

At $b_N=0$ or $1/2$, choose either sign since $G_1$ vanishes. Then the complete uniform finite-parameter source formula is

\[
\boxed{
\frac{\log|\mathcal Z_S|}{(3m)^2}
=-\frac{P'}{9g^2}
\left[
G_0(s_N)+\epsilon_NG_1(s_N)
\frac{\operatorname{Re}(c\tau_N+d_0)}{g|c\tau_N+d_0|^2}
\right]+o(1).}
\tag{16}
\]

The error in (16) is uniform over the very deep family and all shears. This is a source asymptotic derived from (3) and the complete numerator classification, not a postulated modular transformation law for the elliptic gamma function.

For completeness, the replacement of (14) by (16) itself has an explicit uniform error $O(Q^{-1}+|t_N|)$. The functions $G_0(\min(b,1-b))$ and $\operatorname{sgn}(1/2-b)G_1(\min(b,1-b))$ are bounded Lipschitz functions on the circle. If $S_0=(C^2+D^2)^{1/2}\ge1$, the flavor displacement in (15) is at most $CS_0(Q^{-1}+|t_N|)$ modulo one, whereas the source prefactor is $O(S_0^{-2})$. The change in $y_N$ and in $\mathcal R_{C,N}$ contributes $O(Q^{-1}S_0^{-2})$. Their product is uniformly $O(Q^{-1}+|t_N|)$ even when the current quotient fraction crosses several strips. In particular one does not assume $C/Q\to0$ for the polylogarithmically growing cusp data.

## Signed source allowance

Write

\[
Z=\frac X{\mathcal R_{C,N}}
=\frac{\operatorname{Re}(c\tau_N+d_0)}{g|c\tau_N+d_0|^2}.
\]

For $C\ge1$,

\[
|Z|\le\frac1{2Cy_N}\le\frac\pi{CL}\le\frac\pi L.
\tag{17}
\]

For $C=0$, $|Z|=1/|D|\le1<\pi/L$, so the same uniform bound applies. In both pieces of (13), $0\le G_1\le G_0/4$. In the second piece this follows from

\[
4(3t-1)^2-(9t-2)=3(3t-2)(4t-1)\le0.
\]

Consequently the source allowance is uniformly positive away from its zero set:

\[
\boxed{
G_0(t)+\epsilon G_1(t)Z
\ge\left(1-\frac\pi{4L}\right)G_0(t)\ge0.}
\tag{18}
\]

This preserves a definite negative quadratic source term in (16), rather than replacing it by the already known zero upper envelope.

## Comparison with the two-exponent normal candidate

Let $J$ be (1), which is continuous and equals $4t-1$ on $[1/4,1/3]$ and $1-2t$ on $[1/3,1/2]$. Define

\[
\Psi(t,\epsilon,Z)=J(t)-G_0(t)-\epsilon G_1(t)Z,
\qquad |Z|\le\pi/L.
\tag{19}
\]

The following is a complete algebraic sign certificate:

\[
\boxed{
\Psi(t,\epsilon,Z)\le
\begin{cases}
-\kappa_0t(5-18t),&0\le t\le1/4,\\
-\kappa_0(1-3t)(6t-1),&1/4\le t\le1/3,\\
-\kappa_1(1-2t)(3t-1),&1/3\le t\le1/2,
\end{cases}}
\tag{20}
\]

where

\[
\kappa_0=1-\frac\pi{4L}>0,\qquad
\kappa_1=3-\frac\pi{2L}>0.
\]

For the first interval, use $G_1=tG_0$. On the second interval the exact factorization is

\[
\Psi=-(1-3t)
\left[(6t-1)+\epsilon(1-2t)(1-3t)Z\right].
\]

Its correction is at most one quarter of the first bracket coefficient, because

\[
(6t-1)-4(1-2t)(1-3t)
=(4t-1)(5-6t)\ge0.
\]

On the third interval,

\[
\Psi=-(1-2t)(3t-1)
\left[3+\epsilon(3t-1)Z\right],
\]

and $0\le3t-1\le1/2$. These prove all three bounds in (20). If rational constants are preferred, one may replace $\kappa_0$ by $2/5$ and $\kappa_1$ by $9/5$, using $\log4>4/3$ and $\pi<22/7$.

It follows that

\[
\boxed{
\mathcal A_{S,N}+
\frac{P'}{9g^2}J(s_N)
=\frac{P'}{9g^2}\Psi(s_N,\epsilon_N,Z)\le0,}
\tag{21}
\]

where $\mathcal A_{S,N}$ denotes the explicit source term on the right of (16). The bound is strict for $s_N\notin\{0,1/3,1/2\}$. Equation (20) gives its actual gap, including its dependence on the cusp prefactor $P'/g^2$. No rank-independent strictly negative gap is asserted for all labels.

Thus a sufficient completed normal theorem would be

\[
\boxed{
-\log|\Delta_{H,\perp}(1)|
\le\frac{m^2P'}{g^2}J(s_N)+o(m^2),}
\tag{22}
\]

with its remainder uniform in the same family and every actual nonzero-character direction retained. Combining such a theorem with (16) and (21) would prove zero upper quadratic pressure for $\mathcal Z_S/\Delta_{H,\perp}(1)$ and for its absolute sum over the polynomial number of subgroup labels. The harmless scalar factor four in the whole-fiber identity does not affect this pressure statement.

## Why the older single-exponent cost was insufficient

Keeping only the proposed offset $1-2t$ throughout $1/4<t<1/2$ would not give the sign in (21). The fixed one-layer cusp $(C,D)=(7,1)$ has

\[
\beta=11/36,\qquad X=-11/24,
\]

and that older source-plus-cost expression is

\[
\frac{7L}{162\mathcal R_C}
\left[\frac14-\frac{X}{144\mathcal R_C}\right]>0.
\tag{23}
\]

An admissible family is $H=H_{1,n,r}$ with $7r-n=1$, hence $n\equiv6\pmod7$. This is a test of the older **formal cost**, not a constructed positive actual normal quotient. The corrected candidate uses $4t-1=2/9$ rather than $1-2t=7/18$ at this cusp, and (20) makes the combined action strictly negative. It is therefore essential to retain both competing exponential aliases in the normal calculation.

## Remaining boundary

The unconditional new result of this branch is the uniform signed source formula (16), together with the exact sign and gap certificate (20) for the stated cost function. The normal estimate (22) is not established by this source calculation. Equal leading exponents, phase cancellation, strip boundaries, edge characters, and the selected tiny-phase continuation still belong to the full normal assembly. At $s_N=0,1/3,1/2$ the source gives no spare quadratic allowance beyond (22), so any additional cost there must itself be subquadratic.

Even a completed scalar source/normal theorem would leave the continuous zero-character current, first transverse jet, original transport caps and incidence, and original four-charge extraction. The positive-rate basic transport cap is not assigned a zero rate by this calculation.
