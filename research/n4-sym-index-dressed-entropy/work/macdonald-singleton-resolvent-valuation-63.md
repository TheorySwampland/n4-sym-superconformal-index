# Singleton resolvent and exact nome valuation

Date: 2026-10-27. Batch 63, from the completed batch 62 assembly. The signed inverse admits an exact factorization into singleton strings separated by arbitrary larger reciprocal blocks. Nevertheless, its negative nome support cannot be reduced from order \(NB\) to order \(B\), even for an admissible bounded polynomial filter. An explicit coefficient at the extreme support survives the complete signed assembly. This is a support obstruction, not an obstruction to a quadratic coefficient-norm estimate.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill is used. The inputs are the [charged convolution](macdonald-charged-jet-convolution-62.md) and the [complete marked assembly](macdonald-marked-boundary-assembly-62.md). This note is a new algebraic derivation. It uses no numerical computation, old rerun, independent review, report edit, or commit.

The physical specialization is the terminating slice \(u=p^2\), with \(x=p t_{\mathrm{orig}}\) in the original source coordinates. The explicit physical coefficients below are at \(z^0\) on that slice. No claim about an independent-\(u\) coefficient is made.

## Exact singleton factorization

Use the connected labelled convolution of batch 62, with unit \(\varepsilon\). Let \(\varphi\) be the normalized reciprocal functional, and decompose it by rank as

\[
\varphi=\varepsilon+\sigma+L,
\qquad
\sigma_n=0\quad(n\ne1),
\qquad L_0=L_1=0.
\tag{1}
\]

Every convolution series below is finite on each fixed rank. Set

\[
A=(\varepsilon+\sigma)^{*-1}
=\sum_{n\ge0}(-1)^n\sigma^{*n}.
\tag{2}
\]

Associativity gives the two ordered factorizations

\[
\varphi
=(\varepsilon+\sigma)*(\varepsilon+A*L)
=(\varepsilon+L*A)*(\varepsilon+\sigma).
\tag{3}
\]

Consequently the complete inverse is

\[
\boxed{
\begin{aligned}
\varphi^{*-1}
&=\sum_{q\ge0}(-1)^q A*(L*A)^{*q}\\
&=\sum_{q\ge0}\sum_{n_0,\ldots,n_q\ge0}
(-1)^{q+n_0+\cdots+n_q}
\sigma^{*n_0}*L*\sigma^{*n_1}*\cdots*L*\sigma^{*n_q}.
\end{aligned}
}
\tag{4}
\]

This formula includes every singleton string before, between, and after arbitrary larger reciprocal blocks, including empty strings. It preserves the order of the blocks and the whole original insertion under the charged coproduct. It is an exact resolvent expression, but it does not assert cancellation between different singleton lengths: a fixed string rank fixes its length.

The algebra alone would permit cancellation against \(L\)-blocks. For example, an abstract choice \(L=\sum_{n\ge2}\sigma^{*n}\) gives \(\varphi=(\varepsilon-\sigma)^{*-1}\), whose inverse has no rank above one. The noncancellation result below uses the additional, actual fact that every reciprocal block kernel has only nonnegative nome degree.

## Extreme coefficient of one cross pair

Write the complete charged cross factor as

\[
\Psi(r;x,p)
=\frac{(1-r)^2(1-r/p)(1-pr)}
{(1-xr)(1-r/x)(1-xr/p)(1-pr/x)}
=\sum_{b\ge0}\psi_b(x,p)r^b.
\tag{5}
\]

Each \(\psi_b\) is a finite Laurent polynomial in \(p\), supported in \([-b,b]\). For \(b\ge1\), its unique most negative contribution comes from

\[
\frac{1-r/p}{1-xr/p}
=1+\sum_{b\ge1}(x-1)x^{b-1}p^{-b}r^b.
\tag{6}
\]

Every other factor must contribute its constant term to reach \(p^{-b}r^b\). Hence

\[
\boxed{[p^{-b}]\psi_b(x,p)=(x-1)x^{b-1},\qquad b\ge1.}
\tag{7}
\]

At the actual normal center \(x=-1\), this is \(2(-1)^b\). In particular, the extreme coefficient does not vanish there.

## A bounded physical filter with exact long support

Fix \(N\ge2\) and an integer \(B\ge1\), and use the original polynomial filter

\[
f_B(t)=\left(\frac{t}{N^2}\right)^B,
\qquad
F_B(U)=f_B(X_N),
\qquad
X_N=\left(\sum_iU_i\right)\left(\sum_jU_j^{-1}\right).
\tag{8}
\]

It satisfies \(\sup_{0\le t\le N^2}|f_B(t)|=1\) and \(\deg f_B=B\). It is the coefficient of \(z^0\) in the physical slice insertion \(f_B(X_N)\mathcal S^G\), since the original source has constant coefficient one. Thus no source replacement or omission is needed to isolate this coefficient.

For a composition with \(k\) blocks, every monomial of \(F_B\) has gauge bandwidth at most \(B\). The cut constraints of the charged jet give total edge degree at most \((k-1)B\). Equations (5)–(7), together with the positive nome expansion of every reciprocal block kernel, imply

\[
\operatorname{val}_p\mathscr A_{\boldsymbol n}[F_B]
\ge-(k-1)B,
\tag{9}
\]

where \(\mathscr A_{\boldsymbol n}\) denotes the corresponding summand in the batch 62 assembly before the external physical scalar. The one-boson functionals and the powers of \(x\) are independent of \(p\), so they cannot lower this valuation.

