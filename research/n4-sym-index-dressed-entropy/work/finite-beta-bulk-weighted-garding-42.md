# A compact-bulk weighted Gårding estimate

Date: 2026-10-25. On every fixed compact part of the smooth cell path, the full frozen nonzero-Bloch condition gives an actual order-one estimate in the nearest-neighbor strain norm. The proof separates two errors: variation of the frozen cell symbol is controlled through its Hilbert-kernel decomposition, and curvature of actual particle chords is controlled after telescoping displacement differences into nearest-neighbor increments.

Let \(d_i=r_i-r_{i-1}\) use the appropriate nearest integer lift, and put

\[
a_i=Nd_i,\qquad
\|u\|_{\mathsf X_N}
=\left(\sum_i\left|\frac{u_i-u_{i-1}}{d_i}\right|^2\right)^{1/2},
\qquad
\|f\|_{\mathsf Y_N}
=\left(\sum_i|a_i f_i|^2\right)^{1/2}.
\tag{1}
\]

Using forward differences instead only shifts the index convention. For a fixed smooth mass cutoff \(\chi\) supported strictly inside the stage intervals, the complete physical Jacobian satisfies

\[
\boxed{
\|\chi u\|_{\mathsf X_N}
\le C_{M,\chi}
\bigl(\|J_Nu\|_{\mathsf Y_N}+\|u\|_2\bigr)
}
\tag{2}
\]

for every sufficiently large integer rank. The constant retains the actual Bloch margin, cell conditioning, and fixed compact geometry. The complete source and original regulator are included. Equation (2) is the compact-bulk component of the [actual weighted inverse](finite-beta-actual-weighted-strain-inverse-42.md); endpoint estimates and removal of its lower-order term are separate steps. The new deductions await independent review.

## Compact geometry and frozen strain multiplier

On a compact subinterval, the actual [complete-cell placement](finite-beta-coarse-cell-bulk-matching-35.md) is

\[
r_{c,s}+e_s
=\Phi(u_c)+\frac{a(u_c)}Nq_s(p(u_c))+O_M(N^{-2}),
\qquad u_c-u_d=\frac{l(c-d)}N.
\tag{3}
\]

