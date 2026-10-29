# The exact signed target-average kernel

Date: 2026-10-28. Fifteenth analytic batch, starting from `e8f2f40`. Status: an explicit signed smoothing of the complete original annular carrier, with exact radius conversion and every original current retained. This does not evaluate the supporting-index pressure. New derivations await independent review.

The [pole-free theta completion](bethe-dual-theta-period.md) permits a centered target average of fixed radius. The average can be performed exactly before any gauge integration. Its correction is a compactly supported Cauchy–Green factor times a theta section that is periodic in the corresponding gauge coordinate. This gives a concrete signed grouping of every target crossing. It also explains why enlarging the target domain alone cannot suppress the complete original gauge variation.

## One coordinate

Let $0<r<1/4$ and let $\langle\cdot\rangle_r$ be normalized complex area average on $D(1,r)$. For $z\in\mathbb C^*$ with $\theta_p(z)\ne0$, define
\[
f_z(\kappa)=\frac{\theta_p(z/\kappa)}{\theta_p(z)},\qquad
L_r(z,A)=\left\langle
\frac{f_z(\kappa)}{1-\kappa A}
\right\rangle_r.
\tag{1}
\]
The target pole is area-integrable. The numerator is holomorphic on the entire disk because that disk avoids zero. At $A=0$, interpret (1) as $L_r(z,0)=1$.

For $A\ne0$, put $a=A^{-1}$ and $b=a-1$. The elementary Cauchy transform is
\[
\left\langle\frac1{\kappa-a}\right\rangle_r
=\begin{cases}
-1/b,& |b|\ge r,\\
-\overline b/r^2,& |b|<r.
\end{cases}
\tag{2}
\]
For example, average first over each centered angular circle; only circles with radius smaller than $|b|$ contribute to its Cauchy transform, and their total normalized area is $\min(1,|b|^2/r^2)$.

