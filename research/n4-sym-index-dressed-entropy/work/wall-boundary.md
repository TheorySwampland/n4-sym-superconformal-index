# Finite contour shift for a compact wall

Date: 2026-10-17. This note proves an upper bound for the actual compact wall core with its exact finite-\(\tau\) insertion. The large-FI part is bounded by finite rectangles with every endpoint curtain retained. The small-FI part has an exact product-contour expansion: its sparse terms use the fixed-FI transport bound of [wall-affine.md](wall-affine.md), and its dense terms retain a direct Gaussian loss. The final estimate keeps the explicit hyperbolic contact normalization.

The physical mass extension below a strict endpoint fraction is proved in [wall-overlap.md](wall-overlap.md). The later [wall-mixed-boundary.md](wall-mixed-boundary.md) supplies the complete compact argument for mixed light/heavy sources, asymmetric endpoints, and either sign of the initial rank excess; [mixed-action.md](mixed-action.md) restores its physical scalar and density normalization. These extensions retain their stated endpoint and Fourier margins.

The relevant completed minor is [wall-minor.md](wall-minor.md), and the semilinear remainder is described in [wall-transport.md](wall-transport.md). The pure compact theorem in [wall-contour.md](wall-contour.md) does not by itself control arbitrary analytic periodic tests; the fixed-FI argument supplies the separate finite-\(\tau\) estimate needed here. No nonvanishing, relative approximation, or compact lower bound is asserted. The trace-face measure at the end of the geometric argument is an independent byproduct.

## Compact Fourier representation

Put
\[
n=N-1,\qquad K=N-\frac32,\qquad
\sigma=e^{-i\theta},\qquad 0<\theta<\frac\pi4.
\tag{1}
\]
Keep \(\theta\) fixed. Assume the three light masses belong to
\[
0\le\operatorname{Re}\mu_a\le M,\qquad
r_0\le\operatorname{Im}\mu_a\le r_1<1,
\qquad a=1,2,3.
\tag{2}
\]
Choose once and for all
\[
0<\eta<\frac12r_0\cos\theta.
\tag{3}
\]
For \(R\ge1\), define the finite rectangle
\[
\mathcal B_{R,\eta}=\{t+iv:|t|\le R,\ |v|\le\eta\}.
\]
Let \(F_N(x)\) be holomorphic on a neighborhood of
\(\sigma\mathcal B_{R,\eta}^{\,n}\), with
\[
\sup_{\sigma\mathcal B_{R,\eta}^{\,n}}|F_N|\le M_N.
\tag{4}
\]
This includes the physical periodic and semilinear modular remainder whenever its spare Fourier strip contains the displayed box. For that insertion \(M_N\le\exp(Cn^2\epsilon_\beta)\), after allowing a fixed factor depending on \(R\) in \(\epsilon_\beta\). No estimate on an independent power-sum ball is assumed in this lemma.

Write
\[
\begin{aligned}
\mathcal W_N(x)
&=e^{-\pi iK\sum_jx_j^2}D_n(x)^2
\prod_{j=1}^n\prod_{a=1}^3\Gamma_h(x_j+\mu_a),\\
\mathcal Z_R(\ell;F_N)
&=\frac{\sigma^n}{n!}
\int_{[-R,R]^n}
\mathcal W_N(\sigma t)F_N(\sigma t)
e^{-\pi i\ell\sum_jt_j}\,d^nt .
\end{aligned}
\tag{5}
\]
Thus \(\mathcal Z_R\) is the untraced compact integral at
\(L=\sigma^{-1}\ell\). The induced-measure compact trace integral is
\[
\mathcal J_R[F_N]
=\frac{\sqrt n}{2\sigma}
\int_{\mathbb R}\mathcal Z_R(\ell;F_N)\,d\ell .
\tag{6}
\]
Initially (6) may be interpreted by a Gaussian Abel regulator. The estimate below makes its large-\(|\ell|\) part absolutely convergent for sufficiently large \(n\). Fourier inversion then identifies it with the compact trace integral. The factor \(1/\sigma\) comes from \(dL=\sigma^{-1}d\ell\).

## Exact rectangle expansion

