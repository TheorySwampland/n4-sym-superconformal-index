# Mixed Ramond Deligne identity

The mixed NS/R ghost scalar has a smooth-cap determinant identity of the same favorable spectral orientation as the all-NS scalar. The Ramond contribution changes both the polynomial section and the Deligne pairing: two pairwise-distance factors and the Ramond primary weights must be retained. Their norms cancel exactly in the paired identity. The intrinsic \(H^1(V)\) modes remain in the beta Gram determinant throughout.

Let \(m=n_{\rm NS}\), \(n_R=2r\), and \(n=m+2r\geq3\), with stable odd dimension \(m+r-2\geq0\). On a smooth sphere with identical local caps, define the scalar below in the full beta basis. Then

\[
\boxed{
\widehat{\mathfrak G}_{m,2r}
=C_0C_{\rm NS}^{m}C_R^{2r}
\frac{\widehat D_b}{\widehat D_\beta}
\left(\frac{\widehat A\,\widehat D_{1/2}}
{\widehat D_0}\right)^5.}
\tag{1}
\]

The constants are fixed by the cap and the common sphere convention. There is no factorial or unspecified factor depending on \(r\). This note proves the determinant-line and scalar-section step. The geometric cap comparison, spectral bounds, and physical BPZ/spin-block scope belong to [the mixed cap bound](string-ramond-cap-bound.md).

## Bundle and scalar section

Write \(D_N=\sum_i x_i\) and \(D_R=\sum_j y_j\), with all points finite and distinct in a global sphere coordinate. Put

\[
H=\mathcal O(D_N),\qquad J=\mathcal O(D_R),
\qquad F^2\simeq J,\qquad S=K^{1/2}.
\tag{2}
\]

The underlying sphere root is \(F\cong\mathcal O(r)\). Its square isomorphism is part of the Ramond datum. Equip it with the smooth root metric of the chosen metric on \(J\). This does not require a section with a half-integral divisor: \(F\) is an ordinary line bundle, while the square-root expression in a physical differential frame records its Ramond monodromy.

The odd tangent bundle and the two antighost bundles are

\[
V=S^{-1}F^{-1},\qquad V^2=T(-D_R),
\]

\[
Q_b=K^2HJ,\qquad
Q_\beta=KV^{-1}H=K^{3/2}HF.
\tag{3}
\]

Thus \(\dim H^0(Q_b)=n-3\) and \(\dim H^0(Q_\beta)=m+r-2\). Define

\[
P_N(z)=\prod_i(z-x_i),\quad P_R(z)=\prod_j(z-y_j),
\]

\[
C_{NR}=\prod_{i,j}(x_i-y_j),\qquad
\Delta_R=\prod_{j<k}(y_j-y_k).
\tag{4}
\]

The full polynomial bases, written in the physical differential frames, are

\[
q_{b,k}=\frac{z^k(dz)^2}{P_NP_R},
\quad0\leq k\leq n-4,
\]

\[
q_{\beta,k}=\frac{z^k(dz)^{3/2}}{P_N\sqrt{P_R}},
\quad0\leq k\leq m+r-3.
\tag{5}
\]

The square-root phase is fixed consistently with (2); it has no effect on positive Gram determinants. Empty bases have determinant one. Beta has a simple physical pole at an NS point and a half pole at an R point. Its R coefficient is proportional to

