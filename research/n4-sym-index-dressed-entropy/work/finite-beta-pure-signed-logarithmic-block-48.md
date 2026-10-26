# Positive charge-class block and the missing mixed inequality

Date: 2026-10-27. For the consecutive-grid matrix, each charge-class diagonal block of the signed logarithmic form is positive semidefinite for every stage. Its only kernel is the constant vector, and its gap on the orthogonal complement is at least \(\log2\). The complete signed form still requires a sharp mixed-block inequality. An explicit cosine family shows that this mixed inequality cannot have a stage-independent strict margin.

The separate bare inverse is already established in [the circular period note](finite-beta-pure-circular-period-inverse-47.md). The issue here is positivity of \(\Sigma K\), which would imply semidefiniteness of the bare filling-action Hessian. The present argument does not prove positivity of the full matrix and does not imply physical filling concavity after endpoint motion and the complete source.

## The signed form

Write \(N=M-1\), and use the positive points \(a_p=p/M\), \(1\le p\le M-1\), and negative points \(b_q=q/N\), \(1\le q\le N-1\). Let

\[
L(x)=\log|2\sin\pi x|,
\qquad
\Sigma=\operatorname{diag}(\sigma_j),
\qquad
A=\Sigma K.
\tag{1}
\]

Congruence by \(\Sigma\) removes the signs from the off-diagonal kernel. With the two charge classes grouped, define

\[
G=\Sigma A\Sigma
=\begin{pmatrix}G_M&-C\\-C^T&G_N\end{pmatrix},
\qquad
C_{pq}=L(a_p-b_q).
\tag{2}
\]

For a positive integer \(m\ge2\), the block \(G_m\) on \(p=1,\ldots,m-1\) is

\[
(G_m)_{pp}=\log m-L(p/m),
\qquad
(G_m)_{pr}=-L((p-r)/m)\quad(p\ne r).
\tag{3}
\]

The sine products give

\[
G_m\mathbf1=0,
\qquad C\mathbf1=0,
\qquad C^T\mathbf1=0.
\tag{4}
\]

Thus the two charge-class indicators are exact kernel vectors of the full form. The unsettled question is positivity on the orthogonal complement of their span.

## An all-stage block theorem

Consider first the complete uniform \(m\)-grid, including zero. Its circular logarithmic Laplacian is

\[
(H_m)_{pp}=\log m,
\qquad
(H_m)_{pr}=-L((p-r)/m)\quad(p\ne r),
\quad 0\le p,r<m.
\tag{5}
\]

The constant vector is its zero mode. The Fourier eigenvalue at \(1\le k<m\), with \(t=k/m\), is

\[
\boxed{
\lambda_m(k)=
\sum_{\ell=0}^{\infty}
\left[
\frac1{2(\ell+t)}
+\frac1{2(\ell+1-t)}
-\frac1{\ell+1}
\right].
}
\tag{6}
\]

One derivation replaces \(L(x)\) by
\(L_r(x)=\log|1-r e^{2\pi ix}|\), expands
\(L_r=-\sum_{n\ge1}r^n\cos(2\pi nx)/n\), and applies the finite Fourier transform. The eigenvalue is

\[
\log(1-r^m)
+\frac m2\sum_{\ell\ge0}
\left[
\frac{r^{k+\ell m}}{k+\ell m}
+\frac{r^{m-k+\ell m}}{m-k+\ell m}
\right].
\tag{7}
\]

Taking \(r\uparrow1\) after the indicated cancellation gives (6). The series is convergent. Each symmetric reciprocal pair in (6) is minimized at \(t=1/2\), so

\[
\lambda_m(k)
\ge\sum_{\ell\ge0}
\left[\frac1{\ell+1/2}-\frac1{\ell+1}\right]
=2\log2.
\tag{8}
\]

Now let \(v\in\mathbb C^{m-1}\) satisfy \(\sum_pv_p=0\), and extend it by \(v_0=0\). The extension has zero mean on the complete grid. From (3) and (5),

\[
\langle v,G_mv\rangle
=\langle v_{\rm ext},H_mv_{\rm ext}\rangle
-\sum_{p=1}^{m-1}L(p/m)|v_p|^2.
\tag{9}
\]

Since \(L(x)\le\log2\), equations (8)–(9) prove

\[
\boxed{
\langle v,G_mv\rangle\ge\log2\,\|v\|_2^2
\quad\text{when }\sum_pv_p=0.
}
\tag{10}
\]

Together with \(G_m\mathbf1=0\), this proves \(G_m\succeq0\) and \(\ker G_m=\operatorname{span}\mathbf1\). For \(m=2\), the mean-zero subspace is trivial and the statement has the same interpretation.

## The remaining sharp cross-block lemma

Restrict both charge classes to their mean-zero subspaces. The diagonal blocks in (2) are now positive definite by (10). The full positivity question is exactly

\[
\boxed{
\left\|G_M^{-1/2}C\,G_N^{-1/2}\right\|_{2\to2}\le1.
}
\tag{11}
\]

All inverses in (11) are on the mean-zero subspaces. Equivalently, the missing inequality is

