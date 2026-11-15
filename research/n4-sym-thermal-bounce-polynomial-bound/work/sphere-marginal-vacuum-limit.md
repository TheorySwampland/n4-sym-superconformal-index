# Flat limit of the spherical marginal vacuum residual

The actual finite-sphere damped uniform vacuum residual converges to the flat local tangent in the full local BKM norm and in a fixed interval of above-one sandwiched Rényi tangent metrics. The convergence follows from an exact protected cylinder-module profile, rather than an assumed interchange of a coupling derivative with the flat limit.

At fixed local ball and inverse temperature, the tangent-norm error is $O(\sqrt{c_N}\,\mathcal R^{-2})$ as the sphere radius $\mathcal R$ grows; the corresponding quadratic error metric is $O(c_N\mathcal R^{-4})$, with the fixed powers of $\beta$ restored below. This closes the finite-sphere limit for the specified vacuum residual. It does not prove the flat limit of the full coupling derivative, the thermal tangent, or the paired boundary source.

The derivation is new and remains subject to separate review.

## Precise family and common local algebra

Let the sphere have physical radius $\mathcal R$. Let $H_{\mathcal R}$ denote its Hamiltonian after subtraction of the vacuum energy, and let

\[
V_{\mathcal R}=\int_{S^3_{\mathcal R}}M_s(0,\omega)\,d\operatorname{vol}(\omega),
\qquad Q_{\mathcal R}=1-|\Omega_{\mathcal R}\rangle\langle\Omega_{\mathcal R}|.
\]

The object compared is exactly

\[
\boxed{
r_{\beta,\mathcal R}
=-\frac\beta2\operatorname{csch}\left(\frac{\beta H_{\mathcal R}}2\right)
Q_{\mathcal R}V_{\mathcal R}\Omega_{\mathcal R}.
}
\tag{1}
\]

The marginal primary and its curvature/contact prescription are the same protected conformal representative as in the preceding notes. Vacuum identity terms disappear under $Q_{\mathcal R}$. Equation (1) is not identified here with the complete derivative of a thermal or vacuum family in a particular canonical field convention.

Use the vacuum-preserving conformal cylinder-to-flat map

\[
t=\frac{2\mathcal R\sin(\tau/\mathcal R)}
{\cos(\tau/\mathcal R)+\cos\chi},
\qquad
|x|=\frac{2\mathcal R\sin\chi}
{\cos(\tau/\mathcal R)+\cos\chi}.
\tag{2}
\]

At $\tau=0$, the Weyl factor is $\Omega=1+|x|^2/(4\mathcal R^2)$, equal to one at the chosen origin. The exact module generators and source become

\[
\boxed{H_{\mathcal R}=P+\frac{C}{4\mathcal R^2},
\qquad
V_{\mathcal R}=\int_{\mathbb R^3}
\left(1+\frac{|x|^2}{4\mathcal R^2}\right)M_s(0,x)\,d^3x.}
\tag{3}
\]

The first equality uses the compact conformal generator $L_0(2\mathcal R)=\mathcal R P+C/(4\mathcal R)$; the second uses $M_{\rm cyl}=\Omega^4M_{\rm flat}$ and $d\operatorname{vol}_{S^3}=\Omega^{-3}d^3x$.

Fix the flat ball $B_R$ after this map. Its corresponding spherical cap has angular radius $2\arctan[R/(2\mathcal R)]$. This fixes one common local algebra and one common vacuum reference at every $\mathcal R$. It avoids an artificial drift of the comparison region. A fixed geodesic radius instead has flat radius $2\mathcal R\tan[R/(2\mathcal R)]=R+O(\mathcal R^{-2})$; that version can be transported by a small dilation, but is not needed for the statement below.

## Exact global-AdS profile

The auxiliary representation and normalization are those established in [auxiliary-ads-uniform-score.md](auxiliary-ads-uniform-score.md):

