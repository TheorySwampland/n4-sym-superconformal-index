# Canonical neighborhood from a uniform index bound

Date: 2026-10-17. The full-index bound in [squashed-closure.md](squashed-closure.md), together with the optimized equal-angular value and the whole-torus phase exclusion, proves the exact local coefficient entropy on an open four-charge patch around every sufficiently large equal-charge point. This note gives the fixed-neighborhood analytic propagation, the positive radial curvature, the eight-tilt localization, and the uniform coverage construction needed for that conclusion. These new derivations, including the derivative conclusions, await independent review.

The propagation does not require a four-variable limit of the analytic prefactor. It does require an upper prefactor bounded relative to the known factor \(N\) at the equal-angular point. A bound only at exponential order is insufficient for this particular argument.

## Coordinate and input

Use independent additive coordinates
\[
w=(\Delta_1,\Delta_2,\Delta_3,\sigma),\qquad
\tau=\Delta_1+\Delta_2+\Delta_3-\sigma-1,
\]
\[
z(w)=(e^{2\pi i\Delta_1},e^{2\pi i\Delta_2},
e^{2\pi i\Delta_3},e^{2\pi i\sigma}),
\qquad
\mathcal F(w)=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau}.
\tag{1}
\]
Write \(J_N(w)=I_{SU(N)}(z(w))\), and put \(n=N^2\). The logarithmic fugacity radii and phases satisfy
\[
2\pi iw=-\boldsymbol\beta+i\boldsymbol\theta,
\qquad
\boldsymbol\beta\in K.
\tag{2}
\]
Thus \(w=x+i\boldsymbol\beta/(2\pi)\), with \(\boldsymbol\theta=2\pi x\). The fourth coordinate is the radius of \(p=y\); the radius of \(q\) is \(e^{-\beta_1-\beta_2-\beta_3+\beta_4}\).

Fix a sufficiently small positive angular radius \(\beta\), and let
\[
\boldsymbol\beta_0=(2\beta/3,2\beta/3,2\beta/3,\beta).
\]
The optimized equal-angular point is
\[
\tau_*=-\xi/2+i\beta/(2\pi),\qquad
\Delta_*=(1+2\tau_*)/3,\qquad
w_0=(\Delta_*,\Delta_*,\Delta_*,\tau_*),
\tag{3}
\]
where \(\xi\) is the small positive solution of
\[
\beta=\pi\sqrt3\,\xi
\sqrt{\frac{1-\xi}{1+3\xi}}.
\]
The full-index theorem in [cardy-optimized.md, equation (2)](cardy-optimized.md) gives
\[
\frac{J_N(w_0)}{N e^{(n-1)\mathcal F(w_0)}}
\longrightarrow c_\beta=F_\infty(\tau_*)\ne0
\tag{4}
\]
in the directly transported contour convention. A rank-dependent unit phase can instead be removed from the normalization; none of the modulus conclusions depends on it.

The local analytic input is a polydisc
\[
\mathcal P_R=\{w:|w_j-w_{0,j}|<R_j,\ 1\le j\le4\},
\]
whose closure lies in the convergence chamber and avoids \(\sigma\tau=0\), such that
\[
\boxed{
|J_N(w)|\le C_\beta N
e^{(n-1)\operatorname{Re}\mathcal F(w)}
\quad(w\in\mathcal P_R)
}
\tag{5}
\]
for all sufficiently large \(N\), with fixed \(R_j>0\) and \(C_\beta<\infty\). This is a bound for the full original index, including its central copies, sparse complement, and diffuse complement.

Equation (5) is the restriction of [squashed-closure.md, equation (4)](squashed-closure.md) to a genuine four-complex-dimensional polydisc. The exact physical sparse estimate used there is [squashed-light-interface.md, equation (35)](squashed-light-interface.md). The named input is retained here to make the analytic implication and its prefactor requirement explicit.

