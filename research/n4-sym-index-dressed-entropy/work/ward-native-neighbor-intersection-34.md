# Native neighboring intersection

Date: 2026-10-23. Batch 34. Butler's intersection theorem gives a positive two-component decomposition for the ordinary transformed Macdonald polynomials used in the endpoint norm formula. Inverting the second Macdonald parameter preserves positivity after the appropriate grading shifts. The common module does not by itself make the signed star pairings positive.

## Source theorem and grading

Guo, Kang, and Xiong's August 2026 preprint [A solution to Butler's positivity conjecture, Theorem 2.3](https://arxiv.org/html/2608.11543v1) constructs, for two distinct one-box removals \(\lambda,\mu\) of a common partition, bigraded modules \(M,N\) satisfying
\[
\widetilde H_\lambda=T_\lambda F_N+F_M,\qquad
\widetilde H_\mu=T_\mu F_N+F_M,\qquad
N\cong M^*\otimes\mathrm{sgn}.
\tag{1}
\]
Here \(F_M,F_N\) are Frobenius characters, \(T_\sigma=q^{n(\sigma')}t^{n(\sigma)}\), and \(M\) is a quotient of both Garsia--Haiman modules. We use this preprint result as an external theorem. The following parameter conversion and application to the native endpoint formula are separate deductions.

Order the endpoints so that
\[
\delta=n(\lambda)-n(\mu)>0,\qquad
\eta=n(\mu')-n(\lambda')>0.
\tag{2}
\]
These are the row and column separations of the removed corners. Write
\[
a_0=n(\lambda'),\qquad b_0=n(\mu),\qquad
\mathsf H_\sigma[X]=J_\sigma[X/(1-u);h,u]
=u^{n(\sigma)}\widetilde H_\sigma[X;h,u^{-1}].
\tag{3}
\]
Every graded piece of \(M\) lies within
\[
0\le\deg_q\le a_0,\qquad 0\le\deg_t\le b_0.
\tag{4}
\]
Indeed \(M\) is a graded quotient of both fibers. Their degree bounds follow from nonnegative gradings and the reciprocity
\(\widetilde H_\sigma=q^{n(\sigma')}t^{n(\sigma)}\omega\widetilde H_\sigma(q^{-1},t^{-1})\). Taking the smaller bound in each variable gives (4).

## Positive native decomposition

Define
\[
I_{\lambda,\mu}=u^{b_0}F_M(h,u^{-1}),\qquad
J_{\lambda,\mu}=h^{a_0}F_N(h,u^{-1}).
\tag{5}
\]
Both are Schur-positive polynomials in \(h,u\), not merely Laurent polynomials. For the first, a graded component of degree \((i,j)\) contributes \(h^iu^{b_0-j}\), with nonnegative exponents by (4). For the second, duality in (1) gives
\[
J_{\lambda,\mu}=h^{a_0}\omega F_M(h^{-1},u).
\]
The same component contributes \(h^{a_0-i}u^j\) and a conjugated Schur function, again with nonnegative exponents.

Substitution into (1) proves
\[
\boxed{
\mathsf H_\mu=I_{\lambda,\mu}+h^\eta J_{\lambda,\mu},\qquad
\mathsf H_\lambda=u^\delta I_{\lambda,\mu}+J_{\lambda,\mu}.
}
\tag{6}
\]
Equivalently,
\[
\boxed{
I_{\lambda,\mu}=
\frac{\mathsf H_\mu-h^\eta\mathsf H_\lambda}{1-h^\eta u^\delta},
\qquad
J_{\lambda,\mu}=
\frac{\mathsf H_\lambda-u^\delta\mathsf H_\mu}{1-h^\eta u^\delta}
}
\tag{7}
\]
are Schur-positive ordinary polynomials. The quotients have finite support; the assertion is stronger than positivity of the reciprocal denominator alone.

For the family in [the endpoint obstruction](ward-native-endpoint-norm-obstruction-33.md), take
\[
\lambda=(j+1,j+1),\qquad \mu=(j+2,j),\qquad \nu=(j+2,j+1).
\]
Then \(\delta=\eta=1\), and
\[
\mathsf H_{(j+2,j)}=I+hJ,\qquad
\mathsf H_{(j+1,j+1)}=uI+J.
\tag{8}
\]
This is an all-degree common decomposition for the endpoints whose weighted \(hu^2\) coefficients cancel as \(-1,+1\).

## Remaining complete trace

The source derivative preserves (6). Put
\[
R=\partial_{p_1}^{\,r}I_{\lambda,\mu},\qquad
S=\partial_{p_1}^{\,r}J_{\lambda,\mu},\qquad
\alpha_\sigma=\frac{W_ND_{N,\sigma}}{c_\sigma c'_\sigma}.
\]
Assume both endpoints have length at most \(N\). Their complete contribution is
\[
\begin{aligned}
&\alpha_\mu\langle R+h^\eta S,R+h^\eta S\rangle_*
+\alpha_\lambda\langle u^\delta R+S,u^\delta R+S\rangle_*\\
&\quad=(\alpha_\mu+u^{2\delta}\alpha_\lambda)\langle R,R\rangle_*
+2(h^\eta\alpha_\mu+u^\delta\alpha_\lambda)\langle R,S\rangle_*\\
&\qquad\quad+(h^{2\eta}\alpha_\mu+\alpha_\lambda)\langle S,S\rangle_*.
\end{aligned}
\tag{9}
\]
The three scalar coefficients on the right are positive formal series. The star pairings remain signed Euler quantities. Schur positivity of \(R,S\) alone does not settle their signs, since
\(\langle p_\rho,p_\rho\rangle_*=z_\rho\prod_i(1-h^{\rho_i})(1-u^{\rho_i})\).

Thus (9) identifies the common module and mixed pairing that a neighboring-endpoint injection must control. It does not prove positivity of each pair, and it retains the complete boundary weights. If one endpoint lies outside the rank cutoff, the missing term cannot be inserted without an additional boundary identity.
