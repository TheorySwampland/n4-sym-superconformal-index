# Scalar cycle and rank convolution

This note extends [scalar-boundary.md](scalar-boundary.md) from leading root residues to an exact cycle subtraction, a rank convolution, and estimates uniform at transverse grading of order $N^2$. The results are consequences of the specified index integral. They do not establish a local signed-coefficient lower bound or the proposed entropy plateau.

## Setup

Put $t=x_1$, $z=x_2$, $w=x_3$, $p=y$, and $q=tzw/p$. Write

$$
h_m(t)=1-\frac{(1-z^m)(1-w^m)}{(1-p^m)(1-q^m)},
\qquad
a_m(t)=\frac{(1-t^m)h_m(t)}m,
$$

and, for eigenvalues $u=(u_1,\ldots,u_N)$, put

$$
p_m(u)=\sum_i u_i^m,
\qquad
R_N(t,u)=\sum_{m\ge1}a_m(t)p_m(u)p_{-m}(u).
$$

The remainder of the pure-scalar $U(N)$ integrand is $e^{R_N}$. The Cauchy determinant gives

$$
J_N(t):=t^{b_N}\mathcal I_{U(N)}(t)
=\frac1{N!}\oint\prod_i\frac{du_i}{2\pi i u_i}
\det\!\left[\frac1{1-tu_i/u_j}\right]e^{R_N(t,u)},
\qquad b_N=\frac{N(N-1)}2.
$$

Set $J_0=1$. The statements can first be read coefficientwise in the transverse fugacities. For transverse exponent $\beta=(a_2,a_3,a_4)$, define

$$
H=a_2+a_3+a_4.
$$

Every nonscalar letter has positive $H$. At fixed $\beta$, the coefficient of $e^{R_N}$ is a finite polynomial in $t$ and a Laurent polynomial in the gauge eigenvalues. Its intrinsic $t$-degree is at most $2H$, and its gauge Fourier support satisfies $\sum_i|n_i|\le2H$. These bounds follow from the letter splitting and grading argument in [scalar-module.md](scalar-module.md). They also follow directly by expanding $a_m$: an Adams operation of order $m$ costs transverse grading at least $m$, contributes gauge Fourier norm at most $2m$, and each underlying nonscalar letter has intrinsic scalar degree at most its transverse degree plus one.

For analytic rather than formal statements, fix $|z|,|w|,|p|,|zw/p|<1$, with $p\ne0$, on a compact subchamber. Then $h_m$ decays geometrically. The remainder factor and the orbit evaluations are analytic on sufficiently small annuli around the relevant gauge and scalar circles at fixed rank; the cycle integrals have the explicitly displayed scalar poles.

## Exact cycle operator

For a scalar permutation cycle of length $\ell$, define

$$
\mathcal C_{\ell,t}F
=\oint\prod_{i=1}^{\ell}\frac{du_i}{2\pi i u_i}
\frac{F(u)}{\prod_{i=1}^{\ell}(1-tu_i/u_{i+1})},
\qquad u_{\ell+1}=u_1.
$$

Spectator variables are left untouched. Expand $F=\sum_n f_nu^n$. Only vectors with $\sum_i n_i=0$ survive. For such a vector put

$$
s_i=\sum_{j=1}^i n_j,
\qquad A(n)=\max_{0\le i\le\ell}s_i,
\qquad E(n)=\sum_{i=1}^{\ell}(i-1)n_i=-\sum_{i=1}^{\ell}s_i,
\qquad M(n)=E(n)+\ell A(n).
$$

The geometric-series indices satisfy $k_i=C-s_i$. Their smallest nonnegative solution has $C=A(n)$; all other solutions add the same nonnegative integer to every $k_i$. Therefore

$$
\boxed{\displaystyle
\mathcal C_{\ell,t}F
=\frac1{1-t^\ell}
\sum_{\sum n_i=0}f_nt^{M(n)}.}
$$

This identity retains the complete analytic numerator, including all lower Laurent coefficients.

Define the orbit evaluation

