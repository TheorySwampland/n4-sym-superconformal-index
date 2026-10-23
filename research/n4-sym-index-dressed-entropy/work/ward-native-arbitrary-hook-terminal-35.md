# Arbitrary hook terminal coefficient

Date: 2026-10-23. Batch 35. The terminal sufficient inequality in [the general hook reduction](ward-native-second-thermal-general-hook-reduction-34.md) is positive for every leg length, uniformly in the arm. The proof evaluates the complete two-component numerator at \(u=1/h\): signed terms in the vertical-Pieri expansion cancel in symmetric row-product pairs, leaving a positive finite sum. This proves the terminal inequality and the entire subsequent tail of the extracted kernel. The remaining initial coefficients, and hence complete arbitrary-hook positivity, are not settled here.

## Statement and explicit certificate

Let \(a\geq3\), \(b\geq1\), \(n=a+b\), and write
\[
\partial_{p_1}^{n-2}\mathsf H_{(a,1^b)}
=A_{a,b}s_{(2)}+B_{a,b}s_{(1,1)}.
\]
Use the complete quadratic numerator
\[
K_{a,b}(u)
=(1+hu)(A_{a,b}^2+B_{a,b}^2)-2(h+u)A_{a,b}B_{a,b},
\]
and define
\[
\frac{K_{a,b}(u)}{(1-u)(1-hu)}
=\sum_{k\geq0}D_{a,b;k}(h)u^k.
\tag{1}
\]
Put
\[
g=\frac{b(b+1)}2,\quad d=2g+1,\quad
P_{a,b}=[a-1]_h![b]_h!,\quad
C_a=\prod_{j=3}^{a}[j]_h,\quad
\gamma_{a,b}=\frac{(a+b-2)!}{(a-2)!},
\]
\[
\mathscr H_a=(h;h)_{a-1},\qquad
\Pi_a=\prod_{j=3}^{a-1}(1-h^j),\qquad
L=\max(0,b-a+1).
\]
The following two finite polynomials have nonnegative integer coefficients:
\[
\begin{aligned}
U_{a,b}(h)
={}&\sum_{j=L}^{b}h^{b-j}[a-b+2j]_h
\left(\binom{n-2}{a+j-2}+\binom{n-2}{a+j}\right),\\
V_{a,b}(h)
={}&\sum_{j=L}^{b}h^{b-j}[a-b+2j]_h
\binom{n-2}{a+j-1}.
\end{aligned}
\tag{2}
\]
Out-of-range binomial coefficients are zero. Every displayed \(h\)-integer has a strictly positive index.

The terminal coefficient has the exact positive factorization
\[
\boxed{
\frac{D_{a,b;d-1}}{\mathscr H_a}
=\frac{(1+h)C_a^2\gamma_{a,b}^{\,2}
+2P_{a,b}^2V_{a,b}(U_{a,b}+V_{a,b})}
{(1-h^2)\Pi_a}
\in\mathbb Z_{\geq0}[[h]].
}
\tag{3}
\]
The tail recurrence from the general reduction consequently gives
\[
\boxed{
\frac{D_{a,b;k}}{\mathscr H_a}
\in\mathbb Z_{\geq0}[[h]]
\qquad\text{for every }k\geq b(b+1).
}
\tag{4}
\]
This is a statement about the extracted kernel in (1), with its pure \(h\)-hook denominator. The additional mixed hook denominators are still required for the complete endpoint contribution.

## Positive row-product expansion at reciprocal parameters

Write \(\mathsf R_m[X;h]=\mathsf H_{(m)}[X;h,u]\), independent of \(u\), and set \(\mathsf R_0=1\). The explicit row and column formulas imply
\[
\mathsf H_{(1^b)}[X;h,h^{-1}]
=h^{-b(b-1)/2}\mathsf R_b[X;h].
\tag{5}
\]
Indeed,
\((h^{-1};h^{-1})_b=(-1)^bh^{-b(b+1)/2}(h;h)_b\),
while the plethystic identity
\(e_b[X/(1-h^{-1})]=(-1)^bh^b h_b[X/(1-h)]\)
cancels the sign.

