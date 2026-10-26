# Uniform vector-column tail on an actual center band

Date: 2026-10-27. Batch 49, baseline `2c8e695`. The vector-family column tail is now enclosed uniformly on the actual complete profile for

$$
\mathcal R=\left[\frac{6999}{10000},\frac{7001}{10000}\right].
$$

With $J=192$ retained rows, $M=24$ full columns, and $p^n$ retained through $n=220$, the outward bounds are

$$
\boxed{
\varepsilon_{\rm row}<9.606495\times10^{-6},\qquad
\varepsilon_{p,\rm omitted}<7.644946\times10^{-7},
}
\tag{1}
$$
$$
\boxed{
\varepsilon_{F,\rm geometry}<1.037099\times10^{-5},\qquad
\varepsilon_{B_{PP},\rm omitted}<7.644946\times10^{-7}.
}
\tag{2}
$$

These hold for every $r\in\mathcal R$, including every vector factor and every omitted row. They compare the complete operator with the finite matrix at the **same radius**. Finite matrix variation away from the midpoint, interval assembly errors, and the remaining source families require their separate bounds.

The exact profile derivative and curvature are also enclosed. At $r_0=7/10$,

$$
c'(r_0)=1.070482525103925816\ldots
-0.3106110538562842397\ldots i,
$$
$$
\boxed{
\sup_{r\in\mathcal R}|c''(r)|<0.779543310,
\qquad
|c(r_0+h)-c(r_0)-c'(r_0)h|\le0.39h^2.
}
\tag{3}
$$

The entry was reread in full. The uniform-tail [code](one-nome-vector-column-tail-interval-49.py) and [output](one-nome-vector-column-tail-interval-49.json) use Arb at 256-bit precision. The separate scalar [profile-jet code](one-nome-center-profile-jet-49.py) and [output](one-nome-center-profile-jet-49.json) record high-precision Arb balls for $c(r_0)$, $c'(r_0)$, and $c''(r_0)$. No physical rank scan or matrix solver was run on this branch. Both scalar workers have exited. Earlier batch files, the report, and commits were not modified.

## Exact profile box

Use the unchanged physical source and the actual boundary profile of batch 45. Let

$$
s=\sin\psi_0,\qquad \psi_0=-\tfrac12\arg(1-f_1),\qquad
Y=\frac{49}{100},\qquad \kappa=\frac{4s^2}{Y^2},
$$
$$
D(r)=(1-r^2)^2+\kappa r^2,\qquad
u(r)=\frac{s(1-r^2)}{\sqrt{D(r)}},\qquad
v(r)=\sqrt{1-u(r)^2}.
$$

Then the physical center is exactly

$$
c(r)=r\bigl(v(r)+iu(r)\bigr).
\tag{4}
$$

The complete profile $\psi_{47}$ agrees with this profile throughout the present band. The positive square root in (4) is the exact cosine of its phase.

Differentiation gives

$$
u'=-\frac{s\kappa r(1+r^2)}{D^{3/2}},
\qquad
c'_{\mathbb R}=v-\frac{ruu'}v,
\qquad
c'_{\mathbb I}=u+ru'.
\tag{5}
$$

Direct interval evaluation on $\mathcal R$ proves

$$
1.0703610<c'_{\mathbb R}<1.0706041,
\qquad
-0.3110861<c'_{\mathbb I}<-0.3101363.
\tag{6}
$$

Therefore the real part increases and the imaginary part decreases throughout the band. Evaluating the exact endpoints gives the sharp enclosing rectangle

$$
\boxed{
\begin{aligned}
0.6891884922299318
&<\operatorname{Re}c<0.6894025887354198,\\
0.12191833596820575
&<\operatorname{Im}c<0.12198045817867131.
\end{aligned}}
\tag{7}
$$

The endpoints in (7) have been rounded outward. The maximum displacement from the exact midpoint is below $1.070494\times10^{-4}$ in the real coordinate and $3.106483\times10^{-5}$ in the imaginary coordinate. The speed is below $1.114884580$. This uses the actual tangent rather than a generic phase-derivative bound.

## Curvature and midpoint jet

The exact second derivatives used for (3) are