For real \(\ell\ne0\), set
\[
\zeta_\ell=-i\eta\,\operatorname{sgn}\ell .
\tag{7}
\]
For one variable, orient the interval from \(-R\) to \(R\), and the two endpoint curtains from \(\varepsilon R\) to \(\varepsilon R+\zeta_\ell\). Holomorphic contour deformation gives the exact chain identity
\[
[-R,R]=[-R+\zeta_\ell,R+\zeta_\ell]
+[-R,-R+\zeta_\ell]-[R,R+\zeta_\ell].
\tag{8}
\]
Tensoring (8) in all \(n\) coordinates is a finite identity with \(3^n\) terms. A term has \(h\) endpoint curtains and \(n-h\) shifted intervals. No trace compensation is introduced at this stage; the trace is imposed by (6).

No light pole is crossed. In the \(t\)-plane, a pole of
\(\Gamma_h(\sigma t+\mu_a)\) occurs at
\[
t=-\sigma^{-1}(\mu_a+iq),\qquad q\ge0.
\]
Its imaginary part is
\[
-(\operatorname{Re}\mu_a)\sin\theta
-(\operatorname{Im}\mu_a+q)\cos\theta
\le-r_0\cos\theta.
\tag{9}
\]
Equation (3) therefore leaves a uniform pole gap throughout every rectangle. All other factors in (5) are holomorphic there.

Write a shifted-interval coordinate as
\(t_j=u_j-i\eta\,\operatorname{sgn}\ell\), and a curtain coordinate as
\[
t_e=\varepsilon_eR-is_e\,\operatorname{sgn}\ell,
\qquad 0\le s_e\le\eta.
\]
The FI factor has exact modulus
\[
\left|e^{-\pi i\ell\sum_jt_j}\right|
=
\exp\left\{-\pi|\ell|
\left[\eta(n-h)+\sum_{e=1}^hs_e\right]\right\}.
\tag{10}
\]
In particular, every unpinned coordinate supplies a fixed frequency damping factor, while each curtain supplies its integrable Laplace factor.

## Uniform estimate

There are constants \(c,C>0\), independent of \(n,R,\ell\), such that, for all sufficiently large \(n\), the contribution of any prescribed \(h\)-curtain term to (5) has modulus at most
\[
M_N\exp\left[Cn^2-cn hR^2\right]
e^{-\pi\eta(n-h)|\ell|}
\left(\min\left\{\eta,\frac1{\pi|\ell|}\right\}\right)^h.
\tag{11}
\]
The constants depend on the fixed angle and mass compact set. This bound deliberately discards the favorable \(1/n!\).

To prove it, write \(t=u+iv\), \(|v|\le\eta\). The Gaussian satisfies
\[
\operatorname{Re}(-\pi iK\sigma^2t^2)
=-\pi K\sin(2\theta)(u^2-v^2)
+2\pi K\cos(2\theta)uv
\le-c_0nu^2+C_0n .
\tag{12}
\]
On the pole-free fixed-width strip about the tilted line, the hyperbolic gamma bound is
\[
\log|\Gamma_h(\sigma(u+iv)+\mu_a)|
\le C(1+u^2).
\tag{13}
\]
For bounded \(u\), this follows from the fixed pole gap; for large \(u\), it follows from the quadratic hyperbolic asymptotic in the two sectors centered at the tilted rays. Thus the gamma contribution is absorbed into (12) for sufficiently large \(n\). Also,
\[
\log|D_n(x)^2|
\le Cn\sum_j|u_j|+Cn^2.
\tag{14}
\]
Absorb the linear terms in (14) into half the remaining Gaussian. For every curtain coordinate \(|u_e|=R\), retain a further fixed fraction of its Gaussian to obtain the term \(-cn hR^2\). Integrating all shifted interval coordinates against the unused Gaussian costs at most \(\exp(Cn^2)\), uniformly in \(R\). Finally use (10) and
\[
\int_0^\eta e^{-\pi|\ell|s}\,ds
\le\min\{\eta,(\pi|\ell|)^{-1}\}.
\]
This proves (11). The same argument applies to a holomorphic function bounded by \(M_N\), regardless of its Fourier degree.

