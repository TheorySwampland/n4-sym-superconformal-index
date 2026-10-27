# Completed Pfaffian deformation and radial bound

Date: 2026-10-27. Batch 61, from `e96fd06`. The Weyl factor and the entire Hall–Littlewood input sum have an exact finite-normal-parameter Pfaffian representation. Its zero-color matching graph is the union of two partial matchings, hence consists only of paths and even cycles. The remaining dense zero-color product is a positive contraction on the unitary torus, up to a scalar tending to one at the wall.

This gives a uniform real radial bound for the complete fresh unitary period, including its original bounded filter and full physical source. It does not identify that period with the inherited physical continuation. The colored-pole correction remains necessary, and a real radial estimate alone is not a bound for all complex normal jets.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill is used. The graph estimate is supplied by the companion [regularized matching-cycle lemma](macdonald-regularized-matching-cycle-integral-61.md). This note is a new algebraic and analytic derivation, with no numerical computation, old rerun, independent review, report edit, or commit.

## Complete kernel

Write

\[
D_a(U)=\prod_{i,j=1}^{N}(1-aU_i/U_j),\qquad
\Delta_N(U)=\prod_{i\ne j}(1-U_i/U_j),\qquad
A_N=\frac{N(N-1)}2.
\tag{1}
\]

The complete two-color kernel is

\[
K_N(U;x,y)
=\frac{\Delta_N(U)D_{y/x}(U)}{D_x(U)D_y(U)}.
\tag{2}
\]

In particular, the numerator \(D_{y/x}\) includes every input length and every input size. At the physical substitution \(y=x/p\), the pointwise rational inversion identity gives

\[
K_N(U;x,x/p)
=x^{-N^2}\frac{\Delta_N(U)D_p(U)}{D_x(U)D_{p/x}(U)}.
\tag{3}
\]

Formula (3) is an identity of densities. Its use below does not change the integration class of an inherited period.

Put

\[
x=-s,\qquad s=\sqrt{1-h},\qquad q=\frac ps,
\qquad
Z_s=(U_1,\ldots,U_N,qU_1,\ldots,qU_N).
\tag{4}
\]

For an even alphabet \(Z\), the Schur Pfaffian is

\[
\operatorname{Pf}\!\left[\frac{Z_a-Z_b}{Z_a+Z_b}\right]_{a,b=1}^{2N}
=\prod_{a<b}\frac{Z_a-Z_b}{Z_a+Z_b}.
\tag{5}
\]

One elementary proof multiplies both sides by \(\prod_{a<b}(Z_a+Z_b)\). The left side becomes an antisymmetric polynomial of the same degree as the Vandermonde, so it is a scalar multiple of that Vandermonde. The residue at \(Z_{2N}=-Z_{2N-1}\), followed inductively by the two-variable case, fixes the scalar to one.

Define

\[
\mathcal A(U)=\prod_{i<j}\frac{U_i-U_j}{U_i+U_j}.
\]

Using the order of the doubled alphabet in (4), equation (5) becomes

\[
\operatorname{Pf}\!\left[\frac{(Z_s)_a-(Z_s)_b}{(Z_s)_a+(Z_s)_b}\right]
=\mathcal A(U)^2\frac{D_q(U)}{D_{-q}(U)}.
\tag{6}
\]

The ordinary Weyl ratio satisfies

\[
\frac{\Delta_N(U)}{D_{-1}(U)}
=(-1)^{A_N}2^{-N}\mathcal A(U)^2.
\tag{7}
\]

Combining (3), (6), and (7) proves the exact finite-\(h\) identity

\[
\boxed{
\begin{aligned}
K_N(U;-s,-s/p)
={}&(-1)^{A_N}2^{-N}(-s)^{-N^2}
\operatorname{Pf}\!\left[
\frac{(Z_s)_a-(Z_s)_b}{(Z_s)_a+(Z_s)_b}
\right]\\
&\times\frac{D_{-1}(U)}{D_{-s}(U)}
\frac{D_p(U)}{D_q(U)}.
\end{aligned}
}
\tag{8}
\]

At \(s=1\), both correction products disappear. Hence the complete wall density is

\[
\boxed{
K_N(U;-1,-1/p)
=(-1)^{N(N+1)/2}2^{-N}
\operatorname{Pf}\!\left[
\frac{Z_a-Z_b}{Z_a+Z_b}
\right],\qquad Z=(U,pU).
}
\tag{9}
\]

Equation (8), rather than substitution of (9) under an integral, is the finite-parameter deformation used below.

## Positive zero-color correction

For \(t=U_i/U_j\), define the unordered correction

\[
R_s(t)
=\frac{(1+t)(1+t^{-1})}{(1+st)(1+st^{-1})}.
\tag{10}
\]