Define the Laurent-rescaled hook
\[
\mathsf F_{a,b}[X;h]
=h^g\mathsf H_{(a,1^b)}[X;h,h^{-1}].
\]
The exact vertical-Pieri identity
\[
(1-h^au^b)\mathsf H_{(a)}\mathsf H_{(1^b)}
=(1-u^b)\mathsf H_{(a+1,1^{b-1})}
+(1-h^a)\mathsf H_{(a,1^b)}
\]
becomes
\[
[a]_h\mathsf F_{a,b}
=h^b[a-b]_h\mathsf R_a\mathsf R_b
+[b]_h\mathsf F_{a+1,b-1}.
\tag{6}
\]
At this intermediate step, use \([m]_h=(1-h^m)/(1-h)\) also for negative integer \(m\). Normalize by the two factorials:
\[
\frac{\mathsf F_{a,b}}{[a-1]_h![b]_h!}
=h^b[a-b]_h
\frac{\mathsf R_a\mathsf R_b}{[a]_h![b]_h!}
+\frac{\mathsf F_{a+1,b-1}}{[a]_h![b-1]_h!}.
\tag{7}
\]
Its row initial value gives the exact finite expansion
\[
\frac{\mathsf F_{a,b}}{P_{a,b}}
=\sum_{j=0}^{b}h^{b-j}[a-b+2j]_h
\frac{\mathsf R_{a+j}\mathsf R_{b-j}}
{[a+j]_h![b-j]_h!}.
\tag{8}
\]

