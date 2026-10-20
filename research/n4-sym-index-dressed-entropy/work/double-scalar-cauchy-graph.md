# Endpoint-fixed Cauchy graph

Date: 2026-10-20. Two Cauchy determinants can be estimated jointly with their marked roots without a quadratic Fourier degree. After retaining the external Vandermonde cancellation and expanding the determinants, every term has only $2k$ directed core-to-marked pole factors. An endpoint-fixed contour deformation controls an arbitrary such bipartite graph, including alternating cycles, by $(1+|\ell|)^{2k}$. A total of $J$ additional derivatives raises this to $(1+|\ell|)^{2k+J}$. With $n-k$ analytic core directions left, the usual half-curtain proof closes for $n>5k+2J+2$. This is a conditional growing-deficit analytic mechanism; the required exact physical factorization and domain have not been established. The deduction awaits independent review.

The relevant existing input is the finite-border representation of [double-scalar-bordered-core.md](double-scalar-bordered-core.md). Its external Vandermonde quotient is an explicit unresolved interface. The pole-order estimate of [squashed-boundary-light.md](squashed-boundary-light.md), equations (8)–(9), alone does not imply the graph representation below.

## Graph and margin

Let $I=[A,B]$ have length $L$. There are $k_x$ core variables $x_i\in I$ and $k_a$ marked variables $a_j\in I$. A finite bipartite multigraph has edges $e=(i(e),j(e))$, with pole factors

$$
(x_{i(e)}-a_{j(e)}-c_e-i\delta_e)^{-m_e},
\qquad m_e\ge1,\qquad 0<\delta_e<\rho/4.
\tag{1}
$$

Every edge has the same core-to-marked orientation. Put $v=k_x+k_a$ and $P=\sum_em_e$. Assume real offsets satisfying

$$
|c_e|<L,\qquad
\operatorname{dist}(c_e,\{0,-L,L\})\ge\rho>0.
\tag{2}
$$

The full amplitude $f(x,a)$ is holomorphic and bounded by $H$ on a coordinatewise complex neighborhood of $I^v$ of width $r>0$. For real FI coefficients with $|\alpha_i|,|\kappa_j|\le C_0$, define

$$
\begin{aligned}
\mathcal T_{\boldsymbol\delta}(\ell)
=\int_{I^v}&
e^{-\pi i\ell(\sum_i\alpha_i x_i+\sum_j\kappa_j a_j)}
f(x,a)\\
&\times\prod_e
(x_{i(e)}-a_{j(e)}-c_e-i\delta_e)^{-m_e}\,dx\,da.
\end{aligned}
\tag{3}
$$

There is a constant depending only on $I,\rho,r,C_0$ such that

$$
\boxed{
|\mathcal T_{\boldsymbol\delta}(\ell)|
\le H C^{P+v+1}(1+|\ell|)^P.
}
\tag{4}
$$

The bound is uniform in all positive regulators. For an amplitude with a uniform holomorphic limit, the joint one-sided limit exists, without restrictions on regulator ratios. Unlike a sharper one-pair estimate, (4) requires no nonzero lower bound for $\alpha_i+\kappa_j$. Its Fourier degree is coarse but linear in the actual number of pole factors.

More generally, bounded individual FI coefficients can be replaced by a bound on $\Gamma=\sum_i|\alpha_i|+\sum_j|\kappa_j|$. The proof adds $e^{C\Gamma}$ to (4), or $e^{CM\Gamma}$ in the fixed-bow low-FI estimate below. A total coefficient mass $\Gamma=O(D)$ therefore preserves the growing-deficit allowance even if one marked cluster has coefficient of order $D$.

## Exact contour deformation

Set

$$
h(t)=\frac{(t-A)(B-t)}L,
\qquad
z_i=x_i-i\eta h(x_i),\qquad
w_j=a_j+i\eta h(a_j).
\tag{5}
$$

Here $0<\eta\le\eta_0$ is chosen so that both bowed intervals stay in the fixed amplitude neighborhood. Their endpoints are exactly $A,B$. Every pole denominator on the deformed product is

$$
z_i-w_j-c_e-i\delta_e
=x_i-a_j-c_e-i\{\delta_e+\eta[h(x_i)+h(a_j)]\}.
\tag{6}
$$

During the entire homotopy from zero to $\eta$, its imaginary part is strictly negative. Thus no divisor is crossed, and no endpoint correction is omitted. This is an exact deformation of the full compact product chain.

There is a fixed $c_\rho>0$ such that