Then

\[
\frac{D_{-1}(U)}{D_{-s}(U)}
=\left(\frac2{1+s}\right)^N
\prod_{i<j}R_s(U_i/U_j).
\tag{11}
\]

For real \(1/2\le s<1\) and \(|t|=1\),

\[
R_s(t)=\frac{|1+t|^2}{|1+st|^2},\qquad
|1+st|^2=s|1+t|^2+(1-s)^2.
\]

Consequently,

\[
\boxed{\quad 0\le R_s(t)\le s^{-1}.\quad}
\tag{12}
\]

The exact activity form is

\[
R_s(t)-1
=\frac{(1-s)(1+s+t+t^{-1})}{(1+st)(1+st^{-1})}.
\tag{13}
\]

At an antipodal contact \(t=-e^{i\phi}\), the numerator in (13) contains a second small factor when \(\phi=O(1-s)\). Thus estimating its two moving denominators separately would lose the balance already present in the complete ratio. Inequality (12) retains that balance for all unordered pairs at once.

For a fixed \(0<r<1/4\), take \(|p|=r\). If \(s\ge1/2\), the second correction in (8) has no gauge pole on the unitary torus. The logarithmic difference of its factors gives

\[
\left|\frac{D_p(U)}{D_q(U)}\right|
\le \exp\!\left(C_rN^2(1-s)\right).
\tag{14}
\]

The same estimate holds for its reciprocal. In particular, this correction is uniformly mild near the wall on the physical nome circle used here.

## Matching graph and exact contact kernel

Expand the Pfaffian in (8) into its signed perfect matchings on the doubled alphabet. A matching edge within either copy of \(U\) has factor

\[
\frac{U_i-U_j}{U_i+U_j}.
\]

A cross-copy edge has the form \((U_i-qU_j)/(U_i+qU_j)\), up to its orientation sign, and is bounded by \((1+|q|)/(1-|q|)\) on the unitary torus.

After identifying the two copies of each original label, the zero-color edges form the union of two partial matchings. Every vertex has degree at most two. A degree-two cycle alternates the two copy colors, so every such cycle is even; duplicated edges are the length-two case. The remaining components are paths and isolated vertices.

An unordered original pair can occur in zero-color matching edges with multiplicity \(d_{ij}\in\{0,1,2\}\). Its complete regularized factor is

\[
\left(\frac{1-t}{1+t}\right)^{d_{ij}}R_s(t),
\qquad t=U_i/U_j,
\tag{15}
\]

up to an irrelevant orientation sign. For \(|t|=1\), the nontrivial magnitudes are exactly

\[
\begin{aligned}
d_{ij}=1:&\qquad
\frac{|1-t|\,|1+t|}{|1+st|^2},\\
d_{ij}=2:&\qquad
\frac{|1-t|^2}{|1+st|^2}.
\end{aligned}
\tag{16}
\]

Near \(t=-e^{i\phi}\), these behave respectively as
\(|\phi|/((1-s)^2+\phi^2)\) and
\(1/((1-s)^2+\phi^2)\). These are the single-edge and duplicated-edge regularizations of the moving antipodal poles.

For a uniform graph estimate, allocate \(R_s^{1/2}\) to each zero-color matching edge and use (12) for the remaining nonnegative power of every \(R_s\). Each allocated edge has magnitude

\[
g_s(t)
=\left|\frac{1-t}{1+t}\right|\sqrt{R_s(t)}
=\frac{|1-t|}{|1+st|}.
\tag{17}
\]

The product of all unallocated corrections is bounded by \(s^{-A_N}\). Thus the dense correction has been controlled without expanding it into \(O(N^2)\) separate absolute denominator factors.

## Graph integral

Use normalized angular Haar measure. Put

\[
a=1-s,\qquad L_a=\log\frac2a,\qquad
k_s(\phi)=g_s(-e^{i\phi}).
\tag{18}
\]

For \(|\phi|\le\pi\),

\[
k_s(\phi)\le\frac{C}{a+|\phi|},\qquad
\|k_s\|_1\le CL_a,\qquad
\|k_s\|_2^2\le C/a.
\tag{19}
\]

A path with \(e\) edges has integral \(\|k_s\|_1^e\), by successive integration of its endpoints. An even cycle of length \(\ell\) has integral \(k_s^{*\ell}(0)\). Young's inequality gives

\[
k_s^{*\ell}(0)
\le \|k_s\|_2^2\|k_s\|_1^{\ell-2}
\le\frac Ca(CL_a)^{\ell-2}.
\tag{20}
\]

This includes a duplicated edge. If the zero-color graph of a matching has \(E_0\le N\) edges and \(c_0\le\lfloor N/2\rfloor\) even cycles, its entire absolute graph integral is therefore bounded by

