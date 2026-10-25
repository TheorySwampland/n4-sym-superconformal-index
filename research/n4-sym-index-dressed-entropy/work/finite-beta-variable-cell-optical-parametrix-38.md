# A variable-cell parametrix for the optical forcing

Date: 2026-10-25. Differentiating the actual nondegenerate frozen cell with respect to its coupling gives an explicit microscopic response to the lift-weighted optical forcing. This response can be glued along the varying complex contour. After exact seam elimination and the acoustic projection, it yields matrices \(\mathcal X_N\) satisfying

\[
L_N^{5/2}\|\mathcal X_N\|_2\longrightarrow0,
\qquad
L_N^{5/2}\|\mathcal D_N\mathcal X_N-\mathcal C_N\|_2\longrightarrow0
\]

for a sufficiently slow all-rank stage and acoustic-band choice. Here \(\mathcal D_N\) and \(\mathcal C_N\) are exactly the complementary block and acoustic-to-complement coupling from [the seam/acoustic Schur reduction](finite-beta-seam-acoustic-schur-reduction-37.md).

Consequently, on these arrays and bands, the small directional-response condition from that reduction follows from the single remaining spectral hypothesis \(\|Q\mathcal D_N^{-1}Q\|_2\le C\). No shrinking norm for the whole complementary inverse is required, and no acoustic frequencies outside the band are discarded. The bounded complementary inverse itself is not proved here. The resulting parametrix is a linear-response theorem, not a globally critical-point construction. The deductions await separate independent review.

The construction uses [varying-coupling cell continuation](finite-beta-varying-coupling-cell-continuation-35.md), [actual bulk placement](finite-beta-coarse-cell-bulk-matching-35.md), the [maximum-force array](finite-beta-all-rank-max-force-matching-36.md), and its [exact seam correction](finite-beta-phase-seam-transfer-37.md). It retains the actual complex tangent, the complete smooth source, and the original \(\delta_N=\beta/N^2\). The argument is analytic and uses no sampled Bloch spectrum.

## Coupling derivative and physical scale

Fix a stage \(M\), a bulk detour, and one of its chosen cell branches. Its period is \(l=4M\), its color fraction is \(x_p\), and its fixed binary labels are \(\epsilon_{p,s}\). Write

\[
c_{p,s}=x_p-\epsilon_{p,s},
\qquad \sum_{s=0}^{l-1}c_{p,s}=0.
\tag{1}
\]

The trace-centered logarithmic cell positions solve

\[
\mathfrak F_{p,s}(q;\lambda)
=\frac{2\pi}{l}\sum_{t\ne s}
\cot\frac{\pi(q_s-q_t)}l
+2\pi i\lambda c_{p,s}=0,
\qquad \sum_s q_s=0.
\tag{2}
\]

Continuation supplies a regular holomorphic germ at each point of the actual coupling path. Let \(\dot q=\partial_\lambda q\) in that germ. This derivative is well-defined along the selected branch even when the coupling path has a stationary point. Differentiating (2) gives

\[
\boxed{
\mathfrak J_p(q)\dot q=-2\pi i c_p,
\qquad \sum_s\dot q_s=0,
}
\tag{3}
\]

where \(\mathfrak J_p=D_q\mathfrak F_p\) is the position derivative. At any fixed stage, all required derivatives of \(q\) and \(\dot q\) are bounded on compact interior portions of the contour, uniformly for sufficiently large ranks with their original regulator. These bounds follow from the established finite-cell nondegeneracy and compactness. They do not assert repeated-cell Bloch invertibility.

Let \(a=v_N'(t)=\Phi_N'(u)\) be the actual complex tangent at a cell center. The infinite periodically repeated rational cell has physical Jacobian \((N/a^2)\mathfrak J_p\) on periodically repeated displacement vectors. Thus, for any scalar \(\psi\), the explicit vector

\[
\boxed{
\xi_s=-\frac{a^2}{2\pi iN}\dot q_s\,\psi
}
\tag{4}
\]

