# Complex strip length with the full marked source

Date: 2026-10-22. The complete outer radial correction can be transported along one complex strip-length parameter. Its derivative has one fixed endpoint and one fewer moving particle. This includes every radial population before differentiation, and the scalar loop is carried as a flat contour class through its explicit wall crossing. A second, translation-covariant length derivative fixes both endpoints while retaining the actual outlier or fused source.

This gives a closed geometric and source interface for the full outer correction. It does not bound that signed correction or prove that the remaining center integral is nonzero. The derivations below await independent review.

The contour geometry and incidence convention are established in [the complete outer contour difference](finite-beta-outer-boundary-contour-difference.md). Its source is represented without inverses by [the same-rank source determinant](finite-beta-outer-boundary-source-determinant.md). The unmarked special case is [the full-strip range identity](finite-beta-core-range-reduction.md).

## Marked strip functional

Keep the ambient physical rank \(N\), its regulator \(\delta_N=\beta/N^2\), and

$$
\beta=\frac\pi{\sqrt{15}},\qquad
\gamma=\frac\pi5,\qquad L=-\beta-i\gamma,\qquad p=e^L,
\qquad \kappa=-\frac L{2\pi i}.
\tag{1}
$$

Every pair factor below is the complete physical \(W_{\delta_N}\). Changing the number of integration variables does not change \(N,\delta_N,t,v\), or the original physical Weyl normalization. Let \(\Phi(x)\) be an external one-body source; the two relevant choices are

$$
\Phi(x)=W_{\delta_N}(x),\qquad
\Phi(x)=V_t(x):=W_{\delta_N}(x)W_{\delta_N}(x/t).
\tag{2}
$$

For a complex length \(a\), define the labeled-normalized period

$$
Z_K^\Phi(a;z)=\frac1{K!}
\int_{[0,a]^K}
\prod_{i<j}W_{\delta_N}(p^{x_i-x_j})
\prod_{i=1}^K\Phi(zp^{x_i-1})\,d^Kx.
\tag{3}
$$

Each segment in (3) is oriented from \(0\) to \(a\). Its multiplicative image is the straight logarithmic chord

$$
H_a:\quad w=p^{1-x},\quad x:0\longrightarrow a,
\qquad p\longrightarrow c_a:=p^{1-a}.
\tag{4}
$$

Thus the raw physical period with measures \(dw/(2\pi i w)\) is \(K!\kappa^K Z_K^\Phi(a;z)\). The factorial in (3) is only a convenient label convention. An original factor \(1/N!\) must still multiply the physical current.

The formulas first hold on a domain where the product contours and their local deformations avoid source poles. They then hold for analytic continuation of those periods with their contour classes retained. The scalar pole correction is specified explicitly below; a bare chord value is never continued across that pole while discarding its residue.

## Endpoint transport

Define the one-endpoint source

$$
P_{K-1}^\Phi(a;z)=\frac1{(K-1)!}
\int_{[0,a]^{K-1}}
\prod_{i<j}W(p^{x_i-x_j})
\prod_i\left[\Phi(zp^{x_i-1})W(p^{a-x_i})\right]d^{K-1}x.
\tag{5}
$$

Symmetry of the integrand and the endpoint rule for a holomorphic contour integral give

$$
\boxed{\partial_a Z_K^\Phi(a;z)
=\Phi(zp^{a-1})P_{K-1}^\Phi(a;z).}
\tag{6}
$$

The new unit mark is \(c_a=p^{1-a}\), while the original external mark remains \(z\). In particular, the right side is not a lower-rank unmarked index.

For the radial endpoint \(c_h=p^{-1}e^{-h}\), put \(a(h)=2+h/L\). If \(Q_K^\Phi(H_{a(h)};z)\) denotes the raw physical period, (6) becomes

$$
\boxed{
\frac d{dh}Q_K^\Phi(H_{a(h)};z)
=-\frac K{2\pi i}\Phi(z/c_h)
Q_{K-1}^{\Phi;1}(H_{a(h)};z,c_h).
}
\tag{7}
$$

