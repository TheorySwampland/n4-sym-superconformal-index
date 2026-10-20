# Spectral product excludes the higher target at real q

Date: 2026-10-20. For every real \(0<q<1\), the two higher-sheet target characters \((3,1,3)\) and \((3,1,2)\) are impossible for the soft four-cusp connection, including at nonreal \(h\). The proof identifies the canonically normalized right determinant with a trace-class Fredholm determinant, uses complementary-modulus duality for the central determinant, and combines a modulus comparison with a small phase bound. It does not search for zeros or assume that an individual marked target is preserved by complex conjugation.

The positive Sturm spectrum and its strict monotonicity are inputs from [the elliptic boundary problem](complex-gap-elliptic-boundary-spectrum.md). The exact exchange of the two canonically normalized determinants is the input from [elliptic duality](complex-gap-elliptic-duality.md). The Fredholm normalization and the nonreal-parameter exclusion below are new derivations. The combined conclusion awaits independent review.

## Statement

Put

$$
m=\left(\frac{1-q}{1+q}\right)^2\in(0,1),\qquad
\kappa=\frac1{4\pi^2},
$$
$$
\Delta_m(h)=-D_{\rm r}(q,h),\qquad
C_m(h)=D_{\rm c}(q,h).
\tag{1}
$$

Thus \(\Delta_m(0)=C_m(0)=1\). Either higher target necessarily satisfies

$$
\boxed{\Delta_m(h)^2=C_m(h)^2,\qquad
hC_m(h)^2=-\kappa.}
\tag{2}
$$

These are exactly \(x=3,y=1\), because

$$
x=2-4\pi^2hD_{\rm r}^2,\qquad
y=2+4\pi^2hD_{\rm c}^2.
$$

**Theorem.** For every \(m\in(0,1)\), equations (2) have no solution with \(\operatorname{Im}h\ne0\).

