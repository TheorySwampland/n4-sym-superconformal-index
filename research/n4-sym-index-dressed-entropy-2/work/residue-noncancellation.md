# Physical Bethe group and continuous-family completion

Date: 2026-10-28. Status: exact full-source residue and Bethe-family deductions, awaiting independent review. The entry and current report were reread for this batch. No new finite-density coefficient lower bound is established.

Two concrete physical groups replace the earlier conditional detector discussion. A complete rank-three collision group has an explicitly nonzero sum on an open cone of auxiliary twists, yet its local twist-removal limit is not path independent. An exact multiplication identity lifts the underlying continuous Bethe family to every rank divisible by three, including the legal benchmark regulator. Its complete numerator and cyclic Jacobian blocks can be written explicitly. The original global incidence and the completed component weight remain unevaluated.

## Complete local residue sum

Use the balanced physical benchmark family

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{2\pi i/5-\delta},\qquad
v=pe^{4\pi i/5+\delta/2},
\qquad tv^2=p^2,\quad 0<\delta<\beta.
\tag{1}
\]

Let $\Gamma(z)=\Gamma_e(z;p,p)$ and $\theta(z)=\theta(z;p)$. Retain the exact unordered-pair kernel and its elliptic multiplier

\[
W(z)=
\frac{\Gamma(tz)\Gamma(t/z)\Gamma(vz)^2\Gamma(v/z)^2}
{\Gamma(z)\Gamma(1/z)},
\]
\[
\mathcal R(z)=
-z\frac{\theta(tz)\theta(vz)^2}
{\theta(t/z)\theta(v/z)^2},
\qquad
W(pz)=\mathcal R(z)W(z).
\tag{2}
\]

All physical modes are present. Set $a=p/v$, so $t=a^2$, and use the actual rank-three quotient point

\[
z_0=1,\qquad z_1=te^u,\qquad z_2=ae^w.
\tag{3}
\]

The companion [complete group calculation](residue-group.md) derives the exact full-kernel form

\[
\Psi_{\kappa_1,\kappa_2}
=\frac{p_0(u,w)(u-w)^2}
{f_1(u,w;\kappa_1)f_2(u,w;\kappa_2)}
\frac{du\,dw}{(2\pi i)^2},
\tag{4}
\]
\[
f_1=u-\kappa_1a_0(u,w)(u-w)^2,\qquad
f_2=(u-w)^2-\kappa_2b_0(u,w)w^2,
\tag{5}
\]

where $a_0,b_0,p_0$ are analytic units with

\[
a_0(0,0)=c\ne0,\qquad b_0(0,0)=1,\qquad
p_0(0,0)=p_*\ne0.
\]

Their normalization and phase are fixed by the full elliptic functions:

\[
c=
\left(\lim_{u\to0}u\mathcal R(te^u)\right)
\left(\lim_{w\to0}\frac{\mathcal R(ae^w)}{w^2}\right),
\]
\[
p_*=
\left(\lim_{u\to0}uW(te^u)\right)W(a)^2.
\tag{6}
\]

These are actual nonzero physical limits, not freely chosen local parameters.

Write $\varepsilon_i=1-\kappa_i$ and
$\lambda=\varepsilon_2/\varepsilon_1$. On an open cone
$|\lambda|<\lambda_0$, the complete nearby zero group consists of the multiplicity-two base point, whose residue is zero, and one moving simple Bethe point. The group is defined by its entire isolating boundary before the roots are separated. Its exact sum is

\[
\boxed{
\mathscr R(\kappa_1,\kappa_2)
=\frac{\mathcal A(\kappa_1,\lambda)}{1-\kappa_1},
\qquad
\mathcal A(\kappa_1,0)=\frac{p_*}{2c},
}
\tag{7}
\]

with $\mathcal A$ analytic and nonzero on fixed sufficiently small parameter neighborhoods. In particular, including every neighboring root does not cancel this pole.

Along $\kappa_1=\kappa_2\ne1$, a sufficiently small fixed neighborhood contains only the zero-residue base point; the moving root has left that neighborhood. Its local sum is therefore zero. The full derivation, including exact elimination of $f_1$, the root multiplicities, and the fixed group boundary, is in the companion note. This is a physical application of local residue assembly and does not invoke the earlier abstract charge-stencil theorem.

## Untwisted normal and tangential residue

At $\kappa_1=\kappa_2=1$, the full elliptic multiplier has the exact continuous branch through (3), as proved in the pinned Bethe-current note. Since $\partial_uf_1(0,0)=1$, the first equation is a smooth local defining function. The second equation vanishes identically on its zero set. Analytic division gives

\[
f_2=f_1\,\ell(u,w).
\tag{8}
\]

