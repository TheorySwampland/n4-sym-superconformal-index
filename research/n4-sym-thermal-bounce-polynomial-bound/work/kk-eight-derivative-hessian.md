# Eight-derivative Hessian of the cubic KK scalar

## Result and scope

The neutral black-brane background eliminates more terms from the metric/five-form Hessian than the statement $\mathcal T_0=0$ alone suggests. Its projected cubic Weyl tensor also vanishes. Consequently the quadratic completion needs the first variation $\mathcal T_1$, but not $\mathcal T_2$:

\[
\delta^2\mathcal W
=\delta^2\mathcal W_4
+2\,D\mathcal J_{C_0}[C_1]\!:\!\mathcal T_1
+2\mathcal B(C_0;\mathcal T_1,\mathcal T_1).
\tag{1}
\]

The actual dimension-three KK scalar has $\mathcal T_1\neq0$. An explicit local on-shell jet constructed below has $C_1=0$ and

\[
\mathcal B(C_0;\mathcal T_1,\mathcal T_1)=24w^2,
\qquad w=(z/z_h)^4,
\tag{2}
\]

in unit-radius conventions and the stated scalar-jet normalization. Thus the five-form terms cannot be dropped from this scalar's direct quadratic vertex. On the original linear metric lift, the same local jet has the complete direct density coefficient $24w^2+10w^3$ at quadratic order. The $10w^3$ term is path dependent under a change of linear field coordinates; it is not a separately physical scalar coupling.

These are local Hessian statements, not a complete reduced scalar action or a thermal two-point function. In particular a nonzero density at one jet does not exclude cancellations after integration by parts, use of equations of motion, background shift, and holographic normalization. The source-response identity below states how the background shift enters without silently omitting the nonlinear leading solution.

## The relevant part of the complete invariant

