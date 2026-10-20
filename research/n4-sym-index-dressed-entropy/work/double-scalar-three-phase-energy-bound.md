# Three-phase energy bound

Date: 2026-10-20. The physical first-layer kernel of three phase groups has a pointwise bound with only one inverse scalar-gap power per variable, in a scalar neighborhood of width comparable to that gap around the cubic resonance. The bound retains the vector zeros of every group and the wheel zero of every cross-group pair. Its proof is the positivity of the Fourier series of the regularized logarithmic circle kernel.

Combined with direct boundary-row pole clearing, this bounds a complete growing outgoing block while retaining a signed core of rank \(N-O(D)\), the original Fourier marks, and all auxiliary sides. It applies to the negative-only residual phase component of a positive primitive term. It does not control the complete postwall projector, other residual phase components, or scalar angular detunings larger than the regulator. The deduction has not undergone an independent review.

The physical contour is the growing-label version of [deficit-three outgoing block](double-scalar-deficit-three-outgoing-block.md), with its exact primitive incidence also given in [growing outgoing product](double-scalar-growing-outgoing-product.md). The regular signed source and the preservation of both raw vector zeros are supplied by [boundary row source](double-scalar-boundary-row-source.md). The primitive polynomial convention is [marked inner return](double-scalar-marked-inner-return.md).

## Positive circle energy

For \(0<\eta<1\), put
\[
d_\eta(\theta)=|1-e^{-\eta+i\theta}|,\qquad
K_\eta(\theta)=-\log d_\eta(\theta)
=\sum_{n\ge1}\frac{e^{-n\eta}}n\cos(n\theta).
\tag{1}
\]
The last series is absolutely convergent. Choose three unit vectors
\[
\mathbf q_0=(1,0),\qquad
\mathbf q_1=(-1/2,\sqrt3/2),\qquad
\mathbf q_2=(-1/2,-\sqrt3/2).
\tag{2}
\]
Thus \(\mathbf q_a\cdot\mathbf q_b=-1/2\) for different colors.

For arbitrary real angles \(\theta_1,\ldots,\theta_n\) and colors \(c_i\in\{0,1,2\}\), positivity of each Fourier mode gives
\[
\sum_{i,j=1}^n
\mathbf q_{c_i}\cdot\mathbf q_{c_j}
K_\eta(\theta_i-\theta_j)
=
\sum_{k\ge1}\frac{e^{-k\eta}}k
\left|\sum_i\mathbf q_{c_i}e^{ik\theta_i}\right|^2
\ge0.
\tag{3}
\]
The norm on the right is the sum of the squared moduli of the two vector components. Removing the diagonal terms yields the exact inequality
\[
\boxed{
\frac{
\displaystyle\prod_{\substack{i<j\\c_i=c_j}}
d_\eta(\theta_i-\theta_j)^2
}{
\displaystyle\prod_{\substack{i<j\\c_i\ne c_j}}
d_\eta(\theta_i-\theta_j)
}
\le
(1-e^{-\eta})^{-n}.
}
\tag{4}
\]
There is no assumption on the three occupation numbers. In particular, no factorial, separation of same-color coordinates, or inverse Vandermonde is needed. Replacing a vector zero by a separate uniform bound would destroy the argument.

## Physical resonance patch

Write \(\omega=e^{2\pi i/3}\). Fix constants \(C_0,c_0>0\), independent of \(D,N,\delta\), and assume
\[
t=\omega e^{\delta+i\alpha_t},\qquad
u=\omega e^{\delta+i\alpha_u},\qquad
|\alpha_t|+|\alpha_u|\le C_0\delta,\qquad
0<\delta\ll\beta.
\tag{5}
\]
Small independent radial perturbations of size \(c_0\delta\) are also permitted if the contour margins below are preserved. This is an actual restriction to a regulator-scale neighborhood of the cubic resonance, not the usual temperature-scale scalar neighborhood.

Let \(Z_i=\omega^{c_i}e^{r_i+i\theta_i}\), with \(|r_i|\le C_1\delta\) and all \(\theta_i\) in a fixed sufficiently short real interval. Suppose each first-layer scalar denominator that can vanish in a cross-color pair satisfies
\[
|1-t Z_i/Z_j|\ \text{or}\ |1-t Z_j/Z_i|
\ge c_1d_\delta(\theta_i-\theta_j),
\tag{6}
\]
and the analogous \(u\)-bound, using the orientation whose phase is near one. The other factors have a fixed nonzero phase margin.

