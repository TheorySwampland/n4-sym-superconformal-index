# A native weighted inverse for physical strain

Date: 2026-10-25. The exact coarse-contour inverse extends to a logarithmically weighted force space. At a fixed stage it satisfies

\[
\boxed{
\|D_z u\|_{L^2(dt)}+\|u\|_{L^2(dt)}
\le C_M\|f/\rho\|_{L^2(dt)},
\qquad \mathcal L_Mu=f,
\qquad \int u\,dt=\int f\,dt=0.
}
\tag{1}
\]

Here \(dt=\rho\,dz\) is the positive physical mass measure on the exact contour. The force is arbitrary in the displayed weighted space; no analytic continuation of it is required. Formula (1) is the native continuum estimate suggested by a discrete nearest-neighbor strain norm. It does not by itself establish a discrete weighted inverse.

The proof extends the [native mass inverse](finite-beta-native-contour-mass-inverse-41.md), keeping its logarithmic flux basis and finite-part matrix. The new deductions await independent review.

## Weight and Cauchy estimate

Write \(ds=|dz|\). Positivity of the mass parametrization gives \(dt=|\rho|ds\). Define

\[
w(z)=|\rho(z)|^{-1},
\qquad \mathcal H_w=L^2(\Gamma,w\,ds).
\tag{2}
\]

At every seam, in arclength distance \(s\) from the endpoint,

\[
w(s)\asymp_M L_s^{-1},\qquad
L_s=1+\log(\delta/s),
\qquad |D_z\rho|\le C_M/s.
\tag{3}
\]

The weight is bounded above and below away from the seams. In particular both \(w\) and \(w^{-1}\) are integrable, as are all fixed powers of the endpoint logarithm. The right side of (1) is exactly \(\|f\|_{\mathcal H_w}\).

The native cotangent Cauchy operator obeys

\[
\boxed{\|\mathsf H_\Gamma g\|_{\mathcal H_w}
\le C_M\|g\|_{\mathcal H_w}.}
\tag{4}
\]

This weighted assertion can be obtained directly from the unweighted native Cauchy estimate already used in the mass inverse. Decompose a seam neighborhood into two-sided arclength annuli \(A_n\) of radii \(2^{-n}\delta\), \(n\ge0\). On \(A_n\), \(w\asymp_M(n+1)^{-1}\). For \(|n-m|\le2\), the weights are comparable and the localized operator is bounded by the unweighted Cauchy theorem. For \(|n-m|>2\), physical chord comparability bounds its kernel by the reciprocal of the larger radius. Its unweighted block norm is therefore at most

\[
\|\mathbf1_{A_n}\mathsf H_\Gamma\mathbf1_{A_m}\|_{2\to2}
\le C_M2^{-|n-m|/2}.
\tag{5}
\]

Conjugating by the weight adds \(\sqrt{(m+1)/(n+1)}\), at most \(\sqrt{1+|n-m|}\) when it exceeds one. The resulting off-diagonal block bounds have uniformly summable rows and columns. Separated seam neighborhoods and the compact bulk have bounded kernels and the same summability. This proves (4) without a new assumption about weighted Cauchy theory.

The native identities remain

\[
\mathsf H_\Gamma^2=-I+P_{\rm mean},
\qquad \mathsf H_\Gamma1=0,
\qquad D_z\mathsf H_\Gamma r=\mathsf H_\Gamma D_zr.
\tag{6}
\]

The contour-mean projection is bounded on \(\mathcal H_w\), since \(w^{-1}\) is integrable. The last identity holds on the weighted Sobolev space below by approximation from smooth periodic functions, or by the off-contour integration-by-parts argument followed by the bounded traces.

## Weighted flux domain

Use the norm

\[
\|r\|_{W^{1,2}_w}^2
=\int_\Gamma (|r|^2+|D_zr|^2)w\,ds.
\tag{7}
\]

Weighted Cauchy–Schwarz gives, on a subarc of length \(h\),

