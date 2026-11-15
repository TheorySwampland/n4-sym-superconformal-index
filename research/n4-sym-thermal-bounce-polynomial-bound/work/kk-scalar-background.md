# Dimension-three scalar on the corrected background

The four direct functions left open in this background-only calculation are now completed in [kk-lower-kernel.md](kk-lower-kernel.md). The resulting radial and core equation is in [kk-radial-normal-form.md](kk-radial-normal-form.md).

## Result

The metric-background contribution to the eight-derivative correction of the actual dimension-three KK scalar has an explicit all-frequency radial kernel. It is a computable part of the requested quadratic variation, with the remaining direct superinvariant Hessian kept separate.

Work in the five-dimensional Einstein metric variable used by Gubser–Klebanov–Tseytlin, with $L_E=1$, horizon radius $r_h$, and

\[
w=(r_h/r)^4,\qquad f=1-w,\qquad
\gamma=\frac{\mathfrak E_{3/2}(\tau)}{16(4\pi N)^{3/2}}.
\tag{1}
\]

The normalization of $\gamma$ is that of [thermal-instanton-saturation.md](thermal-instanton-saturation.md). The coefficient multiplying the explicit kernel below is this same protected modular coefficient, including each charge sector separately.

Let $\phi$ be the actual chiral KK mode rescaled so that its boundary source couples to the unit-vacuum-normalized operator in problem 117. Its leading action is

\[
S_0^{(2)}=\frac{\kappa_3}{2}
\int d^5x\sqrt{g_0}\left[(\nabla\phi)^2-3\phi^2\right],
\qquad \kappa_3=\frac{\pi^2}{4}.
\tag{2}
\]

This normalization follows from the dimension-three Dirichlet two-point coefficient $4\kappa_3/\pi^2=1$. The actual ten-dimensional mode and its self-duality constraints are derived in [kk-scalar-lift.md](kk-scalar-lift.md); (2) is its two-derivative reduced action, not a replacement by an unrelated test scalar.

For Euclidean frequency $\omega$ and spatial momentum magnitude $p$, the metric-background action correction at fixed $r_h$ is

\[
\boxed{
\begin{aligned}
\delta_g S^{(2)}
=\frac{\kappa_3\gamma}{2}\int dr\,r^3\Bigg\{
&R(w)r^2f\,|\phi'|^2\\
&+\left[-R(w)\frac{\omega^2}{r^2f}
-120w^3\frac{p^2}{r^2}+360w^3\right]|\phi|^2\Bigg\},
\\
R(w)&=-75w-75w^2+165w^3.
\end{aligned}
}
\tag{3}
\]

The implicit Fourier integral, or Matsubara sum when the thermal period is fixed, is understood. Equation (3) is not the full order-$\gamma$ scalar action. The direct eight-derivative metric/five-form vertex contributes independently and cannot be replaced by the background deformation.

## Metric coefficient

