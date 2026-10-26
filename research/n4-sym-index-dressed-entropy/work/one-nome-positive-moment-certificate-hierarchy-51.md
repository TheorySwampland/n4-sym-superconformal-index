# A convergent positive-moment certificate hierarchy

Date: 2026-10-27. Batch 51, following commit 8488b1e. After the single unstable complex moment has been separated, the remaining shape problem has a convergent finite-dimensional convex formulation. Its variables are actual positive-circle moments, constrained by a Toeplitz positive semidefinite matrix and the original first-moment centering condition. An explicit Fejér construction bounds the truncation error. A finite dual certificate then lifts to the actual centered Haar integral without computing an infinite inverse.

This closes a methodological gap left by a fixed covariance multiplier: the optimized hierarchy converges to the complete stable shape variational problem. It supplies a rigorous way to certify a negative bound if one is obtained; no negative outer-center bound is established in this note. The complete spectral input and the compact auxiliary disk are furnished by the companion [single-moment reduction](one-nome-single-moment-positive-shape-reduction-51.md) and [rank-one certificate](one-nome-chiral-rank-one-certificate-51.md). New deductions await separate independent review.

## Stable shape problem

Work first in the original centered circle coordinate. For a probability measure \(\rho\), write

\[
m_k=\int_{\mathbb T}u^k\,d\rho(u),\qquad
m_0=1,\quad m_{-k}=\overline{m_k},\quad m_1=0,
\qquad y_k=m_k/\sqrt{k}\quad(k\ge2).
\tag{1}
\]

Finite Haar logarithmic energy means \(y\in\ell^2\). Let \(Q\) be Hermitian and let \(b\in\ell^2\), with

\[
A=I-Q\ge\gamma I>0.
\tag{2}
\]

The actual applications have a trace-class analytic \(Q\). The following weighted coefficient bounds hold uniformly on every compact center and auxiliary-source set used below:

\[
\begin{aligned}
B_1(b)&=\sum_{k\ge2}\sqrt{k}|b_k|<\infty,\\
Q_1(Q)&=\sum_{k,l\ge2}\frac{(k+l)|Q_{kl}|}{\sqrt{kl}}<\infty.
\end{aligned}
\tag{3}
\]

Define the complete stable variational value

\[
F(Q,b)=\sup_{\substack{\rho\ge0,\ \rho(\mathbb T)=1\\m_1=0,\ y\in\ell^2}}
\left\{2\operatorname{Re}(b^*y)-y^*Ay\right\}.
\tag{4}
\]

Every complex moment is retained. The bound \(F\le\|b\|^2/\gamma\) follows by completing the square, and the uniform measure gives \(F\ge0\). The scalar term and the negative auxiliary Gaussian term in the complete center action are added after evaluating (4).

## Finite positive-moment cone

For \(J\ge2\), let

\[
T_J(m)=\bigl(m_{j-k}\bigr)_{0\le j,k\le J},
\qquad
\mathcal C_J=\{m_0=1,\ m_1=0,\ m_{-k}=\overline{m_k},\ T_J(m)\succeq0\}.
\tag{5}
\]

Every member has \(|m_k|\le1\) by its two-by-two principal minors. Thus \(\mathcal C_J\) is compact and convex. Let \(P_J\) select indices \(2,\ldots,J\), and put

\[
A_J=I-P_JQP_J,\qquad b_J=P_Jb,
\qquad
F_J(Q,b)=\max_{m\in\mathcal C_J}
\left\{2\operatorname{Re}(b_J^*y)-y^*A_Jy\right\}.
\tag{6}
\]

Here the vector \(y\) in (6) has only \(J-1\) entries. The gap (2) implies \(A_J\ge\gamma I\), so (6) is a strictly concave quadratic maximization over a convex semidefinite set. Its optimizer is unique. The feasible point with \(m_k=0\) for \(k\ge1\) has \(T_J=I\); positivity is not imposed only at a sampled set of circle angles.

