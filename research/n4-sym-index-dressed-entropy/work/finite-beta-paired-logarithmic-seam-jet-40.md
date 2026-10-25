# Paired control of a logarithmic seam jet

Date: 2026-10-25. The physical seam displacement
\[
A(z)=U+\kappa(z-z_j)+D\,\frac{z-z_j}{\rho(z)}
\]
has a rank-uniform discrete Jacobian response and a rank-uniform quadratic cotangent remainder, despite the non-Hölder \(1/\log\) modulus of its derivative. The proof pairs the two reflected mass-grid tails before estimating their absolute size. The finite phase offset and the actual optical, acoustic, and exact-seam placement errors have summable costs.

This extends the maximum-norm seam retraction in [endpoint refinement](finite-beta-endpoint-refinement-seam-retraction-40.md) to a shared two-sided canonical logarithmic jet plus a physical \(C^{1,\alpha}\) remainder. It does not establish that the nonlinear remainder is piecewise Hölder, has a controlled logarithmic flux jet, or is suitable for iteration in the full forcing space. The new deduction awaits separate independent review.

## Endpoint input and actual placement

Translate a selected seam to zero. The exact endpoint contour has odd reflection, so its density is even:
\[
X_N(-a)=-X_N(a),
\qquad
X_N'(a)=\frac1{N\rho(X_N(a))},
\qquad
\rho(-z)=\rho(z).
\tag{1}
\]
The derivative is with respect to the signed mass index \(a\). The two local analytic branches in (1) are related by reflection. In a fixed small endpoint neighborhood, let \(L(z)=1+\log(\delta/|z|)\). The established logarithmic estimates give
\[
|\rho(z)|\asymp_M L(z),
\qquad
|\rho'(z)|\le\frac{C_M}{|z|},
\qquad
|\rho''(z)|\le\frac{C_M}{|z|^2},
\tag{2}
\]
after harmless changes of the fixed constants. They also hold in the small relative complex neighborhoods containing the actual nearby particles.

The actual signed labels lie in \(\mathbb Z+\nu\), with \(\nu\) in the fixed finite phase catalog and bounded away from an integer. Write their unwrapped folded positions, before a common trace translation, as
\[
z_a=X_N(a)+e_a+k_a^{\,0}.
\tag{3}
\]
Here \(e_a\) contains the optical and acoustic endpoint placements, while \(k^{\,0}\) is the optional exact-seam correction of the base array. With
\[
L_a=1+\log\frac{N/M}{1+|a|},
\]
the endpoint construction gives
\[
\begin{gathered}
|X_N(a)|\asymp_M\frac{|a|}{NL_a},
\qquad |X_N'(a)|\le\frac{C_M}{NL_a},\\
|e_a|\le
\frac{C_M\log(2+|a|)}{NL_a^2},\\
\operatorname{supp}k^{\,0}\subset\{|a|\le R\},
\qquad
\|k^{\,0}\|_\infty
\le C_M\frac{Rg_0}{N(\log N)^2},
\qquad R\le(\log N)^{1/4},
\end{gathered}
\tag{4}
\]
where the pre-correction seam force \(g_0\) is bounded.

The logarithmic displacement bound in (4) follows directly from the common logarithmic tail of the [optical join](finite-beta-growing-seam-optical-matching-36.md). Outside that shrinking join window the weak periodic cell displacement has the smaller bound \(C_M/(NL_a^2)\). The acoustic profile has logarithmic growth on its permitted slow window. The last line is the exact partial seam estimate. Thus (4) does not replace the actual joined array by a perfectly reflected one. Its vector guard, bounded complete force, and bounded Gaussian and complete-source terms are retained.

## The canonical function

Put
\[
B(z)=\frac z{\rho(z)}.
\tag{5}
\]
It is odd and continuous at zero. Equations (2) imply
\[
|B(z)|\le\frac{C_M|z|}{L(z)},
\qquad
|B'(z)|\le\frac{C_M}{L(z)},
\qquad
|B''(z)|\le\frac{C_M}{|z|L(z)^2}.
\tag{6}
\]

