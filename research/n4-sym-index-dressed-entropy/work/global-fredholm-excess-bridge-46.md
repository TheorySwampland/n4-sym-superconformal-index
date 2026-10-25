# Higher-excess bath factorization and finite seam

Date: 2026-10-25. Batch 46, baseline 91b79cd. The exploration entry was reread in full. This note extends the first escaped-block calculation to every reverse excess. The part whose intermediate partition contains the separating rectangle factors exactly into two complete charged kernels, and admits an all-excess norm bound after thermal bath integration. Every remaining term is retained by a unique hole partition \(\theta\). Its two Jacobi–Trudi determinants couple across the separating rectangle through at most \(d(\theta)\le\sqrt e\) columns, where \(e\) is the reverse excess. These are polynomial determinant identities, not estimates of the displayed inverses. The full physical heat action is retained formally through any prescribed jet. No new complete physical-sector interval is proved.

## Complete escaped family

Use the notation of [batch 45](global-fredholm-escaped-block-amplitude-45.md). Let \(m,N,k\ge1\), \(M=m+k\), and \(0<|p|<1\). The nonzero family with exactly \(k\) escaped Bernstein rows has

$$
\begin{aligned}
A&=(M^k)+\rho,\qquad \ell(\rho)\le k,\qquad \tau_1\le M,\\
\lambda&=(A,M^N,\tau),\\
\nu&=(A+(N^k),\tau),\\
\kappa&=(A,\tau)=\lambda\cap\nu.
\end{aligned}
\tag{1}
$$

Its complete pure-reference kernel is

$$
\mathcal R^{(k)}_{m,N}(X,Y;p)
=(-1)^{kN}
\sum_{\substack{\ell(\rho)\le k,\ \tau_1\le M\\\mu\subseteq\kappa}}
p^{|\mu|}s_{\lambda/\mu}(X)s_{\nu/\mu}(Y).
\tag{2}
$$

The reverse degree is \(j=kN+e\), where

$$
e=|\kappa|-|\mu|\ge0.
\tag{3}
$$

All sums below retain the complex parameter \(p\), including its phase.

## Exact product for \(\theta=0\)

First retain the terms satisfying \(\mu_k\ge M\). Write

$$
\mu=((M^k)+\eta,\sigma),
\qquad
\eta\subseteq\rho,\quad \sigma\subseteq\tau.
\tag{4}
$$

In each skew diagram, the pieces above and below row \(k\) occupy disjoint column ranges, respectively \(>M\) and \(\le M\). Hence

$$
\begin{aligned}
s_{\lambda/\mu}(X)
&=s_{\rho/\eta}(X)s_{(M^N,\tau)/\sigma}(X),\\
s_{\nu/\mu}(Y)
&=s_{(\rho+(N^k))/\eta}(Y)s_{\tau/\sigma}(Y).
\end{aligned}
\tag{5}
$$

Let \(\mathcal C_{h,N}\) and \(\mathcal K_{h,N}=\omega_X\omega_Y\mathcal C_{h,N}\) denote the complete kernels of [batch 43](global-fredholm-charged-periodic-schur-43.md). Summing all four thermal partitions in (5) gives

$$
\boxed{
\mathcal R^{(k),0}_{m,N}(X,Y;p)
=(-1)^{kN}p^{kM}
\mathcal K_{M,N}(X,Y;p)
\mathcal C_{k,N}(Y,X;p).
}
\tag{6}
$$

Equation (6) includes every excess in this subfamily. At \(e=0\) it reduces to the exact two-rectangle formula of batch 45. It does not include the terms \(\mu_k<M\), which already occur at \(e=1\).

## Norm after bath integration

For a tensor Schur series \(F\), define

$$
\|F\|_{r,s}^2
=\sum_{\alpha,\beta}
r^{|\alpha|}s^{|\beta|}
|[s_\alpha(X)s_\beta(Y)]F|^2.
\tag{7}
$$

The ordinary Hall-Fock product estimate is

$$
\|FG\|_{r,s}^2
\le \|F\|_{2r,2s}^2\|G\|_{2r,2s}^2.
\tag{8}
$$

One direct proof uses the normalized power-sum monomial basis. For a multi-index \(\gamma\), Cauchy–Schwarz bounds the squared product coefficient by
\(2^{|\gamma|}\sum_{\alpha+\beta=\gamma}|f_\alpha|^2|g_\beta|^2\).
The number of power-sum factors is at most their weighted Hall degree, so doubling the two degree radii bounds this factor. Polynomial truncation followed by convergence gives (8) whenever the right side is finite.

Write

