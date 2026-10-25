# A Green identity for the global coarse weak kernel

Date: 2026-10-25. The finite-part condition in [coarse flux injectivity](finite-beta-coarse-flux-boundary-injectivity-39.md) follows from the global weak equation on the exact stationary coarse contour. It need not be assumed as a relative-strain hypothesis. The missing finite parts appear as point coefficients in an explicit Green identity, and the folded Laurent tests determine all of those coefficients.

Consequently the scalar weak-injectivity condition in [variable-cell compactness](finite-beta-variable-cell-compactness-39.md) holds for the exact, undetoured coarse contour, for every stage \(M\ge8\), with the complete source and original regulator. This does not yet transfer that conclusion to the selected compact detour, supply stage-uniform particle inverse bounds, or prove a globally critical array. The new deduction awaits separate independent review.

## Weak hypothesis and initial integrability

Use the notation of the flux note: \(\rho(z)dz=dt\), \(q=\rho u\), seams \(z_j=j/M\), and exact averaged force zero. Assume only

\[
u\in L^2(dt),\qquad \int q\,dz=0,
\qquad
\int_{\Gamma_M}q(z)(\mathcal L_M e_m)(z)\,dz=0
\quad(m\in\mathbb Z),
\quad e_m(z)=e^{2\pi imz}.
\tag{1}
\]

These are the actual global folded Fourier tests, with bilinear pairing. Unweighted \(q\in L^2(|dz|)\) is not assumed. For every \(1<p<2\), Hölder instead gives

\[
\int_{\Gamma_M}|q|^p|dz|
=\int |u|^p|\rho|^{p-1}\,dt
\le
\|u\|_{L^2(dt)}^p
\left(\int |\rho|^{2(p-1)/(2-p)}dt\right)^{(2-p)/2}<\infty.
\tag{2}
\]

The last integral is finite because the density has only logarithmic endpoint growth. Thus \(q\) initially lies in every such \(L^p\), including \(L^1\).

