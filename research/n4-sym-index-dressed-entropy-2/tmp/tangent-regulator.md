# Tangent equation of the physical Bethe regulator

Date: 2026-10-28. Status: new analytic regulator reduction, awaiting independent review. The entry was reread in full. The derivation retains the complete physical Bethe multiplier at $p=q$.

The $N=5K$ two-eigensection families do not all remain unconstrained under the physical inward regulator. Their leading tangent equation is the critical-point equation of an explicit meromorphic function of two degree-$K$ quotient divisors. The relative amplitude is absent through cubic order in the regulator. For $K=2$, the complete leading shape critical locus consists of twelve nondegenerate divisor pairs for each character pair. These facts exclude generic regular boundary points as fixed-rank limits of regulated roots; they do not yet give a rank-uniform bound on the physical sequence or a component residue amplitude.

## Local potential

Keep the notation of [the boundary spectrum](../work/bethe-spectrum.md). Put

\[
b=b_0+e,\qquad b_0=\frac25,
\qquad e=-\frac{i\delta}{4\pi},
\qquad \delta_N=\frac{\beta}{N^2}.
\]

The complete multiplier is

\[
R_b(z)=
\frac{\theta(z-2b)\theta(z+b)^2}
{\theta(z+2b)\theta(z-b)^2}.
\tag{1}
\]

On a regular neighborhood, choose local logarithms with the Bethe equations written as $\log\mathcal A_i=0$. Their Jacobian is symmetric: $R_b(-z)=R_b(z)^{-1}$ makes $\partial_z\log R_b(z)$ even. Thus, after removing common translation, they are the gradient of a local holomorphic potential

\[
\mathcal W_b(u)=\sum_{i<j}V_b(u_i-u_j),
\qquad V_b'(z)=\log R_b(z).
\tag{2}
\]

Additive functions of $b$ and the locally constant logarithm choices do not affect the following tangent equations.

Write

\[
\mathcal W_b=\mathcal W_0+e\mathcal W_1+e^2\mathcal W_2+e^3\mathcal W_3+\cdots.
\tag{3}
\]

The existing boundary normal form proves $\nabla\mathcal W_0=\nabla\mathcal W_1=0$ at every regular point of the family $Q=A+B$, where $A\in V_r$, $B\in V_s$, $r\ne s$. The normal Hessian of $\mathcal W_0$ has rank $3K$.

Consequently its normal equations can be eliminated holomorphically near any such point. The eliminated normal coordinate is $O(e^2)$, and the resulting tangent potential obeys

\[
\mathcal W_{\mathrm{red}}(x,e)
=C_0+eC_1+e^2\mathcal W_2|_{\mathcal C}(x)
+e^3\mathcal W_3|_{\mathcal C}(x)+O(e^4).
\tag{4}
\]

In particular, the complete tangent Bethe equation starts as

\[
\boxed{0=e^2\,d(\mathcal W_2|_{\mathcal C})+O(e^3).}
\tag{5}
\]

Normal elimination cannot remove this leading tangent compatibility condition.

## Exact second-order potential

Let $\ell(z)=\theta'(z)/\theta(z)$ and $T_c(z)=\ell(z+c)-\ell(z-c)$. Differentiating the complete multiplier, rather than an asymptotic source, gives

\[
\frac12\partial_b^2V_b(z)
=\ell(z+b)-\ell(z-b)-2\ell(z+2b)+2\ell(z-2b).
\]

At $b=b_0$, integer periodicity therefore gives

\[
\mathcal W_2=\sum_{i<j}\bigl[2T_a(u_i-u_j)+T_{2a}(u_i-u_j)\bigr],
\qquad a=\frac15.
\tag{6}
\]

Put $d=s-r$, $z_0=e^{2\pi id/5}$, and

\[
\kappa_d=2\frac{1+z_0}{1-z_0}
+\frac{1+z_0^2}{1-z_0^2}.
\tag{7}
\]

All four possible $\kappa_d$ are nonzero. For example, $\kappa_d=i[2\cot(\pi d/5)+\cot(2\pi d/5)]$; the fifth-root polynomial also verifies nonvanishing directly.

At a zero of $Q=A+B$, the eigensection relations imply

