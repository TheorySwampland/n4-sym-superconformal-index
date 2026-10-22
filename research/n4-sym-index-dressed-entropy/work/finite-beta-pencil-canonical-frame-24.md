# Canonical coefficient frame on a theta pencil

Date: 2026-10-22. The physical coefficient source has an exact norm formula in unitary theta bases. Its two evaluation determinants cancel without an inverse jet matrix, an inverse multiplication singular value, or an inverse angle to the auxiliary mark. The remaining universal determinant constant has logarithm \(O(N\log N)\). At the cyclic two-torsion configuration, an exact Green-function isogeny identity gives the remaining Vandermonde norm with logarithm bounded below by \(-O(N(H+\log N))\).

Consequently the standard coefficient-source norm at that configuration is bounded by the actual physical gamma density times \(\exp(O(N(H+\log N)))\). This is a statement about the regular holomorphic core of the transported source. Its complete class is the one constructed in [the coefficient source class](finite-beta-theta-coefficient-source-class.md); a selected proper trace and its uniform support remain separate. The deductions await independent review.

## Fixed Hermitian convention

Keep the full model \(N=L\) on the original fixed torus

$$
E=\mathbb C/(\mathbb Z+\tau\mathbb Z),\qquad T=\operatorname{Im}\tau,
\qquad d\mu=\frac{i\,du\wedge d\bar u}{2T}.
\tag{1}
$$

Thus \(\mu(E)=1\). The flat distance is measured using \(ds^2=|du|^2/T\). Give the degree-\(N\) theta line \(M\) a constant-curvature Hermitian metric, and give \(M^r\) its tensor-power metric. Write

$$
V_r=H^0(E,M^r),\qquad \dim V_r=rN,
\qquad \|s\|_2^2=\int_E\|s(u)\|^2\,d\mu(u).
$$

All section bases below are unitary for these norms. Normalize \(\|q\|_2=1\), and normalize the nondivisible mark of the coefficient-source note by \(\|e_*\|_2=1\). The Fubini--Study metric on \(\mathbb P(V_1)\) is the one induced by this same Hilbert norm.

The **standard source-line metric** is the metric on

$$
\mathcal S=K_{\mathbb P(V_1)}\otimes\det\mathcal C_*
\simeq\mathcal O(4N-3)
\tag{2}
$$

obtained from the Fubini--Study metric and the fixed unit volumes of \(V_2\) and \(V_3/\mathbb Ce_*\), through the determinant-line isomorphism of the auxiliary exact sequence. It is not the quotient metric obtained by declaring the actual multiplication map to be an isometry. This distinction fixes which norm is estimated; no growing change of metric is suppressed.

Define the mean-zero Green function and its prime-form norm by

$$
g_E(u)=\log\left|\frac{\theta_1(u\mid\tau)}{\eta(\tau)}\right|
-\frac{\pi(\operatorname{Im}u)^2}{T},\qquad
\mathfrak e_E(u)=e^{g_E(u)}.
\tag{3}
$$

Here \(\int_Eg_E\,d\mu=0\). For example, the multiplicative product for \(\theta_1/\eta\), averaged first over the real period, leaves

$$
-\frac{\pi T}{6}+\pi y-\frac{\pi y^2}{T},\qquad 0<y<T,
$$

whose average in \(y\) is zero. In the flat distance convention (1),

$$
\kappa_E=\lim_{u\to0}\frac{\mathfrak e_E(u)}{|u|/\sqrt T}
=2\pi\sqrt T\,|\eta(\tau)|^2.
\tag{4}
$$

For a reduced divisor \(D=(q)=z_1+\cdots+z_N\), put

$$
\Delta_E(D)=\prod_{i<j}\mathfrak e_E(z_i-z_j),\qquad
\mathcal V_E(D)=\Delta_E(D)^2.
\tag{5}
$$

Equality of curvature and divisor gives an exact pointwise identity

$$
\|q(u)\|=c(q)\prod_{i=1}^N\mathfrak e_E(u-z_i),\qquad
c(q)=\exp\!\left(\int_E\log\|q\|\,d\mu\right).
\tag{6}
$$

Since \(\|q\|_2=1\), Jensen's inequality gives \(0<c(q)\le1\). The constant-curvature metric on \(M\) may initially be scaled arbitrarily; normalization of \(q\) and the unitary bases removes that scalar from the comparison below.

## Frobenius determinant constant

Let \(L_n\) be any degree-\(n\) theta line with constant-curvature metric and let \(s_1,\ldots,s_n\) be a unitary basis. There is a positive constant \(C_n=C_n(E)\) such that

