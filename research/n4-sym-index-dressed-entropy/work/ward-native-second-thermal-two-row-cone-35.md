# Second thermal two-row cone

Date: 2026-10-23. Batch 35. The complete second-thermal endpoint kernel is coefficientwise nonnegative for every partition \((a,2)\), \(a\ge3\), and its transpose. A uniform positive gauge places its degree-two derivative vector in the three-generator cone. Together with the row, one-leg, and two-leg hook results, this closes the complete second thermal coefficient at source degree three for every rank. This is an exact symbolic proof; no finite coefficient scan is used.

## Statement

Retain

\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{|\lambda|-2}\mathsf H_\lambda
=A_\lambda s_{(2)}+B_\lambda s_{(1,1)},
\]

\[
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}.
\tag{1}
\]

Then

\[
\boxed{
\mathcal Q_{(a,2)},\quad\mathcal Q_{(2,2,1^{a-2})}
\in\mathbb Z_{\ge0}[[h,u]]\qquad(a\ge3).
}
\tag{2}
\]

The complete endpoint identity therefore gives

\[
\boxed{[q^2]\mathcal F_{N,3}\in\mathbb Z_{\ge0}[[h,u]]
\qquad(N\ge1).}
\tag{3}
\]

The full boundary product and the finite-rank endpoint cutoff remain present in (3).

## Uniform cone

For the rest of the proof fix \(a\ge3\), and put

\[
L=1-h,\qquad c=1+h,\qquad
F=[a-2]_h!,\qquad K=[a-1]_h,\qquad k=h^{a-1},
\]

\[
\begin{aligned}
P&=\sum_{j=0}^{a-2}(a-1-j)h^j,\\
P_-&=\sum_{j=0}^{a-3}(a-2-j)h^j=P-K,\\
Q&=\sum_{j=0}^{a-2}(j+1)h^j.
\end{aligned}
\tag{4}
\]

The two manifestly positive cone coefficients are

\[
\boxed{
\begin{aligned}
C_0={}&F\left((cK-k)P_-+cK^2
+u(cKQ+hkP_-)\right),\\
S={}&Fk\left(2P_-+cK+ucQ\right).
\end{aligned}}
\tag{5}
\]

In particular \(cK-k=1+2\sum_{j=1}^{a-2}h^j\) is positive. The remaining coefficient has degree two in \(u\):

\[
\boxed{
R=\frac Fc\left(T_0+cuT_1+u^2T_2\right).
}
\tag{6}
\]

The three polynomials \(T_i=T_i(a,h)\) have the following explicit positive coefficients. Unspecified coefficients are zero. The usual convention \(\binom n j=0\) for \(0\le n<j\) is used.

For \(0\le d\le a-2\), set \(m=a-d-2\). Then

\[
\begin{aligned}
[h^d]T_0={}&dm(d+m+2)
+\binom{m+1}{2}+\binom{d+1}{3}+d,\\
[h^d]T_1={}&\frac{(d+1)(d+2)(3a-d-3)}6,\\
[h^d]T_2={}&\binom{d+3}{3}.
\end{aligned}
\tag{7}
\]

For \(d=a-1+j\), \(0\le j\le a-2\), set \(m=a-j-2\). Then

\[
\begin{aligned}
[h^d]T_0={}&\binom{m}{3},\\
[h^d]T_1={}&(j+1)\binom m2+2\binom{m+2}{3}+1,\\
[h^d]T_2={}&jm(j+m+6)+3\binom{j+1}{2}+3j\\
&+\binom{m+3}{3}+\binom{m+2}{2}+m.
\end{aligned}
\tag{8}
\]

There is one further coefficient,

\[
[h^{2a-2}]T_2=\binom a2.
\tag{9}
\]

Every coefficient displayed in (7)--(9) is a nonnegative integer. For \(T_1\) in (7), an explicitly integral positive form is

\[
\frac{(d+1)(d+2)(3a-d-3)}6
=(a-d-2)\binom{d+2}{2}
+2\binom{d+2}{3}+\binom{d+2}{2}.
\tag{10}
\]

For \(a\ge4\), \(F/c=\prod_{j=3}^{a-2}[j]_h\) is a positive polynomial, with an empty product equal to one. Thus (6) is positive. At \(a=3\), the removable factor in (6) cancels explicitly:

\[
\boxed{
R=1+u(2+5h+3h^2+h^3)
+u^2(1+3h+5h^2+3h^3).
}
\tag{11}
\]

The exact derivative vector is

\[
\boxed{
(A_{(a,2)},B_{(a,2)})
=C_0(1,1)+R(1,h)+S(u,1).
}
\tag{12}
\]

