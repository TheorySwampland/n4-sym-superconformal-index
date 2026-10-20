# Partial inverse cut

Date: 2026-10-20. For an actual two-root inverse block, the original-root quadratic zero gives an exact decomposition of a clipped four-node residue sum into four first divided differences. If clipping is transverse to the real root direction, this yields a uniform total-variation bound, including colour confluence and a cut passing through a collision. The estimate retains the full coupled holomorphic source. It requires a pointwise source bound and a common guard at the radial faces; it does not extend an \(L^1\) source estimate to a supremum or settle the many-root affine current. The deduction awaits independent review.

The unclipped source-preserving inverse cloud is recorded in [double-scalar-inverse-anchor-cloud.md](double-scalar-inverse-anchor-cloud.md).

## Actual two-root normal form

Let \(x,y\in I\) be logarithmic coordinates of two original roots, where \(I\) has length \(L\). Retain the full rational interaction

$$
Q(Z)=
\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}
{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)}.
\tag{1}
$$

The two-root inverse integrand contains

$$
Q(v_x/v_y)\,Q(q/v_x)\,Q(q/v_y)
\tag{2}
$$

times the inherited physical source and all other interactions. Work in one logarithm chart containing its four inverse nodes. Translate the inverse coordinate by the mean scalar shift, and let \(a\) be half the difference of the two scalar shifts. The four inverse nodes are then

$$
x+a,\quad x-a,\quad y+a,\quad y-a.
\tag{3}
$$

The original-root factor in (2) has a quadratic zero at \(x=y\). Factoring the four scalar poles and absorbing only holomorphic conversion factors into the amplitude gives the exact local meromorphic form

$$
\boxed{
\omega(q;x,y)=
\frac{(x-y)^2H(q;x,y)}
{((q-x)^2-a^2)((q-y)^2-a^2)}\,dq.
}
\tag{4}
$$

The measure conversion, the original physical source, the retained positive-contour contribution and every other interaction all belong to \(H\). In particular, \(H\) may couple \(q,x,y\) and all remaining original variables. No source factorization is assumed.

Equation (4) requires the other divisors to be outside the chosen holomorphic tube. In a two-root block it is an exact factorization of the full \(Q\) expression, not replacement of \(Q\) by its leading singular term. If additional inverse-root poles enter the same tube, the two-root estimate below does not by itself treat them.

Assume on a convex tube containing the four nodes and their joining segments that

$$
\sup |H|\le M_0,\qquad
\sup |\partial_qH|\le M_1.
\tag{5}
$$

These are pointwise bounds for the coupled source after retaining its actual kernel factors. A separate \(L^1\) bound in the original roots is not sufficient to assert (5).

## Clipped residue identity

A transverse angular cut is represented by a bounded-variation function \(n\) of the real part of the logarithmic node. Absorb the common mean shift into the argument of \(n\), and set

$$
g(q;x,y)=n(\operatorname{Re}q)\,H(q;x,y).
\tag{6}
$$

Let \(S_n(x,y;a)\) be the residue of (4) at each of its four nodes multiplied by the corresponding clipping weight. Initially take the nodes distinct and away from the cut endpoints. With \(d=x-y\), their exact coefficients give

$$
S_n=
\frac{d}{2a}
\left[
\frac{g(x+a)-g(y-a)}{d+2a}
-
\frac{g(x-a)-g(y+a)}{d-2a}
\right].
\tag{7}
$$

The apparent factor \(d/a\) need not be estimated. The same expression satisfies the exact identity

$$
\boxed{
\begin{aligned}
S_n={}&
\frac{g(x+a)-g(x-a)}{2a}
+
\frac{g(y+a)-g(y-a)}{2a}\\
&-
\frac{g(x+a)-g(y-a)}{x-y+2a}
-
\frac{g(x-a)-g(y+a)}{x-y-2a}.
\end{aligned}
}
\tag{8}
$$

Every term is a first divided difference of the same clipped source. The identity uses the full original-root factor \((x-y)^2\). It would not follow by taking absolute values of the four separate inverse-anchor residues.

At a node collision, the holomorphic part has its usual divided-difference extension. The clipping part is understood with its inherited boundary prescription, or as the distributional limit of (8). No gap between a collision and a cut endpoint is assumed.

## Uniform transverse-cut bound

