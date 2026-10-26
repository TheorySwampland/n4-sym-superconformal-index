# Complete filling susceptibility

Date: 2026-10-27. Batch 48. The nonsingular complex period map gives local filling coordinates for the complete stationary continuum family. In those coordinates the action Hessian has an explicit formula retaining the analytic source, trace constraint, and logarithmic finite parts. In the bare real-grid model its Hermitian part is a congruence of the signed logarithmic matrix. The two exact grid modes include a trace-preserving flat filling direction, although the particle-period matrix is invertible.

Thus period invertibility and filling concavity are different assertions. The calculation supplies the quadratic form needed for a possible discrete filling sum; it assigns neither the weights nor the incidence of such a sum in the original integral. New deductions await separate independent review.

## Local coordinate

Fix a sufficiently large stage of the [consecutive-grid critical construction](finite-beta-consecutive-grid-critical-array-47.md), with \(J=2M-3\) true seams \(Z=(z_j)\), charges \(\sigma_j=\pm1\), and \(\sum_j\sigma_j=1\). Retain the complete physical source and fix its regulator while differentiating.

Use the holomorphic density family and notation of the [complete period reduction](finite-beta-pure-contour-period-kernel-46.md):

\[
\Psi(Z)=(m_1,\ldots,m_{J-1},\mu),\qquad
Qc=(c_1-c_2,\ldots,c_{J-1}-c_J,-\sum_j\sigma_jc_j).
\tag{1}
\]

The last coordinate is the physical trace. The exact matrix factorization is

\[
B=(I+D)^{-1}B_{\rm eff}=-Q^{-1}D\Psi.
\tag{2}
\]

The [complete period estimate](finite-beta-consecutive-grid-period-response-47.md) makes this map nonsingular. Therefore \(\xi=Q^{-1}(\Psi-\Psi_*)\) is a local holomorphic coordinate. The trace-zero slice is

\[
\mathcal C=\{c\in\mathbb C^J:\sigma^Tc=0\}.
\tag{3}
\]

For a tangent vector \(c=d\xi\), its endpoint displacement is exactly

\[
U=-B^{-1}c.
\tag{4}
\]

Common translation is not a filling direction on (3). The trace coordinate in (1) fixes it.

Let \(q\) be the zero-mean native flux of this endpoint variation. To avoid ambiguity, \(q\) below always means this flux, not the binary color. The established finite-part response is

\[
q=\mathcal Rq_0[U]-\mathcal R\mathcal V\mathcal H_{\rm seam}c,
\qquad
q_0[U]=\sum_j a_jU_j\ell_j,
\tag{5}
\]

\[
(\mathcal H_{\rm seam}c)(z)
=\sum_j\sigma_jc_jh_\delta'(z-z_j),\qquad
\operatorname{FP}_{z_j}(q-U_j\rho)=c_j.
\tag{6}
\]

All operators in (5) are the complete operators of the period reduction. In particular \(\mathcal R\) is not replaced by the identity at physical regulator zero.

## Trace and the marked cut

Fix a regular marked cut \(0=1\), away from every true seam. Put \(F(z)=\int_0^z\rho\), \(T_j=F(z_j)\), and let \(m_0\) be the mass on color zero. The [complete chemical-potential jump](finite-beta-forced-period-filling-current-47.md) on a general nearby trace-zero family is

\[
J_j=2\pi i(T_j-z_j+\tfrac12-m_0)
       -(h_\delta*\rho)(z_j).
\tag{7}
\]

Reflection makes \(m_0=1/2\) at the reference family, but a general filling variation need not preserve that symmetry. Its derivative must retain \(dm_0\).

