# Analytic continuation of the Macdonald insertion

Date: 2026-10-23. At each fixed rank, the universal finite-insertion denominator also clears analytic gauge insertions that are holomorphic on a sufficiently wide annulus. The proof gives an exponential bound in the character weight, using a finite triangular recurrence on one large parameter circle and the maximum principle. A single circle can enclose the complete continuation path from the physical inside domain to the antipodal wall, so the resulting analytic functional continues the original physical integral. No compactness assertion about a family of transported gauge contours is required.

The annulus width and all constants below may depend on rank. This result supplies a local analytic continuation theorem; it does not supply a large-rank entropy bound.

## Setting and claim

Fix \(N\ge2\), \(0<p<1\), and the physical axis moment \(\mathcal M_N^G\) for \(G=SU(N)\) or \(U(N)\), as defined in [the finite-insertion denominator theorem](macdonald-universal-insertion-denominator-34.md). Its clearing factors are

\[
\mathcal D_N^{SU}(t;p)=\prod_{j=2}^N(t^j;p)_\infty,
\qquad
\mathcal D_N^U(t;p)=\prod_{j=1}^N(t^j;p)_\infty.
\tag{1}
\]

For every finite \(T_0\), there are constants \(R_*(N,p,T_0)>1\) and \(C(N,p,T_0,R)<\infty\) such that the following holds whenever \(R>R_*\). Let \(F(Z)\) be symmetric and invariant under common rotation of the \(N\) gauge variables, and holomorphic on a neighborhood of the closed polyannulus

\[
\mathbb A_R^N
=\{Z\in(\mathbb C^*)^N:R^{-1}\le|z_i|\le R\text{ for every }i\}.
\tag{2}
\]

Then the functional initially defined by the physical integral for \(|t|<1\) has a meromorphic continuation satisfying

\[
\boxed{
\sup_{|t|\le T_0}
\left|\mathcal D_N^G(t;p)\,\mathcal M_N^G[F](t;p)\right|
\le C(N,p,T_0,R)\,\|F\|_{\mathbb A_R^N}.
}
\tag{3}
\]

The cleared functional is holomorphic in \(t\). For an insertion \(F(t,s;Z)\) holomorphic jointly in parameters \((t,s)\) and the same annulus, with locally uniform bounds there, the cleared functional is jointly holomorphic in \((t,s)\). It suffices that the insertion be defined on the parameter domain under consideration; the proof's large parameter disk is used to bound the individual moments.

## Finite recurrence

Let \(\lambda=(\lambda_1,\ldots,\lambda_N)\) be a dominant integral weight with \(\sum_i\lambda_i=0\), and write

\[
\overline C_\lambda(p,t)=C_\lambda(p,t)/C_0(p,t).
\]

Use the first fundamental minuscule coweight of \(A_{N-1}\), so \(\langle\lambda,\omega_1\rangle=\lambda_1\). Stembridge's [Theorem 3.3, printed page 17](https://public.websites.umich.edu/~jrs/papers/gradmult.pdf#page=17), gives

\[
\sum_{\mu\le\lambda}B_{\lambda\mu}(p,t)\overline C_\mu(p,t)=0,
\qquad
B_{\lambda\mu}(p,t)
=A_{\lambda\mu}(t)-p^{\lambda_1}t^{N-1}A_{\lambda\mu}(t^{-1}).
\tag{4}
\]

Here \(A_{\lambda\mu}\) is the Weyl-character expansion obtained from the finite antisymmetrized product over

\[
\Psi^+=\{e_1-e_j:2\le j\le N\}.
\]

If \(k\) is the multiplicity of the largest coordinate \(\lambda_1\), the diagonal in this specialization is

\[
B_{\lambda\lambda}(p,t)
=(1-p^{\lambda_1}t^{N-k})[k]_t,
\qquad
[k]_t=1+t+\cdots+t^{k-1}.
\tag{5}
\]

For nonzero \(\lambda\), one has \(\lambda_1\ge1\) and \(1\le k\le N-1\). Formula (5) follows directly from the source's diagonal expression: the parabolic Poincaré quotient is \([k]_t\), and the first coordinate of \(\eta(\lambda)\) is \(N-k\).

Expanding the finite product defining \(A\), each subset \(\Theta\subseteq\Psi^+\) contributes \((-t)^{|\Theta|}\) times a Weyl character after antisymmetrization. A singular weight gives zero; otherwise the contribution is one character with a sign. Thus, on \(|t|=T\),

\[
\sum_\mu|A_{\lambda\mu}(t)|\le(1+T)^{N-1},
\qquad
\sum_\mu|t^{N-1}A_{\lambda\mu}(t^{-1})|\le(1+T)^{N-1}.
\tag{6}
\]

The number of possible terms and their total coefficient bound are independent of \(\lambda\). Since \(p^{\lambda_1}\le1\),