$$
|z_i-w_j-c_e-i\delta_e|\ge c_\rho\eta.
\tag{7}
$$

Indeed, if $|x_i-a_j-c_e|\ge\rho/4$, the real part already gives the bound. Otherwise $x_i$ and $a_j$ cannot both lie within $\rho/8$ of interval endpoints: their difference would then lie within $\rho/4$ of one of $0,\pm L$, contradicting (2). At least one of them therefore satisfies $h\ge c\rho$, and (6) supplies (7). Reducing the fixed constants covers the endpoints of these inequalities.

The derivative of each parametrized contour is bounded by a fixed constant. The FI modulus is at most $\exp(Cv|\ell|\eta)$. Choose

$$
\eta=\frac{\eta_0}{1+|\ell|}.
\tag{8}
$$

Then the FI cost is at most $e^{Cv}$, while (7) costs $C^P(1+|\ell|)^P$. Together with the bounded contour lengths, this proves (4). At any fixed $\ell$, choose instead a fixed positive $\eta$ in (5); the resulting denominators are uniformly separated as all regulators vanish. Dominated convergence on that common contour proves the asserted joint one-sided limit.

This argument is insensitive to cycles in the undirected graph. In particular, for the first alternating cycle,

$$
\prod_{i,j=1}^2(x_i-a_j-c-i\delta)^{-1},
\tag{9}
$$

all four denominators simultaneously acquire the negative imaginary part in (6). Even when their real zero sets intersect and their linear normals are dependent, they have a common strict deformation direction. A zero alternating displacement sum does not by itself create a pinch in this orientation. A directed chain containing a variable with both incoming and outgoing edges is a different problem and is not covered by (5).

## Determinant pairing

For $k_x=k_a=k$, put $b_j=a_j+c_j+i\delta_j$. The Cauchy identity is

$$
\det_{i,j}\frac1{x_i-b_j}
=(-1)^{k(k-1)/2}
\frac{\Delta(x)\Delta(b)}{\prod_{i,j}(x_i-b_j)}
=\sum_{\pi\in S_k}\operatorname{sgn}(\pi)
\prod_j(x_{\pi(j)}-b_j)^{-1},
\tag{10}
$$

where $\Delta(y)=\prod_{i<j}(y_j-y_i)$. The sign follows by direct comparison at $k=2$ and then by matching simple pole residues. If all shifts and regulators coincide, $\Delta(b)=\Delta(a)$ exactly; otherwise that replacement is not permitted.

A product of two determinants of the form (10), with each family satisfying (2) and the common orientation, is a sum of $(k!)^2$ graphs with $P=2k$. Its permutation pair decomposes into alternating cycles, including doubled edges, but the graph estimate treats all components together. Therefore

$$
\left|\int e^{-\pi i\ell\Phi}f\,\mathcal D_k^{(1)}
\mathcal D_k^{(2)}\right|
\le (k!)^2 H C^{4k+1}(1+|\ell|)^{2k}.
\tag{11}
$$

No inverse marked-root separation is used. If an inherited normalization cancels either factorial, retain that cancellation; no normalization is inserted here.

A total of $J$ derivatives in offsets, regulators, real FI coefficients, or holomorphic amplitude parameters has the same conclusion with Fourier degree at most $2k+J$. A pole derivative raises the total order by one; a phase derivative supplies one explicit power of $\ell$; amplitude derivatives use the fixed analytic width. The Leibniz coefficient mass for a fixed finite list of bounded derivative directions is at most $\exp[C(k+J)\log(k+J+2)]$. For a more general derivative combination, its actual coefficient mass must also be retained. This is a total derivative budget, not $J$ derivatives independently assigned at each core coordinate.

Analytic, nonvanishing local conversion factors from exponential Cauchy denominators can be included in $f$ only after their common tube and norm are proved. Formula (11) does not itself identify those factors in the physical two-period problem.

## Analytic core and trace

Suppose an exact finite-border expansion leaves the graph block with $k$ core variables, $k$ marked variables, and $n-k$ further analytic core coordinates. Shift only the latter in the usual FI-decay direction. Retain both endpoint curtains for each analytic interval. Assume the amplitude estimate on the bowed graph neighborhood, after these other shifts and curtains, has the same form as squashed-boundary-light.md, equation (21).

For $j$ analytic curtains the resulting majorant is

$$
\begin{aligned}
|\mathcal T_j(\ell)|\le{}&
C_{k,J}
\exp\{nB+CMn+nX-cMjR_{\min}^2\}\\
&\times(1+|\ell|)^{2k+J-j}
e^{-\eta_*(n-k-j)|\ell|},
\qquad 0\le j\le n-k,
\end{aligned}
\tag{12}
$$

