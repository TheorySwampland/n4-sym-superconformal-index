# Complete length-one packet obstruction

Date: 2026-10-20. The complete length-one Hall–Littlewood normal packet in the normalized Nazarov–Sklyanin boundary operator has a Schur coefficient-majorant operator norm growing at least exponentially in the square root of source degree along a subsequence. Thus a bound polynomial in source degree for every fixed packet length is impossible. This statement retains the entire multiplication–adjoint packet; it does not estimate an isolated Hall–Littlewood vertex mode. It does not exclude a universal exponential source base, cancellation in the complete coupled recursion, or an aggregate estimate of the form \(\exp(C\sqrt{Nr})\). The derivation below awaits independent review.

## Packet

Use the Hall–Littlewood convention and normal form recorded in [the boundary operator note](ward-boundary-operator.md). Write \(P_\mu(X;u)\) and \(Q_\mu(X;u)\) for ordinary Hall–Littlewood functions. The adjoint \({}^\perp\) is the bilinear Hall differential adjoint, with no conjugation of parameter coefficients. The length-one normal packet is

\[
T_1(q,u)
=\sum_{n\ge1}
M_{Q_{(n)}(X;u)}
\left(
P_{(n)}\!\left[\frac{q-1}{1-u}X;u\right]
\right)^\perp .
\tag{1}
\]

Every sum is finite on a fixed homogeneous input. The substitutions are plethystic; for example, \(p_m[q-1]=q^m-1\).

For \(n>0\), the one-row identities are

\[
Q_{(n)}=(1-u)P_{(n)},\qquad
\sum_{n\ge0}Q_{(n)}(X;u)z^n
=\operatorname{Exp}[(1-u)zX],
\tag{2}
\]

where \(Q_{(0)}=1\). In particular,

\[
P_{(n)}\!\left[\frac{q-1}{1-u}X;u\right]
=\frac{h_n[(q-1)X]}{1-u}
\qquad(n>0).
\tag{3}
\]

Define the complete normally ordered vertex

\[
D(z)
=\operatorname{Exp}[(1-u)zX]\,
\operatorname{Exp}[(q-1)X/z]^\perp,
\qquad D_0=[z^0]D(z).
\tag{4}
\]

Multiplying the two generating functions in their displayed order gives the exact packet identity

\[
\boxed{\qquad
T_1=\frac{D_0-I}{1-u}.
\qquad}
\tag{5}
\]

Thus (5) retains all summation and cancellation between the multiplication and differential factors in (1). In the normalized boundary expansion, this packet is multiplied by
\(c_1(z;u)=-z/(1-z)\). Its length weight \(u^{\binom12}\) equals one.

## Normalized diagonal

Let \(\Lambda_r\) have the Hermitian Hall norm, in which Schur functions form an orthonormal basis. Since
\(\langle p_1^r,p_1^r\rangle_{\rm Hall}=r!\), set
\[
v_r=\frac{p_1^r}{\sqrt{r!}}.
\]
For a degree-preserving operator \(A\),
\(\langle v_r,Av_r\rangle_{\rm Hall}=[p_1^r]Ap_1^r\).

On the input \(p_1^r\), only the mode-one differential can act. To extract the same power-sum monomial from the output, only the mode-one creation terms contribute. With
\[
M=(1-q)(1-u),
\]
the exact diagonal is therefore

\[
\begin{aligned}
\langle v_r,D_0v_r\rangle_{\rm Hall}
&=\sum_{j=0}^r
\frac{(1-u)^j(q-1)^j}{(j!)^2}
\frac{r!}{(r-j)!}\\
&=\sum_{j=0}^r\binom rj\frac{(-M)^j}{j!}
=L_r(M),
\end{aligned}
\tag{6}
\]

where the last equality defines the ordinary Laguerre polynomial used here. Consequently,

\[
\boxed{\qquad
\langle v_r,T_1v_r\rangle_{\rm Hall}
=\frac{L_r((1-q)(1-u))-1}{1-u}.
\qquad}
\tag{7}
\]

The division by \(1-u\) in (7) is removable as a polynomial: every nonconstant term in \(L_r(M)-1\) contains \(M\).

For the Schur matrix of \(T_1|_{\Lambda_r}\), define its entrywise joint coefficient majorant by

\[
\overline T_{1,r}(Q,U)_{\alpha\beta}
=\sum_{a,b\ge0}
\left|[q^au^b](T_1|_{\Lambda_r})_{\alpha\beta}\right|
Q^aU^b.
\tag{8}
\]

