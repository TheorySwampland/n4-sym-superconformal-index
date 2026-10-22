# Paired source obstruction to reduced-measure residue convergence

Date: 2026-10-23. This note gives a direct derivation for an individual generic pole tower in the first integration of the Macdonald index. It is an obstruction to absolute tower summation with arbitrary paired source power, not an obstruction to cancellation in the complete signed integral. The deduction awaits independent review.

## Source scope

The primary source is [van Leuven, Mathieson and Roy, *Residue sums for superconformal indices*, arXiv:2511.10732v4](https://arxiv.org/html/2511.10732v4). Section 3.2, equation (3.27), obtains the first-integration suppression factor \(q^{N-1}\); the following paragraph leaves general \(N\) to future work. Section 6.1 obtains the \(SU(3)\) expression (6.14), with contour prescription (6.9). The all-rank \(t=1\) formula (6.17) is conjectural. Section 4.2 presents the generic graviton-only interpretation as evidence; the next section proves a specialization. No paired Wilson insertion estimate or all-rank coefficient norm estimate is supplied.

## Exact shift ratio

Fix \(N\ge2\), \(0<|q|<1\), nonzero scalar fugacities \(a,b\), and \(t=ab\). Write \(s=s_{N-1}\) for the last simple-root coordinate, and keep \(s_1,\ldots,s_{N-2}\) fixed. Set

\[
A_i=s_i\cdots s_{N-2},\qquad 1\le i\le N-2,
\qquad A_{N-1}=1.
\tag{1}
\]

The part of the reduced-measure Macdonald integrand depending on \(s\) is

\[
F(s)=\prod_{i=1}^{N-1}K(A_i s),
\qquad
K(z)=\frac{(z,q/z,tz,t/z;q)_\infty}
{(az,a/z,bz,b/z;q)_\infty}.
\tag{2}
\]

The elementary shift identity for the \(q\)-Pochhammer symbol gives the exact meromorphic identity

\[
\frac{K(qz)}{K(z)}
=
\frac{(1-z^{-1})(1-t/(qz))(1-az)(1-bz)}
{(1-z)(1-tz)(1-a/(qz))(1-b/(qz))}.
\tag{3}
\]

Because \(t=ab\ne0\), the right side has a removable singularity at zero, with value \(q\). Consequently,

\[
F(qs)=R(s)F(s),\qquad
R(s)=q^{N-1}(1+O(s))
\quad(s\to0).
\tag{4}
\]

Choose generic parameters and fixed spectator coordinates so that a tower \(s_k=s_*q^k\) consists of simple, noncancelled poles and no shift factor in the relevant tail vanishes or diverges. For its logarithmic residues

\[
\rho_k=\operatorname*{Res}_{s=s_k}F(s)\frac{ds}{s},
\tag{5}
\]

the substitution \(s=qw\) and (4) imply

\[
\rho_{k+1}=R(s_k)\rho_k.
\tag{6}
\]

Since \(\sum_k|s_k|<\infty\), the convergent product of normalized shift factors yields

\[
\rho_k=Cq^{(N-1)k}(1+O(|q|^k)),\qquad C\ne0.
\tag{7}
\]

This derives the generic tower asymptotic directly from the integrand, without using an all-rank residue evaluation.

## Paired source

Let \(p_{\pm1}(U)=\operatorname{Tr}U^{\pm1}\). The paired insertion is

\[
W(U)=p_1(U)p_{-1}(U)
=N+\sum_{1\le i\le j\le N-1}(s_{i,j}+s_{i,j}^{-1}).
\tag{8}
\]

As a Laurent polynomial in \(s=s_{N-1}\), it has the form

\[
W(s)=C_-s^{-1}+C_0+C_+s,
\qquad C_-=\sum_{i=1}^{N-1}A_i^{-1},
\qquad C_+=\sum_{i=1}^{N-1}A_i.
\tag{9}
\]

For generic spectators \(C_-\ne0\). For every fixed integer \(r\ge0\), multiplication by \(W^r\) preserves the simple pole and changes its residue to

\[
\begin{aligned}
\rho_k^{(r)}
&=W(s_k)^r\rho_k\\
&=C\,C_-^r s_*^{-r}
q^{(N-1-r)k}(1+O_r(|q|^k)).
\end{aligned}
\tag{10}
\]

Thus a generic individual tower is absolutely summable precisely when

\[
r<N-1.
\tag{11}
\]

For \(r=N-1\), its summands approach a nonzero constant. For \(r>N-1\), their magnitudes grow geometrically. Dividing the insertion by \(N^{2r}\), or by a source factorial depending on \(r\), does not change this conclusion.

## Consequence

The source-free first-integration convergence cannot be imported as an estimate uniform over all paired source powers. At \(r\ge N-1\), even that first step loses absolute summability on each generic tower. A successful source theorem would need a prescription retaining additional cancellations, or a different representation. Equation (10) makes no claim that the complete collection of towers diverges after signed regrouping, and makes no claim that the original compact contour integral diverges. Its integrand remains regular on the contour for the usual strict physical fugacities.
