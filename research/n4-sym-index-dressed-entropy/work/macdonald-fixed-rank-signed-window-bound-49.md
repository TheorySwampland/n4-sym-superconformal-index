# Fixed-rank signed extraction and the second polar deficit

Date: 2026-10-27. Batch 49, from `2c8e695`. A completed terminating depth-one current at fixed gauge rank and fixed normal order has polynomial coefficient cost in the insertion degree and the nome window. Its complete transverse source adds only an exponential in the square root of the source cutoff. Combined with the [exact second-deficit reduction](macdonald-second-deficit-polar-reduction-49.md), this proves an actual \(e^{O(N)}\) joint-window bound at \(N=2m\ge6\), polar order \(m-2\), for the original central filter and every positive first-mode mark.

The signed continuation is essential. It converts large radial factors into Laurent translations and fixed binomial denominators. The constants below depend on the fixed residual graph. No estimate uniform in a growing polar deficit is asserted.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The only external theorem used is Brion's rational generating-function identity, in the form stated in [De Loera and Sturmfels, *Algebraic Unimodular Counting*, Theorem 3.1 and Section 3](https://arxiv.org/pdf/math/0104286). The specialization and coefficient estimate are derived below. No numerical computation, scan, old calculation, or independent review was used.

## Actual fixed-rank current

Put

\[
t=-s/p,\qquad u=p^2,\qquad h=1-s^2,\qquad
\tau=-s,\qquad q=\tau z,
\qquad
c(s,p)=\frac{1-p}{(1+s)(1+s/p)}.
\tag{1}
\]

At residual rank \(r\), the complete \(U\) current is

\[
\mathcal I_r^U[F]
=\frac{c(s,p)^r}{r!}\operatorname{CT}_{\mathrm{phys}}
\left[
F(W)\mathcal B_r^U(s,p,z;W)
\prod_{i\ne k}
\frac{(1-W_i/W_k)(1-pW_i/W_k)}
{(1+sW_i/W_k)(1+sp^{-1}W_i/W_k)}
\right].
\tag{2}
\]

The defining chamber is \(|s|<|p|<1\). Continuation from this chamber fixes the current throughout the argument. The complete relative source is

\[
\boxed{
\log\mathcal B_r^U
=\sum_{n\ge1}
\frac{z^n(1+p^n)(1-\tau^n)(1-(\tau/p)^n)}
{n(1-(\tau z)^n)}X_n(W),
\qquad
X_n(W)=\sum_{i,k}(W_i/W_k)^n.
}
\tag{3}
\]

For \(SU\), replace \(c^r\) by \(c^{r-1}\) and \(X_n\) in (3) by \(X_n-1\). This divides out the full abelian current before any normal coefficient is taken.

Write

\[
J^G_{r,b}[F]=[h^b]\mathcal I_r^G[F],
\qquad G\in\{U,SU\},
\qquad
\|H\|_{P,D}
=\sum_{d=0}^{D}\sum_{|\nu|\le P}|[p^\nu z^d]H|.
\tag{4}
\]

Let \(F\) be common-rotation invariant, with Fourier bandwidth at most \(K\) in every remaining coordinate after \(W_r=1\), and let

\[
M_r(F)=\sup_{|W_i|=1}|F(W)|.
\]

For every fixed \(r\) and fixed integer \(b\), there are constants \(C,c\), depending on \(r,b\) but not on \(P,D,K,F\), such that

\[
\boxed{
\|J^G_{r,b}[F]\|_{P,D}
\le C(1+P+D+K)^c
e^{C\sqrt{D+1}}M_r(F).
}
\tag{5}
\]

The claim is trivial below the actual pole order. For the application here only \((r,b)=(4,0),(2,1),(2,0)\) is needed. Equation (5) concerns their complete finite parts and normal derivatives, including all continued contacts.

## Signed flow estimate

The needed finite-graph statement is the following. Fix a directed multigraph, its incidence matrix \(A\), and edge weights

