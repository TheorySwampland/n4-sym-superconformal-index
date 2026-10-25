# A two-point Dini space at a logarithmic seam

Date: 2026-10-25. The modulus \(\omega(h)=[1+\log(1/h)]^{-2}\) suggested by the [quadratic seam calculation](finite-beta-logarithmic-force-modulus-40.md) has a useful linear inverse structure, provided it is combined with local Hölder control on annuli around each seam. A one-point decay estimate alone is insufficient, and an unweighted Dini class at every point would also lose a logarithm at ordinary interior points.

This note proves genuine two-point bounds for the Hilbert transform and for the forced coarse inverse in that mixed space. The parity of the two sides of a seam is retained explicitly. The companion [continuum quadratic estimate](finite-beta-continuum-logarithmic-quadratic-40.md) supplies the matching nonlinear bound, giving a fixed-stage contraction for the straightened coarse problem. A uniform discrete counterpart remains separate. The new deductions await separate independent review.

## Mixed annular forcing norm

Translate a seam to zero and fix a small \(\delta>0\). Put

\[
L_r=1+\log(\delta/r),
\qquad 0<r\le\delta,
\qquad
A_r^+=[r,2r],\quad A_r^-=[-2r,-r],
\tag{1}
\]

with the intervals truncated at the edge of the fixed neighborhood. Fix \(0<\alpha<1\). For a function tending to zero at the seam, define

\[
\boxed{
\|g\|_{\mathcal A_{p,q}^{\alpha}}
=\sup_{0<|x|<\delta}L_{|x|}^{p}|g(x)|
+\sup_{0<r<\delta/2}
L_r^{q}r^\alpha
\max_{\pm}[g]_{C^\alpha(A_r^\pm)}.
}
\tag{2}
\]

The first index controls radial size and the second controls genuine two-point variation on an annulus. The force remainder space is

\[
\mathcal Y_\beta^\alpha=\mathcal A_{\beta,\beta}^\alpha,
\qquad \beta>1,
\tag{3}
\]

and \(\beta=2\) is the main case. Permit separate finite one-sided force limits and subtract them by fixed cutoffs before applying (3). On compact sets away from every seam keep the usual \(C^\alpha\) norm. Summing these finitely many local norms defines the global fixed-stage force space.

The norm in (3) implies a true two-point logarithmic modulus for its vanishing remainder:

\[
\boxed{
|g(x)-g(y)|
\le C_{\alpha,\beta}\|g\|_{\mathcal Y_\beta^\alpha}
\left[1+\log\frac\delta{|x-y|}\right]^{-\beta}
}
\tag{4}
\]

when \(|x-y|<\delta/2\). If the points have opposite signs, or their separation is comparable to their distance from zero, use the first term in (2). Otherwise put \(h=|x-y|\), \(r\asymp|x|\asymp|y|\), and use the second term:

\[
|g(x)-g(y)|\le C\|g\|(h/r)^\alpha L_r^{-\beta}
\le C_{\alpha,\beta}\|g\|L_h^{-\beta}.
\tag{5}
\]

The last inequality follows by maximizing \(e^{-\alpha s}(L_h/(L_h-s))^\beta\) over the allowed \(s=\log(r/h)\); the fixed outer cutoff keeps \(L_r\ge1\). Thus (2) is stronger than merely \(|g(x)|=O(L_x^{-\beta})\).

The local Hölder condition is also substantive. A general function with only a global \(\omega\)-Dini modulus can contain the same logarithmic singularity at an ordinary interior point. There the density is bounded, so division by \(\rho\) cannot repair the Hilbert transform's loss. The annular condition keeps ordinary interior regularity while allowing the specific seam degeneration.

## Parity-resolved Hilbert estimate

Use an even cutoff supported near zero and decompose the vanishing force remainder into even and odd parts,

\[
g_e(x)=\tfrac12[g(x)+g(-x)],
\qquad
g_o(x)=\tfrac12[g(x)-g(-x)].
\tag{6}
\]

For the local Hilbert transform, the following bounds hold:

\[
\boxed{
\begin{aligned}
g_e\in\mathcal Y_\beta^\alpha
&\Longrightarrow
\mathsf Hg_e\in\mathcal A_{\beta,\beta}^{\alpha}
\quad\text{and is odd},\\
g_o\in\mathcal Y_\beta^\alpha
&\Longrightarrow
\mathsf Hg_o-(\mathsf Hg_o)(0)
\in\mathcal A_{\beta-1,\beta}^{\alpha}
\quad\text{and is even}.
\end{aligned}
}
\tag{7}
\]

Their norms are bounded by \(C_{\alpha,\beta}\|g\|_{\mathcal Y_\beta^\alpha}\). The cotangent transform differs by an analytic local term, which obeys the same bounds after its constant is removed. Contributions from the rest of the circle are also analytic near this seam and are treated this way.

