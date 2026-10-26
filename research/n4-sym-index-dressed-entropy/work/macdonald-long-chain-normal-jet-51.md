# Long-chain normal jet and active-center boundary

Date: 2026-10-27. Batch 51, starting from `8488b1e`. The complete bath of a long even forward second-color chain has an exact normal-jet expansion whose dependence on the chain length is polynomial. Two even chains have the same property: their order-\(R\) bath coefficient has total length degree at most \(2R\). Thus large chain length does not create new meromorphic edge functions at fixed normal order.

This is an identity of the actual residual forms before their inherited periods are taken. It does not replace those periods by compact-torus constant terms. The companion [full-chain theorem](macdonald-full-chain-current-bound-51.md) supplies an actual uniform current bound when the chain contains all labels and no external center remains. The present calculation identifies the additional contact-current step needed for more than one remaining center.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The input is the exact [capture bath](macdonald-capture-bath-boundary-50.md), with the full source retained. No numerical calculation or old check is rerun.

## Endpoint identity

Write \(\tau=pt=-s\), \(s=e^\nu\), so \(h=1-e^{2\nu}\). Initially regard \(q\) as independent; the physical source substitution \(q=-e^\nu z\) will be made after the identity. Let

\[
w(v)=\frac{\theta(v;q)\theta(v^{-1};q)\theta(pv;q)\theta(p/v;q)}
{\theta(tv;q)\theta(t/v;q)\theta(\tau v;q)\theta(\tau/v;q)}.
\tag{1}
\]

A chain of length \(k\), with letters \(X,\tau X,\ldots,\tau^{k-1}X\), couples to an external letter \(Y\) through

\[
B_k(v)=\prod_{i=0}^{k-1}w(\tau^iv),\qquad v=X/Y.
\]

Theta inversion first gives

\[
w(v)=t^{-2}
\frac{\theta(v)^2}{\theta(\tau v)\theta(v/\tau)}
\frac{\theta(pv)}{\theta(pv/\tau)}
\frac{\theta(v/p)}{\theta(\tau v/p)}.
\tag{2}
\]

Telescoping every ratio, without a wall evaluation, yields

\[
\boxed{
B_k(v)=t^{-2k}
\frac{\theta(v)\theta(\tau^{k-1}v)}
{\theta(v/\tau)\theta(\tau^kv)}
\frac{\theta(p\tau^{k-1}v)}{\theta(pv/\tau)}
\frac{\theta(v/p)}{\theta(\tau^kv/p)}.
}
\tag{3}
\]

There are eight theta factors, independent of \(k\). For even \(k\), \(B_k(v)|_{\nu=0}=p^{2k}\). Equality is meromorphic in \(v,p,q\); no compactness or positivity is used.

## Polynomial dependence on one length

Let \(D_v=v\partial_v\), and define the meromorphic logarithmic derivatives

\[
U_r(v;q)=D_v^r\log[\theta(-v;q)\theta(-pv;q)],
\qquad
V_r(v;q)=D_v^r\log[\theta(v;q)\theta(v/p;q)],
\quad r\ge1.
\tag{4}
\]

The derivatives are single-valued meromorphic functions; a choice of logarithm is needed only to write a local primitive. For even \(k\), expanding (3) gives the exact formal identity

\[
\boxed{
\log\frac{B_k(v)}{p^{2k}}
=-2k\nu+
\sum_{r\ge1}\frac{\nu^r}{r!}
\left(
\big[(k-1)^r-(-1)^r\big]U_r(v;q)
-k^r V_r(v;q)
\right).
}
\tag{5}
\]

Indeed, the two negative-argument endpoint shifts in each ratio have exponents \(k-1\) and \(-1\); the positive-argument shifts have exponents \(k\) and \(0\). The scalar \(t^{-2k}/p^{2k}\) is \(e^{-2k\nu}\).

Consequently, for each fixed \(R\), both

\[
[\nu^R]\log(B_k/p^{2k})
\quad\text{and}\quad
[\nu^R](B_k/p^{2k})
\tag{6}
\]

are polynomials in \(k\) of degree at most \(R\), with coefficients drawn from a finite collection of products of (4). The logarithmic coefficient is divisible by \(k\). The bath coefficient has the same degree bound because every product contributing to total order \(R\) has sum of its factor degrees at most \(R\).

These statements remain true after \(q=-e^\nu z\) and after changing from \(\nu\) to \(h\). The source substitution adds \(q\partial_q\) derivatives of (4), but consumes normal order and introduces no chain length. The analytic coordinate change \(\nu=\tfrac12\log(1-h)\) has the same property. All source coefficients and normal derivatives remain present.

## Two long chains

For two chains of lengths \(k,l\), their complete mutual bath is

\[
B_{k,l}(v)=\prod_{j=0}^{l-1}B_k(\tau^{-j}v)
=\prod_{i=0}^{k-1}\prod_{j=0}^{l-1}w(\tau^{i-j}v).
\tag{7}
\]