\[
|u^*Cv|^2
\le (u^*G_Mu)(v^*G_Nv)
\quad\text{for all mean-zero }u,v.
\tag{12}
\]

The block theorem proves positivity for variations supported on only one charge class. It does not control the mixed term in (12).

There can be no stage-independent improvement of the right side of (11) to \(1-\varepsilon\), with \(\varepsilon>0\). To see this, take the centered cosine samples

\[
u_p=\cos(2\pi a_p)+\frac1{M-1},
\qquad
v_q=\cos(2\pi b_q)+\frac1{N-1}.
\tag{13}
\]

Their means are zero. Ordinary logarithmic-kernel quadrature gives

\[
\begin{aligned}
\frac{u^*G_Mu}{(M-1)^2}&\longrightarrow\frac14,\\
\frac{v^*G_Nv}{(N-1)^2}&\longrightarrow\frac14,\\
\frac{u^*Cv}{(M-1)(N-1)}&\longrightarrow-\frac14.
\end{aligned}
\tag{14}
\]

For completeness, the diagonal terms in (3) contribute at most \(O(M\log M)\), which vanishes after division by \(M^2\). Away from the logarithmic diagonal the sums are ordinary Riemann sums. In a diagonal strip of width \(\varepsilon\), the absolute normalized contribution is bounded by
\(C\varepsilon[1+|\log\varepsilon|]+C(\log M)/M\).
This follows by counting grid points in dyadic distance shells; the shortest cross-grid distance is \(1/[M(M-1)]\). Thus the strip can be removed uniformly and then restored. Finally,

\[
\int_0^1\int_0^1
\cos(2\pi x)\cos(2\pi y)L(x-y)\,dx\,dy=-\frac14
\tag{15}
\]

by the first Fourier coefficient of \(L\). The centering constants in (13) do not affect the limit. Equation (14) yields

\[
\frac{|u^*Cv|}{\sqrt{(u^*G_Mu)(v^*G_Nv)}}\longrightarrow1.
\tag{16}
\]

Therefore the mixed inequality must be sharp. A proof treating the mixed block as a uniformly small perturbation of the two positive diagonal blocks cannot work.

## An exact orthogonal Cauchy representation

A second structural identity comes from the cotangent coordinates

\[
\alpha_p=\cot\frac{\pi p}{M},
\qquad
\beta_q=\cot\frac{\pi q}{N}.
\tag{17}
\]

Define \(P_m(t)=\operatorname{Im}(t+i)^m\). Then \(P_M\) has degree \(M-1=N\), has roots \(\alpha_p\), and

\[
P_M'=M P_N.
\tag{18}
\]

Let \(D_\alpha=\operatorname{diag}(\alpha_p)\) and \(e=N^{-1/2}\mathbf1\). The characteristic polynomial of the compression of \(D_\alpha\) to \(e^\perp\) is the normalized derivative of the characteristic polynomial of \(D_\alpha\). This follows directly from

\[
\det(tI-D_\alpha)\,
e^T(tI-D_\alpha)^{-1}e
=\frac1N\frac d{dt}\det(tI-D_\alpha).
\tag{19}
\]

Hence the compression spectrum is exactly \(\{\beta_q\}\). Its normalized eigenvector matrix is

\[
\boxed{
W_{pq}=
\frac{\sin(\pi p/M)}
{\sqrt{MN}\,\sin\!\bigl(\pi(q/N-p/M)\bigr)},
\qquad
W^TW=I,
\quad
WW^T=I-ee^T.
}
\tag{20}
\]

To verify the normalization, \(\sum_p(\alpha_p-\beta_q)^{-1}=0\) follows from \(P_M'(\beta_q)=0\), and

\[
\sum_p\frac1{(\alpha_p-\beta_q)^2}
=\frac{MN}{1+\beta_q^2}.
\tag{21}
\]

Equation (21) follows from \(-P_M''(\beta_q)/P_M(\beta_q)\), using (18) and the trigonometric formula for \(P_m(\cot\theta)\). The cotangent difference formula then gives (20).

This representation supplies exact operator compression and Cauchy-minor identities. It has not yet supplied (11). In particular, applying operator Jensen to (20) produces logarithmic expressions weighted by \(W_{pq}^2\), whereas (12) contains unweighted logarithmic entries. Hadamard bounds on Cauchy minors also do not, by themselves, establish a quadratic inequality for arbitrary real endpoint vectors. An additional contraction or integral representation is needed.

## Status for the filling Hessian

For the bare matrix \(B=I-iK/\pi\), the filling-Hessian identity motivating this question is

\[
\operatorname{Herm}H_c=-2B^{-*}\Sigma K B^{-1}.
\tag{22}
\]

The new theorem is (10), together with the sharpness obstruction (16) and the exact compression (20). The joint claim \(\Sigma K\succeq0\) remains unproved; no counterexample was obtained. Consequently (22) does not yet yield an unconditional joint bare filling-concavity theorem. Moreover, even a proof of the ideal semidefinite statement would require a separate treatment of its flat direction and small eigenvalues under the actual physical endpoint and source perturbations.