\[
w_e(s,p)=\epsilon_e s^{a_e}p^{k_e},
\qquad \epsilon_e\in\{1,-1\},\quad a_e,k_e\in\mathbb Z.
\]

Assume an initial chamber where its geometric products converge. For an integer imbalance vector \(\beta\), consider

\[
T_\beta(s,p)
=\operatorname{CT}_{W}
\left[W^{-\beta}\prod_e(1-w_eW^{A_e})^{-1}\right]
=\sum_{\substack{x\ge0,\ x\in\mathbb Z^E\\Ax=\beta}}w^x.
\tag{6}
\]

Loops can be treated as separate geometric factors. For every fixed normal order \(b\), there are graph-dependent constants \(C,c\) such that the continued expression satisfies

\[
\boxed{
\sum_{|\nu|\le P}
|[p^\nu h^b]T_\beta(\sqrt{1-h},p)|
\le C(1+P+\|\beta\|_1)^c.
}
\tag{7}
\]

Fixed finite Laurent numerators, repeated denominators, and fixed scalar binomial factors preserve this conclusion. Repeated factors may simply be represented by parallel edge occurrences.

To prove (7), take the flow polyhedron

\[
\mathcal P_\beta=\{x:Ax=\beta,\ x_e\ge0\}.
\tag{8}
\]

It is pointed. Its lattice-point generating function is rational, even when the flow set is infinite. Brion's identity expresses it as the sum of the generating functions of its vertex cones; this is an equality of rational functions and does not require the separate cone series to converge in the original chamber.

Here are the uniformity details in the varying vector \(\beta\). Replace the lower bounds by \(x_e\ge-\delta_e\), where the positive rational numbers \(\delta_e\) are sufficiently small and generic. This leaves every integer point unchanged and makes the polyhedron simple. A single choice works for every integral \(\beta\): each candidate basis coordinate is an integer linear form in \(\beta\), plus a bounded linear form in \(\delta\); take the latter smaller than one and avoid its finitely many zero hyperplanes.

An incidence-matrix basis is a forest. Its inverse entries are \(0,1,-1\), so every basis solution has size \(O_A(1+\|\beta\|_1)\). The tangent-cone directions are the associated fundamental circuits, independent of \(\beta\). Their nonbasis coordinates form the standard lattice basis. Thus each cone is unimodular and contributes a single translated orthant generating function. Its first lattice point is the integral basis solution obtained by setting the nonbasis coordinates to zero. In particular there is a representation

\[
\sum_{Ax=\beta,\ x\ge0}v^x
=\sum_{B\in\mathcal S(\beta)}
\frac{v^{u_B(\beta)}}
{\prod_{e\notin B}(1-v^{c_{B,e}})},
\tag{9}
\]

with the following properties:

* The set of possible bases and circuit vectors is finite and depends only on the graph.
* The number of terms and denominator factors is bounded by a graph-dependent constant.
* Each numerator exponent obeys \(\|u_B(\beta)\|_1\le C_A(1+\|\beta\|_1)\).

These assertions also cover boundary imbalance vectors: the generic lower-bound perturbation handles degenerate vertices without changing their integer-point series.

Specializing \(v_e=w_e(s,p)\) directly in separate terms of (9) can produce artificial factors \(1-1\). Introduce fixed generic integers \(\rho_e\) and first set

\[
v_e=w_e(s,p)e^{\rho_e\varepsilon}.
\tag{10}
\]

Choose them so that \(\rho\cdot c_{B,e}\ne0\) for every circuit in (9). In the original convergence chamber the full left side is holomorphic at \(\varepsilon=0\). Consequently its specialization is the sum of the constant Laurent coefficients in \(\varepsilon\) of the right side. Negative powers cancel in that sum.

Only a bounded number of \(\varepsilon\)-derivatives is required. Derivatives of a translated numerator contribute powers of \(\rho\cdot u_B(\beta)\), hence polynomial factors in \(1+\|\beta\|_1\). Derivatives of a denominator only raise its fixed power. We obtain a bounded number of terms of the form