If a contour estimate is first stated with a common radius \(R\) for all five additive potentials, it contains an independent four-coordinate polydisc of radius \(R/4\): indeed \(|\delta\tau|\le\sum_{j=1}^4|\delta w_j|\). More generally, require \(\sum_jR_j\) to lie within the allowed \(\tau\)-radius. The corresponding logarithmic fugacity radii are \(2\pi R_j\).

## Fixed analytic propagation

Define the holomorphic normalized function
\[
h_N(w)=\frac{J_N(w)}{N e^{(n-1)\mathcal F(w)}}.
\tag{6}
\]
Equations (4)–(5) say that \(\sup_{\mathcal P_R}|h_N|\le C_\beta\) and \(h_N(w_0)\to c_\beta\ne0\). Put
\[
\rho_*=
\frac{|c_\beta|}{4C_\beta+|c_\beta|}.
\tag{7}
\]
For \(w\in\mathcal P_{\rho_*R}\), let
\(\rho=\max_j|w_j-w_{0,j}|/R_j\). If \(\rho>0\), restrict \(h_N\) to the complex radial disk
\[
\zeta\longmapsto
w_0+\frac\zeta\rho(w-w_0),\qquad |\zeta|<1.
\]
Its Taylor coefficients have modulus at most \(C_\beta\). Therefore
\[
|h_N(w)-h_N(w_0)|
\le C_\beta\frac\rho{1-\rho}
\le |c_\beta|/4.
\]
For all sufficiently large \(N\), (4) also gives
\(|h_N(w_0)-c_\beta|\le|c_\beta|/4\). Consequently
\[
\boxed{
|h_N(w)-c_\beta|\le |c_\beta|/2,
\qquad |h_N(w)|\ge |c_\beta|/2
\quad(w\in\mathcal P_{\rho_*R}).
}
\tag{8}
\]
This is a fixed neighborhood, independent of rank.

The function \(\ell_N=\log(h_N/c_\beta)\) has its principal branch there, with \(|\ell_N|\le\log2\). On any smaller fixed polydisc, Cauchy's estimates bound every fixed derivative of \(\ell_N\), uniformly in rank. A compatible holomorphic logarithm of the full index is
\[
\log J_N=(n-1)\mathcal F+\log N+\log c_\beta+\ell_N.
\tag{9}
\]
Thus
\[
\frac1n\log|J_N(w)|
=\operatorname{Re}\mathcal F(w)
+O_\beta\!\left(\frac{\log N}{N^2}\right)
\tag{10}
\]
uniformly there. For every fixed positive-order multi-index \(\nu\),
\[
\partial_w^\nu\!\left(\frac{\log J_N}{n-1}\right)
=\partial_w^\nu\mathcal F+O_{\beta,\nu}(N^{-2}).
\tag{11}
\]
The same statement in logarithmic fugacity coordinates uses
\(\partial_{\log z_j}=(2\pi i)^{-1}\partial_{w_j}\).

There is no assertion that \(h_N\) converges throughout this neighborhood. The bounded logarithmic correction is sufficient. Nor does this argument presume that the finite-rank index has its exact phase maximum at the scalar maximizing phase.

### Prefactor requirement

The ratio of the upper prefactor to the known center prefactor must be bounded for this universal deduction. If an allowance \(A_N\to\infty\) is permitted for \(h_N\), then
\[
h_N(w)=c_\beta\left(1-A_N
\frac{w_1-w_{0,1}}{R_1}\right)
\tag{12}
\]
has the required nonzero center value and an allowed upper bound of order \(A_N\), but has a zero approaching \(w_0\). Thus an upper prefactor \(N^p\), \(p>1\), or even \(N\log N\), does not by itself give (8) when the center normalization is \(N\).

The \(N\) in (5) is the actual normalization proved in [squashed-closure.md, equations (12)–(14)](squashed-closure.md). The zero-external term has exactly \(N\) center copies; each is a fixed finite signed combination of asymmetric compact central cubes, with scalar \(e^{(n-1)\mathcal F}\) and a bounded normalized factor. Taking the modulus of this finite combination costs only a constant independent of rank. Polynomial factors in the sparse complement are absorbed by its \(e^{-c_\beta N}\) loss. The resulting upper prefactor is therefore \(O(N)\), as required for (8), and agrees with the nonzero center normalization in [cardy-optimized.md](cardy-optimized.md).

