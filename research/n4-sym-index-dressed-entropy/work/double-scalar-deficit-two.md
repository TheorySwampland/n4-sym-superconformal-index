# Double scalar deficit two

Date: 2026-10-18. At fixed deficit two, the full common-center grouping cancels the pole of a size-three fork against the two-double sector. The cancellation holds for an arbitrary symmetric holomorphic source, including its first derivative in the colliding center. Generic moving-pole identities establish joint holomorphy before the equal-scalar limit. The resulting estimate is a fixed-dimensional local analytic estimate; it does not yet control the signed integral of a large singleton core. The new calculation awaits independent review.

The exact common-center expansion and its exterior domain are from [double-scalar-common-circle.md](double-scalar-common-circle.md), equations (5)–(7). Its coefficient is essential here. The earlier [primitive-interface calculation](double-scalar-primitive-interface.md) concerns a size-three primitive alone and remains correct; the cancellation below uses another cluster-size sector at the same total deficit.

## Common-center coefficient

Use

$$
W(x)=\frac{(1-x)(1-tu x)}{(1-tx)(1-ux)},
\qquad
P(x)=W(x)W(x^{-1}),
\qquad
c=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

For a Young diagram $\lambda$, let $A_\lambda=c^{|\lambda|}C_\lambda$ be the activity in double-scalar-common-circle.md, and let $\chi_\lambda$ be its content alphabet. Thus $\chi_{(2)}=(1,t)$, $\chi_{(1,1)}=(1,u)$ and $\chi_{(2,1)}=(1,t,u)$. All rational products are canceled algebraically before taking a collision limit.

Write $k=N-2$. In the exact common-center formula, the fixed-deficit integrand is

$$
\begin{aligned}
\mathcal G_{N,N-2}(v;F)
={}&c^{k-1}\sum_{i=1}^k\sum_{\lambda\vdash3}
A_\lambda\,\mathcal K_{\lambda\text{ at }i}(v)
F(V_{\lambda\text{ at }i}(v))\\
&+c^{k-2}\sum_{1\le i<j\le k}
\sum_{\alpha,\gamma\vdash2}
A_\alpha A_\gamma\,\mathcal K_{\alpha\text{ at }i,\gamma\text{ at }j}(v)
F(V_{\alpha\text{ at }i,\gamma\text{ at }j}(v)).
\end{aligned}
\tag{2}
$$

The second line is absent when $k=1$. The associated term in the continued functional is

$$
\frac1{k!}\oint_{\mathbb T^k}
\mathcal G_{N,N-2}(v;F)\prod_{i=1}^k\frac{dv_i}{2\pi i v_i}.
\tag{3}
$$

The sum in (2) is inside the integral. After using center symmetry, the first sector has coefficient $1/(k-1)!$ and the second has coefficient $1/[2(k-2)!]$, with a representative location or pair of locations. This does not assign these two coefficients to an individual local collision: the ordered-center integrand (2), with its common overall $1/k!$, determines that cancellation.

The cited common-center theorem first proves (3) in a sufficient asymmetric exterior cone. Equations below are local identities of its meromorphic grouped integrand. They extend that integrand across a specified equal-scalar collision; by themselves they do not assert a global ordinary-torus formula at every equal-scalar parameter.

## Four-variable operator

The nontrivial local calculation has two centers, normalized to $1,z$, and four member variables. Put

$$
\begin{aligned}
A_t&=-\frac{(1-tu)(1-t^2u)}
{(1-t^2)(t-u)(1-u)},\\
A_u&=\frac{(1-tu)(1-tu^2)}
{(1-u^2)(t-u)(1-t)},\\
A_f&=\frac{(1-tu)(1-t^2u)(1-tu^2)}
{(1-t)(1-u)(t^2-u)(u^2-t)}.
\end{aligned}
\tag{4}
$$

Here $A_t,A_u$ are the two size-two activities and $A_f=A_{(2,1)}$. The row activity and its transpose are

$$
A_{(3)}
=\frac{(1-tu)(1-t^2u)(1-t^3u)}
{(1-t^3)(1-u)(t^2-u)(t-u)},
\qquad
A_{(1,1,1)}(t,u)=A_{(3)}(u,t).
\tag{5}
$$

For $\lambda\vdash3$ and $a,b\in\{t,u\}$, define