\[
p^{\mu(\beta)}s^{\lambda(\beta)}
\frac{Q_\beta(p,s)}
{\prod_a(1-\sigma_a p^{k_a}s^{\ell_a})^{d_a}},
\tag{11}
\]

where all denominator data and the support of \(Q_\beta\) belong to a fixed finite list, \(|\mu|+|\lambda|\le C_A(1+\|\beta\|_1)\), and the coefficients of \(Q_\beta\) are polynomially bounded in \(1+\|\beta\|_1\). No remaining denominator is identically zero.

Now set \(s=\sqrt{1-h}\). Factors with \(k_a=0\) have a bounded pole order in \(h\), or are nonzero at \(h=0\). At a fixed Laurent order \(b\), their coefficients and those of \(s^{\lambda(\beta)}\) cost only another fixed polynomial in \(1+\|\beta\|_1\). The other factors give fixed powers of \(1-\sigma_a p^{k_a}\). Negative \(k_a\) are inverted algebraically before expanding at \(p=0\). Their coefficient norms through degree \(L\) are polynomial in \(L\), since the remaining denominator is a fixed finite product of factors \((1\pm p^k)^{-d}\), with \(k,d\ge1\).

The translations in (11) mean that only \(L\le P+C_A(1+\|\beta\|_1)\) can enter the requested window. This proves (7). The operations specialize the rational function obtained in the defining chamber; they do not assign a new compact contour to the continued kernel.

## Complete source and normal derivative

The virtual alphabet in the numerator of (3) has eight letters, counting multiplicity and signs. At source degree \(d\), its plethystic exponential is a finite Laurent polynomial in \(p,W\) and a polynomial in \(\tau\), with

\[
|\deg_p|\le d,\qquad
|\deg_{W_i}|\le d,\qquad
0\le\deg_\tau\le2d.
\tag{12}
\]

Indeed, a letter from the \(a\)-th geometric denominator term has source degree \(a+1\), a nome exponent in \(\{-1,0,1\}\), and a \(\tau\)-exponent between \(a\) and \(a+2\). Products preserve (12).

Before setting \(\tau=-\sqrt{1-h}\), the absolute Laurent coefficient series is majorized by

\[
\prod_{a\ge1}(1-z^a)^{-8r^2}.
\tag{13}
\]

For \(SU\), the same bound applies because the Laurent coefficient sum of \(X_n-1\) is \(r^2-1\le r^2\). Both numerator and denominator Euler factors are included in (13).

At radius \(z=e^{-\eta}\), the logarithm of (13) is at most \(4\pi^2r^2/(3\eta)\). Optimizing the coefficient cutoff gives a constant \(C_r\) with

\[
\sum_{d=0}^{D}
\|[z^d]\mathcal B_r^G\|_{\ell^1(p,\tau,W)}
\le e^{C_r\sqrt{D+1}}.
\tag{14}
\]

At a fixed normal order \(a\), a monomial \(\tau^v\), \(0\le v\le2D\), contributes

\[
[h^a](-\sqrt{1-h})^v
=(-1)^{v+a}\binom{v/2}{a}.
\]

Its magnitude is at most \((D+a+1)^a\). Therefore, for each fixed \(R\),

\[
\boxed{
\sum_{a=0}^{R}\sum_{d=0}^{D}
\|[h^az^d]\mathcal B_r^G\|_{\ell^1(p,W)}
\le C_R(1+D)^R e^{C_r\sqrt{D+1}}.
}
\tag{15}
\]

All normal jets needed for the fixed coefficient are retained. The actual face current with any finite Laurent insertion has pole order at most \(m_r=\lfloor r/2\rfloor\), by the completed cycle theorem. Thus \(J_{r,b}\) needs exactly the source Taylor range

\[
0\le a\le b+m_r
\tag{16}
\]

when the upper bound is nonnegative. In particular, both the rank-four finite part and the first rank-two normal derivative require source jets through order two. They are not obtained by evaluating the source only at the wall.

