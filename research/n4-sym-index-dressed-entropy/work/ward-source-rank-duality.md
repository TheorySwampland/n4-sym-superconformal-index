# Finite source and the rank transformation mismatch

Date: 2026-10-20. The complete finite-superalphabet trace has an exact grouped unitary-integral formula. Its source changes the pair interaction, rather than merely adding finitely many external flavors. Even one additional ordinary source letter produces multiple \(h\)-Pochhammer factors of unbounded order. A pole-divisor argument excludes a direct representation of that pair symbol by finitely many usual elliptic or multiple-gamma factors with monomial fugacity parameters. Consequently the standard Rains rank transformation cannot be applied to this source by such a parameter substitution. This is an obstruction to a direct integral identification, not to an auxiliary integral identity or a new trace-level duality.

## Complete grouped trace

Use the finite alphabet from [the Frobenius extraction note](ward-frobenius-source-extraction.md):

\[
A_m=1+\sum_{i=1}^D x_i^m-\sum_{j=1}^D(-y_j)^m,
\qquad c_m=h^mA_m,
\qquad M_m=(1-q^m)(1-u^m).
\]

Let

\[
\mathcal Z_D(h;X,Y)
=\sum_{d\ge0}h^d
\operatorname{Tr}_{\Lambda_d}(\Psi_A\mathsf R_\xi),
\qquad
\mathscr Z_c=\prod_{m\ge1}(1-c_m)^{-1}.
\]

