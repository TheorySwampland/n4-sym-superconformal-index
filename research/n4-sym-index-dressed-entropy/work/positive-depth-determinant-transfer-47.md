# Positive-depth determinant transfer and parity contraction

Date: 2026-10-25. Batch 47. The complete physical source at positive terminating depth is an exact finite product of elliptic determinant ratios multiplying the Schur current. At depth one and the scalar wall, its relative determinant is a parity compression of a positive Gram matrix on a real parameter annulus. This gives a genuine cancellation of the full determinant ratio before taking absolute values, including an exact reduction after antipodal pairs are imposed.

The real-annulus estimate is not a joint coefficient-norm estimate. In particular the inverse determinant cannot be separately bounded on the complex coefficient torus by this argument. The actual positive-depth carrier bound remains open.

The [entry](../ENTRY.md) was reread in full. Inputs are the complete physical single-letter function and the Frobenius identity in [the Schur carrier proof](schur-complete-polar-carrier-bound-46.md). No old calculation was rerun, and no numerical scan or independent review was used.

## Full physical relative factor

Write

\[
u=p^{a+1},\qquad
t=p^{-a}\tau,\qquad
\tau=-s,\qquad q=\tau z,\qquad h=1-s^2,
\qquad a\ge1.
\tag{1}
\]

The nome \(q\) is the physical balanced nome, and \(z\) is the complete transverse source. Let \(f_{a,n}\) be the corresponding single-letter function. Direct finite geometric summation gives

\[
\boxed{
f_{a,n}-f_{0,n}
=\sum_{b=1}^{a}
(\tau^np^{-bn}-p^{bn})
\frac{1-z^n}{1-q^n}.
}
\tag{2}
\]

Here \(f_{0,n}=(\tau^n+z^n-2q^n)/(1-q^n)\) is the complete Schur letter; no transverse truncation is made in (2).

Use \(\vartheta(x;q)=(x;q)_\infty(q/x;q)_\infty\), and set

\[
\Pi_N(x;Z)=\prod_{i,j=1}^{N}\vartheta(xZ_i/Z_j;q).
\tag{3}
\]

Plethystic exponentiation of (2), followed by reindexing \(i,j\), proves the exact full relative factor

\[
\boxed{
\mathcal V_{a,N}(\tau,p,z;Z)
=\prod_{b=1}^{a}
\frac{\Pi_N(p^b;Z)}
{\Pi_N(\tau p^{-b};Z)}.
}
\tag{4}
\]

For example a single summand in (2) gives
\[
\prod_{i,j}
\frac{(p^bZ_i/Z_j;q)_\infty(qp^{-b}Z_i/Z_j;q)_\infty}
{(\tau p^{-b}Z_i/Z_j;q)_\infty(zp^bZ_i/Z_j;q)_\infty},
\]
which is the \(b\)-th quotient in (4). This also includes the diagonal \(i=j\) factors.

Therefore the actual \(U(N)\) current is the Schur integrand with the insertion \(F\mathcal V_{a,N}\). For \(SU(N)\), the complete relative abelian factor

\[
\prod_{b=1}^{a}
\frac{\vartheta(p^b;q)}{\vartheta(\tau p^{-b};q)}
\tag{5}
\]

must be divided out exactly once. Equations (4)--(5) first hold in a common original convergence chamber and then hold by meromorphic continuation. They neither reassign a contour at the wall nor select individual contact components.

## Finite determinant transfer

For a generic auxiliary parameter \(\eta\), let

\[
K_\eta(x;q)=
\sum_{n\in\mathbb Z}\frac{x^n}{1-\eta q^n}
=(q;q)_\infty^2
\frac{\vartheta(\eta x;q)}
{\vartheta(\eta;q)\vartheta(x;q)},
\qquad
D_\eta(x;Z)=\det[K_\eta(xZ_i/Z_j;q)]_{i,j=1}^{N}.
\tag{6}
\]

Put \(C_N=\binom N2\). In the theta convention above, Frobenius gives

\[
D_\eta(x;Z)=
x^{C_N}\frac{\vartheta(\eta x^N;q)}{\vartheta(\eta;q)}
(q;q)_\infty^{2N}
\frac{\prod_{i\ne j}\vartheta(Z_i/Z_j;q)}
{\Pi_N(x;Z)}.
\tag{7}
\]

Consequently

\[
\boxed{
\frac{\Pi_N(p^b;Z)}{\Pi_N(\tau p^{-b};Z)}
=
\left(\frac{p^{2b}}{\tau}\right)^{C_N}
\frac{\vartheta(\eta p^{bN};q)}
{\vartheta(\eta\tau^Np^{-bN};q)}
\frac{D_\eta(\tau p^{-b};Z)}{D_\eta(p^b;Z)}.
}
\tag{8}
\]

At \(a=1\), combining (8) with the Schur determinant gives a complete finite representation proportional to

\[
D_\xi(\tau;Z)\,
\frac{D_\eta(\tau/p;Z)}{D_\eta(p;Z)},
\tag{9}
\]

where the Schur auxiliary phase \(\xi\) and the relative auxiliary phase \(\eta\) may be chosen independently. All scalar factors are explicitly given by (8) and the Schur prefactor.

When the same auxiliary phase is used, (9) can equivalently be written as the determinant of the finite matrix product
\[
K_\eta(\tau r)\,K_\eta(pr)^{-1}\,K_\eta(\tau p^{-1}r).
\]
This equality is interpreted first where the inverse exists and then meromorphically. Apparent collision singularities in the inverse are canceled in the full theta quotient (4). The representation does not authorize dropping a zero of its denominator determinant or estimating the inverse independently.

