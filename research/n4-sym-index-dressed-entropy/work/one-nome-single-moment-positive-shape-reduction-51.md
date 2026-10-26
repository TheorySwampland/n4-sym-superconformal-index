# One complex moment reduction of the outer shape integral

Date: 2026-10-27. Batch 51, baseline `8488b1e`. The exploration entry was reread in full. On the actual center profile for $4/5\le r<1$, the complete physical quadratic operator has at most one eigenvalue above one. Subtracting one fixed rank-one operator in the reference coordinate leaves a uniform gap of at least $1/10$. An exact positive Hubbard–Stratonovich identity then reduces the actual finite-rank absolute shape integral to stable shape integrals indexed by one complex parameter. The parameter can be restricted to $|\zeta|\le3$ with relative error at most $e^{-N^2/8}$.

The stable integral admits a support-function upper bound that uses the full positivity of the shape measure and the exact centering constraint. This is an actual finite-rank estimate, with a polynomial prefactor. No negative bound for the remaining compact parameter optimization is claimed in this note.

## Full operator certificate

Use the physical parameters, full scalar $S(c)$, full source $\tau(c)$, and full moment operator $H(c)$ of [the global center construction](one-nome-global-center-transport-45.md). All vectors and operators in the reference coordinate include mode one. Write the exact real automorphism decomposition from [batch 50](one-nome-hyperbolic-covariance-transport-50.md) as

$$
c=M_a(d),\qquad a=\tanh(\operatorname{Re}\operatorname{arctanh}c),\qquad
d=i\tan(\operatorname{Im}\operatorname{arctanh}c).
\tag{1}
$$

The corresponding Dirichlet operator $U_a$ is real unitary, and $H(c)=U_aH(d)U_a^*$. The [outward operator certificate](one-nome-chiral-rank-one-certificate-51.md), its [JSON data](one-nome-chiral-rank-one-certificate-51.json), and [its script](one-nome-chiral-rank-one-certificate-51.py) prove

$$
\boxed{
H(d)\le\frac9{10}I+6uu^*,\qquad
Q_d:=H(d)-6uu^*\le\frac9{10}I,
\qquad A_d:=I-Q_d\ge\frac1{10}I.
}
\tag{2}
$$

Here $u$ is the fixed real vector with support $1,\ldots,15$,

$$
10^8u=(99448633,2154414,-10207616,901492,554717,
-109245,-11785,4823,-590,209,7,-46,11,2,-2,0,\ldots).
\tag{3}
$$

The vector need not have exact unit norm; the coefficient $6$ and vector (3) are used exactly. The certificate includes the full physical source family, all moment modes, and the variation over reference image-circle heights

$$
\frac{97}{200}\le y\le\frac{49}{100}.
\tag{4}
$$

In particular, it is not a spectral claim based only on a principal finite matrix. It first bounds the full non-$p$-vector remainder by $2I/5+6uu^*$, then uses the complete analytic vector inequality $\operatorname{Re}V_p\le I/2$. Its midpoint is $y=39/80$, where $d=3i/13$.

The actual outer phase profile has height

$$
y(r)=\frac{Y}{\sqrt{1+\bigl(Y/(2\sin\psi_0)\bigr)^2(1/r-r)^2}},
\qquad Y=\frac{49}{100}.
\tag{5}
$$

This increases on $0<r<1$ and tends to $49/100$. The outward evaluation $y(4/5)\in[0.4854093018656539,0.4854093018656540]$ places the whole interval $4/5\le r<1$ in (4). This part of the actual batch-47 profile equals the original batch-45 profile. Unitary conjugacy therefore transports (2) to that whole outer interval. In particular $H(c)-I$ has positive spectral index at most one. The assertion does not require proving that the index is exactly one.

The actual operator $Q_d$ is trace class and has analytic coefficient decay on compact parameter sets. The scalar majorant $9I/10$ in (2) is used only for the gap, never as a determinant operator.

