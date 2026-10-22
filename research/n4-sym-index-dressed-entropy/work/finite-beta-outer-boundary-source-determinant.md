# A complete source determinant for boundary and range insertion

Date: 2026-10-22. The actual outer boundary correction can be written as the difference of two determinants of the same core rank, followed by the exact source and center average. A radial contour adds an ordinary moment matrix; the scalar fusion adds a rank-one residue matrix. This packages every radial population and its mixed fusion term in one complete source calculation. The two-endpoint range insertion is an entire bordered minor of the same rank-$K$ matrix. No inverse, positivity, or small-source estimate is required for these identities. These deductions await independent review.

The infinite-mode source representation is established in [the compact source moment operator](finite-beta-affine-source-moment-operator.md). The actual outer current and its contour incidence are supplied by [the outer contour difference](finite-beta-outer-boundary-contour-difference.md). The companion [source Ward closure](finite-beta-affine-source-ward-closure.md) proves the field-translation identities that turn a marked particle into the complete fused source. The [complex-length transport](complex-length-source-transport.md) uses the same determinant on a varying strip. These are identities for the specified currents; they do not yet estimate their large-rank signed values.

## Oriented core functional

Keep the physical regulator $\delta_N=\beta/N^2$ in every factor. Write $L=\log p=-\beta-i\pi/5$ on its fixed branch and $w=p^x=e^{Lx}$. The number of core particles is $K$; it need not equal the regulator label $N$. For an oriented one-particle chain $D$ and an exact external one-body factor $U$, define

$$
\mathcal Z_K[D;U]
=\frac1{K!}\int_{D^K}
\prod_{i<j}W_\delta(w_i/w_j)
\prod_{j=1}^K U(w_j)\,\frac{dw_j}{2\pi i w_j}.
\tag{1}
$$

All chains and residues use this physical logarithmic measure. A raw labeled integral is $K!\mathcal Z_K$. Any larger physical normalization, such as an original $N!$, remains outside this conversion.

Let $g(x)$ be the balanced infinite-mode Gaussian field from the source moment operator, and set

$$
\begin{gathered}
V_0=\sum_{m\ge1}V_m,\qquad
c_\delta=\exp\left(2S_\delta-\frac{i\pi}{6}\right),\\
\omega_K(x;\lambda,g)
=\exp\left(i\pi Kx^2+2\pi i\lambda x+g(x)\right),\\
\phi(x)=(1,e^{2\pi ix},\ldots,e^{2\pi i(K-1)x})^{\mathsf T},\qquad
\psi(x)=(1,e^{-2\pi ix},\ldots,e^{-2\pi i(K-1)x})^{\mathsf T}.
\end{gathered}
\tag{2}
$$

Use the moment orientation

$$
M_D[U]
=\int_D\psi(x)\phi(x)^{\mathsf T}
\omega_K(x;\lambda,g)U(p^x)\,\frac{L\,dx}{2\pi i}.
\tag{3}
$$

This is the transpose of the convention $m_{a-b}$; its determinant is unchanged. Define the linear functional

$$
\mathfrak A_K[F]
=c_\delta^{K(K-1)/2}e^{-KV_0-i\pi/4}
\lim_{\alpha\downarrow0}
\int_{\mathbb R}e^{(i\pi-\alpha)\lambda^2}\,
\mathbb E_g F(\lambda,g)\,d\lambda.
\tag{4}
$$

Then the complete source identity is

$$
\boxed{\mathcal Z_K[D;U]=\mathfrak A_K[\det M_D[U]].}
\tag{5}
$$

The center Gaussian is part of (4), including for an open or complex chain. At positive Abel parameter the center integral can be evaluated before the compact coordinate integral. Its evaluated kernel converges uniformly on compact sets of the complex total center. This extends the fixed-rank justification of (5) from a real interval to the compact chains used here; it makes no assertion of rank-uniform domination.

## Analytic domain and external mark

The balanced field converges normally on compact rectangles with

$$
|\operatorname{Im}x|<\frac{\sqrt{15}}8.
\tag{6}
$$

The actual upper radial correction has logarithmic coordinates in
$-\sqrt{15}/16\le\operatorname{Im}x\le0$, with bounded real part. The scalar loop is based at a point in the same common patch. Thus the core pair source and the random field are evaluated within their proved convergence domains throughout the outer construction.

