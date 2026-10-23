# Full signed fixed real-source free energy

Date: 2026-10-23. This note proves global localization and noncancellation for the complete canonical scalar integral at every sufficiently large fixed positive real source. A bounded analytic remainder is retained throughout. The argument improves the joint limit in [the strong-source boundary note](finite-beta-strong-source-boundary-30.md): the source parameter need not grow with rank. The new global estimate expands only the outlier rows and columns of the exact Cauchy determinant. It therefore retains the Vandermonde cancellation among the particles in the local arc, while every outlier costs only a polynomial in the regulator.

The result concerns the scalar conditional integral. It does not perform the physical Gaussian source average, prove a fixed complex-source sector, or establish the proposed physical pressure. The derivation below has not undergone separate independent review.

## Definition

Fix

\[
\alpha=\frac{2\pi}{5},\qquad \zeta=e^{i\alpha},\qquad
q=q_N=\zeta e^{-\delta_N},\qquad \delta_N=\frac{\beta}{N^2},\qquad \beta>0.
\tag{1}
\]

Let \(g>0\) be real. Let \(h_N\) be holomorphic in a fixed annulus about the unit circle, with a uniform bound there. Write

\[
\eta_N(\theta)=h_N(e^{i\theta}),\qquad
\sup_{N,\theta\in\mathbb R}|\eta_N^{(j)}(\theta)|\le H_j,
\quad j=0,1,2.
\tag{2}
\]

The derivative bounds follow from the annulus hypothesis after reducing the annulus once. No Fourier truncation of \(h_N\) is made, and \(h_N\) need not converge as \(N\) grows.

The normalized canonical coefficient is

\[
F_N(g,h_N)
=\frac{e_N\!\left(D_qT\!\left(e^{Ng(z+z^{-1})+h_N(z)}\right)\right)}{e_N(D_q)},
\qquad
e_N(D_q)=\frac{q^{N(N-1)/2}}{(q;q)_N}.
\tag{3}
\]

Use normalized angular measure \(dm(\theta)=d\theta/(2\pi)\), and set

\[
K_q(\theta,\phi)=\frac{1}{1-qe^{i(\theta-\phi)}}.
\tag{4}
\]

The exact canonical Fredholm formula is

\[
F_N(g,h_N)
=\frac{(q;q)_Nq^{-N(N-1)/2}}{N!}
\int_{[-\pi,\pi]^N}
\det[K_q(\theta_i,\theta_j)]_{i,j=1}^N
e^{\sum_i(2Ng\cos\theta_i+\eta_N(\theta_i))}
\prod_i dm(\theta_i).
\tag{5}
\]

This is the same canonical identity used in [the thermal source gauge](finite-beta-thermal-source-gauge-30.md). All estimates below concern this finite coefficient directly.

Choose once and for all

\[
0<a<\frac\alpha4,\qquad b=\frac a4,\qquad I=[-a,a],\qquad I_b=[-b,b].
\tag{6}
\]

For \(|x|\le2a\), define

\[
D_q(x)=(1-qe^{ix})(1-qe^{-ix}),\qquad
A_q(x)=\frac{4\sin^2(x/2)}{x^2}\frac{(1-q)^2}{D_q(x)},
\qquad A_q(0)=1.
\tag{7}
\]

At the fifth root,

\[
\boxed{
A_\zeta(x)=\frac{4\sin^2(x/2)}{x^2}
\frac{1-\cos\alpha}{\cos x-\cos\alpha}>0,
\qquad |x|\le2a.
}
\tag{8}
\]

The apparent singularity at zero is removable. The Cauchy determinant identity gives, for every \(m\le N\),

\[
\det[K_q(\theta_i,\theta_j)]_{i,j=1}^m
=q^{m(m-1)/2}(1-q)^{-m^2}
\prod_{i<j}(\theta_i-\theta_j)^2A_q(\theta_i-\theta_j).
\tag{9}
\]