solves its frozen equation with forcing \(c_s\psi\). The square is \(a^2\), not \(|a|^2\). Indeed, applying \((N/a^2)\mathfrak J_p\) to (4) and using (3) gives \(c_s\psi\) exactly. This identity only inverts the specified color forcing; it does not invert arbitrary nonzero Bloch modes.

## A compactly supported actual corrector

Choose a fixed number \(0<\nu<1/8\) and a smooth cutoff \(\chi_\nu\) on one stage period, equal to zero for \(t\le\nu\) and \(t\ge1-\nu\), and equal to one on \([2\nu,1-2\nu]\). Fix a nonzero Fourier mode \(m\).

For a complete cell with mass center \(u_c\), stage coordinate \(t_c\), and tangent \(a_c\), put

\[
\psi_c^{(m)}
=\exp\bigl(2\pi im[\Phi_N(u_c)-\mu_N]\bigr),
\qquad
\xi_{c,s}^{(m)}
=-\frac{a_c^2}{2\pi iN}
\dot q_{p,s}(\lambda_c)
\chi_\nu(t_c)\psi_c^{(m)}.
\tag{5}
\]

Here \(\mu_N\) is the actual common centering translation, including the final centering after the partial seam solve. Set \(\xi_i^{(m)}=0\) on leftover sites. The same scalar multiplies all positions of a complete cell, so (3) gives exact trace zero:

\[
\sum_i\xi_i^{(m)}=0,
\qquad
\|\xi^{(m)}\|_\infty\le\frac{A_{M,\nu,m}}N.
\tag{6}
\]

Every constant denoted by \(A_{M,\nu,m}\) is finite and uniform in sufficiently large integer ranks, but may depend badly on the stage, detour, cutoff, branch, and mode. No uniform estimate in these parameters is assumed.

For large ranks the support of (5) lies outside all optical joining windows, acoustic correction windows, and exact seam windows. On its compact interior support the actual coordinates differ from the center-linearized cell placement by at most \(A_{M,\nu}/N^2\). This includes the optional analytic pullback placement: its Taylor remainder has that size on a compact patch. The exact seam correction changes only the remote seam coordinates and a common translation.

Define the actual cutoff color forcing by

\[
b_{c,s}^{(m)}
=\chi_\nu(t_c)c_{p,s}\psi_c^{(m)},
\qquad b_i^{(m)}=0\quad\hbox{on leftover sites}.
\tag{7}
\]

For the complete physical Jacobian at the partially exact array,

\[
\boxed{
\|J_N\xi^{(m)}-b^{(m)}\|_\infty
\le A_{M,\nu,m}N^{-1/2}.
}
\tag{8}
\]

The estimate holds at every sufficiently large integer rank. It includes interactions across different cells and stages, the true integer lifts, and all complete source terms.

## Gluing estimate

Here is a direct proof of (8). If an evaluation particle is within \(\nu/2\) of a stage endpoint, its folded distance from the support of (5), including translated images, is bounded below by a positive stage-and-cutoff constant. Since \(\xi_i=0\) there and \(\|\xi\|_\infty=O(N^{-1})\), its complete Jacobian response is \(O_{M,\nu,m}(N^{-1})\). Its target (7) is zero.

At every other evaluation particle, freeze the contour, cell, coupling derivative, and multiplier at its cell center. Use a local mass window of radius \(N^{-1/2}\), containing \(O(\sqrt N)\) labels. For a label separation \(k\) inside this window, the actual and frozen folded differences satisfy

\[
|d_{ij}-d_{ij}^{0}|
\le A_{M,\nu}\frac{k^2+|k|+1}{N^2},
\qquad
\min\{|d_{ij}|,|d_{ij}^{0}|\}
\ge a_{M,\nu}\frac{|k|+1}{N},
\tag{9}
\]

for distinct interacting sites. Finite translated-cell clearance supplies the lower bound for bounded \(k\); the coarse chord supplies it for larger \(k\). After increasing the rank threshold the two differences are comparable. Smooth variation of the compactly supported coefficients in (5) also gives

\[
|\xi_j-\xi_j^0|
\le A_{M,\nu,m}\frac{|k|+1}{N^2}.
\tag{10}
\]