For fixed external cap points $z_1,\ldots,z_s$, one may take

$$
U_{\mathbf z}(w)=\prod_{a=1}^s W_\delta(z_a/w).
\tag{7}
$$

The factors between external points remain outside the core determinant. No source Fourier expansion is applied to the external coordinates in (7): the meromorphic $W_\delta$ is kept exact. Therefore the external points need not themselves lie in the Gaussian-field patch. Their pole prescriptions and any subsequent integrations must remain those of the physical current.

Every statement below is first an ordinary identity on compact chains with finite common indentations around one-body poles. A specified one-sided current limit is then taken on both sides together. The source representation does not change that prescription or create an additional contour deformation.

## Entire marked minor

For $r\le K$ marked points $X=(x_1,\ldots,x_r)$, put

$$
\Psi_X=(\psi(x_1),\ldots,\psi(x_r)),\qquad
\Phi_X=(\phi(x_1),\ldots,\phi(x_r)),
\qquad
\mathcal B_r(M;X)=
\det\begin{pmatrix}
M&\Psi_X\\
-\Phi_X^{\mathsf T}&0
\end{pmatrix}.
\tag{8}
$$

For $r=0$, define $\mathcal B_0(M)=\det M$. If $M$ is invertible, the Schur complement gives

$$
\mathcal B_r(M;X)
=\det M\,
\det_{a,b\le r}\left[\phi(x_a)^{\mathsf T}M^{-1}\psi(x_b)\right].
\tag{9}
$$

Definition (8) is the identity to use at a singular moment matrix. It is polynomial in its entries and contains no hidden denominator. In particular,
$\mathcal B_1(M;x)=\phi(x)^{\mathsf T}\operatorname{adj}(M)\psi(x)$.

The complete $r$-point marked density, relative to the logarithmic measure at its marked points, is

$$
\boxed{
\rho_{K,r}(X;D,U)
=\mathfrak A_K\left[
\left\{\prod_{a=1}^r U(p^{x_a})\omega_K(x_a)\right\}
\mathcal B_r(M_D[U];X)
\right].
}
\tag{10}
$$

Its direct definition fixes those $r$ particles in (1) and integrates the remaining $K-r$ with normalization $1/(K-r)!$. The determinant identity follows by expanding both Vandermonde determinants, or by coefficient extraction from the moment update in the next section. The scalar normalization and the Gaussian coefficient in (10) retain the total rank $K$.

## Multiple contour insertion

Let $R_1,\ldots,R_s$ be additional oriented compact chains in the same patch. Linearity of (3) gives

$$
M_{D+\sum_a t_aR_a}[U]
=M_D[U]+\sum_a t_a M_{R_a}[U].
\tag{11}
$$

Thus the complete population generating polynomial is

$$
\boxed{
\mathcal Z_K[D+\textstyle\sum_a t_aR_a;U]
=\mathfrak A_K\det\left(M_D[U]+\sum_a t_aM_{R_a}[U]\right).
}
\tag{12}
$$

Its total degree is at most $K$. Every mixed radial population is already a coefficient of this one determinant. For a single added chain the inverse-free expansion is

$$
\begin{aligned}
\det(M_D+M_R)-\det M_D
=\sum_{r=1}^K\frac1{r!}
\int_{R^r}
\mathcal B_r(M_D;X)
\prod_{a=1}^r U(p^{x_a})\omega_K(x_a)
\frac{L\,dx_a}{2\pi i}.
\end{aligned}
\tag{13}
$$

This is a finite polynomial identity, including when $M_D$ is singular. Averaging each entire term by (4) gives the interacting source insertion. There is no replacement of an averaged minor by a minor of an averaged inverse kernel.

## Scalar loop as a rank-one update

Now fix the physical outlier $z_o=z_D(y)$ and write

$$
U_y(w)=W_\delta(z_o/w),\qquad
w_0=z_o/t,\qquad
x_0=\frac{\log(z_o/t)}L.
\tag{14}
$$

The logarithm uses the branch fixed by the contact construction. At this scalar pole,