## Exact positive finite-rank decomposition

Throughout the finite-rank statements take $N\ge3$, as in the established centered coarea formula. For an actual centered shape with eigenvalues $w_j\in\mathbb T$, set

$$
X_k=\frac1{\sqrt{k}}\sum_{j=1}^Nw_j^k,\qquad
y_k=\frac{X_k}{N},\qquad y_1=0.
\tag{6}
$$

Let $\rho_N=N^{-1}\sum_j\delta_{w_j}$ and $\nu_N=(M_a)_*\rho_N$. Its normalized moment sequence satisfies the exact coefficient identity

$$
z=b(a)+U_a^*y,\qquad b_k(a)=\frac{a^k}{\sqrt{k}}.
\tag{7}
$$

Atomic moment sequences need not belong to $\ell^2$. Every pairing used below is nevertheless absolutely convergent because its coefficients are analytic; no infinite Haar energy is assigned to an empirical measure in the finite-rank argument.

Remove the harmless rank-independent physical normalization and factor $|1-c^2|^{-2}$, and denote the positive absolute shape insertion by

$$
\mathcal J_N(c)=e^{N^2\operatorname{Re}S(c)}
\int\exp\{X^*H(c)X+2N\operatorname{Re}(\tau(c)^*X)\}\,d\sigma_N.
\tag{8}
$$

Here $\sigma_N$ is the actual positive centered coarea measure, including its trace constraint and coarea factor. For a reference source $t$, put

$$
Q_c=U_aQ_dU_a^*,\qquad
t_c=U_a\{t+(Q_d-I)b\},
\tag{9}
$$

$$
\mathcal K_N(c,\zeta;t)=
\exp\!\left\{N^2\left[
\operatorname{Re}S(d)-|\zeta|^2+2\operatorname{Re}(t^*b)
+b^*(Q_d-I)b\right]\right\}
\int e^{X^*Q_cX+2N\operatorname{Re}(t_c^*X)}\,d\sigma_N.
\tag{10}
$$

Set $t_\zeta=\tau(d)+\sqrt6\,\zeta u$. Then

$$
\boxed{
\mathcal J_N(c)=\frac{N^2}{\pi}\int_{\mathbb C}
\mathcal K_N(c,\zeta;t_\zeta)\,d^2\zeta.
}
\tag{11}
$$

Indeed the scalar/source transport identities of batch 50 and (7) separate the full physical insertion into its $Q_d$ part and $\exp(6N^2|u^*z|^2)$. Apply the elementary identity

$$
e^{6N^2|u^*z|^2}
=\frac{N^2}{\pi}\int_{\mathbb C}
\exp\!\left\{N^2\left[-|\zeta|^2
+2\sqrt6\operatorname{Re}(\bar\zeta u^*z)\right]\right\}\,d^2\zeta.
\tag{12}
$$

All integrands in this representation are nonnegative, so Tonelli's theorem applies directly. Equation (11) concerns the absolute physical insertion and the original centered coarea measure. It introduces no Gaussian replacement for that measure.

## Uniform localization to a fixed disk

For every positive probability measure $\nu$ on the circle,

$$
|u^*z|=\left|\int h_u(w)\,d\nu(w)\right|
\le M,\qquad
h_u(w)=\sum_{k=1}^{15}\frac{\bar u_kw^k}{\sqrt{k}},
\qquad M:=\sum_{k=1}^{15}\frac{|u_k|}{\sqrt{k}}.
\tag{13}
$$

The outward scalar evaluation in the certificate gives

$$
M\le1.0761526741180822,\qquad
\sqrt6M\le2.6360249369209300,\qquad
(3-\sqrt6M)^2>\frac18.
\tag{14}
$$

For fixed shape, completing the square in (12) shows that its normalized $\zeta$ distribution has density