Replace the cotangent derivative by its rational nearest-image derivative \(-2/(Nd_{ij}^2)\). The analytic remainder contributes \(O(N^{-1})\) to the whole response. Using (9), (10), and \(|\xi_i-\xi_j|\le A/N\), each of the kernel and vector replacement errors is bounded by a constant times \(1/[N(|k|+1)]\). Their sum is \(O(A\log N/N)\).

Outside the local window but within a fixed compact neighborhood of the evaluation point, chord distances are bounded below by a constant times the mass distance. The absolute response tail is therefore at most

\[
A\sum_{|k|>\sqrt N}\frac1{k^2}=O(AN^{-1/2}).
\tag{11}
\]

The remaining physical pairs have a fixed positive translated chord distance and contribute \(O(A/N)\). The infinite frozen periodic lattice has the same inverse-square tail bound (11). Thus the full cotangent response differs from its frozen repeated-cell response by \(O(AN^{-1/2})\). The latter is exactly (7), by (3)–(4).

Finally, the complete Gaussian and smooth-source Jacobians have uniformly bounded absolute row sums on the physical tube. Their response to (6) is \(O(A/N)\). This proves (8), with every modular mode included by normal convergence. A remote exact-seam displacement does not affect the compact local comparison; its remaining effects belong to the already bounded separated-pair contribution. No denominator subsequence or finite-rank spectral test enters the argument.

## From color forcing to lift forcing

Let \(v_i^{(m)}=r_i e^{2\pi imr_i}\). In a complete cell, \(r_i-c_{p,s}\) is the conditional coarse coordinate plus a microscopic offset. The former has size \(O(M^{-1})\), because

\[
\Phi_N(u_c)-x_p=\frac{v_N(t_c)-1/2}{M};
\]

the actual centering and microscopic errors are \(O_{M}(N^{-1})\). The unchanged source-tube bounds control the Fourier multiplier uniformly at a fixed mode. It follows that

\[
\left|
c_{p,s}\psi_c^{(m)}-r_i e^{2\pi imr_i}
\right|
\le\frac{C_m}{M}+\frac{A_{M,m}}N
\tag{12}
\]

on complete cells away from the seams. The constants \(C_m\) can be chosen independently of the stage. The cutoff differs from one on at most \(O(\nu N)+O_M(1)\) sites, and all leftover sites are included in the latter count. The lift forcing is bounded at a fixed mode. Hence (8) and (12) give the empirical Euclidean estimate

\[
\boxed{
\frac1{\sqrt N}\|J_N\xi^{(m)}-v^{(m)}\|_2
\le C_m\left(\sqrt\nu+\frac1M\right)
+A_{M,\nu,m}N^{-1/2}.
}
\tag{13}
\]

The endpoint loss in (13) is an explicitly small mass error. No endpoint cell inverse is substituted for a global estimate there. Since the left side is invariant under removing the mean of the forcing up to an orthogonal projection, the same bound holds for its centered version.

At the fixed stage, the chosen exact seam radius is finite. For sufficiently large ranks \(\xi_I^{(m)}=0\), and the separated-support argument above strengthens the response on that block to

\[
\|(J_N\xi^{(m)})_I\|_\infty
\le A_{M,\nu,m}/N.
\tag{14}
\]

This stronger bound is convenient when passing to the exact exterior Schur complement.

## Exact seam elimination and complementary projection

Keep the notation \(\mathcal S,T,Z,P,Q,\mathcal C,\mathcal D\) of the batch-37 Schur reduction. These are the actual operators at the partially exact array, with the exterior common translation removed. In particular

\[
\mathcal S^T=\mathcal S,
\qquad \|T\|_{1\to1}\le2,
\qquad P=ZZ^T,
\qquad Q=I-P,
\qquad \mathcal C=Q\mathcal S Z.
\tag{15}
\]

The transpose remains bilinear. The projections are bounded in ordinary Euclidean operator norm for the sufficiently slow acoustic-band choice; they need not be Hermitian.

Let a hat denote exterior centering, and define

