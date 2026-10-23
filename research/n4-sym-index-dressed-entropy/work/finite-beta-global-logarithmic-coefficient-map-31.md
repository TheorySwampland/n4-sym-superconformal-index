# Global coefficient map with the complete lift source

Date: 2026-10-23. The complete regulated critical-point equation can be reduced exactly to a permutation-invariant transcendental map of the folded roots. At fixed folded roots, every physical additive lift enters only linearly. On a fixed annulus containing the microscopic triangular configurations, that linear system has a rank-uniform inverse, retains every modular mode, and fixes the trace automatically. The remaining exponential compatibility is the global nonlinear problem.

This formulation keeps the branch lifts rather than identifying them modulo integers. It also gives a precise limitation of the auxiliary log-normal orthogonal-polynomial route: at the physical root-of-unity parameter, its degree-\(N\) polynomial becomes an exact folded regular polygon, and such a polygon cannot be a critical configuration of the full physical force. No triangular nonlinear existence or cycle contribution is claimed. The new deduction awaits separate independent review.

## Fixed folded root

Keep the original parameters of [the affine pair identity](finite-beta-affine-pair-normal-form.md), including \(\delta_N=\beta/N^2\). Write

$$
w_i=e^{2\pi i r_i},\qquad
P(z)=\prod_{i=1}^N(z-w_i),
\tag{1}
$$

and assume initially that the \(w_i\) are distinct and nonzero. The physical trace section is \(\sum_i r_i=0\).

Use the multiplicative Fourier functions from the affine identity, and let

$$
\mathcal D=2\pi iz\frac{d}{dz},\qquad
D_\delta(z)=\mathcal D h_\delta(z),\qquad
G_\delta(z)=h_\delta(z)+\mathcal D v_\delta(z).
\tag{2}
$$

Thus \(D_\delta(z^{-1})=D_\delta(z)\), while \(G_\delta(z^{-1})=-G_\delta(z)\) and \(G_\delta(1)=0\).

Define the cotangent vector, the source vector, and the source Laplacian by

$$
\begin{aligned}
T_i(w)
&=w_i\frac{P''(w_i)}{P'(w_i)}-(N-1)
=\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j},\\
g_i(w)
&=\frac1N\sum_{j=1}^NG_{\delta_N}(w_i/w_j),\\
(K(w)u)_i
&=\frac1N\sum_{j=1}^ND_{\delta_N}(w_i/w_j)(u_i-u_j).
\end{aligned}
\tag{3}
$$

The self terms in the last two lines vanish. Pair antisymmetry gives

$$
\sum_iT_i=\sum_ig_i=0,
\tag{4}
$$

and the evenness of \(D_\delta\) makes \(K\) a symmetric zero-row-sum matrix, hence also zero-column-sum.

The full normalized force on the trace section is exactly

$$
\boxed{
f(r)=\frac{2\pi i}{N}T(w)+2\pi i r+K(w)r+g(w),
\qquad w_i=e^{2\pi i r_i}.
}
\tag{5}
$$

To verify (5), the sine factor contributes
\(2\pi iT_i/N\). The Gaussian pair term contributes \(2\pi i r_i\) because the trace is zero. Finally,

$$
h_\delta(w_i/w_j)
+(r_i-r_j)D_\delta(w_i/w_j)
+\mathcal Dv_\delta(w_i/w_j)
$$

is the complete affine-periodic source for that pair. Thus the source is affine in \(r\) when \(w\) is held fixed. No Fourier truncation or zero-regulator substitution has been made.

## Uniform lift inverse

Consider the fixed pair annulus

$$
e^{-\pi}\le |w_i/w_j|\le e^\pi
\qquad\text{for all }i,j.
\tag{6}
$$

At an exponentially compatible configuration, this is the additive band
\(|\operatorname{Im}(r_i-r_j)|\le1/2\). It lies strictly inside the common physical source strip.

The actual coefficient bound in [the balanced-grid linear note](finite-beta-balanced-fold-linear-step.md) is

$$
|C_m|\le1.02\,\frac{\varepsilon^m}{m},
\qquad
\varepsilon=e^{-\pi\sqrt{15}/2}<\frac1{400},
\qquad
0\le\delta\le\frac\beta4.
\tag{7}
$$

Every original regulator \(\delta_N\), \(N\ge2\), is in this range. Put
\(t=e^\pi/400<1\). On (6),

$$
|D_{\delta_N}(w_i/w_j)|
\le4\pi(1.02)\frac{t}{1-t}.
\tag{8}
$$

Consequently