$$
\mathcal E_{\ell,t}F
=\oint\frac{dv}{2\pi i v}
F(v,tv,\ldots,t^{\ell-1}v).
$$

Since $M=E+\ell A$, the exact subtraction is

$$
\mathcal C_{\ell,t}F
=\frac{\mathcal E_{\ell,t}F}{1-t^\ell}
+\mathcal B_{\ell,t}F,
$$

where, on a balanced monomial,

$$
\mathcal B_{\ell,t}(u^n)
=-t^{E(n)}\sum_{j=0}^{A(n)-1}t^{\ell j}.
$$

An empty sum is zero, and unbalanced monomials are annihilated. The operator $\mathcal B$ is analytic near every nonzero scalar root. Its Fourier multiplier depends on a maximum of partial sums; it is not an ordinary finite-order derivative of the test function at the collapsed orbit.

## One cycle with arbitrary remaining rank

Let $r=N-\ell$, let $U$ denote the $r$ spectator eigenvalues, and put $T_m=p_m(U)$. On the orbit used by $\mathcal E_{\ell,t}$,

$$
S_m(t)=\sum_{j=0}^{\ell-1}t^{jm}
=\frac{1-t^{\ell m}}{1-t^m},
\qquad S_{-m}(t)=t^{-(\ell-1)m}S_m(t).
$$

Write $\omega=1-t^\ell$ and

$$
A_m^{(\ell)}(t)=\frac{1-t^{\ell m}}{1-t^\ell}
=\sum_{j=0}^{m-1}t^{\ell j}.
$$

A direct substitution gives the exact identity

$$
R_N(t;v,tv,\ldots,t^{\ell-1}v,U)
=R_r(t,U)+\omega V_\ell(t,v,U),
$$

where

$$
V_\ell=
\sum_{m\ge1}\frac{h_m(t)}m A_m^{(\ell)}(t)
\left[
S_{-m}(t)+v^mT_{-m}+t^{-(\ell-1)m}v^{-m}T_m
\right].
$$

All apparent quotients here are finite geometric sums. Consequently

$$
\boxed{\displaystyle
\mathcal C_{\ell,t}e^{R_N}
=\frac{e^{R_r}}{1-t^\ell}+\mathcal A_{N,\ell}(t,U),}
$$

with an exact analytic remainder

$$
\mathcal A_{N,\ell}
=e^{R_r}\oint\frac{dv}{2\pi i v}
\frac{e^{\omega V_\ell}-1}{\omega}
+\mathcal B_{\ell,t}e^{R_N}.
$$

This is the desired contraction with arbitrary remaining rank $N-\ell$. It is a statement before the spectator integrations: the latter can still have their own scalar poles.

For $\ell=d$ and primitive $d$-th root $\zeta$, the value of this remainder is particularly explicit:

$$
\mathcal A_{N,d}(\zeta,U)
=e^{R_r(\zeta,U)}d\sum_{d\mid m}h_m(\zeta)
+\mathcal B_{d,\zeta}e^{R_N(\zeta,u,U)}.
$$

Indeed the center integral removes the two terms linear in $v^{\pm m}$, while $S_{-m}(\zeta)$ is $d$ if $d\mid m$ and zero otherwise. For $d=1$, $\mathcal B_{1,t}=0$. For $d>1$, the second term retains information from configurations away from the collapsed orbit; it cannot be reconstructed from the leading residue alone.

## Laurent coefficient and marked-cycle recurrence

For a primitive $d$-th root $\zeta$, use $x=1-t^d$ and the local branch $t=\zeta(1-x)^{1/d}$. Let $\mathsf M$ multiply each balanced Fourier monomial by $M(n)$, let $D_t=t\partial_t$, and put $\mathsf A=D_t+\mathsf M$. The exact local expression for a length-$d$ cycle is

$$
\mathcal C_{d,t}F(t)
=\frac1x\mathcal E_{d,\zeta}
\left[(1-x)^{\mathsf A/d}F\right]_{t=\zeta}.
$$

The generalized power is understood by its Taylor series. Thus

