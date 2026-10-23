# Rank-two Hermite reduction

Date: 2026-10-23. Batch 32. This note retains the full central factor from [the exact Mehler representation](ward-native-rank-two-bath-transfer-31.md). It gives an all-order Hermite-source reduction and proves positivity of its first three complete thermal rows. The second row is new: it includes every source order and all powers of both remaining variables. Positivity of the full Hermite kernel remains unproved. No finite coefficient box is used as evidence for a theorem here.

## Full source functional

Let \(\mathcal L_{q,h,u}(x^{2r})=\mathcal S_{2,r}(q,h,u)\), with the complete original Haar normalization. Thus \(\mathcal L\) contains the factor
\[
C(q,u;h)=\frac{(q^2u^2;h)_\infty}{(q^2;h)_\infty(u^2;h)_\infty}
\]
and the full Mehler loop; neither is divided out. Define monic continuous \(h\)-Hermite polynomials by
\[
H_0=1,\quad H_1=x,\quad xH_n=H_{n+1}+(1-h^n)H_{n-1},
\]
and put
\[
B_k(q,h,u)=\frac{\mathcal L_{q,h,u}(H_{2k})}{(1-h)^k}.
\tag{1}
\]
The conjecture \(B_k\in\mathbb Z_{\ge0}[[q,h,u]]\) is stronger than the original rank-two assertion. Indeed the recurrence after setting \(Y=x/\sqrt{1-h}\) has downward coefficient \([n]_h\). Repeated multiplication by \(Y\) therefore gives
\[
\frac{\mathcal S_{2,r}}{(1-h)^r}
=\sum_{k=0}^r c_{r,k}(h)B_k,
\qquad c_{r,k}(h)\in\mathbb Z_{\ge0}[h].
\tag{2}
\]
Thus Hermite positivity would prove the stronger normalization \((1-h)^{-r}\) at rank two. It is not inferred from the positivity of the monomial moments or from real positivity of the measure.

## Complete zero and first thermal coefficient

Write
\[
A_k(h)=\frac{[2k]_h!}{[k]_h!},\qquad C_u=(u^2;h)_\infty^{-1}.
\]
Then the full Whittaker thermal trace gives
\[
\boxed{[q^0]B_k=C_u\frac{u^kA_k(h)}{(u;h)_{k+1}}.}
\tag{3}
\]
For an explicit derivation, the coefficient of \(H_{2k}\) in \(H_n^2\), for \(n\ge k\), is
\[
\frac{(h;h)_n^2}{(h;h)_{n-k}(h;h)_k^2}.
\]
Orthogonality against the diagonal Mehler kernel \(K_u\) therefore gives
\[
\frac{\mathcal L_{0,h,u}(H_{2k})}{C_u}
=\frac{(h;h)_{2k}}{(h;h)_k^2}
\sum_{n\ge k}u^n\frac{(h;h)_n}{(h;h)_{n-k}}
=\frac{u^k(h;h)_{2k}}{(h;h)_k(u;h)_{k+1}},
\]
where the final equality is Euler's \(h\)-binomial sum. Dividing by \((1-h)^k\) proves (3), with the full central factor \(C_u\) retained.

The first thermal coefficient is also explicitly positive:
\[
\boxed{
[q]B_k=C_u\frac{u^{k-1}A_k(h)(1+u)
([k]_h+u[k+1]_h)}{(uh;h)_{k+1}}.
}
\tag{4}
\]
For \(k=0\), the apparent negative power of \(u\) is removable because \([0]_h=0\). Formula (4) is an exact Hermite refinement of the already established [all-rank first-coefficient result](ward-native-first-thermal-coefficient-31.md).

For verification by algebra, let \(E_k=\mathcal L_{0,h,u}(H_{2k})\) and \(a=h^k\). Applying the three-term recurrence twice and using (3) gives
\[
\frac{\mathcal L_{0,h,u}(x^2H_{2k})}{E_k}
=\frac{(1+u)(1+u-a(1+hu))}{u(1-uha)}.
\tag{5}
\]
The exact first-source insertion is \([q]\mathcal L(P)=(1-u)(1-h)^{-1}\mathcal L_0(x^2P)\). Its numerator becomes
\(1+u-h^k(1+hu)=(1-h)([k]_h+u[k+1]_h)\), proving (4).

## Exact second thermal coefficient

Let \(a=h^k\), and define \(P(a,h,u)=\sum_{j=0}^4p_j(a,h)u^j\), where
\[
\begin{aligned}
p_0&=(a-1)(a-h),\\
p_1&=h(a-1)(h+1)(ah-1),\\
p_2&=h(h-1)(2a^2h^2+2a^2h+a^2-ah^2-3ah-2a-1),\\
p_3&=h(h+1)(a^2h^3-2a^2h^2+ah^2+ah-1),\\
p_4&=-h^2(2a^2h^3-a^2h-ah^2-ah+1).
\end{aligned}
\tag{6}
\]
Then
\[
\boxed{
[q^2]B_k=
\frac{C_u\,u^{k-2}A_k(h)(1+u)P(h^k,h,u)}
{h(1-h)^2(1+h)(uh;h)_{k+2}}.
}
\tag{7}
\]
All apparent negative powers in (7) cancel at \(k=0,1\). The identity itself does not assert coefficient positivity of its displayed numerator.

