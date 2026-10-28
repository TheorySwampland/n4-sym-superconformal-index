# Common Gaussian and phase remainder

Date: 2026-10-28. Seventh analytic batch, exact-overlap addendum. Status: evaluated common error for one original signed remainder; the retained contribution is unevaluated. The unit entry was reread in full. This assembly uses the saved results below at their stated evidence status, without rerunning their proofs or computations.

At the small-charge target

\[
\alpha_\star=\left(1,\frac{544}{3375},\frac{544}{3375},0\right),
\qquad
S_\star=\widehat s_{\rm dress}(\alpha_\star)
=\frac{8\pi\sqrt2}{75},
\tag{1}
\]

one may simultaneously retain the complete Gaussian annulus and remove three proved physical phase regions. The removed original coefficient contribution has a strict gap greater than \(39/5000\) below \(S_\star\). Its entire four-charge Gaussian norm remains below \(S_\star\) for every \(\kappa\ge256\), with a gap greater than \(621/320000\).

No Macdonald row cutoff is imposed in this theorem.

## Common torus and saved estimate

Put \(n=N^2\), and use throughout

\[
\delta_N=\frac1{\log(N+e)},\qquad
x=e^{-\delta_N+i\theta_x},\qquad
|u|=|v|=|p|=\frac14,\qquad q=xuv/p.
\tag{2}
\]

The four phases are independent. Set \(\beta=\log4\). Use the exact physical Gaussian convention and full scalar source from [gaussian-boundary-pressure.md](gaussian-boundary-pressure.md), and define

\[
W_0(\theta,Z)
=\sum_{m\ge1}\sqrt{\frac{|h_m(\theta)|}{m}}\,|Z_m|,
\qquad
\epsilon=\frac1{200}.
\tag{3}
\]

The dependence of the Gaussian event on the physical phases is retained.

Write \(I_N^{\rm in}\), \(I_N^{\rm ann}\), and \(I_N^{\rm far}\) for the exact original Gaussian contributions from, respectively,

\[
W_0\le\epsilon N,\qquad
\epsilon N<W_0<10N,\qquad
W_0\ge10N.
\tag{4}
\]

These are the completed fixed-rank Gaussian integrals with the full physical source and \(SU(N)\) factor. They satisfy the pointwise identity

\[
I_N=I_N^{\rm in}+I_N^{\rm ann}+I_N^{\rm far}.
\tag{5}
\]

The [complete annulus theorem](gaussian-connected-resummation.md) gives uniform raw upper rates

\[
\limsup_N n^{-1}\log\|I_N^{\rm in}\|_\infty
\le\frac3{200},\qquad
\limsup_N n^{-1}\log\|I_N^{\rm far}\|_\infty
\le-\frac{15}{2}.
\tag{6}
\]

The phase regions to remove are

\[
\begin{aligned}
\mathcal U&=\{|\theta_u+\theta_v|_{\mathbb T}\le1/25\},\\
\mathcal V&=\{|\theta_x|_{\mathbb T}\le1/200\},\\
\mathcal A_N&=\{|\theta_x-\pi|_{\mathbb T}
\le9\delta_N/1600\},\\
\mathcal C_N&=\mathcal U\cup\mathcal V\cup\mathcal A_N.
\end{aligned}
\tag{7}
\]

Their full-index bounds apply on the same torus (2).

* The physical flavor-tube argument in [multirow-source-pressure.md](multirow-source-pressure.md) bounds the complete index on \(\mathcal U\). Its direct extension to the slow radius is proved in [quarter-root-signed-amplitude.md](quarter-root-signed-amplitude.md), equations (43) and the following paragraph. It gives upper pressure at most \(12/625\). Only this full-index tube bound is used here.
* The full-index source-arc inequality (7) of [large-field-signed-trace.md](large-field-signed-trace.md) gives upper pressure at most \(4/225\) on \(\mathcal V\). Indeed \(C(1/4)=32/9\), and \(C(1/4)/200=4/225\); the scalar normalization has subquadratic cost on (2).
* The complete antipodal theorem in [quarter-root-signed-amplitude.md](quarter-root-signed-amplitude.md) gives zero pressure on \(\mathcal A_N\). Its hypothesis \(N\delta_N^2\to\infty\) holds for (2), and all three transverse phases are free.

Consequently,

\[
\limsup_N n^{-1}\log
\left(1+\sup_{\mathcal C_N}|I_N|\right)
\le\frac{12}{625}.
\tag{8}
\]

These are completed signed-index estimates. No pointwise Gaussian bound is inferred from them.

## Exact intersection

Define one retained current and its error by

