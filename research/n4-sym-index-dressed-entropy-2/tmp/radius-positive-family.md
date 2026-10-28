# Positive response family at high radius

Date: 2026-10-28. Status: analytic derivation, not independently reviewed. This is an obstruction for the full charge-flow upper functional, not a signed-index lower bound. It does not evaluate the functional restricted to the previously retained phase region.

For every transverse radius

\[
 \boxed{\frac9{11}\le t<1,}
 \tag{1}
\]

there is an explicit algebraic choice of a balanced physical phase and one fixed strictly positive Fourier density such that

\[
 \mathcal R_t=(3,3,0),\qquad
 -6\log t+\mathcal E_t>\frac{617}{100}
 >\frac{\pi\sqrt{15}}2+\frac{113}{1400}.
 \tag{2}
\]

Thus the entire high-radius interval in (1) retains a stationary witness for the continuous transverse radial flow, as well as a zero-penalty witness for every allowed step in [contour-flow.md](../work/contour-flow.md). Unlike the degree-four witness in the pinned cache, this construction enforces the physical response equation directly.

The unit entry and current report were reread in full, together with [contour-flow.md](../work/contour-flow.md) and [charge-residual-witness.md](../work/charge-residual-witness.md). The construction below is new elementary algebra and uses no numerical search or optimization.

## Physical phase and density

Put

\[
 h=\frac{1-t}{1+t},\qquad
 w=kh,\qquad
 \chi=2\arctan w,
\]
\[
 u=v=-it,\qquad p=q=t e^{i\chi},\qquad
 x=-e^{2i\chi}.
 \tag{3}
\]

These phases satisfy (pq=xuv), and every transverse modulus equals (t). The parameter (k) will lie in ((1,2)); its exact defining equation is given below.

Fix

\[
 \kappa=\frac{99}{100},\qquad
 d\rho_\kappa(\varphi)
 =\bigl(1+\kappa\cos\varphi\bigr)\frac{d\varphi}{2\pi}.
 \tag{4}
\]

This density is at least (1/100). Its only nonzero positive Fourier moment is (z_1=\kappa/2). Consequently the complete scalar tail and every source and response mode after the first vanish exactly. This is a probability measure, not an independent assignment of moments.

Set

\[
 A=\frac{(1-x)(1-u)^2}{(1-p)^2},\qquad
 a=-\operatorname{Re}A,
\]
\[
 d=\operatorname{Re}\left[
 A\left(\frac{u}{1-u}-\frac{p}{1-p}\right)\right].
 \tag{5}
\]

The imposed balance relation gives (D_p f_1=0) and (D_u f_1=D_v f_1). Therefore the full functionals of the density (4) are exactly

\[
 \mathcal E_t=\frac{\kappa^2a}{4},\qquad
 \mathcal R_t=\left(\frac{\kappa^2d}{4},
                         \frac{\kappa^2d}{4},0\right).
 \tag{6}
\]

## Rational response formula

Define (C(w)=(1-w)(1+w)^2). Direct substitution into (5) gives

\[
 a(h,w)=\frac{2hC(w)(w-h^2)}{(h^2+w^2)^2}.
 \tag{7}
\]

One way to check the formula is to write (c=\cos\chi), (s=\sin\chi), so that

\[
 a=\frac{2c(1-t^2)
          [2t(1+s)-(1+t^2)c]}{(1-2tc+t^2)^2}.
\]

The half-angle substitution then factors the numerator as

\[
 w+w^2-h^2(1+w)=(1+w)(w-h^2).
\]

At fixed physical phases, simultaneous radial differentiation of (u,v,p,q) gives (t\partial_ta=2d). Since (t\partial_th=-(1-h^2)/2), differentiation of (7) at fixed (w) yields

\[
 d(h,w)=
 \frac{C(w)(1-h^2)
       [3h^2w(1+w)-h^4-w^3]}
      {2(h^2+w^2)^3}.
 \tag{8}
\]

In terms of (w=kh), these formulas become

\[
 \boxed{
 a=\frac{2C(kh)(k-h)}{h^2(1+k^2)^2},\qquad
 d=\frac{C(kh)(1-h^2)
       [k(3-k^2)+h(3k^2-1)]}
      {2h^3(1+k^2)^3}.}
 \tag{9}
\]

The derivative in (8) is taken before imposing (w=kh). Differentiating along a radius-dependent phase would give the wrong charge response.

Choose (k) to solve

\[
 d=\frac{12}{\kappa^2}.
 \tag{10}
\]

Equivalently, (k) is a real root of the polynomial equation

\[
 \kappa^2C(kh)(1-h^2)
       [k(3-k^2)+h(3k^2-1)]
 =24h^3(1+k^2)^3.
 \tag{11}
\]

