# Exact-wall theta interaction and determinant obstruction

The specialization

\[
q=-p^{50},\qquad x_1=x_2=x_3=-p^{17},\qquad 0<|p|<1
\]

has an exact finite theta pair weight. Its shift equation separates a Cauchy factor from a nonconstant elliptic interaction. The Cauchy factor has a pole on the original unitary cycle, canceled by the interaction. Consequently this separation does not give an independently integrable free Fermi gas. No all-rank constant-term evaluation or signed-pressure lower bound is established here.

All statements below hold for arbitrary complex \(p\) in the disk. In particular, they do not require a real nome or an asymptotic limit. They apply at \(|p|=\exp(-c/17)\), \(c=68\sqrt{17}\pi/1361\), without selecting the phase of \(p\).

## Pair identity

Write \(\Gamma(z)=\Gamma(z;p,q)\), and use \(\theta(z;t)=(z;t)_\infty(t/z;t)_\infty\). The complete unordered-root pair is

\[
W(z)=\frac{[\Gamma(-p^{17}z)\Gamma(-p^{17}/z)]^3}{\Gamma(z)\Gamma(1/z)}.
\]

Define

\[
A(z)=\theta(z;p)\theta(1/z;q),\qquad
D(z)=\prod_{r=0}^{33}\theta(p^rz;q)\theta(p^r/z;q).
\]

Then, including all constants,

\[
\boxed{W(z)=\frac{A(z)^4}{D(z)^3}.}
\tag{1}
\]

Indeed reflection and the two gamma shift equations give

\[
\Gamma(-p^{17}z)\Gamma(-p^{17}/z)
=\frac{\Gamma(qp^{-33}z)}{\Gamma(p^{34}z)}
=\frac{\theta(p^{-33}z;p)}{\prod_{r=-33}^{33}\theta(p^rz;q)}.
\]

The numerator is \(-p^{-561}z^{33}\theta(z;p)\), while the denominator is \(-p^{-561}z^{33}D(z)/\theta(1/z;q)\). Their ratio is \(A/D\). The vector pair equals \(A\), proving (1). No normalization depending on \(N^2\) has been discarded.

## Shift and interaction

The elementary theta shift formula yields

\[
\frac{A(qz)}{A(z)}
=p^{-1275}z^{-51}\frac{\theta(-z;p)}{\theta(z;p)},
\qquad
\frac{D(qz)}{D(z)}=p^{-1700}z^{-68}.
\]

All monomials cancel in (1), leaving

\[
\boxed{\frac{W(qz)}{W(z)}
=\left[\frac{\theta(-z;p)}{\theta(z;p)}\right]^4.}
\tag{2}
\]

In particular \(W(q^2z)=W(z)\), where \(q^2=p^{100}\). Set

\[
S(z)=\left[\frac{\theta(z;p)}{\theta(-z;p)}\right]^2,
\qquad H(z)=\frac{W(z)}{S(z)}.
\]

Since \(S(qz)/S(z)=[\theta(-z;p)/\theta(z;p)]^4\),

\[
\boxed{W(z)=S(z)H(z),\qquad H(qz)=H(z).}
\tag{3}
\]

The \(q\)-shift equation therefore sees only \(S\); the original integral still contains every factor of \(\prod_{i<j}H(z_i/z_j)\). An elliptic insertion need not be small or constant, and (3) gives no permission to drop it from a residue expression.

## Divisor

Use \(R=p^{100}\). All representatives listed in the following table are distinct on \(\mathbb C^*/R^{\mathbb Z}\). A positive order denotes a zero, and a negative order denotes a pole.

| Point | Exponent \(k\pmod {100}\) | Order of \(W\) |
| --- | --- | --- |
| \(p^k\) | \(0\) | \(2\) |
| \(p^k\) | \(1,\ldots,33\) or \(67,\ldots,99\) | \(1\) |
| \(p^k\) | \(34,\ldots,66\) | \(4\) |
| \(-p^k\) | \(50\) | \(-2\) |
| \(-p^k\) | \(17,\ldots,49\) or \(51,\ldots,83\) | \(-3\) |
| \(-p^k\) | All remaining exponents | \(0\) |

