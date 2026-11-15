# Uniform local Airy connection at compact momentum ratio

For the actual mass-minus-three scalar, the simple turning point at $k/\omega=-is$, $s\in[s_0,s_1]\Subset(0,\infty)$, has an exact local connection matrix equal to its Airy matrix plus $O(\Omega^{-1})$, uniformly in $s$ and in a small complex auxiliary deformation $v$. All fixed parameter derivatives obey the same estimate. Here $\omega=e^{i\pi/4}\Omega$ and $\Omega>0$. The proof uses exact solutions with finite-anchor Airy data, rather than an error estimate for the whole physical correlator.

The result is local. Identifying this connection with the selected, exponentially small bounce contribution still requires global canonical-solution and cycle matching. The distinction matters even when the full physical solution has an ordinary WKB approximation with a small algebraic relative error.

## Actual scalar equation

Use the horizon and AdS radii equal to one and the radial convention of [kk-radial-normal-form.md](kk-radial-normal-form.md). Put

\[
F=r^2-r^{-2},\qquad P_0=r^3F=r(r^4-1),\qquad u=\sqrt{P_0}\,\phi.
\]

At the classical order, the actual $\Delta=3$ equation is

\[
-(P_0\phi')'+r^3\left(\frac{k^2}{r^2}-3\right)\phi
=\omega^2\frac{r^3}{F}\phi.
\tag{1}
\]

At $k=-is\omega$, its exact normal form is

\[
u''=\left[-\omega^2 A_s(r)+g(r)\right]u,
\]

\[
A_s(r)=\frac{(1+s^2)r^4-s^2}{(r^4-1)^2},\qquad
g(r)=\frac{3r^8-18r^4-1}{4r^2(r^4-1)^2}.
\tag{2}
\]

In particular, $g=-3/F+P_0''/(2P_0)-(P_0')^2/(4P_0^2)$ includes the actual scalar mass and radial measure. On the specified frequency ray,

\[
u''=\left[\Omega^2f_s(r)+g(r)\right]u,\qquad
f_s=-iA_s.
\tag{3}
\]

The positive turning point is

\[
r_*(s)=\left(\frac{s^2}{1+s^2}\right)^{1/4},\qquad
A_s'(r_*)=4s^{3/2}(1+s^2)^{9/4}>0.
\tag{4}
\]

The other leading zeros are $-r_*,\pm ir_*$. The poles are at zero and at the four roots of $r^4=1$. For fixed $0<s_0<s_1<\infty$, all these points remain uniformly separated from $r_*(s)$. For example, start with a disk radius smaller than

\[
\frac18\min\{r_*(s_0),1-r_*(s_1)\},
\tag{5}
\]

and shrink it, if necessary, to obtain a common analytic Airy chart. This construction gives no uniform constant as $s_0\downarrow0$ or $s_1\uparrow\infty$. Those are different turning-point degenerations.

## Auxiliary deformation and the coupling derivative

The complete first-order radial operator in the linked note has coefficients

\[
P=P_0(1+\gamma a),\qquad W=\frac{r^3}{F}(1+\gamma b),
\]

\[
Q=r^3\left[\frac{k^2}{r^2}-3
+\gamma\left(c\frac{k^2}{r^2}+d-48w^2\frac{k^4}{r^4}\right)\right],
\qquad w=r^{-4},
\]

\[
\begin{aligned}
a&=-75w-165w^2+501w^3,&
b&=75w+129w^2+27w^3,\\
c&=1014w^2-1720w^3,&
d&=-4050w^2+3816w^3+\frac{135}{4}w^4.
\end{aligned}
\tag{6}
\]

Here $a$ is a radial coefficient, distinct from $r_*$. Expanding the normal form $u=\sqrt P\phi$ through first order gives

\[
u''=\left[-\omega^2A_s+g+\gamma\left(
\omega^2D_s-\frac{48w^2s^4\omega^4}{r^4F}+E\right)\right]u,
\tag{7}
\]

\[
D_s=-\frac{s^2(c-a)}{r^2F}-\frac{b-a}{F^2},\qquad
E=\frac{d+3a}{F}+\frac{a''}{2}+\frac{P_0'a'}{2P_0}.
\tag{8}
\]

Set $v=\gamma\Omega^2$. An auxiliary analytic family with exactly the required first derivative at $\gamma=0$ is

\[
u''=\left[\Omega^2 f_{s,v}(r)+g(r)+ivD_s(r)+v\Omega^{-2}E(r)\right]u,
\]

\[
f_{s,v}(r)=-iA_s(r)+\frac{48vs^4}{r^{10}(r^4-1)}.
\tag{9}
\]

Equation (9) defines the auxiliary family exactly; it does not assert the validity of the first-order string effective action at finite $v$. Only its first jet is used for the physical first-order response. The lower terms in (8) are retained. In particular, the order-$\gamma\Omega$ transport coefficient cannot be obtained from a principal-symbol action term alone: the quartic perturbation also changes subprincipal transport.

A sufficiently small complex disk $|v|<v_0$, independent of large $\Omega$, preserves a unique simple zero $r_*(s,v)$ near (4), analytically in a complex neighborhood of the compact $s$ interval. The implicit-function derivative is

\[
\left.\partial_vr_*(s,v)\right|_{v=0}
=12i\,s^{-5/2}(1+s^2)^{5/4}.
\tag{10}
\]

Both terms in (8) are analytic and uniformly bounded in the resulting local family of disks. For reference, the directly simplified second expression is

\[
E=-\frac{3(300r^{12}+8780r^8-46196r^4+48051)}{4r^{14}(r^4-1)}.
\tag{11}
\]

The established core parameter is $\Gamma=\gamma\omega^4$. On this ray it satisfies

\[
\Gamma=-\gamma\Omega^4=-v\Omega^2,\qquad
\left.\partial_\Gamma\right|_{\Omega,s}
=-\Omega^{-2}\partial_v.
\tag{12}
\]

The sign follows from $\omega^4=-\Omega^4$; it is immaterial for bounds but matters for coefficients.

## Uniform Airy chart

Write $p=(s,v)$, $f_p=f_{s,v}$ and

\[
g_{p,\Omega}=g+ivD_s+v\Omega^{-2}E.
\]

Choose compatible local branches and define

\[
\frac23\zeta^{3/2}=\int_{r_*(p)}^r\sqrt{f_p(t)}\,dt,
\qquad \zeta(\zeta')^2=f_p,
\qquad u=(\zeta')^{-1/2}W.
\tag{13}
\]

The simple-zero condition makes $\zeta$ analytic with $\zeta'(r_*)\ne0$. Compactness, the analytic inverse theorem and a smaller parameter neighborhood give a common disk $|\zeta|<R$ on which the inverse chart and its required derivatives are bounded. The transformed equation is exactly

\[
W_{\zeta\zeta}=\left[\Omega^2\zeta+\psi(\zeta,p,\Omega)\right]W,
\]

\[
\psi=\frac{g_{p,\Omega}+\tfrac12\{\zeta,r\}}{(\zeta')^2},
\qquad
\{\zeta,r\}=\frac{\zeta'''}{\zeta'}-
\frac32\left(\frac{\zeta''}{\zeta'}\right)^2.
\tag{14}
\]

Thus $\psi$ is analytic, including at the turning point, and $|\psi|\le M$ uniformly for $\Omega\ge\Omega_0$, on a fixed complex parameter neighborhood and a slightly smaller $\zeta$ disk. Formula (14) is the simple-turning-point Liouville transformation; the usual classification is given in [DLMF §2.8](https://dlmf.nist.gov/2.8). Here its uniformity follows from the explicit separation in (4)–(5), rather than an unproved global contour property.

## Exact finite-anchor connection

Fix $0<\delta<R$ and $\rho=e^{2\pi i/3}$. For $j=0,1,2$, define the exact analytic solution $W_j$ of (14) by

\[
W_j(\rho^j\delta)=\operatorname{Ai}(\Omega^{2/3}\delta),\qquad
W_j'(\rho^j\delta)=\rho^{-j}\Omega^{2/3}
\operatorname{Ai}'(\Omega^{2/3}\delta).
\tag{15}
\]

These are Cauchy data at finite anchors; no asymptotic boundary condition at infinity is implicit. Rotate the $j$th ray by setting $y_j(x)=W_j(\rho^jx)$, $0\le x\le\delta$. Then

\[
y_j''=\left[\Omega^2x+V_j(x,p,\Omega)\right]y_j,
\qquad V_j=\rho^{2j}\psi(\rho^jx,p,\Omega),\quad |V_j|\le M.
\tag{16}
\]

Let

\[
a_\Omega(x)=\operatorname{Ai}(\Omega^{2/3}x),\quad
b_\Omega(x)=\operatorname{Bi}(\Omega^{2/3}x),\quad
\mathcal W=\frac{\Omega^{2/3}}\pi.
\]

Backward variation of constants gives the exact Volterra equation

\[
y_j(x)=a_\Omega(x)+\int_x^\delta
G_\Omega(x,t)V_j(t)y_j(t)\,dt,
\]

\[
G_\Omega(x,t)=\frac{a_\Omega(x)b_\Omega(t)-b_\Omega(x)a_\Omega(t)}{\mathcal W}.
\tag{17}
\]

For real positive $\Omega$, both Airy functions are positive on this interval, and $(b_\Omega/a_\Omega)'=\mathcal W/a_\Omega^2>0$. Therefore

\[
0\le G_\Omega(x,t)\frac{a_\Omega(t)}{a_\Omega(x)}
\le\frac{a_\Omega(t)b_\Omega(t)}{\mathcal W}
\le B\Omega^{-1}(t+\Omega^{-2/3})^{-1/2},
\tag{18}
\]

where the universal constant

\[
B=\pi\sup_{z\ge0}(1+z)^{1/2}\operatorname{Ai}(z)\operatorname{Bi}(z)
\]

is finite. Its finiteness follows from continuity and the product asymptotic $\operatorname{Ai}(z)\operatorname{Bi}(z)\sim(2\pi\sqrt z)^{-1}$. The Airy Wronskian and initial values are in [DLMF §9.2](https://dlmf.nist.gov/9.2); the required asymptotics and complex-sector bounds are in [DLMF §9.7](https://dlmf.nist.gov/9.7).

Set

\[
\epsilon_\Omega=\frac{2BM}{\Omega}
\left(\sqrt{\delta+\Omega^{-2/3}}-\Omega^{-1/3}\right)
\le\frac{2BM\sqrt\delta}{\Omega}.
\tag{19}
\]

The Volterra series yields the quantitative estimate

\[
\sup_{0\le x\le\delta}\left|
\frac{y_j(x)}{a_\Omega(x)}-1\right|
\le e^{\epsilon_\Omega}-1.
\tag{20}
\]

The normalized derivative is controlled as well. Since $b_\Omega'(0)/|a_\Omega'(0)|=\sqrt3$ and $b_\Omega(t)/a_\Omega(t)\ge\sqrt3$,

\[
\frac{|\partial_xG_\Omega(0,t)|a_\Omega(t)}{|a_\Omega'(0)|}
\le2B\Omega^{-1}(t+\Omega^{-2/3})^{-1/2}.
\]

Differentiating (17) consequently gives

\[
\frac{|y_j'(0)-a_\Omega'(0)|}{|a_\Omega'(0)|}
\le2(e^{\epsilon_\Omega}-1).
\tag{21}
\]

Equations (20)–(21) prove

\[
\mathbf v_j:=
\begin{pmatrix}W_j(0)\\ \Omega^{-2/3}W_j'(0)\end{pmatrix}
=\begin{pmatrix}\operatorname{Ai}(0)\\
\rho^{-j}\operatorname{Ai}'(0)\end{pmatrix}
+O(\Omega^{-1}),
\tag{22}
\]

uniformly on the complex parameter neighborhood. For $j\ne k$, the determinant of the limiting two-column matrix is

\[
\operatorname{Ai}(0)\operatorname{Ai}'(0)(\rho^{-k}-\rho^{-j})\ne0.
\]

Every pair therefore defines a uniformly invertible normalized exact local basis for sufficiently large $\Omega$. All associated connection matrices obey

\[
C_{\mathrm{loc}}(p,\Omega)=C_{\mathrm{Ai}}+O(\Omega^{-1}).
\tag{23}
\]

For example,

\[
W_2=(-\rho^2+O(\Omega^{-1}))W_0
+(-\rho+O(\Omega^{-1}))W_1.
\tag{24}
\]

With the WKB amplitude normalization

\[
\mathcal F_j=2\sqrt\pi\,\Omega^{1/6}e^{-i\pi j/6}W_j,
\tag{25}
\]

where $\arg\zeta=2\pi j/3$ is continued along the $j$th ray, this reads

\[
\boxed{\mathcal F_2=(1+O(\Omega^{-1}))\mathcal F_0
+(-i+O(\Omega^{-1}))\mathcal F_1.}
\tag{26}
\]

The normalized Cauchy scaling for (25) is $\operatorname{diag}(\Omega^{-1/6},\Omega^{-5/6})$. The phase $-i$ is tied to the explicit ordering and branch choice above. It is not yet a sign assignment to the physical bounce cycle.

## Parameter and frequency derivative

Exact solutions of an analytic ODE depend analytically on their parameters. Let $K$ be a compact subset of the $(s,v)$ neighborhood, with a uniform complex polydisc radius $\eta$ available around each point. Cauchy estimates applied to (22)–(23) imply, for every fixed multi-index $\alpha$,

\[
\sup_{p\in K}\left\|
\partial_p^\alpha(C_{\mathrm{loc}}-C_{\mathrm{Ai}})
\right\|
\le C\alpha!\eta^{-|\alpha|}\Omega^{-1}.
\tag{27}
\]

The same statement holds for the normalized Cauchy vectors. No derivative of a moving turning-point singularity is estimated directly; the analytic Airy coordinate absorbs that movement.

There is also a frequency symbol estimate. Continue $\Omega$ to a sufficiently narrow fixed sector $|\arg\Omega|<\theta<\pi/2$, retaining the same anchors and branches. On a closed smaller sector, standard complex Airy bounds give

\[
|a_\Omega(x)|\asymp
(1+|\Omega|^{2/3}x)^{-1/4}
e^{-\operatorname{Re}(2\Omega x^{3/2}/3)},
\]

\[
|b_\Omega(x)|\lesssim
(1+|\Omega|^{2/3}x)^{-1/4}
e^{\operatorname{Re}(2\Omega x^{3/2}/3)}.
\tag{28}
\]

For sufficiently small $\theta$, the lower estimate for $a_\Omega$ follows from the uniform large-argument expansion and the absence of zeros on a narrow neighborhood of the nonnegative real axis; on its remaining compact part it follows by continuity. In the second term of $G_\Omega$, the additional exponential is $\exp[-2\operatorname{Re}(2\Omega(t^{3/2}-x^{3/2})/3)]\le1$. Thus (18) survives with absolute values and a larger constant. The derivative estimate at zero survives by the same bounds and the fixed Airy initial values. Consequently (22)–(23) hold uniformly in this frequency sector.

Cauchy circles of radius proportional to $|\Omega|$ now give, for every fixed $m$ and $\alpha$,

\[
\boxed{\left\|
\partial_\Omega^m\partial_p^\alpha
(C_{\mathrm{loc}}-C_{\mathrm{Ai}})
\right\|\le C_{m,\alpha}\Omega^{-1-m}.}
\tag{29}
\]

The $v\Omega^{-2}E$ term in (14) is analytic and bounded throughout these circles. The complex frequency sector is a local device for differentiating this finite-anchor problem; it supplies no global statement about crossing a Stokes wall of the physical correlator.

After restoring $u$ and $\phi$, the phase-normalized local WKB factors at a fixed nonturning anchor are

\[
P^{-1/2}(\zeta')^{-1/2}\zeta^{-1/4}
=P^{-1/2}f_{s,v}^{-1/4}.
\tag{30}
\]

They and their inverses have bounded fixed parameter derivatives on the compact anchor family. An analytic completion of $P^{-1/2}=P_0^{-1/2}(1+v\Omega^{-2}a)^{-1/2}$ may be used for this purpose; its first jet is the required physical one. Consequently any finite local amplitude assembled from these factors and the connection matrices satisfies

\[
|\partial_\Omega^m\partial_s^a\partial_v^b\mathcal P_{\mathrm{loc}}|
\le C_{m,a,b}\Omega^{-m}.
\tag{31}
\]

In particular,

\[
\left|\partial_\Gamma\mathcal P_{\mathrm{loc}}\right|_{\Gamma=0}
\le C\Omega^{-2}.
\tag{32}
\]

For the bare connection matrix the stronger $O(\Omega^{-3})$ follows from (27), because its leading Airy matrix is parameter independent. A local WKB phase $e^{\Omega\Theta(s,v)}$ contributes $-\Omega^{-1}\Theta_v$ to its phase-normalized first $\Gamma$ derivative, again with no positive power of $\Omega$. This last observation also applies to $e^{i\omega\mathcal A(s,v)}$ when the chosen action and its $v$ derivative are separately known to be bounded on the compact family.

Frequency differentiation at fixed momentum introduces no new local power loss. At fixed $\gamma$,

\[
\left.\partial_\omega\right|_{k,\gamma}
=e^{-i\pi/4}\left(
\partial_\Omega-\frac{s}{\Omega}\partial_s
+\frac{2v}{\Omega}\partial_v\right).
\tag{33}
\]

At fixed $\Gamma$ the final sign is negative instead. Equations (29)–(31) control any fixed number of these derivatives on a smaller compact $s$ interval.

## Exact missing global statement

The bounded coefficients in (23) and (31) belong to the exact local bases (15). To obtain a bound for a physical contribution of the form

\[
G_{R,b}^{\mathrm{selected}}(\omega,-is\omega)
=\omega^2 e^{i\omega\mathcal A_b(s)}
\mathcal P_b(s,\Omega)
\tag{34}
\]

with the appropriate unit-vacuum boundary normalization, one must still establish all of the following for the selected sector:

* The canonical exterior and horizon solutions admit the required exact sectorial continuation to the local Airy rays, with the specified physical cycle and sheet.
* The phase-removed transition maps from those canonical solutions to (15) have bounded coefficients and inverses on the compact parameter family, or an equivalent direct bound holds for the selected canonical matrix entry. An ordinary dominant-solution error estimate does not imply this condition.
* The source denominator and the selected projection used to extract (34) do not introduce an unaccounted exponentially large factor or a zero on the specified family.

If these conditions hold with symbol estimates, composing their maps with (23) proves a bounded phase-normalized selected prefactor and its parameter derivatives. The Airy neighborhood then introduces no exponential loss and no positive frequency cost in the first $\Gamma$ derivative. This note proves the local input to that implication, including the actual scalar's subprincipal term and first protected-order deformation; it does not prove the global hypotheses, determine the physical cycle, or bound the whole $G_R$ as a substitute.

The separation requirement also excludes the $s\downarrow0$ core merger and the $s\uparrow\infty$ approach to the horizon. Neither endpoint can be included by enlarging the compact constant.

## Calculation record

The formulas for $A_s$, $g$, the expanded $E$ and the turning-point derivative (10) were reduced directly with SymPy through `uv run --no-project --with sympy python`; the residual in (10) was exactly zero. The new analytic estimate is the backward Volterra bound (18)–(21), including its derivative at the turning point. No numerical matching of exponentially small physical sectors or new independent review was used.