The physical rational pair is
\[
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{7}
\]
For equal colors its only local zero is the vector double zero. Therefore
\[
|Q(Z_i/Z_j)|\le C\,d_\delta(\theta_i-\theta_j)^2
\qquad(c_i=c_j).
\tag{8}
\]
For different colors, two scalar denominator factors and exactly one wheel numerator factor lie near phase zero. For example, if \(Z_i/Z_j=\omega e^{s}\), the relevant part is
\[
\frac{1-e^{s+2\delta+i(\alpha_t+\alpha_u)}}
{(1-e^{-s+\delta+i\alpha_t})(1-e^{-s+\delta+i\alpha_u})}.
\tag{9}
\]
The numerator of (9) is at most \(C d_\delta(\Im s)\), by (5) and \(|\Re s|=O(\delta)\). The two denominator factors obey (6). All remaining factors in (7) are bounded with bounded inverses. Hence
\[
|Q(Z_i/Z_j)|\le
\frac C{d_\delta(\theta_i-\theta_j)}
\qquad(c_i\ne c_j).
\tag{10}
\]
Constants may depend on the fixed phase margins, \(C_0,C_1,c_1\), but not on \(D,N,\delta\).

Combining (4), (8), and (10) gives
\[
\boxed{
\left|\prod_{i<j}Q(Z_i/Z_j)\right|
\le C^{n^2}(1-e^{-\delta})^{-n}
\le C^{n^2}(C/\delta)^n.
}
\tag{11}
\]
The same conclusion holds if the equal-color zero factors are the two modular vector factors rather than the rational vector factor. Their quotient by the two physical diagonal zeros is regular on the phase patch. Its fixed-temperature allowance is \(\exp(C_\beta n^2)\), with \(C_\beta\le C/\beta^2\) in the existing physical bounds. Thus the form used after moment clearing is
\[
|\mathscr K_{\mathrm{raw}}|
\le
\exp(Cn^2/\beta^2)(C/\delta)^n.
\tag{12}
\]
Analytic numerator coefficients and half-monomials remain in the regular source; (12) concerns the complete singular pair kernel with all its raw zeros.

## Complete outgoing contour

Retain the \(r=N-D\) original roots \(v_i=e^{2\pi i\xi_i}\) on their original real trace, with \(\xi_i\in[-L_0,L_0]\). Let \(p+q=D\). The positive variables lie on \(\Gamma_+=\partial D_+\), and the negative variables on \(\Gamma_-=\partial A_-\), where
\[
\begin{aligned}
D_+&=
\left\{
|\theta-1/3|<L_0+E+\tau,\quad
3\delta/4<\log|z|<5\delta/4
\right\},\\
A_-&=
\left\{
|\theta-2/3|<L_0+2E+2\tau,\quad
-\delta/2<\log|z|<3\delta
\right\}.
\end{aligned}
\tag{13}
\]
Here \(z=e^{\log|z|+2\pi i\theta}\), \(E\ge\max(|\alpha_t|,|\alpha_u|)/(2\pi)\), and \(\tau\asymp\beta\) is a fixed angular margin. Every boundary retains all four sides. The radial guards are
\[
t\overline D_+,u\overline D_+\Subset A_-,
\qquad
v_i/t,v_i/u\notin\overline A_-,
\qquad
(tu)^{-1}\overline D_+\cap\overline A_-=\varnothing.
\tag{14}
\]
They are independent of \(p,q\). The same-phase auxiliary pair has no scalar pole in either sector.

For \(q\in\Gamma_-\), the positive boundary encloses exactly \(tv_i,uv_i\). For positive \(x_a\in\Gamma_+\), every negative boundary encloses the complete pool
\[
\{tx_a,ux_a:1\le a\le p\}.
\tag{15}
\]
It excludes the inverse-root pool. The coincident-node interpretation is the grouped period, so square and higher shared-provider terms are included without separately resolving them.

All relevant scalar denominators on the product boundary satisfy (6). On a horizontal side this follows from the displayed radial gaps, unless the other coordinate lies on a vertical side; then its angle has the fixed side margin or the remaining radial gap. If both coordinates lie on angular sides, the two sector widths in (13) differ by \(E+\tau\). The analogous argument uses the original root interval for root–auxiliary pairs. These alternatives give a uniform comparison with \(d_\delta\), rather than only a constant lower bound \(c\delta\).

