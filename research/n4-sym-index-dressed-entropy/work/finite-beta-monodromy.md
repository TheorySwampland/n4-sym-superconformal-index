# Fifth-root transport and a finite residue contour

Date: 2026-10-18. The benchmark's fifth-orbit identity has trivial total multiplier, but no finite mixed radial shift closes an individual pair kernel. There is nevertheless an exact one-period conditional residue formula at a balanced inward regulator. Its finite physical pole set contains both a simple scalar pole and a doubled-flavor pole for each spectator. A resolvent converts that formula into a finite conditional Bethe sum. These identities retain the signed remaining integral; they do not establish the benchmark pressure or a uniform scalar-boundary limit. They supplement, rather than replace, the general ladder identities in [wall-residue.md](wall-residue.md).

## Benchmark transport

Use

$$
\zeta=e^{2\pi i/5},\qquad
p=e^{-\pi/\sqrt{15}}e^{-\pi i/5},
\qquad \Gamma(x)=\Gamma_e(x;p,p),\quad\theta(x)=\theta(x;p).
$$

The full unordered-pair kernel is

$$
W(U)=\frac{\Gamma(\zeta U^{\pm1})
\Gamma(\zeta^2pU^{\pm1})^2}{\Gamma(U^{\pm1})}.
\tag{1}
$$

The exact elliptic functional equations give

$$
W(pU)=R(U)W(U),\qquad
R(U)=\frac{\theta(\zeta U)\theta(\zeta^2U)^2}
{\theta(\zeta^4U)\theta(\zeta^3U)^2},
\qquad R(pU)=R(U).
\tag{2}
$$

All affine modular factors are retained in (2). The original kernel, rather than a periodic truncation of its source, is being shifted.

Gamma multiplication and reflection prove the exact identities

$$
\prod_{a=0}^4W(\zeta^aU)=1,
\qquad
\prod_{a=0}^4R(\zeta^aU)=1.
\tag{3}
$$

There is no constant phase: $\prod_a\Gamma(\zeta^ax;p,p)=\Gamma(x^5;p^5,p^5)$, the scalar/vector products cancel by reindexing, and the remaining product is $[\Gamma(PU^5;P,P)\Gamma(P/U^5;P,P)]^2=1$ with $P=p^5$.

There is no stronger multiplicative relation between the five radial multipliers. On $E=\mathbb C^*/p^{\mathbb Z}$, the divisor of $R$ at $U=\zeta^k$ has coefficient vector

$$
c=(0,-1,-2,2,1),\qquad
C(z)=-z-2z^2+2z^3+z^4
=z(z-1)(z^2+3z+1).
\tag{4}
$$

The polynomial $C$ vanishes at no nontrivial fifth root of unity. Its circulant therefore has rank four and kernel spanned by the constant vector. For integer exponents,

$$
\prod_{a=0}^4R(\zeta^aU)^{m_a}\text{ is constant}
\quad\Longleftrightarrow\quad
m_0=\cdots=m_4.
\tag{5}
$$

The forward implication follows from the zero divisor of a constant; the converse follows from (3). A genuine coordinate shift $U\mapsto p^n\zeta^bU$, iterated five times, has multiplier $R(U)^{5n}$. It is nonconstant for $n\ne0$. Thus the determinant-one orbit relation does not supply finite-order radial transport. Multiplying all five orbit states and summing them are different operations.

## Balanced one-period contour

Put $h_\omega=1/(2\sqrt{15})$ and choose

$$
0<\varepsilon<h_\omega/2,\qquad
a=\zeta e^{-2\pi\varepsilon},\qquad
b=\zeta^2p e^{\pi\varepsilon},\qquad ab^2=p^2.
\tag{6}
$$

Equivalently, $\Delta_1=1/5+i\varepsilon$ and $\Delta_{2,3}=2/5+\omega-i\varepsilon/2$. Holding the other two potentials fixed while moving $\Delta_1$ would lose the balancing identity needed below.

Define

