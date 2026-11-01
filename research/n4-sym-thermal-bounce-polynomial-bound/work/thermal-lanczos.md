# Thermal Lanczos bound and complex-time continuation

This route asks whether the microscopic cubic probe, its nested Hamiltonian commutators, or a rank-uniform Lanczos growth estimate can settle [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). It gives an exact thermal moment inequality and identifies the unavoidable analytic-vector radius. It also constructs a positive spectral family whose **entire Lanczos chain** is exponentially close to a fixed linear-growth chain while the selected continued value is exponentially large. This is a limitation of such bounds, not a counterexample in SYM.

## Midpoint moment problem

Use dimensionless Lorentzian time $u$ and the vacuum-normalized dimensionless field $\mathcal O_N=\beta^3O_N$:

\[
C_N(u)=\beta^6G_N\!\left(\beta(\tfrac12+iu)\right).
\]

At a finite-volume regulator, put $\rho=e^{-\beta\mathcal H}/Z$ and use the Wightman inner product

\[
(A|B)_\beta=\operatorname{Tr}(\rho^{1/2}A^\dagger\rho^{1/2}B),
\qquad \mathcal L A=[\beta\mathcal H,A].
\]

The Liouvillian is self-adjoint in this inner product, and

\[
C_N(u)=(\mathcal O_N|e^{iu\mathcal L}\mathcal O_N)_\beta
=\int_{\mathbb R}e^{iu\omega}\,d\mu_N(\omega),
\]

