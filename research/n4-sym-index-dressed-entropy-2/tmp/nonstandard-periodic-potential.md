# Periodic source potential at an actual Bethe configuration

Date: 2026-10-28. Fourteenth analytic batch. Status: a new exact finite-rank source identity and a conditional zero-action theorem for diffuse full-support limits, awaiting independent review. The complete standard-pressure theorem is an input and is not rederived. These results do not bound the entire original nonstandard current.

## Exact physical source

Use the common selected physical regulator from [soft-regulator-pressure.md](../work/soft-regulator-pressure.md):

\[
L=\log4,\qquad Q\asymp\log^2N,\qquad Q\nmid N,
\qquad \delta_N=\frac{2L}{2Q-1},
\]
\[
\tau_N=-\frac5{24}+\frac{iQ\delta_N}{2\pi},
\qquad
\alpha_N=-\frac{17}{36}+\frac{i\delta_N}{4\pi}+\frac1Q+t_N,
\]
\[
a_N=e^{2\pi i\alpha_N},\qquad p_N=e^{2\pi i\tau_N},
\qquad x_N=a_N^2,\qquad u_N=v_N=p_N/a_N.
\tag{1}
\]

The additional $t_N$ is the real simultaneous selection, and $t_N\to0$. Every physical radius and the exact balance $x_Nu_Nv_N=p_N^2$ are retained.

Temporarily suppress the rank subscript. For an additive pair difference $z$, let

\[
\mathcal W(z)=
\frac{\Gamma_e(a^2e^{2\pi iz};p,p)\Gamma_e(a^2e^{-2\pi iz};p,p)
\Gamma_e((p/a)e^{2\pi iz};p,p)^2\Gamma_e((p/a)e^{-2\pi iz};p,p)^2}
{\Gamma_e(e^{2\pi iz};p,p)\Gamma_e(e^{-2\pi iz};p,p)},
\]
\[
\mathcal R(z)=
\frac{\theta_p(a^2e^{2\pi iz})\theta_p(e^{2\pi iz}/a)^2}
{\theta_p(e^{2\pi iz}/a^2)\theta_p(ae^{2\pi iz})^2}.
\tag{2}
\]

They obey the exact identities

\[
\mathcal W(z+\tau)=\mathcal R(z)\mathcal W(z),
\qquad \mathcal R(z+1)=\mathcal R(z+\tau)=\mathcal R(z),
\]
\[
\mathcal W(-z)=\mathcal W(z),
\qquad \mathcal R(-z)=\mathcal R(z)^{-1}.
\tag{3}
\]

All source modes are present. No boundary scalar normalization is taken in (2).

## Periodic completion

Put

\[
b_\tau(z)=\frac{\operatorname{Im}z}{\operatorname{Im}\tau},
\qquad k(z)=\log|\mathcal R(z)|,
\]
\[
\boxed{w(z)=\log|\mathcal W(z)|-b_\tau(z)k(z).}
\tag{4}
\]

Equations (3) show that $w$ is a well-defined real function on $E_\tau=\mathbb C/(\mathbb Z+\tau\mathbb Z)$ away from its logarithmic divisor. It is even, while $k$ is odd. In particular (4) removes the choice of pair-period representative from the source logarithm without dropping its exact gamma quasi-period.

Take an actual regular configuration $z_1,\ldots,z_N$ and define the full row multipliers

\[
A_i=\prod_{j\ne i}\mathcal R(z_i-z_j),
\qquad \prod_i A_i=1.
\tag{5}
\]

Since $b_\tau(z_i-z_j)=b_\tau(z_i)-b_\tau(z_j)$ and $k$ is odd, there is the exact finite-rank identity

\[
\boxed{
\sum_{i<j}\log|\mathcal W(z_i-z_j)|
=\sum_{i<j}w(z_i-z_j)
+\sum_i b_\tau(z_i)\log|A_i|.}
\tag{6}
\]

The correction is independent of an overall choice of gauge lift, because $\sum_i\log|A_i|=0$. On a physical Bethe configuration all row multipliers have unit modulus, so

\[
\boxed{
\log|\mathcal Z_N|
=(N-1)\log|\mathcal I_1|
+\sum_{i<j}w(z_i-z_j).}
\tag{7}
\]

