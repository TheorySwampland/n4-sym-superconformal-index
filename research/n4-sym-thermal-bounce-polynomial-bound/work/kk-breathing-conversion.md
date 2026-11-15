# Cubic scalar singlet conversion on the thermal background

## Result

The breathing-mode field redefinition required by the dimension-three scalar can be evaluated explicitly. In the original de Donder lift, with $q$ as in [kk-scalar-lift.md](kk-scalar-lift.md), it is

\[
\boxed{
t_{0,\mathrm{raw}}
=t_{0,\mathrm{AF}}
+\frac{A}{160}\left[39(\nabla q)^2-711q^2\right],
\qquad A=\langle Y^2\rangle_{S^5}.
}
\tag{1}
\]

Here the brackets are the sphere-volume average and the zero-mode fields are their constant values on the sphere, rather than coefficients of a unit-normalized constant harmonic. For the tensor-normalized real harmonic of problem 117, $A=1/80$.

The finite diffeomorphism taking that lift to the compact representative in [kk-principal-vertex.md](kk-principal-vertex.md) removes the derivative term from the singlet map. With $\nu=4t_0$ at linear order, the result is

\[
\boxed{
\nu_{\rm compact}
=\nu_{\rm AF}+\frac{159}{20}Aq^2.
}
\tag{2}
\]

The compact metric also needs a quadratic Einstein-frame rescaling. Its coefficient of the five-dimensional Ricci scalar is $Z(q)=1-78Aq^2$, so

\[
\boxed{
g^{\rm raw}_{5,\mu\nu}
=(1+52Aq^2)g^{E}_{5,\mu\nu}+O(q^3).
}
\tag{3}
\]

The frame is fixed here by the Einstein coefficient of $R_5$ and the AF scalar normal form. Evaluating these two explicit singlet shifts against the neutral background's eight-derivative tadpole gives, in the normalization of equation (16) of [kk-scalar-background.md](kk-scalar-background.md),

\[
\boxed{
\Delta d_r=\Delta d_t=\Delta d_x=0,
\qquad \Delta d_0=-\frac94w^4.
}
\tag{4}
\]

The breathing and metric pieces separately give $-477w^4/4$ and $+117w^4$. Equation (4) is the conversion of the compact linear direct vertex to the specified five-dimensional variables. It is not the full direct lower-derivative kernel: the first-variation products of the eight-derivative invariant and the chosen external-EOM reduction remain separate. In particular the pure metric second jet of the compact linear Hessian is not one of the shifts in (4) and must not be subtracted twice.

## Direct singlet projection

