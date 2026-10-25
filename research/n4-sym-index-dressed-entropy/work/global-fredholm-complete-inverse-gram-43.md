# Complete complex reverse matrix as an inverse Gram block

Date: 2026-10-25. Batch 43, baseline 5e61708. The exploration entry was reread in full. This note gives an exact inverse-Gram representation of the complete pure-reference matrix, including every reverse degree and every complex phase. Its compressed kernel has a finite polynomial correction. No new norm estimate or complete physical-sector bound is asserted.

## Exact matrix

Let \(p=9/10-i/4\), \(R=(N^m)\), \(d=mN\), and let
\(\mathcal H_{m,h}\) be the span of Schur functions \(s_\lambda\) with
\(|\lambda|=h\) and \(\ell(\lambda)\le m\), carrying the ordinary Hall norm. Define the complex symmetric matrix

$$
\mathsf G_{m,h}(p)
=
\Pi_{m,h}\Psi_{g}\Pi_{m,h},
\qquad g_k=1-p^k,
\qquad \Psi_g(p_k)=g_kp_k.
\tag{1}
$$

The projection is in the Schur basis. No Hermitian adjoint is used in the defining bilinear Gram pairing.

The transformed Hall–Littlewood functions of length at most \(m\) form a basis of \(\mathcal H_{m,h}\). Their exact bilinear orthogonality is

$$
\left\langle
Q'_\lambda(p),\Psi_g Q'_\mu(p)
\right\rangle_{\mathrm{bil}}
=b_\lambda(p)\delta_{\lambda\mu},
\qquad
b_\lambda(p)=\prod_{r\ge1}(p;p)_{m_r(\lambda)}.
\tag{2}
$$

Indeed, \(Q'_\lambda=\Psi_{1/(1-p^k)}Q_\lambda\), and (2) is the ordinary Hall–Littlewood orthogonality after this substitution. Dominance triangularity implies that \(Q'_\lambda\) has Schur length at most \(\ell(\lambda)\). Its Kostka matrix is unitriangular, and every \(b_\lambda(p)\ne0\) for \(|p|<1\). Therefore

$$
\mathsf G_{m,h}(p)^{-1}
=
\sum_{\substack{\nu\vdash h\\\ell(\nu)\le m}}
\frac{[Q'_\nu(p)]\,[Q'_\nu(p)]^{\mathsf T}}{b_\nu(p)}.
\tag{3}
$$

Define the determinant-shift isometry

$$
\mathsf S_R:\mathcal H_{m,j}\longrightarrow\mathcal H_{m,d+j},
\qquad
\mathsf S_Rs_\mu=s_{\mu+R}.
\tag{4}
$$

Then the exact pure-reference coefficient matrix from [batch 40](global-fredholm-degree-projection-40.md) is

$$
\boxed{
C_{d+j,j}(W_{m,p})
=
\mathsf G_{m,d+j}(p)^{-1}\mathsf S_R,
\qquad j\ge0.
}
\tag{5}
$$

To check (5), the right side has entries

$$
\sum_{\substack{\nu\vdash d+j\\\ell(\nu)\le m}}
\frac{K_{\lambda\nu}(p)K_{\mu+R,\nu}(p)}{b_\nu(p)}.
\tag{6}
$$

If \(K_{\mu+R,\nu}\ne0\), dominance gives
\(\nu_m\ge N+\mu_m\ge N\). Hence \(\nu=R+\tau\) with
\(\ell(\tau)\le m\) and \(|\tau|=j\).
The determinant-shift identity for the finite Hall–Littlewood basis gives
\(K_{\mu+R,\tau+R}(p)=K_{\mu\tau}(p)\).
Thus (6) is exactly

$$
\sum_{\substack{\tau\vdash j\\\ell(\tau)\le m}}
\frac{K_{\lambda,\tau+R}(p)K_{\mu\tau}(p)}
{b_{\tau+R}(p)}.
\tag{7}
$$

This proves (5) without replacing \(p\) by \(|p|\), relaxing the determinant shift, or truncating the reverse degree.

In particular, the weighted Hilbert–Schmidt sum is

$$
\boxed{
\mathscr S_N(z;p)
=
\sum_{j\ge0}z^j
\operatorname{Tr}\left[
\mathsf S_R^*
\mathsf G_{m,d+j}(p)^{-*}
\mathsf G_{m,d+j}(p)^{-1}
\mathsf S_R
\right].
}
\tag{8}
$$