Subtract the value $f_z(a)$ in the numerator. The divided difference is holomorphic, so its average equals its value at the center. This gives
\[
\boxed{
L_r(z,A)
=\frac1{1-A}
-\frac{\theta_p(zA)}{\theta_p(z)}\,c_r(A),}
\tag{3}
\]
where
\[
c_r(A)=\frac1A\left(
\frac1{A^{-1}-1}
-\frac{\overline{A^{-1}-1}}{r^2}\right)
\mathbf1_{\{|A^{-1}-1|<r\}}.
\tag{4}
\]
Equation (3) is initially written away from $A=1$. The two displayed singular terms must be combined there. Their exact extension is
\[
\boxed{L_r(z,1)=-f_z'(1)
=\frac{z\theta_p'(z)}{\theta_p(z)}.}
\tag{5}
\]
In particular, (3) is not a prescription to integrate its two singular pieces independently. The averaged definition (1), or its combined continuous extension, is the actual kernel.

The coefficient $c_r$ is supported in the compact target region
\[
\frac1{1+r}<|A|<\frac1{1-r}.
\tag{6}
\]
Its apparent singularity at $A=1$ is canceled in (3). The theta factor involving the actual Bethe target is therefore never evaluated near $A=0$ or $A=\infty$ by this correction. The global dynamical theta section has essential behavior at those ends; this compactly supported correction does not discard or cross them.

## Exact original multiannular carrier

Use the original quotient coordinates $z_N=1$, $d=N-1$, original pair source $\mathcal W_N$, and multipliers
\[
T_i\mathcal W_N=A_i\mathcal W_N,\qquad
T_jA_i=A_i,\qquad T_i:z_i\mapsto pz_i.
\]
For independent centered disks with radii $r_i$, the full average factors exactly:
\[
\boxed{
\left\langle\widetilde\Psi_{\boldsymbol\kappa}\right\rangle
=\mathcal W_N\prod_{i=1}^dL_{r_i}(z_i,A_i)\,d\mu.}
\tag{7}
\]
The original anchor-vector factor cancels every apparent $\theta_p(z_i)$ denominator. On the physical gauge torus all original chiral poles remain outside the contour. The complete fixed-domain integrability bound in [the corner calculation](coherent-standard-cap.md) justifies the joint target and gauge integral. It includes the original $SU(N)$ subtraction and the original Haar normalization.

There is a useful exact transformation rule that does not separate the singular terms of (3). Theta quasiperiodicity and centered mean value give
\[
f_{pz}(\kappa)=\kappa f_z(\kappa),\qquad
\langle f_z\rangle_r=f_z(1)=1,
\]
and therefore
\[
\boxed{A\,L_r(pz,A)=L_r(z,A)-1.}
\tag{8}
\]
Consequently the full signed corner sum is
\[
\boxed{
\prod_{i=1}^d(1-T_i)
\left[\mathcal W_N\prod_iL_{r_i}(z_i,A_i)\,d\mu\right]
=\mathcal W_N\,d\mu.}
\tag{9}
\]
This identity holds before gauge integration. It assigns every auxiliary crossing through one completed kernel. It does not follow selected roots through a spatial box or replace the original Haar pullback by the complete inverse image of a Bethe target torus.

## The signed radius conversion

The homogeneous factor in (3) obeys
\[
q_i(\mathbf z):=\frac{\theta_p(z_iA_i)}{\theta_p(z_i)},\qquad
T_iq_i=A_i^{-1}q_i,
\qquad T_jq_i=q_i\quad(j\ne i).
\tag{10}
\]
Expand (7) using (3) away from its ordinary endpoint poles. Its nonempty-subset term for $J\subseteq[d]$ is
\[
(-1)^{|J|}\,
\frac{\mathcal W_N\prod_{i\in J}q_i c_{r_i}(A_i)}
{\prod_{j\notin J}(1-A_j)}\,d\mu.
\tag{11}
\]
For every $i\in J$, this entire term is invariant under $T_i$. Its complete multiannular difference therefore vanishes. The equality is used as an identity of the combined regularized carrier; an individual summand of (11) is not asserted to have an absolutely convergent endpoint integral.

More generally, replacing any common collection of target radii by another changes the carrier only by a sum of terms periodic in at least one corresponding gauge coordinate. Thus the whole original period remains exactly unchanged. This statement retains all intermediate root and discriminant crossings: it is proved on the full original pulled-back corner family, not by dropping the currents of roots that enter or leave a chart.

The construction also works for a radial probability measure around each center, supported away from $\kappa=0$. If $M_r(s)$ is its mass inside radius $s$, replace the parenthesis in (4) by
\[
\frac{1-M_r(|A^{-1}-1|)}{A^{-1}-1}.
\tag{12}
\]
The uniform disk has $M_r(s)=\min(1,s^2/r^2)$. Positive area densities with bounded inverse-distance integrals give the same joint-integrability conclusion. No label-dependent averaging domain is needed.

## What remains after the grouping

The full dynamical product
\[
\mathcal G_N=\mathcal W_N\prod_iq_i
\tag{13}
\]
is periodic in every gauge coordinate and agrees with the compensated source on the ordinary target fiber $A_i=\kappa_i^{-1}$. The proper finite-target trace of this form is developed separately in [the coherent trace calculation](coherent-bethe-trace.md). Equations (3) and (11) show exactly how partial versions of that periodic source enter the signed target average. Identifying the complete proper fiber trace with the original physical period requires the separate [primitive-annulus transfer](primitive-bethe-trace.md); it does not follow from (13) alone.

The original complementary current remains the actual geometric $\mathfrak R_N$ in
\[
I_N=\sum_H\mathcal B_H+\mathfrak R_N.
\tag{14}
\]
The fixed-average representation (7) is an exact full-period carrier for the first term on the left. The entire original side, base, deleted-corner, proper-face, and transport contribution must be assembled when (7) is compared with a localized fiber trace. The primitive transfer does this through complete partial traces and cancellation of every wrong-denominator residue in its remaining period difference. The centered averaging conversion of original proper faces remains the exact identity in the earlier theta helper, rather than a claim that those individual faces vanish.

Taking the modulus after the complete signed corner sum and target average in (9) gives the original gauge variation. Hence the triangle inequality forces the sum of the absolute corner contributions to be at least that variation, for every allowed positive averaging measure. This is the structural reason for the explicit above-$P_0$ obstruction in the corner calculation. The signed kernel provides a concrete, finite-domain grouping; it does not yet provide the further cancellation needed to determine the signed rate in (14).
