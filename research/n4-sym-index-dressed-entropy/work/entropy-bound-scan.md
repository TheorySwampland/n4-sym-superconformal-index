# Boson and fermion coefficient bound

This note gives a stronger rigorous majorant for the exact signed index, then records an exploratory numerical search for a conflict with the fixed gravitational entropy. The majorant is an algebraic bound. The numerical minimization is not certified and found no counterexample. The large-charge asymptotic and its geometric comparison are proved separately in [entropy-bound-scaling.md](entropy-bound-scaling.md).

## Exact letter decomposition

Use the potentials and convergent chamber \(K\) of [envelope.md](envelope.md), and write \(p=e^{-\beta_4}\), \(q=e^{-\beta_1-\beta_2-\beta_3+\beta_4}\), \(x_i=e^{-\beta_i}\). Define the nonnegative series

\[
B(x,p,q)=\frac{x_1+x_2+x_3}{(1-p)(1-q)},
\qquad
F(x,p,q)=\frac{x_1x_2+x_1x_3+x_2x_3}{(1-p)(1-q)}
+\frac p{1-p}+\frac q{1-q}.
\]

The exact single-letter function is \(f=B-F\). In particular,

\[
\frac{-p-q+2pq}{(1-p)(1-q)}=-\frac p{1-p}-\frac q{1-q}.
\]

The displayed positive and negative letter monomials have disjoint supports after imposing \(pq=x_1x_2x_3\). Thus \(B+F\) is the exact coefficientwise absolute single-letter series. It already improves the coarse single-letter majorant in the envelope note by \(4pq/[(1-p)(1-q)]\).

## Exterior-algebra majorization

There is a further improvement because the negative letters generate exterior algebras, rather than unrestricted bosonic occupation numbers. Define

\[
H_{\rm BF}(\beta)=\sum_{m\ge1}\frac{B(x^m,p^m,q^m)+(-1)^{m+1}F(x^m,p^m,q^m)}m.
\tag{1}
\]

This converges in \(K\) and is real and nonnegative. Equivalently, if \(\mathcal B\) and \(\mathcal F\) are the multisets of positive and negative letter monomials, then

\[
H_{\rm BF}=-\sum_{b\in\mathcal B}\log(1-b)+\sum_{f\in\mathcal F}\log(1+f),
\tag{2}
\]

with all monomials evaluated at the positive radii.

For every rank \(N\ge2\),

\[
\boxed{
\sum_a |c_N(a)|e^{-\beta\cdot a}
\le \exp\bigl[(N^2-1)H_{\rm BF}(\beta)\bigr].
}
\tag{3}
\]

To prove this, take one copy of the adjoint representation \(V\) for every letter monomial, with \(\dim V=N^2-1\). Form the tensor product of symmetric algebras for the positive letters and exterior algebras for the negative letters. Give each exterior generator odd parity. Its graded signed character is exactly the plethystic integrand of the question. Haar integration extracts its invariant part, so \(c_N(a)\) is the even dimension minus the odd dimension of the invariant subspace at charge \(a\). Its absolute value is bounded by the total dimension of that invariant subspace, which is bounded by the dimension before projection onto invariants. The latter weighted generating function is

\[
\prod_{b\in\mathcal B}(1-b)^{-(N^2-1)}
\prod_{f\in\mathcal F}(1+f)^{N^2-1}.
\]

Taking its logarithm gives (3). The positive physical grading makes every graded construction finite at fixed degree; convergence in \(K\) justifies evaluating the products. This argument does not interpret the formal exterior generators as physical cohomology. It also does not take a coefficientwise absolute value of the alternating logarithmic series (1).

In particular, if \(s_+(\alpha)\) is the upper local coefficient rate in the question, then

\[
s_+(\alpha)\le U_{\rm BF}(\alpha)
:=\inf_{\beta\in K}\{H_{\rm BF}(\beta)+\beta\cdot\alpha\}.
\tag{4}
\]

The same window argument as in the envelope note proves (4). Since \(\log(1+r)\le-\log(1-r)\) for \(0<r<1\), this bound is at least as strong as exponentiating the exact absolute letter series, and therefore at least as strong as the original coarse majorant.

## Numerical comparison

The script [entropy-bound-scan.py](entropy-bound-scan.py) evaluates (1), subtracting the scalar and scalar-pair terms with zero derivative degree analytically before truncating the remaining exponentially convergent series. It optimizes the resulting numerical function with analytic gradients and scaled SLSQP variables. Reproduce it with

```shell
uv run --with numpy --with scipy python research/n4-sym-index-dressed-entropy/work/entropy-bound-scan.py
```

The saved output is [entropy-bound-scan.json](entropy-bound-scan.json). The run compared ten exact plateau threshold points from [geometry.md](geometry.md) and 91 regular cores obtained from 100 deterministic random trials. The latter include unequal positive electric charges, some negative electric charges satisfying all pairwise inequalities, and unequal spins. The random-core entropy is a lower bound on the dressed entropy at its projected charge; only the ten plateau values are exact dressed entropies in this scan.

| Plateau parameter \(s\) | Exact dressed entropy | Numerical \(U_{\rm BF}\) | Ratio |
| --- | ---: | ---: | ---: |
| 1.1 | 0.345218 | 2.050754 | 5.940462 |
| 2 | 6.083668 | 12.942449 | 2.127409 |
| 3 | 17.771532 | 31.458469 | 1.770161 |
| 10 | 252.497875 | 356.608135 | 1.412321 |
| 30 | 2392.730167 | 3171.673778 | 1.325546 |
| 100 | 27024.107056 | 35026.997596 | 1.296139 |

All 101 optimizations reported success. The smallest observed ratio was the \(s=100\) plateau point. The search found no instance where the coefficient upper bound fell below the entropy of a feasible core. This is a negative exploratory result, not a theorem that \(U_{\rm BF}\) always exceeds the gravitational functional.

The implementation restricts the two derivative potentials to be at least \(10^{-3}\) and each electric potential to be at least \(10^{-7}\), avoiding expensive exploratory steps close to a singular boundary. The smallest returned derivative potential was about \(0.0233\), so this cutoff was inactive in the saved solutions. The series uses an exponential cutoff of 32. Neither truncation nor optimization uses interval arithmetic; solver success does not certify the global infimum or a rigorous numerical upper bound.

## Directional limitation

For \(r\in\mathbb R_{\ge0}^5\), every \(\beta\in K\) obeys \(\beta\cdot\pi(r)\ge0\). Therefore

\[
U_{\rm BF}(\alpha+\pi(r))\ge U_{\rm BF}(\alpha).
\]

Adding dressing to a fixed core can only weaken this particular test. If a contradiction using (4) exists at a dressed point, its maximizing core already provides at least as strong a contradiction at that core's projected charge. Searching projected regular cores is consequently sufficient in principle for this route, although the finite sample above is far from exhaustive.

The bare \(x_1\) scalar factor gives the useful lower floor

\[
U_{\rm BF}(a,B,B,0)\ge (1+a)\log(1+a)-a\log a.
\]

It grows as \(\log a+1\), whereas the gravitational plateau at fixed \(B\) remains constant. Thus sending \(a\) to infinity along that plateau cannot improve this bound into a contradiction.

The all-ray result in the companion scaling note is stronger: at large overall charge, the optimized bound exceeds the gravitational entropy by the universal leading factor \(1.283656615\ldots\). Gauge-singlet constraints or cancellation must supply additional information before this majorant can test the proposed equality sharply in that regime.