When \(b\geq a\), terms with \(0\leq j\leq b-a\) cancel in pairs. Pair \(j\) with \(j'=b-a-j\). The row factors and factorials agree because their two indices are exchanged. Their scalar weights are opposite:
\[
h^{b-j}[a-b+2j]_h
=-h^{b-j'}[a-b+2j']_h.
\tag{9}
\]
Any unpaired middle index has weight \([0]_h=0\). Removing these pairs changes the lower limit in (8) to \(L\). If \(a>b\), no cancellation is needed and \(L=0\). Every remaining weight is a positive polynomial. This is the uniform cancellation mechanism; no partition-size truncation is used.

## Two-component specialization

For \(m+k=n\), differentiating the normalized row product yields
\[
\begin{aligned}
\partial_{p_1}^{n-2}
\frac{\mathsf R_m\mathsf R_k}{[m]_h![k]_h!}
={}&\frac{\binom{n-2}{m-2}+\binom{n-2}{m}}{1+h}
(s_{(2)}+hs_{(1,1)})\\
&+\binom{n-2}{m-1}(s_{(2)}+s_{(1,1)}).
\end{aligned}
\tag{10}
\]
The remaining degree two either lies in one row factor or is split between both factors. The formula also applies when one index is zero, using the same binomial convention.

Substitute (10) into the positive remainder of (8). With \(U=U_{a,b}\) and \(V=V_{a,b}\),
\[
\boxed{
\begin{aligned}
h^g A_{a,b}(h,h^{-1})
&=P_{a,b}\left(\frac{U}{1+h}+V\right),\\
h^g B_{a,b}(h,h^{-1})
&=P_{a,b}\left(\frac{hU}{1+h}+V\right).
\end{aligned}}
\tag{11}
\]
In particular,
\[
\begin{aligned}
A-hB&=h^{-g}(1-h)P_{a,b}(U+V),\\
B-hA&=h^{-g}(1-h)P_{a,b}V
\end{aligned}
\qquad(u=h^{-1}).
\tag{12}
\]
At this specialization the complete quadratic form factors as
\[
K_{a,b}(h^{-1})=2(A-hB)(A-h^{-1}B).
\]
Hence the Laurent powers cancel exactly in
\[
\boxed{
h^d K_{a,b}(h^{-1})
=-2(1-h)^2P_{a,b}^2V(U+V).
}
\tag{13}
\]

## Terminal extraction and scope

Since \(\deg_uK_{a,b}\leq d\), extracting coefficient \(d-1\) in (1) gives the elementary identity
\[
D_{a,b;d-1}
=\frac{K_{a,b}(1)-h^dK_{a,b}(h^{-1})}{1-h}.
\tag{14}
\]
The known specialization at one is
\[
K_{a,b}(1)
=(1-h)(1-h^2)C_a^2\gamma_{a,b}^{\,2}.
\tag{15}
\]
Combining (13)--(15) proves
\[
D_{a,b;d-1}
=(1-h)\left((1+h)C_a^2\gamma_{a,b}^{\,2}
+2P_{a,b}^2V(U+V)\right).
\]
Cancellation against \(\mathscr H_a=(1-h)(1-h^2)\Pi_a\) proves (3). The recurrence
\[
D_{a,b;k}=hD_{a,b;k-1}+K_{a,b}(1)\qquad(k\geq d)
\]
has a positive inhomogeneous term after division by \(\mathscr H_a\), proving (4).

The complete hook denominator remains
\[
\frac{c_{(a,1^b)}c'_{(a,1^b)}}{(1-h)(1-u)}
=\mathscr H_a(1-u)(1-hu)\mathscr R_{a,b},
\]
where
\[
\mathscr R_{a,b}
=(1-h^{a-1}u^{b+1})(1-h^au^b)
\prod_{j=2}^{a-2}(1-h^ju)
\prod_{j=2}^{b}(1-u^j)
\prod_{j=1}^{b-1}(1-hu^j).
\tag{16}
\]
Its reciprocal is positive. Nevertheless, positivity of the extracted tail alone does not prove positivity of the complete endpoint kernel: multiplication by \(\mathscr R_{a,b}^{-1}\) also propagates the unresolved initial coefficients. The remaining sufficient inequalities now have indices \(0\leq k<b(b+1)\). The one-leg family is already complete. At two legs, the earlier sufficient criterion still leaves indices \(2,3,4,5\) unresolved, but [the positive cone proof](ward-native-two-leg-positive-cone-35.md) now establishes the complete kernel using all hook factors, without requiring those four stronger inequalities. The present terminal result supplies a uniform rule in the leg length and subsumes the earlier terminal two-leg factorization after restoring its common factor.

## Reciprocal constraint on the complete kernel

There is also an exact reciprocal identity for arbitrary endpoint shape. Write \(n=|\lambda|\), \(H=n(\lambda')=\sum_s a(s)\), and \(G=n(\lambda)=\sum_s\ell(s)\). The monic Macdonald polynomial obeys
\[
P_\lambda[X;h^{-1},u^{-1}]=P_\lambda[X;h,u].
\]
Indeed, on homogeneous symmetric functions of degree \(n\), inverting both parameters multiplies the ordinary Macdonald scalar product by the single scalar \((u/h)^n\). Its monic triangular orthogonal basis therefore stays the same. Inversion of the integral hook factor and the plethystic identity for a negative alphabet give
\[
\mathsf H_\lambda[X;h^{-1},u^{-1}]
=h^{-H}u^{-G}\,\omega\mathsf H_\lambda[X;h,u].
\tag{17}
\]
Explicitly, the hook factor contributes \((-1)^nh^{-H}u^{-G-n}\), and replacing \(X/(1-u^{-1})\) by the negative alphabet \(-uX/(1-u)\) contributes \((-1)^nu^n\omega\). The signs cancel.

Since \(\partial_{p_1}\) commutes with \(\omega\), the two derivative coefficients exchange under (17). Their quadratic numerator consequently satisfies
\[
K_\lambda(h,u)
=h^{2H+1}u^{2G+1}K_\lambda(h^{-1},u^{-1}).
\tag{18}
\]
The full hook denominator transforms with exponents \(2H+n-1\) and \(2G+n-1\). Hence the second-thermal endpoint kernel has the shape-independent rational reciprocity
\[
\boxed{
\mathcal Q_\lambda(h^{-1},u^{-1})
=(hu)^{n-2}\mathcal Q_\lambda(h,u).
}
\tag{19}
\]
More generally, the exact endpoint norm with source degree \(r\) obeys the same identity with exponent \(r\): the star pairing on residual degree \(n-r\) contributes \((hu)^{-(n-r)}\) under inversion, while both hook products contribute \((hu)^{-n}\) in addition to the common shape shifts. This reciprocity therefore does not imply coefficient positivity; the known higher-thermal endpoint counterexample satisfies it as well. Equations (17)--(19) are rational identities, and inverting variables changes the formal expansion chamber. No transfer of coefficient positivity between the two chambers is assumed.
