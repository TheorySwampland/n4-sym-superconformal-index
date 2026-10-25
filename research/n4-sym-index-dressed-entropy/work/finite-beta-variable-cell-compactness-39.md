# Bulk compactness from frozen Bloch data

Date: 2026-10-25. At a fixed stage, nonvanishing of the complete frozen Bloch symbols on every compact bulk patch gives a uniform-in-rank discrete \(H^{1/2}\) estimate for the actual varying-cell Jacobian. Together with [seam nonconcentration](finite-beta-seam-nonconcentration-39.md), this makes normalized vectors with bounded Jacobian force strongly compact in mass coordinates. The statement keeps the actual complex tangent and permits non-Hermitian frozen symbols.

As a consequence, the frozen spectral hypothesis plus injectivity of one explicitly specified scalar coarse weak-Jacobian implies a fixed-stage inverse for the full trace-zero particle Jacobian at every sufficiently large integer rank. The coarse injectivity hypothesis is not proved in this note. The subsequent [weak Green identity](finite-beta-coarse-weak-green-injectivity-39.md) proves it on the exact coarse contour, and [detouring the cell parameter](finite-beta-cell-parameter-detour-39.md) retains that contour while changing the microscopic cells. Neither note supplies stage-uniform inverse constants. Thus frozen nonzero symbols are not silently promoted to a uniform inverse for the growing-stage complementary block \(\mathcal K_N\). The new deductions await separate independent review.

The inputs are the actual array from [maximum-force matching](finite-beta-all-rank-max-force-matching-36.md), its [partial exact seam solve](finite-beta-phase-seam-transfer-37.md), and the [general coefficient Bloch pencil](finite-beta-quasipolynomial-bloch-pencil-38.md). The argument is an analytic localization proof, not a finite-rank singular-value test.

## Frozen hypothesis and its conditioning

Fix \(M\), the selected detour and cell branches, and the exact seam radius used at that stage. Let \(J_N\) denote the complete physical Jacobian at the partially exact arrays. The force and its derivatives use the original \(\delta_N=\beta/N^2\), including all smooth-source modes. The complete source and Gaussian Jacobians have bounded Euclidean operator norms on the fixed physical tube.

In a stage interval, the frozen cell period is \(l=4M\), its local complex tangent is \(a(t)\), and its frozen rational Bloch symbol is \(J_{p,t}^{\rm fr}(\theta)\). The physical scaling of its repeated finite-rank Jacobian is

\[
\frac{N}{a(t)^2}J_{p,t}^{\rm fr}(\theta).
\tag{1}
\]

Only the actual square \(a(t)^2\) occurs. On compact subintervals of \(0<t<1\), the selected cell and tangent are smooth, nondegenerate, and bounded away from their divisors.

The additional spectral hypothesis is

\[
\boxed{
\det J_{p,t}^{\rm fr}(\theta)\ne0
\quad\text{for every stage interval, }0<t<1,
\quad0<\theta<1.
}
\tag{2}
\]

The ordinary zero-frequency cell already has only its translation kernel. By the coefficient-pencil theorem, (2) is the explicit condition \(\det H_{p,t,\theta}\ne0\); the nonzero multiplication determinant \(\det K\) does not affect it. No extension of a special cell's stability region to other fractions is assumed.

Let \(A_l(\theta)\) be the positive Bloch symbol of the uniform real lattice of the same period, in the same physical cell-label basis. It has one acoustic eigenvalue of order \(\theta\) near zero and order \(1-\theta\) near one, while its remaining eigenvalues have positive limits. The universal acoustic slope and complex symmetry imply that, for each compact parameter set \(K\subset(0,1)\),

\[
\boxed{
\Gamma_{M,K}:=
\sup_{p,t\in K,\ 0<\theta<1}
\left\|
A_l(\theta)^{1/2}
\left[a(t)^{-2}J_{p,t}^{\rm fr}(\theta)\right]^{-1}
A_l(\theta)^{1/2}
\right\|_2<\infty.
}
\tag{3}
\]

This is an inf-sup bound in the uniform-grid energy, not a positive-real-part claim for the complex frozen operator. To verify the acoustic endpoints in (3), the inverse has a simple rank-one \(\theta^{-1}\) pole onto the translation direction, with nonzero coefficient \(-4\pi^2/l\). The reference energy has the matching order-\(\theta\) zero. The changes of basis are smooth at the endpoint, so the energy-conjugated inverse has a finite limit. The other endpoint follows by the exact Bloch reflection identity. Away from these endpoints, compactness and (2) give (3).

The margin \(\Gamma_{M,K}\) and all cell-coordinate condition numbers remain in the estimates. They can deteriorate as the actual coupling path approaches a spectral zero, a cell escape, or a poorly conditioned branch. Stagewise nonvanishing alone supplies no bound on that deterioration.