\[
\eta=\frac{c_N}{2\pi^2},\qquad M_s=4\eta\lim z^{-4}\phi.
\tag{4}
\]

In global coordinates, write the radial variable as $\rho$ and set $B_\rho=\sqrt{1+\rho^2}$. The exact mixed two-point kernel between the auxiliary scalar at global time zero and the physical marginal primary at Euclidean cylinder time $-ia$ is

\[
\langle\phi(0,\rho,n)M_s(-ia,\omega)\rangle
=\frac{6}{\pi^2(2\mathcal R)^4}
[B_\rho\cosh(a/\mathcal R)-\rho\,n\cdot\omega]^{-4}.
\tag{5}
\]

The factor $(2\mathcal R)^{-4}$ follows from the conformal cylinder two-point normalization. It is essential for matching the flat kernel. The elementary angular integral is

\[
\int_{S^3}\frac{d\Omega_3}{(A-B\cos\vartheta)^4}
=\frac{2\pi^2A}{(A^2-B^2)^{5/2}},\qquad A>|B|.
\tag{6}
\]

For instance, differentiating $\int d\Omega_3(A-B\cos\vartheta)^{-1}=4\pi^2(A-\sqrt{A^2-B^2})/B^2$ three times proves (6).

Using $g_\beta(H)=-\beta\sum_{n\geq0}e^{-a_nH}$ with $a_n=(n+1/2)\beta$, multiplying (5) by the physical sphere volume factor $\mathcal R^3$, and taking twice the real positive-frequency response gives

\[
\boxed{
\phi_{\beta,\mathcal R}(0,\rho)
=-\frac{3\beta}{2\mathcal R}B_\rho
\sum_{n\geq0}
\frac{\cosh(a_n/\mathcal R)}
{[1+B_\rho^2\sinh^2(a_n/\mathcal R)]^{5/2}}.
}
\tag{7}
\]

Its global-time derivative is zero at time zero. This is an exact protected-module sum at finite sphere radius, not a large-radius mode approximation. Its large Euclidean-time decay starts at the correct cylinder energy $4/\mathcal R$.

At Poincaré time zero, with the stereographic scale fixed in (2),

\[
B_\rho=\frac{\mathcal R}{z}
+\frac{z^2+|x|^2}{4\mathcal R z},
\qquad
Z_{\mathcal R}=\frac{\mathcal R}{B_\rho}
=\frac{z}{1+(z^2+|x|^2)/(4\mathcal R^2)}.
\]

Thus (7) becomes

\[
\boxed{
\phi_{\beta,\mathcal R}(0,x,z)
=-\frac{3\beta}{2}Z_{\mathcal R}^4
\sum_{n\geq0}
\frac{\cosh(a_n/\mathcal R)}
{[(\mathcal R\sinh(a_n/\mathcal R))^2+Z_{\mathcal R}^2]^{5/2}}.
}
\tag{8}
\]

The Poincaré time derivative also vanishes on this initial surface. Pointwise, (8) tends to the homogeneous flat profile of the preceding note. The remaining task is convergence in the local weighted energy norm, including imaginary modular flow.

## Analytic profile on a common neighborhood

A useful exact continuation of (8) is obtained from the global embedding coordinates. Put

\[
\Xi_{\mathcal R}=1+\frac{z^2+|x|^2-t^2}{4\mathcal R^2},
\qquad Z=\frac z{\Xi_{\mathcal R}},\qquad T=\frac t{\Xi_{\mathcal R}},
\]

\[
b_n=\mathcal R\sinh(a_n/\mathcal R),\qquad c_n=\cosh(a_n/\mathcal R).
\tag{9}
\]

Then

\[
\boxed{
\phi_{\beta,\mathcal R}(t,x,z)
=-\frac{3\beta Z^4}{4}
\sum_{n\geq0}\sum_{\sigma=\pm1}
\frac{c_n-\sigma iT b_n/\mathcal R^2}
{[(b_n-\sigma iT c_n)^2+Z^2]^{5/2}}.
}
\tag{10}
\]