$$
\boxed{
\left\|\det[s_j(x_i)]_{i,j=1}^n\right\|^2
=C_n\,\|\vartheta_{L_n}(x_1+\cdots+x_n)\|^2
\prod_{i<j}\mathfrak e_E(x_i-x_j)^2.
}
\tag{7}
$$

The degree-one Abel theta factor is translated to the characteristic of \(L_n\) and normalized to have mean logarithmic norm zero. Its norm is uniformly bounded on the fixed torus, independently of its translate and of \(n\).

For completeness, the determinant vanishes on every diagonal. After dividing by the prime forms, its remaining divisor is the Abel locus where \(L_n(-\sum x_i)\) is trivial: this is exactly the condition for an evaluation kernel. The remaining line is the pullback of a degree-one theta line under the sum map. Dividing by its Abel theta section therefore gives a holomorphic nonzero constant on \(E^n\). The compatible constant-curvature metrics give (7). Translating the line and its evaluation points is unitary, so \(C_n\) is independent of the flat characteristic. A unitary basis change changes only the phase before taking norms.

There is no uncomputed quadratic normalization in \(C_n\). Integrating (7) and using orthonormality gives

$$
n!=C_n I_n,\qquad
I_n=\int_{E^n}\|\vartheta_{L_n}(\textstyle\sum x_i)\|^2
\prod_{i<j}\mathfrak e_E(x_i-x_j)^2\,d\mu^n.
\tag{8}
$$

The logarithm of the integrand has mean zero: every difference and the sum are uniformly distributed on \(E\). Its logarithmic singularities are integrable. Hence \(I_n\ge1\).

For an upper bound, let \(g_s=e^{s\Delta}g_E\) be heat regularization in the area-one flat metric. The Green equation and positivity of the heat kernel imply

$$
g_E\le g_s+C_Es.
$$

Every nonconstant Fourier coefficient of \(g_E\), and therefore of \(g_s\), is nonpositive. Consequently

$$
\sum_{i,j}g_s(x_i-x_j)\le0,
$$
$$
2\sum_{i<j}g_E(x_i-x_j)
\le -n g_s(0)+C_En^2s.
\tag{9}
$$

The local logarithmic singularity gives \(g_s(0)=\tfrac12\log s+O_E(1)\) as \(s\downarrow0\). Taking \(s=1/n\) in (9), and using the fixed upper bound for the Abel theta norm, gives

$$
1\le I_n\le\exp\!\bigl(C_En\log(n+1)\bigr),
\qquad
\boxed{|\log C_n|\le C_En\log(n+1).}
\tag{10}
$$

This proof uses no explicit product formula for the Frobenius constant.

## Exact cancellation in unitary frame

Choose a unitary basis \(q,e_1,\ldots,e_{N-1}\) of \(V_1\). At the point \([q]\), the affine coordinates \(q+\sum c_\alpha e_\alpha\) are orthonormal projective coordinates. Let \(u_1,\ldots,u_{2N}\) be a unitary basis of \(V_2\), and choose any quotient lifts \(r_1,\ldots,r_{N-1}\) such that

$$
[q u_1,\ldots,q u_{2N},r_1,\ldots,r_{N-1},e_*]
$$

is a basis of \(V_3\). Its determinant in a unitary \(V_3\)-basis is denoted by \(D_*(q)\). Let \(H_*\) be the root evaluation matrix of \((r_1,\ldots,r_{N-1},e_*)\). Let \(E\) be the evaluation matrix of the \(e_\alpha\)'s at the first \(N-1\) roots. All evaluation determinants carry their actual fiber metrics. Set

$$
\kappa_i=\nabla q(z_i),
$$

using the flat tangent normalization (1). At a zero of \(q\), the covariant derivative agrees with the ordinary derivative in a local frame. Equation (6) gives

$$
\|\kappa_i\|=c(q)\kappa_E
\prod_{j\ne i}\mathfrak e_E(z_i-z_j),
\qquad
\prod_i\|\kappa_i\|=(c(q)\kappa_E)^N\mathcal V_E(D).
\tag{11}
$$

Apply (7) for \(n=N\) to \(z_1,\ldots,z_{N-1},w\), and divide its determinant by \(q(w)\). The Abel theta factor is the factor with zero at \(w=z_N\); all \(w\)-dependent prime forms cancel by (6). Multiplication by \(\kappa_N\) then yields

$$
\boxed{\|\kappa_N\det E\|=\sqrt{C_N}\,\kappa_E\,\Delta_E(D).}
\tag{12}
$$

For the target determinant, add \(2N\) generic auxiliary evaluation points \(w_1,\ldots,w_{2N}\). Evaluating the displayed \(V_3\)-basis first at \(D\) and then at the \(w_j\)'s makes its matrix block triangular. Therefore, in determinant lines and up to an irrelevant unit phase,