\[
\boxed{
\mathcal R_N
=\mathbf1_{\mathcal C_N^c}\,I_N^{\rm ann},
\qquad
\mathcal E_N
=\mathbf1_{\mathcal C_N}I_N
+\mathbf1_{\mathcal C_N^c}
(I_N^{\rm in}+I_N^{\rm far}).
}
\tag{9}
\]

Equations (5) and (9) give \(I_N=\mathcal E_N+\mathcal R_N\) pointwise on the original four-phase torus. In particular, the annulus within a removed phase region is controlled through
\(I_N^{\rm ann}=I_N-I_N^{\rm in}-I_N^{\rm far}\), after all three Gaussian pieces have been evaluated. The phase-dependent field restriction in (3) is not replaced by an independent event.

All overlaps are accounted for once in (9). Equations (6) and (8) give

\[
\boxed{
\limsup_N n^{-1}\log(1+\|\mathcal E_N\|_\infty)
\le\frac{12}{625}.
}
\tag{10}
\]

The current \(\mathcal R_N\) retains every original source mode and all Gaussian fields in (4)'s annulus, subject to the complement of (7). It is not identified with the simultaneous Macdonald-row remainder in the other note.

## Original coefficient and full Gaussian transfer

Let \(e_N(a)\) and \(c_N^{\rm rem}(a)\), \(a\in\mathbb Z^4\), be the original four-variable Cauchy integrals of \(\mathcal E_N\) and \(\mathcal R_N\). The indicators need not define holomorphic functions for these Fourier integrals to be well defined. Their exact sum is

\[
c_N(a)=e_N(a)+c_N^{\rm rem}(a).
\tag{11}
\]

For every charge, with no support or prefix restriction, (10) implies

\[
|e_N(a)|
\le
\exp\left[
n\left(\frac{12}{625}+o(1)\right)
+\delta_Na_1+\beta(a_2+a_3+a_4)
\right].
\tag{12}
\]

The \(o(1)\) is independent of \(a\). On a fixed intensive window the scalar term has normalized size \(\delta_N\alpha_1+O(\delta_N\epsilon')\to0\), and the number of lattice points is polynomial. Hence the error's original local upper rate at (1) is at most

\[
E_\star
=\frac{1088}{3375}\log4+\frac{12}{625}.
\tag{13}
\]

The fixed gravitational certificate in [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) gives

\[
S_\star-\frac{1088}{3375}\log4>\frac{27}{1000}.
\]

Therefore

\[
\boxed{
S_\star-E_\star>
\frac{27}{1000}-\frac{12}{625}
=\frac{39}{5000}.
}
\tag{14}
\]

The complete four-charge Gaussian norm is controlled directly from (12):

\[
\|e_N\|_{\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|e_N(a)|^2
\exp\left[-\frac{2\kappa}{n}|a-n\alpha|_2^2\right].
\tag{15}
\]

Square completion with
\(\lambda_N=(\delta_N,\beta,\beta,\beta)\) bounds its normalized logarithmic square root by

\[
\frac{12}{625}
+\lambda_N\cdot\alpha
+\frac{|\lambda_N|_2^2}{4\kappa}
+o(1).
\tag{16}
\]

The Gaussian lattice factor is polynomial in \(n\), uniformly in its shifted center. Thus (16) includes all charge tails, including any negative charges introduced by phase restriction. At \(\alpha_\star\), its upper limit is

\[
E_{\star,\kappa}
=E_\star+\frac{3\log^2 4}{4\kappa}.
\tag{17}
\]

Since \(\log^2 4<2\), for every \(\kappa\ge256\),

\[
\boxed{
S_\star-E_{\star,\kappa}
>
\frac{39}{5000}-\frac3{512}
=\frac{621}{320000}>0.
}
\tag{18}
\]

The same cap holds for the added-one Gaussian pressure
\((2n)^{-1}\log(1+\|e_N\|_{\kappa,\alpha_\star}^2)\).

Finally, the added-one triangle inequality applied to (11) gives

\[
\max\{E_\star,s_\pm(\alpha_\star)\}
=
\max\{E_\star,s_\pm^{\rm rem}(\alpha_\star)\}.
\tag{19}
\]

Thus the proposed local entropy equality at this fixed interior charge is equivalent to the same assertion for the one signed remainder (9), with both rank limits taken through all integers before shrinking the window. The analogous threshold identity holds for the two fixed-strength Gaussian pressures with error threshold (17). No assertion that a finite-strength Gaussian pressure equals \(S_\star\) is needed.

The retained annulus outside the three phase regions remains unevaluated. This theorem removes a controlled common error; it neither proves a full-pressure bound nor decides the universal entropy proposition.
