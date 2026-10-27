# A shared inverse for the middle covariance cover

Date: 2026-10-27. This note selects a direct certificate in the original centered moment coordinate. A fixed finite positive Gram matrix can share the complete point operators and one point inverse across a radial interval. A relative operator inequality controls the loss in the positive vector contribution. No moving affine constraint or transported Gram tail is introduced.

The actual profile is \(\psi_{54}\) from [the earlier-plateau construction](one-nome-earlier-plateau-profile-54.md). On \([0.45,0.7]\) it agrees exactly with \(\psi_{45}\): the intermediate \(\psi_{53}\) equals \(\psi_{47}\) through \(0.75\), and \(\psi_{54}\) first changes it above \(0.71\). Thus the original-phase height, derivative, and exact center Jacobian apply on the proposed middle cover.

This is an analytic certificate implication, not a claim that the new middle cells have passed.

## A finite Gram in the original centered coordinate

Let \(G\ge0\) be a fixed Hermitian matrix on modes \(1,\ldots,M\). Keep mode one in this matrix. Define
\[
 q_G=\sum_{k=1}^M\frac{G_{kk}}k,\qquad
 q_n=\sum_{k=1}^{M-n}\frac{G_{k,k+n}}{\sqrt{k(k+n)}},
 \qquad
 \eta_n=\sqrt n\,\overline{q_n}\quad(n\ge2),
 \tag{1}
\]
and set \(\eta_n=0\) for \(n\ge M\). Let \(C\) be the compression of \(G\) to modes \(k\ge2\), extended by zero.

For \(h_k(u)=u^k/\sqrt{k}\), Jensen's inequality gives
\[
 \left(\int h\,d\rho\right)^*G\left(\int h\,d\rho\right)
 \le\int h^*Gh\,d\rho.
\]
On the actual centered shape, \(\rho_1=0\). Its first harmonic disappears, but the mode-one entries of \(G\) still contribute to (1). Consequently
\[
 \boxed{y^*Cy\le q_G+2\operatorname{Re}(\eta^*y).}
 \tag{2}
\]
For the finite-rank moment vector \(X_k=P_k/\sqrt{k}=Ny_k\), this is the exact pointwise inequality
\[
 X^*CX\le N^2q_G+2N\operatorname{Re}(\eta^*X).
 \tag{3}
\]

A rational vector \(g\) and a positive rational \(\lambda\) give the convenient exact witness \(G=\lambda gg^*\). Its positivity is algebraic. The witness may be selected using finite diagnostics, but the rate and gap below still require complete outward bounds.

## Point data and the panel upper operator

Use the complete vector Nyström construction of batch 54. All operators in this section act on the original centered modes \(k\ge2\). Suppose point data give finite-support Hermitian operators \(R_0,N_0\), with \(N_0\ge0\), and
\[
 H(c_0)\le\overline H_0
 =\left(\frac12+e_0\right)I+R_0-N_0.
 \tag{4}
\]
The scalar tail is part of this upper operator. It is not a substitute for the actual trace-class physical operator in a Gaussian determinant.

On a panel, suppose the protected-disk Harnack bound and the complete remainder derivative yield
\[
 H(c(r))\le\overline H_I
 =\left(\frac12+e_I\right)I+R_0-\vartheta_I N_0,
 \qquad 0<\vartheta_I\le1.
 \tag{5}
\]
The same point matrices appear in (4) and (5). In the usual construction,
\[
 e_0=\varepsilon_{\rm vec}+\varepsilon_{\rm rem},
 \qquad
 e_I=\vartheta_I\varepsilon_{\rm vec}
       +\varepsilon_{\rm rem}+\Delta_I D_{\rm rem},
 \tag{6}
\]
where \(\Delta_I\) bounds displacement along the actual center path. Every source-factor, omitted-row, and finite arithmetic error remains in these quantities.

Put
\[
 A_0=I-\overline H_0+C.
\]
Choose certified constants \(\alpha_0>0\) and \(b_0\ge0\) satisfying
\[
 \boxed{A_0\ge\alpha_0I,\qquad N_0\le b_0A_0.}
 \tag{7}
\]
Both tests are finite LMIs plus the scalar tail. Outside the retained block, \(A_0=(1/2-e_0)I\), while \(N_0\) and \(C\) vanish.

The second inequality is preferable to the crude estimate
\(b_0=\|N_0\|/\alpha_0\). The stabilizing vector matrix already occurs positively inside \(A_0\), so its norm relative to \(A_0\) may be much smaller.

Define
\[
 \epsilon_I=\max(0,e_I-e_0),\qquad
 \delta_I=(1-\vartheta_I)b_0+\frac{\epsilon_I}{\alpha_0}.
 \tag{8}
\]
Then
\[
 \begin{aligned}
 I-H(c(r))+C
 &\ge I-\overline H_I+C\\
 &\ge A_0-(1-\vartheta_I)N_0-\epsilon_I I\\
 &\ge(1-\delta_I)A_0.
 \end{aligned}
 \tag{9}
\]
Thus the scalar condition \(\delta_I<1\) supplies a complete panel gap
\((1-\delta_I)\alpha_0\). It does not require a new physical operator evaluation or inverse on that panel.

If useful, a sharper panel test is the single finite LMI
\[
 (1-\vartheta_I)N_0+\epsilon_I I\le\delta_I A_0
 \tag{10}
\]
with \(\delta_I<1\), in place of the split scalar estimate (8).

## One point inverse and the complete rate error

