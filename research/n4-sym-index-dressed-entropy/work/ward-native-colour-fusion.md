# Distinct-colour creation trace and a complete fusion bound

Date: 2026-10-22. The complete native $p_1^r$ creation packet is an exact multilinear coefficient of the Garbali–Gunna conic trace with $r$ distinct fermionic colours. The complete $u$-Hecke sign projector on $k$ distinct colours has a joint coefficient-majorant $\ell^1$ norm at most $((1+U)/(1-U))^k$; the trivial projector has the corresponding $\ell^\infty$ bound. These estimates cost only a polynomial gap factor per box. Their insertion into the prescribed conic content specialization has not been justified, so they are not bounds for the complete creation trace or the physical pressure. The derivation awaits independent review.

## Exact creation specialization

Use native Macdonald parameters $(h,u)$ and physical rank $N$. The source degree is $r$, which is the lattice size in [Garbali–Gunna, Sections 3 and 6](https://arxiv.org/html/2312.06138v2#S6.SS2). Their parameters are

$$
(q,t)_{\mathrm{GG}}=(h,u).
$$

Let $\mathbf1_1$ denote the degree-one constant shuffle element. With the paper's shuffle kernel and power-sum normalization,

$$
\zeta(z)=\frac{(1-hz)(1-z/u)}{(1-z)(1-hz/u)},
\qquad
S_1=\frac{1-h}{u-h}\mathbf1_1.
\tag{1}
$$

Set

$$
\chi=\frac{1-h}{1-u},\qquad
c=\frac{u-h}{1-h},\qquad
a=c\chi=\frac{u-h}{1-u}.
$$

Define $\operatorname{Pl}_\alpha$ by $p_1(\operatorname{Pl}_\alpha)=\alpha\chi$ and $p_m(\operatorname{Pl}_\alpha)=0$ for $m>1$. Equation (6.4) of the paper then gives the exact specialization

$$
K(x;\operatorname{Pl}_\alpha)=\exp_*(\alpha\mathbf1_1).
\tag{2}
$$

Write $c_\lambda=\prod_{s\in\lambda}(1-h^{a(s)}u^{l(s)+1})$, $c'_\lambda=\prod_{s\in\lambda}(1-h^{a(s)+1}u^{l(s)})$, and $b_\lambda=c_\lambda/c'_\lambda$. Let $d_{\lambda/\nu}$ be the evaluation factor in the paper's Definition 3.8. Lemma 6.4, together with $Q_{\lambda/\nu}=(b_\lambda/b_\nu)P_{\lambda/\nu}$, yields

$$
\boxed{
(M^r)_{\lambda\nu}
=\Gamma_{\lambda\nu}\,\operatorname{ev}_{\lambda/\nu}
 (\mathbf1_1^{*r}),\qquad
\Gamma_{\lambda\nu}
=\frac{h^{n(\nu')-n(\lambda')}c_\lambda d_{\lambda/\nu}}
 {(1-u)^r c_\nu},
}
\tag{3}
$$

where $M=M_{p_1}$ in the $P$ basis and $|\lambda/\nu|=r$. Indeed, $(M^r)_{\lambda\nu}=r!Q_{\lambda/\nu}(\operatorname{Pl}_1)$, while the degree-$r$ term of (2) is $\mathbf1_1^{*r}/r!$. Thus (3) has no remaining factorial.

## Finite distinct-colour extraction

In the conic trace $T_r$, take no nonzero bosonic colours, $r$ fermionic colours $w_1,\ldots,w_r$, and set the vacuum activity $z_0=0$. Define

$$
T_r^{\mathrm{dist}}(x)
=[w_1\cdots w_r]T_r(x;z_0=0,z=0,w).
$$

The coefficient includes the paper's fermionic signs. Equation (6.8) implies

$$
\boxed{
T_r^{\mathrm{dist}}(x)
=\left(\frac{1-u}{u-h}\right)^r\mathbf1_1^{*r}(x),
\qquad
\mathbf1_1^{*r}=a^rT_r^{\mathrm{dist}}.
}
\tag{4}
$$

Only the $p_1(w)^r$ term contributes to the multilinear coefficient: every $p_m(w)$ with $m>1$ repeats a colour. The $r!$ in that coefficient cancels the exponential denominator. The boundary occupation is exactly $(1,\ldots,1)$, whose permutation module has dimension $r!$; (4) is not an ordinary trace over all colour occupations.

For the canonical creation order in [the complete shuffle reduction](ward-native-creation-shuffle.md), put

$$
\Omega_{\mathrm{can}}
=\operatorname{ev}_{\lambda/\nu}
 \prod_{A\text{ earlier than }B}
 \zeta(x_B/x_A).
$$

The evaluation representation gives $C^{P}_{\lambda\nu}=\Gamma_{\lambda\nu}\Omega_{\mathrm{can}}$, where $C^P$ is the canonical path weight in the $P$ basis. Hence the already defined endpoint shuffle sum is

$$
\boxed{
\Psi_{\lambda\nu}
=\frac{\operatorname{ev}_{\lambda/\nu}(\mathbf1_1^{*r})}
 {\Omega_{\mathrm{can}}}
=a^r\frac{\operatorname{ev}_{\lambda/\nu}(T_r^{\mathrm{dist}})}
 {\Omega_{\mathrm{can}}}.
}
\tag{5}
$$

This is an identity of the complete expressions. The factors $\Gamma$ and $\Omega_{\mathrm{can}}$ can separately have apparent monomial-difference poles. Their coefficient norms cannot be separated. The regularity of $\Psi$ follows instead from the positive-grade inversion formula in the linked shuffle note.

The evaluation in (2)–(5) means the paper's ordered prescription (3.23)–(3.25): first impose the horizontal $h$ strings with independent row bases, then specialize those bases to the vertical $u^{-1}$ string. Wheel cancellations are retained before this second step. Naive substitution into individual vertices is not the prescribed evaluation. The exact finite-cutoff and two-sided physical-density normalization is recorded separately in [the conic cutoff pairing](ward-native-conic-cutoff-pairing.md).

## Complete Hecke projector estimate

On a pair of distinct colours, use the braided block

$$
B_u(z)=\frac1{1-uz}
\begin{pmatrix}(1-u)z&1-z\\u(1-z)&1-u\end{pmatrix}.
\tag{6}
$$

Its eigenvalues are $1$ and $(z-u)/(1-uz)$. In particular $T=B_u(0)$ satisfies $(T-1)(T+u)=0$.

Choose the Coxeter basis of the distinct-colour permutation module so that a short/long pair of lengths $\ell,\ell+1$ has the block $T$ in (6). For $\sigma\in S_k$, let $\ell(\sigma)$ be that Coxeter length and put $L=k(k-1)/2$. Define

$$
v_\sigma=(-u)^{\ell(\sigma)},\qquad
\ell_\sigma^{\mathrm{sgn}}=(-1)^{\ell(\sigma)},\qquad
[k]_u!=\sum_{\sigma\in S_k}u^{\ell(\sigma)}
=\frac{(u;u)_k}{(1-u)^k}.
$$

Checking the displayed two-dimensional block gives $T_i v=-uv$ and $(\ell^{\mathrm{sgn}})^{\mathsf T}T_i=-u(\ell^{\mathrm{sgn}})^{\mathsf T}$. Therefore the complete sign projector is

$$
\boxed{
P_k^-=\frac{v(\ell^{\mathrm{sgn}})^{\mathsf T}}{[k]_u!}.
}
\tag{7}
$$

For a matrix of Taylor series, let its entry-majorant matrix contain the coefficient norms at $|u|=U<1$. Since

$$
\left\|\frac1{[k]_u!}\right\|_U
\le\frac{(1+U)^k}{(U;U)_k},
\qquad
\sum_\sigma U^{\ell(\sigma)}
=\frac{(U;U)_k}{(1-U)^k},
$$

the complete projector satisfies

$$
\boxed{
\|\overline{P_k^-}\|_{\ell^1\to\ell^1}
\le\left(\frac{1+U}{1-U}\right)^k.
}
\tag{8}
$$

Here the bar means entrywise parameter coefficient majorization. This is not merely a real-parameter estimate. The factorial-size sum over permutations cancels the corresponding normalization product before the bound is stated.

The trivial projector is

$$
P_k^+=\frac{\mathbf1\,b^{\mathsf T}}{[k]_u!},
\qquad b_\sigma=u^{L-\ell(\sigma)}.
$$

The same calculation, now summing each row, proves

$$
\boxed{
\|\overline{P_k^+}\|_{\ell^\infty\to\ell^\infty}
\le\left(\frac{1+U}{1-U}\right)^k.
}
\tag{9}
$$

Equations (8)–(9) concern the stated induced norms. They do not supply a common $\ell^2$ metric for the full network. At $U=e^{-\theta^{-\kappa}/2}$, their logarithmic cost per box is $O(\log\theta)$, with no quantum-dilogarithmic leading source constant.

## Missing conic compatibility

The paper's input and output exchange relations (4.24)–(4.25) have the forms

$$
W(x;y)=W(s_i x;y)\check R_i(x_{i+1}/x_i),
\qquad
W(x;y)=\check R_i(y_i/y_{i+1})W(x;s_i y).
\tag{10}
$$

For independent generic $y$, ordering a vertical content string bottom-first makes the input ratio equal to $u$ and exposes the rank-one trivial projector $B_u(u)$. The corresponding output ratio is reciprocal and reaches a pole. On the conic locus $y=hx$, the row-first specialization also meets diagonal content coincidences. Equations (8)–(10) therefore do not establish that complete column projectors can be inserted on both sides of the normalized trace (5), nor that the inter-column factors have a controlled common norm.

The required next identity must preserve the full occupation trace, its canonical normalization, and the ordered content limit while exposing compatible completed projectors and controlling propagation between columns. Until that identity and estimate are proved, the strict grouped bound for $\Psi$, and hence the desired full physical source estimate, remain open.