$$
\mathcal C_{d,t}F
=\frac{\mathcal E_{d,\zeta}F}{x}
-\frac1d\mathcal E_{d,\zeta}\mathsf A F
+\frac{x}{2d^2}\mathcal E_{d,\zeta}\mathsf A(\mathsf A-d)F
+O(x^2),
$$

with all expressions on the right evaluated at $t=\zeta$. A length-$ad$ cycle has the same numerator divided instead by $1-(1-x)^a$. These formulas give every Laurent coefficient with all spectators retained.

To sum cycles, define

$$
\mathcal K_r(t;G)
=\frac1{r!}\oint\prod_{i=1}^r\frac{du_i}{2\pi i u_i}
\det\!\left[\frac1{1-tu_i/u_j}\right]G(U).
$$

Decompose each permutation according to the cycle containing a specified label. There are $(N-1)!/(N-\ell)!$ ways to select and order that length-$\ell$ cycle. The exact recurrence is

$$
\boxed{\displaystyle
N J_N
=\sum_{\ell=1}^N(-1)^{\ell-1}
\left[
\frac{J_{N-\ell}}{1-t^\ell}
+\mathcal K_{N-\ell}(t;\mathcal A_{N,\ell})
\right].}
$$

Equivalently, the contribution with one distinguished length-$\ell$ cycle, counting a permutation once for each such cycle, is $(-1)^{\ell-1}/\ell$ times the bracket. At a primitive $d$-th root, the remainder in the length-$d$ bracket has pole order at most $\lfloor(N-d)/d\rfloor$. It therefore enters precisely the lower Laurent data that the leading-residue calculation omits.

## Polynomial after division by the scalar rank partition function

Introduce a formal rank variable $s$ and define

$$
\Xi(s,t)=\sum_{N\ge0}s^N J_N(t),
\qquad
\Xi_0(s,t)=\sum_{N\ge0}\frac{s^Nt^{b_N}}{(t;t)_N}
=\prod_{j\ge0}(1+st^j),
$$

where $(t;t)_N=\prod_{j=1}^N(1-t^j)$. Define $Q=\Xi/\Xi_0$ and write

$$
Q(s,t)=\sum_{N\ge0}s^N Q_N(t).
$$

### Polynomial theorem

For every fixed transverse exponent $\beta$, $Q_{N,\beta}(t)$ is an ordinary polynomial. For $H\ge1$,

$$
\boxed{\displaystyle
\deg_t Q_{N,\beta}\le (N+1)H-N.}
$$

At zero transverse grading, $Q=1$. The statement applies coefficientwise to the full four-variable index; it does not specialize the transverse charges.

### Connected-cycle proof

The determinant expansion expresses $\Xi$ as a gas of permutation cycles. A cycle of length $\ell$ has activity $(-1)^{\ell-1}s^\ell/\ell$ and functional $\mathcal C_{\ell,t}$. Split $R_N$ into terms internal to each cycle and pair terms between cycles. Expanding the pair factors as $e^{R_{ij}}=1+f_{ij}$ and taking the formal logarithm retains precisely connected graphs of cycles. This is an algebraic identity coefficientwise in $s$ and transverse grading; no thermodynamic convergence assumption is required.

Fix a primitive $d$-th root and put $x=1-t^d$. A cycle is resonant if its length is divisible by $d$. Split every resonant cycle into its singular orbit-evaluation part and its analytic $\mathcal B$ part. A singular cycle supplies at most one factor $x^{-1}$.

Every interaction edge touching a singular, orbit-evaluated resonant cycle is divisible by $x$. This follows from

$$
(1-t^m)S_m(t)=1-t^{\ell m},
$$

which is divisible by $1-t^d$ when $d\mid\ell$. The same holds for the negative Fourier mode. An analytic $\mathcal B$ operation on another cycle preserves that divisibility.

A connected graph containing $k$ singular vertices and at least one regular vertex has at least $k$ edges incident to singular vertices. Their factors cancel all $k$ possible poles. If every vertex is singular, at least $k-1$ edge factors cancel all but a possible simple pole. Only a tree can leave that pole.