\[
|r(z)-r(z')|
\le \|D_zr\|_{\mathcal H_w}
\left(\int_{z'}^z w^{-1}ds\right)^{1/2}
\le C_M\|r\|_{W^{1,2}_w}
\sqrt{h\log(e/h)}.
\tag{8}
\]

Thus endpoint traces are continuous and the embedding into continuous functions is compact. Smooth periodic functions are dense: after subtracting the local endpoint trace, a cutoff at scale \(\epsilon\) has weighted derivative error bounded by the weighted derivative energy on \([0,2\epsilon]\), using the first inequality in (8). That energy tends to zero; ordinary approximation applies elsewhere.

A contour primitive of a zero-contour-mean \(g\in\mathcal H_w\), with its own contour mean removed, obeys

\[
\|\mathcal P_\Gamma g\|_{W^{1,2}_w}
\le C_M\|g\|_{\mathcal H_w}.
\tag{9}
\]

Equations (4), (6), and (9) give the same principal inverse as before:

\[
\mathcal T_\Gamma=-2\pi D_z\mathsf H_\Gamma,
\qquad
\mathcal T_\Gamma^{-1}g
=\frac1{2\pi}\mathsf H_\Gamma\mathcal P_\Gamma g
\tag{10}
\]

on the zero-contour-mean regular domain. Both sides are now understood in the weighted spaces.

Retain the native logarithmic flux

\[
q=q_0[U]+r,
\qquad \int_\Gamma q\,dz=0,
\tag{11}
\]

and the same finite-part condition as in the mass inverse. Its matrix \(B_0\) is unchanged: weights change the norm, not the logarithmic coefficient or the trace equation. Consider

\[
\mathscr A_w(U,r)
=\left(
\mathcal T_\Gamma r+P_0\mathcal E(q_0[U]+r),
-B_0U+(r(z_j))_j
\right).
\tag{12}
\]

The operator with \(\mathcal E=0\) is an isomorphism by (10) and invertibility of \(B_0\). The source term is compact: (8) gives compactness of the regular flux, the logarithmic component is finite dimensional, and every complete smooth-source convolution is bounded on this weighted flux space. The latter follows also from
\(\|q\|_{L^1(ds)}\le\|q\|_{\mathcal H_w}\|w^{-1/2}\|_2\).

The kernel is zero. Indeed, its regular flux equation has a piecewise bounded analytic source. Formula (10), now using the already established unweighted Cauchy bound on this source, gives \(D_zr\in L^2(ds)\). Formula (8) bounds \(r\) itself, so the kernel improves to the unweighted native domain already treated by the weak Green injectivity theorem. The displacement is directly in mass \(L^2\), because

\[
\|u\|_{L^2(dt)}^2
=\int_\Gamma|q|^2w\,ds.
\tag{13}
\]

The existing unweighted finite-part Green identity therefore applies to the kernel. Fredholm index zero gives a bounded inverse of (12).

For general physical-compatible \(f\in\mathcal H_w\), approximate by smooth bounded forces and subtract a fixed smooth mass-mean corrector so that every approximant has \(\int f_n\,dt=0\). This compatibility functional is continuous on \(\mathcal H_w\), since \(\int |\rho|^3ds<\infty\). The unweighted theorem removes the scalar contour-mean discrepancy for each approximant. Continuity of the weighted Fredholm inverse passes the identity and all weak Laurent tests to the limit. Consequently

\[
\boxed{
\|U\|+\|r\|_{W^{1,2}_w}
\le C_M\|f\|_{\mathcal H_w},
\qquad \mathcal L_M(q/\rho)=f.
}
\tag{14}
\]

This also specifies the weak domain when \(f\) is not in unweighted mass \(L^2\). Every folded Laurent test pairing remains finite.

## Physical derivative and endpoint cancellation

Near seam \(j\), put \(p=q-U_j\rho\). The finite-part condition gives

\[
p(0)=0,
\qquad \|p\|_{W^{1,2}_w}
\le C_M(\|U\|+\|r\|_{W^{1,2}_w}).
\tag{15}
\]

The cancellation of the logarithmic singularity is the same one as in the native mass theorem. From \(u=U_j+p/\rho\),

\[
D_zu=\frac{D_zp}{\rho}-\frac{pD_z\rho}{\rho^2}.
\tag{16}
\]

The first term has squared mass norm \(\int|D_zp|^2/|\rho|\,ds\). The second is bounded by
\(C_M\int_0^\delta|p(s)|^2/[s^2L_s^3]ds\). An elementary weighted endpoint estimate controls it. With \(g(s)=|p'(s)|^2/L_s\), weighted Cauchy–Schwarz yields

\[
|p(s)|^2\le C_MsL_s\int_0^s g(t)dt.
\]

Hence Tonelli's theorem and
\(\int_t^\delta ds/(sL_s^2)\le1\) give

\[
\boxed{
\int_0^\delta\frac{|p(s)|^2}{s^2L_s^3}ds
\le C_M\int_0^\delta\frac{|p'(s)|^2}{L_s}ds.
}
\tag{17}
\]

Equations (14)–(17), together with ordinary compact-bulk differentiation and (13), prove (1). The seam value \(U_j\) is retained and determined by the finite-dimensional system; it is not set to zero as an extra boundary condition.

## Discrete interpretation and limitation

For a mass mesh, set \(d_i=r_{i+1}-r_i\) with the appropriate nearest integer lift and \(a_i=Nd_i\). In a compact bulk cell \(a_i\) includes its actual within-cell spacing factor. At an endpoint \(|a_i|\asymp_M|\rho_i|^{-1}\). The proposed discrete norms are

\[
\|u\|_{\mathsf X_N}^2
=\sum_i\left|\frac{u_{i+1}-u_i}{d_i}\right|^2,
\qquad
\|f\|_{\mathsf Y_N}^2
=\sum_i|a_i f_i|^2.
\tag{18}
\]

For slowly varying acoustic fields these approximate \(N\|D_zu\|_{L^2(dt)}^2\) and \(N\|f/\rho\|_{L^2(dt)}^2\), with the cell metric included in fixed-stage constants. Thus (1) supplies the appropriate continuum estimate for a weighted discrete compactness or parametrix argument.

A full particle estimate \(\|J_N^{-1}f\|_{\mathsf X_N}\le C_M\|f\|_{\mathsf Y_N}\) still needs actual variable-cell localization and the nonzero-Bloch hypothesis. Continuum invertibility alone does not prove that estimate, nor does it show that a finite-rank residual is small in \(\mathsf Y_N\). All constants here are fixed-stage constants. No numerical worker, changed regulator, or truncated source is used.