The finite cone is exactly the cone of truncated moments of positive probability measures. An elementary proof is useful. Realize \(T_J\) as a Gram matrix of vectors \(v_0,\ldots,v_J\). The shift \(v_j\mapsto v_{j+1}\), \(0\le j<J\), preserves every inner product by the Toeplitz identity, so it is a well-defined isometry between subspaces of equal dimension. Extend it to a unitary operator on the whole finite Gram space. Its spectral measure in the unit vector \(v_0\) represents all \(m_k\), \(|k|\le J\). Taking the inverse unitary if required fixes the chosen convention for the Fourier sign. This proves existence of a finite positive atomic representing measure, with \(m_1=0\).

That representing measure can have infinite logarithmic energy. The following explicit smoothing is what controls this issue.

## An explicit complete error bound

Set

\[
\begin{aligned}
\varepsilon_J(Q,b)
&=2\sum_{k>J}\frac{|b_k|}{\sqrt{k}}
+\sum_{\max(k,l)>J}\frac{|Q_{kl}|}{\sqrt{kl}},\\
C(Q,b)&=2B_1(b)+Q_1(Q).
\end{aligned}
\tag{7}
\]

Then

\[
\boxed{
F_J(Q,b)-\frac{C(Q,b)}{J+1}
\le F(Q,b)\le F_J(Q,b)+\varepsilon_J(Q,b).
}
\tag{8}
\]

For the upper bound, truncate any actual positive measure. Its retained moments lie in \(\mathcal C_J\). The omitted source and physical quadratic terms have absolute value at most \(\varepsilon_J\), because \(|m_k|\le1\). Its omitted Haar contribution is
\(-\sum_{k>J}|m_k|^2/k\le0\), so it can be discarded in an upper estimate. This proves the right side of (8).

For the converse, let \(m\in\mathcal C_J\), and define the trigonometric polynomial density

\[
\rho_J(\theta)=\frac1{2\pi}
\sum_{|k|\le J}\left(1-\frac{|k|}{J+1}\right)m_ke^{-ik\theta}.
\tag{9}
\]

If \(v(\theta)=(1,e^{i\theta},\ldots,e^{iJ\theta})^T\), this equals
\(v(\theta)^*T_J(m)v(\theta)/(2\pi(J+1))\). It is nonnegative, integrates to one, and has first moment zero. Its moments are

\[
\widetilde m_k=
\begin{cases}(1-k/(J+1))m_k,&1\le k\le J,\\0,&k>J.
\end{cases}
\tag{10}
\]

It has finite logarithmic energy. Put \(t_k=1-k/(J+1)\). The change of its linear term is bounded by \(2B_1/(J+1)\). Since
\(0\le1-t_kt_l\le(k+l)/(J+1)\), the physical quadratic change is bounded by \(Q_1/(J+1)\). Its negative Haar term improves:

\[
-\sum_{k=2}^Jt_k^2\frac{|m_k|^2}{k}
\ge-\sum_{k=2}^J\frac{|m_k|^2}{k}.
\tag{11}
\]

Thus the complete value at (9) is at least the finite value in (6) minus \(C/(J+1)\). Apply this to the finite optimizer to prove the left side of (8).

The proof of (8) uses no stability assumption; stability makes the finite maximization convex to solve. Under the actual analytic coefficient bounds, \(\varepsilon_J\) decays geometrically, while the displayed converse error is \(O(J^{-1})\). Both estimates are uniform over families with common bounds in (3) and common analytic tails. No unproved decay of the maximizing measure's moments is assumed.

## Finite support dual

For a finite vector \(g=(g_2,\ldots,g_J)\), define

\[
\ell_g(u)=2\operatorname{Re}\sum_{k=2}^J
\frac{\overline{g_k}u^k}{\sqrt{k}}.
\tag{12}
\]

Its centered positive-measure support value is

\[
\begin{aligned}
h_J(g)
&=\max_{m\in\mathcal C_J}2\operatorname{Re}(g^*y)\\
&=\min_{\lambda\in\mathbb C}\max_{|u|=1}
\{\ell_g(u)-2\operatorname{Re}(\overline\lambda u)\}.
\end{aligned}
\tag{13}
\]

