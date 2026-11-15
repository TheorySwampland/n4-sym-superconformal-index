# Ordered sphere jet for the cubic KK mode

## Result and convention

The actual degree-three harmonic can be represented for a quadratic, sphere-invariant calculation by the zonal harmonic

\[
Y=f(t)=t^3-\frac38t,\qquad t=n_1,
\qquad n\in S^5\subset\mathbb R^6.
\tag{1}
\]

This choice has tensor norm squared $5/8$, not one. Its sphere norm is $\int Y^2=\pi^3/128$. Multiplying the harmonic and every jet below by $\sqrt{8/5}$ gives the tensor normalization used in [kk-scalar-lift.md](kk-scalar-lift.md), with norm $\pi^3/80$.

The neutral background is $SO(6)$ invariant, so its quadratic action on the irreducible $[0,3,0]$ harmonic space is proportional to the invariant quadratic form. Consequently a calculation with (1), divided by its norm, gives the same quadratic coefficient as the actual Hermitian highest-weight polarization in problem 117. This uses irreducibility; it does not claim that the zonal and highest-weight tensors are related by a single sphere rotation.

The generator [kk-sphere-jet.py](kk-sphere-jet.py) returns every ordered covariant derivative through order four, and the first two derivatives of

\[
H_{ab}=6Yg_{ab}+\nabla_a\nabla_bY,
\tag{2}
\]

the angular tensor in the compact-gauge internal metric lift. All arrays retain the order of the covariant derivatives. Replacing them by completely symmetrized derivatives loses curvature terms needed by the quadratic invariant.

## Derivative algebra

At a point choose an orthonormal frame with

\[
v_a=\nabla_at=(\sqrt{1-t^2},0,0,0,0),
\qquad
\nabla_av_b=-t\delta_{ab},\qquad
\nabla_ag_{bc}=0.
\tag{3}
\]

These identities follow by differentiating the ambient coordinate restricted to the unit sphere. They determine all ordered jets without choosing a coordinate chart or differentiating the moving orthonormal frame.

Write $Y_a=\nabla_aY$, $Y_{ab}=\nabla_a\nabla_bY$, and use the same left-to-right convention at higher order, with the leftmost derivative outermost. For a general function $f(t)$,

\[
Y_a=f'v_a,
\qquad
Y_{ab}=f''v_av_b-tf'\delta_{ab},
\tag{4}
\]

