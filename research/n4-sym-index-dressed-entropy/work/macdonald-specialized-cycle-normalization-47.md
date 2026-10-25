# Specialized source-cycle normalization

Date: 2026-10-25. Batch 47, starting from `6ef4c95`. The entire physical index can be specialized to \(u=p^2\) in its original integration chamber before any source residue is taken. Its resulting theta determinant gives an exact isolated cycle-residue calculation. That cycle has the previously proposed long-cycle normalization. Identification of this contribution with the entire actual source residue remains conditional on completing the transported spectator contact.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. This note proves the scalar normalization and cycle evaluation used by the [companion specialized-current route](macdonald-direct-specialized-source-reduction-47.md). It does not use removability of the old mixed divisor to commute a limiting integrand with a transported period. The companion records why a proposed positive-color exclusion does not complete the actual contour argument. No numerical computation is used.

## Physical specialization

Write \(\theta(x)=\theta(x;q)\), \(Q=(q;q)_\infty\), and impose physical balance with

\[
u=p^2,\qquad z=\frac{q}{pt}.
\tag{1}
\]

There is a genuine physical chamber

\[
0<|p|,|t|<1,\qquad 0<|q|<|pt|,
\tag{2}
\]

in which all three scalar fugacities have modulus below one. The original unitary torus is valid there, and specialization does not cross any gauge pole. Elliptic reflection and the two-step first-nome shift give, for each unordered pair with ratio \(v\),

\[
\prod_{x\in\{v,v^{-1}\}}
\frac{\Gamma_e(tx;p,q)\Gamma_e(p^2x;p,q)
\Gamma_e(qx/(pt);p,q)}{\Gamma_e(x;p,q)}
=
\prod_{x\in\{v,v^{-1}\}}
\frac{\theta(x)\theta(px)}{\theta(tx)\theta(ptx)}.
\tag{3}
\]

The complete diagonal normalization becomes

\[
c=\frac{Q^2\theta(p)}{\theta(t)\theta(pt)}.
\tag{4}
\]

Indeed \(\Gamma_e(p;p,q)=(q;q)_\infty/(p;p)_\infty\), and \(\Gamma_e(p^2)=\theta(p)\Gamma_e(p)\). Thus, for every finite symmetric Laurent insertion \(F\),

\[
\mathcal I_N^U[F]\big|_{u=p^2}
=\frac{c^N}{N!}\operatorname{CT}_{\rm phys}
F(Z)D_N(Z)H_N(Z),
\tag{5}
\]

where

\[
D_N=\prod_{i\ne j}\frac{\theta(Z_i/Z_j)}{\theta(tZ_i/Z_j)},
\qquad
H_N=\prod_{i\ne j}\frac{\theta(pZ_i/Z_j)}{\theta(ptZ_i/Z_j)}.
\tag{6}
\]

Equation (5) first holds as an equality of ordinary convergent physical integrals on (2). Its meromorphic continuation is therefore the actual specialized current, including every contact transported from that chamber.

## Determinant and cycle distribution

Choose an auxiliary generic \(\alpha\) and put

\[
K_\alpha(v)=\frac{\theta(\alpha tv)}{\theta(\alpha)\theta(tv)}.
\]

The Frobenius determinant identity gives

\[
D_N=
\frac{\theta(t)^N\theta(\alpha)}
{t^{N(N-1)/2}\theta(\alpha t^N)}
\det_{i,j}K_\alpha(Z_i/Z_j).
\tag{7}
\]

