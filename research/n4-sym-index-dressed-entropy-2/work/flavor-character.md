# Flavor character and localized coefficient norm

Date: 2026-10-28. Status: analytic derivation, not independently reviewed. The original entropy proposition remains unresolved.

The exact index does not obey electric majorization coefficient by coefficient: for every \(N\ge3\), its slice of total electric index charge three and spin difference zero is \(x_1^3+x_2^3+x_3^3\). Its virtual flavor-character coefficients have both signs. This fixed-charge statement has zero quadratic-rank entropy and therefore is not a counterexample to the question.

There is nevertheless a useful flavor-character reformulation that retains the original local windows. Insert the flavor Weyl denominator **after** the four-charge Gaussian localization. Three elementary finite-difference estimates show that this operation loses at most a polynomial in the total electric charge. The resulting positive sum of squared localized character coefficients has exactly the original two all-rank local entropy rates. The Gaussian/Weyl commutator is kept explicitly; dropping it would return to an unjustified cancellation assumption.

## Exact flavor slice

Let \(s\ge0\) and \(v\in\mathbb Z\), and define the finite homogeneous symmetric polynomial

\[
F_{N;s,v}(z_1,z_2,z_3)
=\sum_{a_1+a_2+a_3=s}
c_N(a_1,a_2,a_3,v)z_1^{a_1}z_2^{a_2}z_3^{a_3}.
\tag{1}
\]

The exact coefficient support has \(a_i\ge0\), so this is finite. Flavor permutation symmetry follows directly from the original single-letter function and its expansion chamber. At fixed total electric charge, polynomial \(U(3)\) characters conveniently record the \(SU(3)\) flavor representation and the common electric grading together. Thus

\[
F_{N;s,v}=\sum_{\substack{\lambda\vdash s\\\ell(\lambda)\le3}}
m_N(\lambda,v)s_\lambda(z),
\qquad m_N(\lambda,v)\in\mathbb Z.
\tag{2}
\]

The coefficients are virtual multiplicities. No positivity is implied by gauge singlet projection or flavor symmetry.

Put \(\rho=(2,1,0)\) and

\[
D(z)=\prod_{1\le i<j\le3}(1-z_j/z_i)
=\sum_{w\in S_3}\operatorname{sgn}(w)z^{w\rho-\rho}.
\tag{3}
\]

The alternant definition of the Schur polynomial gives the exact six-term extraction

\[
\boxed{
m_N(\lambda,v)
=\sum_{w\in S_3}\operatorname{sgn}(w)
c_N(\lambda+\rho-w\rho,v).
}
\tag{4}
\]

As usual, an unsupported coefficient is zero. This identity includes the complete \(SU(N)\) index and its original subtraction of the abelian adjoint singlet; it introduces no large-rank or source truncation.

If one defines local windows for the ordinary multiplicities \(m_N(\lambda,v)\), restricted to dominant \(\lambda\), their lower and upper entropy rates are each bounded above by the corresponding original coefficient rate at the same dominant center. Indeed, (4) bounds the multiplicity window norm by six nearby coefficient window norms, with a charge displacement at most \(2/N^2\). This is a valid one-way lower-bound tool for the original index. A local inverse does not follow from Weyl symmetry.

## Actual sign cancellation

For every \(N\ge3\),

\[
\boxed{
F_{N;3,0}=s_{(3)}-s_{(2,1)}+s_{(1,1,1)}
=z_1^3+z_2^3+z_3^3.
}
\tag{5}
\]

Here is a derivation from the exact integral. Let \(V\) be the three-dimensional flavor space and \(\mathfrak g=\mathfrak{sl}_N\), the traceless adjoint carried by the single-letter function. Write \(e_i=e_i(z)\) and keep \(p=y\), \(q=e_3/p\). Through electric degree three the single-letter series is

\[
f=-\frac p{1-p}+\frac{e_1-e_2}{1-p}-\frac{e_3}{p}
+\text{terms of electric degree at least four}.
\tag{6}
\]

At spin difference zero, the contributing invariant sectors at electric degree three are exactly the following.

* Three scalar letters contribute \(s_{(3)}+s_{(1,1,1)}\). For \(N\ge3\), the invariant trilinear tensors of \(\mathfrak g\) are the symmetric and antisymmetric traces. To see completeness directly, the six permutation contractions span the invariants of three matrix slots by Schur–Weyl duality, and traceless projection kills every contraction with a one-cycle. The two surviving three-cycles form the trivial plus sign representation under permutation of the slots.
* One scalar and one degree-two negative letter contribute \(-e_1e_2=-s_{(2,1)}-s_{(1,1,1)}\), because the adjoint bilinear invariant is unique.
* The negative \(p\) letter and the negative \(q=e_3/p\) letter contribute \(+e_3=+s_{(1,1,1)}\), again through the unique adjoint bilinear invariant.