All entries are polynomials at fixed \(r\). At \(|q|\le Q\), \(|u|\le U\), entrywise domination and monotonicity of the operator norm for nonnegative matrices give

\[
\|\overline T_{1,r}(Q,U)\|_{\rm op}
\ge\|T_1(q,u)|_{\Lambda_r}\|_{\rm op}
\ge
\left|\frac{L_r((1-q)(1-u))-1}{1-u}\right|.
\tag{9}
\]

## Elementary lower bound

Fix \(0<V<1\), and evaluate at
\[
q=u=iV,\qquad M=(1-iV)^2.
\]
We will prove

\[
\limsup_{r\to\infty}
\frac{\log |L_r(M)-1|}{\sqrt r}\ge2V.
\tag{10}
\]

The defining finite sum in (6), followed by the elementary identity
\(\sum_{r\ge j}\binom rj t^r=t^j/(1-t)^{j+1}\), yields

\[
F(t):=\sum_{r\ge0}L_r(M)t^r
=\frac1{1-t}\exp\left(-\frac{Mt}{1-t}\right),
\qquad |t|<1.
\tag{11}
\]

For sufficiently small \(\varepsilon>0\), put
\[
t_\varepsilon
=1-\varepsilon(1+i/V).
\]
Then \(|t_\varepsilon|<1\), and
\[
-\log|t_\varepsilon|=\varepsilon+O_V(\varepsilon^2).
\tag{12}
\]
The choice of direction gives
\[
\operatorname{Re}\left(-\frac{M}{1+i/V}\right)=V^2.
\]
It follows directly from (11) that

\[
\log|F(t_\varepsilon)|
=\frac{V^2}{\varepsilon}
+O_V\!\left(\log\frac1\varepsilon\right).
\tag{13}
\]

Suppose, contrary to (10), that its limsup were less than \(2V\). Choose \(c\) strictly between that limsup and \(2V\), with \(c>0\). There is then a constant \(C\) such that
\[
|L_r(M)|\le C e^{c\sqrt r}
\qquad(r\ge0);
\]
the added constant one is harmless because \(c>0\).

For \(\eta=-\log|t_\varepsilon|\), completing the square in
\(-\eta r+c\sqrt r\) gives

\[
\begin{aligned}
|F(t_\varepsilon)|
&\le C\sum_{r\ge0}e^{-\eta r+c\sqrt r}\\
&\le C_c(1+\eta^{-2})
\exp\left(\frac{c^2}{4\eta}\right).
\end{aligned}
\tag{14}
\]

One elementary justification of the polynomial prefactor is to split the sum at
\(R=\lceil4c^2/\eta^2\rceil\). Before \(R\), every summand is at most
\(\exp(c^2/(4\eta))\); after \(R\), \(c\sqrt r\le\eta r/2\), so the tail is bounded by a geometric series of order \(O(\eta^{-1})\).

Using (12), estimate (14) implies
\[
\log|F(t_\varepsilon)|
\le\frac{c^2}{4\varepsilon}
+O_{c,V}\!\left(\log\frac1\varepsilon\right).
\]
This contradicts (13), since \(c<2V\). Hence (10) holds. Combining it with (9) proves the quantitative packet obstruction

\[
\boxed{\qquad
\limsup_{r\to\infty}
\frac{\log\|\overline T_{1,r}(V,V)\|_{\rm op}}{\sqrt r}
\ge2V,
\qquad 0<V<1.
\qquad}
\tag{15}
\]

The same lower bound already holds for the evaluated Hall operator norm at \(q=u=iV\); coefficientwise majorization is not the cause of the growth.

## Scope

Equation (15) excludes an estimate
\[
\|\overline T_{k,r}(Q,U)\|_{\rm op}
\le C(Q,U)^k(r+1)^{ck}
\]
for every fixed length packet, even if the polynomial exponent is allowed to depend on the strict parameter radii: its \(k=1\) case fails. The suppression \(U^{k(k-1)/2}\) does not affect this first packet.

This does not refute a bound \(A(Q,U)D^r\) with a universal source base \(D>1\). Growth of order \(\exp(c\sqrt r)\) is compatible with every such base after a radius-dependent prefactor. It also does not produce a lower bound for the full original-node source \(P_N\), the complete enlarged source \(\Phi_N\), the inverse boundary family, or the complete Baxter product. Their additional cancellations remain available.

In particular, (15) does not exclude an aggregate coupled-recursion bound of the form \(\exp(C\sqrt{Nr})\). It identifies only the failure of obtaining such a bound through polynomial estimates for the separate fixed-length normal packets.
