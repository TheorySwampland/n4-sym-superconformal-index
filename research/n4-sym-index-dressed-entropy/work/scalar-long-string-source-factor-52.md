# Invertible source factor for long strings

Date: 2026-10-27. Batch 52. On every actual open-string configuration, the complete source involving strings longer than \(L\) factors off exactly. Both this factor and its inverse have weighted coefficient norm at most \(\exp[O_\beta(N^2/(L+1))]\) at fixed strict transverse radii, including the physical boundary radii up to their original \(O(N^{-2})\) changes. Without transverse weights, their coefficient mass through transverse degree \(K\le C_0N^2\) is at most \(\exp[O_{C_0}(N^2/(L+1)^{1/3})+O(N)]\).

The proof telescopes both orientations of each interaction before taking a coefficient norm. It gives an invertible convolution operator on the complete family of marked gauge currents. It does not give an invertible operator on the physical zero-mark projection alone. That projection, and the signed sum over string partitions, remain necessary steps for a scalar capture theorem.

## Exact source on a string configuration

Use the actual string terms in [the scalar continuation formula](scalar-chain-continuation.md), with lengths \(\ell_1,\ldots,\ell_k\) satisfying \(\sum_a\ell_a=N\), centers \(z_a\), and member variables
\[
\mathcal O_{\boldsymbol\ell}
=\bigcup_{a=1}^k\{z_a,xz_a,\ldots,x^{\ell_a-1}z_a\}.
\tag{1}
\]
The complete physical residual letter is
\[
g=(1-x)h,
\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad q=xuv/p.
\tag{2}
\]
Write
\[
S_A(x)=1+x+\cdots+x^{A-1},
\qquad
P^+=\sum_a z_aS_{\ell_a}(x),
\qquad
P^-=\sum_a z_a^{-1}S_{\ell_a}(x^{-1}).
\tag{3}
\]
The full SU source on this configuration is the signed series
\[
\mathcal A_{\boldsymbol\ell}
=\operatorname{PE}\!\left[h(1-x)(P^+P^--1)\right].
\tag{4}
\]
Every Adams operation in (4) substitutes the same powers into \(x,u,v,p,q,z_a\). Thus (4) retains all modes of the physical source, rather than only its first letter.

Fix an integer \(L\ge1\). Let \(\mathcal L=\{a:\ell_a>L\}\) be the long-string set, \(k_L=|\mathcal L|\), and let \(\mathcal S\) be its complement. Define \(P_{\mathcal L}^\pm\) and \(P_{\mathcal S}^\pm\) by restricting the sums in (3). Keep the short source with its SU subtraction:
\[
\mathcal A_{\mathcal S}
=\operatorname{PE}\!\left[h(1-x)
(P_{\mathcal S}^+P_{\mathcal S}^--1)\right].
\tag{5}
\]
When \(\mathcal S\) is empty, (5) means the retained scalar factor \(\operatorname{PE}[-g]\); it is not replaced by one.

The incident character is
\[
\begin{aligned}
\Delta_{\mathcal L}(x,z)
&=(1-x)\left[P^+P^--P_{\mathcal S}^+P_{\mathcal S}^-\right]\\
&=\sum_{\substack{a,b\\a\in\mathcal L\ \mathrm{or}\ b\in\mathcal L}}
\frac{z_a}{z_b}(1-x)S_{\ell_a}(x)S_{\ell_b}(x^{-1}).
\end{aligned}
\tag{6}
\]
Both long–short orientations and every long–long ordered pair occur exactly once. Consequently
\[
\boxed{
\mathcal A_{\boldsymbol\ell}
=\mathcal A_{\mathcal S}\mathcal E_{\mathcal L},
\qquad
\mathcal E_{\mathcal L}=\operatorname{PE}[h\Delta_{\mathcal L}],
\qquad
\mathcal E_{\mathcal L}^{-1}=\operatorname{PE}[-h\Delta_{\mathcal L}].
}
\tag{7}
\]
These are exact identities of series in positive transverse degree with Laurent-polynomial scalar and gauge coefficients. Their transverse constant term is one. No part of the scalar Cauchy determinant or its signed partition coefficient has been changed.