The corrected five-dimensional metric in [Gubser, Klebanov and Tseytlin, hep-th/9805156v4, equations (33), (39), (42), and the Note Added](https://arxiv.org/html/hep-th/9805156v4) is

\[
ds_5^2=r^2\left[e^{2a+8b}d\tau_E^2+d\mathbf x^2+e^{2b}dr^2\right],
\]

\[
\begin{aligned}
b&=-\frac12\log(r^4-r_h^4)
+\frac{15\gamma}{2}(5w+5w^2-19w^3),\\
a&=-2\log r+\frac52\log(r^4-r_h^4)
-\frac{15\gamma}{2}(25w+25w^2-79w^3).
\end{aligned}
\tag{4}
\]

Thus

\[
\begin{aligned}
g_{\tau\tau}&=r^2f[1+\gamma A_t(w)],
&A_t&=-75w-75w^2+45w^3,\\
g_{rr}&=(r^2f)^{-1}[1+\gamma A_r(w)],
&A_r&=75w+75w^2-285w^3,\\
g_{ij}&=r^2\delta_{ij},
&\sqrt g&=r^3[1-120\gamma w^3].
\end{aligned}
\tag{5}
\]

The determinant correction $D=(A_t+A_r)/2=-120w^3$ is particularly simple. In the quadratic scalar action, the radial coefficient changes by $D-A_r=R$, the temporal one by $D-A_t=-R$, and the spatial one by $D$. The mass term is $-3D=360w^3$. These substitutions prove (3) directly.

The relative changes vanish at the AdS boundary. They therefore do not change the leading source normalization in (2). At the horizon, $A_t(1)=-105$ and $A_r(1)=-135$, and the smoothness condition is

\[
T=\frac{r_h}{\pi}(1+15\gamma)+O(\gamma^2).
\tag{6}
\]

Keeping $r_h=\pi T$ while varying the metric would omit a contribution to the fixed-temperature correlator.

## On-shell radial potential

Let $K(r;\omega,p)$ be the uncorrected regular bulk-to-boundary solution, normalized by $K(r)\sim r^{-1}$ for a unit source. It obeys

\[
-(r^5fK')'
+r^3\left[\frac{\omega^2}{r^2f}+\frac{p^2}{r^2}-3\right]K=0.
\tag{7}
\]

The variation of the leading on-shell action with respect to its field solution vanishes at fixed source and regular horizon condition. Consequently the first-order background correction is obtained by inserting $K$ into (3), with no need to solve the corrected scalar equation for this part of the answer.

An integration by parts using (7) removes $K'^2$ and yields

\[
\boxed{
\delta_g S^{(2)}_{\rm on\,shell}
=\frac{\kappa_3\gamma}{2}|J(\omega,p)|^2
\int_{r_h}^{\infty}dr\,r^3\,
\mathcal U_g(r;\omega,p)K(r;\omega,p)^2,
}
\tag{8}
\]

where

\[
\begin{aligned}
\mathcal U_g={}&
(150w+150w^2-330w^3)\frac{\omega^2}{r^2f}\\
&+(75w+75w^2-285w^3)\frac{p^2}{r^2}\\
&-225w-825w^2+11175w^3-11880w^4.
\end{aligned}
\tag{9}
\]

For a real Euclidean source, the two factors in (8) are the solutions at opposite Fourier momenta and coincide; the square denotes this bilinear continuation. One should not complex-conjugate an analytically continued frequency inside the kernel.

For completeness, the only derivative identity needed to obtain the last line of (9) is

\[
\frac{(r^5fR')'}{2r^3}
=8w^2[(1-w)R_{ww}-R_w]
=-600w^2+10320w^3-11880w^4.
\tag{10}
\]

The boundary terms $Rr^5fKK'$ and $r^5fR'K^2/2$ vanish: at infinity they are $O(r^{-2})$ up to the usual source logarithms, and at a regular Euclidean horizon they vanish for nonzero Matsubara frequency. They also vanish for the regular static solution. The potentially singular temporal term in (9) is integrable against the corresponding regular $K^2$; for the zero mode it is absent.

Let $\mathcal Q_g$ denote the coefficient of $|J|^2/2$ in (8). In the convention $\log Z[J]=-S_{\rm ren}[J]$, the connected Euclidean two-point correction is $-\mathcal Q_g$, together with the fixed-temperature term below and the missing direct vertex. This fixes the generating-functional sign without interpreting the sign of an individual radial term as a positivity bound.

## Fixed temperature

For a dimension-three operator, the momentum-space two-point function has engineering degree two. Write the full perturbative response in the fixed-horizon variables as

\[
G(\omega,\mathbf p;r_h,\gamma)
=r_h^2\left[\mathcal G_0(\hat\omega,\hat{\mathbf p})
+\gamma\mathcal G_1(\hat\omega,\hat{\mathbf p})\right]
+O(\gamma^2),
\qquad \hat\omega=\omega/r_h,
\quad \hat{\mathbf p}=\mathbf p/r_h.
\tag{11}
\]

The logarithmic vacuum contact ambiguity is fixed in one common renormalization scheme. The displayed homogeneity and the next formula apply to the nonlocal correlator; local polynomial contact terms may be tracked separately and do not affect separated insertion times.

Using (6) at fixed physical $T,\omega,\mathbf p$ gives

\[
\boxed{
\delta G\big|_T
=\gamma(\pi T)^2\left[
\mathcal G_1
+15\left(\hat\omega\partial_{\hat\omega}
+\hat{\mathbf p}\cdot\partial_{\hat{\mathbf p}}-2\right)\mathcal G_0
\right]_{\hat p=p/(\pi T)}.
}
\tag{12}
\]

The background part of $\mathcal G_1$ is explicitly given by (8)–(9); its direct-superinvariant part remains separate. Equation (12) also specifies how the discrete physical Matsubara frequencies are held fixed. A comparison at fixed dimensionless frequency without this dilation term would not be the prescribed fixed-temperature observable.

## Breathing mode and field frame

The corrected ten-dimensional metric contains the sphere breathing field,

\[
ds_{10}^2=e^{-10\nu/3}ds_5^2+e^{2\nu}ds_{S^5}^2,
\qquad
\nu=\frac{15\gamma}{32}w^2(1+w)+O(\gamma^2).
\tag{13}
\]

For this actual KK mode there is a useful two-derivative simplification, with a precise field-frame qualification. In the derivative-redefined scalar variables of [Arutyunov and Frolov, hep-th/9907085v2, equations (3.19) and (4.35)](https://arxiv.org/html/hep-th/9907085v2), the breathing field is proportional to $t_0$ and the cubic coefficient $T_{k_1k_2k_3}$ of $s_{k_1}s_{k_2}t_{k_3}$ contains

\[
\alpha_3(\alpha_3-1)(\alpha_3-2)(\alpha_3-3)(\alpha_3-4),
\qquad \alpha_3=(k_1+k_2-k_3)/2.
\tag{14}
\]

For $k_1=k_2=3$, $k_3=0$, this polynomial vanishes. Thus the canonical two-derivative cubic bulk vertex $s_3s_3t_0$ is zero in that normal form. The Einstein-frame metric/five-form sector likewise has no direct two-derivative dilaton coupling to $s_3^2$. This explains why a naive mass shift from the changing sphere radius alone is not the correct background prescription for the chiral scalar.

The vanishing in (14) does not authorize deleting the breathing profile from the original ten-dimensional variation. The normal form is reached by nonlinear field redefinitions. When $t_0$ has the order-$\gamma$ source in (13), a term proportional to its lowest-order equation can be moved into the direct eight-derivative $s_3^2$ vertex. The corrected source dictionary and boundary terms must be transformed at the same time. Consequently (3) is the universal metric part in the indicated five-dimensional scalar frame; the remaining direct kernel must be computed in that same frame before the two are added.

The absence of a competing holomorphic charge-three multitrace in $SU(N)$ fixes the vacuum primary unambiguously, but it does not remove this bulk nonlinear field-coordinate issue. A normalizable thermal $t_0$ background and a changed bulk field variable can affect intermediate quadratic vertices even with the same boundary source.

## Principal class and a finite remaining kernel

The companion [principal-vertex calculation](kk-principal-vertex.md) evaluates the highest-external-derivative part of the complete metric/five-form Hessian. For a local orthonormal five-dimensional external covector $\ell$, define $Q=\sum_{i=1}^3\ell_i^2$ over the three boundary spatial directions. Modulo the principal scalar equation $\ell^2=0$, the angularly averaged invariant has coefficient $5760w^2Q^2q^2$ in the geometric field $q$, where the harmonic is normalized by $\int Y^2=1$. The metric part contributes $3744$ and the five-form part $2016$. Dividing by the raw scalar kinetic coefficient $240$ gives, in the canonical quadratic **operator**, the principal correction

\[
\boxed{\delta\mathcal K^{\rm prin}_{[8]}=-48\gamma w^2Q^2.}
\tag{15}
\]

The overall Euclidean action sign is the one in which the correction is $-\gamma\int\mathcal W$. For the unit-source field in (2), the quadratic action carries its common prefactor $\kappa_3/2$. The coordinate spatial momentum gives $Q=p^2/r^2$.

This is a principal-symbol quotient, not a new massless probe: the mass $-3$, sphere eigenvalue $21$, and differentiated background tensors contribute to lower external derivative orders. On the null cone, the residual $SO(1,1)$ symmetry in the time/radial tangent plane and $SO(3)$ spatial rotations leave only $Q^2$. A polynomial quartic symbol that vanishes on the complex external null cone is divisible by $\ell^2$. Its symmetric quadratic action term can be removed to first order in $\gamma$ by a local second-order field redefinition, generating lower-derivative terms and the corresponding boundary transformation. The coefficients involved vanish at the AdS boundary with the thermal curvature, so the leading source can be retained.

Consequently a same-frame reduced quadratic correction may be put in the form

\[
\begin{aligned}
\delta S^{(2)}_{[8]}=\frac{\kappa_3\gamma}{2}\int dr\,r^3\Bigg\{
&[R+d_r]r^2f\,|\phi'|^2\\
&+\left[(-R+d_t)\frac{\omega^2}{r^2f}
 +(-120w^3+d_x)\frac{p^2}{r^2}
 +360w^3+d_0
 -48w^2\frac{p^4}{r^4}\right]|\phi|^2\Bigg\}.
\end{aligned}
\tag{16}
\]

Here $d_r(r),d_t(r),d_x(r),d_0(r)$ denote the **uncomputed** direct lower-derivative coefficients in one such EOM-reduced convention, including terms generated by the field redefinition and any breathing-mode normal-form conversion. Equation (16) is a form of the remaining problem, not their evaluation. Time reversal, spatial rotations, integration by parts, and the second-order leading equation remove the other quadratic differential structures. The fixed-temperature correction (12) is added after the same-frame response is obtained.

For a radial principal null ray, $Q=0$ and (15) vanishes. This excludes a pure $\omega^4$ correction in this particular on-shell principal class at zero boundary momentum. It does not set the lower-derivative response to zero, and it does not bound the local correlator, which integrates all spatial momenta. No frequency cutoff or smoothing scale follows from this cancellation alone.

External derivative order is also not the same as order in a joint near-singularity/high-frequency scaling. The unknown $d_j$ can contain higher powers of the thermal curvature. For example, a zero-external-derivative term proportional to $w^4$ can compete with the computed four-derivative term when the wave simultaneously enters the large-curvature region. The principal radial-null cancellation therefore must not be promoted to a cancellation of the full corrected inner response.

## What remains

The [eight-derivative Hessian](kk-eight-derivative-hessian.md) retains the metric/five-form completion around the neutral background. Although the background tensor $\mathcal T_0$ vanishes, its first variation for the dimension-three mode does not. Its quadratic $C^3\mathcal T$ and $C^2\mathcal T^2$ terms must be contracted with the actual lift. The fact that the background first derivative with respect to $\mathcal T$ vanishes can remove the separate second-order $\mathcal T_2$ term; it does not remove the first-variation products.

At fixed real Euclidean momenta, the dimensionless integral (8) is finite and independent of rank after (2). Its nonzero-charge coefficient therefore scales as $N^{-3/2}e^{-8\pi^2\sqrt N}$ times a rank-independent response, at this particular effective order. This observation is restricted to the explicit background piece. The direct vertex and its high-frequency behavior have not been bounded by it.

Neither a finite number of derivative corrections nor their real Euclidean radial representation determines the value at the continued bounce. The classical response and its parameter derivatives can already be singular there. The present kernel advances the actual KK calculation while preserving the need for a complete same-frame quadratic vertex and, subsequently, an all-order continued remainder.