Taking the smallest root in the indicated interval below makes the choice unambiguous. No assertion of global uniqueness is needed.

## Existence on the full interval

Condition (1) is equivalent to (0<h\le1/10). At (k=1), (9) simplifies to

\[
 d(h,h)=\frac{(1-h)^2(1+h)^4}{8h^3}
 \ge\frac{405}{4}>\frac{12}{\kappa^2}.
 \tag{12}
\]

The inequality uses (h\le1/10), and (12/\kappa^2<13).

For (0<h\le1/12), at (k=2) the bracket in (9) is (-2+11h<0). All its other factors are positive, so (d(h,2h)<0). Continuity gives a root of (10) with

\[
 1<k<2\qquad(0<h\le1/12).
 \tag{13}
\]

For (1/12\le h\le1/10), use (k=7/4). Here (kh\le7/40), and

\[
 C(kh)\le C(7/40)=\frac{72897}{64000}<\frac87,
\]
\[
 k(3-k^2)+h(3k^2-1)
 =-\frac7{64}+\frac{131h}{16}
 \le\frac{227}{320}<\frac57,
\]
\[
 2h^3(1+k^2)^3
 \ge2\left(\frac1{12}\right)^3
          \left(\frac{65}{16}\right)^3
 >\frac3{40}.
\]

Thus

\[
 d(h,7h/4)<\frac{1600}{147}<12<\frac{12}{\kappa^2}.
\]

Together with (12), this gives a root with

\[
 1<k<\frac74\qquad(1/12\le h\le1/10).
 \tag{14}
\]

Equations (6) and (10) establish the exact response in (2).

## Uniform energy separation

First suppose (0<h\le1/12), so (13) applies. Since (0<kh<1/6), one has (C(kh)\ge1). Also (k-h\ge k(1-h)), and (k/(1+k^2)^2) decreases on ([1,2]). Equation (9) therefore gives

\[
 \mathcal E_t\ge
 \frac{\kappa^2(1-h)}{25h^2}.
 \tag{15}
\]

Use

\[
 -6\log t
 =6\log\frac{1+h}{1-h}\ge12h.
\]

The function (12h+\kappa^2(1-h)/(25h^2)) is decreasing for (0<h\le1/12). Hence

\[
 -6\log t+\mathcal E_t
 \ge1+\frac{132\kappa^2}{25}
 =\frac{385933}{62500}
 >\frac{617}{100}.
 \tag{16}
\]

Now suppose (1/12\le h\le1/10), so (14) applies. With (w=kh\le7/40),

\[
 C(w)=1+w(1-w-w^2)\ge1+\frac{3h}{4}.
\]

The decreasing function (k/(1+k^2)^2) is bounded below by its value (448/4225) at (k=7/4). Therefore

\[
 \mathcal E_t\ge
 \frac{224\kappa^2}{4225}
 \left(\frac1{h^2}-\frac1{4h}-\frac34\right).
 \tag{17}
\]

After adding (12h), the right side is decreasing throughout this interval; its derivative is

\[
 12+\frac{224\kappa^2}{4225}\frac{h-8}{4h^3}<0.
\]

Thus at its upper endpoint,

\[
 -6\log t+\mathcal E_t
 \ge\frac65+\kappa^2\frac{21672}{4225}
 >\frac65+\frac{49}{50}\frac{51}{10}
 =\frac{3099}{500}>\frac{617}{100}.
 \tag{18}
\]

Finally, the elementary comparisons \(\pi<22/7\) and \(\sqrt{15}<31/8\) give

\[
 \frac{\pi\sqrt{15}}2<\frac{341}{56},\qquad
 \frac{617}{100}-\frac{341}{56}=\frac{113}{1400}.
\]

This proves the uniform separation in (2) with complete mode control.

## Flow and limitation

The limiting transverse residual is exactly zero, so the smooth radial ODE in [contour-flow.md](../work/contour-flow.md), equation (13a), has the constant solution at this witness. Its path-integrated action loss is zero for every time for which the strict transverse flow is defined. At each fixed (t<1), replacing (x) by (e^{-\tau/N^2}x) and retaining the full (SU(N)) subtraction changes the response by (O_t(N^{-2})); the complete energy converges to (6). No uniform claim is made when (t) itself tends to one with rank.

This is a family for the full phase supremum (V_{t,\eta}(3,3,0)). As (t\uparrow1), its root approaches (k=\sqrt3) and its scalar phase approaches the antipodal point. It eventually enters the fixed antipodal arc removed by the earlier benchmark phase cover. Consequently (2) must not be presented as an obstruction for every radius of the already phase-restricted remainder. That problem needs the fixed phase conditions as additional constraints.

No signed coefficient lower bound, gravitational equality, all-radius obstruction, or numerical optimization is claimed.