## Both orientations telescope

For positive integers \(A,B\), put
\[
D_{A,B}(x)=(1-x)S_A(x)S_B(x^{-1}).
\]
If \(A\ge B\), then
\[
D_{A,B}(x)=\sum_{j=0}^{B-1}(x^{-j}-x^{A-j}).
\]
If \(A<B\), use \(1-x=-x(1-x^{-1})\) to obtain
\[
D_{A,B}(x)=\sum_{i=0}^{A-1}(x^{i+1-B}-x^{i+1}).
\]
In either case the positive and negative coefficient supports are disjoint. Hence
\[
\boxed{\qquad \|D_{A,B}\|_{\ell^1}=2\min(A,B).\qquad}
\tag{8}
\]
The reduction therefore applies when the long string is in either slot. Multiplying a long string's endpoint sum by the entire opposite string without choosing the longer slot would give an unnecessary overcount.

For reference, a simultaneous endpoint identity is
\[
\begin{gathered}
E_{\mathcal L}^+=(1-x)P_{\mathcal L}^+
=\sum_{a\in\mathcal L}z_a(1-x^{\ell_a}),\\
E_{\mathcal L}^-=(1-x^{-1})P_{\mathcal L}^-
=\sum_{a\in\mathcal L}z_a^{-1}(1-x^{-\ell_a}),\\
\Delta_{\mathcal L}
=E_{\mathcal L}^+P^--xP_{\mathcal S}^+E_{\mathcal L}^-.
\end{gathered}
\tag{9}
\]
The second term supplies the reversed long–short orientation. The long–long part is already in the first term and is not counted again.

Define the effective coefficient count
\[
Q_{\mathcal L}
=2\sum_{\substack{a,b\\a\in\mathcal L\ \mathrm{or}\ b\in\mathcal L}}
\min(\ell_a,\ell_b).
\tag{10}
\]
Taking norms only after (8) gives
\[
\boxed{
\|\Delta_{\mathcal L}\|_{\ell^1(x,z)}\le Q_{\mathcal L}
\le4Nk_L\le\frac{4N^2}{L+1}.
}
\tag{11}
\]
Indeed \(\sum_b\min(\ell_a,\ell_b)\le\sum_b\ell_b=N\), and the union of incident ordered pairs is bounded by the sums over its two long slots. This estimate depends on the number of long strings, not their total number of members. One string may contain almost all \(N\) members without invalidating it.

## Coefficient norm at the original scalar scale

After imposing \(q=xuv/p\), write a generic coefficient as
\(x^a u^b v^c p^d z^\nu\), and use its nonnegative transverse grading
\[
H=b+c+d.
\]
Every monomial of \(h\) has \(H\ge1\). At each fixed \(H\), the factors in (7) have finite Laurent support. Their individual scalar exponents may be negative; these factors are not being reinterpreted as separate physical index series.

For \(R>0\) and \(0<t<1\), define the full coefficient Wiener norm
\[
\|F\|_{R,t}
=\sum_{a,b,c,d,\nu}
|[x^au^bv^cp^dz^\nu]F|\,R^a t^{b+c+d}.
\tag{12}
\]
The gauge centers have unit coefficient weights. Equal monomials are grouped in the original four-charge variables before taking the norm. Substitution of the relation for \(q\) can only decrease an upper bound formed before that grouping.

The unsigned letter majorant of \(h\), evaluated at \(u=v=p=q=t\), is
\[
\overline h(t)=\frac{4t+2t^2}{(1-t)^2}
=\sum_{j\ge1}(6j-2)t^j.
\tag{13}
\]
It is used only to bound the coefficient norm of the exact factors (7). Reversing the sign in their plethystic exponent does not change this majorant.

Suppose
\[
|\log R|\le\frac{\kappa}{N^2},
\qquad
\sigma_N=\frac{\kappa(N+1)}{N^2}.
\tag{14}
\]
Every scalar exponent in \(D_{A,B}\) has absolute value at most \(N\). A monomial of \(h\) of transverse degree \(j\) acquires scalar degree at most \(j\) from its \(q\)-powers. Its product with an endpoint mode therefore has absolute scalar exponent at most \(N+j\le(N+1)j\). Thus the radial weight is absorbed by replacing \(t\) with \(te^{\sigma_N}\), including after every Adams operation.