## Whole determinant contraction on a real annulus

There is a useful domain where the relative determinant has an exact Hilbert-space interpretation. Assume

\[
0<q<p<1,\qquad \tau=-1,\qquad |Z_i|=1,
\tag{10}
\]

and take \(\eta=-1\). Define

\[
G_{ij}=K_{-1}(pZ_i/Z_j;q),\qquad
H_{ij}=K_{-1}(-pZ_i/Z_j;q).
\tag{11}
\]

Their Fourier expansions converge absolutely because \(q<p<1\). The weights

\[
w_n=\frac{p^n}{1+q^n},\qquad n\in\mathbb Z,
\tag{12}
\]

are positive and summable. Hence \(G\) is the Gram matrix of the vectors
\[
v(Z_i)=(\sqrt{w_n}Z_i^n)_{n\in\mathbb Z},
\]
and \(H\) inserts the unitary self-adjoint parity operator
\[
(\mathsf Pv)_n=(-1)^nv_n.
\]
For distinct gauge variables \(G\) is positive definite. Thus

\[
-G\le H\le G,
\qquad
\boxed{\left|\frac{\det H}{\det G}\right|\le1.}
\tag{13}
\]

This bounds the ratio after its full determinant cancellation. It is not a product of separate entry bounds.

The Kronecker reflection identity is
\[
K_\eta(x^{-1};q)=-K_{\eta^{-1}}(x;q).
\]
At \(\eta=-1\), it gives
\[
D_{-1}(-p^{-1};Z)=(-1)^N\det H.
\]
Together with \(\vartheta(x^{-1};q)=-x^{-1}\vartheta(x;q)\), equation (8) therefore becomes

\[
\boxed{
\mathcal V_{1,N}(-1,p,z;Z)
=(-1)^{C_N}p^{N^2}\chi_N(p,q)
\frac{\det H}{\det G},
}
\tag{14}
\]

where \(z=-q\) in (10), and

\[
\chi_N(p,q)=
\begin{cases}
1,&N\ \text{even},\\[2pt]
\vartheta(-p^N;q)/\vartheta(p^N;q),&N\ \text{odd}.
\end{cases}
\tag{15}
\]

Thus, for even rank,

\[
\boxed{
|\mathcal V_{1,N}(-1,p,-q;Z)|\le p^{N^2}
\quad(0<q<p<1,\ |Z_i|=1).
}
\tag{16}
\]

For odd rank, the same argument retains the complete scalar factor \(|\chi_N|\). Its apparent singularities must not be interpreted as uncanceled poles of the original quotient: zeros of the determinant compression can cancel them. Formula (14), rather than its separately bounded factors, is the meromorphic identity.

Gauge collisions are handled by continuation of the original theta quotient. For even rank the bound (16) persists at every removable collision limit. This is an exact statement about the full relative gauge factor at the wall.

## Antipodal compression

Now impose \(j\) distinct antipodal pairs and \(n=N-2j\) remaining gauge variables. The span \(S_0\) of the paired evaluation vectors is invariant under \(\mathsf P\), because
\[
v(-y)=\mathsf Pv(y).
\]
It has \(j\) even and \(j\) odd parity directions. Inside the full evaluation span, decompose orthogonally as
\[
S=S_0\oplus S_1,\qquad \dim S_1=n.
\]

Since \(\mathsf P\) preserves \(S_0\), its compression to \(S\) is block diagonal with respect to this decomposition. Let \(B_n\) be its compression to \(S_1\). Then

\[
\boxed{
\frac{\det H}{\det G}=(-1)^j\det B_n,
\qquad B_n=B_n^*,\qquad \|B_n\|\le1.
}
\tag{17}
\]

This is a genuine finite transfer on the surviving \(n\)-dimensional subspace. The orthogonal projection defining \(B_n\) depends on all pair centers and on \(p,q\); it is not asserted to be the ordinary rank-\(n\) Macdonald or Schur kernel.

For a fully paired even alphabet, \(n=0\). Since \(C_N+j\) is then even, equations (14)--(17) give

\[
\mathcal V_{1,N}=p^{N^2}.
\tag{18}
\]

This recovers the constant pair-interaction cancellation while retaining the whole determinant mechanism. For partial pairing, the remaining factor is a contraction determinant in the real annulus.

## Limitation for the actual carrier norm

Equations (8)--(9) are identities for the complete physical current and preserve its original continuation. Equations (13)--(18) give a norm only on the real annulus (10), where the Fourier weights are positive.

On the complex \(p,q\) tori used to extract joint coefficients, those weights are complex. The denominator \(D_\eta(p;Z)\) is no longer a positive Gram determinant, and the whitening argument behind (13) does not apply. A bound on a real radial set does not bound the required joint coefficient norm. Nor does (17) by itself identify the actual reduced polar functional with integration against a bounded compact measure.

Normal derivatives are a separate issue: away from \(\tau=-1\), reflection replaces the parity kernel by a shifted kernel such as \(K_{-1}(-p/s)\). The exact wall contraction does not automatically bound all \(O(N)\) required normal derivatives after completion.

The companion [sparse-jet calculation](macdonald-paired-color-defect-47.md) cancels the paired dressing before expanding those normal derivatives and isolates only \(O(N)\) active defect factors. That reduction and the determinant transfer above are complementary exact mechanisms. The remaining task is to bound their completed complex carrier, including the residual core current and colored-flow multipliers. No actual positive-depth coefficient bound or independent-\(u\) extension is claimed here.