$$
\frac{N^2}{\pi}e^{-N^2|\zeta-\sqrt6u^*z|^2}.
\tag{15}
$$

Thus the fraction of that integral outside $|\zeta|\le R$, with $R>\sqrt6M$, is at most $e^{-N^2(R-\sqrt6M)^2}$. This estimate holds pointwise for every empirical shape and does not require an estimate of its physical weight. Integrating the positive weight gives, with

$$
\mathcal J_N^{(3)}(c)=\frac{N^2}{\pi}\int_{|\zeta|\le3}
\mathcal K_N(c,\zeta;t_\zeta)\,d^2\zeta,
\tag{16}
$$

the exact finite-rank inequalities

$$
\boxed{
(1-e^{-N^2/8})\mathcal J_N(c)
\le\mathcal J_N^{(3)}(c)\le\mathcal J_N(c).
}
\tag{17}
$$

The disk and relative error are uniform over the entire outer interval $4/5\le r<1$. Positivity of the transported probability measure is the only shape input to this localization. In particular, no estimate of a large-$|\zeta|$ variational pressure is needed.

## Positive support function with exact centering

Write

$$
(v_a)_k=\sqrt{k}(1-a^2)a^{k-1},\qquad
v_a^*z=a.
\tag{18}
$$

By batch 50, the latter condition is exactly the original condition $y_1=0$. Equivalently $\int M_{-a}(w)\,d\nu(w)=0$.

For any analytic source $\ell$, define the support function over positive probability measures satisfying this constraint by

$$
h_a(\ell)=\sup_{\nu\ge0,\ \nu(\mathbb T)=1,\ \int M_{-a}\,d\nu=0}
2\operatorname{Re}(\ell^*z),\qquad
h_\ell(w)=\sum_{k\ge1}\frac{\bar\ell_kw^k}{\sqrt{k}}.
\tag{19}
$$

It has the exact scalar dual

$$
\boxed{
h_a(\ell)=\inf_{\gamma\in\mathbb C}\;
\max_{|w|=1}2\operatorname{Re}\{h_\ell(w)-\bar\gamma M_{-a}(w)\}.
}
\tag{20}
$$

Every choice of $\gamma$ gives the upper bound immediately by integration. Equality follows from the supporting-hyperplane theorem for the compact convex set of pairs

$$
\left(\int M_{-a}\,d\nu,\;\int2\operatorname{Re}h_\ell\,d\nu\right).
$$

The origin is interior to the attainable first-coordinate disk because $M_{-a}$ maps the circle onto itself. The upper boundary therefore has a finite supporting slope at the origin, which supplies $\gamma$. If the support function is restricted to measures with finite logarithmic energy, its value is unchanged: pull back to a centered measure, smooth by the Poisson kernel, then push forward by $M_a$. This preserves the exact centering condition and converges weakly; $h_\ell$ is continuous.

Consequently, for any analytic trial source $t$, the exact pointwise bound

$$
2\operatorname{Re}\{(t_\zeta-t)^*z\}\le h_a(t_\zeta-t)
\tag{21}
$$

uses the full positive-measure constraint. It is not limited to a covariance bound obtained from one selected Gram matrix.

## Actual stable finite-rank upper bound

Apply (21) to the original coarea integrand in (10). This gives

$$
\mathcal K_N(c,\zeta;t_\zeta)
\le e^{N^2h_a(t_\zeta-t)}\mathcal K_N(c,\zeta;t).
\tag{22}
$$

The original centered compression of $Q_c$ has upper bound $9I/10$. Its analytic coefficients and those of $t_c$ satisfy the weighted summability hypotheses of [the negative-quadratic centered Haar inequality](one-nome-negative-quadratic-rate-47.md). That actual finite-rank inequality applies to $Q_c,t_c$ and retains all negative directions in the resolvent rate.

Completing the square in the reference coordinate, with the single affine constraint (18), expresses its scalar-plus-resolvent rate as