For \(Q=Q_{\mathcal L}\), define
\[
\mathcal Z_Q(t)
=\prod_{j\ge1}(1-t^j)^{-Q(6j-2)},
\qquad
G(t)=\log\mathcal Z_1(t)
=\sum_{m\ge1}\frac{4t^m+2t^{2m}}{m(1-t^m)^2}.
\tag{15}
\]
Expanding positive letters as symmetric factors and negative letters as exterior factors, then majorizing each exterior factor by the corresponding bosonic factor, proves
\[
\boxed{
\|\mathcal E_{\mathcal L}\|_{R,t},\quad
\|\mathcal E_{\mathcal L}^{-1}\|_{R,t}
\le\mathcal Z_Q(te^{\sigma_N})
=\exp[QG(te^{\sigma_N})],
\qquad te^{\sigma_N}<1.
}
\tag{16}
\]
This is a norm of the complete coefficient arrays, not a pointwise bound followed by a coefficient root.

At a fixed strict transverse decay, \(t\le e^{-\eta}\) with \(\eta>0\), (16) gives for large \(N\)
\[
\boxed{
\log\|\mathcal E_{\mathcal L}^{\pm1}\|_{R,t}
\le C_\eta Q
\le\frac{4C_\eta N^2}{L+1}.
}
\tag{17}
\]
The actual benchmark transverse radii \(|u|,|v|,|p|,|q|\) are all bounded by \(e^{-\beta+O(N^{-2})}\), so they obey this estimate with a fixed \(\eta<\beta\). The scalar condition (14) includes the original regulator \(\delta_N=\beta/N^2\) and its corresponding exterior comparison radius. No rank-independent exterior scalar annulus is assumed.

## Unweighted transverse prefix

Let \(\|F\|_{R,\le K}\) denote (12) with \(t^H\) omitted and only \(0\le H\le K\) retained. The same radial comparison gives
\[
\|\mathcal E_{\mathcal L}^{\pm1}\|_{R,\le K}
\le e^{\sigma_NK}
\sum_{j=0}^K[t^j]\mathcal Z_Q(t).
\tag{18}
\]
For \(0<\eta\le1\),
\[
G(e^{-\eta})
\le6\sum_{m\ge1}\frac{e^{-m\eta}}{m(1-e^{-m\eta})^2}
\le\frac{6\zeta(3)}{\eta^2},
\tag{19}
\]
using \(e^{-s}/(1-e^{-s})^2=1/[4\sinh^2(s/2)]\le s^{-2}\). Therefore
\[
\log\|\mathcal E_{\mathcal L}^{\pm1}\|_{R,\le K}
\le\sigma_NK+\eta K+\frac{6\zeta(3)Q}{\eta^2}.
\]
Optimizing over \(\eta\le1\) gives an absolute constant \(C\) such that
\[
\boxed{
\log\|\mathcal E_{\mathcal L}^{\pm1}\|_{R,\le K}
\le\sigma_NK+C\left[Q+Q^{1/3}(K+1)^{2/3}\right].
}
\tag{20}
\]
When \(Q=0\), both factors are exactly one. If \(K\le C_0N^2\), (11) gives the uniform consequence
\[
\boxed{
\log\|\mathcal E_{\mathcal L}^{\pm1}\|_{R,\le C_0N^2}
\le C_{C_0}\frac{N^2}{(L+1)^{1/3}}+O_{\kappa,C_0}(N).
}
\tag{21}
\]
The two limits relevant to this estimate are rank first and then \(L\to\infty\). Uniformity also permits an admissible growing cutoff. The original scalar radial displacement contributes only the displayed linear-rank term.

## An invertible operator on the marked current

