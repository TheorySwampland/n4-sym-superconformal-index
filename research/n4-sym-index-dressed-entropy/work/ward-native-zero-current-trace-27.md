# Spectral closure of the native zero current

Date: 2026-10-23. The zero-mode insertion in the pole-cancelled holonomy Ward identity is an exact diagonal spectral current in the established grand-rank Ward trace. This gives a full joint coefficient bound at every strict thermal, grand, and native parameter radius. The first neutral identity then also controls its remaining rational marked functional, by analytic division after the complete signed combination is retained. The coherent generating identity is exact, but no estimate uniform in an arbitrary number of source marks is proved. The derivation awaits independent review.

## Scalar and operator convention

Retain the complete native functional \(\mathcal S_N[F]\), the rational functions \(a_i,S_k\), and the original bath parameter \(q\) from [the pole-cancelled contour identity](ward-native-pole-cancelled-contour-27.md). Put

\[
p=qu,\qquad M=(1-q)(1-u),\qquad g=\frac{1-p}{M},
\qquad \mathcal Z(h)=(h;h)_\infty^{-1}.
\]

In the modified Macdonald Fock space, use the established vertex and shuffle operators from [the Gaussian Ward trace](ward-gaussian.md):

\[
\mathscr D(z)f[X]=\operatorname{Exp}[-zX]f[X+(1-q)(1-u)/z],
\qquad D_0=\operatorname{CT}_z\mathscr D(z),
\]

\[
\mathsf A_n=\frac{g^n}{n!}\operatorname{CT}_{Z}
\prod_{i\ne j}\frac{(1-z_i/z_j)(1-pz_i/z_j)}
{(1-qz_i/z_j)(1-uz_i/z_j)}
:\prod_{i=1}^n\mathscr D(z_i):,
\]

\[
\sum_{n\ge0}\xi^n\mathsf A_n
=G(\xi;q,u)\mathsf R_\xi,
\qquad
G(\xi;q,u)=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\tag{1}
\]

The thermal operator is \(h^{\mathsf D}\), where \(\mathsf D\) is Fock degree. The normalized native packet obeys

\[
\mathcal S_N[1]=\operatorname{Tr}(h^{\mathsf D}\mathsf A_N).
\tag{2}
\]

Indeed, its normal-order contraction is
\(\mathcal Z(h)\exp[-\sum_m M_m h^m p_m(Z)p_{-m}(Z)/(m(1-h^m))]\), with \(M_m=(1-q^m)(1-u^m)\). Combining this with the rational shuffle kernel gives precisely the infinite-product bath, including its diagonal normalization. Thus (2) uses the full original bath rather than a replacement thermal weight.

## Zero-current identification

Multiplying \(\mathsf A_{N-1}\) on the right by \(D_0\) introduces one vertex variable \(t\). Normal ordering supplies the cross factor

\[
\prod_j\frac{(1-t/z_j)(1-pt/z_j)}
{(1-qt/z_j)(1-ut/z_j)}.
\]

After the geometric thermal contraction, its cross interaction is
\(\prod_j B(t/z_j)B(hz_j/t)\). This is exactly the full \(N\)-particle bath multiplied by the selected rational factor \(a_N\), since \(B(hy)=A(y)B(y)\). Permutation symmetry replaces \(N a_N\) by \(S_0\) under the integral. Retaining the factorial and vertex normalization gives

\[
\boxed{
\mathcal S_N[S_0]
=g\operatorname{Tr}(h^{\mathsf D}\mathsf A_{N-1}D_0),
\qquad N\ge1.
}
\tag{3}
\]

Consequently,

\[
\boxed{
\mathcal O(\xi)
:=\sum_{N\ge1}\xi^N\mathcal S_N[S_0]
=g\xi G(\xi;q,u)
\operatorname{Tr}(h^{\mathsf D}D_0\mathsf R_\xi).
}
\tag{4}
\]

Both operators on the right are diagonal in the same modified Macdonald basis. For the cell alphabet \(\mathsf B_\lambda=\sum_{(i,j)\in\lambda}q^{j-1}u^{i-1}\), their eigenvalues are

\[
D_0:\ 1-M\mathsf B_\lambda,
\qquad
R_\lambda(\xi)=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
\tag{5}
\]

The zero-current identity is therefore a scalar spectral sum, not a norm estimate of a singular basis change.

## Full coefficient bound

Fix \(0<\rho,Q,U,H<1\), and define

\[
\begin{aligned}
K_R&=\prod_{a,b\ge0}
\frac{1+\rho Q^aU^b}{1-\rho Q^{a+1}U^{b+1}},\\
D_*&=1+\frac{(1+Q)(1+U)}{(1-Q)(1-U)},
\qquad
g_* =\frac{1+QU}{(1-Q)(1-U)}.
\end{aligned}
\]