Fix \(0<\kappa<1\) and \(q>0\), and let
\[
\Lambda=q nR.
\tag{15}
\]
For \(h\le\kappa n\), integrating (11) over
\(|\ell|\ge\Lambda\) and using the shifted intervals gives
\[
\int_{|\ell|\ge\Lambda}
|\text{\(h\)-curtain term}|\,d\ell
\le
M_N\exp\left[Cn^2-c_{\kappa,q}n^2R-cn hR^2\right].
\tag{16}
\]
For \(h\ge\kappa n\), and \(n\) sufficiently large that \(h\ge2\), discard the shifted-interval damping and use the curtain Laplace factors:
\[
\int_{|\ell|\ge\Lambda}
|\text{\(h\)-curtain term}|\,d\ell
\le
M_N\exp\left[Cn^2-c_\kappa n^2R^2\right].
\tag{17}
\]
Here the harmless factor \(\Lambda^{1-h}/(h-1)\), and the fixed powers of \(\pi,\eta\), have been absorbed in the upper bound. Summing the \(3^n\) terms, including the prefactor of (6), yields
\[
\boxed{
\left|\frac{\sqrt n}{2\sigma}
\int_{|\ell|\ge q nR}\mathcal Z_R(\ell;F_N)\,d\ell\right|
\le M_N\left[
e^{Cn^2-c_qn^2R}
+e^{Cn^2-c_\kappa n^2R^2}\right].
}
\tag{18}
\]
The same bound holds with the absolute value inside the \(\ell\)-integral. If \(M_N\le e^{C_1n^2\epsilon_\beta}\) and \(R\) is sufficiently large, the high-FI contribution is therefore \(O(e^{-c n^2R})\). This is an absolute bound on the actual compact integral with its full finite-\(\tau\) insertion. It does not require a positive core measure or an analytic continuation of that insertion along unbounded straight electric rays.

## Low-frequency product completion

Put \(a=R\cos\theta\), \(b=R\sin\theta\). Let \(\mathcal S_R=\sigma[-R,R]\), and complete it with the two electric vertical tails
\[
x_\varepsilon(t)=\varepsilon[a-i(b+t)],
\qquad t\ge0,\qquad \varepsilon=\pm1.
\tag{19a}
\]
Orient the left tail towards the compact segment and the right tail away from it. Denote the resulting line by \(\mathcal C_R\), and its oriented exterior by \(\mathcal E_R=\mathcal C_R-\mathcal S_R\). These contours avoid the light poles in (2). They stay in \(|\operatorname{Re}x|\le a\).

Assume the full insertion has the strip bound
\[
|F_N(x)|\le
\exp\left[Cn^2\epsilon+Cn\epsilon\sum_j|x_j|\right]
\quad\text{on }\mathcal C_R^n,
\tag{19b}
\]
with sufficiently small fixed \(\epsilon\). This is the direct electric-strip bound for the exact modular remainder; it does not use the cancellation sought in the sparse terms.

For \(|\ell|\le qnR\), with \(q>0\) sufficiently small, all product integrals below are absolutely convergent. Since
\(\mathcal S_R=\mathcal C_R-\mathcal E_R\) is an exact chain identity, symmetry gives
\[
\boxed{
\mathcal Z_R(\ell;F_N)=
\sum_{r=0}^n\frac{(-1)^r}{r!(n-r)!}
\int_{\mathcal E_R^r\times\mathcal C_R^{n-r}}
\mathcal W_N(x)F_N(x)
e^{-\pi iL\sum_jx_j}\,d^nx,
\qquad L=\sigma^{-1}\ell .
}
\tag{19c}
\]
This is an actual bounded-strip completion before trace projection. It does not use a conditional affine contour and therefore introduces none of the moving light poles that obstruct the trace-graph recursion.

The FI factor is exactly of modulus one on the central tilted segment:
\[
L(\sigma u)=\ell u\in\mathbb R.
\]
On a tail in (19a),
\[
\operatorname{Im}(Lx_\varepsilon(t))
=-\varepsilon\ell t\cos\theta .
\tag{19d}
\]
Thus there is no FI modulus cost at a tail's endpoint. Its subsequent growth is at most
\(\pi|\ell|t\cos\theta\), which a small fixed \(q\) absorbs into the electric Gaussian's negative slope of order \(nRt\).

