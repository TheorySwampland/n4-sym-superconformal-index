# Exponential boundary localization and the rare-source scale

Date: 2026-10-23. Batch 30. The thermal source gauge admits a stronger bound than its immediate trace-norm estimate. Exponential localization at the Hardy boundary converts the earlier double-exponential Gaussian majorant into a quadratic one:

\[
\sup_{|s|\le\rho}|C_q(s)|\le \exp(C_\rho Y^2),
\qquad 0<\rho<1.
\tag{1}
\]

Here \(Y\) is one fixed Gaussian majorant, uniform in the original regulator. Consequently every source sequence with \(Y_N=o(N)\) has zero upper quadratic rate in the normalized canonical coefficient. Along \(5\mid N\), the coefficient tends to its vacuum value uniformly even on a growing domain \(Y\le c\log N\).

These are complete-source, signed coefficient bounds. They do not determine the nonzero \(N^2\) asymptotic for rare fields \(Y=O(N)\). In particular the coefficient \(C_\rho\) in (1) has not been shown to lie below the Gaussian integrability threshold. The estimates and their consequences await independent review.

## Weighted boundary ideal

Use the notation and exact gauge of [the thermal source analysis](finite-beta-thermal-source-gauge-30.md):

\[
A_q=D_qT(e^X),\qquad
KA_qK^{-1}=D_qR,\qquad
\det(I+sA_q)=(-s;q)_\infty C_q(s),
\]

\[
C_q(s)=\det[I+L_s(R-I)],\qquad
L_s=s(I+sD_q)^{-1}D_q.
\tag{2}
\]

The gauge generators are analytic or coanalytic shift series, with exponentially decreasing coefficients after division by \(1-q^m\). Choose a fixed \(\alpha>0\) smaller than their uniform analyticity margin. Enlarge the Gaussian majorant \(Y\), if necessary, so it controls the absolute coefficient sums after multiplication by \(e^{\alpha m}\). One can take

\[
Y=C\sum_{m\ge1}\sqrt m\,e^{-\sigma m}|\xi_m|
\tag{3}
\]

for a sufficiently small fixed \(\sigma>0\). This single random variable is independent of the regulator and satisfies \(\mathbb E e^{\varepsilon Y^2}<\infty\) for some \(\varepsilon>0\).

Let \(J e_j=j e_j\), \(E=e^{\alpha J}\). The precise boundary identity is

\[
[S^m,(S^*)^n]
=-\sum_{r=1}^{\min(m,n)}
|e_{m-r}\rangle\langle e_{n-r}|.
\tag{4}
\]

Therefore

\[
\|E[S^m,(S^*)^n]E\|_1
=\sum_{r=1}^{\min(m,n)}e^{\alpha(m+n-2r)}
\le \frac{e^{\alpha(m+n)}}{e^{2\alpha}-1}.
\tag{5}
\]

For any two gauge generators \(B,C\), this proves
\(\|E[B,C]E\|_1\le C_\alpha Y^2\).
Moreover conjugation of an analytic shift by \(E\) multiplies its coefficient by \(e^{\alpha m}\), while conjugation of a coanalytic shift multiplies it by \(e^{-\alpha m}\). Thus both conjugations of every exponential appearing in \(R\) are bounded by \(e^{CY}\).

The double Duhamel formula for a multiplicative commutator writes its difference from the identity as an integral of bounded exponential factors surrounding \([B,C]\). Insert \(E\) on the two sides of this formula and use the two opposite bounded conjugations for its left and right factors. Apply the same operation to the product of the two commutators defining \(R\). This gives

\[
\boxed{
\|E(R-I)E\|_1+\|E(R^{-1}-I)E\|_1
\le M(Y):=CY^2e^{CY}.}
\tag{6}
\]

One precise formulation avoids products with an unbounded operator on arbitrary vectors. Define the Banach ideal \(\mathfrak I_\alpha=\{E^{-1}WE^{-1}:W\in\mathfrak S_1\}\), with norm \(\|W\|_1\). Its two-sided multipliers have bounded conjugations \(EBE^{-1}\) and \(E^{-1}BE\). All the exponential factors above are such multipliers, so the Duhamel formula is an ordinary Bochner integral in \(\mathfrak I_\alpha\). Approximation of the coefficient series in their weighted absolute norm justifies every integral and product. The bilateral shift is not substituted for the Hardy shift.

## Determinant bound from singular-value decay

If \(T=E^{-1}WE^{-1}\) with \(\|W\|_1\le M\), projection onto the first \(j\) Hardy levels gives a rank-\(j\) approximation with error at most \(Me^{-\alpha j}\). Hence

\[
s_{j+1}(T)\le Me^{-\alpha j},\qquad j\ge0.
\tag{7}
\]

Since \(L_s\) is diagonal, it commutes with \(E\). For \(|s|\le\rho<1\),

\[
\|L_s\|\le\frac{\rho}{1-\rho}.
\]

Apply (7) to \(L_s(R-I)\), and put

\[
M_\rho=\frac{\rho}{1-\rho}M(Y),\qquad
\ell_\rho=\log(1+M_\rho).
\]

The Fredholm determinant inequality and monotone integral comparison give