$$
W_\varepsilon(U)
=\frac{\Gamma(aU^{\pm1})\Gamma(bU^{\pm1})^2}
{\Gamma(U^{\pm1})},\qquad
R_\varepsilon(U)
=-U\frac{\theta(aU)\theta(bU)^2}
{\theta(a/U)\theta(b/U)^2}.
\tag{7}
$$

Then $W_\varepsilon(pU)=R_\varepsilon(U)W_\varepsilon(U)$ and $R_\varepsilon(pU)=R_\varepsilon(U)$. Fix $M$ generic spectator variables $v_j$ on the unit circle and set

$$
f(y)=\prod_{j=1}^M W_\varepsilon(y/v_j),
\qquad
Q(y)=\prod_{j=1}^M R_\varepsilon(y/v_j).
\tag{8}
$$

Thus $f(py)=Q(y)f(y)$ and $Q(py)=Q(y)$.

Choose an outer radius $R_0$ with $1<R_0<e^{\pi\varepsilon}$. Moving the original $y$ contour from radius one to $R_0$ crosses no pole of $f$. In the finite annulus

$$
\mathcal A=\{\,|p|R_0<|y|<R_0\,\},
\tag{9}
$$

the physical poles of $f$ are exactly

$$
y=av_j\quad\text{of order one},\qquad
y=bv_j\quad\text{of order two},\qquad j=1,\ldots,M.
\tag{10}
$$

Indeed the inward chiral families are $av_jp^k$ and $bv_jp^k$, of orders $k+1$ and $2(k+1)$; all $k\ge1$ lie below the inner boundary. The reciprocal families lie above the outer boundary. The vector contributes zeros, not poles. The range (6) keeps the two pole radii distinct and separates them from the zero radii $|p/a|$ and $|p/b|$ of $Q$.

With normalized contour integrals, the actual finite annulus gives

$$
\boxed{
\oint_{|y|=R_0}(1-Q(y))f(y)\frac{dy}{2\pi i y}
=\sum_{j=1}^M\left[
\operatorname{Res}_{y=av_j}f(y)\frac{dy}{y}
+\operatorname{Res}_{y=bv_j}f(y)\frac{dy}{y}\right].
}
\tag{11}
$$

The inner contour is $p$ times the outer contour, including its harmless angular rotation. Substituting $y=pz$ gives its integrand $Q(z)f(z)$. Formula (11) is finite and uses no continuation of an infinite ladder parameter.

## Explicit physical residue

Write $K=(p;p)_\infty$. At the simple scalar pole,

$$
\operatorname{Res}_{y=av_e}f(y)\frac{dy}{y}
=r_a\prod_{j\ne e}W_\varepsilon(av_e/v_j),
\quad
r_a=\frac{\Gamma(a^2)\Gamma(b/a)^2}
{K^2\Gamma(a^{-1})\Gamma(a)\Gamma(b)^2}.
\tag{12}
$$

For the doubled-flavor pole, define the convergent scalar

$$
c_p=\frac12-2\sum_{m\ge1}\frac{p^m}{(1-p^m)^2}.
\tag{13}
$$

The local expansion is $\Gamma(e^{-q})=K^{-2}(q^{-1}+c_p+O(q))$. Put

$$
H_e(q)=
\frac{\Gamma(ab e^q)\Gamma((a/b)e^{-q})\Gamma(b^2e^q)^2}
{\Gamma(be^q)\Gamma(b^{-1}e^{-q})}
\prod_{j\ne e}W_\varepsilon(be^qv_e/v_j).
$$

Then the exact double residue is