Define
\[
g_R(\sigma u)=u^2\quad(|u|\le R),\qquad
g_R(x_\varepsilon(t))=R^2+Rt.
\]
For the one-body density, the Gaussian and gamma recurrence give
\[
\log\left|
e^{-\pi iKx^2-\pi iLx}
\prod_a\Gamma_h(x+\mu_a)
\right|
\le-cn g_R(x)+Cn,
\qquad |\ell|\le qnR.
\tag{19e}
\]
The constants are uniform in \(R\ge R_0\), sufficiently large \(n\), and the mass compact set. On the central part this follows as in (12)–(13). On each vertical end the Gaussian is
\(-2\pi K a(b+t)\); the three gamma recurrences cost at most
\(3\pi a(b+t)+C(R+t+1)\). Equations (19d) and a small \(q\) preserve a fixed part of the negative slope. A large fixed \(R_0\) absorbs the remaining linear terms.

Moreover,
\[
|\operatorname{Re}x|\le C\sqrt{g_R(x)},\qquad
|x|\le C\left[\sqrt{g_R(x)}+\frac{g_R(x)}R\right].
\]
Use these inequalities in the Vandermonde bound (14) and the insertion bound (19b). A sufficiently small \(\epsilon\) and Young's inequality leave
\[
\left|\mathcal W_N(x)F_N(x)e^{-\pi iL\sum_jx_j}\right|
\le
\exp\left[Cn^2-cn\sum_jg_R(x_j)\right].
\tag{19f}
\]
An exterior coordinate has \(g_R\ge R^2\). Keeping half of its damping for integration and discarding the Weyl factorial therefore proves
\[
\left|
\frac1{r!(n-r)!}
\int_{\mathcal E_R^r\times\mathcal C_R^{n-r}}
\mathcal W_NF_Ne^{-\pi iL\sum x}\,d^nx
\right|
\le e^{Cn^2-cn rR^2}.
\tag{19g}
\]
For any fixed \(\kappa>0\), summing \(r\ge\kappa n\) in (19c) and integrating over the finite FI window yields
\[
\boxed{
\left|\frac{\sqrt n}{2\sigma}
\int_{|\ell|\le qnR}
\sum_{r\ge\kappa n}\frac{(-1)^r}{r!(n-r)!}
\int_{\mathcal E_R^r\times\mathcal C_R^{n-r}}
\mathcal W_NF_Ne^{-\pi iL\sum x}\,d^nx\,d\ell\right|
\le e^{-c_\kappa n^2R^2}
}
\tag{19h}
\]
once \(R\) is sufficiently large. The estimate also holds with absolute values termwise. This is the required dense stopping chain for the pre-FI expansion. It is different from the balanced trace graph and does not require a relation to that graph.

For \(r<\kappa n\), the separate fixed-FI product theorem in [wall-affine.md, equations (54), (60), and (62)](wall-affine.md) supplies the signed estimate with the full insertion. It retains magnetic rank \(h=r+1\) before taking absolute values, and applies on exactly the product contour in (19c). It does not substitute an affine trace-minor estimate into a truncated FI integral.

## Fixed-FI sparse estimate

For a covariant source \(b_i=b(z_i;p)\), the elementary pre-FI Ward algebra starts with
\[
d(z)=\frac{b(z)-b(z_c)}{C(z)},\qquad
C(z)=-2\pi iN\frac{z-z_c}{z-a_\mu}.
\tag{19}
\]
The removable divided difference makes \(d\) holomorphic and gives \(d(a_\mu)=0\). With no trace projection, the common term
\(b(z_c)\sum_i x_i\) is an FI derivative:
\[
\mathcal U_L\!\left[\left(\sum_i x_i\right)G\right]
=-\frac1{\pi i}\partial_L\mathcal U_L[G]
+\frac1{\pi i}\mathcal U_L[\partial_LG].
\tag{20}
\]
Equation (20) would allow FI transport, but would also introduce finite-window boundary terms. The proved route in [wall-affine.md, equations (41)–(47)](wall-affine.md) instead chooses \(u=-b(z_c)/C_0\) and \(v=d-u\). The exact identity \(b=Cv+uH\) retains a fixed FI parameter through a common-mass evolution. Its fixed-rank electric realization is justified on the pole-safe product contour, and its joint magnetic/FI Gaussian retains \(e^{-c\ell^2}\) when \(h/N\) is small.

