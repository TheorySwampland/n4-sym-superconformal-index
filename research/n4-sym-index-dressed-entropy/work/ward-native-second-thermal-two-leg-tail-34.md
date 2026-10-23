# Two-leg terminal coefficient

Date: 2026-10-23. Batch 34. For the second-thermal hook family \((a,1,1)\), the last of the seven initial inequalities in [the general hook reduction](ward-native-second-thermal-general-hook-reduction-34.md) is positive for every \(a\geq3\). This is a uniform algebraic statement. It does not settle the four middle initial inequalities or the complete two-leg family.

## Cubic derivative coefficient

Put
\[
\Gamma_a=\prod_{j=3}^{a-1}[j]_h,\quad c=1+h,\quad t=h^a,
\quad x=\binom a2,\quad X=x+ac,\quad Y=hx+ac.
\]
Let \(P_+=P_{a+1}\), \(Q_+=Q_{a+1}\) be the two positive polynomials in [the one-leg proof](ward-native-second-thermal-hook-34.md#exact-hook-derivative). The vertical-Pieri recurrence gives
\[
A_{a,2}=\Gamma_a\alpha(u),\qquad
B_{a,2}=\Gamma_a\bigl(h\alpha(u)+c w(u)\bigr),
\tag{1}
\]
where \(\alpha(u)=\sum_{i=0}^3\alpha_i u^i\),
\[
\begin{aligned}
\alpha_0&=\frac{X-P_+}{1-h},&
\alpha_1&=\frac{X+c-Q_+}{1-h},\\
\alpha_2&=\frac{P_+-tX}{1-h},&
\alpha_3&=\frac{Q_+-t(X+c)}{1-h},
\end{aligned}
\tag{2}
\]
and
\[
w(u)=a+(a-h[a]_h)u+([a]_h-at)u^2-at u^3.
\tag{3}
\]
The coefficients in (2) are positive polynomials. The forms needed below are
\[
\begin{aligned}
\alpha_0&=\binom a2+
\sum_{j=1}^{a-1}\binom{a-j+1}{2}h^j,\\
\alpha_2&=\sum_{j=0}^{a-1}
\left(a+j(a+1)-\frac{j(j+1)}2\right)h^j+ah^a,\\
\alpha_3&=\sum_{j=0}^{a-1}\binom{j+2}{2}h^j+ah^a.
\end{aligned}
\tag{4}
\]

## Positive terminal identity

Remove the positive common factor \(\Gamma_a^2\) from the quadratic numerator and define
\[
K(u)=(1+hu)\bigl(\alpha(u)^2+(h\alpha(u)+cw(u))^2\bigr)
-2(h+u)\alpha(u)(h\alpha(u)+cw(u)).
\]
Thus \(\deg_uK\leq7\). Write
\[
\frac{K(u)}{(1-u)(1-hu)}=\sum_{k\geq0}D_k(h)u^k.
\tag{5}
\]
Set
\[
U=1+(a+1)\sum_{j=1}^{a-2}h^j+h^{a-1},\qquad
\beta=h^3\alpha_0+h^2\alpha_1+h\alpha_2+\alpha_3.
\tag{6}
\]
Then the exact terminal identity is
\[
\boxed{
D_6=(1-h)c\left(
a^2(a-1)^2[a]_h^2
+2hc^2U(\beta-ch^2U)
\right).
}
\tag{7}
\]
The polynomial in the large parentheses is positive. Indeed,
\[
\begin{aligned}
\alpha_1-cU={}&\binom{a+1}{2}-1
+\frac{(a+3)(a-2)}2h\\
&+\sum_{j=2}^{a-2}
\left(\binom a2-\binom{j+2}{2}\right)h^j
\in\mathbb Z_{\geq0}[h],
\end{aligned}
\tag{8}
\]
and hence
\[
\beta-ch^2U
=h^3\alpha_0+h^2(\alpha_1-cU)+h\alpha_2+\alpha_3
\in\mathbb Z_{\geq0}[h].
\tag{9}
\]
Equation (7) therefore yields
\[
\boxed{
\frac{D_6}{(h;h)_{a-1}}
=\frac{a^2(a-1)^2[a]_h^2+2hc^2U(\beta-ch^2U)}
{(1-h)\displaystyle\prod_{j=3}^{a-1}(1-h^j)}
\in\mathbb Z_{\geq0}[[h]].
}
\tag{10}
\]
Restoring \(\Gamma_a^2\) preserves positivity, so this is precisely the seventh initial inequality in the general reduction.

## Derivation of the terminal identity

For a polynomial of degree at most seven, coefficient extraction in (5) gives
\[
D_6=\frac{K(1)-h^7K(1/h)}{1-h}.
\tag{11}
\]
The apparent negative powers cancel; the degree-seven term has zero coefficient in the numerator of (11). The known value at one is
\[
K(1)=c(1-h)^2a^2(a-1)^2[a]_h^2.
\tag{12}
\]
For the other value, (3) and (6) give
\[
w(1/h)=\frac{c(1-h)U}{h^2},\qquad
\alpha(1/h)=\frac{\beta}{h^3}.
\]
The quadratic form simplifies at \(u=1/h\):
\[
K(1/h)
=2cw(1/h)\left(cw(1/h)
-\frac{1-h^2}{h}\alpha(1/h)\right)
=\frac{2c^3(1-h)^2U(ch^2U-\beta)}{h^6}.
\tag{13}
\]
Substituting (12)--(13) into (11) proves (7). This identity was also simplified symbolically with \(a,t,h\) independent and \(t=h^a\) represented through the rational expressions for the finite geometric sums; the difference is identically zero.

## Scope

The first two initial inequalities are addressed by the companion general-hook work, and (10) proves the last one. The coefficients with indices \(2,3,4,5\) remain unresolved here. The positive tail recurrence from index seven onward remains available once those four initial inequalities are settled. No positivity claim is made for the complete two-leg family on the basis of this partial result.