For the even case, pair the two signs of the integration variable:

\[
\mathsf Hg_e(x)
=\frac{2x}{\pi}\operatorname{PV}
\int_0^\delta\frac{g_e(y)}{x^2-y^2}\,dy
+\text{analytic term}.
\tag{8}
\]

For \(x>0\), split the integral into \(y<x/2\), \(x/2<y<2x\), and \(y>2x\). The first and third pieces are \(O(L_x^{-\beta})\). In the middle piece subtract \(g_e(x)\); its Hölder increment makes the principal-value kernel integrable, while the constant part is bounded on that fixed-ratio interval. This proves the amplitude estimate in (7).

For a two-point estimate within \(A_r^+\), the middle piece is a rescaled ordinary Hölder Hilbert estimate with norm \(O(L_r^{-\beta})\). The derivatives of the two separated pieces are bounded by \(C r^{-1}L_r^{-\beta}\). Splitting at the separation of the two evaluation points therefore proves

\[
r^\alpha[\mathsf Hg_e]_{C^\alpha(A_r^+)}
\le C\|g_e\|L_r^{-\beta}.
\tag{9}
\]

Reflection gives the negative annulus. This is a two-point estimate, not just the endpoint decay from (8).

For odd \(g_o\), the endpoint value exists because \(\beta>1\):

\[
(\mathsf Hg_o)(0)
=-\frac2\pi\int_0^\delta\frac{g_o(y)}y\,dy
+\text{analytic constant}.
\]

Subtracting this constant gives

\[
\mathsf Hg_o(x)-(\mathsf Hg_o)(0)
=\frac{2x^2}{\pi}\operatorname{PV}
\int_0^\delta\frac{g_o(y)}{y(x^2-y^2)}\,dy
+O(|x|).
\tag{10}
\]

The inner part costs
\(\int_0^x L_y^{-\beta}dy/y=O(L_x^{1-\beta})\).
The comparable and outer parts cost only \(O(L_x^{-\beta})\). On an annulus, variation of the inner integral is controlled by its moving upper endpoint and is \(O(r^{-1}L_r^{-\beta})\); the comparable part uses the same localized Hölder estimate as before, and the outer part has the same derivative bound. Hence

\[
r^\alpha[\mathsf Hg_o]_{C^\alpha(A_r^+)}
\le C\|g_o\|L_r^{-\beta}.
\tag{11}
\]

This proves the second line of (7). The loss of one logarithm occurs in radial amplitude, while local annular variation retains the original logarithmic power.

## Image of the forced flux inverse

Apply the [explicit forced coarse resolvent](finite-beta-coarse-forced-flux-inverse-40.md) to a compatible force in this global space with \(\beta=2\). The finite seam matrix and the \(L^2\) Neumann resolvent remain unchanged, since the forcing is bounded. The complete source maps its flux into piecewise analytic functions, which belong to the mixed force space after their one-sided constants are subtracted.

At a seam the exact density is even, by the reflection symmetry of the exact coarse law. Its local form is \(\rho=a\log|x|+b+O(x^2\log|x|)\). The force jump gives a common logarithmic term in the regular flux derivative, and its finite value gives a common constant. After these explicit terms are extracted, (7) gives

\[
q-U\rho
=\kappa x\rho+D x+Q(x),
\qquad
Q'(x)=v_e(x)+v_o(x),
\tag{12}
\]

where harmless analytic terms may be absorbed into the remainders and

\[
\boxed{
v_e\in\mathcal A_{1,2}^{\alpha},
\qquad
v_o\in\mathcal A_{2,2}^{\alpha}.
}
\tag{13}
\]

The finite-part condition fixes \(Q(0)=0\). Both \(\kappa\) and \(D\) are common to the two sides, rather than independently chosen endpoint data.

Dividing by the even logarithmic density gives