For example, \(\theta(z;p)^4\) contributes order four at every \(p^k\). The other numerator factor contributes order four at \(q^{\mathbb Z}\). The denominator contributes order three at each \(q^{\mathbb Z}p^{\pm r}\), with the two occurrences at \(r=0\) counted separately. This proves the table directly. The total degree is 200: 200 zeros and 200 poles, counting multiplicity.

After subtracting the divisor of \(S\) and passing to \(\mathbb C^*/q^{\mathbb Z}\), the interaction \(H\) has

\[
\begin{aligned}
&\text{simple poles at }p^{\pm r},\quad r=1,\ldots,33,\\
&\text{double zeros at }p^k,\quad k=34,\ldots,66.
\end{aligned}
\tag{4}
\]

It has degree 66 and no divisor at \(z=1\). Thus the interaction remains nontrivial after the exact shift simplification.

## Determinant boundary

Up to a constant sign, \(S\) has the usual elliptic Cauchy pair form:

\[
\frac{\theta(z;p)\theta(1/z;p)}{\theta(-z;p)\theta(-1/z;p)}=-S(z).
\]

Elliptic Cauchy determinants are the ingredient used to turn the Schur index into a free Fermi gas; see [Drukker, arXiv:1510.02480, section 1.1, equations (1.1)–(1.8)](https://arxiv.org/html/1510.02480#S1.SS1). This observation supplies an algebraic comparison, not an evaluation of the present integral.

There are two concrete obstructions to importing that evaluation.

* The full \(W\) has 66 triple poles per \(R\)-period. A single ordinary Frobenius pair factor has simple paired poles, or a double pole when the pair coincides. A pullback by an elliptic isogeny preserves local pole multiplicity. Hence \(W\) is not such a single factor, including after that type of change of period. This does not exclude more elaborate sums, products, or matrix-valued determinants.
* The extracted \(S\) has a double pole at \(z=-1\), on the original unit circle. Equation (4) includes a double zero there because \(p^{50}\) and \(-1\) represent the same point modulo \(q\). The original \(W(-1)\) is finite and nonzero. Therefore the cancellation between \(S\) and \(H\) must be retained; the integral of the Cauchy factor alone is not the ordinary convergent free-Fermi integral on this cycle.

The positive-multiplicity theta products in ordinary elliptic Dyson denominator identities also do not match the mixed zero and pole divisor above. This is a mismatch with those direct applications, not a theorem excluding every possible constant-term identity.

## Rank-dependent pole order

The finite number of pole locations does not bound the complexity of residues uniformly in rank. Take \(N=2M\), and choose a triple-pole ratio \(a=-p^k\), with \(k\in\{17,\ldots,49,51,\ldots,83\}\). In the meromorphic continuation, put \(M\) eigenvalues near one point and \(M\) near a second point with ratio \(a\). Split each cluster by generic displacements of common size \(\varepsilon\).

There are \(2\binom M2\) same-cluster pairs, each giving a double zero, and \(M^2\) cross-cluster pairs, each giving a triple pole. Consequently

\[
\prod_{i<j}W(z_i/z_j)
=C\varepsilon^{4\binom M2-3M^2}(1+O(\varepsilon))
=C\varepsilon^{-M^2-2M}(1+O(\varepsilon)),
\qquad C\ne0.
\tag{5}
\]

At the central double pole \(a=-p^{50}\), the same count gives only \(\varepsilon^{-2M}\). The extra interaction therefore creates pole orders quadratic in rank. This is a local statement about the meromorphic integrand; it makes no claim that these clusters contribute to the original cycle or dominate its signed integral.

## Real-nome control

For the separate restriction \(p=P\in(0,1)\), every complete-source gap is positive:

\[
1-f_m=
\begin{cases}
\displaystyle\frac{(1+P^{17m})^3}{(1-P^m)(1+P^{50m})},&m\text{ odd},\\[6pt]
\displaystyle\frac{(1-P^{17m})^3}{(1-P^m)(1-P^{50m})},&m\text{ even}.
\end{cases}
\]

Because \(f_m\) decays exponentially and \(\sup_m\Re f_m<1\), the full signed convergence argument in [one-nome-bethe-cancellation-30.md](one-nome-bethe-cancellation-30.md) applies. The index converges to its nonzero confined product and has zero \(N^2\)-pressure on this real slice. No continuation of that conclusion to a nonreal phase of \(p\) is asserted.