## Radius curvature and charge map

The formal variational theorem in [cardy-torus-variational.md, equations (12)–(24)](cardy-torus-variational.md) supplies a real-analytic phase maximizer
\[
w_*(\boldsymbol\beta)
=x_*(\boldsymbol\beta)+i\boldsymbol\beta/(2\pi),
\qquad
P(\boldsymbol\beta)
=\operatorname{Re}\mathcal F(w_*(\boldsymbol\beta)),
\tag{13}
\]
on a genuine four-radius neighborhood of \(\boldsymbol\beta_0\). Shrink this neighborhood so that \(w_*(\boldsymbol\beta)\) lies inside the fixed nonvanishing polydisc from (8). The same formal theorem identifies
\[
P=\mathcal G_{\rm geom},\qquad
\alpha(\boldsymbol\beta)
=\frac1{2\pi i}\partial_w\mathcal F(w_*(\boldsymbol\beta))
\in\mathbb R^4,
\qquad \nabla P=-\alpha.
\tag{14}
\]

For clarity, the sign and radius factors can be derived directly. Write
\[
\partial_w^2\mathcal F=A+iB,
\qquad A,B\text{ real symmetric},\qquad A<0.
\]
The negative definiteness of the phase Hessian \(A\) is proved at the symmetric branch in [cardy-phase-localization.md](cardy-phase-localization.md) and persists nearby. With \(t=\boldsymbol\beta/(2\pi)\), the real Hessian of \(\operatorname{Re}\mathcal F(x+it)\), in variables \((x,t)\), is
\[
\begin{pmatrix}A&-B\\-B&-A\end{pmatrix}.
\tag{15}
\]
Differentiating phase stationarity gives \(A\,dx_*-B\,dt=0\). Taking the Schur complement therefore yields
\[
\boxed{
D^2_{\boldsymbol\beta}P
=-\frac{A+BA^{-1}B}{4\pi^2}>0,
\qquad
D_{\boldsymbol\beta}\alpha
=\frac{A+BA^{-1}B}{4\pi^2}<0.
}
\tag{16}
\]
Both terms in \(A+BA^{-1}B\) are negative semidefinite, and the first is negative definite. The map \(\boldsymbol\beta\mapsto\alpha\) is consequently a local real-analytic diffeomorphism. After shrinking to an open neighborhood \(V\), it is one-to-one there and has open image
\[
\mathcal O=\alpha(V)\subset\operatorname{int}C.
\tag{17}
\]

## Matching whole-torus input

Propagation gives the lower bound at every nearby phase optimum:
\[
|J_N(w_*(\boldsymbol\beta))|
\ge\frac{|c_\beta|}{2}N
e^{(n-1)P(\boldsymbol\beta)}
\quad(\boldsymbol\beta\in V).
\tag{18}
\]
Here the fixed constant \(c_\beta\) is the one at the original symmetric base point; it is not an asserted limiting prefactor at the new radius.

The independent global input for coefficient localization is
\[
\boxed{
\limsup_{N\to\infty}\frac1n
\log M_N(\boldsymbol\beta)
\le P(\boldsymbol\beta),
\qquad
M_N(\boldsymbol\beta)
=\max_{\theta\in\mathbb T^4}
|I_N(e^{-\boldsymbol\beta+i\theta})|,
\quad\boldsymbol\beta\in V.
}
\tag{19}
\]
A bound only on the propagation polydisc does not imply (19). Here the full-index estimate in squashed-closure.md covers both surviving phase neighborhoods, while [cardy-torus-variational.md](cardy-torus-variational.md) supplies the formal global phase maximum \(P\) and the strict exact-index gap outside those neighborhoods. The uniform coverage construction below combines these ingredients under independent radius variations and proves (19); the conclusion is also recorded in [squashed-closure.md, equation (18)](squashed-closure.md). Thus the whole-torus comparison is supplied separately from the local propagation argument.

