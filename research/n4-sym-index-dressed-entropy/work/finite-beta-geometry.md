# Finite-temperature scalar-boundary geometry

Date: 2026-10-18. The geometric canonical problem at independent logarithmic radii $(0,\beta,\beta,\beta)$ can be solved globally for every $\beta>0$. In particular, $\beta=\pi/\sqrt{15}$ has the unique maximizing core $(7/4,3/4,3/4,9/4,9/4)$ and pressure $\pi\sqrt{15}/10$. This is a new algebraic deduction from the prescribed comparison sheet and the established plateau optimization in [geometry.md](geometry.md); it uses no small-temperature approximation and makes no claim about the signed index. The deduction awaits independent review.

## Canonical problem

For a core $b=(q_1,q_2,q_3,j_1,j_2)$, define

$$
C(b)=q_2+q_3+j_1+j_2,
\qquad
\mathcal G(\beta)=\sup_{b\in\overline B}
\left\{2\pi\sqrt{A(b)}-\beta C(b)\right\}.
\tag{1}
$$

Indeed, $(0,\beta,\beta,\beta)\cdot\pi(b)=\beta C(b)$. The pair inequalities give $C(b)\ge0$. Nonnegative physical dressing has nonnegative canonical cost, and first-electric-charge dressing has zero cost, so allowing dressing leaves (1) unchanged.

The result is

$$
\boxed{
\mathcal G(\beta)=
\begin{cases}
\displaystyle\frac\beta2(s_\beta-1)^2(s_\beta+1),
&0<\beta<\pi/2,\\[3pt]
0,&\beta\ge\pi/2,
\end{cases}
\qquad
s_\beta=\frac{\sqrt{4+3\pi^2/\beta^2}-1}{3}.
}
\tag{2}
$$

For $0<\beta<\pi/2$, the unique maximizing core is

$$
q=\frac{s_\beta^2-1}{4},
\qquad
b_\beta=\left(q+\frac{s_\beta}{2},q,q,
q(2s_\beta-1),q(2s_\beta-1)\right).
\tag{3}
$$

Its projected charge is

$$
\pi(b_\beta)=
\left(\frac{s_\beta^3}{2},
\frac{s_\beta^3-s_\beta}{2},
\frac{s_\beta^3-s_\beta}{2},0\right).
\tag{4}
$$

The proof below supplies the missing global reduction from a fixed sum of transverse charges to the equal-transverse-charge plateau family.

## Spin reduction

Set $Q=q_1+q_2+q_3$, $H=Q+1/2$, and write $j_1=j+e$, $j_2=j-e$. The spin reduction already established in [geometry.md](geometry.md) replaces these spins by

$$
j'= -H+\sqrt{(H+j)^2-e^2}\le j.
\tag{5}
$$

It preserves the electric charges, remains on the regular sheet, preserves all pair inequalities, and increases $A=\sum_{i<k}q_iq_k-j$. It also decreases $C=q_2+q_3+2j$. Thus it improves the canonical objective, strictly when $e\ne0$. Equal spins suffice for every positive canonical maximum. A zero-entropy core has nonpositive objective and cannot compete with the positive maximum below when $\beta<\pi/2$.

## Fixed-cost reduction

Consider equal-spin cores of fixed cost $C=2B$, where $B>0$. Write

$$
q_1=x,\qquad q_2=r+d,\qquad q_3=r-d,
\qquad j=B-r,\qquad u=d^2.
\tag{6}
$$

Then

$$
\begin{aligned}
A&=2xr+r^2-u-j,\\
F&=x(r^2-u)+\frac{j^2}{2}
-(x+2r+1/2)A=0.
\end{aligned}
\tag{7}
$$

The established symmetric plateau core supplies positive entropy at every $B>0$. A maximum is attained. To see this despite the unpenalized charge $x$, pair positivity gives

$$
0\le r,j\le B,\qquad |d|\le B,\qquad x\ge-j\ge-B.
\tag{8}
$$

For $x\ge1$, the sheet also gives

$$
A=\frac{x(r^2-u)+j^2/2}{x+2r+1/2}\le B^2,
\qquad
2rx=A-r^2+u+j\le2B^2+B.
\tag{9}
$$

If $x\to\infty$, then $r=O(x^{-1})$ and

$$
A\le r^2+\frac{B^2}{2x}\longrightarrow0.
\tag{10}
$$

Every positive-entropy superlevel is therefore compact. At its positive maximum, all pair inequalities are strict by the regularity result in [geometry.md](geometry.md). In particular $r,j>0$.

On the sheet, with $B$ fixed,

$$
F_x=-D,
\qquad
D=2A+2r^2+2u+r+j>0.
\tag{11}
$$

Thus $x$ is a smooth function of $(r,u)$ near every positive core. Differentiating (7) yields

