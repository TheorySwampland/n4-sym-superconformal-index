# Signed bound for the first deficit-two nome layer

Continuation: [the diffuse-root estimate](double-scalar-nome-diffuse-root-bound.md) and [sparse-root closure](double-scalar-nome-sparse-root-closure.md) extend this compact-chart result to the full original-root torus under fixed global radial gaps. The estimate remains specific to the first pure-p nome layer.

Date: 2026-10-20. The complete deficit-two principal part at \(pt^2=1\) admits a signed compact-core estimate with a fixed number of boundary rows. At fixed temperature and in the isolated parameter patch specified below, its normalized size is at most \(N^C\exp(C_\beta N)\). This includes the two-horizontal-row contact current, the horizontal–vertical term, and the three-box horizontal row with their original coefficients. No cancellation between these three shape classes is needed for this upper bound.

The conclusion is for the actual common compact original-root chart. It is not uniform in successive nome depth, through additional nome intersections, or on the complementary root region. In particular it does not supply a nome-layer summation.

The input current, including the scalar Jacobian, is [complete deficit-two principal part](double-scalar-deficit-two-nome-principal-part.md). The finite-matrix input is [compact light core](squashed-geronimus.md); the elementary finite-clearing extension used here is proved below. The source remains the full physical gamma density. Central and diffuse filters are paired on this same current before its normal jet is taken.

## Parameter patch and statement

Write

$$
p=e^{2\pi i\sigma},\qquad q=e^{2\pi i\tau},\qquad
s=\sqrt{\sigma\tau},\qquad b=\sqrt{\sigma/\tau},
\qquad t_0=-p^{-1/2},
\tag{1}
$$

with small positive temperature, angular periods in a fixed upper-half-plane sector, and \(b\) in the small neighborhood allowed by the compact-core theorem. For this one-layer estimate fix the periods away from a real ratio:

$$
|\operatorname{Im}b^2|\ge\eta_b>0.
\tag{2}
$$

The constant \(\eta_b\) is fixed before rank grows. This avoids a separate confluent-source argument in this note.

Keep a fixed positive gap between the first \(p\) and \(q\) normal layers. One convenient choice is

$$
1-\eta_2
\le \frac{\operatorname{Im}\sigma}{\operatorname{Im}\tau}
\le 1-\eta_1,
\qquad 0<\eta_1<\eta_2\ll1.
\tag{3}
$$

The periods and chemical parameters vary over a sufficiently small compact patch satisfying these strict margins. Choose the additive chemical lifts

$$
\Delta_t=\frac{1-\sigma}{2},\qquad
\Delta_u=d_u+O(\beta),\qquad
\Delta_w=1+\sigma+\tau-\Delta_t-\Delta_u,
\tag{4}
$$

where, for example, \(d_u\) lies in a compact subinterval of \((0.15,0.22)\). The imaginary \(O(\beta)\) displacement of \(\Delta_u\) may have either sign. Thus an exterior \(u\)-radius is allowed. The three real heavy phases stay near \((1/2,d_u,1/2-d_u)\); every noncentral argument in the finite deficit-two factors below has a strict bracket margin. Decrease the patch to avoid the additional scalar and nome sheets excluded in the principal-part note.

This is the phase patch of the length-two first nome wall. It is not the cubic chemical phase.

Use the permutation-invariant common original-root chart of [common mean](double-scalar-common-mean.md): after removing the common mean, its \(r=N-2\) real offsets lie in one fixed interval and obey their original affine trace. Take its halfwidth \(L>0\) sufficiently small compared with the heavy bracket margins, and then take \(\beta\) sufficiently small compared with \(L\). Its inherited boundary is retained. The chart does not vary with

$$
h=1-pt^2.
\tag{5}
$$

Let \(A_{-2}^{\mathrm{cmp}}\) and \(A_{-1}^{\mathrm{cmp}}\) be the two coefficients of the complete physical pairing in that note. They include the original factorials. Let \(\mathfrak M_N\) be the nonzero rank-\(N\) central modular reference, with the original abelian divisor included if the current is expressed for \(SU(N)\). Up to the fixed orientation convention, its exponential part is

