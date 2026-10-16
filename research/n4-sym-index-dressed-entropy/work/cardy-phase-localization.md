# Finite Cardy phase and charge localization

The fixed Cardy ray used to establish the central compact contribution is not a real-charge saddle at finite temperature. Optimizing its phase at fixed radii gives an explicit nearby branch with a real projected charge. Its Legendre value is exactly the ordinary equal-charge, equal-spin black-hole entropy, and its pressure is the small-temperature global geometric canonical pressure. These are statements about the scalar branch and the specified comparison geometry. They do not establish dominance of the full signed index or the coefficient-window conclusion.

The subsequent full-index theorem at this optimized phase is proved in [cardy-optimized.md](cardy-optimized.md). The global formal phase maximum and its identification with the geometric pressure under four independent radius variations are proved in [cardy-torus-variational.md](cardy-torus-variational.md). A matching signed torus upper bound and the coefficient-window conclusion remain open.

## Convention

Use additive fugacities
\[
x_i=e^{2\pi i\Delta_i},\qquad
p=y=e^{2\pi i\sigma},\qquad
q=e^{2\pi i\tau},\qquad
\sum_i\Delta_i-\sigma-\tau=1.
\tag{1}
\]
The source's equal-angular modular formula has
\(\sum_i\{\Delta_i\}_\tau=2\tau+(3+\eta)/2\). Thus the unshifted symmetric choice \(\Delta_i=(1+2\tau)/3\) belongs to \(\eta=-1\), and its leading scalar is \(-\pi i(N^2-1)\Delta^3/\tau^2\). This agrees with [González Lezcano–Hong–Liu–Pando Zayas, equations (1), (39), and (117)](https://arxiv.org/html/2007.12604v3#S3.SS1.SSS2).

The exact single-chart normalization is recorded in [clump-contour.md, equations (37)–(40)](clump-contour.md). Its additional constant phase, orientation, and Chern–Simons measure factors do not change the following intensive real action:
\[
F(\tau)=-\frac{\pi i(1+2\tau)^3}{27\tau^2},
\qquad
\tau=a+ib,\qquad b=\frac\beta{2\pi}>0.
\tag{2}
\]
Here \(\beta\) is the angular logarithmic radius, so
\[
|x_i|=e^{-2\beta/3},\qquad |p|=|q|=e^{-\beta}.
\tag{3}
\]
The atlas source uses physical chemical potentials whose sum constraint is \(+2\pi i\). With \(\mu_i=-2\pi i\Delta_i\), \(\omega_1=-2\pi i\sigma\), and \(\omega_2=-2\pi i\tau\), equation (1) instead gives \(-2\pi i\). At real black-hole charges these are conjugate branches. Conjugation preserves the real pressure and entropy; the sign convention must be retained when comparing complex Legendre values. The source's potential and charge formulas are in [2501.17217v2, equations (40)–(45)](https://arxiv.org/html/2501.17217v2#S2.SS11).

## Exact phase optimization

Expanding the rational action gives
\[
F(\tau)=-\frac{\pi i}{27}
\left(\tau^{-2}+6\tau^{-1}+12+8\tau\right),
\]
and hence
\[
L(a,b):=\operatorname{Re}F(a+ib)
=\frac{\pi b}{27}
\left[8-\frac6{a^2+b^2}
-\frac{2a}{(a^2+b^2)^2}\right].
\tag{4}
\]
Its phase derivative is
\[
\partial_aL
=\frac{2\pi b}{27(a^2+b^2)^3}
\left(6a^3+3a^2+6ab^2-b^2\right).
\tag{5}
\]
The negative stationary branch approaching the origin can be parameterized by \(\xi=-2a\):
\[
\boxed{
a_*=-\frac\xi2,\qquad
b=\frac{\sqrt3\,\xi}{2}
\sqrt{\frac{1-\xi}{1+3\xi}},\qquad
0<\xi<\frac1{\sqrt3}.
}
\tag{6}
\]
The upper endpoint is the merger of the negative stationary branches,
\[
b_{\max}^2=\frac{2\sqrt3-3}{12}.
\]
Only the sufficiently small-\(b\) part is being used for the analytic central sector; the rest of this parameter interval is an algebraic statement about (2).

At a stationary point,
\[
\partial_a^2L
=\frac{2\pi b}{9}
\frac{(3\xi^2-1)(1+3\xi)^2}{\xi^5}<0.
\tag{7}
\]
Thus (6) is a strict local phase maximum. Its pressure is
\[
P_*(b)=L(a_*(b),b)
=\frac{\pi b}{27}
\left(8-\frac9\xi+\frac1{\xi^3}\right).
\tag{8}
\]

## Projected charge

The formal four-variable scalar action consistent with (2) is
\[
\mathcal F(\Delta,\sigma)
=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
\qquad \tau=\sum_i\Delta_i-\sigma-1.
\tag{9}
\]
Its logarithmic derivatives in the question's coordinates are
\[
\alpha_i
=\frac1{2\pi i}\partial_{\Delta_i}\mathcal F
=-\frac{\Delta_1\Delta_2\Delta_3}{2\sigma\tau}
\left(\frac1{\Delta_i}-\frac1\tau\right),
\]
\[
\alpha_4
=\frac1{2\pi i}\partial_\sigma\mathcal F
=\frac{\Delta_1\Delta_2\Delta_3}{2\sigma\tau}
\left(\frac1\sigma-\frac1\tau\right).
\tag{10}
\]
At the symmetric point these reduce to
\[
\boxed{
\alpha=(u,u,u,0),\qquad
u(\tau)=\frac{(1+2\tau)^2(1-\tau)}{54\tau^3}
=\frac1{54\tau^3}+\frac1{18\tau^2}-\frac2{27}.
}
\tag{11}
\]
The factor in the symmetric path derivative is
\[
F'(\tau)=4\pi i\,u(\tau),
\qquad
\partial_aL=-4\pi\operatorname{Im}u.
\tag{12}
\]
Consequently the cubic stationarity condition (5) is exactly the reality condition for the projected charge. On (6),
\[
\boxed{
u_*=rac{(1-\xi)(1+2\xi)^2}{54\xi^3}>0.
}
\tag{13}
\]
The envelope derivative gives the same charge with the correct radius normalization:
\[
\frac{dP_*}{db}=-4\pi u_*,\qquad
\frac{dP_*}{d\beta}=-2u_*.
\tag{14}
\]
Indeed the radius vector is \((2\beta/3,2\beta/3,2\beta/3,\beta)\), whose pairing with \((u,u,u,0)\) is \(2\beta u\).

Equations (9)–(13) identify the gradient of the scalar branch, not a proved four-variable asymptotic for the full index. At an actual nonzero symmetric index value, the exact electric permutation and \(p\leftrightarrow q\) symmetries likewise force its four logarithmic derivatives to have the pattern \((u,u,u,0)\). Transferring an asymptotic to these derivatives still requires uniform complex control; a single equal-angular value does not supply it.

## Ordinary black-hole correspondence

Introduce
\[
v=\frac{1+2\xi}{3\xi}>1,
\qquad
q=\frac{v^2-1}{4},\qquad
j=\frac{(v-1)^2(2v+1)}4.
\tag{15}
\]
Equivalently,
\[
q=\frac{(1-\xi)(1+5\xi)}{36\xi^2},\qquad
j=\frac{(1-\xi)^2(2+7\xi)}{108\xi^3}.
\]
Then
\[
u_*=q+j=\frac{v^2(v-1)}2,
\]
\[
q^3+\frac12j^2
=\left(3q+\frac12\right)(3q^2-j),\qquad
3q^2-j=\frac{(v-1)^3(3v+1)}{16}>0.
\tag{16}
\]
Thus \((q,q,q,j,j)\) is on the regular sheet in the specified question, with no dressing. The exact real Legendre value is
\[
\boxed{
P_*+2\beta u_*
=\frac\pi2(v-1)^{3/2}\sqrt{3v+1}
=2\pi\sqrt{3q^2-j}
=\widehat s_{\mathrm{dress}}(u_*,u_*,u_*,0).
}
\tag{17}
\]
The final equality is the full geometric optimization proved in [entropy-bound.md, equation (9)](entropy-bound.md), rather than an optimization restricted to symmetric trial cores.

The complex Legendre conventions can be checked directly:
\[
F-2\pi i(3q\Delta+2j\tau)=S_{\mathrm{BH}},
\]
\[
F-2\pi i\,3u_*\Delta
=S_{\mathrm{BH}}-2\pi i j.
\tag{18}
\]
Their difference is the index-line phase, because \(3\Delta-2\tau=1\). It does not affect the real entropy.

One useful direct derivation sets
\[
w=\frac\Delta\tau=-t-iB,
\qquad t=\frac{v-1}{2}>0,
\qquad B=\sqrt{t(3t+2)}.
\]
The reality equation is \(B^2=3t^2+2t\). It gives
\[
q=t(t+1),\qquad j=t^2(3+4t),\qquad
S_{\mathrm{BH}}=2\pi tB.
\tag{19}
\]
The corresponding \(\tau=1/(3w-2)\) reproduces (6). This proves the correspondence without assuming that a formal Legendre transform already determines the index coefficients.

## Full local phase maximum

The scalar branch is stationary in all four phase directions at (6), not only along the symmetric path. Decompose a real additive-potential variation as
\[
\delta\Delta_i=\frac23h+e_i,\quad\sum_i e_i=0,
\qquad
\delta\sigma=h+s,\quad\delta\tau=h-s.
\tag{20}
\]
Electric permutation symmetry and angular exchange make the quadratic form block diagonal. For \(w=-t-iB\) as above, the electric-difference block is
\[
\delta^2\operatorname{Re}\mathcal F\big|_e
=-2\pi B(1+3t)\sum_i e_i^2,
\tag{21}
\]
while the spin-difference block is
\[
\delta^2\operatorname{Re}\mathcal F\big|_s
=-8\pi tB\,[6t(t+1)+1]s^2.
\tag{22}
\]
For example these follow from \(\delta^2\mathcal F|_e=\pi i\Delta\sum e_i^2/\tau^2\) and \(\delta^2\mathcal F|_s=-2\pi i\Delta^3s^2/\tau^4\). The remaining block is \(\partial_a^2L\,h^2\), negative by (7). Hence the real phase Hessian is negative definite on the small-temperature branch. Equivalently the real part of the logarithmic-coordinate Hessian has the sign needed for a local Gaussian coefficient saddle.

This local definiteness does not establish the full torus maximum. The counterexample in [local-wkb-window.md](local-wkb-window.md) has the same local sign property while its target coefficient window is empty.

## Finite-temperature displacement

The local maximum has the small-\(b\) expansion
\[
a_*(b)=-\frac b{\sqrt3}-\frac43b^2
-\frac{16\sqrt3}{9}b^3-\frac{80}{9}b^4+O(b^5).
\tag{23}
\]
By contrast, the fixed ray \(a_0=-b/\sqrt3\) gives the exact pressure
\[
P_{\mathrm{ray}}(\beta)
=\frac{\pi^3}{6\sqrt3\beta^2}
-\frac{\pi^2}{3\beta}+\frac{4\beta}{27},
\tag{24}
\]
as in the central compact normalization. On that ray its projected scalar gradient is
\[
u(a_0+ib)
=\frac{\sqrt3}{144b^3}-\frac1{48b^2}-\frac2{27}
+i\frac{\sqrt3}{48b^2}.
\tag{25}
\]
In particular it is not real at any finite \(b>0\), and
\[
\partial_aL(a_0,b)=-\frac{\pi\sqrt3}{12b^2}\ne0.
\tag{26}
\]
The optimized pressure is
\[
P_*(\beta)
=\frac{\pi^3}{6\sqrt3\beta^2}
-\frac{\pi^2}{3\beta}
+\frac{\pi}{6\sqrt3}
+\frac{2\beta}{9}
+\frac{\sqrt3\beta^2}{27\pi}+O(\beta^3),
\tag{27}
\]
so
\[
\boxed{
P_*(\beta)-P_{\mathrm{ray}}(\beta)
=\frac{\pi}{6\sqrt3}+\frac{2\beta}{27}+O(\beta^2)>0
}
\tag{28}
\]
for sufficiently small fixed \(\beta\). Although \(a_*-a_0=O(\beta^2)\), the pressure gain tends to the positive constant \(\pi/(6\sqrt3)\). Its contribution to the exponent is therefore of order \(N^2\), not a prefactor correction.

The actual real charge on the optimized branch begins
\[
u_*(\beta)=\frac{\pi^3}{6\sqrt3\beta^3}
-\frac{\pi^2}{6\beta^2}-\frac19
-\frac{\sqrt3\beta}{27\pi}+O(\beta^2).
\tag{29}
\]
Differentiating (24) along the fixed ray would instead yield
\[
-\frac12P_{\mathrm{ray}}'(\beta)
=\operatorname{Re}u(a_0+ib)
-\frac{\operatorname{Im}u(a_0+ib)}{\sqrt3}.
\tag{30}
\]
The extra term comes from the changing phase of that ray. This derivative is not the real four-charge gradient at the corresponding fugacity.

## Global geometric pressure

There is an exact geometric interpretation of (8) on the symmetric radius line. Let
\[
\mathcal G_{\mathrm{geom}}(\boldsymbol\beta)
=\sup_{\alpha\in C}
\left[\widehat s_{\mathrm{dress}}(\alpha)
-\boldsymbol\beta\cdot\alpha\right].
\tag{31}
\]
The fixed-grading bound in [entropy-bound.md, equations (8)–(9)](entropy-bound.md) implies
\[
\mathcal G_{\mathrm{geom}}
\left(\frac{2\beta}3,\frac{2\beta}3,\frac{2\beta}3,\beta\right)
=\sup_{u\ge0}\left[S_{\mathrm{eq}}(u)-2\beta u\right].
\tag{32}
\]
Equality in the grading bound forces the symmetric undressed core. Parameterizing \(u=v^2(v-1)/2\), its critical equation is
\[
b=\frac3{2(3v-2)}\sqrt{\frac{v-1}{3v+1}}.
\tag{33}
\]
The smaller-\(v\) solution is a local minimum, while (6) is the unique interior local maximum. The endpoint values are zero at \(u=0\) and minus infinity as \(u\to\infty\). Consequently the geometric pressure is \(\max(0,P_*)\) whenever the stationary branches exist, and zero when they do not.

The crossing with the vacuum occurs at
\[
\xi_{\mathrm{HP}}=\frac{1+\sqrt{33}}{16},\qquad
b_{\mathrm{HP}}^2=\frac{207-33\sqrt{33}}{512},\qquad
u_{\mathrm{HP}}=\frac16+\frac{\sqrt{33}}{18}.
\tag{34}
\]
Thus \(\mathcal G_{\mathrm{geom}}=P_*\) for \(0<b<b_{\mathrm{HP}}\), and the unique maximizing charge is \((u_*,u_*,u_*,0)\). This transition statement concerns the fixed algebraic comparison geometry, not a proved index phase transition or an extension of the compact Cardy theorem to such temperatures.

At a sufficiently small symmetric radius, this geometric pressure is differentiable also under independent four-dimensional radius variations. To see this, the grading bound gives \(\widehat s_{\mathrm{dress}}=O(h^{2/3})\), while every compact subset of \(K\) has \(\boldsymbol\beta\cdot\alpha\ge c h(\alpha)\). Maximizers are therefore confined to a common compact set. Continuity of the entropy and uniqueness at the symmetric point force all nearby maximizers to approach that point; the two variational inequalities then give
\[
\nabla_{\boldsymbol\beta}\mathcal G_{\mathrm{geom}}
=-(u_*,u_*,u_*,0)
\tag{35}
\]
there. This is a statement about the geometric canonical function alone.

## What remains for localization

The finite-\(\beta\) calculation makes two distinctions necessary.

* The central compact contribution at the fixed ray remains correctly evaluated by (24). If a full-index asymptotic with action (2) were proved on a phase neighborhood, the nearby value (28) would make that ray strictly submaximal on its fugacity torus. It could not be the touching point of the matching-torus theorem in [local-wkb-window.md](local-wkb-window.md).
* The optimized point has a real projected charge, a nondegenerate local phase maximum, and precisely the correct geometric Legendre entropy. These local facts still do not bound the rest of the fugacity torus or exclude cancellation with other contributions to the full index.

A concrete sufficient continuation is a full-index phase lower bound with rate \(P_*\), together with a whole-torus upper bound by \(\mathcal G_{\mathrm{geom}}\) at nearby independent four-dimensional radii. Equations (32) and (35) would make this upper bound touch the phase and have the required derivative, so the matching-upper theorem would prove the four-charge window rate at \((u_*,u_*,u_*,0)\). Neither of these full-index inputs is established here. The leading \(\beta^{-2}\) agreement of the currently known canonical upper bound does not substitute for their finite-\(\beta\), \(N^2\)-scale equality.
