# Clipped wall chamber

Date: 2026-10-17. A clipped mixed hyperbolic core has a finite root quadrature. Complementation turns its omitted roots into forced magnetic occupations. Cartan contours and an exact capacity identity then bound the signed core with a quadratic mass cost proportional to the number of light flavors, rather than to the magnetic rank. This remains valid when some physical masses lie beyond the electric cutoff and when roots collide. A selected-root one-body deformation and bounded operator translation extend the estimate to the moment-linear semilinear source. The source is evaluated only on its original analytic annulus; no value at an omitted massive root is required.

The actual compact boundary bounds are proved in [clipped-boundary.md](clipped-boundary.md). Their assembly with this completed-core estimate yields the full-index result in [cardy-global.md](cardy-global.md).

## Statement and convention

Let

$$
p+q=f,\qquad \chi=p-q,\qquad K=M-\frac f2,
\qquad m=M-H,\qquad 0\le H,\qquad H+f\le\kappa M.
\tag{1}
$$

Here $M$ is the degree of the Bethe polynomial, not necessarily the original gauge rank $N$. In the application $M\asymp N$, while $f=3w$ counts only physical light-wall flavors. A source-count parameter $s$ may be larger than both $w$ and $H$.

All physical masses have the form

$$
\mu_e=-a_e+i\left(\frac23+\frac{a_e}{\sqrt3}\right),
\qquad a_e\in\mathbb R,\qquad a_* =\max_e|a_e|.
\tag{2}
$$

Take $a_*=0$ when $f=0$. Use $\mu_a$ for fundamental masses and $\nu_b$ for antifundamental masses. Set

$$
S_+=\sum_a\mu_a,\quad S_-=\sum_b\nu_b,
\quad S=S_++S_-,\quad D=S_+-S_-,
\quad L=e^{i\pi/6}\ell.
\tag{3}
$$

The one-body electric and magnetic densities are

$$
\begin{aligned}
w_L(x)&=e^{-\pi iKx^2-\pi iLx}
\prod_a\Gamma_h(x+\mu_a;i,i)
\prod_b\Gamma_h(-x+\nu_b;i,i),\\
\mathcal M_L(y)&=e^{\pi iKy^2-\pi i(\chi i-L)y}
\prod_a\Gamma_h(i-\mu_a-y;i,i)
\prod_b\Gamma_h(i-\nu_b+y;i,i).
\end{aligned}
\tag{4}
$$

Write $D_k(X)^2=\prod_{i<j}(2\sinh\pi(X_i-X_j))^2$. The clipped electric completion $\Gamma_A$ follows $x=t-it/\sqrt3$ for $|t|\le A$, with upward left and downward right vertical tails. The normalized rank-$m$ integral is

$$
Z^L_{A,m}[F]=\frac1{m!}\int_{\Gamma_A^m}
\prod_i w_L(x_i)\,D_m(x)^2F(e^{2\pi x_1},\ldots,e^{2\pi x_m})\,dx.
\tag{5}
$$

Take a cutoff interval $[A_0,A_1]$ of length at least one, with $A_0\ge1$ and $A_1/A_0$ bounded. For a sufficiently small fixed $c_0$, assume

$$
|\ell|+f(1+a_*)\le c_0MA_0.
\tag{6}
$$

For each $L$ and physical mass tuple, a cutoff $A\in[A_0,A_1]$ can be chosen with the strict tail margin and cluster separation specified below. For this cutoff, every symmetric periodic analytic insertion has

$$
\begin{aligned}
|Z^L_{A,m}[F]|
\le{}&|\mathcal D_{m,H}(0)|\,\|\Phi_F\|_{\mathrm C}\,
\exp\Bigl\{C[MH+Mf(1+a_*^2)]\\
&-\frac{\alpha}{4}\ell^2
+C\frac{H+f}{M}\ell^2
+C|\ell|[H+f(1+a_*)]\Bigr\},
\qquad \alpha=\frac{\pi\sqrt3}{2}.
\end{aligned}
\tag{7}
$$

The factor $\mathcal D_{m,H}$ is the exact fixed-FI duality contact, including its mesons, in [wall-mixed-boundary.md](wall-mixed-boundary.md). Its zero-FI modulus is at most $\exp[CMf(1+a_*^2)]$. The norm $\|\Phi_F\|_{\mathrm C}$ is an absolute supremum over the allowed magnetic cluster products; it is not a normalized expectation. All constants are independent of flavor separation, root separation, $M$, $H$, and $a_*$.

For sufficiently small $\kappa$, a uniform insertion bound $\|\Phi_F\|_{\mathrm C}\le B$ therefore gives

$$
\frac12\int_{\mathcal L}|Z^L_{A(L),m}[F]|\,d\ell
\le CB\exp\{C[MH+Mf(1+a_*^2)]\},
\tag{8}
$$

where $\mathcal L$ is any low-FI window on which (6) holds. There is no factor proportional to the length of that window. In particular, increasing $H$ by a minor-row count does not introduce $MH a_*^2$.

The same conclusion holds on a specified analytically continued selected-root branch when its omitted roots are unions of the small components used below. This branch condition matters: an arbitrary selection that splits a colliding root cluster need not have a bounded norm.

## Finite quadrature and exact complement

Set