This uses the uncentered source on the product domain. For the original trace problem, choose the canonical holomorphic extension \(A+\sum_jx_jb_j\) of the modular remainder before imposing \(\sum_jx_j=0\); it need only agree with the exact remainder on that trace plane. A trace-projected kernel is not substituted into the untraced Ward equation without keeping its extra terms. The physical Fourier coefficients and their externalized periodic tests satisfy the weighted bounds used in wall-affine.md.

## Trace-face measure

For direct compact Ward equations, let
\[
Q_{m,T}=\sigma\{t\in[-R,R]^m:\mathbf1\cdot t=-\sigma^{-1}T\},
\qquad \sigma^{-1}T\in\mathbb R.
\tag{21}
\]
Use
\[
d\omega_m=\sigma^{m-1}dH_{m-1}
=\sqrt m\,dx_1\cdots dx_{m-1}.
\]
For a tangent vector field \(V\), \(\sum_jV_j=0\), the outward normal contraction at the face \(x_j=\varepsilon\sigma R\) is
\[
\varepsilon\sqrt{\frac m{m-1}}V_j.
\tag{22}
\]
The fixed face itself has exactly the induced measure
\(d\omega_{m-1}\); there is no extra coarea factor in its measure. Consequently, for a permutation-equivariant density-vector product \(fV\),
\[
\boxed{
\frac1{m!}\int_{Q_{m,T}}\operatorname{div}_{H_m}(fV)\,d\omega_m
=c_{m,T}\sqrt{\frac m{m-1}}
\sum_{\varepsilon=\pm1}\frac{\varepsilon}{(m-1)!}
\int_{Q_{m-1,T+\varepsilon\sigma R}}
(fV_m)|_{x_m=\varepsilon\sigma R}\,d\omega_{m-1}.
}
\tag{23}
\]
Here \(c_{m,T}=1\), except \(c_{2,0}=1/2\): in that terminal segment each endpoint has two coordinate-facet labels. Equivalently, sum each geometric facet once.

Freezing \(h<m\) coordinates as integration variables has the distinct coarea identity
\[
d\omega_m
=\sqrt{\frac m{m-h}}
\left(\prod_{e=1}^h dx_e\right)d\omega_{m-h}.
\tag{24}
\]
The factor follows from the selected-coordinate Gram determinant
\(\det(I_h-\mathbf1\mathbf1^T/m)=(m-h)/m\). Ordered boundary histories and unordered selected sets have different multiplicities: an \(h!\) may be removed only when an independent time-ordering identity supplies it.

For residual rank \(r\ge2\), a face has the expected dimension only if
\(|\sigma^{-1}T_E|<rR\). Equality collapses it to a point of zero expected-dimensional measure. At residual rank one, the trace fixes one point, its tangent divergence is zero, and its boundary is empty. Thus the actual Stokes recursion stops at rank one; (24) must not be extrapolated to \(r=0\).

The Vandermonde zero when two frozen coordinates share one endpoint does not terminate a Ward hierarchy. Differentiating a cross factor \((z-z_{\rm edge})^2\) once leaves a zero, but a second derivative may be nonzero. A valid hierarchy must retain these jets, or transport the endpoint parameters and retain the corresponding Reynolds terms.

## Compact upper bound

Now take a common light mass \(\mu_1=\mu_2=\mu_3=\mu\) in the one-sided compact domain (2). The geometric estimates above permit three separate masses; the all-orders transport used in this conclusion is the common-mass theorem of wall-affine.md.

Let
\[
F_N(x)=\exp\left[A_N(e^{2\pi x})
+\sum_jx_jb(e^{2\pi x_j};p,\mu)\right]
\tag{25}
\]
be the exact modular insertion, or another insertion satisfying the same enlarged-strip and weighted analytic hypotheses. Concretely, these include the finite-rectangle bound (4), the product-strip bound (19b), and the virtual power-sum and externalized-test bounds in [wall-affine.md, equations (4)–(5) and (56)](wall-affine.md). The kernel is uncentered and has the one-body-plus-pair form, linear in the power sums, required there. Write \(\epsilon_{\mathrm{eff}}\) for the combined small weighted norm of the semilinear source and the periodic exponent, including the explicit polynomial factors in \(1+R\). The root annulus, electric strip, and a fixed mass enlargement must all fit within its stated analytic margins.

