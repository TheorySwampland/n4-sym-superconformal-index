# Second thermal hook positivity

Date: 2026-10-23. Batch 34. The second-thermal endpoint kernel is coefficientwise nonnegative for every hook of shape \((a,1)\), \(a\geq2\), and its transpose. Together with the established row, column, and rectangle formulas, this proves the complete second thermal coefficient at source degree two for every rank. The proof is an exact rational decomposition for all \(a\), with both geometric parameters unrestricted as formal variables.

## Statement

Use the transformed Macdonald polynomial and endpoint kernel from [the second thermal coefficient note](ward-native-second-thermal-one-source-33.md):
\[
\mathsf H_\lambda[X]=c_\lambda P_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{\,|\lambda|-2}\mathsf H_\lambda
=A_\lambda s_{(2)}+B_\lambda s_{(1,1)},
\]
\[
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)
-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}.
\tag{1}
\]
Then
\[
\boxed{
\mathcal Q_{(a,1)},\ \mathcal Q_{(2,1^{a-1})}
\in\mathbb Z_{\geq0}[[h,u]]\qquad(a\geq2).
}
\tag{2}
\]
In particular, for the actual paired source of degree two,
\[
\boxed{
[q^2]\mathcal F_{N,2}(q,h,u)
\in\mathbb Z_{\geq0}[[h,u]]\qquad(N\geq1).
}
\tag{3}
\]
No finite coefficient cutoff or rank limit appears in these statements.

## Exact hook derivative

Write \([n]=[n]_h=(1-h^n)/(1-h)\). The one-box Pieri coefficient from \((a)\) to \((a,1)\) is
\[
F_a=\frac{(1-h^a)(1-h^{a-1}u^2)}
{(1-h^au)(1-h^{a-1}u)},
\qquad
p_1P_{(a)}=P_{(a+1)}+F_aP_{(a,1)}.
\]
The complete hook products cancel to give the transformed identity
\[
\boxed{
\mathsf H_{(a,1)}
=\frac{(1-uh^a)p_1\mathsf H_{(a)}
-(1-u)\mathsf H_{(a+1)}}{1-h^a}.
}
\tag{4}
\]
For a row,
\(\mathsf H_{(a)}=(h;h)_a h_a[X/(1-h)]\). If
\(C_a=\prod_{j=3}^{a}[j]\), the derivative of order \(a-1\) in (4) therefore gives
\[
\begin{aligned}
A_{(a,1)}&=\frac{C_a}{1-h^a}
\bigl((1-uh^a)(a+h)-(1-u)[a+1]\bigr),\\
B_{(a,1)}&=\frac{C_a}{1-h^a}
\bigl((1-uh^a)(1+ah)-h(1-u)[a+1]\bigr).
\end{aligned}
\tag{5}
\]
For example, the product rule uses
\[
\partial_{p_1}^{a-1}(p_1\mathsf H_{(a)})
=C_a\bigl((a+h)s_{(2)}+(1+ah)s_{(1,1)}\bigr).
\]