\[
\frac{y_j^k}{P_N(y_j)\sqrt{P_R'(y_j)}}.
\tag{6}
\]

These coefficients are not NS residues and must not be inserted into an NS evaluation matrix as if they were.

Let \(\widehat G_b,\widehat G_\beta\) be the smooth-cap Gram matrices of (5), and let \(a_i=f_i'(0)\) be the actual local-coordinate derivatives. The scalar being compared is

\[
\boxed{
\widehat{\mathfrak G}_{m,2r}
=\frac{\det\widehat G_b}{\det\widehat G_\beta}
|C_{NR}|\,|\Delta_R|^{3/2}
\prod_{i\in N}|a_i|^{-1}
\prod_{j\in R}|a_j|^{-5/4}.}
\tag{7}
\]

Its pairwise factors are fixed by the sphere ghost section. In the normalization of [the critical comparison](string-critical-normalization.md), bosonization with NS picture \(-1\), R picture \(-1/2\), and \(m+r-2\) beta delta constraints gives the puncture factor

\[
F_\beta=\Delta_N^{-1}C_{NR}^{-1/2}\Delta_R^{-1/4}.
\tag{8}
\]

For point constraints its inverse beta-evaluation determinant supplies all dependence on the constraint positions; changing the constraint frame changes this same determinant. The corresponding even ghost factor is \(\Delta_N C_{NR}\Delta_R\). Their product is \(C_{NR}^{1/2}\Delta_R^{3/4}\), whose squared absolute value appears in (7). The local ghost weights are \(-1/2\) at an NS leg and \(-5/8\) at an R leg, giving the remaining factors in (7). This calculation concerns the scalar delta-constraint factor, not the supercurrent top coefficient.

## Intrinsic Ramond cohomology

The odd puncture sequence is

\[
0\longrightarrow H^0(V)\longrightarrow
\bigoplus_{i\in N}V_{x_i}\longrightarrow
H^1(V(-D_N))\longrightarrow H^1(V)\longrightarrow0.
\tag{9}
\]

Since \(\deg V=1-r\),

\[
h^0(V)=\max(2-r,0),\qquad
h^1(V)=\max(r-2,0).
\tag{10}
\]

For \(r\geq3\), the Serre-dual intrinsic beta modes are

\[
\frac{z^k(dz)^{3/2}}{\sqrt{P_R(z)}},
\qquad0\leq k\leq r-3.
\tag{11}
\]

Their inclusion in the full space (5) is multiplication of the numerator by the monic polynomial \(P_N\). Polynomial division gives the direct decomposition into a remainder of degree less than \(m\) and \(P_N\) times a polynomial of degree at most \(r-3\). The change from this adapted basis to the full monomial basis has determinant one. Hence the \(r-2\) intrinsic modes are included with an explicit determinant frame, not omitted or assigned an independent unit norm. For \(r=0,1\), the final cohomology in (9) vanishes and its initial compact gamma space has dimension two or one. For \(r=2\), the untwisted sequence base is acyclic.

The metric on the full determinant of \(H^1(V(-D_N))\) is therefore the inverse beta Gram metric already present in (7). A BPZ choice for the external local Ramond \((\beta_0,\gamma_0)\) pair fixes the physical square-root/ground-state convention in (8); it does not remove (11).

## Mixed Deligne isometry

Use exactly the inverse-determinant Quillen metric and smooth relative isometry verified in [the all-NS cap Deligne note](string-cap-deligne.md):

\[
\lambda(E)=\det H^0(E)\otimes\det H^1(E)^{-1},
\qquad
\|\cdot\|_Q^2=\|\cdot\|_{L^2}^2/\det{}'\Delta_E.
\tag{12}
\]

Put \(M=\lambda(K)/\lambda(S)\). Bilinearity of the Deligne pairing gives

\[
\left(\frac{\lambda(Q_b)}{\lambda(Q_\beta)}\right)^2
\simeq
\langle K,K\rangle^{5/4}
\langle K,H\rangle
\langle K,F\rangle^4
\langle H,F\rangle^2
\langle F,F\rangle^3,
\tag{13}
\]

while \(M^2\simeq\langle K,K\rangle^{1/4}\). Thus the positive norm identity is represented by

\[
\frac{\lambda(Q_b)}{\lambda(Q_\beta)}
\simeq M^5\,
\langle K,H\rangle^{1/2}
\langle K,J\rangle
\langle H,J\rangle^{1/2}
\langle J,J\rangle^{3/8}.
\tag{14}
\]

Fractional powers in (13)–(14) only abbreviate the root datum and the resulting positive norm. If an integral-power formulation is desired, let \(L=\lambda(Q_b)\lambda(Q_\beta)^{-1}M^{-5}\). The canonical twelfth-power Riemann–Roch isomorphisms, squared after division, give

\[
\boxed{
L^{24}\simeq
\langle K,H\rangle^{12}
\langle K,J\rangle^{24}
\langle H,J\rangle^{12}
\langle J,J\rangle^{9}.}
\tag{15}
\]

Every exponent is integral. Taking positive norms and the twenty-fourth root recovers (14).

The algebraic normalization can be audited even as \(r\) grows. Specialize the canonical integral Riemann–Roch isomorphism to \(\mathbb P^1_{\mathbb Z}\), with \(S=\mathcal O(-1)\), \(F=\mathcal O(r)\), and \(H=\mathcal O(m)\). The theorem is an isomorphism of line bundles over schemes, functorial in the input and in base change; the scheme-level statement of Deligne's Theorem 9.9 is recalled explicitly in [Osipov, section 1.1](https://doi.org/10.4213/im9532). Monomial \(H^0\) bases, their Laurent/Serre-dual \(H^1\) bases, and standard Deligne symbols are primitive integral generators. An isomorphism between these rank-one free integral modules sends a primitive generator to its positive or negative, excluding a factorial, a Barnes factor, or any other degree-dependent magnitude.

In elementary determinant-functor terms, adjoining the point at infinity one degree at a time adds the top monomial with principal coefficient one. On the negative-degree side the corresponding Laurent class pairs with its dual monomial by residue one. These are coefficient jets, not unnormalized derivatives, so no factorial appears. The symbols below remain the same primitive symbols after the actual marked points replace the standard divisors: the relevant polynomial is monic, and its ratio to the reference monomial has value one at infinity. The full polynomial beta frame, including (11), is therefore normalized by this same construction.

## Cross and self-pairing norm

Give \(H,J\) smooth metrics with their canonical sections \(s_N,s_R\) of norm one off the respective disjoint caps. On their own caps use the same fixed metric profile. Define affine meromorphic sections

\[
e_N=s_N/P_N,\qquad e_R=s_R/P_R.
\tag{16}
\]

Their divisors are \(m\infty\) and \(2r\infty\), disjoint from the punctures. In particular, the symbols \(\langle e_N,s_R\rangle\) and \(\langle e_R,s_R\rangle\) are well-defined. Their algebraic values agree with the standard primitive symbols because the polynomials have leading coefficient one.

The cross-pairing norm is exact:

\[
\boxed{\|\langle e_N,s_R\rangle\|^2=|C_{NR}|^{-2}.}
\tag{17}
\]

At each R point the section \(s_N\) has norm one, hence \(\|e_N(y_j)\|^2=|P_N(y_j)|^{-2}\). The curvature of \(H\) is supported in NS caps, where \(\log\|s_R\|=0\), so the integral term in the Deligne norm formula vanishes. This proves (17). Using canonical sections and calling this norm one would lose precisely the sphere cross factor in (7).

For the self-pairing, near \(y_j\) the section \(e_R\) has coefficient

\[
e_R=\frac{1}{P_R'(y_j)a_j}\,\frac1{\xi_j}+O(1)
\]

in the local cap frame. Let \(c_J>0\) be the fixed squared norm of \(1/\xi_j\) at the cap center, and let

\[
I_J=\int_{\rm one\ R\ cap}\log\|s_R\|^2\,c_1(J).
\]

Then

\[
\boxed{
\|\langle e_R,s_R\rangle\|^2
=(c_Je^{I_J})^{2r}
|\Delta_R|^{-4}\prod_{j\in R}|a_j|^{-2}.}
\tag{18}
\]

Here \(\prod_j|P_R'(y_j)|^2=|\Delta_R|^4\). The zero of \(s_R\) causes only an integrable logarithm in the local integral. This is the self-pairing contribution with its correct polynomial section, not merely its adjunction line class.

The two canonical-bundle pairings have the usual local form,

\[
\|\langle dz,s_N\rangle\|^2
=c_K^m\prod_{i\in N}|a_i|^2,
\qquad
\|\langle dz,s_R\rangle\|^2
=c_K^{2r}\prod_{j\in R}|a_j|^2,
\tag{19}
\]

where \(c_K>0\) is fixed by one cap. Combining (17)–(19) with the powers in (14) gives

\[
\boxed{
\|\text{puncture pairing section}\|^2
=C_{\rm NS}^{m}C_R^{2r}
|C_{NR}|^{-1}|\Delta_R|^{-3/2}
\prod_{i\in N}|a_i|
\prod_{j\in R}|a_j|^{5/4}.}
\tag{20}
\]

This is exactly the reciprocal of the explicit puncture factor in (7), up to the fixed cap constants. The Ramond exponent is \(2-3/4=5/4\), matching the two-chirality ghost ground weight in the specified picture.

## Scalar determinant identity

The squared norm of the left side of (14) in the full polynomial frame is

\[
\frac{\det\widehat G_b}{\det\widehat G_\beta}
\frac{\widehat D_\beta}{\widehat D_b}.
\tag{21}
\]

On the sphere, the constant scalar mode and the acyclic spin line give

\[
\|M\|_Q^2
=\frac{\widehat A\widehat D_{1/2}}{\widehat D_0},
\tag{22}
\]

with the same fixed normalization as in the all-NS note. Insert (20) and (22) into (21), then multiply by the physical puncture factor in (7). This proves (1).

The compact \(c\) space of dimension three, the varying \(H^0(V)\), and the intrinsic \(H^1(V)\) are accounted for by the determinant functor and the explicit polynomial frames; they have not been assigned unrelated unit norms. Local R picture vacua and physical matter spin polarizations must still be paired in the specified BPZ convention. No inverse picture-changing map is used or inferred from the determinant isometry.

Consequently a mixed scalar upper bound follows from the same favorable compact estimates as in the all-NS argument: upper bounds for \(\widehat D_b/\widehat D_\beta\) and \(\widehat D_{1/2}\), a lower bound for \(\widehat D_0\), linear area growth, and the mixed cusp-to-cap Gram comparison. The identity does not divide by a matter spin block, which can vanish for particular polarizations. It neither replaces that block by one nor establishes a nonlinear Type-II measure or a finite-coupling current theorem.
