# Full-index upper bound on a compact scalar-decay interval

Date: 2026-10-17. The physical compact-domain hypotheses behind [squashed-closure.md](squashed-closure.md) hold uniformly along the radius family in [plateau-approach.md](plateau-approach.md) when the first decay ratio stays above any fixed positive number. This note verifies those hypotheses in the fixed-period chart, carries one parameter hierarchy through the exact cover, and supplies a whole-torus bound under four independent radius variations. It uses the actual compact light theorem of [squashed-geronimus.md](squashed-geronimus.md), including its finite-contour and FI estimates. These new deductions await independent review.

The dependence on the positive lower endpoint is retained. No estimate uniform at a rank-dependent scalar boundary distance is obtained.

## Statement

Fix $0<\eta_0\le2/3$. Write

$$
t^{\eta}=(\eta,1-\eta/2,1-\eta/2,1),\qquad
\eta\in[\eta_0,2/3],
$$
$$
\mathcal T_\delta=
\{t^{\eta}+h:\eta\in[\eta_0,2/3],\ \|h\|_\infty\le\delta\},
\qquad t_q=t_1+t_2+t_3-t_p.
\tag{1}
$$

Here $t_p$ is the fourth independent coordinate, and the logarithmic radii are $\boldsymbol\beta=\beta(t_1,t_2,t_3,t_p)$. There are $\delta>0$ and $\beta_0(\eta_0)>0$ such that, for every fixed $0<\beta<\beta_0(\eta_0)$, the following statements hold.

* The central-cell formal action $\mathcal F=-\pi i\Delta_1\Delta_2\Delta_3/(\sigma\tau)$ has a unique interior phase maximum $P_\beta(t)$ for every $t\in\mathcal T_\delta$. The maximizer is locally real analytic in the four radii and has a strictly negative phase Hessian.
* A single fixed pair of outer Cardy phase boxes contains all these maximizers and their conjugates. On both boxes, the full original $SU(N)$ index obeys $|I_N|\le C_{\eta_0,\beta}N\exp[(N^2-1)\operatorname{Re}\mathcal F]$, with the appropriate conjugate action on the second box. The constant is uniform over $t\in\mathcal T_\delta$ and all ranks $N\ge2$.
* There is a connected complex neighborhood of the maximizing path for $t=t^\eta$, containing four independent complex directions at every point, on which the same full-index bound holds. Its sizes are independent of rank.
* The whole-torus upper estimate is uniform:

$$
\boxed{
\limsup_{N\to\infty}\sup_{t\in\mathcal T_\delta}
\left\{
\frac1{N^2}\log\max_{\theta\in\mathbb T^4}
|I_N(e^{-\beta t+i\theta})|-P_\beta(t)
\right\}\le0.
}
\tag{2}
$$

One can use a slightly smaller open tube in (1) when an open radius domain is needed. This is a four-dimensional tube: the four components of $h$ are independent, and the dependent $q$ radius remains positive. The theorem does not identify the geometric pressure; that is a separate finite-dimensional statement.

## Fixed physical domain

Use additive potentials with $\sum_i\Delta_i-\sigma-\tau=1$, and put

$$
v_0=\frac{-1/\sqrt3+i}{2\pi},\qquad
s=\beta v,\qquad
\sigma=se^d,\quad \tau=se^{-d},
$$
$$
z=\Delta_1,\qquad \nu=\Delta_2-\Delta_3,\qquad
\Delta_{2,3}(d)=\frac{1+2s\cosh d-z\pm\nu}{2}.
\tag{3}
$$

First choose a small fixed complex neighborhood of $v_0$. Its argument places $s=i|s|e^{i\vartheta}$ in a compact sector $\vartheta\in\Theta\Subset(0,\pi/2)$, and $|s|\asymp\beta$. Choose a sufficiently small fixed ambient disk in $d$ so that both periods remain in this sector. Fix once and for all a smaller radius $r$ with $e^{2r}$ quadratic irrational. These choices precede the physical cover width and temperature.

The base variables $(s,z,\nu)$ can range over a common compact set with strict buffers satisfying

$$
\frac{\eta_0}{4\pi}\le\frac{\operatorname{Im}z}{\beta}
\le\frac1{3\pi}+\epsilon_0,
\quad
\left|\operatorname{Im}v-\frac1{2\pi}\right|\le\epsilon_0,
\quad
\frac{|\operatorname{Im}\nu|}{\beta}\le\epsilon_0,
\tag{4}
$$