For example, the positive-frequency term follows from
$B_\rho\cosh(a_n/\mathcal R-i\tau)=X_{-1}c_n-iX_0\sinh(a_n/\mathcal R)$ and
$A^2-\rho^2=1+(X_{-1}\sinh(a_n/\mathcal R)-iX_0c_n)^2$.
The branches in (10) are fixed from the positive real denominators at time zero.

Let $a$ be a fixed imaginary modular parameter with

\[
0<a<1/4,\qquad R\tan(\pi a)<\beta/2.
\tag{11}
\]

On the imaginary-flow image of the closed half-ball, $t=iT_0$ with $0\leq T_0\leq R\tan(\pi a)$ and $z,x$ real. The smallest spherical denominator is separated from zero for all sufficiently large $\mathcal R$, because

\[
\mathcal R\tanh\frac{\beta}{2\mathcal R}
\longrightarrow\frac\beta2>R\tan(\pi a).
\tag{12}
\]

The factors $\Xi_{\mathcal R}$ are uniformly nonzero. Consequently both (10) and the flat profile are analytic on one common complex neighborhood of this compact image. Near the AdS boundary they share the explicit factor $z^4$.

## Uniform convergence of the source series

Scale lengths by $\beta$ for this paragraph, so the large parameter is $\ell=\mathcal R/\beta$ and the fixed ball radius is $r=R/\beta$. On the common compact complex neighborhood above, strip off the normalizable factor $z^4$. For any fixed finite number $k$ of coordinate derivatives,

\[
\boxed{
\left\|z^{-4}(\phi_{1,\ell}-\phi_{1,\infty})\right\|_{C^k}
\leq C_{r,a,k}\ell^{-2}.
}
\tag{13}
\]

Here the $C^k$ norm can be taken on a slightly smaller neighborhood, with the value at $z=0$ defined analytically. A proof retaining the full source sum is as follows.

* For $a_n\leq\ell$, the expansions $\ell\sinh(a_n/\ell)=a_n+O(a_n^3/\ell^2)$ and $\cosh(a_n/\ell)=1+O(a_n^2/\ell^2)$ give an error bounded by $C\ell^{-2}a_n^{-3}$ per term after stripping $z^4$. The sum of $a_n^{-3}$ is finite. Uniformity up to $a_n=\ell$ follows by differentiating the analytic summand with respect to $\ell^{-2}$ on the whole intervening interval: its denominators retain the common positive-factor gap, so this derivative has the same $Ca_n^{-3}$ bound.
* For $a_n>\ell$, the flat tail is bounded by $Ca_n^{-5}$, whose sum is $O(\ell^{-4})$. The spherical tail is bounded by $C\ell^{-5}e^{-4a_n/\ell}$, whose sum is also $O(\ell^{-4})$.
* The same uniform estimates hold on the surrounding complex neighborhood. Cauchy estimates then give the finite coordinate-derivative bounds in (13), rather than differentiating a nonuniform Taylor expansion term by term.

In particular, the argument includes source times of order $\mathcal R$ and larger; they are not discarded as if the elementary hyperbolic Taylor series were uniform over all $n$.

For reference, the leading real-time-zero correction can also be written explicitly. With $w=z^2+|x|^2$ and $D_n=a_n^2+z^2$,

\[
\phi_{\beta,\mathcal R}(0,x,z)
=\phi_{\beta,\infty}(0,z)+\mathcal R^{-2}\Psi_\beta(x,z)
+O_{C^k}(\mathcal R^{-4}\log(1+\mathcal R/\beta))
\tag{14}
\]

on fixed compact sets after division by $z^4$, where

