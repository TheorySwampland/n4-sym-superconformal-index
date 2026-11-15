# Caloron size integrability

## Current status

Two parts of the size-integrability problem are established:

* On a bounded center region, the complete four-Wick insertion has an integrable small-size envelope, including insertion cores in a regular ADHM patch.
* The full center-integrated weighted-reference insertion has a polynomial large-size envelope. Together with the determinant estimate, its large-size integral is bounded by a fixed power of rank.

The resumed [joint-corner calculation](caloron-joint-corner.md) completes the uniform simultaneous small-size/far-center estimate and assembles these bounds into existence of the full weighted-reference physical germ, with an $O(\sqrt N)$ physical comparison value. The [angular classification](caloron-angle-divisor.md) now covers all four Wick channels. The global continuation still requires its relative boundary contribution; neither this size estimate nor the angular classification alone fixes that contribution.

The fixed-size subtraction and notation are those of [caloron-infrared-difference.md](caloron-infrared-difference.md). Write $\mathcal D_N(\tau,\tau_\star;\rho)$ for its center-integrated weighted reference, with the insertion divided by $C(\tau)^2$ before subtracting the reference time. The measure is the one in [caloron-residue-weight.md](caloron-residue-weight.md). The bounds below concern the leading bare scalar-Gaussian caloron calculation, not an exact Gibbs correlator or a uniform expansion along $\lambda_N=\sqrt N$.

## Rank and coupling bookkeeping

The completed fixed-degree color and orientation grading gives a rank bound independent of $N$ for the normalized insertion coefficients on a fixed moduli set: the squared operator normalization is $O(N^{-3})$, the orientation moment has degree at most $k$, and explicit color loops have degree $\ell$, with $k+\ell\leq3$ in all four Wick terms. The finite number of low ranks can be included by enlarging the constant.

Canonical field powers and the normalized core and orientation moments cancel all explicit powers of $g_{\rm YM}$ term by term. The common physical measure therefore supplies only

\[
\frac{\Gamma(N-1/2)}{\Gamma(N-1)}=O(\sqrt N)
\]

outside the known rank-exponential size factor and the classical instanton exponential. These facts are proved in the residue-weight note; they are not large-$N$ factorization assumptions. A nonoptimal $C\sqrt N$ estimate is sufficient here, so the small-size localization is not used to optimize the rank power.

## Regular small-size patch

Set $\beta=1$ in the estimates and take $0<\rho\leq\rho_0<1/4$. Rescale the fermionic coordinates by

\[
\xi=\sqrt\rho\,\widehat\xi,
\qquad t=\rho^{-1/2}\widehat t,
\qquad \nu=\sqrt\rho\,\widehat\nu,
\qquad \bar\nu=\sqrt\rho\,\widehat{\bar\nu}.
\tag{1}
\]

The core Berezin Jacobian is one. The spectator Jacobian is $\rho^{-4(N-2)}$, which combines with the physical $\rho^{4N-13}$ to give $\rho^{-5}$. The rescaled spectator quartic coefficient is proportional to $1+2\pi^2\rho^2$ and is nonsingular as $\rho\to0$.

Let $d_\beta(x,a)$ be the distance from an insertion to the nearest image of the center. On a fixed bounded center region, the actual thermal scalar profiles obey the coefficientwise bound

\[
\boxed{
|\phi(x;a,\rho)|\leq
\frac{C\rho}{d_\beta(x,a)^2+\rho^2}
}
\tag{2}
\]

in the rescaled Grassmann variables (1). This bound is for every core, mixed, and spectator scalar block; it is not a BPST replacement of the profile.

To obtain (2), isolate the nearest image in the aligned ADHM inverse. If its distance squared is $d^2$, the Schur complement is

\[
f_{kk}=
\left[d^2+\frac{\rho^2}{1+\rho^2S_{\rm rest}}\right]^{-1},
\tag{3}
\]

with $S_{\rm rest}$ uniformly bounded. The remaining inverse entries and the positive block comparison give $\|f\|\leq C/(d^2+\rho^2)$. The rescaled fermion matrix obeys $\|\mathcal M'\|\leq C\sqrt\rho$, and the upper-block coefficients are $\sqrt\rho\,s_i$. Weighted Cauchy–Schwarz, including $s^Tfs\leq C/(d^2+\rho^2)$, bounds the first term of the ADHM scalar formula by (2).

