# Two-leg initial coefficient

Date: 2026-10-23. Batch 34. For every hook \((a,1,1)\), \(a\geq3\), the first two of the seven sufficient initial inequalities in [the general hook reduction](ward-native-second-thermal-general-hook-reduction-34.md) have explicit positive decompositions. The companion [terminal coefficient proof](ward-native-second-thermal-two-leg-tail-34.md) establishes the seventh inequality and records the uniform cubic endpoint vector. Exactly four middle inequalities remain open; the complete two-leg family is not proved positive here.

## Cubic coefficient and normalization

Use \([a]=[a]_h\), \(c=1+h\), \(t=h^a\), and
\[
\Gamma_a=\prod_{j=3}^{a-1}[j],\qquad
x=\frac{a(a-1)}2,\qquad z=\frac{a(a+1)}2.
\]
The exact vertical-Pieri recurrence gives
\[
\partial_{p_1}^{a}\mathsf H_{(a,1,1)}
=\Gamma_a\left(\alpha(u)s_{(2)}+
\bigl(h\alpha(u)+cw(u)\bigr)s_{(1,1)}\right),
\tag{1}
\]
where
\[
\alpha(u)=\sum_{j=0}^3\alpha_j u^j,\qquad
w(u)=a+(a-h[a])u+([a]-at)u^2-at u^3.
\tag{2}
\]
The two coefficients needed here are
\[
\begin{aligned}
\alpha_0&=x+\sum_{k=1}^{a-1}\binom{a-k+1}{2}h^k,\\
\alpha_1&=z+\sum_{k=1}^{a}
\left(z+a+2-\binom{k+2}{2}\right)h^k.
\end{aligned}
\tag{3}
\]
For completeness, the remaining two positive polynomials are
\[
\begin{aligned}
\alpha_2&=\sum_{k=0}^{a-1}
\left((k+1)a-\frac{k(k-1)}2\right)h^k+ah^a,\\
\alpha_3&=\sum_{k=0}^{a-1}\binom{k+2}{2}h^k+ah^a.
\end{aligned}
\tag{4}
\]
Equations (1)--(4) hold uniformly in the arm length. Their rational Pieri derivation appears in [the companion note](ward-native-second-thermal-two-leg-tail-34.md#cubic-derivative-coefficient); no endpoint enumeration is used.

Remove the common factor \(\Gamma_a^2\) from the quadratic numerator and define
\[
K(u)=(1+hu)\left(\alpha(u)^2+(h\alpha(u)+cw(u))^2\right)
-2(h+u)\alpha(u)(h\alpha(u)+cw(u)),
\]
\[
\frac{K(u)}{(1-u)(1-hu)}=\sum_{k\geq0}D_k u^k.
\tag{5}
\]
Write
\[
\mathscr R_a=\prod_{j=3}^{a-1}(1-h^j),\qquad
\mathscr H_a=(h;h)_{a-1}=(1-h)(1-h^2)\mathscr R_a.
\]

## Positive initial identity

The form in (5) has the useful exact rearrangement
\[
K(u)=(1-h^2)(1-hu)\alpha(u)^2
-2u(1-h^2)c\alpha(u)w(u)
+(1+hu)c^2w(u)^2.
\tag{6}
\]
The constant coefficient therefore satisfies
\[
D_0=(1-h^2)\alpha_0^2+a^2c^2,
\]
and hence
\[
\boxed{
\frac{D_0}{\mathscr H_a}
=\frac{\alpha_0^2}{(1-h)\mathscr R_a}
+\frac{a^2c^2}{\mathscr H_a}
\in\mathbb Z_{\geq0}[[h]].
}
\tag{7}
\]

For the next coefficient, \(D_1=K_1+(1+h)K_0\). Equation (6) gives
\[
D_1=(1-h^2)\left(\alpha_0^2+2\alpha_0(\alpha_1-ac)\right)
+c^2\left((3+2h)a^2-2ah[a]\right).
\tag{8}
\]
The first polynomial needed for positivity is explicit:
\[
\alpha_1-ac
=x+(z-1)h+
\sum_{k=2}^{a}\left(z+a+2-\binom{k+2}{2}\right)h^k
\in\mathbb Z_{\geq0}[h].
\tag{9}
\]
The final coefficient in the sum is one. The remaining scalar cancellation is
\[
\frac{(3+2h)a^2-2ah[a]}{1-h}
=\frac{3a^2}{1-h}
+2ah\sum_{j=0}^{a-2}(a-1-j)h^j.
\tag{10}
\]
Combining (8)--(10) proves
\[
\boxed{
\begin{aligned}
\frac{D_1}{\mathscr H_a}
={}&\frac{\alpha_0^2+2\alpha_0(\alpha_1-ac)}
{(1-h)\mathscr R_a}\\
&+\frac{c^2}{(1-h^2)\mathscr R_a}
\left(\frac{3a^2}{1-h}
+2ah\sum_{j=0}^{a-2}(a-1-j)h^j\right)
\in\mathbb Z_{\geq0}[[h]].
\end{aligned}}
\tag{11}
\]
Restoring \(\Gamma_a^2\) preserves both conclusions.

## Complete denominator and remaining inequality

Every hook factor is retained in
\[
\begin{aligned}
\frac{c_{(a,1,1)}c'_{(a,1,1)}}{(1-h)(1-u)}
={}&\mathscr H_a(1-u)(1-hu)\,
(1-h^{a-1}u^3)(1-h^au^2)\\
&\times(1-u^2)(1-hu)
\prod_{j=2}^{a-2}(1-h^ju).
\end{aligned}
\tag{12}
\]
The extra factors after \(\mathscr H_a(1-u)(1-hu)\) have positive geometric reciprocals. The complete tail has the positive recurrence
\[
\frac{D_k}{\mathscr H_a}
=h\frac{D_{k-1}}{\mathscr H_a}
+\frac{a^2(a-1)^2[a]^2}{\mathscr R_a}
\qquad(k\geq7).
\tag{13}
\]
Together, (7), (11), and [the positive terminal identity for \(D_6\)](ward-native-second-thermal-two-leg-tail-34.md#positive-terminal-identity) leave exactly
\[
\frac{D_k}{\mathscr H_a}\in\mathbb Z_{\geq0}[[h]],
\qquad k=2,3,4,5,
\tag{14}
\]
unresolved. If any of these sufficient inequalities fails, the additional factors in (12) must still be used before drawing a conclusion about the actual endpoint kernel. No finite coefficient scan was used, and no full two-leg endpoint theorem is asserted.
