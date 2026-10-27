# Certified finite frozen-force panel

Date: 2026-10-27. Batch 62, baseline 8d73475. The exploration entry was read in full. The complete physical source has a certified finite frozen-force deformation on a Wasserstein-one neighborhood of the smooth trial density \((1+\cos t)/(2\pi)\). With the positive regularization \(\eta=10^{-5}\), time \(T=0.0048\), and neighborhood radius \(10^{-10}\), the surrogate energy decreases throughout the panel and its terminal upper bound is below \(0.692774<\log2\).

This is an application at the actual canonical phase, with all source tails and finite-rank factors retained. It bounds a specified portion of the globally deformed integral. The exterior contribution and the bound for the full index remain unresolved. The result uses a frozen initial force; no adaptive-gradient-flow continuation is asserted.

## Actual parameter and complete source

The [certificate script](one-nome-frozen-panel-certificate-62.py) and [outward interval data](one-nome-frozen-panel-certificate-62.json) use the exact parameters

\[
\begin{gathered}
\alpha=\frac{3209109977740863}{10^{16}},\qquad
\beta_1=\beta_2=\beta_3=-\frac{16732632256093569}{10^{16}},\\
\eta=\frac1{100000},\qquad T=\frac3{625},\qquad
\varpi=\frac2{125},\qquad \varepsilon=10^{-10}.
\end{gathered}
\tag{1}
\]

Here \(\varpi\) is a slope bound, distinct from the physical nome \(q\). The physical fugacities and scalar normalization are

\[
p=e^{-1/17+i\alpha},\qquad x_j=e^{-1+i\beta_j},\qquad
q=e^{-50/17+i(\beta_1+\beta_2+\beta_3-\alpha)},
\]
\[
f_m=1-\frac{\prod_j(1-x_j^m)}{(1-p^m)(1-q^m)},\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m},
\]
\[
K(z)=-e^{-iz}\theta(e^{iz};p)\theta(e^{iz};q)
\prod_{j=1}^3\Gamma_e(x_je^{iz};p,q)\Gamma_e(x_je^{-iz};p,q).
\tag{2}
\]

Thus \(K(z)=W(e^{iz})\) is the full unordered-pair factor. The phase choice does not replace the physical source by a first-mode model. The complete product is holomorphic for \(|\operatorname{Im}z|<1\), and its double collision zero is retained.

Use

\[
\ell_\eta(x,y)=\frac12\log(|K(x+iy)|^2+\eta^2),\qquad
a(t)=\ell_{\eta,y}(t,0),\qquad
p_\rho(t)=\int a(t-s)\,d\rho(s).
\tag{3}
\]

The force \(a\) is smooth, periodic, and odd. The distance \(W_1\) below uses geodesic distance on the real circle, measured in radians. Write
\[
d\rho_*(t)=\frac{1+\cos t}{2\pi}\,dt,\qquad
\mathcal N_\varepsilon=\{\rho:W_1(\rho,\rho_*)\le\varepsilon\}.
\]
All conclusions also hold on the union of rotations of this neighborhood.

## Exact global cycle and local frozen path

Choose a smooth odd real function \(g\) such that
\[
g(u)=u\quad(|u|\le4),\qquad |g(u)|\le5,\qquad |g'(u)|\le1.
\]
Such a function is obtained by smoothly decreasing its even derivative from one to zero between \(|u|=4\) and \(|u|=5\).

For original angles \(\theta_j\), let \(\rho_N=N^{-1}\sum_j\delta_{\theta_j}\), and define the whole-cycle homotopy

\[
p_j=p_{\rho_N}(\theta_j),\qquad
h_j=-g(p_j)+\frac1N\sum_k g(p_k),\qquad
\zeta_j(\tau)=\theta_j+i\tau h_j,\quad 0\le\tau\le T.
\tag{4}
\]

It is smooth, periodic, and permutation-equivariant. Antisymmetry of \(a\) gives \(\sum_jp_j=0\), and centering gives \(\sum_jh_j=0\). The SU constraint is therefore exact. A common real translation of all angles leaves \(h\) unchanged, so the center direction is preserved.

Every pair has imaginary difference at most
\(2T\|g\|_\infty\le0.048<1/17\). The complete homotopy therefore stays in the matter-pole-free tube and avoids every nonzero vector divisor as well. Ordinary collisions remain zeros of the complete product. The real part of the map is the identity, so every member of the homotopy is an embedded real graph. Stokes applied to the complete holomorphic top form gives exact equality with the original integral.

