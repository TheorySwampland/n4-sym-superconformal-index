# Parity-resolved canonical coefficient at the quarter root

Date: 2026-10-28. Eighth analytic batch. Status: an exact single-coefficient two-species representation and an evaluated complete even-source reference. The full physical odd-source completion, and hence the requested quarter-root pressure, remain open.

The root guide, full unit entry, current report, and the seventh-batch signed-amplitude and canonical-comparison notes were read. No AGENTS2, delegation, numerical exploration, report edit, commit, or independent review was used.

The new evaluated statement is for the zero-odd-pair-source component of the original marked integral, with the complete original singlet factor held unmarked. It is not identified with the full physical index. On the scalar slice \(x=ir\), its amplitude is uniform in every physical transverse phase, through every integer rank, and includes all Gaussian fields of the retained even source.

## Exact parity block

Let \(x=ir\), \(0<r<1\), and put \(y=x^2=-r^2\). Use the original physical fugacities

\[
 |u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\]
\[
 f_m=x^m+g_m,\qquad
 g_m=(1-x^m)h_m,
 \qquad
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
 \tag{1}
\]

For a complete analytic Laurent Gaussian field \(V(z)\), let
\(F(z)=e^{V(z)}\), \(w=z^2\), and define

\[
 E(w)=\frac{F(z)+F(-z)}2,
 \qquad O(w)=\frac{F(z)-F(-z)}{2z}.
 \tag{2}
\]

Both are single-valued Laurent functions of \(w\). The unitary identification
\(H^2_z=H^2_w\oplus zH^2_w\) gives the exact block operators

\[
 D_x=\begin{pmatrix}D_y&0\\0&xD_y\end{pmatrix},
 \qquad
 T_z(F)=
 \begin{pmatrix}T(E)&T(wO)\\T(O)&T(E)\end{pmatrix}.
 \tag{3}
\]

This preserves the Hardy boundary. In fact, if \(S\) is the shift on \(H^2_w\), then

\[
 \boxed{T(wO)=ST(O)+|0\rangle\langle b_O|,
 \qquad (b_O)_j=O_{-j-1}.}
 \tag{4}
\]

The first row in (4) is not optional. Analyticity of the full source makes it a bounded rank-one operator.

Set \(D=D_y\), \(A_s=I+sDT(E)\), and \(B_s=I+sxDT(E)\). Whenever the displayed inverses exist, Schur complementation gives

\[
 \boxed{
 \det(I+sD_xT(F))
 =\det A_s\det B_s\,\det(I-\mathcal R_s),}
 \tag{5}
\]
\[
 \mathcal R_s=s^2xB_s^{-1}DT(O)A_s^{-1}DT(wO).
 \tag{6}
\]

Near \(s=0\), (5) is an ordinary analytic identity, and its canonical coefficient is finite. Elsewhere it is continued as the full determinant identity, with apparent poles canceling in the product. The physical operation remains one coefficient \([s^N]\) of the entire right side, followed by its fixed-rank Gaussian average. No product of separately extracted or separately averaged grand determinants is substituted for it.

Writing \(V=V_{\mathrm e}+V_{\mathrm o}\) by Fourier parity, the symbols are

\[
 E=e^{V_{\mathrm e}}\cosh V_{\mathrm o},
 \qquad zO=e^{V_{\mathrm e}}\sinh V_{\mathrm o}.
 \tag{7}
\]

In particular, deleting \(\mathcal R_s\) while retaining \(E\) does not delete the odd source: every even power of \(V_{\mathrm o}\) remains in its diagonal symbol. The factor in (6) is a return operator with the same odd field, rather than an independent bath.

## Complete even-source reference

Define the original marked family with only the odd pair-source occurrences marked:

\[
 I_N^{(\lambda)}
 =e^{-\sum_m f_m/m}
 \int_{U(N)}
 \exp\left[
 \sum_m\frac{x^m}{m}|P_m|^2
 +\sum_{m\ {\rm even}}\frac{g_m}{m}|P_m|^2
 +\lambda\sum_{m\ {\rm odd}}\frac{g_m}{m}|P_m|^2
 \right]dU.
 \tag{8}
\]

The complete original \(SU(N)\) subtraction is unmarked. Thus \(I_N^{(1)}\) is the physical index and \(I_N^{(0)}\) is its exact zero-odd-pair-source Taylor component. All fugacity dependencies, including \(q=xuv/p\), remain physical in both functions.

Put \(G=\sum_mg_m/m\), \(D_N(x)=\prod_{j=2}^N(1-x^j)\), and

\[
 Z_{\mathrm e}=\prod_{m\ge1}(1-h_{2m})^{-1}.
 \tag{9}
\]

If \(r_N=e^{-\delta_N}\), \(\delta_N\to0\), and \(N\delta_N^2\to\infty\), then

\[
 \boxed{
 D_N(ir_N)I_N^{(0)}(ir_N,u,v,p)
 =e^{-G}Z_{\mathrm e}\,[1+o(1)],}
 \tag{10}
\]