$$
\boxed{\begin{aligned}
\Psi(a,d,\zeta;t)
={}&\operatorname{Re}S(d)-|\zeta|^2+h_a(t_\zeta-t)
+t^*A_d^{-1}t\\
&-\frac{|a-v_a^*A_d^{-1}t|^2}{v_a^*A_d^{-1}v_a}.
\end{aligned}}
\tag{23}
$$

In detail, the last two terms are the maximum of $2\operatorname{Re}(t^*z)-z^*A_dz$ over $v_a^*z=a$. Transport by (7) makes this precisely the centered quadratic maximum associated with (9)–(10). Positivity has already entered through (21); the stable Gaussian comparison is applied only after that pointwise inequality.

For compact sets of centers and $\zeta$, and trial sources with uniformly bounded analytic coefficient norms, there is a finite constant $C$, independent of $N$, such that

$$
\boxed{
\mathcal K_N(c,\zeta;t_\zeta)\le C N^4 e^{N^2\Psi(a,d,\zeta;t)}.
}
\tag{24}
$$

The constant contains the determinant bound for the positive part of the actual trace-class centered compression of $Q_c$, as well as the weighted coefficient sums needed for the centered coarea comparison. It does not contain a determinant of $9I/10$. The inverse in (23) is the complete inverse; finite principal inverses require the usual certified residual and tail estimate.

This proves a usable family of actual upper bounds for every analytic choice of $t$ and every upper certificate for (20). It does not need an assumption that an infinite-dimensional optimal trial source is attained. Finite analytic trial sources or the analytic images of finite vectors under $A_d$ are admissible.

## Finite certificate and remaining optimization

The companion [positive-moment certificate hierarchy](one-nome-positive-moment-certificate-hierarchy-51.md) gives a convergent implementation of this stable positivity problem after transport back to the original centered coordinate. A finite Toeplitz moment constraint and a concave quadratic maximum retain all positivity constraints through the selected degree. Its supporting source, together with an explicit trigonometric-polynomial certificate and the analytic coefficient tail, yields an actual finite-rank upper bound of the form (24). That construction can use the image of a finite vector under the complete stable operator as the trial source, avoiding a numerical approximation to the full inverse in (23).

For a fixed $\gamma$, the circle maximum in (20) can be bounded by an analytic coefficient truncation with its full absolute tail. If the retained $h_\ell$ is a polynomial of degree $L$, a proposed bound $B$ is equivalent on the circle to

$$
|1-aw|^2\left[B-2\operatorname{Re}\{h_\ell(w)-\bar\gamma M_{-a}(w)\}\right]\ge0.
\tag{25}
$$

The left side is a real trigonometric polynomial of degree at most $L+1$. A positive semidefinite Fejér–Riesz Gram certificate or an outward circle interval bound verifies (25); omitted analytic coefficients are included before forming $B$. Finite patches in $(a,d,\zeta)$ can use different trial sources and different $\gamma$, provided their bounds are uniform on each patch.

If such certificates prove $\Psi\le-\delta<0$ throughout a compact radial interval and $|\zeta|\le3$, then (17), (24), and the disk area give

$$
\mathcal J_N(c)\le
\frac{9C N^6}{1-e^{-N^2/8}}e^{-\delta N^2}.
\tag{26}
$$

The bounded physical normalization, center Jacobian, and $|1-c^2|^{-2}$ can be included when integrating over that compact radial interval. Analytic coefficient bounds for the transported sources need not remain uniform as $a\to1$; the established separate boundary estimate remains relevant there. This restriction does not affect the uniform disk localization (17).

The new completed result is the full outer spectral-index bound, a uniform stable gap after removing one explicit complex moment, and the exact finite-rank reduction (17), (23)–(24). The positivity-constrained compact optimization has not been evaluated in this note. No new negative center band, complete center cover, physical pressure limit, or charge-window conclusion follows without that further estimate.