Throughout this proof, the source in every lower-rank auxiliary integral remains \(Ng\), and its regulator remains \(q_N\). Define the unnormalized positive core integral

\[
Z_m=\int_{I^m}|\det[K_q(\theta_i,\theta_j)]_{i,j=1}^m|
e^{\sum_i(2Ng\cos\theta_i+\Re\eta_N(\theta_i))}\prod_i dm(\theta_i),
\qquad Z_0=1.
\tag{10}
\]

Constants below may depend on \(a,\beta\) and the bounds in (2), but are independent of \(N,m,k\) and \(g\).

## Core insertion

There is a constant \(C\) such that

\[
\boxed{
\frac{Z_m}{Z_N}
\le \exp\!\left[-2Ng(N-m)\cos b+CN(N-m)\right],
\qquad 0\le m\le N.
}
\tag{11}
\]

To prove this, insert one angular variable \(t\) into a configuration of \(s-1\) core particles. The quotient of the determinant moduli is exactly

\[
\frac{|q|^{s-1}}{|1-q|}
\prod_{j=1}^{s-1}
\frac{|e^{it}-e^{i\theta_j}|^2}{|D_q(t-\theta_j)|}.
\tag{12}
\]

On the core, \(|D_q|\le4\), and chord distance is bounded below by a fixed positive multiple of angular distance. Also \(|q|^{s-1}\ge e^{-\beta}\). Restrict the inserted variable to \(I_b\). Its source is at least \(2Ng\cos b-H_0\). The remaining integral contains the squared modulus of a monic polynomial of degree \(d=s-1\).

The minimum squared \(L^2([-b,b],dt)\) norm of such a polynomial is the monic Legendre norm

\[
\frac{2^{2d+1}b^{2d+1}}{(2d+1)\binom{2d}{d}^2}
\ge \frac{2b^{2d+1}}{(2d+1)4^d}.
\tag{13}
\]

It is bounded below by \(e^{-C(s+1)}\). Consequently

\[
Z_s\ge e^{2Ng\cos b-CN}Z_{s-1},\qquad 1\le s\le N.
\tag{14}
\]

Iteration proves (11). This estimate preserves the complete core interaction and avoids comparing the whole integral to a Gaussian with an error proportional to \(N^2\).

## Cauchy minor reduction

Suppose a configuration has \(k\) outliers in \(I^c\), with index set \(O\), and \(n=N-k\) core particles, with index set \(C\). First expand the determinant along the rows \(O\). A selected column set \(J\) has size \(k\). Put

\[
J_C=J\cap C,\qquad \ell=|J_C|,\qquad L=O\setminus J,
\qquad |L|=\ell.
\tag{15}
\]

Expand the remaining determinant along its outlier columns \(L\), selecting a core row set \(B\subset C\) with \(|B|=\ell\). Each resulting term, up to sign, is

\[
\det K_{O,J}\;\det K_{B,L}\;\det K_{C\setminus B,C\setminus J_C}.
\tag{16}
\]

Let

\[
U=B\cup J_C,\qquad K=|U|\le2k,\qquad T=C\setminus U.
\tag{17}
\]

The last determinant is generally not a principal minor. Nevertheless the Cauchy formula gives

\[
\boxed{
|\det K_{C\setminus B,C\setminus J_C}|
\le e^{CNk}|\det K_{T,T}|.
}
\tag{18}
\]

Here is the pointwise cancellation behind (18). For row and column sets \(R,S\) of equal size \(p\), with \(z_j=e^{i\theta_j}\),

\[
|\det K_{R,S}|
=|q|^{p(p-1)/2}
\frac{|\Delta(z_R)\Delta(z_S)|}{\prod_{r\in R,s\in S}|z_s-qz_r|}.
\tag{19}
\]