\[
\boxed{
\frac{C^N}{a^{c_0}}(CL_a)^{E_0-2c_0}.
}
\tag{21}
\]

Each cycle costs at most one normal pole. There is no quadratic pole budget and no cost proportional to the number of unordered original pairs. The companion lemma also treats arbitrary odd cycles, although they do not occur in the matching graph of (8).

## Fresh unitary period

Let

\[
\mathcal F_N[F](s,p)
=\frac1{N!}\int_{\mathbb T^N}
F(U)K_N(U;-s,-s/p)\,d\mu(U),
\tag{22}
\]

where the integral is the fresh unitary period of the density in (3). For real \(1/2\le s<1\) and \(|p|=r<1/4\), all its denominators are off the torus. The number of Pfaffian matchings, after the original Weyl normalization, obeys

\[
\frac{(2N-1)!!}{N!}
=\frac{\binom{2N}{N}}{2^N}\le2^N.
\tag{23}
\]

Combining (8), (11), (14), and (21) proves

\[
\boxed{
|\mathcal F_N[F](s,p)|
\le \|F\|_{L^\infty(\mathbb T^N)}
a^{-\lfloor N/2\rfloor}
\exp\!\left(C_rN^2a+C_rN\log(L_a+2)\right).
}
\tag{24}
\]

For \(N=2m\), multiplication by \(h^m=[a(1+s)]^m\) removes the displayed pole. If \(a\) is inverse-polynomial in \(N\), the remaining kernel cost in (24) is \(\exp(O_r(N\log\log(N+3)+N^2a))\). This bound is for the complete finite-\(h\) density, not only its wall value.

## Original source and filter

Take the original insertion

\[
F(U)=f(X_N(U))\mathcal S^G(U),\qquad
X_N(U)=|\operatorname{Tr}U|^2,
\]

with

\[
\deg f\le LN^2,\qquad
\sup_{0\le t\le N^2}|f(t)|\le1,
\]

and retain the full source

\[
\mathcal S^G
=\exp\!\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G\right),\qquad
\delta_n=
\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n}.
\tag{25}
\]

The filter bound is used directly on the unitary torus, at its full degree. For fixed \(|p|=r<1/4\) and \(|z|=\rho<r/4\), the source logarithm has absolute value at most \(C_{r,\rho}(N^2+1)\), uniformly for real \(s\in[1/2,1)\). This follows from \(|\chi_n^G|\le N^2+1\) and a geometric bound in \((\rho/r)^n\). No source coefficient is discarded.

Let \(\mathcal F_N^G[f]\) denote (22), multiplied by the physical monomial \((-p)^{N^2}\) for \(U(N)\), or by the single complete scalar \((-p)^{N^2-1}(1+s)(p+s)/(p-1)\) for \(SU(N)\). Cauchy extraction in \(p,z\) gives, for \(P,D\le LN^2\),

\[
\boxed{
\sum_{|\nu|\le P}\sum_{d=0}^{D}
\left|[p^\nu z^d]\mathcal F_N^G[f](s,p,z)\right|
\le a^{-\lfloor N/2\rfloor}
\exp\!\left(C_LN^2+C_LN\log(L_a+2)\right).
}
\tag{26}
\]

This is a finite quadratic envelope for the full fresh period on each real radial slice. The unchanged physical scalar-residue weights of order \(O(N)\) add at most \(\exp(O_L(N\log(N+2)))\), but extraction of the required normal coefficients still needs the analytic continuation discussed next.

## Remaining continuation issue

Equation (8) is valid on every integration class on which the original rational density is defined. Inequality (24) specifically uses the unitary torus, real \(s<1\), and the positivity in (12). The inherited period starts from \(|x|,|y|<1\), whereas \(y=-s/p\) with \(|p|<1/4\) lies beyond crossed colored poles. The [completed reciprocity calculation](macdonald-completed-period-reciprocity-60.md) shows that the resulting boundary correction need not vanish, already at rank two.

Consequently, (24)–(26) are not estimates for the full inherited period unless its colored-pole boundary is also retained and controlled. Nor does a bound on the positive real \(h\)-axis by itself control \(O(N)\) complex normal jets. The quotient in (13) identifies the moving antipodal poles exactly, but its positivity is not available on an arbitrary circle in the complex \(h\)-plane.

The new representation supplies an exact finite-parameter alternative to the dense unsigned marked-core denominator: a signed Pfaffian matching, a balanced positive zero-color correction, and a mild physical colored correction. A continuation theorem compatible with this representation, or a signed contraction of its colored-pole boundary, is the remaining requirement for an actual complementary-current estimate.
