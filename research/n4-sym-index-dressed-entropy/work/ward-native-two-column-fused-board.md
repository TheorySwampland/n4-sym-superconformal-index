# Exact fused board for two complete columns

The complete Garbali–Gunna conic board on two active columns is a vacuum matrix element of four fused Hecke crossings. Each crossing of heights $k,l$ has an explicit expansion with $\min(k,l)+1$ terms. The construction retains the full color occupation space; neither self-column crossing is replaced by a scalar. Applying it separately to the two boards preserves the original weighted transpose, active cutoff, and common bath normalization.

This is an exact rational formula before the final content specialization. The grouped scalar has the prescribed content limit, but no entrywise limit or coefficient norm for the individual fused crossings is asserted. The derivation awaits independent review.

## Native crossing

Let $T_i$ be the native color Hecke generators, including the bosonic and fermionic equal-color sectors:

\[
(T_i-1)(T_i+u)=0,
\qquad
B_i(z)=\frac{(1-z)T_i+(1-u)z}{1-uz}.
\tag{1}
\]

Thus $B_i(u)=(T_i+u)/(1+u)$ is the two-strand trivial projector. Let $e_k^+$ be the full trivial idempotent on $k$ strands and $V_k=\operatorname{im}e_k^+$. Write

\[
P_{k,l}=e_k^+\otimes e_l^+.
\]

All identities below are identities in the Hecke algebra and hence apply to every finite supersymmetric color realization. The auxiliary vacuum is bosonic, so $|0^k\rangle\in V_k$.

For positive $k,l$, define the raw rectangular crossing

\[
\mathcal R_{k,l}(z)
=\prod_{a=k,k-1,\ldots,1}
\left[B_a(z u^{1-a})B_{a+1}(z u^{2-a})\cdots
B_{a+l-1}(z u^{l-a})\right],
\tag{2}
\]

where the displayed factors are multiplied from left to right. The corresponding fused crossing is

\[
\boxed{
\mathcal C_{k,l}(z)
=P_{k,l}\mathcal R_{k,l}(z)P_{l,k}
:V_l\otimes V_k\longrightarrow V_k\otimes V_l.
}
\tag{3}
\]

Repeated Yang–Baxter relations with $B_i(u)$ imply the range identity

\[
P_{k,l}\mathcal R_{k,l}(z)P_{l,k}
=\mathcal R_{k,l}(z)P_{l,k}.
\tag{4}
\]

This is the projector-transport property needed below. It does not claim $P_{k,l}\mathcal R_{k,l}=\mathcal R_{k,l}P_{l,k}$ for the same unprojected word. For example, the height $(1,2)$ case follows directly from

\[
B_1(z)B_2(zu)B_1(u)=B_2(u)B_1(zu)B_2(z).
\]

The general identity follows by transporting the product of elementary projectors defining each full Hecke symmetrizer through the rectangle.

Suppose $1\le k\le l$. For $0\le p\le k$, let

\[
\begin{aligned}
\Sigma_{k,l;p}={}&P_{k,l}
(T_kT_{k+1}\cdots T_{l+p-1})
(T_{k-1}T_k\cdots T_{l+p-2})\cdots\\
&\hspace{24mm}\cdots(T_{k-p+1}T_{k-p+2}\cdots T_l)P_{l,k}.
\end{aligned}
\tag{5}
\]

There are $p$ parenthesized factors. At $p=0$, this means $\Sigma_{k,l;0}=P_{k,l}P_{l,k}$. With Gaussian binomial coefficients of base $u$,

\[
\boxed{
\begin{aligned}
\mathcal C_{k,l}(z)&=\sum_{p=0}^k c_{k,l;p}(z)\Sigma_{k,l;p},\\
c_{k,l;p}(z)&=
\frac{
z^{k-p}u^{-p(k-p)}(u;u)_{k-p}
{k\brack p}_u{l\brack k-p}_u
(z u^{1-p};u)_p
}{(z u^{l+1-k};u)_k}.
\end{aligned}
}
\tag{6}
\]

