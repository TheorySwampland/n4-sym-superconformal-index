# Physical contour incidence at a three-string

The original SU index admits an exact anchored contour whose finite-shift kernel uses the reduced operators \(\chi_i\). Near a generic three-string, an undeformed first-coordinate annulus captures every nearby normal-direction pole or captures none. The complete cluster has zero second normal residue. This is a statement about the actual local annulus, rather than a choice of a Grothendieck residue grouping.

That local statement does not settle the globally transported contour. Moving the second coordinate from its original contour toward the string can move first-coordinate poles across the annulus edges. The resulting wall integrals are exact additional currents. They are specified below, including their incidence signs and their dependence on all nome colors. A simple two-variable example shows why the wall terms cannot be dropped. Consequently this note does not claim that the physical fusion contribution, or a single coherent clock block, vanishes.

## Exact anchored contour

Keep the conventions of [the coherent-trace note](one-nome-coherent-clock-trace-32.md):

\[
L=50,\qquad \Delta=17\omega+\frac23,\qquad
\mathcal Z(u)=\prod_{i<j}W(u_i-u_j),
\]

\[
\chi_i=(-1)^{N-1}\prod_{j\ne i}S(u_i-u_j),\qquad
\mathcal Z(u-L\omega e_i)=\chi_i(u)\mathcal Z(u).
\tag{1}
\]

The functions \(\chi_i\) are \(1,\omega\)-periodic in every coordinate, and \(\prod_{i=1}^N\chi_i=1\).

In the original SU integral, write \(u_N=-\sum_{i<N}u_i\), and set

\[
z_i=u_i-u_N=u_i+\sum_{j<N}u_j,\qquad i<N.
\tag{2}
\]

The integer matrix of this map is \(A=I+\boldsymbol1\boldsymbol1^{\mathsf T}\), with determinant \(N\). On the real torus it is a degree-\(N\) cover. Its Jacobian and covering multiplicity cancel, or equivalently its pushforward preserves normalized Haar measure. Since \(\mathcal Z\) depends only on differences,

\[
\boxed{
\mathcal I_N=\kappa_N\int_{\mathbb T^{N-1}}
f(z)\,d^{N-1}z,\qquad
f(z)=\mathcal Z(z_1,\ldots,z_{N-1},0).
}
\tag{3}
\]

This equality holds at every rank. It changes the integration coordinates of the complete index; it does not remove the rank-dependent SU color projection from a preselected canonical Bethe-root block.

For the anchored integral, shifting one free coordinate gives \(f(z-L\omega e_i)=\chi_i(z)f(z)\). Thus the exact projector construction gives

\[
\mathcal I_N=\kappa_N\int_{\mathcal C}
K(z),\qquad
K(z)=\frac{f(z)\,d^{N-1}z}{\prod_{i<N}(1-\chi_i(z))},
\]

\[
\mathcal C=\prod_{i<N}(C_i-E_iC_i),\qquad
E_iC_i=C_i-L\omega.
\tag{4}
\]