The denominator graph in (2) is fixed when \(r\) is fixed. Its two edge colors have weights \(-s\) and \(-s/p\). The face scalar contributes only a fixed number of the same binomial factors. Apply (7) to each finite Laurent monomial in the source jets (15), multiply by the finite root numerator in (2), and include the finite range (16). Every nome translation and gauge imbalance is bounded by \(C_r(K+D+1)\).

Finally, compact Parseval gives

\[
\|F\|_{\ell^1(W)}
\le(2K+1)^{(r-1)/2}M_r(F).
\tag{17}
\]

Equations (7), (15)--(17) prove (5). The same argument retains all normal derivatives of the full abelian quotient in the \(SU\) case, because they were included in (2)--(3) before extraction.

## Additional actual polar layer

Let \(N=2m\ge6\), and put

\[
\begin{aligned}
a_N&=\frac{p^{N^2-16}}{2^{m-2}(m-2)!},\\
b_N&=\frac{p^{N^2-4}}{2^{m-1}(m-1)!},\\
c_N&=\frac{p^{N^2-4}}{2^m(m-3)!}.
\end{aligned}
\tag{18}
\]

The companion [completed cycle calculation](macdonald-second-deficit-polar-reduction-49.md) proves, for either gauge group and every finite \(f\) with \(f(0)=0\),

\[
\boxed{
[h^{-(m-2)}]\mathcal I_N^G[f(X_N)]
=a_NJ^G_{4,0}[f]
-(m-2)b_NJ^G_{2,1}[f]
+c_NJ^G_{2,0}[f].
}
\tag{19}
\]

Its first paired-color jet and all associated center terms cancel in the complete sum. The first abelian normal derivative also cancels when the same identity is written in terms of the actual \(SU\) cores. Formula (19) retains the physical nome shifts explicitly.

For the surviving four-letter compact interval, take

\[
f_k(X)=T_k(X/8-1)-(-1)^k,\qquad k\ge1.
\tag{20}
\]

Then \(f_k(0)=0\), its gauge bandwidth is at most \(k\), and \(M_4(f_k),M_2(f_k)\le2\). Applying (5) to all three terms of (19) proves constants \(C,c\), independent of \(N,P,D,k\), with

\[
\boxed{
\left\|[h^{-(m-2)}]\mathcal I_N^G[f_k(X_N)]\right\|_{P,D}
\le C(1+P+D+k+N^2)^c e^{C\sqrt{D+1}}.
}
\tag{21}
\]

The \(N^2\) in this upper bound accounts for the explicit window translations in (18); it does not replace or discard those shifts. For \(P,D,k=O(N^2)\), the logarithm of one plus the right side is \(O(N)\).

For the original insertion

\[
g(X)=\left(\frac X{N^2}\right)^r
B_K\left(1-\frac X{N^2}\right),
\qquad d=K+r,
\]

the condition \(g(0)=0\) holds for the central filter, and for either filter when \(r\ge1\). Its exact expansion is

\[
g(X)=\sum_{k=1}^{d}\gamma_k f_k(X),
\qquad
\sum_k|\gamma_k|
\le\sqrt{2d+1}\,\lambda^r A,
\qquad \lambda=\frac{16}{N^2},
\tag{22}
\]

where \(A=\min\{1,2^K\lambda^{K-J}\}\) for the literal central binomial filter, and \(A=1\) for its diffuse complement. This is the same compact Chebyshev argument used for the original filter in batch 45. Multiplying (21) at \(k=d\) by the bound in (22) controls the full original insertion, with no degree truncation. The joint nome and full transverse-source windows retain their quadratic sizes.

The fixed-rank theorem also bounds a constant insertion at fixed residual rank. It does not by itself give the missing all-rank scalar baseline, because (19) uses \(f(0)=0\). Lower polar orders and a deficit growing with \(N\) require additional completed cycle identities and graph constants uniform in the surviving rank. Neither is asserted here. The original entropy question and the independent-parameter extension remain open.