uniformly over all physical transverse phases at \(t\le1/4\), through every integer rank. The product \(Z_{\mathrm e}\) is uniformly bounded above and away from zero. Equation (10) is an actual signed Gaussian-averaged canonical amplitude for the marked component (8), not a fixed-field limit.

This result is restricted to the scalar slice \(x=ir_N\). It does not by itself control a positive-width quarter-root arc or a four-charge Cauchy integral.

## Shared Gaussian and rank convolution

With odd fields absent, \(O=0\) and \(E=e^{V_{\mathrm e}}\). The even Gaussian field becomes a scalar field on the coarse circle:

\[
 V_{\mathrm e}(w)=\sum_{m\ge1}
 \sqrt{\frac{(1-y^m)k_m}{m}}
 (\xi_mw^m+\overline{\xi_m}w^{-m}),
 \qquad k_m=\frac{h_{2m}}2.
 \tag{11}
\]

The same field occurs in both species. Let

\[
 a_j(y)=\frac{y^{j(j-1)/2}}{(y;y)_j},
 \qquad
 F_j(y;\xi)=
 \frac{[s^j]\det(I+sD_yT(e^{V_{\mathrm e}}))}{a_j(y)},
 \quad F_0=1.
 \tag{12}
\]

The exact single canonical coefficient in (3) gives

\[
 \boxed{
 D_N(x)I_N^{(0)}
 =e^{-G}\sum_{j+k=N}w_{N,j}\,\mathbb E[F_j(y;\xi)F_k(y;\xi)],}
 \tag{13}
\]
\[
 w_{N,j}=\frac{a_j(y)x^ka_k(y)}{a_N(x)},
 \qquad \sum_{j=0}^Nw_{N,j}=1.
 \tag{14}
\]

The last equality is the scalar identity
\((-s;y)_\infty(-xs;y)_\infty=(-s;x)_\infty\), using \(y=x^2\).
Gaussian integration in (13) is shared; replacing it by \((\mathbb EF_j)(\mathbb EF_k)\) would change the source. Equivalently its coupled integral contains
\(\exp[\sum_m(1-y^m)h_{2m}|P_m(U)+P_m(V)|^2/(2m)]\).

The weights in (14) retain their phases. Their total variation has the useful exact bound

\[
 \sum_{j=0}^N|w_{N,j}|
 \le B_N:=\frac{|(x;x)_N|}{(r;r)_N}
 \le e^{A_0/\delta},\qquad A_0=1+\frac{\pi^2}{6}.
 \tag{15}
\]

Indeed \(|a_j(-r^2)|\le a_j(r^2)\), and the positive convolution with the extra \(r^k\) is \(a_N(r)\). The last bound is the complete Euler-product comparison from the canonical helper.

There is stronger suppression for unbalanced rank splits. With \(d=j-N/2\), the exact radial factor in \(|w_{N,j}|\) is
\(r^{2d^2-d}\). Bounding the remaining products gives

\[
 \sum_{j\notin[N/4,3N/4]}|w_{N,j}|
 \le(N+1)\exp\left[-\frac{\delta N^2}{8}
                  +\frac{\delta N}{2}+\frac{A_0}{\delta}\right].
 \tag{16}
\]

Thus balanced species dominate the scalar coefficient up to an explicit absolute error; no individual species rank is silently fixed to \(N/2\).

## Full Gaussian estimate for both species

For \(y=-r^2\), the scalar measure is positive. Its Hall–Littlewood evaluation operator obeys \(0\le C_j(y)\le(1+r^2)I<2I\) and \(\|C_j(y)-I\|\le1\), as proved in [extensive-trace.md](../work/extensive-trace.md). The complete coherent estimate in [quarter-root-signed-amplitude.md](../work/quarter-root-signed-amplitude.md) therefore gives

\[
 |F_j(y;\xi)|\le2e^{Q(\xi)},\qquad
 Q=\sum_m\kappa(k_m)|\xi_m|^2,
 \quad \kappa(z)=\frac{|z|+\operatorname{Re}z}{2}.
 \tag{17}
\]

The stable fixed-field value is
\(E_\infty(\xi)=e^{\sum_m k_m|\xi_m|^2}\), whose squared shared Gaussian mean is exactly \(Z_{\mathrm e}\).

Define

\[
 S_0=\sum_m|k_m||\xi_m|^2,
 \qquad S_2=\sum_m2^m|k_m||\xi_m|^2.
\]

The actual physical even source has

\[
 |h_{2m}|\le\frac{6t^{2m}}{(1-t^{2m})^2}
 \le\frac{512}{75}\,16^{-m}.
 \tag{18}
\]

Consequently the entire Gaussian products satisfy the explicit bounds

\[
 \boxed{\mathbb Ee^{S_0+Q}\le e,\qquad
        \mathbb Ee^{S_2+Q}\le e^2.}
 \tag{19}
\]

