# Sharp positive trace bound for the annular radius

Date: 2026-10-25. Batch 46, baseline `91b79cd`. A nonnegative matrix of dimension \(D\) and spectral radius \(r<1\) obeys

\[
\operatorname{Tr}\bigl(M(I-M)^{-1}\bigr)
\ge\frac{D r^D}{1-r^D}.
\tag{1}
\]

The bound is sharp for a weighted directed cycle. Applied to the actual positive stationary cell, it strengthens the separating annulus to

\[
\frac{a}{b}\le
\left(\frac{\varepsilon}{nk+\varepsilon}\right)^{1/(nk)},
\qquad \varepsilon=\frac{nk\delta}{2}.
\tag{2}
\]

It also gives a spectral-radius bound for the positive feedback matrix of the signed Sylvester multiplication map. Neither matrix is the optical Bloch feedback matrix, so no optical M-matrix or actual-path clearance theorem is inferred here.

The [entry](../ENTRY.md) was reread in full. Inputs are the [positive harmonic budget and annulus](finite-beta-positive-escape-annulus-45.md), [positive signed multiplication map](finite-beta-positive-sylvester-matrix-45.md), and [real positive-cell existence theorem](finite-beta-positive-cell-degree-continuation-45.md). This is a new analytic calculation, with no computation or previous-certificate rerun.

## A finite-state return argument

First let \(P\) be an irreducible stochastic matrix of size \(d\), with stationary probability \(\pi\), and let \(0<r<1\). For the first return time \(T_i\ge1\) to state \(i\), the renewal decomposition gives

\[
\sum_{m=0}^{\infty}r^m(P^m)_{ii}
=\frac1{1-\mathbb E_i[r^{T_i}]}.
\tag{3}
\]

To see the mean return time directly, let \(v_j\) be the expected number of visits to \(j\) from time zero through the step immediately before the return to \(i\). Finite irreducibility gives finite expected return time. Since the excursion starts and ends at \(i\), its expected incoming and outgoing occupation counts agree, so \(vP=v\). Also \(v_i=1\). Normalizing by \(\sum_jv_j=\mathbb E_iT_i\) gives \(\pi\), hence

\[
\mathbb E_iT_i=\frac1{\pi_i}.
\tag{4}
\]

The function \(t\mapsto r^t\) is convex. Jensen's inequality and (3) therefore imply

\[
\sum_{m=0}^{\infty}r^m(P^m)_{ii}
\ge\frac1{1-r^{1/\pi_i}}.
\tag{5}
\]

For \(a=-\log r>0\), the function
\(f(x)=(1-e^{-a/x})^{-1}\), \(x>0\), is convex. In fact

\[
f''(x)=
\frac{a e^{-a/x}}
{x^4(1-e^{-a/x})^3}
\left[a(1+e^{-a/x})-2x(1-e^{-a/x})\right]\ge0.
\tag{6}
\]

The last sign follows from \(u\coth u\ge1\), or equivalently \(\tanh u\le u\), for \(u>0\). Applying Jensen once more to \(\sum_i\pi_i=1\) yields

\[
\operatorname{Tr}(I-rP)^{-1}
\ge\sum_i\frac1{1-r^{1/\pi_i}}
\ge\frac d{1-r^d}.
\tag{7}
\]

No aperiodicity assumption is needed. A deterministic directed \(d\)-cycle has uniform stationary probability and deterministic return time \(d\), and gives equality throughout.

## Nonnegative matrix theorem

Let \(M\ge0\) have size \(D\) and spectral radius \(0<r<1\). Choose an irreducible diagonal block of size \(d\le D\) with spectral radius \(r\). A positive right Perron vector conjugates this block to \(rP\), where \(P\) is stochastic. Every other diagonal block contributes nonnegative traces of powers. Consequently (7) gives

\[
\begin{aligned}
\operatorname{Tr}\bigl(M(I-M)^{-1}\bigr)
&=\sum_{m\ge1}\operatorname{Tr}M^m\\
&\ge\frac{d r^d}{1-r^d}
\ge\frac{D r^D}{1-r^D}.
\end{aligned}
\tag{8}
\]

For the final inequality, \(x/(e^{ax}-1)\) decreases for \(x>0\), as follows by differentiation and \(1-e^{-y}\le y\). The case \(r=0\) is immediate. This proves (1), including reducible and periodic matrices.

If the left side is \(\varepsilon\), then