\[
y_m=\frac1{\sqrt N}Q\widehat v_E^{(m)},
\qquad
x_m=\frac1{\sqrt N}Q\xi_E^{(m)}.
\tag{16}
\]

The unprojected corrector already has exterior sum zero, because its full trace and its seam entries vanish. Thus (16) is well-defined on the exterior trace-zero section, and \(\|x_m\|_2\le A_{M,\nu,m}/N\).

The exact identities

\[
\mathcal S\xi_E^{(m)}
=(J_N\xi^{(m)})_E-T(J_N\xi^{(m)})_I,
\qquad
Q\mathcal S Q\xi_E^{(m)}
=Q\mathcal S\xi_E^{(m)}
-\mathcal C Z^T\xi_E^{(m)}
\tag{17}
\]

show every change caused by seam elimination and acoustic projection. Equations (13)–(17), together with
\(\|\mathcal C\|_2\le C L^{5/2}(1+|I|/\sqrt N)\), imply, at fixed stage, cutoff, and band,

\[
\boxed{
\|x_m\|_2\le\frac{A_{M,\nu,L}}N,
\qquad
\|\mathcal D x_m-y_m\|_2
\le C_m\left(\sqrt\nu+\frac1M\right)
+A_{M,\nu,L}N^{-1/2}
\quad(0<|m|\le L).
}
\tag{18}
\]

For example, the seam term in (17), divided by \(\sqrt N\), is at most \(2A|I|/N^{3/2}\) by (14). The projection term is at most \(C L^{5/2}(1+|I|/\sqrt N)A/N\). These are included in the final term in (18); its constants are fixed before increasing the rank. The whole Schur coupling is retained rather than estimated by an unknown exterior inverse.

## Parametrix for the actual cross block

For \(u_m=(e^{2\pi imr_i}-a_m)_i\), the complete Fourier identity gives

\[
\frac1{\sqrt N}Q\mathcal S\widehat u_{m,E}
=\tau_m(\delta_N)y_m+e_{m,N},
\qquad
\tau_m(\delta)
=-\operatorname{sgn}(m)4\pi^2|m|
\bigl[1-|m|C_{|m|}(\delta)\bigr].
\tag{19}
\]

At a fixed band its error is bounded by

\[
\|e_{m,N}\|_2
\le C_m\left(g_N+d_N+\frac1N+\frac{|I|}{\sqrt N}\right).
\tag{20}
\]

Here \(g_N\) is the complete maximum force, \(d_N\) is the transport distance to the triangle, and all source coefficients are evaluated at the original regulator. To obtain (20), use the exact finite-rank cotangent and complete-source Fourier identities: after the \(\sigma_m u_m\) and \(\tau_m r_i e^{2\pi imr_i}\) terms are extracted, the remaining particle error is bounded uniformly by \(C_m(g_N+d_N+N^{-1})\). The seam-transfer response has Euclidean norm at most \(C_m|I|\), and the normalization gives its final term. The acoustic term is killed exactly by \(Q\).

At the stage \(M\) used in the partially exact construction, \(\limsup_N g_N\le C M^{-2}\) and \(\limsup_N d_N\le C M^{-1}\). The latter also follows directly by collapsing each stage's coarse points to its midpoint: the displacement is \(O(M^{-1})\), and the resulting two-color law is a Riemann sum for the triangle. Its discrete transport error tends to zero at fixed stage.

Write

\[
Z=\frac1{\sqrt N}\widehat U_E B_N,
\tag{21}
\]

where \(B_N\) is the fixed Fourier-to-trigonometric change of basis followed by the bounded complex-bilinear Gram normalization. Its norm is bounded. Define the matrix

\[
\boxed{
\mathcal X_N
=\bigl[\tau_m(\delta_N)x_m\bigr]_{0<|m|\le L}\,B_N.
}
\tag{22}
\]

Its columns lie in \(\operatorname{ran}Q\), the domain of \(\mathcal D\). Equations (18)–(22) prove, at every fixed sufficiently large stage and fixed band with bounded Gram normalization,

