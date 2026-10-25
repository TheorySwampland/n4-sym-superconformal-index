# A native mass-space inverse on the exact coarse contour

Date: 2026-10-25. The exact complex coarse contour admits a bounded inverse for arbitrary trace-zero mass-\(L^2\) forcing. No analytic continuation of the forcing is required. A native Cauchy primitive inverts the regular principal operator, the logarithmic seam coefficients give a finite-dimensional extension, and the complete source is a compact perturbation. The existing weak injectivity theorem then supplies surjectivity by a Fredholm argument.

The resulting mass-space inverse is compact. It also bounds the eventual Euclidean inverse of every fixed stable microscopic cell path on this same coarse contour. The numerical bound can be selected from the coarse operator before choosing that path; only the required rank threshold depends on the frozen Bloch margin. This removes the detour dependence of the eventual Euclidean bound, but not of a microscopic strain or Schauder inverse.

The theorem is native to the exact contour and retains the complete source. It does not prove a uniform discrete mixed-Dini estimate or exact finite-rank criticality. The new deductions await separate independent review.

## Exact contour and native Hilbert space

Fix a stage \(M\ge8\) and a regulator in the allowed original family, including its continuous limiting value. Let \(\Gamma\) be the exact folded contour, with seams \(z_j=j/M\), and let

\[
\rho(z)\,dz=dt,
\qquad \int_\Gamma\rho\,dz=1.
\tag{1}
\]

The parameter \(t\) is positive mass. Write \(ds=|dz|\) for arclength. Since \(\rho\,dz\) is positive along this oriented contour,

\[
dt=|\rho|\,ds.
\tag{2}
\]

The established endpoint geometry gives a fixed-stage Lipschitz Jordan contour in the folded cylinder, a nonvanishing density, and

\[
\inf_\Gamma|\rho|=c_M>0,
\qquad
|\rho(z)|\asymp_M1+|\log|z-z_j||
\quad\text{near }z_j.
\tag{3}
\]

In particular \(\rho\in L^p(ds)\) for every finite \(p\). The exact contour and its logarithmic geometry are those of [seam clearance](finite-beta-seam-clearance-optical-scale-35.md); no geometric detour is made.

Use the native cotangent Cauchy operator

\[
\mathsf H_\Gamma q(z)
=\operatorname{PV}\int_\Gamma\cot\pi(z-w)q(w)\,dw,
\qquad
\mathsf H_\Gamma^2=-I+P_{\rm mean},
\qquad
\mathsf H_\Gamma1=0.
\tag{4}
\]

Here \(P_{\rm mean}q=(\int_\Gamma q\,dz)1\), since \(\int_\Gamma dz=1\). This is not an orthogonal arclength projection. It is bounded on \(L^2(ds)\), which is all the argument needs.