\[
\frac{Q'(u+ka)}{Q(u+ka)}-
\frac{Q'(u-ka)}{Q(u-ka)}
=\frac{1+z_0^k}{1-z_0^k}\frac{Q'(u)}{A(u)},
\qquad k=1,2.
\tag{8}
\]

Summing over the zeros and removing the $j=i$ term proves the exact restriction

\[
\boxed{
\mathcal W_2|_{\mathcal C}
=\frac{\kappa_d}{2}\sum_{Q(u)=0}\frac{Q'(u)}{A(u)}
-\frac N2\bigl[2T_a(0)+T_{2a}(0)\bigr].}
\tag{9}
\]

Zeros are counted with multiplicity for the trace identity below. The physical regular locus has simple $Q$ zeros.

## Trace on the quotient divisor

Let $f=A/B$. It is elliptic and obeys

\[
f(u+a)=z_0^{-1}f(u).
\tag{10}
\]

The trace $T(y)=\sum_{f(u)=y}f'(u)$ is rational in $y$. It has no finite pole: even at a ramified value, it is the trace of a holomorphic function over the finite fiber. At infinity it grows at most quadratically. A pole of $f$ of order $m$ has $f'=O(y^{1+1/m})$, which suffices for this bound. Thus $T$ is a polynomial of degree at most two.

Equation (10) gives $T(z_0^{-1}y)=z_0^{-1}T(y)$. Since $z_0$ has order five, it follows that

\[
T(y)=c_f y,\qquad
\sum_{Q(u)=0}\frac{Q'(u)}{A(u)}=c_f.
\tag{11}
\]

The second identity uses $f=-1$ and $f'/f=Q'/A$ at those zeros. It also proves immediately that (9) is independent of multiplying $B$ by a nonzero constant.

For simple zeros $\beta$ of $B$, expand $f=R_\beta/(u-\beta)+c_\beta+\cdots$. The coefficient of $y$ in the trace at infinity is

\[
c_f=2\sum_{B(\beta)=0}\frac{c_\beta}{R_\beta}
=2\sum_{B(\beta)=0}
\left[\frac{A'(\beta)}{A(\beta)}
-\frac{B''(\beta)}{2B'(\beta)}\right].
\tag{12}
\]

Now use $w=5u$ and $\sigma=5\tau$. In a local choice of lifts,

\[
A(u)=a_0e^{2\pi iru}\prod_{h=1}^K\theta_0(5u-\alpha_h;\sigma),
\qquad \sum_h\alpha_h=-r\tau\pmod{\mathbb Z+\sigma\mathbb Z},
\]
\[
B(u)=b_0e^{2\pi isu}\prod_{l=1}^K\theta_0(5u-\beta_l;\sigma),
\qquad \sum_l\beta_l=-s\tau\pmod{\mathbb Z+\sigma\mathbb Z}.
\tag{13}
\]

Define the odd logarithmic derivative

\[
\phi_\sigma(w)=\frac{\theta_0'(w;\sigma)}{\theta_0(w;\sigma)}-\pi i.
\tag{14}
\]

Each quotient zero lifts to five original zeros. Since $\theta_0''(0)/\theta_0'(0)=2\pi i$ and $\ell_\sigma(w)+\ell_\sigma(-w)=2\pi i$, the internal $B$ terms in (12) sum exactly. The result is

\[
\boxed{c_f=50\sum_{h,l=1}^K\phi_\sigma(\beta_l-\alpha_h)
+20\pi i(r-s)K.}
\tag{15}
\]

The right side is holomorphic whenever the two divisors are disjoint, including when one of them has repeated points. Thus the identity extends from simple $A,B$ divisors to the entire regular family by continuation.

Combining (9) and (15), the leading tangent potential, modulo a constant, is

\[
\boxed{\mathcal W_2|_{\mathcal C}=25\kappa_d\,\mathcal H(A,B)+\text{constant},
\qquad
\mathcal H(A,B)=\sum_{h,l}\phi_\sigma(\beta_l-\alpha_h).}
\tag{16}
\]

The quasi-periods of $\phi_\sigma$ change $\mathcal H$ only by locally constant terms under a change of root lifts. Its differential on the fixed-Abel divisor space is well defined. It is the relative-translation derivative of the logarithm of the elliptic cross resultant, not the logarithm of that resultant itself.

## Tangent compatibility and exclusion

On the open set of simple quotient divisors, varying their roots with the two Abel sums fixed gives

\[
\sum_l\wp_\sigma(\beta_l-\alpha_h)=\lambda_A
\quad\text{for every }h,
\qquad
\sum_h\wp_\sigma(\beta_l-\alpha_h)=\lambda_B
\quad\text{for every }l.
\tag{17}
\]

Here the additive constant in $\phi_\sigma'=-\wp_\sigma+\text{constant}$ cancels in the row and column differences. Summing (17) shows $\lambda_A=\lambda_B$. These are the complete leading shape equations. The relative amplitude $b_0/a_0$ has no equation at this order.

For $K\ge2$, $\mathcal H$ is not constant. The fixed-Abel degree-$K$ divisors can be varied so that exactly one $\beta_l-\alpha_h$ approaches zero while all other cross differences remain nonzero. The corresponding term of (16) has a simple pole with nonzero residue. Thus its critical locus is a proper analytic subset of the regular shape space.

Equation (5) gives an actual local exclusion. Fix $N$ and a compact regular subset of a component on which $|d\mathcal H|$ is bounded below. After choosing finitely many normal charts, there is an $e_0>0$ and a neighborhood of that compact set containing no complete physical Bethe solution for $0<|e|<e_0$. In particular, any sequence of regulated roots converging to a regular point of the boundary component must converge into $\operatorname{Crit}\mathcal H$.

This is stronger than merely observing that the boundary determinant vanishes. It is still a fixed-rank statement. To apply it uniformly at $e_N=-i\beta/(4\pi N^2)$, one would need a normal chart radius valid at $e_N$ and bounds of the form

\[
\|G_{\mathrm{tan},N}-e^2d\mathcal W_{2,N}\|
\le C_N|e|^3,
\qquad
\inf|d\mathcal W_{2,N}|\ge g_N,
\qquad \frac{C_N}{N^2}=o(g_N).
\tag{18}
\]

No such uniform constants are established here. Near the cross resultant or repeated-$Q$ boundary, the required chart and derivative estimates can deteriorate.

## Complete rank-ten shape classification

For $K=2$, the leading shape equations can be solved completely, including the coincident quotient-divisor cases that are still allowed when $Q$ is regular.

Write

\[
\{\alpha_1,\alpha_2\}=\{a+x,a-x\},\qquad
\{\beta_1,\beta_2\}=\{b+y,b-y\},\qquad c=b-a.
\tag{19}
\]

The Abel conditions imply

\[
2c=-(s-r)\tau\quad\text{on }E_\sigma.
\tag{20}
\]

This is nonzero five-torsion. In particular $2c\ne0$.

First assume both quotient divisors are simple. Combining the two row and column differences in (17) gives

\[
\wp_\sigma(c+x-y)=\wp_\sigma(c-x+y),
\qquad
\wp_\sigma(c+x+y)=\wp_\sigma(c-x-y).
\tag{21}
\]

Equality of two Weierstrass values means that their arguments differ by sign on the elliptic curve. The negative-sign option in either equality would force $2c=0$, which is excluded. Hence

\[
2(x-y)=2(x+y)=0,
\qquad
\boxed{2x=2y=h\in E_\sigma[2]\setminus\{0\}.}
\tag{22}
\]

The two divisors are therefore cosets of the same order-two subgroup. Conversely every such pair satisfies (17).

No critical point has a double quotient divisor. If the $A$ divisor is double while $B$ is simple, the $B$ variation forces $\wp(c+y)=\wp(c-y)$ and hence $2y=0$, a contradiction. If both are double, use the genuine symmetric-divisor coordinates $u=x^2$, $v=y^2$ near those points. Then

\[
\mathcal H=4\phi_\sigma(c)+2(u+v)\phi_\sigma''(c)+O((|u|+|v|)^2).
\tag{23}
\]

But $\phi_\sigma''(c)=-\wp_\sigma'(c)\ne0$ because $2c\ne0$. Thus the spurious $h=0$ possibility in labeled-root coordinates is not critical in the actual section space.

For each of the three nonzero $h\in E_\sigma[2]$, a degree-two divisor $z+(z+h)$ with prescribed Abel sum has exactly two choices: $2z+h=\eta$ has four solutions, paired by $z\leftrightarrow z+h$. There are therefore

\[
\boxed{3\times2\times2=12}
\tag{24}
\]

critical divisor pairs for each fixed pair $\{r,s\}$. The cross divisors are automatically disjoint, since equality of two cosets would equate their distinct Abel sums.

Every one of these shape critical points is nondegenerate. Put $u=x-y$, $v=x+y$ and

\[
F_c(t)=\phi_\sigma(c+t)+\phi_\sigma(c-t).
\]

Then $\mathcal H=F_c(u)+F_c(v)$, and at the critical point $u,v\in E_\sigma[2]$,

\[
F_c''(t)=-2\wp_\sigma'(c+t)\ne0,
\]
\[
\boxed{\det\operatorname{Hess}_{x,y}\mathcal H
=16\wp_\sigma'(c+u)\wp_\sigma'(c+v)\ne0.}
\tag{25}
\]

Thus, near each of the twelve divisor pairs, the normal equations and the two shape equations can be solved holomorphically for small $e$, after dividing the latter equations by $e^2$. Only the relative-amplitude equation remains. Common quotient order-two coset geometry does not itself prove that $Q=A+B$ is invariant under a lifted order-two translation: its two sections may carry different lift characters. A literal cyclic lift or a complete amplitude continuation requires that extra analysis.

## Cubic amplitude flatness

The actual reduced tangent potential remains independent of the relative amplitude through order $e^3$. This statement includes normal elimination, but does not extend automatically to higher order.

Direct differentiation gives

\[
\mathcal W_3=\frac13\sum_{i<j}
\left[\ell'(u_{ij}+2a)+\ell'(u_{ij}-2a)
-4\ell'(u_{ij}+a)-4\ell'(u_{ij}-a)\right].
\tag{26}
\]

Write $Q=A+\lambda B$ and $f=A/B$. At its roots $f=-\lambda$. Every shifted logarithmic second derivative in (26) is a linear combination of

\[
(\log B)'',\qquad \frac{f''}{\lambda},\qquad
\frac{(f')^2}{\lambda^2},
\tag{27}
\]

with coefficients depending only on the fifth-root characters. Their fiber traces are polynomials in $f$ of degree at most $2,3,4$, respectively, when $B$ has simple zeros. Their covariance under (10) has weights $0,1,2$. The order-five symmetry therefore forces those traces to be, respectively, constant, linear, and quadratic in $f$. Dividing by the displayed powers of $\lambda$ makes all three independent of $\lambda$. The result extends to repeated quotient divisors by continuation.

Therefore $\mathcal W_3|_{\mathcal C}$ is amplitude independent. Equation (4) proves the same for the reduced potential through cubic order. At $K=1$, there are no shape variables at all, so a physical amplitude-locking term can first occur at order $e^4$ or later. At $K=2$, solving the nondegenerate shape equations does not change this conclusion: their displacement is $O(e)$, and their effect on the already critical quadratic potential starts at $e^4$.

This postponement is not a persistence theorem for an entire continuous component. The quartic reduced potential includes the normal Schur-complement correction, which has not been evaluated here. The cyclic symmetry $\lambda\mapsto z_0\lambda$ alone permits a nonconstant function of $\lambda^5$.

## Scope

The new output is the complete leading physical tangent Hamiltonian (16), its finite-rank exclusion consequence, the rank-ten classification and transverse regulator reduction (22)–(25), and cubic amplitude flatness. It does not evaluate the remaining amplitude equation, assign an original-cycle incidence, or bound the normal and tangent current uniformly as $N\to\infty$.

The physical regulator remains in the original chamber, but the analysis still uses $p=q$. A future completed component value on this slice would need a separate transfer retaining the spin-difference coordinate and all four original charge windows.

No numerical scan or independent review was performed. The only inherited inputs are the exact physical multiplier, the boundary family, and its established normal rank from the linked note; the tangent potential and quotient-divisor analysis are derived above.