where $\epsilon_0\le1/(24\pi)$ is fixed. At $d=0$, these inequalities give $\operatorname{Im}\Delta_{2,3}(0)\ge\beta/(4\pi)$. Decrease $r$ so that $\sup|v|(\cosh r-1)\le1/(24\pi)$. Since

$$
\Delta_1(d)=\Delta_1(0),\qquad
\Delta_{2,3}(d)-\Delta_{2,3}(0)=s(\cosh d-1),
\tag{5}
$$

the complete disk $|d|\le r$ has

$$
\operatorname{Im}\Delta_1\ge\frac{\eta_0\beta}{4\pi},\qquad
\operatorname{Im}\Delta_{2,3}\ge\frac{5\beta}{24\pi},\qquad
\operatorname{Im}\sigma,\operatorname{Im}\tau\ge c\beta.
\tag{6}
$$

The first decay is exactly fixed on the circle. In particular the positivity argument does not require $r^2\lesssim\eta_0$. The compact light theorem can have constants depending on its strip margin; that dependence is not removed by this chart.

For the real leading electric centers, define

$$
\Delta_i^0=\Delta_i(0),\qquad
\delta_i=\operatorname{Re}\Delta_i^0-\frac23\operatorname{Re}s,
\qquad
e_i(d)=\frac{\Delta_i(d)-\delta_i}{\beta}.
\tag{7}
$$

Then $\sum_i\delta_i=1$, $\Delta_i(d)=\delta_i+\beta e_i(d)$, and $\sum_i e_i(d)=(\sigma+\tau)/\beta$. Restrict the base domain by $|\delta_i-1/3|\le\lambda_0$, with one sufficiently small fixed $\lambda_0$. The $\delta_i$ are constant throughout the period disk. The $e_i(d)$ range over a fixed compact set: their imaginary parts are controlled by (4), their common real part at $d=0$ is $2\operatorname{Re}v/3$, and their further displacement is $v(\cosh d-1)$. No factor $\lambda_0/\beta$ appears.

These are exactly the physical hypotheses in [squashed-light-interface.md, equations (2)–(3)](squashed-light-interface.md): real leading centers near $1/3$, bounded scaled subleading potentials, a common upper-half-plane sector, and strictly positive scaled decays. Neither that hypothesis nor the compact theorem requires the three scaled electric decays to be close to each other.

## Compact light margin

Let $b=e^d$ and $\ell_\vartheta(y)=\operatorname{Im}(e^{i\vartheta}y)$. For each flavor the physical central mass is

$$
m_i^0=i\frac{\operatorname{Im}\Delta_i}{\operatorname{Im}s}.
$$

The exact identities of the physical interface give

$$
\ell_\vartheta(ib)=\frac{\operatorname{Im}\sigma}{|s|},\qquad
\ell_\vartheta(i/b)=\frac{\operatorname{Im}\tau}{|s|},
$$
$$
\ell_\vartheta(m_i^0)=\frac{\operatorname{Im}\Delta_i}{|s|},\qquad
2\ell_\vartheta\!\left(\frac{i(b+b^{-1})}{2}\right)
-\ell_\vartheta(m_i^0)
=\frac{\sum_{j\ne i}\operatorname{Im}\Delta_j}{|s|}.
\tag{8}
$$

By (6), all four relevant lower bounds exceed one common $c_{\eta_0}>0$. The masses $m_i^0$ stay in a fixed compact set. These are the two-sided mass-strip hypotheses of [squashed-geronimus.md, equation (3)](squashed-geronimus.md), uniformly on the full circle and for every independent base perturbation.

In a sparse cell, freeze the light and crossed-heavy lists using $|r_e-\delta_i|\le\Gamma$ and $r_e-\delta_i>\Gamma$, where $\Gamma=C_*D$. The exact bracket center

$$
w_i=\operatorname{Re}\Delta_i
-\frac{\operatorname{Re}s}{\operatorname{Im}s}\operatorname{Im}\Delta_i
=\delta_i+O_{\eta_0}(\beta)
\tag{9}
$$

uniformly on the circle. The $O(\beta r^2)$ drift in (5) is included in this error. Thus $\beta\ll D$ makes these fixed lists valid for the whole enlarged physical core. The light masses have the required form $m_i^0-\varepsilon_e e^{-i\vartheta}a_{ie}$ with real $a_{ie}$ and $|a_{ie}|\le C_{\eta_0}(1+\Gamma/\beta)$.