\[
\sum_\mu|B_{\lambda\mu}(p,t)|\le L_T,
\qquad L_T=2(1+T)^{N-1}.
\tag{7}
\]

## One circle and an exponential weight bound

Choose \(T>\max(1,T_0)\) such that

\[
T\ne p^{-a/b}
\qquad(a\ge1,\ 1\le b\le N-1).
\tag{8}
\]

The forbidden radii form a locally finite set, so this choice is always possible. On \(|t|=T\), the diagonal (5) has a positive lower bound independent of \(\lambda\). To make that assertion explicit, choose \(A\ge1\) with \(p^AT^{N-1}\le1/2\) and set

\[
\begin{aligned}
\delta_p&=\min\left\{\frac12,
\ |1-p^aT^b|:
1\le a<A,\ 1\le b\le N-1\right\}>0,\\
\delta_T&=\delta_p\frac{T-1}{T+1}>0.
\end{aligned}
\tag{9}
\]

An empty finite subset in this minimum is omitted. The reverse triangle inequality gives \(|1-p^at^b|\ge\delta_p\), and

\[
|[k]_t|=\left|\frac{t^k-1}{t-1}\right|
\ge\frac{T^k-1}{T+1}\ge\frac{T-1}{T+1}.
\]

Consequently \(|B_{\lambda\lambda}(p,t)|\ge\delta_T\) on the whole circle.

Define the integral root height

\[
H(\lambda)=\sum_{i=1}^{N-1}\sum_{j=1}^{i}\lambda_j
=\langle\lambda,\rho\rangle,
\qquad
\rho_i=(N+1-2i)/2.
\tag{10}
\]

For dominant root-lattice weights, \(H\ge0\), and \(\mu<\lambda\) implies \(H(\mu)\le H(\lambda)-1\). Put

\[
K_T=\max\{1,L_T/\delta_T\}.
\]

Starting from \(\overline C_0=1\), equations (4), (7), and (9) give induction on height:

\[
\boxed{
\sup_{|t|=T}|\overline C_\lambda(p,t)|
\le K_T^{H(\lambda)}.
}
\tag{11}
\]

Indeed the right side of the solved recurrence is at most \((L_T/\delta_T)\max_{\mu<\lambda}|\overline C_\mu|\). The bounded row sum already includes all lower weights, so no extra factor growing with the number of weights is introduced.

Now define the cleared character moment

\[
E_\lambda^{SU}(t)=\mathcal D_N^{SU}(t;p)C_\lambda(p,t).
\tag{12}
\]

The finite-insertion theorem proves that \(E_\lambda^{SU}\) is entire in \(t\). Moreover,

\[
E_0^{SU}(t)=\prod_{e=1}^{N-1}(pt^e;p)_\infty,
\qquad
M_T=\prod_{e=1}^{N-1}\prod_{r\ge1}(1+p^rT^e)<\infty
\tag{13}
\]

bounds \(|E_0^{SU}|\) on the circle. Multiplying (11) by \(E_0^{SU}\) and applying the maximum principle gives

\[
\boxed{
\sup_{|t|\le T}|E_\lambda^{SU}(t)|
\le M_TK_T^{H(\lambda)}
\le M_T\tau_T^{\|\lambda\|_1},
\qquad
\tau_T=K_T^{(N-1)/2}.
}
\tag{14}
\]

The last inequality uses \(H(\lambda)\le (N-1)\|\lambda\|_1/2\). The same bound holds for the dual weight \(\lambda^*=(-\lambda_N,\ldots,-\lambda_1)\). For \(U(N)\), the cleared central-charge-zero moment has the additional constant factor \((p;p)_\infty\), so the conclusion is unchanged.

The use of the maximum principle is essential: the recurrence is bounded on a nonresonant circle, while the universal denominator makes its moment holomorphic throughout the enclosed disk, including every resonant point inside it.

## Analytic character summation

Write the Laurent expansion of the insertion as

\[
F(Z)=\sum_{\nu\in\mathbb Z^N}f_\nu Z^\nu.
\]

Common-rotation invariance restricts its support to \(\sum_i\nu_i=0\). Cauchy's estimate on the polyannulus gives

\[
|f_\nu|\le \|F\|_{\mathbb A_R^N}R^{-\|\nu\|_1}.
\tag{15}
\]

Let \(F=\sum_\lambda a_\lambda\chi_\lambda\), with dominant root-lattice weights indexing the characters. Set \(\delta=(N-1,N-2,\ldots,0)\). Multiplication by the Weyl denominator gives the finite coefficient formula

\[
a_\lambda
=\sum_{w\in S_N}\operatorname{sgn}(w)
f_{\lambda+\delta-w\delta}.
\tag{16}
\]

Because \(\delta-w\delta=\rho-w\rho\), equations (15)–(16) imply

\[
|a_\lambda|
\le N!R^{2\|\rho\|_1}\|F\|_{\mathbb A_R^N}
R^{-\|\lambda\|_1}.
\tag{17}
\]