The Eulerian density variation is \(\delta\rho=-q'\). At a true seam, cancellation of the common logarithm gives

\[
\delta T_j=-c_j+q(0).
\tag{8}
\]

The color-one mass has variation

\[
\delta m_1=-q(0)+\sum_j\sigma_jc_j.
\tag{9}
\]

For example, integrate \(-q'\) on every color-one interval and add the moving-interface term \(-\sigma_jU_j\rho\). The finite remainder at seam \(j\) is \(\sigma_jc_j\). The color changes from one to zero at the marked wrap, producing the term \(-q(0)\). This wrap contribution is necessary even though the physical lifted coordinate is regular there.

On (3), equations (8)–(9) imply

\[
\delta m_0=q(0),\qquad
\boxed{\delta(T_j-m_0)=-c_j.}
\tag{10}
\]

Thus the marked-cut flux cancels exactly. Differentiating the reflection-reduced version of (7) while allowing arbitrary fillings would miss this cancellation.

## Complete Hessian

Define

\[
\mathfrak a_j=1+\frac{(h_\delta'*\rho)(z_j)}{2\pi i},
\qquad A=\operatorname{diag}(\mathfrak a_j),\qquad
(\mathcal Sq)_j=(h_\delta'*q)(z_j).
\tag{11}
\]

Periodicity of \(h_\delta\), integration by parts, and the zero-mean flux convention give

\[
\delta[(h_\delta*\rho)(z_j)]
=(h_\delta'*\rho)(z_j)U_j-(h_\delta'*q)(z_j).
\tag{12}
\]

Consequently the exact derivative of the jump is

\[
\boxed{\delta J=-2\pi i c-2\pi i AU+\mathcal Sq.}
\tag{13}
\]

Let \(\Sigma=\operatorname{diag}(\sigma_j)\). The action differential from the chemical-potential theorem is

\[
d\mathcal E_\delta
=\sum_j\Lambda_j\,dm_j
=\sum_j\sigma_jJ_j\,d\xi_j.
\tag{14}
\]

Combining (4), (5), and (13) yields its complete filling Hessian on \(\mathcal C\):

\[
\boxed{
\begin{aligned}
\mathscr H_\delta
=\Sigma\bigl[
&-2\pi iI+2\pi iAB^{-1}\\
&-\mathcal S\mathcal Rq_0B^{-1}
 -\mathcal S\mathcal R\mathcal V\mathcal H_{\rm seam}
\bigr]\big|_{\mathcal C}.
\end{aligned}}
\tag{15}
\]

The notation \(q_0\) in (15) denotes the linear map \(U\mapsto q_0[U]\). For real filling vectors \(c,d\), the mixed second variation is \(c^T\mathscr H_\delta d\), with the ordinary bilinear transpose. Since (14) is the differential of the continued action, this bilinear form is symmetric on the trace slice. Its Hermitian part controls the real quadratic action for real fillings.

This symmetry is an exact constraint on the combination in (15); the four displayed source terms need not be symmetric separately. An estimate on \(B^{-1}\) alone does not give the sign of (15).

## Bare reference

Set the analytic source to zero and place the endpoints on the real consecutive grids. This is an auxiliary bare model, not the physical value \(\delta=0\). Then

\[
B=I-\frac i\pi K,\qquad
(KU)_j=\sum_{k\ne j}\sigma_k
\log|2\sin\pi(x_j-x_k)|(U_j-U_k).
\tag{16}
\]

The signed matrix \(\Sigma K\) is real symmetric. Formula (15) reduces to

\[
\boxed{
\mathscr H_{\rm bare}
=2\pi i\,\Sigma(B^{-1}-I)
=-2\Sigma K B^{-1}.
}
\tag{17}
\]

In particular it is complex symmetric. Since
\(K^T\Sigma=\Sigma K\), its Hermitian part is exactly

\[
\boxed{
\frac{\mathscr H_{\rm bare}+\mathscr H_{\rm bare}^*}{2}
=-2B^{-*}\Sigma K B^{-1}.
}
\tag{18}
\]

To verify (18), multiply the Hermitian part on the left by \(B^*\) and on the right by \(B\). The terms proportional to \(\Sigma K^2\) cancel:
\(B^*\Sigma K+\Sigma KB=2\Sigma K\).

Thus positivity of \(\Sigma K\), if available, proves nonpositivity of the real filling Hessian. The [uniform strain coercivity](finite-beta-pure-circular-period-inverse-47.md) establishes invertibility of \(B\) without requiring that positivity. These are logically different uses of the same matrix.

The [signed logarithmic block calculation](finite-beta-pure-signed-logarithmic-block-48.md) proves positivity of each same-charge diagonal block, with gap at least \(\log2\) on its mean-zero subspace. The remaining mixed-block contraction is a sharp inequality: explicit cosine vectors approach its threshold, so a uniform strict cross-term margin cannot prove it. The full signed positivity claim, and therefore that route to bare concavity, remains open.

## Flat direction

Write \(e_+\) and \(e_-\) for the indicators of the positive \(M\)-grid and negative \((M-1)\)-grid. Exact sine products give

\[
\sum_{q=1}^{M-2}
\log\left|2\sin\pi\left(\frac pM-\frac q{M-1}\right)\right|=0,
\quad 1\le p<M,
\tag{19}
\]

and the corresponding sum over \(p\) vanishes at each negative grid point. Therefore

\[
Ke_+=Ke_-=0,\qquad
Be_+=e_+,\quad Be_-=e_-,
\qquad
\mathscr H_{\rm bare}e_+
=\mathscr H_{\rm bare}e_-=0.
\tag{20}
\]

The nonzero vector

\[
c_{\rm flat}=(M-2)e_++(M-1)e_-
\tag{21}
\]

satisfies \(\sigma^Tc_{\rm flat}=0\). Its band-mass variation is nonzero, because its consecutive entries differ. Hence the bare filling Hessian has a genuine trace-preserving flat direction. It does not arise from common translation.

There is no conflict with the invertible period map: the same mode has eigenvalue one under \(B\). Nondegeneracy of particle motion at fixed integer band counts does not imply a nondegenerate action when mass may be transferred between bands.

## Relative grid displacement

One exact calculation describes how the cross interaction leaves this degenerate alignment. Put \(L(s)=\log|2\sin\pi s|\) and, for real sufficiently small nonzero \(v\), define

\[
C_M(v)=
\sum_{p=1}^{M-1}\sum_{q=1}^{M-2}
L\left(\frac pM-\frac q{M-1}+v\right).
\tag{22}
\]

The two denominators are coprime, so the differences of their complete grids enumerate the \(M(M-1)\)-grid once. Removing the row and column through zero gives

\[
\boxed{
C_M(v)=
L(M(M-1)v)-L(Mv)-L((M-1)v)+L(v).
}
\tag{23}
\]

The logarithmic singularities on the right cancel, and \(C_M(0)=0\). The local expansion is

\[
C_M(v)
=-\frac{\pi^2}{6}(M^2-1)((M-1)^2-1)v^2+O_M(v^4).
\tag{24}
\]

For this shifted real configuration, the signed quadratic form on a vector constant on each grid is

\[
(a e_++b e_-)^T\Sigma K(v)(a e_++b e_-)
=-(a-b)^2C_M(v).
\tag{25}
\]

It is positive for small nonzero real \(v\) when \(a\ne b\). The analytic continuation in an imaginary relative displacement has the opposite leading sign. This does not calculate the Hessian at the actual positive contour: its endpoint motion is not a common shift of each grid, and its complete source remains present. It does show why the flat direction needs a separate physical calculation rather than an inference from bare invertibility.

## Remaining use

For a fixed stage, (15) is the quadratic action governing nearby filling fractions; transferring it to a uniform finite-particle expansion requires the corresponding finite-rank remainder estimate. A discrete filling sum additionally needs its actual integer weights, thimble coefficients, and boundary completion. None of those data is assigned by (15)–(25).

The immediate useful tasks are to estimate (15) on the actual moved endpoints, including the flat mode, and to relate the resulting filling action to a specified globally transported cycle. The exact local saddle period and the positive bare inverse do not remove those obligations.
