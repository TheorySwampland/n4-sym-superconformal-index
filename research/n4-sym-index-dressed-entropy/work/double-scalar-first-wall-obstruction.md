# Double scalar first-wall obstruction

Date: 2026-10-18. The first-wall row-color sum has an exact marked-current expression, but its multiplier norm cannot be bounded uniformly as the two scalar poles collide. Already one horizontal added box produces a scalar-gap pole whose order grows with the core rank. At a nontrivial cube-root phase the numerator reduces, but does not remove, this growth. This rules out the proposed fixed-width, first-wall-only pointwise bound; it does not rule out a signed integrated bound or the full two-wall grouping.

Notation and the exact common-center formula are from [double-scalar-common-circle.md](double-scalar-common-circle.md). The argument below is a direct calculation and awaits independent review.

## Marked current

Write

$$
Q(z)=W_{t,u}(z)W_{t,u}(z^{-1}),
\qquad
B_1=(1-u)c(t,u),
\qquad
R_t(z)=\frac{Q(z)}{Q_u(z)}.
$$

For $k$ row centers $V=(v_1,\ldots,v_k)$, the singleton kernel in the first-wall insertion is

$$
\mathscr B_k(V)=B_1^k\prod_{i<j}R_t(v_i/v_j).
\tag{1}
$$

The $D_t=1$ term of the row-color sum, with $N=k+1$, satisfies

$$
\boxed{
H_{k+1,k}(V;F)
=\mathscr B_k(V)\,c(t,u)
\oint_{\Gamma_t}
\prod_{j=1}^k Q(z/v_j)\,F(V\cup\{z\})
\frac{dz}{2\pi iz}.
}
\tag{2}
$$

Here $\Gamma_t$ surrounds the selected forward poles $z=t v_j$ and excludes the other poles. Initially all selected poles are distinct and the contour can be a union of small circles; (2) then has its meromorphic continuation, including coincident row centers.

Indeed, the row of length two at center $v_j$ contributes the activity ratio $A_{(2)}/c$, while each of its interactions with another singleton contributes the extra factor $Q(t v_j/v_i)$. The corner residue identity gives

$$
\operatorname*{Res}_{z=t}Q(z)\frac{dz}{z}
=\frac{A_{(2)}}{c^2}.
$$

Summing these residues gives (2), with the exact singleton kernel (1) retained. No physical pair factor or source term has been omitted.

## Coalescent core

Take the permitted source $F=1$ and let all core centers tend to one. The row-color diagonal singularities are removable, so (2) yields the well-defined relative multiplier

$$
\mathscr M_k(t,u)
:=\frac{H_{k+1,k}(1,\ldots,1;1)}{\mathscr B_k(1,\ldots,1)}
=c(t,u)\operatorname*{Res}_{z=t}Q(z)^k\frac{dz}{z}.
\tag{3}
$$

The kernel has the exact local form

$$
Q(z)=\frac{\mathscr A(z;t,u)}{(z-t)(z-u)},
\qquad
\mathscr A(z;t,u)
=-\frac{(z-1)^2(1-tu z)(z-tu)}{(1-tz)(1-uz)}.
\tag{4}
$$

For $t,u\to s$ with $s\ne0$, $(1-s)(1-s^2)(1-s^3)\ne0$,

$$
\mathscr A(s;s,s)
=-\frac{s(1-s)(1-s^3)}{(1+s)^2}
\ne0.
\tag{5}
$$

Put $\Delta=t-u$. Expanding $(z-u)^{-k}=(\Delta+z-t)^{-k}$ in the residue gives, for fixed $k$,

$$
\boxed{
\mathscr M_k(t,u)
=\frac{c(s,s)\,\mathscr A(s;s,s)^k}{s}
(-1)^{k-1}\binom{2k-2}{k-1}
\Delta^{-(2k-1)}
\bigl(1+o(1)\bigr).
}
\tag{6}
$$

For example, this expansion can be taken along $t=s+\alpha\Delta$, $u=s+(\alpha-1)\Delta$ with fixed $\alpha$. Derivatives falling on the analytic numerator in (4) have lower pole order. Thus the scalar-gap loss is not confined to the one row activity: its order is $2k-1$ even though $D_t=1$.

## Cube-root phase

At a nontrivial cube root $s^3=1$, the factor $1-tu z$ in (4) vanishes in the limiting configuration, so (6) does not apply. The remaining divergence can still be computed explicitly.

Fix $0\le\beta<1$ and set

$$
t=s e^{\epsilon},\qquad
u=s e^{\beta\epsilon},\qquad
z=s e^{\epsilon Y},\qquad
c_s=c(s,s)=\frac{1+s}{1-s},
\qquad \epsilon\downarrow0.
$$

The case $\beta=0$ is a limiting value of strictly exterior $\beta>0$. Uniformly on a small fixed circle about $Y=1$ that excludes $Y=\beta$,

$$
Q(s e^{\epsilon Y})
=-\frac{1}{c_s\epsilon}
\frac{Y+1+\beta}{(Y-1)(Y-\beta)}
\bigl(1+O(\epsilon)\bigr),
\qquad
\frac{dz}{z}=\epsilon\,dY.
\tag{7}
$$

For fixed $k$, it follows that

$$
\mathscr M_k
=(-1)^k c_s^{1-k}\epsilon^{1-k}
\mathcal R_k(\beta)+O(\epsilon^{2-k}),
\tag{8}
$$

where

$$
\mathcal R_k(\beta)
=\operatorname*{Res}_{Y=1}
\left[\frac{Y+1+\beta}{(Y-1)(Y-\beta)}\right]^k dY.
$$

For $k\ge2$, this residue is

$$
\mathcal R_k(\beta)
=(-1)^{k-1}
\sum_{j=1}^k
\binom{k}{j}\binom{j+k-2}{k-1}
\frac{(1+2\beta)^j}{(1-\beta)^{j+k-1}},
\tag{9}
$$

which is nonzero. For $k=1$, it equals $(2+\beta)/(1-\beta)$. In particular, the physical numerator zero reduces the relative pole to order $k-1$ along this radial approach; it does not produce a bound uniform in the scalar gaps. The assertions here are fixed-$k$ local asymptotics and do not presume a uniform interchange of the $k\to\infty$ and $\epsilon\to0$ limits.

## Scope and continuation

Equations (6) and (8) exclude a first-stage pointwise multiplier bound whose only scalar-gap dependence is a rank-independent number of row-activity factors. They also explain why a fixed-width contour selecting only the $t v_j$ poles cannot be used through $t=u$: the nearby $u v_j$ poles must remain outside that selected contour, and the separation shrinks.

This is a statement about the row-color multiplier and its sup norm. At coincident core centers the original scalar measure has Vandermonde zeros; consequently the calculation does not establish a lower bound on the signed core integral or refute an operator bound that uses those zeros and integration.

The full deficit-one current includes both sets of forward poles $t v_j$ and $u v_j$. In a compact core clump near one and a scalar phase near a nontrivial cube root, these two sets can share a contour near $s$, separated from the inverse poles near $s^{-1}$. That larger contour retains cancellation between the first and second walls and is the appropriate next object for a uniform estimate. Higher-deficit continuation must likewise keep track of all additional poles crossed when auxiliary contours are enlarged.