$$
\mathfrak M_N
=\exp\!\left[
-\frac{\pi i(N^2-1)\Delta_t\Delta_u\Delta_w}{\sigma\tau}
\right].
\tag{6}
$$

A fixed nonzero scalar independent of \(N\) can be included in this definition without changing the statement. There are constants depending on the fixed patch, \(L\), and temperature, but not on \(N\), such that

$$
\boxed{
\frac{|A_{-2}^{\mathrm{cmp}}|+
      |A_{-1}^{\mathrm{cmp}}|}
     {|\mathfrak M_N|}
\le C_\beta N^C e^{C_\beta N}.
}
\tag{7}
$$

Consequently the actual logarithmic scalar polar coefficient satisfies

$$
\boxed{
\left|
\frac{\mathcal R_{2,\mathrm{cmp}}}{\mathfrak M_N}
\right|
\le C_\beta N^C e^{C_\beta N},
\qquad
\mathcal R_{2,\mathrm{cmp}}
=-\frac12(A_{-1}^{\mathrm{cmp}}+A_{-2}^{\mathrm{cmp}}).
}
\tag{8}
$$

The last equality uses \(dt/t=-dh/[2(1-h)]\). There is one scalar Jacobian, not one Jacobian per horizontal row.

## The actual finite-border core

The following immediate extension of the triangular proof is useful here. Fix the compact segment, enlarged saddle box, narrow endpoint rectangles, and analytic-source width of the compact-core theorem. Let a one-body weight \(W(x;Z)\) depend holomorphically on a fixed number of external parameters \(Z\) near their actual real intervals. Suppose that:

* \(W\) is holomorphic and bounded by \(e^{B_\beta}\) on the actual segment and its narrow endpoint rectangles.
* A Laurent polynomial \(P=P_+P_-\), with constant term one in each one-sided factor and total degree \(d_*\), makes \(PW\) holomorphic on the whole enlarged saddle box.
* \(PW\) there and on the contour rectangles, and the fixed-width coefficient norms of \(P_\pm\), are bounded by \(e^{B_\beta}\).
* The degree \(d_*\) and bound \(B_\beta\) are independent of rank.

Surplus zeros of \(P\) and zeros of \(W\) are harmless. No reciprocal polynomial is used.

For the actual moment matrix \(\mathsf X\), multiplication by the two triangular matrices still gives exactly

$$
\det\mathsf X=\det(\mathsf Y+\mathsf E),
\qquad
\operatorname{rank}\mathsf E\le d_*.
\tag{9}
$$

Here \(\mathsf Y\) has the analytic weight \(PW\), and \(\mathsf E\) uses the same raw endpoint moments as in equations (14)–(16) of the compact-core theorem. Its proof uses only polynomial degree, coefficient bounds, cleared holomorphy, and bounds on the actual contour. It does not use a hyperbolic-gamma representation after those properties have been established.

The analytic-matrix exterior estimate charges \(mB_\beta\). The \(d_*\) raw boundary directions cost at most \(C_\beta m\), and their field dependence is \(C d_*X\), where \(X=F+G\) is the original one-body source norm. Thus, for rank \(m=N-O(1)\) and Gaussian level \(M=N+O(1)\),

$$
\left|
\frac{J_{m,M}^{T}
[W e^{\sum_j(g_j+k_j)}]}
{Z_{SU,M,b}^{\infty}}
\right|
\le
\exp\!\left[
C_\beta N+C(1+F^2+G^2)+C d_*X
\right].
\tag{10}
$$

The real affine trace \(T\) and its Fourier line are the inherited ones. The high-FI part follows from the same narrow contour shift with both endpoint curtains retained. The \(mX\) bound used only in that tail is absorbed by its negative quadratic-rank Gaussian term, exactly as in equation (26) of the compact-core theorem. It does not replace the \(d_*X\) allowance in (10).

