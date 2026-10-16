# Mixed-wall boundary estimate

Date: 2026-10-17. The mixed-mass Ward equation has an untraced fixed-FI realization on the actual product completion of a compact near-wall core. A magnetic contour consisting of a central downward bridge, outward upward rays, and vertical tails retains the sharp leading growth $2\pi KH a_{\max}^2/\sqrt3$. Its FI dependence is Gaussian after the exact contact factor is included. The excess magnetic rank produced by releasing $r$ electric coordinates can therefore be compared with their endpoint decay $2\pi KrA_{\rm cut}^2/\sqrt3$, without replacing either leading coefficient by an unspecified constant.

The final section combines these fixed-FI inputs with the exact product-contour expansion, finite-rectangle high-FI estimate, dense exterior estimate, and overfilled-minor vanishing. It gives an upper bound for the actual compact mixed core, including unequal endpoint widths, when every light mass stays a fixed fraction inside the narrower endpoint. It does not assert that the completed core equals the compact core or that either is nonzero.

## Effective rank and physical mass

Let $w$ be the number of physical light-wall outliers and $f=3w$ the number of light flavors, with $p$ fundamentals and $q$ antifundamentals. Set

$$
p+q=f,\qquad \chi=p-q,\qquad
K=M-\frac f2,\qquad m=M-H,\qquad H\ge0.
$$

The integer $M$ is the degree of the complete Bethe polynomial. It need not equal the original gauge rank $N$. In the application with additional heavy far outliers, one can use $M=N-3h_{\rm far}$ and $H=h_{\rm tot}+r-3h_{\rm far}$. Only $H\ge0$ is used here; no vanishing statement for negative magnetic rank is assumed.

Use a source-count parameter $s\ge\max(w,H)$, with $s/M$ sufficiently small. For a release of $r$ core coordinates, write

$$
H=H_0+r,\qquad m=m_0-r,\qquad s=s_0+r,
\qquad m_0+H_0=M.
$$

The physical masses, including independent coincident-specialization limits, are

$$
m_e=-a_e+i\left(\frac23+\frac{a_e}{\sqrt3}\right),
\qquad a_e\in\mathbb R,\qquad
a_{\max}=\max_e|a_e|.
$$

The chirality of flavor $e$ is $\sigma_e\in\{+1,-1\}$. The near-wall separation hypothesis is

$$
a_{\max}\le(1-\delta)A_{\rm cut},\qquad \delta>0.
$$

Take $A_{\rm cut}$ sufficiently large depending on $\delta$, and choose a fixed padding $a_0\ge1$. Write

$$
a=a_{\max}+a_0\le(1-\delta/2)A_{\rm cut},
\qquad \theta=\frac\pi6,\qquad
L=e^{i\theta}\ell,\qquad |\ell|\le q_0MA_{\rm cut},
$$

where $q_0>0$ is sufficiently small. All constants below are uniform in the individual masses and their coincidences. A fixed small complex neighborhood of this physical mass set is allowed.

## General fixed-FI duality and contact

Write

$$
\Sigma_+=\sum_+m_e,\quad \Sigma_-=\sum_-m_e,\quad
T_+=\sum_+m_e^2,\quad T_- =\sum_-m_e^2,
\quad \Sigma=\Sigma_++\Sigma_-,\quad D=\Sigma_+-\Sigma_-.
$$

For the untraced rank-$m$ electric density with level $K$ and FI parameter $L$, the magnetic rank is $H=K+f/2-m$. The general contact polynomial is

$$
\begin{aligned}
\mathcal A_{m,H}(L)={}&
-(K+\chi/2)T_+-(K-\chi/2)T_-
+\frac12\Sigma^2+(2m-f)i\Sigma\\
&-m^2-H^2+fm-\frac{f^2+\chi^2}{4}
+\frac12L^2+L(D-\chi i).
\end{aligned}
$$

The duality factor is

$$
\zeta^{K^2-\chi^2/4+2}
e^{\pi i\mathcal A_{m,H}(L)/2}
\prod_{a=1}^{p}\prod_{b=1}^{q}\Gamma_h(m_a+m_b),
\qquad \zeta=e^{\pi i/12},
$$

and the magnetic density is

$$
e^{\pi iK\sum_{j=1}^Hy_j^2-\pi i(\chi i-L)Y}
D_H(y)^2
\prod_{j,e}\Gamma_h(i-m_e-\sigma_e y_j),
\qquad Y=\sum_jy_j.
$$

