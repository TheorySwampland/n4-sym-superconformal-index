# General hook reduction for the second thermal coefficient

Date: 2026-10-23. Batch 34. An exact vertical-Pieri recurrence reduces the second-thermal endpoint kernel for every hook \((a,1^b)\) to two scalar polynomials. At fixed leg length \(b\), a sufficient positivity criterion involves only \(b(b+1)+1\) initial coefficients in \(u\); the entire remaining tail has a positive recurrence. The case \(b=1\) is completely proved in [the hook positivity note](ward-native-second-thermal-hook-34.md). The initial inequalities for general \(b\) are not proved here.

## Exact vertical-Pieri recurrence

Retain
\[
\mathsf H_\lambda[X]=c_\lambda P_\lambda[X/(1-u);h,u]
\]
and the endpoint kernel \(\mathcal Q_\lambda\) from [the endpoint reduction](ward-native-second-thermal-one-source-33.md). Write \(\mathsf H_{a,b}=\mathsf H_{(a,1^b)}\), where \(a\geq1\), \(b\geq0\). For \(b\geq1\), vertical Pieri has only two possible endpoints:
\[
e_bP_{(a)}
=P_{(a+1,1^{b-1})}
+\frac{(1-h^a)(1-h^{a-1}u^{b+1})}
{(1-h^au^b)(1-h^{a-1}u)}P_{(a,1^b)}.
\tag{1}
\]
Indeed, the strip either includes the original first row or lies entirely below it. The first coefficient is one. For the second coefficient, the only old cell entering the vertical-Pieri ratio is the first cell of that row.

The hook products are
\[
\begin{aligned}
c_{(a,1^b)}&=(1-h^{a-1}u^{b+1})(u;h)_{a-1}(u;u)_b,\\
c'_{(a,1^b)}&=(1-h^au^b)(h;h)_{a-1}(h;u)_b.
\end{aligned}
\tag{2}
\]
Multiplying (1) by the row and column integral factors and making the same plethystic substitution gives
\[
\boxed{
(1-h^au^b)\mathsf H_{(a)}\mathsf H_{(1^b)}
=(1-u^b)\mathsf H_{a+1,b-1}
+(1-h^a)\mathsf H_{a,b}.
}
\tag{3}
\]
At \(b=1\), this is exactly the identity used in the completed infinite-family theorem. It retains the subtraction necessary to solve for \(\mathsf H_{a,b}\); it is not itself a positive recursion.

One normalization makes the finite iteration explicit. Put
\[
\mathsf Z_{a,b}
=\frac{\mathsf H_{a,b}}{(h;h)_{a-1}(u;u)_b},\qquad
\mathcal A=\frac{X}{1-h},\quad \mathcal B=\frac{X}{1-u}.
\]
Equation (3) becomes
\[
\mathsf Z_{a,b}+\mathsf Z_{a+1,b-1}
=(1-h^au^b)h_a[\mathcal A]e_b[\mathcal B].
\]
The row initial value is \(\mathsf Z_{a,0}=(1-h^a)h_a[\mathcal A]\). Therefore
\[
\boxed{
\mathsf Z_{a,b}
=\sum_{j=0}^b(-1)^j(1-h^{a+j}u^{b-j})
h_{a+j}[\mathcal A]e_{b-j}[\mathcal B].
}
\tag{4}
\]
This formula uses \(b+1\) terms at every arm length and every source degree.

## Two-component derivative recurrence

Let \(n=a+b\geq2\) and write
\[
\partial_{p_1}^{n-2}\mathsf H_{a,b}
=A_{a,b}s_{(2)}+B_{a,b}s_{(1,1)}.
\]
Use \([k]_v!=(v;v)_k/(1-v)^k\), with \([0]_v!=1\), and put
\[
x=\binom{n-2}{a-2},\qquad
y=\binom{n-2}{a-1},\qquad
z=\binom{n-2}{a},
\]
where out-of-range binomial coefficients are zero. The product derivative in (3) is
\[
\partial_{p_1}^{n-2}
\bigl(\mathsf H_{(a)}\mathsf H_{(1^b)}\bigr)
=G^A_{a,b}s_{(2)}+G^B_{a,b}s_{(1,1)},
\]
with
\[
\boxed{
\begin{aligned}
G^A_{a,b}&=[a]_h![b]_u!
\left(\frac{x}{1+h}+y+\frac{uz}{1+u}\right),\\
G^B_{a,b}&=[a]_h![b]_u!
\left(\frac{hx}{1+h}+y+\frac{z}{1+u}\right).
\end{aligned}}
\tag{5}
\]
The three terms correspond to the remaining degrees \((2,0),(1,1),(0,2)\) in the row and column factors. Whenever a denominator \(1+h\) or \(1+u\) occurs with a nonzero binomial coefficient, the corresponding factorial cancels it. Thus (5) consists of polynomials.

Consequently, for \(V_{a,b}=(A_{a,b},B_{a,b})\) and \(G_{a,b}=(G^A_{a,b},G^B_{a,b})\),
\[
\boxed{
(1-h^a)V_{a,b}
=(1-h^au^b)G_{a,b}-(1-u^b)V_{a+1,b-1}.
}
\tag{6}
\]
Every term has the same total size \(n\), so the derivative order is unchanged along this recurrence. This gives an exact symbolic route to the endpoint kernel without enumerating the partitions or the source-addition paths.