For two orbit-evaluated resonant cycles of lengths $\ell_i$ and $\ell_j$, the linear edge coefficient at the root is

$$
\left.\frac{f_{ij}}x\right|_{t=\zeta}
=\frac{\ell_i\ell_j}{d}
\sum_{d\mid m}h_m(\zeta)
\left[(v_i/v_j)^m+(v_j/v_i)^m\right].
$$

Modes not divisible by $d$ enter only at order $x^2$. The displayed linear coefficient has no constant Fourier mode in either cycle center. A nontrivial tree has a leaf, and integrating over its center annihilates the possible residue. Internal cycle factors tend to one and do not change this conclusion. A single cycle therefore leaves exactly its vacuum pole and no interacting pole.

It follows that

$$
\log\Xi-\log\Xi_0
$$

is holomorphic at every scalar root, coefficientwise in rank and transverse charge. Exponentiating proves the same for $Q$.

At fixed rank and transverse charge, the exact cycle formula is rational in $t$, with possible finite poles only at scalar roots. Its numerator before cycle denominators has degree at most $2H+(N-1)H$, and the product of cycle denominators has degree $N$. Hence

$$
J_{N,\beta}(t)=O\!\left(t^{(N+1)H-N}\right)
\quad\text{at infinity}.
$$

The original index and $J_N$ are analytic at zero. Moreover

$$
[s^k]\Xi_0^{-1}=\frac{(-1)^k}{(t;t)_k},
\qquad
Q_{N,\beta}
=\sum_{j=0}^N
\frac{(-1)^{N-j}J_{j,\beta}}{(t;t)_{N-j}}.
$$

All finite poles have now been removed, so the rational function is a polynomial. For $H\ge1$, the largest possible degree at infinity among the terms in the last sum occurs at $j=N$, giving the asserted bound.

### Exact rank convolution

Inverting the definition of $Q$ gives

$$
\boxed{\displaystyle
\mathcal I_{U(N)}(t)
=\sum_{r=0}^N
\frac{t^{-r(2N-r-1)/2}Q_r(t)}{(t;t)_{N-r}}.}
$$

This reorganizes all scalar-root Laurent data into polynomial interaction coefficients and pure-scalar denominators of varying remaining rank. It is exact coefficientwise in transverse charge. Individual terms can have negative scalar powers; those powers cancel in the sum. Therefore the summands are not separate positive state sectors and cannot be used individually as microcanonical lower bounds.

As a small exact check, at transverse monomial $z$ one has

$$
[z]\mathcal I_{U(N)}=\frac1{(t;t)_{N-1}},\qquad N\ge1.
$$

Indeed the degree-one nonscalar insertion is $(1-t)z\,p_1p_{-1}$, and the one-adjoint covariant numerator is $1+t+\cdots+t^{N-1}$. Consequently

$$
[z]Q(s,t)=\frac{s}{1+s},
\qquad [z]Q_N(t)=(-1)^{N-1}.
$$

Even this elementary sector has contributions at every rank in $Q$ with alternating signs.

### Obstruction to a uniform degree improvement

The half-index edge discussed in [scalar-degree.md](scalar-degree.md) rules out a general bound of the form $O(N^2)+O(H)$ for these polynomials. Set $z=w=0$. The exact $U(N)$ formula is

$$
\mathcal I_{U(N)}(t,0,0,p)
=\frac{(p;p)_\infty}{(t;t)_N(t^Np;p)_\infty}.
$$

For $d\ge1$, the coefficient of $p^d$ in $(p;p)_\infty/(t^Np;p)_\infty$ is monic of degree $Nd$: the unique highest-degree contribution takes $d$ copies of the denominator mode $t^Np$ and the constant numerator term. Thus $[p^d]J_j$ has degree at infinity $j(d-1)$ and leading coefficient $(-1)^j$ for $j\ge1$.

In the exact formula for $Q_N$, the term with rank $j$ consequently has degree at infinity

$$
j(d-1)-\frac{(N-j)(N-j+1)}2.
$$