Write \(V_n=\operatorname{TV}(n)\) and \(N_n=\|n\|_\infty\). Split a typical numerator as

$$
n(\operatorname{Re}q_1)H(q_1)
-n(\operatorname{Re}q_2)H(q_2)
=
\bigl[n(\operatorname{Re}q_1)-n(\operatorname{Re}q_2)\bigr]H(q_1)
+
n(\operatorname{Re}q_2)\bigl[H(q_1)-H(q_2)\bigr].
\tag{9}
$$

The second term divided by \(q_1-q_2\) is at most \(N_nM_1\). For the first term, bounded variation gives

$$
\int_{\mathbb R}|n(s+\alpha)-n(s+\gamma)|\,ds
\le |\alpha-\gamma|\,V_n.
\tag{10}
$$

For a same-root divided difference in (8), the real node separation is \(2\operatorname{Re}a\), whose absolute value is at most \(2|a|\). Consequently

$$
\int_{I^2}
\left|\frac{g(x+a)-g(x-a)}{2a}\right|dx\,dy
\le LV_nM_0+L^2N_nM_1.
\tag{11}
$$

For a cross-root difference, use the root centre \(m=(x+y)/2\) and difference \(d=x-y\). At fixed \(d\), its real node separation is \(d\pm2\operatorname{Re}a\). Thus

$$
\frac{|d\pm2\operatorname{Re}a|}{|d\pm2a|}\le1.
\tag{12}
$$

Integrating (10) in the centre variable first and then over \(-L\le d\le L\) gives

$$
\int_{I^2}
\left|
\frac{g(x+a)-g(y-a)}{x-y+2a}
\right|dx\,dy
\le2LV_nM_0+L^2N_nM_1,
\tag{13}
$$

and the same estimate holds for the other cross term. Combining the four terms in (8),

$$
\boxed{
\int_{I^2}|S_n(x,y;a)|\,dx\,dy
\le6LV_nM_0+4L^2N_nM_1.
}
\tag{14}
$$

The bound is uniform in complex \(a\), the inverse-node regulator and the distance of any collision from the angular cut. There is no inverse colour gap and no logarithmic regulator loss in this two-root clipped block. Distributional limits inherit the same finite total-variation bound. The physical approach to a cut determines the boundary distribution; the estimate does not impose a new prescription.

For example, if \(a\) tends to zero along the real direction, (8) becomes

$$
\begin{aligned}
S_n^{(0)}={}&
n'(x)H(x)+n(x)\partial_qH(x)
+n'(y)H(y)+n(y)\partial_qH(y)\\
&-2\frac{n(x)H(x)-n(y)H(y)}{x-y},
\end{aligned}
\tag{15}
$$

where \(n'\) is a boundary measure. The cut terms in (15) are part of the limit and cannot be discarded. Other complex approaches retain their corresponding directional boundary prescription, still bounded by (14).

## All angular faces and the radial guard

For an interval \(R=[A,B]\) and angular translation \(h\), the required clipping function is

$$
n=1_R-1_{R+h}.
\tag{16}
$$

It satisfies \(N_n\le1\), \(V_n\le4\), and

$$
dn=
\delta_A-\delta_B-\delta_{A+h}+\delta_{B+h}.
\tag{17}
$$

Thus (14) keeps all four angular faces, with their signs, and is uniform as those faces approach or coincide. A finite union of intervals is handled by its actual total variation.

The reduction to (16) assumes that radial faces have a common guard: they do not select different members of the inverse-node cloud in the local block. In a rectangle translated in the complex logarithmic plane, its angular restriction has this form only after that radial condition has been established.

This transversality is substantive. A radial cut that selects every \(+a\) node and no \(-a\) node has, for \(H=1\),

$$
S_n=\frac{(x-y)^2}{a\bigl((x-y)^2-4a^2\bigr)}.
\tag{18}
$$

For \(a=i\varepsilon\), it is of order \(1/\varepsilon\) away from the root diagonal. The original-root quadratic zero alone therefore does not justify applying (14) to a parallel radial cut.

The raw Fourier character remains the one of the original roots, for example \(e^{-i\ell(x+y+\cdots)}\), with modulus one on their real contours. Equation (14) is valid at fixed real Fourier parameter. Imposing the real affine trace before this two-dimensional integration, or reconstructing it afterward, requires the retained core estimate and is not supplied by (14).