$$
\mathscr S_{h,N}(w;p)
=\sum_{j\ge0}w^j\|C^{h,N}_j(p)\|_{\mathrm{HS}}^2,
\qquad s=|p|.
\tag{9}
$$

Applying (8) to (6), with equal radii \(\sqrt z\), gives the all-excess estimate

$$
\boxed{
\sum_{e\ge0}z^e
\|\mathcal R^{(k),0}_{m,N;kN+e}(p)\|_{\mathrm{HS}}^2
\le
s^{2kM}2^{(m+2k)N}
\mathscr S_{M,N}(4z;p)\mathscr S_{k,N}(4z;p).
}
\tag{10}
$$

The two factors on the right are the complete bath-integrated norms at the actual complex \(p\). There is no artificial factor exponential in \(e^2\) in this reduction.

An explicit, loose finite bound follows from the existing [uniform reverse theorem](global-fredholm-uniform-reverse-42.md). For \(0<u,v<1-s\) and \(4z\le uv\), define

$$
\begin{aligned}
D_s(w)&=\prod_{r\ge1}
\left(1-\frac{w^r}{1-s^r}\right)^{-1},\\
E_s(w)&=\sum_{r\ge1}\frac1r
\left[
\frac{1}{(1-s^r)^2(1-w^r/(1-s^r))}-1
\right].
\end{aligned}
\tag{11}
$$

Then (10) is at most

$$
\boxed{
s^{2kM}2^{(m+2k)N}
\phi_\infty(s)^{-4}
D_s(u)^2D_s(v)^2
\exp[2E_s(u)N^2].
}
\tag{12}
$$

This last step inherits the positive comparison in the cited theorem and its large constant; it is not a new sharp phase-sensitive estimate. Equations (6) and (10) themselves keep the actual complex bath. The estimate controls the entire \(\theta=0\) excess sum, not the omitted seam amplitudes.

## Unique seam parametrization

Every \(\mu\subseteq\kappa\), without restriction, has the unique form

$$
\boxed{
\mu=((M^k)+\eta-\operatorname{rev}_k\theta,\sigma),
}
\tag{13}
$$

where

$$
\begin{gathered}
\theta\subseteq(M^k),\qquad
\ell(\eta)+\ell(\theta)\le k,\qquad
\eta\subseteq\rho,\qquad
\sigma\subseteq\tau,\\
\sigma_1\le M-\theta_1.
\end{gathered}
\tag{14}
$$

Here \(\eta,\theta\) are padded to \(k\) parts before reversal, and empty first parts are zero. Explicitly,

$$
\eta_i=(\mu_i-M)_+,
\qquad
\theta_r=(M-\mu_{k+1-r})_+,
\qquad
\sigma=(\mu_{k+1},\mu_{k+2},\ldots).
\tag{15}
$$

The supports of \(\eta\) and \(\operatorname{rev}_k\theta\) do not overlap. The excess and thermal weight are exactly

$$
\boxed{
\begin{aligned}
e&=|\rho|-|\eta|+|\tau|-|\sigma|+|\theta|,\\
p^{|\mu|}
&=p^{kM-|\theta|}p^{|\eta|+|\sigma|}.
\end{aligned}
}
\tag{16}
$$

In particular, every term of excess \(e\) has \(|\theta|\le e\). The \(\theta=0\) summand is precisely (6). Equations (13)–(16), substituted in (2), retain every nonzero seam term as well. At a fixed excess, the skew sizes and extension sizes are fixed, while \(\eta\) has bounded length and \(\sigma\) bounded width. Their thermal sums therefore converge absolutely coefficientwise for \(|p|<1\); no real-\(p\) assumption is needed for the rearrangement.

## Durfee-size determinant bridge

Use \(h_r=0\) for \(r<0\), \(h_0=1\), and write each skew Schur function as its Jacobi–Trudi determinant. Cut both its rows and columns after the first \(k\) indices:

$$
J_Z=
\begin{pmatrix}
\mathsf A_Z&\mathsf B_Z\\
\mathsf C_Z&\mathsf D_Z
\end{pmatrix},
\qquad Z=X,Y.
\tag{17}
$$

For \(Z=X\), the lower upper-partition sequence is \(\Lambda_X=(M^N,\tau)\); for \(Z=Y\), it is \(\Lambda_Y=\tau\). In both cases \((\Lambda_Z)_s\le M\), and

$$
\det\mathsf D_X=s_{(M^N,\tau)/\sigma}(X),
\qquad
\det\mathsf D_Y=s_{\tau/\sigma}(Y).
\tag{18}
$$

For the head column \(j=k-r+1\), the bottom-left entry has index

