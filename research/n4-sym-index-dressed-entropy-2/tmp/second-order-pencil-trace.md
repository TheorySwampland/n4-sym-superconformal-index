# Vanishing of the complete second-order pencil trace

Date: 2026-10-28. Fifteenth analytic batch. Status: a new second-order tangential identity for the actual first-order theta unfolding, awaiting independent review. The exploration entry and fifteenth coordination were read in full. No numerical scan or unchanged certificate was rerun.

The complete second-order tangential obstruction vanishes on every translated critical pencil. The proof uses the full original pair product and keeps every contact triple. At a contact, an integer-weighted product of the actual Bethe rows cancels the contact divisor of an explicit auxiliary product. The actual first-order row equations then remove the possible pole of its logarithmic first variation. This argument also retains coincident-root multiplicities by local symmetric root coordinates.

The resulting meromorphic variation is constant on the complete projective pencil. Its constant is evaluated at the standard endpoint below. Compatible cyclic normalization gives the same constant on every edge, so this scalar obstruction has no remaining period around the translated cycle. This proves neither a globally matched second-order normal correction nor an all-orders physical smoothing; additional normal kernels and the full transported current remain separate.

## Actual family and scope

Use the notation of [the first-order theta unfolding](nearby-theta-unfolding.md). Thus