There are no single-adjoint singlets, and no other electric-degree-three, spin-zero combinations. Adding these three contributions proves (5). For \(N=2\), the symmetric trilinear tensor vanishes and the same reasoning gives \(F_{2;3,0}=-s_{(2,1)}+s_{(1,1,1)}\).

In particular, for every \(N\ge3\),

\[
|c_N(3,0,0,0)|=1,
\qquad c_N(2,1,0,0)=c_N(1,1,1,0)=0.
\tag{7}
\]

Equalizing these electric charges therefore decreases the absolute coefficient. This excludes a proof of the geometric majorization theorem by an unqualified finite-rank coefficient inequality or by common-sign flavor multiplicities. The charges in (7) are fixed as \(N\to\infty\), so all their intensive limits are the origin; the required positive interior entropy comparison is unaffected.

## Polynomial inverse estimate

For a finite Laurent polynomial, let \(\|\cdot\|_2\) denote the Euclidean norm of its coefficient array, equivalently its flat-torus \(L^2\) norm. For every homogeneous symmetric polynomial \(F\) of degree \(s\) with nonnegative exponents, write \(F=\sum_\lambda m_\lambda s_\lambda\). Then

\[
\boxed{
\frac{\|F\|_2^2}{6P(s)^2}
\le\sum_\lambda|m_\lambda|^2
\le6\|F\|_2^2,
\qquad P(s)=(s+1)(s+3)(s+5).
}
\tag{8}
\]

This is a finite-rank flavor estimate, not an estimate on the growing gauge rank. The alternants \(z^\rho D(z)s_\lambda(z)\) have disjoint exponent orbits, each with six coefficients of modulus one. Consequently

\[
\|DF\|_2^2=6\sum_\lambda|m_\lambda|^2.
\tag{9}
\]

The upper estimate follows because \(D\) has six coefficients of modulus one. For the lower estimate, consider one root-direction factor \(1-z_j/z_i\). On each lattice string in that direction it sends a finite sequence \(a_n\) to its first difference \(b_n=a_n-a_{n-1}\). If \(a_n\) occupies an interval containing at most \(L\) positions, then

\[
a_n=\sum_{k\le n}b_k,
\qquad \sum_n|a_n|^2\le L^2\sum_n|b_n|^2.
\tag{10}
\]

Before the first, second, and third root factors, every exponent coordinate lies respectively in \([0,s]\), \([-1,s+1]\), and \([-2,s+2]\). The relevant string lengths are therefore at most \(s+1,s+3,s+5\). Applying (10) successively gives \(\|DF\|_2\ge P(s)^{-1}\|F\|_2\), proving (8).

The same identity has the flavor-group interpretation

\[
\sum_\lambda|m_\lambda|^2
=\int_{SU(3)}|F(U)|^2\,dU.
\tag{11}
\]

At fixed \(s\), distinct partitions in (2) give distinct \(SU(3)\) highest weights, since adding a determinant column changes \(s\) by three. The Haar formula (11) also follows from (9) and the Weyl integration formula. The gauge integral has already been performed in \(F\); no diagonal gauge-replica trace is substituted.

## All-charge localization

Use the exact localized norm from [four-charge-localization.md](four-charge-localization.md):

\[
Q_{N,\kappa}(\alpha)
=\sum_{a\in\mathbb Z^4}|c_N(a)|^2
e^{-2\kappa|a-N^2\alpha|_2^2/N^2}.
\tag{12}
\]

Symmetrize the amplitude weight over flavor permutations, leaving the fourth coordinate fixed:

\[
W_{N,\kappa,\alpha}(a)
=\sum_{\sigma\in S_3}
e^{-\kappa|a-N^2\sigma\alpha|_2^2/N^2}.
\tag{13}
\]

The polynomial

\[
F^{W}_{N;s,v}(z)
=\sum_{a_1+a_2+a_3=s}
c_N(a_1,a_2,a_3,v)W_{N,\kappa,\alpha}(a_1,a_2,a_3,v)
z_1^{a_1}z_2^{a_2}z_3^{a_3}
\tag{14}
\]

is symmetric, even at an unequal-electric-charge center. Its character coefficients are exactly

\[
\boxed{
m^{W}_{N,\kappa,\alpha}(\lambda,v)
=\sum_{w\in S_3}\operatorname{sgn}(w)
c_N(\lambda+\rho-w\rho,v)
W_{N,\kappa,\alpha}(\lambda+\rho-w\rho,v).
}
\tag{15}
\]