$$
(\mathsf C_Z)_{s,k-r+1}
=h_{(\Lambda_Z)_s-M-\eta_{k-r+1}+\theta_r-r-s+1}(Z).
\tag{19}
$$

If \(\theta_r<r\), the index is negative for every \(s\ge1\). Consequently only

$$
d=d(\theta)=\max\{r:\theta_r\ge r\}
\le\sqrt{|\theta|}\le\sqrt e
\tag{20}
$$

head columns can couple to the lower block. For these active columns \(\eta_{k-r+1}=0\). Let \(\mathsf E_d\) select columns \(k,k-1,\ldots,k-d+1\), and put \(\mathsf L_Z=\mathsf C_Z\mathsf E_d\). Then

$$
\mathsf C_Z=\mathsf L_Z\mathsf E_d^{\mathsf T}.
\tag{21}
$$

The exact rank-\(d\) block identity is

$$
\boxed{
\det J_Z
=\det\mathsf A_Z\det\mathsf D_Z
\det_d\!\left(
I_d-\mathsf E_d^{\mathsf T}
\mathsf A_Z^{-1}\mathsf B_Z
\mathsf D_Z^{-1}\mathsf L_Z
\right).
}
\tag{22}
$$

Equation (22) is first read where the two diagonal blocks are invertible. Its bordered determinant expansion is a polynomial identity and defines the result at every specialization. No lower bound for either diagonal determinant, no bound for either inverse, and no separate meromorphic estimate are being asserted. In particular, poles introduced by the displayed inverses must not be treated as poles of the original skew Schur function.

At \(\theta=0\), \(d=0\), and the upper-left blocks reduce to

$$
\det\mathsf A_X=s_{\rho/\eta}(X),
\qquad
\det\mathsf A_Y=s_{(\rho+(N^k))/\eta}(Y),
\tag{23}
$$

recovering (5). For every other \(\theta\), (22) provides two exact bridges of size at most \(\sqrt e\). The number of possible \(\theta\) through excess \(E\) is at most \(\sum_{r=0}^E\mathfrak p(r)=\exp(O(\sqrt E))\); the remaining bath sums are still present.

## Full physical heat and jet

Write the physical heat operator as

$$
\mathsf H_t
=\exp\left[-\sum_{r\ge1}r\delta_r(t)
\partial_{p_r(X)}\partial_{p_r(Y)}\right],
\qquad
\delta_r(t)
=(1-p^r)\left[\frac{1-t^{3r}/p^r}{(1-t^r)^3}-1\right].
\tag{24}
$$

There is an exact point-split form for its action on (6):

$$
\begin{aligned}
\mathsf H_t\mathcal R^{(k),0}_{m,N}
={}&(-1)^{kN}p^{kM}\operatorname{diag}
\exp\left[-\sum_{r\ge1}r\delta_r(t)
(\partial_{X_{1,r}}+\partial_{X_{2,r}})
(\partial_{Y_{1,r}}+\partial_{Y_{2,r}})\right]\\
&\quad\times
\mathcal K_{M,N}(X_1,Y_1;p)
\mathcal C_{k,N}(Y_2,X_2;p),
\end{aligned}
\tag{25}
$$

where \(X_{i,r}=p_r(X_i)\), \(Y_{i,r}=p_r(Y_i)\), and \(\operatorname{diag}\) identifies the two copies of each alphabet. The two internal heat terms produce the corresponding complete self kernels. The remaining cross terms are retained explicitly. All differential operators in (25) commute.

The same heat operator acts on the full seam expression (2), (13)–(22), using its polynomial determinant form. Since \(\delta_r(t)=O(t^r)\), a specified physical jet uses finitely many differential monomials. In the signed forward/reverse contraction, the reverse multiplier starts at physical degree \(j\), while a heat term of degree \(\ell\) lowers reverse degree by at most \(\ell\). Thus any pure-reference block contributing through total degree \(D\), after the outer onset \(mN\), has \(j\le D-mN\). For an escaped family this implies

$$
kN+e\le D-mN.
\tag{26}
$$

All relevant \(\theta\) are therefore included by \(|\theta|\le e\le D\), and each bridge has size at most \(\sqrt D\). In particular, the entire \(D=24N^2\) jet is covered by the exact interface above; no seam coefficient is dropped to obtain the small bridge size.

The missing step is an amplitude estimate for the bath sums with the polynomial bridge insertions, followed by the complete heat and signed pairing. The rank bound (20) cannot substitute for that estimate. Likewise, (10)–(12) only bound the exactly resummed \(\theta=0\) part and do not establish a bound for the whole escaped correction or the \(SU(N)\) ratio.