\[
\boxed{
Y_{cab}
=f'''v_cv_av_b
-(tf''+f')v_c\delta_{ab}
-tf''(\delta_{ca}v_b+\delta_{cb}v_a).
}
\tag{5}
\]

Differentiating (5), including all connection terms through (3), gives

\[
\begin{aligned}
Y_{dcab}={}&f''''v_dv_cv_av_b\\
&-tf'''(\delta_{dc}v_av_b+\delta_{da}v_cv_b+\delta_{db}v_cv_a)\\
&-(tf'''+2f'')v_dv_c\delta_{ab}\\
&-(f''+tf''')v_d(\delta_{ca}v_b+\delta_{cb}v_a)\\
&+t(tf''+f')\delta_{dc}\delta_{ab}
+t^2f''(\delta_{ca}\delta_{db}+\delta_{cb}\delta_{da}).
\end{aligned}
\tag{6}
\]

For (1), $f'=3t^2-3/8$, $f''=6t$, $f'''=6$, and $f''''=0$. In particular,

\[
\begin{aligned}
Y_{cab}={}&6v_cv_av_b
-(9t^2-3/8)v_c\delta_{ab}
-6t^2(\delta_{ca}v_b+\delta_{cb}v_a),\\
Y_{dcab}={}&-6t(\delta_{dc}v_av_b+\delta_{da}v_cv_b+\delta_{db}v_cv_a)\\
&-18t v_dv_c\delta_{ab}
-12t v_d(\delta_{ca}v_b+\delta_{cb}v_a)\\
&+(9t^3-3t/8)\delta_{dc}\delta_{ab}
+6t^3(\delta_{ca}\delta_{db}+\delta_{cb}\delta_{da}).
\end{aligned}
\tag{7}
\]

The compact metric tensor and its derivatives are therefore

\[
\boxed{
H_{ab}=6Y\delta_{ab}+Y_{ab},\quad
\nabla_cH_{ab}=6Y_c\delta_{ab}+Y_{cab},\quad
\nabla_c\nabla_dH_{ab}=6Y_{cd}\delta_{ab}+Y_{cdab}.
}
\tag{8}
\]

The last expression has $c$ outermost and $d$ immediately inside it. A code expecting $\nabla_d\nabla_c$ must exchange the first two array axes, rather than assume they are symmetric.

## Curvature commutator and coordinate conversion

The ordered expressions obey

\[
Y_{cab}-Y_{acb}
=\delta_{cb}Y_a-\delta_{ab}Y_c,
\tag{9}
\]

\[
\begin{aligned}
Y_{dcab}-Y_{cdab}
={}&\delta_{da}Y_{cb}-\delta_{ca}Y_{db}
+\delta_{db}Y_{ac}-\delta_{cb}Y_{ad},\\
Y_{dcab}-Y_{dacb}
={}&\delta_{cb}Y_{da}-\delta_{ab}Y_{dc}.
\end{aligned}
\tag{10}
\]

These correspond to $[\nabla_c,\nabla_d]w_a=\delta_{ca}w_d-\delta_{da}w_c$ on a covector. Useful traces are

\[
\begin{gathered}
\sum_aY_{aa}=-21Y,\qquad
\sum_aY_{caa}=-21Y_c,\qquad
\sum_aY_{aac}=-17Y_c,\\
\sum_cY_{ccab}=-11Y_{ab}+42Y\delta_{ab},\qquad
\sum_aY_{dcaa}=-21Y_{dc}.
\end{gathered}
\tag{11}
\]

In sphere Riemann normal coordinates at the evaluation point,

\[
\partial_c\Gamma^e{}_{da}
=\frac13(2\delta^e_c\delta_{da}
-\delta^e_d\delta_{ca}-\delta^e_a\delta_{cd}).
\tag{12}
\]

Thus the covariant arrays in (8) become ordinary second coordinate jets by

\[
\boxed{
\partial_c\partial_dH_{ab}
=\nabla_c\nabla_dH_{ab}
+(\partial_c\Gamma^e{}_{da})H_{eb}
+(\partial_c\Gamma^e{}_{db})H_{ae}.
}
\tag{13}
\]

The right-hand side is symmetric in $c,d$ after (10) and (12) are used. The correction is necessary even though the undifferentiated Christoffel symbols vanish at the normal-coordinate origin. These arrays describe covariant tensor components in one frame; no additional frame-rotation derivative should be applied to (5)–(8).

## Exact angular integration

Use normalized sphere averaging $\langle A\rangle=\pi^{-3}\int_{S^5}A\,d\Omega$. The coordinate $x=t^2$ has density

\[
d\mu(x)=\frac{x^{-1/2}(1-x)^{3/2}}{B(1/2,5/2)}dx,
\quad 0\leq x\leq1,
\qquad
\langle x^j\rangle=\frac{(1/2)_j}{(3)_j}.
\tag{14}
\]

In particular,

\[
\langle1\rangle=1,\quad
\langle x\rangle=\frac16,\quad
\langle x^2\rangle=\frac1{16},\quad
\langle x^3\rangle=\frac1{32}.
\tag{15}
\]

Every fully contracted expression quadratic in these jets, with no preferred sphere tensor other than the metric or volume form, is a polynomial in $x$ of degree at most three. To see this, regard $t$ and $v_a$ as degree-one generators. Each differentiation in (3) preserves total polynomial degree, so all derivatives of (1) have odd degree at most three in $(t,v)$. A product of two jets has even degree at most six. Metric contractions pair all copies of $v$, reducing them to $v^2=1-t^2$. A single surviving volume-form contraction vanishes because only one vector $v$ is available; paired volume forms reduce to metric contractions. The resulting scalar is consequently an even polynomial in $t$ of degree at most six. Ordered derivatives obey the same argument; their curvature commutators do not increase degree.

The positive two-node Gauss–Jacobi rule is

\[
\boxed{
\langle P(x)\rangle=w_-P(x_-)+w_+P(x_+),
\quad
x_\pm=\frac{6\pm\sqrt{21}}{20},
\quad
w_\pm=\frac12\mp\frac{4\sqrt{21}}{63},
\qquad\deg P\leq3.
}
\tag{16}
\]

The node polynomial is $x^2-3x/5+3/80$, orthogonal to $1,x$ under (14). The weights match the zeroth and first moments; the remaining moments follow from that polynomial. Both nodes lie inside $(0,1)$ and both weights are positive.

For tensor arithmetic over the rationals, use instead

\[
\begin{array}{c|c|c}
t&v_1&\text{weight}\\ \hline
0&1&7145/13824\\
3/5&4/5&53125/96768\\
4/5&3/5&-3125/32256\\
1&0&143/4608
\end{array}
\tag{17}
\]

This four-node interpolation rule reproduces (15) exactly. It has one negative weight, so it computes the angular integral but is not a positivity or absolute-value estimate. The two-node rule (16) retains positivity if that property is needed. Multiply either normalized average by $\pi^3$ for an unnormalized sphere integral. For a quadratic action coefficient divided by the chosen harmonic norm, the conversion is simply $128\langle P\rangle$.

## Generator and check

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-sphere-jet.py`.

The callable `sphere_jets(t, v=None)` returns `(Y, d1, d2, d3, d4)`. Its fourth array has `d4[c,d,a,b]` equal to $Y_{cdab}$. Supply `Fraction` values for both `t` and `v` to obtain exact rational arrays. The callable `zonal_jet(t, v0=None)` additionally returns `.h`, `.dh`, and `.ddh` from (8). The module exports the four rational nodes and weights as `RATIONAL_RULE`, and `mean_quadratic_samples(values)` evaluates their average. Ordinary floating-point use is supported; the returned object arrays can be converted to a desired numerical dtype after evaluation.

The script verifies (9)–(11) at all four rational nodes, symmetry of the converted ordinary second jets in (13), the rational integration moments, and the positive Gaussian moments in exact $\mathbb Q(\sqrt{21})$ arithmetic. It also computes the following norm checks:

| Quadratic scalar | Normalized sphere average |
| --- | ---: |
| $Y^2$ | $1/128$ |
| $|\nabla Y|^2$ | $21/128$ |
| $|\nabla^2Y|^2$ | $357/128$ |
| $|\nabla^3Y|^2$ | $4809/128$ |
| $|\nabla^4Y|^2$ | $57561/128$ |
| $|H|^2$ | $285/128$ |
| $|\nabla H|^2$ | $3297/128$ |
| $|\nabla^2H|^2$ | $31857/128$ |

The higher norms use the ordered tensors, without symmetrizing derivative slots. This supplies exact angular input for the actual KK quadratic kernel; it does not evaluate its spacetime radial contractions or complete the higher-derivative field/source conversion.