This proves (10) for these actual weights, rather than postulating a norm bound for a general analytic insertion in a completed Chern–Simons integral.

## Exact clearing of the horizontal theta factor

Put

$$
z=e^{2\pi i(a-\xi)},\qquad
\xi=-isx,\qquad Z=e^{2\pi bx}.
\tag{11}
$$

The wall spectator factor is

$$
S(z)=
\frac{\theta(uz/p;q)\theta(ut_0/z;q)}
     {\theta(z/p;q)\theta(t_0/z;q)}.
\tag{12}
$$

The second denominator is heavy in the chosen central patch. The zeros of the first denominator are

$$
\xi=a-\sigma-k\tau-m,\qquad k,m\in\mathbb Z.
\tag{13}
$$

On the entire enlarged saddle box, the actual segment, and its narrow rectangles, only \(m=0\) can occur after \(L\) and \(\beta\) have been chosen as above. The normal size of those domains bounds \(k\) whenever necessary; a nonzero integer shift remains outside their small physical real strip.

The single Laurent factor

$$
\boxed{
P_a(Z^{-1})
=1-\exp\!\left(\frac{2\pi i(a-\sigma)}{\tau}\right)Z^{-1}
}
\tag{14}
$$

vanishes at every zero in (13) with \(m=0\). Indeed \(s/\tau=b\), so it equals

$$
1-\exp\!\left(\frac{2\pi i(a-\xi-\sigma)}{\tau}\right).
\tag{15}
$$

It therefore clears the entire nearby \(q\)-lattice at once, in the existing moment alphabet \(Z\). This is also the sine factor in the Jacobi modular transformation, but no choice of its nonzero Gaussian prefactor is needed for the clearing argument.

Condition (3) separates (13) from the real physical line and its sufficiently narrow rectangles. Consequently \(S\) is bounded there, while \(P_a S\) is holomorphic on the enlarged box. Compactness at fixed temperature supplies all bounds \(B_\beta\) required above, uniformly for real anchors and small independent anchor perturbations. Two horizontal rows require degree two in (14), with multiplicity retained if their anchors coincide.

The row–row theta factor \(R\) has the same fixed normal gaps as an external function. Its value \(R(1)=V_2^2\) is finite and generally nonzero. The estimate does not restore a diagonal zero that the nome limit has removed.

The three-box spectator has the canceled form

$$
S_3(z)=
\mathfrak K(z)
\frac{\theta(ut_0z/p;q)\theta(u/z;q)}
     {\theta(t_0z/p;q)\theta(1/z;q)}.
\tag{16}
$$

The apparent central denominator is removable by the exact vector identity

$$
\frac1{\Gamma(z)\Gamma(z^{-1})}
=-z^{-1}\theta(z;p)\theta(z;q),
\qquad
\theta(z^{-1};q)=-z^{-1}\theta(z;q).
\tag{17}
$$

Thus (16) is an admissible analytic one-body weight after cancellation.

The vertical spectator requires a slightly larger fixed clearing degree. Its factor \(1/\Gamma(z)\), taken by itself, has poles at \(z=p^{a+1}q^{b+1}\) off the physical line. Some can lie in the enlarged saddle box. Clear them before invoking (10): only a fixed number of \(p\)-layers can enter that box, because both nome normals are positive. For each such layer \(j\), a factor

$$
1-\exp\!\left(\frac{2\pi i(a-j\sigma)}{\tau}\right)Z^{-1}
\tag{18}
$$

clears its full \(q\)-lattice. Every other numerator gamma argument in the vertical spectator is heavy on the patch. This gives a degree \(d_*\) independent of \(N\). A claim of a universal degree two, or of retained rank exactly \(N-8\), would overlook these inverse-gamma poles.

The same construction applies when a fixed number of ordinary core roots have been exposed: their full \(\mathfrak K\) interactions are analytic after the vector factors are grouped as in (17). All external-only factors remain literal physical factors.

## Source and reference

