# The Poincaré trace family

Date: 2026-10-20. The physical period character defines a canonical holomorphic line on the resolved inverse Bethe graph. The full source is a holomorphic top form with values in that line over the finite nonzero target. Finite duality gives a precise scalarization rule: pair it with a holomorphic dual section before tracing.

Over a finite inverse group above a Stein target neighborhood, a holomorphic dual frame normalized on the entire schematic physical fiber always exists. Thus finite sheet monodromy is not itself an obstruction to a local holomorphic scalar trace. Exceptional positive-dimensional fibers require a relative cohomology calculation. A simple meromorphic theta frame does not solve that problem: on the actual rank-three continuous branch it introduces genuine target polar divisors through the physical target. Neither source trivialization nor duality selects the incidence of the original compact cycle. The new deductions await independent review.

## Canonical line

Let $d=N-1$, $E=\mathbb C^*/p^{\mathbb Z}$, and use the full source and Bethe multipliers

$$
\Omega=
\prod_{i<j}W(z_i/z_j)\,
\bigwedge_{i=1}^{d}d\log z_i,
\qquad
A_i=\prod_{j\ne i}R(z_i/z_j),
\qquad z_N=1.
\tag{1}
$$

Their exact period transport is

$$
\Omega(p^{\mathbf m}\mathbf z)
=\left(\prod_i A_i^{m_i}\right)\Omega(\mathbf z).
\tag{2}
$$

Write the target in twist coordinates $\kappa_i=A_i^{-1}$. Let

$$
f:Y^\times\longrightarrow
T=(\mathbb C^*)^d
\tag{3}
$$

be a smooth resolution of the Bethe graph over the finite nonzero target, with its map $\pi:Y^\times\to E^d$. The graph map is proper over $T$, because it is the restriction of the resolved graph of a meromorphic map between compact spaces.

On $E^d\times T$, define the holomorphic line $\mathscr P$ by the factor of automorphy

$$
(\mathbf z,\boldsymbol\kappa,\xi)
\sim
(p^{\mathbf m}\mathbf z,\boldsymbol\kappa,
\boldsymbol\kappa^{-\mathbf m}\xi).
\tag{4}
$$

This is the Poincaré family restricted to characters with trivial physical angular-cycle holonomy and specified $p$-period holonomy. Its definition is holomorphic because every $\kappa_i$ is a unit. It has a canonical trivialization at $\boldsymbol\kappa=\mathbf1$.

Pull it back along $(\pi,f)$:

$$
\mathscr L=(\pi,f)^*\mathscr P.
\tag{5}
$$

Choose local period lifts $\mathbf z_\alpha$ on $Y^\times$. On an overlap,
$\mathbf z_\beta=p^{\mathbf m_{\alpha\beta}}\mathbf z_\alpha$, with locally constant integral $\mathbf m_{\alpha\beta}$, and the source representatives obey

$$
\Omega_\beta
=\boldsymbol\kappa^{-\mathbf m_{\alpha\beta}}\Omega_\alpha.
\tag{6}
$$

Consequently the full physical source is one global $\mathscr L$-valued top form. The theorem in [finite-beta-finite-target-regularity.md](finite-beta-finite-target-regularity.md) says precisely that this section is holomorphic:

$$
\boxed{\Omega_{\mathscr L}\in
H^0(Y^\times,\omega_{Y^\times}\otimes\mathscr L).}
\tag{7}
$$

Its local holomorphy and its global line-valued character are compatible statements. No scalar descent is assumed in (7).

## Duality and scalarization

First suppose $f:Y_U\to U$ is finite, with $U$ a smooth target neighborhood. The finite dualizing sheaf obeys

$$
f_*\omega_{Y_U/U}
\simeq
\mathcal Hom_{\mathcal O_U}
(f_*\mathcal O_{Y_U},\mathcal O_U).
\tag{8}
$$

Tensoring on the source with the invertible line gives

$$
\boxed{
f_*(\omega_{Y_U/U}\otimes\mathscr L)
\simeq
\mathcal Hom_{\mathcal O_U}
(f_*\mathscr L^{-1},\mathcal O_U).
}
\tag{9}
$$

