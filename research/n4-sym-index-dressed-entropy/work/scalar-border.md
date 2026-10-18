# Scalar border and marked core

Date: 2026-10-18. Restoring the full scalar Cauchy determinant before taking an external norm confines every approaching scalar pole to a determinant of order at most twice the original external count. The remaining nonprincipal core minor factors exactly into a principal core determinant and an analytic one-body numerator. This note proves that algebraic identity, the local light-weight estimate after physical first-pole removal, and the marked affine-trace formula. It supplies an interface for a sharp physical cover estimate; the global action and cover summation remain separate steps.

The construction preserves a core of rank at least $N-3h$, where $h$ is the original external count. It does not replace the index by its maximal scalar-root residue. Unlike the conditional estimate in [vanishing-light-strip.md](vanishing-light-strip.md), its singular cost is at most $2h\log(1/\delta)$, with $\delta=1-|t|$, rather than $Cf^2\log(1/\eta)$. This improvement requires the exact scalar determinant before any conditional boundary-row norm is taken.

## Scalar determinant

Use the notation of [scalar-cycle.md](scalar-cycle.md): $t=x_1$,

$$
a_j(t)=\frac{(1-t^j)h_j(t)}j,
\qquad
R_N(t,u)=\sum_{j\ge1}a_j(t)p_j(u)p_{-j}(u),
\qquad b_N=\frac{N(N-1)}2.
\tag{1}
$$

The exact $U(N)$ integrand is

$$
t^{-b_N}\det K_N(t,u)e^{R_N(t,u)},
\qquad K_{ij}=\frac1{1-tu_i/u_j},
\tag{2}
$$

with the original $1/N!$ measure. Its $SU(N)$ version uses the corresponding trace section and the exact abelian factor. Those global normalization factors are not changed by the matrix identities below.

Partition the labels into a core of size $n=N-h$ and $h$ external labels, and write

$$
K_N=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
$$

Laplace expansion in the external rows and the remaining external columns gives

$$
\boxed{
\det K_N
=\sum_{k=0}^{\min(n,h)}
\sum_{\substack{I,J\subset\{1,\ldots,n\}\\|I|=|J|=k}}
(-1)^{\sum I+\sum J}
\det A_{I^c,J^c}
\det\begin{pmatrix}0_{k\times k}&B_{I,:}\\ C_{:,J}&D\end{pmatrix}.
}
\tag{3}
$$

The label orders in (3) are the original core and external orders. The formula is a polynomial identity in the matrix entries; it uses no inverse block or nonzero-minor assumption.

On the actual gauge circles, $|u_i|=1$ and $0<|t|<1$. Put $\delta=1-|t|$. Every entry of the bordered determinant has modulus at most $\delta^{-1}$, and its order is $h+k\le2h$. Hadamard's inequality gives, for $h\ge1$,

$$
\left|\det\begin{pmatrix}0&B_{I,:}\\ C_{:,J}&D\end{pmatrix}\right|
\le(2h)^h\delta^{-2h}.
\tag{4}
$$

The number of terms in (3) is at most $(h+1)N^{2h}$. Thus all potentially singular scalar entries have already been confined to a cost

$$
2h\log(1/\delta)+O(h\log(N+1)).
\tag{5}
$$

This bound is applied to the bordered factor on the actual variables, before deforming or integrating the remaining core. No singular scalar entry is then estimated again inside that core.

## Principal intersection

For a term of (3), define

$$
S=\{1,\ldots,n\}\setminus(I\cup J),
\qquad P=J\setminus I,\qquad Q=I\setminus J,
\qquad a=|P|=|Q|,\qquad m=|S|.
\tag{6}
$$

Then $m=n-k-a\ge n-2h\ge N-3h$. In grouped row order $(S,P)$ and column order $(S,Q)$, the Cauchy determinant formula gives the exact identity

$$
\boxed{
\det K_{S\cup P,S\cup Q}
=t^{am}\det K_{S,S}\det K_{P,Q}
\prod_{s\in S}v_{P,Q}(u_s),
}
\tag{7}
$$

where