The two Vandermondes in (19) contain the factor \(|\Delta(z_T)|^2\), which cancels exactly against the corresponding principal minor. Every remaining numerator difference is at most \(2\). Every remaining denominator is bounded below by a fixed positive constant, because both endpoints are in \(I\) and \(2a<\alpha\). There are \(O(Nk)\) extra factors. The quotient of the powers of \(|q|\) is at most one. This proves (18), including by continuity at coincident core points.

Only at most \(2k\) core particles have been removed. In particular, no expansion over permutations of the remaining \(N-O(k)\) core particles has been taken.

## Global kernel graph

Expand the first two determinants in (16) into their permutations. A kernel factor is drawn as an edge from its row index to its column index. Every outlier has exactly one incoming edge and one outgoing edge. Every removed core vertex has at most one incoming and at most one outgoing edge. No edge meets \(T\).

The graph is therefore a disjoint union of paths and directed cycles. It has \(k+\ell\le2k\) edges. Every cycle contains an outlier, so it has at most \(k\) cycles.

The global estimates, valid on the entire circle, are

\[
\sup_{\theta,\phi}|K_q(\theta,\phi)|\le C\delta_N^{-1},
\qquad
\sup_\phi\int|K_q(\theta,\phi)|\,dm(\theta)
\le C\log(e/\delta_N).
\tag{20}
\]

The same integral bound holds with the other variable fixed. It follows directly from

\[
|1-re^{it}|^2=(1-r)^2+4r\sin^2(t/2),\qquad r=e^{-\delta_N}.
\tag{21}
\]

Integrate a path from one endpoint, using the integral bound once per edge. For a cycle, bound one edge by the supremum in (20), and integrate the remaining path. Extending the domains of the removed variables to the full circle can only increase these positive integrals. Thus every graph contributes at most

\[
(C\delta_N^{-1})^k\,[C\log(e/\delta_N)]^{2k}.
\tag{22}
\]

This is the needed regulator estimate. Its logarithm is \(O(k\log N)\); it is not \(O(Nk\log N)\). No partition into five root-centered arcs, and no exclusion of poles at boundaries of such a partition, is used.

## Global outlier suppression

On the removed core variables, the source is at most \(2Ng+H_0\) per particle. On every outlier it is at most \(2Ng\cos a+H_0\). Keep the source and determinant of the \(N-k-K\) particles in \(T\) exactly.

The choices in the two Laplace expansions, the permutation expansions of their cross minors, and the choice of outlier labels contribute at most \(N^{Ck}C^k\) terms. Combining (11), (18), and (22), the absolute integral over all configurations with exactly \(k\) outliers, divided by \(Z_N\), is bounded by a sum of terms of the form

\[
\exp\!\left\{
2Ng\left[k\cos a+K-(k+K)\cos b\right]
+CNk+Ck\log N
\right\},\qquad K\le2k.
\tag{23}
\]

Absorb the number of values of \(K\) into the last term. Define

\[
d_a=3\cos b-2-\cos a>0.
\tag{24}
\]

The strict inequality follows from \(b=a/4\) and \(a<\alpha/4<1\); for example, \(1-\cos a\ge a^2/3\) and \(1-\cos(a/4)\le a^2/32\) suffice. Since \(1-\cos b>0\), the largest source expression in (23) occurs at \(K=2k\). Hence the bound becomes

\[
\exp\!\left[-(2gd_a-C)Nk+Ck\log N\right].
\tag{25}
\]

Choose a fixed \(g\) sufficiently large that \(2gd_a>C\). Summing over \(1\le k\le N\) gives constants \(c_g>0\) and \(N_0\) such that

\[
\boxed{
\int_{[-\pi,\pi]^N\setminus I^N}
|\det K_q|\,
e^{\sum_i(2Ng\cos\theta_i+\Re\eta_N(\theta_i))}
\prod_i dm(\theta_i)
\le e^{-c_gN}Z_N,
\qquad N\ge N_0.
}
\tag{26}
\]

This is a relative bound for the complete global complement, including configurations with one outlier and configurations near any scalar root pole. Its proof uses no local saddle expansion.

