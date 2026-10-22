# The complete outer boundary as a contour difference

Date: 2026-10-22. The full outer core boundary, including every multi-radial endpoint term and every permitted single scalar-fusion mark, is one finite difference of complete contour partition functions. A common contour parameter gives an exact rank step with one radial mark. The same boundary is a single fixed-size determinant difference after the full-source moment representation is applied. Finally, the bent core contour deforms to a single complex-length strip; the only crossed source pole is recorded by an explicit rank-one scalar term. No boundary term is estimated by its angular width, and no signed-complement or global-pressure bound is asserted. The deduction awaits independent review.

The marked boundary being compressed is the finite-steepness current of [ordered core-cell gluing](finite-beta-ordered-core-cell-gluing.md). Its physical outer orientation and the separate fusion face are fixed in [outer folded seam and population completion](finite-beta-outer-fold-seam-population.md). The present operation preserves all those marks rather than replacing the boundary by its one-radial part.

## Contour and normalization

Fix the original physical rank \(N\), put \(K=N-1\), and retain the original \(\delta_N\), \(W_\delta\), \(r_\delta\), and physical fugacity normalization. Write

$$
L=-\beta-i\gamma,\quad p=e^L,\quad b=\beta/\gamma,\quad a=-b/4,
\qquad z_o=z_D(y)=e^{5\beta/4+(a+i)y}.
\tag{1}
$$

The full strip is the positively oriented path \(\Gamma:p\to1\to p^{-1}\). For any oriented one-particle chain \(C\), define the normalized source functional

$$
\begin{aligned}
\mathcal Z_m[C;U;z]
&=\frac1{m!}\int_{C^m}
\prod_{i<j}W(w_i/w_j)\prod_iU(z/w_i)
\prod_i\frac{dw_i}{2\pi iw_i},\\
\mathcal Z_m^{[1]}[C;z]&=\mathcal Z_m[C;W;z],\qquad
\mathcal Z_m^{[2]}[C;z]=\mathcal Z_m[C;V_t;z],\qquad
V_t(x)=W(x)W(x/t).
\end{aligned}
\tag{2}
$$

The normalization in (2) is only a convenience for the contour identities. The raw spectator integrals in the outer-seam note equal \(m!\mathcal Z_m\). In particular, the original physical \(N!\) and regulator are not replaced by lower-rank physical data.

At fixed outlier angle \(y\), the outgoing core endpoint at angle \(\gamma\) moves radially inward by depth

$$
\begin{aligned}
d_{\rm s}(y)&=
[\beta-h_D(y)-\delta/2-C|y-3\gamma|]_+,\\
d_v(y)&=
[\beta-h_D(y)-(\beta-\delta/2)/2-C|y-4\gamma|]_+,\\
d_y&=d_{\rm s}(y)+d_v(y),\qquad
e_y=p^{-1}e^{-d_y}.
\end{aligned}
\tag{3}
$$

The two supports are disjoint at the chosen steepness. Let

$$
R_y:\quad w=p^{-1}e^{-s},\quad 0\leq s\leq d_y,
\qquad C_y=\Gamma+R_y.
\tag{4}
$$

Thus \(R_y\) runs from \(p^{-1}\) to \(e_y\), with \(d\log w=-ds\). No sign is absorbed into its depth. Since \(C>|a|\), the two maxima in (3) occur exactly at \(3\gamma\) and \(4\gamma\). For \(0<\delta<\beta/3\),

$$
0\leq d_y\leq\beta/2-\delta/2<\beta/2.
\tag{5}
$$

Let

$$
\chi_L(y)=\mathbf1_{\{(13/5+4\delta/(5\beta))\gamma<y<3\gamma\}}.
\tag{6}
$$

The physical core path at this fixed root is homologous, for the full source, to \(C_y+\ell_y\), where \(\ell_y\) is clockwise once around \(w_*=z_o/t\) when \(\chi_L=1\), and is zero otherwise. A left \(v\) deformation contributes no pole loop. At \(y=3\gamma\), or when a pole meets a path boundary, all formulas use the common puncture and inherited one-sided current from contact completion.

## Exact compression of every outer mark

The scalar logarithmic residue and its oriented loop integral are