The estimates can be applied as convolution inequalities without losing the physical source. On the full coefficient space, multiplication by \(\mathcal E_{\mathcal L}\) has inverse multiplication by \(\mathcal E_{\mathcal L}^{-1}\). Submultiplicativity of (12), or of its transverse truncation, gives
\[
\|\mathcal E_{\mathcal L}^{-1}\|^{-1}\|F\|
\le\|\mathcal E_{\mathcal L}F\|
\le\|\mathcal E_{\mathcal L}\|\,\|F\|
\tag{22}
\]
whenever the indicated norms are finite. The truncated identity is taken in the quotient by transverse degree greater than \(K\), where both factors remain inverse units. Young's convolution inequality gives the same operator bounds on the corresponding weighted \(\ell^2\) coefficient spaces, using the \(\ell^1\) factor norms in (16) or (20).

This has an exact interpretation after gauge integration, provided every gauge mark is retained. For one fixed string partition let \(\mathscr K_{\boldsymbol\ell}(x,z)\) denote its complete scalar determinant and scalar normalization. Define the marked current family
\[
\mathcal J_F(\nu)
=\operatorname{CT}_z
\left[z^\nu\mathscr K_{\boldsymbol\ell}(x,z)F(x,u,v,p;z)\right].
\tag{23}
\]
Write the exact long factor as
\[
\mathcal E_{\mathcal L}
=\sum_{a,\beta,\rho} e_{a,\beta,\rho}
x^a u^{\beta_1}v^{\beta_2}p^{\beta_3}z^\rho.
\]
Then linearity of the constant term gives
\[
\boxed{
\mathcal J_{\mathcal E_{\mathcal L}F}(\nu)
=\sum_{a,\beta,\rho}e_{a,\beta,\rho}
x^a u^{\beta_1}v^{\beta_2}p^{\beta_3}
\mathcal J_F(\nu+\rho).
}
\tag{24}
\]
Replacing \(\mathcal E_{\mathcal L}\) by its inverse gives the inverse convolution on the full marked family. Thus (17) and (21) are actual low-cost operator bounds on that family, whenever equipped with the full weighted coefficient norms. The bounds are uniform over partitions at the same length cutoff. They also hold on a direct sum retaining the partition label.

The physical current keeps only \(\nu=0\), followed by the prescribed signed sum over partitions. This projection is not invariant under (24). The obstruction occurs in the actual source already at first transverse degree: the coefficient of \(u\) in \(\mathcal E_{\mathcal L}\) is \(\Delta_{\mathcal L}\), which contains the nonzero marks \(z_a/z_b\) of every distinct incident pair. Both orientations are present. Therefore the physical zero-mark current depends on nonzero-mark short-source currents; an inverse formula using only its zero-mark value does not follow from (7).

Likewise the factor depends on the string partition, so it is not a common scalar multiplier that can be pulled through the signed partition sum. The full marked-space comparison (22) cannot be converted into a lower bound on that projected sum by taking absolute values before the projection.

## Scope for scalar capture

The endpoint factor has low coefficient cost, not bounded scalar support. For an actual one-string configuration of length \(N\), specialize only for illustration to \(u=v=q=0\). Then
\[
\Delta_{\mathcal L}
=\sum_{j=0}^{N-1}(x^{-j}-x^{N-j}),
\qquad
\mathcal E_{\mathcal L}
=\prod_{j=0}^{N-1}
\frac{(x^{-j}p;p)_\infty}{(x^{N-j}p;p)_\infty}.
\tag{25}
\]
The coefficient of \(x^{NK}p^K\) is one, uniquely supplied by \((1-x^Np)^{-1}\). This is a term of the exact factor in (7), and is compatible with (20). It shows why invertibility with subquadratic coefficient cost cannot be substituted for a scalar-support cutoff. It is not promoted to a positive contribution to the full index.

The useful conclusion is stronger than a formal mode count: the complete long-string source and its inverse have controlled coefficient norms, with cost tending to zero at the quadratic pressure scale as \(L\to\infty\). Equations (7) and (24) retain the full signed source and both orientations. A capture theorem still needs control of the projected marked family and its signed partition assembly. The endpoint estimate supplies the source-factor bound for that problem; it does not identify the norm of one physical projection with the norm before projection.
