# Schur displacement grouping and dominance interval

The complete character trace admits a direct Schur matrix decomposition whose off-diagonal support moves at most the character tail size. Its diagonal part already has the desired dimension bound. A generic triangular path expansion does not preserve this support: an actual one-box character coupling can enclose a Boolean dominance interval of unbounded rank. This gives a precise reason to retain complete matrix entries or complete current commutators before estimating them. These are new algebraic deductions, not an all-tail estimate.

## Complete matrix grouping

Use the convention of [ward-gaussian.md](ward-gaussian.md) and put
\[
\mathsf T p_m=\frac{p_m}{1-u^{-m}},
\qquad
\widehat{\mathsf R}=\mathsf T^{-1}\mathsf R\mathsf T.
\]
The eigenvectors of \(\widehat{\mathsf R}\) are the ordinary Macdonald polynomials \(P_\lambda(q,u^{-1})\), with eigenvalues
\[
R_\lambda=
\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
\tag{1}
\]
The power-diagonal operator \(\mathsf T\) commutes with every character operator \(\mathsf K_\mu\), so the contracted trace is unchanged by this conjugation. Since both monic Macdonald and Schur bases are unitriangular in dominance relative to the monomial basis,
\[
\widehat{\mathsf R}_{\kappa\lambda}
:=[s_\kappa]\widehat{\mathsf R}s_\lambda=0
\quad\text{unless }\kappa\unlhd\lambda,
\qquad
\widehat{\mathsf R}_{\lambda\lambda}=R_\lambda.
\tag{2}
\]
These are meromorphic identities at generic parameters, with the continuation inherited from the full Ward operator. No inverse spectral projector is introduced.

Write \(g(\mu,\lambda,\kappa)\) for the Kronecker multiplicity and \(b=d-\mu_1\). Then
\[
\boxed{
\begin{aligned}
X_\mu
={}&\sum_{\lambda\vdash d}g(\mu,\lambda,\lambda)R_\lambda\\
&+\sum_{\substack{\kappa\lhd\lambda\vdash d\\
d-|\lambda\cap\kappa|\le b}}
g(\mu,\lambda,\kappa)
\widehat{\mathsf R}_{\kappa\lambda}.
\end{aligned}}
\tag{3}
\]
Indeed, \(\mathsf K_\mu s_\lambda=\sum_\kappa g(\mu,\lambda,\kappa)s_\kappa\), and the Kronecker multiplicities are symmetric in their three indices. Thus (3) is an ordinary Schur trace identity retaining each complete regular Ward matrix entry.

Here is an elementary proof of its displacement restriction. Write \(\mu=(d-b,\tau)\). Pieri shows that \(s_\mu\) occurs in \(h_{d-b}s_\tau\). Hence if \(g(\mu,\lambda,\kappa)>0\), restriction to \(S_{d-b}\times S_b\) and Frobenius reciprocity imply that some term
\[
c^\lambda_{\eta,\alpha}
c^\kappa_{\eta,\beta}
g(\tau,\alpha,\beta)
\tag{4}
\]
is nonzero, where \(|\eta|=d-b\) and \(|\alpha|=|\beta|=b\). Therefore \(\eta\subseteq\lambda\cap\kappa\), proving \(|\lambda\cap\kappa|\ge d-b\). This argument uses nonnegative representation multiplicities and does not expand a character into signed primitive-mode marks.

The diagonal term in (3) is already controlled uniformly in the character shape. Character boundedness and irreducible orthogonality give
\[
0\le g(\mu,\lambda,\lambda)
\le f^\mu,
\qquad
f^\mu=\dim\mu.
\tag{5}
\]
For \(\rho,Q,U<1\), set
\[
P(\rho,Q,U)=
\prod_{i,j\ge0}
\frac{1+\rho Q^jU^i}{1-\rho Q^{j+1}U^{i+1}}.
\]
The cell product in (1) gives \(\|R_\lambda\|_{\rho,Q,U}\le P\), whence
\[
\left\|\sum_{\lambda\vdash d}
g(\mu,\lambda,\lambda)R_\lambda\right\|_{\rho,Q,U}
\le f^\mu p(d)P(\rho,Q,U).
\tag{6}
\]
Thus only the off-diagonal sum in (3) needs a new tail estimate.

## Exact Boolean interval

Fix \(n\ge2\) and take
\[
\lambda=(2n,2n-2,\ldots,2),
\qquad
\kappa=\lambda-e_1+e_n,
\qquad d=n(n+1).
\tag{7}
\]
They differ by moving one cell, so \(d-|\lambda\cap\kappa|=1\). Moreover,
\[
g((d-1,1),\lambda,\kappa)=1.
\tag{8}
\]
For (8), the standard-character operator is \(p_1\partial_{p_1}-I\); its off-diagonal Schur coefficient counts common one-cell removals. The intersection in (7) is the unique common partition of size \(d-1\).

For any partition \(\theta\) in the dominance interval \([\kappa,\lambda]\), define the cumulative gap
\[
\delta_j=\sum_{i=1}^j(\lambda_i-\theta_i),
\quad 1\le j<n,
\qquad \delta_0=\delta_n=0.
\]
Since the endpoint cumulative gap is one on every intermediate row, each \(\delta_j\) is either zero or one. Conversely, every binary vector \((\delta_1,\ldots,\delta_{n-1})\) defines a partition in this interval by
\[
\theta_i=\lambda_i-\delta_i+\delta_{i-1}.
\tag{9}
\]
Indeed,
\[
\theta_i-\theta_{i+1}
=2+\delta_{i-1}-2\delta_i+\delta_{i+1}\ge0,
\]
and \(\theta_n=2+\delta_{n-1}>0\). Dominance between two such partitions is exactly the reversed componentwise ordering of their binary vectors.

Consequently this interval is a Boolean lattice of rank \(n-1\). It has
\[
2^{n-1}\text{ partitions},\qquad
(n-1)!\text{ maximal chains},
\tag{10}
\]
and a maximal strict chain has length \(n-1\). The shape displacement of its internal partition (9) is
\[
d-|\lambda\cap\theta|
=\#\{i:\delta_{i-1}=0,\ \delta_i=1\},
\tag{11}
\]
the number of runs of ones in the binary vector. It can be as large as \(\lceil(n-1)/2\rceil\).

Thus an actual tail-one character coupling encloses intermediate shapes at distance of order \(\sqrt d\), and a generic triangular functional-calculus expansion can contain paths of that length. The endpoint restriction in (3) cannot justify charging each internal triangular edge to one of the \(b\) marked boxes. The counts in (10) are an obstruction to that argument, not a lower bound on the Ward matrix entry: the complete path sum can cancel.

The Hall finite-shape commutator (`tmp/hall_finite_shape_commutator.md`, not kept in this repository) gives a different grouping on \(q=0\): it retains the full Ward spectral difference while reducing each finite Schur source to a finite determinant of current blocks. It does not estimate the internal paths separately.