The Cauchy operator is bounded on this \(L^2(ds)\) space. This is the standard Lipschitz-curve Cauchy theorem; a primary modern proof of the full \(L^p\) statement is [Mitrea–Mitrea, *On the Lp-boundedness of Calderón–Zygmund operators*](https://doi.org/10.1515/ans-2023-0183). The remaining contour identities below follow from (4) and integration by parts, rather than from a transfer of the forcing to the real circle.

Let \(W^{1,2}(\Gamma)\) use the arclength Sobolev norm, and write \(D_z\) for the complex tangential derivative. Multiplication by the unit tangent identifies \(D_z\) with the ordinary arclength derivative in norm. For a periodic \(r\in W^{1,2}(\Gamma)\),

\[
D_z\mathsf H_\Gamma r=\mathsf H_\Gamma D_zr.
\tag{5}
\]

One direct justification is to integrate by parts in the off-contour Cauchy integral, where the identity is ordinary differentiation of a holomorphic kernel. Its two boundary traces have derivatives given by the Plemelj traces of \(D_zr\). Taking their average proves (5) in the weak arclength sense. Thus \(\mathsf H_\Gamma\) is bounded on \(W^{1,2}(\Gamma)\) as well.

## Native inverse of the regular principal operator

Put \(P_0=I-P_{\rm mean}\) and

\[
\mathcal T_\Gamma=-2\pi D_z\mathsf H_\Gamma.
\tag{6}
\]

For \(g\in L^2(ds)\) with \(\int_\Gamma g\,dz=0\), its contour primitive is periodic. Subtract its mean to obtain \(\mathcal P_\Gamma g\in W^{1,2}(\Gamma)\), with

\[
D_z\mathcal P_\Gamma g=g,
\qquad \int_\Gamma\mathcal P_\Gamma g\,dz=0,
\qquad
\|\mathcal P_\Gamma g\|_{W^{1,2}}
\le C_\Gamma\|g\|_{L^2(ds)}.
\tag{7}
\]

The formula

\[
\boxed{
\mathcal V_\Gamma g
=\frac1{2\pi}\mathsf H_\Gamma\mathcal P_\Gamma g
}
\tag{8}
\]

then satisfies \(\mathcal T_\Gamma\mathcal V_\Gamma g=g\), has zero contour mean, and obeys

\[
\|\mathcal V_\Gamma g\|_{W^{1,2}}
\le C_\Gamma\|g\|_{L^2(ds)}.
\tag{9}
\]

Conversely, (4) shows that the kernel of \(\mathcal T_\Gamma\) on periodic regular functions consists of constants. Consequently

\[
\mathcal T_\Gamma:
W^{1,2}(\Gamma)\cap\ker P_{\rm mean}
\longrightarrow L^2(ds)\cap\ker P_{\rm mean}
\tag{10}
\]

is an isomorphism. No size estimate on the Cauchy norm, and no smallness of the full source in a curved-contour norm, has been assumed.

## Native logarithm and seam condition

Cut the folded contour at \(z_j\) and define its periodic sawtooth by

\[
b_j(z)=z-z_j-\frac12
\quad\text{while traversing from }z_j\text{ to }z_j+1.
\tag{11}
\]

It has jump \(-1\), derivative \(1-\delta_{z_j}\), and zero contour mean. Define the native logarithm

\[
\ell_j=-\pi\mathsf H_\Gamma b_j.
\tag{12}
\]

Then

\[
\mathsf H_\Gamma\ell_j=\pi b_j,
\qquad
\mathcal T_\Gamma\ell_j=2\pi^2(\delta_{z_j}-1),
\qquad \int_\Gamma\ell_j\,dz=0.
\tag{13}
\]

These are the analytic seam logarithms used in the preceding Cauchy-transfer proof. Only this explicit analytic basis is identified with its real-circle representative; the unknown forcing is not moved. In particular, the endpoint values and finite parts that enter the seam matrix are the same as in [coarse flux factorization](finite-beta-coarse-flux-boundary-injectivity-39.md).

Let \(a_\rho=-ia_*/(\pi M)\). The density has logarithmic coefficient \(a_\rho\) at every seam, and its regular remainder after these logarithms are subtracted belongs to \(W^{1,2}(\Gamma)\). Write a zero-mean flux as

\[
q=q_0[U]+r,
\qquad
q_0[U]=a_\rho\sum_jU_j\ell_j,
\qquad
r\in W^{1,2}(\Gamma),
\quad\int_\Gamma r\,dz=0.
\tag{14}
\]

The finite-part mismatch has the exact form

\[
\left(\lim_{z\to z_j}[q(z)-U_j\rho(z)]\right)_j
=-B_0U+\bigl(r(z_j)\bigr)_j,
\qquad
B_0=a_*(I+iB_M)+e_*I.
\tag{15}
\]

The real symmetric matrix \(B_M\) and the small scalar \(e_*\) are those of the flux note. Since the minimum singular value of \(I+iB_M\) is at least one and \(|e_*|<|a_*|\),

\[
\|B_0^{-1}\|_2\le\frac1{|a_*|-|e_*|}<\infty.
\tag{16}
\]

Thus native geometry does not introduce an unknown finite boundary matrix into the principal problem.

## Fredholm range theorem for the complete source

Let \(\mathcal E\) be the full source operator from the flux factorization. Its kernels are analytic on the fixed source tube; its sawtooth multiplier \(d\) is bounded. Hence it is bounded on \(L^2(ds)\). Retain every source mode and the original regulator in this operator.

On the Banach space

\[
\mathscr X=\mathbb C^M\oplus
\bigl(W^{1,2}(\Gamma)\cap\ker P_{\rm mean}\bigr),
\]

define

\[
\mathscr A(U,r)
=\left(
\mathcal T_\Gamma r+P_0\mathcal E(q_0[U]+r),
-B_0U+\bigl(r(z_j)\bigr)_j
\right).
\tag{17}
\]

Its target is \((L^2(ds)\cap\ker P_{\rm mean})\oplus\mathbb C^M\). The operator \(\mathscr A_0\) obtained by setting \(\mathcal E=0\) is an isomorphism: solve its first component by (8), then solve its second by (16).

The map \((U,r)\mapsto q_0[U]+r\) is compact from \(\mathscr X\) to \(L^2(ds)\). Its first part is finite dimensional; its second is the compact one-dimensional Sobolev embedding. Therefore

\[
\mathscr A-\mathscr A_0
=\bigl(P_0\mathcal E(q_0[U]+r),0\bigr)
\tag{18}
\]

is compact. Thus \(\mathscr A\) is Fredholm of index zero.

To identify its kernel, suppose \(\mathscr A(U,r)=0\), put \(q=q_0[U]+r\), and let \(u=q/\rho\). The second component gives the correct finite-part condition. The first says

\[
\mathcal T_{\rm reg}q+\mathcal E q=c
\tag{19}
\]

for a scalar constant \(c\); \(\mathcal T_{\rm reg}\) removes the explicit deltas in (13).

The regularized Green identity holds natively in this domain. Its proof is the same algebra as on the real circle: (13) pairs a native logarithm with a continuous Sobolev remainder, the cross-logarithm endpoint values are symmetric, and the complete source is symmetric for the bilinear contour transpose. Pair (19) with \(\rho\). Exact translation invariance gives

\[
\mathcal T_{\rm reg}\rho+\mathcal E\rho=2\pi i,
\]

while all finite-part boundary terms vanish. Consequently

\[
c=\int_\Gamma\rho c\,dz
=\int_\Gamma q(2\pi i)\,dz=0.
\tag{20}
\]

The displacement belongs to mass \(L^2\), since
\(\int|u|^2dt=\int|q|^2/|\rho|\,ds\le c_M^{-1}\|q\|_{L^2(ds)}^2\).
It satisfies the exact global weak equation. The [weak Green injectivity theorem](finite-beta-coarse-weak-green-injectivity-39.md) therefore gives \(u=0\), hence \(U=r=0\).

Index zero now implies that \(\mathscr A\) is onto and has a bounded inverse. For any \(f\in L^2(ds)\), solve

\[
\mathscr A(U,r)=(P_0f,0).
\tag{21}
\]

Then \(\mathcal L u=f+c\). The same Green pairing shows
\(c=-\int_\Gamma\rho f\,dz\). In particular, if the physical compatibility holds, \(c=0\).

We have proved the native range theorem

\[
\boxed{
f\in L^2(dt),\quad \int f\,dt=0
\quad\Longrightarrow\quad
\exists!\ u\in L^2(dt),\quad \int u\,dt=0,
\quad \mathcal L_Mu=f,
\quad \|u\|_{L^2(dt)}\le C_{M,\delta}\|f\|_{L^2(dt)}.
}
\tag{22}
\]

Existence uses \(L^2(dt)\hookrightarrow L^2(ds)\), which follows from (3); uniqueness is in the full global weak domain. The constant is finite but is not the numerical \(0.05\) straightened-flux bound. No estimate here is asserted uniform in the stage.

## Weak domain and compact inverse

For clarity, the weak equation in (22) means

\[
\int u\,\mathcal L_M e_m\,dt
=\int f\,e_m\,dt
\quad(m\in\mathbb Z).
\tag{23}
\]

The native Green identity proves (23) for the constructed solution. Any other mass-\(L^2\) weak solution differs by a weak kernel and is equal to it. This identifies the inverse with the precise weak operator arising from particle compactness, rather than merely with an auxiliary strong domain.

The Fredholm inverse gives the stronger flux estimate

\[
\|U\|_2+\|r\|_{W^{1,2}(\Gamma)}
\le C_{M,\delta}\|f\|_{L^2(dt)}.
\tag{24}
\]

It follows at once that the inverse in (22) is compact on mass \(L^2\): bounded \(U\)'s have a convergent subsequence, bounded regular remainders are precompact in arclength \(L^2\), and multiplication by \(1/\sqrt{|\rho|}\) is bounded. The weak operator is closed, since the test responses \(\mathcal L_Me_m\) are bounded and the identities (23) pass to simultaneous mass-\(L^2\) limits of \(u\) and \(f\).

One can also obtain a native Sobolev bound for the displacement. Near a seam, \(p_j=q-U_j\rho\) lies in \(W^{1,2}\) and vanishes at the endpoint. The derivative of \(p_j/\rho\) is bounded in \(L^2(ds)\) by (24), the bounds \(|\rho|\ge c_M\), \(|\rho'/\rho^2|\le C_M/|z-z_j|\), and the one-dimensional Hardy inequality for \(p_j(0)=0\). Away from the seams the coefficients are regular. Hence

\[
\|u\|_{W^{1,2}(\Gamma)}
+\|u\|_{W^{1,2}(dt)}
\le C_{M,\delta}\|f\|_{L^2(dt)}.
\tag{25}
\]

In the mass derivative term, use \(D_tu=(D_zu)/\rho\). This is a native Sobolev estimate, not an \(L^\infty\) strain bound; it does not replace the mixed-Dini work.

## An eventual particle bound independent of the cell detour

Let \(\mathcal R_M\) denote the physical mass-space inverse in (22) for the limiting coarse operator at \(\delta=0\), and put

\[
C_M=\|\mathcal R_M\|_{L^2_0(dt)\to L^2_0(dt)}.
\tag{26}
\]

This limiting operator is used only for the large-rank comparison. Every finite particle force and Jacobian continues to use its original \(\delta_N=\beta/N^2\).

Fix any selected microscopic cell path on the exact coarse geometry, including a cell-parameter-only detour, for which the full frozen Bloch hypothesis holds. Assume the admissible endpoint refinement and bounded-force conditions of [fixed-stage compactness](finite-beta-variable-cell-compactness-39.md) and [endpoint refinement](finite-beta-endpoint-refinement-seam-retraction-40.md). Then

\[
\boxed{
\limsup_{N\to\infty}
\left\|\left.J_N\right|_{\sum_i v_i=0}^{-1}\right\|_{2\to2}
\le C_M.
}
\tag{27}
\]

The proof uses compactness with bounded nonzero forcing, not just a zero-force contradiction. If (27) failed, choose unit trace-zero vectors \(v_N\) with \(f_N=J_Nv_N\) and
\(\|f_N\|_2\le(C_M+\varepsilon)^{-1}\) along a subsequence. The mass step functions of \(v_N\) converge strongly to \(V\), with \(\|V\|_2=1\), while those of \(f_N\) converge weakly to \(F\), with
\(\|F\|_2\le(C_M+\varepsilon)^{-1}\).

Testing the finite Jacobian identity against folded Laurent modes and passing to the limit gives

\[
\int V\,\mathcal L_Me_m\,dt
=\int F\,e_m\,dt.
\tag{28}
\]

The argument is exactly the bounded-force passage already used for weak injectivity: the test response is uniformly bounded, the microscopic color part averages to zero, compact-bulk convergence is strong, and seam nonconcentration removes the shrinking collars. The right side now retains the weak forcing limit. Thus \(V=\mathcal R_MF\), contradicting
\(1\le C_M/(C_M+\varepsilon)\).

Consequently, for every \(\varepsilon>0\), the eventual bound \(C_M+\varepsilon\) is valid for each such fixed path. Its rank threshold can depend on the frozen margin, cell conditioning, and chosen detour; the numerical bound itself depends only on the exact coarse operator. No uniform threshold over a family approaching a Bloch zero is claimed.

This distinction improves the detour audit. If arbitrarily small stable cell-only detours are available, their optical residual amplitude can be chosen after the eventual Euclidean bound has been fixed. The earlier fixed-path force floor remains real, and endpoint refinement alone still cannot remove it. Moreover the relative-strain inverse may deteriorate when the detour shrinks, even though (27) does not. Thus (27) does not prove Newton smallness in the required mixed norm, full spectral path avoidance, or exact finite-rank criticality.

The companion [native Dini and continuum Newton theorem](finite-beta-native-contour-dini-newton-41.md) upgrades this native range result for arbitrary forcing in the mixed annular Dini space. That continuum theorem also avoids analytic continuation of the forcing, while retaining the distinction from a uniform discrete mixed-norm inverse.
