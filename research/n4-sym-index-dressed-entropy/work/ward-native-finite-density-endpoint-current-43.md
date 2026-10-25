# Finite density endpoint current

Date: 2026-10-25. Batch 43. The actual finite-rank density difference, after its complete boundary normalization, is a single factor \(h-u\) times a positive, path-independent endpoint current. Its coefficient norm has a rank- and source-order-independent bound. Exact weighted trace and finite Cauchy-kernel identities retain this current before any endpoint majorization. Under the physical substitution \(h=quw\), the factor cancels the explicit \(1-q\) in the free-Fermi part of the trace identity. No improvement of the full source constant below \(\pi^2\) is proved.

## Actual density and positive divided current

Use the finite Macdonald space, its multiplication \(M=M_{p_1}\), and its finite bilinear adjoint \(A\). The normalized physical packet is

\[
\mathcal S_{N,r}
=\operatorname{Tr}\!\left(q^{\mathsf D}B_NA^rM^r\right),
\qquad
B_{N,\lambda}=W_ND_{N,\lambda},
\tag{1}
\]

where

\[
D_{N,\lambda}
=\prod_{i=1}^{N}
\frac{(u^{N-i+1};h)_{\lambda_i}}
     {(hu^{N-i};h)_{\lambda_i}},
\qquad
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty}.
\tag{2}
\]

All partitions have length at most \(N\). The complete boundary product is coefficientwise positive and obeys

\[
B_{N,\lambda}\ge_{\rm coeff}0,\qquad
B_{N,\lambda}(H,U)\le
\mathcal B(H,U):=
\frac1{(H;H)_\infty(U;U)_\infty}
\tag{3}
\]

at strict positive radii. These are the established [boundary-product facts](ward-native-normalized-packet-conjecture-30.md).

For a one-box addition \(\lambda=\nu+e_i\), put
\(x_i=h^{\nu_i}u^{N-i}\). The previously recorded [density ratio](ward-macdonald-density-conjugation.md) is

\[
\frac{B_{N,\lambda}}{B_{N,\nu}}
=\frac{1-ux_i}{1-hx_i}.
\tag{4}
\]

Its complete normalized divided difference is therefore

\[
\boxed{
\frac{B_{N,\lambda}-B_{N,\nu}}{h-u}
=\frac{x_iB_{N,\nu}}{1-hx_i}
\ge_{\rm coeff}0.
}
\tag{5}
\]

For arbitrary comparable endpoints \(\nu\subseteq\lambda\), define

\[
\boxed{
J_N(\lambda,\nu)
=\frac{B_{N,\lambda}-B_{N,\nu}}{h-u}.
}
\tag{6}
\]

Choose any chain
\(\nu=\nu^{(0)}\subset\nu^{(1)}\subset\cdots\subset\nu^{(r)}=\lambda\)
of one-box additions inside rank \(N\). Equation (5) gives

\[
J_N(\lambda,\nu)
=\sum_{j=0}^{r-1}
\frac{x_jB_{N,\nu^{(j)}}}{1-hx_j}
\ge_{\rm coeff}0.
\tag{7}
\]

The sum is independent of the chain because its numerator telescopes to the difference in (6). Thus the number of added boxes does not introduce independent density factors.

For \(0<H,U<1\), \(H\ne U\), positivity and (3) give the uniform bound

\[
\boxed{
\sup_{N,\ \nu\subseteq\lambda}
\|J_N(\lambda,\nu)\|_{H,U}
\le\frac{\mathcal B(H,U)}{|H-U|}.
}
\tag{8}
\]

For example, if \(H<U\), the current equals
\((B_{N,\nu}(H,U)-B_{N,\lambda}(H,U))/(U-H)\);
both boundary values are nonnegative and at most \(\mathcal B\).
This proves (8) after the complete difference has been taken.

The estimate is independent of the endpoint separation \(r=|\lambda|-|\nu|\), not merely independent of rank. At the native corner
\(H=e^{-c/\theta}\), \(U=e^{-\theta^{-\kappa}/2}\), \(\kappa>1\),

\[
\frac1{U-H}=\frac{\theta}{c}(1+o(1)).
\tag{9}
\]

The additional divided-current cost is therefore polynomial in the corner scale and is paid once. The factor \(\mathcal B\) is still the common boundary cost; (8) does not estimate the remaining paired transition amplitudes.

## Complete weighted endpoint identity

Write

\[
M^rP_\nu=\sum_\lambda m^{(r)}_{\lambda\nu}P_\lambda,
\qquad
g_{N,\lambda}=\langle P_\lambda,P_\lambda\rangle_{N;h,u}.
\]

Bilinear adjunction gives the complete paired transition weight