For the scalar inverse term, the exact matrices satisfy $\|\Omega_\nu\|\leq C/\rho$ and $\|\Omega_{\rm core}\|\leq C\rho^2$ in these coordinates, while $\|U_{\rm low}\|^2\leq C\rho^2/(d^2+\rho^2)$. This gives the same bound. The apparent singular-gauge center is removable: multiplying the ADHM frame by the usual quaternion transition replaces its denominator by $\sqrt{q_k\Pi}$, where $q_k\Pi=\rho^2+q_k(1+\rho^2S_{\rm rest})$ is nonzero at $q_k=0$. Thus (2) extends through the insertion cores.

For separated real Euclidean insertion times in a compact subset of $(0,1)$, the covariant scalar propagators obey the free-kernel domination bound and are uniformly bounded. No inverse power of $\rho$ is introduced by a quantum contraction between the two distinct insertions.

## Bounded-center ultraviolet integral

Let $r$ count Wick contractions. A surviving term has $4j$ external core coordinates and $4k$ external spectator coordinates, with $j+k=3-r$. Do not divide by the small core partition factor. Instead, the unsaturated core action contributes

\[
\frac{\mathcal K^{4-j}}{(4-j)!}
\left(\frac{\rho^4}{g^2}\right)^{4-j},
\]

so the size factor after the physical measure is $\rho^{11-4j}$. The maximal $j$ values are $2,2,1,0$ for $r=0,1,2,3$. The putative $r=0,j=3$ term vanishes because a pure embedded-$SU(2)$ cubic trace is zero. Coupling cancellation can be checked before taking a limit:

\[
g^8\,g^{-2(4-j)}\,g^{2r-6}\,g^{2k}=1.
\tag{4}
\]

For $m=3-r$, the profile product is bounded by

\[
I_m(\rho)=\int_{\rm bounded\ center}
\left[\frac{\rho}{d_x^2+\rho^2}\right]^m
\left[\frac{\rho}{d_y^2+\rho^2}\right]^m d^4a.
\]

Choose disjoint fixed-radius balls around the two separated insertions. In either ball the other denominator is bounded away from zero. The radial integral $\int u^3(u^2+\rho^2)^{-m}du$ is respectively $O(\rho^{-2})$, $O(1+|\log\rho|)$, or $O(1)$ for $m=3,2,1$. The complementary bounded region is regular. Hence

\[
I_3\leq C\rho^4,
\quad I_2\leq C\rho^4(1+|\log\rho|),
\quad I_1\leq C\rho^2,
\quad I_0\leq C.
\tag{5}
\]

Combining (4)–(5), the rank grading, and the common measure gives the following bounded-center envelopes, up to the rank-independent determinant factor:

| Wick contraction count | Small-size weighted measure envelope |
| --- | --- |
| $0$ | $C\sqrt N\,\rho^7d\rho$ |
| $1$ | $C\sqrt N\,\rho^7(1+|\log\rho|)d\rho$ |
| $2$ | $C\sqrt N\,\rho^9d\rho$ |
| $3$ | $C\sqrt N\,\rho^{11}d\rho$ |

All are integrable at zero. The fixed $C^2$ reference weights are bounded on separated physical time sets and do not change these estimates. The [joint-corner estimate](caloron-joint-corner.md) now assembles the determinant small-size envelope and the uniform far-center bound with this table, completing the ultraviolet size integral on the stated physical contours.

## Polynomial large-size envelope

For $\rho\geq1$, the aligned inverse has a uniform operator bound $\|f\|\leq C$ over real centers. Away from a small nearest-image neighborhood this follows from $f\leq\operatorname{diag}(q_i^{-1})$. Near $q_k<1/16$, use

\[
f_{kk}=\frac{1+\rho^2S_{\rm reg}}
{q_k+\rho^2+q_k\rho^2S_{\rm reg}},
\qquad
f_{kj}=-\frac{\rho^2}
{[q_k+\rho^2+q_k\rho^2S_{\rm reg}]q_j},
\tag{6}
\]

with uniformly bounded $S_{\rm reg}$. These bounds include the removable insertion cores.