$$
\begin{gathered}
z=e^{2\pi x},\qquad a_a=e^{-2\pi\mu_a},\qquad b_b=e^{2\pi\nu_b},\\
P_+(z)=\prod_a(z-a_a),\qquad P_-(z)=\prod_b(z-b_b),\\
C=(-1)^{M-p}e^{\pi(L+S)},\qquad
\mathscr H(z)=Cz^{M-p}\frac{P_+(z)}{P_-(z)},\\
Q(z)=z^{M-p}P_+(z)-C^{-1}P_-(z).
\end{gathered}
\tag{9}
$$

The gamma shift gives $w_L(x+i)/w_L(x)=\mathscr H(z)$. The polynomial $Q$ is monic of degree $M$, and $Q(0)\ne0$. The strict tail conditions are

$$
\sup_{|z|=e^{-2\pi A}}|\mathscr H(z)|\le e^{-cMA_0},
\qquad
\inf_{|z|=e^{2\pi A}}|\mathscr H(z)|\ge e^{cMA_0}.
\tag{10}
$$

The band between $\Gamma_A$ and $\Gamma_A+i$ is finite because its vertical tails cancel. Its only possible electric gamma poles are the first antifundamental poles; multiplication by $P_-$ cancels them, including coincident masses. Applying the shift identity to $w_L/(1-\mathscr H)$ gives the one-variable functional