Here \(l\) is the fixed cell period, \(p\) collects the smooth cell data, and \(a=\Phi'\ne0\) is the complex tangent. The \(O(N^{-2})\) term allows the analytic pullback placement; it is absent for the center-linearized placement. All needed compact derivatives are bounded uniformly at large ranks. Joining and exact seam corrections have support outside this compact set, except for a common translation that cancels from chords.

Frozen clearance and the bounded cell coordinates give

\[
c_M\le|a_i|\le C_M
\tag{4}
\]

on a slightly larger compact set. Thus its \(\mathsf X_N\) norm is equivalent to \(\|N\Delta u\|_2\), and its \(\mathsf Y_N\) norm is equivalent to ordinary force \(\ell^2\). The symbols below retain the complex square of the tangent; no Hermitian rotation is made.

Let \(D(\theta)\) be the particle backward-difference matrix in a cell Bloch basis. Its translation eigenvalue has a simple zero at \(\theta=0\), and its optical part there is invertible. The frozen rational Jacobian is

\[
J_N^{\rm fr}(p,\theta)=\frac{N}{a(p)^2}J^{\rm fr}(p,\theta).
\tag{5}
\]

The full nonzero-Bloch condition, the simple translation kernel, and the nonzero acoustic slope imply

\[
\sup_{p,\ 0<\theta<1}
\|a(p)^2D(\theta)[J^{\rm fr}(p,\theta)]^{-1}\|<\infty
\tag{6}
\]

on the chosen compact path. Near the acoustic point, the inverse Jacobian pole has range in the translation vector and is canceled by \(D(\theta)\). The zero-frequency optical block is controlled by ordinary cell nondegeneracy. Consequently a repeated frozen ring satisfies

\[
\boxed{\|N\Delta w\|_2\le C_{M,K}\|J_N^0w\|_2.}
\tag{7}
\]

The constant mode causes no problem because its difference is zero. There is no division by its zero eigenvalue in (7).

The force-from-strain multiplier is

\[
B(p,\theta)=a(p)^{-2}J^{\rm fr}(p,\theta)D(\theta)^{-1}.
\tag{8}
\]

It also has finite one-sided limits at the acoustic point: \(J^{\rm fr}(p,0)\) annihilates the pole range of \(D^{-1}\). The [complete coefficient Bloch formula](finite-beta-quasipolynomial-bloch-pencil-38.md) is analytic up to each endpoint from its own side. Thus (8), together with its first parameter derivative, has bounded one-sided \(C^2\) norms on the compact path. At zero frequency it is defined on the range of \(D(0)\); any uniformly bounded extension on the unused translation input gives the same action on actual discrete gradients.

## Row-symbol variation without a logarithmic loss

Subtract a fixed sawtooth carrying the endpoint jump of (8). Its Fourier kernel has the form

\[
\boxed{
b_n(p)=C(p)h_n+r_n(p),
\qquad h_n=-\frac1{2\pi in}\quad(n\ne0),
\qquad
\|r_n(p)\|+\|\partial_pr_n(p)\|
\le\frac{C_M}{1+n^2}.
}
\tag{9}
\]

The matrix coefficient \(C(p)\) is the jump of \(B\); a harmless zero-frequency convention is included in \(r_0\). After jump subtraction the symbol is continuous and piecewise \(C^2\). Two integrations by parts give the inverse-square remainder, including any jump of its first derivative. The same argument applies to parameter differences.

The convolution \(H\) with \(h_n\) is bounded on \(\ell^2\), because its Fourier multiplier is the bounded sawtooth. On a finite repeated ring use its finite Fourier multiplier; its norm has the same bound. The summable remainder can be periodized with no increase of its \(\ell^1\) bound. A change in the sampled zero-frequency convention adds a bounded finite-rank projection and has the same parameter-difference bound.

Freeze the data at the center of a patch of mass width \(\delta\), and denote them by \(p_0\). Extend the row data \(p_c\) from that patch so that
\(\sup_c|p_c-p_0|\le C_M\delta\). For \(g=N\Delta w\), the row-frozen force is

\[
(J_N^{\rm row}w)_c=\sum_d b_{c-d}(p_c)g_d.
\tag{10}
\]

The difference from the constant frozen operator equals

\[
[C(p_c)-C(p_0)](Hg)_c
+\sum_d[r_{c-d}(p_c)-r_{c-d}(p_0)]g_d.
\tag{11}
\]

The first term is a bounded row multiplier of size \(O_M(\delta)\) followed by the fixed Hilbert operator. The second has absolute row and column sums \(O_M(\delta)\), by (9). Therefore

\[
\boxed{
\|(J_N^{\rm row}-J_N^0)w\|_2
\le C_M\delta\|N\Delta w\|_2.
}
\tag{12}
\]

This is valid for varying row parameters. An absolute sum of the jump kernel would have incorrectly introduced a factor \(\log N\).

## Actual chord curvature as an integrable strain kernel

Let \(w\) be supported in a smaller patch, separated from the boundary of the preceding patch by a fixed multiple of \(\delta\). For an interacting pair \(i=(c,s)\), \(j=(d,t)\), freeze at the evaluation cell \(c\). With \(k=i-j\) in the local unwrapped label order, (3) gives

\[
\begin{gathered}
d_{ij}^{\rm row}
=\frac{a_c}{N}\bigl[l(c-d)+q_s(p_c)-q_t(p_c)\bigr],\\
|d_{ij}-d_{ij}^{\rm row}|
\le\frac{C_M(k^2+|k|+1)}{N^2},\\
\min(|d_{ij}|,|d_{ij}^{\rm row}|)
\ge c_M\frac{1+|k|}{N}
\qquad (i\ne j,\ |k|\le c\delta N).
\end{gathered}
\tag{13}
\]

The first error term is contour curvature; the linear term is smooth variation of \(a q_t\); the constant term allows the placement remainder. Choose the patch width small enough that these chords are comparable. Their normalized reciprocal-square weights then differ by

\[
\boxed{
\left|\frac{-2}{Nd_{ij}^2}
-\frac{-2}{N(d_{ij}^{\rm row})^2}\right|
\le\frac{C_M}{1+|k|}.
}
\tag{14}
\]

The local analytic difference between cotangent and its nearest rational pole is \(O_M(N^{-1})\) per edge and is lower order. Keep it with the bounded source terms below.

Put \(g_i=N(w_i-w_{i-1})\). For \(k>0\),

\[
w_i-w_{i-k}=\frac1N\sum_{h=0}^{k-1}g_{i-h},
\tag{15}
\]

with the corresponding signed formula for negative \(k\). Insert (15) before estimating the operator in (14). For an increment at index distance \(h\) from row \(i\), the resulting kernel is bounded by

\[
|K^{\rm curv}_{i,i-h}|
\le\frac{C_M}{N}
\sum_{k\ge1+|h|}^{c\delta N}\frac1{1+k}
\le\frac{C_M}{N}
\log\left(2+\frac{c\delta N}{1+|h|}\right),
\tag{16}
\]

and it vanishes when \(|h|>c\delta N\). Both its absolute row and column sums are bounded by \(C_M\delta\): the elementary sum of the logarithm in (16) is \(O(\delta N)\). Schur's test therefore proves

\[
\boxed{
\|E_N^{\rm curv}w\|_2
\le C_M\delta\|N\Delta w\|_2.
}
\tag{17}
\]

No regularity of the arbitrary input vector is assumed. The small factor comes from the actual curvature kernel after one discrete integration, rather than from an energy estimate of order one half.

For interactions outside the local comparison window, the support separation and the actual chord guard give bounded absolute row and column sums \(C_{M,\delta}\). The frozen inverse-square tail has the same property. The Gaussian, complete smooth-source derivative, and analytic cotangent remainder are bounded \(\ell^2\) operators as well. Their contribution is

\[
C_{M,\delta}\|w\|_2.
\tag{18}
\]

Rows outside the larger patch are also covered by (18), because every nonzero input value is separated from them by the patch buffer. Thus (12), (17), and (18) imply the complete comparison

\[
\boxed{
\|(J_N-J_N^0)w\|_2
\le C_M\delta\|N\Delta w\|_2
+C_{M,\delta}\|w\|_2.
}
\tag{19}
\]

To handle ranks not divisible by \(l\), adjoin fewer than \(l\) reference sites outside the localization patch and periodize the frozen model there. Keep the actual prefactor \(N\) in (5). The short kernels and gradient normalization are unchanged; the added or changed remote interactions satisfy (18). This proves (19) at every sufficiently large integer rank.

## Absorption and cutoff commutator

Choose \(\delta\) after fixing the compact frozen inverse bound in (7), so that the coefficient of \(\|N\Delta w\|_2\) obtained by inserting (19) into (7) is at most one half. Absorption gives

\[
\|N\Delta w\|_2
\le C_{M,K}\|J_Nw\|_2
+C_{M,K,\delta}\|w\|_2
\tag{20}
\]

for vectors supported in the smaller patch.

For a fixed smooth cutoff \(\chi\) supported in such a patch,

\[
\boxed{\|[J_N,\chi]\|_{2\to2}\le C_{M,\chi}.}
\tag{21}
\]

Here is the cancellation needed in (21). For short pairs in the compact region, multiply the rational Jacobian weight by
\(\chi_i-\chi_j=\chi_i'k/N+O_M(k^2/N^2)\). At large enough fixed \(|k|\), bounded cell offsets give

\[
\frac{k}{[k+q_s-q_t-(s-t)]^2}
=\frac1k+O_M(k^{-2}).
\tag{22}
\]

Thus the leading commutator is a bounded diagonal coefficient, proportional to \(\chi_i'/a(u_c)^2\), times the symmetrically truncated odd kernel \(1/k\). Its \(\ell^2\) norm is uniformly bounded. The finitely many smaller \(k\)'s are controlled by frozen clearance. Chord curvature, cutoff Taylor remainder, and the bounded-offset remainder have entries bounded by

\[
C_{M,\chi}\left(\frac1{1+k^2}+\frac1N\right)
\tag{23}
\]

inside the fixed compact local window, and hence have bounded row and column sums. All remaining interactions are separated from the cutoff transition and have a bounded kernel. The full source obeys the same order-zero estimate. This proves (21). It is the strain-level use of the same odd-kernel cancellation as the [earlier bulk compactness proof](finite-beta-variable-cell-compactness-39.md).

Apply (20) to \(w=\chi u\). The identity

\[
J_N(\chi u)=\chi J_Nu+[J_N,\chi]u
\tag{24}
\]

and (4) imply

\[
\|N\Delta(\chi u)\|_2
\le C_{M,\chi}
\bigl(\|J_Nu\|_{\mathsf Y_N}+\|u\|_2\bigr).
\tag{25}
\]

A finite partition of unity proves (25) for every cutoff with compact bulk support. The derivative of a partition cutoff introduces only a bounded multiple of \(\|u\|_2\). Finally, (4) converts its left side into (2).

The argument proves an actual compact-bulk estimate using all Bloch frequencies. It does not rely on an unrotated positive-real-part inequality, does not assume that a pointwise small edge-weight error is automatically small in an order-one norm, and does not discard the bounded complete source. Endpoint localization and the global weak-kernel argument are still required for the full weighted inverse.