Suppose both lengths are even. Its wall value is \(p^{2kl}\). Substitute
\(\tau^{-j}v=(-1)^j e^{-j\nu}v\) in (5). A contribution to order \(R\) has a length polynomial of degree at most \(r\) in \(k\), and a sum of the form

\[
\sum_{\substack{0\le j<l\\j\equiv\epsilon\pmod2}}j^a,
\qquad r+a\le R.
\tag{8}
\]

For even \(l\), (8) is a polynomial in \(l\) of degree at most \(a+1\), divisible by \(l\). This follows directly by writing \(j=2b\) or \(j=2b+1\) and using finite sums of powers. It proves

\[
\boxed{
\deg_{k,l}[h^R]\log(B_{k,l}/p^{2kl})\le R+1,
\qquad kl\text{ divides this polynomial},
\quad R\ge1.
}
\tag{9}
\]

The assertion includes the physical \(q=-sz\) dependence, by the same order accounting used after (6). Exponentiating gives

\[
\boxed{
\deg_{k,l}[h^R](B_{k,l}/p^{2kl})\le2R.
}
\tag{10}
\]

For a product of logarithmic terms of orders \(r_1,\ldots,r_b\), the degree is at most \(\sum_i(r_i+1)=R+b\le2R\). The functions of \(v,p,z\) needed in (9)--(10) depend on \(R\), not on the long lengths.

As a first-order example, put \(L(v;q)=D_v\log\theta(v;q)\), now evaluated at \(q=-z\). Equation (9) gives

\[
\boxed{
[h]\log(B_{k,l}/p^{2kl})
=kl\left[
1-\frac14\big(
L(pv)+L(-pv)-L(v/p)-L(-v/p)
\big)
\right].
}
\tag{11}
\]

The derivative of the nome does not add a term in (11), because the normalized zeroth-order bath is identically one for every \(q\).

## Active-center identity at the level of forms

Consider disjoint even forward chains with lengths \(k_1,\ldots,k_c\) and inherited centers \(x_1,\ldots,x_c\). Divide their mutual bath by its wall scalar:

\[
E(h;x)=\prod_{\alpha<\beta}
\frac{B_{k_\alpha,k_\beta}(x_\alpha/x_\beta)}
{p^{2k_\alpha k_\beta}}.
\tag{12}
\]

Every nonconstant factor in (12) begins at normal order one and involves two centers. Therefore a term of normal order \(R\) uses at most \(R\) nonconstant edge factors and at most \(2R\) active centers. Together with (10), it has total polynomial degree at most \(2R\) in the long lengths. This remains an exact signed expansion of the full meromorphic bath. For a bounded number of unpaired external letters, (3) gives the corresponding chain-to-letter factors with length degree at most their normal order.

This has a separate implication for the literal carrier before taking periods. For every even \(k\),

\[
\sum_{i=0}^{k-1}\tau^i
=\frac{1-e^{k\nu}}{1+e^\nu}=O(\nu),
\qquad
\sum_{i=0}^{k-1}\tau^{-i}=O(\nu).
\tag{13}
\]

Thus, on a disjoint collection of even chains, the original \(X_1=p_1p_{-1}\) is divisible by \(h^2\) as a Laurent polynomial in the remaining centers. The unchanged central binomial tail, whose smallest power of \(X_1/N^2\) is \(L=K-J\), is divisible by \(h^{2L}\). This divisibility can be factored out of any meromorphic period. By itself it does not give the pole order or coefficient norm of the remaining period.

## Current boundary

Equation (12) does not say that an inactive inherited center has period one. The residual cycles can contain the captured contact contributions produced during physical continuation; normal differentiation must retain them. Nor does the polynomial degree bound control the Laurent coefficient norm of the meromorphic functions (4), whose contact poles remain explicit.

To extend the companion full-chain theorem to several centers, one needs a joint estimate of those completed inherited contact currents, or a proved reduction of their normal jets to the oriented finite graphs already controlled by the separate fixed-deficit construction. A formal edge expansion alone does not establish that identification. In particular, the active-center count above is not asserted as a theorem about arbitrary current jets.

The proven content is the endpoint identity, the length-polynomial jet bounds, and the carrier divisibility before periods. They show that long internal chain length is not the source of new fixed-order edge complexity. The remaining issue is the physical period and its contact completion. No bound for arbitrary neutral forests or the complete positive-depth source current is claimed.

The source window is another substantive boundary. In the companion full-chain proof, a source contour \(|z|=e^{-\epsilon}\) has raw Euler-product cost \(\exp(O(N/\epsilon))\) and degree-\(D\) recovery cost \(e^{D\epsilon}\). Their balance is subquadratic when \(D=O(N^2)\), but reaches \(\exp(O(N^2))\) at \(D\asymp N^3\). Thus an enlarged band from a preceding Ward translation cannot be inserted into that proof with an unchanged conclusion. This is a limit of that estimate, not a lower bound for the actual enlarged-window current.
