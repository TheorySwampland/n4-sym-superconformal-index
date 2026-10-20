# Complete rank-two mixed source bound

The complete finite-rank-two Schur source satisfies a joint thermal and Hall-parameter coefficient bound at every source degree and every strict Hall radius. The proof contracts only the first-mode pairs in a thermal \(q\)-oscillator trace. The uncontracted words have a uniform coefficient bound, while the cycle centralizer pays for the contraction factorial. This closes the rank-two mixed-cycle gap left by [the small-radius theorem](ward-hall-rank-two-small-radius.md) and [the first-cycle theorem](ward-hall-rank-two-first-cycle.md). The new result awaits independent review; arbitrary finite rank remains open.

## Statement

For \(\eta\vdash r\), use the complete source

$$
\mathcal C_{2,\eta}(h,u)
=W_2(h,u)
\mathbb E_{2;h,u}
s_\eta\!\left[\frac{(u-1)ZZ^{-1}}{(1-h)^2}\right],
\qquad
W_2(h,u)=\frac1{(1-u)(1-u^2)(u^2h;h)_\infty}.
\tag{1}
$$

The expectation is the normalized finite Macdonald constant term. All alphabet operations are plethystic. Write

$$
\|F\|_{H,U}
=\sum_{i,j\ge0}|[h^iu^j]F|H^iU^j,
\qquad
\delta=1-H,\qquad
\mathcal Z(H)=(H;H)_\infty^{-1}.
$$

For every \(r\ge1\), every \(\eta\vdash r\), and \(0\le H,U<1\),

$$
\boxed{
\|\mathcal C_{2,\eta}\|_{H,U}
\le
\frac{9\,32^r}{(1-U)^3}
f^\eta\,\delta^{-r}\mathcal Z(H).
}
\tag{2}
$$

The exponential base \(32\) is independent of both radii. The norm includes all thermal coefficients, and the scalar bath in (1) has not been removed from the insertion.

## Exact oscillator trace

Let \(\mathcal F\) have basis \(|n\rangle\), \(n\ge0\), and define

$$
b|n\rangle=(1-h^n)|n-1\rangle,\qquad
c|n\rangle=|n+1\rangle,\qquad
b|0\rangle=0,\qquad
B=b+c.
$$

Then

$$
bc-hcb=1-h.
\tag{3}
$$

For real \(0<h<1\), a diagonal change of basis turns \(b,c\) into the mutually adjoint operators with coefficients \(\sqrt{1-h^n}\) and \(\sqrt{1-h^{n+1}}\). All diagonal traces used below are unchanged by this transformation.

Put \(x=z_1/z_2=z^2\), \(T=z+z^{-1}\), and

$$
M_s(h,u)=\mathbb E_{2;h,u}T^{2s}.
$$

The exact identities are

$$
\boxed{
W_2 M_s
=\frac1{(u^2;h)_\infty}
\operatorname{Tr}_{\mathcal F}(u^nB^{2s}),
\qquad
M_s=(1-u)\operatorname{Tr}_{\mathcal F}(u^nB^{2s}).
}
\tag{4}
$$

They follow from the native trace factorization in [the boundary-commutator note](ward-hall-native-boundary-commutator.md), with no continuation of the Macdonald parameters. Here is the rank-two reduction explicitly. In the orthonormal gap and bottom-row basis, the multiplication operator is \(M_{p_1}=b^*+bS\), the degree is \(n+2k\), and \(S\) raises the bottom coordinate \(k\). A path of length \(s\) from gap \(n\) to gap \(n'\) has exactly \((s-n'+n)/2\) downward gap steps. Thus all such paths have the same bottom increment. Their summed amplitude is the matrix entry of \(B^s\). Consequently the multiplication Gram diagonal is \((B^{2s})_{nn}\), independently of the bottom coordinate.

The ordinary bottom trace contributes \((1-u^2)^{-1}\). Multiplication by the exact native bath factor \((u^2h;h)_\infty^{-1}\) gives the first identity in (4). Dividing by \(W_2\) gives the second. The Laurent insertion is indeed \(T^{2s}\), since \(p_1(Z)p_1(Z^{-1})=T^2\). Linearity extends (4) to every even polynomial in \(T\).

Define the normalized thermal trace

$$
\tau_u(W)=(1-u)\operatorname{Tr}_{\mathcal F}(u^nW).
$$

For every balanced word \(W\) with \(j\) occurrences each of \(b,c\),