with $\log C_{k,J}=O((k+J)\log(k+J+2))$, in addition to inherited coefficient mass and explicit external costs. The endpoint-fixed bows in (5) are used only for the graph block; their scale in (8) is separate from the fixed shift $\eta_*$ of the analytic core.

The all-curtain power is $3k+J-n$, so that term is integrable if

$$
n>3k+J+1.
\tag{13}
$$

For the ordinary split at $j=(n-k)/2$, a convenient sufficient condition is

$$
\boxed{n>5k+2J+2.}
\tag{14}
$$

Below the split, at least $(n-k)/2$ analytic directions retain exponential FI decay. Above it, (14) makes the polynomial tail integrable and the endpoint Gaussian supplies the suppression. Thus for $k,J=O(D)$, $n\asymp M$, and $D\le\varepsilon n$ with sufficiently small fixed $\varepsilon$, the high-FI proof has a linear rank requirement. The extra polynomial and factorial costs are $O(D\log M+D\log(D+2))$, which are absorbed by the $Mn$ suppression. The source term $nX$ is completed against that suppression in the same way as the ordinary compact theorem.

For low FI, use (5) at a fixed small $\eta$. This gives a uniform raw graph bound with a scalar FI cost $e^{CMk}$ for $|\ell|\le\lambda M$. Combining it with a signed complementary-core estimate requires the same coupled holomorphic amplitude hypothesis. The graph argument does not supply that core estimate or justify taking total variation of a large core.

## Scope

The common orientation is substantive. For opposite prescriptions on $[0,1]$, the factors $x-a-1/2-i\delta$ and $x-b+1/2+i\delta$ meet at $(x,a,b)=(1/2,0,1)$. Fixed marked endpoints force their imaginary displacements to vanish there. Strict clearance on the prescribed side would require both $\operatorname{Im}x<0$ and $\operatorname{Im}x>0$. Thus even an acyclic graph with marks as sources and sinks can fail the endpoint-fixed clearance test. Its directed path connects two marked endpoints.

A local constant-amplitude model also detects the resulting derivative obstruction. For fixed $0<\epsilon<1/4$, put

$$
K_\delta=\int_0^\epsilon\int_0^\epsilon\int_{-1}^1
\frac{dt\,dp\,dq}{(t-p-i\delta)^2(t+q+i\delta)}.
\tag{15}
$$

The corresponding simple-pole $t$ integral is $2\pi i/(p+q+2i\delta)+R(p,q,\delta)$, with $R$ and its first $p$ derivative uniformly bounded. To see this exactly, close the $t$ interval through a fixed upper rectangle: it encloses only $t=p+i\delta$, and the other three sides stay uniformly away from both poles. Differentiating in $p$ and integrating gives

$$
\begin{aligned}
K_\delta
&=-2\pi i\int_0^\epsilon\int_0^\epsilon
(p+q+2i\delta)^{-2}\,dp\,dq+O(1)\\
&=-2\pi i\log(1/\delta)+O(1).
\end{aligned}
\tag{16}
$$

The double integral is $\log[(\epsilon+2i\delta)^2/(2i\delta(2\epsilon+2i\delta))]$, with the continuous branch from positive regulators. The simple-pole version itself is bounded; the derivative is what reveals this endpoint obstruction. This local model does not assert that its coefficient survives the full physical grouping.

The mechanism removes the quadratic high-FI condition only after an exact determinant pairing leaves $O(D)$ pole factors. Applying (4) to a raw $k$ by $k$ crossed product without its Vandermonde still has $P=k^2$ and gives no improvement.

The bordered-core formula contains the external quotient $1/[\Delta(B)\Delta(C)]$. The complete marked-root density must cancel that quotient before (11) applies with a holomorphic amplitude. The cancellation, the two-family common orientation, the offset margins, and the coupled analytic tube remain physical interface requirements. None is implied by finite boundary rank.

The graph product can possess a one-sided limit while a direct fixed-trace restriction diverges. The explicit example in [double-scalar-trace-face-obstruction.md](double-scalar-trace-face-obstruction.md) has two simple star edges and an endpoint pinch after imposing its three-variable trace. It is outside (13)–(14). Additional analytic core directions can smooth that trace distribution; the integrable Fourier tail above is the proposed mechanism. No existing fixed-deficit theorem is contradicted, and neither note proves a counterexample to the physical large-rank entropy claim.
