# Base current and central inverse pool

Date: 2026-10-20. The base current \((b+\rho)^k/k!\) has an exact two-layer reduction for every auxiliary rank \(k\), with \(\rho\) kept whole. Its difference from a post-wall common circle is a finite sum of positive primitive captures, central inverse captures, and a remaining common-circle block. After the positive captures, the actual central inverse capacity is \(j\le m\), where \(m\) is the number of positive captures. Saturation \(j=m\) evaluates the full source at all surviving central nodes without taking source derivatives.

The theorem below assumes that the fixed scalar seed consists of the original roots. Additional previously captured seed slots can add poles to the central pool or to the radial sweep; their full pool must be included before using an extension. This note gives exact incidence and capacity, not a norm for the general remaining-circle current. It narrows the base operator left by [residual shape flow](double-scalar-residual-shape-flow.md), without replacing its shell leaves by seed-only residues.

## Current and radial guard

Let \(V=(v_1,\ldots,v_r)\), with \(|v_i|=1\), be the original marked roots. Put

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\qquad
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z},
\qquad
d\mu(z)=\frac{dz}{2\pi iz}.
\tag{1}
$$

Thus \(Q(z)=Q(z^{-1})\), and the inverse scalar residue is \(-R_s\). Assume

$$
|t|=|u|=e^\delta,\qquad
0<\epsilon<\frac{\delta}{2},\qquad
b=C_{-\delta/2},\quad
p=C_{\delta-\epsilon},\quad
B=C_{\delta+\epsilon},
\tag{2}
$$

where \(C_h\) is the positively oriented circle \(|z|=e^h\). The phases of \(t,u\) may vary; in particular, the construction does not impose a phase width proportional to \(\delta\).

Let \(\rho\) be the complete positive primitive consisting of the positive loops about all nodes \(t v_i,u v_i\). The positive nodes and their loops are initially generic and separated. Collisions are interpreted by the inherited grouped contour continuation. No anchor summand of \(\rho\) is selected before forming the current.

Write

$$
\beta=b+\rho,\qquad
K_k(U)=\prod_{a<c}Q(u_a/u_c),
\qquad
\Omega_k(U;V)=
K_k(U)\prod_{a,i}Q(u_a/v_i)\,
F(V;U)\,d\mu(U).
\tag{3}
$$

The source \(F\) is symmetric in all \(k\) auxiliary slots and holomorphic on the contour deformations used below. It may be Banach-valued and may retain the complete physical regular source, signed-core output, and external face parameters. The original-root kernel, old marked prefactors, and raw original Fourier factor can remain outside (3). They are not changed by an auxiliary deformation.

For \(m\) positive slots \(X=(x_1,\ldots,x_m)\) on \(\rho^m\), let \(I_X\) be the complete positive contour around the inverse-provider nodes

$$
\{x_a/t,x_a/u:1\le a\le m\}.
\tag{4}
$$

Its orientation is positive. The negative signs in its residues are the actual inverse residues \(-R_s\), not an orientation convention.

The moving pool (4) has a useful fixed realization. Choose

$$
0<h<\frac14\min(\epsilon,\delta),
\qquad
\Gamma_0=C_h-C_{-h},
\tag{5}
$$

and take the positive primitive loops to have logarithmic radial thickness less than \(\min(h/4,(\delta-2\epsilon)/8)\). For fixed \(X\) on these loops, \(I_X\) can be represented by \(\Gamma_0\) in every central slot. Indeed:

* All nodes (4) lie between \(C_{-h}\) and \(C_h\).
* Original-root poles lie at radial levels \(\pm\delta\).
* The inverse images of a remaining \(p\)-slot have radial level \(-\epsilon\), outside the central annulus.
* Ratios of two central boundary points have radial logarithm of absolute value at most \(2h<\delta\), so no central-to-central scalar wall is crossed.

Every mutual factor stays in the integrand. The realization (5) does not authorize enlarging \(\Gamma_0\) past the inverse images of the remaining \(p\)-slots.

## Exact two-layer reduction

Define

$$
\mathcal B_k[F]=\frac1{k!}\langle\beta^k,\Omega_k\rangle,
\qquad
\mathcal J_{k,B}[F]=\frac1{k!}\langle B^k,\Omega_k\rangle.
\tag{6}
$$

Then, for every \(k\ge0\),

$$
\boxed{
\mathcal B_k[F]-\mathcal J_{k,B}[F]
=
\sum_{\substack{m,j\ge1,\ l\ge0\\m+j+l=k}}
\frac{(-1)^j}{m!\,j!\,l!}
\left\langle
\rho_X^m\,I_X(Y)^j\,p_Z^l,\,
\Omega_k(X,Y,Z;V)
\right\rangle.
}
\tag{7}
$$

