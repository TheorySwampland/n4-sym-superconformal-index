# Transported wheel cell through every rank

Date: 2026-10-28. Thirteenth analytic batch. Status: an exact zero germ for a specified component of the original period-and-face current at every rank, with its complete common continuation fixed to zero. The entry and twelfth continuation were reread. The exterior contact, spectator, and incidence current remains. New derivations await independent review.

A physical three-particle wheel prevents the literal pole-absorption hypothesis of the generalized Bethe formula from holding in an arbitrary integer period basis. That does not make its entire local transported current nonzero. A weighted blowup of the actual normal cell removes its apparent pole at the initial auxiliary-twist germ. This gives an all-rank extension of the previous rank-three zero packet while keeping the complete spectator interaction and every spectator denominator.

The physical twist can be resonant and the spectators need not have an invertible Bethe Jacobian. The result concerns the entire cell followed with all normal, spectator, and cell-boundary caps. It does not set an individual physical base residue to zero, delete an entire continuous component, or prove that the whole supporting index is controlled.

## Physical patch and exact factor

Use the full balanced equal-flavor source at positive regulator, with
\[
a=p/u,\qquad x=a^2,\qquad p=q.
\]
The rational supporting family, its prime regulator, and a sufficiently small balanced physical phase perturbation are included. Require that the finitely many contact points $1,a,a^2,a^{-1},a^{-2}$ are distinct on the elliptic curve, as they are on those families.

Fix $z_N=1$ and write the actual wheel coordinates as
\[
z_1=a^2e^s,\qquad z_2=ae^w,\qquad
\mathbf y=(z_3,\ldots,z_{N-1}).
\tag{1}
\]
For $N=3$, the spectator list is empty. Let $\Gamma_y$ be a compact product chain contained in a spectator patch with no additional physical gamma divisor or multiplier zero or pole touching (1) at $(s,w)=0$. Coincident spectators may instead be separated for the construction and then included by a common holomorphic continuation; no such confluence is needed for the theorem.

At the wheel, the complete physical pair product has one simple scalar pole, while the two adjacent pair factors are regular. The exact local factorizations are
\[
\mathcal W(s,w,\mathbf y)=\frac{H(s,w,\mathbf y)}s,
\]
\[
A_1=a_1(s,w,\mathbf y)\frac{(s-w)^2}{s},
\qquad
A_2=a_2(s,w,\mathbf y)\frac{w^2}{(s-w)^2},
\qquad
A_j=c_j(s,w,\mathbf y)\quad(j\ge3).
\tag{2}
\]
Here $a_1,a_2,c_j$ are holomorphic units on a sufficiently small neighborhood of the compact patch. The full source $H$ is holomorphic; it can contain vector zeros. The exact quotient logarithmic differentials only multiply $H$ by a nonzero constant.

Substitution into the full twisted physical carrier gives
\[
\boxed{
\Psi_{\boldsymbol\kappa}=
\frac{H(s,w,\mathbf y)(s-w)^2}
{\bigl[s-\kappa_1a_1(s,w,\mathbf y)(s-w)^2\bigr]
 \bigl[(s-w)^2-\kappa_2a_2(s,w,\mathbf y)w^2\bigr]
 \prod_{j=3}^{N-1}[1-\kappa_jc_j(s,w,\mathbf y)]}
\,ds\,dw\,d\mu_y.}
\tag{3}
\]
The normalized $(2\pi i)^{-1}$ factors and the original $\mathcal I_1^{N-1}/N!$ can be restored outside the displayed normal calculation. All physical gamma factors, spectator interactions, and spectator Bethe equations remain in (3). No spectator equation has been solved.

## An actual original-cell assignment

Let $L_1,L_2$ be the original one-period annular fillings for $z_1,z_2$. The wheel point is strictly inside both at every positive physical regulator. Choose $M>0$ and $R>0$ such that
\[
D_s=\{|s|<MR^2\},\qquad D_w=\{|w|<R\}
\tag{4}
\]
have closures inside those fillings and the regular spectator patch, with $MR<1/4$. Split the actual fillings as $L_1=D_s+E_s$ and $L_2=D_w+E_w$.

For every original face set $S$ containing labels $1,2$, choose a compact spectator product-cell piece $\Gamma_y$ of that face's filling or original gauge circles. The local current
\[
\mathcal D_{S,\Gamma}
=(\partial D_s)\times(\partial D_w)\times\Gamma_y
\tag{5}
\]
is then a literal term of the refined original $\mathcal C_S$. It retains the original coefficient
\[
w_S(\boldsymbol\kappa)
=\prod_{i\in S}\kappa_i\prod_{j\notin S}(1-\kappa_j).
\]
All other refined cells, every spectator interface, and all original face sets not containing $1,2$ remain in the exact complement. A boundary of a relative spectator piece is retained with its opposite orientation in that complement.

The cell radius may depend on rank and on the spectator patch. The theorem below is an exact zero, so it has no exponential prefactor requiring a uniform rank radius.

## Weighted blowup and zero germ