The first equality with actual probability measures follows from the finite unitary construction above. The second is elementary finite-moment duality: take the compact convex hull of the vectors
\((\operatorname{Re}u,\operatorname{Im}u,\ell_g(u))\), and support its upper boundary above the origin in the first two coordinates. The origin lies in the interior of their disk, so a finite supporting slope exists. This proves equality, not just weak duality. The minimizing slope can be taken bounded in terms of \(\|\ell_g\|_\infty\), because the displayed maximum tends to infinity with \(|\lambda|\).

For any finite vector \(y_0\), put \(g=b_J-A_Jy_0\). Completing the square gives

\[
\boxed{
F_J(Q,b)\le y_0^*A_Jy_0+h_J(g).
}
\tag{14}
\]

If \(y_0\) is the unique optimizer in (6), first-order optimality gives
\(\operatorname{Re}(g^*(y-y_0))\le0\) on \(\mathcal C_J\). Hence
\(h_J(g)=2\operatorname{Re}(g^*y_0)\), and equality holds in (14). The optimized finite dual has no covariance-relaxation gap.

A concrete upper certificate needs only a vector \(y_0\), a scalar \(r\), and a complex \(\lambda\) satisfying

\[
\boxed{
r+2\operatorname{Re}(\overline\lambda u)-\ell_{b_J-A_Jy_0}(u)\ge0
\quad\text{for every }|u|=1.
}
\tag{15}
\]

Then \(F_J\le y_0^*A_Jy_0+r\). The polynomial inequality can be verified by a positive semidefinite trigonometric Gram witness or by an outward one-dimensional enclosure with a strict slack. Floating solver output or positivity on a grid alone is not a certificate.

## Lift to the actual centered Haar measure

Let \(X_k=P_k/\sqrt{k}\), \(k\ge2\), on the actual centered coarea measure \(\sigma_N\). Write

\[
\mathcal Z_N(Q,b)=
\int \exp\{X^*QX+2N\operatorname{Re}(b^*X)\}\,d\sigma_N.
\tag{16}
\]

The [negative-quadratic centered Haar theorem](one-nome-negative-quadratic-rate-47.md) applies to the actual trace-class analytic \(Q\) with (2). Extend \(y_0\) by zero and choose the complete source

\[
t=Ay_0.
\tag{17}
\]

Its Gaussian rate is exactly
\(t^*A^{-1}t=y_0^*Ay_0=y_0^*A_Jy_0\). No approximation of the infinite inverse is involved. The remaining source \(b-t\) has retained part \(g=b_J-A_Jy_0\) and tail
\(b_k+\sum_{l=2}^JQ_{kl}(y_0)_l\), \(k>J\).

For any certificate (15), positivity of the actual empirical measure bounds this residual linear source pointwise. Define

\[
\Delta_J(Q,b;y_0)=
2\sum_{k>J}\frac{1}{\sqrt{k}}
\left|b_k+\sum_{l=2}^JQ_{kl}(y_0)_l\right|.
\tag{18}
\]

The actual finite-rank comparison yields

\[
\boxed{
\mathcal Z_N(Q,b)
\le C_0N^4
\exp\left\{N^2\left[y_0^*A_Jy_0+r+
\Delta_J(Q,b;y_0)\right]\right\}.
}
\tag{19}
\]

The constant is rank independent under the weighted analyticity hypotheses of that theorem. It is uniform for fixed \(J\), uniformly gapped \(Q\), and bounded certificate data on compact parameter sets. The determinant belongs to the actual \(Q\). Neither the shape measure nor its positivity constraint is replaced by a Gaussian.

At the finite optimizer, \(|(y_0)_l|\le1/\sqrt l\). Consequently

\[
\Delta_J(Q,b;y_0)
\le 2\sum_{k>J}\frac{|b_k|}{\sqrt k}
+2\sum_{k>J,\ 2\le l\le J}\frac{|Q_{kl}|}{\sqrt{kl}}.
\tag{20}
\]

