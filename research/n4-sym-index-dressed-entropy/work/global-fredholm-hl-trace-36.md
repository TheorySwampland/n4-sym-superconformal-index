# Hall–Littlewood reduction of the Fredholm sector

Date: 2026-10-23. The exploration entry was reread in full. This note derives an exact rectangular Hall–Littlewood expression for the first nonzero physical coefficient of every complete sector in [global-fredholm-pure-vector-subtraction-35.md](global-fredholm-pure-vector-subtraction-35.md). It also gives an exact trace representation retaining the complete source. The first expression yields bounds uniform in sector size for a real nome; the complete trace does not yet yield a useful macroscopic-sector bound at the required complex nome. No confinement or index-entropy conclusion is claimed.

## Normalization

Write

\[
\phi_r(p)=(p;p)_r=\prod_{j=1}^r(1-p^j),\qquad
b_\lambda(p)=\prod_{j\ge1}\phi_{m_j(\lambda)}(p),
\]

and use the usual Hall–Littlewood functions \(P_\lambda(X;p)\), \(Q_\lambda=b_\lambda P_\lambda\). To distinguish a power sum from the nome, write \(\mathsf p_k(X)=\sum_iX_i^k\). The stable bilinear form is

\[
\langle\mathsf p_\lambda,\mathsf p_\mu\rangle_p
=\delta_{\lambda\mu}z_\lambda\prod_i(1-p^{\lambda_i})^{-1},
\qquad
\langle P_\lambda,P_\mu\rangle_p
=\delta_{\lambda\mu}/b_\lambda(p).
\tag{1}
\]

The stable form and its Hall–Littlewood specialization are reviewed by [Macdonald, *A new class of symmetric functions*, §1 and §3](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). The Cauchy identity in this normalization is

\[
\exp\sum_{k\ge1}\frac{1-p^k}{k}\mathsf p_k(X)\mathsf p_k(Y)
=\sum_\lambda P_\lambda(X;p)Q_\lambda(Y;p).
\tag{2}
\]

For the actual finite-unitary reference weight

\[
W_{m,p}(U)=\prod_{i,j=1}^m(1-pu_i/u_j)^{-1},
\]

the finite Hall–Littlewood constant-term norm is

\[
\int_{U(m)}W_{m,p}(U)
P_\lambda(U;p)P_\mu(U^{-1};p)\,dU
=\frac{\delta_{\lambda\mu}}
{\phi_{m-\ell(\lambda)}(p)b_\lambda(p)},
\quad\ell(\lambda),\ell(\mu)\le m.
\tag{3}
\]

Indeed, the Weyl density times \(W\) is \((1-p)^{-m}\) times the finite Hall–Littlewood density, including the multiplicity \(m_0=m-\ell(\lambda)\). Its standard constant-term norm is the reciprocal of \(\prod_{j\ge0}\phi_{m_j}(p)/(1-p)^m\), giving (3). In particular the vacuum integral is \(1/\phi_m\).

Let \(R=(N^m)\), with \(m,N\ge1\). Its finite-variable polynomial and its stable norm are

\[
P_R(U;p)=\det(U)^N,\qquad b_R(p)=\phi_m(p),
\qquad\langle P_R,P_R\rangle_p=1/\phi_m(p).
\tag{4}
\]

The equality of the stable and finite norms for this full-length rectangle is particularly useful.

## Exact first coefficient

Put \(d=mN\) and

\[
C_{m,N}(p)=[x^{mN}]G_N^{(m)}(x).
\]

The central-degree argument in batch 35 shows that only the negative-central cross factor can contribute at physical degree \(d\). Its leading covariance is \(3(1-p^k)x^k\). The radius powers cancel exactly, leaving

\[
\begin{aligned}
C_{m,N}(p)=p^{m^2}\int_{U(m)^2}&
\det(VU^{-1})^N W_{m,p}(U)W_{m,p}(V)\\
&\times[z^d]\exp\sum_{k\ge1}
\frac{3(1-p^k)z^k}{k}\mathsf p_k(U)\mathsf p_k(V^{-1})\,dU\,dV.
\end{aligned}
\tag{5}
\]

Here \(3X\) denotes the sum of three copies of an alphabet, so \(\mathsf p_k[3X]=3\mathsf p_k[X]\); it does not mean scaling each variable by 3. Apply (2) with the repeated alphabet \(3zV^{-1}\). The first unitary integral and (3) select exactly \(\lambda=R\):