The contour is a fixed Lipschitz Jordan contour in the folded cylinder: its common endpoint tangent and its regular interior patches give a finite Lipschitz cover. Cauchy singular integrals are bounded on its \(L^p\) spaces, and the Plemelj projections apply. This standard analytic input is available, for example, from the full \(L^p\) result in [Mitrea–Mitrea, *On the Lp-boundedness of Calderón–Zygmund operators*](https://d-nb.info/1370104626/34), together with local charts and bounded separated kernels. Only fixed-stage boundedness is needed here.

## From global tests to interior regularity

Use tests that are smooth on the open arcs and holomorphic near the seams. Equip them with two complex tangential derivatives on compact interior patches and an ambient holomorphic \(C^2\) norm near each seam. Exact stationarity bounds \(\mathsf H\rho\). Subtracting \(-2\pi\varphi'(z)\cot\pi(z-w)\rho(w)\) from the cotangent-derivative integrand therefore proves \(\|\mathcal L_M\varphi\|_\infty\le C_M\|\varphi\|_{\mathscr T^2}\). The remainder is bounded by the second test derivative, and the complete source part is bounded. Thus \(W(\varphi)=\int q\mathcal L_M\varphi\,dz\) is continuous on this mixed test space and defines a finite-order scalar distribution on every compact open arc. It may be evaluated on periodic Cauchy kernels with poles off the contour. No distribution on arbitrary seam traces is assumed. The full argument is given in the [Cauchy localization addendum](finite-beta-weak-cauchy-localization-39.md).

Set \(w=e^{2\pi iz}\) and test with \((w-\zeta)^{-1}\). Outside a large disk or inside a sufficiently small disk, its Laurent expansion converges with every fixed number of test derivatives, so (1) makes the weak functional zero. It is holomorphic in \(\zeta\) on each complementary component of the folded contour, so analytic continuation makes it zero there. To localize, split the Cauchy test by a smooth cutoff \(\chi\) supported on a regular arc and equal to one near a selected smaller arc. The term \(W((1-\chi)/(w-\zeta))\) is holomorphic across that smaller arc. The term with \(\chi\) is a Cauchy transform of a finite-order distribution in a regular analytic arc coordinate. Its distributional jump therefore vanishes and forces that interior trace distribution to vanish. Both cutoff tests remain holomorphic near the seams, so no endpoint trace has been inserted.

To identify the resulting interior equation, take a smooth trace test \(\varphi\) supported strictly inside that arc and put \(p=\rho\varphi\). Its seam values vanish, so the flux factorization gives \(\mathcal L_M\varphi=(\mathcal T_0+\mathcal E_d)p-2\pi i\int p\) with no seam delta. Both \(\mathcal T_0\) and \(\mathcal E_d\) are symmetric for the bilinear contour transpose. Distributional duality and \(\int q=0\) therefore identify the vanishing trace distribution on this arc with \(\rho(\mathcal T_0+\mathcal E_d)q\). The density does not vanish there. This proves the interior equation without extending an arbitrary test through a seam.

The exact flux factorization therefore gives

\[
\mathcal T_0q+\mathcal E_dq=0
\quad\text{on each open arc},
\qquad
\mathcal T_0=-2\pi\partial_z\mathsf H,
\tag{3}
\]

where

\[
\mathcal E_dq
=-(2h'+v'')*q-d\,h''*q+h''*(dq).
\tag{4}
\]

Since \(q\in L^1\), the analytic convolutions in (4) have bounded derivatives up to each arc endpoint. The function \(d\) is affine on the arc. Thus \(g=\mathsf Hq\) has a bounded analytic derivative on each arc and finite one-sided limits at every seam. Its \(L^p\) membership excludes additional point-supported distributions. Consequently \(g\) is piecewise analytic with finitely many jumps.

The Plemelj relation \(\mathsf H^2=-I+P_{\rm mean}\), together with \(\int q=0\), now gives \(q=-\mathsf Hg\). First continue each primitive \(g_j\) through the whole cell deformation region: its derivative in (3) is an analytic source convolution plus the affine factor \(d_j\), so the primitive extends holomorphically and has bounded endpoint values. Deform this piecewise-holomorphic density in the Cauchy representation \(q=-\mathsf Hg\). The residue changes are precisely those of the two Plemelj boundary functions; at the real circle the continued flux is \(q_{\mathbb R}=-\mathsf H_{\mathbb R}g_{\mathbb R}\). Bounded endpoint values of \(g_j\) give at most logarithmic growth of the continued \(q\), so endpoint indentation integrals vanish and its analytic source integrals transfer as well. This order does not assume that an arbitrary \(H^1\) contour flux can be deformed. The [localization addendum](finite-beta-weak-cauchy-localization-39.md) supplies the details. On the real circle,

\[
\boxed{
q(x)=\sum_j\alpha_j L_j(x)+r(x),
\qquad
L_j(x)=\log|2\sin\pi(x-z_j)|,
\qquad r\in H^1(\mathbb R/\mathbb Z).
}
\tag{5}
\]

For instance, subtract a linear combination of periodic sawtooths having the jumps of \(g\); the remaining function is continuous with square-integrable derivative and hence belongs to \(H^1\). The Hilbert transform of each sawtooth is a seam logarithm, and the real-circle Hilbert transform preserves \(H^1\). This proves (5) without assuming the unweighted \(L^2\) regularity that is obtained as a consequence.

The density has logarithmic coefficient
\(a_\rho=-i a_*/(\pi M)\) at every seam, with \(|a_*-1|\le K_M\). Define

\[
u_j=\alpha_j/a_\rho,
\qquad
c_j=\operatorname{FP}_{z_j}(q-u_j\rho).
\tag{6}
\]

Both quantities now exist. The displacement tends to \(u_j\), but the finite part \(c_j\) has not yet been set to zero.

## Exact regularized Green identity

On the straightened real circle,

\[
\mathcal T_0L_j=2\pi^2(\delta_{z_j}-1).
\tag{7}
\]

For \(q\) as in (5), let \(\mathcal T_{\rm reg}q\) denote the ordinary \(L^2\) part of \((\mathcal T_0+\mathcal E_d)q\), after its explicit delta terms are removed. The interior equation (3) implies \(\mathcal T_{\rm reg}q=0\).

The complete source operator is symmetric for the bilinear transpose. Indeed, \(2h'+v''\) is even, convolution by \(h''\) is skew-transpose, and the commutator \([d,h''*]\) is symmetric. Thus \(\mathcal E_d^T=\mathcal E_d\).

If
\(p=\sum_j\beta_jL_j+s\), \(s\in H^1\), then direct integration gives

\[
\boxed{
\int q\,\mathcal T_{\rm reg}p\,dx
-\int p\,\mathcal T_{\rm reg}q\,dx
=2\pi^2\sum_j
\left[\alpha_j\operatorname{FP}_{z_j}p
-\beta_j\operatorname{FP}_{z_j}q\right].
}
\tag{8}
\]

This is a convergent identity, rather than a product of a delta function and a logarithm. To check it, use
\(\int L_j\mathcal T_0s=2\pi^2[s(z_j)-\int s]\)
and the corresponding formula for \(r\). The constant terms in (7) cancel the means. The regular source pairings cancel by transpose symmetry. Finally the cross terms between distinct logarithms cancel after summing because
\(L_j(z_k)=L_k(z_j)\). This yields exactly (8).

Apply (8) to \(p=\rho\varphi\), with \(\varphi\) a folded Laurent polynomial. After subtracting its leading logarithms, this \(p\) has an \(H^1\) remainder. Its logarithmic and finite-part data are

\[
\beta_j=a_\rho\varphi(z_j),
\qquad
\operatorname{FP}_{z_j}p
=\varphi(z_j)\operatorname{FP}_{z_j}\rho.
\]

The color-interface delta term in the flux factorization precisely cancels the delta part of \(\mathcal T_0p\). Therefore
\(\mathcal L_M\varphi=\mathcal T_{\rm reg}p-2\pi i\int p\).
The last constant has zero pairing with \(q\). Using (6) and \(\mathcal T_{\rm reg}q=0\) in (8) gives the explicit boundary functional

\[
\boxed{
\int_{\Gamma_M}q(z)(\mathcal L_M\varphi)(z)\,dz
=\frac{2\pi i a_*}{M}
\sum_{j=0}^{M-1}c_j\varphi(z_j).
}
\tag{9}
\]

All contour pairings have been transferred only after their logarithmic regularity was proved. Equation (9) retains the seam transport; it would be lost by testing only the pointwise interior equation.

## Weak injectivity on the exact contour

Take \(\varphi=e_m\) for \(m=0,\ldots,M-1\) in (9). Hypothesis (1) gives

\[
\sum_j c_j e^{2\pi imj/M}=0.
\]

The finite Fourier transform is invertible and \(a_*\ne0\), so every \(c_j=0\). The zero-mode identity is consistent with translation: \(\mathcal L_M1=0\) supplies the corresponding compatibility relation automatically.

Thus the finite-part condition has been derived from the global weak equation. The complete-source seam matrix of the flux note now applies; its inverse is below \(1.02\). It forces all \(u_j=0\), then \(q=0\), and finally \(u=0\). We have proved

\[
\boxed{
u\in L^2(dt),\quad \int u\,dt=0,\quad
\int u\,\mathcal L_Me_m\,dt=0\ (m\in\mathbb Z)
\quad\Longrightarrow\quad u=0
}
\tag{10}
\]

on the exact coarse contour. No relative-strain assumption was inserted into (1). Its role in the previous note was a sufficient way to obtain the finite parts; the global Green identity now supplies that condition for a weak kernel.

This closes the coarse-domain hypothesis in the fixed-stage compactness theorem when the underlying coarse contour is exact and undetoured. The selected detour and stage-uniform quantitative bounds remain separate. In particular (10) is an injectivity statement, not a uniform lower singular-value estimate in mass \(L^2\), and it does not establish the missing middle-fraction Bloch hypotheses or the growing-stage complementary inverse.
