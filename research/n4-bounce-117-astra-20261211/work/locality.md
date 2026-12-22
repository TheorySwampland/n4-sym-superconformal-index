# Four-dimensional locality and the second sheet

## Scope

This is a proved obstruction **at the level of thermal two-point data**. The construction preserves microcausality, reflection positivity in time and in space, the relativistic thermal tube, a convergent angular power expansion, and an increasing exact segment of the free cubic thermal OPE. The endpoint grows exponentially. It does **not** realize the operator algebra, ordinary sphere Gibbs state or coupling of [Atlas #117](../input/problem.md). In particular it gives no counterexample to the proposition.

The [second construction](#removing-every-integer-dimension-change) also keeps every integer-dimension coefficient and allows small prescribed changes at any finite set of noninteger dimensions and even spins above twist two. Its [infinite-spectrum limitation](#infinite-spectrum-limitation) explains the obstruction to using an arbitrary given spectrum.

Set $\beta=1$, $r^2=\tau^2+|\mathbf x|^2$ and write
$$
\mathcal P f(\tau,\mathbf x)=\sum_{n\in\mathbb Z} f(r_n),
\qquad r_n=\sqrt{(\tau+n)^2+|\mathbf x|^2}.
$$
All square roots start positive on the real Euclidean section. Use two reference kernels
$$
F=(\mathcal P r^{-2})^3,
\qquad B=\mathcal P r^{-6}.
$$
Here $F$ is the [Gaussian plasma benchmark][free] of the vacuum-normalized Hermitian $SU(N)$ cubic at zero coupling. At separated points the six holomorphic-to-antiholomorphic pairings give the cube of the scalar propagator and vacuum normalization removes the color factor. $B$ periodizes the vacuum cubic covariance. The two functions differ.

### Statement

Fix $0\le\alpha<1$. For sufficiently large integer $N$ put $d=N+1$ and $M=Ld^2$ with a sufficiently large fixed $L$. There exist real, spatially isotropic thermal covariances $G_N$ with the following properties.

* Both their real-time Wightman measures and their compactified spatial transfer measures lie between $(1-e^{-M/5})$ and $(1+e^{-M/5})$ times the respective positive measures of $F$. The compactified energy satisfies $E\ge|2\pi n|$ at circle momentum $2\pi n$. They obey KMS, vanish in the commutator at spacelike separation, and cluster as $|\mathbf x|\to\infty$.
* The germs and all fixed derivatives of $G_N-F$ are $O(e^{-M/5})$ on compact subsets of the relativistic KMS tube. In particular $G_N(1/2,\mathbf0)$ is bounded. The comparison holds at fixed temperature with all three spatial coordinates available.
* On $0<r<1$, $r^6G_N$ has a convergent expansion in $r^\delta C_J^{(1)}(\tau/r)$ with locally finite real dimensions and even spins. All coefficients of dimension $\delta\le N$ match $r^6 F$ exactly, including their spin decomposition. The coefficient changes for $\delta\le cM$ are exponentially small for a fixed $c>0$. The normalization at the origin is one. The expansion is absolutely convergent along the prescribed zero-space arc.
* With the precise continuation in #117,
$$
\left|z_b^6G_N^\gamma(z_b,\mathbf0)\right|
=|z_b|^{\alpha}e^{M/4}(1+o(1)).
$$
For $0<\alpha<1$ the zero-space germ has nontrivial monodromy. For $\alpha=0$ the grouped temporal coefficients are eventually positive at each fixed $N$.

The comparison scale $(N^2-1)/4$ is only a label in this family. The positive spectra can be used for Gaussian realizations at the chosen temperature. Matching the short-distance limit and many free coefficients imposes no identification with the prescribed supersymmetric theory. The argument addresses a limitation of a route based on the [earlier spectral examples][old] and [spatial detour][detour].

## Two spectral comparisons

In **both** quantizations the positive measure for $F$ dominates that for $B$, with constant one. Contact terms on the diagonal play no role. All comparisons concern the Wightman measures or the separated reflection forms. We give the derivation since positivity of differences of pointwise kernels would be insufficient.

### Time

The positive-frequency term of the massless thermal Wightman function at energy $\omega=|\mathbf p|$ is the vacuum shell measure multiplied by $(1-e^{-\omega})^{-1}$. The negative-frequency term carries an additional $e^{-\omega}$ and reflected momentum. The cubic Wightman convolution contains a sector with all three energies positive, and its negative partner. The vacuum cubic measure is the positive three-shell convolution. Its periodization $B$ gives the same vacuum convolution multiplied at total energy $E=\sum_i\omega_i$ by $(1-e^{-E})^{-1}$, plus its negative partner. Since
$$
\prod_{i=1}^3(1-e^{-\omega_i})^{-1}\ge(1-e^{-E})^{-1},
$$
the two chosen sectors dominate $B$. The other sign choices have positive weights. Equivalently one can derive the comparison by expanding the image sums at $0<\tau<1$ with spatial Fourier transform retained. The separated measures are finite after thermal time damping.

### Space

Write $u=|\mathbf x|>0$, $k=2\pi n$. The continuous time transform of $(\tau^2+u^2)^{-1}$ is $\pi e^{-|k|u}/u$. Hence the $n$th Fourier coefficient on the circle of $F$ is
$$
\frac{\pi^3}{u^3}\sum_{k_1,k_2\in 2\pi\mathbb Z}e^{-u A},
\qquad A=|k_1|+|k_2|+|k-k_1-k_2|.
$$
For $B$ replace the sum by $\int_{\mathbb R^2}dk_1\,dk_2/(2\pi)^2$ by the continuous convolution formula. Use
$$
\frac{e^{-uA}}{u^3}=\int_0^\infty (E-A)_+\frac{e^{-uE}}u\,dE.
$$
Each $e^{-uE}/u$ is a positive three-dimensional Euclidean propagator up to a common normalization. Fourier transformation in the two transverse noncompact coordinates gives positive transfer energy $\sqrt{E^2+|\mathbf p_\perp|^2}$. The spectral density in the integral vanishes below $E=|k|$.

To compare it pointwise, split the square lattice of mesh $2\pi$ into triangles along the lines $k_1+k_2\in 2\pi\mathbb Z$. On each triangle $A$ is affine since all three sign walls are edges of the triangulation. Thus $(E-A)_+$ is convex there and bounded above by its affine interpolation from the vertices. Integrating the latter counts each lattice vertex with weight $(2\pi)^2$, from six adjacent triangles. Consequently
$$
\frac1{(2\pi)^2}\int (E-A)_+\,dk_1\,dk_2
\le\sum_{k_1,k_2\in2\pi\mathbb Z}(E-A)_+ .
$$
This proves the second measure domination without an assumption on a general interacting compactification.

## Local kernels dominated by the reference

Let $s=6-\alpha$ and $f_m(r)=r^{-s}e^{-mr}$ for real $m\ge1$. The four-dimensional Euclidean covariance
$$
D_v(r)=\int_{\sqrt v}^\infty e^{-\omega r}\sqrt{\omega^2-v}\,d\omega
=\frac{\sqrt v}{r}K_1(\sqrt v r)
$$
is the free propagator of squared mass $v$ normalized to $D_0=r^{-2}$. The integral follows from the positive mass shell by evaluating at separation $(r,\mathbf0)$. For $t>0$,
$$
\frac{e^{-tr}}{r^2}=\int_{t^2}^\infty D_v(r)
\frac{t\,dv}{\pi v\sqrt{v-t^2}}.
$$
Indeed at energy $\omega\ge t$ the inner integral of $t\sqrt{\omega^2-v}/(\pi v\sqrt{v-t^2})$ from $t^2$ to $\omega^2$ is $\omega-t$, by $v=t^2+(\omega^2-t^2)\sin^2\theta$. Now use
$$
f_m(r)=\int_m^\infty \frac{(t-m)^{3-\alpha}}{\Gamma(4-\alpha)}
\frac{e^{-tr}}{r^2}\,dt.
$$
Relative to the representation of $r^{-6}$ given by $m=\alpha=0$, its positive mass measure is bounded above by $C_\alpha=\Gamma(4)/\Gamma(4-\alpha)$ times that measure, since $t\ge m\ge1$. The reference measure is $v\,dv/32$, as is also seen by integrating $v\sqrt{\omega^2-v}/32$ from zero to $\omega^2$.

Periodization gives a positive linear map on these mass measures in each quantization. In time this follows by the two thermal occupation factors on each shell. In space the Fourier mode $n$ of a periodized shell has effective squared mass $v+(2\pi n)^2$. Therefore each $\mathcal P f_m$ has both positive measures dominated by $C_\alpha$ times the respective measure of $B$, hence also of $F$. Its commutator is a mass superposition of free Pauli–Jordan distributions supported in the closed light cone. The cubic $F$ also has local commutator by Wick contraction. Signed linear combinations preserve this support.

## Exact cancellation through dimension N

We require distinct masses $m_j\in[M/2,M/2+d+1]$ and real $b_j$ such that
$$
h(r)=e^{-Mr}-\sum_j b_j e^{-m_jr},
\qquad \sum_j|b_j|\le e^{M/32},
$$
satisfies
$$
h^{(q)}(0)=0,\qquad
\sum_{n=1}^\infty n^{-s-p}h^{(q)}(n)=0
\qquad(0\le p,q<d).
\tag{1}
$$
The size estimate is included to keep $M$ of order $N^2$. If only fixed finite matching is desired, finite-dimensional linear algebra suffices. Here is a quantitative proof.

Put $b=M/2$, $m_j=b+j/d$ for $0\le j<J=d(d+1)$, and $X=d(M-b)$. For $x\ge0$ define a $J$-vector by
$$
V_{0q}(x)=x^q,
\qquad
V_{p+1,q}(x)=x^q\sum_{n\ge1}n^{-s-p}e^{-n(b+x/d)},
\qquad 0\le p,q<d.
$$
Adopt $0^0=1$. Solving $\sum_j b_j V(j)=V(X)$ implies (1) since powers of $b+x/d$ of order $<d$ are linear combinations of powers of $x$ of the same range.

Truncate the sum to $1\le n\le d$. The resulting vector has the form $A S W(x)$, with the $q$ index left unchanged. $A$ is the direct sum of a scalar $1$ and the matrix $[n^{-s-p}]_{0\le p<d,\ 1\le n\le d}$, $S$ multiplies row $n$ by $e^{-nb}$ for $0\le n\le d$, and
$$
W_{nq}(x)=x^q e^{-nx/d},\qquad 0\le n\le d,\quad 0\le q<d.
$$
Use maximum norms for vectors and row sums for matrices. The inverse of $A$ has norm $\exp(O(d\log d))$, by Lagrange interpolation at the nodes $1/n$ whose mutual distances are at least $d^{-2}$, followed by weights at most $d^s$. Since $\|S^{-1}\|=e^{db}$, the geometric tail gives, uniformly at all $j$ and at $X$,
$$
S^{-1} A^{-1} V(x)= W(x)+R(x),
\qquad
\|R(x)\|\le\exp[-b+O_L(d\log d)].
\tag{2}
$$
Here $x\le O_L(d^3)$ suffices. In particular $\|W(X)\|\le\exp(O_L(d\log d))$.

We claim the square matrix $E$ with columns $W(j)$ has
$$
\|E^{-1}\|\le\exp(C d^2)
\tag{3}
$$
for an absolute $C$. If $Q(z)=\sum_{j<J}u_j z^j$, the entries of $Eu$ are $(z\partial_z)^q Q(y_n)$ for $y_n=e^{-n/d}$. Assume their absolute values are at most one. Writing the falling factorial polynomial of degree $k$ in ordinary powers gives
$$
|Q^{(k)}(y_n)|/k!\le y_n^{-k}\le e^k \qquad (k<d)
$$
because the sum of the absolute coefficients of that polynomial is $k!$. Define
$$
P_n(z)=\prod_{0\le i\le d,\ i\ne n}\frac{z-y_i}{y_n-y_i}.
$$
The spacings satisfy $|y_n-y_i|\ge |n-i|/(ed)$. Thus the sum of absolute coefficients of $P_n$ is bounded by $(2ed)^d/[n!(d-n)!]\le C_1^d$ for an absolute constant $C_1$. On $|z-y_n|\le1/(2ed)$, each factor has modulus at least $1/2$, so $|P_n^{-d}|\le2^{d^2}$. If $T_n$ denotes the degree $d-1$ Taylor truncation at $y_n$, then
$$
Q(z)=\sum_{n=0}^d P_n(z)^d T_n(Q P_n^{-d})(z).
$$
Both sides have degree $<J$ and identical jets through order $d-1$ at each node. In each truncation the factor $Q$ can first be replaced by $T_n Q$. Cauchy's estimate on the preceding circle bounds every coefficient of the truncated product in powers of $z-y_n$ by $\exp(O(d^2))$. Changing to powers of $z$ costs at most $d2^d$. Multiplication by $P_n^d$ and summing over $n$ preserve the $\exp(O(d^2))$ bound. This proves (3).

Choose $L$ sufficiently large compared with $C$. The matrix of columns $R(j)$ has norm $\le J\exp[-b+O_L(d\log d)]$. By (2) and (3) a Neumann series gives an inverse of norm $\le 2e^{Cd^2}$ for the transformed full matrix for all sufficiently large $d$. The transformed right side has norm $\le\exp(O_L(d\log d))$. Taking $L> 64(C+1)$ gives $\sum |b_j|\le e^{M/32}$ as required.

## Assembly and endpoint

Define
$$
G_N=F-e^{-M/4}\mathcal P(r^{-s}h(r)).
$$
For the finitely many initial ranks outside the estimates take $G_N=F$. By the two spectral comparisons the variation of each perturbed measure relative to $F$ is at most
$$
C_\alpha e^{-M/4}(1+e^{M/32})\le e^{-M/5}.
$$
This proves positivity, including the separate reflection forms. The time measure gives KMS and holomorphy for $|\operatorname{Im}\mathbf x|<\min(\operatorname{Re}\tau,1-\operatorname{Re}\tau)$ by absolute convergence. Indeed each of the three massless factors of $F$ is integrable after this damping, with all polynomial momentum weights on compact subsets. The same estimates apply to the difference with the relative factor $e^{-M/5}$. Spatial clustering follows directly from the image sums. At other temperatures one can restore the scaling $\beta^{-6}G_N(\tau/\beta,\mathbf x/\beta)$. This family of two-point data alone supplies no common microscopic system relating the states at different temperatures.

For the Euclidean expansion put $w=\tau/r\in[-1,1]$. The $n=0$ perturbation after multiplication by $r^6$ is $-e^{-M/4}r^\alpha h(r)$, starting at dimension at least $d+\alpha$. For $n>0$, expand $r_n=n\sqrt{1+2wr/n+(r/n)^2}$. The coefficient of $r^k$ in $r_n^{-s}h(r_n)$ is a sum over $0\le q\le k$ of
$$
c_{kq}(w)n^{-s-k+q}h^{(q)}(n),
$$
where $c_{kq}$ is a polynomial of degree at most $k$ independent of $n$. Negative images replace $w$ by $-w$. Equation (1) kills every such summed coefficient for $k<d$. These expansions converge normally on compact subdisks $|r|<1$ since the nearest roots have $|r|=|n|$ and the tail is exponentially decreasing. Pairing the images leaves even spin only, and the homogeneous polynomials give the finite Gegenbauer decompositions. For $F$, the factor $r^6$ cancels the third power of the zero-image pole and the remaining factors are analytic for $|r|<1$. This proves the exact matching. For positive $\alpha$ the first noninteger power occurs only beyond the matched cutoff.

On $|r|=1/16$ the absolute value of $e^{-M/4}h(r)$ is bounded by $e^{-M/8}$ for sufficiently large $d$. For nonzero images there, $\Re r_n\ge |n|/2$ by the quadratic formula, so their entire normalized perturbation also obeys this bound up to a fixed constant. Cauchy estimates for the two analytic series separately give $O(16^k e^{-M/8})$ for coefficient index $k$, uniformly in $w$. Orthogonality with weight $\sqrt{1-w^2}$ gives the same estimate for each $C_J^{(1)}$ coefficient. Consequently the changes are exponentially small through dimension $cM$ for e.g. $c=1/(32\log 16)$. At $\alpha=0$ odd temporal dimensions come only from the zero-image perturbation. At sufficiently large odd order $k$ its coefficient is positive because $M^k$ dominates $\sum_j b_j m_j^k$. For even orders the perturbation is negligible relative to the positive free coefficients as $k\to\infty$ at fixed rank. Indeed (1) removes the poles of the periodized perturbation at $\pm1$ for $d\ge6$, whereas $F(\tau,0)=(\pi/\sin\pi\tau)^6$ has sixth-order poles there. Odd dimension exponents are consistent here with a sign change of the square root under a winding of $r^2$.

Finally $r_0=z$, $r_n=n+z$ for $n>0$ and $r_{-n}=n-z$ for $n>0$ along the given zero-space arc. At $z_b$ all nonzero images have $\Re r_{\pm n}\ge n-1/2$. The term of mass $M$ in the zero image contributes exactly
$$
-e^{-M/4}z_b^\alpha e^{-M z_b},
\qquad \arg z_b=3\pi/4.
$$
Its modulus is $|z_b|^\alpha e^{M/4}$. The other zero-image terms are at most $O(\exp[M/32+O(d)])$ after normalization, since $m_j\le M/2+d+1$. All nonzero image corrections are exponentially small. The free value is bounded and $h$ is nonzero since its masses are distinct. This proves the endpoint assertion and the genuine monodromy when $0<\alpha<1$. The lift with $r_0=-z_b$ instead belongs to the regular periodic branch and has no such contribution.

The model thus allows an $e^{-\Omega(N^2)}$ relative change in **both** physical spectra to coexist with an $e^{\Omega(N^2)}$ endpoint change. A proof for SYM that uses either channel will need additional information, for instance quantitative constraints linking the thermal state to the complete interacting vacuum operator algebra. The group label of the probe, the existence of a stress tensor with the stipulated central charge, the superconformal OPE selection rules and the sphere Gibbs prescription have not been derived for this perturbation.

## Removing every integer-dimension change

The following strengthening addresses the arithmetic of the spectrum. It preserves **all** integer-dimension coefficients of $F$, including the full angular dependence. It can also prescribe a finite collection of sufficiently small, noninteger coefficient changes. A quantitative estimate for the full interacting tail is still missing.

Fix $0<\nu<1$ with $2\nu\notin\mathbb Z$ and put $\delta_*=4-2\nu$. Take $u=|\mathbf x|$,
$$
Q(\tau,u)=\frac{2\pi^2}{\cosh(2\pi u)-\cos(2\pi\tau)},
\qquad
w(t)=6t(1-t),\qquad
g_m(r)=\int_0^1w(t)e^{-(m+t)r}\,dt.
$$
Define a linear operation on a radial function $g$ by
$$
\mathcal T_\nu[g](\tau,u)
=-\frac1u\partial_u\left[Q(\tau,u)^\nu\,\mathcal P g(\tau,u)\right].
\tag{4}
$$
The value at $u=0$ is given by evenness. In (4) one spatial coordinate suffices inside the brackets. The derivative converts the signed thermal kernel into a radial kernel in three spatial dimensions. Each term of its OPE, after multiplication by $r^6$, has dimension in $\delta_*+\mathbb N_0$. We first show that (4) is a controlled signed change of the free two-point data.

### Time spectral estimate

For every $m\ge1$, the absolute time spectral measure of $\mathcal T_\nu[g_m]$ is bounded by $C_\nu (1+m)^2$ times the time spectral measure of $F$. Here and below constants may depend on the chosen fractional dimension. To see the change of dimension explicitly, denote the even bracket by $A(\tau,u)$. For real $0<\tau<1$, its three-dimensional differentiated transform at $p=|\mathbf p|$ is
$$
\frac{4\pi}{p}\int_0^\infty \sin(pu)(-\partial_u A)\,du
=2\pi\int_{\mathbb R}e^{-ipy}A(\tau,|y|)\,dy.
$$
The equality extends to $p=0$ by continuity. Thus the two-dimensional spectral **density** at spatial momentum $p$ gives the four-dimensional one up to a common constant. In the following argument numerical Fourier constants are absorbed into positive bounds.

Use light-cone momenta $a=(\omega+p)/2$, $b'=(\omega-p)/2$, and write $\chi(v)=\min(1,e^v)$. The time spectrum of $Q^\nu$ has density proportional to $f_\nu(a)f_\nu(b')$ because $Q$ is the product of $\pi/\sin\pi(\tau\pm iy)$. Fourier transforming $(\pi/\cosh\pi t)^\nu$ by the substitution $e^{2\pi t}$ and undoing midpoint damping gives
$$
f_\nu(v)=e^{v/2}\left|\Gamma\left(\frac{\nu}2+\frac{iv}{2\pi}\right)\right|^2
\le C_\nu\chi(v)(1+|v|)^{\nu-1}.
$$
The estimate follows from Stirling's formula on a fixed vertical line.

Integration by parts gives $g_m(r)=\int_0^1w'(t)e^{-(m+t)r}\,dt/r$. In two dimensions the Euclidean transform of $e^{-tr}/r$ equals $2\pi(P^2+t^2)^{-1/2}$, obtained by integrating the exponential in polar coordinates. Its mass representation follows by integrating $(v-t^2)^{-1/2}/(P^2+v)$ over $v>t^2$. Hence in light-cone momenta $k,l>0$, the periodized positive-energy density of $\mathcal P g_m$ is proportional to
$$
\frac{J_m(2\sqrt{kl})}{1-e^{-k-l}},
\qquad
J_m(R)=\int_{0\le t\le1,\ m+t<R}\frac{w'(t)\,dt}{\sqrt{R^2-(m+t)^2}} .
$$
It vanishes for $R\le m$ and obeys
$$
|J_m(R)|\le C m^{-1/2},
\qquad
|J_m(R)|\le C(m+1)R^{-3}\quad(R\ge2(m+1)).
\tag{5}
$$
For the first inequality integrate $(R-m-t)^{-1/2}/\sqrt m$ over an interval of length at most one. For the second use $\int_0^1w'=0$ and the derivative in $t$ of the denominator's reciprocal. Thus for $\nu<\sigma=(1+\nu)/2<1$ the positive-energy density is bounded in absolute value by $C_\nu(1+m)^2(kl)^{-\sigma}$. The occupation denominator is bounded away from zero on the support. The negative partner has the additional weight $e^{-k-l}$ with the momenta reversed.

The convolution with $Q^\nu$ is absolutely bounded by $C_\nu(1+m)^2\chi(a)\chi(b')$, using in each factor
$$
\int_0^\infty k^{-\sigma}f_\nu(v-k)\,dk\le C_\nu\chi(v).
$$
For $v\le0$ this follows by exponential decay and for $v\ge1$ the integral up to $v$ is bounded by $C_\nu v^{\nu-\sigma}$ by the beta integral. The tail is bounded, and $0<v<1$ is immediate by local integrability. The reversed integral equals $e^v$ times the same integral at $-v$ by $f_\nu(-v)=e^{-v}f_\nu(v)$. These changes of order may also be performed after damping at the midpoint, where the measures have finite variation.

For comparison the time spectral density of $F$ is at least $c\chi(a)\chi(b')$ everywhere up to null sets. To prove this take $\omega\ge0$ by KMS. Choose two positive massless shells and one negative thermal shell in the cubic convolution. The positive pair dominates the vacuum two-shell convolution, a positive constant on the future timelike cone by Lorentz invariance and evaluation in the rest frame. For timelike total momentum, every future lightlike $K$ gives a future timelike sum $P+K$ up to null sets, and integrating the negative thermal shell over $1\le K^0\le2$ suffices. For $p>\omega$ set $\rho=(p-\omega)/2$. At $K^0=\kappa\in[\rho+1,\rho+2]$, the fraction of directions giving timelike $P+K$ is
$$
\frac{a}{p}(1-\rho/\kappa)\ge\frac1{2\kappa}.
$$
This follows by solving $\omega^2-p^2+2\kappa(\omega-p\cos\theta)>0$. The radial measure is proportional to $\kappa\,d\kappa/(e^\kappa-1)$, giving a lower bound $c e^{-\rho}=c\chi(a)\chi(b')$. This completes the relative estimate.

Microcausality is also preserved. On a real spacelike separation the two chiral factors of $Q^\nu$ have opposite boundary phases, so their product has equal orderings. Each shell in the two-dimensional representation of $\mathcal P g_m$ has equal orderings there as well. The radial derivative and the lift to three spatial dimensions preserve this equality in the open spacelike region. Products on the timelike boundary are defined by their strip limits, which exist as distributions by the spectral estimate.

### Space spectral estimate

At spatial radius $u>0$ the compact expansion is
$$
Q^\nu=(4\pi^2)^\nu
\sum_{i,j\ge0}\frac{(\nu)_i(\nu)_j}{i!j!}
e^{-2\pi(\nu+i+j)u}e^{2\pi\mathrm{i}(i-j)\tau}.
$$
The circle mode $k$ of $\mathcal P g_m$ is
$$
2\int_0^1 w'(t)K_0\!\left(u\sqrt{(m+t)^2+(2\pi k)^2}\right)dt
=2\int_{2\pi|k|}^\infty e^{-uE} J_m\!\left(\sqrt{E^2-(2\pi k)^2}\right)dE.
$$
This follows from the same mass representation by transforming the remaining one-dimensional momentum, or from the defining integral for $K_0$. For final circle mode $n$, multiplication fixes $k=n-i+j$. The derivative in (4) contributes the total energy $E$ in the measure against $e^{-Eu}/u$ (using $E$ now for the shifted energy). The support obeys
$$
E\ge2\pi(\nu+i+j+|n-i+j|)\ge2\pi(\nu+|n|).
$$
For $n\ge0$ this also gives $i\le E/(2\pi)$ and $j\le(E-2\pi n)/(4\pi)$. For $n<0$ exchange $i,j$. By (5) and $\sum_{i\le Y}(\nu)_i/i!\le C_\nu(1+Y)^\nu$, the absolute density is bounded by
$$
C_\nu m^{-1/2} E^{1+\nu}(E-2\pi|n|)^\nu
$$
on the support. From $v\,dv/32$ the compact density of $B$ against $e^{-Eu}/u$ is $\pi E(E^2-(2\pi n)^2)/16$ for $E>2\pi|n|$. The ratio is bounded by $C_\nu m^{-1/2}$ since $\nu<1$ and the support is separated from the threshold by at least $2\pi\nu$. The earlier domination by $F$ completes the spatial comparison.

### Matching and endpoint

The cancellation argument (1)–(3) applies with $s=0$ and the mass-smoothed functions $g_m$. More explicitly one obtains
$$
g=g_M-\sum_{j<J} b_j g_{m_j},
\qquad
\sum_j |b_j|\le e^{M/32},\qquad
g^{(q)}(0)=\sum_{n\ge1}n^{-p}g^{(q)}(n)=0
\quad(0\le p,q<d).
\tag{6}
$$
To check the only change, average $V(x+dt)$ against $w(t)dt$ on $[0,1]$ both for the columns and for the right side. The tail estimate (2) still holds. In the truncated vector $W$, the polynomial $x^q$ at node $n$ becomes
$$
\int_0^1 w(t)e^{-nt}(x+dt)^q\,dt=\phi_n(d\partial_x)x^q,
\qquad
\phi_n(z)=\int_0^1 w(t)e^{-(n-z)t}\,dt.
$$
On $|z|\le1/2$, $\Re\phi_n(z)\ge c/(n+1)^2$, by restricting to $t\le 1/[2(n+1)]$ and using positivity of the real part throughout. The first $d$ Taylor coefficients of $1/\phi_n$ are bounded by $C(n+1)^2 2^q$ at order $q$ by Cauchy's estimate. On polynomials of degree $<d$, the inverse series truncates and the sum of the absolute coefficients in each transformed monomial is at most $\exp(O(d\log d))$, since $d\partial_x$ has coefficient cost at most $d^2$. Undoing these blocks preserves (2) with an adjusted $O_L$ constant. The rest of the matrix argument applies unchanged. In particular the map from the coefficients at the $J$ distinct masses to the $J$ values of the independent moment functionals in (6) is invertible. To see this, the derivative basis $(-m-t)^q$ differs from the variable $x+dt$ used above only by an invertible affine change of polynomial basis.

Set $\widetilde G_N=F+e^{-M/4}\mathcal T_\nu[g]$. The polynomial spectral costs of the preceding two estimates and (6) again give relative errors at most $e^{-M/5}$ for sufficiently large $N$. The same KMS, tube, locality and clustering conclusions hold. To read the dimensions write
$$
Q^\nu=r^{-2\nu}
\prod_{\pm}\left[\frac{\pi(\tau\pm iu)}{\sin\pi(\tau\pm iu)}\right]^\nu.
$$
At fixed Euclidean direction the product is analytic for $|r|<1$ and starts at one. Its even Taylor coefficients are homogeneous polynomials in $\tau,u$ and even in each variable. The angular image expansion used for (1) gives cancellation through degree $d-1$ in $\mathcal P g$ using (6), including the zero image. Applying the derivative and multiplying by $r^6$ leaves powers $r^{4-2\nu+k}$ with even spin at most $k$, $k\ge d$. For a homogeneous polynomial $P_k$ this follows from
$$
-r^{2\nu+2}u^{-1}\partial_u(r^{-2\nu}P_k)
=2\nu P_k-r^2 u^{-1}\partial_u P_k .
\tag{7}
$$
Odd powers of $r$ from the central image are differentiated using $u^{-1}\partial_u r=1/r$ and give the same dimension and spin bounds. All expansions are normally convergent on compact radial subdisks after factoring out the leading fractional power. Removable limits at $u=0$ follow by evenness. In particular every integer-dimension datum of $F$ is preserved. The earlier Cauchy bound through $cM$ also holds after shrinking $c$ if necessary. At fixed $|r|=1/16$ the analytic angular factors and their normalized derivatives are bounded uniformly in the Euclidean direction, and differentiation of an exponential costs at most a polynomial in $M$.

At the endpoint the derivative of the mass-$M$ central image supplies the only term with an extra factor $M$ at leading exponential order. With $I_b=\int_0^1w(t)e^{-t z_b}\,dt$ one obtains
$$
|z_b^6 \widetilde G_N^\gamma(z_b,0)|
=|z_b|^5 |Q(z_b,0)|^\nu |I_b|\,M e^{M/4}(1+O(M^{-1})).
$$
Indeed the derivative produces $-g'_M(z_b)/z_b$ times $Q^\nu$, and $\Re I_b>0$ since $0\le t/2\le1/2$. The continued $Q^\nu$ is nonzero and its differentiated factor is finite since $\sin\pi z_b\ne0$. Terms from the other masses and images obey the same exponential separation as in the first construction, up to polynomial costs.

### Prescribing a finite list of noninteger data

Fix a finite dimension cutoff $D$. For any finite list of distinct pairs $(\delta,J)$ with $\delta\le D$ noninteger, $J\ge0$ even, $\delta-J>2$, **all sufficiently small real coefficients** on that list can be prescribed independently. Other coefficients through $D$ remain those of $F$ and every integer coefficient is preserved at all dimensions. Here smallness is relative to the chosen finite list and $D$. It need not be uniform in either. If these changes are fixed in $N$, one can retain both positive spectra within any preassigned relative tolerance of $F$ by choosing the changes sufficiently small. To keep an exponentially small tolerance the changes must themselves be taken correspondingly small.

For each desired dimension choose the unique $\delta_*\in(2,4)$ with $\delta-\delta_*\in2\mathbb Z$. Then $k=\delta-\delta_*$ is an even nonnegative integer with $k\ge J$, and $\nu=(4-\delta_*)/2$ is admissible. Group equal $\nu$. Choose $d>D+2$ sufficiently large for the matrix argument with fixed auxiliary masses. By invertibility in (6), one can keep all central jets through $d-1$ zero while prescribing every number $\sum_{n\ge1}n^{-p}g^{(q)}(n)$ for $p,q<d$ independently.

These moments realize arbitrary even homogeneous polynomials in the nonzero-image expansion at each even degree $k<d$. In fact the derivative with respect to $\tau$ of order $2a$ and $u^2$ of order $b$ at zero for $2a+2b=k$ is
$$
2^{1-b}\sum_{n\ge1}\partial_n^{2a}(n^{-1}\partial_n)^b g(n),
$$
where $\partial_n$ signifies differentiation of a continuous radial argument before evaluation at $n$. Its highest derivative is $n^{-b}g^{(k-b)}(n)$ times $2^{1-b}$. All other terms use smaller $q$ at $p+q=k$. These rows are triangular with distinct highest derivatives as $b$ varies. Different total degrees use disjoint independent moments. Multiplication by the analytic factor $r^{2\nu}Q^\nu$ is triangular in degree with constant one. The map in (7) acts triangularly on $\tau^{k-2b}u^{2b}$ with diagonal $2(\nu-b)\ne0$. These homogeneous polynomials span all even Gegenbauer modes up to spin $k$ on the unit sphere. Thus all the required coefficients can be prescribed, including zeros at the remaining pairs through $D$. Distinct $\nu$ groups have disjoint even progressions and the odd central towers are zero through the cutoff.

This prescription is a finite linear map into signed perturbations with finite relative spectral costs in both channels. Its cost tends to zero with the specified coefficients. Add it to $\widetilde G_N$ for $N>D$, so positivity survives and the fixed correction has bounded endpoint as $N\to\infty$. This proves the finite-list claim. There is no assertion that the actual low-dimension data of the interacting theory lie within such a tolerance.

### Infinite-spectrum limitation

The construction can choose fractional shifts but it requires unbounded dimension support in an arithmetic progression. To see the limitation more generally, suppose a single separately KMS-reflected zero-space perturbation has a convergent expansion consisting of finitely many noninteger powers $z^{\delta-6}$ near zero and no other terms. Its continuation on the positive interval equals the same finite sum by analyticity. Reflection then expresses it near zero as a finite sum of $(1-z)^{\delta-6}$, analytic at zero. Uniqueness of the power expansion forces every coefficient to vanish. Thus no nonzero separately reflected perturbation of the type (4) can be restricted to a finite subset of its temporal progression. If an allowed exact spectrum intersects every such progression only finitely, even a finite combination of these lifts cannot yield a nonzero temporal perturbation supported there. Group the shifts modulo one before applying the argument. This is a conditional restriction, with no claim of such a nonresonance theorem for SYM. More general thermal crossing may couple infinitely many distinct fractional parts.

[free]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/sym-control.md
[old]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/spectral-obstruction.md
[detour]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/locality-detour.md
