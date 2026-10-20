# Fixed-base Pieri pole and row-tail source

Date: 2026-10-20. Summing all one-cell extensions of one base partition does not in general cancel the mixed Macdonald resonance, even with the complete Ward multiplier retained. A degree-three calculation locates the surviving pole in the collision of the two degree-two bases. The full induced trace requires cancellation across those bases. This note also identifies the exact all-order row-tail source with the double-scalar activity trace. These are new exact deductions awaiting independent review; they do not improve the established one-mark degree bound.

## Fixed-base kernel

Use the physical modified parameters $(q,u)$, multiplication $p=p_1$, and $\partial=\partial_{p_1}$. For a one-cell edge $\kappa\nearrow\lambda$, define the paired coefficient

$$
\beta_{\lambda\kappa}
=[\widetilde H_\lambda]p\widetilde H_\kappa\,
[\widetilde H_\kappa]\partial\widetilde H_\lambda.
$$

The outgoing complete kernel is

$$
Z_\kappa(\xi;q,u)
=\sum_{\lambda\searrow\kappa}\beta_{\lambda\kappa}R_\lambda,
\qquad
R_\lambda=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
\tag{1}
$$

Its sum over all bases of degree $d-1$ is the induced character trace:

$$
\sum_{\kappa\vdash d-1}Z_\kappa
=\operatorname{Tr}_{\Lambda_d}
(p\partial\mathsf R_\xi)
=Y_{d,1,(1)}.
\tag{2}
$$

The first obstruction is already visible at $\xi=0$. Since $\partial p=I+p\partial$, the [degree-two projector calculation](ward-macdonald-degree-two-resonance.md) gives

$$
Z_{(2)}(0;q,u)=2+\frac{1-qu}{q-u},
\qquad
Z_{(1,1)}(0;q,u)=2-\frac{1-qu}{q-u}.
\tag{3}
$$

Thus an outgoing sum at a fixed base need not be regular.

## Complete degree-three calculation

The necessary modified polynomials are

$$
\begin{aligned}
\widetilde H_{(2)}&=s_{(2)}+q s_{(1,1)},\\
\widetilde H_{(3)}&=s_{(3)}+(q+q^2)s_{(2,1)}+q^3s_{(1,1,1)},\\
\widetilde H_{(2,1)}&=s_{(3)}+(q+u)s_{(2,1)}+qu\,s_{(1,1,1)}.
\end{aligned}
$$

The other row and column formulas follow by exchanging $q,u$. Multiplication by $p_1$, followed by comparison of these coefficients, gives

$$
p\widetilde H_{(2)}
=\frac{1-u}{q^2-u}\widetilde H_{(3)}
+\frac{q^2-1}{q^2-u}\widetilde H_{(2,1)}.
$$

Ordinary Schur branching gives

$$
\partial\widetilde H_{(3)}
=(1+q+q^2)\widetilde H_{(2)},
$$

$$
\partial\widetilde H_{(2,1)}
=\frac{q-u^2}{q-u}\widetilde H_{(2)}
+\frac{q^2-u}{q-u}\widetilde H_{(1,1)}.
$$

Consequently,

$$
\boxed{
Z_{(2)}
=\frac{(1-u)(1+q+q^2)}{q^2-u}R_{(3)}
+\frac{(q^2-1)(q-u^2)}{(q^2-u)(q-u)}R_{(2,1)}.
}
\tag{4}
$$

The formula for $Z_{(1,1)}$ is obtained by exchanging $q,u$ and exchanging $(3)$ with $(1,1,1)$.

Fix generic $s\ne0,1$ and take $q\to u=s$. Then

$$
\boxed{
\begin{aligned}
\lim_{q\to s}(q-s)Z_{(2)}(\xi;q,s)
&=(1-s^2)R_{(2,1)}(\xi;s,s),\\
\lim_{q\to s}(q-s)Z_{(1,1)}(\xi;q,s)
&=-(1-s^2)R_{(2,1)}(\xi;s,s),
\end{aligned}
}
\tag{5}
$$

