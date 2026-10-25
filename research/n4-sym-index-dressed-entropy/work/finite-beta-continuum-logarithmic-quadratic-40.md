# A continuum quadratic estimate in the logarithmic force norm

Date: 2026-10-25. In the reflected local rational-cotangent model, the nonlinear force remainder preserves a genuine two-point \(1/\log^2\) modulus. The required displacement class records the parity of the logarithmic flux remainder, together with the linear-force graph condition. The affine component is handled by an exact scaling identity, not by an absolute estimate of its cross term.

This is a continuum local theorem. It does not give an annular force-norm estimate for the actual phase-shifted particle grid, its microscopic remainder pattern, or its exact seam-block boundary. Those discrete estimates remain separate from the maximum-norm paired theorem in [the logarithmic seam-jet note](finite-beta-paired-logarithmic-seam-jet-40.md).

## Local model and force norm

Work on a symmetric interval \((-\delta,\delta)\), with an even smooth cutoff absorbed into the density. Near zero assume

\[
\rho(x)=a\log|x|+b+O(x^2\log|x|),
\qquad a\ne0,
\qquad \rho(-x)=\rho(x),
\tag{1}
\]

with the corresponding differentiated bounds on annuli. Shrink the fixed interval so that \(\rho\ne0\). Put

\[
L_x=1+\log(\delta/|x|).
\]

