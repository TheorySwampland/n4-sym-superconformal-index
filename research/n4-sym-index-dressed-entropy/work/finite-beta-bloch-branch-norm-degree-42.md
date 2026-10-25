# Polynomiality and degree of the complete Bloch branch norm

Date: 2026-10-25. Batch 42. The complete normalized Bloch branch norm for the primitive \((3,5)\) family is a polynomial in \(s=\theta(1-\theta)\) and \(u=\lambda^2\), of total degree exactly forty-nine. It is monic of degree forty-nine in \(s\); each fixed-frequency specialization has degree at most forty-nine in \(u\). This bounds the certificate target before any full resultant is expanded and shows that coordinate-denominator factors must cancel from the physically normalized norm.

The statement does not imply zero exclusion. It does not claim that a single algebraic cell branch is polynomial in the coupling, nor that physical inverse norms stay bounded at a cell escape. The proof uses the root-force equation, the [general coefficient conjugacy](finite-beta-quasipolynomial-bloch-pencil-38.md), the [integer-spectrum identities](finite-beta-bloch-integer-spectrum-factorization-41.md), and the [seven-state relative algebra](finite-beta-three-minority-stationary-cover-41.md). It is an analytic derivation with no compute subprocess or scan. A separate analytic review checked the collision selection, root-escape scope, coefficientwise polynomiality, and total-degree argument in batch 42.

## Relative-collision bound

For a regular algebraic stationary branch, write its roots as \(w_1,\ldots,w_l\), with fixed color values \(h_i=k\) or \(-n\). The stationary equation is

\[
\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j}=-\lambda h_i.
\tag{1}
\]

Consider a Puiseux branch approaching a finite coupling \(\lambda_*\). Suppose some pair quotient in (1) were unbounded. After common root scaling, choose an innermost cluster of relative collisions. On a common ramified local parameter, it has the form

\[
w_i=\rho(\varepsilon)\bigl(1+\delta(\varepsilon)z_i+o(\delta)\bigr),
\qquad i\in I,
\]

where \(\delta\to0\), at least two indices occur, and the limiting \(z_i\) are distinct. More explicitly, choose the largest Puiseux vanishing order among the nonzero relative differences \(w_i/w_j-1\) that tend to zero. The corresponding equivalence class has at least two elements; every distinct pair inside it has exactly that order, so its normalized leading differences are nonzero. Every index outside the class either has a different leading relative root or separates at a coarser scale. Its interaction is therefore \(o(\delta^{-1})\). The common center \(\rho\) may have a zero or pole. Multiplying (1) by \(\delta\) gives

\[
\sum_{j\in I\setminus\{i\}}\frac1{z_i-z_j}=0,
\qquad i\in I.
\tag{2}
\]

This is impossible: multiplication by \(z_i\) and summation gives

\[
\sum_{i\in I}z_i\sum_{j\in I\setminus\{i\}}\frac1{z_i-z_j}
=\binom{|I|}{2}\ne0.
\tag{3}
\]

Thus all pair quotients \(w_i/(w_i-w_j)\) remain bounded along every algebraic branch at finite \(\lambda\), including an absolute escape of roots to zero or infinity. Such escape does not by itself create a pole in the gauged normalized Bloch entries, which depend only on these relative quotients.

At \(\lambda\to\infty\), the same argument shows

\[
\frac{w_i}{w_i-w_j}=O(\lambda).
\tag{4}
\]

Indeed, a relative collision at a Puiseux scale \(\delta=o(\lambda^{-1})\) would again make the right side of (1) vanish after multiplication by \(\delta\), contradicting (3). Algebraicity makes the Puiseux growth comparison sufficient; no uniform numerical collision scale is assumed.

## Determinant growth with translation retained

Use the normalized coefficient-conjugate matrix

\[
\mathcal B_\theta=\frac{l^2}{4}M(\theta),
\qquad
\det\mathcal B_\theta=\frac{\det H_\theta}{\det K}.
\]

Equation (4) gives \(\mathcal B_0=O(\lambda^2)\), while its term linear in frequency is \(O(\lambda)\). A naive determinant bound would lose the translation improvement. The exact interpolation identities instead give

\[
\mathcal B_\theta\mathbf1
=-\lambda\theta h-\theta(l-\theta)\mathbf1,
\qquad
\mathbf1^T\mathcal B_\theta
=\lambda\theta h^T-\theta(l-\theta)\mathbf1^T,
\qquad \mathbf1^Th=0.
\tag{5}
\]

In the fixed decomposition into the constant vector and its transpose-orthogonal complement, this has the block form

\[
\mathcal B_\theta=
\begin{pmatrix}
-\theta(l-\theta)&O(\lambda)\\
O(\lambda)&O(\lambda^2)
\end{pmatrix}
\tag{6}
\]

