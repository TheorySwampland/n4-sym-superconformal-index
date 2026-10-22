# Full-source Ward and reproducing closure

Date: 2026-10-22. The balanced auxiliary field admits an exact insertion operator that translates all periodic and affine source variables. It converts a marked core or pole-loop anchor into the complete source of its fused one-body interaction. After the Gaussian and center averages, a one-leg adjugate kernel still satisfies an exact scaled reproducing identity. Higher minors retain their joint contraction identities but do not become determinant powers of that averaged kernel. These deductions await independent review.

The auxiliary field and its infinite-mode domination are those of [the full-source moment operator](finite-beta-affine-source-moment-operator.md). The actual outer boundary is represented by the fixed-rank matrix difference in [the outer source determinant](finite-beta-outer-boundary-source-determinant.md); its contour geometry is recorded in [the outer contour difference](finite-beta-outer-boundary-contour-difference.md). This note supplies the source insertion and averaged-kernel interfaces, without repeating those contour or matrix constructions.

## Field covariance

Keep the complete coefficients \(C_m,V_m\) at \(\delta_N=\beta/N^2\). Write

$$
e_m(x)=e^{2\pi imx},\qquad
\upsilon=\sum_{m\ge1}V_m,\qquad
g(x)=\sum_{m\ge1}
\left[(s_m^++xt_m^+)e_m(x)+(s_m^-+xt_m^-)e_{-m}(x)\right],
\tag{1}
$$

where the four fields have the balanced complex-Gaussian law specified in the moment-operator note. Its covariance is bilinear, without complex conjugating \(g(y)\):

$$
\boxed{
\begin{aligned}
\mathcal U(x,y)
&:=\mathbb E[g(x)g(y)]\\
&=(x-y)h(e^{2\pi i(x-y)})
+v(e^{2\pi i(x-y)}).
\end{aligned}}
\tag{2}
$$

Thus \(\mathcal U(x,y)=\mathcal U(y,x)\) and \(\mathcal U(x,x)=2\upsilon\). In particular,

$$
\prod_{i<j}e^{\mathcal U(x_i,x_j)}
=e^{-K\upsilon}\mathbb E e^{\sum_{j=1}^K g(x_j)}.
\tag{3}
$$

All formulas can first be read with a mode cutoff \(M\), replacing each sum and \(\upsilon\) by its truncated version. Their infinite-mode limits are justified below.

## Exact insertion operator

Treat \(s_m^\pm,t_m^\pm\) as independent deterministic source coordinates before applying the Gaussian average. The second-order source operator is

$$
\mathcal D=
\sum_{m\ge1}
\left[
V_m\partial_{s_m^+}\partial_{s_m^-}
+C_m\left(
\partial_{t_m^+}\partial_{s_m^-}
-\partial_{s_m^+}\partial_{t_m^-}
\right)\right].
\tag{4}
$$

At finite cutoff define

$$
\boxed{
\begin{aligned}
\mathcal B_x=[\mathcal D,g(x)]
=\sum_m\big[
&(V_m-C_mx)e_{-m}(x)\partial_{s_m^+}\\
&+(V_m+C_mx)e_m(x)\partial_{s_m^-}\\
&+C_me_{-m}(x)\partial_{t_m^+}
-C_me_m(x)\partial_{t_m^-}\big].
\end{aligned}}
\tag{5}
$$

The elementary commutators are

$$
[\mathcal D,\mathcal B_x]=0,\qquad
[\mathcal B_x,\mathcal B_y]=0,\qquad
[\mathcal B_x,g(y)]=\mathcal U(x,y).
\tag{6}
$$

Consequently \(\exp\mathcal B_x\) translates the field by
\(g(y)\mapsto g(y)+\mathcal U(x,y)\). The Gaussian insertion identity is

$$
\boxed{
\mathbb E\!\left[e^{g(x)-\upsilon}F(g)\right]
=\mathbb E F(g+\mathcal U(x,\cdot))
=\mathbb E[(e^{\mathcal B_x}F)(g)].}
\tag{7}
$$

