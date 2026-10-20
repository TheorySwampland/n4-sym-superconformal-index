# A coherent physical patch with triangular occupation

Date: 2026-10-20. A finite-volume subcurrent of the physical gauge cycle has a nonzero signed asymptotic with quadratic rate \(3\beta/2\). Its central configurations can be chosen to converge to the triangular occupation density. The proof uses exact alignment of the full pair weight under integer period lifts and a uniform phase bound on explicitly sized boxes. It does not estimate cancellation with the complementary physical current.

The cycle incidence and lift signs come from [the triangular lift cycle](finite-beta-triangular-lift-cycle.md). The central pair-weight rate comes from [the basic Bethe sector](finite-beta-basic-bethe-sector.md), equations (26)–(31). Neither a fluctuation determinant for the degenerate triangular density nor a modulus maximization is used. The deductions below await independent review.

## Parameter and physical patch

Let

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{\pi i}{5},\qquad p=e^L,\qquad
\delta_N=\frac{\beta}{N^2},
$$
$$
t=e^{-\delta_N+2\pi i/5},\qquad
v=p\,e^{4\pi i/5+\delta_N/2},\qquad tv^2=p^2.
\tag{1}
$$

Write \(\Gamma(x)=\Gamma_e(x;p,p)\) and use the complete pair factor

$$
W_\delta(x)=
\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)}.
\tag{2}
$$

Here and below \(t,v\) vary with \(\delta\) when \(\delta\) is written as a free argument. For \(2\le K\le N\), set

$$
\mathcal W_{K,\delta}(\mathbf z)
=\prod_{i<j}W_\delta(z_i/z_j),\qquad
\Omega_{K,\delta}(\mathbf z)
=\mathscr N_{K,\delta}\,\mathcal W_{K,\delta}(\mathbf z)
\prod_{j=0}^{K-1}\frac{dz_j}{2\pi i z_j}.
\tag{3}
$$

This is the restored full pair source. No conditional first-mode external field is included; such a field would generally break the exact equality of lifted central values used below.

The nonzero factor \(\mathscr N_{K,\delta}\) is the fugacity, diagonal, and Weyl normalization of the chosen \(K\)-variable gauge representation. The usual full-source normalization satisfies

$$
\bigl|\log|\mathscr N_{K,\delta}|\bigr|=O(K\log(2K))
\tag{4}
$$

uniformly for \(0\le\delta\le10^{-2}\): its fugacity factors are bounded above and away from zero there, and the Weyl factorial has logarithm \(O(K\log K)\).

The pole-free coupled representative constructed in the lift-cycle note contains, with coefficient \(+1\), the product strip

$$
\Gamma^K,\qquad
\Gamma:\ z=p^r,\quad r:1\longrightarrow-1.
\tag{5}
$$

This incidence statement holds at regulator \(\delta_N\), independently of whether \(K=N\).

Put

$$
s_j=\frac{j+\tfrac12}{K},\qquad h_N=N^{-4},
\qquad
z_j^{(\boldsymbol\epsilon)}=p^{s_j-\epsilon_j},
\qquad \epsilon_j\in\{0,1\}.
\tag{6}
$$

For each \(\boldsymbol\epsilon\), define the product box \(Q_{\boldsymbol\epsilon}\subset\Gamma^K\) by

$$
z_j=p^{s_j-\epsilon_j+\xi_j},
\qquad |\xi_j|\le h_N,
\tag{7}
$$

with each \(\xi_j\) oriented from \(+h_N\) to \(-h_N\). For all sufficiently large \(N\), these boxes are inside the strip and are mutually disjoint, because \(h_N<1/(4K)\). Their logarithmic Jacobian is exactly \(L^K\); the coupled deformation introduces no additional factor on this strip.

Let \(E_K\) be any nonempty subset of \(\{0,1\}^K\), and let

$$
\mathcal P_{E_K}=\sum_{\boldsymbol\epsilon\in E_K}Q_{\boldsymbol\epsilon}.
\tag{8}
$$

Every term has the orientation and coefficient induced by the physical cycle. The set \(E_K\) may consist of one specified triangular assignment or of all \(2^K\) assignments.

## Uniform zero clearance and phase

There is a fixed complex neighborhood of \([-2,2]\) on which

$$
W_\delta(p^r)=(2\sin\pi r)^2 H_\delta(r),
\tag{9}
$$

where \(H_\delta\) is holomorphic and nonzero, with uniform bounds on \(H_\delta\), its inverse, and its first derivative for \(0\le\delta\le10^{-2}\).

To verify (9), use the exact vector identity

$$
\frac1{\Gamma(x)\Gamma(1/x)}
=-x^{-1}\theta(x;p)^2.
\tag{10}
$$