This is the native normalization of [Crampé–Poulain d’Andecy, Lemma 4.2, equations (18)–(22)](https://arxiv.org/html/2004.05035). To check the conversion, denote their Hecke parameter by $Q$ and put

\[
Q=u^{-1/2},\qquad \sigma_i=QT_i,\qquad
B_i(z)=\frac{\check R_i^{\mathrm{std}}(z^{-1})}
{Q(1-uz)/(1-z)}.
\tag{7}
\]

The scalar normalizing the $kl$ elementary crossings telescopes:

\[
\prod_{a=1}^k\prod_{b=1}^l
Q\frac{1-z u^{b-a+1}}{1-z u^{b-a}}
=Q^{kl}\frac{(z u^{l+1-k};u)_k}{(z u^{1-k};u)_k}.
\tag{8}
\]

Inserting the paper's coefficients, replacing $\sigma_i$ by $QT_i$, and converting symmetric $Q$-binomials to Gaussian $u$-binomials gives (6). All square roots cancel. In particular, $k=l=1$ gives exactly (1). The fully trivial sector of (6) has eigenvalue $1$.

For $k>l$, the Dynkin reflection $\iota(T_i)=T_{k+l-i}$ gives

\[
\boxed{
\mathcal C_{k,l}(z)
=\iota\!\left(\mathcal C_{l,k}(z u^{l-k})\right).
}
\tag{9}
\]

Indeed, reflection of (2) for $(l,k)$ gives the same rectangular word after commuting disjoint crossings. Thus every mixed-height crossing requires only $\min(k,l)+1$ terms. Formula (8) reduces the number of displayed scalar denominator factors from $kl$ to $k$ when $k\le l$; it supplies no coefficient estimate at singular specializations.

## Column order and boundary projector

Let the two active columns have heights $k,l$ and independent top contents $A,B$. Order each column from top to bottom:

\[
x_A=(A,A/u,\ldots,A u^{1-k}),\qquad
x_B=(B,B/u,\ldots,B u^{1-l}),\qquad y=hx.
\tag{10}
\]

This order is convenient for (2). It is the reverse of the bottom-first input convention in [joint column fusion](ward-native-joint-column-fusion.md). Here the **output** exchange relation from [Garbali–Gunna, equation (4.25), with its colored extension](https://arxiv.org/html/2312.06138v2) has adjacent ratio $y_i/y_{i+1}=u$:

\[
W_r(x;y)=B_i(u)W_r(x;s_i y).
\tag{11}
\]

At independent $A,B$ the relation is regular over $\mathbb C(h,u,A,B)$, including all internal column ratios. It follows that $T_iW_r=W_r$ inside each column, hence

\[
P_{k,l}W_r=W_r.
\tag{12}
\]

The diagonal color activity $\mathcal D$ commutes with $P_{k,l}$ because the Hecke generators preserve color multiplicity. Cyclicity therefore yields

\[
\operatorname{Tr}(\mathcal D W_r)
=\operatorname{Tr}(\mathcal D P_{k,l}W_rP_{k,l}).
\tag{13}
\]

The two external auxiliary vacua already lie in the corresponding trivial spaces. Thus (13) is the vacuum contraction of the full square with all four external column bundles projected.

## Four-crossing board

Use the input bundle order $(y_A,y_B,x_A,x_B)$ and the output order $(x_A,x_B,y_A,y_B)$. The entire projected square is

\[
\boxed{
\begin{aligned}
\mathcal Z_{k,l}(A,B;h)
={}&\left(I_k\otimes\mathcal C_{l,k}\!\left(\frac{B}{hA}\right)\otimes I_l\right)\\
&\times\left(\mathcal C_{k,k}(h^{-1})\otimes
\mathcal C_{l,l}(h^{-1})\right)\\
&\times\left(I_k\otimes\mathcal C_{k,l}\!\left(\frac{A}{hB}\right)\otimes I_l\right).
\end{aligned}
}
\tag{14}
\]

Here $I_j$ is the identity on $V_j$. Acting from right to left, the first factor crossed is $x_A$ with $y_B$; the middle factors cross $x_A$ with $y_A$ and $x_B$ with $y_B$; the last crosses $x_B$ with $y_A$.

To verify (14), divide the square into its four rectangular sets of vertices. A height $(k,l)$ rectangle has local ratios $z u^{b-a}$ and the word (2), equivalently

\[
\prod_{b=1}^l
\left[B_{k+b-1}(z u^{b-k})\cdots B_b(z u^{b-1})\right].
\tag{15}
\]

The two words differ only by commuting disjoint elementary crossings. Grouping the four rectangles gives the raw version of (14). Starting with the external input projectors, (4) allows insertion of the intermediate projectors after each rectangle. This gives (14) on the full fused tensor space, including every bosonic and fermionic allocation.

The complete two-column color operator is the partial matrix element

\[
\boxed{
\mathcal W_{k,l}(A,B;h)
=\bigl(\langle0^k|\otimes\langle0^l|\otimes I_k\otimes I_l\bigr)
\mathcal Z_{k,l}(A,B;h)
\bigl(|0^k\rangle\otimes|0^l\rangle\otimes I_k\otimes I_l\bigr).
}
\tag{16}
\]

It acts from the incoming color bundles $(x_A,x_B)$ to the outgoing color bundles $(y_A,y_B)$. Therefore the complete conic scalar is

\[
\boxed{
T_{k+l}(x;\mathcal A)
=\operatorname{Tr}_{V_k\otimes V_l}
\left((D_{\mathcal A}^{\otimes k}\otimes D_{\mathcal A}^{\otimes l})
\mathcal W_{k,l}(A,B;h)\right).
}
\tag{17}
\]

Both self-column factors $\mathcal C_{k,k}(h^{-1})$ and $\mathcal C_{l,l}(h^{-1})$ remain in (14). A scalar formula in a particular distinct-color sector has not been extended to other occupations.

For active columns $c<d$ whose first active rows are $a,b$, respectively, the final values are

\[
A=h^{c-1}u^{1-a},\qquad B=h^{d-1}u^{1-b}.
\tag{18}
\]

The complete rational scalar (17) is simplified at independent column bases before (18). The equality of row-first and column-first evaluation on the commutative shuffle algebra, proved in joint column fusion, identifies this with the prescribed conic content evaluation. It does not authorize entrywise substitution in (6), (14), or (16).

## Paired normalization

Let $S=\lambda/\nu$ be the two-column skew diagram, $r=|S|$, and retain the notation of [the complete paired conic formula](ward-native-conic-cutoff-pairing.md):

\[
\gamma=\frac{u-h}{(1-h)(1-u)},\qquad
\mathsf W_\lambda=c_\lambda c'_\lambda h^{-2n(\lambda')},\qquad
F_{N,S}(x)=\prod_{s\in S}\frac{1-u^Nx_s}{1-hu^{N-1}x_s}.
\]