For distinct heavy chemical lifts, equation (29) of [squashed core](squashed-core.md) is read with the sum of the three chiral contributions in place of its displayed factor three. The compact bracket margins in (4), the small core width, and (2) give an exponentially decaying separate coefficient norm. Negative \(O(\beta)\) imaginary parts of \(\Delta_t\) or \(\Delta_u\) do not remove these heavy transformed-annulus margins.

In particular the exact core remainder has the same quadratic coefficients as the full physical density:

$$
\mathcal R_{\mathrm{core}}
=
\sum_{\omega,m}a_{\omega,m}
\bigl(p_{\omega,m}^{\mathrm{core}}
      p_{\omega,-m}^{\mathrm{core}}-\text{diagonal scalar}\bigr).
\tag{19}
$$

Every cross term, exposed-slot source value, and corresponding diagonal scalar remains in the literal external or one-body factor. Factoring the existing \(\mathfrak K\) products in this manner is an exact split of the physical source. It is not a substitution of an independently chosen rank-\(m\) source for the original one. In particular the full gamma telescoping is performed before this source estimate: the attached-slot contributions are already in the exact theta or gamma weights (12), (16), and (18). No estimate of uncanceled modular fields at a far attached slot, and no extension of the original local source tube to that slot, is assumed.

Apply finite-mode Gaussian decoupling to the unchanged coefficients in (19), retaining its exact diagonal scalar. The finite number of exposed ordinary original roots and the degree \(d_*\) in (10) add at most \(C(1+d_*)X\); they add no \(NX\) term. The attached-slot cross factors just described are kept deterministically in the one-body weight, rather than estimated through separate field values. The source expectation therefore gives

$$
\mathbb E\exp\!\left[
C(1+F^2+G^2)+C(1+d_*)X
\right]
\le C_\beta.
\tag{20}
$$

This estimate is obtained before any normal source derivative.

If the literal core modular split first produces level \(m\), rewrite its Gaussian exactly at level \(N\):

$$
e^{-\pi im\sum x_j^2}
=e^{-\pi iN\sum x_j^2}
\prod_j e^{\pi i(N-m)x_j^2}.
\tag{21}
$$

Since \(N-m=O(1)\), the final product is an admissible analytic numerator with fixed-temperature bound. The affine trace scalar is retained. No Fourier-line displacement is introduced by (21).

All remaining scalar comparisons with \(\mathfrak M_N\) cost \(e^{C_\beta N}\): the exact modular scalar is quadratic in rank, the rank differs from \(N\) by a fixed number, and its linear-rank Cartan and transported-measure factors are fixed at the chosen temperature. The pure normalization is always the explicit nonzero \(Z_{SU,N,b}^{\infty}\); no smaller-rank interacting determinant is divided out.

It follows from (10)–(21) that each regular signed core factor, including small independent physical displacements of its fixed external alphabet, obeys

$$
\|\mathcal G\|_{\rho}
\le |\mathfrak M_N|\,N^C e^{C_\beta N},
\qquad \rho=c_\beta>0.
\tag{22}
$$

The radius can be chosen as a fixed small multiple of \(\beta\) and the gaps in (2)–(3). Cauchy's bound for one external derivative then costs only \(\rho^{-1}\), after the signed core and its original source expectation have been estimated.

## The physical jet exposes at most two roots

Use \(n=N-4\), and the physical \(H_0,H_1\) of the principal-part note. Its exact identity is

$$
H_1=H_0\left[
2g_A+ng_c+g_U
+\sum_{a=1}^{2}\sum_{j=1}^{n}g_S(v_a/y_j)
+\sum_{i<j}g_K(y_i/y_j)
\right].
\tag{23}
$$

The first three terms are external functions or scalar multiples. For a \(g_S\) term, expose that one root \(y_j\) before the core integral. For a \(g_K\) term, expose the two roots \(y_i,y_j\). The remaining full physical pair factor is respectively \(\mathfrak K_{n-1}\) or \(\mathfrak K_{n-2}\). Every interaction of an exposed root with the retained roots is a literal one-body factor already covered above.

