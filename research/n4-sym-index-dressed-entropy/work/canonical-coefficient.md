# Interior coefficient consequence of the canonical lower bound

Date: 2026-10-17. The full-index result in [cardy-optimized.md](cardy-optimized.md) has an unconditional, but nonlocal, coefficient consequence. At least one fixed interior charge has positive upper local coefficient rate. The charge is not identified, and this argument supplies no positive lower local rate through all ranks.

## Statement

Use the support cone and physical grading

\[
C=\{\alpha:\alpha_i\ge0,\ \alpha_i+\alpha_4\ge0\ (i=1,2,3)\},
\qquad h(\alpha)=2\sum_{i=1}^3\alpha_i+3\alpha_4.
\tag{1}
\]

Its interior is the geometric domain \(\mathscr D\). Let \(s_+(\alpha)\) denote the upper local rate in the original question. Choose any sufficiently small fixed \(\beta>0\), and put

\[
t=\beta/3,
\qquad
P_*(\beta)=\frac{\pi b}{27}
\left(8-\frac9\xi+\frac1{\xi^3}\right)>0,
\qquad b=\frac{\beta}{2\pi}.
\tag{2}
\]

Here \(\xi\) is the small positive solution of \(b=(\sqrt3\xi/2)\sqrt{(1-\xi)/(1+3\xi)}\), as in the optimized canonical theorem. There is a fixed \(\alpha\in\mathscr D\), possibly depending on \(\beta\), such that

\[
\boxed{
s_+(\alpha)-t h(\alpha)\ge P_*(\beta)>0.
}
\tag{3}
\]

In addition, there are finite constants \(R\) and \(\delta>0\) such that the compact interior set

\[
K_{R,\delta}
=\{\alpha\in C:h(\alpha)\le R,\
\alpha_i\ge\delta,\ \alpha_i+\alpha_4\ge\delta\ (i=1,2,3)\}
\tag{4}
\]

obeys the all-rank lower bound

\[
\liminf_{N\to\infty}\frac1{N^2}
\log\left(1+\sum_{a/N^2\in K_{R,\delta}}
|c_N(a)|e^{-t h(a)}\right)
\ge P_*(\beta).
\tag{5}
\]

The same argument uses any established positive full-index phase lower rate in place of \(P_*\). It does not require that phase to maximize the torus modulus or have real charge gradient.

## Uniform truncation

Write \(n=N^2\) and

\[
M_N(t)=\sum_a|c_N(a)|e^{-t h(a)}.
\tag{6}
\]

The chosen fugacity moduli satisfy \(|x_i|=e^{-2\beta/3}\) and \(|y|=e^{-\beta}\). Thus the triangle inequality and cardy-optimized.md give

\[
M_N(t)\ge |I_{SU(N)}|
=\exp\{nP_*(\beta)+o(n)\}.
\tag{7}
\]

The absolute-letter majorant in [envelope.md](envelope.md) is finite at half these costs. Denote its bound by \(H_t<\infty\), so that

\[
M_N(t/2)\le e^{nH_t}.
\tag{8}
\]

Consequently

\[
\sum_{h(a)>Rn}|c_N(a)|e^{-t h(a)}
\le\exp\{n(H_t-tR/2)\}.
\tag{9}
\]

Choose \(R\) so large that the exponent is negative. Equations (7)–(9) show that the truncated weighted sum with \(h(a)\le Rn\) has lower rate at least \(P_*\).

The section \(C\cap\{h\le R\}\) is compact: \(h\) is strictly positive on every nonzero ray of \(C\). Its scaled lattice count is \(O_R(n^4)\). Therefore there is a sequence \(a_N\in C\cap\mathbb Z^4\), with \(h(a_N)\le Rn\), such that

\[
\frac1n\log|c_N(a_N)|-t h(a_N/n)
\ge P_*+o(1).
\tag{10}
\]

In particular the selected coefficients are nonzero for sufficiently large rank.

## Fixed interior accumulation point

Compactness gives a subsequence on which \(a_N/n\to\alpha\in C\). For every fixed \(\epsilon>0\), the corresponding lattice point eventually lies in the original window \(W_{N,\epsilon}(\alpha)\). Equation (10) then implies

\[
\limsup_{N\to\infty}L_{N,\epsilon}(\alpha)
\ge P_*+t h(\alpha).
\tag{11}
\]

The right side is independent of \(\epsilon\); shrinking the window proves (3) with \(\alpha\in C\). The boundary theorem in [macdonald-cycle.md](macdonald-cycle.md), strengthened quantitatively in [normalized-pieri.md](normalized-pieri.md), says \(s_+=0\) at every finite point of \(\partial C\). Hence this \(\alpha\) lies in \(\mathscr D\).

For the stronger compact-set statement (5), use the same boundary theorem uniformly on the bounded grading section. For each \(\gamma\in\partial C\cap\{h\le R\}\), choose a window whose upper coefficient rate is less than \(P_*/2\). A finite subcover controls a neighborhood of that compact boundary section. Equivalently, the explicit uniform facet-slab estimate supplies the same bound on the union where one of the six facet coordinates is less than a sufficiently small \(\delta\). Since \(e^{-t h(a)}\le1\), this neighborhood contributes weighted rate at most \(P_*/2\). Subtracting it and the tail (9) from the positive sum (7) proves (5).

## Limitation

The maximizing charge in (10) can depend on rank. Compactness selects a subsequence and therefore proves a statement about \(s_+\), not \(s_-\). A phase lower bound, even continuous in its parameter, does not remove this distinction: the available inequalities allow the large coefficients to alternate between separated intensive-charge regions. The compact set in (5) is not an arbitrarily small window around a specified charge.

Thus a positive upper local rate is now known to exist at some fixed interior point. Neither its equality to the prescribed gravitational entropy nor a positive lower local rate at any specified interior point follows from this argument.