## Phase concentration

It remains to compare the signed core integral with \(Z_N\). On the core, choose \(\log A_q\) by continuation from the positive function \(A_\zeta\). Uniform analyticity and separation from the pair poles give

\[
\|\log A_q-\log A_\zeta\|_{C^2([-2a,2a])}\le C_a\delta_N.
\tag{27}
\]

Let \(\nu_N\) be the probability measure proportional to the positive core integrand in (10). Define its nonconstant phase

\[
\Phi_N(\boldsymbol\theta)
=\sum_i\Im\eta_N(\theta_i)
+\sum_{i<j}\Im\log A_q(\theta_i-\theta_j).
\tag{28}
\]

Both the density and \(\Phi_N\) are symmetric. Restricting to the ordered chamber \(-a<\theta_1<\cdots<\theta_N<a\) therefore does not change the variance of \(\Phi_N\). This chamber is convex. Up to an additive constant, its negative log density is

\[
V_N=-2Ng\sum_i\cos\theta_i-\sum_i\Re\eta_N(\theta_i)
-2\sum_{i<j}\log|\theta_i-\theta_j|
-\sum_{i<j}\log|A_q(\theta_i-\theta_j)|.
\tag{29}
\]

The logarithmic repulsion has positive semidefinite Hessian. The last, smooth pair term has Hessian bounded below by \(-C_aNI\), because \(\sum_{i<j}(v_i-v_j)^2\le N\sum_i v_i^2\). Consequently

\[
\nabla^2V_N\ge\lambda_N I,
\qquad
\lambda_N=2Ng\cos a-C_aN-H_2.
\tag{30}
\]

For sufficiently large fixed \(g\), this is positive and of order \(Ng\). The Brascamp–Lieb variance inequality on a convex domain gives

\[
\operatorname{Var}_{\nu_N}(\Phi_N)
\le\lambda_N^{-1}\mathbb E_{\nu_N}|\nabla\Phi_N|^2.
\tag{31}
\]