Use the Einstein-frame metric/five-form invariant in [Paulos, arXiv:0804.0763v2, sections 2 and 4](https://arxiv.org/html/0804.0763v2#S4), with its stated on-shell field scheme. In an orthonormal tangent frame write

\[
\mathcal W(C,\mathcal T)
=\mathcal W_4(C)+\mathcal J(C)\!:\!\mathcal T
+\mathcal B(C;\mathcal T,\mathcal T)+O(\mathcal T^3).
\tag{3}
\]

The terms needed through quadratic order about $\mathcal T=0$ are

\[
\begin{aligned}
\mathcal W_4={}&-\tfrac12 C_{abcd}C_{abef}C_{cegh}C_{dgfh}
+C_{abcd}C_{aecf}C_{bgeh}C_{dgfh},\\
\mathcal J(C)\!:\!\mathcal T={}&
\tfrac32 C_{abcd}C_{aefg}C_{bfhi}\mathcal T_{cdeghi}.
\end{aligned}
\tag{4}
\]

The symmetric bilinear $\mathcal B(C;T,U)$ is obtained by polarizing the following quadratic expression:

\[
\begin{aligned}
\mathcal B(C;T,T)={}&
\tfrac{45}{128}C_{abcd}C_{abce}T_{dfghij}T_{efhgij}
+\tfrac{11}{128}C_{abcd}C_{abef}T_{cdghij}T_{efghij}\\
&-\tfrac3{64}C_{abcd}C_{aecf}T_{beghij}T_{dfghij}
-\tfrac3{64}C_{abcd}C_{aecf}T_{bghdij}T_{eghfij}\\
&-\tfrac{11}{8}C_{abcd}C_{aefg}T_{bcehij}T_{dfhgij}
-\tfrac5{16}C_{abcd}C_{aefg}T_{bcehij}T_{dhifgj}\\
&+\tfrac{21}{16}C_{abcd}C_{aefg}T_{bcfhij}T_{dehgij}
-\tfrac98C_{abcd}C_{aefg}T_{bcheij}T_{dfhgij}.
\end{aligned}
\tag{5}
\]

Every repeated tangent index is contracted with $\eta$. These coefficients already include the parity completion; they must not be doubled again. The remaining $C\mathcal T^3$ and $\mathcal T^4$ terms have zero quadratic variation at this background.

With the leading self-duality constraint imposed in the correction, the tensor is

\[
\mathcal T_{abcdef}
=\mathsf S\left[
i\nabla_aF_{bcdef}
+\frac1{16}\left(F_{abcmn}F_{def}{}^{mn}
-3F_{abfmn}F_{dec}{}^{mn}\right)
\right],
\tag{6}
\]

where $\mathsf S$ antisymmetrizes each three-index block with unit weight and symmetrizes their interchange. Equivalently one uses the explicit $1050^+$ projection in Paulos equation (27). The trace and self-duality conditions are those of the leading five-form equations.

## Why the second five-form jet drops out

[Paulos, section 5](https://arxiv.org/html/0804.0763v2#S5) establishes both identities

\[
\mathcal T_0=0,
\qquad
P^-_{1050}\bigl(C_0^3\bigr)=0
\tag{7}
\]

on the neutral $AdS_5$ black hole times $S^5$. The second identity says precisely that the functional $\mathcal J(C_0)$ vanishes on the allowed $1050^+$ tensors. It is stronger than the vanishing of the scalar $C_0^3\mathcal T_0$.

For a one-parameter field family, let $C_j=\partial_\varepsilon^jC|_0$ and $\mathcal T_j=\partial_\varepsilon^j\mathcal T|_0$, using a smoothly transported orthonormal frame. Taylor expansion of (3) proves

\[
\begin{aligned}
\mathcal W_1={}&D\mathcal W_4[C_1],\\
\mathcal W_2={}&D^2\mathcal W_4[C_1,C_1]
+D\mathcal W_4[C_2]
+2D\mathcal J[C_1]\!:\!\mathcal T_1
+2\mathcal B(C_0;\mathcal T_1,\mathcal T_1).
\end{aligned}
\tag{8}
\]

The omitted candidate term $\mathcal J(C_0):\mathcal T_2$ is zero by (7). Metric variation of the projections and tangent contractions is included in the transported-frame jets, rather than discarded. Thus (8) is a practical reduction of the full Hessian: only the eight contractions in (5), the linear cubic functional in (4), and the ordinary $C^4$ variation remain.

For $g_\varepsilon=g_0+\varepsilon h+\varepsilon^2 k/2+\cdots$, put

\[
v_1=\frac12\operatorname{tr}h,
\qquad
v_2=\frac12\operatorname{tr}k
+\frac14(\operatorname{tr}h)^2-\frac12\operatorname{tr}(h^2).
\]

The complete density variation, with constant background modular coefficient, is

\[
\boxed{
\frac{\partial_\varepsilon^2(\sqrt{-g}\,\mathcal W)|_0}{\sqrt{-g_0}}
=\mathcal W_2+2v_1D\mathcal W_4[C_1]+v_2\mathcal W_4(C_0).
}
\tag{9}
\]

There is no volume-times-$\mathcal T_1$ term because $\mathcal J(C_0)=0$. A linear field-space Hessian has $k=0$; a nonlinear sourced solution need not. The dimension-three scalar lies in the metric/five-form subsystem with constant leading axion-dilaton, so its leading source family does not vary the modular coefficient.

## An actual scalar jet with nonzero completion

The leading lift is derived in [kk-scalar-lift.md](kk-scalar-lift.md). Set $L=1$ and use its reduced scalar $q=s/\mathcal N_3$ and scalar harmonic $Y$ with $-\nabla_S^2Y=21Y$:

\[
h_{\mu\nu}=Y(\nabla_\mu\nabla_\nu q-3g_{\mu\nu}q),
\quad h_{ab}=6qYg_{ab},\quad h_{\mu a}=0,
\]

\[
F_0=4(\operatorname{vol}_M+\operatorname{vol}_S),
\qquad
f_1=4d\bigl(Y\star_Mdq-q\star_SdY\bigr).
\tag{10}
\]

The leading wave equation is $\Box_Mq=-3q$. At an arbitrary exterior point choose orthonormal directions $0,1,2,3,4$ on $M$ and $5,\ldots,9$ on $S$, with $0$ timelike, and the admissible local scalar data

\[
q=\nabla q=0,
\quad H_{11}=1,\quad H_{22}=-1,\quad H_{\mu\nu}=0\text{ otherwise},
\quad \nabla_{(\mu}\nabla_\nu\nabla_{\rho)}q=0.
\tag{11}
\]

The trace of $H$ is zero, as required by the wave equation at this point. Higher jets may be chosen to satisfy differentiated equations; they do not enter the calculation below. Choose a regular nodal point of the degree-three harmonic with

\[
Y=0,\qquad \nabla_aY=\delta_{a5},\qquad \nabla_a\nabla_bY=0.
\tag{12}
\]

These data occur, for example, at the north pole $X_6=1$ of the unit sphere for the restriction of the homogeneous harmonic polynomial

\[
Y(X)=\frac87X_1\left(X_6^2-\frac18|X|^2\right).
\tag{13}
\]

Its Euclidean six-dimensional Laplacian vanishes. This fixes a convenient nonzero harmonic normalization; it can be rescaled to unit norm together with $q$.

At the selected point $h=f_1=0$. The sole nonzero first metric jet is
$\nabla_a h_{\mu\nu}=H_{\mu\nu}\nabla_aY$; all second metric jets vanish in product Riemann normal coordinates. Hence $C_1=0$. The first variation of the algebraic $F^2$ term in (6) is also zero at this point. The derivative term, however, retains the connection variation. Directly from (10),

\[
\begin{aligned}
\delta(\nabla_\mu F_{\nu\rho\sigma\lambda a})
&=2\epsilon_{\nu\rho\sigma\lambda\kappa}H_\mu{}^\kappa\nabla_aY,\\
\delta(\nabla_\mu F_{\nu abcd})
&=-2H_{\mu\nu}\epsilon_{abcde}\nabla^eY.
\end{aligned}
\tag{14}
\]

The ordinary derivative of $f_1$ supplies coefficients $+4$ and $-4$. The connection terms from $F_0$ supply $-2$ and $+2$. Omitting the metric variation of $\nabla F$ would therefore give the wrong tensor. The other independent components vanish at this jet. These components satisfy the linearized five-form trace and self-duality conditions.

Applying the normalized triple antisymmetrization and pair symmetrization gives, in the displayed orientation,

\[
\boxed{(\mathcal T_1)_{013,245}=-\frac{2i}{3}\neq0.}
\tag{15}
\]

Since $\mathcal T_0=0$, its first variation is invariant under infinitesimal diffeomorphisms of the perturbation. The nonzero result is therefore not removed by changing from the Hessian metric lift to a compact gauge. Analytic continuation to the Euclidean section transports the flux and orientation factors consistently; it does not make this tensor vanish.

## Exact local contraction

The black-brane Weyl tensor has only external components. Define its mixed sectional eigenvalues by

\[
C_{04}{}^{04}=3w,
\quad C_{0i}{}^{0i}=C_{4i}{}^{4i}=-w,
\quad C_{ij}{}^{ij}=w,
\quad i,j\in\{1,2,3\},\ i\neq j.
\tag{16}
\]

They give $\mathcal W_4(C_0)=180w^4$. Substituting (14)–(15) into all eight terms of (5), with Lorentzian tangent contractions, gives (2). The calculation is finite: store $\mathcal T_1=iT_{\rm int}/3$ with integer $T_{\rm int}$. The eight unweighted integer contractions in the order of (5) are

\[
(2688,-7680,2688,-1984,-512,-320,-352,720).
\tag{17}
\]

Multiplying by the respective Paulos integer coefficients
$(30240,7392,-4032,-4032,-118272,-26880,112896,-96768)$ and by $-1/(9\cdot86016)$ gives $24$ exactly. The negative prefactor includes $i^2$.

For the original linear metric path, the coefficient of $\varepsilon^2$ in the local Riemann tensor has sectional entries $1/4$ in the planes $(1,2),(1,5),(2,5)$, and zero elsewhere. Its Ricci entries in directions $1,2,5$ are $1/2$ and its scalar is $3/2$. Taking its ten-dimensional Weyl part and inserting it in the four possible slots of $\mathcal W_4$ gives the coefficient $10w^3$. Here $C_2$ in (8) is twice this quadratic coefficient. Both volume jets vanish at the point because the linear metric perturbation itself vanishes there. Thus

\[
\boxed{
\left.\sqrt{-g_\varepsilon}\mathcal W_\varepsilon\right|_{\varepsilon^2}
=\sqrt{-g_0}\,(24w^2+10w^3)
}
\tag{18}
\]

for this specified linear tangent path. The direct second derivative is twice (18). The mixed $C^3\mathcal T$ term is absent at this jet because $C_1=0$, while its possible $\mathcal T_2$ term is excluded by (7).

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-fiveform-jet.py`. It constructs the projected tensor, checks its cross trace, reproduces (15)–(18), and calibrates the background normalization to $180w^4$. The contractions use integer arrays followed by exact rational normalization. This is a local on-shell jet calculation, distinct from an integrated high-frequency principal-symbol reduction. In particular the $C_2$ term changes if one uses a different linear gauge path without its second-order field transformation.

## Source response and the background shift

The direct Hessian is only one part of the first-order on-shell two-point response. In a consistent reduced variational formulation, including the needed boundary terms, let

\[
S_\epsilon[X]=S_0[X]+\epsilon I_8[X],
\qquad X_0[J]\text{ solve the leading equations at fixed source }J.
\]

Stationarity at fixed boundary data gives the first-order generating functional

\[
W_1[J]=I_8[X_0[J]].
\]

For $U=\partial_JX_0|_0$ and $V=\partial_J^2X_0|_0$,

\[
\boxed{W_1''=I_8''[U,U]+I_8'[V].}
\tag{19}
\]

The second term is generally nonzero on the thermal background. Let $\mathscr L=S_0''[X_0]$, and let the corrected zero-source background shift $\eta$ obey

\[
\mathscr L\eta=-I_8',
\qquad
\mathscr LV=-S_0'''[U,U].
\]

When both $\eta$ and $V$ have the required zero-source boundary condition, horizon regularity, and fixed-temperature convention, Green's identity gives

\[
\boxed{
I_8'[V]=S_0'''[\eta,U,U],
\qquad
W_1''=I_8''[U,U]+S_0'''[\eta,U,U].
}
\tag{20}
\]

This is the equivalence between differentiating the corrected on-shell action and inserting the background shift in the leading quadratic fluctuation operator. It does not permit dropping both terms, or adding the background-shift contribution twice. A nonlinear change of KK field coordinates redistributes the two terms in (19), preserving their sum. That is the required qualification when comparing (18) with a compact-gauge calculation.

Finally, the five-form uses a constrained variational principle. Paulos equation (47) corrects its self-duality relation at this order. Although its background correction vanishes here, its linearized correction can depend on the Hessian in (1). One must use a physical reduced action or vary the pseudo-action with the corrected constraint; setting $F=*F$ in the two-derivative pseudo-action before varying would lose information. The protected vacuum normalization is not renormalized by a quadratic eight-derivative term on pure $AdS_5\times S^5$, where $C_0=\mathcal T_0=0$; this does not eliminate the nonzero thermal Hessian above.

Equations (1), (9), and (19)–(20) supply the complete bookkeeping needed for the remaining KK reduction. The explicitly surviving term (2) shows why a $C^4$-only scalar calculation would miss part of that reduction. Neither the local calculation nor the exact modular coefficient bounds the selected continued thermal correlator or its all-order remainder.