$$
\boxed{
\operatorname{Res}_{y=bv_e}f(y)\frac{dy}{y}
=K^{-4}\bigl[H_e'(0)+2c_pH_e(0)\bigr].
}
\tag{14}
$$

It is not generically zero. Formula (14) retains the derivative of every interaction with the remaining particles.

To obtain a rank-$N$ identity, take $M=N-1$, multiply (11) by the untouched spectator density $\prod_{i<j}W_\varepsilon(v_i/v_j)$, integrate its actual contours, and retain the original $1/N!$ and fugacity-only normalization. The right side is then a finite sum of signed lower-rank integrals with a marked fused coordinate and, for (14), one derivative. For example the scalar residue pairs the original $W_\varepsilon(v_e/v_j)$ with $W_\varepsilon(av_e/v_j)$, exactly the fusion kernel of wall-residue.md after its variable rescaling. No absolute value is taken inside these remaining integrals.

This can be applied to the full $SU(N)$ index without treating one trace-constrained eigenvalue as independent. A common-translation-invariant difference density has the same normalized torus integral on $U(N)$ and $SU(N)$, when its original $SU(N)$ scalar prefactor is retained. In the $U(N)$ integral set $w_i=z_i/z_N$ and integrate the common center, which gives one. On the $SU(N)$ torus the same quotient map is $w_i=z_i\prod_{j<N}z_j$; its integer matrix is $I+\mathbf1\mathbf1^T$, of determinant $N$. Its $N$-fold covering cancels that Jacobian. The resulting quotient integral has one spectator fixed to one and exactly the conditional kernel (8). This argument concerns the full torus: a restricted clump domain becomes a coupled quotient region and can introduce endpoint connectors again.

Coincident spectators require grouped residues or slightly separated spectator radii. One may first choose those radii in the original pole-free tube, prove (11), and then take their common-contour limit for the complete sum. Individual derivative terms can develop poles in that limit; the equality does not authorize their separate absolute integration.

## Finite conditional Bethe sum

There is also a closed one-coordinate residue formula. Consider

$$
G(y)=\frac{f(y)}{1-Q(y)}.
$$

At each generic pole in (10), $Q$ has precisely the same pole order as $f$, so $G$ is holomorphic there. The range (6) excludes pole-zero cancellations of $Q$ on ordinary generic spectator tori. The only poles of $G$ in the annulus are therefore the zeros of $1-Q$.

The elliptic function $Q$ has degree $3M$ on $E$ and hence $3M$ solutions of $Q=1$, counted with multiplicity. Choose $R_0$ to avoid their boundary radii. Since $G(py)=Q(y)f(y)/(1-Q(y))$, subtraction of the two boundary integrals gives the original $f$ integral. For simple roots,

$$
\boxed{
\oint_{|y|=1}f(y)\frac{dy}{2\pi iy}
=-\sum_{\substack{Q(q_\nu)=1\\q_\nu\in\mathcal A}}
\frac{f(q_\nu)}{q_\nu Q'(q_\nu)}.
}
\tag{15}
$$

Multiple roots use the corresponding finite higher residue. A root representative can be multiplied by $p$ without changing its summand: at $Q(q)=1$, both $f(pq)=f(q)$ and $pqQ'(pq)=qQ'(q)$ hold. Thus changes of the fundamental annulus do not select a different contribution. The slight outer displacement is nevertheless useful: for one spectator, the universal root $q=-v_1$ lies on the original unit circle.

The fifth-root identity does not cancel these Bethe poles upon orbit averaging. For one spectator, $R(-1)=R(\sqrt p)=R(-\sqrt p)=1$, and degree three makes these the three generic simple roots. Their nontrivial fifth rotations are not the same two-torsion points. Consequently an orbit-summed resolvent has an isolated nonzero residue at a generic such root, rather than five terms that automatically cancel it. For several spectators the product constraint $\prod_aQ(\zeta^ay)=1$ likewise does not require every factor to equal one when a single factor does.

Equation (15) is a finite exact conditional formulation. It leaves a signed integral over the spectator variables with moving Bethe roots and their Jacobians. Colliding roots must be grouped before taking limits; intersecting spectator divisors require a joint contour prescription. As $\varepsilon\downarrow0$, the scalar and doubled-flavor poles approach opposite annulus boundaries and complete root-orbit configurations can pinch the full multidimensional contour. Neither (11) nor (15) supplies a uniform bound on those grouped residues or prevents cancellation of their remaining integrals. That estimate, rather than the finite one-period identity, is the unresolved step at the benchmark.