Only the all-singleton composition has \(k=N\). For its consecutive singleton order, write \(q_{ij}\ge0\) for the cross-edge indices and \(\alpha_j=\sum_{i\le j}\lambda_i\) for the cumulative charge of an input monomial \(U^\lambda\). The cut constraints are

\[
\sum_{i\le j<l}q_{il}=-\alpha_j\le B,
\qquad 1\le j<N.
\tag{10}
\]

Therefore

\[
\sum_{i<l}q_{il}
\le\sum_{i<l}(l-i)q_{il}
=-\sum_{j=1}^{N-1}\alpha_j
\le(N-1)B.
\tag{11}
\]

Equality throughout is necessary for nome degree \(-(N-1)B\). It forces \(\alpha_j=-B\) for every cut, hence the unique input monomial

\[
U_1^{-B}U_N^B,
\tag{12}
\]

whose coefficient in \(F_B\) is \(N^{-2B}\). It also forces every nonadjacent edge to vanish and every adjacent flow to equal \(B\):

\[
q_{j,j+1}=B\quad(1\le j<N),
\qquad q_{il}=0\quad(l-i>1).
\tag{13}
\]

Thus this extremum is realized by one monomial and one flow in the ordered-composition formula. The labelled formula gives the same result: each singleton ordering contributes equally for symmetric \(F_B\), and its \(N!\) multiplicity cancels the external \(1/N!\).

## Complete signed coefficient

For a singleton,

\[
\mathcal H_{1,x^{-1}}[1]=\frac1{1-x^{-1}},
\qquad
\mathcal K_1^+(p)=\frac{1-p}{1-p/x},
\qquad [p^0]\mathcal K_1^+=1.
\tag{14}
\]

The all-singleton assembly term has prefactor \((-1)^N x^{-N^2-N}\). Combining (7), (12)–(14) gives

\[
\begin{aligned}
[p^{-(N-1)B}]\mathcal I_N[F_B]
&=N^{-2B}(-1)^N x^{-N^2-N}
(1-x^{-1})^{-N}
\bigl((x-1)x^{B-1}\bigr)^{N-1}\\
&=\boxed{
N^{-2B}(-1)^N
\frac{x^{-N^2+(B-1)(N-1)}}{x-1}.
}
\end{aligned}
\tag{15}
\]

Every other composition has valuation strictly greater than \(-(N-1)B\) by (9), so it cannot cancel (15). Consequently

\[
\boxed{\operatorname{val}_p\mathcal I_N[F_B]=-(N-1)B.}
\tag{16}
\]

This is an identity of meromorphic germs in the original normal variable \(h\), with \(x=-\sqrt{1-h}\). Its leading coefficient (15) is regular and nonzero at \(h=0\), even though higher nome coefficients can have normal poles. For even \(N\),

\[
[h^0p^{-(N-1)B}]\mathcal I_N[F_B]
=\frac{(-1)^B}{2N^{2B}}.
\tag{17}
\]

## Original scalar applied once

Put \(M=-N^2+(B-1)(N-1)\). Apply the original full-rank scalar only after the complete assembly. For the full unitary source and current,

\[
\boxed{
\begin{aligned}
\operatorname{val}_p[z^0]\mathscr I_N^U[f_B]
&=N^2-(N-1)B,\\
[z^0p^{N^2-(N-1)B}]\mathscr I_N^U[f_B]
&=N^{-2B}\frac{x^M}{x-1}.
\end{aligned}
}
\tag{18}
\]

For the special-unitary current, use the single scalar

\[
\mathfrak c_N^{SU}
=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1},
\qquad s=-x.
\tag{19}
\]

Its leading coefficient is \((-1)^N x(x-1)p^{N^2-1}\). Therefore

\[
\boxed{
\begin{aligned}
\operatorname{val}_p[z^0]\mathscr I_N^{SU}[f_B]
&=N^2-1-(N-1)B,\\
[z^0p^{N^2-1-(N-1)B}]\mathscr I_N^{SU}[f_B]
&=N^{-2B}x^{M+1}.
\end{aligned}
}
\tag{20}
\]

For even \(N\), the \(h^0\) coefficients in (18) and (20) are respectively \((-1)^B/(2N^{2B})\) and \((-1)^B/N^{2B}\). Neither the entire slice source nor the single special-unitary quotient removes the long support.

## Consequence for a quadratic estimate

Equations (15)–(20) rule out a universal replacement of the \(O(kB)\) negative nome translation by \(O(B)\) through signed singleton cancellation. The failure occurs for an admissible bounded filter and the actual reciprocal block family, including the complete signed inverse. Formula (4) is still useful as an exact organization of arbitrary singleton strings, but cannot support that proposed reduction of the nome range.

These identities do not rule out a bound \(\exp(C_LN^2)\) for the requested quadratic nome window. When \(B\) is quadratic in \(N\), the exhibited extreme lies at cubic negative nome degree and is outside that window. Its coefficient also contains the small factor \(N^{-2B}\). For \(B\le LN^2\), the first \(O(N)\) normal Taylor coefficients of its remaining factor cost at most \(\exp(O_L(N\log(N+2)))\), since \(|M|=O_L(N^3)\). Thus the surviving tail is entirely compatible with a quadratic coefficient-norm bound obtained by quantitative flow weights or another estimate that keeps its actual coefficient size. No lower bound contradicting such a norm estimate is claimed.