Equations (18)–(19) give
\[
\frac1n\log M_N(\boldsymbol\beta)
\longrightarrow P(\boldsymbol\beta).
\tag{20}
\]
They also identify the exact positive squared-coefficient pressure. Set
\[
Z_N(\boldsymbol\beta)
=\sum_a|c_N(a)|^2e^{-2\boldsymbol\beta\cdot a}
=\int_{\mathbb T^4}|I_N(e^{-\boldsymbol\beta+i\theta})|^2
\frac{d^4\theta}{(2\pi)^4}.
\tag{21}
\]
The upper bound follows from \(Z_N\le M_N^2\). For the lower bound, integrate over a phase ball of radius \(1/N\) around \(w_*(\boldsymbol\beta)\). Phase stationarity and bounded second derivatives give
\(\operatorname{Re}\mathcal F\ge P-C/N^2\) there. Equation (8) bounds the normalized index away from zero on the whole ball. Its four-dimensional phase volume is of order \(N^{-4}\), while the squared center prefactor is \(N^2\). Hence, locally uniformly in \(\boldsymbol\beta\),
\[
Z_N(\boldsymbol\beta)
\ge c_VN^{-2}e^{2(n-1)P(\boldsymbol\beta)},
\qquad
\boxed{\frac1{2n}\log Z_N(\boldsymbol\beta)
\longrightarrow P(\boldsymbol\beta).}
\tag{22}
\]
No positivity of the original gauge integrand has entered. The positive object here is the exact coefficient norm in (21).

## Eight-tilt localization

Fix \(\boldsymbol\beta\in V\), write \(\alpha=-\nabla P(\boldsymbol\beta)\), and let \(\epsilon>0\). For each coordinate and sign choose a sufficiently small \(u>0\), with \(\boldsymbol\beta\mp ue_j\in V\), such that
\[
P(\boldsymbol\beta\mp ue_j)
\le P(\boldsymbol\beta)\pm u\alpha_j+u\epsilon/2.
\tag{23}
\]
This follows from differentiability. The exact nonnegative squared coefficients satisfy
\[
\begin{aligned}
&\sum_{\pm(a_j/n-\alpha_j)\ge\epsilon}
|c_N(a)|^2e^{-2\boldsymbol\beta\cdot a}\\
&\qquad\le e^{-2nu(\pm\alpha_j+\epsilon)}
Z_N(\boldsymbol\beta\mp ue_j)
\le e^{2n[P(\boldsymbol\beta)-u\epsilon/2+o(1)]}.
\end{aligned}
\tag{24}
\]
There are eight tails. Compared with (22), their total is exponentially smaller than \(Z_N(\boldsymbol\beta)\). The weighted squared mass in
\(\|a/n-\alpha\|_\infty<\epsilon\) therefore has scaled logarithm tending to \(P(\boldsymbol\beta)\).

Removing the weight changes its logarithm divided by \(2n\) by a quantity between
\(\boldsymbol\beta\cdot\alpha-\epsilon\|\boldsymbol\beta\|_1\) and
\(\boldsymbol\beta\cdot\alpha+\epsilon\|\boldsymbol\beta\|_1\).
Each fixed intensive window contains \(O(N^8)\) lattice points. Cauchy–Schwarz therefore changes the resulting exponential rate by zero when replacing the square-root squared norm by the absolute coefficient sum. Taking the two rank limits and then \(\epsilon\downarrow0\) gives
\[
\boxed{
s_-(\alpha)=s_+(\alpha)
=P(\boldsymbol\beta)+\boldsymbol\beta\cdot\alpha
=\widehat s_{\rm dress}(\alpha),
\qquad \alpha\in\mathcal O.
}
\tag{25}
\]
The last equality is the exact formal geometric Legendre identity from [cardy-torus-variational.md](cardy-torus-variational.md). Its maximizing core is undressed on this neighborhood. The entropy is positive there, so the added one in the question's coefficient-window definition has no effect.