The arbitrary-activity identity in [the Gaussian Ward note](ward-gaussian.md#constant-term-realization), with activity \(b_m=-c_m\), gives

\[
\boxed{
\mathcal Z_D
=R_\infty\mathscr Z_c
\sum_{N\ge0}\xi^N I_N(c;q,u),
\qquad
I_N=
\mathbb E_{U(N)}
\exp\!\left[
\sum_{m\ge1}
\frac{a_m}{m}|\operatorname{Tr}U^m|^2
\right],
}
\tag{1}
\]

\[
a_m=1-\frac{M_m}{1-c_m},
\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
\tag{2}
\]

Here \(I_0=1\). The full prefactor and every rank are retained. The identity is coefficientwise in \(h,\xi\), as in [the hook specialization](ward-hook-resummation.md#all-parameter-normal-ordering). Absolute convergence of the grand sum on an arbitrary complex parameter torus is not an input.

After combining the off-diagonal Haar factor with the exponential, its oriented pair symbol is

\[
\boxed{
\mathscr K_c(z)=
\exp\!\left[
-\sum_{m\ge1}
\frac{M_m z^m}{m(1-c_m)}
\right].
}
\tag{3}
\]

For example, where the expressions are convergent, the diagonal scalar is \(\exp(N\sum_{m\ge1}a_m/m)\), and the remaining constant term is

\[
I_N=
\frac{\exp(N\sum_{m\ge1}a_m/m)}{N!}
\operatorname{CT}_{z_1,\ldots,z_N}
\prod_{i\ne j}\mathscr K_c(z_i/z_j).
\tag{4}
\]

The constant-term chamber in (4) is inherited from the Haar expression in (1); formula (3) can first be read for \(|z|<1\). No absolute contour estimate is made.

The scalar factor already has a uniform source-radius bound. Put \(\delta=1-H\), and assume

\[
r=\sum_i|x_i|+\sum_j|y_j|\le c\delta,
\qquad 0<c<1.
\]

In the joint coefficient norm evaluated at these radii,

\[
\begin{aligned}
\|\mathscr Z_c\|
&\le
\prod_{m\ge1}
\frac1{1-H^m\left(1+\sum_i|x_i|^m+\sum_j|y_j|^m\right)}
\\
&\le
\mathcal Z(H)
\prod_{m\ge1}
\left(1-\frac{H^mr^m}{1-H^m}\right)^{-1}
\le \mathcal Z(H)\mathcal Z(c),
\qquad
\mathcal Z(t)=(t;t)_\infty^{-1}.
\end{aligned}
\tag{5}
\]

The last inequality uses \(r^m\le c^m\delta^m\) and \(\delta^m\le1-H^m\). The estimate is independent of \(D\). Thus the scalar factor in (1) is compatible with a universal total source radius; the native interaction remains the issue.

## Multiple-Pochhammer expansion

It suffices to keep one ordinary source letter, setting \(D=1\) and \(y_1=0\), so that

\[
c_m=h^m(1+x^m).
\]

For each \(k\ge0\), define

\[
\mathscr P_k(z;h)
=\exp\!\left[
-\sum_{m\ge1}\frac{z^m}{m(1-h^m)^{k+1}}
\right]
=\prod_{n\ge0}(1-zh^n)^{\binom{n+k}{k}},
\tag{6}
\]

\[
\mathscr K_k(z)
=\frac{\mathscr P_k(z;h)\mathscr P_k(quz;h)}
{\mathscr P_k(qz;h)\mathscr P_k(uz;h)}.
\]

The geometric expansion

\[
\frac1{1-h^m(1+x^m)}
=\sum_{k\ge0}
\frac{(hx)^{km}}{(1-h^m)^{k+1}}
\tag{7}
\]

gives the exact formal-source factorization

\[
\boxed{
\mathscr K_c(z)
=\prod_{k\ge0}\mathscr K_k((hx)^kz).
}
\tag{8}
\]

Each fixed source coefficient involves only finitely many \(k\). Nevertheless, a nonzero source does not leave a fixed finite collection of ordinary gamma factors: the denominator power and the multiplicity \(\binom{n+k}{k}\) increase with \(k\).

For a general finite superalphabet, write its nonconstant part as \(\sum_\alpha\epsilon_\alpha t_\alpha\), where \(t_\alpha=x_i\) with sign \(+1\) or \(t_\alpha=-y_j\) with sign \(-1\). For an ordered word \(w=(\alpha_1,\ldots,\alpha_k)\), set \(t_w=\prod_at_{\alpha_a}\), \(\epsilon_w=\prod_a\epsilon_{\alpha_a}\). The same calculation gives

\[
\mathscr K_c(z)
=\prod_{k\ge0}\ \prod_{|w|=k}
\mathscr K_k(h^kt_wz)^{\epsilon_w}.
\tag{9}
\]

Equation (9) is an exact source expansion, not a proposal to estimate its factors separately. Finite source rank does not bound the order \(k+1\) of these factors.

## Direct finite-gamma obstruction

Consider finite products and ratios of ordinary elliptic gamma or finite-order multiple-Pochhammer factors whose nomes and arguments are Laurent monomials in the independent fugacities, times fixed constants. The coefficient of \(z\) in the logarithm of such an oriented pair symbol, or the corresponding Laurent Fourier coefficient of a symmetrized pair symbol, is a rational function with poles only on coordinate or binomial divisors. Indeed each logarithmic coefficient has a monomial numerator divided by finitely many factors \(1-\mathfrak m\), with \(\mathfrak m\) a monomial nome. Taking a finite sum preserves that property.

For (3) with one ordinary source letter, the same coefficient is

\[
[z]\log\mathscr K_c(z)
=-\frac{(1-q)(1-u)}{1-h-hx}.
\tag{10}
\]

For independent \(q,u,h,x\), the trinomial \(1-h-hx\) is irreducible and is not a binomial divisor. Its pole is not canceled by the numerator. Therefore

\[
\boxed{
\text{The generic pair symbol (3) is not a finite gamma product
under monomial fugacity substitutions.}
}
\tag{11}
\]

The statement concerns direct identification of the pair symbol. It permits cancellation after integration, extra integration variables, nonmonomial transformations, infinite products such as (8), and identities for the complete rank sum. In particular it is not a singularity claim about the completed trace.

## Native paired source and Rains transformation

The paired source in [the density-conjugation note](ward-macdonald-density-conjugation.md) has a simpler source dependence, but its source-free pair symbol is already

\[
\mathscr K_0(z)
=\frac{(z,quz;h)_\infty}{(qz,uz;h)_\infty}
=\frac{K_{h,u}(z)}{K_{h,u}(qz)},
\qquad
K_{h,u}(z)=\frac{(z;h)_\infty}{(uz;h)_\infty}.
\tag{12}
\]

For ordinary finite paired alphabets \(A,B\), its external factors are exactly

\[
\prod_{i,a\in A}\frac1{(az_i;h)_\infty}
\prod_{i,b\in B}\mathscr K_0(b/z_i).
\tag{13}
\]

Signed letters invert the corresponding factors. These are one-body factors; they cannot cancel the moving pair divisor contributed by the extra \(q\)-shifted kernel in (12).

[Rains's \(A_n\leftrightarrow A_m\) transformation, Theorem 4.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p03-p.pdf), applies to the Type I pair density

\[
\prod_{i<j}
\frac1{\Gamma(z_i/z_j;p,r)\Gamma(z_j/z_i;p,r)}
\]

with \(L=n+m+2\) paired external gamma flavors and balancing \(\prod_{a=1}^{L}s_at_a=(pr)^{m+1}\). With \(N=n+1\), the transformed number of eigenvalues is \(m+1=L-N\). Thus a source rank of order \(D\) would require \(N+O(D)\) appropriate balanced flavor pairs, together with the specified pair density. Equations (12)–(13) do not supply these hypotheses.

The rank-changing Type II theorem in [van de Bult, Theorem 3.1](https://arxiv.org/pdf/0912.3812) uses the prescribed \(BC_n\) gamma ratio \(\Gamma(tz_i^{\pm1}z_j^{\pm1})/\Gamma(z_i^{\pm1}z_j^{\pm1})\), reflection factors, and additional paired flavor constraints. A single trigonometric Macdonald kernel is a degeneration of that pair ratio. The generic ratio of two shifted kernels in (12), with the retained \(q\)-bath, is not that specialization.

These comparisons exclude a direct invocation of those theorems for the current integrand. They do not classify all possible transformations. To remove native rank while keeping the complete source, a new ingredient would have to transform the thermal Macdonald trace kernel or the infinite source tower itself. No such identity, and no bound of the required form \(\exp[C(D+1)^2(1-H)^{-k}]\), is established here.
