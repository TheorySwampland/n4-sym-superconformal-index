# One function reduction of the Kasner core

The local Kasner pattern \((-1/2,1/2,1/2,1/2,0^5)\) admits a consistent homogeneous reduction of the tree-level NS–NS duality-invariant action to one scale variable and the shifted dilaton. Equal magnitudes of the four active Hubble parameters reduce every multitrace invariant to a function \(F(H)\).

In the canonical homogeneous field basis, the known type-II correction gives

\[
\boxed{
F(H)=4H^2+\frac{5\zeta(3)}{16}\alpha'^3H^8
+\text{terms beyond order }\alpha'^3.}
\tag{1}
\]

The full function is not determined by duality or by this coefficient. If it were smooth and strictly convex with \(F'>0\) for all positive \(H\), the branch running toward larger \(H\) would reach divergent curvature in finite proper time in these variables. This is a conditional property of a chosen reduced action, not a theorem about the completed string background or the current correlator. Restricted field redefinitions can remove all the higher powers perturbatively, so nonperturbative conclusions require control of the field basis and the probe couplings.

## Scope of the homogeneous action

Use a diagonal string-frame metric

\[
ds^2=-n(t)^2dt^2+\sum_{i=1}^9e^{2\beta_i(t)}dy_i^2,
\qquad B_{\mu\nu}=0,
\]

\[
\Phi=2\phi-\sum_i\beta_i,\qquad
\mathcal D=\frac1n\frac d{dt},\qquad
H_i=\mathcal D\beta_i.
\tag{2}
\]

In a canonical field basis, the homogeneous massless tree-level action has the form

\[
I=\int dt\,n e^{-\Phi}
\left[-(\mathcal D\Phi)^2+V(H_1,\ldots,H_9)\right],
\tag{3}
\]

where \(V\) is a sum of the permitted even trace and multitrace invariants. The general classification and its field-redefinition qualification are given in Hohm–Zwiebach, [Duality Invariant Cosmology to all Orders in \(\alpha'\), sections 2 and 4.2](https://arxiv.org/html/1905.06963#S2). A formal all-orders classification is not a known convergent or resummed type-II action.

This is a reduction within the stated homogeneous NS–NS sector. In the [current string-scale limit](current-string-scale.md), the sphere curvature and the classical RR scale vanish at leading order in string units while the Kasner curvature remains finite. That motivates testing this leading sector. It does not prove that the exact AdS current problem, its massive fields, or its RR mixing can be discarded uniformly throughout a completed core.

## Consistency with every multitrace

For a diagonal metric and zero \(B\)-field,

\[
\operatorname{Tr}\bigl[(\mathcal D\mathcal S)^{2k}\bigr]
=2(-4)^k\sum_iH_i^{2k}.
\tag{4}
\]

Thus \(V\) is symmetric under permutations of the directions and even in every \(H_i\). Consider

\[
H_i=\sigma_iH,\qquad
(\sigma_1,\ldots,\sigma_9)=(-1,1,1,1,0,0,0,0,0),
\]

\[
\beta_i=\sigma_i\beta+\text{constant},
\qquad H=\mathcal D\beta,
\qquad
F(H)=V(-H,H,H,H,0^5).
\tag{5}
\]

Permutation and sign symmetry imply

\[
\left.\frac{\partial V}{\partial H_i}\right|_{(5)}
=
\begin{cases}
\sigma_iF'(H)/4,&i\leq4,\\
0,&i>4.
\end{cases}
\tag{6}
\]

The full scale equations from (3) are conservation of
\(e^{-\Phi}\partial V/\partial H_i\). Equation (6) makes the four active equations identical up to their constant signs and makes every spectator equation vanish. Independent coordinate reflections leave the diagonal, zero-\(B\) ansatz invariant and eliminate the corresponding off-diagonal equations in this invariant action. The ansatz therefore gives a consistent sector, not merely an evaluation of the action on an arbitrary metric.

It selects charges in the ratio

\[
Q_i=\frac{\sigma_i}{4}Q,\qquad Q_i=0\ (i>4).
\]

Those ratios match the equal-magnitude Kasner branch. Arbitrary anisotropic initial charges are not described by this reduction.

Every trace in (4) becomes \(8(-4)^kH^{2k}\); products only change its coefficient. Hence

\[
I_{\mathrm{red}}
=\int dt\,n e^{-\Phi}
\left[-(\mathcal D\Phi)^2+F(H)\right],
\qquad
F(H)=4H^2+\sum_{k\geq2}f_k\alpha'^{\,k-1}H^{2k}.
\tag{7}
\]

The statement holds order by order, and also for any actual function \(V\) preserving these symmetries if such a nonperturbative definition is supplied.

## Known type II coefficient

Codina–Hohm–Marques, [String Dualities at Order \(\alpha'^3\), equation (2.22)](https://arxiv.org/html/2012.15677#S2), gives the canonical homogeneous correction

\[
\mathcal L_{\alpha'^3}
=\frac{\alpha'^3\zeta(3)}{2^{15}}
\left[
-3\operatorname{Tr}(\mathcal D\mathcal S)^8
+\left(\operatorname{Tr}(\mathcal D\mathcal S)^4\right)^2
\right].
\tag{8}
\]

Type-II corrections at orders \(\alpha'\) and \(\alpha'^2\) vanish. For the four active directions,

\[
\operatorname{Tr}(\mathcal D\mathcal S)^8=2048H^8,
\qquad
\operatorname{Tr}(\mathcal D\mathcal S)^4=128H^4,
\]

so the combination in (8) is \(10240H^8\), proving (1). More generally, \(m\) equal-magnitude active directions give the coefficient \(m(2m-3)\zeta(3)/64\).

The resulting small-curvature expansions are

\[
\begin{aligned}
F'(H)&=8H+\frac{5\zeta(3)}2\alpha'^3H^7+\cdots,\\
F''(H)&=8+\frac{35\zeta(3)}2\alpha'^3H^6+\cdots,\\
\mathscr G(H):=HF'(H)-F(H)
&=4H^2+\frac{35\zeta(3)}{16}\alpha'^3H^8+\cdots.
\end{aligned}
\tag{9}
\]

These signs hold in the controlled weak-curvature expansion. They do not establish positivity or convexity at \(H\sqrt{\alpha'}=O(1)\).

No exact summed type-II function for this sector was identified in the inspected primary sources. The freely completed bosonic examples in [2402.05870v3](https://arxiv.org/html/2402.05870v3), and the distinct HSZ model studied in [2211.09757](https://arxiv.org/abs/2211.09757), do not determine it.

## Lapse and field equations

Vary the lapse before choosing \(n=1\). The constraint, shifted-dilaton equation, and scale equation are

\[
\boxed{
\begin{aligned}
(\mathcal D\Phi)^2&=HF'-F=\mathscr G(H),\\
2\mathcal D^2\Phi-(\mathcal D\Phi)^2-F&=0,\\
\mathcal D\!\left(e^{-\Phi}F'\right)&=0.
\end{aligned}}
\tag{10}
\]

The sign convention here has \(F=+4H^2+\cdots\); conventions defining a negative leading cosmological function must be translated before comparing equations.

In proper time \(n=1\), write \(y=\dot\Phi\). On a regular branch with \(F''\neq0\),

\[
y^2=\mathscr G(H),\qquad
\dot y=\frac12HF'(H),\qquad
\dot H=y\frac{F'}{F''},
\tag{11}
\]

\[
e^{-\Phi}F'=Q,\qquad
\mathscr G'(H)=HF''(H).
\tag{12}
\]

For \(H>0\) and \(Q>0\),

\[
\Phi=\log\frac{F'(H)}Q,
\qquad
y=\varepsilon\sqrt{\mathscr G(H)},
\qquad
\frac{dt}{dH}
=\varepsilon\frac{F''}{F'\sqrt{\mathscr G}},
\qquad \varepsilon=\pm1.
\tag{13}
\]

At leading order the branch parametrized by proper time away from the classical singularity has

\[
H=\frac1{2t},\qquad
\dot\Phi=-\frac1t=-2H,
\qquad
\Phi=-\log t+\text{constant}.
\tag{14}
\]

Approaching the core on this branch means decreasing this proper-time coordinate.

## Convex branch obstruction

Suppose \(F\) is \(C^2\) on \(H\geq0\), with

\[
F(0)=F'(0)=0,\qquad
F'(H)>0,\quad F''(H)>0\quad(H>0).
\tag{15}
\]

Then

\[
\mathscr G(H)=\int_0^H xF''(x)\,dx>0.
\tag{16}
\]

Neither \(\dot\Phi\) nor \(\dot H\) can vanish at finite positive \(H\). A nonzero conserved charge also prevents \(H\) from crossing zero at finite \(\Phi\), because \(F'(0)=0\).

There is a stronger proper-time statement if (15) remains valid for arbitrarily large \(H\). Choose \(H_0>0\), and denote

\[
F_0=F(H_0)>0,\quad
y_0=F'(H_0)>0,\quad
G_0=H_0y_0-F_0>0.
\]

The amount of proper time along the branch toward \(H\to\infty\) is

\[
\Delta t
=\int_{H_0}^\infty
\frac{F''(H)}{F'(H)\sqrt{\mathscr G(H)}}\,dH.
\tag{17}
\]

Use \(Y=F'(H)\), which is increasing. Equation (12) implies

\[
\frac{d\mathscr G}{dY}=H\geq H_0,
\qquad
\mathscr G(H)\geq H_0Y-F_0.
\]

Whether \(Y\) approaches a finite limit or infinity, extending its upper integration limit gives

\[
\begin{aligned}
\Delta t
&\leq\int_{y_0}^\infty
\frac{dY}{Y\sqrt{H_0Y-F_0}}\\
&=\frac2{\sqrt{F_0}}
\arctan\sqrt{\frac{F_0}{G_0}}
<\infty.
\end{aligned}
\tag{18}
\]

Thus no power-law assumption about large \(H\) is needed for this finite-proper-interval conclusion.

For the metric (5), its Kretschmann scalar in these field variables is

\[
\begin{aligned}
\mathcal K
&=4\sum_i(\dot H_i+H_i^2)^2
+4\sum_{i<j}H_i^2H_j^2\\
&=16\dot H^2+16\dot HH^2+40H^4\\
&=16\left(\dot H+\frac{H^2}{2}\right)^2+36H^4.
\end{aligned}
\tag{19}
\]

Therefore the endpoint in (18) has divergent curvature in this metric scheme. This diagnoses the assumed convex reduced action; it is not a scheme-independent result about exact string propagation or geodesic completeness.

There is no established unitarity argument forcing (15) for the exact type-II function. The minisuperspace Hessian \(F''\) is not a positive spectral density, and the leading coefficient (9) does not determine its sign at string curvature.

## Possible departure from the convex branch

The equations give useful necessary tests without supplying a completion. At a regular finite-\(H\) turning point with \(Q\neq0\), finite \(\Phi\), and finite nonzero \(F''\),

\[
\dot H=0\quad\Longrightarrow\quad
\dot\Phi=0\quad\Longrightarrow\quad
\mathscr G(H)=0.
\tag{20}
\]

Strict convexity excludes that root. If \(F''\) vanishes while \(\dot\Phi F'\neq0\), equation (11) instead makes \(\dot H\) singular. A zero of the Hessian is therefore not automatically a regular turn. Singular \(F'\) or \(F''\), a degenerate root, additional fields, or a non-single-valued continuation require a separate analysis; none can be declared a resolved core from the reduced algebra alone.

The original dilaton is also distinct from \(\Phi\). Since \(\sum_i\sigma_i=2\),

\[
\phi=\frac{\Phi}{2}+\beta+\text{constant},
\qquad
\dot\phi=\frac{\dot\Phi}{2}+H,
\]

\[
\frac{d\beta}{dH}
=\varepsilon\frac{HF''}{F'\sqrt{\mathscr G}}.
\tag{21}
\]

For example, if \(F(H)\sim cH^p\) with \(c>0\), \(p>2\), then \(\beta\) approaches a finite value at the large-\(H\) endpoint while \(\Phi\sim(p-1)\log H\), so \(\phi\sim(p-1)\log H/2\). Convexity alone does not imply this dilaton asymptotic. Any statement about string loops must also respect the planar limit taken before the endpoint limit.

## Perturbative field redefinition

One factorized sign duality converts the four active rates to \((H,H,H,H)\), leaving the five static directions and shifted dilaton unchanged. As a statement about the reduced NS–NS action, this places the ansatz in the “isotropic and static directions” class of Codina–Hohm–Zwiebach, [2304.06763, equations (4.26)–(4.30)](https://arxiv.org/html/2304.06763v2#S4.SS2). That class admits a scheme in which the higher corrections disappear order by order.

The restriction can be checked directly. The leading equations are

\[
\mathcal D^2\Phi=4H^2,\qquad
(\mathcal D\Phi)^2=4H^2,\qquad
\mathcal DH=(\mathcal D\Phi)H.
\]

For every \(m\geq2\),

\[
\mathcal D\!\left[
e^{-\Phi}(\mathcal D\Phi)H^{2m-2}
\right]
\simeq8(m-1)e^{-\Phi}H^{2m},
\tag{22}
\]

where \(\simeq\) means equality modulo the leading equations of motion. After integrating \(n\,dt\), each higher \(H^{2m}\) term is therefore a boundary term plus an equation-of-motion term and can be removed perturbatively by field redefinitions.

This does not imply that the exact type-II core is the two-derivative singular Kasner metric. The redefinitions are an order-by-order construction; their sum need not converge or remain invertible at \(H\sqrt{\alpha'}=O(1)\). The cited paper explicitly distinguishes that perturbative equivalence from nonperturbative solutions. Metric regularity also depends on which fields are used to couple clocks or other probes.

The same point applies to the known coefficient (1): it is fixed in the canonical homogeneous scheme inherited from the general action, while a more restricted scheme can eliminate its contribution on this ansatz. Comparing geometries across those schemes requires transforming the probe action as well.

## Consequence for the current exploration

The reduction isolates a smaller background question: determine the nonperturbative type-II function, its field dictionary, and the branch selected by matching to the weak-curvature Kasner region. It shows that arbitrary multitrace terms do not force a nine-function anisotropic background problem on this special branch.

It does not determine the current response. The R-current fluctuation, its mixing with other string modes, the relation of the canonical homogeneous variables to the physical fields, and the complex connection data inherited from the exterior problem remain necessary. Even an independently regular metric would not prove the common holomorphic continuation.

The strongest result here is the consistent conditional reduction, the definite type-II coefficient (1), and the convex-branch diagnostic with its field-redefinition limitation. The proposition remains undecided.