Here \(Q_{K-1}^{\Phi;1}\) has the full remaining pair source and one-body weight \(\Phi(z/w)W(c_h/w)\). The sign in (7) is fixed by \(d\log c_h/dh=-1\). All endpoint interactions, the full flavors, and the original regulator are present.

On a pole-free parameter path, integration of (6) or (7) gives the exact period difference. This trades the expansion over arbitrary numbers of radial slots for a single endpoint-marked length integral. It is a signed equality, before any absolute value is taken.

## Translation-covariant second derivative

An external source changes the unmarked identity \(Z_K''=\text{two-endpoint source}\). To obtain the correct derivative, allow both endpoints to move:

$$
F_K^\Phi(b,c;z)=\frac1{K!}
\int_{[b,c]^K}\mathcal W_K(\mathbf x)
\prod_i\Phi(zp^{x_i-1})\,d^Kx.
$$

Common translation of all coordinates gives the exact covariance

$$
F_K^\Phi(b+h,c+h;z)=F_K^\Phi(b,c;zp^h),\qquad
(\partial_b+\partial_c)F_K^\Phi=L D_zF_K^\Phi,
\quad D_z=z\partial_z.
\tag{8}
$$

The mixed endpoint derivative has one negative sign from the lower endpoint. At \(b=0,c=a\), it fixes two distinct particles at \(0,a\). Consequently, for \(K\ge2\),

$$
\boxed{
(\partial_a-LD_z)\partial_a Z_K^\Phi(a;z)
=W(p^a)\Phi(z/p)\Phi(zp^{a-1})J_{K-2}^\Phi(a;z),
}
\tag{9}
$$

where

$$
J_{K-2}^\Phi(a;z)=\frac1{(K-2)!}
\int_{[0,a]^{K-2}}
\prod_{i<j}W(p^{x_i-x_j})
\prod_i\left[
W(p^{x_i})W(p^{a-x_i})\Phi(zp^{x_i-1})
\right]d^{K-2}x.
\tag{10}
$$

The empty integral in (10) is one. The two endpoint marks retain their mutual factor \(W(p^a)\) and both interactions with the external mark. For \(\Phi=V_t\), (9) retains the charge-two root and both fixed unit marks. No derivative of either constituent of \(V_t\) is omitted.

One derivation of (9) is to differentiate (8) once with respect to the upper endpoint and use

$$
\partial_b\partial_c F_K^\Phi(0,a;z)
=-W(p^a)\Phi(z/p)\Phi(zp^{a-1})J_{K-2}^\Phi(a;z).
$$

This also shows why using the unmarked ordinary second derivative in the presence of the outlier would be incorrect: the missing term is \(LD_z\partial_a Z_K^\Phi\).

If the contours can be contracted to length zero without a source pole, \(Z_K^\Phi(0;z)=\partial_aZ_K^\Phi(0;z)=0\) for \(K\ge2\). More precisely, the quadratic vector zeros give \(Z_K^\Phi(a;z)=O(a^{K^2})\) near zero whenever the external source is holomorphic there. Solving (9) along its characteristics then yields

$$
\begin{aligned}
\partial_a Z_K^\Phi(a;z)
&=\int_0^a H_K^\Phi(s;zp^{a-s})\,ds,\\
Z_K^\Phi(a;z)
&=\int_0^a dr\int_0^{a-r}
H_K^\Phi(r;zp^m)\,dm,
\end{aligned}
\tag{11}
$$

where \(H_K^\Phi\) is the right side of (9). The second line follows by interchanging the triangular integrations. For real positive length it is exactly the ordered minimum-and-range decomposition; for complex length it is its holomorphic continuation on the stated pole-free domain. When \(\Phi=1\), the inner integrand is independent of \(m\), recovering the factor \(a-r\) in the earlier range identity.

At a positive integer length \(a=m\), the factor \(W(p^a)\) has a quadratic vector zero. If the marked source in (10) is regular, (9) and its first length derivative therefore give

$$
\left.(\partial_a-LD_z)\partial_aZ_K^\Phi\right|_{a=m}=0,
\qquad
\left.\partial_a\bigl[(\partial_a-LD_z)\partial_aZ_K^\Phi\bigr]\right|_{a=m}=0.
\tag{12}
$$