The increment from $j$ to $j+1$ is $d+N-j-1>0$. Hence the $j=N$ term is the unique highest-degree term and cannot cancel. Polynomiality then gives

$$
\boxed{\displaystyle
\deg_t[p^d]Q_N=N(d-1),
\qquad
[t^{N(d-1)}p^d]Q_N=(-1)^N.}
$$

Taking $d\asymp N^2$ produces actual degree $\Theta(N^3)$. The edge has zero entropy rate, so this is an obstruction to total-degree sharpening, not an entropy counterexample. Useful estimates must control the coefficient mass and phases in the scalar-degree range relevant to the target window while allowing a much longer polynomial tail.

The obstruction also holds at balanced transverse charge $\beta=(b,b,d)$, where $b\ge0$, $d\ge-b$, and $K=2b+d>0$. In fact,

$$
\boxed{\displaystyle
\deg_t Q_{N,(b,b,d)}=N(K-1)+b,
\qquad
[t^{N(K-1)+b}]Q_{N,(b,b,d)}=(-1)^N,
\qquad N\ge1.}
$$

Here is a direct $U(j)$ argument. The residual-letter and harmonic-degree bounds in [scalar-degree.md](scalar-degree.md) apply to $\mathfrak{gl}_j$ as well as $\mathfrak{sl}_j$: a configuration of $m$ residual letters has $m\le K$, intrinsic scalar degree at most $m+b$, and harmonic degree at most $(j-1)m$. Thus the normalized numerator $P_j^U=(t;t)_j\mathcal I_{U(j)}$ has degree at most $jK+b$ at this charge. Saturation forces $m=K$, maximal intrinsic degree, and the unique occupation consisting of $b+d$ bosonic $tp$ letters and $b$ bosonic $tq$ letters. For $j\ge2$ their representation

$$
\operatorname{Sym}^{b+d}\mathfrak{gl}_j
\otimes\operatorname{Sym}^{b}\mathfrak{gl}_j
$$

contains the highest weight $K\theta$ once, with every other highest weight strictly lower. Its harmonic numerator is monic of degree $K(j-1)$; the central zero weight of $\mathfrak{gl}_j$ introduces no higher harmonic degree. Hence $[\beta]P_j^U$ is monic of exact degree $jK+b$. At $j=1$ the same unique letter occupation has harmonic degree zero, proving the same formula directly.

It follows that $[\beta]J_j$ has degree at infinity $j(K-1)+b$ and leading coefficient $(-1)^j$. For $1\le j<N$, its contribution to $Q_N$ lies below the rank-$N$ term by

$$
(N-j)(K-1)+\frac{(N-j)(N-j+1)}2>0.
$$

The $j=0$ coefficient vanishes because $K>0$. Thus the rank-$N$ term uniquely determines the degree and sign displayed above. The excluded case $K=0$ forces $b=d=0$ and is the vacuum: $Q_{0,0}=1$ and $Q_{N,0}=0$ for $N\ge1$.

In particular, the benchmark itself has

$$
\deg_t Q_{N,(3N^2,3N^2,0)}=6N^3+3N^2-N,
\qquad
[t^{6N^3+3N^2-N}]Q_{N,(3N^2,3N^2,0)}=(-1)^N.
$$

## Uniform estimate and target scale

For a balanced Fourier vector put $P=\frac12\sum_i|n_i|$. The minimal geometric indices satisfy $0\le k_i\le P$ and at least one is zero. Thus

$$
A(n)\le P,\qquad 0\le M(n)\le(\ell-1)P.
$$

The second bound is attained by $n=(H,-H,0,\ldots,0)$. At fixed transverse grading $H$, it gives $M\le(\ell-1)H$. If $F$ has Fourier coefficient norm $\|F\|_{\mathrm F}$ and no intrinsic $t$ dependence, then on $|\log|t||\le\rho$,

$$
\left\|D_t^k\big[(1-t^\ell)\mathcal C_{\ell,t}F\big]\right\|
\le[(\ell-1)H]^k e^{\rho(\ell-1)H}\|F\|_{\mathrm F},
$$