\[
\int W_{m,p}(U)\det(U)^{-N}
\sum_\lambda P_\lambda(U;p)Q_\lambda[3zV^{-1};p],dU
=\frac{z^d}{\phi_m(p)}Q_R[3V^{-1};p].
\tag{6}
\]

Define the rectangular plethystic coefficient

\[
\mathcal A_{m,N}(p)
=[P_R(X;p)]\,P_R[3X;p].
\tag{7}
\]

It is the same whether computed stably or after specialization to \(m\) variables, because all \(P_\lambda\) of length greater than \(m\) specialize to zero. The second unitary projection gives the exact formulas

\[
\boxed{
C_{m,N}(p)
=\frac{p^{m^2}}{\phi_m(p)}\mathcal A_{m,N}(p)
=p^{m^2}\langle P_R[3X;p],P_R[X;p]\rangle_p.
}
\tag{8}
\]

This is a rectangular coefficient, rather than a principal specialization such as \(P_R(1,p,\ldots)\). Cauchy orthogonality eliminates one unitary integral, but it does not replace the repeated-alphabet coefficient by an evaluation product. No product evaluation of (7) is obtained here.

## Growing-rank bound for a real nome

Suppose \(0<p<1\) is fixed. The form (1) is positive definite on real symmetric functions. On homogeneous degree \(d\), the repeated-alphabet operator

\[
\Psi_3F[X]=F[3X],\qquad
\Psi_3\mathsf p_\lambda=3^{\ell(\lambda)}\mathsf p_\lambda
\]

is positive self-adjoint with spectrum in \([3,3^d]\). Applying the spectral bounds to \(P_R\), whose norm is (4), proves

\[
\boxed{
3\le\mathcal A_{m,N}(p)\le3^{mN},
\qquad
\frac{3p^{m^2}}{\phi_m(p)}
\le C_{m,N}(p)
\le\frac{p^{m^2}3^{mN}}{\phi_m(p)}.
}
\tag{9}
\]

These inequalities hold simultaneously for every \(m,N\); they do not require either rank to be fixed. If \(m/N\to\kappa>0\), then \(\phi_m(p)\to\phi_\infty(p)>0\), and

\[
\kappa^2\log p
\le\liminf N^{-2}\log C_{m,N}(p)
\le\limsup N^{-2}\log C_{m,N}(p)
\le\kappa^2\log p+\kappa\log3.
\tag{10}
\]

For any \(|x|<1/3\), the sum of the minimal-degree monomials satisfies

\[
\sum_{m\ge1}|x|^{mN}C_{m,N}(p)
\le\frac1{\phi_\infty(p)}
\frac{(3|x|)^N}{1-(3|x|)^N}.
\tag{11}
\]

Thus all minimal-degree monomials, including those from macroscopic sectors, are simultaneously suppressed at the scalar radius \(2/7\) when the nome is real. Equation (11) is not a bound on \(\sum_m|G_N^{(m)}(x)|\), because higher physical coefficients remain present.

The required nome \(p=9/10-i/4\) is complex. At that value (1) is a bilinear form, not a positive Hermitian form. Consequently (9) cannot be continued as an inequality from the real interval, and (10)–(11) make no assertion at the required complex point.

## Schur limit

At the algebraic value \(p=0\), the normalized coefficient in (7) becomes

\[
\mathcal A_{m,N}(0)
=\langle s_R[3X],s_R[X]\rangle
=\sum_{\nu\vdash mN}\frac{3^{\ell(\nu)}}{z_\nu}
\chi_R(\nu)^2.
\tag{12}
\]

Equivalently,

\[
\mathcal A_{m,N}(0)
=\sum_{\lambda\vdash mN,\,\ell(\lambda)\le3}
g(R,R,\lambda)s_\lambda(1,1,1).
\tag{13}
\]

This identifies the remaining coefficient with a three-arrow rectangular Kronecker multiplicity sum. The complementary [rectangular note](global-fredholm-hl-rectangular-36.md) obtains an explicit proportional-rank exponential lower bound directly from the identity conjugacy class and the hook product. In particular, when \(m/N\to1\),

\[
\liminf N^{-2}\log\mathcal A_{m,N}(0)
\ge\log3+2-4\log2>0.
\tag{14}
\]

This shows that the normalized rectangle coefficient can itself carry an area-scale exponent; it cannot be replaced by a rank-independent constant. The specialization \(p=0\) is an algebraic statement about (7), not a physical point of the slice \(q=x^3/p\), and the actual jet has the additional factor \(p^{m^2}\).

## Exact complete-sector trace

The Hall–Littlewood kernel also gives an exact representation retaining every physical source mode. Set