The dependence of \(I_X\) on \(X\) is part of this nested current. Formula (5) permits a fixed-contour realization, but (7) never means a product of separately evaluated activities. All \(X\)-\(Y\), \(X\)-\(Z\), \(Y\)-\(Z\), and within-block interactions are present.

To prove (7), first use

$$
\frac1{k!}\langle(p+\rho)^k,\Omega_k\rangle
=\frac1{k!}\langle B^k,\Omega_k\rangle.
\tag{8}
$$

The sweep from \(p\) to \(B\) crosses exactly the original-root positive nodes represented by \(\rho\). All radial differences among \(p\), \(B\), and the positive primitive loops are strictly less than \(\delta\), because \(2\epsilon<\delta\). Consequently no scalar pole supplied by another free or positive slot enters this sweep.

Next fix \(m\) positive slots. Move the remaining common \(b\)-circle simultaneously to a circle just below radial level zero. The only intervening provider wall is (4). Cross it in a common slab of width less than \(h\), where no free-to-free scalar pole occurs. The exact local residue replacement is the incoming circle equal to the outgoing circle minus \(I_X\). Once some central slots have been captured, their forward images lie above \(p\), and their inverse images lie below \(b\), by (5). The remaining common circle can therefore move to \(p\). For \(n=k-m\), this gives

$$
\frac1{n!}\langle b^n,\Omega\rangle
=
\sum_{j=0}^n
\frac{(-1)^j}{j!(n-j)!}
\langle I_X^j p^{n-j},\Omega\rangle.
\tag{9}
$$

This argument uses a simultaneous common-circle motion around the crossing. A long sequential deformation of one free variable at a time would encounter additional free-pair tubes, so it is not a valid reason to omit them. The local common-slab argument accounts for their completed product incidence.

Expand \((b+\rho)^k\) and \((p+\rho)^k\), apply (9), and use (8). The \(j=0\) terms cancel; when \(m=0\), there is no inverse-provider pool. This proves (7), including its factorials and the sign \((-1)^j\).

## Actual central capacity

The complete nested period in a summand of (7) vanishes when

$$
\boxed{m>2r\quad\hbox{or}\quad j>m.}
\tag{10}
$$

The proof takes the positive residues first, using the fixed realization (5). For a central boundary point \(y\in C_{\pm h}\), the possible positive-variable pole \(x=s y\) has radial level \(\delta\pm h\); it lies outside the tiny primitive loops centered at radial level \(\delta\). The remaining \(p\)-slots do not put poles inside those loops either. Thus the positive residue operation encounters only the original positive nodes.

At generic parameters, the double zero of \(Q(x_a/x_b)\) kills a repeated positive node. Positive captures are therefore indexed by subsets

$$
E_i\subseteq\{t,u\},\qquad
E=\{(i,s):s\in E_i\},\qquad
|E|=m,\qquad
x_{i,s}=s v_i.
\tag{11}
$$

In particular, \(m\le2r\). After this residue operation, the central one-variable factor is

$$
W_E(y)=
\prod_{i=1}^rQ(y/v_i)
\prod_{(i,s)\in E}Q\bigl(y/(s v_i)\bigr).
\tag{12}
$$

At \(y=v_i\), the captured positive slots supply \(|E_i|\le2\) inverse poles. The original factor \(Q(y/v_i)\) supplies a double zero. Hence the complete density has no pole at this same-color return.

Every captured positive slot leaves at most one central pole, namely its wrong-color return

$$
w_{i,s}=\frac{s}{o(s)}v_i,
\qquad
o(t)=u,\quad o(u)=t.
\tag{13}
$$

There are exactly \(m\) candidate nodes counted with multiplicity. Other factors can cancel them, but cannot increase their total pole degree. For generic roots and colors they are distinct simple nodes. The central pair factor has a double zero at repeated choices, so a \(j\)-fold central residue requires \(j\) distinct nodes from this \(m\)-node pool. This proves \(j\le m\).

The argument first holds away from collisions. Both sides are complete finite contour periods, so the vanishing extends meromorphically through provider and color collisions with the prescribed grouped continuation. It is not a rule that arbitrary colliding poles can be treated separately as simple nodes.

This cancellation uses the actual original-root double zero in (12). Omitting that factor would give only the weaker provider count \(j\le2m\). It also uses the absence of additional fixed seed poles in the central annulus; the root-only seed assumption in the statement is substantive.

## Saturated source evaluation

Let \(X_E\) and \(W_E^{\mathrm{node}}\) denote the alphabets (11) and (13). Define the positive residue coefficient

$$
A_E=
\left(\prod_{(i,s)\in E}R_s\right)
\prod_{a<c}Q(x_a/x_c)
\prod_{(i,s)\in E}\prod_{h\ne i}Q(sv_i/v_h),
\tag{14}
$$

and, at a generic wrong-color node \(w_a=x_a/o_a\), define