These are covariant endpoint identities. They do not say \(\partial_a^2 Z_K^\Phi(m;z)=0\), and do not say that the marked period itself vanishes.

## Complete outer difference

At a fixed left outlier angle \(y\), the complete outer radial path is

$$
R_y:\quad w=p^{-1}e^{-h},\quad 0\le h\le d_y,
\qquad 0\le d_y\le\frac\beta2-\frac{\delta_N}2.
\tag{13}
$$

The contact construction proves that \(\Gamma+R_y\) can be straightened to \(H_{a_y}\), where

$$
a_y=2+\frac{d_y}{L},\qquad
\frac{27}{16}<\operatorname{Re}a_y\le2,
\qquad 0\le\operatorname{Im}a_y<\frac{\sqrt{15}}{16}.
\tag{14}
$$

The entire joint core-pair deformation is pole-free. For a scalar outlier source, its sole possible extra pole is \(w_*=z/t\). Let \(\ell_z\) be the clockwise small loop with source integral \(+r_{\delta_N}\), and let \(\iota_y(h)\) be the scalar incidence of the straightening triangle. With the contact note's original scalar-loop coefficient \(\chi_L(y)\), define the continued one-particle chain

$$
C_h=H_{a(h)}+\nu_y(h)\ell_z,
\qquad \nu_y(h)=\chi_L(y)-\iota_y(h),
\quad 0\le h\le d_y.
\tag{15}
$$

The period of \(C_h\) is the flat continuation of \(\Gamma+R_h+\chi_L\ell_z\). At a triangle-incidence jump, the bare chord's residue jump is canceled by the change of \(\nu_y\). Thus the complete period has no added delta-function contribution. A pole on a path is treated by the same puncture and limiting prescription as in the contact construction.

At most one scalar loop can contribute to a nonzero tensor period: two children on the same loop give a vector zero, and after the first residue that zero removes the remaining scalar pole. Thus (15) retains exactly all radial and single-fusion populations, including their mixed terms. Applying the endpoint rule to this complete tensor period gives the full outer boundary in one rank step:

$$
\boxed{
\begin{aligned}
\mathsf B_{\rm outer}(y)
&=Q_K^W(C_{d_y};z)-Q_K^W(C_0;z)\\
&=-\frac K{2\pi i}\int_0^{d_y}
W(z/c_h)Q_{K-1}^{W;1}(C_h;z,c_h)\,dh .
\end{aligned}
}
\tag{16}
$$

The root's own measure and the common physical normalization are restored outside this conditional formula. Equation (16) uses raw core measures, as does the companion contour-difference formula. It sums all radial populations before differentiating; the \(K-1\) remaining particles still run over the complete continued chain \(C_h\).

For the fusion term separately, replace \(W(z/w)\) by \(V_t(z/w)\) and apply (7) with \(K\) replaced by the actual number of unfused moving particles. The scalar incidence pole is removable in \(V_t\), so its straightened period has no scalar loop jump. This retains its additional fixed endpoint mark and the regulator \(\delta_N\).

## Determinant interface and remaining estimate

Equation (6) is the one-point endpoint minor of the same total-\(K\) full-source moment matrix. Equation (9) is its two-point endpoint minor, with the translation operator supplying the external-root derivative. In that formulation the Gaussian coefficient remains \(K\), the center factor is retained, and the known pair scalar remains raised to \(K(K-1)/2\). The companion determinant construction proves these statements without taking the inverse of a random matrix or interchanging an inverse with the source average.

Equation (16) is correspondingly the endpoint derivative of the complete same-rank determinant difference. It can be used instead of expanding \(2^K\) radial choices, while its explicit loop coefficient keeps the selected scalar pole. The complete \(h,v\) source is present throughout.

The remaining object is a signed one-parameter integral of a marked full-source period. Its size is not controlled by the shortening of the chord, by its endpoint vector zero, or by the bare zero-FI inverse bound. In particular, no rank-uniform smallness of the physical source or of the outer correction has been inferred from these exact transport identities.