## Discrete energy and localization statement

Use the circular mass ordering of the particles, including the actual finite remainder pattern. Let \(\widehat v_m\) be its unitary discrete Fourier coefficients and put

\[
\|v\|_{H_N^{1/2}}^2
=\|v\|_2^2
+\sum_{m=1}^{N-1}\min(m,N-m)|\widehat v_m|^2.
\tag{4}
\]

This norm is equivalent, with absolute constants, to the uniform real cotangent energy plus \(\|v\|_2^2\). Let \(\chi\) be a fixed smooth mass-coordinate cutoff supported strictly inside the union of the open stage intervals. Multiplication by \(\chi\) means sampling it at the actual mass labels. Under (2),

\[
\boxed{
\|\chi v\|_{H_N^{1/2}}
\le C_{M,\chi}
\bigl(\|J_Nv\|_2+\|v\|_2\bigr)
}
\tag{5}
\]

for all sufficiently large integer ranks and all complex particle vectors \(v\). The constant is independent of the rank and the integer remainder pattern. It may depend on the actual frozen margin (3), the cutoff, and fixed-stage geometry.

The remainder sites and all endpoint joining corrections are outside the support of \(\chi\) for sufficiently large ranks. The next two elementary estimates prove (5).

## Bounded commutator

The actual complete commutator obeys

\[
\boxed{
\|[J_N,\chi]\|_{2\to2}\le C_{M,\chi}.
}
\tag{6}
\]

The full source and Gaussian part follow directly from their bounded row and column sums. For the cotangent part, only short pairs near the compact support or transition region of \(\chi\) can be singular. If their mass-label separation is \(k\), smooth compact-interior placement gives

\[
r_i-r_j\pmod{\mathbb Z}
=\frac{a_i}{N}\bigl(k+O_M(1)\bigr)
+O_M\!\left(\frac{k^2+|k|+1}{N^2}\right).
\tag{7}
\]