\[
w^{(r)}_{\lambda\nu}
=\frac{g_{N,\lambda}}{g_{N,\nu}}
\bigl(m^{(r)}_{\lambda\nu}\bigr)^2.
\tag{10}
\]

Only \(\lambda\supseteq\nu\) with \(|\lambda|-|\nu|=r\) occurs. The coefficient \(m^{(r)}\) is the complete multiplication coefficient, with all Pieri histories summed. At positive real \(h,u\), (10) is nonnegative. No coefficientwise positivity of its rational Taylor expansion is asserted.

Define

\[
\begin{aligned}
\mathcal C_{N,r}
&=\operatorname{Tr}\!\left(
q^{\mathsf D}B_N[A^r,M^r]\right),\\
\mathcal I_{N,r}
&=\sum_{\substack{\nu\subseteq\lambda\\|\lambda|-|\nu|=r}}
q^{|\nu|}J_N(\lambda,\nu)\,
w^{(r)}_{\lambda\nu}.
\end{aligned}
\tag{11}
\]

The exact all-order weighted identity is

\[
\boxed{
(1-q^r)\mathcal S_{N,r}
=\mathcal C_{N,r}
+q^r(h-u)\mathcal I_{N,r}.
}
\tag{12}
\]

To prove it, the two orientations of a paired endpoint contribute

\[
\mathcal S_{N,r}
=\sum_{\nu,\lambda}q^{|\nu|}
B_{N,\nu}w^{(r)}_{\lambda\nu},
\]

and

\[
\operatorname{Tr}(q^{\mathsf D}B_NM^rA^r)
=\sum_{\nu,\lambda}q^{|\nu|+r}
B_{N,\lambda}w^{(r)}_{\lambda\nu}.
\]

Their difference, followed by (6), is exactly (12). Equivalently, graded cyclicity gives

\[
(1-q^r)\mathcal S_{N,r}
=\operatorname{Tr}(q^{\mathsf D}B_N[A^r,M^r])
+q^r\operatorname{Tr}(q^{\mathsf D}[A^r,B_N]M^r).
\]

The endpoint formula in (11) compresses the latter density commutator before any norm is taken.

The full commutator in \(\mathcal C_{N,r}\) also has a finite-rank Laurent interpretation. If \(P_{\rm hol}\) is the orthogonal projection from the finite symmetric Laurent space to its polynomial part, then

\[
\boxed{
[A^r,M^r]
=P_{\rm hol}p_1^r(I-P_{\rm hol})p_{-1}^rP_{\rm hol}.
}
\tag{13}
\]

At positive parameters it is a positive Hankel square. Its range is supported on determinant layers with \(\lambda_N<r\), since \(p_{-1}^rP_\lambda\) remains polynomial whenever \(\lambda_N\ge r\). This is an exact boundary filtration, not a coefficient-norm estimate for its mixed words. The case \(r=1\) is the already established [diagonal boundary commutator](ward-native-diagonal-commutator.md).

There is also a version retaining a single \(1-q\). Let

\[
K_N^\downarrow=\frac{[A,B_N]}{h-u},
\]

understood through its finite one-box matrix entries, and put

\[
\begin{aligned}
\mathcal C^{(1)}_{N,r}
&=\sum_{j=0}^{r-1}
\operatorname{Tr}\!\left(
q^{\mathsf D}B_NA^{r-1}M^j[A,M]M^{r-1-j}
\right),\\
\mathcal I^{(1)}_{N,r}
&=\operatorname{Tr}\!\left(
q^{\mathsf D}K_N^\downarrow A^{r-1}M^r
\right).
\end{aligned}
\]

Then

\[
\boxed{
(1-q)\mathcal S_{N,r}
=\mathcal C^{(1)}_{N,r}
+q(h-u)\mathcal I^{(1)}_{N,r}.
}
\tag{14}
\]

This follows from
\(AM^r=M^rA+\sum_jM^j[A,M]M^{r-1-j}\)
and \(Aq^{\mathsf D}=q\,q^{\mathsf D}A\).
Unlike an unweighted thermal recurrence, (14) retains the actual density commutator.

## Physical factor before norms

On the physical substitution

\[
h=quw,
\]

the density factor is exactly

\[
h-u=-u(1-qw).
\tag{15}
\]

Therefore (14) becomes

\[
\boxed{
\mathcal S_{N,r}
=\frac{\mathcal C^{(1)}_{N,r}}{1-q}
-qu\,\mathcal I^{(1)}_{N,r}
-\frac{q^2u(1-w)}{1-q}\,
\mathcal I^{(1)}_{N,r},
}
\tag{16}
\]

with every operator and current on the right evaluated at \(h=quw\).
The explicit \(1-q\) in the free-Fermi part has canceled completely. The additional scalar deformation carries \(1-w\).

Likewise, with \([r]_q=(1-q^r)/(1-q)\), (12) gives

