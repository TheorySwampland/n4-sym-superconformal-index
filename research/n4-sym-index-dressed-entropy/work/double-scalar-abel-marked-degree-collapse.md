# Abel collapse at fixed marked degree

Date: 2026-10-22. After central contour colors have one common bulk moment and a common finite-dimensional defect space, the complete Abel current with \(f\) far slots depends on Abel polynomials of degree at most \(f+H\), where \(H\) is the common defect dimension. The same statement holds for the whole resummed central-return family, including its broad spectator block. The bulk factorial remains exact, and no coefficient count proportional to the total auxiliary degree is needed.

This is a signed coefficient identity and coefficient-mass bound. Far symbols are physical contour marks, not extra matrices inserted into the central determinant. The common moment reduction is applied pointwise after fixing the actual far coordinates. The full coupled source, original Fourier marks, and physical normalization remain present. The deduction awaits independent review.

The Abel translation law is [pure annular attached current](double-scalar-annular-current.md). The family being collapsed is [central defect resummation](double-scalar-central-defect-resummation.md). The common-space determinant hypothesis and pure central truncation are [Abel finite-rank collapse](double-scalar-abel-finite-rank-collapse.md); the underlying completed-path moment interface is [finite-rank central defect](double-scalar-finite-rank-central-defect.md).

## Exact mixed coefficient

Let \(P_D\) be the Abel–Goncharov polynomial with \(P_0=1\). Work first in the commutative symmetric algebra of contour symbols. Products are paired with the original symmetric physical density after the algebraic operation. Common translation gives

\[
\boxed{
\frac{P_D(C+U_1,\ldots,C+U_D)}{D!}
=\sum_{k=0}^D
\frac{C^{D-k}}{(D-k)!}
\frac{P_k(U_1,\ldots,U_k)}{k!}.
}
\tag{1}
\]

There is no estimate or diagonal approximation in (1). In particular, a deviation of degree \(k\) uses only the first \(k\) contour colors, with their inherited order.

Introduce a far marker \(z\) and a defect marker \(w\):

\[
U_i=zF_i+wE_i.
\tag{2}
\]

The \(F_i\) are far-contour symbols. The \(E_i\) are deviations of the corresponding central moment colors from \(C\). For \(k=f+h\le D\), homogeneity in (1) gives the exact partial polarization

\[
\boxed{
[z^f w^h]\frac{P_D(C+zF_i+wE_i)_{i=1}^D}{D!}
=
\frac{C^{D-f-h}}{(D-f-h)!}
[z^f w^h]
\frac{P_{f+h}(zF_i+wE_i)_{i=1}^{f+h}}{(f+h)!}.
}
\tag{3}
\]

Thus neither the large degree \(D\) nor its ordered-composition expansion enters the marked coefficient. The common bulk retains its original normalization.

Distinct labeled far marks can be retained as well. For directions \(V^{(1)},\ldots,V^{(k)}\), the mixed directional derivative at the common diagonal satisfies

\[
\boxed{
\begin{aligned}
&[t_1\cdots t_k]\,
\frac{P_D\!\left(C+\sum_{\nu=1}^k t_\nu V_i^{(\nu)}\right)_{i=1}^D}{D!}\\
&\qquad=
\frac{C^{D-k}}{(D-k)!}
[t_1\cdots t_k]\,
\frac{P_k\!\left(\sum_{\nu=1}^k t_\nu V_i^{(\nu)}\right)_{i=1}^k}{k!}.
\end{aligned}
}
\tag{4}
\]

Using one marker for \(f\) indistinguishable far slots gives (3); using \(f\) distinct markers gives its labeled polarization. The original far \(1/f!\) must be retained when those labels are symmetrized. For example, when all \(F_i=F\) and \(E_i=E\), the right side of (3) is exactly
\[
\frac{C^{D-f-h}F^fE^h}{(D-f-h)!\,f!\,h!},
\tag{5}
\]
as required by \(P_D(A,\ldots,A)=A^D\).

## Pointwise physical interpretation

First polarize the full symmetric physical current into exactly \(f\) far slots and the remaining central slots. Fix the actual far coordinates \(Y=(y_1,\ldots,y_f)\), together with the original auxiliary fields and any external face parameters. Only then use the central moment identities

\[
\mathsf M_i(Y)=\mathsf C(Y)+\mathsf E_i(Y).
\tag{6}
\]

The matrices in (6) use the same full physical one-variable weight and the same original Fourier-marked subset. At fixed \(Y\), their common bulk and defect spaces must be independent of which contour-color assignment carried those same far coordinates. Dependence on the values of \(Y\) themselves is allowed.

Assume that the central determinant polarization annihilates every product containing more than \(H\) defect factors. A sufficient hypothesis is a common factorization \(\mathsf E_i=U V_i\) with \(\operatorname{rank}U\le H\), or a common coimage of that dimension. The more general common-pencil and mixed-image/coimage formulations are given in the linked finite-rank collapse note. Individual rank bounds for unrelated defect matrices are insufficient.

Equation (3) can now be evaluated pointwise in the same central determinant polarization algebra. All \(h>H\) terms vanish. Therefore the full \(f\)-far component is a sum of at most

\[
0\le h\le\min(H,D-f),\qquad k=f+h\le f+H
\tag{7}
\]

small-degree Abel coefficients, each paired with its correctly normalized common central bulk.