The scalar equation in [Arutyunov and Frolov, hep-th/9907085v2, equation (4.32)](https://arxiv.org/html/hep-th/9907085v2#S4) is sufficient for the zero harmonic. In that projection both the sphere Laplacian of $b$ and the sphere Laplacian of the external metric trace integrate to zero. Therefore the left side is simply $(\Box_5-32)\pi_0$, with $\pi_0=40t_{0,\rm raw}$.

Insert the actual $k=3$ lift,

\[
\pi=30qY,\qquad b=-qY,\qquad
h_{\mu\nu}=Y(H_{\mu\nu}-3g_{\mu\nu}q),
\quad H_{\mu\nu}=\nabla_\mu\nabla_\nu q,
\quad \Box q=-3q.
\tag{5}
\]

Only the Einstein condition $R_{\mu\nu}=-4g_{\mu\nu}$ is needed. In particular, $\nabla_\mu H^{\mu\nu}=-7\nabla^\nu q$. Writing $X=(\nabla q)^2$ and $H^2=H_{\mu\nu}H^{\mu\nu}$, the terms on the right side of AF (4.32), after division by $A$, are

\[
\begin{aligned}
&30(H^2-10X+9q^2),\\
&\left(\frac{13}{50}-\frac8{25}\right)900\cdot21q^2,
\qquad -\frac{21}{2}(H^2+63q^2),\\
&-24\cdot21X-40\cdot21^2q^2-16\cdot900q^2
+64\cdot30\cdot21q^2.
\end{aligned}
\tag{6}
\]

These follow from $\langle|\nabla_SY|^2\rangle=21A$, $\Delta_SY=-21Y$, and $|H-3gq|^2=H^2+63q^2$. Thus

\[
\boxed{
(\Box-32)t_{0,\rm raw}
=A\left[\frac{39}{80}H^2-\frac{201}{10}X+\frac{13509}{80}q^2\right].
}
\tag{7}
\]

The Bochner identities on any such Einstein factor are

\[
(\Box-32)q^2=2X-38q^2,
\qquad
(\Box-32)X=2H^2-46X.
\tag{8}
\]

Substitution proves that the right side of (7) is exactly $(\Box-32)$ applied to the quadratic term in (1). Hence $t_{0,\rm AF}$ has no $s_3s_3$ bulk source, reproducing the vanishing AF cubic coefficient while supplying the actual field map. No maximally symmetric replacement of the five-dimensional Weyl tensor was used in this calculation.

## Finite compact-gauge path

Use the linear vector field

\[
\xi_\mu=-\frac12Y\nabla_\mu q,
\qquad \xi_a=\frac12q\nabla_aY.
\tag{9}
\]

If the original metric family is $g_0+\varepsilon U+\varepsilon^2V+\cdots$, its transform by $e^{\varepsilon\mathcal L_\xi}$ has quadratic coefficient

\[
V+K,\qquad
K=\mathcal L_\xi U+\frac12\mathcal L_\xi^2g_0.
\tag{10}
\]

Retaining the second term is essential. The linear compact representative is
$h_{\mu\nu}=-3qYg_{\mu\nu}$, $h_{ab}=q(6Yg_{ab}+Y_{;ab})$, and $h_{\mu a}=0$.

The required sphere traces can be computed before using the external wave equation:

\[
\begin{aligned}
\langle\operatorname{tr}_S\mathcal L_\xi U\rangle
&=A(-15X+189q^2),\\
\langle\operatorname{tr}_S\mathcal L_\xi^2g_0\rangle
&=A\left(\frac{21}{2}X+\frac{273}{2}q^2\right),\\
\boxed{\langle\operatorname{tr}_SK\rangle}
&=\boxed{\frac A4(-39X+1029q^2).}
\end{aligned}
\tag{11}
\]

For example the second line uses $\langle|\nabla_S^2Y|^2\rangle=21(21-4)A=357A$. Adding (11) to the raw sphere-trace map $40t_{0,\rm raw}=40t_{0,\rm AF}+A(39X-711q^2)/4$ gives $\pi_{0,\rm compact}=40t_{0,\rm AF}+(159/2)Aq^2$. Since $\pi_0=10\nu$ to the order needed in this tadpole contraction, this proves (2).

The external tensor in the same finite gauge change is also explicit:

\[
\begin{aligned}
\langle K_{\mu\nu}\rangle/A={}&
-\frac14\nabla^\rho q\nabla_\rho H_{\mu\nu}
-\frac12H_{\mu\rho}H_\nu{}^\rho
+\frac{33}{4}qH_{\mu\nu}\\
&+\frac32g_{\mu\nu}X-\frac{63}{2}g_{\mu\nu}q^2.
\end{aligned}
\tag{12}
\]

Its linear five-dimensional Einstein projection is $K^E_{\mu\nu}=\langle K_{\mu\nu}\rangle+g_{\mu\nu}\langle\operatorname{tr}_SK\rangle/3$. Consequently the last two coefficients in (12) become $-7/4$ and $217/4$. These tensors allow an original-linear and a compact-linear Hessian to be compared explicitly. They are not additional terms to append once the compact nonlinear maps (2)–(3) are already being used.

## Einstein-frame rescaling

Let $H^S_{ab}=6Yg_{ab}+Y_{;ab}$ denote the internal tensor in the compact metric, so $\operatorname{tr}H^S=9Y$. Before the quadratic singlet completion, write its metric as

\[
ds_{10}^2=(1-3qY)\,ds_{5,\rm raw}^2
+(g^S_{ab}+qH^S_{ab})dy^ady^b.
\tag{13}
\]

The coefficient of $R[g_{5,\rm raw}]$ in the sphere-integrated Einstein–Hilbert term is exactly

\[
Z(q)=\left\langle
\det(1+qH^S)^{1/2}(1-3qY)^{3/2}
\right\rangle.
\tag{14}
\]

The exponent $3/2$ combines the five-dimensional volume power $5/2$ and the inverse external metric in the Ricci scalar. Terms involving derivatives of $q$ do not affect this coefficient. The five-form kinetic term and scalar potential have no explicit Ricci-scalar factor. The five-form is treated in physical reduced variables or a first-order dualization; inserting the on-shell external potential $*_5dq$ into an unconstrained pseudo-action is not the derivation of (14).

The internal contractions are

\[
\langle(\operatorname{tr}H^S)^2\rangle=81A,
\qquad
\langle\operatorname{tr}[(H^S)^2]\rangle
=(180-252+357)A=285A.
\]

The linear term in (14) cancels. Its quadratic coefficient is

\[
\frac{81}{8}A-\frac{285}{4}A+\frac{27}{8}A-\frac{81}{4}A
=-78A.
\tag{15}
\]

For five external dimensions $g_{5,E}=Z^{2/3}g_{5,\rm raw}$, proving (3). The separate breathing ansatz $e^{-10\nu/3}g_5+e^{2\nu}g_S$ leaves the $R_5$ coefficient unchanged: $e^{5\nu}e^{-5\nu}=1$. Therefore (2) and (3) are independent singlet conversions, not two descriptions of the same rescaling.

This defines the Einstein metric convention used here. Further local field redefinitions can redistribute lower-derivative coefficients, but must be applied to both the background and direct vertex. There is no need to import the $k=2$ numerical metric map of [Skenderis and Taylor, hep-th/0603016v2, equation (4.15)](https://arxiv.org/html/hep-th/0603016v2#S4.SS2.SSS2), which concerns a different scalar harmonic. The coefficient in (3) follows directly from the actual compact $k=3$ tensor.

## Background tadpole

Put $P_5=N^2/(8\pi^2)$ in unit-radius planar conventions. The breathing kinetic coefficient is $K_\nu=80/3$, obtained either from AF's $t_0$ quadratic action using $\nu=4t_0$, or from the Einstein breathing reduction. The known profile obeys

\[
\nu_{\rm bg}=\frac{15\gamma}{32}w^2(1+w),
\qquad
(\Box_5-32)\nu_{\rm bg}=-\frac{135}{2}\gamma w^4.
\tag{16}
\]

Here a radial function has $\Box_5F=16w^2[(1-w)F_{ww}-F_w]$. The Lorentzian correction source in the breathing equation is therefore

\[
\frac{1}{P_5}\frac{\delta I_8}{\delta\nu}\bigg|_0=1800w^4.
\tag{17}
\]

The same result follows by varying the background density: a constant breathing rescaling multiplies $\sqrt{-g}\mathcal W$ by $e^{10\nu}$, and $\mathcal W_0=180w^4$.

The five-dimensional metric source can be extracted without varying the full tensor polynomial again. The linear Einstein tensor of the GKT corrected metric in [kk-scalar-background.md](kk-scalar-background.md), divided by $\gamma$, has mixed diagonal entries

\[
\boxed{
E^t{}_t=270w^3(19w-16),\qquad
E^r{}_r=810w^4,\qquad
E^i{}_i=-90w^3(23w-16).
}
\tag{18}
\]

It is covariantly conserved on the uncorrected metric, and

\[
\operatorname{tr}E=-270w^4.
\tag{19}
\]

The variation of $R+12$ with respect to the covariant metric fixes the Lorentzian source to $P_5E^{\mu\nu}$. The Euclidean eight-derivative action has the opposite sign, $-P_5\gamma\int\sqrt g\mathcal W$, so both source contractions acquire a minus sign there.

## Definite lower-derivative conversion

Combining the compact maps with (17)–(19), the Euclidean quadratic shift is

\[
\begin{aligned}
\Delta S^{(2)}_{\rm map}
&=-P_5\gamma A\int\sqrt g\,q^2
\left[52\operatorname{tr}E+\frac{159}{20}\,1800w^4\right]\\
&=-270P_5\gamma A\int\sqrt g\,w^4q^2.
\end{aligned}
\tag{20}
\]

The actual scalar's leading action has coefficient $240P_5A$. Thus $\kappa_3\phi^2=240P_5Aq^2$ for the boundary-source variable used in the background note. Equation (20) becomes

\[
\boxed{
\Delta S^{(2)}_{\rm map}
=\frac{\kappa_3\gamma}{2}\int\sqrt g
\left(-\frac94w^4\right)\phi^2,
}
\tag{21}
\]

which proves (4). The source normalization and the sphere normalization cancel from the dimensionless coefficient. In the original de Donder frame the breathing piece alone instead gives $\Delta d_{r,t,x}=-117w^4/8$ and $\Delta d_0=2133w^4/8$; these are not values to add to a compact-linear Hessian.

The changes vanish at the conformal boundary. For the dimension-three source branch $q=O(r^{-1})$, the new term in (20) is integrable as $r\to\infty$. The quadratic singlet maps do not create an independent $t_0$ source, whose nonnormalizable behavior is $r^4$, and do not change the leading boundary metric or linear scalar source. Regular Euclidean horizon data remain regular. These facts retain the fixed source and fixed temperature used in the background calculation.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-breathing-conversion.py`. It verifies the AF projection, the two Bochner identities, the finite-gauge singlet coefficient, the Einstein rescaling, the radial breathing source, the conserved GKT metric source, and the two rational contributions to (4). The script checks the new conversion algebra; it does not claim to compute the remaining supercurvature Hessian.

The full quadratic response must add the direct compact Hessian, the conversion (21), and the already known canonical metric-background kernel in one convention. A finite effective-order result still does not supply the continued all-order remainder required by problem 117.