$$
K_\lambda(z)=\prod_{\chi\in\chi_\lambda}P(\chi/z),
\qquad
Q_{ab}(z)=P(1/z)P(a/z)P(1/(bz))P(a/(bz)).
\tag{6}
$$

For a symmetric holomorphic function $F(X_1,X_2,X_3,X_4)$, allowing joint holomorphic dependence on $t,u$, set

$$
\begin{aligned}
\mathscr L_4[F](t,u,z)
={}&c\sum_{\lambda\vdash3}A_\lambda
\left[
K_\lambda(z)F(\chi_\lambda,z)
+K_\lambda(1/z)F(1,z\chi_\lambda)
\right]\\
&+\sum_{a,b\in\{t,u\}}
A_aA_b Q_{ab}(z)F(1,a,z,bz).
\end{aligned}
\tag{7}
$$

For $N=4$, this is precisely $\mathcal G_{4,2}(1,z;F)$ before the overall coefficient $1/2$. Common-scale invariance is unnecessary for the local statement: for a first center $v$, replace $F(X)$ by $F(vX)$.

Fix a scalar value satisfying

$$
s\ne0,\qquad (1-s)(1-s^2)(1-s^3)\ne0.
\tag{8}
$$

The source is assumed holomorphic on neighborhoods of every alphabet occurring in (7) near $(t,u,z)=(s,s,1)$. In particular, the row terms also require a neighborhood of the alphabet $\{1,1,s,s^2\}$, in addition to $\{1,1,s,s\}$.

## Moving-pole cancellation

Write $P_f(z)=P(1/z)P(t/z)P(u/z)$. At generic $t,u$, direct cancellation of the rational products gives

$$
\left.\frac{Q_{uu}(z)}{P_f(z)}\right|_{z=t/u}
=
\frac{(t-u)^2(1+u)^2(t^2u-1)}
{(t-u^2)(t^2-u)(tu^2-1)}
=-\frac{cA_f}{A_u^2}.
\tag{9}
$$

Both kernels have at most a simple pole on this divisor. Consequently

$$
\operatorname*{Res}_{z=t/u}
\left[cA_fP_f(z)+A_u^2Q_{uu}(z)\right]=0.
\tag{10}
$$

The two source alphabets agree on the same divisor:

$$
\{1,t,u,t/u\}
=\{1,u,z,uz\}\big|_{z=t/u}.
\tag{11}
$$

Thus (10) remains true with their respective evaluations of any symmetric holomorphic $F$ inserted. The difference of those source evaluations is divisible by $uz-t$, so no derivative of the source leaves a residual pole.

Similarly, inversion and exchange of $t,u$ give

$$
\operatorname*{Res}_{z=t/u}
\left[cA_fP_f(1/z)+A_t^2Q_{tt}(z)\right]=0.
\tag{12}
$$

Here the coincident alphabets are

$$
\{1,z,tz,uz\}\big|_{z=t/u}
=\{1,t,z,tz\}\big|_{z=t/u}.
\tag{13}
$$

Exchanging $t,u$ removes the corresponding poles at $z=u/t$. These identities include every near-diagonal moving pole of (7).

For completeness, after canceling elementary factors, the other possible local parameter denominator is $t-u$, of order at most two. Away from the moving center divisors, the row and column terms have the divided-difference form

$$
\frac{B(t,u;z)-B(u,t;z)}{t-u},
\tag{14}
$$

with $B$ holomorphic. The size-two sum is the holomorphic primitive operator
$A_t H(1,t)+A_u H(1,u)$ applied in each of two disjoint variable pairs. Therefore its tensor application, the four terms in the second line of (7), is also holomorphic across $t=u$ wherever the interpair insertion is holomorphic. The fork activity is regular there by (8).

One common local denominator for (7), after discarding factors nonzero near $(s,s,1)$, is

$$
(t-u)^2(uz-t)(tz-u).
\tag{15}
$$

Equations (10), (12), their transposes, and (14) remove every irreducible divisorial factor of (15) at its generic point. Holomorphic divisibility then removes their intersections. Hence

$$
\boxed{\mathscr L_4[F]\text{ is jointly holomorphic near }(s,s,1).}
\tag{16}
$$

This is a statement about a finite meromorphic expression, so it does not require an exchange of a singular limit with a center integral.

## Diagonal Laurent coefficient

The full principal part at $t=u=s$ displays why the cancellation also needs the source derivative. Put