\[
\boxed{
\mathcal S_{N,r}
=\frac{\mathcal C_{N,r}}{1-q^r}
-\frac{q^ru}{[r]_q}\mathcal I_{N,r}
-\frac{q^{r+1}u(1-w)}{(1-q)[r]_q}\mathcal I_{N,r}.
}
\tag{17}
\]

These are algebraic decompositions of the complete current. They do not replace
\(\mathcal I(h=quw)\) by its value at \(w=1\); controlling that operator-valued deformation is a separate problem. In particular, taking independent norms of the terms before retaining their common current can discard the cancellation in (15).

Since \(J_N\) has nonnegative coefficients, its physical monomial substitution has

\[
\|J_N(\lambda,\nu;quw,u)\|_{Q,U,W}
=J_N(\lambda,\nu;QUW,U)
\le\frac{\mathcal B(QUW,U)}{U(1-QW)}
\tag{18}
\]

whenever \(QW<1\). This is a bound for the divided boundary current only. The negative real sign of \(h-u\) when \(H<U\) does not bound a Wiener norm of the full thermal packet.

## Finite Cauchy intertwiner

The same density current acts before the native Cauchy sum is completed. Let \(P_N\) be the stable native orthogonal projection onto the span of
\(\mathsf H_\lambda\) with \(\ell(\lambda)\le N\), and define

\[
\Pi_N(X,Y)
=\sum_{\ell(\lambda)\le N}
\frac{\mathsf H_\lambda[X]\mathsf H_\lambda[Y]}
{c_\lambda c'_\lambda},
\qquad
\mathcal K_N=B_N^X\Pi_N.
\tag{19}
\]

The excluded subspace is the kernel of the algebra homomorphism
\(f[X]\mapsto f[(1-u)Z_N]\), so it is an ideal. Hence

\[
P_Np_1(I-P_N)=0,\qquad
m_N=P_Np_1P_N,
\]

and the native Cauchy adjunction, with
\(\kappa=(1-h)(1-u)\), gives

\[
\kappa\partial_{p_1[Y]}\Pi_N=m_N^X\Pi_N.
\tag{20}
\]

Consequently

\[
\boxed{
\left(\kappa\partial_{p_1[Y]}-m_N^X\right)\mathcal K_N
=L_N^X\mathcal K_N,
\qquad
L_N=[B_N,m_N]B_N^{-1}.
}
\tag{21}
\]

The inverse is only on the finite-rank range of \(P_N\), where every density eigenvalue is nonzero; no inverse of its zero extension is used. Iterating (21) gives the complete source identity

\[
\boxed{
\kappa^r\partial_{p_1[Y]}^r\mathcal K_N
=(m_N+L_N)^r\mathcal K_N
=B_Nm_N^rB_N^{-1}\mathcal K_N.
}
\tag{22}
\]

Thus the density conjugation is paid once for the entire source power, while the finite projector remains in place.

The companion [finite determinant density-current identity](ward-native-finite-determinant-density-current-43.md) supplies a finite Macdonald operator for \(L_N\). If

\[
\Delta_N(z)\mathsf H_\lambda
=\prod_{i=1}^{N}(1-z h^{\lambda_i}u^{N-i})
\mathsf H_\lambda,
\]

then

\[
\boxed{
L_N
=\frac{h-u}{h(1-h)}
[\Delta_N(h),m_N]\Delta_N(h)^{-1}.
}
\tag{23}
\]

The apparent scalar denominators in (23) cancel in its finite adjugate numerator. In a one-box matrix entry, all spectator factors of the determinant cancel before a norm is taken. This is an exact finite-rank intertwiner, rather than a replacement of \(\Pi_N\) by the unrestricted positive Cauchy product.

If one uses uncompressed multiplication \(p_1\), the omitted rank-boundary term must be restored:

\[
[B_N^{\rm ext},p_1]
=P_N[B_N,m_N]P_N
-(I-P_N)p_1P_NB_N,
\tag{24}
\]

where \(B_N^{\rm ext}\) is the zero extension. The last term is supported on transitions into length \(N+1\); deleting it would change the full stable kernel identity.

## Scope

The new results are the positive path-independent divided current (6)--(8), its exact all-order weighted trace placement (12), the physical cancellation factors (16)--(18), and the finite projected Cauchy intertwiner (21)--(23). The old diagonal boundary commutator and the old stable density-conjugation identities are inputs, not new claims.

A qualifying source estimate still needs a bound for the complete paired transitions in (11), or for the finite mixed power in (22), without replacing each creation and annihilation factor by separate coefficient majorants. Applying such separate majorants would recover the existing squared-commutator cost and its critical \(\pi^2\) constant. The current bound removes a repeated density cost but does not by itself improve that constant or prove the pressure claim. No symbolic computation, endpoint scan, or numerical test was used.