The quadratic parts of (5) imply

\[
f_1=u+O((|u|+|w|)^2),\qquad
\ell=u-2w+O((|u|+|w|)^2).
\tag{9}
\]

Thus $(h,\ell)=(f_1,\ell)$ are local holomorphic coordinates: their Jacobian at the origin is $-2$.

In these coordinates the full untwisted form is

\[
\Psi_{1,1}
=\frac{\mathcal P(h,\ell)}{h^2\ell}
\frac{dh\,d\ell}{(2\pi i)^2},
\tag{10}
\]

where the analytic numerator includes the coordinate Jacobian and has order at least two at the origin. That order follows from the exact factor $(u-w)^2$ in (4) and is unchanged by the invertible coordinate map.

Consequently its normal-then-tangential residue is exactly zero:

\[
\boxed{
\operatorname{Res}_{\ell=0}
\operatorname{Res}_{h=0}\Psi_{1,1}
=[h^1\ell^0]\mathcal P(h,\ell)=0.
}
\tag{11}
\]

The same zero holds with either orientation. Equivalently, the normal residue on the continuous curve is regular at this base point.

Equations (7) and (11) are compatible because the full continuous branch crosses every sufficiently small isolating neighborhood when the twist reaches one. A local isolated-root group is not a flat continuation of the entire branch current. The limit along an open cone, the diagonal local limit, and the untwisted normal residue cannot be interchanged.

For the original rank-three gauge cycle, the exact completion is

\[
\begin{aligned}
\mathcal I_3=\frac{\mathcal I_1^2}{3!}\bigl[
&\kappa_1\kappa_2J_{\{1,2\}}
+\kappa_1(1-\kappa_2)J_{\{1\}}\\
&+(1-\kappa_1)\kappa_2J_{\{2\}}
+(1-\kappa_1)(1-\kappa_2)J_\varnothing
\bigr].
\end{aligned}
\tag{12}
\]

Here each $J_S$ retains the assigned annular boundary in the coordinates of $S$ and the original gauge circle in the remaining coordinates. This is the pinned finite current identity, not an isolated-residue approximation. If the local group (7) occurs with nonzero incidence in a chosen transport of $J_{\{1,2\}}$, its singularity must be canceled or redistributed by the other transported groups and currents in (12). Neither (7) nor (11) assigns that global incidence.