For the first inequality, the coefficients are at most \(|h_{2m}|\), whose maximum is \(32/75\) and sum at most \(512/1125\); the logarithm of their Gaussian product is at most \(512/645<1\). For the second, the coefficients are at most

\[
 \frac{256}{75}(8^{-m}+16^{-m}),
\]

whose maximum is \(16/25\) and whose sum is \(5632/7875\). Its product logarithm is at most \(5632/2835<2\). These bounds integrate all fields, including macroscopic and rarer realizations.

For clarity, the coherent finite-rank error is controlled without a random-determinant asymptotic. Let \(P_D\) project onto symmetric-function degree at most \(D\). Then

\[
 \|(C_j(y)-I)P_D\|
 \le\exp(D r^{2(j-D+1)})-1=:\epsilon_{j,D},
\]
\[
 |F_j-E_\infty|
 \le\epsilon_{j,D}e^{S_0}+2^{-(D+1)}e^{S_2}.
 \tag{20}
\]

The first bound uses the exact rank eigenvalues, and the second uses degree weighting in the complete coherent Hilbert norm. With \(D=\lfloor j/2\rfloor\), \(j\in[N/4,3N/4]\), and sufficiently large \(N\),

\[
 \mathbb E|F_jF_k-E_\infty^2|
 \le C\left(Ne^{-N\delta/4}+2^{-N/8}\right).
 \tag{21}
\]

To obtain (21), multiply (20) by the other factor's bound (17), use \(|E_\infty|\le e^Q\), and apply (19). This retains the shared Gaussian correlations.

For all ranks, (17)–(18) also give
\(\mathbb E|F_jF_k|\le4e\), and \(|Z_{\mathrm e}|\le e\).
Combining (13)–(16) and (21) proves the full estimate

\[
 \left|e^GD_N(x)I_N^{(0)}-Z_{\mathrm e}\right|
 \le C e^{A_0/\delta}
 \left[
 Ne^{-N\delta/4}+2^{-N/8}
 +(N+1)e^{-\delta N^2/8+\delta N/2}
 \right].
 \tag{22}
\]

Moreover \(|Z_{\mathrm e}|\ge e^{-512/1125}\). Thus (22) is a relative estimate after division by a uniform nonzero amplitude, and \(N\delta_N^2\to\infty\) proves (10).

## Odd return and the Hardy boundary

The remaining odd completion is already visible in one actual canonical return. Take a small first-harmonic field \(V(z)=az+bz^{-1}\). To first order in the field,

\[
 O(w)=a+bw^{-1}+O(V^3),\qquad
 T(O)=aI+bS^*,\qquad T(wO)=aS+bI.
 \tag{23}
\]

Equation (4) contributes precisely \(b|0\rangle\langle0|\) to the last operator. The first return in (6) has trace

\[
 \operatorname{Tr}\bigl(D_yT(O)D_yT(wO)\bigr)
 =\frac{ab}{1-y}+O(V^4).
 \tag{24}
\]

Therefore its contribution to the canonical \(s^2\) coefficient is
\(-xab/(1-y)\). Under the actual first-mode Gaussian contraction, \(\mathbb Eab=g_1\), this becomes \(-xg_1/(1-x^2)\), generally nonzero.

If the Hardy correction in (4) were deleted, the trace in (24) would instead be \(aby/(1-y)\). At the limiting quarter root \(y=-1\), this changes its sign. This is a finite coefficient normalization test, not a large-rank pressure conclusion.

There is a complementary all-rank first-source check. With only the first Gaussian source varied, the complete scalar canonical response has first coefficient

\[
 [g_1]F_N(x)=\frac{1-x^N}{1-x}.
 \tag{25}
\]

For the block-diagonal approximation in (5), Gaussian averaging the diagonal \(\cosh V_{\mathrm o}\) yields first coefficient \(N\). Thus the return determinant removes
\(N-(1-x^N)/(1-x)\) at that order. For the slow regulator this is a linear-rank cancellation, already before the macroscopic odd-source orders needed for the pressure problem.

## Remaining full-source obligation

The physical problem is \(\lambda=1\) in (8). The theorem (10) evaluates \(\lambda=0\), while (5)–(7) identify the exact coupled completion. The latter includes both diagonal \(\cosh V_{\mathrm o}\) terms and off-diagonal returns, with one shared canonical rank and the exact rank-one Hardy boundary correction.

Neither the complete even-source amplitude nor scalar positivity at \(y=-r^2\) makes that remaining matrix source positive. No uniform Gaussian-integrated estimate for its odd-return factor has been obtained. Analyticity in the insertion marker at each finite rank does not justify continuation of the uniform asymptotic from \(\lambda=0\) to \(\lambda=1\).

Consequently this block route supplies a fully evaluated signed reference and a precise single-coefficient completion, but no actual all-source quarter-root amplitude or pressure cap. It does not change the original coefficient-entropy conclusion.