The next section proves this identity uniformly in \(a\); equations (5)--(11) prove that all three coefficients belong to \(\mathbb Z_{\ge0}[h,u]\).

## Exact derivative identity

The transformed one-box Pieri rule from \((a,1)\) is

\[
p_1\mathsf H_{(a,1)}
=e_+\mathsf H_{(a+1,1)}
+e_2\mathsf H_{(a,2)}
+e_3\mathsf H_{(a,1,1)},
\tag{13}
\]

where cancellation of the full hook products gives

\[
\begin{aligned}
e_+&=\frac{(1-u)(1-h^{a-1}u^2)}
{(1-h^au^2)(1-h^{a-1}u)},\\
e_2&=\frac{(1-u)(1-h^{a-1})}
{(1-h^{a-1}u)(1-hu)},\\
e_3&=\frac{(1-h)(1-h^au)}
{(1-hu)(1-h^au^2)}.
\end{aligned}
\tag{14}
\]

For example, the ordinary second-row Pieri coefficient is
\((1-h^{a-1})(1-h^{a-2}u^2)/[(1-h^{a-1}u)(1-h^{a-2}u)]\). Multiplication by \((1-u)c_{(a,1)}/c_{(a,2)}\) gives precisely \(e_2\).

Write \(V_{a,1}=(A_{(a,1)},B_{(a,1)})\), and similarly for the other endpoints. Applying \(\partial_{p_1}^{a}\) to (13) gives the exact vector relation

\[
\boxed{
e_2V_{(a,2)}
=(A_{(a,1)}+B_{(a,1)})(1,1)+aV_{a,1}
-e_+V_{a+1,1}-e_3V_{a,2\text{ leg}}.
}
\tag{15}
\]

