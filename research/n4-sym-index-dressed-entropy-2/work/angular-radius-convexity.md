# Balanced angular radius minimizes the signed torus supremum

Date: 2026-10-28. Sixth analytic batch. Status: an exact finite-rank analyticity and symmetry argument for the original signed index. It compares torus suprema but supplies no new numerical pressure bound. The derivation awaits independent review. The unit entry was reread in full.

## Exact comparison

For \(0<r,a,b,c<1\) with \(rab<c\), define

\[
\mathcal M_N(r,a,b,c)=
\sup_{\theta\in\mathbb T^4}
\left|I_N(re^{i\theta_x},ae^{i\theta_u},
be^{i\theta_v},ce^{i\theta_p})\right|,
\qquad q=xuv/p.
\tag{1}
\]

The supremum is taken after the complete signed gauge integral. On the physical logarithmic chamber

\[
\ell_x,\ell_u,\ell_v,\ell_p<0,\qquad
\ell_x+\ell_u+\ell_v-\ell_p<0,
\tag{2}
\]

the function

\[
(\ell_x,\ell_u,\ell_v,\ell_p)\longmapsto
\log\mathcal M_N(e^{\ell_x},e^{\ell_u},e^{\ell_v},e^{\ell_p})
\tag{3}
\]

is convex. To prove this, join two log-radius vectors by a segment in (2), replace its real interpolation parameter by a complex strip variable, and evaluate \(I_N\) at the resulting fugacities. Imaginary translations only rotate phases. The analytic function is bounded on each strip boundary by the corresponding complete torus supremum. The three-lines maximum principle therefore gives the geometric-mean bound at every intermediate radius. Equivalently, with the other three radii fixed, the annular maximum principle applied to \(\log|I_N|\) proves convexity in \(\log c\) directly. This argument applies to the signed analytic integral; it never replaces that integral by the modulus of its integrand.

The single-letter function and hence the exact finite-rank index are symmetric under \(p\leftrightarrow q\). The phase map \(\theta_p\mapsto\theta_x+\theta_u+\theta_v-\theta_p\) is a bijection on the full phase torus. Consequently

\[
\mathcal M_N(r,a,b,c)=\mathcal M_N(r,a,b,rab/c).
\tag{4}
\]

Combining (3) and (4) gives

\[
\boxed{
\mathcal M_N(r,a,b,\sqrt{rab})
\le\mathcal M_N(r,a,b,c),
\qquad rab<c<1.
}
\tag{5}
\]

More generally, the supremum is nondecreasing as
\(\left|\log(c/\sqrt{rab})\right|\) increases. Thus the balanced angular radius is a minimizer. Strict convexity or uniqueness of that minimizer is not asserted.

## Physical regulator

Let \(r_N=e^{-\tau/N^2}\), with \(\tau>0\), and take \(a=b=1/4\). All radii below are in the original physical chamber. Equation (5) and the stated monotonicity give the exact finite-rank chain

\[
\boxed{
\mathcal M_N(r_N,1/4,1/4,\sqrt{r_N}/4)
\le\mathcal M_N(r_N,1/4,1/4,1/4)
\le\mathcal M_N(r_N,1/4,1/4,4/5).
}
\tag{6}
\]

The corresponding \(q\)-radius in the final expression is \(5r_N/64\). Applying \(N^{-2}\log(1+\cdot)\) preserves (6), as do both rank upper and lower limits. In particular, the proposed anisotropic torus has actual signed pressure at least that of the original equal-\(t\) torus.

The first two terms of (6) in fact have the same upper pressure and the same lower pressure. Here is a direct way to control their rank-dependent displacement. On any fixed compact angular-radius subannulus about \(1/4\), the source decomposition \(f_m=x^m+g_m\) has \(\sum_m|g_m|/m\le C\) uniformly in all phases and \(N\). Comparing the modulus of the scalar factor with its positive real scalar integral gives

\[
\log(1+\mathcal M_N)\le C'N^2+O_\tau(N\log N)
\tag{7}
\]

uniformly there. Explicitly, the regular source contributes at most \((N^2+1)\sum_m|g_m|/m\); the scalar singlet comparison costs \(O(\log N)\), and the exact positive scalar integral is \(\prod_{j=2}^N(1-r_N^j)^{-1}\), whose logarithm is \(O_\tau(N\log N)\).

The normalized function \(N^{-2}\log(1+\mathcal M_N)\) is convex in \(\log c\), since the softplus function is convex and increasing. It is bounded on that compact subannulus by (7), and its minimum is at \(\log c=\log(1/4)-\tau/(2N^2)\). A chord to a fixed nearby radius bounds its increase at \(\log c=\log(1/4)\) by \(O_\tau(N^{-2})\). This proves equality of the two limiting pressures without assuming that an \(N\)-dependent pointwise limit is already continuous.

## Activity and coefficient consequence

The [actual-nome reference](scalar-uniform-projection.md) has residual activities

\[
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\]

At the anisotropic radii in (6),

\[
|H_m|
\le\frac{2(1/4)^m+(1/16)^m+(5/64)^m}
{1-(5/64)^m}
\le\left(\frac{41}{59}\right)^m.
\tag{8}
\]

The last inequality follows from \(\sum_iw_i^m\le(\sum_iw_i)^m\) and \(1-d^m\ge(1-d)^m\). It is a useful improvement of that particular residual-activity estimate. Equations (6)–(8) show why it cannot be interpreted as a smaller actual signed pressure: the operator representation changes its difficulty while the exact supremum obeys the opposite comparison.

An anisotropic operator bound can nevertheless settle the same coefficient test. On a general torus (1), Cauchy gives

\[
s_+(\alpha)\le
\limsup_N N^{-2}\log(1+\mathcal M_N(r_N,a,b,c))
-(\log a)\alpha_2-(\log b)\alpha_3-(\log c)\alpha_4.
\tag{9}
\]

For the [sharp rational target](scalar-pressure-tolerance.md) at
\(\alpha=(1,544/3375,544/3375,0)\), the angular term vanishes. Thus an actual anisotropic signed pressure below \(27/1000\) still supplies the same strict gravitational gap. It also bounds the original equal-\(t\) torus pressure directly by (6). Neither the smaller activity in (8) nor log-convexity supplies that missing signed operator bound.
