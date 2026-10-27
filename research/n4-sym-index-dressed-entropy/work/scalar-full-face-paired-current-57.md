# Full two-scalar paired current and its common-zero obstruction

Date: 2026-10-27. Batch 57. The complete scalar and regular interaction of one string with its singleton core has a simpler paired expansion on the original two-scalar face. Its actual center integral closes on two explicit residue observables. Combining these with the complete core gives an exact finite-rank Macdonald contraction, with all transverse orders retained.

The complete numerator does not always share the denominator's zeros. For a rank-two core and a string of length \(N-2\), both simple two-scalar denominator zeros persist at the original fifth-root regulator, while the full paired core current is nonzero and of order \(N^{-2}\). Thus a relative comparison with the zero-defect core cannot hold uniformly on this face. This is a statement about the actual signed current, including its scalar cross factor.

## Physical face and core

On the original two-scalar coefficient face, the physical letter and its residual part are
\[
f=x+u-xu,
\qquad g=(1-x)u.
\]
Write
\[
x=\zeta e^{\delta_N},\qquad
y=x^{-1},\qquad
\zeta=e^{2\pi i/5},\qquad
\delta_N=\kappa/N^2,\qquad
\mathfrak q=xu,\qquad u=y\mathfrak q.
\tag{1}
\]
The auxiliary Macdonald parameter \(\mathfrak q\) is not either original derivative fugacity. Assume \(0<|\mathfrak q|\le\rho<1\); formulas at \(\mathfrak q=0\) follow by continuation. Let \(N=n+\ell\), \(X=x^\ell\), and initially take \(5\mid\ell\), so \(X=e^{\delta_N\ell}>1\). The exact rational identities below also apply wherever their stated contours separate the poles.

Use the exterior normalization recalled in [batch 56](scalar-fifth-root-conditioning-obstruction-56.md):
\[
\mathscr P_n^{\mathrm{out}}[F]
=y^{E_n}\mathcal L_{n,y}[\mathcal A_gF],
\qquad E_n=n(n-1)/2,
\qquad
\mathcal A_g=\operatorname{PE}[g(P_1P_{-1}-1)].
\tag{2}
\]
Here \(P_j=\sum_iw_i^j\), and \(\mathcal L_{n,y}\) is the normalized scalar Hall--Littlewood torus functional with vacuum one. Combining its scalar weight with the complete residual source gives
\[
\begin{aligned}
\mathcal Z_n[F]&:=\mathcal L_{n,y}[\mathcal A_gF]
=c_n\operatorname{CT}_W\Delta_2(W)F(W),\\
c_n&=\frac{(y;y)_n}{n!(1-y)^n}
\left(\frac{1-\mathfrak q}{1-u}\right)^{n-1},\\
\Delta_2(W)&=
\prod_{i\ne j}
\frac{(1-w_i/w_j)(1-\mathfrak q w_i/w_j)}
{(1-yw_i/w_j)(1-u w_i/w_j)}.
\end{aligned}
\tag{3}
\]
Thus the effective letter is \(b=y+u-\mathfrak q\), with \(1-b_m=(1-y^m)(1+\mathfrak q^m)\). In particular, (3) includes every order of the physical residual source.