For sufficiently large \(R\), sufficiently small \(\epsilon_{\mathrm{eff}}\), and sufficiently large \(N\), independently of one another subject to these hypotheses,
\[
\boxed{
\left|
\frac{\mathcal J_R[F_N]}
{\mathcal P_{n,1}(0;\mu)}
\right|
\le C e^{CN\epsilon_{\mathrm{eff}}},
\qquad n=N-1.
}
\tag{26}
\]
The contact factor is nonzero and explicitly
\[
\begin{aligned}
\mathcal P_{n,1}(0;\mu)
&=\zeta^{(N-1)(N-2)}
\exp\left[\frac{\pi i}{2}A_{n,1}(0;\mu)\right],
\qquad \zeta=e^{\pi i/12},\\
A_{n,1}(0;\mu)
&=-3N\mu^2+\frac92\mu^2+(6n-9)i\mu
-n^2+3n-\frac{11}{2}.
\end{aligned}
\tag{27}
\]
It has modulus one on the imaginary-mass interval and modulus between \(e^{-CN}\) and \(e^{CN}\) on the fixed complex mass compact. Thus (26) implies the raw estimate
\[
|\mathcal J_R[F_N]|
\le C|\mathcal P_{n,1}(0;\mu)|e^{CN\epsilon_{\mathrm{eff}}}
\le e^{CN+CN\epsilon_{\mathrm{eff}}}.
\tag{28}
\]
No lower bound on \(\mathcal J_R\) is used.

Here is the complete assembly. Choose a small fixed stopping fraction \(\kappa\), then \(q>0\) small enough for both the electric tail slope and the magnetic/FI Gaussian margins. Increase \(R_0\) once so the negative quadratic cutoff loss dominates every \(CN(r+1)(1+R)\) sparse loss. Split (6) at \(|\ell|=qnR\). By (18), its high-FI part is \(O(e^{-cN^2R})\), after inserting the physical finite-rectangle norm. On the low-FI part use the exact finite expansion (19c).

For \(1\le r\le\kappa n\), choose \(\kappa\) small enough that \(h=r+1\) is within the fixed-FI theorem's magnetic-rank range. Equation (62) of wall-affine.md gives the integrated bound
\[
\exp\left[-cNrR^2+CN(r+1)(1+R)
+CN(r+1)\epsilon_{\mathrm{eff}}\right].
\]
Summing these sparse terms, with the exact \(1/r!\) external normalization and induced trace factor, gives \(O(e^{-cNR^2})\). The polynomial measure factors are absorbed in the displayed Gaussian loss. For \(r>\kappa n\), equation (19h) gives \(O(e^{-c_\kappa N^2R^2})\).

The only term left is \(r=0\), integrated over the finite FI window. Equations (63)–(65) of wall-affine.md bound it by
\[
C|\mathcal P_{n,1}(0;\mu)|e^{CN\epsilon_{\mathrm{eff}}}.
\]
Its \(N^{-1/2}\) magnetic Gaussian normalization cancels the induced trace factor \(\sqrt n\). There is no \(NR\) main-term loss and no need to extend this completed product term outside the FI window. Dividing the already bounded errors by (27) costs at most \(e^{CN}\), absorbed after the fixed increase of \(R_0\). This proves (26).

For the physical cutoff \(R=\delta_{\mathrm{cmp}}/|\tau|\), first choose \(\delta_{\mathrm{cmp}}>0\) sufficiently small to leave the Fourier margins required by the electric and magnetic annuli. Then
\[
\epsilon_{\mathrm{eff}}
\le C\beta^{-C_0}e^{-c_{\delta_{\mathrm{cmp}}}/\beta}
\]
for sufficiently small fixed \(\beta\). Equation (26) is therefore a finite-\(\tau\), rank-uniform upper bound for the actual compact wall contribution after its explicit scalar stripping. Its use in wall subdominance must retain the original external scalar and the contact (27). It neither identifies the compact integral with the earlier balanced trace completion nor asserts that either quantity is nonzero.
