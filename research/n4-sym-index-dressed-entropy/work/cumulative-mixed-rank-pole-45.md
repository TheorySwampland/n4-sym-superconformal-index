# First mixed rank pole from an actual source insertion

Date: 2026-10-25. Batch 45, baseline fd973bf. The exploration entry was reread in full. This note computes the first additional rank pole when the two-axis reference receives an independent first-mode insertion. The pole is at \(\zeta=(tu)^{-1}\). At radial level two it must be grouped with the poles at \(t^{-2}\) and \(u^{-2}\), producing a second divided difference. An explicit remaining-contour count retains a finite physical-window cutoff for this one insertion.

This is a first-mode coupling identity, not a proof that all insertions of the full plethystic physical source have the same pole structure or height deficit. No numerical computation is used.

## Source convention

Write the original letter in the Hall–Littlewood form

$$
f_k=t^k+(1-t^k)g_k,
\qquad
g_k=u^k+(1-u^k)h_k.
\tag{1}
$$

Here the \(h_k\) are initially independent source parameters. Define the first-mode deformation by

$$
h_1=\varepsilon,
\qquad h_k=0\quad(k\ge2).
\tag{2}
$$

It inserts \((1-t)(1-u)|\operatorname{Tr}U|^2\) in the rank-\(N\) integral. It does not impose an Adams relation \(h_k=h_1^k\).

For the complete index the actual substitution is

$$
h_k
=1-\frac{1-v^k}{(1-p^k)(1-q^k)}
=\frac{v^k-p^k-q^k+(pq)^k}{(1-p^k)(1-q^k)},
\qquad pq=tuv.
\tag{3}
$$

The result below identifies the coefficient of the independent parameter \(h_1\) before (3). All higher modes and mixed products of the \(h_k\) remain required after that substitution. In particular, a truncation in the number of independent source insertions is not automatically a truncation in the balanced physical charge lattice.

Let \(\Psi_g p_k=g_kp_k\), let \(\mathsf D\) denote homogeneous degree, and let \(L_\zeta\) act on a Hall–Littlewood polynomial by

$$
L_\zeta P_\lambda=\zeta^{\ell(\lambda)}P_\lambda.
\tag{4}
$$

The exact rank-generating expression is

$$
\Xi(\zeta;h)
:=\sum_{N\ge0}Z_N[h]\zeta^N
=\frac1{(\zeta;t)_\infty}
\operatorname{Tr}(\Psi_gL_\zeta).
\tag{5}
$$

At \(h=0\), \(\Psi_g=u^{\mathsf D}\), and

$$
A_0(\zeta)=\operatorname{Tr}(u^{\mathsf D}L_\zeta)
=\frac1{(\zeta u;u)_\infty},
\qquad
\Xi_0(\zeta)=\frac1{(\zeta;t)_\infty(\zeta u;u)_\infty}.
\tag{6}
$$

## Exact multiplicity trace

The first variation of the scaling operator is

$$
[\varepsilon]\Psi_g
=\frac{1-u}{u}\,u^{\mathsf D}p_1\partial_{p_1}.
\tag{7}
$$

To calculate its trace in (5), use the monic Hall–Littlewood basis \(P_\lambda(\,·\,;t)\). Write \(m_r=m_r(\lambda)\) for the number of parts equal to \(r\), and \([m]_t=(1-t^m)/(1-t)\). The one-box Pieri coefficient for adding a box that creates a part of size \(r\) is \([m_r(\lambda)]_t\). Stable Hall–Littlewood adjointness then gives

$$
\partial_{p_1}P_\lambda
=\sum_{\substack{r\ge1\\m_r>0}}d_r(\lambda)P_{\lambda-\square_r},
\quad
d_1(\lambda)=1,
\quad
d_r(\lambda)=1-t^{m_{r-1}+1}\quad(r\ge2).
\tag{8}
$$

For completeness, the stable norm is \(\langle P_\lambda,P_\lambda\rangle=1/b_\lambda\), where \(b_\lambda=\prod_{r\ge1}(t;t)_{m_r}\), and the adjoint of multiplication by \(p_1\) is \((1-t)^{-1}\partial_{p_1}\). If a box creates a part of size \(r\ge2\), the norm ratio is
\(b_{\lambda-\square_r}/b_\lambda=(1-t^{m_{r-1}+1})/(1-t^{m_r})\); multiplying by \((1-t)[m_r]_t\) gives (8). For \(r=1\), only the factor \((1-t^{m_1})^{-1}\) occurs, giving one.

Hence the diagonal coefficient of \(p_1\partial_{p_1}\) is

$$
d_\lambda
=[m_1]_t
+\sum_{r\ge2}[m_r]_t(1-t^{m_{r-1}+1}).
\tag{9}
$$

Under the trace weight \(u^{|\lambda|}\zeta^{\ell(\lambda)}\), the multiplicities are independent geometric variables with parameters \(a_r=\zeta u^r\). Dividing the trace by \(A_0\) therefore gives

$$
\frac{\operatorname{Tr}(u^{\mathsf D}L_\zeta p_1\partial_{p_1})}{A_0(\zeta)}
=\frac{a_1}{1-ta_1}
+(1-t)\sum_{r\ge2}\frac{a_r}{(1-ta_r)(1-ta_{r-1})}.
\tag{10}
$$

The last sum telescopes because \(a_r=ua_{r-1}\):