\[
\begin{aligned}
\log|C_q(s)|
&\le\sum_{j\ge0}\log(1+M_\rho e^{-\alpha j})\\
&\le
\left(1+\frac1\alpha\right)\ell_\rho
+\frac{\ell_\rho^2}{2\alpha}.
\end{aligned}
\tag{8}
\]

For the last step, use
\(\int_0^M\log(1+u)\,du/u\le \log(1+M)+\frac12\log^2(1+M)\).
Its derivative comparison is the elementary inequality \(M\ge\log(1+M)\).

For \(Y\le1\), \(\ell_\rho=O_\rho(Y^2)\); for \(Y\ge1\), \(\ell_\rho=O_\rho(Y)\). Thus (8) proves (1), uniformly in \(N\). A parallel bound holds for the complementary determinant containing \(R^{-1}-I\).

The improvement comes from the number of significant singular values: their logarithms decrease linearly with their index. Summing their logarithmic determinant contributions costs order \(Y^2\), even though their trace norm may grow like \(Y^2e^{CY}\).

## Canonical bound at every rank

Write

\[
F_N(X;q)=
\frac{[s^N]\det(I+sA_q)}{e_N(D_q)},\qquad
e_n(D_q)=\frac{q^{n(n-1)/2}}{(q;q)_n},
\qquad q=q_N=\zeta e^{-\beta/N^2}.
\tag{9}
\]

If \(C_q(s)=\sum_{k\ge0}b_{q,k}s^k\), equation (1) and Cauchy's inequality give
\(|b_{q,k}|\le\rho^{-k}e^{C_\rho Y^2}\).
The exact scalar ratio is

\[
\frac{e_{N-k}(D_q)}{e_N(D_q)}
=q^{-Nk+k(k+1)/2}
\prod_{j=N-k+1}^{N}(1-q^j).
\tag{10}
\]

Every block of five factors contains a resonant factor bounded by \(\beta/N\), and all other factors are bounded by \(2\). Thus, with one constant \(L\),

\[
\left|\frac{e_{N-k}(D_q)}{e_N(D_q)}\right|
\le L^kN^{-\lfloor k/5\rfloor}.
\tag{11}
\]

Grouping \(k\) by its residue modulo five makes the coefficient convolution a convergent geometric bound for large \(N\). It follows that

\[
\boxed{|F_N(X;q_N)|\le C_\rho e^{C_\rho Y^2}.}
\tag{12}
\]

This estimate is valid at every rank, including all five residue classes. In particular, for any possibly \(N\)-dependent complete source with \(Y_N=o(N)\),

\[
\boxed{
\limsup_{N\to\infty}\frac{\log|F_N(X_N;q_N)|}{N^2}\le0.}
\tag{13}
\]

Zeros are interpreted as logarithm \(-\infty\). The known physical scalar and Cartan prefactors have subquadratic logarithmic modulus and do not change (13). Thus quadratic growth requires a source of at least linear size in this uniform norm. A bounded complete tail can be retained in \(Y\); deleting that tail is unnecessary for the bound.

## Uniform vacuum limit on a growing source domain

When \(5\mid N\), the number of resonant factors in (10) is \(\lceil k/5\rceil\), improving (11) accordingly. The fixed-radius argument already gives

\[
|F_N-1|\le\frac{C_\rho}{N}e^{C_\rho Y^2}.
\tag{14}
\]

A radius that shrinks with \(N\) gives a larger uniform domain. Set
\(\rho_N=2L N^{-1/5}\), which is less than \(1/2\) for sufficiently large \(N\). Then

\[
\sum_{k=1}^N
\rho_N^{-k}
\left|\frac{e_{N-k}(D_q)}{e_N(D_q)}\right|
\le\sum_{k=1}^N2^{-k}
N^{k/5-\lceil k/5\rceil}\le1.
\tag{15}
\]

The ordinary determinant difference bound, together with (6), gives

\[
\sup_{|s|\le\rho_N}|C_q(s)-1|
\le
\exp\!\left(CN^{-1/5}Y^2e^{CY}\right)-1.
\]

Apply Cauchy's inequality to \(C_q-1\) and combine with (15):

\[
\boxed{
|F_N-1|
\le
\exp\!\left(CN^{-1/5}Y^2e^{CY}\right)-1,
\qquad 5\mid N.}
\tag{16}
\]

Consequently \(F_N\to1\) uniformly for \(Y\le c\log N\), provided the fixed \(c>0\) is sufficiently small. This conclusion needs no averaging and retains the full physical source.

## Remaining rare-source problem

For a first-mode source \(X=N(Uz+Vz^{-1})\), equations (12)--(13) place the relevant scale at \(U,V=O(1)\). They provide no signed lower bound there. The exact skew-Schur representation and its relation to the cylindric Plancherel process were already established in [the root recurrence analysis](root-recurrence.md); the [source gauge](finite-beta-thermal-source-gauge-30.md) and its Hall--Littlewood refinement preserve the same finite canonical wall.

The quadratic bound (1) is compatible with either integrability or nonintegrability under the physical Gaussian law. Shrinking \(\rho\) does not force its leading large-\(Y\) quadratic coefficient to zero: \(\log(1+\rho CY^2e^{CY})=CY+o(Y)\) at any fixed \(\rho>0\). Establishing the actual signed rare-field asymptotic, and its stability under the bounded complete tail, remains necessary.