This global cycle argument uses the fixed moduli and the saturation bound, so it applies to every physical phase with those moduli. The quantitative neighborhood and energy certificate below applies only to the phase in (1).

Let \(A_j=\|a^{(j)}\|_\infty\) for \(j=1,2\). The original-angle derivative of \(p=(p_j)\) is a real symmetric complete-graph Laplacian:
\[
v^{\mathsf T}(D_\theta p)v
=\frac1N\sum_{j<k}a'(\theta_j-\theta_k)(v_j-v_k)^2,
\qquad \|D_\theta p\|_2\le A_1.
\]
Centering and \(|g'|\le1\) consequently imply

\[
\|D_\theta h\|_2\le A_1,\qquad
|\det(I+i\tau D_\theta h)|
\le(1+\tau^2A_1^2)^{N/2}.
\tag{5}
\]

The determinant estimate is Hadamard's inequality on the complex columns. It remains valid without symmetry of \(D_\theta h\). Its logarithm is \(O(N)\), uniformly in rank.

For the reference density, only the first sine coefficient of \(a\) survives the convolution. If
\[
a_1=\frac1\pi\int_0^{2\pi}a(t)\sin t\,dt,\qquad P=\frac{|a_1|}{2},
\]
then \(p_{\rho_*}(t)=(a_1/2)\sin t\). Kantorovich duality gives, for \(\rho\in\mathcal N_\varepsilon\),

\[
\|p_\rho-p_{\rho_*}\|_\infty\le A_1\varepsilon,\qquad
\|p_\rho'-p_{\rho_*}'\|_\infty\le A_2\varepsilon,
\]
\[
\|p_\rho\|_\infty\le P+A_1\varepsilon<4,\qquad
\operatorname{Lip}(p_\rho)\le L:=P+A_2\varepsilon,\qquad TL<\varpi.
\tag{6}
\]

The last two strict inequalities are certified for (1). Thus \(g\) is exactly the identity on the entire local configuration, and its mean is zero. On the neighborhood, the global cycle (4) agrees exactly with the frozen complete-force path
\[
\gamma_{\tau,\rho}(t)=t-i\tau p_\rho(t).
\]
No saturation error enters the local energy calculation.

## Exact energy derivative on the frozen path

Define

\[
E_\rho(\tau)=\frac12\iint
\ell_\eta(t-s,-\tau[p_\rho(t)-p_\rho(s)])\,d\rho(t)d\rho(s),
\]
\[
D_\rho=\int p_\rho(t)^2\,d\rho(t),
\qquad
Q_\rho(\tau)=\frac12\iint
\ell_{\eta,yy}(t-s,-\tau[p_\rho(t)-p_\rho(s)])
[p_\rho(t)-p_\rho(s)]^2\,d\rho(t)d\rho(s).
\tag{7}
\]

Differentiation under these smooth finite integrals gives

\[
E_\rho'(0)=-D_\rho,\qquad E_\rho''(\tau)=Q_\rho(\tau).
\tag{8}
\]

The second identity belongs to the frozen path. It has no additional acceleration term from an evolving force.

The reference quantities are one-dimensional integrals. With \(E_*=E_{\rho_*}(0)\), \(D_*=D_{\rho_*}=P^2/2\), and \(Q_*=Q_{\rho_*}(0)\),

\[
E_*=\frac1{4\pi}\int_0^{2\pi}
\ell_\eta(d,0)\left(1+\frac12\cos d\right)\,dd,
\]
\[
\frac{Q_*}{D_*}
=\frac1{2\pi}\int_0^{2\pi}
2\sin^2(d/2)\left(\frac54+\frac12\cos d\right)
\ell_{\eta,yy}(d,0)\,dd.
\tag{9}
\]

The collision weight is included before interval integration. The certificate obtains tight enclosures by combining the exact unregularized first two source modes with positive bounds on the regularization corrections. This does not discard higher physical modes.

## Weighted cone bound

Use the shortest representative \(d\in[-\pi,\pi]\) of a real pair difference. Every local pair in (6) lies in the cone \((d,sd)\), \(|s|\le\varpi\). Let \(b=\ell_{\eta,yy}\), and certify

\[
\begin{aligned}
B_2&\ge\sup_{d,|s|\le\varpi}|d^2b(d,sd)|,\\
B_{2d}&\ge\sup_{d,|s|\le\varpi}
\left|\partial_d[d^2b(d,sd)]\right|_{\text{fixed }s},\\
B_3&\ge\sup_{d,|s|\le\varpi}|d^3b_y(d,sd)|.
\end{aligned}
\tag{10}
\]

In the middle expression the derivative is
\(2db+d^2(b_x+sb_y)\). The ordinary collision is removable in the weighted quantities. Moreover, \(\varpi\pi<1/17\), so this entire cone has no nonzero vector contact. These statements concern the actual certified cone, not an assumed cancellation at a translated divisor.

Taking a single maximum \(B_3\) is unnecessarily expensive in the time estimate. Let
\[
M_3(d)\ge\sup_{|s|\le\varpi}|d^3b_y(d,sd)|.
\]
The one-dimensional averaged bound used in the certificate is

\[
I_3\ge\frac1{2\pi}\int_{-\pi}^{\pi}
M_3(d)\left|\frac{2\sin(d/2)}d\right|^3
\left[\frac4{3\pi}\left(1+\frac12\cos d\right)+\frac2{5\pi}\right]\,dd.
\tag{11}
\]

The bracket is the exact mean of
\(|\cos((t+s)/2)|^3\) against the two reference densities at fixed difference \(d\). It follows by using
\(\langle|\cos m|^3\rangle=4/(3\pi)\) and
\(\langle|\cos m|^3\cos2m\rangle=4/(5\pi)\).
Therefore

\[
|Q_{\rho_*}(\tau)-Q_*|
\le\frac{\tau}{2}P^3I_3,\qquad 0\le\tau\le T.
\tag{12}
\]

This averages the narrow regions of large vector curvature before bounding the time variation. The complete product remains inside the bound.

## Wasserstein neighborhood error

The initial dissipation differs from its reference value by at most

\[
|D_\rho-D_*|\le R_D,\qquad
R_D=2P(P+A_1)\varepsilon+A_1^2\varepsilon^2.
\tag{13}
\]

To control curvature at positive time, put
\[
u_\rho(t,s)=\frac{p_\rho(t)-p_\rho(s)}d,\qquad
C(d,s)=d^2b(d,sd),\qquad
F_\tau(d,u)=\frac12C(d,-\tau u)u^2.
\]
The bounds (6) and (10) imply
\[
|\partial_uF_\tau|\le B_2L+\frac{\tau}{2}B_3L^2,
\qquad
|\partial_dF_\tau|\le\frac12B_{2d}L^2.
\]
For the reference sinusoid, each endpoint derivative of its divided difference has modulus at most \(P/2\). Applying these estimates first to the change of force and then to the change of measure gives the uniform bound

\[
|Q_\rho(\tau)-Q_{\rho_*}(\tau)|\le R_Q,
\]
\[
R_Q=\varepsilon\left[
P^2(B_{2d}+B_2)+\frac T2 B_3P^3
+\left(B_2L+\frac T2B_3L^2\right)A_2\right],
\qquad0\le\tau\le T.
\tag{14}
\]

Only third derivatives of the pair function enter. A large derivative constant here shrinks the neighborhood radius; it does not multiply the reference time error in (12). The divided-difference proof is valid on each shortest-arc branch. At the branch boundary the actual pair kernel is continuous, so the same Lipschitz estimate holds on the circle.

Finally, with \(L_E=\|\ell_{\eta,x}(\cdot,0)\|_\infty\),
\[
E_\rho(0)\le E_*+L_E\varepsilon.
\]
Integrating (8), (12), and (14) yields the direct panel bounds

\[
\boxed{\begin{aligned}
E_\rho(\tau)\le{}&
E_*+L_E\varepsilon-\tau(D_*-R_D)
+\frac{\tau^2}{2}(Q_*+R_Q)
+\frac{\tau^3}{12}P^3I_3,\\
E_\rho'(\tau)\le{}&
-D_*+R_D+\tau(Q_*+R_Q)
+\frac{\tau^2}{4}P^3I_3,
\qquad0\le\tau\le T.
\end{aligned}}
\tag{15}
\]

The derivative majorant is convex in time, so its maximum on the panel is at an endpoint. These bounds do not require the curvature to remain negative throughout the panel.

## Completed interval application

The certificate uses 128-bit Arb arithmetic, 1,035 real cells, four slope cells, 256 vector-product factors, and 32 fast-source modes. Every omitted factor and source mode is included through an outward tail bound. The collision is factored algebraically before weighted derivatives are evaluated. The data include a lower bound
\(|K(x)/x^2|>4000\) for \(|x|\le10^{-3}\), which gives the collision energy correction
\[
\frac3{4\sqrt2}\sqrt{\frac{\eta}{4000}}.
\]
The remaining regularization corrections are bounded by positive one-dimensional interval integrals.

Some convenient outward-rounded bounds from the completed data are:

| Quantity | Certified bound |
|---|---:|
| \(P\) | \(<3.269509\) |
| \(A_1\) | \(<229.741\) |
| \(A_2\) | \(<13494707\) |
| \(L_E\) | \(<49485\) |
| \(B_2\) | \(<101.594\) |
| \(B_{2d}\) | \(<139312\) |
| \(B_3\) | \(<985.470\) |
| \(I_3\) | \(<133.018\) |
| \(E_*\) | \(<0.718468025\) |
| \(D_*\) | \(>5.34483\) |
| \(Q_*\) | \(<-8.078\) |
| \(R_D\) | \(<1.523654\times10^{-7}\) |
| \(R_Q\) | \(<0.482724\) |

The full-precision enclosures, rather than the rounded table, are used in (15). All required consistency, tube, contact, descent, and terminal-energy checks pass. They prove

\[
\boxed{\qquad
E_\rho'(\tau)<-5.3448\quad(0\le\tau\le T),\qquad
E_\rho(T)<0.6927732<\log2
\quad(\rho\in\mathcal N_\varepsilon).
\qquad}
\tag{16}
\]

The outward terminal enclosure in the data is
\([0.6927731\pm4.30\times10^{-8}]\).
It lies more than \(3.73\times10^{-4}\) below \(\log2\).
Uniform concavity in the stronger form
\(Q_\rho(\tau)\le-D_\rho/4\) was not certified; that optional test fails. Its associated conditional terminal expression is not used in (16). The direct cubic remainder and the negative derivative majorant establish the stated result.

This crosses the [single-global-curvature certificate floor](one-nome-global-curvature-obstruction-61.md) for this neighborhood. It does not contradict that floor: (15) retains the actual signed reference curvature, its finite time variation, and the neighborhood error.

## Actual finite-rank contribution

Apply the global homotopy (4) to the complete physical integral before splitting its parameter domain. Let \(\mathcal A_N\) be the set of original configurations whose empirical measure lies in the union of rotations of \(\mathcal N_\varepsilon\). Denote the resulting deformed contribution by \(\mathcal I_{N,\mathrm{near}}(T)\). This definition gives the exact decomposition
\[
\mathcal I_N=\mathcal I_{N,\mathrm{near}}(T)
+\mathcal I_{N,\mathrm{far}}(T).
\]
It does not identify a separately restricted original integral with the restricted deformed one.

The empirical diagonal is exact:
\[
\sum_{j<k}\ell_\eta(\zeta_j-\zeta_k)
=N^2E_{\rho_N}(T)-\frac N2\log\eta.
\]
Using (5), (16), and the normalized volume bound of the parameter domain proves

\[
\boxed{\quad
|\mathcal I_{N,\mathrm{near}}(T)|
\le\frac{|\mathcal C|^{N-1}}{N!}
(1+T^2A_1^2)^{N/2}
\exp\left[0.692774\,N^2-\frac N2\log\eta\right].
\quad}
\tag{17}
\]

The constant \(0.692774\) is a conservative rational rounding of the certified terminal bound. The scalar normalization, factorial, collision self-term, and full Jacobian are retained. The neighborhood contains empirical measures for sufficiently large rank: symmetric quantile approximations of \(\rho_*\) converge in \(W_1\) and can obey the SU constraint exactly. Thus the statement covers a genuine family of finite-rank configurations, not just the smooth reference trajectory.

The same whole-cycle identity holds with a holomorphic insertion. In particular the complete coarea factor remains \(N^2-P_2P_{-2}\). On the globally saturated cycle its modulus is at most
\(N^2(1+e^{4T\|g\|_\infty})\), which can be appended to (17). No insertion is replaced by a positive conditional density.

The remaining limitation is concrete. The exterior term in (17)'s decomposition has no bound supplied by this panel, and the local rate \(0.692774\) is still above the gravitational comparison value \(0.306827\). Further deformations or a separate exterior estimate are needed for a full-index conclusion. The completed application establishes an actual finite positive-regularization panel with uniform descent, a specified Wasserstein neighborhood, and a terminal complete-product upper rate below the previous global-curvature floor.