$$
\frac{a_r}{(1-ta_r)(1-ta_{r-1})}
=\frac{u}{t(1-u)}
\left[\frac1{1-ta_{r-1}}-\frac1{1-ta_r}\right].
\tag{11}
$$

The resulting rational identity, continued to removable values such as \(t=0\), is

$$
\boxed{
\operatorname{Tr}(u^{\mathsf D}L_\zeta p_1\partial_{p_1})
=A_0(\zeta)
\frac{\zeta u(1-tu)}{(1-u)(1-tu\zeta)}.
}
\tag{12}
$$

Combining (5), (7), and (12) proves

$$
\boxed{
[\varepsilon]\Xi(\zeta;\varepsilon)
=\Xi_0(\zeta)\,
\frac{\zeta(1-tu)}{1-tu\zeta}.
}
\tag{13}
$$

This is an actual new pole of the contracted rank-generating expression. A procedure that retains only \(\zeta=t^{-a},u^{-a}\) would omit it.

## Normalized current and complete level-two grouping

Let \(S=(t;t)_\infty(u;u)_\infty\), as in [the paired-residue construction](cumulative-paired-giant-shell-45.md). The stable factor for (2) is exactly \(Z_\infty(\varepsilon)=S^{-1}(1-\varepsilon)^{-1}\). Thus, for

$$
J_N=[\varepsilon]\frac{Z_N[\varepsilon]}{Z_\infty[\varepsilon]},
\tag{14}
$$

equation (13) simplifies to

$$
\boxed{
\sum_{N\ge0}J_N\zeta^N
=-S\,\Phi(\zeta),
\qquad
\Phi(\zeta)
=\frac1{1-tu\zeta}
\prod_{j\ge1}\frac1{(1-t^j\zeta)(1-u^j\zeta)}.
}
\tag{15}
$$

The rank pole at one has canceled. At radial level \(a\), the complete set of inverse pole locations is

$$
\mathcal X_a=
\begin{cases}
\{t^a,u^a\},&a\ne2,\\
\{t^2,tu,u^2\},&a=2.
\end{cases}
\tag{16}
$$

Factor \(\Phi(\zeta)=Q_a(\zeta)\prod_{x\in\mathcal X_a}(1-\zeta x)^{-1}\), and put \(s_a=|\mathcal X_a|\). The complete level contribution is

$$
\boxed{
\mathcal J_{a,N}
=-S\sum_{x\in\mathcal X_a}
\frac{x^{N+s_a-1}Q_a(x^{-1})}
{\prod_{y\in\mathcal X_a,\,y\ne x}(x-y)}.
}
\tag{17}
$$

All lower-level factors in \(Q_a\) are inverted before radial expansion; all higher-level factors retain their forward geometric expansion. Formula (17) is the divided difference of order \(s_a-1\) of \(z^{N+s_a-1}Q_a(z^{-1})\). Integer-power divided differences are finite Laurent polynomials, so each radial coefficient extends through every collision in (16). In particular, level two requires the second divided difference of all three nodes. Pairing only \(t^2\) with \(u^2\) is insufficient.

## First-insertion remainder

The same rank-contour construction gives a finite-window statement for this current. For \(K\ge2\), after all levels through \(K\) are crossed, the outer expansion of \(\Phi\) is

$$
\begin{aligned}
\Phi^{[K]}(\zeta)
={}&-\zeta^{-(2K+1)}(tu)^{-K(K+1)/2-1}
\frac1{1-\zeta^{-1}(tu)^{-1}}\\
&\times\prod_{j=1}^{K}
\frac1{(1-\zeta^{-1}t^{-j})(1-\zeta^{-1}u^{-j})}
\prod_{j=K+1}^{\infty}
\frac1{(1-\zeta t^j)(1-\zeta u^j)}.
\end{aligned}
\tag{18}
$$

Define \(\mathcal R_{K,N}=-S[\zeta^N]\Phi^{[K]}\). If \(A\) and \(B\) count low and high occupations, respectively, then \(B-A-(2K+1)=N\). Every low occupation has degree at least \(-K\), including the mixed factor of degree \(-2\); every high occupation has degree at least \(K+1\). Consequently

$$
\boxed{
\operatorname{ord}_\rho\mathcal R_{K,N}
\ge(K+1)(N+K+1)-2,
\qquad K\ge2.
}
\tag{19}
$$

For \(K=1\), only the two degree-one factors are inverted and the mixed factor remains forward; the same count gives \(\operatorname{ord}_\rho\mathcal R_{1,N}\ge2N+2\), which agrees with (19). Before any crossing, \(J_N\) has degree at least \(N\). The exact contour identity is

$$
J_N=\sum_{a=1}^{K}\mathcal J_{a,N}+\mathcal R_{K,N}.
\tag{20}
$$

If \(\varepsilon\) is assigned scalar degree one, then \(\varepsilon\mathcal R_{K,N}\) begins at degree \((K+1)(N+K+1)-1\) for \(K\ge1\). Thus a finite radial window of this one-insertion expression still uses only \(O(H/N)\) levels. This height assignment is a bookkeeping convention for the independent insertion (2); after the physical substitution (3), its actual monomials carry their own physical weights.

Equations (13), (17), and (19) establish the first mixed pole, its collision-preserving regrouping, and its remaining-contour order. No classification of the pole current or height deficit for arbitrary products of the \(h_k\) is inferred from this calculation.
