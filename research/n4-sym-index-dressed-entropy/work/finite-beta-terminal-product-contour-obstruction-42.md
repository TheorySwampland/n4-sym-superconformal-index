# Scalar-pole obstruction to a common terminal product contour

Date: 2026-10-25. Batch 42. Continuing the terminal local equilibrium does not by itself construct a common one-particle contour for the original conditional integral. In fact, no fixed Jordan contour containing the exact terminal support can remain free of scalar pair poles for all sufficiently large physical ranks. The obstruction already comes from the scalar Cauchy factor; the complete physical bath does not cancel these poles.

This statement concerns product contours \(C^N\). It does not obstruct the configuration-dependent descending chains constructed in batch 41, or a decomposition retaining exterior terms, connectors and residue cycles. It explains one specific limitation of using another local response or CDF continuation as a substitute for the global connection.

## A nesting lemma

Let \(C\subset\mathbb C^*\) be a Jordan curve of winding one around zero, with bounded interior \(\Omega\). Put

\[
\zeta=e^{2\pi i/5},\qquad q_n=\zeta e^{-\delta_n},
\qquad \delta_n>0,\quad\delta_n\longrightarrow0.
\tag{1}
\]

**Lemma.** If \(C\cap q_nC=\varnothing\) for infinitely many \(n\), then \(\zeta C=C\), and \(\Omega\) is star-shaped with respect to zero.

Both Jordan curves enclose zero. Their disjointness makes their interiors nested. Since multiplication by \(q_n\) strictly decreases area, the nesting direction is

\[
q_n\overline\Omega\subset\Omega.
\tag{2}
\]

Taking a subsequential limit gives \(\zeta\Omega\subset\overline\Omega\). The left side is open, and a Jordan domain equals the interior of its closure, so \(\zeta\Omega\subset\Omega\). The two domains have equal area. A proper inclusion of these Jordan domains would leave an open set of positive area, hence \(\zeta\Omega=\Omega\).

Iterating (2) five times gives \(e^{-5\delta_n}\Omega\subset\Omega\). For every \(r\in(0,1)\), choose positive integers \(k_n\) with \(e^{-5k_n\delta_n}\to r\). Iteration and the same open-set argument yield \(r\Omega\subset\Omega\). This proves star-shapedness.

In a star-shaped Jordan domain, a ray from zero has at most one boundary intersection transverse to that ray. Indeed, the intersection of the open domain with the ray is an interval starting at zero, and a transverse boundary point must be its unique endpoint.

The same conclusion applies to a sequence of Jordan contours \(C_n\) converging regularly in \(C^1\) to a Jordan limit \(C\), with zero uniformly inside, if \(C_n\cap q_nC_n=\varnothing\). One applies the preceding nesting and iterates \(q_n^5\) at each rank, then passes to the limiting domains. Thus allowing a uniformly regular small rank-dependent perturbation does not remove the obstruction below.

## Certified terminal incompatibility

Let \(\chi\) be the exact terminal positive-mass transport from [batch 40](finite-beta-terminal-cdf-40.md), with endpoint

\[
b=0.7444828430811031-0.7302720623697617i,
\qquad \mathcal A=\{e^{i\chi(x)}:-1\le x\le1\}.
\tag{3}
\]

Its derivative obeys \(\operatorname{Re}\chi'>0.4671457380\) on the real interval. Hence every point of the interior support arc is transverse to the radial direction in the \(z=e^{i\theta}\) plane.

The [new postprocessor](finite-beta-terminal-product-contour-obstruction-42.py) uses only the saved interval node values and global derivative bound from batch 40. It does not solve another equilibrium, CDF equation or Hessian problem. Its [certificate](finite-beta-terminal-product-contour-obstruction-42.json) selects the interior node

\[
\theta_+=\chi(x_{164})
\simeq0.699764504-0.712622070i.
\tag{4}
\]

Put \(\alpha=2\pi/5\) and \(v=\alpha-\operatorname{Re}\theta_+\). The saved nodes 348 and 349 strictly bracket the value \(v\simeq0.556872557\) in their real angular coordinates. Since \(\operatorname{Re}\chi\) is strictly increasing, there is a unique intermediate real point \(x_*\) satisfying

\[
\operatorname{Re}\chi(x_*)=v.
\tag{5}
\]

The endpoint image enclosures and the global bound \(|\chi'|<2.639060173\) give, throughout that short interval,

\[
\operatorname{Im}\chi(x_*)<-0.6246189008.
\tag{6}
\]

By oddness, the two points

\[
z_1=e^{i(\theta_+-\alpha)}\in\zeta^{-1}\mathcal A,
\qquad
z_2=e^{i\chi(-x_*)}\in\mathcal A
\tag{7}
\]

have exactly the same argument. Their radii satisfy

\[
|z_1|>2.0393315228,
\qquad |z_2|<0.5354654551,
\qquad |z_1|-|z_2|>1.5038660677.
\tag{8}
\]

Both are transverse points of their respective support arcs. Therefore a \(\zeta\)-invariant Jordan curve containing \(\mathcal A\) cannot bound a star-shaped domain: it would contain both transverse points in (7) on the same ray. Combined with the lemma, this proves the claimed obstruction.

## Consequence for the original conditional cycle

The scalar factor contains

\[
K_q(z,w)=\frac1{1-qz/w}.
\tag{9}
\]

Thus a regular common product contour requires \(C\cap q_NC=\varnothing\). At the noncoincidence relation \(w=q_Nz\), the Cauchy determinant's Vandermonde numerator is nonzero for generic remaining variables. The complete regular bath is holomorphic and nonzero near these scalar divisors: its product parameters have modulus bounded strictly below one there, uniformly for sufficiently small \(\delta_N\). The scalar pole is therefore genuine, including after removal of the fixed Gaussian head.

For the physical sequence \(\delta_N=\beta/N^2\), the lemma and (8) imply:

\[
\boxed{\quad
\text{Every fixed Jordan contour containing the terminal support meets}
\ q_NC\ \text{for all sufficiently large }N.
\quad}
\tag{10}
\]

A regularly converging family of product contours whose limit contains the terminal support is ruled out in the same way. General configuration-dependent chains, rank-dependent singular limits, and chains with explicitly retained residue contributions are outside this assertion.

The [batch-33 full-torus connection](finite-beta-full-tail-core-connection-33.md) already avoids this problem by expanding only the pole-sensitive exterior rows and columns and retaining their explicit remainder. The [batch-41 descending core](finite-beta-finite-head-descending-core-41.md) supplies signed local noncancellation. Neither fact bounds that exterior remainder at the terminal source. Certifying \(g'\), the CDF transport, and the trace response over the whole endpoint path would provide coherent local cores, but would not remove this global scalar-pole issue or establish their dominance in the original integral.

The large-positive-source anchor pursued separately can identify the original conditional circle integral with a small complex core by a genuine signed estimate. Continuing that identification to the terminal point still needs control of the complementary chains. Equation (10) specifies why a single smooth product-contour deformation cannot supply that control.

Reproduce the bounded geometric postprocessing with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-terminal-product-contour-obstruction-42.py
~~~