Thus \(|\rho(x)|\asymp L_x\), \(|x\rho'(x)|\le C\), and the scaled \(C^\alpha\) norm of \(\rho\) on each annulus is bounded after its constant value there is removed. Smooth terms outside this neighborhood are allowed; their contributions below have ordinary Hölder bounds.

For a small complex displacement \(u\), define

\[
\begin{aligned}
F(u)(x)
&=\operatorname{PV}\int_{-\delta}^{\delta}
\frac{\rho(y)}{x-y+u(x)-u(y)}\,dy,\\
Ju(x)
&=-\operatorname{PV}\int_{-\delta}^{\delta}
\rho(y)\frac{u(x)-u(y)}{(x-y)^2}\,dy,\\
Q(u)&=F(u)-F(0)-Ju.
\end{aligned}
\tag{2}
\]

The force normalization is immaterial for the estimates. A fixed multiplicative physical factor can be restored throughout. With

\[
s_u(x,y)=\frac{u(x)-u(y)}{x-y},
\qquad R(s)=\frac{s^2}{1+s},
\]

the exact remainder is

\[
Q(u)(x)=\operatorname{PV}\int
\frac{\rho(y)}{x-y}R(s_u(x,y))\,dy.
\tag{3}
\]

Fix \(0<\alpha<1\). Let \(A_r^+=[r/2,2r]\) and \(A_r^-=-A_r^+\). The force norm \(Y_2\) consists of functions with one-sided constants \(f_\pm\) for which

\[
\boxed{
\|f\|_{Y_2}
=|f_+|+|f_-|
+\sup_{0<r<\delta/8}L_r^2
\max_{\sigma=\pm}
\left[
\|f-f_\sigma\|_{L^\infty(A_r^\sigma)}
+r^\alpha[f]_{C^\alpha(A_r^\sigma)}
\right]
}
\tag{4}
\]

is finite, together with an ordinary \(C^\alpha\) norm away from zero. After subtracting the two constant branches, (4) implies the genuine two-point bound

\[
|g(x)-g(x')|
\le C\|f\|_{Y_2}
\left[1+\log\frac{\delta}{|x-x'|}\right]^{-2}.
\tag{5}
\]

For points on different sides, or with separation comparable to their distance from zero, use the amplitude term in (4). For two points in one annulus, use its Hölder term and
\((h/r)^\alpha L_r^{-2}\le C_\alpha L_h^{-2}\). Splitting according to whether \(\log(r/h)\le L_h/2\) proves this last inequality. Thus (4) is stronger than a one-point endpoint decay assertion and has a Dini modulus.

## Parity-resolved displacement class

Remove the common translation and write

\[
u(x)=\kappa x+v(x),
\qquad
v(x)=D\frac{x}{\rho(x)}+w(x),
\qquad w(0)=0.
\tag{6}
\]

Decompose the derivative of \(w\) into an even and an odd part,
\(w'=e+o\). Assume, with a common bound \(\varepsilon\),

\[
\begin{array}{ll}
|e(x)|\le\varepsilon L_x^{-2},
&r^\alpha[e]_{C^\alpha(A_r^\pm)}
\le\varepsilon L_r^{-3},\\[1mm]
|o(x)|\le\varepsilon L_x^{-3},
&r^\alpha[o]_{C^\alpha(A_r^\pm)}
\le\varepsilon L_r^{-3},
\end{array}
\tag{7}
\]

and \(|D|\le\varepsilon\). Include the ordinary \(C^{1,\alpha}\) norm on the fixed outer transition region in the same bound \(\varepsilon\). The same coefficients and the stated even/odd extensions are used on both sides of the seam. They are not unrelated one-sided bounds.

The two useful functions are

\[
p(x)=v'(x),
\qquad m(x)=v(x)/x=h(x)+k(x),
\tag{8}
\]

where \(h\) is even and \(k\) is odd. Equations (1), (6), and (7) imply

\[
\begin{gathered}
|h(x)|\le C\varepsilon L_x^{-1},
\qquad |x h'(x)|\le C\varepsilon L_x^{-2},\\
|k(x)|+|xk'(x)|\le C\varepsilon L_x^{-3},\\
|p(x)-m(x)|\le C\varepsilon L_x^{-2},
\qquad
r^\alpha[p]_{C^\alpha(A_r^\pm)}
\le C\varepsilon L_r^{-2}.
\end{gathered}
\tag{9}
\]

For example, the odd part of \(w\), divided by \(x\), is the average \(x^{-1}\int_0^x e(t)dt\). Its difference from \(e(x)\) is \(O(\varepsilon L_x^{-3})\): split the integral into dyadic intervals, use the annular seminorm in (7), and sum the geometrically decreasing interval lengths. Differentiating this average proves the first line of (9). The odd derivative \(o\) gives the second line by the same averaging identity.

In particular, for \(0<x\le y\),

\[
|h(y)-h(x)|
\le C\varepsilon\int_x^y\frac{dt}{tL_t^2}
\le C\varepsilon\frac{\log(y/x)}{L_xL_y}.
\tag{10}
\]

This logarithmic difference gain is needed below. Replacing it by the separate bounds \(|h(x)|+|h(y)|\) would lose one power of the endpoint logarithm.

## The theorem without an affine component

For \(\varepsilon\) sufficiently small, (6)–(7) with \(\kappa=0\) imply

\[
\boxed{
\|Q(v)\|_{Y_2}\le C\varepsilon^2.
}
\tag{11}
\]

Its endpoint limit is common to the two sides. The constant depends on the fixed density, cutoff, outer transition bounds, and \(\alpha\), but not on the evaluation distance from the seam.

Write \(F_0=F(0)\). The local Hilbert transform of the even logarithmic density has a finite one-sided constant plus a smooth remainder. Thus \(F_0\in Y_2\), with a fixed norm. Subtract the affine coefficient at the evaluation point:

\[
Q(v)(x)=R(p(x))F_0(x)+T(x),
\qquad
T(x)=\operatorname{PV}\int
\frac{\rho(y)}{x-y}
\left[R(s_v(x,y))-R(p(x))\right]dy.
\tag{12}
\]

The first term satisfies (11) directly. Its amplitude is \(O(\varepsilon^2L_x^{-2})\), and its annular Hölder seminorm follows from (9) and \(|R'(p)|\le C\varepsilon/L_x\).

### Local integral

Fix an annulus \(A_r^+\); the negative side is identical. Split \(T\) by a smooth even cutoff equal to one for \(|y|\le4r\) and zero for \(|y|\ge8r\). For \(x\in A_r^+\), the part with \(y\) near \(x\) obeys

\[
|s_v(x,y)-p(x)|
\le C\varepsilon L_r^{-2}
\left|\frac{x-y}{r}\right|^\alpha.
\tag{13}
\]

The remaining part with \(|y|\le8r\), separated from \(x\), obeys the same bound with the last factor replaced by one. If \(|y|\ll r\), use

\[
s_v(x,y)=m(x)+\frac{y}{x-y}[m(x)-m(y)].
\tag{14}
\]

The factor \(|y|/r\) and (10) make the logarithmic ratio in (14) uniformly harmless. Also
\(\int_{|y|\le8r}|\rho(y)|dy\le CrL_r\).

Since \(R(s)-R(p)=(s-p)\int_0^1R'(p+t(s-p))dt\), its coefficient has size \(C\varepsilon/L_r\). The local singular integral therefore satisfies the full scaled estimate

\[
\boxed{
\|T_{\rm loc}\|_{L^\infty(A_r^+)}
+r^\alpha[T_{\rm loc}]_{C^\alpha(A_r^+)}
\le C\varepsilon^2L_r^{-2}.
}
\tag{15}
\]

For completeness, the Hölder difference in (15) is the same local cancellation used in the bulk estimate, with its logarithmic factors retained. Split at the separation \(d=|x-x'|\). The near part is bounded by the integral of \(t^{\alpha-1}\) up to \(d\). In the far part, the derivative of the acoustic divided difference is \((p(x)-s_v(x,y))/(x-y)\); (13) bounds it by \(C\varepsilon L_r^{-2}t^{\alpha-1}r^{-\alpha}\). The kernel difference then gives \(d\int_d^r t^{\alpha-2}dt\). Both contributions are \(O((d/r)^\alpha)\). The term involving \(R(p(x))-R(p(x'))\) is kept with its principal-value reciprocal integral; that integral has a bounded scaled norm after the local density is divided by \(L_r\). Its bound is not obtained by an absolute \(1/t\) integral. The product of the density factor \(L_r\), the coefficient \(\varepsilon/L_r\), and the derivative oscillation \(\varepsilon/L_r^2\) is exactly the right side of (15). The part separated from \(x\) follows by differentiating its smooth kernel and using (14).

### Reflected far integral

For \(|y|\ge4r\) and \(x\in A_r^+\), use

\[
s_v(x,y)=m(y)+\frac{x[m(x)-m(y)]}{x-y}.
\tag{16}
\]

The leading far kernel is

\[
-\frac{\rho(y)}y\left[R(m(y))-R(p(x))\right].
\tag{17}
\]

The term containing \(R(p(x))\) is odd in \(y\) and cancels. The reflected contribution of the other term is

\[
-\frac{\rho(y)}y
\left[R(h(y)+k(y))-R(h(y)-k(y))\right],
\qquad y>0.
\tag{18}
\]

Its magnitude is bounded by

\[
\frac{C\varepsilon^2}{yL_y^3}.
\tag{19}
\]

Indeed \(R'\) has size \(C\varepsilon/L_y\), the odd part \(k\) has size \(C\varepsilon/L_y^3\), and \(|\rho|\le CL_y\). Consequently (18) is integrable at zero. Its full integral defines a constant \(c_0\), while cutting it off below \(8r\) changes it by at most
\(C\varepsilon^2\int_0^{8r}dy/(yL_y^3)\le C\varepsilon^2L_r^{-2}\).
This contribution is independent of \(x\) within the chosen annulus.

The error after (17) is

\[
\begin{aligned}
E(x,y)={}&\rho(y)\frac{x}{y(x-y)}
\left[R(m(y))-R(p(x))\right]\\
&+\frac{\rho(y)}{x-y}
\left[R(s_v(x,y))-R(m(y))\right].
\end{aligned}
\tag{20}
\]

From (9)–(10), with \(x\asymp r\),

\[
|m(y)-p(x)|+|m(y)-m(x)|
\le C\varepsilon
\left[
\frac{1+\log(|y|/r)}{L_rL_y}
+L_y^{-3}
\right].
\tag{21}
\]

Combining (16), (20), and (21) yields

\[
|E(x,y)|
\le C\varepsilon^2\frac r{y^2}
\left[
\frac{1+\log(|y|/r)}{L_rL_y}
+L_y^{-3}
\right].
\tag{22}
\]

After \(|y|=rt\), the integral of (22) is at most \(C\varepsilon^2L_r^{-2}\). To see the logarithmic power explicitly, split at \(t=e^{L_r/2}\). Below that value \(L_y\ge L_r/2\), and the moments of \((1+\log t)t^{-2}\) are finite. Above it the factor \(t^{-2}\) makes the contribution exponentially small.

The annular Hölder estimate also follows from (20), with a useful separation of variables. Treat \(p(x)\) temporarily as an independent parameter. The derivative with respect to that parameter is \(-R'(p)\) times
\(\int_{|y|\ge4r}\rho(y)[(x-y)^{-1}+y^{-1}]dy\), whose magnitude is \(O(L_r)\). Thus (9) bounds its contribution to a two-point difference by

\[
C\varepsilon^2L_r^{-2}(|x-x'|/r)^\alpha.
\tag{23}
\]

With this parameter held fixed, differentiation in \(x\) is legitimate and uses only \(v'(x)\), not a second derivative of \(w\). Equations (16) and (21) give

\[
\left|\partial_x\int E(x,y)dy\right|_{p\ {\rm fixed}}
\le \frac{C\varepsilon^2}{rL_r^2}.
\tag{24}
\]

The same split as for (22) proves (24). It contributes \(C\varepsilon^2L_r^{-2}|x-x'|/r\), which is bounded by (23). Therefore the far error has the full scaled \(C^\alpha\) bound, not merely the correct endpoint decay. Equations (12), (15), and (18)–(24) prove (11), with the common limit \(c_0\).

## Exact treatment of the affine term

The affine coefficient must be handled before using the logarithmic estimates. Set \(s=1+\kappa\). Homogeneity of the rational kernel gives the exact identity

\[
F(\kappa x+v)=s^{-1}F(v/s),
\qquad J(\kappa x)=-\kappa F_0.
\tag{25}
\]

Consequently

\[
\boxed{
Q(\kappa x+v)
=\frac{\kappa^2}{1+\kappa}F_0
-\frac{\kappa(2+\kappa)}{(1+\kappa)^2}Jv
+\frac1{1+\kappa}Q\!\left(\frac v{1+\kappa}\right).
}
\tag{26}
\]

Suppose in addition that \(Jv\in Y_2\). This is the linear-force graph condition; it is not inferred from separate pointwise bounds on \(v'\). Equations (11) and (26) imply

\[
\boxed{
\|Q(\kappa x+v)\|_{Y_2}
\le C\left(
|\kappa|^2
+|\kappa|\|Jv\|_{Y_2}
+\varepsilon^2
\right).
}
\tag{27}
\]

The graph condition on \(Ju\) is equivalent, since \(Jv=Ju+\kappa F_0\). An absolute estimate of the \(\kappa\)-cross term would not recover (26) and can lose a logarithmic power.

Let \(X\) be the norm consisting of \(|\kappa|\), the parity-resolved jet bound (6)–(7), the fixed outer transition norm, and \(\|Ju\|_{Y_2}\). The same proof gives, on a sufficiently small ball,

\[
\boxed{
\|Q(u)-Q(\widetilde u)\|_{Y_2}
\le C(\|u\|_X+\|\widetilde u\|_X)
\|u-\widetilde u\|_X.
}
\tag{28}
\]

To check the difference estimate, replace \(R(s)\) in the proof by \(R(s)-R(\widetilde s)=(s-\widetilde s)\int_0^1R'(\widetilde s+t(s-\widetilde s))dt\). Its size and annular differences have one factor from the difference jet and one from the two background jets. In the reflected term (18), every surviving product still has an odd factor with the extra \(L^{-3}\) decay. The affine contributions are differentiated directly in (26). Thus the proof uses the same integrable kernels and supplies the bilinear form of the bound.

## Scope of the closure statement

The local result proves continuum quadratic closure in the two-point norm (4), for the parity-resolved inverse outputs and the graph condition stated above. The canonical \(D^2\) contribution is included; its nonzero \(1/\log^2\) leading term was identified separately in [the force-modulus calculation](finite-beta-logarithmic-force-modulus-40.md).

A regular cotangent correction, every separated cotangent interaction, and the complete smooth-source kernel have bounded derivatives on the protected tube. For a Lipschitz displacement, differentiating their nonsingular integrals in the evaluation variable uses only the bounded derivative of \(u\). Their nonlinear remainder is therefore piecewise Lipschitz, after its endpoint value is removed, with norm bounded by \(C\|u\|_{\rm Lip}^2\). Polarizing the Taylor remainder gives the difference bound \(C(\|u\|_{\rm Lip}+\|\widetilde u\|_{\rm Lip})\|u-\widetilde u\|_{\rm Lip}\). Piecewise Lipschitz remainders belong to \(Y_2\). Fixed outer transitions are handled in the same separated class. Thus the complete source is retained, and only the local singular pairing is new. This does not turn the rational affine identity into an exact scaling identity for the full physical cotangent.

If the forced straightened coarse inverse is bounded from this \(Y_2\) space into the displayed parity-resolved graph space \(X\), the usual Banach contraction applied to \(u=J^{-1}(g-Q(u))\) gives a fixed-stage straightened continuum solution for sufficiently small compatible \(\|g\|_{Y_2}\). Equation (28) is the nonlinear estimate required for that consequence. The [mixed Dini forcing-space note](finite-beta-seam-dini-forcing-space-40.md) supplies the matching linear estimate for the exact straightened coarse operator and records the resulting fixed-stage contraction. It is not a contour-transfer statement for arbitrary physical forcing.

The theorem does not transfer the norm (4) to the actual discrete array. Phase offsets near the first few mass labels, finite exact-block boundaries, and joined-placement errors need their own weighted two-point force estimate. The existing paired maximum-norm bound does not supply it, and increasing the rank does not remove a logarithmic weight attached to those rows. No discrete Newton contraction or exact critical point is claimed here.
