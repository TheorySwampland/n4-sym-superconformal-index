# Repeated content in auxiliary residue history

Date: 2026-10-18. Arbitrary auxiliary residue histories need not have distinct lattice contents or act by order-zero evaluation on a holomorphic source. Explicit histories with one frozen root have a repeated content at deficit five and a nonzero source derivative at deficit seven. These examples concern individual reverse histories, not the complete canonical positive Young current. They explain why a phase-support or norm argument must retain the grouped current. The new calculation awaits independent review.

## Kernel and history

Use

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},\qquad
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z},
\qquad
c=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

There is one frozen root, normalized to 1. For $D$ labeled auxiliary variables, the kernel is

$$
K_D(X)=\prod_{a=1}^D Q(x_a)
\prod_{a<b}Q(x_a/x_b).
\tag{2}
$$

A chronological history successively takes the logarithmic residue at $x_i=c_i$, with the remaining variables generic. If its first $j$ residues are simple, their multiplier is

$$
P_j=\prod_{i=1}^j
\operatorname*{Res}_{z=c_i}
\left[\prod_{k=0}^{i-1}Q(z/c_k)\right]\frac{dz}{z},
\qquad c_0=1.
\tag{3}
$$

The unevaluated source and all interactions with later variables remain inside the remaining residues. Formula (3) is applicable only to the displayed simple steps.

## Repeated content with simple residue

Take the five captures

$$
(c_1,c_2,c_3,c_4,c_5)
=\left(u,\frac ut,\frac{u^2}t,u^2,u\right).
\tag{4}
$$

Every capture lies on a scalar edge from a previously captured point or the original root. At generic $t,u$, every step is simple after the kernel zeros and poles are combined. The final alphabet repeats $u$:

$$
\left\{1,u,\frac ut,\frac{u^2}t,u^2,u\right\}.
$$

At the last step, $Q(z/u)$ has its double zero, while $Q(z)$, $Q(z/(u/t))$ and $Q(z/u^2)$ each have a simple pole. There is therefore a remaining simple pole, rather than a vanishing residue.

For the exact specialization $t=2,u=3$, the five logarithmic residue multipliers in (3) are

$$
-\frac{17}{10},\quad
\frac{88}{35},\quad
-\frac{4641}{1250},\quad
-\frac{2120}{663},\quad
-\frac{3179}{70}.
$$

Their product is

$$
\boxed{P_5=\frac{252056552}{109375}\ne0.}
\tag{5}
$$

Nonvanishing at this nonsingular specialization proves generic nonvanishing of the rational multiplier. Thus the double zero at equal contents does not prohibit repeated contents in an arbitrary history.

## A source derivative

Now take seven captures

$$
(c_1,\ldots,c_7)
=\left(t,\frac tu,u,\frac{t^2}u,t^2,tu,t\right).
\tag{6}
$$

The first six steps are simple at generic parameters. After them, set

$$
\mathcal C=
\left\{1,t,\frac tu,u,\frac{t^2}u,t^2,tu\right\},
\qquad
H(z)=\prod_{a\in\mathcal C}Q(z/a).
$$

At the last point $z=t$, four scalar poles, from the contents $1,t/u,t^2,tu$, compete with the double zero from the already occupied content $t$. Consequently $H$ has a double pole. The other two factors are regular and contribute $Q(t/u)^2$.

Write $z=t e^\epsilon$. The multiset $\mathcal C$ is invariant under $a\mapsto t^2/a$. Since $Q(z)=Q(z^{-1})$, $H(t e^\epsilon)$ is even in $\epsilon$. Using

$$
Q(e^\epsilon)=-c^2\epsilon^2+O(\epsilon^4),\qquad
Q(s e^\epsilon)=\frac{R_s}{\epsilon}+O(1),
\qquad
Q(s^{-1}e^\epsilon)=-\frac{R_s}{\epsilon}+O(1),
$$

gives

$$
H(t e^\epsilon)
=L\epsilon^{-2}+O(1),
\qquad
\boxed{L=-c^2R_t^2R_u^2Q(t/u)^2.}
\tag{7}
$$

Let $F$ be any holomorphic symmetric source in all eight physical variables. The complete history (6) is therefore

$$
\boxed{
P_6L\,t\,\partial_z
F\left(1,t,\frac tu,u,\frac{t^2}u,t^2,tu,z\right)\bigg|_{z=t}.
}
\tag{8}
$$

There is no order-zero term: evenness in the logarithmic coordinate removes the simple logarithmic pole of $H$.

At $t=2,u=3$, the first six multipliers are

$$
\frac{22}{15},\quad
-\frac{102}{35},\quad
-\frac{4641}{1250},\quad
\frac{2200}{69},\quad
-\frac{1127}{110},\quad
-\frac{2968}{425},
$$

and hence

$$
P_6=\frac{2828361536}{78125},\qquad
tL=-\frac{279752}{1225}.
\tag{9}
$$

For the symmetric sources $F=1$ and $F=p_1$, equation (8) gives respectively

$$
0,
\qquad
\boxed{-\frac{16147750947328}{1953125}\ne0.}
\tag{10}
$$

Thus this history cannot be a constant multiple of evaluation at its final alphabet. It is a genuine source jet, already at generic scalar parameters.

## Scope

These are legitimate iterated residues of the complete kernel (2), with all source factors retained. They do not assert that either history occurs with a nonzero total coefficient in a particular broad-contour decomposition. A chosen contour may exclude it, or several histories and continuing boundary terms may cancel it.

In particular, there is no contradiction with the positive Young support of the canonical attached current, or with its mixed-hook regularity. The failed shortcut is narrower: arbitrary reverse histories cannot first be replaced by distinct lattice configurations, bounded by a lattice valence argument, and only later regrouped. Both repeated contents and source derivatives have to remain in the inherited joint current until the required cancellation is proved.