\[
z=u/\omega,\qquad \beta=\alpha/\omega,\qquad
q_j(z)=e^{j\kappa z}\theta_1(z+j\eta;\sigma),
\]
\[
C_\eta=\frac{\theta_1(\eta;\sigma)}{\theta_1'(0;\sigma)},
\qquad d=\operatorname{ord}\chi,
\qquad \lambda=2\pi i\omega\Lambda_\chi.
\tag{1}
\]

Fix a regular critical flavour \(\beta_c\), with \(\lambda(\beta_c)=0\) and \(\theta_1(\beta_c;\sigma)\theta_1(2\beta_c;\sigma)\ne0\). Assume that the order of \(\beta_c\) on \(E_\sigma\) exceeds four or is infinite. This is the precise hypothesis used for the complete contact classification. No low-order flavour case is included silently.

The cyclically normalized sections \(\widehat q_j\) and convergent family from that note give, on one open edge,

\[
\mathcal Q(a,t)=\widehat q_0+a\widehat q_1
+t\bigl(a^{-1}\widehat q_{-1}+a^2\widehat q_2\bigr)
+O(t^3).
\tag{2}
\]

Write the actual flavour path as

\[
\beta(t)=\beta_c+s t+b t^2+O(t^3),
\qquad
s=-\frac{\Gamma_{\rm cyc}}{\lambda_\beta'(\beta_c)}.
\tag{3}
\]

The first-order construction assumes \(\lambda_\beta'(\beta_c)\ne0\); more generally the argument below needs only an actual first-order path for which every first-order row vanishes. The second coefficient \(b\) is arbitrary here.

Track all \(N\) roots of (2), including every copy from \(\ker\chi\). On a simple regular fiber put

\[
z_i(a,t)=z_i(a)+tX_i(a)+t^2Y_i(a)+\cdots,
\]
\[
G_i(a,t)=\log A_i\bigl(z(a,t);\beta(t)\bigr)
=t^2R_i^{(2)}(a)+O(t^3).
\tag{4}
\]

Local logarithms are chosen to vanish on the critical pencil. Their derivatives do not depend on the integer logarithmic choices. The equality \(G_i^{(1)}=0\) in (4) is the full original-row identity proved by the first-order construction. It is not a selected projection or an equation only for a subset of roots.

The quantity evaluated here is

\[
\boxed{\Theta_2(a)=
\sum_{i=1}^N z_i'(a)R_i^{(2)}(a)\,da.}
\tag{5}
\]

The Abel class fixes the SU sum. Both the tangent and the first variation have zero common component after choosing the local SU lift. Using the original \(u\) coordinate only multiplies (5) by the fixed nonzero factor \(\omega\).

## Full pair product

Write \(\vartheta(x)=\theta_1(x;\tau)\) for the original-torus theta function, and define

\[
f_\alpha(x)=
\frac{\vartheta(x+2\alpha)\vartheta(x-2\alpha)}
{\vartheta(x+\alpha)\vartheta(x-\alpha)},
\]
\[
\boxed{\mathcal P(u;\alpha)=
\prod_{1\le i<j\le N}f_\alpha(u_i-u_j).}
\tag{6}
\]

The function \(f_\alpha\) is even and elliptic in \(x\). Consequently \(\mathcal P\) is invariant under permutations, common translation, and every original-period carry of every root. It is a genuine meromorphic function of the complete unordered root divisor. In particular, no logarithmic source carry is suppressed in regarding it as a function on the pencil.

The actual pair multiplier is

\[
R_\alpha(x)=
\frac{\vartheta(x+2\alpha)\vartheta(x-\alpha)^2}
{\vartheta(x-2\alpha)\vartheta(x+\alpha)^2},
\qquad A_i=\prod_{j\ne i}R_\alpha(u_i-u_j).
\tag{7}
\]

The multiplicative-theta exponential factors cancel in (7). Its self-factor is the same \(R_\alpha(0)=-1\) as in the full theta-pencil theorem; it is excluded exactly once in the displayed product.

At fixed \(z=u/\omega\), differentiation gives the exact identity

\[
\boxed{\partial_{z_i}\bigl(2\log\mathcal P\bigr)
=\partial_\beta G_i.}
\tag{8}
\]

For example, both sides have the pair contribution

\[
2\omega\bigl[
E_1(u_{ij}+2\alpha)+E_1(u_{ij}-2\alpha)
-E_1(u_{ij}+\alpha)-E_1(u_{ij}-\alpha)
\bigr].
\]

Define the complete meromorphic variation

\[
\boxed{W(a)=
\left.\partial_t
\log\mathcal P\bigl(u(a,t);\alpha(t)\bigr)\right|_{t=0}.}
\tag{9}
\]

It is initially evaluated on simple regular fibers. Since the root divisor depends holomorphically on the section coefficients, the first-order section in (2) is meromorphic in \(a\), and (6) is symmetric, (9) has a single-valued meromorphic continuation to the projective \(a\)-line. We now retain and remove each possible principal part.

## Complete contact cancellation

The critical-divisor calculation in [the first-order trace note](nearby-pencil-trace.md) proves

\[
\operatorname{div}_0 w_{\beta_c}=[p]+[p+\beta_c],
\qquad
\operatorname{div}_0 w_{2\beta_c}=2[p].
\tag{10}
\]

Thus every physical flavour-contact component of a pencil fiber is a triple

\[
u_p,\qquad u_m=u_p+\alpha_c,\qquad
u_q=u_p+2\alpha_c,
\tag{11}
\]

with original-period representatives chosen locally. Translation by \(H/\ker\chi\) gives all contact target values, and lifting back to the original torus includes every \(\ker\chi\) copy. These are disjoint triple components because \(\beta_c\) has no order at most four. Repeated roots at the displayed positions are retained as groups with their full multiplicities.

At a given contact target, assign the integer labels

\[
k_p=0,\qquad k_m=1,\qquad k_q=2
\tag{12}
\]

on each such component, with the same label on every root in a coincident-root group. Give any remaining noncontact root label zero. The exact local product

\[
\boxed{\mathcal U=
\left(\prod_i A_i^{k_i}\right)\mathcal P^2}
\tag{13}
\]

is holomorphic and nonzero near that contact configuration.

To verify this without a pole-order estimate, take one oriented pair with separation near \(n\alpha\). Its contribution to \(\prod_iA_i^{k_i}\) is \(R_\alpha(x)^{k_i-k_j}\). For the first-neighbor contact, \(n=k_i-k_j=1\),

\[
R_\alpha(x)f_\alpha(x)^2
=\frac{\vartheta(x+2\alpha)^3\vartheta(x-2\alpha)}
{\vartheta(x+\alpha)^4}.
\tag{14}
\]

The potentially vanishing factor \(\vartheta(x-\alpha)\) cancels exactly. For the second-neighbor contact, \(n=k_i-k_j=2\),

\[
R_\alpha(x)^2f_\alpha(x)^2
=\frac{\vartheta(x+2\alpha)^4\vartheta(x-\alpha)^2}
{\vartheta(x+\alpha)^6}.
\tag{15}
\]

Here \(\vartheta(x-2\alpha)\) cancels exactly. All remaining factors in (14)–(15) are nonzero under the stated order assumption. Reversing the orientation gives the same cancellation because \(R_\alpha(-x)=R_\alpha(x)^{-1}\) and \(f_\alpha(-x)=f_\alpha(x)\). Every other pair is a local unit.

The product (13) is symmetric within each local root group. Therefore it is holomorphic and nonzero in the local symmetric root coefficients, even if individual roots have Puiseux expansions or coincide. Its logarithmic first derivative is holomorphic through the contact target. On the punctured regular locus, the actual first-order equations give

\[
\left.\partial_t\log\mathcal U\right|_0
=\sum_i k_iG_i^{(1)}+2W(a)=2W(a).
\tag{16}
\]

Thus (16) removes the entire contact principal part of \(W\), including the possible double target pole associated with the tangency of the first and third roots. No division by a possibly vanishing root derivative or by a normal Bethe determinant is used.

The integer weights in (12) are an exact local pole calculation. They are not an assignment of the original integration current or a modification of the physical numerator.

## Branch and endpoint

At a multiple-root fiber with no flavour contact, every factor in (6) is a holomorphic nonzero function of the local symmetric root coefficients. A coincident pair itself has \(u_i-u_j=0\), where (6) is regular by the standard flavour regularity. Thus the apparent poles of individual root velocities cancel in the complete derivative (9). At a multiple-root fiber that is also a contact, the symmetric-unit argument (13)–(16) applies instead.

The only remaining possible poles arise from the meromorphic first-order section at \(a=0,\infty\). Near \(a=0\), introduce independent local section coefficients

\[
\widehat q_0+a\widehat q_1+b_-\widehat q_{-1}
+b_2\widehat q_2.
\]

The roots are simple and regular at the standard divisor. In this chart the potentially singular contribution to (9) is

\[
a^{-1}\partial_{b_-}\log\mathcal P\big|_{b_-=b_2=0}.
\tag{17}
\]

Every original standard row equals one for all nearby regular flavours. Hence \(\partial_\beta G_i=0\) at \(a=0\). Equation (8) makes \(\partial_{b_-}\log\mathcal P=0\) there. Its holomorphic dependence on \(a\) shows that (17) is removable. The other section term and the flavour derivative are already holomorphic.

The reflected endpoint \(a=\infty\) has the same property, either in its adjacent standard chart or by the exact reflection of the first-order section. Pair reflection leaves (6) invariant. This retains both ends of the entire projective pencil.

We have exhausted all possible poles. Consequently

\[
\boxed{W(a)=W_0\quad\text{on the complete }\mathbb P^1.}
\tag{18}
\]

This constant-value statement is stronger than cancellation of one residue or a finite Taylor coefficient.

## Exact endpoint value

Let \(\mathcal P_H(\beta)\) denote (6) evaluated at the original standard divisor. It is holomorphic and nonzero near \(\beta_c\). In the cyclic section normalization, the two neighboring section-to-root tangent scales \(r_+,r_-\) obey

\[
r_+r_-=-e^{\kappa\eta}C_\eta^2.
\tag{19}
\]

Near \(a=0\), each standard-root label satisfies

\[
z_h(a)=z_h(0)+r_+a\chi(h)+O(a^2),
\]
\[
X_h(a)=r_-a^{-1}\chi(h)^{-1}+O(1),
\qquad
\partial_\beta G_h
=\lambda_\beta'(\beta_c)r_+a\chi(h)+O(a^2).
\tag{20}
\]

Equation (8) therefore evaluates the constant exactly:

\[
\boxed{
W_0=
s\,\partial_\beta\log\mathcal P_H(\beta_c)
+\frac N2\,r_+r_-\,\lambda_\beta'(\beta_c)
=s\,\partial_\beta\log\mathcal P_H(\beta_c)
-\frac N2e^{\kappa\eta}C_\eta^2\lambda_\beta'(\beta_c).}
\tag{21}
\]

The rank is the full original \(N\), not the character order. In the raw section parameter \(\rho\), replace \(e^{\kappa\eta}\) by one and use the raw flavour slope \(s=-\Gamma_{\rm raw}/\lambda_\beta'\). This agrees with \(\rho=e^{\kappa\eta}t\).

No bound on the possibly large constant in (21) is asserted or needed for the vanishing tangential trace.

## Gradient reduction of the second-order obstruction

The original logarithmic Bethe Jacobian \(L=D_zG\) is symmetric. Locally choose a holomorphic action \(V\) with \(\nabla_zV=G\). Equation (8) gives

\[
V_\beta=2\log\mathcal P+c(\beta),
\tag{22}
\]

where the last term is independent of the root configuration. The first-order equations are

\[
LX+sG_\beta=0.
\tag{23}
\]

The critical pencil tangent lies in \(\ker L\). The established first-order trace gives

\[
\partial_a V_\beta
=\sum_i z_i'(a)\,\partial_\beta G_i=0.
\tag{24}
\]

Expand the action on the actual family. After using \(G=0\) on the critical pencil and (23), its coefficient at \(t^2\) is

\[
bV_\beta+
\frac{s^2}{2}V_{\beta\beta}
+\frac{s}{2}X\mathbin{\cdot}G_\beta.
\tag{25}
\]

The second-order root displacement contributes \(G\cdot Y=0\). The derivative in \(a\) of (25) is precisely the full trace (5). The \(b\)-term has zero derivative by (24). Using (22) in the remaining terms yields

\[
\boxed{\Theta_2=s\,d_aW.}
\tag{26}
\]

Equations (18) and (26) prove

\[
\boxed{
\Theta_2=0,
\qquad
\sum_{i=1}^N z_i'(a)R_i^{(2)}(a)=0.}
\tag{27}
\]

The result is independent of the second flavour coefficient \(b\). It is also unchanged by adding any second-order section correction: its row contribution is \(L\) times the corresponding second-order root displacement, whose pairing with the pencil tangent vanishes by symmetry.

There is an equivalent meromorphic pushforward statement. On \(E'=E_\tau/\ker\chi\), the character function \(T_\chi\) is a degree-\(d\) elliptic map. Substitute the root relation \(a\propto T_\chi(z)^{-1}\) into the actual second-order row coefficient and call the resulting meromorphic function \(\mathscr R_2(z)\). Then (27) says

\[
\boxed{(T_\chi)_*\bigl(\mathscr R_2(z)\,dz\bigr)=0.}
\tag{28}
\]

The pushforward includes the complete fiber with multiplicity. Lifting from \(E'\) to the original torus multiplies it by \(|\ker\chi|\) and preserves zero. Equations (13)–(16) identify why no contact principal part survives in this trace; it is not an omission of those fibers.

## Full translated cycle

At the \(j\)th translated edge, use the same cyclic normalization and the same physical flavour path (3). Common translation preserves the exact pair product (6). The two neighboring tangent-scale products are all (19), and the standard value \(\mathcal P_H\) is unchanged. Hence (21) gives the identical constant \(W_0\) on every edge.

Both endpoint values are removable and agree. Therefore the constants glue around the entire translated \(d\)-cycle, including its final original-period return. The second-order differential (27) is zero on each edge and has neither a node residue nor a remaining scalar period around the arithmetic-genus-one cycle. The exact ellipticity of (6) retains the period carries in this statement.

This is a statement about the second-order tangential obstruction. It does not identify the auxiliary product \(\mathcal P\) with the physical elliptic-gamma numerator. Its unit return is not a source estimate or a cancellation of any original cap.

## Normal correction and current boundary

At a regular pencil point where the tangent is the entire actual kernel, (27) gives the compatibility condition for a second-order normal correction. The full linear equation for that correction is solvable there after fixing a transverse gauge. On compact portions with a nondegenerate normal block, the correction is holomorphic. If other kernel directions are present, their projections remain to be solved.

The pole cancellation proved here does not construct this normal correction through contact members, additional normal zeros, or the standard nodes, and does not prove that the corrections on all edges glue to a physical second-order family. The scalar period has vanished; the complete normal matching problem is a different statement.

No gamma-weighted residue trace, full normal-determinant estimate, nearby selected-regulator bound, or original-current pressure follows from (27). The physical numerator, all normal factors and their jets, every unfolded root, and the original level, side, deleted-corner, physical-base, proper-face, and transport currents must still be retained. The original positive-pressure basic cap is not changed.

The new result is the exact complete second-order vanishing trace (27)–(28), with the explicit constant (21), the contact unit (13), and matching on the entire translated critical cycle. The universal entropy equality remains unresolved.