where

$$
R_{(2,1)}(\xi;s,s)
=\frac{(1-\xi)(1-s\xi)^2}
{(1-s^2\xi)(1-s^3\xi)^2}.
\tag{6}
$$

The residue is generically nonzero. In particular, the complete multiplier does not remove the fixed-base pole. Factoring out $R_\kappa$ also cannot remove it, since that scalar factor is generically finite and nonzero.

There is a useful distinction between the two apparent poles in (4). At $u=q^2$, the two upper partitions have the same cell-content multiset, so $R_{(3)}=R_{(2,1)}$ and their residues in (4) cancel. At $q=u$, it is the bases $(2)$ and $(1,1)$ that collide, so cancellation requires their sum in (2). This is the precise scope of grouping only the outgoing extensions.

## Repeated corner

Even a one-mark current can have arbitrarily high pole order in its content variable. This is separate from the order of a Jordan block in the parameter $q-u$.

For the staircase $\kappa=(D,D-1,\ldots,1)$ and $q=u=r$, its $D+1$ addable cells all have content $r^D$, while its $D$ removable cells all have content $r^{D-1}$. The [exact corner product](ward-physical-firstmark.md#corner-cancellation) therefore becomes

$$
P_\kappa(t)
=r^2
\frac{(1-tr^{D-2})^{D+1}(1-tr^{D+1})^D}
{(1-tr^D)^{D+1}(1-tr^{D-1})^D}.
\tag{7}
$$

At generic $r\ne0,\pm1$, the pole at $t=r^{-D}$ has order $D+1$. A local residue representation of an analytic content insertion can consequently involve derivatives through order $D$, despite there being only one mark. The existing contour-current method keeps this rational product intact; a finite-mark argument cannot assume bounded content-divided-difference order solely from its mark count.

## Exact row-tail source

For $0\le b\le d$, put

$$
Y_{d,b,(b)}
=\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_{h_{d-b}h_b}\mathsf R_\xi\bigr).
$$

On a power partition $\nu$, the induced character selects a collection of cycles of total size $b$. Hence

$$
\sum_{b=0}^d x^b
\chi^{h_{d-b}h_b}(\nu)
=\prod_{m\ge1}(1+x^m)^{m_m(\nu)}.
$$

If $\Psi_A p_m=A_m p_m$, this proves the exact all-order identity

$$
\boxed{
\sum_{d\ge0}\sum_{b=0}^d
h^d x^bY_{d,b,(b)}
=\operatorname{Tr}\bigl(\Psi_A\mathsf R_\xi\bigr),
\qquad A_m=h^m+(hx)^m.
}
\tag{8}
$$

Equivalently, with independent scalar activities $h,k$,

$$
\operatorname{Tr}\bigl(\Psi_{h^m+k^m}\mathsf R_\xi\bigr)
=\sum_{n,b\ge0}h^n k^bY_{n+b,b,(b)}.
\tag{9}
$$

Thus a complete double-scalar trace estimate with an appropriate coefficient bound gives the induced trace for every row tail at once. The identity preserves the full Ward multiplier and does not invoke separate Pieri paths.

For the irreducible two-row shape, Jacobi–Trudi reduces the transfer to two terms:

$$
\boxed{
X_{(d-b,b)}
=Y_{d,b,(b)}-Y_{d,b-1,(b-1)},
\qquad d\ge2b\ge2.
}
\tag{10}
$$

The relevant remaining input is a degreewise coefficient estimate for (8) or (9), with the induced dimension $\binom db$ retained and a universal exponential cost in $b$. Mere convergence at fixed thermal radius does not supply that estimate.

## Scope

The fixed-base calculation excludes one proposed local cancellation argument. It does not obstruct the complete induced trace, whose cross-base cancellation is explicit in (5). The row-tail identity supplies a direct connection to the double-scalar branch for the thin-tail sector left outside a bound of order $\exp(O(b\log b))$.