For a fixed evaluation particle \(x=z_{a_i}\), write
\[
B_{xy}=\frac{B(x)-B(y)}{x-y}.
\tag{7}
\]
On a sufficiently small fixed endpoint neighborhood, these divided differences remain in a fixed bounded disk. If \(F\) is holomorphic on a slightly larger disk, put \(K_F=\sup|F'|\) there and define the desingularized kernel
\[
\mathcal K_{F,x}(y)
=\frac{F(B_{xy})-F(B'(x))}{x-y}.
\tag{8}
\]

The estimate needed below is
\[
\boxed{
\left|
\frac1N\sum_{\substack{a\ne a_i\\a\text{ in the endpoint patch}}}
\mathcal K_{F,x}(z_a)
\right|
\le C_MK_F.
}
\tag{9}
\]
A fixed smooth cutoff at the outer edge of the patch may be inserted. The constants are independent of rank, evaluation label, and allowed phase or remainder pattern.

## Local part of the desingularized kernel

Choose a fixed sufficiently large buffer \(B_0\), and first sum labels with
\[
|a|\le B_0\max(1,|a_i|).
\tag{10}
\]
Their physical positions have size at most a fixed multiple of \(|x|\).

For \(|y-x|\le |x|/2\), the last bound in (6) gives
\[
|B_{xy}-B'(x)|
\le
\frac{C_M|x-y|}{|x|L(x)^2}.
\tag{11}
\]
If \(y\) has comparable magnitude but is not close to \(x\), the same conclusion without the factor \(|x-y|/|x|\) follows by comparing \(1/\rho(y)\) and \(1/\rho(x)\). For \(|y|\ll|x|\), use
\[
B_{xy}
=\frac1{\rho(x)}
+\frac{y}{x-y}
\left[\frac1{\rho(x)}-\frac1{\rho(y)}\right].
\tag{12}
\]
The factor \(|y/x|\) makes the logarithmic ratio harmless. Thus throughout (10),
\[
|\mathcal K_{F,x}(y)|
\le\frac{C_MK_F}{|x|L(x)^2}.
\tag{13}
\]

There are at most \(C_M N|x|L(x)\) such labels, including the first finite set of phase-shifted sites. Their normalized contribution is at most \(C_MK_F/L(x)\). The bounds remain valid for (3), since the placement errors are small relative to the endpoint radii and the local complex derivative estimates hold on their neighborhoods.

## Far part and the odd kernel

For the remaining endpoint labels, increase \(B_0\) if necessary so that \(|y|\ge2|x|\). Algebra and (2) give
\[
\left|B_{xy}-\frac1{\rho(y)}\right|
\le\frac{C_M|x|}{|y|L(y)}.
\tag{14}
\]
Consequently
\[
\mathcal K_{F,x}(y)=G_x(y)+E_x(y),
\tag{15}
\]
where
\[
G_x(y)=-
\frac{F(1/\rho(y))-F(B'(x))}{y},
\qquad
|E_x(y)|
\le C_MK_F\frac{|x|}{|y|^2L(y)}.
\tag{16}
\]

The error in (16) is absolutely summable on the actual grid. Indeed, (4) gives
\[
\frac1N\sum_{\text{far }a}
\frac{|x|}{|z_a|^2L_a}
\le
C_M\frac{|a_i|+1}{L_{a_i}}
\sum_{|a|\ge c_M(|a_i|+1)}\frac{L_a}{a^2}
\le C_M.
\tag{17}
\]

The leading kernel is odd:
\[
G_x(-y)=-G_x(y).
\tag{18}
\]
Its derivative satisfies
\[
|G_x'(y)|
\le\frac{C_MK_F}{|y|^2L(y)}
\quad(|y|\ge2|x|).
\tag{19}
\]
For example, the numerator in (16) is bounded by
\(C_MK_F[L(y)^{-1}+L(x)^{-1}]\), and the second term is no larger than the first in this far range. Differentiating \(1/\rho\) gives the same bound.

Composing with the reflected quantiles now cancels both logarithmic factors:
\[
\boxed{
\left|\frac d{da}G_x(X_N(a))\right|
\le C_MK_F\,\frac N{a^2}.
}
\tag{20}
\]

Pair the positive and negative shifted-lattice labels by reflection. Their absolute indices differ by a bounded amount depending only on \(\nu\). By (18)–(20), the normalized cost of a pair at index \(n\) is at most \(C_MK_F/n^2\). The finitely many unpaired labels at the two cutoff boundaries have bounded total cost as well. Thus the finite phase offset creates no logarithmic rank loss.

The actual placement error in (3) also has summable cost. Using (4) and (19),
\[
\frac1N
\sum_{\text{far }a}
|G_x(z_a)-G_x(X_N(a))|
\le
C_MK_F\sum_{a\ne0}
\frac{\log(2+|a|)}{a^2L_a}
+C_MK_F\frac{Rg_0}{\log N}.
\tag{21}
\]
The first sum is uniformly bounded; the second tends to zero under (4). Mean-value estimates are taken in the corresponding relative complex neighborhoods. Equations (13), (17), and (20)–(21) prove (9).

This is a paired estimate. The leading far kernel can have a divergent absolute sum, and it is not replaced by an absolute integral.

## Jacobian and nonlinear force consequences

For
\[
A(z)=U+\kappa z+DB(z)
\tag{22}
\]
in the endpoint patch, extend it periodically using fixed smooth transitions away from the seam. Suppose the complete base force is bounded. Then
\[
\boxed{
\|JA\|_\infty
\le C_M(|U|+|\kappa|+|D|)
}
\tag{23}
\]
with the obvious harmless modification when a common translation is removed.

For the rational singular part, subtract \(A'(x)\) from its divided difference. The constant coefficient multiplies the local reciprocal sum, which is bounded by the base cotangent force plus separated and analytic terms. The remaining kernel is (8) with \(F(t)=Dt\), so (9) applies. All compact-transition, nonnearest-image, Gaussian, and complete-source terms are bounded directly. Reciprocal sums are handled through the cotangent kernel; no absolute sum over all inverse first powers of integer images is used.

For the quadratic remainder, put
\[
\mathcal R(t)=\frac{t^2}{1+t}.
\tag{24}
\]
For sufficiently small \(|\epsilon|(|\kappa|+|D|)\), the rational pair remainder is exactly
\[
\frac1{x-y}\,
\mathcal R\!\left(\epsilon\kappa+\epsilon D B_{xy}\right).
\tag{25}
\]
Subtract the coefficient \(\mathcal R(\epsilon A'(x))\), whose reciprocal sum is again bounded. Apply (9) with
\[
F(t)=\mathcal R(\epsilon\kappa+\epsilon Dt),
\qquad
K_F\le C_M|\epsilon|^2(|\kappa|+|D|)^2.
\tag{26}
\]
The regular cotangent part and the complete source have bounded second derivatives on the protected tube. Therefore
\[
\boxed{
\|f(r+\epsilon A)-f(r)-\epsilon JA\|_\infty
\le C_M|\epsilon|^2
(|U|+|\kappa|+|D|)^2.
}
\tag{27}
\]

The same conclusions hold for a finite sum of such seam jets plus a controlled physical \(C^{1,\alpha}\) remainder. At an evaluation point, subtract the derivative of that remainder first. Its divided-difference error is \(O(|x-y|^\alpha)\), and its contribution is the local nearest-image sum
\[
\frac{C}N\sum_{\text{local }j}|d_{ij}|^{\alpha-1},
\]
already bounded in the refinement note. The resulting constant derivative simply replaces \(\kappa\) in (25)–(26). Separated and nonnearest-image terms are analytic and bounded.

## Relation to the forced flux jet

The [forced coarse inverse](finite-beta-coarse-forced-flux-inverse-40.md) gives a regular derivative of the form
\[
r'=\sum_j\gamma_jL_j+v,
\qquad v\in C^\alpha.
\tag{28}
\]
At a seam, finite-part matching makes \(p=q-U_j\rho\) vanish there. Locally write
\[
\rho(z)=a_\rho\log z+b_j+O(z\log z),
\qquad
p'(z)=\gamma_j^*\log z+v_j^*+O(|z|^\alpha)+O(z\log z)
\tag{29}
\]
on the reflected branches. Integrating and dividing by \(\rho\) gives
\[
\boxed{
u(z)=U_j+\kappa_j z+D_j\frac z{\rho(z)}
+A_j^{\rm reg}(z),
\qquad A_j^{\rm reg}\in C^{1,\alpha},
}
\tag{30}
\]
on slightly smaller controlled physical continuation domains. Here
\(\kappa_j=\gamma_j^*/a_\rho\), while \(D_j\) is the remaining coefficient of \(z\) after subtracting \(\kappa_jz\rho\). The \(O(z^{1+\alpha})/\rho\) remainder has a \(C^{1,\alpha}\) derivative: the logarithmic multiplier is paired with a numerator vanishing to order \(1+\alpha\).

The coefficients \(\kappa_j,D_j\) in (30) must be the same on the two reflected sides. This follows from the common logarithmic coefficient and the continuous remainder \(v\) in (28), when the physical continuation in the forced-inverse theorem is controlled. Arbitrary unrelated one-sided coefficients are not included.

The shared coefficient is substantive. For a hypothetical \(D_+\ne D_-\), the paired linear far tail contains a multiple of \(\sum 1/n\). In the pure quadratic term with \(\kappa=0\), a mismatch \(D_+^2\ne D_-^2\) leaves the model sum
\[
\sum_{1\le n\le cN}\frac1{n[1+\log(N/n)]},
\]
which grows like \(\log\log N\). Bounded derivative or separate one-sided endpoint bounds alone would not justify (23) or (27).

## Exact seam retraction and remaining norm

Add a weighted optical displacement satisfying the envelope in the refinement note. Its absolute inverse-square sum is bounded, so the mixed nonlinear term with (22) is controlled by the bounded relative strain of \(A\). The supported exact-seam correction has the same bounds as before. Consequently the nonlinear retraction theorem there remains valid for the class (30):
\[
\|k(\epsilon)\|_\infty
\le C_M\frac{R|\epsilon|}{N\log^2N},
\qquad
\|x(\epsilon)\|_{\rm strain}\le C_M|\epsilon|+o_M(|\epsilon|),
\tag{31}
\]
and
\[
\boxed{
\|f_E(r+x(\epsilon))-f_E(r)
-\epsilon\mathcal Sv_E\|_\infty
\le C_M(1+R)^2|\epsilon|^2.
}
\tag{32}
\]
For a fixed exact radius \(R=R_M\), these constants are uniform in rank. The local limiting derivative of (22) is \(\kappa_j\); its extra angular variation on the microscopic seam block is only \(O_M(1/\log N)\). Thus the seam principal inverse still uses the actual local tangent phase after the move.

Equations (27) and (32) are maximum-norm estimates. The separate [bare continuum calculation](finite-beta-logarithmic-force-modulus-40.md) shows that the same canonical jet produces a quadratic force with a \(1/\log^2\) modulus, outside every positive Hölder class. The [mixed Dini space](finite-beta-seam-dini-forcing-space-40.md) and [continuum quadratic estimate](finite-beta-continuum-logarithmic-quadratic-40.md) now accommodate that modulus in the straightened continuum problem. No corresponding uniform discrete logarithmic forcing-norm estimate has been proved here. That actual-array bound remains necessary before this paired endpoint calculation can be used as a complete discrete Newton theorem.