$$
\operatorname*{Res}_{w=z_o/t}W(z_o/w)\frac{dw}{w}=-r_\delta,
\qquad
\int_{\ell_y}W(z_o/w)\varphi(w)\frac{dw}{2\pi iw}
=r_\delta\chi_L(y)\varphi(z_o/t).
\tag{7}
$$

After one such fusion, the remaining source is precisely \(V_t\). Two fused children coincide and contribute the quadratic vector zero \(W(1)=0\). Hence the complete tensor identity, with the normalization (2), is

$$
\boxed{
\mathcal Z_K[C+\ell_y;z_o]
=\mathcal Z_K^{[1]}[C;z_o]
+r_\delta\chi_L(y)\mathcal Z_{K-1}^{[2]}[C;z_o].
}
\tag{8}
$$

On the left side \(\mathcal Z_K[C+\ell_y;z_o]\) means the unit insertion \(W\). The identity holds for \(C=\Gamma\), \(C=C_y\), and their contour interpolations, with the same full pair source and common divisor prescription. The factor \(K\) from choosing the fused label has canceled against the factorial in (2).

It follows that the full normalized outer-boundary density is

$$
\boxed{
\begin{aligned}
\mathfrak B_K(y)
={}&\mathcal Z_K^{[1]}[C_y;z_o]-\mathcal Z_K^{[1]}[\Gamma;z_o]\\
&+r_\delta\chi_L(y)
\left(\mathcal Z_{K-1}^{[2]}[C_y;z_o]
-\mathcal Z_{K-1}^{[2]}[\Gamma;z_o]\right)\\
={}&\mathcal Z_K[C_y+\ell_y;z_o]
-\mathcal Z_K[\Gamma+\ell_y;z_o].
\end{aligned}
}
\tag{9}
$$

Expanding \(C_y^m=(\Gamma+R_y)^m\) recovers every nonempty radial endpoint set. Expanding its loop term recovers every one-fusion mark with every allowed radial set on the other labels. Thus (9) is exactly the marked boundary of the preceding batch, including all its corners. It is not a replacement by only the linear term in \(R_y\).

For one fixed free-outlier label, the raw complete boundary integral is

$$
\boxed{
\mathcal B_N^{\rm out}
=K!\int_\gamma^{9\gamma}\mathfrak B_K(y)
\frac{d\log z_D(y)}{2\pi i}.
}
\tag{10}
$$

The integrand vanishes outside the two endpoint bands because \(R_y=0\). The original common physical prefactor is restored to (10), as to the other terms in the completed current.

## One radial mark and a complete rank step

Introduce the chain \(C_{y,\lambda}=\Gamma+\lambda R_y\), \(0\leq\lambda\leq1\). It is a linear combination of oriented chains; it need not be an embedded path. Multilinearity gives the exact finite polynomial derivative

$$
\boxed{
\partial_\lambda\mathcal Z_m[C_{y,\lambda};U;z]
=\int_{R_y}U(z/w)
\mathcal Z_{m-1}[C_{y,\lambda};U(z/\cdot)W(w/\cdot)]
\frac{dw}{2\pi iw}.
}
\tag{11}
$$

The notation on the right specifies the entire one-body insertion. Define the corresponding two-mark functionals \(\mathcal Z_m^{[1,1]}[C;z,w]\) and \(\mathcal Z_m^{[2,1]}[C;z,w]\) by spectator weights \(W(z/x)W(w/x)\) and \(V_t(z/x)W(w/x)\), respectively. Integrating (11) yields

$$
\boxed{
\begin{aligned}
\mathfrak B_K(y)=\int_0^1d\lambda\int_{R_y}\Bigl[
&W(z_o/w)\mathcal Z_{K-1}^{[1,1]}[C_{y,\lambda};z_o,w]\\
&+r_\delta\chi_L(y)V_t(z_o/w)
\mathcal Z_{K-2}^{[2,1]}[C_{y,\lambda};z_o,w]
\Bigr]\frac{dw}{2\pi iw}.
\end{aligned}
}
\tag{12}
$$