Here $\mathcal Z_N=\mathcal I_1^{N-1}\prod_{i<j}\mathcal W(z_i-z_j)$ is the actual complete $SU(N)$ gamma numerator. Equation (7) holds for any regular ordinary or continuous Bethe configuration. It does not assume standard subgroup structure or an isolated Jacobian.

For independent generic targets $A_i=\kappa_i^{-1}$, $i<N$, fix $z_N=0$ and use representatives with $0\le b_\tau(z_i)<1$. The correction is exactly

\[
-\sum_{i<N}b_\tau(z_i)\log|\kappa_i|,
\qquad
\left|\text{correction}\right|\le\sum_{i<N}|\log|\kappa_i||.
\tag{8}
\]

Thus targets in a fixed compact annulus incur only $O(N)$ in source logarithm. Targets exponentially close to zero need not have that cost; no bound uniform over such targets is asserted.

This is an identity of logarithmic moduli **on the actual root set**. It does not turn the holomorphic gamma current into a scalar meromorphic form on the compact torus. The proper faces and source-valued cap cocycle remain in the original-current problem.

## Divisor and convergence

Identify the varying tori with the fixed real square by $z=x+\tau_N y$, $(x,y)\in\mathbb T^2$. The limiting data are

\[
\tau_\infty=-\frac5{24}+\frac{iL}{2\pi},
\qquad \alpha_\infty=-\frac{17}{36}.
\tag{9}
\]

The possible logarithmic singularities of $w_N$ lie in the five-point set

\[
D_N=\{0,\alpha_N,-\alpha_N,2\alpha_N,-2\alpha_N\}\subset E_{\tau_N}.
\tag{10}
\]

The origin is the vector divisor; the other four classes are the full scalar and transverse electric divisors after period identification. The limiting five points are distinct. On the fixed compact family of base tori, gamma and theta product convergence on one period gives

\[
|w_N(z)|+|k_N(z)|
\le C\left(1+\sum_{d\in D_N}|\log\operatorname{dist}(z,d)|\right),
\tag{11}
\]

away from the listed points, with a rank-independent constant. The functions converge uniformly with every fixed derivative on closed sets away from the limiting divisor. The estimate follows by moving the finitely many relevant gamma arguments into a fixed annulus and retaining their finite zero or pole factors; the remaining products converge normally. The bounded linear coordinate $b_\tau$ in a fundamental period does not change the logarithmic majorant.

## Precise diffuse-limit hypothesis

Let $z_{1,N},\ldots,z_{N,N}$ be regular physical Bethe configurations, and let

\[
\mu_N=\frac1N\sum_i\delta_{z_{i,N}}
\]

converge weakly, under the square identification above, to a probability measure $\mu$ on $E_{\tau_\infty}$. Assume:

* The limiting measure has a bounded density with respect to flat area and has full topological support.
* The actual pair distances have logarithmic uniform integrability:

    \[
    \boxed{
    \lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
    \frac1{N^2}\sum_{i\ne j}\sum_{d\in D_N}
    \log^+\frac{\epsilon}{\operatorname{dist}(z_{i,N}-z_{j,N},d)}=0.}
    \tag{12}
    \]

The latter is an explicit restriction on vector collisions and all electric contacts. Weak convergence to a smooth density alone does not imply (12): a vanishing fraction of exponentially close pairs can carry a quadratic logarithmic contribution. No such pairs are silently removed from this theorem.

For any continuous test function $\varphi$, the real part of the exact Bethe equations gives

\[
\frac1{N^2}\sum_i\varphi(z_{i,N})\sum_{j\ne i}
k_N(z_{i,N}-z_{j,N})=0.
\tag{13}
\]

Truncate the logarithms at distance $\epsilon$. Equation (11), weak convergence, and (12) then justify the limit, followed by $\epsilon\downarrow0$:

\[
\int\varphi(z)(k_\infty*\mu)(z)\,d\mu(z)=0.
\tag{14}
\]

The convolution $k_\infty*\mu$ is continuous: $k_\infty\in L^1$ and the limiting density is bounded. Full support therefore upgrades its vanishing $\mu$-almost everywhere to

\[
\boxed{k_\infty*\mu=0\quad\text{on the whole torus}.}
\tag{15}
\]

