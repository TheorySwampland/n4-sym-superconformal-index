# Fixed-color Wronskian and Darboux obstruction

Date: 2026-10-25. Batch 44. Fixing one color polynomial gives an exact scalar differential equation, but its usual reduction-of-order and first-order Darboux operations do not stay in the stationary two-color polynomial family. The obstruction is explicit: the second scalar solution has nonzero logarithmic residues at every root of the fixed color when \(\lambda\ne0\), and the Darboux partner acquires double poles at every cell root. This identifies a limitation of a direct polynomial-reproduction route; it does not exclude a transformation involving both colors or a larger differential-operator family.

The derivation uses the stationary equation underlying the [full coefficient pencil](finite-beta-quasipolynomial-bloch-pencil-38.md). It is analytic and uses no computation or branch scan. No Bloch nonvanishing statement follows from the scalar equation alone.

## Scalar equation with one color fixed

Let \(A,B\) have degrees \(n,k\), let \(l=n+k\), and assume that \(P=AB\) has distinct nonzero roots. The stationary equation is

\[
zP''-(l-1)P'+\lambda(kA'B-nAB')=0.
\tag{1}
\]

Since \(kA'B-nAB'=lA'B-nP'\), set
\(\gamma=l-1+\lambda n\) and rewrite it as

\[
\boxed{
L_A P=0,\qquad
L_A=\partial_z^2-\frac\gamma z\partial_z
+\frac{\lambda l}{z}\frac{A'}A.
}
\tag{2}
\]

Equivalently, the equation for the unfixed factor is

\[
B''+\left(2\frac{A'}A-\frac\gamma z\right)B'
+\left(\frac{A''}A-
\frac{l-1-\lambda k}{z}\frac{A'}A\right)B=0.
\tag{3}
\]

All coefficients in (2) are prescribed by \(A\). Its finite nonzero singularities occur at the roots of \(A\); roots of \(B\) are ordinary points of the scalar equation. The two local exponents at a simple root of \(A\) are zero and one, with a resonant logarithm in the second solution as computed below. In Euler notation \(D=z\partial_z\), (2) is

\[
\left[D^2-(l+\lambda n)D
+\lambda l\,D\log A\right]P=0.
\tag{4}
\]

## Reduction of order and residue

Choose a local branch of \(z^\gamma\) away from zero. A second solution of (2) is

\[
\widetilde P=P\int\frac{z^\gamma}{P^2}\,dz,
\qquad
W(P,\widetilde P)=z^\gamma,
\tag{5}
\]

where \(W(f,g)=fg'-f'g\). For a simple root \(w\) of \(P\), the integrand has residue

\[
\operatorname{Res}_{z=w}\frac{z^\gamma}{P(z)^2}
=\frac{w^\gamma}{P'(w)^2}
\left(\frac\gamma w-\frac{P''(w)}{P'(w)}\right).
\tag{6}
\]

Evaluation of (1) at a root gives

\[
w\frac{P''(w)}{P'(w)}=
\begin{cases}
l-1-\lambda k,&A(w)=0,\\
l-1+\lambda n,&B(w)=0.
\end{cases}
\tag{7}
\]

Thus

\[
\boxed{
\operatorname{Res}_{z=w}\frac{z^\gamma}{P(z)^2}
=\begin{cases}
\displaystyle\frac{\lambda l\,w^{\gamma-1}}{P'(w)^2},&A(w)=0,\\[5pt]
0,&B(w)=0.
\end{cases}}
\tag{8}
\]

For \(\lambda\ne0\), every displayed \(A\)-root residue is nonzero. The second solution therefore has a logarithmic term there. Adding a multiple of \(P\) cannot remove it. This is a local obstruction, independent of choices of cuts or of cancellation between residues at different roots.

Writing \(\widetilde B=\widetilde P/A\), one obtains the equally explicit fixed-color Wronskian identity

\[
\boxed{
W(B,\widetilde B)=\frac{z^\gamma}{A^2}.
}
\tag{9}
\]

It follows directly that two independent polynomial solutions \(B\) of (3) cannot exist: their Wronskian would be holomorphic at every root of \(A\), while the nonzero right side has a double pole. This uniqueness statement holds also at \(\lambda=0\). At zero coupling the scalar equation (2) has solution space \(\operatorname{span}\{1,z^l\}\), but requiring divisibility by the fixed nonconstant \(A\) still removes the independent second polynomial factor.

## First-order Darboux partner

Let \(y=P'/P\). The polynomial solution provides the exact factorization

\[
L_A=
\left(\partial_z+y-\frac\gamma z\right)
\left(\partial_z-y\right).
\tag{10}
\]

Reversing these factors gives

\[
\widetilde L_A=
\left(\partial_z-y\right)
\left(\partial_z+y-\frac\gamma z\right)
=L_A+2y'+\frac\gamma{z^2}.
\tag{11}
\]

Near every simple nonzero root \(w\) of \(P\), the additional zeroth-order coefficient has principal part

\[
-\frac{2}{(z-w)^2}.
\tag{12}
\]

The original family (2) has only simple poles at nonzero roots of its fixed color and no poles at the other color. Hence (11) cannot again have form (2) with a polynomial fixed-color factor and the same type of coefficient functions. A transformation that restores the family would need an additional operation accounting for these double poles; the ordinary single-seed Darboux step is insufficient.

## Relation to the equal-sign vortex equation

Beelen, Brøns, Krishnamurthy, and Stremler derive a bilinear equation with the same positive mixed derivative,
\(pq''+2p'q'+p''q\), for equal-strength vortices constrained to perpendicular axes. Their additional terms are \(2z(pq'-p'q)+2(n-m)pq\), and their scalar Sturm argument uses the prescribed real/imaginary root geometry. Their results therefore support the usefulness of a scalar product equation, but do not provide a direct polynomial reproduction or a root-location theorem for (1). See [their equation (7) and Theorems 1–4](https://doi.org/10.1016/j.piutam.2013.03.002).

The present identities leave the full stationary and Bloch dimension unchanged. Uniqueness of a polynomial companion for prescribed \(A\) does not control deformations in which \(A\) also varies, and it does not establish invertibility of the full Bloch coefficient pencil.
