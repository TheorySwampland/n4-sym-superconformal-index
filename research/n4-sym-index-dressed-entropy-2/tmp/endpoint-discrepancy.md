# Simultaneous-contact radial discrepancy test

Date: 2026-10-28. Seventeenth analytic batch. Status: an exact trace calculation for the displayed first-unit jet of the actual physical endpoint equations, with the full physical radial jet and complete current still unresolved. The exploration entry was read in full. No scan, unchanged-proof review, or certificate rerun was used. The new path was checked absent before writing.

The positive outer source power does not provide a complete vanishing argument. The first regular-unit terms of the actual physical equations already have a secondary radial scaling whose target Jacobian has precisely that power. Their displayed truncation has a nonzero complete two-root trace. This is a test of the source-order inference, not a value, lower bound, counterexample, or projector for the original physical current.

## Actual first-unit data

At one \((1,2,2)\) contact, use the lower and upper endpoint polynomials
\[
X(t)=t^2-S_x t+P_x,\qquad Y(t)=t^2-S_y t+P_y.
\]
The [complete end input](genus-two-end-estimate.md) keeps the physical endpoint rows
\[
A_{x_i}=U_{x_i}\frac{Y(x_i)}{x_i^2},\qquad
A_{y_j}=V_{y_j}\frac{y_j^2}{X(y_j)},
\qquad U_{x_i}\to\tfrac12,\quad V_{y_j}\to2.
\tag{1}
\]
Its source has both vector squares and the complete endpoint resultant. After the [pair-symmetric interpolation](endpoint-weyl-current.md) and both coordinate/equation determinants, the displayed quotient carrier has numerator
\[
P^2\,dS\wedge dP,
\qquad S_x=S,\quad P_x=P,\quad S_y=-S,\quad P_y=-P,
\tag{2}
\]
up to the retained nonzero frame and source units. The complete Reynolds/Weyl operation must precede localization. Equation (2) does not assert equality of the ordinary nonzero-target fiber with a quotient-target fiber.

The concurrent physical target-jet calculation gives, with weights \(\operatorname{wt}S=1\), \(\operatorname{wt}P=2\), and weight one for an outside-root displacement,
\[
R_1=2S\mathcal H+O_{\rm wt}(3),\qquad
R_0=-2P\mathcal H+O_{\rm wt}(4),
\]
\[
\mathcal H=2CS+b_x-b_y.
\tag{3}
\]
Here \(b_x-b_y\) is the actual linear outside-displacement term. Fixing those displacements to zero is the explicitly frozen test used below; it is not an authorized elimination of the other physical equations.

For the reflection-symmetric physical contact, the first-unit coefficient is
\[
C=k_0+k_1+3k_2+\sum_{\ell\text{ outside}}\mathcal K(-z_\ell),
\tag{4}
\]
where \(E=\partial_z\log\theta_1\), \(\mathcal K\) is the logarithmic derivative of the actual pair multiplier, and
\[
k_0=2E(2\alpha)-4E(\alpha),
\]
\[
k_1=E(\alpha)-2E(2\alpha)+E(3\alpha),
\qquad
k_2=E(4\alpha)-2E(3\alpha)+2E(\alpha).
\tag{5}
\]
Every background root in (4) is present. No nonvanishing or quantitative lower bound for \(C\) follows from this expression.

## Exact trace of the displayed truncation

Freeze the outside displacements, discard the explicitly uncomputed higher weighted terms only for this test, and put \(k=4C\). If \(C\ne0\), the resulting displayed jet is
\[
F(S,P)=(kS^2,-kSP),\qquad
\omega_0=P^2\,dS\wedge dP.
\tag{6}
\]
For a generic target \((u,v)\) with \(u\ne0\), its two roots are
\[
S_\pm=\pm\sqrt{u/k},\qquad
P_\pm=-\frac{v}{kS_\pm}.
\tag{7}
\]
The full determinant and two-root trace of this jet are
\[
\det DF=-2k^2S^2,
\]
\[
\boxed{
\sum_{F(S,P)=(u,v)}\frac{P^2}{\det DF(S,P)}
=-\frac{v^2}{k^2u^2}.}
\tag{8}
\]
Both roots are retained. Along a fixed nonzero target ratio \(v/u\), they tend to the contact and (8) has a finite, generally nonzero value. The displayed contribution costs \(|C|^{-2}\), rather than acquiring a positive power of the target radius.

The radial discrepancy is more explicit in the secondary chart
\[
S=Pa.
\]
Then
\[
\omega_0=P^3\,da\wedge dP,\qquad
F(a,P)=kP^2(a^2,-a),
\]
\[
\boxed{\det\frac{\partial(F_1,F_0)}{\partial(a,P)}
=-2k^2a^2P^3.}
\tag{9}
\]
The target Jacobian exactly matches the third source power. The apparent source zero is therefore insufficient to justify deletion of the exceptional direction.

## Why this is not the physical radial trace

The omission in (6) is material. The first remainder in (3) may contain \(SP\), and the second may contain \(P^2\). Both terms are of order \(P^2\) after \(S=Pa\), exactly the order of the displayed radial equations. Thus the weighted first-unit data do not determine the complete ordinary quadratic jet in \((S,P)\), and (8) must not be substituted for the actual physical trace.

The same issue persists at every one of the \(M=N/d\) copies. Each independent secondary chart contributes its own \(P_h^3\) source factor. A product of the displayed radial jets would have the same \(\prod_hP_h^3\) target determinant order. The actual map also contains the cross-copy and background terms in \(b_{x,h}-b_{y,h}\), as well as the uncomputed ordinary quadratic terms. These terms must be retained in a coupled determinant or complete residual trace. Neither freezing them nor multiplying \(M\) independent inverse coefficients is a completed physical estimate.

The proper dynamic source is another retained obligation. On the original target incidence its theta ratio \(\theta(z(1+\eta))/\theta(z)\) is regular and changes only the holomorphic unit at \(\eta=0\), which validates (2) as physical zeroth-source data. Replacing \(\eta\) by an independent interpolated target uses a matrix with electric poles and can introduce singular target derivatives. Those derivatives cannot be omitted from the complete normal operation. The pair quotient has degree four per copy, and its original Weyl normalization also remains; (8) is the trace of the explicitly normalized local test (6).

The original proper trace retains all generic roots, every secondary or nested face, every Weyl/reference frame, and every attached component. The target-direction dependence in (8) is a direct warning that the displayed local truncation has not performed that operation. Its normalization and outer faces cannot be inferred from the on-divisor source.

## Stopping point

The exact calculation (8)–(9) stops the attempted source-order vanishing mechanism at the actual first-unit level. It does not prove a nonzero exceptional physical contribution. A full estimate would require the complete ordinary radial jet with the outside response, a quantitative anchor for the resulting coupled coefficient or a complete cancellation theorem, and the original proper-trace assignment through every attached face. None is established here. No full-current pressure bound is claimed, and this branch is stopped.