$$
r_E(w_a)
=-R_{o_a}
\prod_{i=1}^rQ(w_a/v_i)
\prod_{b\ne a}Q(w_a/x_b).
\tag{15}
$$

Products in these formulas are canceled as rational expressions before evaluation. The saturated coefficient is

$$
C_E=A_E
\left(\prod_{a=1}^m r_E(w_a)\right)
\prod_{a<c}Q(w_a/w_c).
\tag{16}
$$

For \(j=m\), the complete normalized positive and central operation is

$$
\boxed{
\begin{aligned}
&\frac1{m!m!l!}
\left\langle
\rho_X^m I_X(Y)^m p_Z^l,\Omega_{2m+l}
\right\rangle\\
&\qquad=
\sum_{|E|=m}
\frac{C_E}{l!}
\int_{p^l}
K_l(Z)
\prod_{z\in Z}\prod_{a\in V\cup X_E\cup W_E^{\mathrm{node}}}
Q(z/a)\,
F(V;X_E,W_E^{\mathrm{node}},Z)\,d\mu(Z).
\end{aligned}
}
\tag{17}
$$

Each positive subset occurs once, and saturation selects all its central nodes once. The two factorials cancel the ordered assignments, with no additional multiplicity. The corresponding contribution to (7) has the further factor \((-1)^m\).

Equation (17) keeps the full inherited source evaluated on its physical auxiliary slots. The returning slots remain auxiliaries; they never become additional original roots or enter the original Fourier trace. No source derivative appears in the generic saturated operation. At a collision, the right side means its grouped continuation, rather than separate limits of singular inter-root factors.

The local saturated coefficients can also be displayed without residue notation. Put

$$
P_f=R_tR_uQ(t/u)
=-\frac{(t-1)^2(u-1)^2(tu^2-1)(t^2u-1)}
{(t-u^2)(t^2-u)(tu-1)^2}.
\tag{18}
$$

A root with one positive child has local coefficient \(-P_f\) and alphabet
\(\{v,s v,(s/o(s))v\}\). A root with both positive children has alphabet
\(\{v,tv,uv,(t/u)v,(u/t)v\}\) and local coefficient

$$
\begin{aligned}
C_f
&=(R_tR_u)^2Q(t/u)^3Q((t/u)^2)Q(t/u^2)Q(u/t^2)\\
&=
\frac{(t-1)^4(u-1)^4(tu^2-1)^2(t^2u-1)^2
(t^2+t+1)(u^2+u+1)}
{(t-u^2)(t^2-u)(t^2-u^3)(t^3-u^2)(tu-1)^4}.
\end{aligned}
\tag{19}
$$

The apparent \(t-u\) denominators cancel in both local coefficients. They are regular near \(t=u=\omega\), where \(\omega^3=1\), \(\omega\ne1\). After restoring the original-root kernel, all interactions between different displayed root alphabets are the complete pair product \(Q\). No original-root kernel is divided out to obtain a source bound.

## Two-slot check and remaining issue

For one original root and \(k=2\), the sole term in (7) has \(m=j=1\). Equations (15)–(18) give the exact identity

$$
\boxed{
\mathcal B_2[F]-\mathcal J_{2,B}[F]
=
P_f\left[
F\bigl(v;(u/t)v,uv\bigr)
+
F\bigl(v;(t/u)v,tv\bigr)
\right].
}
\tag{20}
$$

The source symmetry permits either ordering of the two auxiliary arguments. In particular, for \(F=1\), the normalized difference is \(2P_f\), which is generically nonzero. Direct full-kernel trapezoidal integration at \(2048\) points in each common-circle variable, with \(\delta=0.15\), \(\arg t=2\pi/3+0.04\), and \(\arg u=2\pi/3-0.03\), checked the unnormalized identity for the four sources \(1\), \(q_1+q_2\), \(q_1q_2\), and \(q_1^2+q_2^2+3q_1q_2\), with absolute errors below \(6\times10^{-13}\). This is a sign and normalization check of the general reduction.

For arbitrary \(k\), equation (7) with (10) is the new base reduction. A term with \(l=0\) has no remaining \(p\)-slot supplying hidden inverse poles to a broadened central contour. This distinguishes a terminal positive-central period from a general \(l>0\) term. The corresponding norm is developed in [terminal inverse signed bound](double-scalar-terminal-inverse-signed-bound.md). For \(l>0\), the inverse images of the remaining \(p\)-slots lie at radial level \(-\epsilon\); a broad central contour would meet them. They must be retained in any further deformation. The capacity and saturated source evaluation do not by themselves bound those unsaturated, nonterminal periods.

Original-root paths, raw Fourier factors, old marked-prefactor faces, and source boundary parameters remain external to the exact auxiliary identities. If a phase subdivision is used, its full face completion must realize the closed auxiliary currents above. Nothing here closes a relative original-root arc or proves a whole-Fourier-line estimate.