\[
a_k=\frac{\delta_k}{1-p^k}
=\frac{1-q^k}{(1-x^k)^3}-1,
\qquad b_k=a_k+1-p^{-k},
\tag{15}
\]

and for a sequence \(c=(c_k)\) define

\[
K_c(U,V^{-1})
=\exp\sum_{k\ge1}\frac{(1-p^k)c_k}{k}
\mathsf p_k(U)\mathsf p_k(V^{-1}),
\qquad
M_a(U)=K_a(U,U^{-1})^{-1}.
\tag{16}
\]

Use the radius interval \(\max(|x|,|q|)<\rho<|p|<1\) already available in batch 35, and abbreviate \(a\rho^{-}=(a_k\rho^{-k})\), \(b\rho^+=(b_k\rho^k)\). The logarithm of the rational cross factor \(L_\rho\) gives

\[
2-p^k-p^{-k}=(1-p^k)(1-p^{-k}).
\]

Combining it with the residual covariance therefore yields

\[
\begin{aligned}
G_N^{(m)}={}&p^{m^2}\rho^{mN}
\int_{U(m)^2}\det(VU^{-1})^N
W_{m,p}(U)W_{m,p}(V)M_a(U)M_a(V)\\
&\hspace{35mm}\times K_{a\rho^-}(U,V^{-1})
K_{b\rho^+}(V,U^{-1})\,dU\,dV.
\end{aligned}
\tag{17}
\]

All mode series in (17) converge absolutely on the unitary tori under the stated radius condition. No expansion in physical degree has been made.

For a literal operator trace, work on \(L^2(U(m),dU)\), let \(D_N\) multiply by \(\det(U)^N\), and define

\[
S_a(U)=\exp\left[\frac12\sum_{k\ge1}
\frac{p^k-\delta_k}{k}|\mathsf p_k(U)|^2\right].
\]

Thus \(S_a(U)^2=W_{m,p}(U)M_a(U)\), with an explicit exponential square root. Define integral operators \(\mathcal T_a,\mathcal T_b\) by the continuous kernels

\[
\mathcal T_a(U,V)=S_a(U)K_{a\rho^-}(U,V^{-1})S_a(V),
\qquad
\mathcal T_b(U,V)=S_a(U)K_{b\rho^+}(U,V^{-1})S_a(V).
\tag{18}
\]

For each finite \(m\), these operators are Hilbert–Schmidt on the compact group. Their product after the unitary determinant multipliers is trace class, and (17) becomes

\[
\boxed{
G_N^{(m)}
=p^{m^2}\rho^{mN}
\operatorname{Tr}\bigl(D_{-N}\mathcal T_aD_N\mathcal T_b\bigr).
}
\tag{19}
\]

This identity is analytic for each complete sector in the stated annulus. It is not merely a formal trace notation. No exchange with the infinite sum over \(m\) is asserted.

## What blocks the complete bound

Equation (19) retains the desired determinant shift and all complex cancellations. In the finite Hall–Littlewood basis the shift obeys

\[
D_NP_\lambda(U;p)=P_{\lambda+(N^m)}(U;p).
\tag{20}
\]

The difference between normalized finite-unitary and stable norms is also explicit:

\[
\phi_m\int W_{m,p}P_\lambda(U)P_\lambda(U^{-1})\,dU
=\frac{\theta_{m,\lambda}(p)}{b_\lambda(p)},
\qquad
\theta_{m,\lambda}(p)=\frac{\phi_m(p)}{\phi_{m-\ell(\lambda)}(p)}.
\tag{21}
\]

For \(0<p<1\), \(\phi_\infty(p)\le\theta_{m,\lambda}(p)\le1\), uniformly in \(m,\lambda\). Thus the finite-length norm correction alone does not create an area-scale loss in the real-nome case.

The unresolved factors are \(M_a(U)\) and \(M_a(V)\), together with the reverse kernel. Their expansions contain both positive and negative central degrees, so the first unitary integral no longer selects a single rectangle. A bound which simply takes absolute values in (17) returns a quadratic-in-\(m\) source cost of the type already present in batch 35. The Hilbert–Schmidt inequality applied to (19) is valid, but no estimate of its two norms giving the required macroscopic suppression at \(p=9/10-i/4\) has been proved here.

Consequently the exact reduction (8), the real-nome bound (9), and the complete trace (19) are useful algebraic progress, but they do not close the large-sector tail. The needed next result is a bound on the **complete shifted trace** retaining the self-multiplier cancellation at the required complex nome, uniformly when \(m/N\) stays positive.