The conclusion concerns every rank sequence; it uses no subsequence of charges, divisibility assumption, or individual coefficient saddle. All cancellation within each exact coefficient is retained.

## Open charge patch

At the base point,
\[
\alpha(\boldsymbol\beta_0)=(u_*,u_*,u_*,0),
\qquad
u_*=\frac{(1-\xi)(1+2\xi)^2}{54\xi^3}
=\frac1{54\xi^3}+\frac1{18\xi^2}-\frac2{27}.
\tag{26}
\]
On the small branch, \(\beta(\xi)\) is strictly increasing and \(u_*(\xi)\) is strictly decreasing. Moreover
\[
u_*(\beta)\sim\frac{\pi^3}{6\sqrt3\,\beta^3}
\qquad(\beta\downarrow0).
\tag{27}
\]
Inputs (5) and (19) hold for every sufficiently small fixed \(\beta>0\), by squashed-closure.md and the coverage argument below. The sets \(\mathcal O\) therefore form an open union containing every equal-charge point \((u,u,u,0)\) with \(u\) sufficiently large. Each individual patch is genuinely four-dimensional, including electric imbalances and nonzero angular-charge difference. Its size may depend on the fixed base temperature; no uniform width as \(\beta\downarrow0\) is asserted.

On each patch, define \(S(\alpha)=P(\boldsymbol\beta(\alpha))+\boldsymbol\beta(\alpha)\cdot\alpha\). Then
\[
\nabla_\alpha S=\boldsymbol\beta(\alpha),
\qquad
D^2_\alpha S=-[D^2_{\boldsymbol\beta}P]^{-1}<0.
\tag{28}
\]
The coefficient entropy is therefore real analytic and strictly concave on a sufficiently small patch. This is compatible with its geometric identification and does not address the dressed plateaus elsewhere in the full domain.

## Uniform phase coverage

Here is the domain construction establishing the whole-torus input (19) from [squashed-closure.md, equation (4)](squashed-closure.md). That theorem supplies uniformity on fixed small compact sets of the dominant scaled ratios, with a period neighborhood independent of \(\beta/D\). The construction retains this uniformity through the two-box exclusion and the four-radius variation.

### Fixed outer parameter domain

Put
\[
v_0=\frac{-1/\sqrt3+i}{2\pi}.
\]
Choose a small fixed complex neighborhood of \(v_0\), a small fixed splitting disk, and small fixed electric margins so that
\[
\begin{gathered}
s=\beta v,\qquad |v-v_0|\le a_0,
\qquad |d|\le r_{\rm amb},\\
\sigma=se^d,\qquad\tau=se^{-d},\\
\Delta_i=\frac{1+2s\cosh d}{3}+\lambda_i,
\qquad \sum_i\lambda_i=0,\\
|\operatorname{Re}\lambda_i|\le\lambda_0,
\qquad |\operatorname{Im}\lambda_i|\le a_0\beta
\end{gathered}
\tag{29}
\]
stays inside the uniform physical domain. Specifically, the angular periods stay in a common upper-half-plane sector, all five decay rates are bounded below by a fixed positive multiple of \(\beta\), and the real leading electric potentials stay close to \(1/3\). The parameters \(a_0,r_{\rm amb},\lambda_0\) are fixed before \(\beta\).

The real-leading-potential representation assumed by the physical bound is explicit throughout (29):
\[
d_i^{\rm el}=\frac13+\operatorname{Re}\lambda_i,
\qquad
e_i=\frac{2v\cosh d}{3}
+i\frac{\operatorname{Im}\lambda_i}{\beta},
\qquad
\Delta_i=d_i^{\rm el}+\beta e_i.
\tag{30}
\]
Here \(\sum_i d_i^{\rm el}=1\), \(\sum_i e_i=v(e^d+e^{-d})\), and all scaled parameters range over a fixed compact set. In particular, the allowed real electric deviations need not be of order \(\beta\). Their imaginary deviations do have that scale, as required to remain in the convergence chamber.