$$
\operatorname{Res}_{w=w_0}U_y(w)\frac{dw}{w}=-r_\delta.
\tag{15}
$$

Let $\ell_y$ be a clockwise small loop about $w_0$, and let $\chi_L(y)\in\{0,1\}$ be the left scalar incidence from the outer current. The moment of this loop is therefore

$$
\boxed{
M_{\ell_y}[U_y]
=r_\delta\,\omega_K(x_0)\psi(x_0)\phi(x_0)^{\mathsf T}.
}
\tag{16}
$$

The incidence multiplies this matrix by $\chi_L$. Its rank is at most one for every value of the auxiliary field. Hence the determinant is exactly affine in this loop coefficient. In the direct pair integral, the same fact is the vanishing of a repeated residue at $w_i=w_j=w_0$, because the full vector factor has a zero there.

Conditioning one core particle at $w_0$ changes the external factor for each remaining particle to

$$
V_{t,y}(w)=W_\delta(z_o/w)W_\delta(z_o/(t w)).
\tag{17}
$$

Consequently, with the normalized convention (1),

$$
\boxed{
\mathcal Z_K[D+\chi_L\ell_y;U_y]
=\mathcal Z_K[D;U_y]
+r_\delta\chi_L\,\mathcal Z_{K-1}[D;V_{t,y}].
}
\tag{18}
$$

For raw labeled integrals the second coefficient is $K r_\delta\chi_L$. Equation (18) can be verified directly by the scalar residue. Within the source representation, the field translation proved in the Ward note inserts the complete interaction with the fixed point $x_0$, including its affine source. The diagonal factor $e^{V_0}$ cancels the one-particle change in $e^{-KV_0}$, and the pair scalar changes by $c_\delta^{K-1}$. This is why the rank-$K$ cofactor and the conditional rank-$K-1$ source agree exactly.

## Complete outer correction

Use the contact notation $\Gamma:p\to p^{-1}$ and $C_y=\Gamma+R_y$, where $R_y$ is the upper radial segment. The exact normalized outer integrand is

$$
\begin{aligned}
\mathfrak B_K(y)
={}&\mathcal Z_K[C_y;U_y]-\mathcal Z_K[\Gamma;U_y]\\
&+r_\delta\chi_L(y)
\left\{\mathcal Z_{K-1}[C_y;V_{t,y}]
-\mathcal Z_{K-1}[\Gamma;V_{t,y}]\right\}.
\end{aligned}
\tag{19}
$$

Combining (18) with the moment identity gives the fixed-rank closure

$$
\boxed{
\begin{aligned}
\mathfrak B_K(y)
&=\mathcal Z_K[\Gamma+R_y+\chi_L\ell_y;U_y]
-\mathcal Z_K[\Gamma+\chi_L\ell_y;U_y]\\
&=\mathfrak A_K\left[
\det(M_\Gamma+M_{R_y}+\chi_LM_{\ell_y})
-\det(M_\Gamma+\chi_LM_{\ell_y})
\right].
\end{aligned}
}
\tag{20}
$$

Both matrices have size $K$, use the same random source field and the same center variable, and retain the original regulator $\delta_N$. All mixed terms between radial populations and the scalar fusion are present in the first determinant. Terms independent of the radial segment cancel in the difference. On the vector window the prescribed scalar incidence is zero; (20) uses the contour result without assigning a new residue there.

The contour-difference note also deforms $C_y$ to a logarithmic straight chord $D_y$. If $\iota_y\in\{0,1\}$ is its scalar triangle incidence, with $0\le\iota_y\le\chi_L$, the same formula becomes

$$
\boxed{
\mathfrak B_K(y)=\mathfrak A_K\left[
\det(M_{D_y}+(\chi_L-\iota_y)M_{\ell_y})
-\det(M_\Gamma+\chi_LM_{\ell_y})
\right].
}
\tag{21}
$$

The chord has complex length $2+d_y/L$ in the affine coordinate of the complex-length transport note. Its orientation and the logarithmic Jacobian are already part of (3); a reparameterization to an increasing interval must keep those factors. The incidence changes and one-sided boundary values remain those of the contour construction.

## Same-rank range insertion

For this paragraph use the coordinate measure $dx$ and the translation-invariant pair functional