$$
\boxed{
\|\tau_u(W)\|_{H,U}
\le C(U)\,2^j,
\qquad
C(U)=\frac{1+U}{1-U}.
}
\tag{5}
$$

Indeed, its \(n\)th diagonal entry is either zero or a product of \(j\) factors \(1-h^d\) with nonnegative heights \(d\). Each factor has coefficient norm at most two. Sum \(U^n\), then bound the normalization \(1-u\) by \(1+U\). This estimate is independent of the heights reached by the word.

## Partial thermal contraction

Let \(W\) be balanced with \(s\ge1\) copies of each letter. Write \(W=c^v bV\), where the displayed \(b\) is its first annihilator. Thermal cyclicity gives

$$
\tau_u(cA)=u\tau_u(Ac),\qquad
\tau_u(Ab)=u\tau_u(bA).
\tag{6}
$$

Rotate the initial creators to obtain \(\tau_u(W)=u^v\tau_u(bVc^v)\). Commuting the leading \(b\) past the \(s\) creators in \(Vc^v\), using (3), gives an uncontracted term \(h^sVc^vb\) and \(s\) contracted terms. Their coefficients are \((1-h)h^j\), with \(0\le j<s\). The uncontracted term returns to the original thermal trace with an additional factor \(u\), by (6). Therefore

$$
\boxed{
\tau_u(W)
=\frac{1-h}{1-uh^s}
\sum_{\gamma=1}^{s}
u^v h^{j_\gamma}\tau_u(W_\gamma),
}
\tag{7}
$$

where every \(W_\gamma\) is balanced with \(s-1\) copies of each letter. The sum need not consist of distinct words. All displayed numerator weights are monomials with nonnegative coefficients.

Iterate (7) only \(a\) times, where \(0\le a\le s\). Every branch has the common denominator

$$
\prod_{j=s-a+1}^{s}(1-uh^j),
$$

the common factor \((1-h)^a\), and a residual balanced word with \(s-a\) copies of each letter. The number of branches, with multiplicity, is

$$
s(s-1)\cdots(s-a+1)=\frac{s!}{(s-a)!}.
\tag{8}
$$

Every additional numerator is a monomial whose coefficient norm is at most one at the radii under consideration.

The cancellation needed for each contracted pair is

$$
Q_j(h,u)=\frac{1-u}{1-uh^j},
\qquad
\frac{Q_j}{1-h}
=\frac1{1-h}-\frac{u[j]_h}{1-uh^j},
\qquad
[j]_h=\frac{1-h^j}{1-h}.
$$

For \(j\ge1\),

$$
\boxed{
\left\|\frac{Q_j}{1-h}\right\|_{H,U}
\le\delta^{-1}+\frac{U[j]_H}{1-UH^j}
\le2\delta^{-1}.
}
\tag{9}
$$

The final inequality uses \(1-UH^j\ge1-H^j\). In particular, the bound has no height-dependent factor.

Put \(A_1=(1-u)/(1-h)^2\). Multiplying the partial contraction by \(A_1^a\) leaves precisely one factor \(Q_j/(1-h)\) for each contracted pair. Equations (5), (8), and (9) give

$$
\|A_1^a\tau_u(W)\|_{H,U}
\le
C(U)\,2^s\frac{s!}{(s-a)!}\delta^{-a}.
$$

Only balanced words contribute to \(\tau_u(B^{2s})=M_s\), and there are \(\binom{2s}{s}\le4^s\) of them. Since \(s!/(s-a)!=a!\binom{s}{a}\le2^s a!\), this proves the mixed-moment lemma

$$
\boxed{
\|A_1^a M_s\|_{H,U}
\le C(U)\,16^s a!\,\delta^{-a},
\qquad 0\le a\le s.
}
\tag{10}
$$

The estimate permits arbitrarily many uncontracted pairs. This is the additional statement required for mixed cycles; it is stronger in scope than an estimate only at \(a=s\).

The complete bath has nonnegative coefficients and obeys

$$
\|W_2\|_{H,U}
\le A_2(U)\mathcal Z(H),
\qquad
A_2(U)=\frac1{(1-U)(1-U^2)}.
\tag{11}
$$

Thus (10) also holds with \(W_2\) on the left and \(A_2(U)\mathcal Z(H)\) on the right.

## Mixed cycle polynomial

Define \(P_m(T)=z^m+z^{-m}\). These polynomials satisfy