Here \(F\) may be a moment polynomial, an adjugate entry, a complementary minor, or their finite one-body variations. These are entire source observables with the exponential domination furnished by the balanced construction. Formula (7) is applied to these observables, not to an inverse moment matrix with possible poles.

For \(r\) anchors the exact normalized identity is

$$
\boxed{
\begin{aligned}
&e^{-K\upsilon}
\mathbb E\!\left[e^{\sum_{a=1}^r g(x_a)}F(g)\right]\\
&\quad=
e^{-(K-r)\upsilon}
e^{\sum_{a<b}\mathcal U(x_a,x_b)}
\mathbb E F\!\left(g+\sum_{a=1}^r\mathcal U(x_a,\cdot)\right).
\end{aligned}}
\tag{8}
$$

Thus the hierarchy closes under explicit source translations and anchor pair factors. It does not require replacing a Gaussian average of an inverse by the inverse of an averaged moment matrix.

## Ward insertion

Differentiating the field at a moving point generates a mixed mark operator:

$$
\boxed{
e^{\mathcal D}[g'(x)F]
=\bigl(g'(x)+\mathcal B'_x\bigr)e^{\mathcal D}F.}
\tag{9}
$$

More explicitly,

$$
\begin{aligned}
\mathcal B'_x=\sum_m\big[
&\{-C_m-2\pi im(V_m-C_mx)\}e_{-m}(x)\partial_{s_m^+}\\
&+\{C_m+2\pi im(V_m+C_mx)\}e_m(x)\partial_{s_m^-}\\
&-2\pi im C_m
\{e_{-m}(x)\partial_{t_m^+}
+e_m(x)\partial_{t_m^-}\}\big].
\end{aligned}
\tag{10}
$$

Since \(\partial_x\mathcal U(x,y)|_{y=x}=0\), there is no additional diagonal correction when the Ward insertion is attached to the same anchor:

$$
\boxed{
e^{-\upsilon}
\mathbb E[e^{g(x)}g'(x)F(g)]
=\mathbb E[(e^{\mathcal B_x}\mathcal B'_xF)(g)].}
\tag{11}
$$

Applied to remaining particles, \(\mathcal B'_x\) inserts their complete source force,

$$
\mathcal B'_x e^{\sum_jg(y_j)}
=
\left[\sum_j\partial_x\mathcal U(x,y_j)\right]
e^{\sum_jg(y_j)}.
\tag{12}
$$

The affine \(C_m\)-terms in (10) are essential. They include both the derivative of the mark and the derivative of its Fourier factor. Ordinary one-body differentiation with those terms omitted would not be the Ward identity of the full source.

## Marked pole and fusion normalization

The rank-one pole-loop term in the outer determinant contains a factor \(e^{g(x_0)}\) multiplying a cofactor with \(K-1\) remaining integrations. Its center factor \(e^{2\pi i\lambda x_0}\) and Gaussian factor \(e^{i\pi Kx_0^2}\) remain outside the source translation. Equation (7) gives exactly

$$
e^{-K\upsilon}\mathbb E[e^{g(x_0)}F_{K-1}(g)]
=e^{-(K-1)\upsilon}
\mathbb E F_{K-1}(g+\mathcal U(x_0,\cdot)).
\tag{13}
$$

Thus the diagonal Gaussian factor \(e^\upsilon\) changes the source constant to the correct \(K-1\) value. It is not discarded.

The remaining translation multiplies each one-body weight by \(e^{\mathcal U(x_0,x)}\). To identify the complete fused interaction, retain the center integral until the anchor has been included. With \(S_{\rm rem}=\sum_{j=1}^{K-1}x_j\),

$$
\begin{aligned}
K\left(x_0^2+\sum_jx_j^2\right)
-(x_0+S_{\rm rem})^2
={}&(K-1)\sum_jx_j^2-S_{\rm rem}^2\\
&+\sum_j(x_j-x_0)^2.
\end{aligned}
\tag{14}
$$

The sine product likewise factors into the remaining Vandermonde and
\(\prod_j(2\sin\pi(x_j-x_0))^2\). Hence each marked interaction is exactly

$$
c_\delta\,e^{i\pi(x-x_0)^2}
(2\sin\pi(x-x_0))^2e^{\mathcal U(x_0,x)}
=W_\delta(p^{x-x_0}).
\tag{15}
$$

The scalar powers agree because
\(\binom K2=\binom{K-1}2+(K-1)\). The additional \(c_\delta^{K-1}\) from the rank-\(K\) pair normalization supplies the \(K-1\) constants in (15), leaving the usual rank-\(K-1\) normalization. Thus an external weight \(U_y(x)\) becomes the full fused weight \(U_y(x)W_\delta(p^{x-x_0})\), with no residual diagonal-source or pair-scalar factor.

This is a translation of auxiliary source coordinates. It does not move a physical integration point through a divisor or change the chosen one-sided physical cut. The prescribed pole-loop incidence and residue coefficient remain those of the outer-contour construction.

## Averaged adjugate kernel

Fix a compact integration chain \(C\), a reference differential \(d\mu\), and a one-body weight

$$
w_{\lambda,g}(x)=
e^{i\pi Kx^2+2\pi i\lambda x+g(x)}U(x).
\tag{16}
$$

The external \(U\) can be any of the prescribed ordinary or fused weights on its fixed admissible cut. Define column vectors

$$
\phi_a(x)=e^{2\pi iax},\qquad
\psi_a(x)=e^{-2\pi iax},\qquad 0\le a<K,
$$
$$
M_{\lambda,g}=\int_C
\psi(x)\phi(x)^{\mathsf T}w_{\lambda,g}(x)\,d\mu(x).
\tag{17}
$$

Thus \(M_{ab}=m_{b-a}\), the transpose of the usual Toeplitz convention; its determinant is unchanged. This orientation makes the fixed range explicit.

For nonsingular \(M\), set

$$
K_{\lambda,g}(x,y)
=\phi(x)^{\mathsf T}M_{\lambda,g}^{-1}
\psi(y)w_{\lambda,g}(y).
\tag{18}
$$

The entire object used in every average is instead

$$
R_{\lambda,g}(x,y)
=\phi(x)^{\mathsf T}\operatorname{adj}(M_{\lambda,g})
\psi(y)w_{\lambda,g}(y).
\tag{19}
$$

Let \(\mathscr L_K\) be the common linear functional consisting of the balanced Gaussian average, the factor \(e^{-K\upsilon}\), and the full Abel-regularized Fresnel center integral, including any common physical scalar normalization. Define

$$
Z=\mathscr L_K[\det M],\qquad
\overline R(x,y)=\mathscr L_K[R_{\lambda,g}(x,y)].
\tag{20}
$$

The matrix identity \(\operatorname{adj}(M)M=(\det M)I\) proves, without an inverse,

$$
\int_C\overline R(x,y)\phi(y)^{\mathsf T}\,d\mu(y)
=Z\phi(x)^{\mathsf T}.
\tag{21}
$$

All these kernels have range in the same span of the fixed functions \(\phi_a\). Writing \(\overline R(x,y)=\phi(x)^{\mathsf T}B(y)\), equation (21) immediately gives

$$
\boxed{
\int_C\overline R(x,z)\overline R(z,y)\,d\mu(z)
=Z\,\overline R(x,y),\qquad
\int_C\overline R(x,x)\,d\mu(x)=KZ.}
\tag{22}
$$

This is an exact reproducing closure after both averages. If \(Z\ne0\), \(\overline R/Z\) is an idempotent finite-rank integral kernel. If \(Z=0\), (22) remains valid as a polynomial identity and asserts no normalization or nonvanishing. No positivity or orthogonality is implied.

## Joint minor hierarchy

For nonsingular \(M\), define

$$
\mathcal J_r(\mathbf x;\mathbf y)
=(\det M)
\det_{1\le a,b\le r}[K_{\lambda,g}(x_a,y_b)],
\qquad \mathcal J_0=\det M.
\tag{23}
$$

Jacobi's complementary-minor identity extends this expression as an entire moment polynomial through singular \(M\). Let \(\overline{\mathcal J}_r=\mathscr L_K[\mathcal J_r]\). The fixed-rank contraction identity survives the average:

$$
\boxed{
\int_C
\overline{\mathcal J}_{r+1}
(\mathbf x,z;\mathbf y,z)\,d\mu(z)
=(K-r)\overline{\mathcal J}_r(\mathbf x;\mathbf y),
\qquad 0\le r<K.}
\tag{24}
$$

The anchor factors in each one-leg minor are \(e^{\sum_b g(y_b)}\). Thus (8), with anchors \(y_b\), supplies its exact source translation and pair factor. On the physical diagonal \(\mathbf x=\mathbf y\), these are the ordinary fixed-particle interactions.

Equation (22) does not make the whole averaged hierarchy determinantal. In general,
\(\overline{\mathcal J}_r\) cannot be replaced by
\(Z^{1-r}\det[\overline R(x_a,y_b)]\).
An explicit source obstruction is the cross-copy part of the source operator. If
\(\mathbf l_m=(s_m^+,t_m^+)\),
\(\mathbf r_m=(s_m^-,t_m^-)\), and
\(\mathsf K_m=\left(\begin{smallmatrix}V_m&-C_m\\ C_m&0\end{smallmatrix}\right)\),
then for independent source copies \(u,v\),

$$
\mathcal C_{uv}
=\sum_m\left[
\partial_{\mathbf l_m^u}^{\mathsf T}\mathsf K_m
\partial_{\mathbf r_m^v}
+\partial_{\mathbf l_m^v}^{\mathsf T}\mathsf K_m
\partial_{\mathbf r_m^u}\right].
\tag{25}
$$

The exact product rule is

$$
\boxed{
\left.e^{\mathcal D}(FG)\right|_0
=
\left.
e^{\mathcal D_u+\mathcal D_v+\mathcal C_{uv}}
F(u)G(v)\right|_{u=v=0}.}
\tag{26}
$$

The product of separate averages omits \(\mathcal C_{uv}\). Its nonzero periodic and affine contractions are precisely the mixed source insertions that a single averaged inverse would lose. All higher identities are therefore retained as the joint, inverse-free hierarchy (23)--(26), together with the translations (8).

Equation (26) concerns the Gaussian source average. The common Abel center variable must also remain jointly averaged across the minor. Consequently, no determinant factorization follows when the source cross-copy operator vanishes; the shared center average can still obstruct it even at \(C_m=V_m=0\).

## Infinite modes, binary lifts, and center

The balanced field converges normally on compact subsets of
\(|\operatorname{Im}x|<\sqrt{15}/8\), with exponential moments of its supremum at every fixed rank. The source translations in (5) decay geometrically faster than the field coefficients. The same estimates, with the harmless mode factors from differentiation, justify (7)--(12) and (23)--(26) by cutoff limits on the stated entire observables.

The actual upper radial segment has imaginary depth \(\sqrt{15}/16\), strictly inside this domain. Its paired differences also remain inside the affine pair identity's analytic strip. The source operators therefore apply to the prescribed strip-plus-radial chain without selecting new Fourier branches.

At positive Abel regulator all center integrals are ordinary integrals. After integrating the center variable, its Gaussian kernel converges uniformly on the compact set of possible sums \(S\), also for these fixed compact complex chains. The moment-operator domination then permits the Abel and source-cutoff limits in the displayed identities. The factor attached to a marked anchor remains \(e^{2\pi i\lambda x_0}\) until that step; a center-zero slice is not substituted for the full cube.

Finally, every one-particle moment still includes both lifts \(x=q-\eta\), \(\eta=0,1\). In the folded formula, the term \(-\mathfrak t(q)\) in the binary bracket remains after each translation (5). Thus neither the reproducing identity nor the Ward closure makes the affine marks naively periodic.

The resulting closure is exact at fixed rank. It supplies source-preserving identities for boundary and fusion calculations, but no rank-uniform smallness, positivity, or signed lower bound.