for fixed frequency. The two off-diagonal blocks have the explicit linear factors in (5). Expanding by the first row and column gives

\[
\det\mathcal B_\theta=O\bigl(\lambda^{2(l-1)}\bigr),
\tag{7}
\]

without assuming invertibility of the optical block. This argument retains the full \(l\)-dimensional determinant.

Write

\[
\det\mathcal B_\theta=(-1)^l sP(s,\lambda),
\qquad s=\theta(1-\theta).
\tag{8}
\]

The prior reflection and acoustic identities give \(\deg_sP\le l-1\). In fact \(P\) is monic of degree \(l-1\): the leading frequency term of \(\mathcal B_\theta\) is \(\theta^2I\), and \((-1)^ls^l\) has leading term \(\theta^{2l}\). For fixed nonzero \(s\), (7) gives the same coupling growth bound for \(P\). Interpolation at \(l\) fixed distinct nonzero frequencies transfers the finite-coupling boundedness and infinity estimate to every coefficient of \(P\), including the endpoint coefficient \(P(0,\lambda)\).

## Complete branch norm

Let the relative stationary coefficient algebra over \(\mathbb Q(\lambda)\) have generic dimension \(d\), and retain all its states with algebraic multiplicity. Since (8) is invariant under common root scaling, it is an element of that algebra. Its norm

\[
\mathcal N(s,\lambda)=\operatorname{Norm}\bigl(P(s,\lambda)\bigr)
\tag{9}
\]

is rational in \(\lambda\) and polynomial in \(s\). The relative-collision bound shows that none of its algebraic branch factors has a pole at a finite coupling. Hence every apparent finite denominator in the rational norm is removable, and

\[
\mathcal N\in\mathbb Q[s,\lambda].
\tag{10}
\]

This cancellation includes frame and primitive-coordinate factors. It is a statement about the normalized determinant \(\det H/\det K\); a norm of \(\det H\) alone retains the additional multiplication-map factor.

Root inversion sends \(\lambda\) to \(-\lambda\) and permutes the complete stationary family. In the normalized matrix, its zero-frequency part is unchanged and its frequency-linear off-diagonal entry transforms as

\[
\frac{w_j^{-1}}{w_i^{-1}-w_j^{-1}}
=\frac{w_i}{w_j-w_i}.
\]

Consequently the entire matrix is transposed at the same frequency, so its determinant is unchanged. The complete norm is therefore even in \(\lambda\), whether or not an individual chiral branch is even. Thus

\[
\mathcal N\in\mathbb Q[s,u],\qquad u=\lambda^2.
\tag{11}
\]

There is also a total-degree bound. Scale \(\lambda=R\lambda_0\) and \(\theta=R\theta_0\), with nonzero generic constants. Every entry of \(\mathcal B_\theta\) is \(O(R^2)\); its determinant is \(O(R^{2l})\), while \(s=\theta(1-\theta)\) is of order \(R^2\). Consequently each branch factor \(P\) is \(O(R^{2(l-1)})\), and the norm is \(O(R^{2d(l-1)})\). Since (11) is polynomial and both \(s,u\) scale quadratically, this proves

\[
\boxed{\deg_{(s,u)}\mathcal N\le d(l-1).}
\tag{12}
\]

For \((n,k)=(3,5)\), the complete relative family has \(d=7\), \(l=8\), so

\[
\boxed{\mathcal N(s,u)\in\mathbb Q[s,u],\qquad
\deg_{(s,u)}\mathcal N=\deg_s\mathcal N=49,\qquad
[s^{49}]\mathcal N=1.}
\tag{13}
\]

The equality follows because the product of the seven monic degree-seven branch factors has leading term \(s^{49}\). Equivalently, if
\(\mathcal N(s,u)=\sum_{a=0}^{49}c_a(u)s^a\), then
\(c_{49}=1\) and \(\deg_uc_a\le49-a\). Thus fifty distinct exact coupling-square nodes suffice to reconstruct the whole norm, with the coefficientwise smaller degree bounds providing additional exact constraints. Nodes at poles of a chosen coordinate frame must be omitted even though the physical norm itself has no pole.

No degree-forty-nine expansion is required to establish this bound. It made the exact fifty-node reconstruction of the complete norm possible. Zero exclusion is a separate conclusion, now supplied for this family by the [completed all-frequency Hurwitz certificate](finite-beta-fraction-free-hurwitz-bloch-certificate-42.md) and the [all-frequency Bloch theorem](finite-beta-three-minority-all-frequency-bloch-42.md). The [branchwise Bernstein criterion](finite-beta-branchwise-bernstein-bloch-certificate-42.md) remains an alternative sufficient test for a selected branch or another compact coupling path.