These localized coefficients need not be integers. Define

\[
Q^{\mathrm{fl}}_{N,\kappa}(\alpha)
=\sum_{s\ge0}\sum_{v\in\mathbb Z}
\sum_{\substack{\lambda\vdash s\\\ell(\lambda)\le3}}
|m^{W}_{N,\kappa,\alpha}(\lambda,v)|^2.
\tag{16}
\]

All sums converge by the complete Gaussian-tail bound in the cited localization note. For every fixed \(\alpha\), \(\kappa>0\), and \(\eta>0\), there is a finite \(C_{\alpha,\eta}\ge1\), independent of \(N\), such that

\[
\boxed{
C_{\alpha,\eta}^{-1}N^{-12}
\bigl(1+Q_{N,\kappa+\eta}(\alpha)\bigr)
\le1+Q^{\mathrm{fl}}_{N,\kappa}(\alpha)
\le216\bigl(1+Q_{N,\kappa}(\alpha)\bigr).
}
\tag{17}
\]

For the upper bound, Cauchy–Schwarz in the six orbit terms and exact flavor symmetry give

\[
Q_{N,\kappa}(\alpha)
\le\sum_a|c_N(a)W_{N,\kappa,\alpha}(a)|^2
\le36Q_{N,\kappa}(\alpha).
\tag{18}
\]

Apply the upper half of (8) slice by slice. For the lower bound, keep the identity-permutation Gaussian in (13) and apply the lower half of (8). With \(t=|a-N^2\alpha|_2/N\) and \(s_\alpha=\alpha_1+\alpha_2+\alpha_3\),

\[
P(s)^2\le(s+5)^6
\le N^{12}(|s_\alpha|+5+\sqrt3t)^6
\le C'_{\alpha,\eta}N^{12}e^{2\eta t^2}.
\tag{19}
\]

Multiplication by the original Gaussian in (12) proves the lower estimate, after increasing the constant to cover the added one. This proof controls the complete charge tail rather than only a quadratic-charge prefix.

Writing

\[
G^{\mathrm{fl}}_{N,\kappa}(\alpha)
=\frac1{2N^2}\log(1+Q^{\mathrm{fl}}_{N,\kappa}(\alpha)),
\]

the exact local-recovery theorem and the squeeze (17) imply

\[
\boxed{
s_-(\alpha)=\lim_{\kappa\to\infty}\liminf_{N\to\infty}
G^{\mathrm{fl}}_{N,\kappa}(\alpha),\qquad
s_+(\alpha)=\lim_{\kappa\to\infty}\limsup_{N\to\infty}
G^{\mathrm{fl}}_{N,\kappa}(\alpha).
}
\tag{20}
\]

Every integer gauge rank is retained. The rank limit still precedes sharpening the localization. This does not require either rate to exist as a common limit, or assume the conjectured gravitational value.

## The retained commutator

The localized multiplicity in (15) is not the ordinary multiplicity in (4) multiplied by the Gaussian at \(\lambda\). The exact difference is

\[
\begin{aligned}
m^{W}_{N,\kappa,\alpha}(\lambda,v)
={}&W(\lambda,v)m_N(\lambda,v)\\
&+\sum_{w\in S_3}\operatorname{sgn}(w)
c_N(\lambda+\rho-w\rho,v)
\bigl[W(\lambda+\rho-w\rho,v)-W(\lambda,v)\bigr].
\end{aligned}
\tag{21}
\]

Although the shifts are bounded and the Gaussian varies slowly on the local scale, the second line can carry the full exponential rate when the first line cancels. Polynomial smallness is not an entropy gap. Equations (15)–(20) retain this line exactly.

Thus flavor symmetry supplies a positive character norm *after* the signed coefficient assembly and localization, with a proved polynomial cost. It does not supply positive ordinary virtual multiplicities or a majorization inequality for the physical coefficient envelope. The next substantive input would be a lower estimate for the complete localized character sum (16), or an actual intensive-charge violation of the geometric majorization inequality. Neither is established here. No numerical study or external independent review was performed.

## Algebra check

One exact inline SymPy calculation, executed with `uv run --no-project --with sympy python -`, expanded the original single-letter function through electric degree three and checked (6). It also extracted the three nonzero alternant coefficients of the polynomial in (5), obtaining \((1,-1,1)\). The output was `PASS: cubic single-letter reduction and exact Weyl coefficients (1,-1,1).` The gauge-invariant tensor count and the norm estimates are proved above; the symbolic check does not replace those arguments.