The general continuous-component prescription in [Cabo-Bizet–Li, section 2.4](https://arxiv.org/html/2411.12018v2#S2.SS4) likewise requires component data beyond a simple-root Jacobian. The present local calculation uses the exact physical germ and shows explicitly why the complete local collision sum does not by itself close the original contour.

## Multiplication of the complete physical multiplier

The continuous family is not restricted to rank three. For this construction allow three distinct electric fugacities $t_1,t_2,t_3$, still with

\[
t_1t_2t_3=p^2,\qquad |p|,|t_a|<1.
\tag{13}
\]

Define

\[
W_{p,\mathbf t}(z)
=\frac{\prod_{a=1}^3\Gamma_e(t_a z;p,p)
\Gamma_e(t_a/z;p,p)}
{\Gamma_e(z;p,p)\Gamma_e(1/z;p,p)},
\]
\[
\mathcal R_{p,\mathbf t}(z)
=-z\prod_{a=1}^3
\frac{\theta_p(t_a z)}{\theta_p(t_a/z)}.
\tag{14}
\]

Let $\omega=e^{2\pi i/m}$. The infinite products give the exact multiplication identities

\[
\prod_{j=0}^{m-1}\theta_p(z\omega^j)
=\theta_{p^m}(z^m),
\qquad
\prod_{j=0}^{m-1}\Gamma_e(z\omega^j;p,p)
=\Gamma_e(z^m;p^m,p^m).
\tag{15}
\]

For example, each denominator factor uses
$\prod_j(1-z\omega^j p^{r+s})=1-z^mp^{m(r+s)}$; the numerator works identically. Normal convergence in the initial product domain, followed by meromorphic continuation, proves the full identities.

Since $\prod_j\omega^j=(-1)^{m-1}$, the scalar signs combine to give

\[
\boxed{
\prod_{j=0}^{m-1}\mathcal R_{p,\mathbf t}(z\omega^j)
=
\mathcal R_{p^m,\mathbf t^m}(z^m),
}
\tag{16}
\]
\[
\boxed{
\prod_{j=0}^{m-1}W_{p,\mathbf t}(z\omega^j)
=
W_{p^m,\mathbf t^m}(z^m).
}
\tag{17}
\]

The notation $\mathbf t^m$ raises each of the three physical electric fugacities to the $m$th power. Their balance remains $(t_1t_2t_3)^m=(p^m)^2$. Thus (16)–(17) preserve the complete source rather than selecting Fourier modes by hand.

## A regulated continuous family at rank \(3m\)

For three reduced gauge points $Z_0,Z_1,Z_2$, choose local $m$th roots $z_a^m=Z_a$ and form the $3m$ original points

\[
z_{a,j}=z_a\omega^j,\qquad
a=0,1,2,\quad 0\le j<m.
\tag{18}
\]

For each point, the interaction within its own orbit is exactly one. Indeed,

\[
\prod_{\substack{k=0\\k\ne j}}^{m-1}
\mathcal R_{p,\mathbf t}(\omega^{j-k})
=
\frac{\mathcal R_{p^m,\mathbf t^m}(1)}
{\mathcal R_{p,\mathbf t}(1)}
=\frac{-1}{-1}=1.
\tag{19}
\]

For another orbit, (16) gives the complete reduced interaction. Therefore the original quotient Bethe multipliers obey

\[
\boxed{
A_{a,j}
=
\prod_{b\ne a}
\mathcal R_{p^m,\mathbf t^m}(Z_a/Z_b),
}
\tag{20}
\]

independently of $j$. Every reduced rank-three solution at parameters $(p^m,\mathbf t^m)$ is consequently an exact rank-$3m$ solution at the original physical parameters. A common gauge rescaling enforces determinant one without changing any multiplier.

For completeness, the reduced continuous solutions can be constructed directly. On the elliptic curve

\[
E_m=\mathbb C^*/(p^m)^{\mathbb Z},
\]

the nondegenerate map $\mathcal R_{p^m,\mathbf t^m}$ has degree three, with pole divisor
$[t_1^m]+[t_2^m]+[t_3^m]$. Their product is the identity of $E_m$ by (13). Hence the three points $A,B,C$ in any generic fiber satisfy

\[
ABC=1\quad\text{in }E_m.
\tag{21}
\]

This is the divisor group-law identity already used in the pinned rank-three construction. Choose representatives with $ABC=1$ and put

\[
(Z_0,Z_1,Z_2)=(1,AB,A).
\]

Ellipticity and $\mathcal R(z^{-1})=\mathcal R(z)^{-1}$ then give

\[
A_1=\mathcal R(AB)\mathcal R(B)
=\mathcal R(C)^{-1}\mathcal R(B)=1,
\]
\[
A_2=\mathcal R(A)\mathcal R(B^{-1})=1.
\tag{22}
\]

Varying the generic fiber produces a complex curve. Fibers containing a flavor divisor or the identity can be omitted; away from those finitely many values, the lifted gauge points are distinct and the full physical numerator is finite and nonzero.

In particular, at the actual benchmark family (1) with

\[
N=3m,\qquad \delta=\beta/N^2,
\tag{23}
\]

the effective parameters still have the form
$t_{\mathrm{eff}}=a_{\mathrm{eff}}^2$,
$v_{\mathrm{eff}}=p_{\mathrm{eff}}/a_{\mathrm{eff}}$.
The small positive radial regulator separates their elliptic zero and pole classes. Thus the degree-three map and its lifted continuous curve exist at every such rank, inside the original legal physical fugacity chamber. This is not merely a continuous branch of the unregulated fifth-root limit.

It follows that an all-rank residue formula cannot replace the full physical solution set by isolated noncoincident roots at sufficiently large $N$. At least the entire subsequence $3\mid N$ retains continuous solutions with nonzero generic numerator. The statement does not determine whether all or part of this family has nonzero incidence in a particular completed index current.

## Exact numerator on the lifted family

The full pair product on (18) also simplifies. Define the intra-orbit factor

\[
C_m=\prod_{0\le j<k<m}
W_{p,\mathbf t}(\omega^{j-k}).
\tag{24}
\]

Each cross-orbit difference appears $m$ times, so (17) gives the exact formula

\[
\boxed{
\mathcal W_{3m}(\{z_{a,j}\})
=
C_m^3
\left[
\prod_{0\le a<b<3}
W_{p^m,\mathbf t^m}(Z_a/Z_b)
\right]^m.
}
\tag{25}
\]

The constant $C_m$ is nonzero and has an explicit phase-fixed expression. Write

\[
\mathcal I_1(p,\mathbf t)
=\exp\left[\sum_{k\ge1}\frac{f_k(p,\mathbf t)}k\right].
\]

The Vandermonde product of the $m$th roots of unity is $m^m$. Their power sums vanish unless $m\mid k$. Expanding the exact regular pair source on this unit circle therefore gives

\[
\boxed{
C_m
=m^m
\left[
\frac{\mathcal I_1(p^m,\mathbf t^m)}
{\mathcal I_1(p,\mathbf t)}
\right]^m.
}
\tag{26}
\]

The formula follows from an absolutely convergent regular-source sum and has no square-root or orientation ambiguity. In particular, the full original SU Cartan prefactor restricted to the family is

\[
\mathcal I_1(p,\mathbf t)^{3m-1}
\mathcal W_{3m}
=
\frac{m^{3m}}{\mathcal I_1(p,\mathbf t)}
\left[
\mathcal I_1(p^m,\mathbf t^m)^3
\prod_{a<b}W_{p^m,\mathbf t^m}(Z_a/Z_b)
\right]^m.
\tag{27}
\]

The Weyl factor $(3m)!^{-1}$ remains separate. Equations (25)–(27) are numerator identities, not residue formulae: normal Jacobians and the assigned component current have not been divided out.

At the regulated family (23), the intra-orbit factor has only subquadratic logarithmic size. The exact scalar split gives

\[
\mathcal I_1(p^m,t^m,v^m,v^m)
=
\frac{1+O(e^{-c m})}{1-t^m},
\tag{28}
\]

with $c>0$ fixed. If $5\nmid m$, the denominator stays separated from zero. If $5\mid m$, then
$1-t^m=1-e^{-\beta/(9m)}\asymp m^{-1}$.
Also the original $\mathcal I_1$ stays bounded above and away from zero near its nontrivial scalar root. Hence

\[
\log|C_m|=O(m\log m)=o(N^2).
\tag{29}
\]

On a compact reduced gauge set separated from zero, infinity, and the effective physical divisors, the effective pair product in (25) is bounded as $m\to\infty$. Its limit is the corresponding scalar rational kernel. Such compact parts therefore have no numerator growth at the $N^2$ scale. This does not bound their residue weight: a small normal determinant or a singular reduced-gauge boundary can still change that scale.

## Exact cyclic Jacobian block

There is a concrete remaining normal problem rather than an unspecified large matrix. Put

\[
K(z)=z\partial_z\log\mathcal R_{p,\mathbf t}(z),
\qquad
\widehat K_{ac}^{(r)}
=\sum_{\ell=0}^{m-1}
K(z_a/z_c\,\omega^\ell)\omega^{-r\ell},
\quad 0\le r<m.
\tag{30}
\]

Fourier transformation in the orbit coordinate decomposes the full logarithmic Bethe Jacobian into $m$ matrices of size three:

\[
(L_r)_{aa}
=\sum_{c=0}^2\widehat K_{ac}^{(0)}-\widehat K_{aa}^{(r)},
\]
\[
(L_r)_{ac}=-\widehat K_{ac}^{(r)},\qquad a\ne c.
\tag{31}
\]

The self term $K(1)$ cancels in the diagonal formula, so (31) is the exact derivative of the product over distinct gauge points. Equation (16) implies

\[
L_0=m\,L_{\mathrm{eff}},
\tag{32}
\]

where $L_{\mathrm{eff}}$ is the reduced rank-three logarithmic Jacobian. It has the common-translation null vector and, on the continuous curve, the physical tangential null vector. Further zero eigenvalues in the blocks $L_r$ must be retained. No unproved invertibility or subquadratic bound on their product is assumed here.

Computing the completed component weight requires the normal blocks, the residual one-dimensional current, and the original contour incidence. The numerator identities alone do not replace any of them.

## Consequence for the lower-bound target

The complete local group (7) is a genuine noncancellation result for specified physical residues. Its divergence and the exact zero in (11) show that the original global completion cannot be inferred by removing the twist inside a small cluster. The cyclic lift (20) places continuous components at arbitrarily large regulated ranks, and (25)–(32) reduce their full numerator and normal spectrum to explicit data.

No complete same-action global sum with a positive $N^2$ lower rate, no original-cycle intersection coefficient for the lifted component, and no localized four-charge norm lower anchor have been obtained. The entire discussion takes place on $p=q$; even a future complete canonical evaluation on this slice would still require the independent spin-difference extraction of the original problem. The charge stencil has therefore not been applied to an incomplete residue family.

The next substantive target is the completed component current, including every endpoint and cap, together with the spectrum (31). This is separate from the microscopic scalar-contact assembly assigned to the contour-flow route.

## Source

The old full kernel, twisted completion, continuous rank-three branch, and physical local divisor are read from [finite-beta-bethe-current-closure.md](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md) at the input-pinned commit fa83ee2. The exact local group is proved in [residue-group.md](residue-group.md). Equations (8)–(11) and (15)–(32) are deductions in this note from those physical formulas and the stated infinite products. The primary generalized-Bethe source was consulted only to align the continuous-component scope; it is not used as an all-rank completeness theorem. No numerical calculation, independent review, old-source modification, report edit, or commit was performed.