For the remaining proof assume \(a\geq3\), and set
\[
\Gamma_a=\prod_{j=3}^{a-1}[j],\qquad c=1+h,\qquad t=h^a,
\]
\[
\begin{aligned}
P&=\frac{a+h-[a+1]}{1-h}
=(a-1)+(a-1)h+\sum_{j=2}^{a-1}(a-j)h^j,\\
Q&=\frac{[a+1]-h^a(a+h)}{1-h}
=\sum_{j=0}^{a-1}(j+1)h^j+h^a,\\
R&=hP+c,\qquad S=hQ-tc.
\end{aligned}
\tag{6}
\]
All four are positive polynomials; explicitly,
\(S=\sum_{j=1}^{a-1}jh^j+(a-1)h^a\). Equation (5) becomes
\[
A_{(a,1)}=\Gamma_a(P+uQ),\qquad
B_{(a,1)}=\Gamma_a(R+uS).
\tag{7}
\]
The hook denominator in (1) is exactly
\[
\frac{c_{(a,1)}c'_{(a,1)}}{(1-h)(1-u)}
=(1-h^{a-1}u^2)(1-h^au)(u;h)_{a-1}(h;h)_{a-1}.
\tag{8}
\]

## Positive rational decomposition

Let
\[
K(u)=(1+hu)\bigl((P+uQ)^2+(R+uS)^2\bigr)
-2(h+u)(P+uQ)(R+uS)
=\sum_{i=0}^3K_i u^i.
\tag{9}
\]
Define
\[
\mathscr R_a=\prod_{j=3}^{a-1}(1-h^j),\qquad
\mathscr H_a=(h;h)_{a-1}=(1-h)(1-h^2)\mathscr R_a,
\]
with empty products equal to one. We will show
\[
\frac{K(u)}{(1-u)(1-hu)\mathscr H_a}
\in\mathbb Z_{\geq0}[[h,u]].
\tag{10}
\]

Put
\[
Z=P+Q=[a](a+h),\qquad T=Z-a(1+h).
\]
The two polynomials needed below are positive:
\[
\begin{aligned}
T&=h+(a+1)\sum_{j=2}^{a-1}h^j+h^a,\\
Z-2h[a-1]&=a+(a-1)\sum_{j=1}^{a-1}h^j+h^a.
\end{aligned}
\tag{11}
\]
Define four positive rational series:
\[
\begin{aligned}
E_0={}&\frac{P^2}{(1-h)\mathscr R_a}
+\frac{c^2}{\mathscr H_a},\\
E_1={}&hE_0+\frac{P^2}{\mathscr R_a}
+\frac{2P(Q-c)}{(1-h)\mathscr R_a}
+\frac{c^2([a]+h[a-1])}{(1-h^2)\mathscr R_a},\\
\Xi_a={}&c^2\left((a-2)(Z-2h[a-1])+[2a]+2h^2[a-1]^2\right)
+cZT,\\
E_2={}&\frac{\Xi_a}{(1-h^2)\mathscr R_a},\qquad
L_a=\frac{(a-1)^2[a]^2}{\mathscr R_a}.
\end{aligned}
\tag{12}
\]
Here \(Q-c\) is positive by (6), and every denominator is a product of \(1-h^j\). The exact identity is
\[
\boxed{
\frac{K(u)}{(1-u)(1-hu)\mathscr H_a}
=E_0+uE_1+\frac{u^2E_2}{1-hu}
+\frac{u^3L_a}{(1-u)(1-hu)}.
}
\tag{13}
\]

For completeness, the following coefficient identities prove (13) without assuming positivity of the quadratic numerator:
\[
\begin{aligned}
K_0&=(1-h^2)P^2+c^2,\\
K_0+K_1
&=(1-h^2)\bigl((1-h)P^2+2P(Q-c)\bigr)
+c^2(1+h-2t),\\
(1+h+h^2)K_0+(1+h)K_1+K_2&=(1-h)\Xi_a,\\
K(1)&=(1-h)(1-h^2)(a-1)^2[a]^2.
\end{aligned}
\tag{14}
\]
The second identity uses
\(1+h-2h^a=(1-h)([a]+h[a-1])\). To obtain the third, first use \(R=hP+c\), \(S=hQ-tc\), and \(Z=P+Q\). The left-hand side divided by \(1-h\) simplifies to
\[
cZ(Z-2c)+c^2[2a]
+2c^2h[a-1]([a]-(a-1)).
\]
Writing \(Z-2c=(a-2)c+T\) and
\([a]-(a-1)=h[a-1]-(a-2)\) gives precisely \(\Xi_a\).

More explicitly, if
\[
\frac{K(u)}{(1-u)(1-hu)}=\sum_{k\geq0}D_k u^k,
\]
then (14) gives \(D_i/\mathscr H_a=E_i\) for \(i=0,1,2\), while
\[
\frac{D_k}{\mathscr H_a}
=h\frac{D_{k-1}}{\mathscr H_a}+L_a\qquad(k\geq3).
\]
This proves (13) and (10).

Finally, cancel the first two factors of \((u;h)_{a-1}\) in (8). Equations (7)--(10) give the positive factorization
\[
\boxed{
\mathcal Q_{(a,1)}
=\frac{\Gamma_a^2}
{(1-h^{a-1}u^2)(1-h^au)
\displaystyle\prod_{j=2}^{a-2}(1-h^ju)}
\left(E_0+uE_1+\frac{u^2E_2}{1-hu}
+\frac{u^3L_a}{(1-u)(1-hu)}\right).
}
\tag{15}
\]
Every factor on the right has nonnegative integer coefficients. This proves (2) for \(a\geq3\). The case \(a=2\) is the previously established positive decomposition of \(\mathcal Q_{(2,1)}\). Conjugation exchanges \(h,u\) and \(A,B\) in (1), so the transposed family follows as well.

## Complete source-degree-two coefficient

The exact full-bath endpoint identity at source degree two is
\[
[q^2]\mathcal F_{N,2}
=\sum_{\substack{\lambda\vdash4\\\ell(\lambda)\leq N}}
W_ND_{N,\lambda}\mathcal Q_\lambda.
\tag{16}
\]
The five partitions are \((4),(3,1),(2,2),(2,1,1),(1,1,1,1)\). The row and column kernels are positive by the established formula. Equation (15) and its transpose handle \((3,1)\) and \((2,1,1)\). The remaining rectangle obeys
\[
\mathcal Q_{(2,2)}
=\frac{(1+h)(1+u)}{(1-hu)^2}\mathcal Q_{(2,1)},
\]
which is positive. Each complete boundary product \(W_ND_{N,\lambda}\) is positive, and the finite-rank cutoff merely omits inadmissible endpoint lengths. Hence all summands in (16) are positive at every rank, proving (3). The full central bath and the actual source multiplicities are retained throughout.

## Scope

The kernel (1) is the thermal-degree-two kernel with source degree \(|\lambda|-2\). The counterexample to arbitrary-thermal-degree endpoint positivity in [the endpoint obstruction note](ward-native-endpoint-norm-obstruction-33.md) does not apply to it. The theorem here closes all ranks at source degree two and an infinite family of individual endpoints at larger source degrees. General hooks \((a,1^b)\), arbitrary endpoints, the second thermal coefficient at arbitrary source degree, and the complete generic packet remain open.

The algebraic identities in (14) were also simplified symbolically with \(a\) and \(t=h^a\) treated as independent parameters; each difference is identically zero. This was an identity check, not a finite coefficient scan.