Thus the first jet requires at most two additional exposed original roots. Before the finite moment boundary rows, the signed core rank is at least \(N-6\). After them, it is at least \(N-6-d_*\). The number of terms is \(O(N^2)\). The logarithmic derivatives in (23) are evaluated only after their canceled physical gamma products have been formed, as prescribed in the principal-part formula.

This finite exposure avoids estimating a scalar \(h\)-derivative by a rank-dependent source supremum or differentiating an unrelated smaller-rank partition function.

## The contact is a fixed-sum divided difference

The only singular first-order normal operator still present in \(J_1\) is

$$
\mathcal C_+(e^{2\pi i(v-y)})
=-\frac12+\frac i2\operatorname{PV}\cot\pi(v-y)
+\frac12\delta(v-y).
\tag{24}
$$

Here \(v,y\) denote additive original-root angles. Expose the root \(y\) before the remaining signed core pairing. The actual common chart and its affine trace are invariant under exchanging these two original labels. Hence, for the literal physical density \(F\),

$$
\left\langle
\operatorname{PV}\cot\pi(v-y),F(v,y)
\right\rangle
=\frac12
\left\langle
\cot\pi(v-y),F(v,y)-F(y,v)
\right\rangle.
\tag{25}
$$

No boundary term is omitted in (25): this is relabeling on the same finite domain, not integration by parts.

The difference quotient has the exact representation

$$
\frac{F(v,y)-F(y,v)}{v-y}
=
\int_0^1
(\partial_v-\partial_y)
F\bigl(y+\theta(v-y),\,v-\theta(v-y)\bigr)\,d\theta.
\tag{26}
$$

The interpolation stays in the original interval and keeps \(v+y\) fixed. Therefore the affine trace and the original Fourier factor stay fixed throughout. No \(\lambda\)-factor is generated. The multiplier \((v-y)\cot\pi(v-y)\) is bounded on the chosen compact chart.

After factoring the same retained \(\mathfrak K_{n-1}\), (26) is a first external derivative of its actual signed core function. Apply (22) and Cauchy's estimate only at this point. This bounds the PV term by the same \(N^C e^{C_\beta N}\) allowance.

The delta part of (24) exposes the same one core root and identifies its position with the anchor. It does not remove that original root from the Fourier bookkeeping: the merged location has multiplicity two. The separate \(v_1=v_2\) delta term in \(J_1\) likewise keeps two original marks and the complete two-row alphabet. Its regular density is covered by (22), including the generally nonzero \(R(1)\).

The trace/contact coarea factors and the original Weyl factors are retained. With only a fixed number of identifications, their comparison contributes at most a fixed power of \(N\). The theorem's endpoint curtains still belong to the same original interval. A moving clipping chart would require its additional face derivative; the common chart used here is stationary in \(h\).

## Assembly

For \(n=N-4\), the complete coefficients are

$$
A_{-2}^{\mathrm{cmp}}=\frac{J_0}{2!\,n!},
\qquad
A_{-1}^{\mathrm{cmp}}
=\frac{J_1}{2!\,n!}
+\frac{L_{H,V}}{n!}
+\frac{L_3}{(N-3)!}.
\tag{27}
$$

The preceding arguments bound \(J_0,J_1\) with these inherited factorials. The horizontal–vertical and three-box densities use the corresponding finite-cleared one-body weights in (12), (16), and (18), so the same signed-core estimate applies directly. The finite shape count, the \(O(N^2)\) first-jet count, and the fixed-rank factorial and coarea comparisons yield (7).

The contact coefficients do not have to vanish after the three terms in (27) are combined. They are already bounded finite-border operators on the same physical source, affine trace, and relative chart. Equation (8) follows with the exact scalar Jacobian.

The result gives a concrete fixed-temperature first-layer bound. A bound uniform as the nome depth grows would additionally have to control the growing clearing degree, changing parameter gaps, and higher normal current order. None of those uniform estimates follows from (7).