The identity in this normalization follows directly from [Rosengren–Schlosser, Corollary 4.7](https://www.mat.univie.ac.at/~schlosse/pdf/determinants-new.pdf), with their \(a_j=t/Z_j\). Hence the prefactor multiplying the determinant integral in (5) is

\[
P_N=
Q^{2N}\left(\frac{\theta(p)}{\theta(pt)}\right)^N
\frac{\theta(\alpha)}
{t^{N(N-1)/2}\theta(\alpha t^N)}.
\tag{8}
\]

Fix an integer \(\ell>N/2\), \(\ell\ge2\), and set

\[
r=N-\ell,\qquad S=1-qt^\ell.
\tag{9}
\]

The coefficient of \(S^{-1}\) for an isolated determinant \(\ell\)-cycle is obtained from the bilateral expansion

\[
K_\alpha(v)=Q^{-2}
\sum_{n\in\mathbb Z}\frac{(tv)^n}{1-\alpha q^n},
\qquad |q|<|tv|<1.
\tag{10}
\]

For a block monomial \(\prod_{i=1}^{\ell}Z_i^{k_i}\) with \(\sum_i k_i=0\), put \(s_i=\sum_{a=1}^i k_a\). The cycle constant term is

\[
Q^{-2\ell}t^{-\sum_i s_i}
\sum_{n\in\mathbb Z}
t^{\ell n}\prod_{i=1}^{\ell}
\frac1{1-\alpha q^{n-s_i}}.
\tag{11}
\]

For sufficiently large positive \(n\), the product in (11) has expansion

\[
1+\alpha q^n\sum_iq^{-s_i}+O(q^{2n}).
\]

Only the displayed linear term produces \(S^{-1}\). Terms of order \(q^{kn}\), \(k\ne1\), have different parameter divisors. The negative tail has denominators \(1-t^{-\ell}q^{\ell+k}\), \(k\ge0\), and is regular at a generic point of \(S=0\). Therefore the cycle residue is

\[
\alpha Q^{-2\ell}
\sum_{i=1}^{\ell}t^{-\sum_a s_a+\ell s_i}.
\tag{12}
\]

Each term in (12) evaluates the monomial on one cyclic assignment of the geometric block \((x,xt,\ldots,xt^{\ell-1})\). This follows from \(-\sum_a s_a=\sum_a a k_a\). For a symmetric block test, the \(\ell\) assignments agree, giving

\[
\operatorname{Res}_{S=0}^{\rm mult}
\operatorname{CT}_{\rm block}
\left(\prod_{i=1}^{\ell}K_\alpha(Z_i/Z_{i+1})\right)G(Z)
=\ell\alpha Q^{-2\ell}
\operatorname{CT}_xG(x,xt,\ldots,xt^{\ell-1}).
\tag{13}
\]

Here \(Z_{\ell+1}=Z_1\) and the multiplicative residue means the coefficient multiplying \(S^{-1}\). A block monomial of nonzero total degree has zero common-anchor constant term. Linearity proves (13) for every finite Laurent insertion, with no degree restriction. For meromorphic additional factors, (13) is used on a neighborhood of the contracted cycle where they are regular; their own transported singularities are handled by the denominator-graph argument in the companion current proof.

## Block and spectator factor

The permutation expansion has \(N!/(\ell r!)\) choices of the distinguished cycle, and its permutation sign is \((-1)^{\ell-1}\). After the cycle residue, the ratio of the determinant prefactors is

\[
(-1)^{\ell-1}\alpha Q^{-2\ell}\frac{P_N}{P_r}.
\tag{14}
\]

On \(S=0\), \(t^\ell=q^{-1}\), so theta quasi-periodicity gives

\[
\frac{\theta(\alpha t^r)}{\theta(\alpha t^N)}
=-\frac{q}{\alpha t^r}.
\tag{15}
\]

Consequently (14) equals

\[
(-1)^\ell q\,
t^{-r-\ell r-\ell(\ell-1)/2}
\left(\frac{\theta(p)}{\theta(pt)}\right)^\ell.
\tag{16}
\]

The second theta layer contributes a block factor

\[
\begin{aligned}
H_\ell^{\rm block}
&=\prod_{d=1}^{\ell-1}
\left(
\frac{\theta(pt^d)\theta(pt^{-d})}
{\theta(pt^{d+1})\theta(pt^{1-d})}
\right)^{\ell-d}\\
&=(-1)^\ell p^{-\ell}t^{-\ell(\ell+1)/2}
\left(\frac{\theta(pt)}{\theta(p)}\right)^\ell.
\end{aligned}
\tag{17}
\]

To see the telescope, write \(a_d=\theta(pt^d)\). Before quasi-periodicity, the product is
\(a_1^{\ell-1}\prod_{d=1}^{\ell-1}a_{-d}/(a_0^{\ell-1}\prod_{d=2}^{\ell}a_d)\). Use \(a_{-d}=-(pt^{\ell-d})^{-1}a_{\ell-d}\) and \(a_\ell=-pt^\ell a_0\).

For one spectator with block-anchor ratio \(v\), the cross factor is

\[
\begin{aligned}
H_\ell^{\rm cross}(v)
&=\prod_{d=0}^{\ell-1}
\frac{\theta(pt^dv)\theta(pt^{-d}/v)}
{\theta(pt^{d+1}v)\theta(pt^{1-d}/v)}\\
&=\frac{\theta(pv)}{\theta(pt^\ell v)}
\frac{\theta(pt^{1-\ell}/v)}{\theta(pt/v)}
=p^{-2}t^{-(\ell+1)}.
\end{aligned}
\tag{18}
\]

This is an identity on the entire source divisor. Multiplying (16), (17), and \(r\) copies of (18), all auxiliary parameters and theta factors cancel. Since \(q=t^{-\ell}\), the result is

\[
\boxed{
p^{-(\ell+2r)}t^{-(\ell+1)(\ell+2r)}.
}
\tag{19}
\]

The residual determinant, second theta layer, and normalization have the integrand of the physical rank-\(r\) index in (5). This defines the following exact candidate current:

\[
\boxed{
\widetilde R_{N,\ell}[F]
=p^{-(\ell+2r)}t^{-(\ell+1)(\ell+2r)}
\mathcal I_r^U[\mathcal B_{\ell,t}F]
\left(t,p^2,\frac1{pt^{\ell+1}};p\right),
}
\tag{20}
\]

where

\[
\mathcal B_{\ell,t}F(Y)
=\operatorname{CT}_xF(x,xt,\ldots,xt^{\ell-1},Y).
\]

For even \(N,\ell,r\) and \(t=-p^{-1}s\), (19) is
\(p^{N^2-r^2}s^{-(\ell+1)(N+r)}\), exactly the factor in the [earlier candidate](macdonald-long-source-rank-reduction-45.md). The original finite binomial filter and marks remain inside \(\mathcal B_{\ell,t}\); their degree never enters the normalization argument.

The equality of (20) with \(\left.S\mathcal I_N^U[F]\right|_{S=0,u=p^2}\) is not established here for growing spectator rank. In particular, \(1/\theta(ptv;q)\) contains both forward \(ptv\) and backward \(q/(ptv)\) pole sequences. Their physically oriented circuits can cancel their first-nome exponent. Treating every theta pole as an edge of positive \(pt\) color loses this contour information and does not exclude the finite transported contact. Equations (3)–(8) are identities of the actual physical current, and (10)–(19) fix the isolated permutation-cycle normalization; this does not identify the remaining transported spectator cycle.

This calculation concerns a generic source divisor. Confluence with the other pure source families at \(s=1\) remains a separate problem. No actual growing-family norm promotion follows from the normalization alone.