On the real \(r\)-axis, the only zeros of \(\theta(p^r;p)\) occur at the integers, and they are simple. The other zeros in the complex \(r\)-plane are a fixed positive distance from the real axis. Dividing by \(\sin\pi r\) therefore removes the vector zeros throughout a fixed neighborhood of the compact interval. No chiral factor has a zero or pole on that real interval: such a point would require either \(t\) or \(v\) to be a real power of \(p\). Equality of moduli would force those powers to be respectively \(\delta/\beta\) and \(1-\delta/(2\beta)\), while their arguments differ from the actual flavor arguments by

$$
\frac{\pi}{5}\left(2+\frac{\delta}{\beta}\right),
\qquad
\frac{\pi}{5}\left(4-\frac{\delta}{2\beta}\right),
\tag{11}
$$

neither of which is a multiple of \(2\pi\) on the stated regulator interval. Compactness and normal convergence of the gamma products then give a common complex neighborhood with no chiral zero or pole. This proves (9), including uniformity at \(\delta=0\).

An explicit tube is available. Solving the zero and pole equations in \(r\), the nearest chiral singularity has imaginary distance at least \(\sqrt{15}/4\) for a \(t\)-factor and at least \(\sqrt{15}/2-15\delta/(16\pi)>1.93\) for a \(v\)-factor. The additional theta zeros have imaginary distance at least \(5\sqrt{15}/4\). Thus \(H_\delta\) is holomorphic and nonzero on \(\{|\operatorname{Re}r|<3,\ |\operatorname{Im}r|<9/10\}\), with uniform bounds on smaller closed rectangles containing \([-2,2]\).

Consequently, for real \(r\notin\mathbb Z\) in this interval,

$$
\left|\frac{d}{dr}\log W_\delta(p^r)\right|
\le C\left(1+\operatorname{dist}(r,\mathbb Z)^{-1}\right).
\tag{12}
$$

The logarithmic derivative is unambiguous; no global logarithm of \(W_\delta\) is required.

At the center of any box, a pair difference is

$$
r_{ij}^{(0)}
=\frac{i-j}{K}-\epsilon_i+\epsilon_j,
\qquad
\operatorname{dist}(r_{ij}^{(0)},\mathbb Z)\ge\frac1K.
\tag{13}
$$

Along the straight segment from the center to any point of the box, it changes by at most \(2h_N\). Its distance from every vector zero remains at least \(1/(2K)\). There is no chiral pole or zero by (9). Integrating (12) along those segments and summing over pairs gives

$$
\left|
\log\frac{\mathcal W_{K,\delta_N}(\mathbf z)}
{\mathcal W_{K,\delta_N}(\mathbf z^{(\boldsymbol\epsilon)})}
\right|
\le C K^3h_N
\le\frac C N.
\tag{14}
$$

The logarithm here is obtained continuously along the segment and is zero at its starting point. Thus (14) is a bound on complex phase as well as modulus, uniformly over all boxes.

The exact lift multiplier is one at the folded grid:

$$
\mathcal W_{K,\delta_N}(\mathbf z^{(\boldsymbol\epsilon)})
=\mathcal W_{K,\delta_N}(\mathbf w)
=:\mathcal W^*_{K,N}\ne0,
\qquad w_j=p^{s_j},
\tag{15}
$$

for every binary assignment. This is the exact grid-alignment identity proved in the lift-cycle and Bethe-sector notes. It follows from \(A_i=1\), including the even-\(K\) middle factor \(R(p^{1/2})=1\), and retains the full complex value.

## Signed finite-volume asymptotic

Equations (14) and (15), with the common orientation in (7), prove

$$
\boxed{
\begin{aligned}
\mathcal J_{E_K;K,N}
&:=\int_{\mathcal P_{E_K}}\Omega_{K,\delta_N}\\
&=\mathscr N_{K,\delta_N}\,
|E_K|\,\mathcal W^*_{K,N}
\left(\frac{-2h_NL}{2\pi i}\right)^K
\left[1+O(N^{-1})\right].
\end{aligned}}
\tag{16}
$$

The relative error is uniform over all nonempty choices of \(E_K\). In particular this integral is nonzero for sufficiently large \(N\). Uniformity does not require summing \(2^K\) absolute errors against an unrelated signed main term: every center has exactly the same complex value and every box has exactly the same oriented volume.

The basic Bethe product calculation gives

$$
\log|\mathcal W^*_{K,N}|
=K^2\operatorname{Re}\mathcal S(\delta_N)+O(K\log(2K)),
\qquad
\operatorname{Re}\mathcal S(\delta)
=\frac{3\beta}{2}-\delta+O(\delta^2),
\tag{17}
$$

uniformly on the regulator interval. Since \(1\le |E_K|\le2^K\), all factors in (16) other than the central pair weight have logarithm \(O(K\log N)\). Therefore, whenever \(K/N\to\kappa>0\),

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log|\mathcal J_{E_K;K,N}|
=\kappa^2\frac{3\beta}{2}.}
\tag{18}
$$