$$
D'=2r(\kappa-2+2r^2),
$$
$$
u''=-s\kappa\left[
\frac{1+3r^2}{D^{3/2}}
-\frac{3r(1+r^2)D'}{2D^{5/2}}
\right],
\qquad
v''=-\frac{(u')^2}{v^3}-\frac{uu''}{v},
$$
$$
c''=(2v'+rv'')+i(2u'+ru'').
\tag{8}
$$

The uniform component enclosures are

$$
-0.221502515<c''_{\mathbb R}<-0.218747158,
\qquad
-0.747411805<c''_{\mathbb I}<-0.739781404.
$$

Their norm gives (3). The separate profile-jet output stores the exact Arb enclosures, rather than only binary64 midpoints, so the main matrix calculation can use the actual tangent directly. No factor-tail calculation was repeated to obtain this scalar jet.

## Uniform fixed-column bound

For $A=p^n$, retain the exact map from the [point-tail proof](one-nome-vector-nystrom-column-tail-48.md):

$$
T_A(u)=-d_A+\frac{t_Au}{1+d_Au},\qquad
d_A=\frac{c(1-A)}{1-Ac^2},\qquad
t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2}.
$$

For a Cauchy radius $R>1$ with $1-R^2|d_A|^2>0$, its image disk has

$$
z_R=-d_A-\frac{R^2t_A\overline d_A}{1-R^2|d_A|^2},
\qquad s_R=\frac{R|t_A|}{1-R^2|d_A|^2}.
$$

The exact weighted Dirichlet area identity yields

$$
\|(I-P_J)\mathsf D_Ae_l\|
\le R^{-J-1}
\left[
l\sum_{j=0}^{l-1}\binom{l-1}{j}^2
\frac{|z_R|^{2(l-1-j)}s_R^{2j+2}}{j+1}
\right]^{1/2}.
\tag{9}
$$

The batch-49 code evaluates $d_A,t_A$ on the entire rectangle (7). Every selected radius is then checked against that complete interval. Because the polynomial in (9) is increasing in its two nonnegative arguments, it is evaluated at outward upper endpoints for $|z_R|$ and $s_R$. This avoids unnecessary interval dependency from repeatedly powering wide balls while preserving the same rigorous upper bound.

Summing the enclosed factor bounds in each column and then taking the Frobenius bound over $1\le l\le24$ proves the first inequality in (1). It holds uniformly over the actual band; a floating midpoint is used only to select candidate Cauchy radii, never as a substitute for the interval in the bound.

## Complete omitted operator

Write $P_0=|p|$, $a_*=P_0^{221}$, and $r_+=7001/10000$. Uniformly over the actual band,

$$
|d_A|\le d_*:=\frac{r_+(1+a_*)}{1-a_*r_+^2},
\qquad
|t_A|\le t_*|A|,
\qquad
t_*:=\frac{\sup_{c\in(7)}|1-c^2|^2}{(1-a_*r_+^2)^2}.
$$

Set $R_*=t_* /(1-d_*^2)$ and $q_*=d_*+a_*R_*(1+d_*)$. The code verifies $q_*<1$. The complete omitted-family norm is bounded by

$$
\left\|\sum_{n>220}\operatorname{Re}\mathsf D_{p^n}\right\|
\le\frac{R_*}{1-q_*^2}\frac{P_0^{221}}{1-P_0}
<7.644946\times10^{-7}.
\tag{10}
$$

This is an operator bound, so restricting it to $24$ columns introduces no $\sqrt{24}$ loss. It also bounds the omitted principal block.

Let $F(r)=B(r)P_{24}$ and let $F_0(r)$ be its exact finite approximation from factors $1\le n\le220$ and rows $1\le k\le192$, embedded by zero outside those rows. Let $L(r)=P_{24}^*B(r)P_{24}$ and $L_0(r)$ be the corresponding finite block. Then (1) and (10) give, for every $r\in\mathcal R$,

$$
\boxed{
\|F(r)-F_0(r)\|<1.037099\times10^{-5},
\qquad
\|L(r)-L_0(r)\|<7.644946\times10^{-7}.
}
\tag{11}
$$

Equation (11) does not bound $F(r)-F_0(r_0)$ by the same number. The finite variation and numerical input errors must be added when using a fixed midpoint matrix.

## Derivative-tail formula

A radial derivative tail can also be bounded without a new particle calculation. Put $\dot c=c'(r)$ and

$$
\dot d_A=\dot c\,
\frac{(1-A)(1+Ac^2)}{(1-Ac^2)^2},
\qquad
\dot t_A=\dot c\,
\frac{4Ac(A-1)(1-c^2)}{(1-Ac^2)^3}.
\tag{12}
$$

At any common admissible radius $R$, write $\Delta=1-R|d_A|>0$ and $Q=|z_R|+s_R$. The following bounds hold throughout the disk $|u|\le R$:

$$
U=\frac{|t_A|}{\Delta^2}\ge|\partial_uT_A|,
$$
$$
V=|\dot d_A|+\frac{R|\dot t_A|}{\Delta}
+\frac{R^2|t_A\dot d_A|}{\Delta^2}
\ge|\partial_rT_A|,
$$
$$
W=\frac{|\dot t_A|}{\Delta^2}
+\frac{2R|t_A\dot d_A|}{\Delta^3}
\ge|\partial_u\partial_rT_A|.
$$

Apply the weighted Dirichlet norm to $\partial_rT_A^l$ and bound its derivative over the disk. This gives

$$
\boxed{
\|(I-P_J)\partial_r\mathsf D_Ae_l\|
\le\sqrt l\,R^{-J}
\left[(l-1)Q^{l-2}UV+Q^{l-1}W\right].
}
\tag{13}
$$

For $l=1$, the first term is omitted. Both terms retain $O(|A|)$ for small physical factors: $U,W=O(|A|)$ while $V=O(1)$. They can therefore be summed with a geometric omitted-factor remainder. Equation (13) is an analytic derivative-tail formula; no numerical enclosure of the complete $F'$ tail is asserted by the present scalar output. The numerical derivative certificates here concern the actual path $c(r)$ and its curvature, which suffice for the main finite-matrix jet construction.

The completed inputs are the uniform full vector-column tail and the sharp actual-profile jet on a band of half-width $10^{-4}$. A covariance gap, a signed pressure bound, and their finite-matrix interval validation remain separate from this note.