\[
\boxed{
u(x)=U+\kappa x+D\frac{x}{\rho(x)}+w(x),
\qquad
(w')_e\in\mathcal A_{2,3}^{\alpha},
\qquad
(w')_o\in\mathcal A_{3,3}^{\alpha}.
}
\tag{14}
\]

Here even and odd refer to the derivative. To check the extra local power in the even component, use

\[
\frac1x\int_0^x v_e(y)\,dy
=v_e(x)+O(L_x^{-2}).
\tag{15}
\]

This follows by splitting into dyadic subintervals and using the annular variation bound in (13); their geometric lengths make the sum converge. Multiplication by \(1/\rho\) adds one logarithmic power, while its annular variation adds a second power. Differentiating \(Q/\rho\), using (15), proves the even assertion in (14). For the odd component, integrating from zero preserves its amplitude bound, and division by \(\rho\) gives the third power without a further local gain. These estimates include actual two-point annular Hölder seminorms.

The norms of \(U,\kappa,D,w\) in (12)–(14) are bounded by a fixed-stage constant times the mixed forcing norm. Thus the proposed Dini enlargement has a quantitative linear inverse theorem and bounded relative strain. Arbitrary one-point bounds on \(w'\) would not supply this theorem.

## Continuum contraction and discrete limit

A useful displacement graph norm should retain (14) and the mixed norm of \(\mathcal Lu\). Including that graph condition is important: an arbitrary odd regular-flux remainder with a pointwise \(L^{-2}\) bound can again lose one logarithm under \(\mathsf H\), whereas an actual inverse output already obeys the required equation. The explicit resolvent bounds this graph norm by the force norm, so the linear step is not an additional unknown inverse hypothesis.

The required paired estimate is

\[
\|Q(u)-Q(v)\|_{\mathcal Y_2^\alpha}
\le C_M(\|u\|_X+\|v\|_X)\|u-v\|_X
\tag{16}
\]

for the material continuum nonlinear remainder. The [continuum quadratic theorem](finite-beta-continuum-logarithmic-quadratic-40.md) now proves (16), including its annular Hölder differences. Its proof uses the following cancellations:

* The canonical \(D^2\) term has the genuine \(\operatorname{sgn}(x)/L_x^2\) modulus calculated in the logarithmic-force note.
* On a comparable annulus, the mixed \(D\)-remainder contribution has size \(\rho\,(D/\rho)w'=O(L^{-2})\), with the available local Hölder control from (14).
* In a far reflected pair, the dominant even product cancels against the odd reciprocal kernel. The remaining asymmetric component has an integrable tail \(dy/(yL_y^3)\), giving the required \(L_x^{-2}\) radial size.
* A common affine strain \(\kappa\) must be removed using exact scaling. For a rational singular force, \(F(\kappa x+w)=(1+\kappa)^{-1}F(w/(1+\kappa))\). Its cross term is a bounded coefficient times the known linear response \(\mathcal Lw\); estimating the density terms separately would lose this cancellation.

The companion theorem proves the near-annulus bound by rescaled Hölder cancellation and proves the far-annulus bound by separating the evaluation derivative as a parameter. Thus it controls both terms of (2), rather than only radial decay. Separated cotangent interactions and the complete smooth source have piecewise Lipschitz quadratic difference bounds and therefore also belong to the force space. The local rational graph condition in that theorem follows from the full \(\mathcal L_Mu\) graph condition here: their difference consists of these bounded lower-order terms.

Take \(X\) to be the range of the compatible forced inverse with the stated jet and force-graph norm. The two bounds between this norm and \(\|\mathcal L_Mu\|_Y\) make it a Banach space, since the compatible subspace of \(Y\) is closed. Let \(C_{\rm inv}\) be the fixed-stage norm of that inverse and \(C_{\rm quad}\) the constant in (16), on a ball that preserves all local relative gaps and the source tube. For a compatible forcing \(g\), consider

\[
u=\mathcal L_M^{-1}\bigl(g-Q(u)\bigr).
\tag{17}
\]

The full material force retains pairwise oddness, so its integral against the fixed original mass density is zero. Thus \(Q(u)\) has the same compatibility as \(g\) on the trace-zero section, and (17) stays in the domain of the inverse. On the ball of radius \(r=2C_{\rm inv}\|g\|_Y\), (16) gives a contraction once

\[
r\le\frac1{4C_{\rm inv}C_{\rm quad}}
\tag{18}
\]

and the previously fixed geometric ball condition holds. Consequently there is a fixed-stage \(\eta_{M,\alpha}>0\) such that

\[
\boxed{
\|g\|_Y<\eta_{M,\alpha},\quad\int\rho g=0
\quad\Longrightarrow\quad
\exists!\ u\ \text{in the indicated small trace-zero }X\text{ ball},
\quad F_M(u)=g,
\quad\|u\|_X\le2C_{\rm inv}\|g\|_Y.
}
\tag{19}
\]

Here \(F_M(0)=0\) is the complete force of the exact straightened coarse model, and uniqueness is local to the stated ball. This is a continuum implicit-function theorem in a space closed under the actual logarithmic quadratic response. Neither inverse nor nonlinear constants are asserted uniform in the stage.

The actual discrete counterpart remains open. Phase offsets, finite exact-seam boundaries, and joined-placement errors need their own weighted two-point force estimate. A maximum-norm paired bound does not imply that estimate, and increasing the rank does not remove a logarithmic weight attached to the first mesh rows. Arbitrary mixed-norm forcing also cannot be moved to the physical complex contour without a native contour estimate or controlled analytic continuation. The completed continuum contraction (19) is therefore not a discrete Newton theorem or an exact finite-rank critical-point construction.