Choose one fixed \(0<r<r_{\rm amb}/2\) such that \(e^{2r}\) is a quadratic irrational. For example, take \(e^{2r}=1+\sqrt2/L\) with one sufficiently large fixed integer \(L\). The entire circle \(|d|=r\), with the other parameters in a slightly smaller compact set in (29), remains in the same physical domain. Neither \(r\) nor \(L\) is subsequently changed as \(D\), \(\beta\), or \(N\) varies.

### Nested surviving phase box

Keep the reference temperature \(\beta\) fixed when varying the four radii. Write
\[
t_i=\boldsymbol\beta_i/\beta,\qquad
t_p=\boldsymbol\beta_4/\beta,\qquad
t_q=t_1+t_2+t_3-t_p.
\]
For an initial radius neighborhood require
\[
|t_i-2/3|<\delta_0,\qquad |t_p-1|<\delta_0,
\qquad 0<\delta_0<1/8.
\tag{31}
\]
Then \(|t_q-1|<4\delta_0\), so all normalized decay rates stay positive.

Let \(B^-_\epsilon\) be the phase neighborhood defined by
\[
\left|\frac{\theta_p}{\beta}+\frac1{\sqrt3}\right|<\epsilon,
\qquad
\left|\frac{\theta_q}{\beta}+\frac1{\sqrt3}\right|<\epsilon,
\qquad
d_{\mathbb T}(\theta_i,2\pi/3)<\epsilon,
\tag{32}
\]
and let \(B^+_\epsilon\) be its conjugate. Use the nested pair \(B^\pm_\epsilon\subset B^\pm_{2\epsilon}\). The exterior estimate will be applied to the complement of the inner pair; the full-index local bound will cover the closed outer pair. This overlap prevents a domain-boundary gap.