$$
\boxed{
\left\|\frac{K(w)}{2\pi i}\right\|_{\infty\to\infty}
\le \kappa_*:=4(1.02)\frac{t}{1-t}<0.251.
}
\tag{9}
$$

The factor two from the row sum of the Laplacian is included in this bound. The matrix

$$
L(w)=2\pi iI+K(w)
\tag{10}
$$

is therefore invertible, with

$$
\boxed{
\|L(w)^{-1}\|_{\infty\to\infty}
\le\frac1{2\pi(1-\kappa_*)}<0.213.
}
\tag{11}
$$

The [arithmetic program](finite-beta-global-logarithmic-coefficient-map-31.py) and [saved bounds](finite-beta-global-logarithmic-coefficient-map-31.json) enclose these constants. This is an inverse only for the lift-linear system with the folded roots fixed; it is not the inverse of the full force Jacobian.

Define the exact lift map

$$
\boxed{
\mathcal R(w)
=-L(w)^{-1}\left[\frac{2\pi i}{N}T(w)+g(w)\right].
}
\tag{12}
$$

Taking the sum of its defining equation and using (4) proves

$$
\sum_i\mathcal R_i(w)=0.
\tag{13}
$$

Thus trace zero follows from the actual force rather than from a separately chosen logarithm.

## Exponential compatibility

On the annulus (6), the complete physical stationary problem is equivalent to

$$
\boxed{
w_i=\exp\bigl(2\pi i\mathcal R_i(w)\bigr),
\qquad i=1,\ldots,N.
}
\tag{14}
$$

One direction follows from (5) and uniqueness of the lift inverse. Conversely, a solution of (14) supplies the actual additive lifts
\(r_i=\mathcal R_i(w)\); they have trace zero by (13), reproduce the prescribed folded roots, and make the complete force vanish.

In particular,

$$
\prod_iw_i=1
\tag{15}
$$

is automatic at a solution. Distinct choices of integer lift are not silently identified: for fixed folded roots, at most one trace-zero lift can solve the physical force in this source band, and (12) specifies it.

The map is permutation-equivariant and depends only on pair ratios except for the exponential compatibility itself. It therefore descends to polynomial coefficients. A useful exact version uses the quotient algebra

$$
\mathcal A_P=\mathbb C[z]/(P)
$$

with its multiplication operator \(C_P\) for \(z\). Let \(R_P\) be the degree-\(<N\) interpolation polynomial with values \(\mathcal R_i(w)\). The functions and source Laplacian in (3) are defined on this quotient by their root evaluations; the symmetric sums make them independent of the ordering of those roots. Equation (14) is precisely

$$
\boxed{
\exp\bigl(2\pi iR_P(C_P)\bigr)=C_P,
\qquad
\operatorname{Tr}R_P(C_P)=0.
}
\tag{16}
$$

In the bare case \(C_m=V_m=0\), this becomes the explicit rational-exponential equation

$$
R_P(C_P)=
\frac1N\left[
(N-1)I-C_PP''(C_P)P'(C_P)^{-1}
\right].
\tag{17}
$$

