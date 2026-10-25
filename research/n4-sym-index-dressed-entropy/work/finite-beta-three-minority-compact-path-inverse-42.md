# Compact-path inverse from a complete frequency certificate

Date: 2026-10-25. Batch 42. The complete frequency certificate for the normalized seven-branch norm gives a uniform acoustic-weighted inverse for every primitive eight-site branch on compact coupling paths inside the unit disk. The exact doubled sixteen-site physical symbol inherits the same bound with a factor of two. This note gives that implication and its dimensional normalization.

The inputs are the [complete frequency theorem](finite-beta-three-minority-all-frequency-bloch-42.md), [stationary-cover theorem](finite-beta-three-minority-stationary-cover-41.md), and [half-frequency certificate](finite-beta-three-minority-half-frequency-42.md). The [norm-degree argument](finite-beta-bloch-branch-norm-degree-42.md) supplies the bounded polynomial target. The exact [49-minor certificate](finite-beta-three-minority-whole-frequency-hurwitz-42.json) retains the decisive integer coefficient tables. The consequences below are analytic deductions, with no additional computation subprocess or scan. The deduction awaits separate independent review.

## Norm certificate

For a branch indexed by \(\alpha\), retain the full physical eight-dimensional symbol and write

\[
\det J_{\lambda,\alpha}(\theta)
=c^8sP_\alpha(s,\lambda),
\qquad c=\frac{4\pi^2}{64},
\qquad s=\theta(1-\theta).
\tag{1}
\]

The normalized polynomial is monic of degree seven in \(s\). Define the complete norm

\[
N(s,u)=\prod_{\alpha=1}^{7}P_\alpha(s,\lambda),
\qquad u=\lambda^2.
\tag{2}
\]

It belongs to \(\mathbb Q[s,u]\) and has total degree 49. The exact certificate uses

\[
\mathcal R(t,h)
=(1+t)^{49}(1+h)^{49}
N\!\left(\frac{t}{4(1+t)},\frac{1-h}{1+h}\right).
\tag{3}
\]

The complete frequency calculation proves that, for every \(t>0\), this polynomial has degree 49 in \(h\), positive leading coefficient, and all 49 leading Hurwitz minors strictly positive. The retained polynomial coefficient tables in \(t\) are nonnegative, with at least one positive coefficient in each table, which proves strict positivity on \(t>0\). The last minor has a simple factor \(t\); the other minors have nonzero constant terms. Thus strict positivity of all minors at \(t=0\) is not asserted.

The Hurwitz criterion then puts every \(h\)-root in the open left half-plane. The Cayley map in (3) gives

\[
N(s,u)\ne0,
\qquad 0<s<1/4,\quad |u|\le1.
\tag{4}
\]

The nonzero leading coefficient in \(h\) also excludes \(u=-1\). The endpoint \(s=1/4\) is supplied by the separate exact half-frequency certificate; it need not be obtained by passing to \(t=\infty\) in the Hurwitz table. At \(s=0\), stationary nondegeneracy supplies nonvanishing for \(|\lambda|<1\). Thus every factor in (2) is nonzero on the complete physical frequency interval and the open coupling disk. A zero on any branch would make its product zero; no branch selection or omission is used.

## Primitive compact-path bound

Let \(\mathcal K\) be any compact subset of \(\{|\lambda|<1\}\), for example the image of an actual compact coupling path lying strictly inside that disk. The stationary-cover theorem gives holomorphic roots and logarithms on each branch. Their nonzero moduli and pair separations are uniformly controlled on \(\mathcal K\). Therefore the physical symbols, including their logarithmic Bloch gauges, are continuous and bounded on \(\mathcal K\times[0,1]\).

The complete certificate and compactness give finite positive constants

\[
m_{\mathcal K}
=\min_{\alpha,\lambda\in\mathcal K,\ 0\le s\le1/4}
|P_\alpha(s,\lambda)|>0,
\qquad
L_{\mathcal K}
=\max_{\alpha,\lambda\in\mathcal K,\ 0\le\theta\le1}
\|J_{\lambda,\alpha}(\theta)\|_2<\infty.
\tag{5}
\]

The endpoint value is \(P_\alpha(0,\lambda)=8\det C_{0,\alpha}(\lambda)\), where \(C_0\) is the seven-dimensional optical block in the [kernel-aligned factorization](finite-beta-kernel-aligned-bloch-schur-42.md). Hence the minimum in (5) includes the endpoints without assuming a nonzero full determinant there.

For an eight-dimensional complex matrix, \(\|\operatorname{adj}J\|_2\le\|J\|_2^7\). Combining this with (1) proves

\[
\boxed{
\sup_{\alpha,\lambda\in\mathcal K,\ 0<\theta<1}
\theta(1-\theta)\|J_{\lambda,\alpha}(\theta)^{-1}\|_2
\le C_{\mathcal K}:=
c^{-8}\frac{L_{\mathcal K}^7}{m_{\mathcal K}}<\infty.
}
\tag{6}
\]

This retains all eight particle directions. The weight accounts for the single acoustic zero; no optical direction has been removed.

## Doubled physical period

For the exact doubled cell, let \(\Theta\) be its Bloch frequency and put \(S=\Theta(1-\Theta)\). A unitary Fourier transform on the two primitive copies gives the exact physical decomposition

\[
J_{16,\lambda,\alpha}(\Theta)
\simeq_{\mathrm{unitary}}
J_{8,\lambda,\alpha}(\Theta/2)
\oplus
J_{8,\lambda,\alpha}((\Theta+1)/2).
\tag{7}
\]

There is no extra scale factor for these physical symbols. Their two acoustic weights are

\[
s_0=\frac{\Theta(2-\Theta)}4,
\qquad
s_1=\frac{(1-\Theta)(1+\Theta)}4.
\]

Since

\[
\frac{S}{s_0}=\frac{4(1-\Theta)}{2-\Theta}\le2,
\qquad
\frac{S}{s_1}=\frac{4\Theta}{1+\Theta}\le2,
\]

equation (6) implies

\[
\boxed{
\sup_{\alpha,\lambda\in\mathcal K,\ 0<\Theta<1}
\Theta(1-\Theta)
\|J_{16,\lambda,\alpha}(\Theta)^{-1}\|_2
\le2C_{\mathcal K}.
}
\tag{8}
\]

At \(\Theta=0\), the primitive zero-frequency block has its single translation kernel and the half-frequency block is invertible. Thus the sixteen-dimensional matrix has rank fifteen. Its acoustic slope is half the primitive slope,

\[
\frac12\left(-\frac{4\pi^2}{8}\right)
=-\frac{4\pi^2}{16}.
\tag{9}
\]

The bounds do not extend to a path touching \(\lambda=1\) merely by compactness, because stationary regularity there is separate. They also do not cover an exterior path segment, give constants uniform over paths approaching the disk boundary, or supply the inverse of a varying physical array. Those remain additional steps even after the complete frequency certificate succeeds.