$$
\frac{D_*(q)}{\det H_*}
=\frac{\prod_{j=1}^{2N}q(w_j)\,
\det\operatorname{ev}_{\mathbf w}(V_2)}
{\det\operatorname{ev}_{(D,\mathbf w)}(V_3)}.
\tag{13}
$$

The two Abel theta factors in (13) agree because \(D\sim M\). Formula (7) cancels the auxiliary Vandermonde and every cross prime form. Formula (6) supplies precisely \(c(q)^{2N}\). Thus

$$
\boxed{
\left\|\frac{D_*(q)}{\det H_*}\right\|
=c(q)^{2N}\sqrt{\frac{C_{2N}}{C_{3N}}}\,
\frac1{\Delta_E(D)}.
}
\tag{14}
$$

No estimate of a multiplication inverse occurs in (14). The normalized mark is already the last column of the same full wedge. In particular, a small angle between the mark and \(qV_2\) is not divided out separately. Nor is a quotient target metric silently substituted for the standard metric (2).

## Physical source norm

Keep the physical scalar density \(\mathcal W\), the targets \(1-A_i\), and the symmetric norm cofactor \(\overline U_*\) of the coefficient-source note. If \(v=u/\sqrt T\) is the flat-normalized additive coordinate, define the explicitly converted root coefficient by

$$
\mathcal W_{\rm flat}=(2\pi i\sqrt T)^{N-1}\mathcal W,
\qquad
\mathcal W\bigwedge_{i<N}d\log z_i
=\mathcal W_{\rm flat}\bigwedge_{i<N}dv_i.
$$

The norm of the cofactor is the norm in \(\operatorname{Nm}_D(M^3)\). Its definition is

$$
\overline U_*=
\int_0^1d\operatorname{Nm}_D(B_q-tF_q)[e_*]\,dt,
\quad
B_q=q(x/a^2)q(ax)^2,
\quad F_q=B_q+C_q.
\tag{15}
$$

At a regular Bethe point this becomes \(\sum_i e_*(z_i)\prod_{j\ne i}B_q(z_j)\), but (15) keeps the full off-shell source coefficient.

The root Jacobian has norm \(\prod_{i<N}\|\kappa_i\|/\|\det E\|\). The standard target determinant contributes \(D_*(q)\overline U_*/\det H_*\). Combining (11), (12), and (14) gives the exact norm identity

$$
\boxed{
\|\Omega_{\rm coeff}([q])\|_{\rm std}
=J_{\rm center}\,|\mathcal W_{\rm flat}(D)|\,
\kappa_E^{1-N}
\sqrt{\frac{C_NC_{2N}}{C_{3N}}}\,
\frac{c(q)^N\,\|\overline U_*\|_{\operatorname{Nm}_D(M^3)}}
{\mathcal V_E(D)}.
}
\tag{16}
$$

The factor \(J_{\rm center}=N\) is used when the physical reference-particle form has been pulled back to determinant-one coordinates. Omit it when the raw determinant-one source is the starting convention. The conversion to \(\mathcal W_{\rm flat}\) contributes only \(O_E(N)\) to the logarithmic estimates below, which return to the original physical density \(\mathcal W\). The inherited Weyl and complete-center trace conventions remain those of the coefficient-source note.

The fixed-torus Bergman estimate, obtained by the submean inequality in a disk of radius comparable to \((rN)^{-1/2}\), gives

$$
\|s\|_\infty\le C_E\sqrt{rN}\,\|s\|_2,
\qquad s\in V_r.
\tag{17}
$$

Write \(a=e^{2\pi i\alpha}\) in the original physical lift. The constant-curvature metric gives the exact balanced-shift comparison

$$
\|B_q(u)\|, \|C_q(u)\|
\le
\exp\!\left(\frac{6\pi N(\operatorname{Im}\alpha)^2}{T}\right)
\|q\|_\infty^3.
\tag{18}
$$

The linear metric terms cancel because the three shifts sum to zero. The remaining quadratic term is the sum of the squares of \(-2\operatorname{Im}\alpha,\operatorname{Im}\alpha,\operatorname{Im}\alpha\). This calculation uses the original torus and the actual flavor lift, not an auxiliary large modular shift.

Since \(B_q-tF_q=(1-t)B_q-tC_q\), the determinant cofactor in (15) satisfies

$$
\|\overline U_*\|
\le N\|e_*\|_\infty
\max(\|B_q\|_\infty,\|C_q\|_\infty)^{N-1}.
\tag{19}
$$

Using \(c(q)\le1\), (10), and (17)--(19) in (16) yields