Generic target configurations with $\max_i|\log|\kappa_i||=o(N)$ satisfy the same limit under the same hypotheses, because the right side of (13) then tends to zero. The exact physical case needs no target estimate.

## Forced eighteenth-root invariance

The Laplacian of the complete theta logarithm is the divisor distribution

\[
\Delta k_\infty=2\pi\{
\delta_{-2\alpha_\infty}+2\delta_{\alpha_\infty}
-\delta_{2\alpha_\infty}-2\delta_{-\alpha_\infty}\}.
\tag{16}
\]

Use characters $e^{2\pi i(hx+jy)}$ of the real square. At $\alpha_\infty=-17/36$, the Fourier multiplier of the braces in (16), with $r=e^{2\pi i h\alpha_\infty}$, is

\[
r^2+2r^{-1}-r^{-2}-2r
=\frac{(r-1)^3(r+1)}{r^2}.
\tag{17}
\]

It vanishes exactly when $18\mid h$. Taking the Laplacian of (15) consequently gives

\[
\widehat\mu(h,j)=0\qquad(18\nmid h).
\]

Equivalently,

\[
\boxed{\mu\text{ is invariant under }z\mapsto z+1/18.}
\tag{18}
\]

This conclusion comes from the full equations and the stated measure hypotheses. It is not an inference that a finite-rank nonstandard configuration is a subgroup.

## Exact source cancellation after the forced average

Let $\zeta=e^{2\pi i/18}$ and use the complete scalar-boundary parameters from (9). Root-of-unity multiplication of the gamma products gives

\[
\prod_{r=0}^{17}\mathcal W_\infty(z+r/18)
=W_{\rm eff}(e^{2\pi i18z};P,P;X,U,U),
\]
\[
P=p_\infty^{18},\qquad X=x_\infty^{18}=1,
\qquad U=u_\infty^{18}=-P.
\tag{19}
\]

The effective scalar/vector factors cancel exactly. Gamma reflection gives

\[
\Gamma_e(-PZ;P,P)\Gamma_e(-P/Z;P,P)=1,
\]

so the entire right side of (19) is one. The same theta multiplication gives $\prod_{r=0}^{17}\mathcal R_\infty(z+r/18)=1$. Since $b_\tau(z+r/18)=b_\tau(z)$,

\[
\boxed{\sum_{r=0}^{17}w_\infty(z+r/18)=0.}
\tag{20}
\]

This is a full pair-kernel identity, including the transverse gamma factors. It is not a finite boundary value of the scalar Cartan factor or a Schur-index specialization.

Equations (18) and (20) imply

\[
\iint w_\infty(z-z')\,d\mu(z)d\mu(z')=0.
\tag{21}
\]

The same truncation and (12) pass the finite-rank identity (7) to this integral. Its diagonal is excluded at finite rank; after truncation the diagonal error is $O(|\log\epsilon|/N)$ and vanishes before $\epsilon\downarrow0$. The original Cartan term is $O(N)$ near the fixed nontrivial scalar phase. Therefore

\[
\boxed{
\frac1{N^2}\log|\mathcal Z_N|\longrightarrow0
}
\tag{22}
\]

for every actual Bethe-configuration sequence satisfying the two hypotheses above. The Weyl and fixed coordinate normalization factors cost at most $O(N\log N)$ and do not alter this source-action conclusion.

## Boundary of the conclusion

Equation (6) is unconditional on every regular actual finite-rank configuration. Equation (22) is conditional on the stated full-support and logarithmic-integrability hypotheses. It evaluates the full gamma numerator, not an inverse Jacobian, a continuous-component residue density, or the original cycle's signed contribution.

The positive basic limiting action is compatible with the theorem because its empirical measure lies on a one-dimensional cycle and lacks full support. A nonstandard sequence with lower-dimensional limiting support can also evade (15). Contact concentration can violate (12), and its complete numerator/Jacobian cancellation must be computed as a resolved current rather than by separating divergent point values.

Thus any competing nonstandard source action above zero must, within the bounded-density class considered here, lose full support or develop a non-negligible logarithmic contact defect. The original nonstandard/continuous/contact complement has not been proved to obey either diffuse hypothesis. Its entire signed rate and its original incidence remain unknown.