For source alphabets $\mathcal A,\mathcal B$, apply (14)–(17) to their two separate color realizations. The endpoint's contribution remains exactly

\[
\boxed{
q^{|\nu|}R_{N,\nu}\,
\gamma^{2r}\frac{\mathsf W_\lambda}{\mathsf W_\nu}d_{\lambda/\nu}^{\,2}
\operatorname{ev}^{\mathrm{col}}_S
\left[
F_{N,S}(x)
\operatorname{Tr}(\mathcal D_{\mathcal A}\mathcal W_{k,l}^{\mathcal A})
\operatorname{Tr}(\mathcal D_{\mathcal B}\mathcal W_{k,l}^{\mathcal B})
\right].
}
\tag{19}
\]

The product of traces in (19) can be written as a tensor-product trace. It is not replaced by the trace of a product on one color space. The hook metric is still the Fock-space weighted transpose, the active cutoff occurs once, and the bath factor $q^{|\nu|}R_{N,\nu}$ occurs once.

In the canonical distinct-color creation specialization, the corresponding equality is the normalization in [the two-column thermal packet, equation (4)](ward-native-two-column-thermal-packet.md). Thus the actual normalized coefficient is still $C_{\lambda\nu}\Psi_{\lambda\nu}$; no extra change of canonical path or division by a self-column scalar is present here. That note supplies a coefficient bound for the completed scalar by grouping inversion intervals. Equations (14)–(19) identify its complete fused-board realization but do not supply an independent norm bound for its individual operator factors.

## Verification

Exact rational matrix checks at $u=2/5$ and generic rational spectral values verified (4) for heights $(1,1),(1,2),(2,1),(2,2)$ and (6) in the three cases with $k\le l$. A separate check of the complete height $(2,1)$ board verified (14) on all $64$ two-color states of its six strands, with every external projector retained. These finite checks support the normalization and ordering; the arbitrary-height statements follow from the Hecke identity, Yang–Baxter transport, and the rectangular decomposition above.