This complete analytic tail tends to zero geometrically on the actual compact sets. Combining the exact optimized finite dual, (8), and (19) shows that the achievable finite-certificate rate converges to \(F(Q,b)\). Any desired fixed accuracy can be chosen by fixing \(J\) first and then taking the rank limit. No estimate uniform in a growing \(J(N)\) is needed for this implication.

For an approximate optimizer one can use the actual tail (18), rather than assuming the moment bound in (20). Every finite arithmetic or physical-factor error must be enclosed separately in the finite quadratic term and in (15); the symbols in (6) are the exact physical coefficients.

## Use with the complete single-moment reduction

The companion spectral theorem proves, on reference heights \(Y\in[0.485,0.49]\),

\[
H(d)\le\frac9{10}I+6uu^*,
\qquad Q_d=H(d)-6uu^*\le\frac9{10}I.
\tag{21}
\]

The rational vector \(u\) has finite support. The companion positive Hubbard–Stratonovich identity retains only the disk \(|\zeta|\le3\), with multiplicative loss at most
\((1-e^{-N^2/8})^{-1}\). It is an identity and comparison for the actual finite-rank positive shape integral, not merely a variational replacement.

For application of (5), pull this stable problem back to the original centered coordinate using [the exact unitary transport](one-nome-hyperbolic-covariance-transport-50.md). Let

\[
c=\tanh(s+it),\quad a=\tanh s,\quad d=i\tan t,
\qquad \beta_k=a^k/\sqrt{k},\qquad U=U_a,
\qquad A_d=I-Q_d.
\tag{22}
\]

All modes are included in (22). The transformed moments satisfy \(z=\beta+U^*y\), with \(y_1=0\). At a fixed auxiliary variable, the original-coordinate stable data are

\[
\begin{aligned}
Q_c&=UQ_dU^*,\\
b_{c,\zeta}&=U\{\tau(d)+\sqrt6\,\zeta u-A_d\beta\},\\
\sigma_{c,\zeta}
&=\operatorname{Re}S(d)-|\zeta|^2
+2\operatorname{Re}\{(\tau(d)+\sqrt6\,\zeta u)^*\beta\}
-\beta^*A_d\beta.
\end{aligned}
\tag{23}
\]

Compress the first two lines to modes \(k\ge2\). Their stable gap is at least \(1/10\), and the fixed-auxiliary action is exactly

\[
\sigma_{c,\zeta}+2\operatorname{Re}(b_{c,\zeta}^*y)
+y^*(Q_c-I)y.
\tag{24}
\]

The formulas follow by expanding the complete stable reference action on \(z=\beta+U^*y\). The scalar and linear terms created by the affine shift are retained. In particular, Fejér smoothing is applied to \(y_1=0\), which it preserves; applying it directly to the moving reference constraint \(v_a^*z=a\) would require a separate correction.

On a compact actual radial interval with upper endpoint strictly below one, all the data in (23) have common analytic tails and bounded coefficient sums (3), uniformly for \(|\zeta|\le3\). The hierarchy therefore approximates the complete fixed-auxiliary variational value uniformly. A family of finite certificates satisfying

\[
\sigma_{c,\zeta}+y_0^*A_Jy_0+r+
\Delta_J(Q_c,b_{c,\zeta};y_0)\le-\delta
\tag{25}
\]

throughout that radial interval and auxiliary disk would give the actual exponentially suppressed center contribution, including its auxiliary integration and coarea prefactors. The companion theorem records the resulting polynomial prefactor. One can certify (25) on finitely many parameter patches with strict slack; optimizing at sampled parameters alone does not establish it.

Conversely, if the complete compact stable-auxiliary variational maximum has a uniform negative margin, (8), (14), and (20) show that sufficiently large finite moment order and finite dual accuracy can detect it. This is a convergence statement about a certificate method. The required negative margin has not been proved, and no new radial interval, full one-nome limit, or four-charge coefficient theorem is claimed here.