\[
\boxed{
\|\mathcal X_N\|_2\le\frac{A_{M,\nu,L}}N,
\qquad
\limsup_{N\to\infty}
\|\mathcal D_N\mathcal X_N-\mathcal C_N\|_2
\le C_L\left(\sqrt\nu+\frac1M\right).
}
\tag{23}
\]

The constants \(C_L\) are independent of the stage. Large cell-inverse or cutoff constants occur only in the rank-dependent error and in the small corrector norm; they can be absorbed in the fixed-stage rank threshold. This separation is essential. A stage-dependent constant multiplying the persistent \(M^{-1}\) term would not justify the next diagonal choice.

## All-rank diagonal and the remaining spectral hypothesis

Set \(\nu_M=M^{-4}\). Choose integer bands \(L_M\to\infty\) sufficiently slowly that the batch-37 Gram and acoustic estimates hold and

\[
C_{L_M}/M\le L_M^{-10}.
\tag{24}
\]

Such a choice is possible because every \(C_L\) is finite and independent of \(M\). Increase each stage's rank threshold to make the omitted fixed-stage errors in (23), after multiplication by \(L_M^{5/2}\), tend to zero, and to make \(L_M^{5/2}A_{M,\nu_M,L_M}/N\) tend to zero. The same thresholds preserve the previous exact seam equations, maximum-force bound, geometry, and all integer remainder patterns. Taking the stage \(M=M(N)\) sufficiently slowly gives, at every sufficiently large integer rank,

\[
\boxed{
L_N\longrightarrow\infty,
\qquad
L_N^{5/2}\|\mathcal X_N\|_2\longrightarrow0,
\qquad
L_N^{5/2}\|\mathcal D_N\mathcal X_N-\mathcal C_N\|_2
\longrightarrow0.
}
\tag{25}
\]

This choice uses the explicit correctors and known errors only. It does not use an assumed complementary inverse or its bound.

Now suppose, for these actual arrays and bands, the remaining block is invertible and its extension

\[
\mathcal K_N=Q\mathcal D_N^{-1}Q
\tag{26}
\]

has a uniform Euclidean operator bound. Since \(\mathcal X_N\) lies in \(\operatorname{ran}Q\), the exact identity

\[
\mathcal K_N\mathcal C_N
=\mathcal X_N
-\mathcal K_N(\mathcal D_N\mathcal X_N-\mathcal C_N)
\tag{27}
\]

and (25) imply

\[
\boxed{
L_N^{5/2}\|\mathcal K_N\mathcal C_N\|_2\longrightarrow0.
}
\tag{28}
\]

The remaining factor \(1+|I|/\sqrt N\) in the batch-37 criterion tends to one. Its exact block inverse therefore gives a bounded full exterior Schur inverse under the single spectral hypothesis \(\sup_N\|\mathcal K_N\|_2<\infty\). The separate directional condition is no longer an additional hypothesis on this constructed sequence.

The complementary space still contains acoustic frequencies above \(L_N\), as well as the microscopic variable-cell modes. The statement allows the associated acoustic inverse tail; it never asks the norm of the entire complementary inverse to be \(o(L_N^{-5})\). Nor does it claim that finite-cell regularity proves boundedness of \(\mathcal K_N\): nonzero Bloch frequencies, nonperiodic coupling, and possible nonnormal amplification remain in that operator.

## Nonlinear scope

The physical corrector (5) is \(O(N^{-1})\) at fixed stage, but its relative pair strain in a bulk cell is generally \(O_{M,\nu}(1)\) for unit forcing, not a quantity tending to zero with rank. Thus it cannot be added at unit amplitude and treated as a small nonlinear Newton step merely because its coordinates vanish. The factor \(a^2\) improves the raw endpoint response, and a small forcing amplitude can give small relative strain; the accompanying [strain analysis](finite-beta-optical-corrector-strain-38.md) treats that distinction explicitly.

No bounded complementary inverse, rank-uniform nonlinear inverse in relative strain, exact global critical array, original-cycle incidence, or signed coefficient asymptotic is proved here. The new unconditional result is the actual variable-cell parametrix (25). It reduces the linear global inverse problem from two complementary estimates to one: boundedness of the specified \(\mathcal K_N\).