$$
Z_K(a)=\frac1{K!}\int_{[0,a]^K}
\prod_{i<j}W_\delta(p^{x_i-x_j})\,d^Kx.
\tag{22}
$$

Let $M_{[0,a]}^{dx}$ denote (3) with $U=1$ and $L\,dx/(2\pi i)$ replaced by $dx$. The ordered-range identity is

$$
Z_K''(a)
=\frac1{(K-2)!}\int_{[0,a]^{K-2}}
W_\delta(p^a)
\prod_{i<j}W_\delta(p^{x_i-x_j})
\prod_jW_\delta(p^{x_j})W_\delta(p^{a-x_j})\,d^{K-2}x.
\tag{23}
$$

This is precisely the complete two-point marked density at the endpoints $(0,a)$. Equation (10) therefore gives a representation without changing the total rank:

$$
\boxed{
Z_K''(a)=\mathfrak A_K\left[
\omega_K(0)\omega_K(a)
\mathcal B_2(M_{[0,a]}^{dx};(0,a))
\right],\qquad K\ge2.
}
\tag{24}
$$

In particular, the Gaussian coefficient in the moment remains $K$, rather than $K-2$. The conditional integral on the right of (23) is recovered only after the two marked particles and their complete interactions have been included. For a constant physical measure $J\,dx$, the corresponding endpoint expression has the additional endpoint factor $J^2$, and its remaining moments use that same measure.

The first endpoint derivative is similarly the one-point minor. The second derivative contains both endpoint and bulk source terms before averaging. Translation invariance of the complete pair density combines them into (23). The source Ward operator supplies these terms exactly; ignoring derivatives of the affine field would not justify this cancellation.

## Boundary derivative and external source

On a fixed pole chamber, let a chain $D(y)$ have endpoint $x_e(y)$ and exact external weight $U_y$. The moment derivative has the form

$$
\begin{aligned}
\frac{dM_{D(y)}[U_y]}{dy}
={}&\frac{Lx_e'(y)}{2\pi i}
\psi(x_e)\phi(x_e)^{\mathsf T}\omega_K(x_e)U_y(p^{x_e})\\
&+\int_{D(y)}\psi(x)\phi(x)^{\mathsf T}\omega_K(x)
\partial_yU_y(p^x)\,\frac{L\,dx}{2\pi i},
\end{aligned}
\tag{25}
$$

with the signed contribution from a moving initial endpoint added when needed. The first term is rank one. The second is an exact one-body source insertion, treated by the same bordered-minor calculus. The derivative is taken on $U_y$ itself, rather than on a logarithm that would introduce artificial singularities at vector zeros.

For any such matrix family,

$$
\boxed{
\frac{d}{dy}\det M(y)
=\operatorname{tr}\left(\operatorname{adj}(M(y))M'(y)\right).
}
\tag{26}
$$

The derivative of the scalar-loop matrix (16) additionally contains derivatives of its evaluation vectors and of $g(x_0)$. These are finite-rank jet terms at the same marked point. The Ward translation operator and its derivative, proved in the companion note, retain the full source in those terms. At a change of scalar incidence, the corresponding jump of $\chi_L$ or $\iota_y$ is kept as a current contribution; equation (25) is not used to erase it.

## Scope of closure

The boundary, radial-population, scalar-fusion, external-mark, and range insertions above are all evaluated by one rank-$K$ source determinant and its entire minors on the common core patch. A finite collection of distinct simple scalar loops gives a sum of rank-one updates; the determinant automatically includes their mutual interactions after the common source average. Coincident ordinary evaluation vectors have vanishing higher minors. If merged one-body poles become higher order, their residue jets must instead be retained; repeating a simple evaluation is not that higher-order residue.

This is an algebraic closure before the auxiliary and center average. It does not make that average a determinantal probability measure, and it does not express higher averaged minors as determinants of an averaged one-point kernel. The Ward note records the more limited reproducing identity that does survive averaging.

No rank-uniform expansion in the small Fourier coefficients is used. In particular, the large-rank signed value of (20), (21), or (24) is still open. The new result is that the complete source and all these current insertions can be kept in the same finite-rank determinant calculation, with the contact and center data explicit.