For \(K=1\) the second line is absent. Equation (12) retains all original marks but reduces the explicit radial integration to one marked particle. The other radial choices remain exactly in the common chain parameter. Its \(\lambda\)-integral is also the symmetric endpoint-face allocation: a term with \(r\) radial labels is assigned \(1/r\) to each of those labels before their sum restores coefficient one.

There is a compatible marked dilation Ward identity. Let \(\mathcal Z_m^{\mathcal A}[C;\mathbf z]\) have any fixed collection \(\mathcal A\) of unit or scalar-fused marks, and write its complete spectator insertion as \(U_{\mathcal A}(x)\). The sum of logarithmic derivatives of all moving marks obeys

$$
\boxed{
\left(\sum_{z\in\mathcal A}D_z\right)
\mathcal Z_m^{\mathcal A}[C_{y,\lambda};\mathbf z]
=-\frac1{2\pi i}
\sum_{c\in\{p^{-1},e_y,p\}}\nu_\lambda(c)
U_{\mathcal A}(c)
\mathcal Z_{m-1}^{\mathcal A;1}[C_{y,\lambda};\mathbf z;c],
}
\tag{13}
$$

where \(\nu_\lambda(p^{-1})=1-\lambda\), \(\nu_\lambda(e_y)=\lambda\), and \(\nu_\lambda(p)=-1\). A scalar-fused root is differentiated as the common dilation of both of its constituent particles. The new fixed endpoint mark \(c\) is retained on the right. Formula (13) differentiates the source with the chain held fixed; when the chain endpoints themselves vary, their ordinary contour-variation terms must also be included. The same formula holds after adding the closed loop \(\ell_y\), because it has no endpoint. Equations (11)–(13) provide the exact mixed-contour and marked-rank interface without changing \(\delta_N\).

## Single-matrix determinant difference

In a complete-source moment representation, the one-body chain enters linearly in each moment. At fixed auxiliary variables write

$$
M_{C_y}=M_\Gamma+M_{R_y},\qquad
M_{\ell_y}=r_\delta\chi_L(y)\,u_yv_y^{\mathsf T}.
\tag{14}
$$

The vectors in the second identity include the scalar-cleared exact one-body weight at

$$
x_* =\frac{\log(z_o/t)}L
=\frac{h_D(y)+\delta+i(y-2\gamma)}L.
\tag{15}
$$

All matrices in (14) have the same size \(K\) and the same full-source auxiliary field. The rank-one update is the determinant form of (7); it includes the positive clockwise coefficient \(r_\delta\). Therefore (9) is represented by

$$
\boxed{
\mathfrak B_K(y)
=\mathcal N_K\,\mathbb E\!left[
\det(M_\Gamma+M_{R_y}+M_{\ell_y})
-\det(M_\Gamma+M_{\ell_y})\right],
}
\tag{16}
$$

with the exact common normalization and full-source expectation of that representation. The [outer-boundary source determinant](finite-beta-outer-boundary-source-determinant.md) specifies these data and its common analytic patch. Equation (16) requires no inverse moment matrix and remains meaningful at a zero determinant. Its dependence on the loop update is affine because that update has rank one, while its dependence on \(M_{R_y}\) retains all mixed minors. In particular, this formula does not take separate absolute values of the radial/fusion expansion.

## Deformation to one complex-length strip

In the logarithmic \(w\)-plane, the chain \(C_y\) is the broken line

$$
L\longrightarrow-L\longrightarrow-L-d_y.
\tag{17}
$$

Let \(J_y\) be its straight chord from \(L\) to \(-L-d_y\). The triangle between them is a common pole-free product domain for all core-core factors. Indeed each point has angle in \([-\gamma,\gamma]\) and height \(b\theta\) lowered by a number between zero and \(d_y<\beta/2\). At a potential selected core-pair phase \(\pm\gamma\) or \(\pm2\gamma\), the radial ordering has the opposite sign from the required pole. At zero phase a descendant needs a radial gap at least \(2\beta\), whereas the available gap at fixed angle is at most \(d_y\). The remaining descendants lie beyond the full height span. Core vector zeros are harmless.