There are finitely many fixed contour constants to choose in the compact theorem: its FI threshold, saddle box, number of cleared pole layers, endpoint shift, and flavor-fraction threshold. Equation (8) allows all of them to be chosen once over this compact parameter domain. They can depend on $\eta_0$; they do not depend on $D$, $\beta$, the external positions, or rank. The number of cleared layers is finite because the normal components of both periods have a fixed positive lower bound. The small endpoint shift has a fixed allowed width because the mass strips have the common margin $c_{\eta_0}$.

## Uniform modular estimate

The normalized divisor estimate on the fixed circle is

$$
\inf_{|d|=r}
\frac{|1-e^{2\pi im e^{\pm2d}}|}
{\max(1,|e^{2\pi im e^{\pm2d}}|)}
\ge\frac{c_r}{m}.
\tag{10}
$$

It depends only on $r$. For all three electric flavors, the heavy bracket margin is at least $\Gamma-2D-O_{\eta_0}(\beta)$; the unretained positive arguments and central pairs have fixed integer-wall margins. The exact modular formulas therefore give, with common constants,

$$
|\log E_{\rm heavy}|\le\varepsilon_{\beta,D},\qquad
|\log E_{\rm light}|\le C_{\eta_0}\beta^{-P_0}e^{-c/\beta},\qquad
\varepsilon_{\beta,D}\le C_{\eta_0}\beta^{-P_0}e^{-cD/\beta}.
\tag{11}
$$

The constants in (11) are fixed as $D$ is decreased with $C_*$ and the other geometric ratios held fixed. To see the relevant uniformity, the bracket error in (9) has a bounded coefficient on the compact set (4)–(7), and the amplifying modular numerator is normalized by the same denominator as in (10). Each heavy summand then has a factor $e^{-c\Gamma m/\beta}$; the light integer image has a fixed $e^{-cm/\beta}$ factor. A finite flavor sum changes only the common constant.

Choose $C_*$ large enough for one analytic width $\mathfrak h$ satisfying

$$
CR_{\max}+C_{\rm FI}<\mathfrak h<\frac{c\Gamma}{4\beta},
\qquad R_{\max}\le C_0D/\beta.
\tag{12}
$$

After $D$ is fixed, small $\beta$ absorbs the fixed reserves. The central source has a larger, fixed physical bracket margin. Its weighted Gaussian-decoupling norm is exponentially small uniformly on the circle, with all three independent flavor coefficients retained. This proves the central-source hypothesis and the sparse-core source hypothesis with the same width and constants.

The physical cross vector and the heavy/light residual numerator obey

$$
\log\sup|V|\le C_{\eta_0}h/\beta+C_{\eta_0}h\varepsilon_{\beta,D}.
\tag{13}
$$

This follows directly from the entire $\sinh$ products on the actual compact interval and fixed saddle box, together with (11); a reciprocal vector factor is not introduced. The exact natural light block $\Psi_b$ is retained, so the contact and affine trace factors cancel as in physical-interface (26). The exact density, Cartan scalar, coarea factor, Weyl normalization, external pair factor, and pure reference are unchanged. Their bounds depend only on the compact data already fixed.

## One cover hierarchy

The leading electric centers $\delta_i$ remain in the same small neighborhood of $1/3$. Hence the Bernoulli kernel and crossed-heavy coercivity from [squashed-global.md, equations (8) and (13)–(14)](squashed-global.md) retain uniform positive constants. The imaginary electric split occurs only in the bounded $e_i$ and changes the scalar expansion by $O_{\eta_0}(Nh/\beta)$, not its coercive $\beta^{-2}$ term.

Applying the compact light theorem with (8), (11)–(13) to the exact density gives the common estimate

$$
\begin{aligned}
\log|\rho_h|-\log\frac{(C/\beta)^h}{h!}
\le{}&-c\frac{NQ}{\beta^2}
+A\frac{Nf\Gamma^2}{\beta^2}
+B\frac{h^2}{\beta^2}\\
&+C_1\frac{Nh}{\beta}+C_2Nh\varepsilon_{\beta,D}.
\end{aligned}
\tag{14}
$$

All constants are uniform over the fixed compact domain and independent of $D\downarrow0$. They may depend on $\eta_0$. The flavor count remains $f$, with $w\le f\le3w$ and

$$
Q\ge\frac{D^2}{4}(h-w)+\frac{w}{16}.
\tag{15}
$$