In the outer minus box, choose the unique scalar lifts near \(2\pi/3\), and write
\(\theta_p=\beta u\), \(\theta_q=\beta v'\). If
\[
6\epsilon+2\beta(1/\sqrt3+2\epsilon)<\pi,
\]
multiplicative balancing forces the integer lift relation
\(\sum_i\theta_i-\theta_p-\theta_q=2\pi\). Consequently
\[
\begin{aligned}
v_1&=\sigma/\beta=(u+it_p)/(2\pi),\\
v_2&=\tau/\beta=(v'+it_q)/(2\pi),\\
d_i^{\rm el}
&=\frac{\theta_i-(\theta_p+\theta_q)/3}{2\pi},\\
e_i&=\frac{u+v'}{6\pi}+\frac{it_i}{2\pi}
\end{aligned}
\tag{33}
\]
give exactly \(\Delta_i=d_i^{\rm el}+\beta e_i\), \(\sum_i d_i^{\rm el}=1\), and \(\sum_i e_i=v_1+v_2\). In particular,
\[
|d_i^{\rm el}-1/3|
\le\frac{\epsilon}{\pi}
+\frac{\beta(1/\sqrt3+2\epsilon)}{3\pi},
\qquad
\left|e_i-\frac{-1/\sqrt3+i}{3\pi}\right|
\le\frac{2\epsilon}{3\pi}+\frac{\delta_0}{2\pi}.
\tag{34}
\]
The fixed scalar-phase offsets therefore enter the real \(d_i^{\rm el}\). They do not produce an \(\epsilon/\beta\) divergence in the scaled \(e_i\).

Choose logarithms near one, and set
\[
L_a=\Log(v_a/v_0),\qquad
s=\beta v_0e^{(L_1+L_2)/2},\qquad
d=(L_1-L_2)/2.
\tag{35}
\]
This selects the upper-half-plane square root of \(\sigma\tau\). The principal square root without that branch convention can have the wrong sign. If \(\eta=\max_a|v_a/v_0-1|<1/2\), then \(|d|\le\eta/(1-\eta)\). Taking the fixed \(\epsilon,\delta_0\) sufficiently small compared with \(r,a_0,\lambda_0\), and then \(\beta\) small, puts the entire closed outer box in
\[
|s/\beta-v_0|<a_0/2,\qquad |d|<r/4,
\qquad |\operatorname{Re}\lambda_i|<\lambda_0/2,
\qquad |\operatorname{Im}\lambda_i|<a_0\beta/2.
\tag{36}
\]
Indeed, with \(\bar t=(t_1+t_2+t_3)/3\),
\[
\lambda_i=d_i^{\rm el}-\frac13
+\frac{i\beta}{2\pi}(t_i-\bar t).
\tag{37}
\]
Holding \(s,\lambda\) fixed and moving \(d\) around the whole circle \(|d|=r\) stays inside the outer compact domain (29). This is the required uniform circle coverage.

### Uniform coefficient width

The parameter-circle estimate in [squashed-source.md, equations (29)–(38)](squashed-source.md) gives
\[
\inf_{|d|=r}
\frac{|1-e^{2\pi im e^{\pm2d}}|}
{\max(1,|e^{2\pi im e^{\pm2d}}|)}
\ge\frac{c_r}{m}.
\tag{38}
\]
The constant \(c_r>0\) is fixed independently of \(D,\beta,N\). The proof uses the quadratic irrationality at both real endpoints and the imaginary part away from them. It applies uniformly for all \(s/\beta\) and independent electric potentials in (29), since the small divisor depends only on \(d\).

For a common strict physical bracket margin \(a>0\), the modular exponential factors obey, uniformly on this compact family,
\[
|H_\omega|\le e^{-c/\beta},\qquad
|T_{i,\omega}|,|R_{i,\omega}|
\le e^{-ca/\beta}.
\]
Normalizing each ladder numerator and denominator by
\(\max(1,|e^{2\pi i e^{\pm2d}}|^m)\), then using (38), gives
\[
|a_{\omega,m}|\le
C_r\beta^{-P}m^k e^{-ca m/\beta}.
\tag{39}
\]
For the basic quadratic source displayed in squashed-source.md, one can take \(P=k=0\); fixed derivatives and physical one-body prefactors may add fixed powers. Summing over unequal electric flavors changes only the fixed numerator count. The constants can be chosen independently of \(D\downarrow0\); a margin \(a\asymp D\) is kept in the exponential, and \(\beta\) is taken smaller afterward.

For a common minimal margin \(a_{\min}\), reserve a single annular width satisfying
\[
CR_{\max}+C_\lambda
<h<\frac{c a_{\min}}{4\beta},
\qquad R_{\max}\le C_0D/\beta.
\tag{40}
\]
Choose the fixed ratio of the available heavy or residual analytic margin to the physical core width large enough before decreasing \(D\). This leaves (40) uniformly feasible across the whole parameter box; a merely unspecified margin comparable to \(D\) would not guarantee the required width. Central chiral margins are bounded below by a fixed constant, while [squashed-light-interface.md](squashed-light-interface.md) supplies the common residual margin for the sparse-core heavy/light decomposition. With \(\beta\ll a_{\min}\), equation (39) gives the common exponentially small Wiener and Gaussian-decoupling norms. No field width is chosen separately at different points of the surviving phase box.

Using the full-index boundary estimate proved in squashed-closure.md on \(|d|=r\), apply maximum modulus to
\(J_N(s,d,\lambda)e^{-(n-1)\mathcal F(s,d,\lambda)}/N\), holding \(s,\lambda\) fixed. The original compact gauge contour is parameter independent and all fugacity decay rates stay positive, so this grouped function is holomorphic throughout the disk. The resulting upper bound covers (36). A central-chart estimate alone would not authorize this step for the whole index.

### Conjugate branch and integer lift

The exact coefficient reality gives
\(I_N(\overline z)=\overline{I_N(z)}\). The conjugate phase box is therefore controlled with exactly the same constant, using
\[
(\Delta_i,\sigma,\tau)
\longmapsto(-\overline\Delta_i,-\overline\sigma,-\overline\tau).
\tag{41}
\]
The logarithmic radii are unchanged. The additive balancing constant becomes \(-1\), and the scalar lifts lie near \(-1/3\). On this chart the cubic action is the conjugate of (1). This avoids applying the same Gaussian contour orientation to the opposite angular sector.

If instead one uses scalar lifts near \(2/3\), they are \(\Delta_i^{\rm pos}=1-\overline\Delta_i\), the balancing constant is \(2\), and the action uses \(\prod_i(\Delta_i^{\rm pos}-1)\), not \(\prod_i\Delta_i^{\rm pos}\). Integer changes of additive lifts preserve the multiplicative index but do not make the displayed rational action globally periodic. The chart choice in (41) keeps the action and the exact index consistent throughout the conjugate box.

### Parameter order and global conclusion

The construction has the following order.

* Fix the compact dominant scaled sector, the electric leading-potential margin, and one good splitting radius \(r\). Then choose fixed nested phase widths \(\epsilon,2\epsilon\) and a preliminary relative radius width \(\delta_0\) satisfying (36).
* Fix the analytic-margin/core-width ratio, FI and finite-domain constants. Choose the physical cover width \(D\), then the sparse fraction, using the uniform constants on the fixed outer parameter domain.
* Choose sufficiently small fixed \(\beta>0\). This enforces the source smallness despite the fixed constant \(C_r\), all physical endpoint conditions, the integer lift in (33), and the strict exterior phase gap. The optimized point lies strictly inside the inner box because its scaled angular phase is \(-1/\sqrt3+O(\beta)\).
* At this fixed temperature, shrink the genuine four-radius neighborhood inside (31) so that the exterior gap and the formal pressure theorem persist. Only then take \(N\to\infty\).

More explicitly, let \(E\) be the closed complement of \(B^-_\epsilon\cup B^+_\epsilon\). The known exclusion theorem gives at the symmetric radius
\[
\limsup_N\frac1n\log\sup_{\theta\in E}|I_N|
\le\frac{C_0-\eta_\epsilon}{\beta^2}<P_*(\beta).
\tag{42}
\]
Upper semicontinuity of this restricted canonical upper function and continuity of \(P\) preserve a strictly positive gap on a smaller four-radius neighborhood. The local full-index bound covers both closed outer boxes, while the formal action there is at most \(P(\boldsymbol\beta)\). These three sets cover the entire torus with overlap. Their maximum therefore proves (19).

The same fixed parameter family also contains a genuine four-complex-dimensional neighborhood of \(w_0\). The holomorphic map
\((s,d,\lambda_1,\lambda_2)\mapsto(\Delta_1,\Delta_2,\Delta_3,\sigma)\), with \(\lambda_3=-\lambda_1-\lambda_2\), has determinant \(2s\ne0\). Its interior at each fixed \(\beta\) supplies the polydisc required in (5). The allowed polydisc may have size of order \(\beta\); it is fixed with respect to rank, which is all the propagation lemma needs.

A period theorem valid only for \(|d|\le c\beta/D\) would not establish this coverage. It would force the phase width to shrink with temperature, while (42) was proved with \(\epsilon\) fixed before taking \(\beta\) small. Substituting such a shrinking width would require a new quantitative exterior theorem and a compatible hierarchy. The fixed-period-domain hypothesis in the present construction is therefore substantive, not a choice that can be made after the temperature limit.

## Scope

The full-index bound in squashed-closure.md supplies (5), and its combination with the uniform phase coverage supplies (19). Equations (8)–(11), (16), and (25) consequently establish nonvanishing and logarithmic derivatives on a fixed complex neighborhood, positive radial curvature, and the exact signed-coefficient window entropy on the open set (17). The union over sufficiently small fixed temperatures contains all sufficiently large equal-charge points and a four-dimensional neighborhood of each.

These new derivations await independent review. The geometric maximizing cores on this open set are undressed. The universal proposition remains unresolved: this result does not determine a genuinely dressed plateau, the benchmark \((5,3,3,0)\), the phase interfaces, or every smaller ordinary black hole. No extension from the established open set to the entire domain is asserted.