For real \(h\), the established [real marking identity](complex-gap-real-marking.md#stronger-restriction-on-the-real-slice) gives \(x\ge10/3\) whenever \(y=1\), so (2) has no real solution either. Therefore neither higher-sheet character is attained at any \(h\) when \(0<q<1\). Combining this with the existing exclusion of \((2,1,3)\) excludes all three physical target classes at real positive \(q\).

The new theorem addresses the nonreal values left open by the real marking identity. It does not replace that identity with an unmarked reality argument.

## Canonical characteristic function

Use the fixed interval of the elliptic boundary problem:

$$
D_m(x)=\sqrt{1-4mx(1-x)},\qquad
p_m(x)=(1-x)D_m(x),\qquad
w_m(x)=\frac1{xD_m(x)}.
\tag{3}
$$

For \(m\in(0,1)\), all three functions are positive on the open interval. The first component of the normalized analytic column at the left endpoint, in the \(h\)-gauge, is \(-z(x;h)\), where

$$
-(p_mz')'=h w_mz,\qquad
z(0;h)=0,\qquad p_m(0)z'(0;h)=1.
\tag{4}
$$

The second component of that column is \(p_mz'\). The normalized analytic column at the right endpoint tends to \(e_1\). The logarithmic Frobenius form there therefore gives

$$
\boxed{\Delta_m(h)=\lim_{x\to1^-}p_m(x)z'(x;h).}
\tag{5}
$$

For clarity about this normalization, the first component of the left column can grow logarithmically at \(x=1\), while the second component has a finite limit. The second component of the right analytic column is \(O(1-x)\), so its product with that logarithm vanishes. Thus the determinant tends to minus the left column's second component, exactly as required by (1).

Set

$$
J_m(x)=\int_0^x\frac{ds}{p_m(s)}.
\tag{6}
$$

Integrating (4) gives

$$
z(x;h)=J_m(x)
-h\int_0^x\bigl[J_m(x)-J_m(t)\bigr]w_m(t)z(t;h)\,dt,
\tag{7}
$$
$$
\Delta_m(h)=1-h\int_0^1w_m(t)z(t;h)\,dt.
\tag{8}
$$

The endpoint integrals converge. Near zero, \(J_m(x)=O(x)\) and \(w_m(x)=O(x^{-1})\). Near one, \(J_m(x)=O(1+|\log(1-x)|)\) and \(w_m(x)=O(1)\). The same local bounds hold for \(z\) at every fixed \(h\).

## Exact Fredholm normalization

On \(\mathcal H_m=L^2((0,1),w_m(x)\,dx)\), define

$$
(K_mf)(x)=\int_0^1J_m(\min(x,t))f(t)w_m(t)\,dt.
\tag{9}
$$

This is the inverse of the positive Sturm operator with left condition \(f(0)=0\) and right condition \(p_mf'\to0\). Indeed,

$$
p_m(x)(K_mf)'(x)=\int_x^1w_m(t)f(t)\,dt,
$$

which verifies the differential equation and both endpoint conditions.

The operator is positive and trace class. One explicit factorization is \(K_m=T_m^*T_m\), with

$$
(T_mf)(s)=\int_s^1f(t)w_m(t)\,dt,
\qquad
T_m:\mathcal H_m\longrightarrow L^2((0,1),ds/p_m(s)).
$$

Its Hilbert–Schmidt norm is finite:

$$
\|T_m\|_{\rm HS}^2
=\int_0^1\frac{ds}{p_m(s)}\int_s^1w_m(t)\,dt
=\int_0^1J_m(t)w_m(t)\,dt<\infty.
\tag{10}
$$

Consequently \(\operatorname{tr}K_m\) equals the last integral.

There is an exact identity with the normalized function (5):

$$
\boxed{\Delta_m(h)=\det(I-hK_m).}
\tag{11}
$$

To prove it, iteratively substitute (7) into (8). The coefficient of \((-h)^n\), for \(n\ge1\), is

$$
a_n=
\int_{0<t_1<\cdots<t_n<1}
J_m(t_1)
\prod_{j=2}^n\bigl[J_m(t_j)-J_m(t_{j-1})\bigr]
\prod_{j=1}^nw_m(t_j)\,dt_j.
\tag{12}
$$

On this ordered simplex,

$$
\det\!\left[J_m(\min(t_i,t_j))\right]_{i,j=1}^n
=J_m(t_1)\prod_{j=2}^n
\bigl[J_m(t_j)-J_m(t_{j-1})\bigr].
\tag{13}
$$

This follows by factoring the matrix as a lower triangular matrix of ones, the diagonal matrix of successive increments of \(J_m\), and the transpose of the first matrix. Equations (12)–(13) are exactly the Fredholm determinant series; the \(n!\) ordered simplices cancel its \(1/n!\).

All interchanges are justified by positivity of the kernel minors and the bound

$$
0\le a_n\le\frac{(\operatorname{tr}K_m)^n}{n!}.
\tag{14}
$$

For example, the upper bound follows from the determinant bound by the product of diagonal entries and then integration over the cube. The same majorant proves convergence of the integrated Volterra series in (8), locally uniformly for complex \(h\). Thus (11) includes the canonical normalization and leaves no undetermined exponential factor. The equivalence of the trace-class eigenvalue product and Fredholm series is the standard determinant identity recalled in [Bornemann, *On the Numerical Evaluation of Fredholm Determinants*, §3](https://arxiv.org/pdf/0804.2543#page=9).

## Product and growth

Let \(\Lambda_n(m)\), \(n\ge1\), be the increasing positive simple eigenvalues of the real Sturm problem. Its established bounds and monotonicity are

$$
(1-m)n^2<\Lambda_n(m)<n^2,\qquad
\Lambda_n'(m)<0,
\qquad 0<m<1.
\tag{15}
$$

The eigenvalues of \(K_m\) are \(1/\Lambda_n(m)\). Therefore (11) gives the exact, locally uniformly convergent product

$$
\boxed{\Delta_m(h)
=\prod_{n=1}^{\infty}\left(1-\frac{h}{\Lambda_n(m)}\right).}
\tag{16}
$$

In particular every zero is positive real and simple. The function has genus zero and order exactly \(1/2\). For \(R>0\), (15) gives

$$
\frac{\sinh(\pi\sqrt R)}{\pi\sqrt R}
<\Delta_m(-R)
\le \max_{|h|=R}|\Delta_m(h)|
\le
\frac{\sinh\!\left(\pi\sqrt{R/(1-m)}\right)}
{\pi\sqrt{R/(1-m)}}.
\tag{17}
$$

The comparison products use the [sine product, DLMF 4.22.1](https://dlmf.nist.gov/4.22.E1), evaluated at an imaginary argument. The upper and lower growth rates in (17) establish the exact order without a separate asymptotic theorem for the singular Sturm problem.

Complementary-modulus duality gives \(m^\vee=1-m\) and

$$
C_m(h)=\Delta_{1-m}(-h).
$$

Put

$$
\alpha_n=\Lambda_n(m),\qquad
\beta_n=\Lambda_n(1-m).
$$

The two canonically normalized products are consequently

$$
\boxed{
\Delta_m(h)=\prod_{n\ge1}\left(1-\frac h{\alpha_n}\right),
\qquad
C_m(h)=\prod_{n\ge1}\left(1+\frac h{\beta_n}\right).
}
\tag{18}
$$

The central determinant has only negative real simple zeros and also has order \(1/2\). The useful bounds are

$$
\alpha_n>(1-m)n^2,\qquad
\beta_n>mn^2,
\tag{19}
$$
$$
\begin{cases}
\alpha_n<\beta_n,&m>1/2,\\
\alpha_n=\beta_n,&m=1/2,\\
\alpha_n>\beta_n,&m<1/2.
\end{cases}
\tag{20}
$$

The direction of (20) follows from the strict decrease of \(\Lambda_n\) in its argument; both spectra use the same index \(n\).

## Modulus localization

Assume (2), with \(h=u+iv\), \(v>0\), and \(r=|h|\). Neither determinant vanishes, and

$$
|\Delta_m(h)|=|C_m(h)|.
\tag{21}
$$

For arbitrary positive \(\alpha,\beta\), an elementary identity is

$$
\left|1-\frac h\alpha\right|^2
-\left|1+\frac h\beta\right|^2
=
\left(\frac1\alpha+\frac1\beta\right)
\left[
r^2\left(\frac1\alpha-\frac1\beta\right)-2u
\right].
\tag{22}
$$

If \(m>1/2\) and \(u\le0\), (20) makes every difference in (22) strictly positive for \((\alpha,\beta)=(\alpha_n,\beta_n)\). The convergent product (18) would give \(|\Delta_m|>|C_m|\), contradicting (21). If \(m<1/2\) and \(u\ge0\), every difference is strictly negative, giving the opposite contradiction. At \(m=1/2\), every difference has the sign of \(-u\).

Thus a hypothetical nonreal solution in the upper half-plane must obey

$$
\boxed{
\begin{cases}
u>0,&m>1/2,\\
u=0,&m=1/2,\\
u<0,&m<1/2.
\end{cases}}
\tag{23}
$$

No claim is made that (23) suffices for the determinant equality.

## Small phase contradiction

First suppose \(m\ge1/2\). Equation (23) gives \(u\ge0\). Every factor of \(C_m(h)\) then has modulus strictly larger than one, so

$$
|C_m(h)|>1,\qquad
r=\frac{\kappa}{|C_m(h)|^2}<\kappa.
\tag{24}
$$

Use the continuous argument of its product, normalized to zero at \(h=0\). Since each factor has positive real part,

$$
0<\arg C_m(h)
=\sum_{n\ge1}\arctan\frac{v}{\beta_n+u}
<v\sum_{n\ge1}\frac1{\beta_n}
<\frac{r\pi^2}{6m}
<\frac1{24m}
\le\frac1{12}.
\tag{25}
$$

The series converges absolutely. The strict spectral bound (19) and \(r<\kappa=1/(4\pi^2)\) account for the strict inequalities. Also \(0<\arg h\le\pi/2\). Therefore the displayed arguments themselves, before any reduction modulo \(2\pi\), satisfy

$$
0<\arg h+2\arg C_m(h)
<\frac\pi2+\frac16<\pi.
\tag{26}
$$

This is incompatible with \(hC_m(h)^2=-\kappa\).

Now suppose \(m<1/2\). Then \(u<0\). Every factor of \(\Delta_m(h)\) has modulus strictly larger than one, and (2) also gives \(h\Delta_m(h)^2=-\kappa\). Hence

$$
|\Delta_m(h)|>1,\qquad r<\kappa.
\tag{27}
$$

Its continuous argument satisfies

$$
-\frac1{12}
<
-\frac1{24(1-m)}
<
-v\sum_{n\ge1}\frac1{\alpha_n}
<
\arg\Delta_m(h)
=-\sum_{n\ge1}\arctan\frac{v}{\alpha_n-u}
<0.
\tag{28}
$$

Here the reciprocal-spectrum bound is
\(\sum_n\alpha_n^{-1}<\pi^2/[6(1-m)]\), and \(r<\kappa\) again supplies the numerical constant. Because \(\pi/2<\arg h<\pi\),

$$
0<\frac\pi2-\frac16
<\arg h+2\arg\Delta_m(h)<\pi.
\tag{29}
$$

This contradicts \(h\Delta_m(h)^2=-\kappa\).

The two cases exhaust \(m\in(0,1)\). Both products have real coefficients, so conjugation carries any lower-half-plane solution of (2) to an upper-half-plane solution. This proves the theorem for every nonreal \(h\).

The proof uses more than the sign of a logarithmic derivative. Individually,

$$
\frac{\Delta_m'}{\Delta_m}
=\sum_{n\ge1}\frac1{h-\alpha_n},
\qquad
\frac{C_m'}{C_m}
=\sum_{n\ge1}\frac1{h+\beta_n}
$$

have negative imaginary part in the upper half-plane. Their difference, the logarithmic derivative of \(\Delta_m/C_m\), need not have a definite sign. The contradiction instead combines termwise spectral ordering, the exact modulus in the central condition, and the small continuous arguments (25), (28).

## Holomorphic determinant family

The Fredholm identity also has a useful complex continuation, without a positivity assertion. Let

$$
\Omega=\mathbb C\setminus[1,\infty),
$$

and take the principal \(D_m(x)=\sqrt{1-4mx(1-x)}\). On every compact subset of \(\Omega\), the functions \(D_m\), \(D_m^{-1}\), and their chosen square roots are uniformly bounded for \(0\le x\le1\). Set

$$
\mathcal H_0=L^2((0,1),dx/x),\qquad
\mathcal H_1=L^2((0,1),ds/(1-s)).
$$

Define the two holomorphic Hilbert–Schmidt operator families

$$
(\mathcal T_mf)(s)
=D_m(s)^{-1/2}
\int_s^1D_m(x)^{-1/2}f(x)\frac{dx}{x},
$$
$$
(\mathcal U_mg)(x)
=D_m(x)^{-1/2}
\int_0^xD_m(s)^{-1/2}g(s)\frac{ds}{1-s}.
\tag{30}
$$

Their unweighted triangular kernel has squared Hilbert–Schmidt norm

$$
\int_0^1\frac{ds}{1-s}\int_s^1\frac{dx}{x}
=\int_0^1\frac{-\log s}{1-s}\,ds
=\frac{\pi^2}{6}.
\tag{31}
$$

Multiplication by the bounded \(D_m^{-1/2}\) factors proves local uniform Hilbert–Schmidt bounds and holomorphy in that norm. Thus

$$
\widetilde K_m=\mathcal U_m\mathcal T_m
$$

is a holomorphic trace-class family on the fixed space \(\mathcal H_0\), with kernel relative to \(dt/t\)

$$
\widetilde K_m(x,t)
=D_m(x)^{-1/2}J_m(\min(x,t))D_m(t)^{-1/2}.
\tag{32}
$$

For real \(m\), this is unitarily equivalent to \(K_m\). For complex \(m\), the same Volterra expansion and kernel-minor identity prove

$$
\boxed{\Delta_m(h)=\det(I-h\widetilde K_m),\qquad m\in\Omega.}
\tag{33}
$$

Equivalently, both sides are holomorphic continuations of (11); the scalar endpoint equation and its normalization are holomorphic on the same domain. The determinant is jointly holomorphic in \(m\) and \(h\), and entire in \(h\).

Both factors needed for the duality,

$$
\Delta_m(h),\qquad \Delta_{1-m}(-h),
$$

therefore form holomorphic determinant families on

$$
\mathbb C\setminus\bigl((-\infty,0]\cup[1,\infty)\bigr).
\tag{34}
$$

This continuation does not retain the positive real spectra, their termwise ordering, or the modulus argument (22)–(23). The theorem proved above is restricted to real \(m\in(0,1)\), equivalently real \(0<q<1\).

## Consequence for the gap

For \(a\) with \(\operatorname{Re}a>0\), real positive \(q=e^{-\pi a}\) means

$$
\operatorname{Im}a\in2\mathbb Z.
$$

The [winding construction](complex-gap-winding-connection.md) and [three target classes](complex-gap-sheet-braid.md) make the corresponding monodromy targets necessary for a regular straight-gap soft solution. Since the class \(n\equiv0\pmod3\) was already excluded and the two remaining classes are now excluded at real \(q\), no such solution exists anywhere on these even-imaginary horizontal lines.

This adds the real-\(q\) part of the two remaining marking classes. It does not exclude all complex-\(q\) points in those classes, prove a uniform open zero-free neighborhood of the real interval, or settle contours outside the regular straight-gap construction.