The second term follows because every light-bearing external particle has distance at least $1/4$ once $\lambda_0$ and $D$ are small. It is unaffected by the electric decay split.

Choose $D$ so that $3AC_*^2D^2\le c/64$. Next choose a fixed positive $\kappa$ satisfying the compact theorem's rank/flavor conditions and $B\kappa\le cD^2/64$. Finally take $\beta$ so small that

$$
C_1\beta+C_2\beta^2\varepsilon_{\beta,D}\le cD^2/64,
\qquad \beta\le c'\kappa D^2,
\tag{16}
$$

as well as (9), (11), and (12). Then (14)–(15) yield

$$
|\rho_h|\le\frac{(C/\beta)^h}{h!}
\exp[-c_1NhD^2/\beta^2],\qquad 1\le h\le\kappa N.
\tag{17}
$$

The exact cover is independent of the potentials. Its sparse sum is at most $C_\beta N^p x_Ne^{x_N}$, where $x_N=(C/\beta)e^{-c_1ND^2/\beta^2}$, and hence is $C'_\beta e^{-c_\beta N}$ after normalization by the Cardy scalar. Its zero-external term has exactly $N$ center sectors and a fixed finite number of compact central cubes per sector; (11)–(12) and the central source theorem bound their sum by $C_\beta N$. The diffuse complement obeys

$$
\exp\left[-c_2\kappa D^2N^2/\beta^2
+C_3(N^2+1)/\beta\right]
\tag{18}
$$

relative to the same scalar, by the uniform letter expansion of squashed-global (5)–(10). That expansion requires only compact scaled parameters and positive decay lower bounds; (6)–(7) provide both. The last condition in (16) absorbs (18).

Thus, on the full good circle,

$$
\boxed{
|I_N(s,d,z,\nu)|
\le C_{\eta_0,\beta}N
\exp[(N^2-1)\operatorname{Re}\mathcal F(s,d,z,\nu)].
}
\tag{19}
$$

The small ranks are included by enlarging the common constant on the compact physical family. Every choice above is independent of rank.

## Holomorphic disk and phase coverage

At fixed $(s,z,\nu)$, the original compact gauge contour does not depend on $d$. The positive decay inequalities (6) keep all chiral poles off it; balance also gives $\operatorname{Im}\Delta_i<\operatorname{Im}(\sigma+\tau)$ because the other two chiral decays are positive. The paired vector factor has no contour pole. Therefore

$$
\frac{I_N(s,d,z,\nu)}{N e^{(N^2-1)\mathcal F(s,d,z,\nu)}}
\tag{20}
$$

is holomorphic throughout the disk. Its denominator is a nonzero exponential. Maximum modulus extends (19) from $|d|=r$ to $|d|\le r$.

The Jacobian of (3) to $(\Delta_1,\Delta_2,\Delta_3,\sigma)$ is $s$, up to coordinate order, and is nonzero. The strict interior of the base inequalities can be chosen convex in $(s,z,\nu)$ before multiplication by the $d$ disk. Its image is a connected four-complex-dimensional domain containing the entire maximizing path at $t=t^\eta$ when $\beta$ is small. Restriction to compactly contained subdomains gives the uniform form of (19) needed for connected analytic propagation.

To verify full phase coverage, fix nested boxes $B^-_\epsilon\subset B^-_{2\epsilon}$ by

$$
\left|\frac{\theta_p}{\beta}+\frac1{\sqrt3}\right|<\epsilon,
\quad
\left|\frac{\theta_q}{\beta}+\frac1{\sqrt3}\right|<\epsilon,
\quad
d_{\mathbb T}(\theta_i,2\pi/3)<\epsilon,
\tag{21}
$$

and take their conjugates $B^+$. Choose $\epsilon$ small compared with $r$, the angular sector width, and $\lambda_0$. Choose the radius-tube width $\delta$ smaller still, with $\delta<\min(\eta_0/4,1/16)$.

On the closed outer minus box, the unique lifts near $2\pi/3$ obey $\sum_i\theta_i-\theta_p-\theta_q=2\pi$ for small $\beta$. Put

$$
v_1=\frac{\theta_p/\beta+it_p}{2\pi},\qquad
v_2=\frac{\theta_q/\beta+it_q}{2\pi}.
$$

Both lie near $v_0$. Choosing logarithms near one gives

$$
s=\beta v_0\exp\left[\frac{\Log(v_1/v_0)+\Log(v_2/v_0)}2\right],
\quad
d_* =\frac{\Log(v_1/v_0)-\Log(v_2/v_0)}2,
\tag{22}
$$