$$
P_0=2,\qquad P_1=T,\qquad
P_m=TP_{m-1}-P_{m-2}.
$$

The Laurent factor from a cycle of length \(m\) is

$$
L_m(x)=2+x^m+x^{-m}=P_m(T)^2.
\tag{12}
$$

For a polynomial \(P(T)=\sum_jp_jT^j\), set \(S(P)=\sum_j|p_j|4^j\). The recurrence, together with \(S(P_1)=4\) and \(S(P_2)=18\), gives

$$
S(P_m)\le5^m,\qquad m\ge1.
\tag{13}
$$

Indeed, the recurrence bounds \(S(P_m)\) by \(4S(P_{m-1})+S(P_{m-2})\), and \(4\cdot5^{m-1}+5^{m-2}\le5^m\).

Let a cycle type \(\nu\vdash r\) have \(a\) parts equal to one and \(t\) other parts, of total degree \(b\). Thus \(r=a+b\) and \(2t\le b\). Write

$$
\prod_{m\in\nu}L_m(x)
=T^{2a}\prod_{\substack{m\in\nu\\m\ge2}}P_m(T)^2
=\sum_{s\ge a}d_{\nu,s}T^{2s}.
$$

By (13),

$$
\sum_{s\ge a}|d_{\nu,s}|16^s
\le16^a25^b.
\tag{14}
$$

Use (10) on the \(a\) first-mode factors. Each remaining cycle factor has the direct bound

$$
\left\|\frac{1-u^m}{(1-h^m)^2}\right\|_{H,U}
\le2\delta^{-2}.
$$

Since \(a+2t\le r\), (10)--(14) imply

$$
\boxed{
\left\|
W_2\left(\prod_{m\in\nu}\frac{1-u^m}{(1-h^m)^2}\right)
\mathbb E_{2;h,u}\prod_{m\in\nu}L_m
\right\|_{H,U}
\le
A_2(U)C(U)\,
16^a25^b2^t a!\,
\delta^{-r}\mathcal Z(H).
}
\tag{15}
$$

No thermal zero \(1-h\) has been cancelled against a higher-mode denominator \(1-h^m\). The higher modes use their full two-pole budget, which their source degree can afford.

## Character sum

The Frobenius expansion of (1) is

$$
\mathcal C_{2,\eta}
=(-1)^r
\sum_{\nu\vdash r}\frac{\chi^{\eta'}(\nu)}{z_\nu}
W_2
\left(\prod_{m\in\nu}\frac{1-u^m}{(1-h^m)^2}\right)
\mathbb E_{2;h,u}\prod_{m\in\nu}L_m.
\tag{16}
$$

The centralizer contains \(a!\) for the \(a\) first-mode cycles. It cancels the factorial in (15). Using \(|\chi^{\eta'}(\nu)|\le f^\eta\), the remaining scalar sum is bounded by the coefficient of \(x^r\) in

$$
\begin{aligned}
G(x)
&=\sum_{a\ge0}(16x)^a
\prod_{m\ge2}
\sum_{n\ge0}\frac{[2(25x)^m]^n}{m^n n!}\\
&=\frac1{1-16x}
\exp\!\left(2\sum_{m\ge2}\frac{(25x)^m}{m}\right).
\end{aligned}
\tag{17}
$$

All coefficients of \(G\) are nonnegative. At \(x=1/32\),

$$
G(1/32)
=\frac{2048}{49}e^{-25/16}<9,
\qquad
[x^r]G(x)\le9\,32^r.
\tag{18}
$$

Finally,

$$
A_2(U)C(U)
=\frac{1+U}{(1-U)^2(1-U^2)}
=\frac1{(1-U)^3}.
$$

Equations (15)--(18) prove (2).

## Complete grand contribution

For \(0\le\rho<1\), the complete rank-two term, including the Ward factor, satisfies

$$
\boxed{
\left\|(\xi;u)_\infty\xi^2\mathcal C_{2,\eta}\right\|_{\rho,H,U}
\le
\frac{9\rho^2(-\rho;U)_\infty}{(1-U)^3}
32^r f^\eta\,\delta^{-r}\mathcal Z(H).
}
\tag{19}
$$

The result covers all mixed cycle types at rank two, every source degree, and every strict Hall radius. It uses the unrestricted partition pressure and does not preserve the smaller pressure of the earlier coarse source estimate. The oscillator reduction in (4) is specific to rank two; (2) and (19) do not establish a rank-uniform estimate or the full all-tail character theorem.