These are finite at every strict tuple. The cell product and the cell-alphabet sum give \(\|R_\lambda\|\le K_R\) and \(\|1-M\mathsf B_\lambda\|\le D_*\), independently of \(\lambda\). Equation (4) therefore proves

\[
\boxed{
\sum_{N\ge1}\rho^N
\|\mathcal S_N[S_0]\|_{Q,H,U}
\le
g_*\rho\,G(\rho;Q,U)D_*K_R\mathcal Z(H)<\infty.
}
\tag{6}
\]

In particular the logarithm of a common rank bound is \(O(N)\), with no accretive-chamber restriction. All determinant layers and bath partitions have been retained.

## Exact coherent generating equation

Let \(P=p_1(X)\), \(\partial=\partial_{p_1(X)}\), and set

\[
C(s,t)=e^{-tP/M}e^{-s\partial}.
\]

Conjugation gives
\(C\mathscr D(z)C^{-1}=e^{sz+t/z}\mathscr D(z)\). Consequently the full coherent packet and its zero current satisfy

\[
\boxed{
\begin{aligned}
\sum_{N\ge0}\xi^N\mathcal S_N[e^{s p_1(Z)+t p_{-1}(Z)}]
&=G\operatorname{Tr}(h^{\mathsf D}C\mathsf R_\xi C^{-1}),\\
\sum_{N\ge1}\xi^N\mathcal S_N[S_0e^{s p_1(Z)+t p_{-1}(Z)}]
&=g\xi G\operatorname{Tr}(h^{\mathsf D}C D_0\mathsf R_\xi C^{-1}).
\end{aligned}
}
\tag{7}
\]

These are exact formal source identities. Their unrestricted coherent convergence is not inferred from (6), since conjugation need not be bounded in the spectral basis.

For one neutral mark, put

\[
Z_R=\operatorname{Tr}(h^{\mathsf D}\mathsf R_\xi),
\qquad
T_R=\operatorname{Tr}(h^{\mathsf D}P\partial\,\mathsf R_\xi).
\]

Expanding the first line of (7) to order \(st\), and using the degree-shift trace relation, gives

\[
\boxed{
\mathcal F_1(\xi)
:=\sum_{N\ge0}\xi^N\mathcal S_N[p_1p_{-1}]
=\frac G M
\left[(1-h)Z_R-\frac{(1-h)^2}{h}T_R\right].
}
\tag{8}
\]

For example, the double commutator is
\([P,[\partial,\mathsf R_\xi]]\); its thermal trace equals
\((1-h)Z_R-(1-h)^2T_R/h\). The quotient is regular because \(T_R\) has no degree-zero term. The complete first-mark theorem in [the continuation note](ward-firstmark-continuation.md) proves that \(T_R\), hence (8), has finite joint coefficient norm at every strict \((\rho,Q,U,H)\). This invokes an existing complete signed trace theorem, not a separate bound on individual edges.

## Remaining first rational mark

Let

\[
\mathcal Y(\xi)=\sum_{N\ge0}\xi^N
\mathcal S_N[p_1S_{-1}].
\]

The first neutral contour identity becomes

\[
(p-h)\mathcal Y
=(1-h)\mathcal O-(1-p)\mathcal F_1
=:\mathcal E(h).
\tag{9}
\]

The right side has finite joint norm at every strict tuple by (6) and (8). Its apparent divisor is removable. Indeed, each rank coefficient of the original contour identity vanishes on \(h=p\), and the right side is holomorphic for \(|\xi|<1\). Thus \(\mathcal E(p)=0\) for the complete grand series.

Choose any auxiliary radius
\(\max(H,QU)<H_*<1\), leaving the target thermal radius unchanged. Writing \(\mathcal E(h)=\sum_{n\ge0}E_nh^n\), division after using \(\mathcal E(p)=0\) gives

\[
\mathcal Y=-\sum_{n\ge1}E_n
\sum_{j=0}^{n-1}h^jp^{n-1-j}.
\]

The geometric coefficient bound proves

\[
\boxed{
\|\mathcal Y\|_{\rho,Q,H,U}
\le\frac{H_*}{(H_*-H)(H_*-QU)}
\|\mathcal E\|_{\rho,Q,H_*,U}<\infty.
}
\tag{10}
\]

Therefore the two rational functionals left by the first neutral Ward identity both have complete grand-radius bounds, with common rank growth \(\exp(O(N))\). The divisor \(qu-h\) is removed only after their signed combination is assembled; no thermal pole is estimated separately.

Equations (7)–(10) close this one-mark step. They do not give a source-degree-uniform estimate for the higher rational hierarchy generated by the contour Ward operator. That remaining problem still requires control of the coherently conjugated spectral trace in (7), or another relation among its higher marked currents.