To derive it, the exact order-two source insertion is
\[
[q^2]\mathcal L(P_0)=c\,\mathcal L_0(x^4P_0)
-2b\,\mathcal L_0(x^2P_0)+2b\,\mathcal L_0(P_0),
\]
\[
c=\frac{(1-u)(1-uh)}{(1-h)^2(1+h)},\qquad
b=\frac{1-u^2}{1-h^2}.
\tag{8}
\]
Here \(X_2=(x^2-2)^2\), and (8) includes both terms of the second plethystic coefficient. Applying (5) twice and simplifying gives (6)--(7). This is an all-\(k\) identity.

## Complete second-row positivity

**Theorem.** For every integer \(k\ge0\),
\[
[q^j]B_k\in\mathbb Z_{\ge0}[[h,u]],\qquad j=0,1,2.
\tag{9}
\]
Consequently, for every source order \(r\ge0\),
\[
[q^j]\frac{\mathcal S_{2,r}(q,h,u)}{(1-h)^r}
\in\mathbb Z_{\ge0}[[h,u]],\qquad j=0,1,2.
\tag{10}
\]
This also implies the requested normalization with denominator \((1-h)^{2r}\). Symmetry in \(q,u\) gives the transposed complete rows. Formulas (3)--(4) prove \(j=0,1\); the proof for \(j=2\) follows.

### Central convolution

Put \(C_j=\sum_{i=0}^jp_i\), always with \(a=h^k\), and \(D_l=(h;h)_l\). Contract the central factor first:
\[
D(u):=\frac{1+u}{(u^2;h)_\infty}
=\sum_{m\ge0}\frac{u^m}{D_{\lfloor m/2\rfloor}}.
\]
Let \(E_l=[u^{2l}]DP\) and \(O_l=[u^{2l+1}]DP\). For \(l\ge2\), direct subtraction of adjacent reciprocal Pochhammer symbols gives
\[
E_l=\frac{C_4}{D_{l-2}}+
\frac{h^{l-1}C_2}{D_{l-1}}+
\frac{h^lp_0}{D_l},
\]
\[
O_l=\frac{C_4}{D_{l-2}}+
\frac{h^{l-1}C_3}{D_{l-1}}+
\frac{h^lC_1}{D_l}.
\tag{11}
\]
At the two lower levels,
\[
E_0=p_0,\quad O_0=C_1,\quad
E_1=C_2+\frac{hp_0}{1-h},\quad
O_1=C_3+\frac{hC_1}{1-h}.
\tag{12}
\]
Extract one factor \((1-uh)^{-1}\) from the final denominator in (7), and write
\(R_m=[u^m]DP/(1-uh)\). Then
\[
R_{2l}=E_l+hR_{2l-1},\qquad
R_{2l+1}=O_l+hE_l+h^2R_{2l-1},\quad R_{-1}=0.
\tag{13}
\]
It therefore suffices, for \(k\ge1\), to prove coefficientwise positivity of
\[
\frac{E_l}{h(1-h)^2},\qquad
\frac{O_l+hE_l}{h(1-h)^2}
\quad(l\ge0).
\tag{14}
\]
Indeed, \(A_k/(1+h)\) is a positive polynomial: the product
\(A_k=\prod_{j=k+1}^{2k}[j]_h\) contains an even factor. The remaining Pochhammer denominator in (7) is positive. For \(k=1\), \(p_0=0\), so the factor \(u^{-1}\) causes no negative power; for \(k\ge2\) no such issue arises.

### Cumulative inequality