The inverse \(P'(C_P)^{-1}\) exists because the roots are simple. Equations (12) and (16) extend this formulation to the complete source at the original regulator.

The uniform norm (11) uses the maximum norm of root values in \(\mathcal A_P\). It supplies no condition-number bound for conversion between root values and monomial coefficients near a large-rank microscopic configuration.

## What remains nonlinear

The full force Jacobian is not \(L(w)\), because varying \(r\) also moves the folded roots. At an actual solution let

$$
A_w=\operatorname{diag}(2\pi i w_1,\ldots,2\pi i w_N).
$$

Differentiating the identity that defines \(\mathcal R\) gives the exact relation

$$
D_rf
=L(w)\bigl[I-D_w\mathcal R\,A_w\bigr].
\tag{18}
$$

The compatibility map \(w-\exp(2\pi i\mathcal R(w))\) has derivative

$$
I-A_wD_w\mathcal R,
\tag{19}
$$

which is similar to the second factor in (18). Thus (11) removes one bounded source factor, but the entire difficult inverse is still present in (19). In particular, derivatives of \(T(w)\) retain the small pair denominators at microscopic vector contacts.

For clarity, (18) uses the natural off-trace extension of (5), with Gaussian term \(2\pi ir\); its restriction to trace-zero variations is the physical force Jacobian. The common-shift mode of that extension has eigenvalue \(2\pi i\).

The coefficient map is transcendental and can have essential singularities at the excluded discriminant. Already at \(N=2\), in the bare determinant-one chart with roots \(w,w^{-1}\), (17) gives

$$
r_1=-\frac{w^2+1}{2(w^2-1)},\qquad r_2=-r_1,
$$

and compatibility requires

$$
\boxed{
w=\exp\left[-\pi i\,\frac{w^2+1}{w^2-1}\right].
}
\tag{20}
$$

The right side has essential singularities at \(w=\pm1\). Hence the finite homogeneous polynomial complete-intersection argument for frozen cells does not directly apply to this global map. The exact reduction identifies a new analytic target; it does not supply its properness, a fixed-point degree, or an inverse on the triangular branch.

## Exclusion of the exact folded polygon

An exact regular folded \(N\)-gon has

$$
P(z)=z^N-c,\qquad c\ne0.
\tag{21}
$$

Its cotangent vector is identically zero, \(T=0\). Also \(g=0\): each nonconstant Fourier mode averages over the roots of unity, and each surviving multiple-of-\(N\) odd difference cancels exactly. The source annulus (6) is automatic because every root has the same modulus.

Equation (12) then forces \(\mathcal R=0\). Exponential compatibility would require every \(w_i=1\), contradicting the distinctness of an \(N\)-gon for \(N\ge2\). Therefore

$$
\boxed{
\text{No exact regular folded }N\text{-gon is a critical point
of the complete physical force.}
}
\tag{22}
$$

This statement allows arbitrary choices of additive integer lifts and retains all source modes. It does not exclude the microscopically deformed grids used in the matching construction.

## Log-normal moment obstruction

The bare density on the trace section is

$$
\prod_{i<j}\bigl(2\sin\pi(r_i-r_j)\bigr)^2
\exp\left(i\pi N\sum_i r_i^2\right).
\tag{23}
$$

Passing formally to \(w_i=e^{2\pi ir_i}\), and considering the usual auxiliary unconstrained log-Gaussian moment functional, gives a one-body measure proportional to

$$
w^{-N}\exp\left[-\frac{(\log w)^2}{2g_N}\right]dw,
\qquad g_N=-\frac{2\pi i}{N}.
\tag{24}
$$

This is an auxiliary logarithmic-cover Gaussian construction, not an identification of a new contour with the original compact gauge cycle. On a Gaussian steepest line in \(u=\log w\), its normalized moments have the exact form

$$
\mu_j=\exp\left[\frac{g_N}{2}(j+\kappa)^2\right],
\qquad \kappa=1-N.
\tag{25}
$$

The following calculation also works for any integer \(\kappa\).

Let \(p_N(w)=\sum_{j=0}^Nc_jw^j\), \(c_N=1\), be the degree-\(N\) monic polynomial orthogonal to \(1,w,\ldots,w^{N-1}\) for (25). Its existence and uniqueness at this parameter are not assumed: the \(N\times N\) moment matrix factors into nonzero diagonal matrices and the Vandermonde matrix in

$$
q^m,\qquad q=e^{g_N}=e^{-2\pi i/N},\qquad 0\le m<N,
$$

so it is invertible.

Define

$$
Q(z)=\sum_{j=0}^Nc_je^{g_Nj^2/2}z^j.
\tag{26}
$$

The \(N\) orthogonality equations become \(Q(q^{m+\kappa})=0\). As \(\kappa\) is an integer, these arguments are exactly the \(N\)-th roots of unity. The leading coefficient of \(Q\) is \(e^{g_NN^2/2}=(-1)^N\), giving

$$
Q(z)=(-1)^N(z^N-1),
\qquad
\boxed{p_N(w)=w^N-(-1)^N.}
\tag{27}
$$

Its bilinear squared moment norm is zero:

$$
\langle p_N,p_N\rangle
=\mu_{2N}-(-1)^N\mu_N=0.
\tag{28}
$$

Thus the degree-\(N\) polynomial itself is well-defined, but the next moment determinant and its degree-\(N\) bilinear norm vanish. More importantly for the saddle problem, its roots form exactly the polygon excluded by (22). Centering the additive trace only rotates this polygon and does not repair its force equation.

The ordinary auxiliary moment-polynomial construction therefore does not produce the desired stationary configuration at the physical root-of-unity coupling. This conclusion is exact at each \(N\), rather than a comparison of limiting densities or a failure inferred from a finite-rank numerical sample.

## Remaining target

The complete source and all additive lifts have now been retained in one explicit global map, with a uniform inverse for its lift-linear part. To correct the microscopic triangular approximation, one still needs an inverse or a nonlinear degree argument for the exponential compatibility (14), in a neighborhood that preserves the pair divisor clearance and the triangular profile. The logarithmic Gaussian moment shortcut lands on an exactly excluded configuration. Neither observation decides the physical-cycle incidence or the signed coefficient-window entropy.