The adjoints in (8) are genuine Hermitian adjoints and consequently pair the parameters \(p\) and \(\bar p\). Equation (2), in contrast, is bilinear. These two operations must remain distinct.

## Finite polynomial kernel

On the polynomial Hardy space in \(m\) variables, the reproducing kernel of the degree-preserving operator \(\mathsf G_m=\bigoplus_h\mathsf G_{m,h}\) is

$$
\begin{aligned}
K_g(U,V)
&=\exp\sum_{k\ge1}\frac{1-p^k}{k}
p_k(U)p_k(V^{-1})\\
&=K_1(U,V)\prod_{i,j=1}^m(1-pu_i/v_j).
\end{aligned}
\tag{9}
$$

The dual Schur Cauchy identity gives the finite expansion

$$
\prod_{i,j=1}^m(1-pu_i/v_j)
=
\sum_{\lambda\subseteq(m^m)}
(-p)^{|\lambda|}
s_\lambda(U)s_{\lambda'}(V^{-1}).
\tag{10}
$$

Consequently

$$
\boxed{
\mathsf G_m(p)
=
\sum_{\lambda\subseteq(m^m)}
(-p)^{|\lambda|}
M_{s_\lambda}M_{s_{\lambda'}}^*.
}
\tag{11}
$$

The multiplication operators in (11) act on the finite-variable polynomial Hardy space. They are bounded because each Schur character is bounded on \(U(m)\). The sum is finite, with \(|\lambda|\le m^2\). Its scalar coefficients retain their complex signs.

Equation (11) isolates the difficulty in the inverse block of (5): the full kernel correction is finite, but taking absolute values term by term would discard its cancellations. The current argument does not bound the inverse on the determinant-shifted subspace uniformly in \(m\).

## Transposed wall

After ordinary involution in both external alphabets, the full generating kernel is

$$
\mathcal K_{m,N}(X,Y;p)
=
\sum_{\sigma_1\le m}
b^{\mathrm{qW}}_{(m^N,\sigma)}(p)
P_{(m^N,\sigma)}(X;p,0)P_\sigma(Y;p,0),
\tag{12}
$$

where
\(b^{\mathrm{qW}}_\lambda(p)=
\prod_{i\ge1}(p;p)_{\lambda_i-\lambda_{i+1}}^{-1}\).
The coefficient of reverse degree \(j=|\sigma|\) is the involution of (7).

Every branching chain between \((m^N)\) and \((m^N,\sigma)\) keeps the first \(N\) rows fixed. In the single-variable \(q\)-Whittaker branching coefficient, the factor at the interface has lower index zero and equals one. Hence

$$
P_{(m^N,\sigma)/(m^N)}(Y;p,0)=P_\sigma(Y;p,0).
\tag{13}
$$

Let \(\mathsf P_m^{\mathrm{qW}}\) denote the algebraic projection which keeps \(P_\lambda\) when \(\lambda_1\le m\) and kills it otherwise. Skew Cauchy then yields

$$
\boxed{
\mathcal K_{m,N}(X,Y;p)
=
\phi_m(p)^{-1}
\mathsf P_m^{\mathrm{qW},X}
\left[
P_{(m^N)}(X;p,0)
\exp\sum_{k\ge1}\frac{p_k(X)p_k(Y)}{k(1-p^k)}
\right].
}
\tag{14}
$$

The kept \(q\)-Whittaker polynomials span the ordinary Schur subspace of first-row width at most \(m\), but the discarded \(q\)-Whittaker polynomials are not its Hall-orthogonal complement. Thus \(\mathsf P_m^{\mathrm{qW}}\) cannot be assigned norm one. The inverse Gram in (5) is one exact way to retain this distinction.

The complementary [charged periodic-Schur note](global-fredholm-charged-periodic-schur-43.md) replaces this \(q\)-Whittaker wall by an ordinary periodic skew-Schur trace while preserving all phases and degrees. Neither formulation by itself removes the wall or bounds the actual physical self multiplier.

## Scope

Equations (5), (8), (11), and (14) are complete complex identities. They are not a leading-degree estimate. They provide a concrete inverse-Gram or complementary-minor target for a finite-\(N\) representation, but the present Gram operator still has rank parameter \(m\).

No new full-sector suppression range, complete \(24N^2\) jet estimate, or conclusion about the entropy proposition is proved here. This note uses no computation and does not repeat the batch-42 checks.