The convex-domain version follows from the Euclidean weighted case of Theorem 1.2(1) in [Kolesnikov–Milman, *Brascamp–Lieb type inequalities on weighted Riemannian manifolds with boundary*](https://arxiv.org/pdf/1310.2526). For this ordered chamber, first restrict to convex chambers with a positive minimum gap and rounded convex boundaries, and then exhaust the original chamber. The density and phase are smooth on each restricted chamber, the Hessian bound is uniform, and the bounded phase and its bounded gradient permit passage to the limit. Thus the collision boundary introduces no additional assumption.

By (27),

\[
|\nabla\Phi_N|^2\le N(H_1+C_aN\delta_N)^2,
\qquad
\operatorname{Var}_{\nu_N}(\Phi_N)
\le\frac{(H_1+C_a\beta/N)^2}{2g\cos a-C_a-H_2/N}.
\tag{32}
\]

Increase the fixed threshold for \(g\), if necessary, so the right side is at most \(1/2\) for all sufficiently large \(N\). Put \(m_N=\mathbb E_{\nu_N}\Phi_N\). Taylor's integral remainder and the centered first moment give

\[
\left|\mathbb E_{\nu_N}e^{i(\Phi_N-m_N)}-1\right|
\le\frac12\operatorname{Var}_{\nu_N}(\Phi_N)
\le\frac14.
\tag{33}
\]

Thus the signed core integral has modulus at least \(3Z_N/4\). In particular, a bounded analytic complex remainder cannot cancel its leading exponential size. Also

\[
|m_N|\le NH_0+C_a\delta_NN^2=O(N).
\tag{34}
\]

The proof uses concentration at sufficiently large real \(g\), rather than a central limit theorem or an assumption that the phase is pointwise small.

## Exact signed normalization

Define the positive integral with the constant Cauchy factor removed,

\[
\mathcal B_N(g,h_N)
=\frac1{N!}\int_{I^N}
e^{\sum_i(2Ng\cos\theta_i+\Re\eta_N(\theta_i))}
\prod_{i<j}(\theta_i-\theta_j)^2|A_q(\theta_i-\theta_j)|
\prod_i dm(\theta_i).
\tag{35}
\]

Combining the exact phase in (9), (26), and (33) proves

\[
\boxed{
F_N(g,h_N)
=(q;q)_N(1-q)^{-N^2}\,
\mathcal B_N(g,h_N)\,e^{im_N}\,[1+\varepsilon_N],
\qquad
|\varepsilon_N|\le\tfrac12\operatorname{Var}_{\nu_N}(\Phi_N)+O(e^{-c_gN})<\tfrac13.
}
\tag{36}
\]

This is an identity with a bounded error, not a relative error asserted to vanish at fixed \(g\). It is sufficient for the free energy and proves nonvanishing of the complete signed coefficient for all sufficiently large ranks.

An explicit logarithm is fixed by

\[
\log F_N
=\sum_{j=1}^N\operatorname{Log}(1-q^j)
-N^2\operatorname{Log}(1-q)
+\log\mathcal B_N+im_N+\operatorname{Log}(1+\varepsilon_N).
\tag{37}
\]

The first logarithms are principal: \(\Re(1-q^j)>0\). The last is principal on the disk in (36). This specifies the phase, including the quadratic constant. Since

\[
\sum_{j=1}^N|\operatorname{Log}(1-q^j)|=O(N\log N),
\qquad m_N=O(N),
\tag{38}
\]

the exact reduction on the quadratic scale is

\[
\boxed{
\frac1{N^2}\log F_N(g,h_N)
=-\operatorname{Log}(1-\zeta)
+\frac1{N^2}\log\mathcal B_N(g,h_N)+o(1).
}
\tag{39}
\]

Moreover, replacing \(|A_q|\) by \(A_\zeta\) in (35) costs \(O(\delta_NN^2)=O(1)\) in its real logarithm, and deleting \(\Re\eta_N\) costs at most \(NH_0\). Therefore the limiting positive free energy, and hence the complete signed free energy, is independent of the bounded analytic remainder and of \(\beta\).

The outlier estimate itself also holds with \(g\) replaced by \(\Re g\). This does not prove a fixed complex-source sector: a complex local integral can be exponentially smaller than its modulus integral on the \(N^2\) scale. A complex extension requires preserving the local contour and its cancellations through the global argument.

## Variational formula and large-source expansion

Put \(r(x)=\log A_\zeta(x)\), real on \([-2a,2a]\). For probability measures on \(I\), define

\[
\mathcal E_g(\mu)
=2g\int\cos\theta\,d\mu(\theta)
+\iint\log|\theta-\phi|\,d\mu(\theta)d\mu(\phi)
+\frac12\iint r(\theta-\phi)\,d\mu(\theta)d\mu(\phi),
\qquad
P(g)=\sup_{\mu\in\mathcal P(I)}\mathcal E_g(\mu).
\tag{40}
\]

Measures of infinite negative logarithmic energy are allowed with value \(-\infty\). The compact logarithmic-gas Laplace principle gives

\[
\lim_{N\to\infty}\frac{\log\mathcal B_N(g,h_N)}{N^2}=P(g).
\tag{41}
\]

For completeness, the upper bound follows by replacing \(\log|\theta-\phi|\) by its truncation from below, applying the empirical-measure upper bound, and then removing the truncation. The diagonal correction is only \(O(N)\) at each fixed truncation. For the lower bound, approximate any finite-energy measure by a smooth density in the interior of \(I\), place the particles in small disjoint quantile boxes, and integrate there. The box volume costs \(O(N\log N)\), and the off-diagonal logarithmic energy converges to its double integral. The factors \(N!\) and \((2\pi)^N\) have subquadratic logarithms. The comparison following (39) removes the regulator drift and the complete bounded tail from this limit.

Thus the full signed coefficient, rather than only its local approximation, satisfies

\[
\boxed{
\lim_{N\to\infty}\frac1{N^2}\log F_N(g,h_N)
=-\operatorname{Log}(1-\zeta)+P(g),
\qquad g>g_0.}
\tag{42}
\]

Here \(g_0<\infty\) can be chosen to satisfy the explicit inequalities \(2g_0d_a>C\) in (25), positivity of (30), and the variance bound used in (33). These constants depend only on the fixed core and the uniform tail bounds. The logarithm is exactly the branch in (37); taking its real part gives the logarithmic modulus. This proves a fixed-source limit at every sufficiently large real \(g\), with no rank-dependent growth condition on \(g\).

The maximizing measure \(\mu_g\) is unique and even. One way to see uniqueness is to use the scalar root Fourier identity. For a signed measure \(\nu\) of total mass zero supported in \(I\), the quadratic part of (40), interpreted by Abel regularization, is

\[
\iint\log|\theta-\phi|\,d\nu(\theta)d\nu(\phi)
+\frac12\iint r(\theta-\phi)\,d\nu(\theta)d\nu(\phi)
=-\sum_{m\ge1}\frac{1-\cos(m\alpha)}m|\widehat\nu_m|^2.
\tag{43}
\]

Equality to zero would force every nonneutral Fourier coefficient to vanish. The measure would then be invariant under rotation by \(\alpha\), which is impossible for a nonzero measure supported on the shorter arc \(I\). Thus the energy is strictly concave on its finite-energy domain. Existence follows from compactness and upper semicontinuity. Reflection symmetry gives evenness.

We next obtain a controlled large-\(g\) expansion of the actual fixed-\(g\) limit. The equilibrium equation identifies \(\mu_g\) with the ordinary logarithmic equilibrium measure for the effective potential

\[
V_g(\theta)=-2g\cos\theta-\int r(\theta-\phi)\,d\mu_g(\phi),
\qquad
V_g''\ge\lambda_g:=2g\cos a-\|r''\|_\infty.
\tag{44}
\]

For large \(g\), this is strictly convex. Extend it evenly and convexly outside \(I\), preserving the lower bound \(\lambda_g\). An even strictly convex potential has one interval of support \([-R,R]\), whose endpoint condition is

\[
\frac1{2\pi}\int_{-R}^R
\frac{xV_g'(x)}{\sqrt{R^2-x^2}}\,dx=1.
\tag{45}
\]

In particular \(R\le2/\sqrt{\lambda_g}\). The support statement and condition (45) can be checked directly from the positive density
\[
\frac{\sqrt{R^2-x^2}}{2\pi^2}
\int_{-R}^R
\frac{V_g'(t)-V_g'(x)}
{(t-x)\sqrt{R^2-t^2}}\,dt:
\]
its Hilbert transform gives the equilibrium equation, positivity follows from convexity, and normalization gives (45). Since \(V_g'(x)x\ge\lambda_gx^2\), the radius bound follows. For sufficiently large \(g\), this support lies strictly inside \(I\); hence the extension and the hard endpoints have no effect. After \(x=\sqrt{2g}\,\theta\), the equilibrium support is therefore contained in one fixed compact interval.

Let \(\nu\) denote the rescaled measure. Uniformly on this fixed compact interval,

\[
\mathcal E_g(\mu)
=2g-\frac12\log(2g)
+\mathcal J_0(\nu)+\frac1g\mathcal J_1(\nu)+O(g^{-2}),
\tag{46}
\]

\[
\begin{aligned}
\mathcal J_0(\nu)
&=-\frac12\int x^2\,d\nu(x)
+\iint\log|x-y|\,d\nu(x)d\nu(y),\\
\mathcal J_1(\nu)
&=\frac1{48}\int x^4\,d\nu(x)
+\frac{r_2}{4}\iint(x-y)^2\,d\nu(x)d\nu(y),\\
r_2&=\frac1{4\sin^2(\alpha/2)}-\frac1{12}.
\end{aligned}
\tag{47}
\]

The unique maximizer of \(\mathcal J_0\) is the semicircle measure
\(d\nu_{\rm sc}(x)=(2\pi)^{-1}\sqrt{4-x^2}\,\mathbf1_{[-2,2]}dx\).
Its energy is \(-3/4\), and its second and fourth moments are \(1\) and \(2\).

The error remains \(O(g^{-2})\) after maximization, not merely \(o(g^{-1})\). Indeed monotone transport on the real line gives
\[
\mathcal J_0(\nu_{\rm sc})-\mathcal J_0(\nu)
\ge\frac12W_2(\nu,\nu_{\rm sc})^2.
\]
To check this, interpolate the monotone transport linearly: the logarithm of every pair distance is concave along this interpolation, and the quadratic potential supplies the displayed strict term. Since \(\nu_{\rm sc}\) maximizes \(\mathcal J_0\), the inequality follows by sending the interpolation parameter to zero. On the common compact support, \(\mathcal J_1\) is Lipschitz in \(W_2\). Maximizing \(-d^2/2+O(d/g)\), and using (46), changes the value beyond \(\mathcal J_1(\nu_{\rm sc})/g\) by at most \(O(g^{-2})\).

Finally,

\[
\mathcal J_1(\nu_{\rm sc})
=\frac1{24}+\frac{r_2}{2}
=\frac1{8\sin^2(\alpha/2)}
=\frac{5+\sqrt5}{20}.
\tag{48}
\]

Combining this with (42) gives the controlled expansion

\[
\boxed{
P(g)=2g-\frac12\log(2g)-\frac34
+\frac1{8\sin^2(\pi/5)\,g}+O(g^{-2}),
\qquad g\to+\infty.}
\tag{49}
\]

The order of limits in this statement is now the relevant one: first \(N\to\infty\) at each fixed real \(g>g_0\), then \(g\to+\infty\). The complete bounded analytic tail does not change this free energy. A fixed nonreal source and the physical Gaussian average are still outside the theorem.

## Regulator collar

The same full signed theorem holds for the larger class

\[
q_N=\zeta e^{-\delta_N},\qquad
c_*N^{-A}\le\delta_N\le\frac DN
\tag{50}
\]

for all sufficiently large \(N\), where \(c_*,A,D>0\) are fixed. In particular it holds at \(\delta_N=c/N\) for every fixed \(c>0\). The threshold \(g_0\) and the uniform constants may depend on the collar parameters and the analytic tail bounds. The limiting function \(P(g)\), its exact phase normalization, and expansion (49) are unchanged.

Indeed the insertion argument retains \(|q_N|^{s-1}\ge e^{-D}\). The kernel graph still costs only \(O(k\log N)\), because \(\log(1/\delta_N)=O(\log N)\). The phase-variance estimate becomes

\[
\operatorname{Var}_{\nu_N}(\Phi_N)
\le
\frac{(H_1+C_aN\delta_N)^2}
{2g\cos a-C_a-H_2/N}
\le
\frac{(H_1+C_aD)^2}
{2g\cos a-C_a-H_2/N}.
\tag{51}
\]

Thus a sufficiently large fixed real \(g\) again gives the same noncancellation bound. The mean phase is \(O(NH_0+\delta_NN^2)=O(N)\), and replacing \(|A_{q_N}|\) by \(A_\zeta\) costs \(O(\delta_NN^2)=O(N)\) in the positive logarithm. Finally \(|1-q_N^j|\ge1-e^{-\delta_N}\) and the polynomial lower bound in (50) give \(\sum_{j\le N}|\operatorname{Log}(1-q_N^j)|=O(N\log N)\). Every additional term is therefore subquadratic. Equations (26), (36), and (42) follow with adjusted constants, proving the corollary without changing the global contour or the complete bounded analytic remainder.