\[
\boxed{
r^D\le\frac{\varepsilon}{D+\varepsilon},
\qquad
1-r\ge1-\exp\left[-\frac1D
\log\left(1+\frac D\varepsilon\right)\right].
}
\tag{9}
\]

For \(D\to\infty\) and a fixed positive \(\varepsilon\), the lower bound on \(1-r\) is asymptotic to \(\log(D/\varepsilon)/D\). This asymptotic statement does not replace the exact inequality when \(\varepsilon\) also varies.

## Actual positive cell

For a separated positive stationary cell, take the nonnegative companion tensor

\[
M=C_A\otimes C_{\widetilde B},
\qquad D=nk,
\qquad r=\frac ab,
\]

from the annulus theorem. Its exact budget is

\[
\operatorname{Tr}\bigl(M(I-M)^{-1}\bigr)
=\sum_{m\ge1}u_mv_m=\frac{nk\delta}{2}.
\tag{10}
\]

Equation (9) consequently simplifies to

\[
\boxed{
\left(\frac ab\right)^{nk}
\le\frac{\delta}{2+\delta},
\qquad
1-\frac ab\ge
1-\left(\frac{\delta}{2+\delta}\right)^{1/(nk)}.
}
\tag{11}
\]

At \(\delta=t/l^2\), \(l=n+k\), this is

\[
\boxed{
1-\frac ab\ge
1-\exp\left[-\frac1{nk}\log\left(1+\frac{2l^2}{t}\right)\right].
}
\tag{12}
\]

Thus for \(t\) in a fixed positive bounded interval and \(nk\) comparable to \(l^2\), the guaranteed gap is of order \(\log l/(nk)\). Formula (12) itself is uniform in the color fraction and remains valid at the catalog ends. Coprime ideal polygons give the extremal directed-cycle harmonic pattern, explaining why the exponent \(nk\) cannot be removed from a trace-only argument.

All earlier Cauchy and harmonic-tail estimates remain valid with the stronger positive gap (12), subject to retaining any auxiliary restriction used in their choice of contour radius. For example, the Cauchy estimate in the annulus note used a contour satisfying \(c^{n-1}\ge e^{-1}\); substituting a larger gap without rechoosing that contour would not preserve that specific constant automatically.

## Signed multiplication feedback

There is a determinant version of (1). For any nonnegative matrix \(Q\) of size \(d\) with \(\rho(Q)=q<1\), apply (1) to \(sQ\) and integrate with measure \(ds/s\) over \(0<s<1\). The trace logarithm gives

\[
\begin{aligned}
-\log\det(I-Q)
&=\int_0^1\frac1s
\operatorname{Tr}\bigl(sQ(I-sQ)^{-1}\bigr)\,ds\\
&\ge\int_0^1\frac{d s^{d-1}q^d}{1-s^dq^d}\,ds
=-\log(1-q^d).
\end{aligned}
\tag{13}
\]

In particular

\[
\det(I-Q)\le1-q^d.
\tag{14}
\]

For the actual signed Sylvester map \(KS=I-Q\), its size is \(l\), its matrix \(Q\) is nonnegative, and its determinant is the positive cross-resultant. The budget estimate \(\det(I-Q)\ge e^{-\varepsilon}\) therefore implies

\[
\boxed{
\rho(Q)\le(1-e^{-\varepsilon})^{1/l}<1.
}
\tag{15}
\]

This is a quantitative spectral margin for the positive multiplication map. Given any \(\rho(Q)<r_*<1\), the vector
\(w=(I-Q/r_*)^{-1}\mathbf1>0\) satisfies \(Qw<r_*w\), and the corresponding weighted supremum norm obeys

\[
\|(I-Q)^{-1}\|_{w\to w}\le\frac1{1-r_*}.
\tag{16}
\]

The weights can be ill-conditioned, so (16) is not an unweighted norm estimate. The annulus theorem separately supplies a polynomial coefficient inverse in an explicit root-normalized gauge.

The optical feedback matrix has additional degree- and frequency-dependent edge weights. Bounds (11) and (15) do not control those weights. The [budget-only optical obstruction](finite-beta-harmonic-budget-optical-obstruction-46.md) shows that even the exact scalar budget and these positive matrix bounds do not replace stationarity. The [stationary cycle-rooting theorem](finite-beta-optical-cycle-stationary-rooting-46.md) and [Hardy projection linearization](finite-beta-hardy-projection-bloch-linearization-46.md) supply additional consequences of the full equations, including weighted harmonic moment constraints. A comparison with the optical endpoints, and the final Schur feedback estimate, remain necessary for the actual growing-catalog Bloch problem.