On the normal boundary in (5), make the exact change
\[
s=w^2v.
\tag{6}
\]
It maps the original product torus to $|v|=M$, $|w|=R$. The phase map is an integer triangular map of determinant one, and
\[
ds\wedge dw=w^2\,dv\wedge dw.
\]
Consequently (3) pulls back to
\[
\boxed{
\frac{
H(w^2v,w,\mathbf y)(1-wv)^2\,dv\,dw\,d\mu_y}
{\bigl[v-\kappa_1a_1(w^2v,w,\mathbf y)(1-wv)^2\bigr]
 \bigl[(1-wv)^2-\kappa_2a_2(w^2v,w,\mathbf y)\bigr]
 \prod_{j=3}^{N-1}[1-\kappa_jc_j(w^2v,w,\mathbf y)]}.}
\tag{7}
\]
There is no pole on the exceptional divisor $w=0$ at sufficiently small twists.

More explicitly, compactness gives finite upper bounds for $a_1,a_2,c_j$ on $|v|=M$, $|w|\le R$ and the thickened spectator chain. Since $|wv|<1/4$, choose a common twist polydisk so small that the first bracket in (7) differs from $v$ by less than $M/2$, the second differs from $(1-wv)^2$ by less than $1/4$, and every spectator bracket differs from one by less than $1/2$. These inequalities hold uniformly on the whole displayed compact set.

For every fixed $v$ and spectator point, (7) is then holomorphic in $|w|\le R$. Cauchy's theorem, followed by the remaining integrations, proves
\[
\boxed{
\int_{\mathcal D_{S,\Gamma}}\Psi_{\boldsymbol\kappa}=0
\quad\text{as an analytic germ at }\boldsymbol\kappa=0.}
\tag{8}
\]
This is the full original-cell integral. It is not a residue of a selected pair of denominator equations, and no spectator Jacobian or physical nonresonance condition was used.

## Common transported value

Follow the entire cell (5) under a common continuation of all auxiliary twists, retaining every normal-pole, spectator-pole, and refinement-boundary tube generated by that continuation. Every such completed continuation of (8) has value zero:
\[
\boxed{
\mathcal J_{S,\Gamma}^{\rm transported}(\boldsymbol\kappa)=0.}
\tag{9}
\]
At a singular endpoint, (9) specifies the value of the combined continuation; it does not require separate limits of its root or cap summands.

In particular, the physical condition
\[
1-\kappa_2\prod_{j=3}^{N-1}R(a/y_j)=0
\tag{10}
\]
does not invalidate (9). It can invalidate an individual normal-residue formula or make individual summands diverge. Their complete transported packet is fixed by (8). If spectator roots cross the chosen spectator chain during continuation, the necessary spectator tubes are part of (9); dropping them would change the packet.

The earlier rank-three calculation gives an explicit endpoint realization:
\[
\frac{p_*}{2c(1-\kappa_1)}
-\frac{p_*}{2c(1-\kappa_1)}=0
\quad(\kappa_2=1),
\]
where the two terms are the actual isolated-root tube and its retained physical branch tube. The new proof shows why a corresponding zero germ exists with every higher-rank spectator interaction retained. It does not by itself enumerate all endpoint tubes at arbitrary rank.

For any finite assigned family of such original cells, with the coefficients inherited from the exact period-and-face refinement, the completed total value is therefore exactly zero at every rank. Its added-one quadratic pressure is zero. The complete exterior is the original current minus this transported zero family, retaining every interface and every contact patch not included in the regular spectator construction.

## Distinct flavors

The mechanism survives a small split of the two equal flavors. Put
\[
a_2=p/u,\qquad a_3=p/v,\qquad x=a_2a_3
\]
and use the wheel $(z_1,z_2,z_N)=(x,a_2,1)$. Its simple local zeros give
\[
\mathcal W=H/s,\qquad
A_1=a_1(s-w)/s,\qquad
A_2=a_2^{\rm unit}\,w/(s-w).
\]
The cleared normal numerator is $H(s-w)$. The ordinary blowup $s=wv$ cancels its exceptional power against $ds\wedge dw=w\,dv\wedge dw$. Choose a fixed $0<M<1/4$ and sufficiently small twists so that the $v$ contour surrounds the first normal root and avoids the second. The pulled-back form is holomorphic in $w$, proving the same zero germ and completed continuation.

This is a continuity of the complete-cell statement, not an assertion that flavor splitting makes every Bethe solution isolated.

## Quantitative boundary of the result

Equation (9) evaluates an actual component assigned by an original filling refinement. It supplies no bound for the current complementary to that component. In particular:

* A spectator contact or additional multiplier divisor outside the chosen regular patch remains.
* The exterior continuous branch and every root or tube not assigned to the chosen common continuation remain.
* Every original proper-face coefficient is retained; none is removed merely because it tends to zero at physical twist.
* The basic grid's local residue normalization and its global incidence are unchanged.

A complete arbitrary-rank geometric limit of all transported tubes is not constructed here. The established quantity is the analytically continued value of the whole assigned packet; its zero germ fixes that value without taking divergent summands separately. The rank-four companion gives a further explicit coupled endpoint realization.

No standard-only dominance, original supporting-index pressure, or four-charge coefficient statement follows from the zero family alone.