$$
\left.\frac{\partial A}{\partial u}\right|_{B,r,F=0}
=\frac{j-4rx}{D}.
\tag{12}
$$

Suppose a maximizing core had $u>0$. Since every pair inequality is strict, stationarity in $u$ would give $j=4rx$. Substituting this into (7) gives

$$
A=\frac{j^2}{4r},\qquad
x=\frac{j}{4r},\qquad
u=r^2-\frac j2-\frac{j^2}{4r}.
\tag{13}
$$

With $j=B-r$, these formulas describe a smooth local curve of admissible cores through that point: $u>0$, positive entropy, and the strict pair inequalities persist under a sufficiently small change in $r$. Along this curve,

$$
\frac{dA}{dr}
=-\frac{j}{2r}-\frac{j^2}{4r^2}<0.
\tag{14}
$$

This contradicts maximality. Consequently every fixed-cost entropy maximizer has $u=0$, or $q_2=q_3$.

At $u=0$, both transverse bounds are saturated:

$$
q_2+j=q_3+j=B.
\tag{15}
$$

The relaxed two-bound optimization in [geometry.md](geometry.md), equations (9)–(17), now applies directly. Its unique core belongs to this fixed-cost set, so the exact maximum is

$$
\boxed{
B=\frac{s^3-s}{2},\qquad s>1,\qquad
A_{\max}(B)=\frac{(s-1)^2(s+1)(3s-1)}{16}.
}
\tag{16}
$$

The core is (3), with $s$ in place of $s_\beta$. The map $s\mapsto B$ is strictly increasing from zero to infinity. This establishes a global fixed-sum result, rather than assuming transverse symmetry in the canonical problem.

## Scalar maximization

Combining (5) and (16) reduces the positive part of (1) to

$$
\mathcal P_\beta(s)
=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)}
-\beta(s^3-s),\qquad s>1.
\tag{17}
$$

Its derivative factors exactly:

$$
\mathcal P_\beta'(s)
=(3s^2-1)
\left[\frac\pi{\sqrt{(s+1)(3s-1)}}-\beta\right].
\tag{18}
$$

The square root is strictly increasing for $s>1$, beginning at $2$. If $0<\beta<\pi/2$, (18) is positive before $s=s_\beta$ and negative after it. The resulting maximum is positive and equals (2). If $\beta\ge\pi/2$, (17) is strictly decreasing for $s>1$ and has supremum zero as $s\downarrow1$; the origin in $\overline B$ attains zero. This proves (2) for every $\beta>0$.

## Finite benchmark

At $\beta_0=\pi/\sqrt{15}$, equation (18) gives $s_{\beta_0}=2$. Therefore

$$
\boxed{
b_0=(7/4,3/4,3/4,9/4,9/4),\quad
\alpha_0=(4,3,3,0),\quad
\mathcal G(\beta_0)=\frac{\pi\sqrt{15}}{10}.
}
\tag{19}
$$

Equivalently, every core on the prescribed closed sheet obeys the sharp support inequality

$$
\boxed{
2\pi\sqrt{A(b)}
\le\frac\pi{\sqrt{15}}\,C(b)+\frac{\pi\sqrt{15}}{10}.
}
\tag{20}
$$

Equality among cores holds only at $b_0$. Since $C\ge0$, (20) is also equivalent to the polynomial inequality

$$
60A(b)\le\bigl(C(b)+3/2\bigr)^2.
\tag{21}
$$

As an algebraic certificate after the fixed-cost reduction, put $t=s-1\ge0$. Direct substitution in (16) gives

$$
16\left[(B+3/4)^2-15A_{\max}(B)\right]
=(s-2)^2\left(4t^4+32t^3+67t^2+42t+9\right).
\tag{22}
$$

For nonnegative physical dressing $r$, the canonical cost of $r$ is $\beta_0(r_{q_2}+r_{q_3}+r_{j_1}+r_{j_2})\ge0$. Hence (20) implies

$$
\widehat s_{\mathrm{dress}}(\alpha)
\le\frac\pi{\sqrt{15}}(\alpha_2+\alpha_3+\alpha_4)
+\frac{\pi\sqrt{15}}{10}.
\tag{23}
$$

Equality holds precisely on the supported scalar ray $\alpha=(a,3,3,0)$ with $a\ge4$: the core must be $b_0$, and the only allowed zero-cost dressing is in $q_1$. In particular, both the onset $\alpha_0=(4,3,3,0)$ and the target $(5,3,3,0)$ have the geometric value $\pi\sqrt{15}/2$.

This removes a geometric global-dominance obstruction at the finite benchmark. It neither extends a compact matrix-integral estimate to this temperature nor proves an index pressure, coefficient lower bound, or scalar transport theorem.