This is the arbitrary-rank form of the mixed duality in [wall-rank.md](wall-rank.md). It follows from [Benini–Closset–Cremonesi, equation (5.18)](https://arxiv.org/pdf/1108.5373) with source rank $H$, dual rank $m$, and source level $-K$. The constant term is $-H^2-(f^2+\chi^2)/4$; replacing the physical wall count by $H$ in the special $13w^2$ expression would be incorrect.

The internal light-extraction scalar is, up to the already fixed convention for its pure phase,

$$
\mathcal L_m=
\exp\left\{\pi i\left[
\frac m2(T_++T_-)-mi\Sigma-\frac{5mf}{12}
\right]\right\}.
$$

Multiplying the zero-FI contact by $\mathcal L_m$ cancels every mass coefficient of order $M$. The remaining mass polynomial is

$$
\frac{q-H}{2}T_++\frac{p-H}{2}T_-
+\frac14\Sigma^2-\frac f2i\Sigma,
$$

plus a real mass-independent constant. Including the mesons, its logarithmic modulus is at most

$$
C f(H+f)(1+a^2).
$$

Increasing $H$ by $r$ changes this quadratic mass polynomial by exactly $-r(T_++T_-)/2$. This is an $O(fr a^2)$ correction, not an $O(Mr a^2)$ correction.

The FI contact retains exactly

$$
\exp\left\{\pi i\left[\frac{L^2}{4}
+\frac L2(D-\chi i)\right]\right\}.
$$

For the physical masses, put $A_\sigma=\sum_e\sigma_e a_e$. Then

$$
D-\chi i=-A_\sigma\left(1-\frac i{\sqrt3}\right)-\frac{i\chi}{3}.
$$

Because $e^{i\pi/6}(1-i/\sqrt3)$ is real, the $A_\sigma L$ term is a pure phase. With $\alpha=\pi\sin(\pi/3)=\pi\sqrt3/2$, the FI contact modulus is therefore

$$
\boxed{\quad
\exp\left[-\frac\alpha4\ell^2
+\frac{\pi\chi\cos\theta}{6}\ell\right].
\quad}
$$

In particular, there is no $a_{\max}|\ell|$ loss from the physical contact.

## Untraced Ward equation

Use the oriented mass notation of [wall-mass-system.md](wall-mass-system.md):

$$
\eta_e=\sigma_em_e,\qquad \alpha_e=e^{-2\pi\eta_e},\qquad
H_e(z)=-\pi i\sigma_e\frac{z+\alpha_e}{z-\alpha_e},
\qquad C(z)=-2\pi iK+\sum_eH_e(z).
$$

The symbol $\alpha_e$ here is a flavor letter; the real number $a_e$ above is its physical mass displacement. Define

$$
\mathcal A d=-2\pi iK d+
\sum_eH_e(z)[d(z)-d(\alpha_e)].
$$

Its Laurent diagonal is $K,M-q,M-p$ after division by $-2\pi i$. The triangular proof in wall-mass-system.md gives $\|\mathcal A^{-1}\|\le C/M$ on a fixed Wiener annulus containing the flavor letters with fixed multiplicative margins.

For an uncentered covariant kernel $c$, solve $\mathcal A d_c=c$ and set

$$
v_c(z)=d_c(z),\qquad u_{e,c}=-d_c(\alpha_e).
$$

There is no trace subtraction and no common gauge term:

$$
C(z)v_c(z)+\sum_eH_e(z)u_{e,c}=c(z).
$$

Let $\mathcal E_m$ denote the rank-$m$ Laurent contraction and $V_i=\partial_{x_i}\log D_m^2$. The exact periodic scalar is

$$
\begin{aligned}
S_c^L={}&\operatorname{div}v_c+
\sum_e\partial_{\eta_e}u_{e,c}
+\sum_e(\eta_e-\sigma_e i)
\mathcal E_m[H_e(d_c-d_c(\alpha_e))]\\
&+\sum_i v_{c,i}V_i-\pi iL\mathcal E_m[d_c].
\end{aligned}
$$

Every flavor pole and collision pole cancels before taking norms. For $R_c=\sum_i x_i c(z_i)$, the fixed-FI Ward identity is

$$
Z^L[R_cF]=\sum_e\partial_{\eta_e}Z^L[u_{e,c}F]
+Z^L\left[-v_c\cdot\nabla F
-\sum_eu_{e,c}\partial_{\eta_e}F-S_c^LF\right].
$$

In particular, $L$ is not transported or differentiated. Constant kernel modes must be retained.

On $|p_k|\le CsD^{|k|}$, $p_0=m$, the source has one-body norm $s\epsilon$ and pair norm $\epsilon$. Its power-sum velocity is

$$
\mathcal V_k(c)=2\pi k\mathcal E_m[z^kd_c],
\qquad
|\mathcal V_k(c)|\le C|k|\|c\|
\left[R^{-|k|}+\frac sM D^{|k|}\right].
$$

The operator

$$
\mathscr L_bc=2\pi z d_c\partial_zb
+\sum_{k\ne0}\mathcal V_k(c)\partial_{p_k}b
+\sum_eu_{e,c}\partial_{\eta_e}b
$$

has norm at most $C\epsilon$. Directional Cauchy on a fixed mass polydomain controls the last term without an extra factor $f$. Hence $c_t=(I+t\mathscr L_b)^{-1}b$ exists on one fixed space, and

$$
G_t^L=S_{c_t}^L+t\mathcal E_m[d_{c_t}b]
$$

gives the exact all-order evolution. Its sufficient bounds are

$$
\|c_t\|\le Cs\epsilon,\qquad
\|d_{c_t}\|+\max_e|u_{e,t}|\le C\frac{s\epsilon}{M},
$$

$$
|G_t^L|\le Cs\epsilon[M(1+a)+|\ell|].
$$

The fixed-FI virtual alphabet contains $M$ positive root letters and $H$ negative magnetic letters. It has total weight $m$ and moment scale $O(f+H)\le O(s)$. The mass and logarithmic letter velocities are $O(s\epsilon/M)$. Their characteristic gives the same all-order analytic identity as in wall-affine.md, now with all physical light masses and the exact fixed-FI contact above. The mass Jacobian costs $\exp[O(ws\epsilon/M)]$; the quadratic FI coefficient is unchanged under mass transport.

## Actual electric product completion

The compact electric segment is $X=x-ix/\sqrt3$, $|x|\le A_{\rm cut}$. Complete it with vertical tails

$$
X=\varepsilon\left[A_{\rm cut}
-i\left(\frac{A_{\rm cut}}{\sqrt3}+t\right)\right],
\qquad \varepsilon\in\{+1,-1\},\quad t\ge0.
$$

Fundamental poles obey $\operatorname{Im}X+\operatorname{Re}X/\sqrt3=-(j+2/3)$, and antifundamental poles obey the opposite sign. Their real parts have modulus at most $a_{\max}$. The central segment lies on the zero line, and both vertical tails lie outside all pole real parts. Thus this is an actual pole-safe product completion for the physical mixed masses. It is homologous to the electric tilted ray for each fixed Laurent insertion, with no trace translation.

At an endpoint the FI modulus is one. On a vertical tail it is at most $\exp(\pi|\ell|\cos\theta\,t)$. The Gaussian contributes

$$
\exp\left[-\frac{2\pi K}{\sqrt3}A_{\rm cut}^2
-2\pi K A_{\rm cut}t\right].
$$

The $f$ gamma factors cost at most $\exp[Cf(1+A_{\rm cut}^2)+Cf(A_{\rm cut}+1)t]$. Choosing $s/M$ and $q_0$ sufficiently small leaves a strict $cMA_{\rm cut}$ tail slope. A source with a small weighted Fourier norm preserves this margin. Consequently the Ward identity has an actual completed-product realization throughout the low-FI window, and its analytic equality follows by finite Fourier approximation and the fixed-rank Taylor recursion. This does not assert equality of the completion and the compact segment; their difference is precisely the exterior term to be estimated.

## Magnetic bridge with a sharp FI estimate

Use one common magnetic contour $\Gamma_{a,A_{\rm cut}}$. Its bridge is

$$
y=x-\frac{ix}{\sqrt3},\qquad |x|\le a.
$$

On the positive outward ray write

$$
y=a-\frac{ia}{\sqrt3}
+w\left(1+\frac i{\sqrt3}\right),
\qquad 0\le w\le A_{\rm cut}-a,
$$

and use its negative reflection on the other side. At $\operatorname{Re}y=\pm A_{\rm cut}$ turn vertically outward. All pole families have real parts inside the bridge interval, where their lines are $\operatorname{Im}y+\operatorname{Re}y/\sqrt3=\pm(j+1/3)$. Thus the bridge has a fixed pole gap, and the rays and tails are horizontally outside every pole. The same is true for zeros and a fixed small complex mass perturbation.

At zero real mass this contour is a pole-safe deformation of the usual upward magnetic ray. Keep the contour fixed while continuing all real displacements to their target values. This specifies the correct continued dual cycle and includes the residues that a fixed straight ray would cross. It does not assume a pole-free deformation from that straight ray at the final masses.

Put $c_0=2\pi/\sqrt3$. On the bridge the FI factor $e^{\pi iLy}$ has modulus one and

$$
\operatorname{Re}(\pi iKy^2)=c_0Kx^2\le c_0Ka^2.
$$

On either outward ray, with sign $\varepsilon=\pm1$,

$$
\boxed{\quad
\operatorname{Re}(\pi iKy^2+\pi iLy)
=c_0K(a^2-w^2)-\varepsilon\pi\ell w.
\quad}
$$

There is no $a\ell$ term. Each gamma logarithm on such a ray satisfies

$$
\log|\Gamma_h(i-m_e-\sigma_e y)|
\le \frac{c_0}{2}w^2+C(1+a)w+C(1+a^2).
$$

To obtain this, its real part on the outward ray stays at least the fixed padding away from zero and then increases in modulus. Replace $\coth$ in the exact logarithmic derivative by its limiting sign; the error is exponentially integrable. The quadratic term has either sign, and the displayed positive coefficient is its uniform upper bound. On the bridge, the same derivative integrated along its fixed-slant mass line gives $C(1+a^2)$. On a vertical tail the gamma recurrence gives slope at most $\pi(A_{\rm cut}+a_{\max})+C$ per flavor.

The Vandermonde has logarithmic bound $CH^2(1+a)+CH\sum_jw_j$ on the rays, and its real-part bound on the tails adds no tail-height slope. Use a fixed fraction of the ray Gaussian to absorb the gamma and Vandermonde linear terms. For sufficiently small $s/M$, one may retain a coefficient $P\ge cM$ in front of $c_0w^2$, with $H/P$ bounded strictly below one. The absorption costs only

$$
C fH(1+a^2)+CH^2(1+a).
$$

Completing the square in the remaining FI term gives

$$
-c_0Pw^2-\varepsilon\pi\ell w
\le \frac{\alpha}{4P}\ell^2,
\qquad \alpha=\frac{\pi\sqrt3}{2}.
$$

The exact contact therefore leaves $-\alpha(1-H/P)\ell^2/4$. The vertical tail slope is still $cMA_{\rm cut}$ uniformly on the low-FI window. The bridge length contributes $O(H\log(2+a))$; no factor proportional to the window length is needed after integrating the FI Gaussian.

Combining the light-normalized contact, mesons, and magnetic integral yields the sufficient uninserted bound

$$
\boxed{\quad
|\mathcal L_m Z_m^{e^{i\theta}\ell}[F]|
\le\frac1{H!}
\exp\left[c_0KHa^2+\mathcal R_{w,H}(a)\right]
e^{-c\ell^2+Cf|\ell|}\|F\|_{\mathrm{ps}},
\quad}
$$

$$
\mathcal R_{w,H}(a)
=C f(H+f)(1+a^2)+CH^2(1+a)+CH\log(2+a).
$$

The leading coefficient of $KHa^2$ has not been changed by the estimates. Since $a=a_{\max}+a_0$, this is $c_0KH a_{\max}^2+O(MH(1+a_{\max}))$.

## Transport and sparse release

The same contour works for every mass encountered by the Ward characteristic. The contact drift, magnetic gamma drift, and meson drift have logarithmic bound

$$
C\frac{ws\epsilon}{M}
\left[M(1+a)+|\ell|+\sum_j|y_j|\right],
$$

while the Ward scalar has the previously displayed $Cs\epsilon[M(1+a)+|\ell|]$ bound. Tail growth is absorbed by the strict magnetic margin. Thus the inserted version of the boxed estimate gains at most

$$
\exp[CMs(1+a)\epsilon+C s\epsilon|\ell|].
$$

For $r$ released electric variables on their vertical tails, the cross Vandermonde has the exact untraced expansion from [wall-affine.md, equation (57)](wall-affine.md), with the determinant factor retained. Its stable Schur factors have partitions in $r^m$. On the $O(s)$ moment ball, dual Jacobi–Trudi gives a total cost $\exp[CMr(1+A_{\rm cut})]$. The determinant is the signed product of the evolving letters; it must be evolved rather than replaced by the current Bethe polynomial's product. Its initial value is

$$
\Pi_0=\frac{(-1)^{\chi+1}e^{-\pi(L+D)}}{\prod_{j=1}^{H}e^{2\pi y_j}},
\qquad
\partial_t\log\Pi_t=-2\pi\mathcal E_m[d_{c_t}].
$$

Its inverse $r$th power costs at most

$$
\exp[Cr|\ell|+Cr(f+H)(1+A_{\rm cut})+Crs\epsilon].
$$

The Gaussian FI integral absorbs the combined linear coefficient $O(f+r+s\epsilon)$, at a cost $\exp[O((f+r+s\epsilon)^2)]$. Externalizing the semilinear pair kernel gives one-body norm $s\epsilon$; terms containing an external linear coordinate become a periodic test with additional bound $\exp[Cs\epsilon\sum_\ell t_\ell]$. The electric tail margin absorbs this factor.

Each released variable retains its endpoint Gaussian $-c_0KA_{\rm cut}^2$. Its light scalar and gamma factors cost $O(f(1+A_{\rm cut}^2))$, and mutual external Vandermondes cost $O(r^2(1+A_{\rm cut}))$. Consequently the full sparse low-FI term, with its Weyl and tail measure factors, has logarithmic upper bound

$$
\boxed{\quad
c_0K\left[Ha^2-rA_{\rm cut}^2\right]
+C f(H+f+r)(1+A_{\rm cut}^2)
+C(H^2+Mr)(1+A_{\rm cut})
+CMs(1+A_{\rm cut})\epsilon.
\quad}
$$

The $H\log(2+a)$, FI Gaussian integration, and fixed polynomial measure costs are absorbed in the displayed lower-order terms. A bounded periodic background test contributes its separate symbol norm. No lower bound or nonzero normalization of a signed core integral is used.

The sharp first term splits as

$$
c_0KH_0a^2-c_0Kr(A_{\rm cut}^2-a^2).
$$

Because $a\le(1-\delta/2)A_{\rm cut}$, the second term is at most $-c_\delta MrA_{\rm cut}^2$. The extra quadratic mass cost caused by the release is $O(frA_{\rm cut}^2)$ and is absorbed by taking $w/M$ sufficiently small relative to $\delta$. The terms involving $H^2$ split into a fixed baseline contribution at $H_0$ and a release cost $O(Mr(1+A_{\rm cut}))$. Likewise the transport cost splits into a baseline proportional to $s_0$ and an increment proportional to $r$.

Thus, after retaining the explicit baseline magnetic and contact bound for the original wall family, the release has a negative quadratic cutoff rate and only linear-cutoff losses:

$$
\boxed{\quad
\exp\left[-c_\delta MrA_{\rm cut}^2
+C_\delta Mr(1+A_{\rm cut})(1+\epsilon)\right].
\quad}
$$

The baseline is an explicit upper-bound factor, not the modulus of the completed signed core. Its leading term is $c_0KH_0a_{\max}^2$ and is to be combined with the original physical external action. For the simple case $M=N$, $H_0=w$, this is precisely the baseline already present in the mixed-wall action estimate. Each released coordinate adds only the competing pair $+c_0K a_{\max}^2-c_0KA_{\rm cut}^2$, plus the controlled errors above.

## Fourier domain and scope

For $|\ell|\le q_0MA_{\rm cut}$ the fixed-FI mixed Bethe polynomial is

$$
Q_L(z)=z^{M-p}\prod_+(z-\alpha_e)
-C_L^{-1}\prod_-(z-\alpha_e),
\qquad C_L=(-1)^{M-p}e^{\pi(L+\Sigma)}.
$$

Its complete roots lie inside a fixed enlargement of the electric endpoint annulus, provided $q_0$ and $w/M$ are sufficiently small relative to $\delta$. This follows by comparing its two terms on circles whose logarithmic radii lie between $2\pi a_{\max}+O(1)$ and $2\pi A_{\rm cut}-O(1)$; the FI contribution is at most $\pi q_0MA_{\rm cut}$ and the flavor contribution is $O(fa_{\max})$. Low root moments have size $O(f)$ until degree $M-q$ or $M-p$, while the high-mode factor $M+H$ is absorbed by a fixed multiplicative enlargement. This justifies the $O(s)$ moment domain used above.

The physical heavy source must have a spare Fourier strip beyond the endpoint pair radius $\exp[4\pi A_{\rm cut}+O(1)]$. For the modular coefficients in wall-continuation.md, choosing the compact cutoff sufficiently small relative to the central chamber gives $\epsilon\le C\beta^{-P}e^{-c/\beta}$ with $A_{\rm cut}=O(\beta^{-1})$. All remaining constants use fixed multiplicative annular margins and at most explicit polynomial mass factors. No hidden $e^{C/\beta}$ constant multiplies the quadratic cutoff rate.

The product completion and its fixed-FI sparse estimate are therefore available for the actual mixed near-wall model under the stated separation from the electric endpoint. The following assembly supplies the compact trace estimate. Its exact product identity keeps the exterior terms; it does not identify the continued completion alone with the compact core.

## Asymmetric compact domain

Let $h_0\ge1$ be the total number of original external coordinates, let $v$ of them be heavy-far outliers, and let $w\le h_0$ be the light-wall count. Set

$$
n=N-h_0,\qquad M=N-3v,\qquad
H_0=M-n=h_0-3v,\qquad
f=3w,\qquad K=M-f/2.
$$

Thus $H_0$ may be negative, but $|H_0|\le2h_0$. Assume $h_0/N\le\kappa_0$, where $\kappa_0>0$ will be fixed sufficiently small. Take real endpoint widths

$$
A_-,A_+\ge A_0,\qquad
A_{\min}=\min(A_-,A_+),\qquad
A_{\max}=\max(A_-,A_+),\qquad
A_{\max}\le\Lambda A_{\min}
$$

with fixed $\Lambda\ge1$. Require

$$
a_{\max}\le(1-\delta)A_{\min}
$$

for fixed $\delta>0$. Increasing $A_0$ ensures $a=a_{\max}+a_0\le(1-\delta/2)A_{\min}$.

Put $\sigma=e^{-i\pi/6}$ and $R_\pm=A_\pm/\cos(\pi/6)$. The electric compact segment and its two-tail completion are

$$
\mathcal S=\sigma[-R_-,R_+],\qquad
\mathcal C=\mathcal S+\mathcal E,
$$

where the right tail is $A_+-i(A_+/\sqrt3+t)$ and the left tail is $-A_-+i(A_-/\sqrt3+t)$, oriented as a single line. Each pole has real part in $[-a_{\max},a_{\max}]$, so both tails remain pole-safe. The magnetic bridge uses the same $a$ as above, follows its outward rays to real endpoints $-A_-$ and $A_+$, and then turns vertically outward. All previous ray inequalities apply separately on the two sides. The low-FI window is

$$
|\ell|\le L_0=q_0MA_{\min}.
$$

The complete-root comparison uses the smaller endpoint margin; the source and test norm use the larger endpoint annulus. This changes constants only through $\Lambda$ and $\delta$.

Let $\mathcal Z_{\mathcal S}^{L}[F]$ be the untraced rank-$n$ integral on $\mathcal S^n$, including $1/n!$, the Gaussian, light gamma product, and Vandermonde. Let $\mathcal J_{\mathcal S}[F]$ be the induced-measure trace-zero integral of the same density. Fourier inversion gives

$$
\mathcal J_{\mathcal S}[F]
=\frac{\sqrt n}{2\sigma}
\int_{\mathbb R}\mathcal Z_{\mathcal S}^{e^{i\pi/6}\ell}[F]\,d\ell.
$$

An Abel regulator can be inserted initially. The high-FI estimate below makes this integral absolutely convergent and removes the regulator.

Use the canonical uncentered extension

$$
F=\exp\left[A(z)+\sum_jx_jb(z_j;p,m)\right]
$$

of the exact finite-$\tau$ remainder. Its source is the one-body-plus-pair kernel used above. The sufficient analytic hypotheses are the enlarged Fourier and mass domains already stated, the corresponding periodic symbol bound on every sparse $O(h_0+r)$ moment domain, and the direct electric bounds

$$
\sup_{\sigma\{u+it:-R_-\le u\le R_+,\ |t|\le\eta_0\}^{n}}|F|
\le e^{CN^2\epsilon_{\rm eff}},
$$

$$
|F(x)|\le
\exp\left[CN^2\epsilon_{\rm eff}
+CN\epsilon_{\rm eff}\sum_j|x_j|\right]
\quad (x\in\mathcal C^n).
$$

Here $\eta_0>0$ is fixed and small, and $\epsilon_{\rm eff}$ includes the explicit polynomial factors in $1+A_{\max}$ and the periodic exponent norm. Externalizing $r$ coordinates gives source scale $h_0+r$, periodic symbol cost $\exp[CN(h_0+r)\epsilon_{\rm eff}]$, and a tail-height factor $\exp[C(h_0+r)\epsilon_{\rm eff}\sum t_e]$. These are the same physical Fourier hypotheses as above, now imposed on the larger asymmetric annulus. In particular, no power-sum estimate with scale $N$ is substituted for the sparse scale $h_0+r$.

## High-FI compact estimate

For $|t|\le\eta_0$ and a physical light mass, one has the uniform translated-line bound

$$
\log|\Gamma_h(\sigma_e\sigma(u+it)+m_e)|
\le C(1+u^2+a_e^2).
$$

Indeed, the mass-shifted tilted line has a fixed normal pole gap independent of $a_e$. The hyperbolic logarithmic derivative is $O(1+|u|+|a_e|)$ on its fixed-width neighborhood; integration gives the displayed quadratic bound. This proof does not require $a_e$ to remain in a fixed compact set as $\beta\to0$.

The Gaussian estimate on the same strip is $-cNu^2+CN$. Summing the $f$ light factors contributes $Cf\sum u_i^2+Cn\sum_ea_e^2+CNf$. Taking $\kappa_0$ small absorbs the first term in the Gaussian and leaves the explicit mass baseline

$$
B_{\rm dir}=CNw(1+a_{\max}^2).
$$

The same baseline bounds the modulus of the internal light-extraction scalar $\mathcal L_n$. The Vandermonde costs $CN\sum|u_i|+CN^2$ and is absorbed by another fixed fraction of the Gaussian.

Shift every compact coordinate by $-i\eta_0\operatorname{sgn}\ell$ in the $u$-plane, keeping both endpoint curtains. The exact finite rectangle expansion has $3^n$ terms. A term with $j$ curtains satisfies, after retaining its FI Laplace factors,

$$
|\mathcal L_n\,\text{term}_j|
\le
\exp[B_{\rm dir}+CN^2+CN^2\epsilon_{\rm eff}-cNjR_{\min}^2]
e^{-\pi\eta_0(n-j)|\ell|}
\min\{\eta_0,(\pi|\ell|)^{-1}\}^{j}.
$$

The poles have fixed normal distance from the tilted segment, so the same $\eta_0$ works for both chiralities and all permitted displacements. Integrating $|\ell|\ge L_0$, using shifted-interval damping for $j\le\kappa_1N$ and the curtain Laplace factors for larger $j$, gives

$$
\left|\frac{\sqrt n}{2\sigma}
\int_{|\ell|\ge L_0}\mathcal L_n
\mathcal Z_{\mathcal S}^{e^{i\pi/6}\ell}[F]\,d\ell\right|
\le e^{B_{\rm dir}}
\left[e^{CN^2-cN^2A_{\min}}
+e^{CN^2-cN^2A_{\min}^2}\right].
$$

Small $\epsilon_{\rm eff}$ has been absorbed into the $CN^2$ term. For sufficiently large fixed $A_0$, this is at most $e^{B_{\rm dir}-cN^2A_{\min}}$. The estimate also holds with the absolute value inside the FI integral. In particular, neither $\kappa_0$ nor the curtain stopping fraction needs to decrease with $\beta$.

## Exact low-FI expansion and overfilled minor

At every $|\ell|\le L_0$, absolute convergence on the product completion gives the exact identity

$$
\mathcal Z_{\mathcal S}^{L}[F]
=\sum_{r=0}^{n}\frac{(-1)^r}{r!(n-r)!}
\int_{\mathcal E^r\times\mathcal C^{n-r}}
e^{-\pi iK\sum x_j^2-\pi iL\sum x_j}
D_n(x)^2\prod_{j,e}\Gamma_h(\sigma_ex_j+m_e)
F(x)\,d^nx.
$$

The coefficients are exactly the original $1/n!$ times the binomial choice of exterior coordinates. The two tails are already included in $\mathcal E$. No additional ordered-history factor or factorial is introduced.

There is also an exact stopped form. If $k=\lceil\kappa_1N\rceil\le n$ and $\mathcal F_L$ denotes the full symmetric integrand, Taylor's formula for $n!^{-1}\int(\mathcal C-t\mathcal E)^n\mathcal F_L$ gives the terms $0\le r<k$ above and remainder

$$
\mathfrak R_k=
\frac{(-1)^k}{k!(n-k)!}
\int_0^1 k(1-t)^{k-1}
\int_{\mathcal E^k\times[\mathcal S+(1-t)\mathcal E]^{n-k}}
\mathcal F_L\,d^nx\,dt.
$$

The outer weight is a probability density and the remaining contour has tail weights at most one. Therefore

$$
|\mathfrak R_k|\le\frac1{k!(n-k)!}
\int_{|\mathcal E|^k\times|\mathcal C|^{n-k}}|\mathcal F_L|\,|d^nx|.
$$

The dense estimate below applies directly to this remainder with exactly $k$ exterior coordinates. Splitting their sides gives coefficients $1/[k_-!k_+!(n-k)!]$. Overfilled-minor vanishing is applied only to the full completed minors in the sparse sum, never to the partly compact remainder.

For a term with $r$ fixed exterior coordinates, its completed internal rank and magnetic rank are

$$
m=n-r,\qquad H=M-m=H_0+r.
$$

If $H<0$, the completed internal functional is identically zero, including all the periodic cross factors and the full semilinear insertion. The algebraic starting point is the one-body recurrence

$$
\ell(Qf)=0,\qquad
Q(z)=C_Lz^{M-p}\prod_+(z-\alpha_e)-\prod_-(z-\alpha_e),
\qquad \deg Q=M,\quad Q(0)\ne0.
$$

On an initial mass domain, shifting upward by $i$ gives this relation: the antifundamental first poles are canceled by $\prod_-(z-\alpha_e)$, and fundamental poles lie below the strip. Reducing the alternating Vandermonde polynomial modulo $Q$ in each variable gives zero when $m>M$, because an alternating polynomial with each individual degree below $M$ vanishes in more than $M$ variables. Thus every periodic insertion has zero completed integral. Mass continuation on the common pole-safe completion preserves zero. The fixed-FI Ward recursion above is homogeneous, so every semilinear Taylor coefficient is also zero; the strict tail majorant promotes that identity to the full exponential. This argument, developed in [chiral-overfilled.md](chiral-overfilled.md), uses no negative-rank magnetic integral.

The externalized periodic insertion includes the exact cross Vandermonde and the determinant from its untraced Schur expansion. For $H\ge0$, use the sparse theorem above with $s=O(h_0+r)$. When multiplying back the external coordinates, keep

$$
\frac{\mathcal L_n}{\mathcal L_{n-r}},\qquad
\log\left|\frac{\mathcal L_n}{\mathcal L_{n-r}}\right|
\le Cfr(1+a_{\max}^2).
$$

This is exactly the scalar change caused by removing $r$ light one-body factors from the internal normalization; it is already of the allowed $O(frA_{\max}^2)$ size.

Choose a small fixed $\kappa_1>0$ so that every $r<\kappa_1N$, together with $h_0\le\kappa_0N$, stays in the Ward and magnetic-rank range. After integrating the sparse term over its exterior tails and the low-FI window, the bound is

$$
\exp\left[B_0-c_\delta NrA_{\min}^2
+C_{\delta,\Lambda}Nr(1+A_{\max}+\epsilon_{\rm eff})\right],
$$

where one may take

$$
B_0=c_0K(H_0)_+a_{\max}^2
+C_{\delta,\Lambda}h_0^2(1+A_{\max}^2)
+C_{\delta,\Lambda}N(h_0+1)(1+A_{\max})
+C_{\delta,\Lambda}Nh_0\epsilon_{\rm eff}.
$$

To see the endpoint comparison for either sign of $H_0$, retain

$$
c_0K\left[(H_0+r)a^2-\sum_{e=1}^rA_{\varepsilon_e}^2\right]
\le c_0K(H_0)_+a^2-c_0Kr(A_{\min}^2-a^2).
$$

The padding change from $a^2$ to $a_{\max}^2$ costs $CNh_0(1+A_{\max})$. The remaining release error $CfrA_{\max}^2$ is absorbed by choosing $\kappa_0$ sufficiently small depending only on $\delta,\Lambda$. Terms containing $H^2$ split into an $O(h_0^2)$ baseline and $O(Nr)$ release loss. The trace factor, finite Schur sums, tail normalization, and FI Gaussian integration are included in the displayed linear-cutoff and scalar terms. For $r=0$, the assertion is the main completed bound if $H_0\ge0$, and is exact zero if $H_0<0$.

Increasing $A_0$ makes the negative quadratic release term dominate its linear-cutoff loss. Summing all sparse $r\ge1$ therefore costs at most $Ce^{B_0-cNA_{\min}^2}$. No lower bound on any signed completed minor is used.

## Dense exterior estimate

For $r\ge\kappa_1N$, use the direct electric density rather than the magnetic representation. On a central coordinate define $g(x)=u^2$ for $x=\sigma u$. On a tail at real endpoint $\varepsilon A_\varepsilon$, define $g(x)=A_\varepsilon^2+A_\varepsilon t$; fixed angular constants can be absorbed in its normalization. The Gaussian, gamma recurrence, and the small low-FI slope give

$$
\log|\text{one-body density}|
\le-cNg(x)+Cf(1+a_{\max}^2)+CN.
$$

The $f$-dependent quadratic and tail-slope terms are absorbed by $K\asymp N$, using $f/N$ small and $a_{\max}<A_{\min}$. The Vandermonde and direct source bounds then leave

$$
|\mathcal L_n\,\text{full integrand}|
\le\exp[B_{\rm dir}+CN^2-cN\sum_jg(x_j)].
$$

Every exterior coordinate has $g(x)\ge A_{\min}^2$. Retaining half the damping for integration, summing the exact coefficients, and integrating the finite FI window proves

$$
|\text{dense low-FI sum}|
\le\exp[B_{\rm dir}-c_{\kappa_1}N^2A_{\min}^2]
$$

for sufficiently large $A_0$. The fixed $CN^2$ and logarithmic window factors have been absorbed. This is an absolute bound on the same actual product-contour terms used by the exact expansion.

## Compact mixed bound

Combining the three parts yields the useful explicit inequality

$$
\boxed{\quad
|\mathcal L_n\mathcal J_{\mathcal S}[F]|
\le Ce^{B_0}
+\exp[B_{\rm dir}-cN^2A_{\min}]
+\exp[B_{\rm dir}-cN^2A_{\min}^2].
\quad}
$$

Since $B_{\rm dir}\le CNh_0(1+a_{\max}^2)$, it follows in particular that

$$
\boxed{\quad
|\mathcal L_n\mathcal J_{\mathcal S}[F]|
\le
\exp\left[
CNh_0a_{\max}^2
+Ch_0^2(1+A_{\max}^2)
+CN(h_0+1)(1+A_{\max})
+CNh_0\epsilon_{\rm eff}\right].
\quad}
$$

Constants depend on the fixed separation $\delta$, endpoint ratio $\Lambda$, and analytic margins, but not on $N$, $A_\pm$, or the individual light masses. Choose $\kappa_1$, then $\kappa_0$ and $q_0$, then $A_0$ and the small source threshold. These choices are independent of $\beta$. The conclusion allows either sign of $H_0$.

For physical scales $A_\pm=d_\pm/\beta$ and $a_{\max}\le C\gamma/\beta$, with fixed endpoint ratio and $C\gamma<(1-\delta)\min d_\pm$, the last display becomes

$$
\boxed{\quad
|\mathcal L_n\mathcal J_{\mathcal S}[F]|
\le\exp\left[
\frac{CNh_0\gamma^2+Ch_0^2d_{\max}^2}{\beta^2}
+\frac{CN(h_0+1)}{\beta}
+CNh_0\epsilon_{\rm eff}\right].
\quad}
$$

The weighted physical Fourier norm is exponentially small in $1/\beta$ whenever the endpoint pair annulus leaves its stated modular margin. The original physical external action and its remaining scalar must still be multiplied into this compact-core bound. In particular, an external gap of order $cNh_0d_0^2/\beta^2$ absorbs the displayed mass term when $\gamma\ll d_0$, the quadratic-count term when $h_0/N$ is sufficiently small relative to $d_0^2/d_{\max}^2$, and the linear term for sufficiently small fixed $\beta$. This last comparison is an upper-bound argument and makes no claim of nonvanishing or relative approximation.