Each \(C_i\) is a positively oriented horizontal period-one loop. The product means the alternating sum over its \(2^{N-1}\) translated vertices. In a multiplicative coordinate, \(C_i-E_iC_i\) is the negative boundary of the intervening annulus. Equation (4) follows by expanding \(\prod_i(1-\chi_i)\) on the original contour and translating each term. The standard physical SU construction instead uses \(Q_i/Q_N\); its composite annulus and the isolated-root limitation are explicit in [Aharony et al., §2](https://arxiv.org/html/2402.03977v2). Equation (3) supplies the missing justification for using \(\chi_i\) directly here.

There is a precise auxiliary prescription when a denominator meets a vertex contour. Choose small distinct imaginary offsets for the original loops, and insert

\[
\prod_{i<N}\frac{1-t_i\chi_i}{1-t_i\chi_i}.
\]

For sufficiently small \(t_i\), all vertex integrals are regular and

\[
\mathcal I_N=\kappa_N\int_{\prod_i(C_i-t_iE_iC_i)}
\frac{f(z)\,d^{N-1}z}{\prod_i(1-t_i\chi_i(z))}.
\tag{5}
\]

The same translation proof establishes (5). The value is independent of \(t\); continue the complete expression to \(t_i=1\), keeping the crossing terms of its separate integrals. At intermediate \(t\), the weighted chain is not an ordinary annulus boundary, so an unweighted residue theorem cannot be applied to it.

The offsets can be chosen without crossing a pole of the original \(f\). Put \(h=\operatorname{Im}\omega>0\), and choose distinct \(\eta_i\) in an interval of length less than \(h/10\), with the anchor at height zero. Then all pairwise imaginary differences are much smaller than \(\operatorname{Im}\Delta=17h\). The original gamma poles stay away from this deformation, while \(\eta_i-\eta_j\notin h\mathbb Z\) avoids the single-pair theta divisors of the \(\chi_i\). This offset condition does not by itself assert that every Bethe denominator avoids every vertex; (5) handles that separate issue.

## Nine local directions

Consider three free coordinates, with the remaining variables fixed away from additional collision and Bethe divisors. In one nome lift write

\[
z_0=s,\quad
z_1=s+\Delta+(m_0-m_1)\omega+a,\quad
z_2=s+2\Delta+(m_0-m_2)\omega+c,
\tag{6}
\]

where \(m_r\in\{0,\ldots,49\}\). In the previous normal convention, \(b=c-a\). Nome periodicity makes the leading Bethe coefficients independent of \(m\). Write

\[
e_0=u,\qquad e_1=v,\qquad e_2=(uv)^{-1},
\]

and assume

\[
R(u,v)=(1+u+uv)^3-27u^2v\ne0.
\tag{7}
\]

The three denominator factors can be cleared to

\[
D_0=a^3+E_0c^3,\qquad
D_1=(c-a)^3-E_1a^3,\qquad
D_2=c^3+E_2(c-a)^3,
\tag{8}
\]

where the \(E_r(a,c)\) are analytic units with the displayed constant terms. These are the exact local functions, including their higher Taylor coefficients.

On the exceptional direction coordinate \(y=a/c\), the leading polynomial is

\[
D(y)=(y^3+u)\bigl[(1-y)^3-vy^3\bigr]
\bigl[1+(uv)^{-1}(1-y)^3\bigr].
\tag{9}
\]

For generic \(u,v\), its nine simple roots fall into three families:

\[
y_{0,k}=\zeta^k(-u)^{1/3},\qquad
y_{1,k}=\frac1{1+\zeta^kv^{1/3}},\qquad
y_{2,k}=1-\zeta^k(-uv)^{1/3},\qquad
k=0,1,2.
\tag{10}
\]

The cube-root choices only permute the labels. At an exceptional value where a direction lies at infinity, choose another first normal coordinate or retain the second projective chart. It is not permissible to discard that direction.

The physical first-coordinate poles are analytic branches

\[
a_\alpha(c)=c\,y_\alpha+O(c^2),\qquad \alpha=1,\ldots,9.
\tag{11}
\]

For a simple branch, its exact current is

\[
r_\alpha(c;s,w)\,dc
=\operatorname{Res}_{a=a_\alpha(c)}K.
\tag{12}
\]

It is the residue of the full kernel, not only its leading homogeneous approximation. Below, write its normal two-form as \(K_{\rm normal}=k(a,c)\,da\wedge dc\), suppressing the spectator and center differential factors.

All \(50^3\) internal colors are covered by (6). The [colored-fusion calculation](one-nome-colored-fusion-33.md) gives, after all three denominators are included, the leading normal numerators

| Color sector | Numerator in \((a,c)\) | Direction numerator after extracting \(c^6\) |
| --- | --- | --- |
| \(m_0\ge m_1\ge m_2\) | \(c^6\) | \(1\) |
| \(m_2>m_0\ge m_1\) | \((c-a)^3c^3\) | \((1-y)^3\) |
| \(m_1\ge m_2>m_0\) | \(a^3c^3\) | \(y^3\) |
| Remaining color order | Degree 9 | No exceptional normal residue |

There are respectively 22,100, 20,825, 20,825, and 61,250 colors. In the first three sectors,

\[
K_{\rm normal}=F_m(a,c;s,w)
\frac{c^6H_m(a/c)\,da\wedge dc}{D_0D_1D_2},
\tag{13}
\]

with \(F_m\) analytic. Its first normal jet produces the coefficient of \(dc/c\) in (12). The last sector has no negative radial power after the normal differential. Higher analytic corrections do not change that vanishing.

## Local annulus incidence

For an undeformed first-coordinate annulus, the incidence is concrete. A pole \(z_1=A_\alpha(c)\), where

\[
A_\alpha(c)=s+\Delta+(m_0-m_1)\omega+a_\alpha(c),
\]

lies inside precisely when

\[
\eta_1-Lh<\operatorname{Im}A_\alpha(c)<\eta_1.
\tag{14}
\]

Its coefficient in the negatively oriented annulus boundary \(C_1-E_1C_1\) is therefore

\[
n_\alpha(c)=-\mathbf1_{
\eta_1-Lh<\operatorname{Im}A_\alpha(c)<\eta_1}.
\tag{15}
\]

If the string center is on its original vertex loop, \(\operatorname{Im}s=\eta_0-Lh\sigma_0\), \(\sigma_0\in\{0,1\}\), the limiting inequality is

\[
\eta_1-Lh<\eta_0-Lh\sigma_0+
(17+m_0-m_1)h<\eta_1.
\tag{16}
\]

Distinct offsets modulo \(h\) make both inequalities strict whenever the fusion point is included. Thus, for all sufficiently small nonzero \(c\), (15) is the same for every \(\alpha\): the annulus captures the entire cluster or none of it. This conclusion holds separately for every color, with no coprimality assumption on \(N\).

There is an exact local cancellation attached to this incidence. Choose a fixed small circle \(|a|=\rho\) enclosing the complete cluster, and choose \(\delta>0\) so that the kernel is holomorphic in \(c\) for \(|c|<\delta\) on that circle. The generic condition needed here is that no polar component is contained in \(c=0\) away from \(a=0\). It follows directly from (8) at a generic three-string; it also follows from cancellation of the single-pair chiral poles by the full Bethe denominator. Additional collision strata are excluded.

Then

\[
\sum_{\alpha=1}^9r_\alpha(c)
=\frac1{2\pi i}\int_{|a|=\rho}k(a,c)\,da
\tag{17}
\]

is holomorphic in \(c\) near zero. In particular,

\[
\boxed{\operatorname{Res}_{c=0}
\sum_{\alpha=1}^9r_\alpha(c)\,dc=0.}
\tag{18}
\]

Equation (18) includes every normal jet and is stronger than checking just a homogeneous rational function. In the simple-direction chart it identifies the local physical incidence with the complete direction cycle from batch 33. It does not identify a contour transported from a distant region with this local annulus.

For a string containing the anchored particle, there are only two free string denominators. A free-anchor chiral pole can remain a vertical polar component because the anchor's Bethe denominator is absent. The same fixed-circle argument applies to the complete cluster only after checking that such a component is absent; this is a separate hypothesis in that case. The resulting whole-cluster residue must not be confused with the nonzero Grothendieck residue obtained by selecting one denominator grouping.

## Exact wall current

The obstruction to using (18) globally has an explicit form. The pole-crossing walls in the second-coordinate plane are

\[
\mathcal W_{\alpha,+}:
\operatorname{Im}A_\alpha(c)=\eta_1,
\qquad
\mathcal W_{\alpha,-}:
\operatorname{Im}A_\alpha(c)=\eta_1-Lh.
\tag{19}
\]

Their local tangent equations follow by substituting (11). The integer incidence (15) jumps by \(\pm1\) when a wall is crossed transversely. Coincident walls or multiple poles are handled by a small generic deformation and the sum of their currents.

Normalize the first contour integral by

\[
\mathcal F(c)=\frac1{2\pi i}\int_{\Gamma_a(c)}k(a,c)\,da.
\]

If a pole crosses \(\Gamma_a\), the exact jump is

\[
\boxed{\mathcal F_+(c)-\mathcal F_-(c)
=\varepsilon_\alpha r_\alpha(c),\qquad
\varepsilon_\alpha\in\{+1,-1\}.}
\tag{20}
\]

The sign is the change of the oriented winding number, including the minus sign in (15). This is the ordinary one-variable residue theorem, applied before doing the second integral. It automatically retains the full nome-carry coefficient in \(F_m\); replacing that coefficient by its value on a reduced Bethe root would change the wall current.

For clarity, let a region \(\mathcal D\) in the second plane be partitioned into chambers by the walls. Orient each wall so that its \(+\) chamber lies to its left. Applying the one-variable residue theorem in each chamber gives

\[
\frac1{2\pi i}\int_{\partial\mathcal D}\mathcal F(c)\,dc
=\sum_{\text{chamber poles}}\operatorname{Res}\mathcal F
-\frac1{2\pi i}\sum_{\mathcal W}
\int_{\mathcal W}\bigl(\mathcal F_+-\mathcal F_-\bigr)\,dc.
\tag{21}
\]

The last term is the missing boundary current when one replaces a transported contour by a local whole-cluster contour. Substituting (20) gives an explicit sum of integrals of (12), with the incidence fixed by (14). Endpoints on other collision, Bethe, or discriminant strata must be retained; they are not zero by definition.

This prescription also describes the continuation of (5). Near the final value \(t_i=1\), the direction families are deformed by replacing \(u\) with \(t_0u\) in the first factor of (9), \(v\) with \(t_1v\) in the second, and \((uv)^{-1}\) with \(t_2(uv)^{-1}\) in the third. Continue the actual branches and winding numbers, rather than choosing independent small tori around selected denominator factors at the endpoint.

The [center-current calculation](one-nome-fusion-center-current-34.md) supplies the complementary normal residue of the simultaneous center-translation anomaly and its all-color coefficients. In particular, a transported direction subset can both change its labeling by monodromy and acquire an additional center current. Equation (21) explains where such a subset can arise in the physical contour construction.

## Why the local zero is insufficient

Consider the elementary two-form

\[
\Omega=\frac{da\wedge dc}{a(a-c)}.
\tag{22}
\]

On the product torus \(|a|=R_a\), \(|c|=R_c\), with the usual positive orientations,

\[
\frac1{(2\pi i)^2}\int\Omega
=\begin{cases}
0,&R_a>R_c,\\
-1,&R_a<R_c.
\end{cases}
\tag{23}
\]

In the first case the first contour encloses both \(a=0\) and \(a=c\), and their residues \(-1/c\) and \(+1/c\) cancel. In the second case only \(a=0\) lies inside. The two product tori cannot be deformed into one another without crossing the pole wall \(|c|=R_a\). The Grothendieck residue grouped by \((a,a-c)\) is \(-1\), agreeing with the second cycle, but it does not equal the first.

This example has precisely the logical feature relevant to (18): all poles collapse to one point, the complete local first-coordinate sum is holomorphic, and a transported subset still has a nonzero second residue. Distinct contour offsets avoid putting the limiting fusion point exactly on an edge; they do not remove intermediate pole crossings.

An ordered small-level prescription \(|1-\chi_i|=\epsilon_i\) also does not supply the missing incidence. At \(R\ne0\), no projective direction has all three leading \(q_i=1\). On the compact projective direction sphere, the three equations therefore have a strictly positive simultaneous gap, with poles treated in their reciprocal charts. Sufficiently small simultaneous level sets avoid the exceptional fiber. Replacing the physical chain by those level sets requires precisely the additional deformation currents; the ordering alone does not prove that they vanish.

## Scope of the result

The anchored physical contour, its all-color local incidence, and the wall current (20)–(21) are exact. The local whole-cluster cancellation is valid at a generic three-string and persists under meromorphic continuation in spectator parameters wherever the local calculation remains isolated. It does not allow an arbitrary exchange with a singular spectator residue, a continuous component, or a colliding wall endpoint.

For a selected canonical coherent block, the finite SU charge projection remains the one in [batch 32](one-nome-coherent-clock-trace-32.md), including the \(\gcd(N,50)\) restriction. Equation (3) concerns the complete integral and does not identify its alternative reduced-root decomposition term by term with that block.

The remaining task is global and concrete: transport the physical cycle while evaluating the wall integrals and their endpoints, or prove that their sum cancels after the center, spectator, color, and charge sums. Neither the complete local direction sum nor an isolated denominator grouping supplies that result. No signed large-rank pressure for the complete clock block follows from this note.