$$
\boxed{
\|\Omega_{\rm coeff}([q])\|_{\rm std}
\le J_{\rm center}|\mathcal W(D)|\,
\frac{\exp\!\left(C_EN\log(N+1)+
\frac{6\pi N(N-1)(\operatorname{Im}\alpha)^2}{T}\right)}
{\mathcal V_E(D)}.
}
\tag{20}
$$

At the physical regulator, \(\operatorname{Im}\alpha=\delta_N/(4\pi)=O(N^{-2})\), so the displayed flavor-metric term is \(O(N^{-2})\). A nearby auxiliary flavor with the same \(O(N^{-2})\) displacement has the same conclusion.

Formula (20) deliberately retains the canonical Vandermonde denominator. A uniform pointwise comparison with \(|\mathcal W|\) cannot hold near arbitrary root collision: the physical vector factor can vanish while the transported coefficient source has a nonzero limit. The next calculation controls this denominator at the actual cyclic anchor.

## Cyclic two-torsion anchor

Let \(N=3k\), let \(H\subset E\) be a cyclic subgroup of order \(k\), and let

$$
\pi:E\longrightarrow F=E/H
$$

be the quotient isogeny. Use area-one metrics on both tori. Choose the three packet centers so that their images on \(F\), after common translation, are three of the four two-torsion points. This is the \(\lambda=1\) configuration. Let \(D_0\) be its full divisor of \(3k\) roots.

The mean-zero Green normalization gives the exact distribution identity

$$
\boxed{\sum_{h\in H}g_E(x-h)=g_F(\pi x).}
\tag{21}
$$

Both sides have the same logarithmic poles and the same constant-curvature Laplacian; their difference is constant, and their means are zero. Since the differential of the isogeny has norm \(\sqrt k\), the finite part at the identity gives

$$
S_H:=\sum_{h\in H\setminus\{0\}}g_E(h)
=\frac12\log k+\log\kappa_F-\log\kappa_E.
\tag{22}
$$

The same identity for the degree-four map \([2]:F\to F\), whose derivative has norm (2), gives

$$
\sum_{t\in F[2]\setminus\{0\}}g_F(t)=\log2.
\tag{23}
$$

Within each packet, the ordered pair sum is \(kS_H\). Across each pair of packets it is \(2k\) times the Green value of their quotient difference. The three differences exhaust the three nonidentity two-torsion points. Therefore

$$
\boxed{
\log\mathcal V_E(D_0)
=3k\left(\frac12\log k+\log\kappa_F-\log\kappa_E\right)
+2k\log2.
}
\tag{24}
$$

This is an exact norm identity, including the fixed-torus normalization.

Choose a modular representative \(F\simeq\mathbb C/(\mathbb Z+\rho\mathbb Z)\) in the standard fundamental domain and put \(H_F=\operatorname{Im}\rho\). Then

$$
\kappa_F=2\pi\sqrt{H_F}\,|\eta(\rho)|^2,
\qquad
\log\kappa_F=-\frac{\pi H_F}{6}+\frac12\log H_F+O(1),
\tag{25}
$$

uniformly in that domain. In the wall notation \(H_F=H\). Equations (24)--(25) give the more precise estimate

$$
\boxed{
\log\mathcal V_E(D_0)
=-\frac{\pi NH}{6}+\frac N2\log(kH)+O_E(N).
}
\tag{26}
$$

Combining (20) and (26) proves, for the physical flavor and the stated nearby auxiliary specialization,

$$
\boxed{
\|\Omega_{\rm coeff}([q_0])\|_{\rm std}
\le |\mathcal W(D_0)|\,
\exp\!\bigl(C_EN(H+\log(N+1))\bigr).
}
\tag{27}
$$

The center factor and fixed differential factors have been absorbed into the displayed bound. This is \(\exp(O(N\log N))\) when \(H=O(\log N)\), and its logarithm is \(o(N^2)\) whenever \(H=o(N)\).

## Scope of the comparison

The exact identity (16) applies at every regular divisor where the physical local source is defined. The general estimate (20) leaves a genuine root-conditioning factor; it does not replace it by a uniform constant. The cyclic estimate (27) removes that factor at the two-torsion anchor using the full isogeny structure.

An ordinary pencil collar can retain this lower bound for the canonical Vandermonde if its roots stay within a quantitatively controlled neighborhood of \(D_0\). The separate source-norm interface uses the unitary two-character pencil, its local low-moment estimate, and Rouché control to construct such a collar and propagate the resulting standard line norm. None of those collar or polynomial-propagation statements is needed for the determinant cancellation and the normalization bounds proved here.

The result concerns the holomorphic source core. Lower Dolbeault components, their period homotopies, and the physical support remain those of the complete transported class. The frozen source-class construction supplies their qualitative identification; a bound for a selected proper trace still requires its corresponding quantitative support and class data.