In the left \(v\) endpoint band the unit external source also has no pole in this triangle. In the left scalar endpoint band its only possible pole is \(w_*=z_o/t\). The fused source \(V_t(z_o/w)\) is holomorphic there: its scalar pole is canceled by the quadratic vector zero of the other factor at the same point. The other flavor and descendant poles have the wrong phase or lie beyond the radial range. Thus no unlisted source residue occurs in this deformation.

The chord has the compact parametrization

$$
w=p^{1-x},\quad x\in[0,a_y],\qquad
a_y=2+d_y/L,
\tag{18}
$$

with the straight complex interval in (18). Its physical logarithmic measure is \(-L\,dx/(2\pi i)\). By (5),

$$
27/16<\operatorname{Re}a_y\leq2,\qquad
0\leq\operatorname{Im}a_y<\sqrt{15}/16.
\tag{19}
$$

Equivalently, a common scaling by \(e^{-d_y/2}\) centers the strip, and the external root becomes \(z_oe^{d_y/2}\). The common center has not been deleted.

Put \(\theta_*=y-2\gamma\), and define the triangle incidence \(\iota_y\) to be one precisely when

$$
\chi_L(y)=1,\qquad
b\theta_*-d_y\frac{\theta_*+\gamma}{2\gamma}
<h_D(y)+\delta<b\theta_*.
\tag{20}
$$

Otherwise \(\iota_y=0\), with the common contour prescription at equality. The closed triangle \(C_y-J_y\) has positive orientation. Its scalar residue is \(-r_\delta\), so

$$
\begin{aligned}
\mathcal Z_K^{[1]}[C_y;z_o]
&=\mathcal Z_K^{[1]}[J_y;z_o]
-r_\delta\iota_y\mathcal Z_{K-1}^{[2]}[J_y;z_o],\\
\mathcal Z_{K-1}^{[2]}[C_y;z_o]
&=\mathcal Z_{K-1}^{[2]}[J_y;z_o].
\end{aligned}
\tag{21}
$$

The first identity again has no higher fusion power. Combining (9) and (21) proves the reduced boundary formula

$$
\boxed{
\begin{aligned}
\mathfrak B_K(y)
={}&\mathcal Z_K^{[1]}[J_y;z_o]
-\mathcal Z_K^{[1]}[\Gamma;z_o]\\
&+r_\delta\left[
(\chi_L-\iota_y)\mathcal Z_{K-1}^{[2]}[J_y;z_o]
-\chi_L\mathcal Z_{K-1}^{[2]}[\Gamma;z_o]\right].
\end{aligned}
}
\tag{22}
$$

Thus all radial corner terms can be evaluated through one complex strip length and explicit rank-one incidence. The residual physical loop is clockwise with multiplicity \(\chi_L-\iota_y\); it cannot be suppressed on the part of the endpoint band where the chord remains above the scalar pole. At the determinant level the same statement replaces \(M_{C_y}+M_{\ell_y}\) by \(M_{J_y}+r_\delta(\chi_L-\iota_y)u_yv_y^{\mathsf T}\).

The complex-length family in (18) is the appropriate continuation of the [full-core range reduction](finite-beta-core-range-reduction.md), with its external root retained. The companion [complex-length source transport](complex-length-source-transport.md) gives its fixed-chamber endpoint derivative and marked Ward identity. Derivatives in \(a_y\) insert the actual endpoint particle and its complete pair interactions. When a scalar wall is crossed, (20)–(22) give the required rank-one correction, rather than an unrecorded branch change.

## Signed-complement interface

Equations (9), (12), (16), and (22) are four exact representations of the same complete outer boundary. They remove the unresolved sum over multi-radial corner marks, while preserving its complex phase and the original scalar fusion. They do not by themselves compare this boundary with a chosen anchor or bound its determinant difference relative to a signed partition function.

The separate \(C\)-independent fusion face \(\mathcal E_N^{\rm out}\) from the outer-seam note remains in the physical combination \(\mathcal B_N^{\rm out}-\mathcal E_N^{\rm out}\). Completing the higher cap populations must retain that combination with the original particle marks. The closed-population construction in [the rooted Fredholm reduction](finite-beta-closed-population-rooted-fredholm.md) supplies an interface to that full completion. Neither a new lower-rank index nor an unsigned replacement of the signed complement is introduced here.