$$
v_{P,Q}(u)=
\frac{\displaystyle\prod_{p\in P}(u-u_p)
\prod_{q\in Q}(u^{-1}-u_q^{-1})}
{\displaystyle\prod_{p\in P}(1-tu_p/u)
\prod_{q\in Q}(1-tu/u_q)}.
\tag{8}
$$

Restoring the original row and column orders adds only their permutation signs. Empty determinants and products equal one. Formula (7) follows by separating the common-common, common-unmatched, and unmatched-unmatched factors in the Cauchy product. It contains no inverse Vandermonde and extends through coincident core variables by holomorphy.

Assume the scalar phase stays in a fixed neighborhood of a nonzero phase, as in the Cardy boxes near $2\pi/3$, and the actual core arc has sufficiently small fixed width. On its fixed contour rectangles and enlarged modular saddle box, write

$$
u(x)=u_c e^{2\pi s_{\rm ang}x},\qquad |s_{\rm ang}|\asymp\beta.
$$

The marked variables in $P,Q$ lie on that same actual core arc. Consequently $u_p/u(x)$ and $u(x)/u_q$ equal $1+O(D+\beta)$ on all these domains. For sufficiently small $D,\beta$, every denominator in (8) has a fixed lower bound, independent of $\delta$. The numerator and all multiplicative gauge variables are bounded there. Hence

$$
v_{P,Q}\text{ is holomorphic},\qquad
\sup|v_{P,Q}|\le e^{Ca},\qquad
|\det K_{P,Q}|\le a^{a/2}c_K^{-a}.
\tag{9}
$$

Zeros of $v_{P,Q}$ are permitted. The one-body factor in (9) is precisely the additional analytic-numerator class in squashed-geronimus.md and costs at most $CN a$ in its compact norm. The unmatched determinant is also uniformly nonsingular as a function of the scalar boundary distance. Its possible zeros are harmless.

## Exact remaining interaction

Let $V$ comprise the original external labels and the marked core labels $I\cup J$. Its size is $N-m\le3h$. The residual exponent has the exact split

$$
\begin{aligned}
R_N(t;U,V)={}&R_m(t,U)+R_{N-m}(t,V)\\
&+\sum_{u\in U}\sum_{j\ge1}a_j(t)
\left[u^j p_{-j}(V)+u^{-j}p_j(V)\right].
\end{aligned}
\tag{10}
$$

Thus every remaining common-core variable carries a one-body insertion, while its internal interaction is the original rank-$m$ interaction. Together with (7), this retains an actual principal core, not a cycle evaluation or a selected leading residue.

At fixed transverse fugacities in a compact analytic chamber, $h_j(t)$ decays geometrically uniformly for $t$ near the scalar unit circle. Choose a sufficiently small fixed gauge annulus and set

$$
C_{\beta,\mathfrak a}
=\sup_t\sum_{j\ge1}|a_j(t)|e^{2\mathfrak a j}<\infty.
\tag{11}
$$

The insertion in (10) has one-body logarithmic norm at most $2C_{\beta,\mathfrak a}(N-m)$, and the marked-only scalar has logarithmic modulus at most $C_{\beta,\mathfrak a}(N-m)^2$. These give a direct, $\delta$-uniform analytic estimate. They do not identify its constant with the sharp Cardy action. In a physical cover, the original modular scalar must instead be retained before estimating this remainder, as described below.

If the principal determinant is converted back into the rank-$m$ index convention, the scalar power retained from (2) and (7) is

$$
t^{-b_N+b_m+am}.
\tag{12}
$$

For $|t|$ bounded below, its logarithmic modulus is $O(Nh[-\log|t|])$. This is an explicit scalar factor, not a new determinant normalization.

## Physical first-pole removal

For a pair with ratio $v$, the pure-scalar Haar factor is

$$
S_t(v)=\frac{(1-v)(1-v^{-1})}
{(1-tv)(1-t/v)}.
\tag{13}
$$

The nonscalar cross interaction in (10) is exactly the original physical pair factor divided by $S_t(v)$. Accordingly, moving the cross scalar entries into the bordered determinant multiplies each first-scalar chiral factor by its matching physical factor $1-tv$ or $1-t/v$. The Haar denominator in this quotient must be kept with the corresponding vector factor at coincidence.