No \(F_i\) is inserted as an additional matrix in an enlarged central determinant. Its role is to retain the contour assignment of a physical far coordinate until the far integration is performed. The central truncation is applied before that integration, with the unchanged coupled source. Neither source separability nor a norm for a standalone far operator is inferred.

## Marked coefficient mass

Use the coefficient \(\ell^1\) norm in a fixed formal contour/defect basis. Suppose

\[
\|F_i\|_1\le L_F,\qquad \|E_i\|_1\le L_E.
\tag{8}
\]

The normalized Abel coefficient mass satisfies \(S_k/k!\le2^{k-1}\) for \(k\ge1\). Expanding only the small-degree polynomial in (3) therefore gives

\[
\boxed{
\left\|[z^f w^h]\frac{P_{f+h}(zF_i+wE_i)}{(f+h)!}\right\|_1
\le
2^{f+h-1}\binom{f+h}{f}L_F^fL_E^h.
}
\tag{9}
\]

The empty coefficient has mass one. The bulk \(C^{D-f-h}/(D-f-h)!\) is kept as one signed central operation, not expanded or bounded by a product of scalar activities.

Summing (9) over the range (7) costs at most

\[
(H+1)\,[\,2\max(1,L_F+L_E)\,]^{f+H}.
\tag{10}
\]

Thus bounded marker norms give exponential cost in \(f+H\) alone. If their norms are polynomial in \(D+1\), the logarithmic cost is
\[
O\bigl((f+H)\log(D+1)\bigr).
\tag{11}
\]
Expanding each \(E_i\) in a common \(H\)-element defect basis may contribute its row coefficient mass to \(L_E\); it does not restore a degree-\(D\) composition count. With a convention that keeps one common \(D!\) rather than the natural bulk factorial, the additional falling factorial is only \((D)_{f+h}\le D^{f+h}\).

## Whole resummed family

The same collapse applies before separating the former capture degree. Write every circle color in the resummed identity as

\[
M_i=C+U_i,\qquad U_i=zF_i+wE_i,
\qquad \rho=z\Pi,
\tag{12}
\]

where the complete positive primitive \(\Pi\) is a far current in the stated positive-phase geometry. Its original-root anchoring and full source are retained.

The common bulk cancels from every annular argument. Define

\[
\widehat\Delta_c=
\frac{P_c(U_p-U_{q_1},\ldots,U_p-U_{q_c})
-P_c(U_b-U_{q_1},\ldots,U_b-U_{q_c})}{c!}.
\tag{13}
\]

This is homogeneous of marked degree \(c\). The correction with its common external minus sign suppressed is

\[
\mathcal R_D=
\sum_{\substack{m,c\ge1\\m+c\le D}}
\frac{(z\Pi)^m}{m!}\,
\widehat\Delta_c\,
\frac{(C+U_R)^{D-m-c}}{(D-m-c)!}.
\tag{14}
\]

Expanding only the broad spectator power gives

\[
\boxed{
\mathcal R_D=
\sum_{k=2}^D\frac{C^{D-k}}{(D-k)!}\,\mathcal R_k^{\,0},
\qquad
\mathcal R_k^{\,0}=
\sum_{\substack{m,c\ge1,\ \ell\ge0\\m+c+\ell=k}}
\frac{(z\Pi)^m}{m!}\,
\widehat\Delta_c\,
\frac{U_R^\ell}{\ell!}.
}
\tag{15}
\]

Consequently its \(f\)-far, \(h\)-defect coefficient uses only \(\mathcal R_{f+h}^{\,0}\). In particular,

\[
m\le f,\qquad c\le f+h-m,\qquad m+c+\ell=f+h.
\tag{16}
\]

After the common defect truncation, every former capture degree satisfies \(c\le f+H-m\). This is a cancellation of the whole signed family before any large-degree composition expansion. It does not estimate separate fixed-\(c\) layer terms and then sum their absolute bounds.

There is a uniform coefficient estimate for (15). Put

\[
M=\max\!\left(1,\|\Pi\|_1,\max_i(\|F_i\|_1+\|E_i\|_1)\right).
\tag{17}
\]

Each difference in an argument of (13) has mass at most \(2M\), so \(\|\widehat\Delta_c\|_1\le(4M)^c\). Retaining the primitive and spectator factorials yields, for \(k\ge2\),

\[
\begin{aligned}
\|\mathcal R_k^{\,0}\|_1
&\le M^k
\sum_{c=1}^{k-1}4^c
\frac{2^{k-c}-1}{(k-c)!}\\
&\le(4M)^k.
\end{aligned}
\tag{18}
\]

The last inequality uses
\(\sum_{j\ge1}(2^j-1)/(4^j j!)=e^{1/2}-e^{1/4}<1\).
Hence the whole \(f\)-far correction has coefficient mass at most

\[
\boxed{(H+1)(4M)^{f+H}}
\tag{19}
\]

in the naturally normalized bulk convention. This includes all former inward-layer degrees, central-return degrees, and broad spectator deviations. There is no \(D\log N\) coefficient cost.

## Preserved operation

Equations (3) and (15) are identities of graded symmetric currents before their physical evaluation. Their application requires the actual completed angular paths and the pointwise common moment family (6). They retain the original factorials, the sign of the resummed correction, the full exceptional kernel, every physical source value, and the original Fourier-marked subset.

The common defect dimension controls only the nonbulk central insertions. The remaining central population stays inside the signed core and can be arbitrarily larger than \(H\). A norm for that core, its affine trace factor, the far integrations, and the full physical source remains a separate analytic input. The coefficient collapse supplies no replacement for those estimates.