$$
\int_{\Gamma_A}w_L(x)F(z)\,dx
=\sum_{\zeta\in S_A}
\frac{-i\,w_L(x_\zeta)P_-(\zeta)}{C\zeta Q'(\zeta)}F(\zeta).
\tag{11}
$$

Here $S_A$ is the multiset of roots in the cutoff annulus. At collisions, (11) means the sum of residues around the whole root cluster, not a sum of absolute simple-root weights. Strict tail growth is required for the insertion. Laurent polynomials are admissible under (10), and the bounded analytic class follows by normal approximation with a preserved margin.

For simple roots, put $T=\{Q=0\}$ and $E=T\setminus S_A$. Define

$$
W_j=\frac{\alpha_j}{Q'(z_j)},\qquad
\alpha_j=\frac{-i\,w_L(x_j)P_-(z_j)}{Cz_j},
\qquad
\beta_j=\frac{i\,\mathcal M_L(x_j)P_-(z_j)}{Cz_j}.
\tag{12}
$$

The reflection identity yields

$$
w_L(x)\mathcal M_L(x)
=i^f(-1)^q e^{-\pi D}\frac{z^p}{P_+(z)P_-(z)}
=\frac{i^f(-1)^q e^{-\pi D}Cz^M}
{\mathscr H(z)P_-(z)^2}.
\tag{13}
$$

Thus, at a root, $\alpha_j\beta_j=\gamma z_j^{M-2}$ with

$$
\gamma=\frac{i^f(-1)^q e^{-\pi D}}C,
\qquad
R_T=\prod_{j\in T}z_j
=\frac{(-1)^{M+q+1}\prod_b b_b}{C},
\qquad
\lambda=\frac{R_T}{\gamma}
=(-1)^{M+1}i^{-f}e^{\pi S}.
\tag{14}
$$

For $f_{ij}=(z_i-z_j)^2/(z_i z_j)$, the exact complementary weight is

$$
\frac1{W_j\prod_{k\ne j}f_{jk}}
=\lambda\frac{\beta_j}{Q'(z_j)}.
\tag{15}
$$

The full-rank scalar $D_M(T)^2\prod_{j\in T}W_j$ is the electric rank-$M$, magnetic rank-zero contact. Multiplication by $\lambda^H$ gives precisely $\mathcal D_{m,H}(L)$. Indeed, the mass factor is $e^{\pi HS}$, and the apparent phase discrepancy is $e^{\pi iH(H+1)}=1$.

Consequently the selected electric integral equals

$$
Z^L_{A,m}[F]
=\mathcal D_{m,H}(L)
\sum_{\substack{J\subset T,\ |J|=H\\E\subset J}}
D_H(J)^2\prod_{j\in J}\frac{\beta_j}{Q'(z_j)}
\,\Phi_F(J).
\tag{16}
$$

Write $J=E\sqcup J_{\rm free}$. The insertion is evaluated as $\Phi_F=F(S_A-J_{\rm free})$, using the selected positive alphabet and the free negative alphabet. In the residue representation it is extended independently of all excluded-hole integration variables. At simple roots this agrees exactly with $F(T-E-J_{\rm free})$; saturation of each fully occupied excluded cluster and confluent continuity give the same identity at collisions. This cancellation is performed before taking norms. It does not require the insertion to be analytic at the excluded roots. For a power-sum symbol, it simply means substituting $p_k=\sum_{z\in S_A}z^k-\sum_{v\in J_{\rm free}}v^k$.

Formula (16) keeps all excluded roots as forced magnetic occupations. It does not separately estimate their discriminant or a resultant between retained and excluded roots. If $|E|>H$, the integral is exactly zero. More generally, $m>|S_A|$ gives zero for every such periodic insertion. An analytic insertion is understood through a specified holomorphic symmetric symbol on an enlarged selected annulus; its supremum is the norm in (7).

## Pole-free magnetic strip

Write $y=x+it$ and $u=t+x/\sqrt3$. Choose each local logarithmic lift in

$$
-1<u<0.
\tag{17}
$$

At a fundamental magnetic gamma divisor's real crossing, its argument has imaginary part $1/3-u\in(1/3,4/3)$. For an antifundamental it is $1/3+u\in(-2/3,1/3)$, and only the first pole occurs. The identity

$$
\Gamma_h(v)(e^{2\pi v}-1)=i e^{\pi v}\Gamma_h(v+i)
\tag{18}
$$

shows that multiplication by $P_-(e^{2\pi y})$ replaces each antifundamental factor by a nonvanishing exponential times $\Gamma_h(2i-\nu_b+y)$. Its crossing height is $4/3+u\in(1/3,4/3)$. Hence

$$
g_L(y)=\frac{\mathcal M_L(y)}{1-\mathscr H(e^{2\pi y})}
=-\frac{\mathcal M_L(y)P_-(e^{2\pi y})}
{C Q(e^{2\pi y})}
\tag{19}
$$

has a holomorphic numerator and only $Q$ poles throughout the enlarged strip $-1-\delta<u<\delta$ for any fixed $\delta<1/6$. No subtraction of magnetic gamma residues is necessary. The residue $-\oint g_L(y)F(e^{2\pi y})\,dy$ gives the weight $\beta_j/Q'(z_j)$ in (16). A change of logarithmic lift by $i$ leaves that residue unchanged because $\mathscr H=1$ at the root.

## Centered root budget

Let $r_j=(2\pi)^{-1}\log|z_j|$ and $l=\operatorname{Re}L$. Make the radial change $z=e^{-\pi l/M}v$. The transformed flavor displacements are

$$
a'_a=a_a+\frac l{2M},\qquad
a'_b=a_b-\frac l{2M},\qquad
l'=\frac{fl}{2M}.
\tag{20}
$$

Here $a_a,a_b$ in (20) denote the real physical displacements in (2), not their exponential letters in (9). The transformed polynomial has the same form as (9), with these shifted moduli and effective real FI parameter $l'$.

For a monic polynomial, Jensen's identity bounds the sum of positive logarithmic root moduli by the logarithm of its coefficient $\ell^1$ norm. Applying it also to the monic reciprocal polynomial bounds the negative part. The two-product form in (9) therefore gives

$$
\sum_{j=1}^M\left|r_j+\frac l{2M}\right|
\le Cf\left(1+a_*+\frac{|l|}M\right).
\tag{21}
$$

Outside twice the largest flavor modulus, the root equation gives $|z|^{M-q}\le2^f|C|^{-1}$; the reciprocal argument treats the inner roots. Thus

$$
\max_j\left|r_j+\frac l{2M}\right|
\le C\left(1+a_*+\frac{|l|}M\right),
\qquad
\sum_{j=1}^M\left(r_j+\frac l{2M}\right)^2
\le Cf\left(1+a_*+\frac{|l|}M\right)^2.
\tag{22}
$$

When $f=0$, all roots have the common radial center $-l/(2M)$, and the sums in (21) and (22) vanish exactly. The centering is essential: separately bounding $M$ roots by the largest physical mass would create the unwanted magnetic-rank mass-square term.

## Cartan contour and capacity

Fix a sufficiently small number $\delta>0$. Apply Cartan's polynomial lemma to $Q$ in the outer chart $z$ and to

$$
Q^*(v)=\frac{v^M Q(v^{-1})}{Q(0)}
\tag{23}
$$

in the inner chart $v=z^{-1}$. Each bad set $|Q|<\delta^M$ or $|Q^*|<\delta^M$ has a disk cover with total radii at most $2e\delta$. Use the outer chart for $|z|\ge1/2$ and the inner chart for $|z|\le2$, and merge overlapping pieces in their common annulus. The resulting components have total logarithmic diameter $O(\delta)$. Their local logarithms fit within the enlarged strip in (19), after a separate integer lift for each component.

For this elementary covering lemma and the level-curve length estimate used below, see [Eremenko–Hayman, Lemma 3 and the corollary after Lemma 2](https://arxiv.org/pdf/0805.2295). On the contour boundaries, either the direct or reciprocal polynomial is bounded below. In particular,

$$
|Q(z)|^{-1}
\le e^{C_\delta M}
\exp\{M\log^-|z|+|\log|Q(0)||\}.
\tag{24}
$$

One can use boundaries of merged Cartan disks, with total logarithmic perimeter $O(\delta)$. If it is necessary to respect an already transported root-free cut, use sufficiently small polynomial lemniscate components instead. Their logarithmic perimeter is at most $CM\delta$: a degree-$M$ lemniscate meets almost every horizontal or vertical line at most $2M$ times, and its projections lie in the Cartan cover. The resulting $H\log M$ cost is bounded by $CMH$.

Let $\Omega_c$ be a component containing $d_c$ roots with multiplicity, and define its local residue functional by

$$
\ell_c(F)=-\oint_{\partial\Omega_c}g_L(y)F(e^{2\pi y})\,dy.
\tag{25}
$$

It annihilates $Q_cF$, where $Q_c$ is the monic factor containing precisely those $d_c$ roots. Expand (16) as a sum over component occupancies $k_c$ before taking absolute values. Every term with $k_c>d_c$ vanishes. Indeed, replacing the degree-$d_c$ column in the Vandermonde determinant by $Q_c$ and expanding gives

$$
\Delta(z_1,\ldots,z_{k_c})
=\sum_{i=1}^{k_c}Q_c(z_i)R_i(z_1,\ldots,z_{k_c}).
\tag{26}
$$

Multiplication by the remaining Vandermonde and by any holomorphic insertion preserves the annihilation. This argument uses jets at a multiple root and remains valid when simple-root weights individually diverge.

Every surviving occupancy therefore admits an injective assignment of its integration coordinates to distinct roots in the same components. With $x_i=\operatorname{Re}y_i$, (21) and (22) imply

$$
\begin{aligned}
\sum_{i=1}^H|x_i|
&\le Cf\left(1+a_*+\frac{|l|}M\right)
+\frac{H|l|}{2M}+CH\delta,\\
\sum_{i=1}^H x_i^2
&\le Cf\left(1+a_*+\frac{|l|}M\right)^2
+C\frac{Hl^2}{M^2}+CH\delta^2.
\end{aligned}
\tag{27}
$$

Choose the electric cutoff outside the radial projections of these components. Each excluded component must then be fully occupied: impose $k_c=d_c$ for components outside the cutoff annulus. All other components have $0\le k_c\le d_c$. The capacity proof and (27) are unaffected by these constraints. There is no need for a lower bound on distances between individual roots.

## Absolute root norm and FI integration

The regularized gamma numerator in (19) is evaluated in a fixed strip of logarithmic lifts. The hyperbolic gamma quadratic asymptotic, with its compact remainder and shift recurrence, gives

$$
\log\left|\frac{\mathcal M_L(y)P_-(e^{2\pi y})}{C}\right|
\le C\left[
M(x^2+|x|)+f(1+a_*^2+x^2)+|L|(|x|+1)
\right].
\tag{28}
$$

This bound is uniform through flavor coincidences. On the physical downward lifts the $xL$ part of $\operatorname{Re}(\pi iLy)$ actually cancels for $L=e^{i\pi/6}\ell$; (28) is a convenient sufficient estimate. The Vandermonde satisfies

$$
\log|D_H(y)^2|\le CH^2+CH\sum_i|x_i|.
\tag{29}
$$

Combining (24), (27), (28), and (29), including the reciprocal constant and the contour lengths, bounds the magnetic root operator by

$$
\begin{aligned}
|\mathfrak R_{H,E}^L[\Phi]|
\le \|\Phi\|_{\mathrm C}\exp\Bigl\{
C[MH+Mf(1+a_*^2)]
+C\frac{H+f}{M}|L|^2
+C|L|[H+f(1+a_*)]
\Bigr\}.
\end{aligned}
\tag{30}
$$

The component-occupancy factorials are exactly those from $1/H!$. Summing the integrals with $k_c\le d_c$ is bounded by the unrestricted product of total contour lengths. Thus no separate binomial factor or inverse discriminant is introduced. A lemniscate perimeter only adds the already allowed $CMH$ loss.

The contact factor has the exact FI dependence

$$
\frac{\mathcal D_{m,H}(L)}{\mathcal D_{m,H}(0)}
=\exp\left\{\pi i\left[\frac{L^2}{4}
+\frac L2(D-\chi i)\right]\right\}.
\tag{31}
$$

For physical masses, $D-\chi i=-A_\sigma(1-i/\sqrt3)-i\chi/3$, where $A_\sigma$ is the signed sum of physical displacements. Its $A_\sigma L$ term is a pure phase, giving

$$
\left|\frac{\mathcal D_{m,H}(L)}{\mathcal D_{m,H}(0)}\right|
=\exp\left[-\frac\alpha4\ell^2+
\frac{\pi\chi\cos(\pi/6)}6\ell\right].
\tag{32}
$$

Equations (16), (30), and (32) prove (7). Choose $\kappa$ so the positive quadratic term in (30) is at most $\alpha\ell^2/16$. Completing the remaining square costs at most

$$
C[H+f(1+a_*)]^2
\le C[MH+Mf(1+a_*^2)],
\tag{33}
$$

which proves (8). The extraction/contact cancellation in [mixed-action.md](mixed-action.md) can sharpen the zero-FI scalar; it is not required to obtain the light-flavor rather than magnetic-rank quadratic budget here.

## Choice of cutoff

Let $\lambda(t)=-\log(1-e^{-2\pi|t|})$. It is nonnegative and integrable on the real line. Directly from (9), uniformly in the argument of $z$,

$$
\begin{aligned}
\log|\mathscr H(z)|\big|_{|z|=e^{2\pi A}}
&\ge2\pi(M-q)A-\pi|l|-Cf(1+a_*)-\mathcal E(A),\\
\log|\mathscr H(z)|\big|_{|z|=e^{-2\pi A}}
&\le-2\pi(M-p)A+\pi|l|+Cf(1+a_*)+\mathcal E(A),\\
\mathcal E(A)&=\sum_{e=1}^f[\lambda(A-a_e)+\lambda(A+a_e)].
\end{aligned}
\tag{34}
$$

The average of $\mathcal E$ on $[A_0,A_1]$ is at most $Cf/(A_1-A_0)$. Markov's inequality leaves a fixed positive fraction of cutoffs with $\mathcal E(A)\le Cf$, since the interval has length at least one. The radial projections of the two Cartan covers have total length $O(\delta)$, so taking $\delta$ sufficiently small leaves a cutoff satisfying both (10) and the whole-component condition. Equation (6) supplies the strict margin. Exact flavor-pole real parts form a measure-zero excluded set.

The same factor estimates give a stronger statement that will be used below: the radial Wiener norms satisfy $\|\mathscr H\|_{\mathrm W,\,e^{-2\pi A}}\le e^{-cMA_0}$ and $\|\mathscr H^{-1}\|_{\mathrm W,\,e^{2\pi A}}\le e^{-cMA_0}$. Expand each matter factor or its reciprocal geometrically on the circle in question. The resulting product norm is bounded by exactly the absolute radial factors used in (34). Bare pointwise dominance would not by itself imply this Wiener bound.

The cutoff can depend on $L$. For a fixed actual compact segment $S_R$, the chain identity

$$
S_R=\Gamma_{A(L)}-E_{A(L)},\qquad
E_{A(L)}=\Gamma_{A(L)}-S_R
\tag{35}
$$

holds at each fixed FI parameter. The exterior chain consists of the vertical tails and the oppositely oriented finite physical bridges between the chosen cutoff and the original endpoints. Every exterior coordinate remains beyond $A_0$. Inclusion–exclusion differentiates no $L$-dependent endpoint, so this choice does not alter the actual compact domain. The endpoint and high-FI estimates remain separate inputs.

## Mass-transport scope

The untraced mixed Ward solver in [wall-mixed-boundary.md](wall-mixed-boundary.md) gives, for an admissible covariant kernel $c$,

$$
v(z)=d(z),\qquad u_e=-d(\alpha_e),\qquad
\|d\|+\max_e|u_e|\le C\frac{s\epsilon}{M}.
\tag{36}
$$

Here $\alpha_e=e^{-2\pi\eta_e}$ and $\eta_e$ is the oriented mass. There are two useful exact geometric identities. At every electric gamma pole, $x+\eta_e$ is invariant under the joint field, since $v(x)+u_e=d(\alpha_e)-d(\alpha_e)=0$. Also the field is $i$-periodic, and

$$
\mathscr D\log w_L(x)=x c(z)+\text{periodic},
\qquad
\mathscr D\log\mathscr H(z)=i c(z),
\qquad
\mathscr D=v\partial_x+\sum_eu_e\partial_{\eta_e}.
\tag{37}
$$

Therefore a specified joint characteristic preserves the pole separation and the strong holonomy margin of a transported cutoff. Its vertical tails acquire only a bounded periodic displacement. On the cutoff,

$$
\mathscr D\log Q
=-\mathscr D\log C+\mathscr D\log P_-
+\frac{i c\mathscr H}{\mathscr H-1}=O(s\epsilon).
\tag{38}
$$

The potentially singular terms in $\mathscr D\log P_-$ are divided differences of $z d(z)$ and are regular at flavor collisions. The same estimate holds for the reciprocal polynomial. Thus a cutoff with initial Cartan lower bound remains outside a suitably smaller final lemniscate. This controls the distinction between selected and omitted root groups without assuming individual roots follow $v$.

These facts alone do not prove the fully inserted analogue of (7). In the actual semilinear problem, $u_e$ depends on the power sums. The characteristic's initial mass is consequently a function of the magnetic integration coordinates. Substituting that mass into (19) gives coupled denominators $Q(v_i;\eta_0(V))$. A Cartan decomposition chosen separately at each frozen mass does not automatically provide a common product integration domain for the capacity cancellation (26). Also, evaluating $d$ at every flavor letter would require source analyticity beyond the actual source annulus when some masses lie farther away.

A sufficient additional lemma is a transported residue decomposition in which every component admits a common holomorphic factor $Q_c(z;\eta_0(V))$ of constant degree throughout its product domain, with the bound (27) on that domain. Under this hypothesis the capacity proof still works: the coefficients in the Vandermonde column operation may depend holomorphically on all $V$, and the resulting numerator lies in the ideal of the coupled residue denominators. The formal Ward scalar and mass Jacobian then add at most

$$
C s\epsilon[M(1+a_*)+|\ell|]+Cs^2\epsilon^2
\tag{39}
$$

to the exponent, which has the required scale after the same FI integration. The present note does not assume that this global product-domain lemma follows from frozen-mass Cartan bounds. The following argument instead keeps all masses fixed and uses only one-body deformations before applying bounded operator translation.

## Selected one-body deformation

Choose a fixed enlargement of the selected annulus, still inside the physical source's analytic domain. Let $\alpha$ be a Laurent function on this enlargement with Wiener norm at most $\eta$, where $\eta\le cMA_0$. Define

$$
w_t(x)=w_L(x)e^{t x\alpha(e^{2\pi x})},\qquad
F_t(z)=P_-(z)-Cz^{M-p}P_+(z)e^{it\alpha(z)},
\qquad 0\le t\le1.
\tag{40}
$$

The argument is holomorphic in the whole complex $\alpha$-ball. The stronger margins following (35) are preserved because $\|e^{\pm it\alpha}\|_{\mathrm W}\le e^\eta$. Thus $F_t$ has a constant number $d=|S_A|$ of zeros in the selected annulus. The one-body quadrature for $w_t$ follows from the same finite-band identity as (11).

Let $Q_t$ be the monic polynomial of these selected zeros, and write

$$
F_t(z)=U_t(z)Q_t(z),\qquad
U_0(z)=-C Q_E(z),\qquad
Q_E(z)=\prod_{e\in E}(z-e),\qquad e_0=|E|=M-d\le f.
\tag{41}
$$

The inequality $e_0\le f$ follows by Rouché on the two cutoff circles: at least $M-p$ roots are inside the outer circle, and at most $q$ roots are inside the inner circle. The function $U_t$ is holomorphic and nonzero on the selected annulus. Although $\alpha$ need not exist at an excluded root, $Q_E$ is an ordinary fixed polynomial.

Put $V_t=\partial_t\log F_t$. Its outer boundary Wiener norm is $O(\eta)$ because $V_t=i\alpha+O_{\mathrm W}(\eta e^{-cMA_0+\eta})$; its inner norm is $O(\eta e^{-cMA_0+\eta})$. Residues of $V_t$ at a moving selected zero are minus that zero's velocity. Therefore

$$
\partial_t\log U_t(z)
=\frac1{2\pi i}\int_{\partial\mathcal A}
\frac{V_t(\zeta)}{\zeta-z}\,d\zeta,
\qquad
\left|\log\frac{U_t(z)}{U_0(z)}\right|\le C\eta,
\qquad
\left|\log\frac{R_t}{R_0}\right|\le C\eta,
\tag{42}
$$

where $\mathcal A$ is the selected annulus and $R_t=\prod_{Q_t(\zeta)=0}\zeta$. The bounds follow from the positive and negative Fourier projections on its two boundaries; they have no inverse root-gap factor. The functions and symmetric identities extend through multiple roots.

For a flavor letter inside the annulus, $F_t(a_a)=P_-(a_a)$ and $F_t(b_b)=-Cb_b^{M-p}P_+(b_b)e^{it\alpha(b_b)}$. Consequently $\partial_t\log Q_t(a_a)$ and $\partial_t\log Q_t(b_b)$ are $O(\eta)$, with coincident cases understood after the same removable cancellations. For a flavor letter or excluded root outside the annulus, the corresponding logarithmic derivative of $Q_t$ is an exterior or interior Cauchy projection of $V_t$, again bounded by $C\eta$. This evaluation uses the Cauchy transform at the outside point, not a value of $\alpha$ there.

Let $\mathcal C_t$ be the fully occupied selected-root scalar, namely the rank-$d$ quadrature with all selected nodes occupied. Cancellation of its Vandermonde discriminant expresses it, up to a fixed phase, as

$$
\mathcal C_t=
R_t^{-d}\prod_{Q_t(\zeta)=0}
\frac{w_t(x_\zeta)P_-(\zeta)}{U_t(\zeta)}.
\tag{43}
$$

This scalar is nonzero and holomorphic through collisions: the regularized electric numerator is nonzero on the electric fundamental strip, and $U_t$ is a unit there. Its modulus obeys

$$
\left|\log\left|\frac{\mathcal C_t}{\mathcal C_0}\right|\right|
\le C\eta[M+|L|+f(1+a_*)]+C\eta^2.
\tag{44}
$$

Here is the cancellation responsible for (44). If $x_\zeta$ is a moving root lift and $\mathsf C(x)=\partial_x\log\mathscr H/i$, its velocity satisfies

$$
(\mathsf C+t\partial_x\alpha)\dot x_\zeta=-\alpha,
\qquad
\frac d{dt}\log w_t(x_\zeta)
=\left[\sum_e(\eta_e-\sigma_e i)H_e-\pi iL+t\alpha\right]
\dot x_\zeta.
\tag{45}
$$

The potentially large $x_\zeta\alpha$ terms cancel exactly. Sums of $H_e\dot x_\zeta$ are linear combinations of $\partial_t\log Q_t(\alpha_e)$ and $\partial_t\log R_t$, so they cost $Cf(1+a_*)\eta$. The remaining $\sum\alpha\dot x_\zeta$ is a boundary Fourier coefficient of $\alpha V_t/z$, of size $C\eta^2$. The regularizing $P_-$ product costs $Cf\eta$. Finally, (42) controls the changing unit at fixed points, while

$$
\frac d{dt}\sum_{Q_t(\zeta)=0}\log U_0(\zeta)
=\sum_{e\in E}\partial_t\log Q_t(e)=O(f\eta)
\tag{46}
$$

controls its moving arguments. These identities prove (44) without source values outside the annulus or individual root derivatives.

## Deformed root budget and complement norm

Center the selected roots by $z=e^{-\pi l/M}v$ as before. The center circle lies strictly inside the selected annulus under (6). On that circle, (42) and $U_0=-CQ_E$ permit Jensen's inequality for $Q_t=F_t/U_t$. The centered excluded roots lie beyond the two cutoff circles, so their factors on the center circle have a uniform lower bound; their number is at most $f$. This gives

$$
\begin{aligned}
\sum_{Q_t(\zeta)=0}\left|\frac{\log|\zeta|}{2\pi}+\frac l{2M}\right|
&\le Cf\left(1+a_*+\frac{|l|}M\right)+C\eta,\\
\max_{Q_t(\zeta)=0}\left|\frac{\log|\zeta|}{2\pi}+\frac l{2M}\right|
&\le C\left(1+a_*+\frac{|l|}M+\frac\eta M\right),\\
\sum_{Q_t(\zeta)=0}\left(\frac{\log|\zeta|}{2\pi}+\frac l{2M}\right)^2
&\le Cf\left(1+a_*+\frac{|l|}M\right)^2
+C\eta\left(1+a_*+\frac{|l|}M\right)+C\frac{\eta^2}M.
\end{aligned}
\tag{47}
$$

The negative logarithmic part uses the product estimate in (42); the maximum uses the root equation $\mathscr H e^{it\alpha}=1$ outside the flavor moduli. When $f=0$, that root equation directly bounds each centered logarithmic modulus by $C\eta/M$, giving (47) without a spurious constant from a two-term coefficient norm. The estimate does not count $d$ roots at the largest mass.

Complementation now takes place entirely inside the selected alphabet. Let $k=d-m=H-e_0$. If $k<0$, the one-body deformed integral is zero. Otherwise its exact rank-$k$ root representation has scalar $\mathcal C_t$ and one-root numerator

$$
\widetilde\beta_t(v)
=-\frac{iR_t}{\varkappa C}\,
\mathcal M_L(y)P_-(v)U_t(v)v^{-e_0-1}
e^{-t(y+i)\alpha(v)},
\qquad
\varkappa=i^f(-1)^q e^{-\pi D},
\qquad v=e^{2\pi y}.
\tag{48}
$$

The weight is $\widetilde\beta_t(v)/Q_t'(v)$. Formula (48) follows from the complementary-weight identity and (13), using $\mathscr H=e^{-it\alpha}$ only at the root; its right-hand side supplies the holomorphic numerator off the root. It is regular in the magnetic strip (19).

Apply Cartan and the capacity proof to $Q_t$, which is an ordinary one-body polynomial for every fixed $\alpha$. Its contours may be taken in the fixed enlargement of the selected annulus. On those contours $U_t=F_t/Q_t$ can be bounded directly, even if a contour slightly crosses an original cutoff circle:

$$
\log|F_t(v)/C|
\le C[|L|+f(1+a_*)+M|\operatorname{Re}y|+\eta].
\tag{49}
$$

The additional reciprocal $Q_t$ is bounded by the same Cartan estimate. It contributes $CM$ per hole and terms controlled by the first line of (47), rather than a mass-square cost per hole. Thus no continuation of the unit bound (42) beyond its annulus is being assumed. The factor $e^{-t(y+i)\alpha}$ costs at most $C\eta(1+|\operatorname{Re}y|)$ per hole.

The fully occupied baseline $\mathcal C_0$ is bounded by (7) with magnetic rank $e_0\le f$. Combining that bound, (44), (47), and (48) proves the following uniform one-body estimate. Let $\mathfrak Z(\alpha,\beta)$ denote (5) with insertion

$$
\exp\left[\sum_i x_i\alpha(z_i)+\sum_{j\ne0}\beta_jp_j\right].
\tag{50}
$$

Use fixed, slightly separated Wiener weights for $\alpha$ and $\beta$ inside the physical analytic strip. For $s\ge1+f+H$, $\eta\le cs$, and the same small $\kappa$ as above,

$$
\begin{aligned}
|\mathfrak Z(\alpha,\beta)|
\le{}&\exp\Bigl\{
C[MH+Mf(1+a_*^2)+M\eta(1+a_*)+\eta^2]\\
&-c\ell^2+C|\ell|[H+f(1+a_*)+\eta]
\Bigr\}\,e^{B\|\beta\|},
\qquad B=Cs,
\qquad \|\alpha\|\le\eta.
\end{aligned}
\tag{51}
$$

The positive $(H+f)\ell^2/M$ term has been absorbed into the negative contact Gaussian. The same fixed $B$ works on the entire complex $\alpha$-ball.

For completeness, the exponential type in $\beta$ follows directly from selected moments. The argument principle with the two strong Wiener margins gives $|p_j(S_0)|\le C(f+1)|j|D_0^{|j|}$. Also,

$$
\partial_t p_j(S_t)
=-\frac j{2\pi i}\int_{\partial\mathcal A}z^{j-1}V_t(z)\,dz,
\qquad
|\partial_t p_j(S_t)|\le C|j|\eta D_0^{|j|}.
\tag{52}
$$

Subtracting at most $H$ free holes and enlarging the weight once from $D_0$ to $D>D_0$ gives $|p_j|\le CsD^{|j|}$ on every capacity-allowed product contour. These symbols involve only selected roots and free holes.

## Bounded operator translation

Consider the physical moment-linear source

$$
b(z;p)=b_{\rm ext}(z)+\sum_{k\in\mathbb Z,\,j\ne0}B_{kj}z^k p_j,
\qquad
\|b_{\rm ext}\|\le Cs\epsilon,
\qquad
\nu=\sum_{k,j}a_k d_j|B_{kj}|\le C\epsilon.
\tag{53}
$$

The positive weights $a_k,d_j$ are the one-body and moment Wiener weights used in (51). The mode $k=0$ is allowed. The fixed mode $p_0=m$ has already been incorporated into $b_{\rm ext}$.

Let $X_B$ be the space of entire functions of the periodic source $\beta$ with norm

$$
\|G\|_{X_B}=\sup_\beta e^{-B\|\beta\|}|G(\beta)|.
\tag{54}
$$

Cauchy's formula on a circle of radius $1/B$ in a normalized coordinate direction gives $\|\partial_{\beta_j}\|_{X_B\to X_B}\le eBd_j$ on this same space. The commuting operators

$$
T_k=\sum_{j\ne0}B_{kj}\partial_{\beta_j},
\qquad
\tau=\sum_k a_k\|T_k\|\le eB\nu
\tag{55}
$$

therefore have total size $O(s\epsilon)$. If $\Phi(\alpha)=\mathfrak Z(\alpha,\cdot)$ is bounded by $K$ in $X_B$ on a ball of radius $\rho$ about $\alpha_0$, its operator-valued Taylor series obeys

$$
\|\Phi(\alpha_0+T)\|_{X_B}
\le K\sum_{n\ge0}\frac{n^n}{n!}\left(\frac\tau\rho\right)^n
\le\frac K{1-e\tau/\rho}.
\tag{56}
$$

The multivariable Cauchy estimate on $\sum_{i=1}^n|t_i|<\rho$ gives the factor $(n/\rho)^n$; nuclear summation of the operator directions gives $\tau^n$. Taking $\rho=2e\tau$ costs only a factor two and requires the one-body estimate on $\|\alpha\|\le\|b_{\rm ext}\|+2e^2B\nu=O(s\epsilon)$. No finite-mode dimension occurs.

Termwise differentiation at fixed rank gives the exact identity

$$
\left.e^{\sum_{k,j}B_{kj}\partial_{\alpha_k}\partial_{\beta_j}}
\mathfrak Z(\alpha,\beta)\right|_{\alpha=b_{\rm ext},\,\beta=0}
=Z^L_{A,m}\left[\exp\left(\sum_i x_i b(z_i;p)\right)\right].
\tag{57}
$$

The tail margin justifies this first for finitely many modes and locally in the pair coefficients. The norm-convergent operator series and the preserved electric margin give analytic continuation to the stated small weighted norm. Normally convergent Fourier approximation gives the infinite-mode version. This proof uses ordinary one-body root quadrature throughout, so no coupled Cartan factorization is required.

A periodic scalar source $A(p)$ of degree at most two is included by $e^{A(\partial_\beta)}$. If its weighted coefficient norm gives $\|A(\partial_\beta)\|\le CMs\epsilon+\Lambda_{\rm ext}$, this costs $e^{CMs\epsilon+\Lambda_{\rm ext}}$ and commutes with (55). This includes the periodic pair remainder, whose natural cost $Cs^2\epsilon$ is at most $CMs\epsilon$. The nonnegative allowance $\Lambda_{\rm ext}$ is kept explicit: for released coordinates on vertical tails it may contain $Cs\epsilon\sum_e v_e$, with arbitrarily large tail lengths $v_e$. Such a term does not enlarge the one-body $\alpha$-ball.

Combining (51)–(57) and completing the remaining linear $|\ell|$ square while retaining a fixed negative Gaussian proves the pointwise estimate

$$
\boxed{
\left|Z^L_{A(L),m}\left[e^{A(p)+\sum_i x_i b(z_i;p)}\right]\right|
\le
C e^{\Lambda_{\rm ext}}
\exp\left\{C\left[
MH+Mf(1+a_*^2)+Ms(1+a_*)\epsilon
\right]\right\}e^{-c\ell^2}.
}
\tag{58}
$$

This is a separable bound before any FI or released-coordinate integration. In particular, it applies when the chosen completion and the released-coordinate domains depend on $\ell$. Additional periodic vector or cofactor norms multiply its right-hand side; their endpoint-size and tail-length dependence is not hidden in $C$.

When $\Lambda_{\rm ext}$ has a uniform bound on the parameters being integrated, (58) gives

$$
\boxed{
\frac12\int_{\mathcal L}
\left|Z^L_{A(L),m}\left[e^{A(p)+\sum_i x_i b(z_i;p)}\right]\right|d\ell
\le
C e^{\Lambda_{\rm ext}}\exp\left\{C\left[
MH+Mf(1+a_*^2)+Ms(1+a_*)\epsilon
\right]\right\}.
}
\tag{59}
$$

Here $s\le\kappa M$, $s\ge1+f+H$, and the fixed source strip contains the selected annulus with the stated analytic margins. The harmless $s^2\epsilon^2$ term is absorbed into $Ms\epsilon$ for small $\epsilon$. Any additional periodic symbol with a uniform norm in the one-body estimate multiplies the right-hand side by that norm. In an overfilled selected core, every one-body family vanishes identically, so (57) proves exact vanishing for the full inserted completion as well.

The quadratic mass budget in (58) and (59) is $Mf a_*^2$. It counts light flavors only. Released-coordinate counts affect $H$ and $s$, and incur $MH$ and the small source term; they do not multiply $Ma_*^2$. The exterior-chain, high-FI, and global chamber coverage arguments must still be combined with this completed-minor estimate to control the actual full compact integral.