The character expansion agrees with \(F\) on the compact group: character dimensions grow only polynomially with the highest weight at fixed rank, so the exponentially decaying coefficients give uniform convergence there.

If \(R>\tau_T\), combine (14) and (17). With \(r=\tau_T/R<1\),

\[
\begin{aligned}
\sum_\lambda|a_\lambda E_{\lambda^*}^{SU}(t)|
&\le M_TN!R^{2\|\rho\|_1}
\|F\|_{\mathbb A_R^N}
\sum_\lambda r^{\|\lambda\|_1}\\
&\le M_TN!R^{2\|\rho\|_1}
\left(\frac{1+r}{1-r}\right)^N
\|F\|_{\mathbb A_R^N}.
\end{aligned}
\tag{18}
\]

The second inequality only enlarges the summation to all of \(\mathbb Z^N\). Thus

\[
\mathcal E_N^{SU}[F](t)
:=\sum_\lambda a_\lambda E_{\lambda^*}^{SU}(t)
\tag{19}
\]

converges normally for \(|t|\le T\), proves (3), and defines a continuous analytic-insertion functional. Its \(U(N)\) version has the same bound multiplied by \((p;p)_\infty\).

For jointly holomorphic insertions \(F(t,s;Z)\), their coefficients (16) are jointly holomorphic. On compact parameter sets, the same estimate (18) is a common summable majorant. The Weierstrass theorem therefore makes (19) jointly holomorphic in \((t,s)\).

## Identification with physical continuation

For \(|t|<1\), the character expansion converges uniformly on the original compact gauge cycle, and the physical axis kernel is bounded there. Termwise integration is valid and gives

\[
\mathcal E_N^G[F](t)
=\mathcal D_N^G(t;p)\mathcal M_N^G[F](t;p)
\tag{20}
\]

on a nonempty original domain. Therefore \(\mathcal E_N^G[F]/\mathcal D_N^G\) is the meromorphic continuation of that same physical integral.

For a parameter-dependent insertion, choose \(T_0\) to contain a compact \(t\)-path from the original domain to the target wall, and require the insertion to be holomorphic on one common annulus along a connected neighborhood of that path. The one-circle bound above applies simultaneously to the entire path. Equation (20) fixes the continuation by overlap, including the physical crossed-residue contribution implicit in analytic continuation.

At \(t_0=-p^{-a}\), the denominator (1) is \(h^{\lfloor N/2\rfloor}\) times a nonvanishing holomorphic factor, where \(h=1-p^{2a}t^2\). Consequently every such analytic insertion satisfies

\[
\boxed{
h^{\lfloor N/2\rfloor}\mathcal M_N^G[F](t(h);p)
\quad\text{is jointly holomorphic in }h\text{ and the insertion parameters.}
}
\tag{21}
\]

For the physical index, the additional plethystic source can be treated as \(F\). Its joint holomorphy and normal convergence on this prescribed finite annulus are established in the small scalar chart \((u,z=x_3)\) in [the physical joint-germ application](double-scalar-joint-germ-pole-clearing-34.md), where equation (21) supplies the required joint local pole bound directly. The physical source is not replaced or modified, and an original finite polynomial filter can multiply it without changing the conclusion. The \(SU(N)\) application uses the adjoint character with its scalar component removed, equivalently dividing the full physical abelian index exactly once.

## Local variation of the first nome

The result is locally uniform for complex \(p\) near any fixed \(p_0\in(0,1)\). Choose the circle radius \(T\) using \(p_0\), then choose a sufficiently small closed neighborhood \(P\) of \(p_0\) with \(0<|p|\le r_p<1\). For all sufficiently large integers \(a\), \(|p|^aT^{N-1}\le1/2\) uniformly on \(P\). The remaining factors \(1-p^at^b\) form a finite collection, nonvanishing on \(\{p_0\}\times\{|t|=T\}\); shrinking \(P\) preserves a common positive lower bound. The row bound (7) still holds, while (13) is bounded using \(r_p\) in place of \(p\). Hence one \(K_T\), \(M_T\), and annulus radius work for all \(p\in P\).

The cleared character moments are jointly holomorphic in \((p,t)\) for \(|p|<1\): the finite-denominator cancellation expresses each as a polynomial times a finite collection of normally convergent infinite products. The character sum is therefore jointly holomorphic in \((p,t,s)\) whenever the insertion is. With

\[
t=-p^{-a}(1-h)^{1/2},
\]

the even factors of \(\mathcal D_N^G\) still vanish simply in \(h\), and the remaining factor is a holomorphic unit near \((h,p)=(0,p_0)\). Thus (21) also holds jointly in the first nome: the physical application gives a cleared germ holomorphic in \((h,p,u,x_3)\) near \((0,p_0,0,0)\), with a neighborhood that may depend on \(N\).