Two elementary positive expressions are
\[
\frac{p_0}{h(1-h)^2}=[k]_h[k-1]_h,
\]
\[
\frac{C_1+hp_0}{h(1-h)^2}
=(1+h)[k]_h([k-1]_h+[k+1]_h).
\tag{15}
\]
For the other three, define
\[
F_0(k)=\frac{C_2}{h(1-h)^2},\quad
F_1(k)=\frac{C_3+hC_2}{h(1-h)^2},\quad
F_2(k)=\frac{C_4}{h(1-h)^3}.
\]
Exact substitution of (6) gives the positive increment
\[
F_i(k+1)-F_i(k)
=h^{2k-2}R_i(h)+h^{k-1}[k-1]_hV_i(h),
\tag{16}
\]
where
\[
\begin{array}{c|l|l}
i&R_i(h)&V_i(h)\\ \hline
0&1+h^2+5h^3+5h^4+2h^5&1+h^2+3h^3+h^4\\
1&1+h+3h^3+8h^4+8h^5+3h^6&1+h+2h^3+3h^4+h^5\\
2&1+h+h^2+2h^3+2h^4+h^5&1+h+h^2+h^3
\end{array}
\]
and the positive base values are
\[
\begin{aligned}
F_0(1)&=(1+h)\left(\frac1{1-h}+1+2h+2h^2\right),\\
F_1(1)&=(1+h)(1+3h+4h^2+3h^3),\\
F_2(1)&=(1+h)(1+h+h^2).
\end{aligned}
\tag{17}
\]
Thus all three are positive for every \(k\ge1\). Equations (12), (15), and (17) establish (14) at \(l=0,1\). For \(l\ge3\), equations (11), (15), and the positivity of \(F_i\) establish (14), because
\((1-h)/D_{l-2}=\prod_{j=2}^{l-2}(1-h^j)^{-1}\) is positive. Only \(l=2\) requires a separate argument.

### Central level two

Define the normalized level-two expressions
\[
\mathcal E_k=\frac1{h(1-h)^2}\left(C_4+
\frac{hC_2}{1-h}+\frac{h^2p_0}{(1-h)(1-h^2)}\right),
\]
\[
\mathcal O_k=\frac1{h(1-h)^2}\left((1+h)C_4+
\frac{h(C_3+hC_2)}{1-h}+
\frac{h^2(C_1+hp_0)}{(1-h)(1-h^2)}\right).
\tag{18}
\]
These are respectively the two expressions in (14) at \(l=2\). Put
\[
\begin{aligned}
A&=-h^8-h^6+2h^4+h^3-h+1,\\
Q&=-2h^6+h^4+h^3+h^2-h+1,\\
A'&=-h^8-h^7+h^6+h^5+h^4+h^3-h+1,\\
Q'&=-2h^7-h^6+2h^5+2h^4+2h^3+1.
\end{aligned}
\]
Direct simplification gives
\[
\mathcal E_{k+1}-\mathcal E_k
=\frac{h^{k-1}(Q-h^kA)}{(1-h)^3},\qquad
\mathcal O_{k+1}-\mathcal O_k
=\frac{h^{k-1}(Q'-h^k(1+h)A')}{(1-h)^3}.
\tag{19}
\]
Both \(A/(1-h)\) and \(A'/(1-h)\) are positive, as is seen from their finite prefix sums. Reduce (19) to \(k=1\) using
\[
Q-h^kA=(Q-hA)+(h-h^k)A
\]
and its primed counterpart. The residuals have the explicit positive expansions
\[
\frac{Q-hA}{(1-h)^2}
=\frac1{1-h}-h+2h^3+4h^4+4h^5+2h^6+h^7,
\]
\[
\frac{Q'-h(1+h)A'}{(1-h)^2}
=\frac6{1-h}-5-5h-5h^2-2h^3
+2h^4+6h^5+7h^6+4h^7+h^8.
\tag{20}
\]
For example, the first displayed right side has coefficient zero at \(h\), coefficient one at \(h^2\), and positive coefficients elsewhere; the second has coefficients \(1,1,1,4\) in degrees zero through three and positive coefficients thereafter. Also
\[
\mathcal E_1=\frac{(1+h)(1+2h^2-h^3-h^5)}{(1-h)^2},\qquad
\mathcal O_1=\frac{(1+h)(1+2h^2+h^3-2h^5-h^6)}{(1-h)^2}.
\tag{21}
\]
The numerator prefix sums in (21) are nonnegative. Hence the bases and both increments are positive, proving (14) at \(l=2\) for every \(k\ge1\). Equations (13)--(14) finish the proof for \(k\ge1\).

### Hermite order zero

At \(k=0\), \(B_0=\mathcal S_{2,0}\) has no source insertion. Its \(q^2\) coefficient is the sum of the two complete bath terms \(\nu=(2,0),(1,1)\) from [the positive boundary product](ward-native-rank-two-bath-transfer-31.md):
\[
[q^2]B_0=
\frac1{(1-u)(1-hu)(1-h^2u)\prod_{a\ge2}(1-h^au^2)}
+\frac1{(1-h)(1-hu)\prod_{a\ge1}(1-h^au^2)}.
\tag{22}
\]
Both terms are coefficientwise positive, and include the full central bath. This proves the remaining case and completes the theorem.

## Scope

The new infinite regime is the complete second thermal row at rank two, for every source order and arbitrary powers of \(h,u\), with the stronger normalization \((1-h)^{-r}\). The proof retains the full central scalar bath and uses exact algebraic identities and induction. It does not strip the Mehler scalar, normalize by the full vacuum, or infer coefficient positivity from a positive real measure.

The full rank-two packet conjecture and Hermite positivity for thermal order \(q^3\) and higher remain open here. The exact reduction (1)--(2) isolates that stronger all-order target.