For reference, the complete vacuum contraction is
\[
\begin{aligned}
\mathcal Z_n[1]
&=F_n\sum_{\ell(\lambda)\le n}
\mathfrak q^{2|\lambda|}D_{n,\lambda},\\
F_n&=\frac{(1-u)(\mathfrak q^2;\mathfrak q)_\infty}
{(\mathfrak q y^n;\mathfrak q)_\infty},\\
D_{n,\lambda}&=
\prod_{i=1}^n
\frac{(y^{n+1-i};\mathfrak q)_{\lambda_i}}
{(\mathfrak q y^{n-i};\mathfrak q)_{\lambda_i}}.
\end{aligned}
\tag{4}
\]
To obtain (4), factor \(\Delta_2\) into the infinite Macdonald torus weight and its Cauchy kernel at parameter \(\mathfrak q^2\), then use finite-rank orthogonality. The diagonal Cauchy factor is \(\operatorname{PE}[(1-y)\mathfrak q^2/(1-\mathfrak q)]^n\); removing it and retaining the SU factor in (3) gives precisely \(F_n\). These are the Cauchy and norm identities used in [Hatsuda, equations (17)--(24)](https://arxiv.org/html/2503.03952v1#S2.SS2); the embedding is \((t,U;q)=(y,\mathfrak q^2;\mathfrak q)\). The [companion analysis](scalar-full-face-exterior-period-57.md) proves the uniform residual-rank limit and locates the actual denominator zeros.

## Complete pair on a different center annulus

The full pair from [batch 54](scalar-one-string-paired-core-54.md), including its scalar factor, specializes to
\[
\mathcal R_X(t)=X^{-1}
\frac{(1-t)(1-Xyt)(1-Xut)(1-\mathfrak q/t)}
{(1-Xt)(1-yt)(1-ut)(1-\mathfrak q/(Xt))},
\qquad
\mathcal V_X(W)=\operatorname{CT}_z\prod_i\mathcal R_X(z/w_i).
\tag{5}
\]
For unitary \(W\), the original center circle may be moved to any radius
\[
1<r<|y|^{-1}.
\tag{6}
\]
The inner poles have radii \(X^{-1}\) and \(|\mathfrak q|X^{-1}\); the outer poles have radii \(|y|^{-1}\) and \(|u|^{-1}\). Hence (6) crosses no pole. This annulus is allowed at the actual \(\delta_N\), although its width shrinks with \(N\).

Inverting the first scalar ratio in (5) now gives
\[
\begin{aligned}
\mathcal R_X(t)
&=X^{-2}
\frac{(1-Xyt)(1-Xut)}{(1-yt)(1-ut)}
\frac{(1-t^{-1})(1-\mathfrak q t^{-1})}
{(1-X^{-1}t^{-1})(1-X^{-1}\mathfrak q t^{-1})}\\
&=X^{-2}\operatorname{PE}
\left[(1-X)y(1+\mathfrak q)t
 +(X^{-1}-1)(1+\mathfrak q)t^{-1}\right].
\end{aligned}
\tag{7}
\]
All quantities inside \(\operatorname{PE}\) are plethystic alphabets; their \(m\)-th Adams values are obtained by raising each fugacity to its \(m\)-th power.

Let \(D_X=(1-X)(1+\mathfrak q)\), and let \(\mathsf h_r\) denote a complete symmetric function. Taking the center constant term in (7) yields the exact complete paired expansion
\[
\boxed{
\mathcal V_X(W)
=X^{-2n}\sum_{r\ge0}(y/X)^r
\mathsf h_r[D_XW]\mathsf h_r[D_XW^{-1}].
}
\tag{8}
\]
The denominator of the generating function for each \(\mathsf h_r[D_XW]\) is \(\prod_i(1-w_i s)(1-\mathfrak q w_i s)\). Consequently the paired series converges for \(|y|<X\). Unlike an insertion of the regular source alone, (8) includes both factors of (5).

At fixed rank, the nonconstant terms of (8) are divisible by \((1-X)^2\). Thus
\[
\mathcal V_1=1,
\qquad
\left.\partial_X\mathcal V_X\right|_{X=1}=-2n,
\tag{9}
\]
and, locally in \(X\),
\[
\mathcal V_X
=X^{-2n}\left[
1+(X-1)^2
\sum_{m\ge1}y^m(1+\mathfrak q^m)^2P_mP_{-m}
+O((X-1)^3)\right].
\tag{10}
\]
Equation (10) first holds at fixed \(|y|<1\), where the series converges. Uniform estimates at the moving regulator require the signed core contraction; pointwise Taylor estimates alone do not provide them.

## Exact finite-rank contraction

Use Macdonald polynomials \(P_\lambda(W;\mathfrak q,y)\) and \(Q_\lambda=b_\lambda P_\lambda\). Define the finite multiplication coefficients by
\[
\mathsf h_r[D_XW]P_\lambda(W)
=\sum_{\substack{|\nu|-|\lambda|=r\\\ell(\nu)\le n}}
c_{\nu\lambda}^{(r)}(X)P_\nu(W).
\tag{11}
\]
Applying the Cauchy expansion leading to (4), and then orthogonality after both multiplications in (8), gives
\[
\boxed{
\begin{aligned}
\mathcal Z_n[\mathcal V_X]
={}&F_nX^{-2n}
\sum_{\ell(\lambda)\le n}\mathfrak q^{2|\lambda|}
\sum_{r\ge0}(y/X)^r\\
&\quad\times
\sum_{\substack{|\nu|-|\lambda|=r\\\ell(\nu)\le n}}
\frac{b_\lambda}{b_\nu}D_{n,\nu}
\left(c_{\nu\lambda}^{(r)}(X)\right)^2.
\end{aligned}}
\tag{12}
\]
The square is an algebraic square, not an absolute square. One may derive (12) in the convergent positive-parameter chamber and continue the exact torus identity, or first compare its formal coefficients. No residual-source heat operator remains unevaluated in (12). Its \(r=0\) term is \(X^{-2n}\mathcal Z_n[1]\).

The external Macdonald alphabet is
\[
D_X\frac{1-\mathfrak q}{1-y}
=\frac{(1-X)(1-\mathfrak q^2)}{1-y}.
\tag{13}
\]
Although the factor \(1-\mathfrak q^2\) matches the trace weight in (12), the finite-rank restriction applies to the intermediate partition \(\nu\), and its norm is \(D_{n,\nu}\). A cyclic argument that drops this restriction would replace the actual contraction. The zero calculation below gives a direct obstruction to factoring (12) through its vacuum sum.

## Finite physical residue observable

On this face, the center integral has only two nonzero pole families. Put
\[
\begin{aligned}
r_a(X)&=\frac{(1-X)(1-\mathfrak q X)(1-y)(1-u)}
{(1-\mathfrak q)(X-y)(X-u)},\\
r_b(X)&=\frac{(1-X)(X-\mathfrak q)(1-u)(1-y\mathfrak q^2)}
{(1-\mathfrak q)(X-u)(X-y\mathfrak q^2)}.
\end{aligned}
\tag{14}
\]
They are the residues of \(\mathcal R_X(t)dt/t\) at \(t=X^{-1}\) and \(t=\mathfrak q X^{-1}\), respectively. Since \(\mathcal R_X(0)=1\), the residue at the origin of the full center integrand is one. Therefore
\[
\boxed{
\mathcal V_X(W)=1+
\sum_{j=1}^n\left[
r_a\prod_{i\ne j}\mathcal R_X\!\left(\frac{w_j}{Xw_i}\right)
+r_b\prod_{i\ne j}\mathcal R_X\!\left(\frac{\mathfrak q w_j}{Xw_i}\right)
\right].}
\tag{15}
\]
The formula extends across coincident gauge variables by continuation. It is a finite closure on two explicitly prescribed physical core observables, rather than arbitrary gauge marks. Applying \(\mathscr P_n^{\mathrm{out}}\) to (15) is an exact post-gauge identity, with the complete core source from (3).

## Rank-two signed evaluation

For this section abbreviate \(q=\mathfrak q\), only to shorten the displayed polynomials, and keep \(u=yq\). Define
\[
\begin{aligned}
K(t)&=\frac{(1-t)(1-qt)(t-1)(t-q)}
{(1-yt)(1-ut)(t-y)(t-u)},\\
C&=\frac{(1+y)(1-q)}{2(1-u)},\qquad
H_0=\operatorname{CT}_tK(t),\\
H_a(X)&=\operatorname{CT}_tK(t)\mathcal R_X(t/X),\\
H_b(X)&=\operatorname{CT}_tK(t)\mathcal R_X(qt/X).
\end{aligned}
\tag{16}
\]
The two orderings of each residue in (15) have equal integrals under \(t\mapsto t^{-1}\). Hence the complete current is exactly
\[
\boxed{
\mathscr P_2^{\mathrm{out}}[\mathcal V_X]
=yC[H_0+2r_aH_a(X)+2r_bH_b(X)].}
\tag{17}
\]
There is substantial cancellation before this final constant term. Explicitly,
\[
\begin{aligned}
K(t)\mathcal R_X(t/X)
&=\frac{(1-t)(1-qt)(t-X)(t-qX)}
{(X-yt)(X-ut)(t-y)(t-u)}=:F_a(t;X),\\
K(t)\mathcal R_X(qt/X)
&=\frac{(1-yq^2t)(qt-X)(t-X)(t-1)(t-q)}
{(1-yt)(X-ut)(X-yq^2t)(t-y)(t-u)}=:F_b(t;X).
\end{aligned}
\tag{18}
\]
Both functions have only \(t=y,u\) as nonzero interior poles. Their values at \(t=0\) are \(y^{-2}\). Thus each \(H_\alpha\), \(\alpha=a,b\), is the finite rational expression
\[
H_\alpha(X)=y^{-2}
+\left.\frac{(t-y)F_\alpha(t;X)}t\right|_{t=y}
+\left.\frac{(t-u)F_\alpha(t;X)}t\right|_{t=u}.
\tag{19}
\]
This is an exact all-orders evaluation of the rank-two full paired current, not a transverse truncation.

The zero-defect expression obtained from the same residues is
\[
CH_0=
\frac{(q-1)Q_y(q)}{(qy-1)(qy+1)(qy^2-1)},
\qquad
Q_y(q)=(y^2+y-1)q^2+(y-1)q-1.
\tag{20}
\]
At a root of \(Q_y\), one has \(H_0=0\), \(H_a(1)=H_b(1)=0\), and \(r_a=r_b=-(X-1)+O((X-1)^2)\). Consequently
\[
\mathscr P_2^{\mathrm{out}}[\mathcal V_X]
=-2yC(X-1)^2J(y,q)+O((X-1)^3),
\qquad
J=\left.\partial_X(H_a+H_b)\right|_{X=1}.
\tag{21}
\]
Differentiating the elementary residues (19) gives \(J=-P/D\), where
\[
D=(y+1)^2(qy+1)^2(qy^2-1)^2(q^3y^2-1)
\tag{22}
\]
and
\[
\begin{aligned}
P={}&q^7(4y^6+3y^5)+q^6(4y^6-4y^4)\\
&+q^5(4y^6-2y^5-15y^4-4y^3+3y^2)\\
&+q^4(-9y^4-4y^3+5y^2+y)\\
&+q^3(-y^5-5y^4+4y^3+9y^2)\\
&+q^2(-3y^4+4y^3+15y^2+2y-4)\\
&+q(4y^2-4)-3y-4.
\end{aligned}
\tag{23}
\]
An explicit certificate that \(J\) does not vanish at either vacuum zero is
\[
\begin{aligned}
\operatorname{Res}_q(Q_y,P)
={}&y^2(y-1)^5(y+1)^2(y^2+y+1)T(y),\\
T(y)={}&5y^7+72y^6+106y^5+40y^4-20y^3-13y^2+y+1,\\
T(y)\bmod\Phi_5(y)
={}&67+33y-48y^2-60y^3.
\end{aligned}
\tag{24}
\]
The last nonzero polynomial has degree below the irreducible polynomial \(\Phi_5\). Therefore (24) is nonzero at \(y=\omega:=\zeta^{-1}\). The factors in \(D\) are also nonzero for \(|q|<0.9\) at this root. Thus \(J(\omega,q_j)\ne0\) at both roots \(q_j\) of \(Q_\omega\).

## Original-regulator consequence

The [companion denominator calculation](scalar-full-face-exterior-period-57.md) proves that the two roots \(q_j\) in (24) are simple and satisfy \(|q_j|<0.9\). Take
\[
N\equiv2\pmod5,\qquad
n=2,\qquad\ell=N-2,\qquad
y_N=\omega e^{-\kappa/N^2},\qquad
X_N=e^{\kappa(N-2)/N^2}.
\tag{25}
\]
Let \(q_{N,j}\) be the corresponding root of \(Q_{y_N}\), and set \(u_{N,j}=y_Nq_{N,j}\). Then \(q_{N,j}=q_j+O(N^{-2})\), the source remains in a fixed strict chamber, and
\[
\mathscr P_2^{\mathrm{out}}[1](x_N,u_{N,j})=0.
\tag{26}
\]
After cancellation, a common denominator of the complete expression (17) is
\[
\begin{aligned}
\mathcal D_*={}&(X-y)(X-y^2)
\prod_{a=1}^2(X-q^ay)
\prod_{a=1}^3(X-q^ay^2)\\
&\quad\times(qy-1)(qy+1)(qy^2-1).
\end{aligned}
\tag{26a}
\]
Every factor is nonzero at \((y,X,q)=(\omega,1,q_j)\): the two factors without \(q\) use powers of the primitive fifth root below five, and every other factor has the fixed margin \(|q_j|<0.9\). Thus (17) is analytic in a fixed neighborhood of each limiting point, and the remainder in (21) is uniform on (25). It follows that
\[
\boxed{
\mathscr P_2^{\mathrm{out}}[\mathcal V_{X_N}](x_N,u_{N,j})
=\frac{\gamma_j\kappa^2}{N^2}+O_\kappa(N^{-3}),
\qquad
\gamma_j=-2\omega C(\omega,q_j)J(\omega,q_j)\ne0.
}
\tag{27}
\]
This retains the original \(N^{-2}\) radial regulator; the string length converts it into \(X_N-1\asymp N^{-1}\). Both the scalar and regular parts of the insertion, and every order in the surviving physical transverse fugacity, enter (27).

Finally, the actual partition contribution is still
\[
\mathscr J_{N;\ell,1^2}
=C_{N,\ell}\mathscr P_2^{\mathrm{out}}[\mathcal V_{X_N}],
\tag{28}
\]
with the exact prefactor \(C_{N,\ell}\) from [batch 54, equation (5)](scalar-one-string-paired-core-54.md). This prefactor is nonzero on (25) for sufficiently large \(N\): its scalar factors have \(x_N^k\ne1\), and its finite two-scalar within-string factors have \(|u_{N,j}x_N^a|<1\) for \(|a|\le N\). Hence the nonzero current in (27) is also present in the actual signed composition contribution.

Equations (26)--(27) rule out a finite uniform bound of the form \(|\mathscr P_n^{\mathrm{out}}[\mathcal V_X]|\le B_N|\mathscr P_n^{\mathrm{out}}[1]|\) on this physical face. They also rule out a uniform relative \(1+o(1)\) comparison. They do not imply failure of the full signed composition sum, a quadratic coefficient bound, or four-charge capture. The extensive-core contraction in (12) remains a separate problem; the fixed-rank sequence here establishes an exact common-zero obstruction to a proposed uniform relative route.