$$
\|D_t^k\mathcal B_{\ell,t}F\|
\le H[(\ell-1)H]^k e^{\rho(\ell-1)H}\|F\|_{\mathrm F}.
$$

Including the index's intrinsic $t$ degree replaces $(\ell-1)H$ by $(\ell+1)H$ in a conservative bound. Thus an arbitrary fixed number of Laurent jets is not uniform on a fixed scalar neighborhood when $H$ grows. A sufficient small parameter for a length-$d$ cycle is $dH|t-\zeta|$, equivalently $H|1-t^d|$ near its root. Resumming the full operator avoids this Taylor truncation problem.

There is also a uniform exponential bound on the polynomial coefficients. Define

$$
G(r)=\frac{8r+4r^2}{(1-r)^2},
\qquad
\mathcal G(r)=\sum_{m\ge1}\frac{G(r^m)}m,
\qquad 0<r<1.
$$

This is an absolute-coefficient majorant for the nonscalar letter after assigning transverse weight $r$ to $z,w,p,q$ and scalar coefficient weight one. The Fourier and scalar coefficient norm of the transverse degree-$H$ part of $e^{R_j}$ is at most

$$
r^{-H}\exp[j^2\mathcal G(r)].
$$

Let $D=(N+1)H-N$ and choose $\delta=((N+1)H+1)^{-1}$, $R=1+\delta$. On $|t|=R$, every cycle denominator obeys $|1-t^\ell|\ge\ell\delta$. The exact cycle formula, followed by the formula for $Q_N$, therefore gives

$$
\sup_{|t|=R}|Q_{N,\beta}(t)|
\le e\,r^{-H}e^{N^2\mathcal G(r)}
R^{(N+1)H}\delta^{-N}.
$$

For the polynomial coefficient norm $\|Q_{N,\beta}\|_1$, Cauchy's estimate yields

$$
\log\|Q_{N,\beta}\|_1
\le N^2\mathcal G(r)-H\log r
+N\log((N+1)H+1)+\log(D+1)+O(1),
$$

whenever the polynomial is nonzero. In particular, for $H/N^2\to\eta<\infty$,

$$
\limsup_{N\to\infty}\frac1{N^2}\log\|Q_{N,\beta}\|_1
\le\inf_{0<r<1}\big[\mathcal G(r)-\eta\log r\big].
$$

This is a finite, uniform upper bound, not the geometric entropy function. It contains no lower bound or cancellation control.

At $\alpha=(5,3,3,0)$, the transverse grading is $H\sim6N^2$. At the exact balanced lattice charges the polynomial degree is $6N^3+3N^2-N$, while the scalar charge being extracted is only $5N^2$. The rank convolution shifts scalar degree by up to $N^2/2+O(N)$ and has signed summands. Thus the exact cycle resummation isolates the unresolved information in the polynomial coefficients $Q_{r,\beta}$, but it does not make their degree distribution or signs uniform enough to prove the plateau. The balanced-charge result rules out an $O(N^2)+O(H)$ total-degree improvement even in this target sector. A useful next step is instead a direct large-deviation estimate for the coefficient mass in the scalar-degree range sampled by the target window, together with phase control of the rank convolution.

The formal plateau potentials derived separately in [plateau-potential.md](plateau-potential.md) give, at this benchmark,

$$
t=e^{-2\pi i/5},\qquad
z=w=r e^{-3\pi i/5},\qquad
p=q=r e^{\pi i/5},\qquad
r=e^{-\pi/\sqrt{15}}.
$$

These lie in the transverse analytic chamber and place the scalar phase at a primitive fifth root. Thus the length-five contraction is directly aligned with that formal saddle. Its exact main term retains rank $N-5$, and its factor $(1-t^5)^{-1}$ permits scalar charges differing by arbitrarily large multiples of five. The leading pole of the complete rank-$N$ index instead retains only rank $N\bmod5$. The distinction identifies the lower Laurent data, or equivalently the polynomial rank coefficients, as necessary for this proposed dressing mechanism. Neither contribution can be promoted to a signed coefficient lower bound without controlling its cancellation against the remaining terms.