with $|d_*|<r/4$. Set $z=\Delta_1$, $\nu=\Delta_2-\Delta_3$, and define the virtual $d=0$ base by $\Delta_{2,3}^0=\Delta_{2,3}-s(\cosh d_*-1)$. The first decay is at least $(\eta_0-\delta)\beta/(2\pi)$, the other two are at least $(2/3-\delta)\beta/(2\pi)$, and the virtual-base correction is $O(\beta r^2)$. These quantities have strict buffers inside (4)–(6) after the stated choices. Its real leading centers in (7) differ from $1/3$ by $O(\epsilon+\beta)$, and the scaled imaginary parameters remain bounded uniformly along the entire $\eta$ interval. Thus the whole closed outer box is covered by (19).

Coefficient reality controls the conjugate box with the same constant. Its additive lift is $(-\overline\Delta,-\overline\sigma,-\overline\tau)$, with balancing constant $-1$ and conjugate action. The plus and minus actions are not identified by a periodic extension of the cubic expression.

## Uniform formal maximum

The formal maximum can be extended beyond the original small equal-decay neighborhood without a new saddle assumption. Put $b_0=\beta/(2\pi)$ and write

$$
\Delta_i=x_i+ib_0t_i,\qquad
\sigma=b_0t_p(A+i),\quad \tau=b_0t_q(C+i),
\qquad
\sum_i x_i=1+b_0(t_pA+t_qC),
\tag{23}
$$

with $x_i\in[0,1]$. Then

$$
\frac{b_0^2t_pt_q}{\pi}|\operatorname{Re}\mathcal F|
\le\frac{\prod_i\sqrt{1+b_0^2t_i^2}}
{\sqrt{1+A^2}\sqrt{1+C^2}}.
\tag{24}
$$

A trial point near $x_i=1/3$, $A=C=-1/\sqrt3$ has a uniform positive normalized value, so every maximizer lies in a fixed bounded $(A,C)$ set. On that set, eliminating $x_3$ using (23), the normalized action converges uniformly with two derivatives to

$$
x_1x_2x_3\frac{-(A+C)}{(1+A^2)(1+C^2)},\qquad \sum_i x_i=1.
\tag{25}
$$

The limit is independent of the electric decay ratios. Its unique global maximum is $\sqrt3/72$ at the trial point, and its four-coordinate Hessian is strictly negative there, as computed in [cardy-torus-variational.md, equations (7)–(10)](cardy-torus-variational.md). Compactness puts every finite-temperature maximizer in the same small convex neighborhood; uniform $C^2$ convergence makes the action strictly concave there. This proves uniqueness, the analytic dependence on all four radii, and the common negative Hessian. In particular,

$$
x_i=1/3+O_{\eta_0}(\beta),\qquad
A=-1/\sqrt3+O_{\eta_0}(\beta),\quad
C=-1/\sqrt3+O_{\eta_0}(\beta),\qquad
P_\beta(t)=\frac{C_0}{\beta^2t_pt_q}+O_{\eta_0}(\beta^{-1}),
\quad C_0=\frac{\pi^3}{6\sqrt3}.
\tag{26}
$$

The two angular variables need not be equal away from angularly symmetric radii. On the path $t=t^\eta$, uniqueness and angular exchange do give exact equality of the two periods. After reducing $\delta$ relative to $\epsilon$, the maxima and their conjugates lie in the inner boxes of (21), uniformly for small $\beta$.

## Exact exterior gap

The exterior estimate can be transferred directly from the established symmetric positive Haar energy, with no assumption about cancellation. At the $m$th Adams mode write $u=\beta m$ and

$$
A_m(t,\theta)=\prod_i(1-e^{-ut_i+im\theta_i}),\qquad
B_m(t,\theta)=(1-e^{-ut_p+im\theta_p})(1-e^{-ut_q+im\theta_q}),
\qquad f_m=1-\frac{A_m}{B_m}.
\tag{27}
$$

Along $t=t^\eta$, the two angular ratios equal one and $\sum_i t_i=2$. The product derivative gives, uniformly in all phases,

$$
|A_m(t^\eta,\theta)-A_m(t^{2/3},\theta)|
\le C u e^{-c_{\eta_0}u}.
$$

Since $|B_m|\ge(1-e^{-u})^2$, splitting the sum at $\beta m=1$ proves