Here \(V_{a,2\text{ leg}}\) denotes the derivative vector for \((a,1,1)\). The hook vectors on the right are the exact formulas in [the one-leg note](ward-native-second-thermal-hook-34.md#exact-hook-derivative) and [the two-leg derivative note](ward-native-second-thermal-two-leg-tail-34.md#cubic-derivative-coefficient). Equation (15) follows from the ordinary product rule, with no omitted derivative multiplicity.

Substitution first yields the particularly simple difference

\[
\boxed{
B_{(a,2)}-hA_{(a,2)}
=Fc(1-h^au)(P+uQ).
}
\tag{16}
\]

There is also a direct cumulative-Jacobi derivation of (16). Starting from initial bath \((1,1)\), the source word has exactly one downward step, so its Pieri coefficient is
\(\sum_{j=1}^{a-1}F_j=(1-h)C_{a-1}\), in the notation of [the cumulative transfer](ward-native-cumulative-rank-two-transfer-34.md). The identity
\(C_{a-1}(1-uh^{a-1})=P+uQ\), together with the complete endpoint \(c'\)-product, gives (16).

Using \(1-h^au=LK+k(1-hu)\), equation (16) gives an initial cone expression with

\[
C_0^{\rm old}=FcK(P+uQ),\qquad
S^{\rm old}=Fck(P+uQ).
\]

Its remaining row coefficient has a signed constant-in-\(u\) tail. Use the exact zero relation

\[
-(1-hu)(1,1)+(1-u)(1,h)+(1-h)(u,1)=0
\tag{17}
\]

with positive gauge \(g=FkP_-\). Thus

\[
C_0=C_0^{\rm old}-(1-hu)g,\quad
R=R^{\rm old}+(1-u)g,\quad
S=S^{\rm old}+Lg.
\tag{18}
\]

Equations (5) follow because \(P=P_-+K\). The row coefficient resulting from (15) and (18) is exactly (6).

For a reproducible algebraic certificate of the last assertion, set \(z=h^{a-1}\). The three row polynomials have the rational representations

\[
\begin{aligned}
T_0&=\frac{f_{00}+2zf_{01}+2z^2}{2(1-h)^4},\\
T_1&=\frac{f_{10}+zf_{11}+z^2f_{12}}{(1-h)^4},\\
T_2&=\frac{1+zf_{21}+z^2f_{22}}{(1-h)^4},
\end{aligned}
\tag{19}
\]

where

\[
\begin{aligned}
f_{00}={}&a^2(h^3-h^2-h+1)
+a(-h^3+3h^2+h-3)+2h^3-2h^2+2,\\
f_{01}={}&(h+1)(ah^2-3ah+2a-2h^2+4h-3),\\
f_{10}={}&a-1-ah,\\
2f_{11}={}&-a^2(h^3-h^2-h+1)
+a(h^3-5h^2+7h-3)\\
&-2h^3+6h^2-8h+8,\\
f_{12}={}&ah-a+h^3-h^2-1,\\
f_{21}={}&ah^3-ah+h^2-h-2,\\
2f_{22}={}&a^2(h^4-h^3-h^2+h)
+a(-h^4+h^3-h^2-h+2)-2h^3+4h.
\end{aligned}
\tag{20}
\]

Substituting the known hook vectors into (15), then using (18), gives (19)--(20) by rational simplification with \(a,h,h^a\) treated as independent symbols. The difference was simplified symbolically to zero. This check is an identity in those symbols, not a scan over arm lengths.

Finally, \([h^d](1-h)^{-4}=\binom{d+3}{3}\) extracts (7)--(9) from (19). On the middle interval \(d=a-1+j\), the three expressions simplify to (8). From \(d\ge2a-2\), all tails cancel; the degree-four term of \(f_{22}\) leaves exactly the boundary coefficient (9). This proves both the polynomial identity (12) and all of its positivity claims.

## Complete denominator

For \(\lambda=(a,2)\), the full denominator in (1) is

\[
\boxed{
\begin{aligned}
\frac{c_\lambda c'_\lambda}{(1-h)(1-u)}
={}&(1-h^2)(1-hu)(h;h)_{a-2}(u;h)_{a-2}\\
&\times(1-h^{a-2}u^2)(1-h^{a-1}u^2)
(1-h^{a-1}u)(1-h^au).
\end{aligned}}
\tag{21}
\]

The quadratic identity for the cone in [the transposition-cone note](ward-native-hook-transposition-cone-35.md#three-generator-criterion) is

\[
\begin{aligned}
&(1+hu)(A^2+B^2)-2(h+u)AB\\
&\quad=2(1-h)(1-u)C_0^2
+(1-h^2)(1-hu)R^2
+(1-u^2)(1-hu)S^2\\
&\qquad\quad+2(1-h)(1-u)(1+h)C_0R
+2(1-h)(1-u)(1+u)C_0S.
\end{aligned}
\tag{22}
\]

Divide each summand by (21). The common terms cancel \((1-h)(1-u)\); the row square cancels \((1-h^2)(1-hu)\). The column square cancels \((1-u)(1-hu)\), leaving the positive numerator \(1+u\). The required pure factors occur because \(a\ge3\). Every remaining reciprocal factor is geometric with nonnegative coefficients. Equations (5)--(12) therefore prove \(\mathcal Q_{(a,2)}\ge_{\rm coeff}0\). Conjugation exchanges \(h,u\) and the two vector entries, proving the transpose assertion in (2).

## Complete source-degree-three coefficient

At source degree three the endpoints have size five. Their complete inventory is

| Endpoint | Positive kernel certificate |
| --- | --- |
| \((5),(1^5)\) | Row and column formulas |
| \((4,1),(2,1,1,1)\) | One-leg hook and its transpose |
| \((3,1,1)\) | [Complete two-leg hook cone](ward-native-two-leg-positive-cone-35.md) |
| \((3,2),(2,2,1)\) | Theorem (2) |

For clarity, the smallest new cone \((3,2)\) is entirely explicit:

\[
\begin{aligned}
C_0={}&2+5h+3h^2+h^3
+u(1+4h+5h^2+3h^3),\\
S={}&3h^2+2h^3+h^4
+u(h^2+3h^3+2h^4),\\
R={}&1+u(2+5h+3h^2+h^3)
+u^2(1+3h+5h^2+3h^3).
\end{aligned}
\tag{23}
\]

The full endpoint identity is

\[
[q^2]\mathcal F_{N,3}
=\sum_{\substack{\lambda\vdash5\\\ell(\lambda)\le N}}
W_ND_{N,\lambda}\mathcal Q_\lambda.
\tag{24}
\]

Each kernel in the table and every complete boundary weight \(W_ND_{N,\lambda}\) is positive. The rank cutoff only omits inadmissible endpoints. Thus (24) proves (3) at every rank, retaining the complete central bath.

## Next endpoint inventory

At size six, the row, one-leg, and two-leg families cover all hooks. The new theorem covers \((4,2)\) and \((2,2,1,1)\). The established rectangle propagation sends \((3,3)\) to \((3,2)\), and \((2,2,2)\) to \((2,2,1)\), with positive factors. The sole endpoint not covered by these results is

\[
\boxed{(3,2,1).}
\]

No claim about that remaining endpoint, the complete source-degree-four coefficient, arbitrary endpoints, or the full generic packet is made here. The result of this note is the unbounded \((a,2)\) family, its transpose, and the complete all-rank source-degree-three theorem.