For a potentially light first-flavor argument $z=-is_{\rm ang}y$, with $y=\mu_e+\varepsilon_ex$, the multiplier is exactly

$$
Q_e(x)=1-e^{2\pi iz}
=1-e^{2\pi s_{\rm ang}(\mu_e+\varepsilon_ex)}.
\tag{14}
$$

It is not necessary to identify (14) with the modular polynomial used in the triangular proof. The first pole is removed directly:

$$
\lim_{y\to0}(1-e^{2\pi s_{\rm ang}y})\Psi_b(y)
=-2\pi s_{\rm ang}\operatorname{Res}_{y=0}\Psi_b(y).
\tag{15}
$$

Assume the period normal margins and all noncollapsing flavor margins are fixed, as in vanishing-light-strip.md. Choose a fixed contour height smaller than one quarter of those margins. Only the first pole of a collapsing flavor can meet that strip, and (15) removes it. The product of the physically cleared light weights is therefore holomorphic on the actual fixed-height rectangles, uniformly as the first mass strip tends to zero. The elementary inequality

$$
|1-e^{2\pi s_{\rm ang}y}|
\le C|s_{\rm ang}y|e^{C|s_{\rm ang}y|}
\tag{16}
$$

and boundedness of $y\Psi_b(y)$ near zero, followed by the same sectorial gamma estimate away from zero, give a uniform actual-contour bound of the form

$$
|Q_e(x)\Psi_b(\mu_e+\varepsilon_ex)|
\le \exp\left[C(1+a_e^2+|x|^2)\right].
\tag{17}
$$

Every collapsing first pole must have its matching factor (14). No singular multiplier remains unpaired in (17).

On the larger low-FI saddle box, retain the original fixed-depth modular clearing polynomial $P$ for all higher layers. Its depth depends on the fixed period margin, not on the vanishing first-flavor margin. The new cleared symbol is $P(\prod_eQ_e)W$, which is holomorphic and has the same bound $e^{B}$ with $B=C\sum_e(1+a_e^2)$. The physical $Q_e$ are entire and add only that same flavor-counted allowance. No quotient $Q_e/P_e$ is introduced.

The proof of squashed-geronimus.md therefore applies to these physically cleared weights with constants independent of the first-strip width: its boundary rows now satisfy (17), its analytic symbol has the fixed domain just described, and its high-FI deformation has a fixed pole-free height. The resulting local norm is the original bound

