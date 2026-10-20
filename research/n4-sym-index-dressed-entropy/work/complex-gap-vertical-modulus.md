# Exclusion on the vertical complementary-modulus line

Continuation (2026-10-20): [uniform spectral growth and period transversality](complex-gap-period-transversality.md) extend this excluded line, together with the real-modulus interval, to an open target-free neighborhood. Remaining higher-target pairs are locally finite; neither a numerical width nor global exclusion is proved.

Date: 2026-10-20. The two higher-sheet target characters are excluded on the entire complex parameter curve

$$
\operatorname{Re}m=\frac12,\qquad
m=\left(\frac{1-q}{1+q}\right)^2.
$$

The proof uses the holomorphic Fredholm family from [the spectral product construction](complex-gap-real-spectral-product.md#holomorphic-determinant-family), together with the established complex eigenvalue sector. On this line the complementary modulus is the complex conjugate modulus. The resulting paired products give a strict modulus separation in the two half-planes of \(h\), without applying a real positivity theorem at complex \(m\).

The new derivation is complete within the existing canonical determinant and marking convention and awaits independent review. It excludes a genuine complex curve, not an open region in the \(q\)-plane.

## Determinant pair

Let

$$
m=\frac12+it,\qquad t\in\mathbb R,
\qquad 1-m=\overline m.
\tag{1}
$$

The canonical determinants are

$$
\Delta_m(h)=-D_{\rm r}(q,h),\qquad
C_m(h)=D_{\rm c}(q,h)
=\Delta_{1-m}(-h).
\tag{2}
$$

The last equality is the established [complementary-modulus duality](complex-gap-elliptic-duality.md#canonical-determinant-interchange). Both functions equal one at \(h=0\).

The fixed-space Fredholm representation is

$$
\Delta_m(h)=\det(I-h\widetilde K_m),
\tag{3}
$$

where \(\widetilde K_m\) is a trace-class operator on \(\mathcal H_0=L^2((0,1),dx/x)\). Its kernel relative to \(dy/y\) is

$$
\widetilde K_m(x,y)
=D_m(x)^{-1/2}J_m(\min(x,y))D_m(y)^{-1/2},
$$
$$
D_m(x)=\sqrt{1-4mx(1-x)},\qquad
J_m(x)=\int_0^x\frac{ds}{(1-s)D_m(s)}.
\tag{4}
$$

All roots are the branches continued from real \(0<m<1\). The representation is holomorphic throughout \(m\in\mathbb C\setminus[1,\infty)\), which includes (1). Complex conjugation of the kernel therefore gives

$$
\Delta_{\overline m}(z)
=\overline{\Delta_m(\overline z)},
\qquad
C_m(h)=\overline{\Delta_m(-\overline h)}.
\tag{5}
$$

No positivity or selfadjointness of \(\widetilde K_m\) is asserted for nonreal \(m\).

## Location of the nonzero spectrum

Let \(\lambda_j\ne0\) denote the nonzero eigenvalues of \(\widetilde K_m\), repeated with algebraic multiplicity. Their reciprocals \(\alpha_j=1/\lambda_j\) are the zeros of the right boundary determinant.

For \(t>0\), the [complex Sturm energy sector](complex-gap-elliptic-boundary-spectrum.md#complex-sector) gives

$$
\arg(1-m)<\arg\alpha_j<0.
$$

Since \(1-m=1/2-it\), the lower endpoint is strictly greater than \(-\pi/2\). For \(t<0\), conjugation gives

$$
0<\arg\alpha_j<\arg(1-m)<\frac\pi2.
$$

At \(t=0\), every \(\alpha_j\) is positive real. Thus in every case

$$
\boxed{\operatorname{Re}\alpha_j>0,\qquad
\operatorname{Re}\lambda_j>0.}
\tag{6}
$$

At least one such eigenvalue exists; a possible quasinilpotent part of a compact operator must not be silently ignored. The factorized kernel in (4) gives the absolutely convergent trace formula

$$
\operatorname{tr}\widetilde K_m
=\int_0^1\frac{dx}{x}
\int_0^x
\frac{ds}{(1-s)D_m(s)D_m(x)}.
\tag{7}
$$

For \(t>0\),

$$
\operatorname{Re}\bigl(1-4mx(1-x)\bigr)
=1-2x(1-x)\ge\frac12,
$$

so \(-\pi/4<\arg D_m(x)\le0\), with strict negativity in the interior. Each reciprocal product \(1/[D_m(s)D_m(x)]\) has argument in \([0,\pi/2)\), hence strictly positive real part. For \(t<0\), the same conclusion follows by conjugation, and \(t=0\) is positive real. Therefore

$$
\boxed{\operatorname{Re}\operatorname{tr}\widetilde K_m>0.}
\tag{8}
$$

Lidskii's trace formula then implies that the nonzero spectrum is nonempty. Trace-classness also gives \(\sum_j|\lambda_j|<\infty\). The trace formula and the trace-class determinant product are recalled, with algebraic multiplicities, in [Bornemann, *On the Numerical Evaluation of Fredholm Determinants*, equations (2.4), (2.5), and (3.1)](https://arxiv.org/pdf/0804.2543#page=7).

## Exact modulus separation

By (3), (5), and the trace-class product identity,

$$
\boxed{
\Delta_m(h)=\prod_j(1-h\lambda_j),\qquad
C_m(h)=\prod_j(1+h\overline{\lambda_j}).
}
\tag{9}
$$

The products converge locally uniformly in \(h\). They include all nonzero eigenvalues with algebraic multiplicity; no simple-spectrum hypothesis is needed. Any quasinilpotent part contributes no extra exponential factor to a trace-class Fredholm determinant.

For \(h=u+iv\), direct expansion gives

$$
|1-h\lambda_j|^2
-|1+h\overline{\lambda_j}|^2
=-4u\,\operatorname{Re}\lambda_j.
\tag{10}
$$

Equations (6), (8), and (10) imply the global separation

$$
\boxed{
\begin{array}{ll}
|\Delta_m(h)|<|C_m(h)|,&\operatorname{Re}h>0,\\[2pt]
|\Delta_m(h)|=|C_m(h)|,&\operatorname{Re}h=0,\\[2pt]
|\Delta_m(h)|>|C_m(h)|,&\operatorname{Re}h<0.
\end{array}}
\tag{11}
$$

For example, in the right half-plane \(C_m\) has no zero: its zeros are \(-1/\overline{\lambda_j}\), all in the left half-plane. Each factor of the quotient

$$
\frac{\Delta_m(h)}{C_m(h)}
=\prod_j\frac{1-h\lambda_j}{1+h\overline{\lambda_j}}
\tag{12}
$$

has modulus strictly below one. At least one factor exists, and the convergent product retains strict inequality. A zero of \(\Delta_m\) also satisfies the strict inequality. The left half-plane follows in the same way, or from (5). On the imaginary axis, (5) gives \(C_m(h)=\overline{\Delta_m(h)}\).

Thus (12) is a strict Schur function on the right half-plane of \(h\). This assertion concerns the paired determinant quotient on the special modulus line (1); it is not a Herglotz claim for the general two-parameter family.

## Higher-target contradiction

Either higher character \((3,1,3)\) or \((3,1,2)\) requires

$$
\Delta_m(h)^2=C_m(h)^2,\qquad
hC_m(h)^2=-\frac1{4\pi^2}.
\tag{13}
$$

The second equation makes \(h\) and \(C_m(h)\) nonzero. The first implies equality of their determinant moduli, so (11) forces

$$
\operatorname{Re}h=0.
$$

On that axis, (5) gives \(C_m(h)=\overline{\Delta_m(h)}\). Hence the first equation in (13) also gives

$$
C_m(h)^2=\overline{C_m(h)^2}\in\mathbb R.
$$

It follows that \(hC_m(h)^2\) is purely imaginary, contradicting its nonzero real value in (13).

In fact the argument proves the stronger implication

$$
\boxed{
\Delta_m(h)^2=C_m(h)^2
\quad\Longrightarrow\quad
\operatorname{Re}h=0,\qquad hC_m(h)^2\in i\mathbb R.
}
\tag{14}
$$

Consequently any prescribed nonzero real value of \(hC_m(h)^2\) is excluded under the equality of squares. The physical constant \(1/(4\pi^2)\) plays no role in this contradiction.

## Curve in the endpoint parameter

The curve inside the reference domain \(\mathcal Q=\{0<|q|<1,\ -\pi<\arg q<\pi\}\) has the explicit parametrization

$$
\boxed{
q(t)=
\frac{1-\sqrt{1/2+it}}
{1+\sqrt{1/2+it}},
\qquad t\in\mathbb R,
}
\tag{15}
$$

with the square root of positive real part. This branch ensures \(|q(t)|<1\). It never gives \(q=0\), and its only real value is

$$
q(0)=3-2\sqrt2.
$$

The sign of \(\operatorname{Im}q(t)\) is opposite to the sign of \(t\), and

$$
\lim_{t\to\pm\infty}q(t)=-1.
$$

The limiting point is a collision on the boundary and is not included. Two explicit nonreal points are

$$
q\!\left(\pm\frac{\sqrt3}{2}\right)
=\mp i(2-\sqrt3).
\tag{16}
$$

Thus (15) supplies upper and lower complex arcs through the real self-dual point, each approaching \(-1\) at its other end. Equivalently, the entire curve is

$$
\operatorname{Re}\left[\left(\frac{1-q}{1+q}\right)^2\right]
=\frac12,\qquad q\in\mathcal Q.
$$

Combining (13) with the prior first-class exclusion rules out all three physical target classes on this curve. Through the [winding connection](complex-gap-winding-connection.md) and its [three marked target classes](complex-gap-sheet-braid.md), this excludes regular straight-gap soft solutions on every lift

$$
a_n(t)=-\frac1\pi\operatorname{Log}q(t)+2in,
\qquad n\in\mathbb Z,
\tag{17}
$$

where \(\operatorname{Log}\) is principal. The sign of the integer in (17) only labels the same complete set of logarithmic lifts.

No open neighborhood of the curve is asserted. Off (1), the complementary spectrum need not be the complex conjugate spectrum, so the paired factor identity (10) is unavailable. A separate comparison or a uniform large-\(h\) estimate would be needed to thicken this exclusion into a two-dimensional region.