The projected core row satisfies

\[
\|\ell f^{1/2}\|
\leq C\bigl(|\xi|+(1+\rho^2)|t|\bigr),
\]

using $\rho^2s^Tfs/\Pi\leq1$ and $\|\mathcal M'\|\leq C(|\xi|+\rho^2|t|)$. Consequently the scalar coefficient blocks have envelopes

\[
|\phi_{\rm core}|\leq C(1+\rho)^4,
\quad |\phi_{\rm mixed}|\leq C(1+\rho)^2,
\quad |\phi_\nu|\leq C.
\tag{7}
\]

The last estimate also follows from the exact scalar sum $s^Tfs\leq\rho^{-2}+\pi^2$. Propagators at separated real Euclidean insertions are bounded by the free kernel. Thus all four terms have a coefficient envelope $C(1+\rho)^{24}$ after the normalized rank grading.

Split the center integral at spatial radius $R_\rho=C(1+\rho^2)$. The bounded region has volume $O((1+\rho)^6)$ and contributes at most $C(1+\rho)^{30}$. In the exterior, $\pi\rho^2/r$ is uniformly small. The completed propagator kernels give $\|\Delta-C\mathbf1\|\leq C\rho^2r^{-2}$, and the graded core profiles obey

\[
C_{\xi\xi}=O(\rho^2r^{-3}),\quad
C_{\xi t}=O(\rho^4r^{-2}),\quad
C_{tt}=O(\rho^2r^{-1}).
\]

After the already proved weighted-reference cancellation of the $r^{-2}$ and $r^{-3}$ terms, the remainder has a bound $C(1+\rho)^{24}r^{-4}$. Integrating it gives at most $C(1+\rho)^{24}/R_\rho$. Therefore

\[
\boxed{
|\mathcal D_N(\tau,\tau_\star;\rho)|
\leq C(1+\rho/\beta)^{30},
\qquad \rho\geq\beta,
}
\tag{8}
\]

uniformly in rank on the stated real physical time sets, before the common $O(\sqrt N)$ measure factor.

The determinant theorem in [caloron-determinant-continuation.md](caloron-determinant-continuation.md) gives $\Delta B(y)=\log y+O(1)$ at large positive $y$. The common rank-independent size factor is comparable to $y^5/(1+y)^4$, and $e^{-N\mathfrak F(y)}$ dominates any fixed polynomial. Thus (8) proves integrability of the large-size portion and an upper bound $C\sqrt N\,e^{-8\pi^2/g^2}$ for that portion of the reference contribution. This is a semiclassical bound, not a bound for the exact correlator.

## Physical comparison contour

The comparison time $\tau_0=\beta(1-i)/2$ can use the explicitly continued center contour $0\to\tau_0\to\beta$, obtained from $\tau_s=\beta(1-is)/2$. Its graph is one-Lipschitz. For either insertion and every image, its differences obey $|\operatorname{Im}(t-a_0)|\leq|\operatorname{Re}(t-a_0-n\beta)|$, hence

\[
\operatorname{Re}q_n\geq r^2,
\qquad |q_n|\geq\tfrac12(r^2+u_n^2),
\qquad\operatorname{Re}\Pi\geq1.
\tag{9}
\]

Near an insertion core, the regular denominator $d=q_0\Pi=\rho^2+q_0(1+\rho^2S_{\rm reg})$ has the corresponding lower bound $|d|\geq c(\rho^2+r^2+u^2)$. The path has bounded length, and its integral of $da_0$ is still $\beta$, so the time-independent infrared counterterms cancel in the same way. These estimates transfer the completed patch and polynomial envelopes to this physical comparison contour. They do not justify substituting complex time into an undeformed real-center integral.

## Continuation scope

The subsequent [joint-corner estimate](caloron-joint-corner.md) proves a complete center envelope $C\rho^{-4}(1+|\log\rho|)$ at small size, while the [angular note](caloron-angle-divisor.md) completes all four channels. These close the two gaps recorded at the earlier quota stop. A global continuation must additionally retain possible contributions from the zero-size relative boundary when higher-order center poles meet it. Existence and polynomial physical comparison do not by themselves remove those terms or give an exact finite-coupling remainder.