$$
\begin{gathered}
h=z-1,\qquad H_s=\frac{(1+s+s^2)^4}{s^4},\\
f_{31}(z)=F(1,s,s,z),\qquad
f_{13}(z)=F(1,z,sz,sz),\qquad
f_{22}(z)=F(1,s,z,sz),\\
f_0=F(1,1,s,s).
\end{gathered}
\tag{17}
$$

The scalar parameters are held fixed in these derivatives. Symmetry gives

$$
f_{31}(1)=f_{13}(1)=f_{22}(1)=f_0,
\qquad
f_{31}'(1)+f_{13}'(1)=2f_{22}'(1).
\tag{18}
$$

For example, in the ordered alphabet $(1,s,1,s)$,
$f_{22}'(1)=\partial_3F+s\partial_4F$.

The fork kernel and its leading coefficient are

$$
P_f(s,s;z)
=\frac{(z-s)^2(z-s^3)^2(s^2z-1)}
{s^2(z-s^2)^3(z-1)^2}
=\frac{b_s}{h^2}+\frac{\ell_s}{h}+O(1),
\qquad
b_s=-\frac{(1-s^3)^2}{s^2(1+s)^2}.
\tag{19}
$$

Inverting $z$ gives
$P_f(1/z)=b_s h^{-2}+(2b_s-\ell_s)h^{-1}+O(1)$.
Since $c(s,s)A_f(s,s)b_s=-H_s$, the two fork placements, denoted by $T$, have

