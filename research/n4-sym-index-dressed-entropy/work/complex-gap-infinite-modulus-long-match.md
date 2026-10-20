# Long-interval match at infinite modulus

Date: 2026-10-20. The actual long-interval determinant excludes every higher-target sequence with \(m\to\infty\) and bounded \(h/m\). The short-interval calculation supplies a discrete set of possible finite limits of \(h/m\); the long determinant has a nonzero leading coefficient at every one of them, and its amplitude is too large for the target normalization.

More precisely, for every finite \(L\), there is \(M_L\) such that no principal higher target satisfies

$$
|m|\ge M_L,\qquad |h|\le L|m|.
\tag{1}
$$

Thus any higher-target sequence approaching \(m=\infty\), if one exists, must have

$$
\boxed{\frac{|h|}{|m|}\longrightarrow\infty.}
\tag{2}
$$

No assertion about that remaining scale is made here. The derivation uses the canonical differential equation and its marked paths; it awaits independent review.

## Exact coordinate and path

Use the coordinate of [the boundary Sturm construction](complex-gap-negative-modulus-boundary-spectrum.md#exact-fixed-interval-coordinate):

$$
t=\sqrt m\,\frac{1-u}{1+u},\qquad
Y'=\frac{V}{t(1-t)},\qquad
V'=\frac{hY}{t-m}.
\tag{3}
$$

The labeled poles \(D,B,C,A\) are at \(0,1,m,\infty\), respectively. Let \(f_D=(Y_D,V_D)^{\mathsf T}\) and \(f_C=(Y_C,V_C)^{\mathsf T}\) be the canonical analytic columns, normalized by

$$
f_D(0)=e_1,\qquad f_C(m)=e_2.
$$

The right determinant is

$$
R=D_{\rm r}=\det(f_C,f_D).
\tag{4}
$$

Initially, for \(0<m<1\), the columns are matched on the interval from \(0\) to \(m\). For \(\operatorname{Im}m>0\), continue this path above the pole \(t=1\). The straight segment \(t=mz\), \(0<z<1\), is one representative. It can also be deformed to a path from \(0\) along the negative real axis, followed by a path in the upper half-plane to \(m\), without crossing \(1\) or \(m\).

This permits matching at

$$
t=-T,\qquad T=|m|^{1/2}.
\tag{5}
$$

Put

$$
\mu=-m,\qquad
\Log\mu=\Log m-i\pi
\quad(\operatorname{Im}m>0).
\tag{6}
$$

The outer coordinate at the matching point is

$$
z=\frac tm=\frac T\mu,\qquad
0<\arg z<\pi,\qquad
\log z=\log T-\Log\mu.
\tag{7}
$$

The lower-half-plane formula is the coefficient conjugate of this one, with \(\Log\mu=\Log m+i\pi\). These logarithms retain the canonical right-pair marking. In particular the logarithm in the leading power below is not freely reset.

## Limiting equation

Write

$$
s=\frac1m,\qquad
\lambda=\frac hm=\nu(\nu+1).
\tag{8}
$$

Only neighborhoods of nonzero target values of \(\lambda\) are needed. Choose the representative \(\nu\) near the nonnegative integer or shifted integer specified below.

Eliminating \(Y\) from (3) gives

$$
\bigl((t-m)V'\bigr)'
=\frac{h}{t(1-t)}V.
\tag{9}
$$

The inner limiting solution, normalized at \(D\), obeys

$$
V_D^{(0)\prime\prime}
+\frac{\lambda}{t(1-t)}V_D^{(0)}=0,
\qquad
V_D^{(0)}(0)=0,\qquad
V_D^{(0)\prime}(0)=-\lambda.
$$

It is exactly

$$
V_D^{(0)}(t)
=-\lambda t\,
{}_2F_1(-\nu,\nu+1;2;t).
\tag{10}
$$

In the outer coordinate \(z=t/m\), the exact equation is

$$
\bigl((z-1)V_z\bigr)'
+\frac{\lambda}{z(z-s)}V=0.
\tag{11}
$$

The canonical \(C\)-solution has \(V_C(1)=1\) and is analytic there. At \(s=0\), the normalized solution is

$$
\begin{aligned}
V_C^{(0)}(z)
&={}_2F_1(-\nu,\nu+1;1;1-1/z)\\
&=z^{-\nu}\,
{}_2F_1(-\nu,-\nu;1;1-z).
\end{aligned}
\tag{12}
$$

It satisfies \(V_C^{(0)}(1)=1\) and \(V_C^{(0)\prime}(1)=-\lambda\), as required by (11). The last equality is [Pfaff's transformation](https://dlmf.nist.gov/15.8.E1), with the branch fixed by (7).

Define

$$
a(\nu)=\frac{\Gamma(2\nu+1)}{\Gamma(\nu+1)^2}.
\tag{13}
$$

For the inner solution, the same transformation gives

$$
V_D^{(0)}(-T)
=\lambda T(1+T)^\nu
{}_2F_1\left(-\nu,1-\nu;2;
1-\frac1{1+T}\right).
\tag{14}
$$

[Gauss's value at one](https://dlmf.nist.gov/15.4.E20) gives the hypergeometric coefficients \(a(\nu)\) in (12) and \(a(\nu)/(\nu+1)\) in (14).

Fix a compact set \(U\) in

$$
\operatorname{Re}\nu>-\frac18,\qquad
\nu\ne0,
\tag{15}
$$

small enough to cover a required nonzero target value and its nearby continuation. Uniformly for \(\nu\in U\),

$$
T^{-\nu-1}
\begin{pmatrix}
V_D^{(0)}(-T)\\
tV_D^{(0)\prime}(-T)
\end{pmatrix}
=
\nu a(\nu)
\begin{pmatrix}1\\ \nu+1\end{pmatrix}
+O_U(T^{-1/2}),
\tag{16}
$$

and, for \(0\le\arg z\le\pi\),

$$
z^\nu
\begin{pmatrix}
V_C^{(0)}(z)\\
zV_C^{(0)\prime}(z)
\end{pmatrix}
=
a(\nu)
\begin{pmatrix}1\\-\nu\end{pmatrix}
+O_U(|z|^{1/2}).
\tag{17}
$$

The deliberately weakened exponent \(1/2\) makes these estimates uniform at integer \(\nu\). The two local exponents in the transformed hypergeometric equations differ by \(2\nu+1\), whose real part exceeds \(3/4\) on \(U\). Analytic correction terms and any subdominant resonant term \(z^{2\nu+1}\log z\) are therefore \(O_U(|z|^{1/2})\), also after the logarithmic derivative. One can obtain the same estimate by diagonalizing the limiting Euler matrix and using its strictly positive real gap. At an exact nonnegative integer, the transformed hypergeometric functions are polynomials, so no leading logarithm occurs.

## Error for the actual differential equation

Here the approximation is made on the actual marked path. It is not an interchange of formal confluent limits.

For the inner comparison, take \(t=-x\), \(1\le x\le T\), and use

$$
\mathcal V=(V,tV')^{\mathsf T}.
$$

As a function of \(\log x\), its exact system has the form

$$
\frac{d\mathcal V}{d\log x}
=\left[
\begin{pmatrix}0&1\\\lambda&1\end{pmatrix}
+E_0(x)+E_m(x)
\right]\mathcal V,
$$
$$
\|E_0(x)\|\le\frac{C_U}{x},
\qquad
\|E_m(x)\|\le C_U\frac{x}{|m|}.
\tag{18}
$$

The first error is the one already present in the limiting equation (10); the second is the difference between (9) and (10). These bounds follow directly from the coefficients, using \(|t-m|\ge |m|-T\). The endpoint solution and its derivative differ by \(O_U(|m|^{-1})\) at \(t=-1\), by the regular endpoint Volterra equation.

The constant matrix in (18) has eigenvalues \(\nu+1\) and \(-\nu\), with uniformly separated eigenvectors on \(U\). Factoring out \(x^{\nu+1}\), its forward semigroup is bounded, while the other mode decays with real exponent \(2\operatorname{Re}\nu+1>3/4\). The \(E_0\)-integral is uniformly bounded. Variation of constants and Gronwall therefore give

$$
\left\|
x^{-\nu-1}
\bigl(\mathcal V_D-\mathcal V_D^{(0)}\bigr)(-x)
\right\|
\le C_U\frac{x}{|m|}
\qquad(1\le x\le T).
\tag{19}
$$

Indeed, the normalized perturbing integral is bounded by

$$
\frac{C_U}{|m|}\int_1^x u\,d\log u
\le C_U\frac{x}{|m|}.
$$

For the outer comparison, start at a fixed small radius \(r_0>0\) and continue the normalized analytic \(C\)-solution from \(z=1\) through the upper half-plane. On the compact part of this path, the exact and limiting solutions differ by \(O_U(|s|)\), uniformly over the angular arc \(0\le\arg z\le\pi\). The extra pole \(z=s\) lies in the lower half-plane when \(m\) lies in the upper half-plane.

On the inward radial segment \(z=re^{i\alpha}\), \(T/|m|\le r\le r_0\), the exact and limiting Euler matrices differ by

$$
\|E_s(z)\|\le C_U\frac{|s|}{|z|}.
\tag{20}
$$

The limiting matrix differs by \(O_U(|z|)\) from the constant Euler matrix with exponents \(-\nu,\nu+1\). After factoring out \(z^{-\nu}\), the inward semigroup is bounded and its other mode again decays with real exponent \(2\operatorname{Re}\nu+1\). The same normalized variation-of-constants estimate gives

$$
\left\|
z^\nu
\begin{pmatrix}
V_C-V_C^{(0)}\\
z(V_{C,z}-V_{C,z}^{(0)})
\end{pmatrix}
\right\|
\le C_U\frac{|s|}{|z|}.
\tag{21}
$$

The relevant integral is

$$
C_U|s|\int_{|z|}^{r_0}\frac{dr}{r^2}
\le C_U\frac{|s|}{|z|}.
$$

For \(|z|\ge T/|m|\), one has \(|s|/|z|\le1/T\), so this comparison does not approach the moving pole. The constants in (18)–(21) are uniform as \(m\) approaches either upper slit lip. Lower-half-plane continuation is obtained by conjugation.

At the matching point (5), (16)–(21) give the actual normalized vectors

$$
\mathcal V_D(-T)
=T^{\nu+1}
\left[
\nu a(\nu)
\begin{pmatrix}1\\\nu+1\end{pmatrix}
+O_U(|m|^{-1/4})
\right],
\tag{22}
$$

$$
\mathcal V_C(-T)
=\left(\frac T\mu\right)^{-\nu}
\left[
a(\nu)
\begin{pmatrix}1\\-\nu\end{pmatrix}
+O_U(|m|^{-1/4})
\right].
\tag{23}
$$

Here \(tV_t=zV_z\). The errors \(T/|m|\) and \(1/T\) are \(O(|m|^{-1/2})\); the retained \(O(|m|^{-1/4})\) comes from the uniform leading Frobenius estimates. No resolved second-wave expansion is needed.

## Canonical determinant

Reconstruction from (3) gives the exact formula

$$
R
=\frac{t-m}{h}
\left(V_C'V_D-V_D'V_C\right).
\tag{24}
$$

At \(t=-T\), insert (22)–(23), use \(h=\lambda m=-\lambda\mu\), and note that

$$
\frac{t-m}{h}
=-\frac1\lambda\left(1-\frac T\mu\right).
$$

The leading Wronskian factor is

$$
\nu(2\nu+1)a(\nu)^2\mu^\nu.
$$

Consequently

$$
\boxed{
R(m,\lambda m)
=A(\nu)\,\mu^\nu
\left[1+O_U(|m|^{-1/4})\right],
}
\tag{25}
$$

where

$$
\boxed{
A(\nu)=
-\frac{2\nu+1}{\nu+1}
\frac{\Gamma(2\nu+1)^2}{\Gamma(\nu+1)^4}.
}
\tag{26}
$$

This coefficient is finite and nonzero on \(U\). Formula (25) uses the moving \(\nu\) determined by \(h/m=\nu(\nu+1)\). Replacing it by a limiting value without controlling \((\nu-\nu_*)\log m\) would not be justified.

At a nonnegative integer,

$$
A(n)=
-\frac{2n+1}{n+1}
\binom{2n}{n}^{\!2}\ne0.
\tag{27}
$$

Thus the integer collision channels do not remove the dominant long-interval coefficient. The same nonvanishing holds at \(n\pm i\gamma\).

## Target exclusion

The [exact short-interval reduction](complex-gap-infinite-modulus-natural-scale.md) shows that any higher-target sequence with bounded \(\lambda=h/m\) has, after taking a subsequence, one of the nonzero limits

$$
\lambda_*=n(n+1),\quad n\ge1,
$$
$$
\lambda_*=n(n+1)-\gamma^2
\pm i(2n+1)\gamma,\quad n\ge0,
\qquad
\gamma=\frac{\operatorname{arsinh}(1/2)}{\pi}.
\tag{28}
$$

The zero short-interval branch is exactly \(h=0\), which is incompatible with the target. Every root in (28) is simple in the short-interval condition, so the necessary branch is holomorphic in \(s=1/m\) and obeys

$$
\lambda(s)=\lambda_*+O(s),\qquad
\nu(s)=\nu_*+O(s),
\tag{29}
$$

where

$$
\nu_*=n\ge1
\quad\hbox{or}\quad
\nu_*=n\pm i\gamma,\quad n\ge0.
$$

In particular,

$$
\mu^{\nu(s)}
=\mu^{\nu_*}
\left[1+O\!\left(\frac{\log|m|}{|m|}\right)\right].
$$

Formula (25) therefore yields

$$
R=A(\nu_*)\mu^{\nu_*}
\left[1+O(|m|^{-1/4})\right].
\tag{30}
$$

The argument of \(\mu\) stays in an interval of length \(\pi\) on either marking. Since \(\operatorname{Re}\nu_*=n\ge0\), there are positive constants, depending on the selected branch, such that

$$
|hR^2|
\ge c\,|m|^{2n+1}
\longrightarrow\infty.
\tag{31}
$$

Both higher targets require the canonical equations

$$
R^2=C^2,\qquad
hC^2=-\kappa,\qquad
\kappa=\frac1{4\pi^2}.
$$

They therefore require \(hR^2=-\kappa\), contradicting (31). The use of the long right determinant is sufficient because equality of the two squares is part of the target; no off-target identification of \(R\) and \(C\) is asserted.

If (1) failed for some finite \(L\), a target sequence with \(|m|\to\infty\), \(|h/m|\le L\) would have a convergent subsequence of \(\lambda\). The short-interval reduction and (28)–(31) give a contradiction. This proves (1)–(2), including approaches arbitrarily close to either slit lip.