Let \(\tau_0\) be a finite-support approximation to the complete point source and put
\[
 w_0=\tau_0+\eta,\qquad
 Q_0=w_0^*A_0^{-1}w_0.
 \tag{11}
\]
Because \(w_0\) has finite support and \(A_0\) has a scalar tail, \(Q_0\) is an ordinary finite-block inverse quadratic. It can be bounded by either an outward solve or the Schur LMI
\[
 \begin{pmatrix}A_{0,J}&w_0\\w_0^*&T_0\end{pmatrix}\ge0,
 \qquad T_0\ge Q_0.
 \tag{12}
\]
The separate gap in (7) is retained. Alternatively, any finite trial \(v\) gives
\[
 Q_0\le2\operatorname{Re}(w_0^*v)-v^*A_0v
              +\frac{\|w_0-A_0v\|^2}{\alpha_0}.
 \tag{13}
\]
This includes the finite inverse residual instead of treating a floating-point solve as exact.

Suppose the panel has complete source and scalar enclosures
\[
 \|\tau(c(r))-\tau_0\|\le\varepsilon_{\tau,I},
 \qquad
 \operatorname{Re}S(c(r))\le S_I.
 \tag{14}
\]
The source error includes the point linear tail, physical-factor remainder, finite arithmetic, and actual-path variation. Since \(G\) is fixed, its \(q_G,\eta,C\) have no radial variation.

From (9), inverse monotonicity and the triangle inequality in the \(A_0^{-1}\) norm give the explicit panel rate
\[
 \boxed{
 \mathfrak R_G(c(r))
 \le S_I+q_G+
 \frac{\left(\sqrt{T_0}
       +\varepsilon_{\tau,I}/\sqrt{\alpha_0}\right)^2}
      {1-\delta_I}.
 }
 \tag{15}
\]
Here
\[
 \mathfrak R_G(c)
 =\operatorname{Re}S(c)+q_G
     +(\tau(c)+\eta)^*(I-H(c)+C)^{-1}(\tau(c)+\eta).
\]
A strictly negative right side of (15), together with \(\delta_I<1\), is a complete finite certificate. It preserves the negative physical quadratic directions. Only the point inverse and the two relative point bounds (7) are shared; no unproved spectral invariance of the centered compression is assumed.

## Geometric full-source derivative tail

The linear derivative bound in the [batch-54 application note](one-nome-connected-annulus-theorem-54.md) remains useful near the middle endpoint, where an unweighted bound \(|f_m|<30\) can give a slow tail. Retain \(m<n\), and choose \(C_f\) such that
\[
 |f_m|\le C_fP^m\quad(m\ge n),\qquad P=|p|.
\]
The explicit complete physical choice is equation (30) of that note. For a panel radius bound \(r\), image-circle outer radius \(b\), image-disk radius \(a\), and \(d\le|1-c^2|\), put
\[
 z=Prb<1,\qquad
 T_0(z)=\sum_{m\ge n}z^m,\qquad
 T_1(z)=\sum_{m\ge n}m z^m.
\]
The omitted complete linear derivative is bounded by
\[
 \boxed{
 C_fa\left[
 \frac{P T_1(z)}z+
 \frac{(T_1(z)-T_0(z))/b^2+T_1(z)+T_0(z)}d
 \right].
 }
 \tag{16}
\]
These sums are elementary geometric tails. The division-free version in batch 54 handles \(z=0\). The physical part of the scalar derivative tail is
\[
 \frac{2C_fP^n r^{2n-1}}{1-Pr^2}.
 \tag{17}
\]
The measure derivative \(2r/(1-r^2)\) is retained separately. The improved ratio is \(Prb\), not \(rb\). These bounds retain every omitted physical source coefficient.

## Actual centering, coarea, and certificate scope

The [affine reference transport](one-nome-hyperbolic-covariance-transport-50.md) is an exact alternative: it changes original centering to \(v_a^*z=a\). The present route deliberately stays in the original coordinate, where the condition is exactly \(P_1=0\). A Gram matrix chosen in the reference coordinate cannot simply be reused unchanged here; it must either be transported with its full analytic column tails or replaced by an independently selected original-coordinate Gram.

For the present finite \(G\), no such tail is needed. The actual centered exponent is bounded pointwise by (3), and the unchanged negative-quadratic/coarea theorem applies to
\[
 H_{\rm eff}(c)=H(c)-C,\qquad
 \tau_{\rm eff}(c)=\tau(c)+\eta.
\]
This is a trace-class operator with the complete positive gap from (9). Its determinant prefactor uses the actual \(H-C\), not the scalar-tail upper operator \(\overline H_I-C\). The finite Gram preserves all weighted coefficient summability conditions.

Therefore a finite connected cover with a uniform negative upper bound from (15) gives the actual estimate
\[
 \operatorname{TV}(\text{covered middle interval})
       \le C_{\rm mid}N^4e^{-\gamma N^2},\qquad N\ge3,
 \tag{18}
\]
for some \(\gamma>0\). The original positive coarea factor
\((N^2-|P_2|^2)\delta^{(2)}(P_1)d\mu_N\), the full center angle, the scalar \(|1-c^2|^{-2}\), and the actual Jacobian
\(r|1+ir\psi_{54}'(r)|\) are retained. On the compact proposed interval the latter factors are uniformly bounded.

If the passing cells connect to the completed cover through \(0.45\), this exponentially small addition preserves its normalized signed value \(1+O(N^{-1})\) through the new endpoint. Until the cells pass, (15) is the actionable certificate condition; finite diagnostic rates alone do not establish (18).