$$
\operatorname{PP}_{z=1}T
=-2H_s\left[
\frac{f_0}{h^2}
+\frac{f_0+f_{22}'(1)}h
\right].
\tag{20}
$$

The row kernel is

$$
K_{(3)}(z)
=\frac{(z-t^2)(z-1)(z-t^3u)(tu z-1)}
{(uz-t^2)(z-t^3)(z-u)(tz-1)}.
\tag{21}
$$

Its denominator is nonzero at $(s,s,1)$, and its factor $z-1$ persists in the row–column divided difference. Thus the row and column contribution is holomorphic in $z$ here.

Let $D$ denote the diagonal continuation of the four size-two orientations. Algebraic cancellation, modulo a holomorphic function of $z$, gives

$$
D(z)\equiv
\frac{2B_s^2}{s^2}\,
\frac{zQ_0(z)f_{22}(z)}{h^2},
\qquad
B_s=-(1+s+s^2),
\qquad
Q_0(z)=\frac{(z-s^3)(s^3z-1)}
{s^2(z-s)(sz-1)}.
\tag{22}
$$

Indeed,
$Q_0(1)=(1+s+s^2)^2/s^2$ and $Q_0'(1)=0$.
It follows that

$$
\operatorname{PP}_{z=1}D
=+2H_s\left[
\frac{f_0}{h^2}
+\frac{f_0+f_{22}'(1)}h
\right].
\tag{23}
$$

Both negative Laurent coefficients in (20) and (23) cancel. In particular, a vacuum calculation alone would have missed the coefficient multiplying $f_{22}'(1)$.

## Embedding in arbitrary rank

Take a pair of center labels $i,j$ in (2). First suppose all other centers avoid the shifted scalar divisors involving this pair. Freeze their member alphabet as $V_{\rm rest}$. The factors that depend on the four local members can be absorbed into

$$
F_{\rm eff}(X_1,\ldots,X_4)
=F(X_1,\ldots,X_4,V_{\rm rest})
\prod_{a=1}^4\prod_{y\in V_{\rm rest}}P(X_a/y).
\tag{24}
$$

It is symmetric and holomorphic in the four local variables on this neighborhood. The interaction internal to $V_{\rm rest}$ is a common multiplicative factor.

For the sectors with one triple at $i$ or $j$, or one double at each, all remaining centers are singleton. Factoring out $c^{k-2}$ from (2) leaves exactly (7), with $F_{\rm eff}$ in place of $F$. The residue cancellation therefore holds with all spectator interactions and the full physical source retained.

The other possible singular local interface at deficit two is a double and a singleton with a second double elsewhere. It reduces to the size-two exchange identity. Define

$$
K_t^{(2)}(z)=P(1/z)P(t/z)
=\frac{(z-t)(z-1)(z-t^2u)(tu z-1)}
{(uz-t)(z-t^2)(z-u)(tz-1)}.
\tag{25}
$$

The normalized residue at $z=t/u$ is

$$
\begin{aligned}
\left.
(1-(t/u)/z)\,A_tK_t^{(2)}(z)
\right|_{z=t/u}
&=\frac{(1-t^2u)(1-tu^2)}
{(t-u^2)(t^2-u)},\\
\left.
(1-(t/u)/z)\,A_uK_u^{(2)}(1/z)
\right|_{z=t/u}
&=-\frac{(1-t^2u)(1-tu^2)}
{(t-u^2)(t^2-u)}.
\end{aligned}
\tag{26}
$$

Their member alphabets coincide:
$\{1,t,z\}=\{1,z,uz\}$ at $z=t/u$.
The second double and its interactions belong to the common symmetric spectator insertion. Thus they preserve this residue cancellation. The transpose removes $z=u/t$.

Every center divisor near a common-center collision at $t=u=s$ is a pair divisor. The preceding two local patterns remove its generic principal part in the full fixed-deficit sum. Parameter poles at $t=u$ are likewise removed at generic centers by the finite same-size shape sums. Once every divisorial pole is removed, intersections of three or more centers cannot carry a residual pole of the meromorphic expression. Therefore the full fixed-deficit-two integrand is jointly holomorphic near such collisions, away from other genuine shifted scalar divisors and under (8).

This last extension is algebraic holomorphy. It does not give a uniform norm by multiplying separate four-variable estimates at overlapping collisions.

## Local norm and remaining estimate

Choose a sufficiently small fixed neighborhood of $(s,s,1)$ on which every denominator other than (15) stays nonzero, and choose source neighborhoods containing all the member alphabets used in (7), with an open margin. Multiply (7) by (15). The result is a holomorphic linear combination of finitely many evaluations of $F$, with uniformly bounded coefficients.

The proved divisibility allows four successive analytic divisions, counting the repeated factor $t-u$ twice. On nested neighborhoods with margin $\rho$, standard Cauchy division estimates consequently give

$$
\boxed{
\|\mathscr L_4[F]\|_{\rm inner}
\le C_s\,\rho^{-4}\,\|F\|_{\rm outer}.
}
\tag{27}
$$

The neighborhoods can be chosen in fixed dimension, and $C_s$ is independent of an ambient rank $N$. More explicitly, each divisor in (15) has a nonzero local gradient, so after a bounded coordinate change one divides by a coordinate and uses a first-derivative Cauchy estimate. The source evaluations remain inside the chosen outer neighborhoods. This also explains the upper bound of four on the total derivative order needed for a local analytic-functional representation.

The constant depends on the separation from the scalar exceptions in (8) and from other shifted poles. In particular, (27) is not uniform as $s^3\to1$ without a further scalar-root analysis.

For the embedding (24), the norm on the right includes the interaction with every spectator. Its available margin can shrink when a third center approaches a relevant shifted divisor. Grouping the overlapping interfaces restores holomorphy, as proved above, but does not by itself preserve the estimate (27) with a rank-independent right-hand side.

The open analytic task is therefore a quantitative estimate of the entire fixed-deficit grouping against the signed large-core functional, or an equivalent finite-border representation that preserves the large core before taking norms. No bound of that kind, and no sharp signed central-pressure theorem, follows merely from the local pole cancellation.

## Packed-cycle distinction

The older ordered inward expansion in [double-scalar-grouping.md](double-scalar-grouping.md) attaches different cycles to different ordered size lists. At deficit two, its individual coefficients are

$$
w_j^{(3)}=\frac{(N-j)(N-j-1)}{N!},
\qquad
w_{ij}^{(22)}=\frac{(N-i)(N-j-1)}{N!},
\quad i<j.
\tag{28}
$$

For adjacent centers $j,j+1$, put $A=N-j-1$. The coefficients of the local size patterns $(3,1),(1,3),(2,2)$ are proportional to
$A(A+1),A(A-1),A^2-1$.
If these coefficients were incorrectly assigned to one common cycle, the coefficient of $f_0/(z-1)^2$ would be $-2H_s/N!$, rather than zero.

There is no contradiction: those original terms lie on distinct packed cycles. The common-center wall formula includes the contour-crossing contribution and produces the equal coefficients in (7). Its exact coefficient, rather than a pointwise transplantation of the packed expansion, is what makes (20)–(23) an admissible cancellation.