For \(K=N\), this is a nonzero signed subcurrent of the actual rank-\(N\) physical cycle at rate \(3\beta/2\). It is a local statement about an explicitly prescribed piece of that cycle.

## Explicit triangular occupation

A single choice of \(E_K\) realizes the actual triangular empirical density. Set

$$
\epsilon_j^\triangle
=
\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor
-
\left\lfloor\frac{j^2}{2K}\right\rfloor,
\qquad j=0,\ldots,K-1.
\tag{19}
$$

The increment before taking floors is \(s_j\in(0,1)\), so \(\epsilon_j^\triangle\in\{0,1\}\). Moreover,

$$
\sum_{j=0}^{m-1}\epsilon_j^\triangle
=\left\lfloor\frac{m^2}{2K}\right\rfloor.
\tag{20}
$$

Thus the lifted points among the folded coordinates have limiting density \(s\,ds\) on \([0,1]\). Sending those points to \(r=s-1\), and leaving the remaining points at \(r=s\), gives

$$
\frac1K\sum_{j=0}^{K-1}
\delta_{s_j-\epsilon_j^\triangle}
\ \Longrightarrow\
(1-|r|)\mathbf1_{[-1,1]}(r)\,dr.
\tag{21}
$$

The perturbations in (7) do not change this weak limit. Taking \(E_K=\{\boldsymbol\epsilon^\triangle\}\) in (16)–(18) therefore proves the same signed rate for a finite-volume physical patch with triangular occupation. In particular, a discretization of that occupation can avoid all internal vector zeros with the explicit clearance (13).

The convergence has an elementary quantitative bound. The prefix sums of \(\epsilon_j^\triangle-s_j\) lie in \((-1,0]\). Summation by parts, followed by midpoint quadrature, bounds the error against any Lipschitz test function by \(4\operatorname{Lip}(f)/K\). A box perturbation adds at most \(h_N\operatorname{Lip}(f)\).

This construction selects a patch for analysis. It does not show that the physical integral selects this occupation over another lift assignment. Every other assignment has the same central pair weight, and the full union of assignments has no quadratic entropic advantage over the single triangular assignment.

## Prescribed five-string cloud

The layer estimate in [the triangular cloud fiber](finite-beta-triangular-cloud-layer.md), equations (21)–(22), applies uniformly to every box (7), with cloud-center radius one. Let \(K+5M\le N\), \(R=t^5=e^{-5\delta_N}\), and let \(\mathcal F_{M,N}(\mathbf z)\) denote that full signed cloud fiber. Its actual primitive divisors have a radial gap at least \(\beta/(2K)-O(\delta_N+h_N)\) from the cloud circle, and the layer summation yields

$$
\mathcal F_{M,N}(\mathbf z)
=F_{K,M,N}[1+O(N^{-1})],
\qquad
F_{K,M,N}
=\frac{t^{-10M^2}R^{-MK}}{(R;R)_M}>0,
\tag{22}
$$

uniformly on \(\mathcal P_{E_K}\). Also \(\log F_{K,M,N}=O(N\log N)\).

The phase control already proved permits this pointwise relative estimate to pass through the specified core integral. Indeed, (14) implies that the total variation of the restricted core integral divided by its modulus is \(1+O(N^{-1})\). Hence

$$
\boxed{
\begin{aligned}
\int_{\mathcal P_{E_K}}
\Omega_{K,\delta_N}(\mathbf z)\,
\mathcal F_{M,N}(\mathbf z)
={}&
F_{K,M,N}\,
\mathscr N_{K,\delta_N}\,
|E_K|\,\mathcal W^*_{K,N}\\
&\times
\left(\frac{-2h_NL}{2\pi i}\right)^K
[1+O(N^{-1})].
\end{aligned}}
\tag{23}
$$

This prescribed mixed core–cloud integral also has rate \(\kappa^2 3\beta/2\) when \(K/N\to\kappa>0\), with the complete source retained.

The core boxes have the physical-cycle incidence established in (5). The prescribed cloud-center circle has not yet been assigned to a corresponding physical mixed capture current. Equation (23) therefore does not by itself identify this mixed integral as a summand of the original rank-\(N\) gauge integral.

## Complementary signed current

At \(K=N\), let \(\mathcal C_N\) be the coupled physical representative. There is the exact decomposition

$$
\int_{\mathcal C_N}\Omega_{N,\delta_N}
=
\mathcal J_{E_N;N,N}
+
\int_{\mathcal C_N-\mathcal P_{E_N}}\Omega_{N,\delta_N}.
\tag{24}
$$

The first term has the nonzero signed asymptotic (16). No estimate here excludes cancellation with the second term, which includes the rest of the strip and its necessary cap and contact current. Thus (18) is not a lower bound for the pressure of the full index. The unresolved comparison is between these actual signed currents, after the local noncancellation has been established.