where $\mu_N$ is an even positive measure. The frequency $\omega$ is a dimensionless energy difference. These conventions agree, up to an index shift and overall normalization, with [Dymarsky and Smolkin, arXiv:2104.09514v1](https://arxiv.org/html/2104.09514v1), equations (3)–(14). No linear Lanczos asymptotic for the interacting SYM sequence is assumed here.

The moments are exact nested-commutator norms:

\[
m_{2n,N}=\int\omega^{2n}\,d\mu_N(\omega)
=\|\mathcal L^n\mathcal O_N\|_\beta^2.
\]

For every $0<a<1/2$, positivity and $\cosh(a\omega)\geq(a\omega)^{2n}/(2n)!$ imply

\[
\boxed{m_{2n,N}\leq(2n)!\,a^{-2n}C_N(ia).}
\tag{1}
\]

This is a first useful commutator inequality. A polynomial bound on the separated physical value $C_N(ia)$ would make its prefactor polynomial uniformly in rank. Such a bound is not supplied by positivity itself. More importantly, even granting it would leave the following continuation problem.

## Exact radius for the actual probe

The physical strip becomes $|\operatorname{Im}u|<1/2$. The normalized vacuum OPE and KMS image have sixth-order leading singularities at $u=\pm i/2$. Consequently the centered Taylor series for $C_N(u)$ has radius **exactly $1/2$** at every finite rank: the disk lies in the physical strip, and a fixed short-distance singularity occurs on its boundary.

The prescribed endpoint maps to

\[
u_*=-i(z_b-\tfrac12)=\tfrac12+i,
\]

which lies beyond that disk and strip. The path in the problem continues around the short-distance singularity; it does not remove it from the thermal moment problem.

The associated Hilbert–Schmidt vector is $v_N=\rho^{1/4}\mathcal O_N\rho^{1/4}$. Its positive exponential norm is

\[
\|e^{s\mathcal L}v_N\|_2^2
=\int e^{2s\omega}\,d\mu_N(\omega)
=C_N(-2is)
=\beta^6G_N\!\left(\beta(\tfrac12+2s)\right).
\]

The real exponential-vector domain is therefore $|s|<1/4$. It cannot extend through either endpoint as a finite positive norm because the short-distance divergence is fixed. This distinguishes a scalar correlator's analytic continuation from evolution of the original vector in its positive Hilbert norm.

Multiplying by $z^6$ in $H_N$ removes the leading vacuum pole from that scalar expression. It does not create an improved positive-norm analytic vector. Subtractions or analytic continuation of a divergent positive spectral integral need separate control; they are not consequences of (1).

## What the microscopic polynomial degree gives

The canonical scalar potential contains $g_{\rm YM}^2\operatorname{tr}[X^I,X^J]^2$, along with gauge and Yukawa interactions. A primary source displaying this starting Lagrangian on $\mathbb R\times S^3$ is [Harmark and Wintergerst, arXiv:1912.05554v2, equation (3)](https://arxiv.org/html/1912.05554v2). Its subsequent near-BPS limit concerns a different ensemble and is not used here.

In a regulated canonical calculation, writing the holomorphic cubic without its normalization for brevity,

\[
D_t\operatorname{tr}Z^3=3\operatorname{tr}(Z^2D_tZ).
\]

The second derivative contains kinetic and gradient terms and, in the usual scalar equation-of-motion convention,

\[
-3g_{\rm YM}^2\sum_I\operatorname{tr}\bigl(Z^2[X^I,[X^I,Z]]\bigr).
\]

The trace identity

\[
\operatorname{tr}\bigl(Z^2[X,[X,Z]]\bigr)
=-2\operatorname{tr}\bigl(Z[X,Z]^2\bigr)
\]

shows a genuine quintic word. Gauge, curvature, fermion, contact, and renormalization terms must accompany the complete operator identity. The cubic degree therefore does not close a finite polynomial commutator chain. The full derivative remains a descendant of the protected primary; this statement does not deny its protected conformal representation. It says that a bound on individual canonical field words does not inherit a finite-degree truncation.

There is also a concrete rank-counting problem with a triangle estimate. Canonical vacuum normalization gives $\nu_N=O(N^{-3/2})$. At a fixed regulator or smearing scale, the free planar Gram norm of the quintic single-trace word is $O(N^{5/2})$, with a nonzero leading contribution. Its isolated contribution to such a norm estimate is therefore of order

\[
g_{\rm YM}^2\nu_NN^{5/2}=O(g_{\rm YM}^2N)=O(\sqrt N).
\]

This is not a lower bound on the exact renormalized commutator norm: the complete protected combination can have cancellations. It explains why small $g_{\rm YM}^2$ alone supplies no rank-uniform estimate on the nested chain.

## Finite-rank polynomial nonclosure

The nonclosure can be established at every order in the canonical principal symbol, even at fixed rank. This excludes a finite linear system of polynomial operators with numerical coefficients obtained merely by applying finite-rank trace identities. It does not exclude nonlinear differential equations, a nonpolynomial invariant space, or a new dynamical estimate of the full hierarchy.

Embed the following three matrices into the upper $3\times3$ block of $\mathrm{SU}(N)$, for any $N\geq3$:

\[
S=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad T=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},
\qquad E=\frac{e_{12}+e_{21}}{\sqrt2}.
\]

They obey $\operatorname{tr}S^2=\operatorname{tr}T^2=\operatorname{tr}E^2=1$, $[S,T]=[S,E]=0$, and $-\operatorname{tr}[T,E]^2=2$. Consider homogeneous classical scalar configurations

\[
X^1=uS+xT,\qquad X^3=yE,
\]

with the other scalars, spatial gauge fields, and fermions set to zero. Momenta in the same matrix directions satisfy Gauss's law. The scalar equations preserve this slice, because both relevant double commutators return to the displayed matrix directions. The full sphere action and curvature mass are given in [Kim–Klose–Plefka, hep-th/0306054v2, equation (4)](https://arxiv.org/pdf/hep-th/0306054). After canonical zero-mode normalization, its Hamiltonian on this slice has the form

\[
h=\frac12(p_u^2+p_x^2+p_y^2)
+\frac{\omega_0^2}{2}(u^2+x^2+y^2)
+\frac{\eta}{2}x^2y^2,
\qquad \omega_0=R^{-1},\quad\eta>0.
\]

Here $\eta$ includes the coupling and zero-mode volume convention. The argument uses only its strict positivity at each finite $N$ and $R$. The exact probe has a nonzero canonical principal symbol proportional to

\[
Q=C_N(3ux^2-u^3),\qquad C_N\ne0,
\]

since $\operatorname{tr}(uS+xT)^3=(3ux^2-u^3)/\sqrt6$. No claim is made that this classical slice is a quantum thermal subsector or that its Gibbs state computes the SYM correlator; it only tests a proposed polynomial operator identity.

Let $D=\{\,\cdot\,,h\}$ denote Lorentzian Hamiltonian differentiation. For every $k\geq1$, the coefficient of $ux^2y^{2k}$ in $D^{2k}Q$ after setting the initial momenta to zero is

\[
\boxed{
3C_N(-1)^k2^{2k-1}\eta^k\ne0.
}
\tag{1a}
\]

To obtain this coefficient, omit the curvature term, which has lower polynomial weight, and expand the classical trajectory at small initial $x$. At vanishing initial momenta,

\[
u(t)=u,\qquad y(t)=y+O(x^2),\qquad
x(t)=x\cos(\sqrt\eta\,yt)+O(x^3).
\]

Thus the term quadratic in the initial $x$ is $3C_Nux^2\cos^2(\sqrt\eta\,yt)$, and differentiating $\cos^2a t=(1+\cos2at)/2$ proves (1a). Feedback into $y(t)$ contributes higher powers of the initial $x$ and cannot change this coefficient. For $\eta=2g^2$, the corresponding coefficients for $D^{2k}(ux^2)$ at $k=1,2,3,4$ are $-4g^2,32g^4,-256g^6,2048g^8$; direct symbolic differentiation gives the same values.

Assign weight one to $u,x,y$ and weight two to their momenta. The quartic and kinetic parts of $h$ have weight four, and their Poisson action raises weight by one. Equation (1a) therefore supplies a nonzero component of weight $3+2k$ in every $D^{2k}Q$. Lower iterates have smaller maximal weight, so these principal symbols are linearly independent. Canonical quantum ordering corrections have lower weight; the leading bosonic symbol is also unaffected by setting the fermionic and spatial fields to their invariant zero configuration. Consequently the canonical polynomial commutator hierarchy has no finite linear closure containing this probe at nonzero coupling.

Cayley–Hamilton identities can rewrite the displayed powers using multitraces, for example through powers of $\operatorname{tr}[(X^3)^2]$, but do not bound those powers. This all-order obstruction strengthens the second-commutator observation above. It supplies no estimate of the thermal expectations of these operators and no bound on the selected continuation.

## Local operator-growth theorem and continuum limit

A direct bounded-lattice estimate makes the missing assumptions explicit. Let $H=\sum_Xh_X$, with $\|h_X\|\leq J$, at most $q>1$ sites in each term, and at most $\zeta$ incident terms per site. If $A$ initially has support on $s$ sites, a nonzero commutator sequence can enlarge its support by at most $q-1$ sites at each step. Counting incident terms and using $\|[B,A]\|\leq2\|B\|\|A\|$ gives

\[
\|\operatorname{ad}_H^nA\|
\leq\|A\|(2J\zeta)^n
\prod_{j=0}^{n-1}[s+j(q-1)].
\]

Summing the Taylor series gives

\[
\|e^{\tau H}Ae^{-\tau H}\|
\leq\|A\|\,[1-2J\zeta(q-1)|\tau|]^{-s/(q-1)}
\]

inside the displayed radius. More refined results are available, but their hypotheses matter: [Avdoshkin and Dymarsky, arXiv:1911.09672v2](https://arxiv.org/html/1911.09672v2), treat local lattice interactions; the entire-time Araki conclusion and its extensions in [Pérez-García and Pérez-Hernández, arXiv:2004.10516v1](https://arxiv.org/html/2004.10516v1), concern bounded one-dimensional spin systems.

The SYM bosonic local terms and the local cubic field are unbounded. An occupation cutoff makes the lattice argument finite, but for lattice spacing $a$ the free Hamiltonian already has terms of order $a^{-1}$ in physical units. With a fixed occupation cutoff, the guaranteed radius from this argument is of order $a$ and disappears in the continuum limit. Color and occupation dependence can make it smaller. No estimate surviving the stated continuum/flat limit and extending to the selected sheet follows from this bound.

## An entire Lanczos-chain obstruction

The limitation is stronger than lack of a proof of linear Lanczos growth. The following construction has exponentially accurate **uniform control of all Lanczos coefficients** and nevertheless has superpolynomial endpoint growth.

Set $\beta=1$ and use the vacuum-normalized reference

\[
g_0(z)=\frac{\pi^6}{\sin^6\pi z},
\qquad C_0(u)=g_0(\tfrac12+iu)=\frac{\pi^6}{\cosh^6\pi u}.
\]

Its even spectral density is

\[
\frac{d\mu_0}{d\omega}
=\frac{\omega(\omega^2+4\pi^2)(\omega^2+16\pi^2)}
{240\sinh(\omega/2)}.
\tag{2}
\]

The expression at $\omega=0$ is defined by continuity. Its Fourier transform gives $C_0$, and the associated orthonormal Jacobi recurrence has off-diagonal coefficients

\[
b_{n,0}=\pi\sqrt{n(n+5)},\qquad n\geq1,
\tag{3}
\]

with zero diagonal. This is the dimension-three instance of the exact $\cosh^{-2\Delta}$ chain in the cited Krylov CFT source. The reference also equals the free cubic plasma time dependence in [sym-control.md](sym-control.md); no interacting coupling independence is implied.

Choose $\Omega_N=N^2$, $\varepsilon_N=e^{-a\Omega_N}$ with $0<a<1/2$, and define

\[
d\mu_N(\omega)
=\left[1+\varepsilon_N\mathbf1_{\{\Omega_N\leq|\omega|\leq\Omega_N+1\}}\right]d\mu_0(\omega).
\tag{4}
\]

Thus $\mu_0\leq\mu_N\leq(1+\varepsilon_N)\mu_0$ as positive measures. In particular, **every** even moment obeys

\[
m_{2n,0}\leq m_{2n,N}\leq(1+\varepsilon_N)m_{2n,0}
\qquad(n\geq0).
\tag{5}
\]

To control the entire Lanczos chain, let $h_n(\mu)$ be the squared norm of the monic orthogonal polynomial of degree $n$. It is the minimum of $\int|p|^2d\mu$ over monic degree-$n$ polynomials. Measure comparison gives

\[
h_n(\mu_0)\leq h_n(\mu_N)\leq(1+\varepsilon_N)h_n(\mu_0).
\]

The recurrence identity $b_n^2=h_n/h_{n-1}$, in [DLMF §18.2(iv)](https://dlmf.nist.gov/18.2#iv), now proves

\[
\boxed{
(1+\varepsilon_N)^{-1/2}
\leq\frac{b_{n,N}}{b_{n,0}}
\leq(1+\varepsilon_N)^{1/2}
\quad\text{for every }n\geq1.
}
\tag{6}
\]

Evenness keeps the diagonal coefficients exactly zero. Normalizing the starting Krylov vector by $C_N(0)$ does not change these recurrence coefficients; the correlator itself is **not** thermally renormalized in the construction.

For positive frequency define

\[
q_0(\omega)=e^{\omega/2}\frac{d\mu_0}{d\omega}
=\frac{\omega(\omega^2+4\pi^2)(\omega^2+16\pi^2)}
{120(1-e^{-\omega})}.
\]

The corresponding physical germ is

\[
g_N(z)=g_0(z)+\varepsilon_N\int_{\Omega_N}^{\Omega_N+1}
q_0(\omega)\,[e^{-\omega z}+e^{-\omega(1-z)}]\,d\omega.
\tag{7}
\]

The perturbation is entire in $z$. It preserves spectral positivity, KMS reflection, and $z^6g_N(z)\to1$ at short distance. The normalized function $z^6g_N(z)$ has a convergent power expansion for $|z|<1$, separately at every $N$.

At $z_b=(-1+i)/2$, the first exponential in (7) has modulus $e^{\omega/2}$. Across the unit frequency window its phase changes by only $1/2$ radians. Rotating by the central phase therefore gives

\[
\left|\int_{\Omega}^{\Omega+1}q_0(\omega)e^{-\omega z_b}\,d\omega\right|
\geq\frac{\cos(1/4)}{120}\,\Omega^5e^{\Omega/2}.
\]

The other exponential is bounded by a constant times $\Omega^5e^{-3\Omega/2}$ for $\Omega\geq1$. Since $|z_b|^6=1/8$, it follows that

\[
|z_b^6g_N^\gamma(z_b)|
\geq C_1\Omega_N^5e^{(1/2-a)\Omega_N}
-C_2\Omega_N^5e^{-(3/2+a)\Omega_N}-|z_b^6g_0(z_b)|
\tag{8}
\]

for fixed positive constants. Equations (5)–(6) coexist with exponential growth in (8), even though the reference endpoint is bounded.

This construction is a positive thermal spectral model, not a realization of the N=4 Hamiltonian or a local four-dimensional operator algebra. It does not disprove the SYM proposition. It does prove that a rank-uniform linear Lanczos bound, or even exponentially small relative errors in the **entire** Lanczos sequence, is insufficient as a general continuation estimate. Exact complete Lanczos data determine the scalar germ; the issue is the absence of a uniform stability bound for continuing that germ beyond its original analytic strip.

## Required additional information

The microscopic Hamiltonian fixes the exact moments, but polynomial field degree and protected external dimension do not supply their rank-uniform analytic continuation. The radius imposed by the UV singularity is already exact. A successful Lanczos approach would need additional frequency-dependent or complex-analytic control that excludes effects such as (7), rather than only a growth slope or a uniform relative error on moments.

For example, bounding the relevant continued remainder requires an exponentially weighted spectral error, or a justified subtraction/resummation whose error is controlled on the selected branch. The full vacuum spectral density itself is not integrable under the needed inverse evolution, so an absolute bound on the unsubtracted measure cannot simply be assumed. No such remainder theorem follows here from the N=4 commutator algebra.

The result narrows this route without settling the original question: the bounded-lattice operator theorem does not survive the required local continuum limit in its present form, the midpoint analytic-vector domain cannot reach the endpoint, and generic uniform Lanczos control does not repair the missing continuation estimate.