For bounded \(k\), the frozen-cell clearance gives a finite-band commutator bound. For larger \(k\), expand the kernel and
\(\chi_j-\chi_i=-\chi_i'k/N+O(k^2/N^2)\), with a consistent orientation of the labels. The leading commutator is a bounded diagonal multiplier times the odd kernel \(1/k\). The remainder is bounded entrywise by

\[
C_{M,\chi}\left(\frac1{k^2}+\frac1N\right)
\tag{8}
\]

in a fixed compact local window. Its absolute row and column sums are bounded.

The truncated odd convolution \(\sum_{0<|k|\le cN}v_{i-k}/k\) has uniformly bounded Euclidean norm. Its discrete Fourier multiplier is \(-2i\sum_{k\le cN}\sin(k\omega)/k\), uniformly bounded in \(N,\omega\). One direct proof splits at \(k\sim1/|\omega|\): below that point use \(|\sin(k\omega)|\le k|\omega|\), and above it use summation by parts and the bounded geometric partial sums. Smooth truncations obey the same bound. Thus the leading term also has bounded norm. All remaining pairs are separated by a fixed coarse chord distance and have bounded row and column sums. This proves (6).

The odd-kernel cancellation in this argument is necessary. Bounding the local commutator by absolute row sums before extracting that kernel would introduce a spurious \(\log N\).

## Freezing in an energy norm

Fix a point in a compact bulk patch and let \(J_N^0\) be its frozen repeated rational operator, with the actual complex tangent and cell. Its Fourier decomposition and (3) give

\[
\|w\|_{H_N^{1/2}}
\le C_{M,K}
\left(\|J_N^0w\|_{H_N^{-1/2}}+\|w\|_2\right).
\tag{9}
\]

Here the dual energy is defined using the reciprocal weights in (4). The \(L^2\) term handles the constant mode. On the trace-zero section of a truly repeated ring, (9) follows directly by inserting the positive reference energy on both sides of the inverse symbol. Finite-rank scaling in (1) cancels between those energy factors and the inverse.

The period can be made compatible with any integer rank by adjoining fewer than \(l\) reference labels outside the localization patch and using a ring of length divisible by \(l\). This changes only separated long interactions in the calculation below. The two normalizations differ by \(1+O_M(N^{-1})\), and these changes are bounded lower-order terms. Thus no divisibility subsequence is used.

Let the actual vector \(w\) be supported in a sufficiently small inner patch, and compare with the frozen operator on a slightly larger patch. If \(\omega_M(\delta)\) is the modulus of continuity of its tangent and cell data over mass width \(\delta\), the short-pair weights satisfy

\[
|w_{ij}^{\rm actual}-w_{ij}^{\rm frozen}|
\le C_{M,K}\omega_M(\delta)
\frac{N}{1+k^2}+\frac{C_{M,K}}N.
\tag{10}
\]

For bounded separations this follows from frozen-cell clearance; for larger separations it follows by comparing the coarse chord with its tangent. The first term is controlled by the uniform-grid energy form. Indeed, for any test vector \(z\), symmetry of each Laplacian gives its bilinear difference form as a sum of
\((\overline z_i-\overline z_j)(w_i-w_j)\) times the weight difference. Cauchy–Schwarz against the positive reference weights proves

\[
\|(J_N-J_N^0)w\|_{H_N^{-1/2}}
\le C_{M,K}\omega_M(\delta)\|w\|_{H_N^{1/2}}
+C_{M,K,\delta}\|w\|_2.
\tag{11}
\]

In (11), edges leaving the larger patch are separated from the support of \(w\) by a fixed mass distance. Their operator has bounded absolute row and column sums, and supplies the last term. The bounded Gaussian and complete-source operators are included there as well. This explains why their norm need not be multiplied by a potentially large frozen microscopic inverse in a separate Neumann argument.

Choose the patch width after fixing the frozen margin, so that the first term in (11) is absorbable in (9). Apply the resulting local estimate to \(w=\chi v\), use
\(J_N\chi v=\chi J_Nv+[J_N,\chi]v\), and apply (6). A finite cover of the compact support proves (5). This proof uses complex inf-sup stability and a small energy-form perturbation; it never assumes a real Hermitian coercivity for the frozen complex cell.

## Fixed-stage strong compactness

Suppose

\[
\|v_N\|_2+\|J_Nv_N\|_2\le C.
\tag{12}
\]

Associate to \(v_N\) the mass-coordinate step function \(V_N\) with value \(\sqrt N\,v_{N,i}\) on the mass bin belonging to particle \(i\). Then \(\|V_N\|_{L^2}=\|v_N\|_2\).

For a cutoff supported away from the seams, (5) bounds the discrete Fourier energy of \(\chi v_N\). The Fourier tail above frequency \(K\) consequently has squared norm at most \(C_{M,\chi}/K\). The low Fourier coefficients have a convergent subsequence. Equivalently, one can use the trigonometric interpolant of the grid vector: its ordinary \(H^{1/2}\) norm is bounded, and it differs from the step interpolant by a quantity tending to zero in \(L^2\), as follows from the same low/high frequency split. Thus \(\chi V_N\) is precompact in \(L^2\).

The seam nonconcentration theorem supplies, for a collar of total mass width \(\rho\),

\[
\|\mathbf1_{\rm seam(\rho)}v_N\|_2^2
\le C_{M,\delta}
(\rho+N^{-1})\log\frac{e}{\rho+N^{-1}}
\left(\|v_N\|_2^2+\|J_Nv_N\|_2\|v_N\|_2\right).
\tag{13}
\]

Here \(\delta\) is one fixed common-phase seam neighborhood, chosen before \(\rho\). The right side tends to zero as \(\rho\downarrow0\), uniformly in large ranks under (12). Exhausting the complement of these collars by compact bulk cutoffs and applying a diagonal subsequence proves

\[
\boxed{
\{V_N:\text{(12) holds at the fixed stage}\}
\text{ is precompact in }L^2(\mathbb R/\mathbb Z).
}
\tag{14}
\]

In particular, bounded-force vectors cannot retain a finite Euclidean mass in an unresolved microscopic optical oscillation, an integer-remainder defect, or a shrinking seam collar. Their possible limiting obstruction is a scalar mass-coordinate field.

## The remaining coarse weak-Jacobian

The scalar obstruction can be specified independently of the discrete inverse. Take the fixed-stage limiting corrected contour \(\Phi_M(u)\) and its actual limiting color probabilities

\[
p_0(u)=1-x_p,\qquad p_1(u)=x_p
\quad\text{on stage interval }p.
\tag{15}
\]

Let \(R_\epsilon(u)=\Phi_M(u)-\epsilon-\mu_M\), with the common centering \(\mu_M\) chosen to give zero mean. For a folded Laurent polynomial \(\varphi(z)\), define \(\varphi_M(u)=\varphi(\Phi_M(u))\). Its scalar coarse response is

\[
\boxed{
\begin{aligned}
(\mathcal L_M\varphi)(u)
={}&\sum_{\epsilon=0}^1p_\epsilon(u)
\operatorname{PV}\int_0^1
\sum_{\eta=0}^1p_\eta(v)\,
F_0'\bigl(R_\epsilon(u)-R_\eta(v)\bigr)\\
&\hspace{32mm}\times
\bigl[\varphi_M(u)-\varphi_M(v)\bigr],dv,
\end{aligned}
}
\tag{16}
\]

where
\(F_0'(r)=-2\pi^2\csc^2\pi r+2\pi i+S_0'(r)\).
The full \(S_0\) is the normally convergent limit of the original sources at \(\delta_N\); no finite-rank regulator is changed. The principal value is taken symmetrically in the mass parameter. Integer lifts disappear from the cotangent derivative and remain in the complete smooth source.

For \(\varphi(z)=e^{2\pi imz}\), (16) also has the exact nonsingular moment representation obtained by taking the coarse limit of the finite Fourier identity. This representation makes its bounded endpoint extension and complete source content explicit. It avoids estimating the hypersingular terms separately. The kernel in (16) is symmetric after the color average, and constants are annihilated.

The additional coarse hypothesis is the following precise weak injectivity statement:

\[
\boxed{
\begin{gathered}
V\in L^2(\mathbb R/\mathbb Z),\qquad \int_0^1V(u)\,du=0,\\
\int_0^1 V(u)(\mathcal L_M e_m)(u)\,du=0
\quad\text{for every }m\in\mathbb Z,
\qquad e_m(z)=e^{2\pi imz}
\quad\Longrightarrow\quad V=0.
\end{gathered}
}
\tag{17}
\]

This is a scalar coarse spectral condition, not a condition on every finite particle matrix. It is also not asserted to follow merely from the finite-band triangular acoustic compression: at a fixed stage, (16) retains the actual contour and its complete color-averaged source.

## Conditional fixed-stage full inverse

Under (2) and (17), there are \(N_M\) and \(B_M<\infty\) such that

\[
\boxed{
\left\|\left.J_N\right|_{\sum_i v_i=0}^{-1}\right\|_{2\to2}
\le B_M
\quad\text{for every integer }N\ge N_M.
}
\tag{18}
\]

To prove it, suppose otherwise. The finite trace-zero matrices would admit vectors with \(\|v_N\|_2=1\) and \(\|J_Nv_N\|_2\to0\), including a kernel vector if a matrix were singular. By (14), a subsequence of \(V_N\) converges strongly in \(L^2\) to \(V\), with norm one and mean zero.

Test against \(N^{-1/2}(e^{2\pi imr_i})_i\). Complex symmetry of \(J_N\), using a transpose rather than an adjoint, gives

\[
\frac1N\sum_i V_N(u_i)
\bigl[J_N(e^{2\pi imr})\bigr]_i\longrightarrow0.
\tag{19}
\]

The exact finite Fourier identity bounds its second factor uniformly at each fixed mode, because the complete force is uniformly bounded at the fixed stage. On compact bulk sets, its cell average converges to (16). This follows either by that same moment identity or by pairing local cell terms before the regular far quadrature: the cell-dependent optical response has zero cell mean. The full source passes to the limit by normal convergence. Strong convergence of \(V_N\) makes the microscopic color averaging legitimate, and the uniformly bounded test response together with (13) removes the seam collars. Thus (19) yields every equation in (17), contradicting \(\|V\|_2=1\).

A uniform lower singular-value bound follows. Since each trace-zero restriction is a finite square matrix, it is invertible with (18). The exact common translation was removed only by the displayed trace section; no additional neutral direction was silently discarded.

## Relation to the growing-stage complementary inverse

The unconditional seam result and the conditional bulk estimate establish a concrete separation of possible failure. Under the explicit frozen pencil condition, a fixed-stage near-kernel cannot hide at microscopic scale. Any remaining near-kernel has a scalar coarse limit and must satisfy (17).

For the original geometric-detour construction, (17) has not been established for its actual detoured coarse contour. The subsequent [cell-parameter detour construction](finite-beta-cell-parameter-detour-39.md) avoids this separate obligation by keeping the contour exact; its [weak injectivity](finite-beta-coarse-weak-green-injectivity-39.md) is now proved. Either construction still needs its full frozen Bloch hypothesis. Moreover, the constants in (3), (5), (13), and (18) depend on the stage. Increasing rank at a fixed stage can absorb genuine discretization errors, but cannot make a persistent factor such as \(B_M/M\) small. Nor does it guarantee that the Fourier band required to control a stage-dependent lower-order term fits inside the band for which triangular acoustic compression is already uniform.

There is a further finite-section distinction: invertibility of a full non-Hermitian operator does not automatically imply invertibility of its compression to the particular complex-bilinear complement \(Q\). The explicit optical parametrix and cross-block identities from the previous batch remain relevant to that passage. Equation (18) is therefore not labeled a proof of \(\sup_N\|Q\mathcal D_N^{-1}Q\|_2<\infty\) along growing stages.

The useful new estimates are (5) and (14), and the conditional global theorem is (18) with its two hypotheses exposed. They retain all frequencies, actual complex tangents, logarithmic seams, and the complete physical source. A bounded growing-stage complementary inverse and a nonlinear global critical-point construction remain open.