$$
\begin{aligned}
\log\left|\frac{J_{m,M,\mathcal S}^{T'}[(\prod_eQ_e)W e^{\sum(g+k)}]}
{Z_{SU,M,b}^{\infty}}\right|
\le{}&CM\sum_e(1+a_e^2)+C\delta_bM|m-M|+C|m-M|\\
&+C(1+F^2+G^2)+Cf(F+G),
\end{aligned}
\tag{18}
$$

with no logarithmic first-strip loss. Additional analytic numerators retain the usual $mB_V$ cost. The rank conditions are $\nu M\le m\le2M$, $m\ge2$, and a sufficiently small original flavor fraction. Promoting at most $2h$ core labels changes the rank deficit by only $O(h)$.

## Near-core marked pair

A promoted core coordinate lies in the original small core arc, so it creates no new large-displacement light wall. Its Haar zero must be canceled before estimating (13). This cancellation can be seen directly in the physical modular formula.

For a difference $u$ in that small arc, put $x=iu/s_{\rm ang}$. The central pair identity in squashed-light-interface.md writes the original physical pair as

$$
K_{\rm pair}e^{\pi i u^2/s_{\rm ang}^2}
4\sinh(\pi bx)\sinh(\pi x/b)E_{\rm cen}(u).
\tag{19}
$$

Here $E_{\rm cen}$ is the exact central modular remainder. Its strict real bracket margins stay fixed when the first electric decay vanishes; on the fixed good period circle it has the same bounded analytic continuation used for central heavy factors. After division by (13), the additional multiplier is

$$
V_{\rm cen}(u)=
\frac{4\sinh(\pi bx)\sinh(\pi x/b)}
{(1-e^{2\pi iu})(1-e^{-2\pi iu})}
(1-te^{2\pi iu})(1-te^{-2\pi iu})E_{\rm cen}(u).
\tag{20}
$$

The quotient at $u=0$ is removable: numerator and denominator both have a double zero. No other integer difference lies in the small core domain. On the actual difference interval and its required fixed modular neighborhoods,

$$
|V_{\rm cen}(u)|
\le C\beta^{-2}e^{C|u|/\beta+C}
\le e^{C/\beta}.
\tag{21}
$$

Thus each promoted coordinate contributes only an analytic one-body allowance $C/\beta$ after the original scalar $K_{\rm pair}e^{\pi i u^2/s_{\rm ang}^2}$ is retained. It is not assigned a new light mass of size $D/\beta$.

For an original external coordinate, let $r_e$ denote its distance from the core center modulo integers. Split at the fixed threshold $r_e=1/8$, independently of the core width $D$. If $r_e\ge1/8$, then $|\xi|\le2D$ for core differences from the center implies that the Haar denominator in (13) is bounded away from zero, once $D$ is sufficiently small. This region includes every possible first-flavor light wall, so (14)–(18) apply. If $r_e<1/8$, then its pair differences with all actual core coordinates lie in $|\operatorname{Re}u|<1/4$ and the fixed modular neighborhoods have $|\operatorname{Im}u|=O(\beta)$. All chiral arguments remain in their central bracket intervals; the full vector/Haar cancellation in (20) applies and gives the same $e^{C/\beta}$ bound. The constants in this split are fixed before $D$ is chosen. An external coordinate's separation from the core center alone is not used to infer separation from every point of the core interval. The remaining original heavy/vector numerator is handled by the existing physical interface.

## Marked affine trace

Let $\ell=n-m=|I\cup J|\le2h$ core coordinates be marked and retained on the actual segment. Write them as $X$, with the remaining coordinates $Y$. On the original section $\sum x_j=T\in\zeta\mathbb R$, the residual section is exactly

$$
\sum_{j=1}^mY_j=T-\sum_{a=1}^{\ell}X_a\in\zeta\mathbb R.
\tag{22}
$$

For the induced holomorphic hyperplane measures,

$$
d_{H_n}x=\sqrt{\frac nm}\,d^{\ell}X\,d_{H_m}Y.
\tag{23}
$$

Consequently, for fixed marked labels and an integrand $F$,

$$
\frac1{n!}\int_{H_n\cap\mathcal S^n}F
=\sqrt{\frac nm}\frac{m!}{n!}
\int_{\mathcal S^{\ell}}
\left[\frac1{m!}\int_{H_m(T-\sum X)\cap\mathcal S^m}F(Y,X)\right]d^{\ell}X.
\tag{24}
$$

There is no new factor $1/\ell!$ for these fixed labels. Label summations are already those in (3). If $h/N$ is sufficiently small, then $m\ge N-3h$ and $\sqrt{n/m}$ is uniformly bounded. Every remaining section is an actual full compact cube section, with no new internal occupancy predicate. Equation (18) permits precisely this affine target. It does not require a second Fourier projection, a changed FI line, or a recentering that would move the marked variables off their actual contours.

## Interface and limitation

Equations (3)–(9) isolate the scalar singularity in $\delta^{-2h}$ with an $N^{O(h)}$ label cost. Equations (14)–(21) give a remaining compact weight with fixed contour margins, original light count, and analytic marked-coordinate insertions. Equations (22)–(24) preserve the exact affine section and Weyl factors while retaining rank at least $N-3h$.

The raw analytic bound (11) alone costs $C_\beta Nh$ and is not a sharp canonical-pressure argument. To use this interface in the physical cover, one must retain the original Cardy scalar and mixed Gaussian action, account for the $O(h)$ changes in effective level and rank, and absorb the remaining $Nh/\beta$, $h^2/\beta^2$, label, and scalar-power costs against the actual external action. Those global steps are not inferred from the Cauchy identity itself. The new local derivations above await independent review.