This is finite duality, not the ordinary trace of a scalar function. The evaluation-at-one construction of (8) is described in [the Stacks Project, finite morphisms](https://stacks.math.columbia.edu/tag/0FKW); the invertible-line version follows by the same local module adjunction.

Equation (9) means that $\Omega_{\mathscr L}$ canonically defines a functional

$$
\Phi_\Omega:f_*\mathscr L^{-1}\longrightarrow\omega_U.
\tag{10}
$$

For a holomorphic dual section $g$, its value is

$$
\Phi_\Omega(g)=\operatorname{Tr}_f(g\,\Omega_{\mathscr L}).
\tag{11}
$$

Over a regular target this is the familiar inverse-Jacobian sum with the additional dual coefficient:

$$
\Phi_\Omega(g)
=
\left[
\sum_{y\in f^{-1}(\boldsymbol\kappa)}
\frac{g(y)\,\Omega_{\mathscr L}(y)}
{f^*(d\kappa_1\wedge\cdots\wedge d\kappa_d)(y)}
\right]
d\kappa_1\wedge\cdots\wedge d\kappa_d .
\tag{12}
$$

The quotient in brackets is written in any compatible local frame. Its frame factors cancel. Formula (9), rather than separate estimates of the summands, supplies holomorphic continuation through ramification.

The same scalar pairing can be made before a proper generically finite trace when a holomorphic dual section is available on the entire proper group. This does not remove a group-selection problem: the group and its dual coefficient must still be the ones selected by the original physical current.

## Exact relative gauge criterion

Take a small polydisk $U$ about $\boldsymbol\kappa=\mathbf1$ and fix

$$
\eta_i=\log\kappa_i,\qquad \eta_i(\mathbf1)=0.
\tag{13}
$$

Let

$$
\mathcal J=
f^{-1}\mathfrak m_{\mathbf1}\cdot\mathcal O_{Y_U},
\qquad
Y_0=(Y_U,\mathcal O_{Y_U}/\mathcal J)
\tag{14}
$$

be the ideal and the full schematic fiber at the physical target. The logarithm of the dual transition in (6) is the additive Čech cocycle

$$
c_{\alpha\beta}
=\sum_i m_{\alpha\beta,i}\eta_i
\in\mathcal J.
\tag{15}
$$

Thus the line has a specified trivialization modulo $\mathcal J$, not only on the reduced set of inverse points.

A dual frame preserving that specified trivialization can be written locally as $g_\alpha=e^{b_\alpha}$, with $b_\alpha\in\mathcal J$, and must satisfy

$$
b_\beta-b_\alpha=c_{\alpha\beta}.
\tag{16}
$$

Consequently the precise relative obstruction is

$$
\boxed{
[c]\in H^1(Y_U,\mathcal J).
}
\tag{17}
$$

Vanishing of (17) constructs the frame by exponentiating a solution of (16). Conversely, a nowhere-zero holomorphic frame equal to one on $Y_0$ admits local logarithms near the compact central fiber, normalized to vanish there, and supplies such a solution after shrinking the neighborhood. The corresponding condition without the prescribed fiber frame is the image of $[c]$ in $H^1(Y_U,\mathcal O_{Y_U})$; these are different questions.

For a reduced compact component $C\subset Y_0$, the first normal approximation is obtained by mapping (15) to

$$
H^1(C,\mathcal I_C/\mathcal I_C^2).
\tag{18}
$$

It is not obtained by simply choosing a target direction and taking a class in $H^1(C,\mathcal O_C)$. The component is contracted by $f$, and the target functions have their actual images in the conormal sheaf. Nonconstant maps $C\to E$ alone do not prove that (18) is nonzero. Nor does vanishing of (18) establish the full relative statement (17).

## Finite-group construction

There is a useful positive result:

$$
\boxed{
\begin{gathered}
f:Y_U\to U\text{ finite},\quad U\text{ Stein}
\\
\Longrightarrow
\text{a holomorphic dual frame }g
\text{ with }g|_{Y_0}=1\text{ exists}.
\end{gathered}}
\tag{19}
$$

Indeed, a finite inverse image of a Stein space is Stein, and $\mathcal J$ is coherent. Cartan's theorem B gives $H^1(Y_U,\mathcal J)=0$, so (16) can be solved. The cohomological vanishing used here is stated, for example, in [Grauert's account of coherent cohomology](https://www.numdam.org/item/10.24033/bsmf.1530.pdf). This argument applies to the complete finite group and does not require labeling its branches or removing its ramification.

Pairing (7) with this frame and applying (9) produces a holomorphic scalar target form. Two such frames normalized on the same schematic fiber give the same trace value at $\mathbf1$: their difference lies in $\mathcal J\mathscr L^{-1}$, and finite pushforward and the $\mathcal O_U$-linear pairing (10) send it into $\mathfrak m_{\mathbf1}\omega_U$.

This independence uses the entire schematic fiber. Agreement only on its reduced points would not suffice at a ramified fiber. For example, for $f(z)=a=z^2$, the function $z$ vanishes on the reduced fiber at zero, but
$\operatorname{Tr}_f(z\,dz)=da$.

The rank-two inverse map is finite, so (19) supplies a holomorphic local repair of its period-cut trace near multiplier one. Its physical all-sheet coefficients are already fixed separately by [finite-beta-rank-two-twisted-trace.md](finite-beta-rank-two-twisted-trace.md). In higher rank, the existence of a proper resolution does not make it finite over a neighborhood containing a continuous Bethe component. The coherent obstruction (17) is then a genuine remaining calculation.

## Smooth frame

The same line has a simple smooth frame that is useful for quantitative comparisons. In local multiplicative lifts put

$$
u_i=\frac{\log|z_i|}{\log|p|}.
\tag{20}
$$

Then $u_i$ increases by $m_i$ under $z_i\mapsto p^{m_i}z_i$. Therefore

$$
\widetilde\Omega
=\exp\left(\sum_i u_i\eta_i\right)\Omega_{\mathscr L}
\tag{21}
$$

is a globally scalar smooth top form, and its exact antiholomorphic defect is

$$
\boxed{
\bar\partial\widetilde\Omega
=\left(\sum_i\eta_i\,\bar\partial u_i\right)
\wedge\widetilde\Omega.
}
\tag{22}
$$

It vanishes at the physical target and is first order in its logarithmic displacement. Solving it holomorphically with the required normalization is the additive problem (16). Smallness of its displayed coefficient does not by itself give a bounded inverse for that problem near an exceptional fiber.

## Meromorphic theta frame

A completely explicit meromorphic dual frame is available:

$$
g_{\mathbf b}(\mathbf z,\boldsymbol\kappa)
=
\prod_{i=1}^{d}
\frac{\theta(z_i/b_i;p)}
{\theta(\kappa_i z_i/b_i;p)}.
\tag{23}
$$

Theta quasiperiodicity gives

$$
g_{\mathbf b}(p^{\mathbf m}\mathbf z,\boldsymbol\kappa)
=\boldsymbol\kappa^{\mathbf m}
g_{\mathbf b}(\mathbf z,\boldsymbol\kappa),
\tag{24}
$$

so $g_{\mathbf b}\Omega_{\mathscr L}$ is a scalar meromorphic top form. Its new pole divisors are

$$
z_i=b_i/\kappa_i\quad\text{in }E.
\tag{25}
$$

At $\boldsymbol\kappa=\mathbf1$, numerator and denominator cancel. That fiberwise cancellation does not make the frame jointly holomorphic near an intersection of the moving divisors with a continuous component.

On a finite central fiber the $b_i$ can be chosen to avoid every inverse point, giving a direct local holomorphic frame. On the actual rank-three continuous branch this avoidance is impossible: each coordinate projection is a nonconstant degree-two map to $E$ and is therefore surjective.

## An actual rank-three target pole

Use the continuous branch of [finite-beta-continuous-branch-grouping.md](finite-beta-continuous-branch-grouping.md). It is parametrized by ordered fibers

$$
R(q_1)=R(q_2)=R(q_3)=\lambda,\qquad
q_1+q_2+q_3=0,\qquad
P=-q_3,\quad Q=q_1.
\tag{26}
$$

Let $d_j=d\log R(q_j)/dq_j$. On a regular part of this branch, the ratio of the two normal target derivatives is

$$
\phi=\frac{d_1}{d_3}.
\tag{27}
$$

Choose a point $c$ where the coordinate $P$ is regular, $\phi'(c)\ne0$, and $\lambda\notin\{0,\infty,-1\}$. The exact physical branch weight is
$C(\lambda+1)^2/\lambda$ with $C\ne0$, so the full source is nonzero at such a point.

Choose $b_1$ to be its first multiplicative coordinate. Take local coordinates

$$
u=\eta_1,\qquad
w=\log(z_1/b_1),
\tag{28}
$$

with $c=(0,0)$. The actual Bethe map and physical top form have expansions

$$
\eta_2=u\phi(w)+u^2\psi(u,w),\qquad
\Omega_{\mathscr L}=F(u,w)\,du\wedge dw,
\qquad F(0,0)\ne0.
\tag{29}
$$

The second theta factor in (23) can be chosen holomorphic and nonzero here. The first factor has the exact local form

$$
g_{\mathbf b}(u,w)
=\frac{w}{w+u}\,U(u,w),
\qquad U(0,0)=1,
\tag{30}
$$

where $U$ is a holomorphic unit. Its new pole is $w=-u$. Its image in the target is the analytic curve

$$
\eta_2=T(u):=
u\phi(-u)+u^2\psi(u,-u)
=\phi(0)u+O(u^2).
\tag{31}
$$

For nonzero small $u$, this is an ordinary simple gauge pole at a regular inverse point. Since

$$
\frac{\partial\eta_2}{\partial w}
=u\phi'(w)+u^2\partial_w\psi(u,w),
\tag{32}
$$

the Jacobian cancels in converting the pole's residue from $w$ to $\eta_2$. The scalar pushforward has the polar part

$$
\boxed{
-\frac{u\,U(u,-u)F(u,-u)}
{\eta_2-T(u)}\,du\wedge d\eta_2.
}
\tag{33}
$$

Its numerator is nonzero for every sufficiently small $u\ne0$. In particular, its leading coefficient is

$$
-F(0,0)\,
\frac{\eta_1}
{\eta_2-\phi(0)\eta_1+O(\eta_1^2)}.
\tag{34}
$$

This is a genuine target polar germ through the physical target, not a negative power of a single generic radial twist. It is not jointly removable.

For generic $b_1$, the two points of the degree-two $P$-fiber give distinct tangent slopes for (31). They exchange $q_1$ and $q_2$, so the slopes are $d_1/d_3$ and $d_2/d_3$. Their equality is not an identity: near the double-zero fiber, with $q_3$ the third point, the other two logarithmic derivatives have opposite leading signs. The second gauge parameter can likewise be chosen to avoid coincidence with these finitely many slopes. Thus no other gauge pole is forced onto the same target branch, and its nonzero residue in (33) cannot disappear by an automatic all-sheet cancellation.

This calculation uses the actual full physical source and an actual continuous inverse component. It proves an obstruction to using the elementary meromorphic frame (23) as if it were the holomorphic frame required by (11). It does not prove that the relative class (17) is nonzero, nor obstruct a differently constructed holomorphic frame or a special-fiber duality trace.

## Incidence and growth

The line construction cancels period transitions once a dual coefficient is supplied. It does not select that coefficient from the original compact cycle. A holomorphic coefficient, a flat character coefficient, and the coefficient of a transported relative cycle satisfy different requirements. The physical relative-chain and cap calculation is addressed separately in [finite-beta-relative-character-cap.md](finite-beta-relative-character-cap.md).

The finite-group result (19) establishes existence at each fixed rank, without a norm bound for the solution of (16). Even after fixing its value on the schematic central fiber, a holomorphic frame can be multiplied by a holomorphic target unit equal to one there and with arbitrarily large derivatives or norm nearby. A degree bound on the inverse map therefore does not control a chosen frame or its trace on a neighborhood.

The explicit theta choice is worse for this purpose near the rank-three continuous branch: (33) has unbounded supremum on every target neighborhood intersecting its pole curve. Its apparent first-order numerator does not compensate for approach to that curve. A valid quantitative use of that meromorphic choice must retain the introduced residues or replace it by a holomorphic construction with controlled norm.

The resulting separation is precise. Finite-source regularity supplies (7); finite duality supplies the canonical functional (10); the relative class (17) determines a normalized holomorphic gauge when exceptional fibers are present; and the original current determines the incidence to pair with it. Resolving one of these steps does not silently perform the others.