To identify the primitive coefficient, start from
\[
\frac{(-1)^p\rho^p}{p!q!}P_q(C-b).
\tag{16}
\]
Restrict all \(q\) residual variables to the negative phase. Each completed annular factor can be moved to \(\Gamma_-\): its inner side moves in the gap between the inverse-root and outgoing pools, its outer side stays above all the nodes in (15), and same-phase negative pairs introduce no intervening scalar divisor. Keep the angular sides during this deformation. Since \(P_q(A,\ldots,A)=A^q\), this component is exactly
\[
\boxed{
\frac{(-1)^p}{p!q!}
\int_{\Gamma_+^p\times\Gamma_-^q}
K_{D\mid r}(X,Q;V)\,
F_N(V,X,Q)\,
\prod_a\frac{dx_a}{2\pi ix_a}
\prod_b\frac{dq_b}{2\pi iq_b}.
}
\tag{17}
\]
The remaining original-root measure and normalization are unchanged and understood outside (17). Any overall sign converting the primitive into the wall correction is likewise inherited. Equation (17) is the entire outgoing block of this phase component, not one attachment assignment.

## Direct signed-core pairing

Use the boundary-row moment expansion on the original real root path. Do not first divide by the two auxiliary Cauchy alternants: that division removes the auxiliary zeros needed in (4) and introduces a separate third mixed denominator.

The light clearing degree is \(d\le C_*D\). For a selected boundary-row subset of size \(j\le d\), the expansion exposes \(j\) original roots and retains a signed analytic minor of rank
\[
m=r-j\ge N-(1+C_*)D.
\tag{18}
\]
Its raw row determinant has the exact factorization
\[
\det[e_i(z_a)]\,\det[b_k(w_a)]
=
\Delta_j(z)\Delta_j(w)\,
\mathscr P_{S,J}(z,w;X,Q)
\tag{19}
\]
with the physical half-monomial included in \(\mathscr P_{S,J}\). The polynomial coefficient estimate in boundary row source costs \(O(ND/\beta)+O(D^2/\beta^2)\); it has no inverse raw Vandermonde and no quadratic \(\log N\) loss.

The singular raw kernel now has precisely three groups:
\[
\text{exposed original root: }j,\qquad
\text{positive auxiliary: }p,\qquad
\text{negative auxiliary: }q.
\tag{20}
\]
The auxiliary vector zeros are still those of the original kernel. Equation (19) supplies both zeros of the original-root group. First-layer light factorization gives the physical cross-pair factors (7); higher layers and regular quotients belong to the already estimated signed source. Consequently (12) applies with
\[
n=j+p+q\le(1+C_*)D.
\tag{21}
\]
The regular source is the actual full \(F_N=e^{R_N}B_N\) paired with the retained signed minor. The coefficient and regular-factor allowances are those of boundary row source. In particular, for fixed real Fourier parameter it has the existing \(L^1\) norm in the \(j\) original raw coordinates. Multiplication by the pointwise bound (12) is therefore legitimate. It does not require a pointwise bound on that signed source, a reciprocal determinant, or a holomorphic continuation of the hard original trace.

The selected-row count is at most \((1+r)^d\). The product auxiliary boundary lengths are at most \(C^D\), independently of \(\delta\), and the original \(1/(p!q!j!)\) factors remain in place. Summing the finite expansion gives, relative to the same physical full-rank reference \(\mathcal M_N\),
\[
\boxed{
\begin{aligned}
\log\left|\frac{\mathcal O_{p,q}}{\mathcal M_N}\right|
\le{}&
-\frac{cND}{\beta^2}
+\frac{CNDL_1^2}{\beta^2}
+\frac{CND}{\beta}+CND
+\frac{CD^2}{\beta^2}\\
&+CD\log(N/\beta)
+CD\log(C/\delta).
\end{aligned}
}
\tag{22}
\]
Constants are uniform in \(p,q\), including \(q=0\), and through \(t=u\), within (5) and the fixed source/phase domain. If the actual grouped period vanishes for a capacity reason, (22) remains a valid bound.