\[
\begin{aligned}
\Psi_\beta(x,z)=-\frac{3\beta z^4}{2}\sum_{n\geq0}
\left[
\frac{a_n^2/2-w}{D_n^{5/2}}
-\frac{5a_n^4/6-5z^2w/4}{D_n^{7/2}}
\right].
\end{aligned}
\tag{15}
\]

The $a_n^{-3}$ leading tail makes (15) summable. The possible logarithm in (14) comes from the next $a_n^{-1}$ expansion term before matching to the large-$n$ tail; no uniformly summable second-order Taylor coefficient is assumed. Equation (13), which does not require (14), is sufficient for the score convergence.

## Convergence of the local quadratic score

Let $\delta_{\mathcal R}$ be the local tangent induced by (1) after the identification (2), and $\delta_\infty$ the flat uniform residual. The exact auxiliary representation identifies their difference with the classical solution difference. Its complexified canonical energy under imaginary modular flow at $ia$ satisfies

\[
\boxed{
I_{\mathbb C,a}(\delta_{\mathcal R}-\delta_\infty)
\leq C_{r,a}\,c_N\left(\frac\beta{\mathcal R}\right)^4.
}
\tag{16}
\]

To check the boundary integrals directly, (13) gives a radial derivative error $O(\ell^{-2}z^3)$ and tangential/time errors bounded by the corresponding normalizable powers. The imaginary-flow Jacobian is uniformly bounded on the closed hemisphere. Squaring these errors against $z^{-3}\xi_R^t$ produces an integrable $O(\ell^{-4}z^3)$ envelope at $z=0$, while $\xi_R^t$ vanishes at the hemisphere horizon. The normalization $\eta=c_N/(2\pi^2)$ is the only theory-dependent factor.

At $a=0$, this already proves local BKM convergence. For any fixed

\[
1<q_0<(1-2a)^{-1},
\tag{17}
\]

the modular spectral-ratio theorem of [uniform-marginal-renyi-score.md](uniform-marginal-renyi-score.md) gives

\[
\boxed{
\sup_{1\leq q\leq q_0}
\mathfrak I_q^{B_R}(\delta_{\mathcal R}-\delta_\infty)
\leq C_{r,a,q_0}\,c_N\left(\frac\beta{\mathcal R}\right)^4.
}
\tag{18}
\]

The same estimate holds for every actual finite-dimensional ball restriction. The order interval depends on $R/\beta$, not on $N$, $\lambda$, or $\mathcal R$ once the latter is large enough. One may use the explicit choice of $a,q_0$ in the preceding uniform-score note, with its strict analytic margin.

Since the limiting tangent has a finite $O(c_N)$ quadratic norm, polarization and the norm triangle inequality further give

\[
\boxed{
\sup_{1\leq q\leq q_0}
\left|\mathfrak I_q^{B_R}(\delta_{\mathcal R})
-\mathfrak I_q^{B_R}(\delta_\infty)\right|
\leq C_{r,a,q_0}\,c_N\left(\frac\beta{\mathcal R}\right)^2.
}
\tag{19}
\]

Thus the tangent itself converges at order $\mathcal R^{-2}$ in the local metric norm, while its difference metric is order $\mathcal R^{-4}$. No growing global-volume norm enters this passage.

## Scope

Equations (18)–(19) close the protected finite-sphere damped uniform vacuum residual's local flat limit, including an above-one quadratic interval. The source family is the one explicitly fixed in (1), and the common local identification is (2). The result is exact at the protected-module level at every coupling and rank, subject to the same conformal modular and local-real-space hypotheses as the preceding uniform-score theorem.

This does not commute a derivative of the complete canonical thermal state with the flat limit. It does not control regulator-dependent canonical source contacts, the conditional thermal midpoint insertion, the near-boundary paired connection, or the unequal-state escort response. Those are distinct parts of the original interacting transfer problem. No conclusion about the truth of the polynomial thermal-bounce proposition follows solely from this vacuum residual limit.