## Positive tail at every fixed leg length

For the rest of the note assume \(a\geq3\), \(b\geq1\). Define the quadratic numerator
\[
K_{a,b}(u)
=(1+hu)(A_{a,b}^2+B_{a,b}^2)
-2(h+u)A_{a,b}B_{a,b}.
\tag{7}
\]
The degree in \(u\) of each derivative coefficient is at most \(b(b+1)/2\). This follows directly from (3): the column factor has degree at most \(b(b-1)/2\), and each of the two terms on the right after solving (3) has the stated bound. The row initial value has degree zero. Hence
\[
\deg_u K_{a,b}\leq d_b:=b(b+1)+1.
\tag{8}
\]

The value at \(u=1\) has a useful exact factorization. First,
\[
\mathsf H_{(1^b)}[X;h,1]=p_1^b.
\]
For example, this follows by taking the limit in
\((u;u)_be_b[X/(1-u)]\): only the \(p_1^b\) term has pole order \(b\). Equation (3) then gives
\[
\mathsf H_{a,b}[X;h,1]=p_1^b\mathsf H_{(a)}[X;h,1].
\tag{9}
\]
In the derivative of (9), the \(s_{(2)}-s_{(1,1)}\) coefficient receives a contribution only when all \(b\) copies of \(p_1\) are differentiated. Put
\[
C_a=\prod_{j=3}^a[j]_h,\qquad
\gamma_{a,b}=\frac{(a+b-2)!}{(a-2)!}.
\]
Then
\[
A_{a,b}(h,1)-B_{a,b}(h,1)
=(1-h)C_a\gamma_{a,b}.
\]
At \(u=1\), the quadratic form (7) equals \((1+h)(A-B)^2\). Therefore
\[
\boxed{
K_{a,b}(1)
=(1-h)(1-h^2)C_a^2\gamma_{a,b}^{\,2}.
}
\tag{10}
\]
In particular, with \(\mathscr H_a=(h;h)_{a-1}\),
\[
\frac{K_{a,b}(1)}{\mathscr H_a}
=\frac{C_a^2\gamma_{a,b}^{\,2}}
{\displaystyle\prod_{j=3}^{a-1}(1-h^j)}
\in\mathbb Z_{\geq0}[[h]].
\tag{11}
\]

Now define the exact coefficient sequence
\[
\frac{K_{a,b}(u)}{(1-u)(1-hu)}
=\sum_{k\geq0}D_{a,b;k}(h)u^k.
\tag{12}
\]
Since \((1-hu)\sum_kD_ku^k=K(u)/(1-u)\), equation (8) gives the tail recurrence
\[
\boxed{
\frac{D_{a,b;k}}{\mathscr H_a}
=h\frac{D_{a,b;k-1}}{\mathscr H_a}
+\frac{K_{a,b}(1)}{\mathscr H_a}
\qquad(k\geq d_b).
}
\tag{13}
\]
The inhomogeneous term is positive by (11). Thus positivity of the first \(d_b\) coefficients
\[
\frac{D_{a,b;k}}{\mathscr H_a}\in\mathbb Z_{\geq0}[[h]],
\qquad 0\leq k\leq b(b+1),
\tag{14}
\]
implies positivity of the complete series (12) after division by \(\mathscr H_a\).

To relate this criterion to the full endpoint kernel, the exact hook denominator (2) factors as
\[
\frac{c_{(a,1^b)}c'_{(a,1^b)}}{(1-h)(1-u)}
=\mathscr H_a(1-u)(1-hu)\,\mathscr R_{a,b},
\]
where
\[
\begin{aligned}
\mathscr R_{a,b}={}&
(1-h^{a-1}u^{b+1})(1-h^au^b)\\
&\times\prod_{j=2}^{a-2}(1-h^ju)
\prod_{j=2}^{b}(1-u^j)
\prod_{j=1}^{b-1}(1-hu^j).
\end{aligned}
\tag{15}
\]
All products may be empty. Since \(\mathscr R_{a,b}^{-1}\) is positive, (14) is a sufficient condition for \(\mathcal Q_{(a,1^b)}\) to be positive in every degree. At \(b=1\), only three initial coefficients occur, precisely the three positive identities established in [the completed hook proof](ward-native-second-thermal-hook-34.md#positive-rational-decomposition).

## Remaining step

For a fixed leg length, equations (5)--(6) and (14) reduce the unbounded arm/source family to finitely many symbolic positivity problems, with the complete infinite \(u\)-tail already controlled. The first new case \(b=2\) has seven initial coefficients, uniformly for all \(a\geq3\). The [initial coefficient note](ward-native-second-thermal-two-leg-initial-34.md) proves the inequalities at indices zero and one, and the [terminal coefficient note](ward-native-second-thermal-two-leg-tail-34.md) proves index six. Exactly four middle inequalities remain open. The extra factors in (15) may be needed even if the sufficient criterion (14) fails.

This reduction preserves the full hook denominator and both degree-two components. It does not turn the alternating recurrence (6) into a positive recursion and does not prove arbitrary-hook or arbitrary-endpoint positivity. The completed result remains the unbounded \((a,1)\) family and the complete all-rank source-degree-two theorem in the companion note.