Every original Fourier mark is still on an original real coordinate. The auxiliary contour has no newly assigned mark. Thus its factor
\[
\exp\!\left(2\pi i\lambda
\left[\sum_{\mathrm{raw}}\xi_i+\sum_{\mathrm{core}}\xi_i\right]\right)
\tag{23}
\]
has modulus one on the raw original interval. No contour in (13) produces exponential growth in \(|\lambda|\). The selected-minor high-Fourier estimate and low-Fourier source estimate therefore pass through the pointwise multiplier (12) with no new Fourier polynomial degree. Fourier inversion is the original one, performed after the full boundary-row sum. The original collective filter also retains every physical slot and its original \(N^2\) denominator; its established plateau and removal-difference factors pass unchanged through this argument.

For \(c_-\!N^{-2}\le\delta\le c_+\!N^{-2}\), choose the fixed phase width small, then \(\beta\) small, and then \(D/N\le\kappa\) sufficiently small. The last two terms in (22) are \(O(D\log(N/\beta))\), while \(D^2/\beta^2\le\kappa ND/\beta^2\). Hence, for large \(N\),
\[
\boxed{
|\mathcal O_{p,q}/\mathcal M_N|
\le e^{-c'ND/\beta^2},
\qquad
1\le D\le\kappa N,
}
\tag{24}
\]
uniformly on the scalar patch (5). This is a growing-deficit estimate for the complete specified physical outgoing block.

## Scope of the resonance restriction

The numerator estimate following (9) uses the wheel location within \(O(\delta)\) of both pole locations. If the scalar angular detuning is only \(O(\beta)\), the bound becomes schematically
\[
|Q_{\mathrm{cross}}|
\lesssim
\frac1{d_\delta}
+\frac{|\alpha_t|+|\alpha_u|}{d_\delta^2},
\tag{25}
\]
and (4) does not control the second term with a linear regulator exponent. The energy proof therefore supplies no extension to that larger scalar region.

In fact a pointwise extension of (11) with a linear regulator exponent is false for the isolated physical raw kernel. Fix a sufficiently small \(\alpha>0\), independently of \(\delta\), and take
\[
t=u=\omega e^{\delta+i\alpha}.
\tag{26}
\]
Put four angular clusters at \((i-3/2)\alpha\), \(i=0,1,2,3\), with colors \(i\bmod3\) and occupation numbers
\[
(n_0,n_1,n_2,n_3)=(m,2m,2m,m).
\tag{27}
\]
The clusters \(0,3\) consist of original roots at radius one; their equal populations have zero total angular trace after symmetric within-cluster choices. Cluster \(1\) lies on the positive lower side \(\log|x|=3\delta/4\), and cluster \(2\) on the negative upper side \(\log|q|=3\delta\). Choose distinct angular displacements of size \(O(\delta)\) within each cluster. These are configurations on the actual product boundary for fixed small \(\alpha\), with all scalar guards intact.

Each adjacent cluster pair has two first-layer pole factors of order \(\delta^{-1}\). Each pair at cluster distance two has one wheel factor of order \(\delta\). The distance-three pair has a fixed nonzero angular difference, and therefore supplies no power of \(\delta\). Within each cluster the vector double zeros give the usual Vandermonde degree. For generic fixed rescaled within-cluster coordinates, the exact total degree is
\[
\begin{aligned}
\nu_\delta
&=\sum_{i=0}^3n_i(n_i-1)
-2\sum_{i=0}^2n_in_{i+1}
+\sum_{i=0}^1n_in_{i+2}\\
&=(10m^2-6m)-16m^2+4m^2
=-2m^2-6m.
\end{aligned}
\tag{28}
\]
Thus the raw pair product is a nonzero fixed coefficient times \(\delta^{-2m^2-6m}(1+o(1))\). Since there are only \(6m\) raw variables, this rules out a regulator-linear pointwise bound uniform over fixed scalar angular neighborhoods. It is not a lower bound for the physical signed current: the regular boundary-row coefficient and, especially, the complete periods can still cancel this concentration. It identifies why their cancellation is necessary beyond (5).

Equation (24) also does not identify the sum of the other residual phase components with (17), move any original root, or estimate the subsequent clipped root-crossing tube. Its progress is the complete growing outgoing component on the stated scalar patch, including all raw-root couplings, all auxiliary faces, the signed large core, and the physical source. Beyond that patch the remaining problem requires cancellation in the complete current or additional structure in its actual regular coefficient, rather than a stronger pointwise estimate of the raw pair product alone.