$$
\sum_{m\ge1}\frac{|f_m(t^\eta,\theta)-f_m(t^{2/3},\theta)|}{m}
\le\frac{C_{\eta_0}}{\beta}.
\tag{28}
$$

For four further independent ratio changes of size $\delta$, all angular ratios stay at least $1/2$. The numerator variation has the same bound with an extra factor $\delta$, while

$$
|\partial_{t_p}B_m^{-1}|+|\partial_{t_q}B_m^{-1}|
\le\frac{Cu e^{-u/2}}{(1-e^{-u/2})^3}.
$$

The dependence of $t_q$ on the four independent coordinates contributes only a fixed factor. A second sum split at $u=1$ gives

$$
\sup_{\theta}\sum_{m\ge1}
\frac{|f_m(t,\theta)-f_m(t^{2/3},\theta)|}{m}
\le\frac{C_{\eta_0}}{\beta}+\frac{C_A\delta}{\beta^2},
\qquad t\in\mathcal T_\delta.
\tag{29}
$$

Here $C_A$ can be fixed on the small angular-ratio neighborhood; the numerator contribution $C_{\eta_0}\delta/\beta$ has been included in the first term. For the exact Haar energy $\mathcal E=\sum_m(\operatorname{Re}f_m-1)|\rho_m|^2/m$, the $-1$ terms cancel and $|\rho_m|\le1$. Thus (29) bounds its change for every probability measure, including those with infinite negative Haar energy.

Let $E$ be the closed complement of the inner pair in (21). The symmetric exclusion theorem, [cardy-torus-variational.md, equation (26)](cardy-torus-variational.md), gives one fixed $g_\epsilon>0$ with $\sup_{\theta\in E,\rho}\mathcal E_{\rm sym}\le(C_0-g_\epsilon)/\beta^2$. Consequently

$$
\sup_{t\in\mathcal T_\delta,\theta\in E,\rho}\mathcal E_t(\rho)
\le\frac{C_0-g_\epsilon+C_A\delta}{\beta^2}
+\frac{C_{\eta_0}}{\beta}.
\tag{30}
$$

Equation (26), and $|t_pt_q-1|\le C\delta$, give $P_\beta(t)\ge(C_0-C_P\delta)/\beta^2-C_F/\beta$. Choose

$$
\delta\le\frac{g_\epsilon}{4(C_A+C_P)},\qquad
\beta\le\frac{g_\epsilon}{4(C_{\eta_0}+C_F)},
\tag{31}
$$

in addition to the physical choices. Then (30) lies at least $g_\epsilon/(2\beta^2)$ below every $P_\beta(t)$ in the tube.

The exact-integral Haar upper proof is uniform on this compact parameter family. At fixed $\beta$, its Fourier tails decay geometrically with a common exponent because all five decays have a common positive lower bound. Its finite Fourier maxima range over the compact product of $\mathcal T_\delta$, the closed phase set, and probability measures. The same decreasing-cutoff argument as in [canonical-bound.md](canonical-bound.md) therefore bounds the exact index uniformly on $E$ by (30). If desired, subtract the continuous function $P_\beta(t)$ inside each finite maximum; the argument is unchanged. The abelian normalization and its inverse have bounded modulus uniformly over this compact family and do not affect the rank-squared rate.

Inside the closed outer boxes, (19) and the global formal maximum give the upper rate $P_\beta(t)$. The exterior and these two boxes overlap and cover the torus. This proves (2).

## Quantifier and limitation

The order is: fix $\eta_0$ and the compact scaled physical domain; fix the good period circle and nested phase boxes; choose the four-radius width $\delta$; fix the compact-theorem and analytic-width constants; choose $D$, then $\kappa$, then sufficiently small fixed $\beta$; finally take $N\to\infty$. All radius directions used by an eight-tilt argument remain available inside the open tube.

The resulting quantifier is

$$
\forall\eta_0>0\ \exists\beta_0(\eta_0)>0
\quad\forall\beta\in(0,\beta_0(\eta_0)):
\quad\text{the compact-interval conclusions hold.}
\tag{32}
$$

It is not proved that $\inf_{\eta_0>0}\beta_0(\eta_0)>0$. The light strip in (8) shrinks as $\eta_0\downarrow0$, and the compact-theorem constants can worsen. Thus neither a rank-dependent $\eta_N\to0$ nor a fixed-temperature passage all the way to $\eta=0$ follows from this note. Connected pressure propagation and local coefficient localization can be applied on each proved fixed compact tube; a dressed plateau lower rate requires further input.
